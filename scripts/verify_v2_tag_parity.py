#!/usr/bin/env python3
"""Verify that remote floating tag @v2 is a direct commit ref matching expected SHA (<= 80 LOC)."""

from __future__ import annotations

import argparse
import subprocess
import sys


def parse_remote_tag_refs(ls_remote_output: str, tag: str) -> tuple[str | None, str | None]:
    direct_ref = f"refs/tags/{tag}"
    peeled_ref = f"refs/tags/{tag}^{{}}"
    found: dict[str, str] = {}
    for raw_line in ls_remote_output.splitlines():
        parts = raw_line.strip().split()
        if len(parts) == 2:
            found[parts[1]] = parts[0].lower()
    return found.get(direct_ref), found.get(peeled_ref)


def is_direct_commit_tag(ls_remote_output: str, tag: str) -> bool:
    direct_sha, peeled_sha = parse_remote_tag_refs(ls_remote_output, tag)
    return bool(direct_sha) and (peeled_sha is None or peeled_sha == direct_sha)


def resolve_remote_tag_sha(ls_remote_output: str, tag: str) -> str | None:
    direct_sha, peeled_sha = parse_remote_tag_refs(ls_remote_output, tag)
    return peeled_sha or direct_sha


def verify_tag_parity(remote: str, tag: str, expected_sha: str, require_direct: bool = True) -> int:
    expected = expected_sha.strip().lower()
    if not expected or len(expected) != 40:
        print(f"ERROR: invalid 40-char expected SHA: {expected_sha!r}", file=sys.stderr)
        return 2
    proc = subprocess.run(
        ["git", "ls-remote", "--tags", remote, f"refs/tags/{tag}", f"refs/tags/{tag}^{{}}"],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        print(f"ERROR: git ls-remote failed: {proc.stderr.strip()}", file=sys.stderr)
        return 2
    if require_direct and not is_direct_commit_tag(proc.stdout, tag):
        direct_sha, _ = parse_remote_tag_refs(proc.stdout, tag)
        print(
            f"ANNOTATED_TAG_DRIFT: tag '{tag}' is an annotated tag object ({direct_sha}), expected direct commit ({expected})",
            file=sys.stderr,
        )
        return 1
    remote_sha = resolve_remote_tag_sha(proc.stdout, tag)
    if remote_sha != expected:
        print(f"PARITY_MISMATCH: remote tag '{tag}' -> {remote_sha}, expected {expected}", file=sys.stderr)
        return 1
    print(f"PARITY_OK: tag '{tag}' == {expected}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify floating @v2 tag parity.")
    parser.add_argument("--remote", default="origin")
    parser.add_argument("--tag", default="v2")
    parser.add_argument("--expected-sha", required=True)
    args = parser.parse_args()
    return verify_tag_parity(args.remote, args.tag, args.expected_sha)


if __name__ == "__main__":
    sys.exit(main())
