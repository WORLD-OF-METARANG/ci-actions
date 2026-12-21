#!/usr/bin/env python3
"""
WORLD-OF-METARANG Control-Plane 5-Vault Governance Arbitration Council Gate.

Evaluates a Pull Request across 5 specialized control-plane arbiters:
  1. arbiter:task-hub                 — Task-UID scope alignment, sub-issue linkage, concurrent-PR file overlap
  2. arbiter:ci-actions               — Workflow/action integrity, secret hygiene, non-bypass compliance
  3. arbiter:repo-topology-code-graph — Cross-repo contract parity (shared-contracts, blockchain-abi) & blast radius
  4. arbiter:audit-engine             — 10-layer stability regression & test/guard deletion detection
  5. arbiter:executive-specs-docs     — Architectural charter compliance & monotonic METARANG-DOC-REV anti-downgrade

If ANY arbiter casts a VETO, the aggregate verdict is VETO (blocking merge).
"""

from __future__ import annotations

import json
import os
import re
import sys
from typing import Any

ARBITER_IDS = (
    "arbiter:task-hub",
    "arbiter:ci-actions",
    "arbiter:repo-topology-code-graph",
    "arbiter:audit-engine",
    "arbiter:executive-specs-docs",
)

BYPASS_PATTERNS = (
    re.compile(r"\bnosemgrep\b", re.IGNORECASE),
    re.compile(r"#\s*nosec\b", re.IGNORECASE),
    re.compile(r"\bgitleaks:allow\b", re.IGNORECASE),
    re.compile(r"secrets\s*:\s*inherit\b", re.IGNORECASE),
    re.compile(r"--no-verify\b", re.IGNORECASE),
)

DOC_REV_RE = re.compile(
    r"<!--\s*METARANG-DOC-REV:\s*([0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z)\s*\|\s*([A-Za-z0-9._-]+)\s*-->"
)

TASK_UID_RE = re.compile(r"\b(?:EP|MR)-[A-Z0-9-]+\b", re.IGNORECASE)
VALID_LINK_RE = re.compile(
    r"(?:Closes|Fixes|Resolves|Refs)\s+\[?(?:(?:WORLD-OF-METARANG/)?([a-z0-9._-]+))?#(\d+)\]?",
    re.IGNORECASE,
)
MISSING_HASH_RE = re.compile(
    r"(?:Closes|Fixes|Resolves|Refs)\s+(?:WORLD-OF-METARANG/)?task-hub(\d+)\b",
    re.IGNORECASE,
)

CRITICAL_CONTRACT_REPOS = {"shared-contracts", "blockchain-abi", "shared-sdk", "i18n-engine"}
SECURITY_GUARD_PATH_RE = re.compile(
    r"(?:^\.github/workflows/metarang-core\.yml$|^configs/gate-status\.json$|^configs/semgrep-custom-rules\.yml$|^configs/gitleaks\.toml$)"
)
TEST_FILE_RE = re.compile(
    r"(?:^|/)(?:__tests__|tests?)/|"
    r"(?:^|/)(?:test_|spec_)|"
    r"(?:^|/)(?:tests?|specs?)\.[a-zA-Z0-9]+$|"
    r"(?:[._-](?:tests?|specs?)\.)|"
    r"(?:(?:Test|Tests|Spec|Specs)\.[a-zA-Z0-9]+$)|"
    r"(?:\.t\.sol$)",
    re.IGNORECASE,
)
RUNTIME_CODE_RE = re.compile(
    r"\.(?:js|mjs|cjs|ts|tsx|py|go|php|sol|cs)$",
    re.IGNORECASE,
)
BUGFIX_BRANCH_RE = re.compile(r"^(?:fix|bugfix|hotfix)/", re.IGNORECASE)
BUGFIX_TITLE_RE = re.compile(r"^fix(?:\([^)]*\))?!?:", re.IGNORECASE)


def _extract_added_lines(patch: str) -> list[str]:
    added: list[str] = []
    for line in (patch or "").splitlines():
        if line.startswith("+") and not line.startswith("+++"):
            added.append(line[1:])
    return added


def _extract_removed_lines(patch: str) -> list[str]:
    removed: list[str] = []
    for line in (patch or "").splitlines():
        if line.startswith("-") and not line.startswith("---"):
            removed.append(line[1:])
    return removed


def evaluate_arbitration_quorum(context: dict[str, Any]) -> dict[str, Any]:
    """Evaluate all 5 control-plane arbiters deterministically."""
    repo = str(context.get("repo") or "").strip()
    pr_title = str(context.get("pr_title") or "")
    pr_body = str(context.get("pr_body") or "")
    pr_head_ref = str(context.get("pr_head_ref") or context.get("head_ref") or "").strip()
    pr_labels_raw = context.get("pr_labels") or context.get("labels") or []
    pr_labels = {
        str(lbl.get("name") if isinstance(lbl, dict) else lbl or "").strip().lower()
        for lbl in pr_labels_raw
        if lbl
    }
    is_bot = bool(context.get("is_bot", False))
    files: list[dict[str, Any]] = list(context.get("files") or [])
    concurrent_overlaps: list[dict[str, Any]] = list(context.get("concurrent_overlaps") or [])
    base_doc_revs: dict[str, str] = dict(context.get("base_doc_revs") or {})
    head_doc_revs: dict[str, str] = dict(context.get("head_doc_revs") or {})

    votes: list[dict[str, Any]] = []

    # 1. arbiter:task-hub
    th_findings: list[str] = []
    if not is_bot:
        uid_match = re.search(r"\*?\*?Task-UIDs?:?\*?\*?:?\s*([^\n\r]+)", pr_body, re.IGNORECASE)
        uids = TASK_UID_RE.findall(uid_match.group(1)) if uid_match else []
        if not uids:
            th_findings.append("Missing valid Task-UID (EP-* or MR-*) in PR body.")
        missing_hash = MISSING_HASH_RE.search(pr_body)
        if missing_hash:
            th_findings.append(
                f"Malformed Hub reference missing '#': use `Refs WORLD-OF-METARANG/task-hub#{missing_hash.group(1)}`."
            )
        if not VALID_LINK_RE.search(pr_body):
            th_findings.append("Missing linked Hub/sub-issue reference (`Refs` or `Closes WORLD-OF-METARANG/task-hub#<N>`).")
    for ov in concurrent_overlaps:
        other_num = ov.get("pr_number")
        shared_files = ov.get("files") or []
        if shared_files:
            th_findings.append(
                f"Concurrent open PR #{other_num} modifies overlapping protected file(s): {', '.join(shared_files[:5])}."
            )
    votes.append({
        "arbiter": "arbiter:task-hub",
        "domain": "Task-UID Scope, Linkage & Concurrent Overlap",
        "vote": "VETO" if th_findings else "APPROVE",
        "reasons": th_findings or ["Task-UID, issue linkage, and concurrent-PR isolation verified."],
    })

    # 2. arbiter:ci-actions
    ci_findings: list[str] = []
    for f in files:
        fname = str(f.get("filename") or "")
        status = str(f.get("status") or "")
        patch = str(f.get("patch") or "")
        if status == "removed" and SECURITY_GUARD_PATH_RE.match(fname):
            ci_findings.append(f"Removed mandatory governance/security file `{fname}`.")
        added_lines = _extract_added_lines(patch)
        if fname.startswith(".github/workflows/") or fname.startswith("actions/"):
            for ln in added_lines:
                if "secrets: inherit" in ln.lower():
                    ci_findings.append(f"`{fname}` introduces forbidden `secrets: inherit`.")
                if re.search(r"^\s*-?\s*uses:\s*[^@\s]+@(?:main|master|v\d+(?:\.\d+)*)\b", ln) and "WORLD-OF-METARANG/ci-actions/" not in ln and "./" not in ln:
                    ci_findings.append(f"`{fname}` adds unpinned 3rd-party action (40-char SHA required): `{ln.strip()}`.")
        if not fname.endswith(".md") and not TEST_FILE_RE.search(fname) and not fname.endswith("arbitration_quorum_gate.py") and not fname.endswith("arbitration-council.js"):
            for ln in added_lines:
                for pat in BYPASS_PATTERNS:
                    if pat.search(ln):
                        ci_findings.append(f"`{fname}` introduces forbidden Zero-Override bypass pattern (`{pat.pattern}`).")
                        break
    votes.append({
        "arbiter": "arbiter:ci-actions",
        "domain": "Workflow Integrity, SHA Pinning & Zero-Override",
        "vote": "VETO" if ci_findings else "APPROVE",
        "reasons": ci_findings or ["Workflow integrity, SHA pinning, and Zero-Override non-bypass verified."],
    })

    # 3. arbiter:repo-topology-code-graph
    topo_findings: list[str] = []
    removed_contracts = [
        str(f.get("filename") or "")
        for f in files
        if str(f.get("status") or "") == "removed"
        and (
            str(f.get("filename") or "").endswith(".proto")
            or str(f.get("filename") or "").startswith(("abis/", "contracts/", "schema/", "topology/"))
        )
    ]
    if removed_contracts:
        topo_findings.append(
            f"Deleted cross-repo contract/schema artifact(s) without deprecation tombstone: {', '.join(removed_contracts[:5])}."
        )
    if repo in CRITICAL_CONTRACT_REPOS:
        touches_contract = any(
            str(f.get("filename") or "").endswith((".proto", ".json", ".ts"))
            for f in files
        )
        mentions_blast = bool(re.search(r"blast|parity|shared-sdk|shared-contracts|atomic|sync", pr_body + " " + pr_title, re.IGNORECASE))
        if touches_contract and not mentions_blast and not is_bot:
            topo_findings.append(
                f"Contract-plane repository `{repo}` modified contract artifacts without documenting cross-repo blast-radius / parity impact."
            )
    votes.append({
        "arbiter": "arbiter:repo-topology-code-graph",
        "domain": "Cross-Repo Contract Parity & Blast Radius",
        "vote": "VETO" if topo_findings else "APPROVE",
        "reasons": topo_findings or ["Cross-repo contract parity and blast-radius boundaries intact."],
    })

    # 4. arbiter:audit-engine
    audit_findings: list[str] = []
    removed_tests = [
        str(f.get("filename") or "")
        for f in files
        if str(f.get("status") or "") == "removed" and TEST_FILE_RE.search(str(f.get("filename") or ""))
    ]
    if removed_tests:
        audit_findings.append(
            f"Stability degradation risk: deleted automated test file(s): {', '.join(removed_tests[:5])}."
        )
    net_test_deletions = sum(
        max(0, int(f.get("deletions") or 0) - int(f.get("additions") or 0))
        for f in files
        if TEST_FILE_RE.search(str(f.get("filename") or ""))
    )
    if net_test_deletions >= 40 and not re.search(r"refactor|replace|consolidat", pr_body + " " + pr_title, re.IGNORECASE):
        audit_findings.append(
            f"High net test deletion ({net_test_deletions} lines) without documented test replacement rationale."
        )
    for f in files:
        fname = str(f.get("filename") or "")
        if fname.endswith(".pyc") or "__pycache__/" in fname:
            audit_findings.append(f"Committed compiled artifact detected: `{fname}`.")

    is_bugfix_pr = (
        "bug" in pr_labels
        or bool(BUGFIX_BRANCH_RE.search(pr_head_ref))
        or bool(BUGFIX_TITLE_RE.search(pr_title.strip()))
    )
    modified_runtime_files = [
        str(f.get("filename") or "")
        for f in files
        if str(f.get("status") or "") != "removed"
        and RUNTIME_CODE_RE.search(str(f.get("filename") or ""))
        and not TEST_FILE_RE.search(str(f.get("filename") or ""))
    ]
    touched_test_files = [
        str(f.get("filename") or "")
        for f in files
        if str(f.get("status") or "") != "removed"
        and TEST_FILE_RE.search(str(f.get("filename") or ""))
    ]
    if not is_bot and is_bugfix_pr and modified_runtime_files and not touched_test_files:
        audit_findings.append(
            "Bugfix PR modifies runtime code "
            f"({', '.join(modified_runtime_files[:5])}) without adding or updating a regression test file "
            "(`*test*`, `*spec*`, `tests/**`, `__tests__/**`). Add a regression test before merge."
        )

    votes.append({
        "arbiter": "arbiter:audit-engine",
        "domain": "10-Layer Stability Regression & Test Guard",
        "vote": "VETO" if audit_findings else "APPROVE",
        "reasons": audit_findings or ["Zero stability regression, test deletion, or binary artifact risk detected."],
    })

    # 5. arbiter:executive-specs-docs
    docs_findings: list[str] = []
    for fp, base_rev in base_doc_revs.items():
        head_rev = head_doc_revs.get(fp, "")
        if base_rev and (not head_rev or head_rev < base_rev):
            docs_findings.append(
                f"Monotonic `METARANG-DOC-REV` downgrade on `{fp}` (head=`{head_rev or 'MISSING'}` < base=`{base_rev}`)."
            )
    for f in files:
        fname = str(f.get("filename") or "")
        if fname == "LICENSE" and str(f.get("status") or "") == "removed":
            docs_findings.append("Constitutional GNU AGPL-3.0 `LICENSE` file cannot be removed.")
        if fname.endswith(("README.md", "README.fa.md", "README.ar.md")):
            removed_lines = _extract_removed_lines(str(f.get("patch") or ""))
            added_lines = _extract_added_lines(str(f.get("patch") or ""))
            removed_revs = [m.group(1) for ln in removed_lines for m in [DOC_REV_RE.search(ln)] if m]
            added_revs = [m.group(1) for ln in added_lines for m in [DOC_REV_RE.search(ln)] if m]
            if removed_revs and (not added_revs or max(added_revs) < max(removed_revs)):
                docs_findings.append(
                    f"Patch downgrades or strips `METARANG-DOC-REV` in `{fname}` (removed `{max(removed_revs)}`)."
                )
    votes.append({
        "arbiter": "arbiter:executive-specs-docs",
        "domain": "Constitutional Charter & Monotonic Doc-Rev",
        "vote": "VETO" if docs_findings else "APPROVE",
        "reasons": docs_findings or ["Constitutional charter and monotonic METARANG-DOC-REV preserved."],
    })

    veto_arbiters = [v["arbiter"] for v in votes if v["vote"] == "VETO"]
    approved_count = sum(1 for v in votes if v["vote"] == "APPROVE")
    verdict = "VETO" if veto_arbiters else "APPROVE"

    rows = [
        f"| `{v['arbiter']}` | {v['domain']} | {'⛔ VETO' if v['vote'] == 'VETO' else '✅ APPROVE'} | {'; '.join(v['reasons'])} |"
        for v in votes
    ]
    summary_md = "\n".join([
        f"### ⚖️ WORLD-OF-METARANG 5-Vault Governance Arbitration Quorum (`{verdict}`)",
        "",
        f"- **Quorum Tally:** `{approved_count}/5` APPROVE · `{len(veto_arbiters)}/5` VETO",
        f"- **Check Run:** `governance-arbitration-quorum`",
        "",
        "| Arbiter | Control-Plane Domain | Vote | Rationale |",
        "| :--- | :--- | :---: | :--- |",
        *rows,
    ])

    return {
        "check_name": "governance-arbitration-quorum",
        "verdict": verdict,
        "approved_count": approved_count,
        "veto_count": len(veto_arbiters),
        "veto_arbiters": veto_arbiters,
        "votes": votes,
        "summary_markdown": summary_md,
    }


def main() -> int:
    payload_path = os.environ.get("ARBITRATION_INPUT_JSON", "")
    if not payload_path or not os.path.isfile(payload_path):
        print("::error::ARBITRATION_INPUT_JSON file is required.")
        return 2
    with open(payload_path, encoding="utf-8") as fh:
        ctx = json.load(fh)
    result = evaluate_arbitration_quorum(ctx)

    out_json = os.environ.get("ARBITRATION_OUTPUT_JSON", "")
    if out_json:
        with open(out_json, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(result, fh, ensure_ascii=False, indent=2)

    summary_path = os.environ.get("GITHUB_STEP_SUMMARY", "")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(result["summary_markdown"] + "\n\n")

    print(result["summary_markdown"])
    if result["verdict"] == "VETO":
        print(f"::error::Governance Arbitration Council cast VETO via {', '.join(result['veto_arbiters'])}. Merge is blocked.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
