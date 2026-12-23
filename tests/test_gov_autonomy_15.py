import os
import pathlib
import sys
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import arbitration_quorum_gate as aqg  # noqa: E402
import autonomy_domain_guard as adg  # noqa: E402
import autonomy_lifecycle_gate as alg  # noqa: E402
import mint_bot_1001_token as mbt  # noqa: E402


class TestGovAutonomy15(unittest.TestCase):
    def test_modular_loc_ceilings(self):
        for rel in (
            "scripts/autonomy_domain_guard.py",
            "scripts/autonomy_lifecycle_gate.py",
            "scripts/mint_bot_1001_token.py",
        ):
            lines = (REPO_ROOT / rel).read_text(encoding="utf-8").splitlines()
            self.assertLessEqual(len(lines), 140, f"{rel} exceeds 140 LOC ({len(lines)})")

    def test_auton_01_blocks_human_spoofing_bot_1001(self):
        res = adg.evaluate_autonomy_domain_guard({
            "repo": "web-nextjs",
            "pr_author": "random-human",
            "pr_author_type": "User",
            "pr_body": "Citizen-ID: BOT-1001\nTask-UID: MR-TEST-01",
            "pr_base_ref": "staging",
            "files": [{"filename": "src/app/page.tsx"}],
        })
        self.assertTrue(res["veto"])
        self.assertIn("AUTON-01", res["rule_codes"])

    def test_auton_01_closes_blanket_bot_skip_in_arbitration_quorum(self):
        res = aqg.evaluate_arbitration_quorum({
            "repo": "web-nextjs",
            "pr_number": 999,
            "pr_title": "fix(seo): patch sitemap",
            "pr_body": "Citizen-ID: BOT-1001\nNo task uid or issue link",
            "pr_author": "metarang-bot-1001[bot]",
            "pr_author_type": "Bot",
            "pr_base_ref": "staging",
            "pr_head_ref": "fix/bot-test",
            "files": [{"filename": "src/app/sitemap.ts", "status": "modified", "additions": 5, "deletions": 1, "patch": "+export const x = 1;"}],
        })
        self.assertEqual(res["verdict"], "VETO")
        self.assertIn("arbiter:task-hub", res["veto_arbiters"])
        self.assertIn("arbiter:audit-engine", res["veto_arbiters"])

    def test_auton_02_vetoes_forbidden_paths(self):
        res = adg.evaluate_autonomy_domain_guard({
            "repo": "token-psc",
            "pr_author": "metarang-bot-1001[bot]",
            "pr_author_type": "Bot",
            "pr_body": "Citizen-ID: BOT-1001",
            "pr_base_ref": "staging",
            "files": [{"filename": "contracts/PSCToken.sol"}],
        })
        self.assertTrue(res["veto"])
        self.assertIn("AUTON-02", res["rule_codes"])

    def test_auton_03_blocks_main_without_verified_human_codeowner_approval(self):
        base_ctx = {
            "repo": "web-nextjs",
            "pr_author": "metarang-bot-1001[bot]",
            "pr_author_type": "Bot",
            "pr_body": "Citizen-ID: BOT-1001",
            "pr_base_ref": "main",
            "pr_head_sha": "abc123",
            "files": [{"filename": "src/app/page.tsx"}],
            "roster_verified_logins": ["theAwmin", "hosseinqadiri"],
            "codeowners_logins": ["theAwmin"],
            "pr_reviews": [{"user": {"login": "world-of-metarang-governance-app[bot]", "type": "Bot"}, "state": "APPROVED", "commit_id": "abc123"}],
        }
        blocked = adg.evaluate_autonomy_domain_guard(base_ctx)
        self.assertIn("AUTON-03", blocked["rule_codes"])

        approved = adg.evaluate_autonomy_domain_guard({
            **base_ctx,
            "pr_reviews": [{"user": {"login": "theAwmin", "type": "User"}, "state": "APPROVED", "commit_id": "abc123"}],
        })
        self.assertFalse(approved["veto"])

    def test_auton_06_rca_before_pr_and_unanswered_human_comment_and_infra_lock(self):
        res = alg.evaluate_autonomy_lifecycle_gate({
            "is_bot_1001": True,
            "is_bugfix_pr": True,
            "pr_body": "Closes WORLD-OF-METARANG/task-hub#186",
            "linked_issue": {"number": 186, "body": "<!-- METARANG-INFRA-LOCK -->", "labels": ["infra:architect-lock"], "comments": []},
            "roster_verified_logins": ["theAwmin"],
            "pr_comments": [
                {"id": 7991670149, "user": {"login": "theAwmin", "type": "User"}, "body": "Please categorize 5226 URLs first.", "created_at": "2026-12-23T11:58:38Z"}
            ],
        })
        self.assertTrue(res["veto"])
        self.assertIn("AUTON-06", res["rule_codes"])
        joined = "\n".join(res["findings"])
        self.assertIn("RCA_DOSSIER_REQUIRED_BEFORE_PR", joined)
        self.assertIn("UNANSWERED_HUMAN_REVIEW_COMMENT", joined)
        self.assertIn("7991670149", joined)
        self.assertIn("INFRA_LOCK_REFS_ONLY", joined)

        cleared = alg.evaluate_autonomy_lifecycle_gate({
            "is_bot_1001": True,
            "is_bugfix_pr": True,
            "pr_body": "Refs WORLD-OF-METARANG/task-hub#186",
            "linked_issue": {"number": 186, "body": "<!-- METARANG-INFRA-LOCK -->", "labels": ["infra:architect-lock"], "comments": [{"body": "<!-- METARANG-RCA-DOSSIER -->\nRoot cause"}]},
            "roster_verified_logins": ["theAwmin"],
            "pr_comments": [
                {"id": 7991670149, "user": {"login": "theAwmin", "type": "User"}, "body": "Please categorize 5226 URLs first.", "created_at": "2026-12-23T11:58:38Z"},
                {"id": 7992000001, "user": {"login": "metarang-bot-1001[bot]", "type": "Bot"}, "body": "<!-- METARANG-BOT-REVIEW-REPLY: 7991670149 -->\nCategorized all 5226 URLs.", "created_at": "2026-12-23T12:15:00Z"},
            ],
        })
        self.assertFalse(cleared["veto"])

    def test_mint_bot_1001_kill_switch_blocks(self):
        prev = os.environ.get("AUTONOMY_KILL_SWITCH")
        os.environ["AUTONOMY_KILL_SWITCH"] = "true"
        try:
            rc = mbt.main(["--org", "WORLD-OF-METARANG"])
            self.assertEqual(rc, 2)
        finally:
            if prev is None:
                os.environ.pop("AUTONOMY_KILL_SWITCH", None)
            else:
                os.environ["AUTONOMY_KILL_SWITCH"] = prev

    def test_reusable_bot_1001_executor_workflow_exists_and_has_kill_switch(self):
        wf = REPO_ROOT / ".github" / "workflows" / "reusable-bot-1001-executor.yml"
        self.assertTrue(wf.is_file())
        text = wf.read_text(encoding="utf-8")
        self.assertIn("vars.AUTONOMY_KILL_SWITCH != 'true'", text)
        self.assertIn("mint_bot_1001_token.py", text)
        self.assertNotIn("secrets: inherit", text)

    def test_option_b_tier1_filtering_blocks_public_bot_and_other_team_dos(self):
        res = alg.evaluate_autonomy_lifecycle_gate({
            "is_bot_1001": True,
            "is_bugfix_pr": True,
            "pr_body": "Refs WORLD-OF-METARANG/task-hub#186",
            "linked_issue": {
                "number": 186,
                "body": "<!-- METARANG-INFRA-LOCK -->",
                "labels": ["infra:architect-lock"],
                "comments": [{"body": "<!-- METARANG-RCA-DOSSIER: MR-SEO-GSC-404-RCA-5226 -->\nVerified"}],
            },
            "roster_verified_logins": ["theAwmin", "abbasajorlou1371", "hosseinqadiri"],
            "domain_team_logins": ["theAwmin"],
            "pr_comments": [
                {"id": 1001, "user": {"login": "random-public-user", "type": "User"}, "body": "spam", "created_at": "2026-12-23T11:00:00Z"},
                {"id": 1002, "user": {"login": "abbasajorlou1371", "type": "User"}, "body": "other team", "created_at": "2026-12-23T11:05:00Z"},
                {"id": 1003, "user": {"login": "dependabot[bot]", "type": "Bot"}, "body": "bot note", "created_at": "2026-12-23T11:06:00Z"},
            ],
        })
        self.assertFalse(res["veto"])

        blocked = alg.evaluate_autonomy_lifecycle_gate({
            "is_bot_1001": True,
            "is_bugfix_pr": False,
            "pr_body": "Refs WORLD-OF-METARANG/task-hub#186",
            "roster_verified_logins": ["theAwmin", "abbasajorlou1371"],
            "domain_team_logins": ["theAwmin"],
            "pr_comments": [
                {"id": 2001, "user": {"login": "theAwmin", "type": "User"}, "body": "needs fix", "created_at": "2026-12-23T11:10:00Z"},
            ],
        })
        self.assertTrue(blocked["veto"])
        self.assertIn("2001", "\n".join(blocked["findings"]))

    def test_stack_go_scan_modules_pr_diff_scoping(self):
        scan_path = REPO_ROOT / "actions" / "stack-go" / "scan-modules.py"
        text = scan_path.read_text(encoding="utf-8")
        self.assertLessEqual(len(text.splitlines()), 140)
        self.assertIn("GOSEC_PR_DIFF_ONLY", text)
        self.assertIn("run_gosec_for_module", text)


if __name__ == "__main__":
    unittest.main()
