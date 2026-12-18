import json
import os
from pathlib import Path
import subprocess


def workspace_members():
    workspace = subprocess.check_output(["go", "env", "GOWORK"], text=True).strip()
    if not workspace or workspace == "off":
        return "off", set()

    path = Path(workspace)
    config = json.loads(
        subprocess.check_output(["go", "work", "edit", "-json", workspace], text=True)
    )
    return workspace, {
        (path.parent / entry["DiskPath"]).resolve() for entry in config["Use"] or []
    }


def main():
    workspace, members = workspace_members()
    scans = {
        "vuln": ["govulncheck"],
        "gosec": ["gosec", "-exclude=G102", "-severity", "medium", "-confidence", "medium"],
    }
    results = dict.fromkeys(scans, 0)
    for module in json.loads(os.environ["MODULES_JSON"]):
        mode = workspace if Path(module).resolve() in members else "off"
        print(f"=== Scanning Go module: {module} (GOWORK={mode}) ===", flush=True)
        for name, command in scans.items():
            status = subprocess.run(
                [*command, "./..."], cwd=module, env={**os.environ, "GOWORK": mode}
            ).returncode
            if status:
                print(f"{command[0]} exited {status} in {module}", flush=True)
                # Preserve scanner errors even when another module reports vulnerabilities.
                if results[name] in (0, 3) or name == "gosec":
                    results[name] = status

    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        for name, status in results.items():
            print(f"{name}_exit_code={status}", file=output)
    return int(any(results.values()))


if __name__ == "__main__":
    raise SystemExit(main())
