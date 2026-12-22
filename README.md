<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-20T20:34:06Z | 12bb871959cd -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / ci-actions" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/ci-actions" />
  <meta itemprop="programmingLanguage" content="GitHub Actions YAML, Python 3.12, Bash, Semgrep/Trivy/Gitleaks" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="en-US" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![Org Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Official Languages (7/7):** [English](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/docs/i18n/README.ja.md)

> **Architectural Role (`devops-cybersecurity` · `REPO-003`):** Immutable Tier-0 Constitutional DevSecOps, Zero-Override CI/CD, and AI Red Team governance engine orchestrating all active **WORLD-OF-METARANG** repositories (currently 41, governed dynamically via `task-hub/schema/repo-registry.json`) via the verified floating tag `@v2`.
<!-- METARANG-7LANG-HEADER-END -->

# `WORLD-OF-METARANG/ci-actions` — Central DevSecOps, Governance & Zero-Override CI/CD Engine (`@v2`)

---

## 1. Architectural Role & 4D Governance Taxonomy

`WORLD-OF-METARANG/ci-actions` (`REPO-003` / operational alias `REPO-038`, licensed under `AGPL-3.0-only`) is the immutable central DevSecOps, Git Governance, and Continuous Integration engine that enforces constitutional engineering standards across all active **WORLD-OF-METARANG** open-source repositories (currently 41, governed dynamically via `task-hub/schema/repo-registry.json`). Consumed through the verified floating major tag `@v2`, this repository replaces legacy per-repo CI scripts with deterministic **Zero-Override CI Gates**, automated multi-stack build and security verification, domain-specific PR guards, and a context-aware Gemini AI Red Team pentesting agent.

Every Pull Request submitted by human contributors authenticated through **Time-Tunnel SSO** or by autonomous engineering agents passes through four mandatory verification stages before merge. Upon merge and specification verification, verified contributor metadata (`Citizen-ID`, `Task-UID`, and KPI scores) feeds directly into the **XP Equity Ledger** maintained in `WORLD-OF-METARANG/task-hub`.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-003` (Operational alias `REPO-038`) · `WORLD-OF-METARANG/ci-actions` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `devops-cybersecurity` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `audit-engine` catalog & `metarang.dna.json` |
| **Dimension 3 — Criticality Tier** | `Tier-0-Constitutional` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`81%`** Audit Readiness Score | `audit-engine` baseline audit |
| **Baseline Commit SHA (`main`)** | `fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **56** tracked files (`0` `.pyc` binaries) · **14** workflows · **12** composite actions | AST & git tree scan of `origin/main` |
| **Source & Code Volume** | **3,009** source/workflow LOC (`3,210` total code LOC including tests) | Direct repository AST scan |
| **Indexed Symbols & Exports** | **44** indexed workflows, composite actions, functions, classes & constants | `code-graph/snapshots/repos/ci-actions.symbols.json` |
| **Automated Test Suite** | **2** test files (`201` LOC, **5** pytest cases) · `python3 -m pytest -v tests/` | Local CI-for-CI verification run |
| **Atomic-Lock Peers** | `task-hub`, `github-bale-router`, `security-http3-api`, `audit-engine`, `.github`, `code-graph` | Cross-repo blast-radius topology |

---

## 2. Cross-Repository Architecture & Execution Flows

Because `ci-actions@v2` sits at the root of the **WORLD-OF-METARANG** execution plane, any breaking modification to a reusable workflow signature, composite action output, or central policy file impacts all active downstream repositories (currently 41, governed dynamically via `task-hub/schema/repo-registry.json`) simultaneously. Six atomic-lock peers maintain tight contract coupling with this repository:

- **`task-hub`:** Validates `METARANG-HUB-META` issue linkage, `Task-UID`, `Citizen-ID`, and XP KPI attribution.
- **`audit-engine`:** Enforces the four Zero-Override gates on PRs and audits `ci-actions` under Plane A continuous telemetry.
- **`github-bale-router`:** Monitors `configs/gate-status.json` kill-switch state and routes governance alerts to Bale operations rooms.
- **`security-http3-api`:** Executes QUIC/HTTP/3 mTLS policy verification during pull requests.
- **`.github`:** Supersedes legacy organization-wide workflow templates with centralized `@v2` reusable pipelines.
- **`code-graph`:** Integrates exported symbol snapshots and cross-repository blast-radius impact checks.

### 2.1 Cross-Repository Topology & Blast-Radius Graph

```mermaid
flowchart TB
    subgraph Consumers["Active WORLD-OF-METARANG Repositories (41 via repo-registry.json)"]
        CALLER["metarang-core.yml\n(Zero-Touch Caller v2.3.0)"]
    end

    subgraph CoreEngine["ci-actions@v2 (Tier-0 · REPO-003)"]
        G1["Gate 1: governance\nreusable-pr-governance.yml"]
        G2["Gate 2: auto-ci & domain-pr-gates\nNode · Go · PHP · Python · Solidity · Next.js"]
        G3["Gate 3: security-gate\nGitleaks · Semgrep · Trivy · Stack Sec · AI Red Team"]
        G4["Gate 4: ai-spec-gate\ngemini-spec-hard-gate (needs: governance, security-gate)"]
        REL["reusable-semantic-release.yml\n+ reusable-issue-guard.yml"]
        TAG["ci-and-floating-tag.yml\n(pytest 100% PASS -> shift @v2)"]
    end

    subgraph Controls["Central Policies & Verification"]
        CFG["configs/\ngate-status.json · gitleaks.toml · semgrep-custom-rules.yml\ntrivy-policy.yaml · nuclei-profile.yaml"]
        AI["agents/redteam_agent.py\n+ 6 Stack Pentester Prompts"]
    end

    CALLER --> G1
    CALLER --> G2
    CALLER --> G3
    G1 --> G4
    G3 --> G4
    G3 --> CFG
    G3 --> AI
    CALLER -.->|"push main / issues"| REL
    TAG -.->|"publishes verified tag"| Consumers
```

### 2.2 Operational PR Execution Sequence

To eliminate concurrent Gemini API `HTTP 429` quota collisions between the AI Red Team agent (`Gate 3`) and the AI Spec Hard Gate (`Gate 4`), consumer callers enforce strict sequential AI queueing via `needs: [governance, security-gate]`:

```mermaid
sequenceDiagram
    autonumber
    participant PR as Consumer PR (Any Active Repo)
    participant Gov as reusable-pr-governance.yml@v2
    participant Auto as reusable-auto-ci.yml@v2
    participant Sec as reusable-security-gate.yml@v2
    participant Spec as reusable-ai-spec-gate.yml@v2
    participant Gem as Gemini API (2.5-flash / 2.5-pro)

    PR->>Gov: Validate Conventional Title, Citizen-ID, DCO & Linked Issue
    PR->>Auto: Detect Stack & Run Deterministic Tests / JSON Checks
    PR->>Sec: Run Gitleaks + Semgrep + Trivy + Stack Scanners
    Sec->>Gem: agent-redteam (stack pentester prompt + PR diff)
    Gem-->>Sec: Structured Red-Team Verdict
    Note over Gov,Sec: Sequential AI Queueing prevents 429 collisions
    Gov-->>Spec: Outputs (task_uid, linked_issue_number, citizen_id)
    Sec-->>Spec: security-summary-gate PASS
    Spec->>Gem: gemini-spec-hard-gate (Issue AC vs PR Diff)
    Gem-->>Spec: PASS / BLOCK Verdict
```

### 2.3 Contract Verification Snapshot (`fab0cb9a3b7c`)

| Verified Contract Property | Ground-Truth Value |
| :--- | :--- |
| `reusable_workflows_count` / `total_workflows_count` | `11` reusable `workflow_call` / `14` total workflows |
| `composite_actions_count` | `12` composite actions |
| `third_party_sha40_pinning_pct` | `100.0%` (strictly enforced by CI-for-CI tests) |
| `lf_line_endings_enforced` | `true` (`.gitattributes` + binary byte check) |
| `secrets_inherit_occurrences` | `0` (explicit secret passing mandatory) |
| `gate_status_repo_count` vs `actual_org_repo_count` | Resolved via dynamic `task-hub/schema/repo-registry.json` (41 active repositories) |

---

## 3. Codebase Anatomy & Complete Exported Inventory

All **14 workflows**, **12 composite actions**, **3 Python modules**, **6 AI pentester prompt specifications**, **5 centralized policy configs**, and **2 CI-for-CI test suites** on `origin/main` (`fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708`) are indexed below (44 AST/workflow symbols total):

### 3.1 Workflows, Composite Actions & Python Modules (44 Indexed Symbols)

| File Path | LOC | Kind | Primary Symbols / Exports |
| :--- | :---: | :--- | :--- |
| `.github/workflows/ci-and-floating-tag.yml` | 38 | `workflow` | `CI-for-CI Tests & Floating Major Tag (@v2)` |
| `.github/workflows/daily-matrix-audit.yml` | 145 | `workflow` | `Daily Org CI Matrix Audit, Retry & Auto-Issue` |
| `.github/workflows/metarang-core.yml` | 60 | `workflow` | `MetaRang Unified Governance & CI` |
| `.github/workflows/reusable-ai-spec-gate.yml` | 238 | `workflow` | `MetaRang Core: Gemini AI Spec Hard Gate & KPI Evaluator` |
| `.github/workflows/reusable-auto-ci.yml` | 181 | `workflow` | `MetaRang Core: Zero-Touch Auto-Detect Stack CI` |
| `.github/workflows/reusable-domain-pr-gates.yml` | 240 | `workflow` | `MetaRang Core: Domain-Specific PR Gates (3D V5.0 & UI/UX Guard)` |
| `.github/workflows/reusable-issue-guard.yml` | 33 | `workflow` | `MetaRang Bug-Only Issue Guard` |
| `.github/workflows/reusable-nextjs-code-quality.yml` | 135 | `workflow` | `MetaRang Reusable: Next.js Code Quality (ESLint, Knip, jscpd & Mocked Build)` |
| `.github/workflows/reusable-nextjs-google-rich-results.yml` | 63 | `workflow` | `MetaRang Reusable: Google Search Console Rich Results Inspection` |
| `.github/workflows/reusable-nextjs-isolated-tests.yml` | 302 | `workflow` | `MetaRang Reusable: Next.js Isolated Test Suite` |
| `.github/workflows/reusable-nextjs-lighthouse.yml` | 131 | `workflow` | `MetaRang Reusable: Next.js Lighthouse Performance Tests` |
| `.github/workflows/reusable-pr-governance.yml` | 156 | `workflow` | `MetaRang Core: PR Governance & Mandatory Policy Gate` |
| `.github/workflows/reusable-security-gate.yml` | 207 | `workflow` | `MetaRang Reusable Security Gate` |
| `.github/workflows/reusable-semantic-release.yml` | 49 | `workflow` | `MetaRang Core: Automated Semantic Release` |
| `actions/agent-redteam/action.yml` | 38 | `composite_action` | `MetaRang Context-Aware AI Red Team Agent` |
| `actions/dast-nuclei/action.yml` | 72 | `composite_action` | `MetaRang DAST Scanner (Nuclei on Staging)` |
| `actions/detect-stack/action.yml` | 62 | `composite_action` | `MetaRang Detect Project Stack` |
| `actions/governance/pr-policy-check/action.yml` | 36 | `composite_action` | `MetaRang PR Governance Policy Check` |
| `actions/scan-deps/action.yml` | 13 | `composite_action` | `MetaRang Dependency & Misconfig Scanner (Trivy)` |
| `actions/scan-sast/action.yml` | 165 | `composite_action` | `MetaRang SAST Scanner (Semgrep + SARIF)` |
| `actions/scan-secrets/action.yml` | 58 | `composite_action` | `MetaRang Secret Scanner (Gitleaks CLI)` |
| `actions/stack-go/action.yml` | 151 | `composite_action` | `MetaRang Go Security Stack (govulncheck + gosec)` |
| `actions/stack-go/scan-modules.py` | 48 | `python` | `workspace_members()`, `main()` |
| `actions/stack-laravel/action.yml` | 14 | `composite_action` | `MetaRang PHP / Laravel Security Stack` |
| `actions/stack-node/action.yml` | 18 | `composite_action` | `MetaRang Node / Next.js Security Stack` |
| `actions/stack-solidity/action.yml` | 19 | `composite_action` | `MetaRang Solidity Security Stack (Slither + Foundry Fuzzing)` |
| `agents/context_collector.py` | 79 | `python` | `SENSITIVE_KEYWORDS`, `ALLOWED_EXTS`, `MAX_DIFF_CHARS`, `MAX_CONTEXT_FILES`, `MAX_FILE_CHARS`, `get_pr_diff()`, `collect_sensitive_context()` |
| `agents/redteam_agent.py` | 258 | `python` | `BLOCKING_SEVERITIES`, `QuotaExhaustedError`, `load_prompts()`, `call_gemini()`, `gh_api()`, `find_existing_pr_issue()`, `upsert_security_issue()`, `close_pr_issue_if_open()`, `format_bilingual_report()`, `main()` |

### 3.2 Prompt Library, Security Policy Configs & Test Modules

| Directory / File | Role & Technical Contents |
| :--- | :--- |
| `agents/prompts/` (6 files) | `core_redteam.md` baseline rubric plus 5 stack pentesters: `go_pentester.md`, `laravel_pentester.md`, `nextjs_pentester.md`, `solidity_pentester.md`, `unity_csharp_pentester.md`. |
| `configs/gate-status.json` | Organization-wide Zero-Override lock (`gate_enabled: true`, `zero_override: true`, `allow_bypass: false`) and 9 enforced scanner identifiers. |
| `configs/gitleaks.toml` | Default Gitleaks rules extended with `metarang-bale-bot-token` and `metarang-ethereum-private-key` detectors. |
| `configs/semgrep-custom-rules.yml` | Custom SAST rules for unsafe `dangerouslySetInnerHTML`, Go `fmt.Sprintf` SQL injection, hardcoded JWT secrets, and unpinned GitHub Actions. |
| `configs/trivy-policy.yaml` | Blocks `CRITICAL`, `HIGH`, and `MEDIUM` findings across `vuln`, `misconfig`, and `secret` scanners (`ignore-unfixed: true`, `exit-code: 1`). |
| `configs/nuclei-profile.yaml` | Non-destructive staging DAST profile (`critical`/`high`/`medium`, excludes `dos`, `intrusive`, `fuzz`, `brute-force`; `rate-limit: 20`, `concurrency: 10`). |
| `tests/test_workflows_and_actions.py` | 191-LOC CI-for-CI verification suite (4 pytest cases covering SHA pinning, LF endings, Go workspace scanner, embedded Python heredocs, and Next.js workflows). |
| `tests/test_infra08_readiness_signoff.py` | 12-LOC readiness lock test asserting `gate_enabled`, `zero_override`, and `allow_bypass` invariants in `configs/gate-status.json`. |

---

## 4. Reusable `workflow_call` Contracts, Security Policies & Caller YAML

All 11 reusable workflows expose typed `workflow_call` interfaces pinned via `@v2`. Key input/output contracts include:

- **`reusable-pr-governance.yml`:** Emits outputs `is_hub_tracked`, `task_uid`, `citizen_id`, `linked_issue_number`, and `linked_issue_repo` for downstream consumption by `ai-spec-gate`.
- **`reusable-auto-ci.yml`:** Accepts optional `ci_profile` (`auto`, `nextjs-isolated`, `node`, `golang`, `php-laravel`, `solidity-foundry`, `python`, `static-assets`) and auto-detects repository toolchains on Node.js 22, Go, PHP, Foundry, Python, and JSON/GeoJSON assets.
- **`reusable-security-gate.yml`:** Accepts boolean `enable_redteam` (default `true`) and optional secret `GEMINI_API_KEY`; aggregates six jobs (`detect-stack`, `scan-secrets`, `scan-sast`, `scan-deps`, `stack-security`, `ai-redteam`) into the mandatory `security-summary-gate`.
- **`reusable-ai-spec-gate.yml`:** Accepts governance metadata inputs (`is_hub_tracked`, `linked_issue_number`, `linked_issue_repo`, `task_uid`, `citizen_id`) plus `GEMINI_API_KEY` and evaluates PR diffs against linked `task-hub` acceptance criteria.
- **`reusable-domain-pr-gates.yml`, `reusable-semantic-release.yml`, `reusable-issue-guard.yml` & 4 Next.js workflows:** Provide specialized 3D V5.0/UI-UX PR guards, Node.js 24 automated Semantic Release, bug-only issue enforcement, and isolated Next.js quality/Lighthouse/Rich Results pipelines without duplicating security scanners.

### 4.1 Canonical Consumer Caller (`.github/workflows/metarang-core.yml`)

Every consumer repository mounts the Zero-Touch Caller (`v2.3.0`) with explicit secret passing and sequential AI queueing (`needs: [governance, security-gate]`):

```yaml
name: MetaRang Unified Governance & CI

on:
  pull_request:
    branches: [main, staging]
    types: [opened, edited, synchronize, reopened, labeled]
  push:
    branches: [main]
  issues:
    types: [opened, reopened]

jobs:
  governance:
    if: github.event_name == 'pull_request'
    uses: WORLD-OF-METARANG/ci-actions/.github/workflows/reusable-pr-governance.yml@v2

  auto-ci:
    if: github.event_name == 'pull_request'
    uses: WORLD-OF-METARANG/ci-actions/.github/workflows/reusable-auto-ci.yml@v2

  domain-pr-gates:
    if: github.event_name == 'pull_request'
    uses: WORLD-OF-METARANG/ci-actions/.github/workflows/reusable-domain-pr-gates.yml@v2

  security-gate:
    if: github.event_name == 'pull_request'
    uses: WORLD-OF-METARANG/ci-actions/.github/workflows/reusable-security-gate.yml@v2
    secrets:
      GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}

  ai-spec-gate:
    if: github.event_name == 'pull_request'
    needs: [governance, security-gate]
    uses: WORLD-OF-METARANG/ci-actions/.github/workflows/reusable-ai-spec-gate.yml@v2
    with:
      is_hub_tracked: ${{ needs.governance.outputs.is_hub_tracked }}
      linked_issue_number: ${{ needs.governance.outputs.linked_issue_number }}
      linked_issue_repo: ${{ needs.governance.outputs.linked_issue_repo }}
      task_uid: ${{ needs.governance.outputs.task_uid }}
      citizen_id: ${{ needs.governance.outputs.citizen_id }}
    secrets:
      GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}

  semantic-release:
    if: github.event_name == 'push' && github.ref == 'refs/heads/main'
    uses: WORLD-OF-METARANG/ci-actions/.github/workflows/reusable-semantic-release.yml@v2

  issue-guard:
    if: github.event_name == 'issues'
    uses: WORLD-OF-METARANG/ci-actions/.github/workflows/reusable-issue-guard.yml@v2
```

---

## 5. Exact Install, Verification & CI-for-CI Test Commands

Before opening a pull request or shifting the floating `@v2` release tag, run the deterministic CI-for-CI test suite locally on Python 3.12+:

```bash
# 1. Install minimal test dependencies (Python 3.12+)
python3 -m pip install --upgrade pip pyyaml pytest

# 2. Run the full 5-case CI-for-CI pytest suite without writing bytecode
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -v tests/

# 3. Run the standalone workflow & composite action validator executed in CI
python3 tests/test_workflows_and_actions.py
```

### Verified CI-for-CI Test Matrix (5/5 Cases)

1. **`test_zero_override_gate_status_locked`** (`tests/test_infra08_readiness_signoff.py`): Verifies `configs/gate-status.json` locks `gate_enabled=true`, `zero_override=true`, and `allow_bypass=false`.
2. **`test_workflows_and_actions_integrity`** (`tests/test_workflows_and_actions.py`): Enforces valid YAML, LF line endings, 40-char SHA pinning on third-party actions, `@v2` pinning on internal calls, zero `secrets: inherit`, mandatory `security-summary-gate` job dependencies, and Trivy `exit-code: "1"`.
3. **`test_go_scanner_workspace_modes`** (`tests/test_workflows_and_actions.py`): Validates `actions/stack-go/scan-modules.py` switches between `go.work` workspace mode and `GOWORK=off` for standalone test modules.
4. **`test_embedded_python_heredocs_and_expressions`** (`tests/test_workflows_and_actions.py`): Rejects invalid Bash `:-` syntax inside `${{ ... }}` GitHub expressions and AST-parses every embedded Python heredoc across all workflows and actions.
5. **`test_nextjs_reusable_workflows`** (`tests/test_workflows_and_actions.py`): Confirms all 4 Next.js reusable workflows expose `workflow_call` and do not duplicate `semgrep`, `gitleaks`, or `osv` security jobs.

On tagged releases (`v2.*.*`), `.github/workflows/ci-and-floating-tag.yml` runs `unit-tests` first and shifts the floating `@v2` tag only if 100% of assertions pass.

---

## 6. Environment, Secrets & Configuration Matrix

`ci-actions` enforces explicit secret passing and fails closed when required AI credentials or quotas are unavailable. Untrusted fork PRs degrade cleanly on optional secrets while keeping deterministic Layer-1 scanners (`Gitleaks`, `Semgrep`, `Trivy`, and stack analyzers) blocking.

| Variable / Config File | Scope & Default | Runtime Semantics |
| :--- | :--- | :--- |
| `GEMINI_API_KEY` | Organization Secret (required for AI gates) | Passed explicitly to `reusable-security-gate.yml` and `reusable-ai-spec-gate.yml`; `agents/redteam_agent.py` exits with code `1` (fail-closed) when absent. |
| `GEMINI_PRIMARY_MODEL` | Env override · default `gemini-2.5-flash` | Primary Gemini model invoked by `agents/redteam_agent.py` (`timeout=30s`) for context-aware PR pentesting. |
| `GEMINI_FALLBACK_MODEL` | Env override · default `gemini-2.5-pro` | Automatic fallback model triggered on `QuotaExhaustedError` (`HTTP 429`); if both models exhaust quota, the agent opens/updates a bilingual `[Security Gate]` issue and locks merge. |
| `GITHUB_TOKEN` | Built-in runner token | Used by `gh_api()` in `agents/redteam_agent.py`, PR governance checks, SARIF uploads, and `reusable-semantic-release.yml`. |
| `ORG_AUDIT_TOKEN` | Org PAT (fallback `GITHUB_TOKEN`) | Used by `daily-matrix-audit.yml` (`cron: "0 4 * * *"`) to scan org CI runs, retry failed jobs once, archive status, and open audit issues. |
| `BASE_REF` / `PRIMARY_STACK` / `REPO` / `PR_NUMBER` / `PR_TITLE` | Action runtime env vars | Injected by `actions/agent-redteam/action.yml` to build the diff (`MAX_DIFF_CHARS`) and sensitive context (`MAX_CONTEXT_FILES`, `MAX_FILE_CHARS`). |
| `configs/gate-status.json` | Global policy & kill-switch | Declares `gate_enabled`, `zero_override`, `allow_bypass`, `total_enforced_repositories`, and the 9 enforced scanner identifiers. |
| `configs/gitleaks.toml` | Secret scanning policy | Extends default Gitleaks rules with Bale bot token and 64-hex EVM/Arbitrum private key detectors plus global allowlist paths. |
| `configs/semgrep-custom-rules.yml` | SAST custom ruleset | Enforces 4 MetaRang security rules (`CWE-79`, `CWE-89`, `CWE-798`, `CWE-829`) during `actions/scan-sast/action.yml`. |
| `configs/trivy-policy.yaml` | Dependency & IaC policy | Enforces `exit-code: 1` on `CRITICAL`, `HIGH`, and `MEDIUM` vulnerabilities, misconfigurations, and secrets (`ignore-unfixed: true`). |
| `configs/nuclei-profile.yaml` | Staging DAST profile | Rate-limited (`20 req/s`), non-destructive Nuclei scan profile consumed by `actions/dast-nuclei/action.yml`. |

---

## 7. Zero-Override 4-Gate Governance & Active Forensic Audit Notes

The **Zero-Override CI Gates** architecture enforces five constitutional red-line invariants across the organization:

1. **40-Character Commit SHA Pinning:** Every third-party GitHub Action is pinned to an immutable 40-hex commit SHA; only `WORLD-OF-METARANG/ci-actions/*@v2` and local `./actions/*` are exempt.
2. **Strict LF Line Endings:** `.gitattributes` and automated tests reject `CRLF` bytes to prevent Linux composite shell failures.
3. **Explicit Secrets Only:** Global secret inheritance (`secrets: inherit`) is strictly prohibited across all workflows.
4. **Sequential AI Queueing:** `ai-spec-gate` always declares `needs: [governance, security-gate]` to protect shared Gemini rate quotas.
5. **No Inline Scanner Bypasses:** Inline SAST, secret-scanner, or static-analysis suppression comments are forbidden in consumer repositories; validated policy exceptions reside exclusively inside `configs/` in this repository.

### 7.1 Active Forensic Audit Findings (`AUDIT-v2026.12.19-R3`)

| Finding ID | Severity | Location | Verified Forensic Observation |
| :--- | :---: | :--- | :--- |
| **SEC-CI-01** | **HIGH** | `actions/scan-secrets/action.yml:13-17` | Downloads `gitleaks_8.21.2_linux_x64.tar.gz` via `curl -sSL` into `/usr/local/bin/gitleaks` without verifying a pinned SHA-256 tarball checksum. |
| **SEC-CI-02** | **HIGH** | `configs/gitleaks.toml:20-25` | Global allowlist exempts `^\.github/workflows/` and `^docs/` across all active repositories (41 via `repo-registry.json`), creating a secret-leak blind spot in workflow YAML and documentation files. |
| **SEC-CI-03** | **MEDIUM** | `configs/semgrep-custom-rules.yml:52` | Rule `metarang-github-actions-unpinned-external-action` uses `severity: WARNING` instead of `ERROR`, allowing mutable third-party tags to avoid hard-failing Semgrep. |
| **SEC-CI-04** | **MEDIUM** | `.github/workflows/metarang-core.yml:16-20` | Top-level `permissions` grants broad `write` scopes (`contents`, `pull-requests`, `issues`, `security-events`) globally instead of least-privilege per-job permissions. |
| **SEC-CI-05** | **LOW** | `configs/gate-status.json:4` | `total_enforced_repositories` Resolved: aligned dynamically with `task-hub/schema/repo-registry.json` (41 active repositories). |

### 7.2 Hyperscale Readiness & Prioritized Remediation Roadmap

Forensic inspection also identified two hyperscale bottlenecks (`PERF-CI-01`: uncached Gitleaks downloads on every PR; `PERF-CI-02`: 30-second synchronous Gemini calls lacking jittered backoff across multi-repo PR storms across active repositories) and one test gap (`TEST-CI-01`: 0 unit tests for the 337 LOC in `agents/redteam_agent.py` and `agents/context_collector.py`). Remediation is tracked via five prioritized `task-hub` deliverables:

- **P0 — `MR-CI-01-GITLEAKS-SHA256`:** Pin and verify `sha256sum -c` before installing the Gitleaks binary.
- **P0 — `MR-CI-02-GITLEAKS-ALLOWLIST-TIGHTEN`:** Remove blanket `.github/workflows/` and `docs/` allowlist exemptions.
- **P1 — `MR-CI-03-SEMGREP-ERROR-AND-40REPOS`:** Upgrade unpinned-action Semgrep rule to `ERROR`, align `configs/gate-status.json` dynamically with `task-hub/schema/repo-registry.json` (currently 41), and scope job-level permissions.
- **P1 — `MR-CI-04-REDTEAM-UNIT-TESTS`:** Add deterministic pytest coverage for Gemini `200`/`429`/`500`, fail-closed keys, and diff truncation to lift audit readiness from `81%` to `95%+`.
- **P2 — `MR-CI-05-SCANNER-CACHE`:** Add SHA-keyed tool caching for Gitleaks, Semgrep, and Trivy binaries.

---

## 8. `task-hub` Issue-First Workflow, XP Attribution & Governance Vaults

All architectural changes, security remediations, and workflow enhancements follow the single-point-of-entry governance lifecycle:

1. **Issue-First Intake:** Open or claim an approved `Task-UID` inside [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub). Non-bug issues opened directly on `ci-actions` are automatically redirected by `reusable-issue-guard.yml`.
2. **Time-Tunnel SSO & DCO Attribution:** Authenticate with your `Citizen-ID` (`HM-xxxxxxx`) via **Time-Tunnel SSO**, sign every commit with `git commit -s` (`Signed-off-by`), use Conventional Commits (`feat:`, `fix:`, `docs:`, `refactor:`), and declare `Task-UID`, `Citizen-ID`, and `Closes WORLD-OF-METARANG/ci-actions#<issue>` in the Pull Request body.
3. **Bilingual Task Handoff & XP Recording:** Document deliverables under `docs/tasks/<TASK-UID>/README.md`. Passing all four **Zero-Override CI Gates** automatically records verified KPI points in the **XP Equity Ledger**.

### Governance Vault Cross-References

- **Forensic Audit Catalog:** [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) (`catalog/devops-cybersecurity/ci-actions/FORENSIC_DOSSIER.md`)
- **AST Symbol & Blast-Radius Snapshot:** [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) (`snapshots/repos/ci-actions.symbols.json`)
- **Mesh Topology & AI Agent Guide:** [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) (`topology/agents-guides/ci-actions.GEMINI.md`)
- **Task Governance & XP Ledger:** [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **Executive Specs & Media Vaults:** [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`WORLD-OF-METARANG/metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) · [`WORLD-OF-METARANG/ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server)

---

<!-- METARANG-GOV-GRAPH:START -->
## Live Governance, Cross-Repo Topology & Master Sheet Graph

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **Canonical Role & Layer:** `ci-actions` · `core` / `devsecops-automation` (`ci_profile: github-actions`) — Reusable Zero-Override DevSecOps CI/CD gates, SHA-pinned actions & quorum arbiter | موتور مرکزی CI/CD امنیتی، گیت‌های Zero-Override و شورای داوری متارنگ
- **GOV-STAGE-11 Delivery Route:** Direct governance-gated `PR -> main` (`dokploy_stage_enabled: false`)
- **Governance Control Plane:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [Living Constitution `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **Upstream Providers:** [`assets-3d-models`](https://github.com/WORLD-OF-METARANG/assets-3d-models) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ui-ux`](https://github.com/WORLD-OF-METARANG/ui-ux)
- **Downstream Consumers (`LOCKSTEP` Peers):** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`admin-panel`](https://github.com/WORLD-OF-METARANG/admin-panel) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`ai-npc-engine`](https://github.com/WORLD-OF-METARANG/ai-npc-engine) · [`app-reactjs`](https://github.com/WORLD-OF-METARANG/app-reactjs) · [`assets-3d-models`](https://github.com/WORLD-OF-METARANG/assets-3d-models) · [`blockchain-abi`](https://github.com/WORLD-OF-METARANG/blockchain-abi) · [`contracts-citizen-levels`](https://github.com/WORLD-OF-METARANG/contracts-citizen-levels) · [`contracts-sovereign-assets`](https://github.com/WORLD-OF-METARANG/contracts-sovereign-assets) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [`core-microservices`](https://github.com/WORLD-OF-METARANG/core-microservices) · [`dao-governance`](https://github.com/WORLD-OF-METARANG/dao-governance) · [`defi-uniswap-liquidity`](https://github.com/WORLD-OF-METARANG/defi-uniswap-liquidity) · [`faqhub-api`](https://github.com/WORLD-OF-METARANG/faqhub-api) · [`faqhub-web`](https://github.com/WORLD-OF-METARANG/faqhub-web) · [`geo-maps`](https://github.com/WORLD-OF-METARANG/geo-maps) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`i18n-engine`](https://github.com/WORLD-OF-METARANG/i18n-engine) · [`map-api`](https://github.com/WORLD-OF-METARANG/map-api) · [`map-web`](https://github.com/WORLD-OF-METARANG/map-web) · [`metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) · [`multiverse-foundation`](https://github.com/WORLD-OF-METARANG/multiverse-foundation) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`security-http3-api`](https://github.com/WORLD-OF-METARANG/security-http3-api) · [`shop-3d-api`](https://github.com/WORLD-OF-METARANG/shop-3d-api) · [`shop-3d-web`](https://github.com/WORLD-OF-METARANG/shop-3d-web) · [`sso-core`](https://github.com/WORLD-OF-METARANG/sso-core) · [`sso-web`](https://github.com/WORLD-OF-METARANG/sso-web) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`token-psc`](https://github.com/WORLD-OF-METARANG/token-psc) · [`token-psd`](https://github.com/WORLD-OF-METARANG/token-psd) · [`ui-ux`](https://github.com/WORLD-OF-METARANG/ui-ux) · [`web-nextjs`](https://github.com/WORLD-OF-METARANG/web-nextjs) · [`world-3d-client`](https://github.com/WORLD-OF-METARANG/world-3d-client) · [`world-3d-server`](https://github.com/WORLD-OF-METARANG/world-3d-server)
- **Cataloged Core Algorithms (`GOV-ALGO-10`):** [`ALG-DAO-06`](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/scripts/arbitration_quorum_gate.py#L506-L755) (evaluate_arbitration_quorum) · [`ALG-MFL-10`](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/scripts/cross_repo_contract_arbiter.py#L374-L522) (evaluate_consumer_arbiters) · [Central Registry](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **Live 10-Tab Master Google Sheet (Public Commenter Deep-Links):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
