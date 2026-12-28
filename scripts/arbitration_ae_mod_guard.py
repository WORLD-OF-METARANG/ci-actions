#!/usr/bin/env python3
"""Living Constitution GOV-MODULAR-07 (AE-MOD-01..AE-SIM-04) Diff & File Guard (<= 130 LOC)."""
from __future__ import annotations

import pathlib
import re
from typing import Any

TEST_FILE_RE = re.compile(
    r"^(?!.*(?:^|/)__pycache__/)(?!.*\.py[co]$).*(?:(?:^|/)(?:__tests__|tests?)/|"
    r"(?:^|/)(?:test_|spec_)|"
    r"(?:^|/)(?:tests?|specs?)\.[a-zA-Z0-9]+$|"
    r"(?:[._-](?:tests?|specs?)\.)|"
    r"(?:(?:Test|Tests|Spec|Specs)\.[a-zA-Z0-9]+$)|"
    r"(?:\.t\.sol$))",
    re.IGNORECASE,
)
GS_MAX_LOC = 140
NEW_OPERATIONAL_SCRIPT_MAX_LOC = 300
OPERATIONAL_SCRIPT_RE = re.compile(r"^scripts/.*\.(?:py|js|mjs|cjs|sh|gs)$", re.IGNORECASE)
HARDCODED_REPO_COUNT_RE = re.compile(
    r"(?:\b(?:39|40|41)\s+repositor(?:y|ies)\b|\b(?:TOTAL_REPOS|REPO_COUNT|ACTIVE_REPOS)\s*=\s*(?:39|40|41)\b)",
    re.IGNORECASE,
)
HARDCODED_SHEET_HEADERS_RE = re.compile(r"\b(?:const|let|var)\s+[A-Z0-9_]*HEADERS\s*=\s*\[")
GS_TAB_SYNC_FN_RE = re.compile(r"^\s*function\s+sync[A-Z][A-Za-z0-9_]*\s*\(", re.MULTILINE)
SHEETS_SIMULATOR_TEST_RE = re.compile(
    r"(?:sheets[-_]?modules[-_]?simulator|spreadsheetapp[-_]?sim).*\.(?:test\.)?m?js$",
    re.IGNORECASE,
)
STATIC_REPO_SLUG_ARRAY_RE = re.compile(
    r"""\[\s*(?:["'](?:WORLD-OF-METARANG/)?(?:web-nextjs|app-reactjs|sso-web|sso-core|core-microservices|task-hub|ci-actions|audit-engine|executive-specs|github-bale-router|multiverse-foundation|shared-sdk|shared-contracts)["']\s*,\s*){5,}""",
    re.IGNORECASE,
)
AE_MOD_EXEMPT_NAMES = frozenset({
    "arbitration_quorum_gate.py",
    "arbitration-council.js",
    "modular_anti_hardcode_auditor.py",
    "cross_repo_contract_arbiter.py",
    "deterministic_spec_auditor.py",
})


def _extract_added_lines(patch: str) -> list[str]:
    return [ln[1:] for ln in (patch or "").splitlines() if ln.startswith("+") and not ln.startswith("+++")]


def _extract_removed_lines(patch: str) -> list[str]:
    return [ln[1:] for ln in (patch or "").splitlines() if ln.startswith("-") and not ln.startswith("---")]


def _evaluate_ae_mod_rules(
    files: list[dict[str, Any]],
    *,
    is_bot: bool = False,
    sheets_simulator_passed: bool | None = None,
) -> list[tuple[str, str]]:
    """Enforce Living Constitution rules AE-MOD-01, AE-HC-02, AE-ISO-03, AE-SIM-04."""
    results: list[tuple[str, str]] = []
    active_paths = [str(f.get("filename") or "") for f in files if str(f.get("status") or "") != "removed"]
    touches_gs_or_contract = any(
        p.lower().endswith(".gs") or p.lower().endswith("master-sheet-contract.json") for p in active_paths
    )
    for f in files:
        fname, status = str(f.get("filename") or ""), str(f.get("status") or "")
        if not fname or status == "removed":
            continue
        low, base = fname.lower(), pathlib.Path(fname).name
        is_non_code = (
            low.endswith((".md", ".txt", ".json", ".yml", ".yaml", ".toml", ".lock"))
            or low.startswith(("schema/", "ledger/", "docs/", "catalog/", "audits/"))
            or bool(TEST_FILE_RE.search(fname))
            or base in AE_MOD_EXEMPT_NAMES
        )
        added_lines = _extract_added_lines(str(f.get("patch") or ""))
        content = f.get("content")
        scan_text = str(content) if content is not None else "\n".join(added_lines)
        loc = (
            len(str(content).splitlines()) if content is not None
            else int(f["line_count"]) if f.get("line_count") is not None
            else int(f.get("additions") or len(added_lines))
        )
        if low.endswith(".gs") and loc > GS_MAX_LOC:
            results.append(("AE-MOD-01", f"AE-MOD-01: Apps Script module `{fname}` has {loc} LOC (exceeds `<= {GS_MAX_LOC}` LOC ceiling)."))
        elif status == "added" and OPERATIONAL_SCRIPT_RE.match(fname) and not is_non_code and not low.endswith(".gs") and loc > NEW_OPERATIONAL_SCRIPT_MAX_LOC:
            results.append(("AE-MOD-01", f"AE-MOD-01: New operational script `{fname}` has {loc} LOC (exceeds `<= {NEW_OPERATIONAL_SCRIPT_MAX_LOC}` LOC ceiling)."))
        if is_non_code:
            continue
        hc_hits: list[str] = []
        if HARDCODED_REPO_COUNT_RE.search(scan_text):
            hc_hits.append("hardcoded org repository count (39/40/41)")
        if STATIC_REPO_SLUG_ARRAY_RE.search(scan_text):
            hc_hits.append("static repo-slug array outside schema/")
        if low.endswith(".gs") and HARDCODED_SHEET_HEADERS_RE.search(scan_text):
            hc_hits.append("hardcoded sheet column header map inside .gs")
        if hc_hits:
            results.append(("AE-HC-02", f"AE-HC-02: `{fname}` violates anti-hardcode invariant ({'; '.join(hc_hits)})."))
        if low.endswith(".gs"):
            sync_fns = GS_TAB_SYNC_FN_RE.findall(scan_text)
            mixes_planes = "UrlFetchApp.fetch(" in scan_text and "ScriptApp.newTrigger(" in scan_text and ".setValues(" in scan_text
            if len(sync_fns) >= 3 or mixes_planes:
                results.append(("AE-ISO-03", f"AE-ISO-03: `{fname}` violates single-responsibility isolation ({len(sync_fns)} tab sync routines or mixed fetch/trigger/write planes)."))
    if touches_gs_or_contract and not is_bot and sheets_simulator_passed is not True:
        results.append(("AE-SIM-04", "AE-SIM-04: PR modifies `.gs` or `master-sheet-contract.json` without a verified Node `vm` `SpreadsheetApp` simulator test execution pass (`sheets_simulator_passed: true`)."))
    return results
