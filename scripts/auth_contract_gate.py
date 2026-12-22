#!/usr/bin/env python3
"""
WORLD-OF-METARANG — Pre-Merge Auth & Session Contract Gate (CI-05 / GOV-STAGE-11).

Detects four high-impact auth/SSO/session regressions before merge:
  1. AUTH-REDIRECT-EXACT  — Single-origin exact string equality on OAuth redirect_to / back_url
                            / destination instead of parsed origin/host allowlist verification.
  2. AUTH-COOKIE-PATH     — Auth/session/token cookie writes missing root `path: "/"` / `path=/`.
  3. AUTH-SILENT-CATCH    — Empty or comment-only `catch` blocks swallowing auth/session failures.
  4. AUTH-CITIZEN-ID-CASE — Case-sensitive `HM-\\d+` or Citizen-ID RBAC checks without case folding.

Can be executed standalone against file paths or PR file payloads (`--pr-files-json`),
and imported directly by `scripts/arbitration_quorum_gate.py` to enforce `CI-05`.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from typing import Any

RUNTIME_EXTS = (".go", ".ts", ".tsx", ".js", ".mjs", ".cjs", ".jsx", ".php", ".py")
TEST_PATH_RE = re.compile(
    r"(?:^|/)(?:__tests__|tests?|e2e|fixtures?)/|"
    r"(?:^|/)(?:test_|spec_)|"
    r"(?:[._-](?:tests?|specs?)\.)|"
    r"(?:(?:Test|Tests|Spec|Specs)\.[a-zA-Z0-9]+$)",
    re.IGNORECASE,
)
AUTH_CONTEXT_PATH_RE = re.compile(
    r"(?:auth|login|logout|oauth|sso|session|token|cookie|redirect|rbac|citizen|permission|guard|middleware)",
    re.IGNORECASE,
)
AUTH_CONTEXT_CONTENT_RE = re.compile(
    r"(?:auth|login|oauth|sso|session|Bearer|setCookie|redirect_to|back_url|OAuthFrontendURL|citizen_?id|HM-\d{4,10})",
    re.IGNORECASE,
)

# 1. AUTH-REDIRECT-EXACT: exact string comparison on redirect_to / back_url / destination vs single configured origin
REDIRECT_VAR_RE = r"(?:destination|dest|redirect_?to|redirectTo|redirectUri|redirect_uri|back_?url|backURL|backUrl|return_?url|returnUrl|callback_?url|callbackUrl)"
CONFIGURED_ORIGIN_RE = r"(?:configured|frontEndURL|frontendURL|frontendUrl|allowedOrigin|allowed_origin|baseURL|baseUrl|appURL|appUrl|publicURL|publicUrl|expectedOrigin|origin)"
REDIRECT_EXACT_PATTERNS = (
    re.compile(
        rf"\b{REDIRECT_VAR_RE}\b\s*(?:===?|!==?)\s*\b{CONFIGURED_ORIGIN_RE}\b",
        re.IGNORECASE,
    ),
    re.compile(
        rf"\b{CONFIGURED_ORIGIN_RE}\b\s*(?:===?|!==?)\s*\b{REDIRECT_VAR_RE}\b",
        re.IGNORECASE,
    ),
)
REDIRECT_SAFE_ORIGIN_RE = re.compile(
    r"(?:url\.Parse\s*\(\s*(?:destination|dest|redirect|back)|new\s+URL\s*\(|"
    r"\.Hostname\s*\(\s*\)|\.Host\b|\.origin\b|strings\.EqualFold|allowedOrigins|allowlist)",
    re.IGNORECASE,
)

# 2. AUTH-COOKIE-PATH: auth cookie writes missing explicit root path "/"
AUTH_COOKIE_NAME_RE = r"(?:auth|token|access_token|refresh_token|session|sso|jwt|metarang_auth|hm_session)"
SET_COOKIE_CALL_RE = re.compile(
    rf"""\b(?:setCookie|Cookies\.set)\s*\(\s*["']{AUTH_COOKIE_NAME_RE}["']\s*,([^;\n]+)\)""",
    re.IGNORECASE,
)
DOCUMENT_COOKIE_RE = re.compile(
    rf"""document\.cookie\s*=\s*([`"'a-zA-Z0-9_$.+{{}}:=;/&%\-\s]+?{AUTH_COOKIE_NAME_RE}\s*=[^;\n]+)""",
    re.IGNORECASE,
)
GO_HTTP_COOKIE_RE = re.compile(
    rf"""http\.Cookie\s*\{{([^}}]*Name\s*:\s*["']{AUTH_COOKIE_NAME_RE}["'][^}}]*)\}}""",
    re.IGNORECASE | re.DOTALL,
)
PHP_SETCOOKIE_RE = re.compile(
    rf"""\bsetcookie\s*\(\s*["']{AUTH_COOKIE_NAME_RE}["']\s*,([^;\n]+)\)""",
    re.IGNORECASE,
)
ROOT_PATH_JS_RE = re.compile(r"""\bpath\s*:\s*["']/["']""", re.IGNORECASE)
ROOT_PATH_STR_RE = re.compile(r"""\bpath\s*=\s*/(?:\s|;|["'`]|$)""", re.IGNORECASE)
ROOT_PATH_GO_RE = re.compile(r"""\bPath\s*:\s*["']/["']""")

# 3. AUTH-SILENT-CATCH: empty or comment-only catch blocks in auth/session logic
CATCH_BLOCK_RE = re.compile(
    r"\bcatch\s*(?:\([^)]*\))?\s*\{([^{}]*)\}",
    re.DOTALL,
)
AUTH_TRY_OP_RE = re.compile(
    r"(?:/api/auth\b|/oauth\b|/sso\b|\blogin\b|\blogout\b|\bsignIn\b|\bsignOut\b|"
    r"\bsetCookie\b|document\.cookie\b|Cookies\.set\b|Cookies\.remove\b|"
    r"\bAuthorization\b|\bBearer\b|\brefreshToken\b|\baccessToken\b|\bauthToken\b|"
    r"\bverifyJwt\b|\bverifyToken\b|\bintrospect\b|\bauthenticate\b|\bauthorize\b|"
    r"\bgetSession\b|\bsessionToken\b|\boauthCallback\b|\bredirect_to\b|\bback_url\b)",
    re.IGNORECASE,
)
INFRA_CACHE_TRY_RE = re.compile(
    r"(?:caches\.default|\bedgeCache\b|\bephemeralCache(?:Get|Put|Delete)\b|"
    r"\bbuildEphemeralCacheRequest\b|\bREPO_REGISTRY_KV\b|\bkv\.(?:get|put|delete)\b|"
    r"\bcache\.(?:match|put|delete)\b|\bbale_recent_receipts\b|\bbale_disc_delivered\b)",
    re.IGNORECASE,
)

# 4. AUTH-CITIZEN-ID-CASE: case-sensitive HM-\d+ or Citizen-ID equality without case folding
HM_LITERAL_CMP_RE = re.compile(
    r"""(?:["']HM-(?!0{4,10}["'])\d{4,10}["']\s*(?:===?|!==?)\s*[^\n;)]+|[^\n;(]+\s*(?:===?|!==?)\s*["']HM-(?!0{4,10}["'])\d{4,10}["'])""",
    re.IGNORECASE,
)
CITIZEN_ID_VAR_RE = r"(?:citizen_?id|citizenId|citizenCode|citizen_code|hm_?code|hmCode|hm_?id|hmId)"
CITIZEN_VAR_CMP_RE = re.compile(
    rf"""(?:^|[^\w.])([^\n;()]*\b{CITIZEN_ID_VAR_RE}\b[^\n;()]*\s*(?:===?|!==?)\s*[^\n;()]+)""",
    re.IGNORECASE,
)
CITIZEN_LIST_INCLUDES_RE = re.compile(
    rf"""\.(?:includes|indexOf)\s*\(\s*[^)]*\b{CITIZEN_ID_VAR_RE}\b[^)]*\)""",
    re.IGNORECASE,
)
CASE_FOLD_RE = re.compile(
    r"(?:toLowerCase|toUpperCase|EqualFold|strings\.ToLower|strings\.ToUpper|"
    r"strtolower|strtoupper|strcasecmp|\.lower\s*\(|\.upper\s*\(|\.casefold\s*\(|"
    r"normalizeCitizenId|canonicalCitizenId|regexp\.|re\.IGNORECASE|/i\b)",
    re.IGNORECASE,
)
EMPTY_OR_NULL_CMP_RE = re.compile(
    r"""(?:===?|!==?)\s*(?:""|''|null|undefined|nil|None|false|true|0)\b|\b(?:""|''|null|undefined|nil|None)\s*(?:===?|!==?)""",
    re.IGNORECASE,
)


def _strip_comments(block: str) -> str:
    without_block = re.sub(r"/\*.*?\*/", "", block, flags=re.DOTALL)
    without_line = re.sub(r"//[^\n]*", "", without_block)
    return without_line.strip()


def _extract_preceding_try_body(text: str, catch_start: int) -> str:
    """Walk backwards from `catch` to extract the body of its matching `try { ... }` block."""
    idx = catch_start - 1
    while idx >= 0 and text[idx].isspace():
        idx -= 1
    if idx < 0 or text[idx] != "}":
        return ""
    depth = 0
    open_pos = -1
    for pos in range(idx, -1, -1):
        ch = text[pos]
        if ch == "}":
            depth += 1
        elif ch == "{":
            depth -= 1
            if depth == 0:
                open_pos = pos
                break
    if open_pos < 0:
        return ""
    prefix = text[max(0, open_pos - 32) : open_pos]
    if not re.search(r"\btry\s*$", prefix):
        return ""
    return text[open_pos + 1 : idx]


def _is_scannable_runtime_file(filename: str) -> bool:
    norm = filename.replace("\\", "/")
    if not norm.lower().endswith(RUNTIME_EXTS):
        return False
    if TEST_PATH_RE.search(norm):
        return False
    if norm.endswith(("auth_contract_gate.py", "arbitration_quorum_gate.py", "arbitration-council.js")):
        return False
    return True


def _line_number_at(text: str, offset: int) -> int:
    return text.count("\n", 0, max(0, offset)) + 1


def _extract_added_code_from_patch(patch: str) -> str:
    """Return added/context code lines from a unified diff, ignoring removed '-' lines."""
    out: list[str] = []
    for line in (patch or "").splitlines():
        if line.startswith(("+++", "---", "@@")):
            continue
        if line.startswith("+"):
            out.append(line[1:])
        elif line.startswith(" "):
            out.append(line[1:])
    return "\n".join(out)


def _extract_strictly_added_lines(patch: str) -> set[str]:
    added: set[str] = set()
    for line in (patch or "").splitlines():
        if line.startswith("+") and not line.startswith("+++"):
            stripped = line[1:].strip()
            if stripped:
                added.add(stripped)
    return added


def scan_source_text(filename: str, text: str, *, added_lines_only: set[str] | None = None) -> list[dict[str, Any]]:
    """Scan a single runtime source file (or reconstructed patch hunk) for CI-05 violations."""
    if not _is_scannable_runtime_file(filename) or not text:
        return []

    findings: list[dict[str, Any]] = []
    seen: set[tuple[str, int]] = set()
    is_auth_file = bool(AUTH_CONTEXT_PATH_RE.search(filename))
    has_auth_content = bool(AUTH_CONTEXT_CONTENT_RE.search(text))

    def _matches_added(snippet: str) -> bool:
        if added_lines_only is None:
            return True
        for raw_ln in snippet.splitlines():
            s = raw_ln.strip()
            if not s:
                continue
            if any(s in added_ln or added_ln in s for added_ln in added_lines_only):
                return True
        return False

    def _add(rule_id: str, line: int, message: str, snippet: str) -> None:
        key = (rule_id, line)
        if key in seen:
            return
        if not _matches_added(snippet):
            return
        seen.add(key)
        findings.append({
            "ci_rule": "CI-05",
            "rule_id": rule_id,
            "file": filename,
            "line": line,
            "message": message,
            "snippet": snippet.strip()[:160],
        })

    # 1. AUTH-REDIRECT-EXACT
    if is_auth_file or has_auth_content:
        for pat in REDIRECT_EXACT_PATTERNS:
            for m in pat.finditer(text):
                line_no = _line_number_at(text, m.start())
                line_text = text.splitlines()[line_no - 1] if line_no <= len(text.splitlines()) else m.group(0)
                if line_text.lstrip().startswith(("//", "#", "/*", "*")):
                    continue
                # Check immediate surrounding 6 lines for proper parsed-origin comparison
                lines = text.splitlines()
                window = "\n".join(lines[max(0, line_no - 4): min(len(lines), line_no + 3)])
                if REDIRECT_SAFE_ORIGIN_RE.search(window):
                    continue
                _add(
                    "AUTH-REDIRECT-EXACT",
                    line_no,
                    "Single-origin exact string equality on OAuth redirect_to/back_url/destination; "
                    "parse destination URL and compare scheme + host/origin against an allowlist.",
                    line_text,
                )

    # 2. AUTH-COOKIE-PATH
    for m in SET_COOKIE_CALL_RE.finditer(text):
        args_tail = m.group(1)
        line_no = _line_number_at(text, m.start())
        line_text = text.splitlines()[line_no - 1] if line_no <= len(text.splitlines()) else m.group(0)
        if line_text.lstrip().startswith(("//", "#", "/*", "*")):
            continue
        if not ROOT_PATH_JS_RE.search(args_tail):
            _add(
                "AUTH-COOKIE-PATH",
                line_no,
                'Auth cookie write via setCookie/Cookies.set is missing explicit root `path: "/"`.',
                m.group(0),
            )

    for m in DOCUMENT_COOKIE_RE.finditer(text):
        expr = m.group(1)
        line_no = _line_number_at(text, m.start())
        line_text = text.splitlines()[line_no - 1] if line_no <= len(text.splitlines()) else m.group(0)
        if line_text.lstrip().startswith(("//", "#", "/*", "*")):
            continue
        if not ROOT_PATH_STR_RE.search(expr):
            _add(
                "AUTH-COOKIE-PATH",
                line_no,
                'Auth cookie write via `document.cookie` is missing explicit root `path=/`.',
                m.group(0),
            )

    for m in GO_HTTP_COOKIE_RE.finditer(text):
        body = m.group(1)
        line_no = _line_number_at(text, m.start())
        if not ROOT_PATH_GO_RE.search(body):
            _add(
                "AUTH-COOKIE-PATH",
                line_no,
                'Go `http.Cookie` auth cookie struct is missing explicit root `Path: "/"`.',
                m.group(0),
            )

    for m in PHP_SETCOOKIE_RE.finditer(text):
        args_tail = m.group(1)
        line_no = _line_number_at(text, m.start())
        if not re.search(r"""["']/["']""", args_tail):
            _add(
                "AUTH-COOKIE-PATH",
                line_no,
                'PHP `setcookie` auth cookie call is missing explicit root path `"/"`.',
                m.group(0),
            )

    # 3. AUTH-SILENT-CATCH
    if is_auth_file or has_auth_content:
        for m in CATCH_BLOCK_RE.finditer(text):
            body = m.group(1)
            if _strip_comments(body) == "":
                line_no = _line_number_at(text, m.start())
                try_body = _extract_preceding_try_body(text, m.start())
                try_has_auth_op = bool(AUTH_TRY_OP_RE.search(try_body))
                try_is_pure_infra_cache = bool(try_body and INFRA_CACHE_TRY_RE.search(try_body) and not try_has_auth_op)
                if try_is_pure_infra_cache:
                    continue
                if not is_auth_file:
                    # Non-auth files (e.g. Cloudflare Workers, routers, scripts) are only flagged when
                    # the try block itself executes an auth/SSO/login/session/cookie operation.
                    if not try_has_auth_op:
                        continue
                _add(
                    "AUTH-SILENT-CATCH",
                    line_no,
                    "Empty or comment-only `catch` block silently swallows auth/session failure.",
                    m.group(0),
                )

    # 4. AUTH-CITIZEN-ID-CASE
    for lineno, raw_line in enumerate(text.splitlines(), 1):
        stripped = raw_line.strip()
        if not stripped or stripped.startswith(("//", "#", "/*", "*")):
            continue
        if CASE_FOLD_RE.search(stripped):
            continue
        if HM_LITERAL_CMP_RE.search(stripped):
            _add(
                "AUTH-CITIZEN-ID-CASE",
                lineno,
                "Case-sensitive comparison against `HM-*` Citizen-ID literal without case folding.",
                stripped,
            )
            continue
        if CITIZEN_LIST_INCLUDES_RE.search(stripped):
            _add(
                "AUTH-CITIZEN-ID-CASE",
                lineno,
                "Case-sensitive `.includes()`/`.indexOf()` on Citizen-ID without case folding.",
                stripped,
            )
            continue
        if CITIZEN_VAR_CMP_RE.search(stripped) and not EMPTY_OR_NULL_CMP_RE.search(stripped):
            # Ignore assignments like `const citizenId = ...` (only match ==, !=, ===, !==)
            if re.search(r"(?:===?|!==?)", stripped):
                _add(
                    "AUTH-CITIZEN-ID-CASE",
                    lineno,
                    "Case-sensitive Citizen-ID RBAC/identity comparison without case folding (`toUpperCase`/`EqualFold`).",
                    stripped,
                )

    return findings


def scan_pr_files(files: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Scan GitHub PR file list entries (`{filename, status, patch, content?}`) for CI-05 violations."""
    all_findings: list[dict[str, Any]] = []
    for f in files or []:
        fname = str(f.get("filename") or "")
        status = str(f.get("status") or "")
        if status == "removed" or not _is_scannable_runtime_file(fname):
            continue
        content = f.get("content")
        patch = str(f.get("patch") or "")
        if isinstance(content, str) and content:
            added_only = _extract_strictly_added_lines(patch) if patch else None
            all_findings.extend(scan_source_text(fname, content, added_lines_only=added_only))
        elif patch:
            reconstructed = _extract_added_code_from_patch(patch)
            added_only = _extract_strictly_added_lines(patch)
            all_findings.extend(scan_source_text(fname, reconstructed, added_lines_only=added_only))
    return all_findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="WORLD-OF-METARANG Pre-Merge Auth & Session Contract Gate (CI-05)")
    parser.add_argument("paths", nargs="*", help="Source files to scan directly.")
    parser.add_argument("--pr-files-json", default="", help="Path to JSON file containing PR file entries.")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit machine-readable JSON output.")
    args = parser.parse_args(argv)

    findings: list[dict[str, Any]] = []
    if args.pr_files_json:
        payload = json.loads(pathlib.Path(args.pr_files_json).read_text(encoding="utf-8"))
        files = payload.get("files", payload) if isinstance(payload, dict) else payload
        findings.extend(scan_pr_files(files))

    for p_str in args.paths:
        p = pathlib.Path(p_str)
        if p.is_file():
            findings.extend(scan_source_text(p.as_posix(), p.read_text(encoding="utf-8", errors="ignore")))

    result = {
        "gate": "CI-05",
        "passed": len(findings) == 0,
        "violation_count": len(findings),
        "violations": findings,
    }
    if args.as_json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        if findings:
            for v in findings:
                print(f"[CI-05:{v['rule_id']}] {v['file']}:{v['line']} — {v['message']}")
        else:
            print("[CI-05] Auth & Session Contract Gate PASSED (0 violations).")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
