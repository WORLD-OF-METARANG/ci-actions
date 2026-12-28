#!/usr/bin/env python3
"""TH-04 Deterministic Priority-Lease & Overlap Superseding Engine (<= 132 LOC)."""
from __future__ import annotations

from datetime import datetime
import importlib.util
import pathlib
from typing import Any

_SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent


def _load(name: str, fn: str) -> Any:
    spec = importlib.util.spec_from_file_location(name, _SCRIPTS_DIR / fn)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_stg = _load("arbitration_stage_k6_helpers", "arbitration_stage_k6_helpers.py")
_dep = _load("arbitration_dependabot_lease", "arbitration_dependabot_lease.py")


def _is_superseded_overlap(
    my_meta: dict[str, Any], other_meta: dict[str, Any], shared_files: list[str], stage_branch: str = "staging",
) -> str | None:
    my_num, other_num = int(my_meta.get("pr_number") or 0), int(other_meta.get("pr_number") or 0)
    my_uid, other_uid = str(my_meta.get("task_uid") or "").upper(), str(other_meta.get("task_uid") or "").upper()
    other_title = str(other_meta.get("title") or "")
    my_is_bot, other_is_bot = bool(my_meta.get("is_bot")), bool(other_meta.get("is_bot"))
    other_labels = {str(lbl.get("name") if isinstance(lbl, dict) else lbl or "").strip().lower() for lbl in (other_meta.get("labels") or []) if lbl}
    if _stg._is_official_stage_promotion_pr(
        base_ref=str(other_meta.get("base_ref") or other_meta.get("baseRef") or ""),
        head_ref=str(other_meta.get("head_ref") or other_meta.get("headRef") or ""),
        labels=other_labels,
        stage_branch=stage_branch,
    ):
        return None
    if my_uid and other_uid and my_uid == other_uid and not my_uid.startswith("MR-MAINT-DEPS-"):
        if (not my_is_bot and other_is_bot) or (my_num > other_num):
            return "SUPERSEDED_SAME_TASK_UID"
    if ".github/workflows/metarang-core.yml" in shared_files and my_uid.startswith("MR-FIX-") and not my_is_bot:
        if _stg.STAGING_PROMOTE_RE.search(other_title) or (other_is_bot and other_num < my_num):
            return "SUPERSEDED_STALE_WORKFLOW_PR"
    if _dep._meta_is_verified_dependabot(my_meta) and _dep._meta_is_verified_dependabot(other_meta) and my_num > other_num:
        my_sc, ot_sc = _dep._extract_dependabot_package_scope(my_meta), _dep._extract_dependabot_package_scope(other_meta)
        if my_sc and ot_sc and my_sc == ot_sc:
            return "SUPERSEDED_DEPENDABOT_PR"
    return None


def resolve_th04_priority_lease(
    my_pr: dict[str, Any], concurrent_overlaps: list[dict[str, Any]], stage_branch: str = "staging", now_utc: datetime | None = None,
) -> dict[str, Any]:
    active_blockers: list[dict[str, Any]] = []
    queued_followers: list[dict[str, Any]] = []
    superseded_prs: list[dict[str, Any]] = []
    released_dependabot_leases: list[dict[str, Any]] = []
    my_key = _dep._pr_priority_key(my_pr)
    for ov in concurrent_overlaps or []:
        shared = list(ov.get("files") or [])
        if not shared:
            continue
        other_num = int(ov.get("pr_number") or ov.get("prNumber") or 0)
        other_author = str(ov.get("author") or "")
        other_head_ref = str(ov.get("head_ref") or ov.get("headRef") or "")
        aid_raw = ov.get("author_id") if ov.get("author_id") is not None else ov.get("authorId")
        other_aid = int(aid_raw) if aid_raw is not None and str(aid_raw).isdigit() else None
        other_atype = str(ov.get("author_type") or ov.get("authorType") or "")
        if not other_atype and other_aid is None and other_author.strip().lower() == "dependabot[bot]":
            other_atype = "Bot"
        other_is_dep = _dep._is_dependabot_pr(other_author, other_head_ref, None, False, author_id=other_aid, author_type=other_atype, changed_files=shared)
        other_meta = {
            "pr_number": other_num, "title": ov.get("title") or ov.get("pr_title") or "",
            "body": ov.get("body") or ov.get("pr_body") or "", "author": other_author,
            "author_id": other_aid, "author_type": other_atype, "head_ref": other_head_ref,
            "base_ref": ov.get("base_ref") or ov.get("baseRef") or "", "labels": ov.get("labels") or [],
            "updated_at": ov.get("updated_at") or ov.get("updatedAt") or "", "draft": bool(ov.get("draft")),
            "ci_failing": bool(ov.get("ci_failing") or ov.get("ciFailing")),
            "ci_conclusion": ov.get("ci_conclusion") or ov.get("ciConclusion") or "",
            "mergeable_state": ov.get("mergeable_state") or ov.get("mergeableState") or "",
            "is_stale": bool(ov.get("is_stale") or ov.get("isStale")),
            "is_bot": bool(other_atype.lower() == "bot" or other_is_dep or other_author.strip().lower() in _stg.TRUSTED_AUTOMERGE_ACTORS),
            "is_dependabot": other_is_dep,
            "task_uid": ov.get("task_uid") or _stg._extract_task_uid(str(ov.get("title") or ""), str(ov.get("body") or "")),
        }
        sup = _is_superseded_overlap(my_pr, other_meta, shared, stage_branch=stage_branch)
        if sup:
            superseded_prs.append({"pr_number": other_num, "reason": sup, "files": shared})
            continue
        if other_is_dep and _dep.is_dependabot_lease_stale_or_failing(other_meta, now_utc=now_utc):
            released_dependabot_leases.append({"pr_number": other_num, "reason": "STALE_OR_FAILING_DEPENDABOT_LEASE", "files": shared})
            continue
        rev_sup = _is_superseded_overlap(other_meta, my_pr, shared, stage_branch=stage_branch)
        if rev_sup:
            active_blockers.append({"pr_number": other_num, "files": shared, "priority_key": _dep._pr_priority_key(other_meta), "superseded_by_other": True, "reason": rev_sup})
            continue
        other_key = _dep._pr_priority_key(other_meta)
        if other_key < my_key:
            active_blockers.append({"pr_number": other_num, "files": shared, "priority_key": other_key, "superseded_by_other": False})
        else:
            queued_followers.append({"pr_number": other_num, "files": shared, "priority_key": other_key})
    active_blockers.sort(key=lambda b: b["priority_key"])
    queued_followers.sort(key=lambda f: f["priority_key"])
    if not active_blockers:
        return {"status": "LEASE_HOLDER" if queued_followers else "ISOLATED", "lease_holder_pr": int(my_pr.get("pr_number") or 0), "active_blockers": [], "queued_followers": queued_followers, "superseded_prs": superseded_prs, "released_dependabot_leases": released_dependabot_leases}
    return {"status": "QUEUED_BEHIND_LEASE_HOLDER", "lease_holder_pr": active_blockers[0]["pr_number"], "active_blockers": active_blockers, "queued_followers": queued_followers, "superseded_prs": superseded_prs, "released_dependabot_leases": released_dependabot_leases}
