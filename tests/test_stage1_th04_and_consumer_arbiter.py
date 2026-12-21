"""Regression tests for Stage 1 TH-04 Priority-Lease, Dependabot Binding & Cross-Repo Consumer Arbiters.

Task-UID: MR-STAGE1-CROSSREPO-ARBITER-TH04-AND-DOSSIER-LINKS
"""

from __future__ import annotations

import runpy


def test_th04_single_lease_holder_vs_queued_follower_no_symmetric_deadlock():
    arb = runpy.run_path("scripts/arbitration_quorum_gate.py")
    evaluate = arb["evaluate_arbitration_quorum"]

    # Scenario: PR #242 (human) vs PR #249 (Dependabot) vs PR #250 (Dependabot) all modifying services/auth-service/go.mod
    human_pr = {
        "repo": "core-microservices",
        "pr_number": 242,
        "pr_title": "fix(auth): allow multiple OAuth return URLs",
        "pr_body": "- Task-UID: `MR-FIX-AUTH-01`\n- Refs WORLD-OF-METARANG/task-hub#139",
        "pr_author": "hosseinqadiri",
        "pr_labels": ["bug", "tier:L3-advanced"],
        "is_bot": False,
        "files": [
            {"filename": "services/auth-service/go.mod", "status": "modified", "additions": 2, "deletions": 1, "patch": "+require x v1.2"},
            {"filename": "services/auth-service/auth_test.go", "status": "modified", "additions": 10, "deletions": 0, "patch": "+func TestOAuth(t *testing.T) {}"},
        ],
        "concurrent_overlaps": [
            {
                "pr_number": 249,
                "title": "chore(deps): bump golang.org/x/crypto",
                "author": "dependabot[bot]",
                "is_bot": True,
                "is_dependabot": True,
                "files": ["services/auth-service/go.mod"],
            },
            {
                "pr_number": 250,
                "title": "chore(deps): bump grpc",
                "author": "dependabot[bot]",
                "is_bot": True,
                "is_dependabot": True,
                "files": ["services/auth-service/go.mod"],
            },
        ],
    }

    res_human = evaluate(human_pr)
    assert res_human["verdict"] == "APPROVE", f"Lease-holder must NOT be deadlocked: {res_human}"
    assert res_human["th04_lease"]["status"] == "LEASE_HOLDER"
    assert res_human["th04_lease"]["lease_holder_pr"] == 242

    # Dependabot PR #249 loses to human PR #242 -> TH-04-QUEUED
    dep_249 = {
        "repo": "core-microservices",
        "pr_number": 249,
        "pr_title": "chore(deps): bump golang.org/x/crypto",
        "pr_body": "Bumps golang.org/x/crypto",
        "pr_author": "dependabot[bot]",
        "pr_head_ref": "dependabot/go_modules/services/auth-service/crypto",
        "is_bot": True,
        "is_dependabot": True,
        "files": [{"filename": "services/auth-service/go.mod", "status": "modified", "additions": 1, "deletions": 1, "patch": ""}],
        "concurrent_overlaps": [
            {
                "pr_number": 242,
                "title": "fix(auth): allow multiple OAuth return URLs",
                "body": "- Task-UID: `MR-FIX-AUTH-01`\n- Refs WORLD-OF-METARANG/task-hub#139",
                "author": "hosseinqadiri",
                "is_bot": False,
                "files": ["services/auth-service/go.mod"],
            },
            {
                "pr_number": 250,
                "title": "chore(deps): bump grpc",
                "author": "dependabot[bot]",
                "is_bot": True,
                "is_dependabot": True,
                "files": ["services/auth-service/go.mod"],
            },
        ],
    }
    res_dep_249 = evaluate(dep_249)
    assert res_dep_249["verdict"] == "VETO"
    assert res_dep_249["th04_lease"]["status"] == "QUEUED_BEHIND_LEASE_HOLDER"
    assert res_dep_249["th04_lease"]["lease_holder_pr"] == 242
    assert res_dep_249["auto_bound_maint_uid"] == "MR-MAINT-DEPS-CORE-MICROSERVICES"
    assert "arbiter:task-hub" in res_dep_249["veto_arbiters"]
    assert any("TH-04-QUEUED" in r for v in res_dep_249["votes"] if v["arbiter"] == "arbiter:task-hub" for r in v["reasons"])


def test_th04_pr24_stale_staging_overlap_superseded_by_security_fix():
    arb = runpy.run_path("scripts/arbitration_quorum_gate.py")
    evaluate = arb["evaluate_arbitration_quorum"]

    # PR #33 (MR-FIX security CI fix) vs stale PR #24 (`Promote staging to main`) overlapping metarang-core.yml
    res = evaluate({
        "repo": "sso-web",
        "pr_number": 33,
        "pr_title": "fix(ci): harden metarang-core.yml secret syntax (MR-FIX-SSOWEB-SEC-SW-05)",
        "pr_body": "- Task-UID: `MR-FIX-SSOWEB-SEC-SW-05`\n- Closes WORLD-OF-METARANG/sso-web#32\n- Citizen-ID: `HM-2000001`",
        "pr_author": "hosseinqadiri",
        "pr_labels": ["tier:L4-architect"],
        "is_bot": False,
        "files": [{"filename": ".github/workflows/metarang-core.yml", "status": "modified", "additions": 5, "deletions": 2, "patch": "+    needs: [governance, security-gate]"}],
        "concurrent_overlaps": [
            {
                "pr_number": 24,
                "title": "Promote staging to main",
                "body": "",
                "author": "hosseinqadiri",
                "is_bot": False,
                "files": [".github/workflows/metarang-core.yml"],
            }
        ],
    })
    assert res["verdict"] == "APPROVE"
    assert len(res["th04_lease"]["superseded_prs"]) == 1
    assert res["th04_lease"]["superseded_prs"][0]["pr_number"] == 24
    assert res["th04_lease"]["superseded_prs"][0]["reason"] == "SUPERSEDED_STALE_WORKFLOW_PR"


def test_dependabot_auto_bound_to_maint_tracker_and_isolated_approves():
    arb = runpy.run_path("scripts/arbitration_quorum_gate.py")
    evaluate = arb["evaluate_arbitration_quorum"]

    res = evaluate({
        "repo": "core-microservices",
        "pr_number": 252,
        "pr_title": "chore(deps): bump google.golang.org/grpc from 1.83.2 to 1.86.0 in /services/features-service",
        "pr_body": "Bumps google.golang.org/grpc",
        "pr_author": "dependabot[bot]",
        "pr_head_ref": "dependabot/go_modules/services/features-service/grpc",
        "is_bot": True,
        "is_dependabot": True,
        "files": [{"filename": "services/features-service/go.mod", "status": "modified", "additions": 1, "deletions": 1, "patch": ""}],
        "concurrent_overlaps": [],
    })
    assert res["verdict"] == "APPROVE"
    assert res["auto_bound_maint_uid"] == "MR-MAINT-DEPS-CORE-MICROSERVICES"
    assert res["task_uid"] == "MR-MAINT-DEPS-CORE-MICROSERVICES"


def test_cross_repo_consumer_arbiter_veto_and_lockstep_ready():
    arb = runpy.run_path("scripts/arbitration_quorum_gate.py")
    evaluate = arb["evaluate_arbitration_quorum"]

    breaking_ctx = {
        "repo": "core-microservices",
        "pr_number": 265,
        "pr_title": "fix(api): rename citizen profile endpoint and DTO field",
        "pr_body": "- Task-UID: `MR-FIX-API-265`\n- Refs WORLD-OF-METARANG/task-hub#139\n- Citizen-ID: `HM-2000001`",
        "pr_author": "hosseinqadiri",
        "is_bot": False,
        "impacted_consumers": ["web-nextjs", "app-reactjs"],
        "files": [
            {
                "filename": "services/citizen-service/routes/profile.go",
                "status": "modified",
                "additions": 3,
                "deletions": 3,
                "patch": (
                    '-r.GET("/api/v1/citizens/profile", h.GetProfile)\n'
                    '+r.GET("/api/v2/citizens/me", h.GetProfile)\n'
                    '-  FullName string `json:"full_name"`\n'
                    '+  DisplayName string `json:"display_name"`\n'
                ),
            },
            {
                "filename": "services/citizen-service/routes/profile_test.go",
                "status": "modified",
                "additions": 8,
                "deletions": 2,
                "patch": "+func TestGetProfile(t *testing.T) {}",
            },
        ],
        "concurrent_overlaps": [],
    }

    # 1. Without companion PRs -> VETO by arbiter:consumer:web-nextjs & arbiter:consumer:app-reactjs
    vetoed = evaluate(breaking_ctx)
    assert vetoed["verdict"] == "VETO"
    assert vetoed["lockstep_status"] == "LOCKSTEP_BLOCKED"
    assert vetoed["lockstep_group_uid"] == "LOCKSTEP-COREMICROSERVICES-PR265"
    assert "arbiter:consumer:web-nextjs" in vetoed["veto_arbiters"]
    assert "arbiter:consumer:app-reactjs" in vetoed["veto_arbiters"]
    assert len(vetoed["required_sync_issues"]) == 2
    assert vetoed["required_sync_issues"][0]["sync_task_uid"] == "MR-SYNC-COREMICROSERVICES-TO-WEBNEXTJS-PR265"

    # 2. Once companion PRs in web-nextjs and app-reactjs are green -> LOCKSTEP_READY APPROVE!
    ready_ctx = {
        **breaking_ctx,
        "companion_prs": {
            "web-nextjs": {"pr_number": 270, "ci_passed": True, "contract_health_passed": True},
            "app-reactjs": {"pr_number": 215, "ci_passed": True, "contract_health_passed": True},
        },
    }
    approved = evaluate(ready_ctx)
    assert approved["verdict"] == "APPROVE", f"Expected LOCKSTEP_READY approval: {approved}"
    assert approved["lockstep_status"] == "LOCKSTEP_READY"
    assert approved["approved_count"] == 7  # 5 control-plane + 2 consumer arbiters
    assert approved["veto_count"] == 0
