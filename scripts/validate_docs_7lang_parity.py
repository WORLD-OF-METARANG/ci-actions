#!/usr/bin/env python3
"""Deterministic 7-Language README Parity & Stale-PR Anti-Regression Validator.

Used by `WORLD-OF-METARANG/ci-actions` (`ci-docs-7lang-parity` job).
Validates:
1. Strict LF line endings on all modified documentation files.
2. Closed `<div ... itemscope itemtype="https://schema.org/SoftwareSourceCode">...</div>` inside METARANG-7LANG-HEADER.
3. Three valid `audit-engine` SVG badges.
4. Standardized `> **Architectural Role ...**` callout.
5. Single-line 7-language switcher with absolute GitHub URLs.
6. `dir="rtl"` attribute on Persian (`fa`) and Arabic (`ar`) localized READMEs.
7. Monotonic `<!-- METARANG-DOC-REV: <ISO_UTC> | <COMMIT_SHA> -->` guard preventing lagging feature PRs from downgrading `origin/main` READMEs.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

DOCS_ONLY_RE = re.compile(
    r"^(?:README\.md|README\.[A-Za-z0-9_-]+\.md|profile/README\.md|profile/README\.[A-Za-z0-9_-]+\.md|"
    r"GEMINI\.md|AGENTS\.md|docs/(?:[A-Za-z0-9._-]+/)*[A-Za-z0-9._-]+\.md)$"
)

DOC_REV_RE = re.compile(
    r"<!--\s*METARANG-DOC-REV:\s*([0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z)\s*\|\s*([A-Za-z0-9._-]+)\s*-->"
)

AUDIT_BADGE_RE = re.compile(
    r"!\[[^\]]+\]\(https://raw\.githubusercontent\.com/WORLD-OF-METARANG/audit-engine/main/badges/[A-Za-z0-9._-]+\.svg\)"
)

REQUIRED_LANG_TOKENS = ("English", "فارسی", "العربية", "Русский", "简体中文", "Türkçe", "日本語")


def is_docs_only_paths(paths: list[str]) -> bool:
    clean = [p.strip().replace("\\", "/") for p in paths if p and p.strip()]
    if not clean:
        return False
    return all(
        ".." not in p.split("/") and DOCS_ONLY_RE.match(p) is not None
        for p in clean
    )


def extract_doc_rev(text: str) -> tuple[str, str] | None:
    m = DOC_REV_RE.search(text or "")
    if not m:
        return None
    return m.group(1), m.group(2)


def validate_readme_header(text: str, rel_path: str) -> list[str]:
    errors: list[str] = []
    if "<!-- METARANG-7LANG-HEADER-START -->" not in text or "<!-- METARANG-7LANG-HEADER-END -->" not in text:
        errors.append(f"{rel_path}: missing METARANG-7LANG-HEADER-START / METARANG-7LANG-HEADER-END markers")
        return errors

    start = text.index("<!-- METARANG-7LANG-HEADER-START -->")
    end = text.index("<!-- METARANG-7LANG-HEADER-END -->", start)
    header = text[start:end]

    # 1. Closed Schema.org SoftwareSourceCode div
    open_div = re.search(
        r'<div\b[^>]*\bitemscope\b[^>]*itemtype="https://schema\.org/SoftwareSourceCode"[^>]*>',
        header,
        flags=re.IGNORECASE,
    )
    if not open_div:
        errors.append(
            f'{rel_path}: missing `<div itemscope itemtype="https://schema.org/SoftwareSourceCode">` in 7-lang header'
        )
    elif "</div>" not in header[open_div.end():]:
        errors.append(f"{rel_path}: unclosed Schema.org `<div>` tag before METARANG-7LANG-HEADER-END")

    # 2. Three valid audit-engine SVG badges
    badges = AUDIT_BADGE_RE.findall(header)
    if len(badges) < 3:
        errors.append(
            f"{rel_path}: expected at least 3 valid audit-engine SVG badges in header (found {len(badges)})"
        )

    # 3. Single-line 7-language switcher with absolute URLs
    switcher_lines = [
        ln for ln in header.splitlines()
        if all(tok in ln for tok in REQUIRED_LANG_TOKENS)
    ]
    if not switcher_lines:
        errors.append(f"{rel_path}: missing single-line 7-language switcher containing all 7 required languages")
    else:
        abs_links = re.findall(r"https://github\.com/WORLD-OF-METARANG/[^\s)]+", switcher_lines[0])
        if len(abs_links) < 7:
            errors.append(
                f"{rel_path}: 7-language switcher must use 7 absolute GitHub URLs on one line (found {len(abs_links)})"
            )

    # 4. Standardized Architectural Role callout
    if not re.search(r"^>\s*\*\*Architectural Role\s*\([^)]+\):\*\*", header, flags=re.MULTILINE):
        errors.append(
            f"{rel_path}: missing standardized `> **Architectural Role (<Branch> · REPO-XXX):**` callout in header"
        )

    return errors


def validate_rtl_file(text: str, rel_path: str) -> list[str]:
    if not re.search(r'dir=["\']rtl["\']', text, flags=re.IGNORECASE):
        return [f'{rel_path}: RTL localized README must include `dir="rtl"`']
    return []


def check_stale_pr_readme_regression(
    base_ref: str,
    changed_files: list[str],
    docs_only: bool,
    repo_root: Path,
) -> list[str]:
    if docs_only:
        return []

    readme_targets = [
        p for p in changed_files
        if p in ("README.md", "profile/README.md") or re.match(r"^docs/i18n/README\.[a-z]{2,5}\.md$", p)
    ]
    if not readme_targets:
        return []

    errors: list[str] = []
    for rel in readme_targets:
        try:
            base_text = subprocess.check_output(
                ["git", "show", f"{base_ref}:{rel}"],
                cwd=str(repo_root),
                text=True,
                stderr=subprocess.DEVNULL,
            )
        except subprocess.CalledProcessError:
            continue

        base_rev = extract_doc_rev(base_text)
        if not base_rev:
            continue

        head_path = repo_root / rel
        if not head_path.exists():
            errors.append(
                f"{rel}: non-docs PR deleted managed README (origin/main has METARANG-DOC-REV {base_rev[0]}). "
                "Run `python3 scripts/preserve_main_readme_on_lagging_pr.py` to restore main's README."
            )
            continue

        head_text = head_path.read_text(encoding="utf-8", errors="replace")
        head_rev = extract_doc_rev(head_text)
        if not head_rev or head_rev[0] < base_rev[0]:
            head_label = head_rev[0] if head_rev else "MISSING"
            errors.append(
                f"{rel}: stale-PR README regression blocked! PR METARANG-DOC-REV ({head_label}) is older than "
                f"{base_ref} ({base_rev[0]} | {base_rev[1]}). Run `python3 scripts/preserve_main_readme_on_lagging_pr.py` "
                "to preserve main's newer README while keeping docs/tasks/<TASK-UID>/README.md."
            )
    return errors


def validate_repository_changes(
    repo_root: Path,
    changed_files: list[str],
    base_ref: str = "origin/main",
) -> list[str]:
    errors: list[str] = []
    clean_files = [p.strip().replace("\\", "/") for p in changed_files if p and p.strip()]
    docs_only = is_docs_only_paths(clean_files)

    # 1. LF line endings for all modified doc files
    for rel in clean_files:
        if not DOCS_ONLY_RE.match(rel):
            continue
        fp = repo_root / rel
        if not fp.exists():
            continue
        raw = fp.read_bytes()
        if b"\r\n" in raw:
            errors.append(f"{rel}: CRLF line endings detected (must use LF)")

    # 2. Primary README header validation (when modified or when docs-only PR touches i18n)
    primary_candidates = [p for p in ("profile/README.md", "README.md") if p in clean_files]
    for rel in primary_candidates:
        fp = repo_root / rel
        if not fp.exists():
            continue
        text = fp.read_text(encoding="utf-8")
        # Enforce full 7-lang header contract whenever METARANG-7LANG-HEADER or docs/i18n exists
        has_i18n_bundle = (repo_root / "docs" / "i18n" / "README.fa.md").exists()
        if "METARANG-7LANG-HEADER-START" in text or has_i18n_bundle:
            errors.extend(validate_readme_header(text, rel))

    # 3. RTL check on Persian & Arabic localized READMEs
    for rtl_rel in (
        "docs/i18n/README.fa.md",
        "docs/i18n/README.ar.md",
        "docs/README.fa.md",
        "docs/README.ar.md",
        "README.fa.md",
        "README.ar.md",
    ):
        if rtl_rel in clean_files or (docs_only and (repo_root / rtl_rel).exists()):
            fp = repo_root / rtl_rel
            if fp.exists():
                errors.extend(validate_rtl_file(fp.read_text(encoding="utf-8"), rtl_rel))

    # 4. Stale-PR README anti-regression check on non-docs PRs
    errors.extend(check_stale_pr_readme_regression(base_ref, clean_files, docs_only, repo_root))
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate MetaRang 7-language README parity and stale-PR guards.")
    parser.add_argument("--base-sha", default=os.environ.get("BASE_SHA", ""))
    parser.add_argument("--head-sha", default=os.environ.get("HEAD_SHA", "HEAD"))
    parser.add_argument("--base-ref", default=os.environ.get("BASE_REF", "origin/main"))
    parser.add_argument("--repo-root", default=".")
    args = parser.parse_args(argv)

    repo_root = Path(args.repo_root).resolve()
    if args.base_sha:
        diff_out = subprocess.check_output(
            ["git", "diff", "--name-only", args.base_sha, args.head_sha],
            cwd=str(repo_root),
            text=True,
        )
    else:
        diff_out = subprocess.check_output(
            ["git", "diff", "--name-only", f"{args.base_ref}...{args.head_sha}"],
            cwd=str(repo_root),
            text=True,
        )
    changed_files = [ln.strip() for ln in diff_out.splitlines() if ln.strip()]
    errors = validate_repository_changes(repo_root, changed_files, base_ref=args.base_ref)
    if errors:
        print("::error::ci-docs-7lang-parity FAILED:")
        for err in errors:
            print(f" - {err}")
        return 1
    print(f"ci-docs-7lang-parity PASSED ({len(changed_files)} changed files verified).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
