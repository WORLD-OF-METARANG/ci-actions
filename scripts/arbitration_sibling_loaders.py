#!/usr/bin/env python3
"""Sibling Gate Module Loaders for Arbitration Quorum Gate (<= 115 LOC)."""
from __future__ import annotations

import importlib.util
import pathlib
from typing import Any

_SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent


def load_sibling_module(mod_name: str, filename: str) -> Any | None:
    path = _SCRIPTS_DIR / filename
    if not path.is_file():
        return None
    spec = importlib.util.spec_from_file_location(mod_name, path)
    if spec is None or spec.loader is None:
        return None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_consumer_mod = load_sibling_module("cross_repo_contract_arbiter", "cross_repo_contract_arbiter.py")
evaluate_consumer_arbiters = getattr(_consumer_mod, "evaluate_consumer_arbiters", None)

_auth_mod = load_sibling_module("auth_contract_gate", "auth_contract_gate.py")
scan_auth_contract_pr_files = getattr(_auth_mod, "scan_pr_files", None)

_dep_mod = load_sibling_module("dependabot_policy", "dependabot_policy.py")
DEPENDABOT_USER_ID = getattr(_dep_mod, "DEPENDABOT_USER_ID", 49699333)
is_verified_dependabot_actor = getattr(_dep_mod, "is_verified_dependabot_actor", None)
evaluate_dependabot_manifest_scope = getattr(_dep_mod, "evaluate_dependabot_manifest_scope", None)

_priv_mod = load_sibling_module("privilege_escalation_gate", "privilege_escalation_gate.py")
scan_privilege_escalation_pr_files = getattr(_priv_mod, "scan_pr_files", None)

_dg_mod = load_sibling_module("data_sovereignty_gate", "data_sovereignty_gate.py")
_dm_mod = load_sibling_module("data_impact_manifest", "data_impact_manifest.py")
if _dg_mod is not None and _dm_mod is not None:
    scan_data_sovereignty_pr_files = getattr(_dg_mod, "scan_pr_files", None)
    build_data_impact_manifest = getattr(_dm_mod, "build_data_impact_manifest", None)
    render_data_impact_markdown = getattr(_dm_mod, "render_data_impact_markdown", None)
else:
    scan_data_sovereignty_pr_files = None
    build_data_impact_manifest = None
    render_data_impact_markdown = None

_ad_mod = load_sibling_module("autonomy_domain_guard", "autonomy_domain_guard.py")
_al_mod = load_sibling_module("autonomy_lifecycle_gate", "autonomy_lifecycle_gate.py")
if _ad_mod is not None and _al_mod is not None:
    is_verified_bot_1001 = getattr(_ad_mod, "is_verified_bot_1001", None)
    evaluate_autonomy_domain_guard = getattr(_ad_mod, "evaluate_autonomy_domain_guard", None)
    evaluate_autonomy_lifecycle_gate = getattr(_al_mod, "evaluate_autonomy_lifecycle_gate", None)
else:
    is_verified_bot_1001 = None
    evaluate_autonomy_domain_guard = None
    evaluate_autonomy_lifecycle_gate = None
