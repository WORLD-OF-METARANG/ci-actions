import json
import pathlib
import re
import sys
import unittest
import urllib.request

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import arbitration_quorum_gate as aqg  # noqa: E402

RULE_CODE_LITERAL_RE = re.compile(
    r"""["']((?:TH|CI|TOPO|AUD|DOC|CONS|PRIV|DATA|AUTON)-(?:[0-9]{2}(?:-[A-Z]+)?|PASS|LEASE|QUEUED)|CG-ALGO-01|LOCKSTEP_READY|AE-(?:MOD-01|HC-02|ISO-03|SIM-04))["']"""
)


def _load_constitution() -> dict:
    local_sibling = REPO_ROOT.parent / "executive-specs" / "constitution" / "governance-constitution.json"
    if local_sibling.is_file():
        return json.loads(local_sibling.read_text(encoding="utf-8"))
    url = "https://raw.githubusercontent.com/WORLD-OF-METARANG/executive-specs/main/constitution/governance-constitution.json"
    req = urllib.request.Request(url, headers={"User-Agent": "WORLD-OF-METARANG-CI-Parity-Check"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


class TestConstitutionArbiterParityAndAlgoDrift(unittest.TestCase):
    def test_every_enforced_arbiter_rule_code_is_registered_in_living_constitution(self):
        constitution = _load_constitution()
        registered_codes = {r["rule_code"] for r in constitution.get("arbiter_rule_registry", [])}
        self.assertGreaterEqual(len(registered_codes), 54)

        source_files = [
            REPO_ROOT / "scripts" / "arbitration_quorum_gate.py",
            REPO_ROOT / "scripts" / "cross_repo_contract_arbiter.py",
            REPO_ROOT / "scripts" / "privilege_escalation_gate.py",
            REPO_ROOT / "scripts" / "data_sovereignty_gate.py",
            REPO_ROOT / "scripts" / "autonomy_domain_guard.py",
            REPO_ROOT / "scripts" / "autonomy_lifecycle_gate.py",
        ]
        sibling_council = REPO_ROOT.parent / "task-hub" / "worker" / "src" / "arbitration-council.js"
        sibling_consumer = REPO_ROOT.parent / "task-hub" / "worker" / "src" / "cross-repo-consumer-arbiter.js"
        if sibling_council.is_file():
            source_files.append(sibling_council)
        if sibling_consumer.is_file():
            source_files.append(sibling_consumer)

        enforced_codes: set[str] = set()
        for fp in source_files:
            text = fp.read_text(encoding="utf-8")
            enforced_codes.update(RULE_CODE_LITERAL_RE.findall(text))

        self.assertIn("CG-ALGO-01", enforced_codes)
        self.assertIn("TH-04-QUEUED", enforced_codes)
        self.assertIn("CONS-01", enforced_codes)
        for ae_code in ("AE-MOD-01", "AE-HC-02", "AE-ISO-03", "AE-SIM-04"):
            self.assertIn(ae_code, enforced_codes)
        for priv_code in ("PRIV-01", "PRIV-02", "PRIV-03", "PRIV-04"):
            self.assertIn(priv_code, enforced_codes)
        for data_code in ("DATA-01", "DATA-02", "DATA-03", "DATA-04"):
            self.assertIn(data_code, enforced_codes)
        for auton_code in ("AUTON-01", "AUTON-02", "AUTON-03", "AUTON-06"):
            self.assertIn(auton_code, enforced_codes)

        missing = enforced_codes - registered_codes
        self.assertEqual(
            missing,
            set(),
            f"Unregistered arbiter rule ID(s) missing from governance-constitution.json: {sorted(missing)}",
        )

    def test_cg_algo_01_vetoes_uncovered_invariant_locked_algorithm_edit(self):
        fake_registry = {
            "algorithms": [
                {
                    "algo_id": "ALG-TOK-01",
                    "category": "tokenomics-and-defi",
                    "source_repo": "token-psc",
                    "file_path": "src/PSCTreasury.sol",
                    "invariant_locked": True,
                }
            ]
        }
        ctx = {
            "repo": "token-psc",
            "pr_number": 99,
            "pr_title": "feat(treasury): tune release epoch",
            "pr_body": "Task-UID: MR-STAGE2-LIVING-CONSTITUTION-AND-CORE-ALGORITHMS\nRefs WORLD-OF-METARANG/task-hub#141",
            "pr_author": "hosseinqadiri",
            "files": [
                {
                    "filename": "src/PSCTreasury.sol",
                    "status": "modified",
                    "additions": 3,
                    "deletions": 1,
                    "patch": "+ uint256 release = balance / 10;",
                }
            ],
            "algorithm_registry": fake_registry,
        }
        res = aqg.evaluate_arbitration_quorum(ctx)
        self.assertEqual(res["verdict"], "VETO")
        self.assertIn("arbiter:repo-topology-code-graph", res["veto_arbiters"])
        self.assertEqual(len(res["algorithm_impacts"]), 1)
        self.assertIn("Algorithm Impact Notice", res["summary_markdown"])

    def test_cg_algo_01_approves_with_notice_when_test_coverage_present(self):
        fake_registry = {
            "algorithms": [
                {
                    "algo_id": "ALG-TOK-01",
                    "category": "tokenomics-and-defi",
                    "source_repo": "token-psc",
                    "file_path": "src/PSCTreasury.sol",
                    "invariant_locked": True,
                }
            ]
        }
        ctx = {
            "repo": "token-psc",
            "pr_number": 100,
            "pr_title": "feat(treasury): tune release epoch with foundry tests",
            "pr_body": "Task-UID: MR-STAGE2-LIVING-CONSTITUTION-AND-CORE-ALGORITHMS\nRefs WORLD-OF-METARANG/task-hub#141",
            "pr_author": "hosseinqadiri",
            "files": [
                {
                    "filename": "src/PSCTreasury.sol",
                    "status": "modified",
                    "additions": 3,
                    "deletions": 1,
                    "patch": "+ uint256 release = balance / 10;",
                },
                {
                    "filename": "src/testPSC.t.sol",
                    "status": "modified",
                    "additions": 10,
                    "deletions": 0,
                    "patch": "+ function testReleaseDecay() public {}",
                },
            ],
            "algorithm_registry": fake_registry,
        }
        res = aqg.evaluate_arbitration_quorum(ctx)
        self.assertEqual(res["verdict"], "APPROVE")
        self.assertEqual(len(res["algorithm_impacts"]), 1)
        self.assertIn("CG-ALGO-01", res["summary_markdown"])

    def test_post_merge_algo_sync_workflow_and_bootloaders_present(self):
        wf = REPO_ROOT / ".github" / "workflows" / "reusable-post-merge-algo-sync.yml"
        self.assertTrue(wf.is_file())
        text = wf.read_text(encoding="utf-8")
        self.assertIn("algorithm-registry-sync", text)
        self.assertIn("[skip-doc-sync]", text)
        for guide in (REPO_ROOT / "GEMINI.md", REPO_ROOT / "AGENTS.md"):
            gtext = guide.read_text(encoding="utf-8")
            self.assertIn("Autonomous Preflight Bootloader", gtext)
            self.assertIn("metarang_preflight.py", gtext)


if __name__ == "__main__":
    unittest.main()
