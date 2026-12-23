#!/usr/bin/env python3
"""Deterministic GOV-DATA-14 (DATA-01..03) Data Sovereignty & Architect DDL Lock Gate."""
from __future__ import annotations

import argparse, json, pathlib, re, sys
from typing import Any

ARCHITECT_LOGIN, ARCHITECT_CITIZEN_ID = "hosseinqadiri", "HM-2000001"
ARCHITECT_DATA_TOKEN = "[ARCHITECT-DATA-APPROVED: HM-2000001]"
HOLD_STATUS = "HOLD: ARCHITECT_DATA_ARBITRATION_REQUIRED"
ARBITRATION_LABEL = "arbitration:architect-data-review"

_EXCL_RE = re.compile(
    r"(?:^|/)(?:tests?|__tests__|fixtures?|testdata|mocks?|data_sovereignty_gate\.py|data_impact_manifest\.py|"
    r"data-sovereignty-guard\.js|governance-constitution\.json|CONSTITUTION\.md)(?:/|$)|"
    r"\.(?:test|spec)\.[a-z0-9]+$|(?:^|/)test_[^/]+\.py$|_test\.(?:go|py)$", re.I,
)
_DATA_CLASS_PATTERNS = (
    ("ledger", re.compile(r"(?:^|/)ledgers?/.*\.json$", re.I)),
    ("sql", re.compile(r"\.sql$", re.I)),
    ("migration", re.compile(r"(?:^|/)(?:migrations?|migrate)/", re.I)),
    ("seeder", re.compile(r"(?:^|/)(?:seeders?|seeds?)/|seeder|(?:^|/)seed[._]", re.I)),
    ("schema_model", re.compile(r"\.prisma$|drizzle\.config\.|(?:^|/)schema(?:/[^/]+)?\.ts$|(?:^|/)models/[^/]+\.(?:php|go|py)$", re.I)),
    ("cli_hook", re.compile(r"(?:^|/)(?:app/console/commands|cmd|commands|cli)/|(?:^|/)scripts/[^/]*(?:seed|migrat|backfill)", re.I)),
)
_DATA01_RE = re.compile(
    r"\b(?:citizen_levels?|citizen_level|level_id|xp|points?|scores?|rgb_\w*|wallets?|\w*_balances?|balance|"
    r"vod_\w*|vods|parcels?|digital_assets?|psc_\w*|psd_\w*|merkle_\w*|nfts?|entitlements?)\b", re.I,
)
_DATA02_RE = re.compile(
    r"\b(?:asset_valuations?|pricing_\w*|treasury_rates?|valuation_\w*|articles?|news|posts?|faqs?|"
    r"questions?|answers?|products?|categories|events?|citizen_profiles?)\b", re.I,
)
_WRITE_RE = re.compile(
    r"\b(?:UPDATE\s+\S+\s+SET|INSERT\s+INTO|DELETE\s+FROM|TRUNCATE|REPLACE\s+INTO|UPSERT)\b|"
    r"->(?:update|increment|decrement|insert|upsert|delete|forceDelete|truncate|create|save)\s*\(|"
    r"\bDB::(?:table|statement|update|insert|delete)\b|::create\s*\(|"
    r"\.(?:update|updateMany|upsert|create|createMany|delete|deleteMany|Save|Create|Updates?|UpdateColumn|Delete|Exec)\s*\(|"
    r"\bdb\.(?:insert|update|delete)\s*\(", re.I,
)
_READ_ONLY_RE = re.compile(r"^\s*(?:SELECT\b|--|//|/\*|\*|#)", re.I)
_DDL_STRUCT_RE = re.compile(r"\bALTER\s+TABLE\b.*\bADD\s+(?:COLUMN\s+)?\b|\bCREATE\s+(?:UNIQUE\s+)?INDEX\b", re.I)
_DATA03_REQ_RE = re.compile(
    r"\b(?:CREATE\s+TABLE|DROP\s+TABLE|RENAME\s+TABLE|DROP\s+COLUMN|ALTER\s+COLUMN|MODIFY\s+COLUMN|TRUNCATE|DELETE\s+FROM)\b|"
    r"\bALTER\s+TABLE\s+\S+\s+RENAME\b|Schema::(?:create|drop\w*|rename)\s*\(|->(?:dropColumn|renameColumn)\s*\(|"
    r"->change\s*\(\)|^\s*model\s+\w+\s*\{|\b(?:pgTable|sqliteTable|mysqlTable|createTable|dropTable)\s*\(|"
    r"\bAutoMigrate\s*\(|Migrator\(\)\.(?:CreateTable|DropTable|RenameTable|DropColumn|AlterColumn)\b", re.I,
)
_DATA03_DML_RE = re.compile(r"\b(?:INSERT\s+INTO|UPDATE\s+\S+\s+SET)\b", re.I)
_ADDITIVE_RE = re.compile(
    r"\bADD\s+(?:COLUMN\s+)?\w+|\bCREATE\s+(?:UNIQUE\s+)?INDEX\b|\$table->\w+\([^)]*\)->(?:nullable|default)\s*\(|\$table->index\s*\(", re.I,
)


def classify_data_file(path: str) -> str | None:
    norm = (path or "").replace("\\", "/").lstrip("./")
    return None if (not norm or _EXCL_RE.search(norm)) else next((c for c, rx in _DATA_CLASS_PATTERNS if rx.search(norm)), None)


def has_verified_architect_approval(reviews: list[dict[str, Any]] | None, head_sha: str) -> bool:
    return bool(head_sha and reviews) and any(
        str(r.get("author") or (r.get("user") or {}).get("login") or "").lower() == ARCHITECT_LOGIN
        and str(r.get("state") or "").upper() == "APPROVED"
        and str(r.get("commit_id") or "") == head_sha
        and ARCHITECT_DATA_TOKEN in str(r.get("body") or "")
        for r in (reviews or [])
    )


def _added_lines_from_patch(patch: str) -> list[tuple[int, str]]:
    out, cur = [], 0
    for raw in (patch or "").splitlines():
        if raw.startswith("@@"):
            m = re.search(r"\+(\d+)", raw)
            cur = int(m.group(1)) if m else cur
        elif raw.startswith("+") and not raw.startswith("+++"):
            out.append((cur, raw[1:]))
            cur += 1
        elif not raw.startswith("-"):
            cur += 1
    return out


def scan_pr_files(files: list[dict[str, Any]], reviews: list[dict[str, Any]] | None = None, head_sha: str = "") -> dict[str, Any]:
    vetoes, data03_reasons, additive_hits, data_files = [], [], [], []
    for f in files or []:
        path = str(f.get("filename") or f.get("path") or "")
        cls = classify_data_file(path)
        if not cls:
            continue
        data_files.append(path)
        if cls == "ledger":
            continue
        lines = [(i + 1, ln) for i, ln in enumerate(f["added_lines"])] if "added_lines" in f else _added_lines_from_patch(str(f.get("patch") or ""))
        for lineno, text in lines:
            if _READ_ONLY_RE.match(text):
                continue
            is_write = bool(_WRITE_RE.search(text)) and not bool(_DDL_STRUCT_RE.search(text))
            if is_write and _DATA01_RE.search(text):
                vetoes.append({"rule_code": "DATA-01", "file": path, "line": lineno, "message": "Forbidden citizen level/XP/digital asset mutation (GOV-DATA-14)."})
            if is_write and _DATA02_RE.search(text):
                vetoes.append({"rule_code": "DATA-02", "file": path, "line": lineno, "message": "Forbidden admin valuation or platform content mutation (GOV-DATA-14)."})
            nn = bool(re.search(r"\bADD\s+(?:COLUMN\s+)?\w+.*\bNOT\s+NULL\b", text, re.I)) and not bool(re.search(r"\bDEFAULT\b", text, re.I))
            if _DATA03_REQ_RE.search(text) or nn or (cls in {"sql", "migration", "seeder", "cli_hook"} and _DATA03_DML_RE.search(text)):
                data03_reasons.append({"file": path, "line": lineno, "excerpt": text.strip()[:120]})
            elif _ADDITIVE_RE.search(text):
                additive_hits.append(f"{path}:{lineno}")

    architect_ok = has_verified_architect_approval(reviews, head_sha)
    data03_status = "REQUIRES_ARCHITECT_ARBITRATION" if data03_reasons else ("ADDITIVE_SAFE" if additive_hits else "NONE")
    data03_blocked = data03_status == "REQUIRES_ARCHITECT_ARBITRATION" and not architect_ok
    veto_codes = sorted({v["rule_code"] for v in vetoes} | ({"DATA-03"} if data03_blocked else set()))
    return {
        "law_id": "GOV-DATA-14", "passed": not vetoes and not data03_blocked, "blocked": bool(vetoes or data03_blocked),
        "veto_codes": veto_codes, "vetoes": vetoes, "data03_status": data03_status, "data03_blocked": data03_blocked,
        "architect_approved": architect_ok, "hold_status": HOLD_STATUS if data03_blocked else None,
        "arbitration_label": ARBITRATION_LABEL if data03_blocked else None,
        "data03_reasons": data03_reasons, "additive_hits": additive_hits, "data_files": sorted(set(data_files)),
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="GOV-DATA-14 Data Sovereignty Gate")
    ap.add_argument("--files-json", required=True)
    ap.add_argument("--reviews-json", default="")
    ap.add_argument("--head-sha", default="")
    ap.add_argument("--out-json", default="")
    a = ap.parse_args(argv)
    files = json.loads(pathlib.Path(a.files_json).read_text(encoding="utf-8"))
    reviews = json.loads(pathlib.Path(a.reviews_json).read_text(encoding="utf-8")) if a.reviews_json else []
    res = scan_pr_files(files, reviews=reviews, head_sha=a.head_sha)
    out = json.dumps(res, ensure_ascii=False, indent=2)
    if a.out_json:
        pathlib.Path(a.out_json).write_text(out + "\n", encoding="utf-8", newline="\n")
    print(out)
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
