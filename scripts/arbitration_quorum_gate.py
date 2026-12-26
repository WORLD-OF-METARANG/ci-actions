#!/usr/bin/env python3
"""
WORLD-OF-METARANG Control-Plane 5-Vault Governance Arbitration Council Gate
+ Deterministic TH-04 Priority-Lease Queue + Cross-Repo Consumer Arbiters.

Task-UID: MR-STAGE1-CROSSREPO-ARBITER-TH04-AND-DOSSIER-LINKS

Evaluates a Pull Request across 5 specialized control-plane arbiters plus
dynamic downstream consumer arbiters (`arbiter:consumer:<repo>`):
  1. arbiter:task-hub                 — Task-UID scope (with Dependabot MR-MAINT-DEPS auto-bind),
                                        sub-issue linkage, TH-04 deterministic Priority-Lease
  2. arbiter:ci-actions               — Workflow/action integrity, secret hygiene, non-bypass compliance
  3. arbiter:repo-topology-code-graph — Cross-repo contract parity (shared-contracts, blockchain-abi) & blast radius
  4. arbiter:audit-engine             — 10-layer stability regression & test/guard deletion detection
  5. arbiter:executive-specs-docs     — Architectural charter compliance & monotonic METARANG-DOC-REV anti-downgrade
  6+. arbiter:consumer:<repo>         — Downstream consumer API/DTO/contract non-breakage & LOCKSTEP_READY gate

If ANY arbiter casts a VETO, the aggregate verdict is VETO (blocking merge).
"""

from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import importlib.util
import json
import os
import pathlib
import re
import sys
from typing import Any

# Load sibling cross_repo_contract_arbiter safely even when invoked via runpy.run_path
_SIBLING_CONSUMER_ARBITER_PATH = pathlib.Path(__file__).resolve().parent / "cross_repo_contract_arbiter.py"
if _SIBLING_CONSUMER_ARBITER_PATH.is_file():
    _spec = importlib.util.spec_from_file_location("cross_repo_contract_arbiter", _SIBLING_CONSUMER_ARBITER_PATH)
    _consumer_mod = importlib.util.module_from_spec(_spec)  # type: ignore[arg-type]
    assert _spec and _spec.loader
    _spec.loader.exec_module(_consumer_mod)
    evaluate_consumer_arbiters = _consumer_mod.evaluate_consumer_arbiters
else:  # pragma: no cover
    evaluate_consumer_arbiters = None  # type: ignore[assignment]

# Load sibling auth_contract_gate (CI-05) safely even when invoked via runpy.run_path
_SIBLING_AUTH_GATE_PATH = pathlib.Path(__file__).resolve().parent / "auth_contract_gate.py"
if _SIBLING_AUTH_GATE_PATH.is_file():
    _auth_spec = importlib.util.spec_from_file_location("auth_contract_gate", _SIBLING_AUTH_GATE_PATH)
    _auth_mod = importlib.util.module_from_spec(_auth_spec)  # type: ignore[arg-type]
    assert _auth_spec and _auth_spec.loader
    _auth_spec.loader.exec_module(_auth_mod)
    scan_auth_contract_pr_files = _auth_mod.scan_pr_files
else:  # pragma: no cover
    scan_auth_contract_pr_files = None  # type: ignore[assignment]

# Load sibling dependabot_policy safely even when invoked via runpy.run_path
_SIBLING_DEP_POLICY_PATH = pathlib.Path(__file__).resolve().parent / "dependabot_policy.py"
if _SIBLING_DEP_POLICY_PATH.is_file():
    _dep_spec = importlib.util.spec_from_file_location("dependabot_policy", _SIBLING_DEP_POLICY_PATH)
    _dep_mod = importlib.util.module_from_spec(_dep_spec)  # type: ignore[arg-type]
    assert _dep_spec and _dep_spec.loader
    _dep_spec.loader.exec_module(_dep_mod)
    DEPENDABOT_USER_ID = _dep_mod.DEPENDABOT_USER_ID
    is_verified_dependabot_actor = _dep_mod.is_verified_dependabot_actor
    evaluate_dependabot_manifest_scope = _dep_mod.evaluate_dependabot_manifest_scope
else:  # pragma: no cover
    DEPENDABOT_USER_ID = 49699333
    is_verified_dependabot_actor = None  # type: ignore[assignment]
    evaluate_dependabot_manifest_scope = None  # type: ignore[assignment]

# Load sibling privilege_escalation_gate (GOV-PRIV-13) safely even when invoked via runpy.run_path
_SIBLING_PRIV_GATE_PATH = pathlib.Path(__file__).resolve().parent / "privilege_escalation_gate.py"
if _SIBLING_PRIV_GATE_PATH.is_file():
    _priv_spec = importlib.util.spec_from_file_location("privilege_escalation_gate", _SIBLING_PRIV_GATE_PATH)
    _priv_mod = importlib.util.module_from_spec(_priv_spec)  # type: ignore[arg-type]
    assert _priv_spec and _priv_spec.loader
    _priv_spec.loader.exec_module(_priv_mod)
    scan_privilege_escalation_pr_files = _priv_mod.scan_pr_files
else:  # pragma: no cover
    scan_privilege_escalation_pr_files = None  # type: ignore[assignment]

_SIBLING_DATA_GATE_PATH = pathlib.Path(__file__).resolve().parent / "data_sovereignty_gate.py"
_SIBLING_DATA_MANIFEST_PATH = pathlib.Path(__file__).resolve().parent / "data_impact_manifest.py"
if _SIBLING_DATA_GATE_PATH.is_file() and _SIBLING_DATA_MANIFEST_PATH.is_file():
    _dg_spec = importlib.util.spec_from_file_location("data_sovereignty_gate", _SIBLING_DATA_GATE_PATH)
    _dg_mod = importlib.util.module_from_spec(_dg_spec)  # type: ignore[arg-type]
    assert _dg_spec and _dg_spec.loader
    _dg_spec.loader.exec_module(_dg_mod)
    scan_data_sovereignty_pr_files = _dg_mod.scan_pr_files
    _dm_spec = importlib.util.spec_from_file_location("data_impact_manifest", _SIBLING_DATA_MANIFEST_PATH)
    _dm_mod = importlib.util.module_from_spec(_dm_spec)  # type: ignore[arg-type]
    assert _dm_spec and _dm_spec.loader
    _dm_spec.loader.exec_module(_dm_mod)
    build_data_impact_manifest = _dm_mod.build_data_impact_manifest
    render_data_impact_markdown = _dm_mod.render_data_impact_markdown
else:  # pragma: no cover
    scan_data_sovereignty_pr_files = None  # type: ignore[assignment]
    build_data_impact_manifest = None  # type: ignore[assignment]
    render_data_impact_markdown = None  # type: ignore[assignment]

_SIBLING_AUTON_DOMAIN_PATH = pathlib.Path(__file__).resolve().parent / "autonomy_domain_guard.py"
_SIBLING_AUTON_LIFECYCLE_PATH = pathlib.Path(__file__).resolve().parent / "autonomy_lifecycle_gate.py"
if _SIBLING_AUTON_DOMAIN_PATH.is_file() and _SIBLING_AUTON_LIFECYCLE_PATH.is_file():
    _ad_spec = importlib.util.spec_from_file_location("autonomy_domain_guard", _SIBLING_AUTON_DOMAIN_PATH)
    _ad_mod = importlib.util.module_from_spec(_ad_spec)  # type: ignore[arg-type]
    assert _ad_spec and _ad_spec.loader
    _ad_spec.loader.exec_module(_ad_mod)
    is_verified_bot_1001 = _ad_mod.is_verified_bot_1001
    evaluate_autonomy_domain_guard = _ad_mod.evaluate_autonomy_domain_guard
    _al_spec = importlib.util.spec_from_file_location("autonomy_lifecycle_gate", _SIBLING_AUTON_LIFECYCLE_PATH)
    _al_mod = importlib.util.module_from_spec(_al_spec)  # type: ignore[arg-type]
    assert _al_spec and _al_spec.loader
    _al_spec.loader.exec_module(_al_mod)
    evaluate_autonomy_lifecycle_gate = _al_mod.evaluate_autonomy_lifecycle_gate
else:  # pragma: no cover
    is_verified_bot_1001 = None  # type: ignore[assignment]
    evaluate_autonomy_domain_guard = None  # type: ignore[assignment]
    evaluate_autonomy_lifecycle_gate = None  # type: ignore[assignment]

ARBITER_IDS = (
    "arbiter:task-hub",
    "arbiter:ci-actions",
    "arbiter:repo-topology-code-graph",
    "arbiter:audit-engine",
    "arbiter:executive-specs-docs",
)

TRUSTED_K6_EVIDENCE_AUTHORS = frozenset({
    "github-actions[bot]",
    "world-of-metarang-governance-app[bot]",
})

TRUSTED_AUTOMERGE_ACTORS = frozenset({
    "world-of-metarang-governance-app[bot]",
    "github-actions[bot]",
})

README_LOCALE_RE = re.compile(r"(?:^|/)README(?:\.[a-z]{2,5})?\.md$")

BYPASS_PATTERNS = (
    re.compile(r"\bnosemgrep\b", re.IGNORECASE),
    re.compile(r"#\s*nosec\b", re.IGNORECASE),
    re.compile(r"\bgitleaks:allow\b", re.IGNORECASE),
    re.compile(r"secrets\s*:\s*inherit\b", re.IGNORECASE),
    re.compile(r"--no-verify\b", re.IGNORECASE),
)

DOC_REV_RE = re.compile(
    r"<!--\s*METARANG-DOC-REV:\s*([0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z)\s*\|\s*([A-Za-z0-9._-]+)\s*-->"
)

TASK_UID_RE = re.compile(r"\b(?:EP|MR)-[A-Z0-9-]+\b", re.IGNORECASE)
VALID_LINK_RE = re.compile(
    r"(?:Closes|Fixes|Resolves|Refs)\s+\[?(?:(?:WORLD-OF-METARANG/)?([a-z0-9._-]+))?#(\d+)\]?",
    re.IGNORECASE,
)
MISSING_HASH_RE = re.compile(
    r"(?:Closes|Fixes|Resolves|Refs)\s+(?:WORLD-OF-METARANG/)?task-hub(\d+)\b",
    re.IGNORECASE,
)

CRITICAL_CONTRACT_REPOS = {"shared-contracts", "blockchain-abi", "shared-sdk", "i18n-engine"}
SECURITY_GUARD_PATH_RE = re.compile(
    r"(?:^\.github/workflows/metarang-core\.yml$|^configs/gate-status\.json$|^configs/semgrep-custom-rules\.yml$|^configs/gitleaks\.toml$)"
)
TEST_FILE_RE = re.compile(
    r"^(?!.*(?:^|/)__pycache__/)(?!.*\.py[co]$).*(?:(?:^|/)(?:__tests__|tests?)/|"
    r"(?:^|/)(?:test_|spec_)|"
    r"(?:^|/)(?:tests?|specs?)\.[a-zA-Z0-9]+$|"
    r"(?:[._-](?:tests?|specs?)\.)|"
    r"(?:(?:Test|Tests|Spec|Specs)\.[a-zA-Z0-9]+$)|"
    r"(?:\.t\.sol$))",
    re.IGNORECASE,
)
RUNTIME_CODE_RE = re.compile(
    r"\.(?:js|mjs|cjs|ts|tsx|py|go|php|sol|cs)$",
    re.IGNORECASE,
)
BUGFIX_BRANCH_RE = re.compile(r"^(?:fix|bugfix|hotfix)/", re.IGNORECASE)
BUGFIX_TITLE_RE = re.compile(r"^fix(?:\([^)]*\))?!?:", re.IGNORECASE)
STAGING_PROMOTE_RE = re.compile(r"^promote\s+staging\s+to\s+main\b", re.IGNORECASE)
PROMOTE_HEAD_BRANCH_RE = re.compile(r"^promote/[A-Za-z0-9._-]+$", re.IGNORECASE)
STAGE_K6_EVIDENCE_RE = re.compile(r"<!--\s*METARANG-STAGE-K6-EVIDENCE\s+(\{.*?\})\s*-->", re.DOTALL)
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


def _evaluate_ae_mod_rules(
    files: list[dict[str, Any]],
    *,
    is_bot: bool = False,
    sheets_simulator_passed: bool | None = None,
) -> list[tuple[str, str]]:
    """Enforce Living Constitution v2.3.0 rules AE-MOD-01, AE-HC-02, AE-ISO-03, AE-SIM-04."""
    results: list[tuple[str, str]] = []
    active_paths = [str(f.get("filename") or "") for f in files if str(f.get("status") or "") != "removed"]
    touches_gs_or_contract = any(
        p.lower().endswith(".gs") or p.lower().endswith("master-sheet-contract.json")
        for p in active_paths
    )
    touches_simulator_test = any(SHEETS_SIMULATOR_TEST_RE.search(p) for p in active_paths)

    for f in files:
        fname = str(f.get("filename") or "")
        status = str(f.get("status") or "")
        if not fname or status == "removed":
            continue
        low = fname.lower()
        base = pathlib.Path(fname).name
        is_non_code = (
            low.endswith((".md", ".txt", ".json", ".yml", ".yaml", ".toml", ".lock"))
            or low.startswith(("schema/", "ledger/", "docs/", "catalog/", "audits/"))
            or bool(TEST_FILE_RE.search(fname))
            or base in AE_MOD_EXEMPT_NAMES
        )
        patch = str(f.get("patch") or "")
        content = f.get("content")
        added_lines = _extract_added_lines(patch)
        scan_text = str(content) if content is not None else "\n".join(added_lines)
        loc = (
            len(str(content).splitlines())
            if content is not None
            else int(f.get("line_count")) if f.get("line_count") is not None
            else int(f.get("additions") or len(added_lines))
        )

        if low.endswith(".gs") and loc > GS_MAX_LOC:
            results.append((
                "AE-MOD-01",
                f"AE-MOD-01: Apps Script module `{fname}` has {loc} LOC (exceeds `<= {GS_MAX_LOC}` LOC ceiling).",
            ))
        elif (
            status == "added"
            and OPERATIONAL_SCRIPT_RE.match(fname)
            and not is_non_code
            and not low.endswith(".gs")
            and loc > NEW_OPERATIONAL_SCRIPT_MAX_LOC
        ):
            results.append((
                "AE-MOD-01",
                f"AE-MOD-01: New operational script `{fname}` has {loc} LOC (exceeds `<= {NEW_OPERATIONAL_SCRIPT_MAX_LOC}` LOC ceiling).",
            ))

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
            mixes_planes = (
                "UrlFetchApp.fetch(" in scan_text
                and "ScriptApp.newTrigger(" in scan_text
                and ".setValues(" in scan_text
            )
            if len(sync_fns) >= 3 or mixes_planes:
                results.append((
                    "AE-ISO-03",
                    f"AE-ISO-03: `{fname}` violates single-responsibility isolation ({len(sync_fns)} tab sync routines or mixed fetch/trigger/write planes).",
                ))

    if touches_gs_or_contract and not is_bot:
        if sheets_simulator_passed is not True:
            results.append((
                "AE-SIM-04",
                "AE-SIM-04: PR modifies `.gs` or `master-sheet-contract.json` without a verified Node `vm` `SpreadsheetApp` simulator test execution pass (`sheets_simulator_passed: true`).",
            ))

    return results



def _is_official_stage_promotion_pr(
    base_ref: str = "",
    head_ref: str = "",
    labels: set[str] | None = None,
    stage_branch: str = "staging",
) -> bool:
    """Return True for official Dokploy stage-to-main promotions (`staging -> main` or `promote/<TASK-UID> -> main`)."""
    base = str(base_ref or "").strip().lower()
    head = str(head_ref or "").strip()
    head_lower = head.lower()
    stage = str(stage_branch or "staging").strip().lower() or "staging"
    lbls = {str(x).strip().lower() for x in (labels or set()) if x}
    if base != "main":
        return False
    return (
        head_lower == stage
        or bool(PROMOTE_HEAD_BRANCH_RE.match(head))
        or "promotion:staging-to-main" in lbls
    )


def _extract_stage_k6_evidence(pr_body: str, pr_comments: list[dict[str, Any]] | None = None) -> dict[str, Any] | None:
    """Extract the latest valid JSON payload from trusted bot comments ONLY (never from pr_body)."""
    _ = pr_body  # Explicitly ignored to prevent PR-body spoofing of AUD-05 evidence (GAP-GOV-003)
    latest: dict[str, Any] | None = None
    for c in pr_comments or []:
        if not isinstance(c, dict):
            continue
        comment_author = str(c.get("author") or "").strip().lower()
        if comment_author not in TRUSTED_K6_EVIDENCE_AUTHORS:
            continue
        text = str(c.get("body") or "")
        for m in STAGE_K6_EVIDENCE_RE.finditer(text):
            try:
                parsed = json.loads(m.group(1))
                if isinstance(parsed, dict):
                    latest = parsed
            except json.JSONDecodeError:
                continue
    return latest


def _is_valid_workflow_run_id(val: Any) -> bool:
    if isinstance(val, bool) or val is None:
        return False
    if isinstance(val, int):
        return val > 0
    s = str(val).strip()
    return s.isdigit() and int(s) > 0


def _shas_match(actual_sha: str, expected_sha: str) -> bool:
    a = str(actual_sha or "").strip().lower()
    b = str(expected_sha or "").strip().lower()
    if not a or not b or len(min(a, b, key=len)) < 7:
        return False
    return a == b or a.startswith(b) or b.startswith(a)


def _extract_added_lines(patch: str) -> list[str]:
    added: list[str] = []
    for line in (patch or "").splitlines():
        if line.startswith("+") and not line.startswith("+++"):
            added.append(line[1:])
    return added


def _extract_removed_lines(patch: str) -> list[str]:
    removed: list[str] = []
    for line in (patch or "").splitlines():
        if line.startswith("-") and not line.startswith("---"):
            removed.append(line[1:])
    return removed


def _extract_task_uid(title: str = "", body: str = "") -> str:
    uid_line = re.search(r"\*?\*?Task-UIDs?:?\*?\*?:?\s*([^\n\r]+)", body or "", re.IGNORECASE)
    if uid_line:
        uids = TASK_UID_RE.findall(uid_line.group(1))
        if uids:
            return uids[0].upper()
    for text in (title or "", body or ""):
        uids = TASK_UID_RE.findall(text)
        if uids:
            return uids[0].upper()
    return ""


def _is_dependabot_pr(
    author: str = "",
    head_ref: str = "",
    labels: set[str] | None = None,
    is_dependabot_flag: bool = False,
    *,
    author_id: int | None = None,
    author_type: str = "",
    changed_files: list[str] | None = None,
) -> bool:
    """Verify authentic dependabot[bot] identity (GAP-GOV-004): never trust branch prefix or labels."""
    _ = (head_ref, labels, is_dependabot_flag)
    login = str(author or "").strip().lower()
    if login != "dependabot[bot]":
        return False
    if is_verified_dependabot_actor is not None:
        actor_ok = is_verified_dependabot_actor(
            login=login,
            user_id=author_id,
            user_type=author_type,
        )
    else:
        actor_ok = (author_id is not None and int(author_id) == DEPENDABOT_USER_ID) or str(author_type or "").strip().lower() == "bot"
    if not actor_ok:
        return False
    if changed_files is not None and len(changed_files) > 0 and evaluate_dependabot_manifest_scope is not None:
        scope_ok, _ = evaluate_dependabot_manifest_scope(changed_files)
        if not scope_ok:
            return False
    return True


def build_dependabot_maint_uid(repo: str) -> str:
    slug = re.sub(r"^WORLD-OF-METARANG/", "", str(repo or "REPO").strip(), flags=re.IGNORECASE)
    token = re.sub(r"[^A-Z0-9]+", "-", slug.upper()).strip("-") or "REPO"
    return f"MR-MAINT-DEPS-{token}"


def _severity_rank(title: str, body: str, labels: set[str]) -> int:
    """Higher integer means higher severity priority (CRITICAL=4, HIGH=3, MEDIUM=2, LOW=1, normal=0)."""
    text = f"{title}\n{body}".upper()
    if "tier:l4-architect" in labels or "CRITICAL" in text or "SEC-" in text or "security" in labels:
        return 4 if ("CRITICAL" in text or "tier:l4-architect" in labels) else 3
    if "tier:l3-advanced" in labels or "HIGH" in text or "bug" in labels:
        return 3
    if "tier:l2-standard" in labels or "MEDIUM" in text:
        return 2
    if "LOW" in text:
        return 1
    return 0


def _pr_priority_key(pr_meta: dict[str, Any]) -> tuple[int, int, int]:
    """Deterministic total-order priority tuple (smaller tuple = higher priority).

    Order:
      0 = Human PR with linked Task-UID (highest severity first, then lower PR number)
      1 = Human PR without Task-UID (lower PR number first)
      2 = Governance / automation bot PR (lower PR number first)
      3 = Dependabot / dependency bot PR (lower PR number first)
    """
    pr_num = int(pr_meta.get("pr_number") or pr_meta.get("prNumber") or 999999999)
    title = str(pr_meta.get("title") or "")
    body = str(pr_meta.get("body") or "")
    author = str(pr_meta.get("author") or "")
    head_ref = str(pr_meta.get("head_ref") or pr_meta.get("headRef") or "")
    raw_labels = pr_meta.get("labels") or []
    labels = {
        str(lbl.get("name") if isinstance(lbl, dict) else lbl or "").strip().lower()
        for lbl in raw_labels
        if lbl
    }
    author_id_raw = pr_meta.get("author_id") if pr_meta.get("author_id") is not None else pr_meta.get("authorId")
    author_id = int(author_id_raw) if author_id_raw is not None and str(author_id_raw).isdigit() else None
    author_type = str(pr_meta.get("author_type") or pr_meta.get("authorType") or "")
    if not author_type and author_id is None and author.strip().lower() == "dependabot[bot]" and bool(pr_meta.get("is_bot") or pr_meta.get("isBot") or pr_meta.get("is_dependabot") or pr_meta.get("isDependabot")):
        author_type = "Bot"
    is_dep = _is_dependabot_pr(
        author,
        head_ref,
        labels,
        False,
        author_id=author_id,
        author_type=author_type,
    )
    is_bot = bool(author_type.lower() == "bot" or is_dep or author.strip().lower() in TRUSTED_AUTOMERGE_ACTORS)
    task_uid = str(pr_meta.get("task_uid") or _extract_task_uid(title, body)).upper()
    has_real_uid = bool(task_uid) and not task_uid.startswith("MR-MAINT-DEPS-")

    if is_dep:
        tier = 3
    elif is_bot:
        tier = 2
    elif has_real_uid:
        tier = 0
    else:
        tier = 1

    sev = _severity_rank(title, body, labels)
    return (tier, -sev, pr_num)


DEPENDABOT_LEASE_TTL_SECONDS = 7 * 24 * 3600
FAILING_CI_CONCLUSIONS = {"failure", "timed_out", "cancelled", "action_required"}


def _extract_dependabot_package_scope(meta: dict[str, Any]) -> str:
    head_ref = str(meta.get("head_ref") or meta.get("headRef") or "").strip().lower()
    if head_ref.startswith("dependabot/"):
        parts = [p for p in head_ref.split("/") if p]
        if len(parts) >= 3:
            return "/".join(parts[1:])
    title = str(meta.get("title") or meta.get("pr_title") or "").strip().lower()
    m = re.search(r"\bbump\s+([a-z0-9@._/-]+)\s+from\b", title, re.IGNORECASE)
    return m.group(1) if m else ""


def _meta_is_verified_dependabot(meta: dict[str, Any]) -> bool:
    author = str(meta.get("author") or meta.get("pr_author") or "")
    head_ref = str(meta.get("head_ref") or meta.get("headRef") or "")
    author_id_raw = meta.get("author_id") if meta.get("author_id") is not None else meta.get("authorId")
    author_id = int(author_id_raw) if author_id_raw is not None and str(author_id_raw).isdigit() else None
    author_type = str(meta.get("author_type") or meta.get("authorType") or "")
    if not author_type and author_id is None and author.strip().lower() == "dependabot[bot]":
        author_type = "Bot"
    raw_files = meta.get("files")
    changed_files: list[str] | None = None
    if isinstance(raw_files, list) and raw_files:
        changed_files = [
            str(item.get("filename") if isinstance(item, dict) else item or "")
            for item in raw_files
            if item
        ]
    return _is_dependabot_pr(
        author,
        head_ref,
        None,
        False,
        author_id=author_id,
        author_type=author_type,
        changed_files=changed_files,
    )


def is_dependabot_lease_stale_or_failing(meta: dict[str, Any], now_utc: datetime | None = None) -> bool:
    raw_labels = meta.get("labels") or []
    labels = {
        str(lbl.get("name") if isinstance(lbl, dict) else lbl or "").strip().lower()
        for lbl in raw_labels
        if lbl
    }
    if not _meta_is_verified_dependabot(meta):
        return False

    if bool(meta.get("ci_failing") or meta.get("ciFailing")):
        return True
    if bool(meta.get("is_stale") or meta.get("isStale")):
        return True
    if bool(meta.get("draft")):
        return True

    conclusion = str(meta.get("ci_conclusion") or meta.get("ciConclusion") or "").strip().lower()
    if conclusion in FAILING_CI_CONCLUSIONS:
        return True

    mergeable_state = str(meta.get("mergeable_state") or meta.get("mergeableState") or "").strip().lower()
    if mergeable_state in {"dirty", "behind"}:
        return True

    if "arbitration:veto" in labels or "stale" in labels:
        return True

    updated_raw = str(meta.get("updated_at") or meta.get("updatedAt") or "").strip()
    if updated_raw:
        try:
            updated_dt = datetime.fromisoformat(updated_raw.replace("Z", "+00:00"))
            ref_now = now_utc or datetime.now(timezone.utc)
            if (ref_now - updated_dt).total_seconds() > DEPENDABOT_LEASE_TTL_SECONDS:
                return True
        except ValueError:
            pass
    return False


def _is_superseded_overlap(
    my_meta: dict[str, Any],
    other_meta: dict[str, Any],
    shared_files: list[str],
    stage_branch: str = "staging",
) -> str | None:
    """Return superseding classification if `other_meta` is superseded by `my_meta` (so `other` shouldn't block `my`)."""
    my_num = int(my_meta.get("pr_number") or 0)
    other_num = int(other_meta.get("pr_number") or 0)
    my_uid = str(my_meta.get("task_uid") or "").upper()
    other_uid = str(other_meta.get("task_uid") or "").upper()
    other_title = str(other_meta.get("title") or "")
    my_is_bot = bool(my_meta.get("is_bot"))
    other_is_bot = bool(other_meta.get("is_bot"))
    my_is_dep = _meta_is_verified_dependabot(my_meta)
    other_is_dep = _meta_is_verified_dependabot(other_meta)

    # TH-04 Promotion Protection (GOV-STAGE-11):
    # Official stage promotion PRs (`staging -> main` and `promote/<TASK-UID> -> main`)
    # MUST NEVER be classified as stale/superseded for auto-close; they queue cleanly instead.
    other_labels_raw = other_meta.get("labels") or []
    other_labels = {
        str(lbl.get("name") if isinstance(lbl, dict) else lbl or "").strip().lower()
        for lbl in other_labels_raw
        if lbl
    }
    if _is_official_stage_promotion_pr(
        base_ref=str(other_meta.get("base_ref") or other_meta.get("baseRef") or ""),
        head_ref=str(other_meta.get("head_ref") or other_meta.get("headRef") or ""),
        labels=other_labels,
        stage_branch=stage_branch,
    ):
        return None

    # 1. Exact duplicate Task-UID: newer human PR supersedes older duplicate PR
    if my_uid and other_uid and my_uid == other_uid and not my_uid.startswith("MR-MAINT-DEPS-"):
        if (not my_is_bot and other_is_bot) or (my_num > other_num):
            return "SUPERSEDED_SAME_TASK_UID"

    # 2. Stale bot or untyped legacy `Promote staging to main` PR overlapping `.github/workflows/metarang-core.yml` vs linked MR-FIX governance PR
    if ".github/workflows/metarang-core.yml" in shared_files and my_uid.startswith("MR-FIX-") and not my_is_bot:
        if STAGING_PROMOTE_RE.search(other_title) or (other_is_bot and other_num < my_num):
            return "SUPERSEDED_STALE_WORKFLOW_PR"

    # 3. Newer Dependabot PR targeting identical dependency scope supersedes older Dependabot PR
    if my_is_dep and other_is_dep and my_num > other_num:
        my_scope = _extract_dependabot_package_scope(my_meta)
        other_scope = _extract_dependabot_package_scope(other_meta)
        if my_scope and other_scope and my_scope == other_scope:
            return "SUPERSEDED_DEPENDABOT_PR"

    return None


def resolve_th04_priority_lease(
    my_pr: dict[str, Any],
    concurrent_overlaps: list[dict[str, Any]],
    stage_branch: str = "staging",
    now_utc: datetime | None = None,
) -> dict[str, Any]:
    """Resolve concurrent file overlaps deterministically: single LEASE-HOLDER vs TH-04-QUEUED followers."""
    active_blockers: list[dict[str, Any]] = []
    queued_followers: list[dict[str, Any]] = []
    superseded_prs: list[dict[str, Any]] = []
    released_dependabot_leases: list[dict[str, Any]] = []

    my_key = _pr_priority_key(my_pr)
    for ov in concurrent_overlaps or []:
        shared = list(ov.get("files") or [])
        if not shared:
            continue
        other_num = int(ov.get("pr_number") or ov.get("prNumber") or 0)
        other_author = str(ov.get("author") or "")
        other_head_ref = str(ov.get("head_ref") or ov.get("headRef") or "")
        other_author_id_raw = ov.get("author_id") if ov.get("author_id") is not None else ov.get("authorId")
        other_author_id = int(other_author_id_raw) if other_author_id_raw is not None and str(other_author_id_raw).isdigit() else None
        other_author_type = str(ov.get("author_type") or ov.get("authorType") or "")
        if not other_author_type and other_author_id is None and other_author.strip().lower() == "dependabot[bot]":
            other_author_type = "Bot"
        other_is_dep = _is_dependabot_pr(
            other_author,
            other_head_ref,
            None,
            False,
            author_id=other_author_id,
            author_type=other_author_type,
            changed_files=shared,
        )
        other_meta = {
            "pr_number": other_num,
            "title": ov.get("title") or ov.get("pr_title") or "",
            "body": ov.get("body") or ov.get("pr_body") or "",
            "author": other_author,
            "author_id": other_author_id,
            "author_type": other_author_type,
            "head_ref": other_head_ref,
            "base_ref": ov.get("base_ref") or ov.get("baseRef") or "",
            "labels": ov.get("labels") or [],
            "updated_at": ov.get("updated_at") or ov.get("updatedAt") or "",
            "draft": bool(ov.get("draft")),
            "ci_failing": bool(ov.get("ci_failing") or ov.get("ciFailing")),
            "ci_conclusion": ov.get("ci_conclusion") or ov.get("ciConclusion") or "",
            "mergeable_state": ov.get("mergeable_state") or ov.get("mergeableState") or "",
            "is_stale": bool(ov.get("is_stale") or ov.get("isStale")),
            "is_bot": bool(other_author_type.lower() == "bot" or other_is_dep or other_author.strip().lower() in TRUSTED_AUTOMERGE_ACTORS),
            "is_dependabot": other_is_dep,
            "task_uid": ov.get("task_uid") or _extract_task_uid(str(ov.get("title") or ""), str(ov.get("body") or "")),
        }

        superseded_reason = _is_superseded_overlap(my_pr, other_meta, shared, stage_branch=stage_branch)
        if superseded_reason:
            superseded_prs.append({
                "pr_number": other_num,
                "reason": superseded_reason,
                "files": shared,
            })
            continue

        # Stale, failing, draft, or vetoed dependabot[bot] PRs MUST NOT hold indefinite active file leases
        if other_is_dep and is_dependabot_lease_stale_or_failing(other_meta, now_utc=now_utc):
            released_dependabot_leases.append({
                "pr_number": other_num,
                "reason": "STALE_OR_FAILING_DEPENDABOT_LEASE",
                "files": shared,
            })
            continue

        # Check if THIS PR is superseded by the other PR
        reverse_superseded = _is_superseded_overlap(other_meta, my_pr, shared, stage_branch=stage_branch)
        if reverse_superseded:
            active_blockers.append({
                "pr_number": other_num,
                "files": shared,
                "priority_key": _pr_priority_key(other_meta),
                "superseded_by_other": True,
                "reason": reverse_superseded,
            })
            continue

        other_key = _pr_priority_key(other_meta)
        if other_key < my_key:
            active_blockers.append({
                "pr_number": other_num,
                "files": shared,
                "priority_key": other_key,
                "superseded_by_other": False,
            })
        else:
            queued_followers.append({
                "pr_number": other_num,
                "files": shared,
                "priority_key": other_key,
            })

    active_blockers.sort(key=lambda b: b["priority_key"])
    queued_followers.sort(key=lambda f: f["priority_key"])

    if not active_blockers:
        return {
            "status": "LEASE_HOLDER" if queued_followers else "ISOLATED",
            "lease_holder_pr": int(my_pr.get("pr_number") or 0),
            "active_blockers": [],
            "queued_followers": queued_followers,
            "superseded_prs": superseded_prs,
            "released_dependabot_leases": released_dependabot_leases,
        }

    winner = active_blockers[0]
    return {
        "status": "QUEUED_BEHIND_LEASE_HOLDER",
        "lease_holder_pr": winner["pr_number"],
        "active_blockers": active_blockers,
        "queued_followers": queued_followers,
        "superseded_prs": superseded_prs,
        "released_dependabot_leases": released_dependabot_leases,
    }


def evaluate_arbitration_quorum(context: dict[str, Any]) -> dict[str, Any]:
    """Evaluate all 5 control-plane arbiters + dynamic downstream consumer arbiters deterministically."""
    repo = str(context.get("repo") or "").strip()
    pr_number = int(context.get("pr_number") or context.get("prNumber") or 0)
    pr_title = str(context.get("pr_title") or "")
    pr_body = str(context.get("pr_body") or "")
    pr_author = str(context.get("pr_author") or context.get("author") or "")
    pr_head_ref = str(context.get("pr_head_ref") or context.get("head_ref") or "").strip()
    pr_base_ref = str(context.get("pr_base_ref") or context.get("base_ref") or "").strip()
    pr_head_sha = str(context.get("pr_head_sha") or context.get("head_sha") or "").strip()
    dokploy_stage_enabled = bool(context.get("dokploy_stage_enabled", False))
    stage_branch = str(context.get("stage_branch") or "staging").strip() or "staging"
    stage_head_sha = str(context.get("stage_head_sha") or "").strip()
    pr_comments: list[dict[str, Any]] = list(context.get("pr_comments") or [])
    pr_labels_raw = context.get("pr_labels") or context.get("labels") or []
    pr_labels = {
        str(lbl.get("name") if isinstance(lbl, dict) else lbl or "").strip().lower()
        for lbl in pr_labels_raw
        if lbl
    }
    files: list[dict[str, Any]] = list(context.get("files") or [])
    changed_paths = [str(f.get("filename") or "") for f in files if f.get("filename")]
    pr_author_id_raw = context.get("pr_author_id") if context.get("pr_author_id") is not None else context.get("author_id")
    pr_author_id = int(pr_author_id_raw) if pr_author_id_raw is not None and str(pr_author_id_raw).isdigit() else None
    pr_author_type = str(context.get("pr_author_type") or context.get("author_type") or "").strip()
    if not pr_author_type and pr_author_id is None and pr_author.strip().lower() == "dependabot[bot]" and bool(context.get("is_bot") or context.get("is_dependabot")):
        pr_author_type = "Bot"
    is_dependabot = _is_dependabot_pr(
        pr_author,
        pr_head_ref,
        pr_labels,
        False,
        author_id=pr_author_id,
        author_type=pr_author_type,
        changed_files=changed_paths,
    )
    is_trusted_automerge = (
        "automation:auto-merge" in pr_labels
        and pr_author.strip().lower() in TRUSTED_AUTOMERGE_ACTORS
    )
    is_bot_1001 = bool(
        is_verified_bot_1001 is not None and is_verified_bot_1001(pr_author, pr_author_type)
    )
    is_bot = bool(
        is_dependabot
        or is_trusted_automerge
        or pr_author_type.lower() == "bot"
        or pr_author.strip().lower() in TRUSTED_AUTOMERGE_ACTORS
        or (bool(context.get("is_bot", False)) and not pr_author_type and (not pr_author or pr_author.strip().lower().endswith("[bot]")))
    )
    is_exempt_bot = bool(is_bot and not is_bot_1001)
    concurrent_overlaps: list[dict[str, Any]] = list(context.get("concurrent_overlaps") or [])
    base_doc_revs: dict[str, str] = dict(context.get("base_doc_revs") or {})
    head_doc_revs: dict[str, str] = dict(context.get("head_doc_revs") or {})

    is_official_promotion = _is_official_stage_promotion_pr(
        base_ref=pr_base_ref,
        head_ref=pr_head_ref,
        labels=pr_labels,
        stage_branch=stage_branch,
    )
    is_bugfix_pr = (
        "bug" in pr_labels
        or bool(BUGFIX_BRANCH_RE.search(pr_head_ref))
        or bool(BUGFIX_TITLE_RE.search(pr_title.strip()))
    )
    modified_runtime_files = [
        str(f.get("filename") or "")
        for f in files
        if str(f.get("status") or "") != "removed"
        and RUNTIME_CODE_RE.search(str(f.get("filename") or ""))
        and not TEST_FILE_RE.search(str(f.get("filename") or ""))
    ]
    modified_runtime_outside_docs_ci = [
        fn for fn in modified_runtime_files
        if not fn.startswith((".github/", "docs/")) and not fn.lower().endswith(".md")
    ]

    resolved_task_uid = _extract_task_uid(pr_title, pr_body)
    auto_bound_maint_uid = ""
    if not resolved_task_uid and is_dependabot:
        auto_bound_maint_uid = build_dependabot_maint_uid(repo)
        resolved_task_uid = auto_bound_maint_uid

    votes: list[dict[str, Any]] = []

    # 1. arbiter:task-hub (with TH-01 Dependabot auto-bind, TH-04 Priority-Lease & TH-05 Stage-First Routing)
    th_findings: list[str] = []
    th_rule_codes: list[str] = []
    if not is_exempt_bot and not is_dependabot:
        uid_match = re.search(r"\*?\*?Task-UIDs?:?\*?\*?:?\s*([^\n\r]+)", pr_body, re.IGNORECASE)
        uids = TASK_UID_RE.findall(uid_match.group(1)) if uid_match else []
        if not uids:
            th_rule_codes.append("TH-01")
            th_findings.append("Missing valid Task-UID (EP-* or MR-*) in PR body.")
        missing_hash = MISSING_HASH_RE.search(pr_body)
        if missing_hash:
            th_rule_codes.append("TH-02")
            th_findings.append(
                f"Malformed Hub reference missing '#': use `Refs WORLD-OF-METARANG/task-hub#{missing_hash.group(1)}`."
            )
        if not VALID_LINK_RE.search(pr_body):
            th_rule_codes.append("TH-03")
            th_findings.append("Missing linked Hub/sub-issue reference (`Refs` or `Closes WORLD-OF-METARANG/task-hub#<N>`).")

        label_actors = {str(k): str(v).lower() for k, v in (context.get("label_actors") or {}).items()}
        hotfix_verified = (
            "hotfix:emergency-main" in pr_labels
            and (not label_actors or label_actors.get("hotfix:emergency-main") == "hosseinqadiri")
        )
        if "hotfix:emergency-main" in pr_labels and label_actors and label_actors.get("hotfix:emergency-main") != "hosseinqadiri":
            th_rule_codes.append("TH-05")
            th_findings.append(
                f"TH-05 (LABEL_SPOOF_VETO): Protected label `hotfix:emergency-main` was applied by `{label_actors.get('hotfix:emergency-main', 'unknown')}` — only `hosseinqadiri` may apply it."
            )
        if "override:architect" in pr_labels and label_actors and label_actors.get("override:architect") != "hosseinqadiri":
            th_rule_codes.append("TH-05")
            th_findings.append(
                f"TH-05 (LABEL_SPOOF_VETO): Protected label `override:architect` was applied by `{label_actors.get('override:architect', 'unknown')}` — only `hosseinqadiri` may apply it."
            )

        # TH-05 (GOV-STAGE-11): Stage-First runtime bugfix routing on Dokploy stage-enabled repos
        if (
            dokploy_stage_enabled
            and is_bugfix_pr
            and pr_base_ref.lower() == "main"
            and modified_runtime_outside_docs_ci
            and not hotfix_verified
            and not is_official_promotion
        ):
            th_rule_codes.append("TH-05")
            th_findings.append(
                f"TH-05 (GOV-STAGE-11): Runtime bugfix PR on Dokploy stage-enabled repo `{repo}` "
                f"targeted `main` directly ({', '.join(modified_runtime_outside_docs_ci[:4])}). "
                f"Retarget base branch to `{stage_branch}` first or apply `hotfix:emergency-main`."
            )

    th04_lease = resolve_th04_priority_lease(
        {
            "pr_number": pr_number,
            "title": pr_title,
            "body": pr_body,
            "author": pr_author,
            "head_ref": pr_head_ref,
            "base_ref": pr_base_ref,
            "labels": list(pr_labels),
            "is_bot": is_bot,
            "is_dependabot": is_dependabot,
            "task_uid": resolved_task_uid,
        },
        concurrent_overlaps,
        stage_branch=stage_branch,
    )
    if th04_lease["status"] == "QUEUED_BEHIND_LEASE_HOLDER":
        winner_num = th04_lease["lease_holder_pr"]
        top_files = th04_lease["active_blockers"][0]["files"]
        th_rule_codes.append("TH-04-QUEUED")
        th_findings.append(
            f"TH-04-QUEUED: Queued behind active Lease-Holder PR #{winner_num} on overlapping file(s): {', '.join(top_files[:5])}."
        )

    priv_violations: list[dict[str, Any]] = []
    if scan_privilege_escalation_pr_files is not None:
        priv_violations = scan_privilege_escalation_pr_files(files, is_bot=is_bot)
        for pv in priv_violations:
            if pv["rule_code"] == "PRIV-03":
                th_rule_codes.append("PRIV-03")
                th_findings.append(f"PRIV-03 (GOV-PRIV-13): `{pv['file']}:{pv['line']}` — {pv['message']}")
        if priv_violations:
            th_rule_codes.append("PRIV-04")
            th_findings.append(
                f"PRIV-04 (GOV-PRIV-13 ZERO_OVERRIDE): {len(priv_violations)} privilege escalation violation(s) detected — P0 Cyber-Security alert required (`5598386950`)."
            )

    data_sovereignty: dict[str, Any] = {}
    data_impact_manifest: dict[str, Any] | None = None
    if scan_data_sovereignty_pr_files is not None:
        data_sovereignty = scan_data_sovereignty_pr_files(
            files, reviews=context.get("pr_reviews") or [], head_sha=str(context.get("pr_head_sha") or "")
        )
        if build_data_impact_manifest is not None and data_sovereignty.get("data_files"):
            data_impact_manifest = build_data_impact_manifest(files)
        if data_sovereignty.get("data03_blocked"):
            th_rule_codes.append("DATA-03")
            th_findings.append(
                "DATA-03 (GOV-DATA-14 HOLD: ARCHITECT_DATA_ARBITRATION_REQUIRED): Table/column/row DDL or deletion requires verified APPROVED review by `hosseinqadiri` on exact `head_sha` carrying `[ARCHITECT-DATA-APPROVED: HM-2000001]`."
            )
        if data_sovereignty.get("data_files") and data_impact_manifest is None:
            th_rule_codes.append("DATA-04")
            th_findings.append("DATA-04 (GOV-DATA-14): Missing deterministic METARANG-DATA-IMPACT-MANIFEST for data/schema changes.")

    auton_domain: dict[str, Any] = {}
    if evaluate_autonomy_domain_guard is not None:
        auton_domain = evaluate_autonomy_domain_guard(context)
        for fmsg in auton_domain.get("findings") or []:
            if fmsg.startswith("AUTON-03"):
                th_rule_codes.append("AUTON-03")
                th_findings.append(fmsg)

    auton_lifecycle: dict[str, Any] = {}
    if evaluate_autonomy_lifecycle_gate is not None:
        auton_lifecycle = evaluate_autonomy_lifecycle_gate({
            **context,
            "is_bot_1001": is_bot_1001,
            "is_bugfix_pr": is_bugfix_pr,
            "pr_comments": pr_comments,
            "promotion_context": pr_base_ref.lower() == "main" and pr_head_ref.lower() == "staging",
            "stage_head_sha": stage_head_sha or pr_head_sha,
        })
        for fmsg in auton_lifecycle.get("findings") or []:
            th_rule_codes.append("AUTON-06")
            th_findings.append(fmsg)

    th_pass_notes: list[str] = []
    if auto_bound_maint_uid:
        th_pass_notes.append(f"Auto-bound Dependabot PR to maintenance tracker `{auto_bound_maint_uid}`.")
    if th04_lease["status"] == "LEASE_HOLDER":
        followers = ", ".join(f"#{f['pr_number']}" for f in th04_lease["queued_followers"])
        th_pass_notes.append(f"TH-04: PASS [Active Merge Lease Holder] (queued followers: {followers}).")
    elif not th_pass_notes:
        th_pass_notes.append("Task-UID, issue linkage, stage-first routing, and concurrent-PR isolation verified.")

    votes.append({
        "arbiter": "arbiter:task-hub",
        "domain": "Task-UID Scope, Linkage, Stage Routing & Concurrent Overlap",
        "vote": "VETO" if th_findings else "APPROVE",
        "rule_codes": sorted(set(th_rule_codes)) if th_findings else (["TH-04-LEASE"] if th04_lease["status"] == "LEASE_HOLDER" else ["TH-PASS"]),
        "reasons": th_findings or th_pass_notes,
    })

    # 2. arbiter:ci-actions (includes CI-05 Auth Contract Gate, GOV-PRIV-13, GOV-DATA-14 & GOV-AUTONOMY-15)
    ci_findings: list[str] = []
    ci_rule_codes: list[str] = []
    for f in files:
        fname = str(f.get("filename") or "")
        status = str(f.get("status") or "")
        patch = str(f.get("patch") or "")
        if status == "removed" and SECURITY_GUARD_PATH_RE.match(fname):
            ci_rule_codes.append("CI-01")
            ci_findings.append(f"Removed mandatory governance/security file `{fname}`.")
        added_lines = _extract_added_lines(patch)
        if fname.startswith(".github/workflows/") or fname.startswith("actions/"):
            for ln in added_lines:
                if "secrets: inherit" in ln.lower():
                    ci_rule_codes.append("CI-02")
                    ci_findings.append(f"`{fname}` introduces forbidden `secrets: inherit`.")
                if re.search(r"^\s*-?\s*uses:\s*[^@\s]+@(?:main|master|v\d+(?:\.\d+)*)\b", ln) and "WORLD-OF-METARANG/ci-actions/" not in ln and "./" not in ln:
                    ci_rule_codes.append("CI-03")
                    ci_findings.append(f"`{fname}` adds unpinned 3rd-party action (40-char SHA required): `{ln.strip()}`.")
        if not fname.endswith(".md") and not TEST_FILE_RE.search(fname) and not fname.endswith("arbitration_quorum_gate.py") and not fname.endswith("arbitration-council.js"):
            for ln in added_lines:
                for pat in BYPASS_PATTERNS:
                    if pat.search(ln):
                        ci_rule_codes.append("CI-04")
                        ci_findings.append(f"`{fname}` introduces forbidden Zero-Override bypass pattern (`{pat.pattern}`).")
                        break

    if scan_auth_contract_pr_files is not None:
        auth_violations = scan_auth_contract_pr_files(files)
        for av in auth_violations:
            ci_rule_codes.append("CI-05")
            ci_findings.append(
                f"CI-05 ({av['rule_id']}): `{av['file']}:{av['line']}` — {av['message']}"
            )

    for pv in priv_violations:
        if pv["rule_code"] in {"PRIV-01", "PRIV-02"}:
            ci_rule_codes.append(pv["rule_code"])
            ci_findings.append(f"{pv['rule_code']} (GOV-PRIV-13): `{pv['file']}:{pv['line']}` — {pv['message']}")

    for dv in data_sovereignty.get("vetoes") or []:
        if dv["rule_code"] in {"DATA-01", "DATA-02"}:
            ci_rule_codes.append(dv["rule_code"])
            ci_findings.append(f"{dv['rule_code']} (GOV-DATA-14): `{dv['file']}:{dv['line']}` — {dv['message']}")

    for fmsg in auton_domain.get("findings") or []:
        if fmsg.startswith("AUTON-01"):
            ci_rule_codes.append("AUTON-01")
            ci_findings.append(fmsg)
        elif fmsg.startswith("AUTON-02"):
            ci_rule_codes.append("AUTON-02")
            ci_findings.append(fmsg)

    votes.append({
        "arbiter": "arbiter:ci-actions",
        "domain": "Workflow Integrity, SHA Pinning, Zero-Override, Auth Contracts (CI-05), GOV-PRIV-13, GOV-DATA-14 & GOV-AUTONOMY-15",
        "vote": "VETO" if ci_findings else "APPROVE",
        "rule_codes": sorted(set(ci_rule_codes)) if ci_findings else ["CI-PASS"],
        "reasons": ci_findings or ["Workflow integrity, SHA pinning, Zero-Override, CI-05 auth contracts, GOV-PRIV-13, GOV-DATA-14, and GOV-AUTONOMY-15 verified."],
    })

    # Pre-compute touched test files for both CG-ALGO-01 and AUD-04
    touched_test_files = [
        str(f.get("filename") or "")
        for f in files
        if str(f.get("status") or "") != "removed"
        and TEST_FILE_RE.search(str(f.get("filename") or ""))
    ]

    # 3. arbiter:repo-topology-code-graph (with CG-ALGO-01 Algorithm Impact Monitor)
    topo_findings: list[str] = []
    topo_rule_codes: list[str] = []
    topo_advisories: list[str] = []
    algorithm_impacts: list[dict[str, Any]] = []

    removed_contracts = [
        str(f.get("filename") or "")
        for f in files
        if str(f.get("status") or "") == "removed"
        and (
            str(f.get("filename") or "").endswith(".proto")
            or str(f.get("filename") or "").startswith(("abis/", "contracts/", "schema/", "topology/"))
        )
    ]
    if removed_contracts:
        topo_rule_codes.append("TOPO-01")
        topo_findings.append(
            f"Deleted cross-repo contract/schema artifact(s) without deprecation tombstone: {', '.join(removed_contracts[:5])}."
        )
    if repo in CRITICAL_CONTRACT_REPOS:
        touches_contract = any(
            str(f.get("filename") or "").endswith((".proto", ".json", ".ts"))
            for f in files
        )
        mentions_blast = bool(re.search(r"blast|parity|shared-sdk|shared-contracts|atomic|sync", pr_body + " " + pr_title, re.IGNORECASE))
        if touches_contract and not mentions_blast and not is_bot:
            topo_rule_codes.append("TOPO-02")
            topo_findings.append(
                f"Contract-plane repository `{repo}` modified contract artifacts without documenting cross-repo blast-radius / parity impact."
            )

    # CG-ALGO-01: Detect edits to registered core-algorithms or newly added algorithm modules
    algo_reg = context.get("algorithm_registry") or {}
    reg_entries = algo_reg.get("algorithms", []) if isinstance(algo_reg, dict) else []
    repo_algo_by_path: dict[str, list[dict[str, Any]]] = {}
    for entry in reg_entries:
        if str(entry.get("source_repo") or "").lower() == repo.lower():
            repo_algo_by_path.setdefault(str(entry.get("file_path") or ""), []).append(entry)

    algo_path_hint_re = re.compile(
        r"(?:^|/)(?:algorithms?|pricing|scoring|scheduler|allocator|arbiter|sanitiz|limiter|vesting|treasury|metrics|synthesizer|had[-_]?e[-_]?tasar)",
        re.IGNORECASE,
    )
    for f in files:
        fname = str(f.get("filename") or "")
        fstatus = str(f.get("status") or "")
        patch = str(f.get("patch") or "")
        if fname.endswith(".md") or TEST_FILE_RE.search(fname):
            continue
        patch_sha = hashlib.sha256(patch.encode("utf-8")).hexdigest()[:16]
        matched_algos = repo_algo_by_path.get(fname, [])
        if matched_algos:
            for alg in matched_algos:
                locked = bool(alg.get("invariant_locked", False))
                impact = {
                    "algo_id": alg.get("algo_id", "UNKNOWN"),
                    "category": alg.get("category", "unknown"),
                    "file_path": fname,
                    "invariant_locked": locked,
                    "status": fstatus,
                    "patch_fingerprint": patch_sha,
                    "has_test_coverage_in_pr": bool(touched_test_files),
                }
                algorithm_impacts.append(impact)
                if locked and not touched_test_files and not is_bot:
                    topo_rule_codes.append("CG-ALGO-01")
                    topo_findings.append(
                        f"CG-ALGO-01: Invariant-locked core algorithm `{impact['algo_id']}` (`{fname}`, patch `{patch_sha}`) "
                        "modified without accompanying automated test coverage in this PR."
                    )
                else:
                    topo_advisories.append(
                        f"CG-ALGO-01 Algorithm Impact Notice: `{impact['algo_id']}` (`{fname}`, patch `{patch_sha}`) "
                        f"will auto-sync to `core-algorithms` post-merge."
                    )
        elif fstatus == "added" and RUNTIME_CODE_RE.search(fname) and algo_path_hint_re.search(fname):
            algorithm_impacts.append({
                "algo_id": "NEW-CANDIDATE",
                "category": "pending-classification",
                "file_path": fname,
                "invariant_locked": False,
                "status": fstatus,
                "patch_fingerprint": patch_sha,
                "has_test_coverage_in_pr": bool(touched_test_files),
            })
            topo_advisories.append(
                f"CG-ALGO-01 Algorithm Impact Notice: new algorithm module `{fname}` (`{patch_sha}`) queued for post-merge `core-algorithms` registration."
            )

    votes.append({
        "arbiter": "arbiter:repo-topology-code-graph",
        "domain": "Cross-Repo Contract Parity, Blast Radius & Core Algorithms (CG-ALGO-01)",
        "vote": "VETO" if topo_findings else "APPROVE",
        "rule_codes": sorted(set(topo_rule_codes)) if topo_findings else (["CG-ALGO-01", "TOPO-PASS"] if algorithm_impacts else ["TOPO-PASS"]),
        "reasons": topo_findings or topo_advisories or ["Cross-repo contract parity and blast-radius boundaries intact."],
    })

    # 4. arbiter:audit-engine (includes AUD-04 regression tests & AUD-05 Stage k6 promotion evidence)
    audit_findings: list[str] = []
    audit_rule_codes: list[str] = []
    removed_tests = [
        str(f.get("filename") or "")
        for f in files
        if str(f.get("status") or "") == "removed" and TEST_FILE_RE.search(str(f.get("filename") or ""))
    ]
    if removed_tests:
        audit_rule_codes.append("AUD-01")
        audit_findings.append(
            f"Stability degradation risk: deleted automated test file(s): {', '.join(removed_tests[:5])}."
        )
    net_test_deletions = sum(
        max(0, int(f.get("deletions") or 0) - int(f.get("additions") or 0))
        for f in files
        if TEST_FILE_RE.search(str(f.get("filename") or ""))
    )
    if net_test_deletions >= 40 and not re.search(r"refactor|replace|consolidat", pr_body + " " + pr_title, re.IGNORECASE):
        audit_rule_codes.append("AUD-02")
        audit_findings.append(
            f"High net test deletion ({net_test_deletions} lines) without documented test replacement rationale."
        )
    for f in files:
        fname = str(f.get("filename") or "")
        if fname.endswith(".pyc") or "__pycache__/" in fname:
            audit_rule_codes.append("AUD-03")
            audit_findings.append(f"Committed compiled artifact detected: `{fname}`.")

    if not is_exempt_bot and is_bugfix_pr and modified_runtime_files and not touched_test_files:
        audit_rule_codes.append("AUD-04")
        audit_findings.append(
            "Bugfix PR modifies runtime code "
            f"({', '.join(modified_runtime_files[:5])}) without adding or updating a regression test file "
            "(`*test*`, `*spec*`, `tests/**`, `__tests__/**`). Add a regression test before merge."
        )

    # AUD-05 (GOV-STAGE-11): Stage-verified promotion evidence on official stage-to-main PRs
    if is_official_promotion and dokploy_stage_enabled:
        k6_evidence = _extract_stage_k6_evidence(pr_body, pr_comments)
        if "stage_ci_verified" in context:
            stage_ci_ok = bool(context.get("stage_ci_verified"))
        else:
            stage_ci_ok = bool(isinstance(k6_evidence, dict) and k6_evidence.get("stage_ci_passed") is True)

        aud05_reasons: list[str] = []
        if not stage_ci_ok:
            aud05_reasons.append(f"Stage CI on `{stage_branch}` is not verified green")
        if not isinstance(k6_evidence, dict):
            aud05_reasons.append("missing `<!-- METARANG-STAGE-K6-EVIDENCE {...} -->` payload")
        else:
            if k6_evidence.get("thresholds_passed") is not True:
                aud05_reasons.append("`thresholds_passed` is not `true`")
            if k6_evidence.get("unexpected_403") != 0:
                aud05_reasons.append(f"`unexpected_403` must be `0` (got `{k6_evidence.get('unexpected_403')}`)")
            if k6_evidence.get("unexpected_5xx") != 0:
                aud05_reasons.append(f"`unexpected_5xx` must be `0` (got `{k6_evidence.get('unexpected_5xx')}`)")
            if not _is_valid_workflow_run_id(k6_evidence.get("workflow_run_id")):
                aud05_reasons.append("missing valid `workflow_run_id` in trusted bot k6 evidence")
            expected_sha = (stage_head_sha or pr_head_sha) if pr_head_ref.lower() == stage_branch.lower() else pr_head_sha
            ev_sha = str(k6_evidence.get("staging_sha") or k6_evidence.get("head_sha") or k6_evidence.get("sha") or "")
            if expected_sha and not _shas_match(ev_sha, expected_sha):
                aud05_reasons.append(
                    f"evidence SHA `{ev_sha or 'MISSING'}` does not match expected promotion SHA `{expected_sha[:12]}`"
                )
        if aud05_reasons:
            audit_rule_codes.append("AUD-05")
            audit_findings.append(
                f"AUD-05 (GOV-STAGE-11): Official stage-to-main promotion blocked — {'; '.join(aud05_reasons)}."
            )

    # AE-MOD-01..04 (GOV-MODULAR-07): Modular LOC ceilings, anti-hardcode, isolation & Sheets vm simulator
    ae_mod_hits = _evaluate_ae_mod_rules(
        files,
        is_bot=is_bot,
        sheets_simulator_passed=context.get("sheets_simulator_passed"),
    )
    for ae_code, ae_msg in ae_mod_hits:
        audit_rule_codes.append(ae_code)
        audit_findings.append(ae_msg)

    votes.append({
        "arbiter": "arbiter:audit-engine",
        "domain": "10-Layer Stability Regression, Test Guard, Stage k6 (AUD-05) & Modularity (AE-MOD-01..04)",
        "vote": "VETO" if audit_findings else "APPROVE",
        "rule_codes": sorted(set(audit_rule_codes)) if audit_findings else ["AUD-PASS"],
        "reasons": audit_findings or ["Zero stability regression, test deletion, binary artifact, Stage k6, or AE-MOD-01..04 risk detected."],
    })

    # 5. arbiter:executive-specs-docs
    docs_findings: list[str] = []
    docs_rule_codes: list[str] = []
    for fp, base_rev in base_doc_revs.items():
        head_rev = head_doc_revs.get(fp, "")
        if base_rev and (not head_rev or head_rev < base_rev):
            docs_rule_codes.append("DOC-01")
            docs_findings.append(
                f"Monotonic `METARANG-DOC-REV` downgrade on `{fp}` (head=`{head_rev or 'MISSING'}` < base=`{base_rev}`)."
            )
    for f in files:
        fname = str(f.get("filename") or "")
        if fname == "LICENSE" and str(f.get("status") or "") == "removed":
            docs_rule_codes.append("DOC-02")
            docs_findings.append("Constitutional GNU AGPL-3.0 `LICENSE` file cannot be removed.")
        if README_LOCALE_RE.search(fname):
            removed_lines = _extract_removed_lines(str(f.get("patch") or ""))
            added_lines = _extract_added_lines(str(f.get("patch") or ""))
            removed_revs = [m.group(1) for ln in removed_lines for m in [DOC_REV_RE.search(ln)] if m]
            added_revs = [m.group(1) for ln in added_lines for m in [DOC_REV_RE.search(ln)] if m]
            if removed_revs and (not added_revs or max(added_revs) < max(removed_revs)):
                docs_rule_codes.append("DOC-03")
                docs_findings.append(
                    f"Patch downgrades or strips `METARANG-DOC-REV` in `{fname}` (removed `{max(removed_revs)}`)."
                )
    votes.append({
        "arbiter": "arbiter:executive-specs-docs",
        "domain": "Constitutional Charter & Monotonic Doc-Rev",
        "vote": "VETO" if docs_findings else "APPROVE",
        "rule_codes": sorted(set(docs_rule_codes)) if docs_findings else ["DOC-PASS"],
        "reasons": docs_findings or ["Constitutional charter and monotonic METARANG-DOC-REV preserved."],
    })

    # 6+. Dynamic Downstream Consumer Arbiters (`arbiter:consumer:<repo>`)
    consumer_eval: dict[str, Any] = {
        "lockstep_status": "NOT_APPLICABLE",
        "lockstep_group_uid": "",
        "votes": [],
        "required_sync_issues": [],
    }
    if evaluate_consumer_arbiters is not None:
        consumer_eval = evaluate_consumer_arbiters(context)
        for cv in consumer_eval.get("votes") or []:
            votes.append({
                "arbiter": cv["arbiter"],
                "domain": cv["domain"],
                "vote": cv["vote"],
                "rule_codes": cv.get("ruleCodes") or [],
                "reasons": cv["reasons"],
            })

    veto_arbiters = [v["arbiter"] for v in votes if v["vote"] == "VETO"]
    approved_count = sum(1 for v in votes if v["vote"] == "APPROVE")
    total_arbiters = len(votes)
    verdict = "VETO" if veto_arbiters else "APPROVE"

    rows = [
        f"| `{v['arbiter']}` | {v['domain']} | {'⛔ VETO' if v['vote'] == 'VETO' else '✅ APPROVE'} | {'; '.join(v['reasons'])} |"
        for v in votes
    ]
    algo_notice_lines: list[str] = []
    if algorithm_impacts:
        algo_notice_lines = [
            "",
            "#### 🧬 Algorithm Impact Notice (`CG-ALGO-01` · `core-algorithms`)",
            "| Algo ID | File | Locked | Patch SHA | Tests in PR |",
            "| :--- | :--- | :---: | :---: | :---: |",
            *[
                f"| `{imp['algo_id']}` | `{imp['file_path']}` | `{'YES' if imp['invariant_locked'] else 'NO'}` | `{imp['patch_fingerprint']}` | `{'YES' if imp['has_test_coverage_in_pr'] else 'NO'}` |"
                for imp in algorithm_impacts
            ],
        ]

    data_manifest_lines: list[str] = []
    if data_impact_manifest and render_data_impact_markdown is not None:
        data_manifest_lines = ["", render_data_impact_markdown(data_impact_manifest)]

    summary_md = "\n".join([
        f"### ⚖️ WORLD-OF-METARANG Governance Arbitration Quorum (`{verdict}`)",
        "",
        f"- **Quorum Tally:** `{approved_count}/{total_arbiters}` APPROVE · `{len(veto_arbiters)}/{total_arbiters}` VETO",
        f"- **Task-UID:** `{resolved_task_uid or 'N/A'}` · **TH-04 Lease:** `{th04_lease['status']}` · **Lockstep:** `{consumer_eval['lockstep_status']}`",
        f"- **Check Run:** `governance-arbitration-quorum`",
        "",
        "| Arbiter | Control-Plane / Consumer Domain | Vote | Rationale |",
        "| :--- | :--- | :---: | :--- |",
        *rows,
        *algo_notice_lines,
        *data_manifest_lines,
    ])

    return {
        "check_name": "governance-arbitration-quorum",
        "verdict": verdict,
        "approved_count": approved_count,
        "veto_count": len(veto_arbiters),
        "total_arbiters": total_arbiters,
        "veto_arbiters": veto_arbiters,
        "task_uid": resolved_task_uid,
        "auto_bound_maint_uid": auto_bound_maint_uid,
        "th04_lease": th04_lease,
        "algorithm_impacts": algorithm_impacts,
        "privilege_escalation_violations": priv_violations,
        "data_sovereignty": data_sovereignty,
        "data_impact_manifest": data_impact_manifest,
        "lockstep_status": consumer_eval["lockstep_status"],
        "lockstep_group_uid": consumer_eval.get("lockstep_group_uid", ""),
        "required_sync_issues": consumer_eval.get("required_sync_issues", []),
        "votes": votes,
        "summary_markdown": summary_md,
    }


def _strip_removed_bytecode_context(context: dict[str, Any]) -> dict[str, Any]:
    raw_files = context.get("files")
    if not isinstance(raw_files, list):
        return context
    filtered = [
        f
        for f in raw_files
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


_RAW_EVALUATE_ARBITRATION_QUORUM = evaluate_arbitration_quorum
globals()["evaluate_arbitration_quorum"] = lambda context: _RAW_EVALUATE_ARBITRATION_QUORUM(
    _strip_removed_bytecode_context(context)
)


def main() -> int:
    payload_path = os.environ.get("ARBITRATION_INPUT_JSON", "")
    if not payload_path or not os.path.isfile(payload_path):
        print("::error::ARBITRATION_INPUT_JSON file is required.")
        return 2
    with open(payload_path, encoding="utf-8") as fh:
        ctx = json.load(fh)
    result = evaluate_arbitration_quorum(ctx)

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


if __name__ == "__main__":
    sys.exit(main())
