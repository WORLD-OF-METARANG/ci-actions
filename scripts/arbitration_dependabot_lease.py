#!/usr/bin/env python3
"""Dependabot Verification, Lease TTL & PR Priority Ranking Helpers (<= 132 LOC)."""
from __future__ import annotations

from datetime import datetime, timezone
import importlib.util
import pathlib
import re
from typing import Any

_SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent


def _load(name: str, fn: str) -> Any:
    spec = importlib.util.spec_from_file_location(name, _SCRIPTS_DIR / fn)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_sib = _load("arbitration_sibling_loaders", "arbitration_sibling_loaders.py")
_stg = _load("arbitration_stage_k6_helpers", "arbitration_stage_k6_helpers.py")

DEPENDABOT_LEASE_TTL_SECONDS = 7 * 24 * 3600
FAILING_CI_CONCLUSIONS = {"failure", "timed_out", "cancelled", "action_required"}


def _is_dependabot_pr(
    author: str = "", head_ref: str = "", labels: set[str] | None = None, is_dependabot_flag: bool = False,
    *, author_id: int | None = None, author_type: str = "", changed_files: list[str] | None = None,
) -> bool:
    _ = (head_ref, labels, is_dependabot_flag)
    login = str(author or "").strip().lower()
    if login != "dependabot[bot]":
        return False
    if _sib.is_verified_dependabot_actor is not None:
        actor_ok = _sib.is_verified_dependabot_actor(login=login, user_id=author_id, user_type=author_type)
    else:
        actor_ok = (author_id is not None and int(author_id) == _sib.DEPENDABOT_USER_ID) or str(author_type or "").strip().lower() == "bot"
    if not actor_ok:
        return False
    if changed_files and _sib.evaluate_dependabot_manifest_scope is not None:
        scope_ok, _ = _sib.evaluate_dependabot_manifest_scope(changed_files)
        if not scope_ok:
            return False
    return True


def build_dependabot_maint_uid(repo: str) -> str:
    slug = re.sub(r"^WORLD-OF-METARANG/", "", str(repo or "REPO").strip(), flags=re.IGNORECASE)
    token = re.sub(r"[^A-Z0-9]+", "-", slug.upper()).strip("-") or "REPO"
    return f"MR-MAINT-DEPS-{token}"


def _severity_rank(title: str, body: str, labels: set[str]) -> int:
    text = f"{title}\n{body}".upper()
    if "tier:l4-architect" in labels or "CRITICAL" in text or "SEC-" in text or "security" in labels:
        return 4 if ("CRITICAL" in text or "tier:l4-architect" in labels) else 3
    if "tier:l3-advanced" in labels or "HIGH" in text or "bug" in labels:
        return 3
    if "tier:l2-standard" in labels or "MEDIUM" in text:
        return 2
    return 1 if "LOW" in text else 0


def _pr_priority_key(pr_meta: dict[str, Any]) -> tuple[int, int, int]:
    pr_num = int(pr_meta.get("pr_number") or pr_meta.get("prNumber") or 999999999)
    title, body, author = str(pr_meta.get("title") or ""), str(pr_meta.get("body") or ""), str(pr_meta.get("author") or "")
    head_ref = str(pr_meta.get("head_ref") or pr_meta.get("headRef") or "")
    labels = {str(lbl.get("name") if isinstance(lbl, dict) else lbl or "").strip().lower() for lbl in (pr_meta.get("labels") or []) if lbl}
    aid_raw = pr_meta.get("author_id") if pr_meta.get("author_id") is not None else pr_meta.get("authorId")
    author_id = int(aid_raw) if aid_raw is not None and str(aid_raw).isdigit() else None
    author_type = str(pr_meta.get("author_type") or pr_meta.get("authorType") or "")
    if not author_type and author_id is None and author.strip().lower() == "dependabot[bot]" and bool(pr_meta.get("is_bot") or pr_meta.get("isBot") or pr_meta.get("is_dependabot") or pr_meta.get("isDependabot")):
        author_type = "Bot"
    is_dep = _is_dependabot_pr(author, head_ref, labels, False, author_id=author_id, author_type=author_type)
    is_bot = bool(author_type.lower() == "bot" or is_dep or author.strip().lower() in _stg.TRUSTED_AUTOMERGE_ACTORS)
    task_uid = str(pr_meta.get("task_uid") or _stg._extract_task_uid(title, body)).upper()
    has_real_uid = bool(task_uid) and not task_uid.startswith("MR-MAINT-DEPS-")
    tier = 3 if is_dep else (2 if is_bot else (0 if has_real_uid else 1))
    return (tier, -_severity_rank(title, body, labels), pr_num)


def _extract_dependabot_package_scope(meta: dict[str, Any]) -> str:
    head_ref = str(meta.get("head_ref") or meta.get("headRef") or "").strip().lower()
    if head_ref.startswith("dependabot/"):
        parts = [p for p in head_ref.split("/") if p]
        if len(parts) >= 3:
            return "/".join(parts[1:])
    m = re.search(r"\bbump\s+([a-z0-9@._/-]+)\s+from\b", str(meta.get("title") or meta.get("pr_title") or "").strip().lower(), re.IGNORECASE)
    return m.group(1) if m else ""


def _meta_is_verified_dependabot(meta: dict[str, Any]) -> bool:
    author = str(meta.get("author") or meta.get("pr_author") or "")
    head_ref = str(meta.get("head_ref") or meta.get("headRef") or "")
    aid_raw = meta.get("author_id") if meta.get("author_id") is not None else meta.get("authorId")
    author_id = int(aid_raw) if aid_raw is not None and str(aid_raw).isdigit() else None
    author_type = str(meta.get("author_type") or meta.get("authorType") or "")
    if not author_type and author_id is None and author.strip().lower() == "dependabot[bot]":
        author_type = "Bot"
    raw_files = meta.get("files")
    changed = [str(it.get("filename") if isinstance(it, dict) else it or "") for it in raw_files if it] if isinstance(raw_files, list) and raw_files else None
    return _is_dependabot_pr(author, head_ref, None, False, author_id=author_id, author_type=author_type, changed_files=changed)


def is_dependabot_lease_stale_or_failing(meta: dict[str, Any], now_utc: datetime | None = None) -> bool:
    labels = {str(lbl.get("name") if isinstance(lbl, dict) else lbl or "").strip().lower() for lbl in (meta.get("labels") or []) if lbl}
    if not _meta_is_verified_dependabot(meta):
        return False
    if bool(meta.get("ci_failing") or meta.get("ciFailing") or meta.get("is_stale") or meta.get("isStale") or meta.get("draft")):
        return True
    if str(meta.get("ci_conclusion") or meta.get("ciConclusion") or "").strip().lower() in FAILING_CI_CONCLUSIONS:
        return True
    if str(meta.get("mergeable_state") or meta.get("mergeableState") or "").strip().lower() in {"dirty", "behind"}:
        return True
    if "arbitration:veto" in labels or "stale" in labels:
        return True
    updated_raw = str(meta.get("updated_at") or meta.get("updatedAt") or "").strip()
    if updated_raw:
        try:
            updated_dt = datetime.fromisoformat(updated_raw.replace("Z", "+00:00"))
            if ((now_utc or datetime.now(timezone.utc)) - updated_dt).total_seconds() > DEPENDABOT_LEASE_TTL_SECONDS:
                return True
        except ValueError:
            pass
    return False
