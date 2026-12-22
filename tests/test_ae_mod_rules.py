import pathlib
import sys
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import arbitration_quorum_gate as aqg  # noqa: E402


def _base_ctx(files, **extra):
    ctx = {
        "repo": "task-hub",
        "pr_number": 201,
        "pr_title": "feat(sheets): update declarative sheet modules",
        "pr_body": "Task-UID: MR-PATH1-STEP3-ZERO-HARDCODE-10TAB-SHEETS-AND-ABOUT-SCHEMA\nRefs WORLD-OF-METARANG/task-hub#152",
        "pr_author": "hosseinqadiri",
        "files": files,
    }
    ctx.update(extra)
    return ctx


class TestAeModRulesInQuorumGate(unittest.TestCase):
    def test_ae_mod_01_vetoes_oversized_gs_module(self):
        big_patch = "\n".join(f"+var line{i} = {i};" for i in range(145))
        res = aqg.evaluate_arbitration_quorum(_base_ctx([
            {"filename": "scripts/sheets-modules/00_Huge.gs", "status": "added", "additions": 145, "patch": big_patch},
            {"filename": "worker/test/sheets-modules-simulator.test.mjs", "status": "added", "additions": 10, "patch": "+// sim"},
        ]))
        self.assertEqual(res["verdict"], "VETO")
        audit_vote = next(v for v in res["votes"] if v["arbiter"] == "arbiter:audit-engine")
        self.assertIn("AE-MOD-01", audit_vote["rule_codes"])

    def test_ae_hc_02_vetoes_hardcoded_count_and_gs_headers(self):
        patch = '+const TOTAL_REPOS = 41;\n+const REPO_HEADERS = ["a", "b"];\n'
        res = aqg.evaluate_arbitration_quorum(_base_ctx([
            {"filename": "scripts/sheets-modules/03_Exec.gs", "status": "modified", "additions": 2, "patch": patch},
            {"filename": "worker/test/sheets-modules-simulator.test.mjs", "status": "modified", "additions": 2, "patch": "+// sim"},
        ]))
        self.assertEqual(res["verdict"], "VETO")
        audit_vote = next(v for v in res["votes"] if v["arbiter"] == "arbiter:audit-engine")
        self.assertIn("AE-HC-02", audit_vote["rule_codes"])

    def test_ae_iso_03_vetoes_multi_tab_monolith_gs(self):
        patch = "+function syncTabOne() {}\n+function syncTabTwo() {}\n+function syncTabThree() {}\n"
        res = aqg.evaluate_arbitration_quorum(_base_ctx([
            {"filename": "scripts/sheets-modules/03_Mono.gs", "status": "modified", "additions": 3, "patch": patch},
            {"filename": "worker/test/sheets-modules-simulator.test.mjs", "status": "modified", "additions": 2, "patch": "+// sim"},
        ]))
        self.assertEqual(res["verdict"], "VETO")
        audit_vote = next(v for v in res["votes"] if v["arbiter"] == "arbiter:audit-engine")
        self.assertIn("AE-ISO-03", audit_vote["rule_codes"])

    def test_ae_sim_04_vetoes_gs_edit_without_simulator(self):
        res = aqg.evaluate_arbitration_quorum(_base_ctx([
            {"filename": "scripts/sheets-modules/00_ContractAndDigest.gs", "status": "modified", "additions": 2, "patch": "+function ok_() { return true; }"},
        ]))
        self.assertEqual(res["verdict"], "VETO")
        audit_vote = next(v for v in res["votes"] if v["arbiter"] == "arbiter:audit-engine")
        self.assertIn("AE-SIM-04", audit_vote["rule_codes"])

    def test_ae_sim_04_vetoes_filename_touch_without_execution(self):
        res = aqg.evaluate_arbitration_quorum(_base_ctx([
            {"filename": "scripts/sheets-modules/00_ContractAndDigest.gs", "status": "added", "additions": 60, "patch": "+function loadContract_() { return {}; }"},
            {"filename": "worker/test/sheets-modules-simulator.test.mjs", "status": "added", "additions": 40, "patch": "+// vm test"},
        ]))
        self.assertEqual(res["verdict"], "VETO")
        audit_vote = next(v for v in res["votes"] if v["arbiter"] == "arbiter:audit-engine")
        self.assertIn("AE-SIM-04", audit_vote["rule_codes"])

    def test_clean_modular_gs_with_simulator_approves(self):
        res = aqg.evaluate_arbitration_quorum(_base_ctx(
            [
                {"filename": "scripts/sheets-modules/00_ContractAndDigest.gs", "status": "added", "additions": 60, "patch": "+function loadContract_() { return {}; }"},
                {"filename": "worker/test/sheets-modules-simulator.test.mjs", "status": "added", "additions": 40, "patch": "+// vm test"},
            ],
            sheets_simulator_passed=True,
        ))
        self.assertEqual(res["verdict"], "APPROVE")


if __name__ == "__main__":
    unittest.main()
