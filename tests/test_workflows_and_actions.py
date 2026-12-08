import glob, sys, yaml

errors = []
for path in glob.glob(".github/workflows/*.yml") + glob.glob("actions/**/action.yml", recursive=True):
    try:
        with open(path, encoding="utf-8") as f:
            data = yaml.safe_load(f)
        if not isinstance(data, dict) or "name" not in data:
            errors.append(f"{path}: missing top-level 'name'")
    except Exception as e:
        errors.append(f"{path}: YAML syntax error -> {e}")

if errors:
    print("CI-for-CI Unit Tests FAILED:")
    for err in errors:
        print(" -", err)
    sys.exit(1)
print("All workflows and composite actions validated successfully (100% PASS).")
