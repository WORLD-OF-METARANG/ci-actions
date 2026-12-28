#!/usr/bin/env python3
"""Bytecode Pre-Filter & CLI Runner for Arbitration Quorum Gate (<= 75 LOC)."""
from __future__ import annotations

import json
import os
from typing import Any, Callable


def _strip_removed_bytecode_context(context: dict[str, Any]) -> dict[str, Any]:
    raw_files = context.get("files")
    if not isinstance(raw_files, list):
        return context
    filtered = [
        f for f in raw_files
        if not (
            isinstance(f, dict)
            and str(f.get("status") or "").strip().lower() == "removed"
            and (
                str(f.get("filename") or "").lower().endswith((".pyc", ".pyo"))
                or "__pycache__/" in str(f.get("filename") or "").replace("\\", "/")
            )
        )
    ]
    if len(filtered) == len(raw_files):
        return context
    patched = dict(context)
    patched["files"] = filtered
    return patched


def run_arbitration_cli(evaluate_fn: Callable[[dict[str, Any]], dict[str, Any]]) -> int:
    payload_path = os.environ.get("ARBITRATION_INPUT_JSON", "")
    if not payload_path or not os.path.isfile(payload_path):
        print("::error::ARBITRATION_INPUT_JSON file is required.")
        return 2
    with open(payload_path, encoding="utf-8") as fh:
        ctx = json.load(fh)
    result = evaluate_fn(ctx)
    out_json = os.environ.get("ARBITRATION_OUTPUT_JSON", "")
    if out_json:
        with open(out_json, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(result, fh, ensure_ascii=False, indent=2)
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY", "")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(result["summary_markdown"] + "\n\n")
    print(result["summary_markdown"])
    if result["verdict"] == "VETO":
        print(f"::error::Governance Arbitration Council cast VETO via {', '.join(result['veto_arbiters'])}. Merge is blocked.")
        return 1
    return 0
