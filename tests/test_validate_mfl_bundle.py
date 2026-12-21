"""Unit tests for ci-actions `.mfl/` commonality bundle validation awareness (REPO-041)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import validate_mfl_bundle  # noqa: E402


def test_absent_mfl_dir_passes(tmp_path: Path) -> None:
    assert validate_mfl_bundle.validate_mfl_directory(tmp_path) == []


def test_valid_mfl_bundle_passes(tmp_path: Path) -> None:
    mfl = tmp_path / ".mfl"
    (mfl / "commonalities").mkdir(parents=True)
    (mfl / "slices").mkdir(parents=True)
    (mfl / "manifest.mfl").write_text('world demo {\n  law readiness(95)\n}\n', encoding="utf-8", newline="\n")
    (mfl / "commonalities" / "shared-structures.json").write_text(json.dumps({"repo_slug": "demo"}), encoding="utf-8")
    (mfl / "audit-bottlenecks.json").write_text(json.dumps({"bottleneck_score": 12.0}), encoding="utf-8")
    (mfl / "slices" / "wave-plan.json").write_text(json.dumps({"max_wave_fanout": 16, "auto_spawn_enabled": False}), encoding="utf-8")
    assert validate_mfl_bundle.validate_mfl_directory(tmp_path) == []


def test_excessive_fanout_and_missing_world_rejected(tmp_path: Path) -> None:
    mfl = tmp_path / ".mfl"
    (mfl / "commonalities").mkdir(parents=True)
    (mfl / "slices").mkdir(parents=True)
    (mfl / "manifest.mfl").write_text("# empty\n", encoding="utf-8", newline="\n")
    (mfl / "commonalities" / "shared-structures.json").write_text("{}", encoding="utf-8")
    (mfl / "audit-bottlenecks.json").write_text("{}", encoding="utf-8")
    (mfl / "slices" / "wave-plan.json").write_text(json.dumps({"max_wave_fanout": 64}), encoding="utf-8")
    errs = validate_mfl_bundle.validate_mfl_directory(tmp_path)
    assert any("world <name>" in e for e in errs)
    assert any("MAX_WAVE_FANOUT=16" in e for e in errs)
