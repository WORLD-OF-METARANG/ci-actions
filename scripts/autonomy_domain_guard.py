#!/usr/bin/env python3
"""GOV-AUTONOMY-15 (AUTON-01..03) modular domain & identity guard (<= 140 LOC)."""
from __future__ import annotations

import re
from typing import Any

BOT_1001_LOGIN = "metarang-bot-1001[bot]"
BOT_1001_CITIZEN_ID = "BOT-1001"
BOT_1001_APP_ID = 6357994

BOT_1001_CLAIM_RE = re.compile(r"\*?\*?Citizen-ID:?\*?\*?:?\s*`?(BOT-1001)`?", re.IGNORECASE)
FORBIDDEN_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("solidity_contract", re.compile(r"\.sol$", re.IGNORECASE)),
    ("constitution_or_b2", re.compile(r"(?:^|/)constitution/(?:governance-constitution|ratified-domain-parameters|CONSTITUTION)", re.IGNORECASE)),
    ("sso_signing_or_jwks", re.compile(r"(?:^|/)(?:jwks|signing[-_]?keys?|jwt[-_]?keys?)|\.(?:pem|key|jwk)$", re.IGNORECASE)),
    ("brand_geometry", re.compile(r"(?:^|/)(?:brand[-_]?geometry|logo[-_]?geometry|00-design-system/brand/)", re.IGNORECASE)),
)


def is_verified_bot_1001(author_login: str, author_type: str = "") -> bool:
    """Return True strictly for cryptographic GitHub App metarang-bot-1001[bot]."""
    return (
        str(author_login or "").strip().lower() == BOT_1001_LOGIN
        and str(author_type or "").strip().lower() == "bot"
    )


def claims_bot_1001_identity(pr_body: str) -> bool:
    return bool(BOT_1001_CLAIM_RE.search(str(pr_body or "")))


def find_forbidden_autonomous_paths(repo: str, filenames: list[str]) -> list[dict[str, str]]:
    hits: list[dict[str, str]] = []
    repo_l = str(repo or "").strip().lower()
    for raw in filenames:
        fn = str(raw or "").replace("\\", "/")
        for scope, rx in FORBIDDEN_PATTERNS:
            if scope == "constitution_or_b2" and repo_l not in ("executive-specs", ""):
                continue
            if scope == "sso_signing_or_jwks" and repo_l not in ("sso-core", "") and not fn.lower().endswith((".pem", ".key", ".jwk")):
                continue
            if rx.search(fn):
                hits.append({"file": fn, "scope": scope})
                break
    return hits


def has_verified_human_codeowner_approval(
    reviews: list[dict[str, Any]],
    head_sha: str = "",
    verified_humans: set[str] | None = None,
    codeowners: set[str] | None = None,
) -> bool:
    """Return True if a ROSTER_VERIFIED human (and CODEOWNER when provided) APPROVED."""
    latest_by_user: dict[str, dict[str, Any]] = {}
    for rev in reviews or []:
        user = rev.get("user") if isinstance(rev.get("user"), dict) else {}
        login = str(user.get("login") or rev.get("author") or "").strip().lower()
        utype = str(user.get("type") or rev.get("user_type") or "").strip().lower()
        if not login or utype == "bot" or login.endswith("[bot]"):
            continue
        state = str(rev.get("state") or "").upper()
        if state in ("APPROVED", "CHANGES_REQUESTED", "DISMISSED"):
            latest_by_user[login] = rev

    vh = {u.lower() for u in (verified_humans or set())}
    co = {u.lower() for u in (codeowners or set())}
    for login, rev in latest_by_user.items():
        if str(rev.get("state") or "").upper() != "APPROVED":
            continue
        commit_id = str(rev.get("commit_id") or "").strip()
        if head_sha and commit_id and commit_id != head_sha:
            continue
        if vh and login not in vh:
            continue
        if co and login not in co:
            continue
        return True
    return False


def evaluate_autonomy_domain_guard(context: dict[str, Any]) -> dict[str, Any]:
    """Evaluate AUTON-01..03 for a PR context."""
    repo = str(context.get("repo") or "").strip()
    pr_body = str(context.get("pr_body") or "")
    pr_author = str(context.get("pr_author") or "")
    pr_author_type = str(context.get("pr_author_type") or "")
    pr_base_ref = str(context.get("pr_base_ref") or "main").strip()
    head_sha = str(context.get("pr_head_sha") or "")
    files = list(context.get("files") or [])
    filenames = [str(f.get("filename") or "") for f in files if isinstance(f, dict)]

    verified_bot = is_verified_bot_1001(pr_author, pr_author_type)
    claimed_bot = claims_bot_1001_identity(pr_body)
    rule_codes: list[str] = []
    findings: list[str] = []

    if claimed_bot and not verified_bot:
        rule_codes.append("AUTON-01")
        findings.append(
            f"AUTON-01 (BOT_1001_SPOOF_VETO): `Citizen-ID: BOT-1001` is reserved exclusively for GitHub App `{BOT_1001_LOGIN}` (`app_id: {BOT_1001_APP_ID}`, `user.type == Bot`), rejected for `{pr_author}`."
        )

    if verified_bot or claimed_bot:
        for hit in find_forbidden_autonomous_paths(repo, filenames):
            rule_codes.append("AUTON-02")
            findings.append(f"AUTON-02 (FORBIDDEN_AUTONOMOUS_SCOPE): `{hit['file']}` violates `{hit['scope']}` boundary.")

        control_plane = {str(r).lower() for r in (context.get("control_plane_repos") or [])}
        is_control_plane = repo.lower() in control_plane or repo.lower() == "ai-mcp-server"
        verified_humans = {str(u).lower() for u in (context.get("roster_verified_logins") or [])}
        codeowners = {str(u).lower() for u in (context.get("codeowners_logins") or [])}
        approved = has_verified_human_codeowner_approval(
            list(context.get("pr_reviews") or []),
            head_sha=head_sha,
            verified_humans=verified_humans or None,
            codeowners=codeowners or None,
        )
        if pr_base_ref.lower() == "main" and not approved:
            rule_codes.append("AUTON-03")
            findings.append(
                f"AUTON-03 (HUMAN_CODEOWNER_APPROVAL_REQUIRED): `BOT-1001` cannot merge into `main` on `{repo}` without an `APPROVED` review from a `ROSTER_VERIFIED` human `CODEOWNERS` specialist."
            )
        elif is_control_plane and pr_base_ref.lower() != "main" and bool(context.get("auto_merge_requested")):
            rule_codes.append("AUTON-03")
            findings.append(
                f"AUTON-03 (CONTROL_PLANE_STAGE_LOCK): `{repo}` requires human specialist review on `{pr_base_ref}` (A1 auto-stage merge disabled)."
            )

    return {
        "is_bot_1001": verified_bot,
        "claims_bot_1001": claimed_bot,
        "rule_codes": sorted(set(rule_codes)),
        "findings": findings,
        "veto": bool(rule_codes),
    }
