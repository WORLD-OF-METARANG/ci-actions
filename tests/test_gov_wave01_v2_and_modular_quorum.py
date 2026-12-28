from pathlib import Path
import runpy
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "scripts"))

import arbitration_quorum_gate as aqg  # noqa: E402
import verify_v2_tag_parity as v2p  # noqa: E402

COMPANION_MODULES = [
    "scripts/arbitration_sibling_loaders.py",
    "scripts/arbitration_ae_mod_guard.py",
    "scripts/arbitration_stage_k6_helpers.py",
    "scripts/arbitration_dependabot_lease.py",
    "scripts/arbitration_th04_lease.py",
    "scripts/arbitration_cli_runner.py",
]


def test_v2_workflows_use_lightweight_commit_direct_tag_and_reject_annotated_drift():
    ft_wf = (REPO_ROOT / ".github/workflows/ci-and-floating-tag.yml").read_text(encoding="utf-8")
    sr_wf = (REPO_ROOT / ".github/workflows/reusable-semantic-release.yml").read_text(encoding="utf-8")
    assert "git tag -fa v2" not in ft_wf
    assert "git tag -fa v2" not in sr_wf
    assert 'git tag -f v2 "${TARGET_SHA}"' in ft_wf
    assert "git tag -f v2 HEAD" in sr_wf

    sha = "61064d2652cc9d4bf5ead9f7fb9ab3236ee3877d"
    tag_obj = "200c0ca65ce98d85b3ec63be499e8cd75cabbe58"
    lightweight_ls = f"{sha}\trefs/tags/v2\n"
    annotated_ls = f"{tag_obj}\trefs/tags/v2\n{sha}\trefs/tags/v2^{{}}\n"
    assert v2p.resolve_remote_tag_sha(lightweight_ls, "v2") == sha
    assert v2p.is_direct_commit_tag(lightweight_ls, "v2") is True
    assert v2p.is_direct_commit_tag(annotated_ls, "v2") is False


def test_arbitration_quorum_gate_modular_loc_caps_and_exports():
    gate_loc = len((REPO_ROOT / "scripts/arbitration_quorum_gate.py").read_text(encoding="utf-8").splitlines())
    assert gate_loc < 900, f"arbitration_quorum_gate.py must stay < 900 LOC, got {gate_loc}"
    for rel in COMPANION_MODULES:
        p = REPO_ROOT / rel
        assert p.is_file(), f"Missing companion module {rel}"
        loc = len(p.read_text(encoding="utf-8").splitlines())
        assert loc <= 135, f"{rel} exceeds 135 LOC cap: {loc}"

    via_runpy = runpy.run_path(str(REPO_ROOT / "scripts/arbitration_quorum_gate.py"))
    for sym in (
        "evaluate_arbitration_quorum",
        "resolve_th04_priority_lease",
        "_evaluate_ae_mod_rules",
        "is_dependabot_lease_stale_or_failing",
        "TEST_FILE_RE",
        "main",
    ):
        assert hasattr(aqg, sym), f"Missing attribute {sym} on imported module"
        assert sym in via_runpy, f"Missing symbol {sym} via runpy.run_path"
