import unittest

from scripts.arbitration_quorum_gate import TEST_FILE_RE, evaluate_arbitration_quorum


def _base_ctx(files):
    return {
        "repo": "shared-contracts",
        "pr_number": 99,
        "pr_title": "fix(contracts): remove tracked python bytecode artifacts and harden contract locks",
        "pr_body": (
            "Task-UID: MR-FIX-SHARED-SEC-SC-04\n"
            "Citizen-ID: HM-2000001\n"
            "Closes WORLD-OF-METARANG/shared-contracts#12\n\n"
            "Blast radius & cross-repo parity with shared-sdk and blockchain-abi preserved."
        ),
        "pr_author": "hosseinqadiri",
        "pr_author_type": "User",
        "pr_head_ref": "fix/remove-bytecode",
        "pr_base_ref": "main",
        "files": files,
    }


class TestAud01Aud03BytecodeRemoval(unittest.TestCase):
    def test_git_rm_tracked_pyc_and_pycache_passes_aud01_and_aud03(self):
        self.assertIsNone(TEST_FILE_RE.search("tests/__pycache__/test_contracts_gate.cpython-314.pyc"))
        self.assertIsNone(TEST_FILE_RE.search("tests/test_contracts_gate.pyo"))
        self.assertIsNotNone(TEST_FILE_RE.search("tests/test_contracts_gate.py"))

        res = evaluate_arbitration_quorum(
            _base_ctx(
                [
                    {"filename": "scripts/__pycache__/validate_contracts.cpython-314.pyc", "status": "removed", "additions": 0, "deletions": 0, "patch": ""},
                    {"filename": "tests/__pycache__/test_contracts_gate.cpython-314.pyc", "status": "removed", "additions": 0, "deletions": 0, "patch": ""},
                    {"filename": ".gitignore", "status": "added", "additions": 5, "deletions": 0, "patch": "+__pycache__/\n+*.py[cod]\n"},
                    {"filename": "tests/test_contracts_gate.py", "status": "modified", "additions": 12, "deletions": 0, "patch": "+assert True\n"},
                ]
            )
        )
        self.assertEqual(res["verdict"], "APPROVE")
        self.assertEqual(res["veto_count"], 0)

    def test_added_or_modified_pyc_still_vetoes_aud03_and_never_satisfies_aud04(self):
        added_pyc = evaluate_arbitration_quorum(
            _base_ctx(
                [
                    {"filename": "scripts/__pycache__/validate_contracts.cpython-314.pyc", "status": "added", "additions": 0, "deletions": 0, "patch": ""},
                    {"filename": "tests/test_contracts_gate.py", "status": "modified", "additions": 4, "deletions": 0, "patch": "+assert True\n"},
                ]
            )
        )
        self.assertEqual(added_pyc["verdict"], "VETO")
        audit_vote = next(v for v in added_pyc["votes"] if v["arbiter"] == "arbiter:audit-engine")
        self.assertIn("AUD-03", audit_vote["rule_codes"])

        fake_test_pyc = evaluate_arbitration_quorum(
            _base_ctx(
                [
                    {"filename": "scripts/validate_contracts.py", "status": "modified", "additions": 3, "deletions": 0, "patch": "+x = 1\n"},
                    {"filename": "tests/__pycache__/test_contracts_gate.cpython-314.pyc", "status": "removed", "additions": 0, "deletions": 0, "patch": ""},
                ]
            )
        )
        self.assertEqual(fake_test_pyc["verdict"], "VETO")
        audit_vote2 = next(v for v in fake_test_pyc["votes"] if v["arbiter"] == "arbiter:audit-engine")
        self.assertIn("AUD-04", audit_vote2["rule_codes"])

    def test_removed_real_test_file_still_vetoes_aud01(self):
        removed_real = evaluate_arbitration_quorum(
            _base_ctx([{"filename": "tests/test_contracts_gate.py", "status": "removed", "additions": 0, "deletions": 19, "patch": ""}])
        )
        self.assertEqual(removed_real["verdict"], "VETO")
        audit_vote = next(v for v in removed_real["votes"] if v["arbiter"] == "arbiter:audit-engine")
        self.assertIn("AUD-01", audit_vote["rule_codes"])
