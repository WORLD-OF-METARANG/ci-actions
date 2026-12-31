"""Fixture-backed regression tests for GOV-STAGE-11 (CI-05, TH-05, AUD-05, TH-04 promotion protection)
and the 6x labeled CI / governance comment burst fix.

Task-UID: MR-PATH1-STEP1-KV-SHIELD-AND-GOV-STAGE11
"""

from __future__ import annotations

import json
import pathlib
import sys
import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import arbitration_quorum_gate as aqg  # noqa: E402
import auth_contract_gate as acg  # noqa: E402


# Real defect snippet from core-microservices/services/auth-service/internal/service/oauth_redirect.go
REAL_OAUTH_REDIRECT_GO_DEFECT = """package service

import (
\t"errors"
\t"net/url"
)

var ErrUnauthorizedOAuthRedirect = errors.New("unauthorized redirect")

func OAuthFrontendURL(configured string, requested ...string) (*url.URL, error) {
\tfrontend, err := url.Parse(configured)
\tif err != nil || (frontend.Scheme != "https" && frontend.Scheme != "http") {
\t\treturn nil, ErrUnauthorizedOAuthRedirect
\t}
\tfor _, destination := range requested {
\t\tif destination != "" && destination != configured {
\t\t\treturn nil, ErrUnauthorizedOAuthRedirect
\t\t}
\t}
\treturn frontend, nil
}
"""

FIXED_OAUTH_REDIRECT_GO = """package service

import (
\t"errors"
\t"net/url"
\t"strings"
)

var ErrUnauthorizedOAuthRedirect = errors.New("unauthorized redirect")

func OAuthFrontendURL(configured string, requested ...string) (*url.URL, error) {
\tfrontend, err := url.Parse(configured)
\tif err != nil {
\t\treturn nil, ErrUnauthorizedOAuthRedirect
\t}
\tfor _, destination := range requested {
\t\tif destination == "" {
\t\t\tcontinue
\t\t}
\t\tdest, err := url.Parse(destination)
\t\tif err != nil || dest.Scheme != frontend.Scheme || !strings.EqualFold(dest.Host, frontend.Host) {
\t\t\treturn nil, ErrUnauthorizedOAuthRedirect
\t\t}
\t}
\treturn frontend, nil
}
"""

# Real defect snippet from web-nextjs/src/components/shared/sidebar/LoginMenuModule.tsx
REAL_LOGIN_MENU_TSX_DEFECT = """"use client";
import axios from "axios";

export function LoginMenuModule({ searchParams, setCookie, token }: any) {
  let params = searchParams.toString();
  if (params) {
    params += "&realExpireTime=12345";
    setCookie("auth", params);
  }

  async function fetchUserData() {
    try {
      const response = await axios.post("/api/auth/me", null, {
        headers: { Authorization: `Bearer ${token}` },
      });
      return response.data;
    } catch (err) {
      // console.error("Error fetching user data:", err);
    }
  }
  return fetchUserData;
}
"""

FIXED_LOGIN_MENU_TSX = """"use client";
import axios from "axios";

export function LoginMenuModule({ searchParams, setCookie, token, onAuthError }: any) {
  let params = searchParams.toString();
  if (params) {
    params += "&realExpireTime=12345";
    setCookie("auth", params, { path: "/", sameSite: "lax" });
  }

  async function fetchUserData() {
    try {
      const response = await axios.post("/api/auth/me", null, {
        headers: { Authorization: `Bearer ${token}` },
      });
      return response.data;
    } catch (err) {
      onAuthError(err);
      return null;
    }
  }
  return fetchUserData;
}
"""


def test_ci05_catches_real_oauth_redirect_exact_defect_and_allows_origin_check():
    violations = acg.scan_source_text(
        "services/auth-service/internal/service/oauth_redirect.go",
        REAL_OAUTH_REDIRECT_GO_DEFECT,
    )
    rule_ids = {v["rule_id"] for v in violations}
    assert "AUTH-REDIRECT-EXACT" in rule_ids, f"Expected AUTH-REDIRECT-EXACT, got: {violations}"

    clean = acg.scan_source_text(
        "services/auth-service/internal/service/oauth_redirect.go",
        FIXED_OAUTH_REDIRECT_GO,
    )
    assert clean == [], f"Fixed OAuth redirect check should pass cleanly: {clean}"


def test_ci05_catches_real_login_menu_cookie_path_and_silent_catch():
    violations = acg.scan_source_text(
        "src/components/shared/sidebar/LoginMenuModule.tsx",
        REAL_LOGIN_MENU_TSX_DEFECT,
    )
    rule_ids = {v["rule_id"] for v in violations}
    assert "AUTH-COOKIE-PATH" in rule_ids, f"Expected AUTH-COOKIE-PATH, got: {violations}"
    assert "AUTH-SILENT-CATCH" in rule_ids, f"Expected AUTH-SILENT-CATCH, got: {violations}"

    clean = acg.scan_source_text(
        "src/components/shared/sidebar/LoginMenuModule.tsx",
        FIXED_LOGIN_MENU_TSX,
    )
    assert clean == [], f"Fixed LoginMenuModule should pass cleanly: {clean}"


def test_ci05_catches_case_sensitive_citizen_id_and_allows_case_folded():
    bad_ts = """
export function isLeadArchitect(user: { code: string; citizenId: string }, allowed: string[]) {
  if (user.code === "HM-2000001") return true;
  if (allowed.includes(user.citizenId)) return true;
  return false;
}
"""
    good_ts = """
export function isLeadArchitect(user: { code: string; citizenId: string }, allowed: string[]) {
  if (user.code.toUpperCase() === "HM-2000001") return true;
  const normalized = user.citizenId.toUpperCase();
  if (allowed.map(x => x.toUpperCase()).includes(normalized)) return true;
  return false;
}
"""
    violations = acg.scan_source_text("src/lib/rbac.ts", bad_ts)
    assert any(v["rule_id"] == "AUTH-CITIZEN-ID-CASE" for v in violations)
    assert acg.scan_source_text("src/lib/rbac.ts", good_ts) == []


def test_ci05_semgrep_custom_rules_present_and_valid():
    import re as _re
    cfg = yaml.safe_load((REPO_ROOT / "configs" / "semgrep-custom-rules.yml").read_text(encoding="utf-8"))
    by_id = {r["id"]: r for r in cfg["rules"]}
    expected = {
        "metarang-auth-redirect-exact",
        "metarang-auth-cookie-path",
        "metarang-auth-silent-catch",
        "metarang-auth-citizen-id-case",
    }
    assert expected.issubset(set(by_id)), f"Missing Semgrep CI-05 rules: {expected - set(by_id)}"
    cid_rule = by_id["metarang-auth-citizen-id-case"]
    pat_pos = cid_rule["patterns"][0]["pattern-regex"]
    pat_neg = cid_rule["patterns"][1]["pattern-not-regex"]
    # Case-sensitive real HM ID matches positive and is NOT excluded by negative
    bad = 'if (user.code === "HM-2000001") return true;'
    m_bad = _re.search(pat_pos, bad)
    assert m_bad and not _re.search(pat_neg, m_bad.group(0))
    # Case-folded HM ID IS excluded by negative across the full matched span
    good = 'if (user.code.toUpperCase() === "HM-2000001") return true;'
    m_good = _re.search(pat_pos, good)
    assert (not m_good) or bool(_re.search(pat_neg, m_good.group(0)))
    # Placeholder HM-0000000 sentinel does not false-positive
    assert not _re.search(pat_pos, 'return cid !== "HM-0000000";')


def test_ci05_arbitration_gate_vetoes_auth_contract_regression():
    res = aqg.evaluate_arbitration_quorum({
        "repo": "web-nextjs",
        "pr_number": 501,
        "pr_title": "fix(auth): update login menu",
        "pr_body": "- Task-UID: `MR-FIX-AUTH-02`\n- Refs WORLD-OF-METARANG/task-hub#145",
        "pr_author": "dev1",
        "pr_base_ref": "staging",
        "pr_head_ref": "fix/login-cookie",
        "dokploy_stage_enabled": True,
        "stage_branch": "staging",
        "files": [
            {
                "filename": "src/components/shared/sidebar/LoginMenuModule.tsx",
                "status": "modified",
                "additions": 3,
                "deletions": 1,
                "patch": '+  setCookie("auth", params);\n+  try { login(); } catch (err) { /* ignore */ }',
            },
            {
                "filename": "tests/login.spec.ts",
                "status": "modified",
                "additions": 5,
                "deletions": 0,
                "patch": "+test('login', () => {});",
            },
        ],
    })
    assert res["verdict"] == "VETO"
    assert "arbiter:ci-actions" in res["veto_arbiters"]
    ci_vote = next(v for v in res["votes"] if v["arbiter"] == "arbiter:ci-actions")
    assert "CI-05" in ci_vote["rule_codes"]


def test_th05_stage_first_routing_blocks_direct_main_bugfix_and_allows_staging_or_emergency():
    base_ctx = {
        "repo": "core-microservices",
        "pr_number": 601,
        "pr_title": "fix(auth): allow deep-link callback URLs",
        "pr_body": "- Task-UID: `MR-FIX-AUTH-03`\n- Refs WORLD-OF-METARANG/task-hub#145",
        "pr_author": "hosseinqadiri",
        "pr_head_ref": "fix/oauth-redirect",
        "dokploy_stage_enabled": True,
        "stage_branch": "staging",
        "files": [
            {
                "filename": "services/auth-service/internal/service/oauth_redirect.go",
                "status": "modified",
                "additions": 4,
                "deletions": 2,
                "patch": "+dest, err := url.Parse(destination)",
            },
            {
                "filename": "services/auth-service/internal/service/oauth_redirect_test.go",
                "status": "modified",
                "additions": 10,
                "deletions": 0,
                "patch": "+func TestOAuthRedirect(t *testing.T) {}",
            },
        ],
    }

    # Direct bugfix -> main MUST be vetoed under TH-05
    res_main = aqg.evaluate_arbitration_quorum({**base_ctx, "pr_base_ref": "main"})
    assert res_main["verdict"] == "VETO"
    th_vote = next(v for v in res_main["votes"] if v["arbiter"] == "arbiter:task-hub")
    assert "TH-05" in th_vote["rule_codes"]

    # Bugfix -> staging MUST pass
    res_stage = aqg.evaluate_arbitration_quorum({**base_ctx, "pr_base_ref": "staging"})
    assert res_stage["verdict"] == "APPROVE", res_stage

    # Emergency override label -> main MUST pass
    res_emergency = aqg.evaluate_arbitration_quorum({
        **base_ctx,
        "pr_base_ref": "main",
        "pr_labels": ["hotfix:emergency-main"],
    })
    assert res_emergency["verdict"] == "APPROVE", res_emergency

    # Docs/CI-only bugfix -> main MUST NOT be blocked by TH-05
    res_ci_only = aqg.evaluate_arbitration_quorum({
        **base_ctx,
        "pr_base_ref": "main",
        "files": [
            {
                "filename": ".github/workflows/metarang-core.yml",
                "status": "modified",
                "additions": 2,
                "deletions": 0,
                "patch": "+  cancel-in-progress: true",
            }
        ],
    })
    assert res_ci_only["verdict"] == "APPROVE", res_ci_only


def test_th04_protects_official_stage_promotion_prs_from_stale_autoclose():
    # Official promotion PR (staging -> main AND promote/MR-FIX-AUTH-01 -> main) overlapping metarang-core.yml
    res = aqg.evaluate_arbitration_quorum({
        "repo": "web-nextjs",
        "pr_number": 702,
        "pr_title": "fix(ci): harden metarang-core.yml (MR-FIX-WEB-CI-01)",
        "pr_body": "- Task-UID: `MR-FIX-WEB-CI-01`\n- Refs WORLD-OF-METARANG/task-hub#145",
        "pr_author": "hosseinqadiri",
        "pr_base_ref": "main",
        "pr_head_ref": "fix/web-ci-01",
        "pr_labels": ["tier:L4-architect"],
        "dokploy_stage_enabled": True,
        "stage_branch": "staging",
        "files": [
            {"filename": ".github/workflows/metarang-core.yml", "status": "modified", "additions": 3, "deletions": 0, "patch": "+concurrency:"}
        ],
        "concurrent_overlaps": [
            {
                "pr_number": 700,
                "title": "Promote staging to main",
                "body": "- Task-UID: `MR-STAGE-PROMOTE-01`\n- Refs WORLD-OF-METARANG/task-hub#145",
                "author": "hosseinqadiri",
                "head_ref": "staging",
                "base_ref": "main",
                "labels": ["promotion:staging-to-main"],
                "is_bot": False,
                "files": [".github/workflows/metarang-core.yml"],
            },
            {
                "pr_number": 701,
                "title": "chore(promote): promote isolated auth fix to main",
                "body": "- Task-UID: `MR-FIX-AUTH-01`\n- Refs WORLD-OF-METARANG/task-hub#145",
                "author": "hosseinqadiri",
                "head_ref": "promote/MR-FIX-AUTH-01",
                "base_ref": "main",
                "is_bot": False,
                "files": [".github/workflows/metarang-core.yml"],
            },
        ],
    })
    assert res["th04_lease"]["superseded_prs"] == [], (
        f"Official promotion PRs must NEVER be marked superseded for auto-close: {res['th04_lease']}"
    )


def test_aud05_enforces_stage_ci_and_k6_evidence_on_promotions():
    staging_sha = "abcdef1234567890abcdef1234567890abcdef12"
    base_promo = {
        "repo": "sso-core",
        "pr_number": 801,
        "pr_title": "chore(promote): promote staging to main (MR-FIX-SSO-01)",
        "pr_body": "- Task-UID: `MR-FIX-SSO-01`\n- Refs WORLD-OF-METARANG/task-hub#145",
        "pr_author": "hosseinqadiri",
        "pr_base_ref": "main",
        "pr_head_ref": "promote/MR-FIX-SSO-01",
        "pr_head_sha": staging_sha,
        "stage_head_sha": staging_sha,
        "dokploy_stage_enabled": True,
        "stage_branch": "staging",
        "files": [
            {"filename": "internal/application/auth.go", "status": "modified", "additions": 2, "deletions": 1, "patch": "+// verified"}
        ],
    }

    # Missing k6 evidence & unverified Stage CI -> AUD-05 VETO
    res_missing = aqg.evaluate_arbitration_quorum({**base_promo, "stage_ci_verified": False})
    assert res_missing["verdict"] == "VETO"
    aud_vote = next(v for v in res_missing["votes"] if v["arbiter"] == "arbiter:audit-engine")
    assert "AUD-05" in aud_vote["rule_codes"]

    # Non-zero 403 or mismatched SHA -> AUD-05 VETO
    bad_evidence = json.dumps({
        "thresholds_passed": True,
        "unexpected_403": 2,
        "unexpected_5xx": 0,
        "staging_sha": staging_sha,
    })
    res_403 = aqg.evaluate_arbitration_quorum({
        **base_promo,
        "stage_ci_verified": True,
        "pr_comments": [{"author": "github-actions[bot]", "body": f"<!-- METARANG-STAGE-K6-EVIDENCE {bad_evidence} -->"}],
    })
    assert res_403["verdict"] == "VETO"
    assert "AUD-05" in next(v for v in res_403["votes"] if v["arbiter"] == "arbiter:audit-engine")["rule_codes"]

    # Valid Stage CI + passing k6 evidence with matching SHA & workflow_run_id -> APPROVE
    good_evidence = json.dumps({
        "thresholds_passed": True,
        "unexpected_403": 0,
        "unexpected_5xx": 0,
        "staging_sha": staging_sha,
        "workflow_run_id": 510900001,
    })
    res_ok = aqg.evaluate_arbitration_quorum({
        **base_promo,
        "stage_ci_verified": True,
        "pr_comments": [{"author": "github-actions[bot]", "body": f"<!-- METARANG-STAGE-K6-EVIDENCE {good_evidence} -->"}],
    })
    assert res_ok["verdict"] == "APPROVE", res_ok


def test_canonical_metarang_core_and_pr_governance_burst_protection():
    core_wf = (REPO_ROOT / ".github" / "workflows" / "metarang-core.yml").read_text(encoding="utf-8")
    core_doc = yaml.safe_load(core_wf)
    assert "concurrency" in core_doc
    conc_group = core_doc["concurrency"]["group"]
    assert (
        "github.event.pull_request.number || github.event.issue.number || github.event.discussion.number || github.ref"
        in conc_group
    ), f"Expected per-issue/discussion concurrency isolation in metarang-core.yml: {conc_group}"
    assert "github.event_name == 'pull_request'" in str(core_doc["concurrency"]["cancel-in-progress"])
    pr_types = (core_doc.get("on") or core_doc.get(True) or {}).get("pull_request", {}).get("types", [])
    assert "labeled" not in pr_types, f"Bot taxonomy label storms prevented by excluding 'labeled': {pr_types}"
    assert "arbitration-gate" in core_doc["jobs"]
    assert core_doc["jobs"]["arbitration-gate"]["uses"].endswith("reusable-arbitration-gate.yml@v2")
    assert core_doc["jobs"]["ai-spec-gate"]["needs"] == ["governance", "security-gate"]

    gov_wf = (REPO_ROOT / ".github" / "workflows" / "reusable-pr-governance.yml").read_text(encoding="utf-8")
    assert "METARANG-GOV-FAIL-DIGEST:" in gov_wf
    assert "listComments" in gov_wf
    assert "updateComment" not in gov_wf, "Zero PATCH edits allowed per GOV-PR-TIMELINE-02"


def test_ci05_allows_infra_cache_degradation_catch_in_worker_js_while_catching_auth_silent_catch():
    worker_js_snippet = """
    async function handleAdminSync(request, env) {
      const auth = request.headers.get("Authorization") || "";
      if (!auth.startsWith("Bearer ")) return new Response("Unauthorized", { status: 401 });
      if (new URL(request.url).pathname === "/admin/sync-repos") {
        return new Response("ok");
      }
    }

    async function ephemeralCachePut(key, strVal, safeTtl, envObj) {
      const edgeCache = globalThis.caches.default;
      try {
        await edgeCache.put(new Request("https://cache.metarang.com/" + key), new Response(strVal));
      } catch {}
    }

    async function recordVerifiedBaleReceipt(env, receipt) {
      try {
        await ephemeralCachePut("bale_disc_delivered:" + receipt.disc_number, JSON.stringify(receipt), 604800, env);
      } catch {}
    }
    """
    violations = acg.scan_source_text("worker.js", worker_js_snippet)
    silent_catches = [v for v in violations if v["rule_id"] == "AUTH-SILENT-CATCH"]
    assert silent_catches == [], f"Infra cache degradation catch in worker.js must not be falsely flagged: {silent_catches}"

    non_auth_file_real_auth_catch = """
    export async function bootstrapClient(token) {
      try {
        await fetch("/api/auth/session", { headers: { Authorization: `Bearer ${token}` } });
      } catch (err) {
        // swallowed auth failure
      }
    }
    """
    real_violations = acg.scan_source_text("src/bootstrap.ts", non_auth_file_real_auth_catch)
    assert any(v["rule_id"] == "AUTH-SILENT-CATCH" for v in real_violations), (
        f"Real /api/auth silent catch in non-auth file must still be caught: {real_violations}"
    )

    # LoginMenuModule.tsx fixture must still be strictly caught
    login_violations = acg.scan_source_text(
        "src/components/shared/sidebar/LoginMenuModule.tsx",
        REAL_LOGIN_MENU_TSX_DEFECT,
    )
    assert any(v["rule_id"] == "AUTH-SILENT-CATCH" for v in login_violations)
    assert any(v["rule_id"] == "AUTH-COOKIE-PATH" for v in login_violations)


def test_ai_spec_gate_and_redteam_deterministic_backoff_and_push_docs_guard():
    import io
    import urllib.error
    from unittest.mock import patch

    ai_wf = (REPO_ROOT / ".github" / "workflows" / "reusable-ai-spec-gate.yml").read_text(encoding="utf-8")
    assert "[5000, 15000, 30000]" in ai_wf, "reusable-ai-spec-gate.yml must use 3-attempt [5000, 15000, 30000]ms backoff"
    assert "updateComment" not in ai_wf, "Zero PATCH edits allowed on AI Spec Gate comments per GOV-PR-TIMELINE-02"
    assert "head_sha" in ai_wf

    sec_wf = (REPO_ROOT / ".github" / "workflows" / "reusable-security-gate.yml").read_text(encoding="utf-8")
    auto_wf = (REPO_ROOT / ".github" / "workflows" / "reusable-auto-ci.yml").read_text(encoding="utf-8")
    doc_wf = (REPO_ROOT / ".github" / "workflows" / "reusable-post-merge-doc-sync.yml").read_text(encoding="utf-8")
    assert "github.event.before" in sec_wf
    assert "github.event.before" in auto_wf
    assert "GEMINI.md" in doc_wf
    assert "git diff --cached --quiet" in doc_wf

    sys.path.insert(0, str(REPO_ROOT / "agents"))
    import redteam_agent as rta  # noqa: E402

    assert rta.GEMINI_RETRY_BACKOFF_SECS == (5, 15, 30)
    calls = {"n": 0}
    sleeps = []

    class FakeResp:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def read(self):
            return json.dumps({
                "candidates": [{"content": {"parts": [{"text": json.dumps({"findings": [], "summary_en": "ok", "summary_fa": "ok"})}]}}]
            }).encode("utf-8")

    def fake_urlopen(req, timeout=120):
        calls["n"] += 1
        if calls["n"] <= 2:
            raise urllib.error.HTTPError(req.full_url, 503, "Service Unavailable", {}, io.BytesIO(b"upstream 503"))
        return FakeResp()

    with patch("urllib.request.urlopen", side_effect=fake_urlopen), patch("time.sleep", side_effect=sleeps.append):
        res = rta.call_gemini("key", "gemini-3.8-flash", "sys", "user")
    assert res["summary_en"] == "ok"
    assert calls["n"] == 3
    assert sleeps == [5, 15]

