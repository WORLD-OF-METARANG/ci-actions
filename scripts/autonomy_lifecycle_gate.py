#!/usr/bin/env python3
"""GOV-AUTONOMY-15 (AUTON-06) 3-part lifecycle transparency & infra-lock gate (<= 140 LOC)."""
from __future__ import annotations

import importlib.util
import re
from pathlib import Path
from typing import Any

BOT_1001_LOGIN = "metarang-bot-1001[bot]"
RCA_DOSSIER_MARKER = "<!-- METARANG-RCA-DOSSIER -->"
RCA_DOSSIER_RE = re.compile(r"<!--\s*METARANG-RCA-DOSSIER(?::[^>]*)?\s*-->", re.IGNORECASE)
INFRA_LOCK_MARKER = "<!-- METARANG-INFRA-LOCK -->"
INFRA_LOCK_LABEL = "infra:architect-lock"
ARCHITECT_LOGIN = "hosseinqadiri"
ARCHITECT_INFRA_DONE_TOKEN = "[ARCHITECT-INFRA-COMPLETED: HM-2000001]"

BOT_REPLY_RE = re.compile(r"<!--\s*METARANG-BOT-REVIEW-REPLY:\s*(\d+)\s*-->", re.IGNORECASE)
CLOSES_REF_RE = re.compile(r"\b(?:Closes|Fixes|Resolves)\s+(?:WORLD-OF-METARANG/)?([a-z0-9._-]+)?#(\d+)\b", re.IGNORECASE)


def _is_human_actor(login: str, user_type: str = "") -> bool:
    low = str(login or "").strip().lower()
    return bool(low) and not low.endswith("[bot]") and str(user_type or "").strip().lower() != "bot"


def _promotion_gate():  # sibling module loaded by path (same pattern as arbitration_quorum_gate)
    spec = importlib.util.spec_from_file_location("autonomy_promotion_gate", Path(__file__).with_name("autonomy_promotion_gate.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def compute_tier1_authorized_reviewers(
    verified_humans: set[str] | None = None,
    codeowners: set[str] | None = None,
    domain_team_logins: set[str] | None = None,
) -> set[str]:
    """Option B strict Tier-1 set: architect + target repo CODEOWNERS / domain-team specialists."""
    verified = {str(u).strip().lower() for u in (verified_humans or set()) if str(u).strip()}
    owners = {str(u).strip().lower() for u in (codeowners or set()) if str(u).strip()}
    team = {str(u).strip().lower() for u in (domain_team_logins or set()) if str(u).strip()}
    repo_scoped = owners | team
    if repo_scoped:
        scoped_verified = (repo_scoped & verified) if verified else repo_scoped
        return scoped_verified | owners | {ARCHITECT_LOGIN}
    if verified:
        return verified | {ARCHITECT_LOGIN}
    return {ARCHITECT_LOGIN}


def find_unanswered_human_comments(
    pr_comments: list[dict[str, Any]],
    pr_review_comments: list[dict[str, Any]] | None = None,
    verified_humans: set[str] | None = None,
    codeowners: set[str] | None = None,
    domain_team_logins: set[str] | None = None,
) -> list[dict[str, Any]]:
    """Return Tier-1 authorized specialist/codeowner comments lacking a subsequent BOT-1001 reply tag."""
    all_entries: list[dict[str, Any]] = []
    for src, items in (("issue_comment", pr_comments or []), ("review_comment", pr_review_comments or [])):
        for item in items:
            if not isinstance(item, dict):
                continue
            user = item.get("user") if isinstance(item.get("user"), dict) else {}
            login = str(user.get("login") or item.get("author") or "").strip()
            utype = str(user.get("type") or item.get("user_type") or "").strip()
            body, cid = str(item.get("body") or "").strip(), item.get("id")
            if cid is None or not body:
                continue
            all_entries.append({"id": int(cid), "login": login, "login_lower": login.lower(), "user_type": utype, "body": body, "created_at": str(item.get("created_at") or ""), "source": src})

    all_entries.sort(key=lambda e: (e["created_at"], e["id"]))
    replied_ids: set[int] = set()
    bot_reply_order: dict[int, tuple[str, int]] = {}
    for entry in all_entries:
        if entry["login_lower"] == BOT_1001_LOGIN:
            for match in BOT_REPLY_RE.finditer(entry["body"]):
                target_id = int(match.group(1))
                replied_ids.add(target_id)
                bot_reply_order[target_id] = (entry["created_at"], entry["id"])

    allowed_humans = compute_tier1_authorized_reviewers(verified_humans, codeowners, domain_team_logins)
    unanswered: list[dict[str, Any]] = []
    for entry in all_entries:
        if not _is_human_actor(entry["login"], entry["user_type"]):
            continue
        if entry["login_lower"] not in allowed_humans:
            continue
        cid = entry["id"]
        if cid not in replied_ids or bot_reply_order.get(cid, ("", 0)) <= (entry["created_at"], cid):
            unanswered.append({"comment_id": cid, "author": entry["login"], "created_at": entry["created_at"]})
    return unanswered


def evaluate_autonomy_lifecycle_gate(context: dict[str, Any]) -> dict[str, Any]:
    """Evaluate 3-part AUTON-06 gate: RCA-Before-PR, Option-B Human-Comment-Reply, Infra-Lock."""
    is_bot_1001 = bool(context.get("is_bot_1001"))
    is_bugfix_pr = bool(context.get("is_bugfix_pr"))
    pr_body = str(context.get("pr_body") or "")
    rule_codes: list[str] = []
    findings: list[str] = []
    linked_issue = context.get("linked_issue") if isinstance(context.get("linked_issue"), dict) else None
    if is_bot_1001 and is_bugfix_pr and linked_issue is not None:
        issue_body = str(linked_issue.get("body") or "")
        issue_comments = [str(c.get("body") or "") for c in (linked_issue.get("comments") or []) if isinstance(c, dict)]
        has_rca = bool(RCA_DOSSIER_RE.search(issue_body)) or any(RCA_DOSSIER_RE.search(c) for c in issue_comments)
        if not has_rca:
            rule_codes.append("AUTON-06")
            findings.append(f"AUTON-06 (RCA_DOSSIER_REQUIRED_BEFORE_PR): Linked bug/RCA issue #{linked_issue.get('number', '?')} is missing `{RCA_DOSSIER_MARKER}` prior to BOT-1001 PR.")
    if is_bot_1001 or bool(context.get("enforce_bot_reply_gate")):
        unanswered = find_unanswered_human_comments(
            list(context.get("pr_comments") or []),
            list(context.get("pr_review_comments") or []),
            verified_humans={str(u).lower() for u in (context.get("roster_verified_logins") or [])} or None,
            codeowners={str(u).lower() for u in (context.get("codeowners_logins") or [])} or None,
            domain_team_logins={str(u).lower() for u in (context.get("domain_team_logins") or [])} or None,
        )
        if unanswered:
            ids_str = ", ".join(str(u["comment_id"]) for u in unanswered)
            rule_codes.append("AUTON-06")
            findings.append(f"AUTON-06: UNANSWERED_HUMAN_REVIEW_COMMENT — human specialist comment(s) [{ids_str}] require a subsequent `<!-- METARANG-BOT-REVIEW-REPLY: <comment_id> -->` response by `{BOT_1001_LOGIN}` before merge.")

    locked_issues = list(context.get("infra_locked_issues") or [])
    if linked_issue is not None:
        labels = {str(l).lower() for l in (linked_issue.get("labels") or [])}
        if INFRA_LOCK_LABEL in labels or INFRA_LOCK_MARKER in str(linked_issue.get("body") or ""):
            locked_issues.append(str(linked_issue.get("number") or ""))
    locked_nums = {str(n).lstrip("#") for n in locked_issues if str(n).strip()}
    for match in CLOSES_REF_RE.finditer(pr_body):
        if match.group(2) in locked_nums:
            rule_codes.append("AUTON-06")
            findings.append(f"AUTON-06 (INFRA_LOCK_REFS_ONLY): Issue #{match.group(2)} carries `{INFRA_LOCK_LABEL}`/`{INFRA_LOCK_MARKER}` and MUST use `Refs` (never `Closes`/`Fixes`/`Resolves`) until `{ARCHITECT_LOGIN}` posts `{ARCHITECT_INFRA_DONE_TOKEN}`.")
    if is_bot_1001 and context.get("promotion_context"):  # staging -> main Stage-QA lifecycle (fail-closed)
        promo = _promotion_gate().evaluate_promotion_lifecycle(context, find_unanswered_human_comments)
        findings += promo["findings"]
        rule_codes += ["AUTON-06"] * bool(promo["findings"])
    return {"rule_codes": sorted(set(rule_codes)), "findings": findings, "veto": bool(rule_codes)}
