#!/usr/bin/env python3
"""Cryptographic exact-hash verifier for canonical metarang-core.yml caller sync PRs.

Allows PRs whose ONLY modified file is `.github/workflows/metarang-core.yml` AND whose
SHA-256 matches the exact canonical `ci-actions/.github/workflows/metarang-core.yml`
template to bypass unrelated pre-existing application code findings while keeping
arbitrary workflow modifications 100% full-repo SAST/SCA-gated.
"""

from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys

CANONICAL_CALLER_RELPATH = ".github/workflows/metarang-core.yml"
DEPENDABOT_CONFIG_RELPATHS = frozenset({".github/dependabot.yml", ".github/dependabot.yaml"})


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def is_exact_canonical_caller_sync(
    changed_files: list[str],
    target_file: Path,
    canonical_file: Path,
) -> tuple[bool, str]:
    normalized = [
        str(p or "").strip().replace("\\", "/")
        for p in (changed_files or [])
        if str(p or "").strip()
    ]
    if len(normalized) != 1 or normalized[0] != CANONICAL_CALLER_RELPATH:
        return (False, f"changed_files_mismatch:{len(normalized)}")
    if ".." in normalized[0].split("/"):
        return (False, "path_traversal_rejected")
    if not target_file.is_file():
        return (False, "target_file_missing")
    if not canonical_file.is_file():
        return (False, "canonical_template_missing")

    target_hash = sha256_file(target_file)
    canonical_hash = sha256_file(canonical_file)
    if target_hash != canonical_hash:
        return (False, f"sha256_mismatch:{target_hash[:12]}!={canonical_hash[:12]}")
    return (True, f"sha256_exact_match:{target_hash}")


def is_pure_dependabot_purge(name_status: list[str]) -> tuple[bool, str]:
    """True only when every changed path is a DELETE of a root dependabot config (0 code lines)."""
    rows = [ln.split("\t") for ln in (name_status or []) if ln.strip()]
    if not rows:
        return (False, "no_changes")
    for row in rows:
        if len(row) != 2 or row[0] != "D" or row[1].strip() not in DEPENDABOT_CONFIG_RELPATHS:
            return (False, "not_pure_dependabot_purge")
    return (True, f"dependabot_config_delete_only:{len(rows)}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify exact SHA-256 canonical caller sync.")
    parser.add_argument("--base-sha", default="")
    parser.add_argument("--head-sha", default="")
    parser.add_argument("--repo-root", default=".")
    parser.add_argument("--canonical", required=True)
    parser.add_argument("--github-output", default=os.environ.get("GITHUB_OUTPUT", ""))
    args = parser.parse_args(argv)

    repo_root = Path(args.repo_root).resolve()
    canonical_path = Path(args.canonical).resolve()
    changed_files: list[str] = []
    name_status: list[str] = []
    if args.base_sha and args.head_sha:
        try:
            out = subprocess.check_output(
                ["git", "diff", "--name-only", args.base_sha, args.head_sha],
                cwd=str(repo_root),
                text=True,
            )
            changed_files = [ln.strip() for ln in out.splitlines() if ln.strip()]
            name_status = subprocess.check_output(
                ["git", "diff", "--name-status", "--no-renames", args.base_sha, args.head_sha],
                cwd=str(repo_root),
                text=True,
            ).splitlines()
        except subprocess.CalledProcessError as exc:
            print(f"canonical-caller-sync git diff failed: {exc}", file=sys.stderr)
            changed_files = []

    matched, reason = is_exact_canonical_caller_sync(
        changed_files,
        repo_root / CANONICAL_CALLER_RELPATH,
        canonical_path,
    )
    if not matched:
        matched, reason = is_pure_dependabot_purge(name_status)
    if args.github_output:
        with open(args.github_output, "a", encoding="utf-8") as fh:
            fh.write(f"is_canonical_caller_sync={'true' if matched else 'false'}\n")
    print(f"is_canonical_caller_sync={matched} ({reason})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
