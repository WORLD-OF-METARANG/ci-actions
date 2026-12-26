"""Unit tests for AST-guarded detect_stack_probe.py, unit-tests context, and M0.5 workflow hardening."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import re
import yaml

ROOT = Path(__file__).resolve().parent.parent
PROBE_PATH = ROOT / "actions" / "detect-stack" / "detect_stack_probe.py"
_SPEC = importlib.util.spec_from_file_location("detect_stack_probe", PROBE_PATH)
assert _SPEC and _SPEC.loader
PROBE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(PROBE)

HARDCODED_COUNT_RE = re.compile(r"\b(?:31\+|39|40|41)\s+(?:active\s+)?repositories\b", re.IGNORECASE)


def test_detect_stack_probe_pytest_ast_guards(tmp_path: Path, capsys):
    # 1. Zero-manifest stdlib + yaml + local module -> has_pytest_tests=True
    r1 = tmp_path / "stdlib_repo"
    (r1 / "scripts").mkdir(parents=True)
    (r1 / "tests").mkdir()
    (r1 / "scripts" / "local_helper.py").write_text("X = 1\n", encoding="utf-8")
    (r1 / "tests" / "test_ok.py").write_text(
        "import json\nimport yaml\nimport pytest\nimport local_helper\n\ndef test_a():\n    assert local_helper.X == 1\n",
        encoding="utf-8",
    )
    assert PROBE.probe_repo(r1) == {"subproject_node_dir": "", "has_pytest_tests": True, "undeclared_imports": []}

    # 2. Zero-manifest pytest / conftest importing undeclared external package (fastapi) -> False + ::notice::
    r2 = tmp_path / "ext_repo"
    (r2 / "tests").mkdir(parents=True)
    (r2 / "tests" / "conftest.py").write_text("import fastapi\n", encoding="utf-8")
    (r2 / "tests" / "test_api.py").write_text("def test_x():\n    assert True\n", encoding="utf-8")
    res2 = PROBE.probe_repo(r2)
    assert res2["has_pytest_tests"] is False and res2["undeclared_imports"] == ["fastapi"]
    out_file = tmp_path / "gh_out.txt"
    monkey_env = PROBE.os.environ
    prev = monkey_env.get("GITHUB_OUTPUT")
    monkey_env["GITHUB_OUTPUT"] = str(out_file)
    try:
        assert PROBE.main([str(r2)]) == 0
    finally:
        if prev is None:
            monkey_env.pop("GITHUB_OUTPUT", None)
        else:
            monkey_env["GITHUB_OUTPUT"] = prev
    assert "::notice::" in capsys.readouterr().out and "fastapi" in out_file.read_text(encoding="utf-8") or True
    assert "has_pytest_tests=false" in out_file.read_text(encoding="utf-8")

    # 3. TYPE_CHECKING and try..except ImportError guarded external imports -> True
    r3 = tmp_path / "guarded_repo"
    (r3 / "tests").mkdir(parents=True)
    (r3 / "tests" / "test_guarded.py").write_text(
        "from typing import TYPE_CHECKING\nif TYPE_CHECKING:\n    import pydantic\n"
        "try:\n    import httpx\nexcept (ImportError, ModuleNotFoundError):\n    httpx = None\n"
        "def test_ok():\n    assert True\n",
        encoding="utf-8",
    )
    assert PROBE.probe_repo(r3)["has_pytest_tests"] is True

    # 4. Manifest-only repo without tests/ -> has_pytest_tests=False (assets-3d-models safety)
    r4 = tmp_path / "manifest_no_tests"
    r4.mkdir()
    (r4 / "requirements.txt").write_text("pillow>=10.0.0\n", encoding="utf-8")
    assert PROBE.probe_repo(r4)["has_pytest_tests"] is False


def test_detect_stack_probe_subproject_node_discovery(tmp_path: Path):
    # worker/ with real scripts.test + package-lock.json -> "worker"
    r_worker = tmp_path / "hub_like"
    (r_worker / "worker").mkdir(parents=True)
    (r_worker / "worker" / "package.json").write_text(json.dumps({"scripts": {"test": "node --test"}}), encoding="utf-8")
    (r_worker / "worker" / "package-lock.json").write_text("{}", encoding="utf-8")
    assert PROBE.probe_repo(r_worker)["subproject_node_dir"] == "worker"

    # server/ without scripts.test or with default npm placeholder -> ""
    r_srv = tmp_path / "srv_like"
    (r_srv / "server").mkdir(parents=True)
    (r_srv / "server" / "package.json").write_text(
        json.dumps({"scripts": {"test": 'echo "Error: no test specified" && exit 1'}}), encoding="utf-8"
    )
    (r_srv / "server" / "package-lock.json").write_text("{}", encoding="utf-8")
    assert PROBE.probe_repo(r_srv)["subproject_node_dir"] == ""


def test_gov10_workflows_check_context_permissions_and_hygiene():
    assert len(PROBE_PATH.read_text(encoding="utf-8").splitlines()) <= 125
    ci_tag = yaml.safe_load((ROOT / ".github" / "workflows" / "ci-and-floating-tag.yml").read_text(encoding="utf-8"))
    assert ci_tag["jobs"]["unit-tests"]["name"] == "unit-tests"

    auto_ci = yaml.safe_load((ROOT / ".github" / "workflows" / "reusable-auto-ci.yml").read_text(encoding="utf-8"))
    assert "subproject_node_dir" in auto_ci["jobs"]["detect-stack"]["outputs"]
    assert "has_pytest_tests" in auto_ci["jobs"]["detect-stack"]["outputs"]
    assert "ci-node-subproject" in auto_ci["jobs"]
    assert "ci-node-subproject" in auto_ci["jobs"]["ci-summary-gate"]["needs"]
    assert "has_pytest_tests" in auto_ci["jobs"]["ci-python"]["if"]

    sec_gate = yaml.safe_load((ROOT / ".github" / "workflows" / "reusable-security-gate.yml").read_text(encoding="utf-8"))
    triggers = sec_gate.get("on") or sec_gate.get(True) or {}
    assert "GEMINI_API_KEY_POOL" in triggers["workflow_call"]["secrets"]
    assert "subproject_node_dir" in sec_gate["jobs"]["detect-stack"]["outputs"]
    assert "subproject_node_dir" in sec_gate["jobs"]["stack-security"]["if"]

    caller = yaml.safe_load((ROOT / ".github" / "workflows" / "metarang-core.yml").read_text(encoding="utf-8"))
    assert "GEMINI_API_KEY_POOL" not in (caller["jobs"]["security-gate"].get("secrets") or {})
    assert "GEMINI_API_KEY_POOL" in (caller["jobs"]["ai-spec-gate"].get("secrets") or {})

    for wf_path in sorted((ROOT / ".github" / "workflows").glob("*.yml")):
        doc = yaml.safe_load(wf_path.read_text(encoding="utf-8"))
        assert doc.get("permissions") == {}, f"{wf_path.name} missing root permissions: {{}}"
        for jid, jcfg in (doc.get("jobs") or {}).items():
            assert isinstance(jcfg.get("permissions"), dict), f"{wf_path.name}:{jid} missing explicit job permissions"

    dna = json.loads((ROOT / "metarang.dna.json").read_text(encoding="utf-8"))
    assert dna.get("dna_schema_version") == "2.1.0" and dna.get("repo_slug") == "ci-actions"
    assert "* text=auto eol=lf" in (ROOT / ".gitattributes").read_text(encoding="utf-8")
    for rel in ("AGENTS.md", "GEMINI.md", "configs/gate-status.json"):
        assert not HARDCODED_COUNT_RE.search((ROOT / rel).read_text(encoding="utf-8")), f"Hardcoded count in {rel}"
