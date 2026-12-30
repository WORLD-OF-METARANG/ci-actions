import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from verify_canonical_caller_sync import is_pure_dependabot_purge  # noqa: E402


def test_pure_delete_of_dependabot_config_qualifies():
    assert is_pure_dependabot_purge(["D\t.github/dependabot.yml"])[0]
    assert is_pure_dependabot_purge(["D\t.github/dependabot.yaml"])[0]


def test_other_changes_stay_full_gated():
    assert not is_pure_dependabot_purge([])[0]
    assert not is_pure_dependabot_purge(["M\t.github/dependabot.yml"])[0]
    assert not is_pure_dependabot_purge(["D\t.github/dependabot.yml", "M\tsrc/app.py"])[0]
    assert not is_pure_dependabot_purge(["D\tsub/.github/dependabot.yml"])[0]
