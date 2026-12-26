#!/usr/bin/env python3
"""Decoupled AST-guarded pytest & depth-1 subproject Node stack probe."""
from __future__ import annotations

import ast, json, os, sys
from pathlib import Path
from typing import Any

EXCLUDED_DIRS = frozenset({".git", "_ci_actions", "node_modules", "vendor", "lib", "Packages", "dist", "build", ".next", ".venv", "__pycache__"})
ALLOWED_TEST_EXTRAS = frozenset({"pytest", "_pytest", "yaml"})
IMPORT_GUARD_EXCS = frozenset({"ImportError", "ModuleNotFoundError"})


def detect_subproject_node_dir(repo_root: Path) -> str:
    if (repo_root / "package.json").is_file():
        return ""
    for entry in sorted(repo_root.iterdir(), key=lambda p: p.name):
        if not entry.is_dir() or entry.name.startswith(".") or entry.name in EXCLUDED_DIRS:
            continue
        pkg_file, lock_file = entry / "package.json", entry / "package-lock.json"
        if not (pkg_file.is_file() and lock_file.is_file()):
            continue
        try:
            data = json.loads(pkg_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        scripts = data.get("scripts") if isinstance(data, dict) else None
        test_cmd = str((scripts or {}).get("test") or "").strip() if isinstance(scripts, dict) else ""
        if test_cmd and "no test specified" not in test_cmd.lower():
            return entry.name
    return ""


def _build_local_module_allowlist(repo_root: Path) -> set[str]:
    allow: set[str] = set()
    for entry in repo_root.iterdir():
        if entry.name.startswith(".") or entry.name in EXCLUDED_DIRS:
            continue
        if entry.is_file() and entry.suffix == ".py":
            allow.add(entry.stem)
        elif entry.is_dir():
            allow.add(entry.name)
            for sub in entry.iterdir():
                if not sub.name.startswith(".") and sub.name not in EXCLUDED_DIRS:
                    allow.add(sub.stem if (sub.is_file() and sub.suffix == ".py") else (sub.name if sub.is_dir() else ""))
    allow.discard("")
    return allow


def _is_type_checking_guard(node: ast.AST) -> bool:
    return (isinstance(node, ast.Name) and node.id == "TYPE_CHECKING") or (
        isinstance(node, ast.Attribute) and node.attr == "TYPE_CHECKING"
    )


def _catches_import_error(handlers: list[ast.ExceptHandler]) -> bool:
    for h in handlers:
        nodes = list(h.type.elts) if isinstance(h.type, ast.Tuple) else ([h.type] if h.type is not None else [])
        if any(isinstance(n, ast.Name) and n.id in IMPORT_GUARD_EXCS for n in nodes):
            return True
    return False


def _collect_unguarded_imports(node: ast.AST, out: set[str]) -> None:
    if isinstance(node, ast.Import):
        out.update(a.name.split(".")[0] for a in node.names if a.name)
    elif isinstance(node, ast.ImportFrom):
        if node.level == 0 and node.module:
            out.add(node.module.split(".")[0])
    elif isinstance(node, ast.If) and _is_type_checking_guard(node.test):
        for child in node.orelse:
            _collect_unguarded_imports(child, out)
    elif isinstance(node, ast.Try) and _catches_import_error(node.handlers):
        for child in [*node.handlers, *node.orelse, *node.finalbody]:
            _collect_unguarded_imports(child, out)
    else:
        for child in ast.iter_child_nodes(node):
            _collect_unguarded_imports(child, out)


def detect_has_pytest_tests(repo_root: Path) -> tuple[bool, list[str]]:
    tests_dir = repo_root / "tests"
    if not tests_dir.is_dir():
        return False, []
    is_live = lambda p: p.is_file() and not (set(p.relative_to(repo_root).parts) & EXCLUDED_DIRS)
    test_files = sorted({p for pat in ("test_*.py", "*_test.py") for p in tests_dir.rglob(pat) if is_live(p)})
    if not test_files:
        return False, []
    if (repo_root / "requirements.txt").is_file() or (repo_root / "pyproject.toml").is_file():
        return True, []
    conftests = sorted({p for p in tests_dir.rglob("conftest.py") if is_live(p)})
    allowed = set(sys.stdlib_module_names) | ALLOWED_TEST_EXTRAS | _build_local_module_allowlist(repo_root)
    undeclared: set[str] = set()
    for py_file in [*test_files, *conftests]:
        try:
            tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
        except SyntaxError:
            return True, []
        imports: set[str] = set()
        _collect_unguarded_imports(tree, imports)
        undeclared.update(imports - allowed)
    return (False, sorted(undeclared)) if undeclared else (True, [])


def probe_repo(repo_root: Path) -> dict[str, Any]:
    has_pytest, undeclared = detect_has_pytest_tests(repo_root)
    return {"subproject_node_dir": detect_subproject_node_dir(repo_root), "has_pytest_tests": has_pytest, "undeclared_imports": undeclared}


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    res = probe_repo(Path(args[0]).resolve() if args else Path.cwd())
    if res["undeclared_imports"]:
        print(f"::notice::Zero-manifest pytest skipped; undeclared external import(s) in tests/: {', '.join(res['undeclared_imports'])}")
    if out_path := os.environ.get("GITHUB_OUTPUT", ""):
        with open(out_path, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(f"subproject_node_dir={res['subproject_node_dir']}\nhas_pytest_tests={'true' if res['has_pytest_tests'] else 'false'}\n")
    print(f"Probe -> subproject_node_dir='{res['subproject_node_dir']}' | has_pytest_tests={res['has_pytest_tests']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
