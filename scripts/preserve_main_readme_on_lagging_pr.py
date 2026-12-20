#!/usr/bin/env python3
"""Deterministic helper for lagging PRs to preserve origin/main's newer README.md + docs/i18n/**.

Restores root README.md, profile/README.md (if present), and docs/i18n/** from origin/<base>
while preserving the PR's isolated docs/tasks/<TASK-UID>/README.md and all code changes.
"""

from __future__ import annotations

import argparse
import subprocess
import sys


def preserve_main_readmes(base_ref: str = "origin/main", dry_run: bool = False) -> list[str]:
    if not dry_run:
        subprocess.run(["git", "fetch", "origin", base_ref.split("/", 1)[-1]], check=True)

    tree_files = subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", base_ref],
        text=True,
    ).splitlines()

    targets = [
        f for f in tree_files
        if f in ("README.md", "profile/README.md") or f.startswith("docs/i18n/")
    ]
    if not targets:
        print(f"No managed README.md or docs/i18n/** files found on {base_ref}.")
        return []

    if dry_run:
        print(f"[dry-run] Would restore {len(targets)} file(s) from {base_ref}:")
        for t in targets:
            print(f"  - {t}")
        return targets

    subprocess.run(["git", "checkout", base_ref, "--", *targets], check=True)
    print(f"Restored {len(targets)} managed README/i18n file(s) from {base_ref} while preserving docs/tasks/**.")
    return targets


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Preserve origin/main README.md & docs/i18n/** on lagging PR branches.")
    parser.add_argument("--base-ref", default="origin/main", help="Git ref to restore from (default: origin/main)")
    parser.add_argument("--dry-run", action="store_true", help="Print files that would be restored without modifying worktree")
    args = parser.parse_args(argv)
    preserve_main_readmes(base_ref=args.base_ref, dry_run=args.dry_run)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
