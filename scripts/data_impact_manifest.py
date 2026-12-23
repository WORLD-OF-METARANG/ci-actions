#!/usr/bin/env python3
"""Deterministic GOV-DATA-14 (DATA-04) Post-Merge Central Data Impact Manifest Generator."""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import sys
from typing import Any

_SIBLING_DIR = pathlib.Path(__file__).resolve().parent
if str(_SIBLING_DIR) not in sys.path:
    sys.path.insert(0, str(_SIBLING_DIR))

from data_sovereignty_gate import classify_data_file  # noqa: E402

MANIFEST_MARKER = "<!-- METARANG-DATA-IMPACT-MANIFEST -->"
_CREATE_TBL_RE = re.compile(
    r"\bCREATE\s+TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?([`\"'\w.]+)|Schema::create\(\s*['\"]([^'\"]+)['\"]|"
    r"^\s*model\s+(\w+)\s*\{|(?:pgTable|sqliteTable|mysqlTable)\(\s*['\"]([^'\"]+)['\"]", re.I,
)
_DROP_RENAME_TBL_RE = re.compile(
    r"\b(?:DROP|RENAME)\s+TABLE\s+(?:IF\s+EXISTS\s+)?([`\"'\w.]+)|\bALTER\s+TABLE\s+([`\"'\w.]+)\s+RENAME\b|"
    r"Schema::(?:drop\w*|rename)\(\s*['\"]([^'\"]+)['\"]|dropTable\(\s*['\"]([^'\"]+)['\"]", re.I,
)
_ADD_COL_RE = re.compile(
    r"\bADD\s+(?:COLUMN\s+)?([`\"'\w]+)|\$table->(?:string|text|integer|bigInteger|boolean|json|jsonb|timestamp|decimal|uuid|unsignedBigInteger)\(\s*['\"]([^'\"]+)['\"]",
    re.I,
)
_DROP_ALTER_COL_RE = re.compile(
    r"\b(?:DROP|ALTER|MODIFY)\s+COLUMN\s+([`\"'\w]+)|->(?:dropColumn|renameColumn)\(\s*['\"]([^'\"]+)['\"]", re.I,
)
_INS_RE = re.compile(r"\bINSERT\s+INTO\b|->(?:insert|create|upsert)\s*\(|\.(?:create|createMany|upsert)\s*\(", re.I)
_UPD_RE = re.compile(r"\bUPDATE\s+\S+\s+SET\b|->(?:update|increment|decrement|save)\s*\(|\.(?:update|updateMany|Updates?)\s*\(", re.I)
_DEL_RE = re.compile(r"\b(?:DELETE\s+FROM|TRUNCATE)\b|->(?:delete|forceDelete|truncate)\s*\(|\.(?:delete|deleteMany|Delete)\s*\(", re.I)


def _iter_added_lines(f: dict[str, Any]) -> list[str]:
    if "added_lines" in f:
        return [str(x) for x in f["added_lines"]]
    return [ln[1:] for ln in str(f.get("patch") or "").splitlines() if ln.startswith("+") and not ln.startswith("+++")]


def _extract_id(m: re.Match[str]) -> str:
    raw = next((g for g in m.groups() if g), "")
    return re.sub(r"[`\"'\[\]]", "", raw.strip()).lower()


def build_data_impact_manifest(files: list[dict[str, Any]], affected_downstream_services: list[str] | None = None) -> dict[str, Any]:
    tables_added, tables_removed, cols_added, cols_dropped, data_files = set(), set(), set(), set(), set()
    inserted = updated = deleted = 0
    has_loss = False

    for f in files or []:
        path = str(f.get("filename") or f.get("path") or "")
        cls = classify_data_file(path)
        if not cls:
            continue
        data_files.add(path)
        if cls == "ledger":
            continue
        for ln in _iter_added_lines(f):
            tables_added.update(x for m in _CREATE_TBL_RE.finditer(ln) if (x := _extract_id(m)))
            for m in _DROP_RENAME_TBL_RE.finditer(ln):
                if x := _extract_id(m):
                    tables_removed.add(x)
                if re.search(r"\bDROP\s+TABLE\b|Schema::drop|dropTable", ln, re.I):
                    has_loss = True
            cols_dropped.update(x for m in _DROP_ALTER_COL_RE.finditer(ln) if (x := _extract_id(m)))
            cols_added.update(x for m in _ADD_COL_RE.finditer(ln) if (x := _extract_id(m)))
            inserted += int(bool(_INS_RE.search(ln)))
            updated += int(bool(_UPD_RE.search(ln)))
            if _DEL_RE.search(ln):
                deleted += 1
                has_loss = True

    reversibility = "irreversible_data_loss" if (has_loss or deleted) else ("requires_down_migration" if (tables_removed or cols_dropped or updated) else "reversible")
    core = {
        "affected_downstream_services": sorted(set(affected_downstream_services or [])),
        "central_rows_inserted_updated_deleted": {"deleted": deleted, "inserted": inserted, "updated": updated},
        "columns_added_additive": sorted(cols_added),
        "columns_dropped_or_altered": sorted(cols_dropped),
        "data_files": sorted(data_files),
        "rollback_reversibility": reversibility,
        "tables_added": sorted(tables_added),
        "tables_removed_or_renamed": sorted(tables_removed),
    }
    digest = hashlib.sha256(json.dumps(core, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")).hexdigest()
    return {**core, "data_impact_digest": digest}


def render_data_impact_markdown(manifest: dict[str, Any]) -> str:
    fmt = lambda items: ", ".join(f"`{x}`" for x in items) if items else "_none_"
    rows = manifest["central_rows_inserted_updated_deleted"]
    return "\n".join([
        MANIFEST_MARKER,
        "### GOV-DATA-14 Post-Merge Central Data Impact Manifest (`DATA-04`)", "",
        "| Metric | Post-Merge Delta |", "| --- | --- |",
        f"| Data / Schema Files | {fmt(manifest['data_files'])} |",
        f"| Tables Added | {fmt(manifest['tables_added'])} |",
        f"| Tables Removed / Renamed | {fmt(manifest['tables_removed_or_renamed'])} |",
        f"| Columns Added (Additive) | {fmt(manifest['columns_added_additive'])} |",
        f"| Columns Dropped / Altered | {fmt(manifest['columns_dropped_or_altered'])} |",
        f"| Central Rows (Ins / Upd / Del) | `{rows['inserted']}` / `{rows['updated']}` / `{rows['deleted']}` |",
        f"| Affected Downstream Services | {fmt(manifest['affected_downstream_services'])} |",
        f"| Rollback Reversibility | `{manifest['rollback_reversibility']}` |",
        f"| Data-Impact Digest (SHA-256) | `{manifest['data_impact_digest'][:16]}` |",
    ])


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="GOV-DATA-14 Data Impact Manifest Generator")
    ap.add_argument("--files-json", required=True)
    ap.add_argument("--out-md", default="")
    ap.add_argument("--out-json", default="")
    args = ap.parse_args(argv)
    manifest = build_data_impact_manifest(json.loads(pathlib.Path(args.files_json).read_text(encoding="utf-8")))
    md = render_data_impact_markdown(manifest)
    if args.out_json:
        pathlib.Path(args.out_json).write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    if args.out_md:
        pathlib.Path(args.out_md).write_text(md + "\n", encoding="utf-8", newline="\n")
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
