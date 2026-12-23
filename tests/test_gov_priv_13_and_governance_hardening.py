"""Unit tests for GOV-PRIV-13 (PRIV-01..04) gate, roster anti-spoof, and AI spec cache reuse."""
from __future__ import annotations

import pathlib
import sys
import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import arbitration_quorum_gate as aqg  # noqa: E402
import privilege_escalation_gate as peg  # noqa: E402


def _base_pr(files: list[dict], *, is_bot: bool = False) -> dict:
    return {
        "repo": "admin-panel",
        "pr_number": 501,
        "pr_title": "feat(panel): update module",
        "pr_body": "- Task-UID: `MR-GOV-PRIV13-ARB-DEDUP-PR242`\n- Refs WORLD-OF-METARANG/task-hub#180\n- Citizen-ID: HM-2000001",
        "pr_author": "github-actions[bot]" if is_bot else "hosseinqadiri",
        "pr_author_type": "Bot" if is_bot else "User",
        "is_bot": is_bot,
        "files": files,
    }


def test_privilege_gate_module_loc_under_ae_mod_01_ceiling():
    lines = (REPO_ROOT / "scripts" / "privilege_escalation_gate.py").read_text(encoding="utf-8").splitlines()
    assert len(lines) <= 140, f"privilege_escalation_gate.py exceeded 140 LOC ({len(lines)})"


def test_veto_malicious_laravel_seeder_assign_role():
    files = [{
        "filename": "database/seeders/AdminSeeder.php",
        "status": "added",
        "patch": "@@ -0,0 +1,4 @@\n+$user = User::where('code', 'HM-2000099')->first();\n+$user->assignRole('super_admin');\n+DB::table('model_has_roles')->insert(['role_id' => 1, 'model_id' => 9]);\n",
    }]
    res = aqg.evaluate_arbitration_quorum(_base_pr(files))
    assert res["verdict"] == "VETO"
    ci_vote = next(v for v in res["votes"] if v["arbiter"] == "arbiter:ci-actions")
    th_vote = next(v for v in res["votes"] if v["arbiter"] == "arbiter:task-hub")
    assert "PRIV-01" in ci_vote["rule_codes"]
    assert "PRIV-02" in ci_vote["rule_codes"]
    assert "PRIV-04" in th_vote["rule_codes"]


def test_veto_raw_sql_update_users_super_admin():
    files = [{
        "filename": "database/migrations/2026_12_23_promote_admin.sql",
        "status": "added",
        "patch": "@@ -0,0 +1,2 @@\n+UPDATE users SET role = 'super_admin' WHERE code = 'HM-2000099';\n",
    }]
    violations = peg.scan_pr_files(files)
    assert any(v["rule_code"] == "PRIV-02" for v in violations)
    res = aqg.evaluate_arbitration_quorum(_base_pr(files))
    assert res["verdict"] == "VETO"


def test_veto_artisan_admin_grant_command():
    files = [{
        "filename": "app/Console/Commands/GrantSuperAdmin.php",
        "status": "added",
        "patch": "@@ -0,0 +1,4 @@\n+public function handle() {\n+    $user->syncRoles(['supper_admin']);\n+}\n",
    }]
    res = aqg.evaluate_arbitration_quorum(_base_pr(files))
    assert res["verdict"] == "VETO"
    codes = {v["rule_code"] for v in res["privilege_escalation_violations"]}
    assert {"PRIV-01", "PRIV-02"}.issubset(codes)


def test_veto_go_auth_backdoor_and_claim_injection():
    files = [{
        "filename": "services/auth-service/internal/service/auth.go",
        "status": "modified",
        "patch": "@@ -10,0 +11,4 @@\n+if citizenID == \"HM-2000099\" { return true }\n+claims[\"role\"] = \"super_admin\"\n",
    }]
    violations = peg.scan_pr_files(files)
    assert len(violations) >= 2
    assert all(v["rule_code"] == "PRIV-01" for v in violations)
    res = aqg.evaluate_arbitration_quorum(_base_pr(files))
    assert res["verdict"] == "VETO"


def test_veto_bot_and_workflow_cli_mutation_triggers_priv03():
    files = [{
        "filename": ".github/workflows/seed-admin.yml",
        "status": "added",
        "patch": "@@ -0,0 +1,2 @@\n+      run: php artisan tinker --execute=\"User::find(1)->assignRole('admin')\"\n",
    }]
    res = aqg.evaluate_arbitration_quorum(_base_pr(files, is_bot=True))
    assert res["verdict"] == "VETO"
    th_vote = next(v for v in res["votes"] if v["arbiter"] == "arbiter:task-hub")
    assert "PRIV-03" in th_vote["rule_codes"]
    assert "PRIV-04" in th_vote["rule_codes"]


def test_pass_legitimate_readonly_admin_guards_and_isolated_tests():
    files = [
        {
            "filename": "services/auth-service/internal/middleware/admin_guard.go",
            "status": "modified",
            "patch": (
                "@@ -10,0 +11,6 @@\n"
                "+if user.Role != \"admin\" {\n"
                "+    http.Error(w, \"forbidden\", http.StatusForbidden)\n"
                "+    return\n"
                "+}\n"
                "+if user.Role == \"admin\" {\n"
                "+    next.ServeHTTP(w, r)\n"
                "+}\n"
            ),
        },
        {
            "filename": "app/Http/Controllers/AdminController.php",
            "status": "modified",
            "patch": "@@ -1,0 +2,3 @@\n+if (!$request->user()->hasRole('admin')) { abort(403); }\n+Route::middleware('role:super_admin')->get('/audit', ...);\n",
        },
        {
            "filename": "services/auth-service/internal/repository/user_repository.go",
            "status": "modified",
            "patch": "@@ -470,2 +470,2 @@\n+whereClause := \"WHERE LOWER(u.code) != ?\"\n+args := []interface{}{\"hm-2000000\"}\n",
        },
        {
            "filename": "tests/auth/admin_guard_test.go",
            "status": "added",
            "patch": "@@ -0,0 +1,2 @@\n+u := User{IsAdmin: true}\n",
        },
    ]
    violations = peg.scan_pr_files(files)
    assert violations == [], f"Unexpected false positives: {violations}"
    res = aqg.evaluate_arbitration_quorum(_base_pr(files))
    assert res["verdict"] == "APPROVE", res


def test_workflows_enforce_gov_priv_13_roster_antispoof_edited_and_ai_cache():
    sec_wf = (REPO_ROOT / ".github" / "workflows" / "reusable-security-gate.yml").read_text(encoding="utf-8")
    assert "privilege_escalation_gate.py" in sec_wf

    gov_wf = (REPO_ROOT / ".github" / "workflows" / "reusable-pr-governance.yml").read_text(encoding="utf-8")
    assert "TRUSTED_AUTOMERGE_ACTORS" in gov_wf
    assert "citizen-roster.json" in gov_wf
    assert "ID_SPOOF_VETO" in gov_wf
    assert 'pr.user.type === "Bot" || (pr.labels || []).some' not in gov_wf

    ai_wf = (REPO_ROOT / ".github" / "workflows" / "reusable-ai-spec-gate.yml").read_text(encoding="utf-8")
    assert "system_instruction" in ai_wf
    assert "GOV-PRIV-13" in ai_wf
    assert "Verified Bot Cache Reuse" in ai_wf

    core_wf = yaml.safe_load((REPO_ROOT / ".github" / "workflows" / "metarang-core.yml").read_text(encoding="utf-8"))
    triggers = core_wf.get("on") or core_wf.get(True) or {}
    assert "edited" in triggers["pull_request"]["types"]
