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
