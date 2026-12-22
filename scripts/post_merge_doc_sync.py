#!/usr/bin/env python3
"""Governance-controlled post-merge documentation synthesizer.

Reads newly merged docs/tasks/<TASK-UID>/README.md + repository metadata,
updates bounded `<!-- METARANG-AUTO-SECTION:<NAME>:START/END -->` sections and
monotonic `<!-- METARANG-DOC-REV: <ISO_UTC> | <COMMIT_SHA> -->` across README.md
and docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md, and emits a JSON sync manifest for
task-hub / audit-engine Repo_Readmes_Master synchronization.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess

DOC_REV_RE = re.compile(
    r"<!--\s*METARANG-DOC-REV:\s*[^\s>]+\s*\|\s*[^\s>]+\s*-->"
)
HEADER_START = "<!-- METARANG-7LANG-HEADER-START -->"


def stamp_doc_rev(text: str, iso_utc: str, commit_sha: str) -> str:
    tag = f"<!-- METARANG-DOC-REV: {iso_utc} | {commit_sha} -->"
    if DOC_REV_RE.search(text):
        return DOC_REV_RE.sub(tag, text, count=1)
    if HEADER_START in text:
        return text.replace(HEADER_START, f"{HEADER_START}\n{tag}", 1)
    return f"{tag}\n{text}"


def replace_bounded_section(text: str, section_name: str, new_body: str) -> str:
    start_marker = f"<!-- METARANG-AUTO-SECTION:{section_name}:START -->"
    end_marker = f"<!-- METARANG-AUTO-SECTION:{section_name}:END -->"
    if start_marker not in text or end_marker not in text:
        return text
    s_idx = text.index(start_marker) + len(start_marker)
    e_idx = text.index(end_marker, s_idx)
    return f"{text[:s_idx]}\n{new_body.strip()}\n{text[e_idx:]}"


def discover_recent_task_handoffs(repo_root: Path, limit: int = 5) -> list[dict[str, str]]:
    tasks_dir = repo_root / "docs" / "tasks"
    if not tasks_dir.is_dir():
        return []
    entries: list[dict[str, str]] = []
    for readme in sorted(tasks_dir.glob("*/README.md"), reverse=True):
        uid = readme.parent.name
        first_line = ""
        for ln in readme.read_text(encoding="utf-8", errors="replace").splitlines():
            if ln.strip().startswith("#"):
                first_line = ln.strip().lstrip("#").strip()
                break
        entries.append({"task_uid": uid, "title": first_line or uid, "path": f"docs/tasks/{uid}/README.md"})
        if len(entries) >= limit:
            break
    return entries


def sync_repo_docs(repo_root: Path, commit_sha: str, iso_utc: str | None = None) -> dict:
    ts = iso_utc or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    short_sha = commit_sha[:12] if commit_sha else "HEAD"
    handoffs = discover_recent_task_handoffs(repo_root)

    delivery_lines = [
        "| Task UID | Deliverable Summary | Handoff Reference |",
        "| :--- | :--- | :--- |",
    ]
    for h in handoffs:
        delivery_lines.append(f"| `{h['task_uid']}` | {h['title']} | [`{h['path']}`]({h['path']}) |")
    delivery_md = "\n".join(delivery_lines) if handoffs else "_No recent task handoffs recorded._"

    targets = []
    for candidate in ("profile/README.md", "README.md"):
        if (repo_root / candidate).exists():
            targets.append(candidate)
    for lang in ("fa", "ar", "ru", "zh", "tr", "ja"):
        rel = f"docs/i18n/README.{lang}.md"
        if (repo_root / rel).exists():
            targets.append(rel)

    updated: list[str] = []
    for rel in targets:
        fp = repo_root / rel
        original = fp.read_text(encoding="utf-8")
        bounded_content = replace_bounded_section(original, "RECENT_DELIVERIES", delivery_md)
        has_doc_rev = DOC_REV_RE.search(original) is not None
        if bounded_content != original or not has_doc_rev:
            content = stamp_doc_rev(bounded_content, ts, short_sha)
            if content != original:
                fp.write_text(content.replace("\r\n", "\n"), encoding="utf-8")
                updated.append(rel)

    return {
        "synced_at": ts,
        "commit_sha": short_sha,
        "updated_files": updated,
        "recent_handoffs": handoffs,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Post-merge governance doc synthesizer.")
    parser.add_argument("--repo-root", default=".")
    parser.add_argument("--commit-sha", default="")
    parser.add_argument("--manifest-out", default="")
    args = parser.parse_args(argv)

    repo_root = Path(args.repo_root).resolve()
    sha = args.commit_sha or subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=str(repo_root), text=True
    ).strip()
    result = sync_repo_docs(repo_root, sha)
    if args.manifest_out:
        Path(args.manifest_out).write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
