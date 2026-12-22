#!/usr/bin/env python3
"""First-class verified dependabot[bot] identity & strict manifest-only path policy."""

from __future__ import annotations

import re

DEPENDABOT_USER_ID = 49699333

DEPENDABOT_ALLOWED_FILE_RE = re.compile(
    r"^(?:.+/)?(?:"
    r"package\.json|package-lock\.json|yarn\.lock|pnpm-lock\.yaml|npm-shrinkwrap\.json|"
    r"go\.mod|go\.sum|"
    r"composer\.json|composer\.lock|"
    r"requirements(?:[-_.a-zA-Z0-9]+)?\.txt|pyproject\.toml|poetry\.lock|Pipfile(?:\.lock)?|uv\.lock|"
    r"Cargo\.toml|Cargo\.lock|"
    r"Gemfile(?:\.lock)?|"
    r"foundry\.toml|remappings\.txt|\.gitmodules|"
    r"Dockerfile(?:[-_.a-zA-Z0-9]+)?|docker-compose(?:[-_.a-zA-Z0-9]+)?\.ya?ml"
    r")$"
    r"|^\.github/workflows/[A-Za-z0-9._-]+\.ya?ml$"
)


def is_verified_dependabot_actor(
    login: str = "",
    actor: str = "",
    user_id: int | None = None,
    user_type: str = "",
) -> bool:
    norm_login = str(login or "").strip().lower()
    norm_actor = str(actor or "").strip().lower()
    is_dep_name = norm_login == "dependabot[bot]" or norm_actor == "dependabot[bot]"
    if not is_dep_name:
        return False
    if user_id is not None and int(user_id) == DEPENDABOT_USER_ID:
        return True
    return str(user_type or "").strip().lower() == "bot"


def evaluate_dependabot_manifest_scope(changed_files: list[str]) -> tuple[bool, list[str]]:
    normalized = [
        str(p or "").strip().replace("\\", "/")
        for p in (changed_files or [])
        if str(p or "").strip()
    ]
    if not normalized:
        return (False, [])
    disallowed = [
        p for p in normalized
        if ".." in p.split("/") or DEPENDABOT_ALLOWED_FILE_RE.match(p) is None
    ]
    return (len(disallowed) == 0, disallowed)
