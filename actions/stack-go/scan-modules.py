"""Run govulncheck (full-repo) and gosec (PR-diff-scoped when GOSEC_PR_DIFF_ONLY=true)."""
import json
import os
from pathlib import Path
import re
import subprocess

HEX_SHA_RE = re.compile(r"^[0-9a-f]{40}$")


def workspace_members():
    workspace = subprocess.check_output(["go", "env", "GOWORK"], text=True).strip()
    if not workspace or workspace == "off":
        return "off", set()
    path = Path(workspace)
    config = json.loads(subprocess.check_output(["go", "work", "edit", "-json", workspace], text=True))
    return workspace, {(path.parent / entry["DiskPath"]).resolve() for entry in config["Use"] or []}


def changed_go_files():
    if os.environ.get("GOSEC_PR_DIFF_ONLY", "").strip().lower() != "true":
        return None
    base_sha = os.environ.get("PR_BASE_SHA", "").strip().lower()
    if not HEX_SHA_RE.fullmatch(base_sha):
        return None
    try:
        subprocess.check_output(["git", "fetch", "--no-tags", "--depth=1", "origin", base_sha], stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        pass
    try:
        out = subprocess.check_output(["git", "diff", "--name-only", base_sha, "HEAD", "--"], text=True, stderr=subprocess.DEVNULL)
        return {Path(f.strip()).resolve() for f in out.splitlines() if f.strip().endswith(".go")}
    except subprocess.CalledProcessError:
        return None


def run_gosec_for_module(module: str, env: dict, pr_changed_go: set[Path] | None) -> int:
    if pr_changed_go is None:
        return subprocess.run(
            ["gosec", "-exclude=G102", "-severity", "medium", "-confidence", "medium", "./..."],
            cwd=module, env=env,
        ).returncode
    mod_root = Path(module).resolve()
    mod_changed = {p for p in pr_changed_go if p.is_relative_to(mod_root)}
    if not mod_changed:
        print(f"gosec skipped for untouched module {module} (0 changed .go files in PR)", flush=True)
        return 0
    proc = subprocess.run(
        ["gosec", "-exclude=G102", "-severity", "medium", "-confidence", "medium", "-fmt", "json", "-no-fail", "./..."],
        cwd=module, env=env, text=True, capture_output=True,
    )
    try:
        report = json.loads(proc.stdout or "{}")
    except json.JSONDecodeError:
        print(proc.stderr or proc.stdout, flush=True)
        return proc.returncode or 1
    issues = report.get("Issues") or []
    blocking = [i for i in issues if Path(i.get("file", "")).resolve() in mod_changed]
    for issue in blocking:
        print(f"[{issue.get('file')}:{issue.get('line')}] - {issue.get('rule_id')}: {issue.get('details')} (Severity: {issue.get('severity')})", flush=True)
    if blocking:
        print(f"gosec reported {len(blocking)} blocking finding(s) in PR-changed files of {module}", flush=True)
        return 1
    print(f"gosec passed on PR-changed files of {module} ({len(issues)} pre-existing findings in untouched files deferred)", flush=True)
    return 0


def main():
    workspace, members = workspace_members()
    pr_changed_go = changed_go_files()
    results = {"vuln": 0, "gosec": 0}
    for module in json.loads(os.environ["MODULES_JSON"]):
        mode = workspace if Path(module).resolve() in members else "off"
        mod_env = {**os.environ, "GOWORK": mode}
        print(f"=== Scanning Go module: {module} (GOWORK={mode}) ===", flush=True)
        v_rc = subprocess.run(["govulncheck", "./..."], cwd=module, env=mod_env).returncode
        if v_rc:
            print(f"govulncheck exited {v_rc} in {module}", flush=True)
            if results["vuln"] in (0, 3):
                results["vuln"] = v_rc
        g_rc = run_gosec_for_module(module, mod_env, pr_changed_go)
        if g_rc:
            results["gosec"] = g_rc

    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        for name, status in results.items():
            print(f"{name}_exit_code={status}", file=output)
    return int(any(results.values()))


if __name__ == "__main__":
    raise SystemExit(main())
