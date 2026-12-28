#!/usr/bin/env python3
"""Stage Promotion, AUD-05 k6 Evidence & Task-UID Extraction Helpers (<= 100 LOC)."""
from __future__ import annotations

import json
import re
from typing import Any

TRUSTED_K6_EVIDENCE_AUTHORS = frozenset({
    "github-actions[bot]",
    "world-of-metarang-governance-app[bot]",
})
TRUSTED_AUTOMERGE_ACTORS = frozenset({
    "world-of-metarang-governance-app[bot]",
    "github-actions[bot]",
})
TASK_UID_RE = re.compile(r"\b(?:EP|MR)-[A-Z0-9-]+\b", re.IGNORECASE)
STAGING_PROMOTE_RE = re.compile(r"^promote\s+staging\s+to\s+main\b", re.IGNORECASE)
PROMOTE_HEAD_BRANCH_RE = re.compile(r"^promote/[A-Za-z0-9._-]+$", re.IGNORECASE)
STAGE_K6_EVIDENCE_RE = re.compile(r"<!--\s*METARANG-STAGE-K6-EVIDENCE\s+(\{.*?\})\s*-->", re.DOTALL)


def _is_official_stage_promotion_pr(
    base_ref: str = "",
    head_ref: str = "",
    labels: set[str] | None = None,
    stage_branch: str = "staging",
) -> bool:
    base = str(base_ref or "").strip().lower()
    head = str(head_ref or "").strip()
    stage = str(stage_branch or "staging").strip().lower() or "staging"
    lbls = {str(x).strip().lower() for x in (labels or set()) if x}
    if base != "main":
        return False
    return head.lower() == stage or bool(PROMOTE_HEAD_BRANCH_RE.match(head)) or "promotion:staging-to-main" in lbls


def _extract_stage_k6_evidence(pr_body: str, pr_comments: list[dict[str, Any]] | None = None) -> dict[str, Any] | None:
    _ = pr_body
    latest: dict[str, Any] | None = None
    for c in pr_comments or []:
        if not isinstance(c, dict):
            continue
        if str(c.get("author") or "").strip().lower() not in TRUSTED_K6_EVIDENCE_AUTHORS:
            continue
        for m in STAGE_K6_EVIDENCE_RE.finditer(str(c.get("body") or "")):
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
    a, b = str(actual_sha or "").strip().lower(), str(expected_sha or "").strip().lower()
    if not a or not b or len(min(a, b, key=len)) < 7:
        return False
    return a == b or a.startswith(b) or b.startswith(a)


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
