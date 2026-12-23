#!/usr/bin/env python3
"""Deterministic GOV-PRIV-13 (PRIV-01..03) Privilege Anti-Escalation Gate."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from typing import Any

SKIP_EXT_RE = re.compile(r"\.(?:md|txt|svg|png|jpe?g|webp|gif|ico|lock|sum)$", re.IGNORECASE)
SKIP_FILE_RE = re.compile(
    r"(?:^|/)(?:privilege_escalation_gate\.py|privilege-escalation-guard\.js|governance-constitution\.json|"
    r"CONSTITUTION\.md|reusable-ai-spec-gate\.yml|arbitration_quorum_gate\.py|arbitration-council\.js|"
    r"package-lock\.json|pnpm-lock\.yaml|yarn\.lock|composer\.lock)$",
    re.IGNORECASE,
)
TEST_PATH_RE = re.compile(r"(?:^|/)(?:tests?|__tests__|spec)/|_test\.go$|\.(?:test|spec)\.[a-z0-9]+$|(?:^|/)test_[^/]+\.py$", re.IGNORECASE)
SENSITIVE_DB_CLI_PATH_RE = re.compile(r"(?:^|/)(?:database/(?:migrations|seeders)|app/Console/Commands|migrations|seeders|cmd)/", re.IGNORECASE)
BOT_WORKFLOW_PATH_RE = re.compile(r"^(?:\.github/workflows|actions|mcp|scripts)/", re.IGNORECASE)
COMMENT_LINE_RE = re.compile(r"^\s*(?://|/\*|\*|--|#)")

PRIV_ROLES = r"(?:super[_ -]?admin|supper[_ -]?admin|system[_ -]?admin|panel[_ -]?admin|administrator|admin|root|owner)"
RBAC_TABLES = r"(?:users|citizens|admins|roles|permissions|model_has_roles|model_has_permissions|role_user)"

PRIV01_ROLE_GRANT_RE = re.compile(
    rf"\b(?:assignRole|syncRoles|givePermissionTo|attachRole|addRole|grantRole|setRole|syncPermissions|promoteToAdmin|makeAdmin)\s*\([^)]*{PRIV_ROLES}",
    re.IGNORECASE,
)
PRIV01_DIRECT_ASSIGN_RE = re.compile(
    rf"(?:\b(?:is_super_admin|is_admin|isSuperAdmin|isAdmin)\s*(?:=>|:=|=|:)\s*(?:true|1|['\"]1['\"])"
    rf"|(?:->|\.)\s*(?:role|user_role|panel_role|admin_role)\s*=\s*['\"]{PRIV_ROLES}['\"]"
    rf"|['\"](?:role|user_role|panel_role|admin_role)['\"]\s*=>\s*['\"]{PRIV_ROLES}['\"]"
    rf"|\bclaims\s*\[\s*['\"](?:role|roles|is_admin|is_super_admin|admin|scope)['\"]\s*\]\s*=\s*['\"]?(?:{PRIV_ROLES}|true))",
    re.IGNORECASE,
)
PRIV01_BACKDOOR_RE = re.compile(
    r"(?:\bHM-\d{4,10}\b|email\s*===?\s*['\"][^'\"]+@[^'\"]+['\"]|user_?id\s*===?\s*\d+).*?(?:is_?admin|super_?admin|bypass|return\s+true|grant|allow_?admin)",
    re.IGNORECASE,
)
PRIV02_SQL_INSERT_RE = re.compile(rf"\bINSERT\s+(?:OR\s+REPLACE\s+|IGNORE\s+)?INTO\s+[`\"']?{RBAC_TABLES}\b", re.IGNORECASE)
PRIV02_SQL_UPDATE_RE = re.compile(
    r"\bUPDATE\s+[`\"']?(?:users|citizens|admins)\b[^\n;]*\bSET\b[^\n;]*(?:role|is_admin|is_super_admin|permissions|citizen_level|level_id|admin|password|email)",
    re.IGNORECASE,
)
PRIV02_ORM_WRITE_RE = re.compile(
    rf"(?:DB::table\(\s*['\"]{RBAC_TABLES}['\"]\s*\)->(?:insert|update|upsert|updateOrInsert)"
    r"|\b(?:Admin|SuperAdmin|RoleUser|ModelHasRole)::(?:create|updateOrCreate|firstOrCreate|insert|upsert)\s*\()",
    re.IGNORECASE,
)
PRIV02_SENSITIVE_PATH_RE = re.compile(
    r"(?:\b(?:User|Citizen)::(?:create|updateOrCreate|firstOrCreate|where\b[^\n]*->update)"
    r"|\b(?:assignRole|syncRoles|givePermissionTo|attachRole|syncPermissions)\s*\()",
    re.IGNORECASE,
)
PRIV03_CLI_MUTATION_RE = re.compile(
    rf"(?:\bphp\s+artisan\s+(?:tinker|db:seed|admin:|make:admin|user:promote|citizen:promote)"
    rf"|\b(?:mysql|psql)\b[^\n]*(?:UPDATE\s+[`\"']?(?:users|citizens|admins)|INSERT\s+(?:IGNORE\s+)?INTO\s+[`\"']?{RBAC_TABLES}))",
    re.IGNORECASE,
)
READONLY_GUARD_RE = re.compile(r"\b(?:hasRole|hasAnyRole|hasAllRoles|hasPermissionTo|middleware)\s*\(|!=\s*|!==\s*|<>", re.IGNORECASE)


def _iter_added_lines(patch: str) -> list[tuple[int, str]]:
    added, cur_line = [], 0
    for raw in str(patch or "").splitlines():
        if raw.startswith("@@"):
            m = re.search(r"\+(\d+)", raw)
            cur_line = int(m.group(1)) if m else cur_line
        elif raw.startswith("+") and not raw.startswith("+++"):
            added.append((cur_line, raw[1:]))
            cur_line += 1
        elif not raw.startswith("-"):
            cur_line += 1
    return added


def scan_pr_files(files: list[dict[str, Any]], *, is_bot: bool = False) -> list[dict[str, Any]]:
    """Scan PR diffs for GOV-PRIV-13 (PRIV-01..03) violations with zero read-only false positives."""
    violations: list[dict[str, Any]] = []
    for item in files or []:
        fname = str(item.get("filename") or "").replace("\\", "/")
        if not fname or str(item.get("status") or "") == "removed" or SKIP_EXT_RE.search(fname) or SKIP_FILE_RE.search(fname):
            continue
        in_sensitive = bool(SENSITIVE_DB_CLI_PATH_RE.search(fname))
        if TEST_PATH_RE.search(fname) and not in_sensitive:
            continue
        in_bot_plane = bool(is_bot or BOT_WORKFLOW_PATH_RE.search(fname))
        for lineno, line in _iter_added_lines(str(item.get("patch") or "")):
            stripped = line.strip()
            if not stripped or COMMENT_LINE_RE.match(stripped):
                continue
            rules: list[tuple[str, str]] = []
            if PRIV03_CLI_MUTATION_RE.search(stripped):
                rules.append(("PRIV-03", "Forbidden CLI/DB account or privilege mutation command (`GOV-PRIV-13`)."))
            if not READONLY_GUARD_RE.search(stripped):
                if PRIV01_ROLE_GRANT_RE.search(stripped):
                    rules.append(("PRIV-01", "Forbidden admin/super-admin role or permission grant (`GOV-PRIV-13`)."))
                elif PRIV01_DIRECT_ASSIGN_RE.search(stripped) and not re.search(r"(?:==|===|!=|!==)", stripped):
                    rules.append(("PRIV-01", "Forbidden direct admin/super-admin flag or JWT/OAuth claim injection (`GOV-PRIV-13`)."))
                elif PRIV01_BACKDOOR_RE.search(stripped):
                    rules.append(("PRIV-01", "Forbidden hardcoded identity-to-admin privilege bypass (`GOV-PRIV-13`)."))
            if PRIV02_SQL_INSERT_RE.search(stripped) or PRIV02_SQL_UPDATE_RE.search(stripped) or PRIV02_ORM_WRITE_RE.search(stripped):
                rules.append(("PRIV-02", "Forbidden direct user/citizen/RBAC database mutation (`GOV-PRIV-13`)."))
            elif in_sensitive and PRIV02_SENSITIVE_PATH_RE.search(stripped):
                rules.append(("PRIV-02", "Forbidden user/citizen privilege mutation inside migration/seeder/CLI path (`GOV-PRIV-13`)."))
            if in_bot_plane and rules and not any(r[0] == "PRIV-03" for r in rules):
                rules.append(("PRIV-03", "Autonomous bot/CI/script/MCP context attempted restricted identity or RBAC mutation (`GOV-PRIV-13`)."))
            for code, msg in rules:
                violations.append({"rule_code": code, "file": fname, "line": lineno, "message": msg, "snippet": stripped[:140]})
    return violations


def main() -> int:
    ap = argparse.ArgumentParser(description="GOV-PRIV-13 Privilege Anti-Escalation Gate")
    ap.add_argument("--base-sha", default="")
    ap.add_argument("--head-sha", default="")
    ap.add_argument("--input-json", default="")
    ap.add_argument("--is-bot", action="store_true")
    args = ap.parse_args()
    if args.input_json:
        data = json.loads(open(args.input_json, encoding="utf-8").read())
        files = data.get("files", data) if isinstance(data, dict) else data
    elif args.base_sha and args.head_sha:
        names = [p.strip() for p in subprocess.check_output(["git", "diff", "--name-only", args.base_sha, args.head_sha], text=True).splitlines() if p.strip()]
        files = [{"filename": n, "status": "modified", "patch": subprocess.check_output(["git", "diff", "-U0", args.base_sha, args.head_sha, "--", n], text=True, errors="replace")} for n in names]
    else:
        files = []
    violations = scan_pr_files(files, is_bot=args.is_bot)
    print(json.dumps({"law_id": "GOV-PRIV-13", "passed": not violations, "violation_count": len(violations), "violations": violations}, ensure_ascii=False))
    return 1 if violations else 0


if __name__ == "__main__":
    raise SystemExit(main())
