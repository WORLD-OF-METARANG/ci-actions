import json
import pathlib
import sys
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import autonomy_lifecycle_gate as alg  # noqa: E402
import autonomy_promotion_gate as apg  # noqa: E402

SHA = "a6e012529dc9b1c2d3e4f5061728394a5b6c7d8e"
BOT = "metarang-bot-1001[bot]"


def k6(sha, passed=True):
    return f'<!-- METARANG-STAGE-K6-EVIDENCE {json.dumps({"staging_sha": sha, "thresholds_passed": passed})} -->'


def ev(login, body):
    return {"id": 900, "created_at": "2026-12-23T12:00:00Z", "user": {"login": login, "type": "Bot"}, "body": body}


def human(cid, at="2026-12-23T10:00:00Z"):
    return {"id": cid, "created_at": at, "user": {"login": "theAwmin", "type": "User"}, "body": "fix please"}


def reply(cid, at="2026-12-23T10:05:00Z"):
    return {"id": cid + 1000, "created_at": at, "user": {"login": BOT, "type": "Bot"}, "body": f"<!-- METARANG-BOT-REVIEW-REPLY: {cid} -->"}


class TestWave3CPromotionGate(unittest.TestCase):
    def base(self, **kw):
        ctx = {"is_bot_1001": True, "promotion_context": True, "stage_head_sha": SHA, "pr_comments": [ev("github-actions[bot]", k6(SHA))],
               "roster_verified_logins": ["theAwmin"], "domain_team_logins": ["theAwmin"]}
        ctx.update(kw)
        return alg.evaluate_autonomy_lifecycle_gate(ctx)

    def test_loc_ceiling(self):
        for name in ("autonomy_lifecycle_gate", "autonomy_promotion_gate"):
            self.assertLessEqual(len((REPO_ROOT / "scripts" / f"{name}.py").read_text(encoding="utf-8").splitlines()), 140, name)

    def test_clean_promotion_passes(self):
        self.assertFalse(self.base()["veto"])

    def test_missing_wrong_sha_untrusted_or_failed_evidence_vetoes(self):
        for comments in ([], [ev("github-actions[bot]", k6("b" * 40))], [ev("rando", k6(SHA))], [ev("github-actions[bot]", k6(SHA, False))]):
            r = self.base(pr_comments=comments)
            self.assertTrue(r["veto"])
            self.assertIn("METARANG-STAGE-K6-EVIDENCE", "\n".join(r["findings"]))

    def test_unanswered_tier1_comment_on_linked_staging_pr_vetoes_until_answered(self):
        r = self.base(linked_staging_prs=[{"number": 265, "comments": [human(5)], "review_comments": []}])
        self.assertIn("#265 has unanswered", "\n".join(r["findings"]))
        ok = self.base(linked_staging_prs=[{"number": 265, "comments": [human(5), reply(5)], "review_comments": []}])
        self.assertFalse(ok["veto"])

    def test_open_delta_pr_and_link_failure_veto(self):
        self.assertIn("delta PR #300", "\n".join(self.base(open_stage_qa_delta_prs=[{"number": 300, "head_ref": "fix/t-stage-qa-5"}])["findings"]))
        self.assertIn("unverifiable", "\n".join(self.base(link_failed=True)["findings"]))

    def test_non_promotion_or_non_bot_is_unaffected(self):
        self.assertFalse(self.base(promotion_context=False, pr_comments=[])["veto"])
        self.assertFalse(self.base(is_bot_1001=False, pr_comments=[])["veto"])

    def test_promotion_context_predicate_and_stage_qa_pr_detection(self):
        self.assertTrue(apg.is_promotion_context("main", "staging"))
        self.assertFalse(apg.is_promotion_context("staging", "fix/x"))
        pr = {"merged_at": "x", "base": {"ref": "staging"}, "labels": [{"name": "stage:staging-qa"}]}
        self.assertTrue(apg.is_stage_qa_merged_pr(pr))
        self.assertFalse(apg.is_stage_qa_merged_pr({**pr, "labels": []}))
        self.assertTrue(apg.STAGE_QA_BRANCH_RE.match("fix/mr-seo-stage-qa-7995341433"))


if __name__ == "__main__":
    unittest.main()
