#!/usr/bin/env python3
"""WORLD-OF-METARANG 5-Vault Governance Arbitration Council Gate (Modularized; ALG-DAO-06 AST-Locked)."""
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

_SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent


def _load_fixed_companion(mod_name: str) -> Any:
    allowed = {
        "arbitration_sibling_loaders",
        "arbitration_ae_mod_guard",
        "arbitration_stage_k6_helpers",
        "arbitration_dependabot_lease",
        "arbitration_th04_lease",
        "arbitration_cli_runner",
    }
    if mod_name not in allowed:
        raise ValueError(f"Disallowed companion module: {mod_name}")
    spec = importlib.util.spec_from_file_location(mod_name, _SCRIPTS_DIR / f"{mod_name}.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_sib = _load_fixed_companion("arbitration_sibling_loaders")
evaluate_consumer_arbiters = _sib.evaluate_consumer_arbiters
scan_auth_contract_pr_files = _sib.scan_auth_contract_pr_files
DEPENDABOT_USER_ID = _sib.DEPENDABOT_USER_ID
is_verified_dependabot_actor = _sib.is_verified_dependabot_actor
evaluate_dependabot_manifest_scope = _sib.evaluate_dependabot_manifest_scope
scan_privilege_escalation_pr_files = _sib.scan_privilege_escalation_pr_files
scan_data_sovereignty_pr_files = _sib.scan_data_sovereignty_pr_files
build_data_impact_manifest = _sib.build_data_impact_manifest
render_data_impact_markdown = _sib.render_data_impact_markdown
is_verified_bot_1001 = _sib.is_verified_bot_1001
evaluate_autonomy_domain_guard = _sib.evaluate_autonomy_domain_guard
evaluate_autonomy_lifecycle_gate = _sib.evaluate_autonomy_lifecycle_gate

_aem = _load_fixed_companion("arbitration_ae_mod_guard")
TEST_FILE_RE = _aem.TEST_FILE_RE
GS_MAX_LOC = _aem.GS_MAX_LOC
NEW_OPERATIONAL_SCRIPT_MAX_LOC = _aem.NEW_OPERATIONAL_SCRIPT_MAX_LOC
OPERATIONAL_SCRIPT_RE = _aem.OPERATIONAL_SCRIPT_RE
HARDCODED_REPO_COUNT_RE = _aem.HARDCODED_REPO_COUNT_RE
HARDCODED_SHEET_HEADERS_RE = _aem.HARDCODED_SHEET_HEADERS_RE
GS_TAB_SYNC_FN_RE = _aem.GS_TAB_SYNC_FN_RE
SHEETS_SIMULATOR_TEST_RE = _aem.SHEETS_SIMULATOR_TEST_RE
STATIC_REPO_SLUG_ARRAY_RE = _aem.STATIC_REPO_SLUG_ARRAY_RE
AE_MOD_EXEMPT_NAMES = _aem.AE_MOD_EXEMPT_NAMES
_extract_added_lines = _aem._extract_added_lines
_extract_removed_lines = _aem._extract_removed_lines
_evaluate_ae_mod_rules = _aem._evaluate_ae_mod_rules

_stg = _load_fixed_companion("arbitration_stage_k6_helpers")
TRUSTED_K6_EVIDENCE_AUTHORS = _stg.TRUSTED_K6_EVIDENCE_AUTHORS
TRUSTED_AUTOMERGE_ACTORS = _stg.TRUSTED_AUTOMERGE_ACTORS
TASK_UID_RE = _stg.TASK_UID_RE
STAGING_PROMOTE_RE = _stg.STAGING_PROMOTE_RE
PROMOTE_HEAD_BRANCH_RE = _stg.PROMOTE_HEAD_BRANCH_RE
STAGE_K6_EVIDENCE_RE = _stg.STAGE_K6_EVIDENCE_RE
_is_official_stage_promotion_pr = _stg._is_official_stage_promotion_pr
_extract_stage_k6_evidence = _stg._extract_stage_k6_evidence
_is_valid_workflow_run_id = _stg._is_valid_workflow_run_id
_shas_match = _stg._shas_match
_extract_task_uid = _stg._extract_task_uid

_dep = _load_fixed_companion("arbitration_dependabot_lease")
DEPENDABOT_LEASE_TTL_SECONDS = _dep.DEPENDABOT_LEASE_TTL_SECONDS
FAILING_CI_CONCLUSIONS = _dep.FAILING_CI_CONCLUSIONS
_is_dependabot_pr = _dep._is_dependabot_pr
build_dependabot_maint_uid = _dep.build_dependabot_maint_uid
_severity_rank = _dep._severity_rank
_pr_priority_key = _dep._pr_priority_key
_extract_dependabot_package_scope = _dep._extract_dependabot_package_scope
_meta_is_verified_dependabot = _dep._meta_is_verified_dependabot
is_dependabot_lease_stale_or_failing = _dep.is_dependabot_lease_stale_or_failing

_th04 = _load_fixed_companion("arbitration_th04_lease")
_is_superseded_overlap = _th04._is_superseded_overlap
resolve_th04_priority_lease = _th04.resolve_th04_priority_lease

_cli = _load_fixed_companion("arbitration_cli_runner")
_strip_removed_bytecode_context = _cli._strip_removed_bytecode_context
run_arbitration_cli = _cli.run_arbitration_cli

ARBITER_IDS = (
    "arbiter:task-hub",
    "arbiter:ci-actions",
    "arbiter:repo-topology-code-graph",
    "arbiter:audit-engine",
    "arbiter:executive-specs-docs",
)
AE_MOD_ENFORCED_CODES = ("AE-MOD-01", "AE-HC-02", "AE-ISO-03", "AE-SIM-04")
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
RUNTIME_CODE_RE = re.compile(r"\.(?:js|mjs|cjs|ts|tsx|py|go|php|sol|cs)$", re.IGNORECASE)
BUGFIX_BRANCH_RE = re.compile(r"^(?:fix|bugfix|hotfix)/", re.IGNORECASE)
BUGFIX_TITLE_RE = re.compile(r"^fix(?:\([^)]*\))?!?:", re.IGNORECASE)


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


_RAW_EVALUATE_ARBITRATION_QUORUM = evaluate_arbitration_quorum
globals()["evaluate_arbitration_quorum"] = lambda context: _RAW_EVALUATE_ARBITRATION_QUORUM(
    _strip_removed_bytecode_context(context)
)


def main() -> int:
    return run_arbitration_cli(evaluate_arbitration_quorum)


if __name__ == "__main__":
    sys.exit(main())
