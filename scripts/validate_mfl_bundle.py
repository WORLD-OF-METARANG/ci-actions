#!/usr/bin/env python3
"""Deterministic `.mfl/` Commonality & Bottleneck Bundle Validator for WORLD-OF-METARANG/ci-actions@v2.

Validates `.mfl/manifest.mfl` and companion JSON files when present in a repository or MFL branch
without requiring heavy external dependencies.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

WORLD_HEADER_RE = re.compile(r"^\s*world\s+[a-zA-Z_][a-zA-Z0-9_-]*\s*\{\s*$")
REQUIRED_JSON_FILES = (
    "commonalities/shared-structures.json",
    "audit-bottlenecks.json",
    "slices/wave-plan.json",
)


def validate_mfl_directory(repo_root: Path) -> list[str]:
    """Return list of validation errors for `<repo_root>/.mfl/` (empty list = PASS or not present)."""
    mfl_dir = repo_root / ".mfl"
    if not mfl_dir.is_dir():
        return []

    errors: list[str] = []
    manifest = mfl_dir / "manifest.mfl"
    if not manifest.is_file():
        errors.append(".mfl/manifest.mfl is required when .mfl/ directory is present.")
    else:
        raw = manifest.read_bytes()
        if b"\r\n" in raw:
            errors.append(".mfl/manifest.mfl must use strict LF line endings.")
        text = raw.decode("utf-8", errors="replace")
        if not any(WORLD_HEADER_RE.match(ln) for ln in text.splitlines()):
            errors.append(".mfl/manifest.mfl must declare at least one `world <name> {` block.")

    for rel in REQUIRED_JSON_FILES:
        fp = mfl_dir / rel
        if not fp.is_file():
            errors.append(f".mfl/{rel} is missing.")
            continue
        try:
            data = json.loads(fp.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                errors.append(f".mfl/{rel} root must be a JSON object.")
        except Exception as exc:
            errors.append(f".mfl/{rel} invalid JSON: {exc}")

    wave_fp = mfl_dir / "slices" / "wave-plan.json"
    if wave_fp.is_file():
        try:
            wp = json.loads(wave_fp.read_text(encoding="utf-8"))
            if int(wp.get("max_wave_fanout", 0)) > 16:
                errors.append(".mfl/slices/wave-plan.json exceeds MAX_WAVE_FANOUT=16 guardrail.")
        except Exception:
            pass
    return errors


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd()
    errs = validate_mfl_directory(root)
    if errs:
        for e in errs:
            print(f"::error::{e}")
        return 1
    print("MFL bundle validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
