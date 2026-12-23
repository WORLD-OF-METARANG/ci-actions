#!/usr/bin/env python3
"""GOV-AUTONOMY-15 (AUTON-06) Stage-QA promotion lifecycle gate for BOT-1001 `staging -> main` PRs (<= 140 LOC).

Fail-closed when (i) a linked staging PR has an unanswered Tier-1 comment or an open Stage-QA delta PR exists for
the Task-UID, or (ii) trusted `METARANG-STAGE-K6-EVIDENCE` (`thresholds_passed: true`) for the staging HEAD is missing.
"""
from __future__ import annotations

import json
import re
from typing import Any, Callable

K6_EVIDENCE_RE = re.compile(r"<!--\s*METARANG-STAGE-K6-EVIDENCE\s+(\{.*?\})\s*-->", re.IGNORECASE | re.DOTALL)
TRUSTED_EVIDENCE_AUTHORS = {"github-actions[bot]", "world-of-metarang-governance-app[bot]"}
STAGE_QA_LABEL = "stage:staging-qa"
STAGE_QA_BRANCH_RE = re.compile(r"^fix/.+-stage-qa-\d+$", re.IGNORECASE)


def is_promotion_context(base_ref: str, head_ref: str, stage_branch: str = "staging", main_branch: str = "main") -> bool:
    return str(base_ref or "").strip().lower() == main_branch and str(head_ref or "").strip().lower() == stage_branch


def is_stage_qa_merged_pr(pr: dict[str, Any], stage_branch: str = "staging") -> bool:
    labels = {str(l.get("name") if isinstance(l, dict) else l).lower() for l in (pr.get("labels") or [])}
    return bool(pr.get("merged_at") or pr.get("merged")) and str((pr.get("base") or {}).get("ref") or "") == stage_branch and STAGE_QA_LABEL in labels


def latest_trusted_k6_evidence(pr_comments: list[dict[str, Any]], head_sha: str) -> dict[str, Any] | None:
    found = None
    for c in sorted([c for c in pr_comments or [] if isinstance(c, dict)], key=lambda c: str(c.get("created_at") or "")):
        user = c.get("user") if isinstance(c.get("user"), dict) else {}
        if str(user.get("login") or c.get("author") or "").lower() not in TRUSTED_EVIDENCE_AUTHORS:
            continue
        for m in K6_EVIDENCE_RE.finditer(str(c.get("body") or "")):
            try:
                ev = json.loads(m.group(1))
            except ValueError:
                continue  # malformed evidence is ignored (fail-closed)
            sha = str(ev.get("staging_sha") or ev.get("head_sha") or "")
            if head_sha and sha and (head_sha.startswith(sha[:12]) or sha.startswith(head_sha[:12])):
                found = ev
    return found


def evaluate_promotion_lifecycle(context: dict[str, Any], find_unanswered: Callable[..., list[dict[str, Any]]]) -> dict[str, Any]:
    findings: list[str] = []
    if context.get("link_failed"):
        findings.append("AUTON-06: PROMOTION_BLOCKED linked staging PR state is unverifiable (GitHub lookup failed; fail-closed).")
    lower = lambda key: {str(u).lower() for u in (context.get(key) or [])} or None  # noqa: E731
    for sp in context.get("linked_staging_prs") or []:
        unanswered = find_unanswered(list(sp.get("comments") or []), list(sp.get("review_comments") or []), lower("roster_verified_logins"), lower("codeowners_logins"), lower("domain_team_logins"))
        if unanswered:
            findings.append(f"AUTON-06: PROMOTION_BLOCKED linked staging PR #{sp.get('number')} has unanswered Tier-1 specialist comment(s) [{', '.join(str(u['comment_id']) for u in unanswered)}].")
    for d in context.get("open_stage_qa_delta_prs") or []:
        findings.append(f"AUTON-06: PROMOTION_BLOCKED open Stage-QA delta PR #{d.get('number')} (`{d.get('head_ref')}`) must merge into staging first.")
    head = str(context.get("stage_head_sha") or "")
    ev = latest_trusted_k6_evidence(list(context.get("pr_comments") or []), head)
    if not ev or ev.get("thresholds_passed") is not True:
        findings.append(f"AUTON-06: PROMOTION_BLOCKED missing trusted `METARANG-STAGE-K6-EVIDENCE` (`thresholds_passed: true`) for staging HEAD `{head[:12] or 'UNKNOWN'}`.")
    return {"veto": bool(findings), "findings": findings, "k6_evidence": ev}
