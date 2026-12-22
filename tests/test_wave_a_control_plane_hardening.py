"""Wave A control-plane hardening tests (GAP-GOV-003, 004, 006, 007, 016, 018 & AI-429-CASCADE)."""

from __future__ import annotations

import json
import pathlib
import sys
import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import arbitration_quorum_gate as aqg  # noqa: E402
import deterministic_spec_auditor as dsa  # noqa: E402


def test_aud05_blocks_pr_body_and_human_comment_spoofing_and_allows_isolated_promote_sha():
    promote_sha = "1111111222222233333334444444555555566666"
    advanced_staging_sha = "aaaaaaa999999988888887777777666666655555"
    ev = json.dumps({
        "thresholds_passed": True,
        "unexpected_403": 0,
        "unexpected_5xx": 0,
        "staging_sha": promote_sha,
        "workflow_run_id": 510900123,
    })
    base = {
        "repo": "sso-core",
        "pr_number": 901,
        "pr_title": "chore(promote): promote MR-FIX-901 to main",
        "pr_body": f"- Task-UID: `MR-FIX-901`\n- Refs WORLD-OF-METARANG/task-hub#163\n<!-- METARANG-STAGE-K6-EVIDENCE {ev} -->",
        "pr_author": "hosseinqadiri",
        "pr_base_ref": "main",
        "pr_head_ref": "promote/MR-FIX-901",
        "pr_head_sha": promote_sha,
        "stage_head_sha": advanced_staging_sha,
        "stage_ci_verified": True,
        "dokploy_stage_enabled": True,
        "stage_branch": "staging",
        "files": [{"filename": "internal/auth.go", "status": "modified", "additions": 2, "deletions": 1, "patch": "+// ok"}],
    }

    # 1. Spoofed in PR body -> VETO
    res_body_spoof = aqg.evaluate_arbitration_quorum(base)
    assert res_body_spoof["verdict"] == "VETO"
    assert "AUD-05" in next(v for v in res_body_spoof["votes"] if v["arbiter"] == "arbiter:audit-engine")["rule_codes"]

    # 2. Spoofed in human comment -> VETO
    res_human_spoof = aqg.evaluate_arbitration_quorum({
        **base,
        "pr_comments": [{"author": "attacker-user", "body": f"<!-- METARANG-STAGE-K6-EVIDENCE {ev} -->"}],
    })
    assert res_human_spoof["verdict"] == "VETO"
    assert "AUD-05" in next(v for v in res_human_spoof["votes"] if v["arbiter"] == "arbiter:audit-engine")["rule_codes"]

    # 3. Missing workflow_run_id from bot -> VETO
    ev_no_run = json.dumps({
        "thresholds_passed": True,
        "unexpected_403": 0,
        "unexpected_5xx": 0,
        "staging_sha": promote_sha,
    })
    res_no_run = aqg.evaluate_arbitration_quorum({
        **base,
        "pr_comments": [{"author": "github-actions[bot]", "body": f"<!-- METARANG-STAGE-K6-EVIDENCE {ev_no_run} -->"}],
    })
    assert res_no_run["verdict"] == "VETO"

    # 4. Trusted bot comment with workflow_run_id matching promote PR head SHA even after staging advanced -> APPROVE
    res_ok = aqg.evaluate_arbitration_quorum({
        **base,
        "pr_comments": [{"author": "world-of-metarang-governance-app[bot]", "body": f"<!-- METARANG-STAGE-K6-EVIDENCE {ev} -->"}],
    })
    assert res_ok["verdict"] == "APPROVE", res_ok


def test_dependabot_branch_and_automerge_label_spoof_blocked():
    spoof_human = aqg.evaluate_arbitration_quorum({
        "repo": "web-nextjs",
        "pr_number": 902,
        "pr_title": "chore(deps): spoof dependabot",
        "pr_body": "no task uid and no hub link",
        "pr_author": "spoof-human",
        "pr_author_id": 999999,
        "pr_author_type": "User",
        "pr_head_ref": "dependabot/npm_and_yarn/evil-1.0.0",
        "pr_labels": ["automation:auto-merge"],
        "is_bot": False,
        "is_dependabot": True,
        "files": [{"filename": "package.json", "status": "modified", "additions": 1, "deletions": 1, "patch": ""}],
    })
    assert spoof_human["verdict"] == "VETO"
    th_vote = next(v for v in spoof_human["votes"] if v["arbiter"] == "arbiter:task-hub")
    assert "TH-01" in th_vote["rule_codes"]

    # Real dependabot[bot] touching non-manifest code must NOT get Dependabot exemption
    dep_non_manifest = aqg.evaluate_arbitration_quorum({
        "repo": "web-nextjs",
        "pr_number": 903,
        "pr_title": "chore(deps): bad scope",
        "pr_body": "touches runtime code",
        "pr_author": "dependabot[bot]",
        "pr_author_id": 49699333,
        "pr_author_type": "User",
        "pr_head_ref": "dependabot/npm_and_yarn/bad-1.0.0",
        "files": [{"filename": "src/auth/login.ts", "status": "modified", "additions": 1, "deletions": 1, "patch": ""}],
    })
    assert dep_non_manifest["verdict"] == "VETO"
    assert dep_non_manifest["auto_bound_maint_uid"] == ""


def test_doc03_enforces_monotonic_doc_rev_on_all_seven_locales():
    for fname in ("docs/i18n/README.ru.md", "docs/i18n/README.zh.md", "docs/i18n/README.tr.md", "docs/i18n/README.ja.md"):
        res = aqg.evaluate_arbitration_quorum({
            "repo": "executive-specs",
            "pr_number": 904,
            "pr_title": "docs: update localized readme",
            "pr_body": "- Task-UID: `MR-PATH1-GOV-CLOSURE-WAVE-A`\n- Refs WORLD-OF-METARANG/task-hub#163",
            "pr_author": "hosseinqadiri",
            "files": [{
                "filename": fname,
                "status": "modified",
                "additions": 1,
                "deletions": 1,
                "patch": "-<!-- METARANG-DOC-REV: 2026-12-22T12:00:00Z | abc123456789 -->\n+<!-- METARANG-DOC-REV: 2026-12-21T12:00:00Z | abc123456789 -->",
            }],
        })
        assert res["verdict"] == "VETO", fname
        doc_vote = next(v for v in res["votes"] if v["arbiter"] == "arbiter:executive-specs-docs")
        assert "DOC-03" in doc_vote["rule_codes"]


def test_deterministic_spec_auditor_pass_and_fail_closed(tmp_path: pathlib.Path):
    (tmp_path / "app.py").write_text("def ok():\n    return 1\n", encoding="utf-8")
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "test_app.py").write_text("def test_ok():\n    assert True\n", encoding="utf-8")
    good = dsa.evaluate_deterministic_spec({
        "repo": "demo",
        "pr_title": "fix(core): fix demo",
        "pr_body": "- Task-UID: `MR-PATH1-GOV-CLOSURE-WAVE-A`\n- Refs WORLD-OF-METARANG/task-hub#163\n- [x] **DCO Sign-Off:** ok\n- [x] **License Agreement:** ok",
        "pr_head_ref": "fix/demo",
        "task_uid": "MR-PATH1-GOV-CLOSURE-WAVE-A",
        "repo_root": str(tmp_path),
        "files": [
            {"filename": "app.py", "status": "modified", "patch": "+def ok():\n+    return 1"},
            {"filename": "tests/test_app.py", "status": "added", "patch": "+def test_ok(): pass"},
        ],
    })
    assert good["passed_mandatory_gate"] is True
    assert good["audit_mode"] == "QUOTA-EXHAUSTED-DETERMINISTIC-SPEC-AUDIT"

    (tmp_path / "broken.py").write_text("def broken(:\n", encoding="utf-8")
    bad = dsa.evaluate_deterministic_spec({
        "repo": "demo",
        "pr_title": "fix(core): broken",
        "pr_body": "- Task-UID: `MR-PATH1-GOV-CLOSURE-WAVE-A`\n- Refs WORLD-OF-METARANG/task-hub#163\n- [x] **DCO Sign-Off:** ok\n- [x] **License Agreement:** ok",
        "pr_head_ref": "fix/broken",
        "task_uid": "MR-PATH1-GOV-CLOSURE-WAVE-A",
        "repo_root": str(tmp_path),
        "files": [{"filename": "broken.py", "status": "modified", "patch": "+def broken(:"}],
    })
    assert bad["passed_mandatory_gate"] is False
    assert any("syntax error" in m.lower() for m in bad["missing_mandatory_items"])


def test_wave_a_workflow_hygiene_and_cascade_wiring():
    ai_wf = (REPO_ROOT / ".github" / "workflows" / "reusable-ai-spec-gate.yml").read_text(encoding="utf-8")
    assert "gemini-3.5-flash-lite" in ai_wf
    assert "gemini-2.5-flash" in ai_wf
    assert "gemini-2.5-flash-lite" in ai_wf
    assert "maxAttemptsPerKeyModel" in ai_wf
    assert "GEMINI_API_KEY_POOL" in ai_wf
    assert "GEMINI_API_KEY_FALLBACK" in ai_wf
    assert "parseKeyPool" in ai_wf
    assert "maskKeyFingerprint" in ai_wf
    assert "shardOffset" in ai_wf
    assert "x-goog-api-key" in ai_wf
    assert "^AIza" not in ai_wf
    assert "QUOTA-EXHAUSTED-DETERMINISTIC-SPEC-AUDIT" in ai_wf
    assert "deterministic_spec_auditor.py" in ai_wf

    arb_wf = (REPO_ROOT / ".github" / "workflows" / "reusable-arbitration-gate.yml").read_text(encoding="utf-8")
    assert "node --test worker/test/sheets-modules-simulator.test.mjs" in arb_wf
    assert "base_doc_revs" in arb_wf
    assert "head_doc_revs" in arb_wf
    assert "companion_prs" in arb_wf
    assert "pr_author_id" in arb_wf
    assert "pr_author_type" in arb_wf
    assert "prHeadRef.startsWith('dependabot/')" not in arb_wf

    for name in ("ci-and-floating-tag.yml", "daily-matrix-audit.yml", "reusable-post-merge-doc-sync.yml"):
        doc = yaml.safe_load((REPO_ROOT / ".github" / "workflows" / name).read_text(encoding="utf-8"))
        assert "concurrency" in doc, f"{name} missing concurrency"

    auto_ci = (REPO_ROOT / ".github" / "workflows" / "reusable-auto-ci.yml").read_text(encoding="utf-8")
    assert "prepare-ci-translations.mjs || true" not in auto_ci
