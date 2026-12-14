import glob
import re
import sys
import yaml

WORKFLOW_GLOB = ".github/workflows/*.yml"
ACTION_GLOB = "actions/**/action.yml"
SHA_PIN_RE = re.compile(r"^[^@\s]+@[0-9a-f]{40}$")
INTERNAL_PIN_RE = re.compile(r"^WORLD-OF-METARANG/ci-actions/.+@v2$")


def collect_validation_errors():
    errors = []
    paths = sorted(
        glob.glob(WORKFLOW_GLOB) + glob.glob(ACTION_GLOB, recursive=True)
    )
    if not paths:
        errors.append("No workflow or composite action files found.")
        return errors

    for path in paths:
        norm_path = path.replace("\\", "/")
        try:
            with open(path, "rb") as raw_f:
                raw_bytes = raw_f.read()
            if b"\r\n" in raw_bytes:
                errors.append(f"{norm_path}: CRLF line endings detected (must be LF)")

            text = raw_bytes.decode("utf-8")
            data = yaml.safe_load(text)
            if not isinstance(data, dict) or "name" not in data:
                errors.append(f"{norm_path}: missing top-level 'name'")
        except Exception as exc:
            errors.append(f"{norm_path}: YAML syntax error -> {exc}")
            continue

        for lineno, line in enumerate(text.splitlines(), 1):
            stripped = line.strip()
            if stripped.startswith("#"):
                continue

            # Guard 1: Forbid secrets: inherit
            if re.match(r"^secrets\s*:\s*inherit\b", stripped):
                errors.append(
                    f"{norm_path}:{lineno}: forbidden 'secrets: inherit' (Mandatory Rule #3)"
                )

            # Guard 2: Enforce 40-char SHA pinning on 3rd-party actions & @v2 on internal reusable calls
            m = re.match(r"^(?:-\s*)?uses\s*:\s*([^\s#]+)", stripped)
            if m:
                ref = m.group(1).strip("'\"")
                if ref.startswith("./"):
                    continue
                if ref.startswith("WORLD-OF-METARANG/"):
                    if not INTERNAL_PIN_RE.match(ref):
                        errors.append(
                            f"{norm_path}:{lineno}: internal action/workflow must use '@v2' -> {ref}"
                        )
                elif not SHA_PIN_RE.match(ref):
                    errors.append(
                        f"{norm_path}:{lineno}: unpinned 3rd-party action (must use 40-char commit SHA) -> {ref}"
                    )

    return errors


def test_workflows_and_actions_integrity():
    errors = collect_validation_errors()
    assert not errors, "CI-for-CI Unit Tests FAILED:\n - " + "\n - ".join(errors)


if __name__ == "__main__":
    errs = collect_validation_errors()
    if errs:
        print("CI-for-CI Unit Tests FAILED:")
        for err in errs:
            print(" -", err)
        sys.exit(1)
    print("All workflows and composite actions validated successfully (100% PASS).")
