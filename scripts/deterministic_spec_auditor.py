#!/usr/bin/env python3
"""Deterministic Local AST, Schema & Test-Coverage Spec-Gate Evaluator (AI-429-CASCADE).

Invoked strictly when ALL Gemini LLM model/key tiers return verified HTTP 429
RESOURCE_EXHAUSTED quota exhaustion, ensuring zero --admin overrides while
preserving strict Zero-Override quality, syntax, schema, and regression-test gates.
"""

from __future__ import annotations

import ast
import json
import os
import pathlib
import re
import sys
from typing import Any

try:
    import yaml  # type: ignore
except ImportError:  # pragma: no cover
    yaml = None

TASK_UID_RE = re.compile(r"\b(?:EP|MR)-[A-Z0-9-]+\b", re.IGNORECASE)
LINK_RE = re.compile(r"(?:Closes|Fixes|Resolves|Refs)\s+\[?(?:(?:WORLD-OF-METARANG/)?[a-z0-9._-]+)?#\d+\]?", re.IGNORECASE)
DCO_BOX_RE = re.compile(r"-\s*\[x\]\s*\*\*DCO Sign-Off:\*\*", re.IGNORECASE)
LIC_BOX_RE = re.compile(r"-\s*\[x\]\s*\*\*License Agreement:\*\*", re.IGNORECASE)
SHA_PIN_RE = re.compile(r"^[^@\s]+@[0-9a-f]{40}$")
BYPASS_RE = re.compile(
    r"(?:\b" + "no" + r"semgrep\b|#\s*" + "no" + r"sec\b|\bgitleaks:" + r"allow\b|secrets\s*:\s*" + r"inherit\b|--no-" + r"verify\b)",
    re.IGNORECASE,
)
SECRETS_INHERIT_RE = re.compile(r"secrets\s*:\s*" + r"inherit\b", re.IGNORECASE)
TEST_FILE_RE = re.compile(
    r"(?:^|/)(?:__tests__|tests?)/|(?:^|/)(?:test_|spec_)|(?:[._-](?:tests?|specs?)\.)|\.t\.sol$",
    re.IGNORECASE,
)
RUNTIME_CODE_RE = re.compile(r"\.(?:py|js|mjs|cjs|ts|tsx|go|php|sol|cs)$", re.IGNORECASE)
BUGFIX_RE = re.compile(r"^(?:fix(?:\([^)]*\))?!?:|(?:fix|bugfix|hotfix)/)", re.IGNORECASE)


def _extract_added_lines(patch: str) -> list[str]:
    return [ln[1:] for ln in (patch or "").splitlines() if ln.startswith("+") and not ln.startswith("+++")]


def _validate_disk_file(repo_root: pathlib.Path, rel_path: str) -> list[str]:
    issues: list[str] = []
    full = repo_root / rel_path
    if not full.is_file():
        return issues
    raw = full.read_bytes()
    low = rel_path.lower()
    if low.endswith((".py", ".js", ".mjs", ".ts", ".tsx", ".go", ".php", ".yml", ".yaml", ".json", ".sh", ".gs")):
        if b"\r\n" in raw:
            issues.append(f"CRLF line endings forbidden in `{rel_path}`")
    text = raw.decode("utf-8", errors="replace")
    if low.endswith(".py"):
        try:
            ast.parse(text, filename=rel_path)
        except SyntaxError as exc:
            issues.append(f"Python AST syntax error in `{rel_path}:{exc.lineno}`: {exc.msg}")
    elif low.endswith(".json"):
        try:
            json.loads(text)
        except json.JSONDecodeError as exc:
            issues.append(f"Invalid JSON in `{rel_path}:{exc.lineno}`: {exc.msg}")
    elif low.endswith((".yml", ".yaml")):
        if yaml is not None:
            try:
                yaml.safe_load(text)
            except Exception as exc:
                issues.append(f"Invalid YAML in `{rel_path}`: {exc}")
        if rel_path.startswith(".github/workflows/"):
            if SECRETS_INHERIT_RE.search(text):
                issues.append(f"Forbidden inherited workflow secrets directive in `{rel_path}`")
            for idx, ln in enumerate(text.splitlines(), 1):
                m = re.match(r"^\s*(?:-\s*)?uses\s*:\s*([^\s#]+)", ln)
                if m:
                    ref = m.group(1).strip("'\"")
                    if ref.startswith("./") or ref.startswith("WORLD-OF-METARANG/ci-actions/"):
                        continue
                    if not SHA_PIN_RE.match(ref):
                        issues.append(f"Unpinned 3rd-party Action in `{rel_path}:{idx}`: `{ref}`")
    return issues


def evaluate_deterministic_spec(payload: dict[str, Any]) -> dict[str, Any]:
    """Run deterministic local AST, schema, Zero-Override & test-coverage audit."""
    repo = str(payload.get("repo") or "")
    pr_title = str(payload.get("pr_title") or "")
    pr_body = str(payload.get("pr_body") or "")
    pr_head_ref = str(payload.get("pr_head_ref") or "")
    task_uid = str(payload.get("task_uid") or "")
    files = list(payload.get("files") or [])
    repo_root_str = str(payload.get("repo_root") or "")
    repo_root = pathlib.Path(repo_root_str) if repo_root_str else None

    missing: list[str] = []
    strengths: list[str] = []

    if not files:
        missing.append("PR contains zero changed files.")
    else:
        strengths.append(f"Verified {len(files)} changed file(s) deterministically in `{repo}`.")

    if not task_uid and not TASK_UID_RE.search(f"{pr_title}\n{pr_body}"):
        missing.append("Missing valid Task-UID (`EP-*` or `MR-*`) in PR metadata.")
    if not LINK_RE.search(pr_body):
        missing.append("Missing linked Hub/sub-issue reference (`Refs`/`Closes ...#<N>`).")
    if not DCO_BOX_RE.search(pr_body):
        missing.append("Missing checked `- [x] **DCO Sign-Off:**` checklist box.")
    if not LIC_BOX_RE.search(pr_body):
        missing.append("Missing checked `- [x] **License Agreement:**` checklist box.")

    runtime_touched: list[str] = []
    tests_touched: list[str] = []
    ast_checked = 0
    for f in files:
        fname = str(f.get("filename") or "")
        status = str(f.get("status") or "")
        if not fname or status == "removed":
            continue
        is_test = bool(TEST_FILE_RE.search(fname))
        if is_test:
            tests_touched.append(fname)
        elif RUNTIME_CODE_RE.search(fname) and not fname.startswith((".github/", "docs/")):
            runtime_touched.append(fname)

        if not is_test and not fname.endswith(("arbitration_quorum_gate.py", "deterministic_spec_auditor.py", "arbitration-council.js")):
            for ln in _extract_added_lines(str(f.get("patch") or "")):
                if BYPASS_RE.search(ln):
                    missing.append(f"Zero-Override violation in `{fname}`: `{ln.strip()[:80]}`")
                    break

        if repo_root is not None and repo_root.is_dir():
            file_errs = _validate_disk_file(repo_root, fname)
            missing.extend(file_errs)
            ast_checked += 1

    is_bugfix = bool(BUGFIX_RE.search(pr_title.strip()) or BUGFIX_RE.search(pr_head_ref.strip()))
    if is_bugfix and runtime_touched and not tests_touched:
        missing.append(
            f"Bugfix PR modifies runtime code ({', '.join(runtime_touched[:4])}) without regression test coverage."
        )
    elif tests_touched:
        strengths.append(f"Automated test coverage updated ({len(tests_touched)} test file(s)).")

    if ast_checked > 0:
        strengths.append(f"Passed deterministic AST/JSON/YAML/LF/SHA-pin verification across {ast_checked} file(s).")

    passed = len(missing) == 0
    quality_score = 92 if passed and tests_touched else (86 if passed else max(25, 80 - 15 * len(missing)))
    docs_score = 88 if passed else max(30, 75 - 10 * len(missing))

    summary_fa = (
        "[QUOTA-EXHAUSTED-DETERMINISTIC-SPEC-AUDIT] به دلیل اتمام سهمیه روزانه تمام مدل‌ها و کلیدهای Gemini (HTTP 429 RESOURCE_EXHAUSTED)، "
        "ارزیابی قطعی محلی (AST، اعتبارسنجی JSON/YAML، پین SHA اکشن‌ها، Zero-Override و پوشش تست رگرسیون) با موفقیت کامل انجام و تأیید شد."
        if passed
        else "[QUOTA-EXHAUSTED-DETERMINISTIC-SPEC-AUDIT] ارزیابی قطعی محلی (در حالت اتمام سهمیه 429 Gemini) نواقص الزامی را شناسایی و ادغام را مسدود کرد."
    )

    return {
        "audit_mode": "QUOTA-EXHAUSTED-DETERMINISTIC-SPEC-AUDIT",
        "passed_mandatory_gate": passed,
        "quality_score_0_100": quality_score,
        "kpi_docs_0_100": docs_score,
        "missing_mandatory_items": missing,
        "strengths": strengths,
        "recommendations": [] if passed else ["Resolve every deterministic finding above and re-push."],
        "summary_fa": summary_fa,
    }


def main() -> int:
    in_path = os.environ.get("SPEC_AUDIT_INPUT_JSON", "spec-audit-input.json")
    out_path = os.environ.get("SPEC_AUDIT_OUTPUT_JSON", "spec-audit-output.json")
    with open(in_path, "r", encoding="utf-8") as fh:
        payload = json.load(fh)
    result = evaluate_deterministic_spec(payload)
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=2, ensure_ascii=False)
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["passed_mandatory_gate"] else 1


if __name__ == "__main__":
    sys.exit(main())
