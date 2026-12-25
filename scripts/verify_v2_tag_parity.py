#!/usr/bin/env python3
"""Verify that remote floating tag @v2 resolves to the expected commit SHA."""

from __future__ import annotations

import argparse
import subprocess
import sys


def resolve_remote_tag_sha(ls_remote_output: str, tag: str) -> str | None:
    peeled_ref = f"refs/tags/{tag}^{{}}"
    direct_ref = f"refs/tags/{tag}"
    found: dict[str, str] = {}
    for raw_line in ls_remote_output.splitlines():
        parts = raw_line.strip().split()
        if len(parts) == 2:
            found[parts[1]] = parts[0].lower()
    return found.get(peeled_ref) or found.get(direct_ref)


def verify_tag_parity(remote: str, tag: str, expected_sha: str) -> int:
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
    remote_sha = resolve_remote_tag_sha(proc.stdout, tag)
    if remote_sha != expected:
        print(
            f"PARITY_MISMATCH: remote {remote} tag '{tag}' -> {remote_sha}, expected {expected}",
            file=sys.stderr,
        )
        return 1
    print(f"PARITY_OK: {remote} tag '{tag}' == {expected}")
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
