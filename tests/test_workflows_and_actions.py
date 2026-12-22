import glob
import json
import os
from pathlib import Path
import re
import runpy
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch
import yaml

WORKFLOW_GLOB = ".github/workflows/*.yml"
ACTION_GLOB = "actions/**/action.yml"
SHA_PIN_RE = re.compile(r"^[^@\s]+@[0-9a-f]{40}$")
INTERNAL_PIN_RE = re.compile(r"^WORLD-OF-METARANG/ci-actions/.+@v2$")


def collect_validation_errors():
    errors = []
    rules_path = "configs/semgrep-custom-rules.yml"
    try:
        with open(rules_path, encoding="utf-8") as config:
            rules = yaml.safe_load(config)
        if not isinstance(rules, dict) or not isinstance(rules.get("rules"), list) or not rules["rules"]:
            errors.append(f"{rules_path}: expected a nonempty Semgrep rules list")
    except (OSError, yaml.YAMLError) as exc:
        errors.append(f"{rules_path}: could not load Semgrep configuration: {exc}")

    paths = sorted(
        glob.glob(WORKFLOW_GLOB) + glob.glob(ACTION_GLOB, recursive=True)
    )
    if not paths:
        errors.append("No workflow or composite action files found.")
        return errors

    for path in paths:
        norm_path = path.replace("\\", "/")
        try:
            with open(path, "rb") as raw_f:
                raw_bytes = raw_f.read()
            if b"\r\n" in raw_bytes:
                errors.append(f"{norm_path}: CRLF line endings detected (must be LF)")

            text = raw_bytes.decode("utf-8")
            data = yaml.safe_load(text)
            if not isinstance(data, dict) or "name" not in data:
                errors.append(f"{norm_path}: missing top-level 'name'")
        except Exception as exc:
            errors.append(f"{norm_path}: YAML syntax error -> {exc}")
            continue

        for lineno, line in enumerate(text.splitlines(), 1):
            stripped = line.strip()
            if stripped.startswith("#"):
                continue

            # Guard 1: Forbid secrets: inherit
            if re.match(r"^secrets\s*:\s*inherit\b", stripped):
                errors.append(
                    f"{norm_path}:{lineno}: forbidden 'secrets: inherit' (Mandatory Rule #3)"
                )

            # Guard 2: Enforce 40-char SHA pinning on 3rd-party actions & @v2 on internal reusable calls
            m = re.match(r"^(?:-\s*)?uses\s*:\s*([^\s#]+)", stripped)
            if m:
                ref = m.group(1).strip("'\"")
                if ref.startswith("./"):
                    continue
                if ref.startswith("WORLD-OF-METARANG/"):
                    if not INTERNAL_PIN_RE.match(ref):
                        errors.append(
                            f"{norm_path}:{lineno}: internal action/workflow must use '@v2' -> {ref}"
                        )
                elif not SHA_PIN_RE.match(ref):
                    errors.append(
                        f"{norm_path}:{lineno}: unpinned 3rd-party action (must use 40-char commit SHA) -> {ref}"
                    )

    # Guard 3: Verify Zero-Override policy in configs/gate-status.json
    gate_cfg_path = "configs/gate-status.json"
    if not os.path.exists(gate_cfg_path):
        errors.append("Missing configs/gate-status.json")
    else:
        with open(gate_cfg_path, "r", encoding="utf-8") as gf:
            gate_cfg = json.load(gf)
        if gate_cfg.get("organization") != "WORLD-OF-METARANG":
            errors.append("configs/gate-status.json: organization must be WORLD-OF-METARANG")
        if gate_cfg.get("gate_enabled") is not True:
            errors.append("configs/gate-status.json: gate_enabled must be True")
        if gate_cfg.get("zero_override") is not True:
            errors.append("configs/gate-status.json: zero_override must be True")
        if gate_cfg.get("allow_bypass") is not False:
            errors.append("configs/gate-status.json: allow_bypass must be False")

    # Guard 4: Verify reusable-security-gate.yml enforces security-summary-gate
    sec_wf_path = ".github/workflows/reusable-security-gate.yml"
    if os.path.exists(sec_wf_path):
        with open(sec_wf_path, "r", encoding="utf-8") as sf:
            sec_wf = yaml.safe_load(sf.read())
        jobs = sec_wf.get("jobs", {})
        if "security-summary-gate" not in jobs:
            errors.append("reusable-security-gate.yml: missing mandatory 'security-summary-gate' job")
        else:
            needs = set(jobs["security-summary-gate"].get("needs", []))
            required_needs = {"detect-stack", "scan-secrets", "scan-sast", "scan-deps", "stack-security", "ai-redteam"}
            missing_needs = required_needs - needs
            if missing_needs:
                errors.append(f"security-summary-gate missing needs: {sorted(missing_needs)}")

    # Guard 5: Verify Trivy scan-deps blocks with exit-code "1"
    trivy_path = "actions/scan-deps/action.yml"
    if os.path.exists(trivy_path):
        with open(trivy_path, "r", encoding="utf-8") as tf:
            trivy_doc = yaml.safe_load(tf.read())
        steps = trivy_doc.get("runs", {}).get("steps", [])
        if not any(str(s.get("with", {}).get("exit-code")) == "1" for s in steps):
            errors.append("actions/scan-deps/action.yml: Trivy must enforce exit-code '1'")

    return errors


def test_workflows_and_actions_integrity():
    errors = collect_validation_errors()
    assert not errors, "CI-for-CI Unit Tests FAILED:\n - " + "\n - ".join(errors)


def test_go_scanner_workspace_modes():
    scanner = runpy.run_path("actions/stack-go/scan-modules.py")["main"]
    with TemporaryDirectory() as temp_dir:
        output = Path(temp_dir) / "output"
        workspace = str(Path(temp_dir) / "go.work")
        modules = ["service", "tests/service"]
        go_responses = [workspace, json.dumps({"Use": [{"DiskPath": str(Path("service").resolve())}]})]
        with (
            patch.dict(os.environ, {"MODULES_JSON": json.dumps(modules), "GITHUB_OUTPUT": str(output)}),
            patch("subprocess.check_output", side_effect=go_responses),
            patch("subprocess.run") as run,
        ):
            run.return_value.returncode = 0
            assert scanner() == 0
            assert [
                (call.kwargs["cwd"], call.kwargs["env"]["GOWORK"]) for call in run.call_args_list
            ] == [("service", workspace)] * 2 + [("tests/service", "off")] * 2
        assert output.read_text().splitlines() == ["vuln_exit_code=0", "gosec_exit_code=0"]


if __name__ == "__main__":
    errs = collect_validation_errors()
    if errs:
        print("CI-for-CI Unit Tests FAILED:")
        for err in errs:
            print(" -", err)
        sys.exit(1)
    test_go_scanner_workspace_modes()
    print("All workflows, composite actions, and Zero-Override gates validated successfully (100% PASS).")

def test_embedded_python_heredocs_and_expressions():
    import ast, glob, re, textwrap
    yaml_files = sorted(glob.glob(".github/workflows/*.yml") + glob.glob("actions/**/action.yml", recursive=True))
    errors = []
    for yf in yaml_files:
        content = open(yf, encoding="utf-8").read()
        for lineno, line in enumerate(content.splitlines(), 1):
            for expr in re.findall(r"\$\{\{(.*?)\}\}", line):
                if ":-" in expr:
                    errors.append(f"{yf}:{lineno}: invalid bash ':-' inside GitHub expression: {expr.strip()}")
        for m in re.finditer(r"python3?\s+-\s+<<\s*'(\w+)'[^\n]*\n(.*?)\n\s*\1", content, re.DOTALL):
            tag, block = m.group(1), textwrap.dedent(m.group(2))
            try:
                ast.parse(block)
            except SyntaxError as exc:
                errors.append(f"{yf} (heredoc {tag}, line {exc.lineno}): {exc.msg}")
    assert not errors, "Embedded expression/Python syntax errors:\n" + "\n".join(errors)

def test_nextjs_reusable_workflows():
    import os, yaml
    expected = [
        ".github/workflows/reusable-nextjs-code-quality.yml",
        ".github/workflows/reusable-nextjs-isolated-tests.yml",
        ".github/workflows/reusable-nextjs-lighthouse.yml",
        ".github/workflows/reusable-nextjs-google-rich-results.yml",
    ]
    for path in expected:
        assert os.path.isfile(path), f"Missing Next.js reusable workflow: {path}"
        doc = yaml.safe_load(open(path, encoding="utf-8").read())
        triggers = doc.get("on") or doc.get(True) or {}
        assert "workflow_call" in triggers, f"{path} must expose workflow_call"
        jobs = doc.get("jobs", {})
        for forbidden_dup in ("semgrep", "gitleaks", "osv"):
            assert forbidden_dup not in jobs, f"{path} must not duplicate security-gate scanner '{forbidden_dup}'"


def test_docs_only_filter_and_7lang_parity_validator():
    mod = runpy.run_path("scripts/validate_docs_7lang_parity.py")
    is_docs_only_paths = mod["is_docs_only_paths"]
    validate_readme_header = mod["validate_readme_header"]
    validate_rtl_file = mod["validate_rtl_file"]
    extract_doc_rev = mod["extract_doc_rev"]

    assert is_docs_only_paths(["README.md", "GEMINI.md", "AGENTS.md", "docs/i18n/README.fa.md", "docs/tasks/MR-DOCS-01/README.md"]) is True
    assert is_docs_only_paths(["profile/README.md", "docs/i18n/README.ja.md"]) is True
    assert is_docs_only_paths(["README.md", "README.fa.md", "README.ar.md", "GEMINI.md", "docs/architecture/governance.md"]) is True
    assert is_docs_only_paths(["README.md", "src/index.ts"]) is False
    assert is_docs_only_paths(["README.md", "package.json"]) is False
    assert is_docs_only_paths(["README.md", "docs/config.json"]) is False
    assert is_docs_only_paths(["README.md", "docs/../src/app.ts"]) is False
    assert is_docs_only_paths(["README.md", ".github/workflows/metarang-core.yml"]) is False
    assert is_docs_only_paths([]) is False

    # Verify strict docs-only filter is synchronized in security-gate & auto-ci and Node-20 upload-artifact v4 / app-id are absent
    sec_wf = Path(".github/workflows/reusable-security-gate.yml").read_text(encoding="utf-8")
    auto_wf = Path(".github/workflows/reusable-auto-ci.yml").read_text(encoding="utf-8")
    assert r"README\.[A-Za-z0-9_-]+\.md" in sec_wf
    assert r"README\.[A-Za-z0-9_-]+\.md" in auto_wf
    assert "if: needs.detect-stack.outputs.is_docs_only != 'true'" in sec_wf
    for yf in sorted(glob.glob(".github/workflows/*.yml") + glob.glob("actions/**/action.yml", recursive=True)):
        raw_y = Path(yf).read_text(encoding="utf-8")
        assert "ea165f8d65b6e75b540449e92b4886f43607fa02" not in raw_y, f"Deprecated Node-20 upload-artifact v4 in {yf}"
        assert not re.search(r"(?m)^\s+app-id:", raw_y), f"Deprecated app-id input in {yf}"

    valid_header = """<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-20T20:00:00Z | abc1234 -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / test-repo" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Official Languages (7/7):** [English](https://github.com/WORLD-OF-METARANG/test-repo/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/test-repo/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/test-repo/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/test-repo/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/test-repo/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/test-repo/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/test-repo/blob/main/docs/i18n/README.ja.md)

> **Architectural Role (`devops-cybersecurity` · `REPO-001`):** Test repo description.
<!-- METARANG-7LANG-HEADER-END -->
"""
    assert validate_readme_header(valid_header, "README.md") == []
    assert extract_doc_rev(valid_header) == ("2026-12-20T20:00:00Z", "abc1234")

    unclosed = valid_header.replace("</div>", "")
    assert any("unclosed" in e for e in validate_readme_header(unclosed, "README.md"))

    assert validate_rtl_file('<div dir="rtl">سلام</div>', "docs/i18n/README.fa.md") == []
    assert validate_rtl_file("<div>سلام</div>", "docs/i18n/README.fa.md")


def test_post_merge_doc_sync_workflow_and_scripts():
    wf_path = ".github/workflows/reusable-post-merge-doc-sync.yml"
    assert os.path.isfile(wf_path), "Missing reusable-post-merge-doc-sync.yml"
    content = Path(wf_path).read_text(encoding="utf-8")
    assert "[skip-doc-sync]" in content, "reusable-post-merge-doc-sync.yml must guard against doc-sync loops"
    doc = yaml.safe_load(content)
    triggers = doc.get("on") or doc.get(True) or {}
    assert "workflow_call" in triggers

    sync_mod = runpy.run_path("scripts/post_merge_doc_sync.py")
    stamped = sync_mod["stamp_doc_rev"]("<!-- METARANG-7LANG-HEADER-START -->\nBody", "2026-12-20T20:00:00Z", "deadbeef")
    assert "METARANG-DOC-REV: 2026-12-20T20:00:00Z | deadbeef" in stamped
    updated = sync_mod["replace_bounded_section"](
        "A\n<!-- METARANG-AUTO-SECTION:RECENT_DELIVERIES:START -->\nold\n<!-- METARANG-AUTO-SECTION:RECENT_DELIVERIES:END -->\nB",
        "RECENT_DELIVERIES",
        "new-content",
    )
    assert "new-content" in updated and "old" not in updated


def test_zero_run_shell_injection_expressions():
    yaml_files = sorted(glob.glob(".github/workflows/*.yml") + glob.glob("actions/**/action.yml", recursive=True))
    violations = []
    for path in yaml_files:
        lines = Path(path).read_text(encoding="utf-8").splitlines()
        in_run = False
        run_indent = 0
        for idx, line in enumerate(lines, 1):
            stripped = line.lstrip()
            indent = len(line) - len(stripped)
            if re.match(r"^-?\s*run:\s*", stripped):
                in_run = True
                run_indent = indent
                if "${{" in line:
                    violations.append(f"{path}:{idx}: {stripped}")
                if not stripped.rstrip().endswith(("|", "|-", ">", ">-")):
                    in_run = False
            elif in_run:
                if stripped and indent <= run_indent:
                    in_run = False
                elif "${{" in line:
                    violations.append(f"{path}:{idx}: {stripped}")
    assert not violations, "Direct ${{ ... }} interpolation inside run: shell blocks detected:\n - " + "\n - ".join(violations)


def test_arbitration_quorum_gate_approve_and_veto():
    wf_path = ".github/workflows/reusable-arbitration-gate.yml"
    assert os.path.isfile(wf_path), "Missing reusable-arbitration-gate.yml"
    doc = yaml.safe_load(Path(wf_path).read_text(encoding="utf-8"))
    triggers = doc.get("on") or doc.get(True) or {}
    assert "workflow_call" in triggers
    assert "governance-arbitration-quorum" in doc.get("jobs", {})

    arb_mod = runpy.run_path("scripts/arbitration_quorum_gate.py")
    evaluate = arb_mod["evaluate_arbitration_quorum"]

    # Case 1: Clean 5-arbiter APPROVE
    clean = evaluate({
        "repo": "task-hub",
        "pr_title": "feat(governance): add arbitration council",
        "pr_body": "- Task-UID: `MR-ARBITRATION-GATE-AND-MEDIA-FIX-01`\n- Linked Issue: Refs WORLD-OF-METARANG/task-hub#120\n- Citizen-ID: `HM-2000001`",
        "is_bot": False,
        "files": [{"filename": "worker/src/arbitration-council.js", "status": "added", "additions": 120, "deletions": 0, "patch": "+export function run() {}"}],
        "concurrent_overlaps": [],
    })
    assert clean["verdict"] == "APPROVE"
    assert clean["approved_count"] == 5
    assert clean["veto_count"] == 0

    # Case 2: Single-arbiter VETO on test deletion + missing # ref typo
    vetoed = evaluate({
        "repo": "task-hub",
        "pr_title": "refactor(worker): drop test",
        "pr_body": "- Task-UID: `MR-ARBITRATION-GATE-AND-MEDIA-FIX-01`\n- Refs WORLD-OF-METARANG/task-hub120",
        "is_bot": False,
        "files": [{"filename": "worker/tests/kv-shield.test.mjs", "status": "removed", "additions": 0, "deletions": 80, "patch": ""}],
        "concurrent_overlaps": [],
    })
    assert vetoed["verdict"] == "VETO"
    assert "arbiter:audit-engine" in vetoed["veto_arbiters"]
    assert "arbiter:task-hub" in vetoed["veto_arbiters"]


def test_arbitration_bugfix_requires_regression_test():
    arb_mod = runpy.run_path("scripts/arbitration_quorum_gate.py")
    evaluate = arb_mod["evaluate_arbitration_quorum"]
    base_body = (
        "- Task-UID: `MR-MEDIA-DEDUP-AND-REGRESSION-GUARD-01`\n"
        "- Linked Issue: Refs WORLD-OF-METARANG/task-hub#124\n"
        "- Citizen-ID: `HM-2000001`"
    )

    # 1. Bugfix PR WITH regression test file -> APPROVE
    passing_bugfix = evaluate({
        "repo": "github-bale-router",
        "pr_title": "fix(media): deduplicate RPC and webhook discussion cards",
        "pr_body": base_body,
        "pr_head_ref": "fix/mr-media-dedup-regression-guard-01",
        "pr_labels": ["bug", "domain:devops"],
        "is_bot": False,
        "files": [
            {"filename": "worker.js", "status": "modified", "additions": 45, "deletions": 12, "patch": "+const lock = true;"},
            {"filename": "tests/router.test.mjs", "status": "modified", "additions": 60, "deletions": 0, "patch": "+it('dedups #144', () => {});"},
        ],
        "concurrent_overlaps": [],
    })
    assert passing_bugfix["verdict"] == "APPROVE"
    assert passing_bugfix["approved_count"] == 5

    # 2. Bugfix PR via `bug` label modifying runtime code WITHOUT test -> VETO by arbiter:audit-engine
    veto_by_label = evaluate({
        "repo": "task-hub",
        "pr_title": "chore(media): patch dedup key",
        "pr_body": base_body,
        "pr_head_ref": "chore/patch-dedup",
        "pr_labels": ["bug"],
        "is_bot": False,
        "files": [
            {"filename": "worker/src/staged-publication-queue.js", "status": "modified", "additions": 10, "deletions": 2, "patch": "+const x = 1;"},
        ],
        "concurrent_overlaps": [],
    })
    assert veto_by_label["verdict"] == "VETO"
    assert "arbiter:audit-engine" in veto_by_label["veto_arbiters"]

    # 3. Bugfix PR via `fix/` branch modifying Go/Solidity/TS runtime WITHOUT test -> VETO by arbiter:audit-engine
    veto_by_branch = evaluate({
        "repo": "core-microservices",
        "pr_title": "refactor(auth): adjust token check",
        "pr_body": base_body,
        "pr_head_ref": "fix/token-race",
        "pr_labels": [],
        "is_bot": False,
        "files": [
            {"filename": "internal/auth/handler.go", "status": "modified", "additions": 8, "deletions": 3, "patch": "+// fix"},
        ],
        "concurrent_overlaps": [],
    })
    assert veto_by_branch["verdict"] == "VETO"
    assert "arbiter:audit-engine" in veto_by_branch["veto_arbiters"]

    # 4. Bugfix PR via `fix(...)` title modifying Python runtime WITHOUT test -> VETO by arbiter:audit-engine
    veto_by_title = evaluate({
        "repo": "ci-actions",
        "pr_title": "fix(arbitration): tighten runtime guard",
        "pr_body": base_body,
        "pr_head_ref": "feat/misc",
        "pr_labels": [],
        "is_bot": False,
        "files": [
            {"filename": "scripts/validate_docs_7lang_parity.py", "status": "modified", "additions": 4, "deletions": 1, "patch": "+x = 1"},
        ],
        "concurrent_overlaps": [],
    })
    assert veto_by_title["verdict"] == "VETO"
    assert "arbiter:audit-engine" in veto_by_title["veto_arbiters"]

    # 5. Docs-only fix PR (no runtime code changed) -> APPROVE (no regression test required)
    docs_only_fix = evaluate({
        "repo": "task-hub",
        "pr_title": "fix(docs): correct typo in README",
        "pr_body": base_body,
        "pr_head_ref": "fix/readme-typo",
        "pr_labels": ["bug", "documentation"],
        "is_bot": False,
        "files": [
            {"filename": "README.md", "status": "modified", "additions": 2, "deletions": 2, "patch": "+fixed"},
        ],
        "concurrent_overlaps": [],
    })
    assert docs_only_fix["verdict"] == "APPROVE"
    assert docs_only_fix["approved_count"] == 5



