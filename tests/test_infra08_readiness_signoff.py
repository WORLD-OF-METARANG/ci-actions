import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_zero_override_gate_status_locked():
    cfg = json.loads((ROOT / "configs" / "gate-status.json").read_text(encoding="utf-8"))
    assert cfg["gate_enabled"] is True
    assert cfg["zero_override"] is True
    assert cfg["allow_bypass"] is False
