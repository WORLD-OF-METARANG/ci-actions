from __future__ import annotations

import json
from pathlib import Path
import re
import runpy
import yaml


def _extract_gitleaks_allowlist_paths(raw_toml: str) -> list[str]:
    try:
        import tomllib  # type: ignore[import-not-found]
        cfg = tomllib.loads(raw_toml)
        return [str(p) for p in cfg.get("allowlist", {}).get("paths", [])]
    except ModuleNotFoundError:
        m = re.search(r"\[allowlist\].*?paths\s*=\s*\[(.*?)\]", raw_toml, re.DOTALL)
        if not m:
            return []
        return [ln.strip().strip(",'\"") for ln in m.group(1).splitlines() if ln.strip() and not ln.strip().startswith("#")]


def test_sec_ci_01_gitleaks_sha256_verified():
    raw = Path("actions/scan-secrets/action.yml").read_text(encoding="utf-8")
    doc = yaml.safe_load(raw)
    assert isinstance(doc, dict) and doc.get("name")
    assert re.search(r"[0-9a-f]{64}", raw), "Missing pinned 64-hex SHA-256 digest for gitleaks tarball"
    assert "sha256sum -c" in raw, "Missing sha256sum -c verification before extracting gitleaks"


def test_sec_ci_02_gitleaks_no_workflows_or_docs_blindspot():
    raw_toml = Path("configs/gitleaks.toml").read_text(encoding="utf-8")
    allow_paths = _extract_gitleaks_allowlist_paths(raw_toml)
    joined = " ".join(allow_paths)
    assert ".github/workflows" not in joined, f"Workflow blind spot still present: {allow_paths}"
    assert not any(re.search(r"(^|\^)/?docs(/|$)", p) for p in allow_paths), (
        f"Docs blind spot still present: {allow_paths}"
    )


def test_sec_ci_03_semgrep_unpinned_external_action_is_error():
    cfg = yaml.safe_load(Path("configs/semgrep-custom-rules.yml").read_text(encoding="utf-8"))
    rules = {r["id"]: r for r in cfg.get("rules", []) if isinstance(r, dict) and "id" in r}
    target = rules.get("metarang-github-actions-unpinned-external-action")
    assert target is not None, "Missing rule metarang-github-actions-unpinned-external-action"
    assert target.get("severity") == "ERROR", f"Expected ERROR severity, got {target.get('severity')}"


def test_sec_ci_04_metarang_core_least_privilege():
    doc = yaml.safe_load(Path(".github/workflows/metarang-core.yml").read_text(encoding="utf-8"))
    assert doc.get("permissions") == {}, "Top-level permissions in metarang-core.yml must be default-deny {}"
    jobs = doc.get("jobs", {})
    assert jobs, "metarang-core.yml must define jobs"
    for job_id, job_cfg in jobs.items():
        perms = job_cfg.get("permissions")
        assert isinstance(perms, dict) and perms, f"Job {job_id} missing explicit least-privilege permissions"


def test_sec_ci_05_gate_status_active_repo_count():
    gate_cfg = json.loads(Path("configs/gate-status.json").read_text(encoding="utf-8"))
    count = gate_cfg.get("total_enforced_repositories")
    assert isinstance(count, int) and count >= 40, f"Stale total_enforced_repositories: {count}"
    repos_list = gate_cfg.get("enforced_repositories")
    if isinstance(repos_list, list):
        assert len(repos_list) == count


def test_q196_floating_v2_sync_on_main_and_parity_helper():
    wf_raw = Path(".github/workflows/ci-and-floating-tag.yml").read_text(encoding="utf-8")
    doc = yaml.safe_load(wf_raw)
    triggers = doc.get("on") or doc.get(True) or {}
    push_branches = (triggers.get("push") or {}).get("branches") or []
    assert "main" in push_branches, "ci-and-floating-tag.yml must trigger on push to main"
    assert "workflow_dispatch" in triggers, "ci-and-floating-tag.yml must expose workflow_dispatch"
    assert "verify_v2_tag_parity.py" in wf_raw

    mod = runpy.run_path("scripts/verify_v2_tag_parity.py")
    resolve = mod["resolve_remote_tag_sha"]
    sha_tag_obj = "a" * 40
    sha_commit = "b" * 40
    sample = f"{sha_tag_obj}\trefs/tags/v2\n{sha_commit}\trefs/tags/v2^{{}}\n"
    assert resolve(sample, "v2") == sha_commit
    assert resolve(f"{sha_commit}\trefs/tags/v2\n", "v2") == sha_commit
    assert resolve("", "v2") is None
