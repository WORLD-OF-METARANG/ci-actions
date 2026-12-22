"""Step 4C unit tests: zero-silent GH006 fallback, Dependabot governance, TH-04 zombie release, and exact-hash canonical caller sync."""

from datetime import datetime, timezone
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parent.parent


def test_post_merge_doc_sync_eliminates_silent_gh006_swallow_and_is_idempotent(tmp_path: Path):
    wf = (ROOT / ".github" / "workflows" / "reusable-post-merge-doc-sync.yml").read_text(encoding="utf-8")
    assert "Skipped direct push to protected branch" not in wf
    assert "chore/auto-post-merge-doc-sync" in wf
    assert "pull-requests: write" in wf
    assert "client-id: ${{ secrets.GOVERNANCE_APP_ID }}" in wf
    assert "gh pr create" in wf
    import re as _re
    for wf_file in sorted((ROOT / ".github" / "workflows").glob("*.yml")):
        for idx, line in enumerate(wf_file.read_text(encoding="utf-8").splitlines(), 1):
            stripped = line.strip()
            if stripped.startswith("if:") and _re.search(r"(?<![A-Za-z0-9_])secrets\.", stripped):
                raise AssertionError(f"GitHub Actions forbids secrets.* in if: condition ({wf_file.name}:{idx})")

    sync_mod = runpy.run_path(str(ROOT / "scripts" / "post_merge_doc_sync.py"))
    sync_repo_docs = sync_mod["sync_repo_docs"]

    readme = tmp_path / "README.md"
    readme.write_text(
        "<!-- METARANG-7LANG-HEADER-START -->\n"
        "<!-- METARANG-DOC-REV: 2026-12-22T12:00:00Z | abc123456789 -->\n"
        "# Repo\n",
        encoding="utf-8",
    )
    res = sync_repo_docs(tmp_path, "deadbeefcafe1234", iso_utc="2026-12-22T13:00:00Z")
    assert res["updated_files"] == [], "Pre-merged README with DOC-REV and unchanged auto-sections must produce 0 diff"


def test_verified_dependabot_policy_and_pr_governance_wiring():
    wf = (ROOT / ".github" / "workflows" / "reusable-pr-governance.yml").read_text(encoding="utf-8")
    assert "49699333" in wf
    assert "dependabot[bot]" in wf
    assert "MR-MAINT-DEPS-" in wf

    pol = runpy.run_path(str(ROOT / "scripts" / "dependabot_policy.py"))
    is_dep = pol["is_verified_dependabot_actor"]
    eval_scope = pol["evaluate_dependabot_manifest_scope"]

    assert is_dep(login="dependabot[bot]", user_id=49699333, user_type="Bot") is True
    assert is_dep(actor="dependabot[bot]", user_id=49699333, user_type="Bot") is True
    assert is_dep(login="spoof-user", actor="spoof-user", user_id=12345, user_type="User") is False

    ok, disallowed = eval_scope(["package.json", "package-lock.json", "services/api/go.mod", "services/api/go.sum"])
    assert ok is True and disallowed == []

    ok_bad, disallowed_bad = eval_scope(["package.json", "src/auth/login.ts"])
    assert ok_bad is False and disallowed_bad == ["src/auth/login.ts"]


def test_th04_stale_failing_or_superseded_dependabot_never_blocks_newer_prs():
    arb = runpy.run_path(str(ROOT / "scripts" / "arbitration_quorum_gate.py"))
    resolve_lease = arb["resolve_th04_priority_lease"]
    is_stale_or_failing = arb["is_dependabot_lease_stale_or_failing"]

    now = datetime(2026, 12, 22, 12, 0, 0, tzinfo=timezone.utc)
    newer_dep = {
        "pr_number": 66,
        "title": "build(deps): bump vitest from 2.1.0 to 2.1.9",
        "author": "dependabot[bot]",
        "head_ref": "dependabot/npm_and_yarn/vitest-2.1.9",
        "base_ref": "main",
        "is_bot": True,
        "is_dependabot": True,
    }
    failing_zombie = {
        "pr_number": 37,
        "title": "build(deps): bump mocha from 10.0.0 to 10.7.0",
        "author": "dependabot[bot]",
        "head_ref": "dependabot/npm_and_yarn/mocha-10.7.0",
        "base_ref": "main",
        "ci_failing": True,
        "updated_at": "2026-12-22T10:00:00Z",
        "files": ["package-lock.json"],
    }
    stale_zombie = {
        "pr_number": 38,
        "title": "build(deps): bump eslint from 8.0.0 to 8.57.0",
        "author": "dependabot[bot]",
        "head_ref": "dependabot/npm_and_yarn/eslint-8.57.0",
        "base_ref": "main",
        "ci_failing": False,
        "updated_at": "2026-12-01T10:00:00Z",
        "files": ["package-lock.json"],
    }
    superseded_same_pkg = {
        "pr_number": 40,
        "title": "build(deps): bump vitest from 2.1.0 to 2.1.8",
        "author": "dependabot[bot]",
        "head_ref": "dependabot/npm_and_yarn/vitest-2.1.9",
        "base_ref": "main",
        "ci_failing": False,
        "updated_at": "2026-12-22T11:30:00Z",
        "files": ["package-lock.json"],
    }

    assert is_stale_or_failing(failing_zombie, now_utc=now) is True
    assert is_stale_or_failing(stale_zombie, now_utc=now) is True
    assert is_stale_or_failing(superseded_same_pkg, now_utc=now) is False

    res = resolve_lease(newer_dep, [failing_zombie, stale_zombie, superseded_same_pkg], now_utc=now)
    assert res["status"] == "ISOLATED"
    assert res["active_blockers"] == []
    assert len(res["released_dependabot_leases"]) == 2
    assert len(res["superseded_prs"]) == 1
    assert res["superseded_prs"][0]["reason"] == "SUPERSEDED_DEPENDABOT_PR"


def test_exact_hash_canonical_caller_sync_allowance(tmp_path: Path):
    mod = runpy.run_path(str(ROOT / "scripts" / "verify_canonical_caller_sync.py"))
    verify = mod["is_exact_canonical_caller_sync"]

    canonical = ROOT / ".github" / "workflows" / "metarang-core.yml"
    target = tmp_path / ".github" / "workflows" / "metarang-core.yml"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(canonical.read_bytes())

    ok, reason = verify([".github/workflows/metarang-core.yml"], target, canonical)
    assert ok is True and reason.startswith("sha256_exact_match:")

    # Extra file must fail strict exact-hash allowance
    ok_extra, _ = verify([".github/workflows/metarang-core.yml", "src/app.ts"], target, canonical)
    assert ok_extra is False

    # 1-byte tamper in metarang-core.yml must fail strict SHA-256 verification
    target.write_bytes(canonical.read_bytes() + b"\n")
    ok_tampered, reason_tampered = verify([".github/workflows/metarang-core.yml"], target, canonical)
    assert ok_tampered is False and reason_tampered.startswith("sha256_mismatch:")

    sec_wf = (ROOT / ".github" / "workflows" / "reusable-security-gate.yml").read_text(encoding="utf-8")
    auto_wf = (ROOT / ".github" / "workflows" / "reusable-auto-ci.yml").read_text(encoding="utf-8")
    assert "is_canonical_caller_sync" in sec_wf
    assert "is_canonical_caller_sync" in auto_wf
    assert "verify_canonical_caller_sync.py" in sec_wf
    assert "verify_canonical_caller_sync.py" in auto_wf
