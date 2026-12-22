# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/ci-actions` · `REPO-003`)

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Baseline Commit:** `fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708`  
> **Forensic Vault Reference:** `WORLD-OF-METARANG/audit-engine/catalog/devops-cybersecurity/ci-actions/FORENSIC_DOSSIER.md`

## 0. Autonomous Preflight Bootloader (Self-Discovering Governance Context)
Before designing, editing, or opening Pull Requests in any `WORLD-OF-METARANG` repository, autonomous AI agents (Antigravity / Gemini CLI) MUST extract live governance laws, contract boundaries, active `TH-04` leases, forensic dossiers, and registered algorithms directly from the repositories instead of relying on static prompt memory:
- **Local CLI Preflight:** `python3 ../task-hub/scripts/metarang_preflight.py --repos ci-actions`
- **Edge MCP Tool (`/mcp/dev`):** `metarang_get_live_governance_context({ "repos": ["ci-actions"] })`
- **Living Constitution:** `WORLD-OF-METARANG/executive-specs/constitution/governance-constitution.json`

## 1. Repository Identity, 4D Taxonomy & Blast Radius
- **Repository:** `WORLD-OF-METARANG/ci-actions` (`REPO-003` / operational alias `REPO-038`) · License `AGPL-3.0-only`
- **Science Branch:** `devops-cybersecurity`
- **Execution Plane:** `AI-Governance-Specs` (`declarative-schema-or-ci`)
- **Criticality Tier:** `Tier-0-Constitutional` (`81%` Audit Readiness Score)
- **Source Footprint:** `56` tracked files, `3,009` source/workflow LOC (`3,210` total code LOC), `2` test file(s) (`5` test cases), **`44` indexed symbols**.
- **Atomic-Lock Peers:** `task-hub`, `github-bale-router`, `security-http3-api`, `audit-engine`, `.github`, `code-graph`.

## 2. Ground-Truth Module Boundaries & Active Security Alerts
- **`.github/workflows/ci-and-floating-tag.yml` (`38` LOC, `workflow`):** `CI-for-CI Tests & Floating Major Tag (@v2)`
- **`.github/workflows/daily-matrix-audit.yml` (`145` LOC, `workflow`):** `Daily Org CI Matrix Audit, Retry & Auto-Issue`
- **`.github/workflows/metarang-core.yml` (`60` LOC, `workflow`):** `MetaRang Unified Governance & CI`
- **`.github/workflows/reusable-ai-spec-gate.yml` (`238` LOC, `workflow`):** `MetaRang Core: Gemini AI Spec Hard Gate & KPI Evaluator`
- **`.github/workflows/reusable-auto-ci.yml` (`181` LOC, `workflow`):** `MetaRang Core: Zero-Touch Auto-Detect Stack CI`
- **`.github/workflows/reusable-domain-pr-gates.yml` (`240` LOC, `workflow`):** `MetaRang Core: Domain-Specific PR Gates (3D V5.0 & UI/UX Guard)`
- **`.github/workflows/reusable-issue-guard.yml` (`33` LOC, `workflow`):** `MetaRang Bug-Only Issue Guard`
- **`.github/workflows/reusable-nextjs-code-quality.yml` (`135` LOC, `workflow`):** `MetaRang Reusable: Next.js Code Quality (ESLint, Knip, jscpd & Mocked Build)`
- **`.github/workflows/reusable-nextjs-google-rich-results.yml` (`63` LOC, `workflow`):** `MetaRang Reusable: Google Search Console Rich Results Inspection`
- **`.github/workflows/reusable-nextjs-isolated-tests.yml` (`302` LOC, `workflow`):** `MetaRang Reusable: Next.js Isolated Test Suite`
- **`.github/workflows/reusable-nextjs-lighthouse.yml` (`131` LOC, `workflow`):** `MetaRang Reusable: Next.js Lighthouse Performance Tests`
- **`.github/workflows/reusable-pr-governance.yml` (`156` LOC, `workflow`):** `MetaRang Core: PR Governance & Mandatory Policy Gate`
- **`.github/workflows/reusable-security-gate.yml` (`207` LOC, `workflow`):** `MetaRang Reusable Security Gate`
- **`.github/workflows/reusable-semantic-release.yml` (`49` LOC, `workflow`):** `MetaRang Core: Automated Semantic Release`

### Active Forensic Alerts (`AUDIT-v2026.12.19-R3`)
- **`SEC-CI-01` (HIGH)** — `actions/scan-secrets/action.yml:13-17`: Downloads `gitleaks_8.21.2_linux_x64.tar.gz` via `curl -sSL` and installs it to `/usr/local/bin/gitleaks` without verifying its SHA-256 tarball checksum.
- **`SEC-CI-02` (HIGH)** — `configs/gitleaks.toml:20-25`: Global allowlist exempts `^\.github/workflows/` and `^docs/` across all active repositories governed dynamically via `task-hub/schema/repo-registry.json` (currently 41), creating a blind spot if secrets are leaked in workflow YAML or documentation files.
- **`SEC-CI-03` (MEDIUM)** — `configs/semgrep-custom-rules.yml:52`: Rule `metarang-github-actions-unpinned-external-action` uses `severity: WARNING` instead of `ERROR`, allowing mutable third-party tags in consumer workflows to avoid hard-failing Semgrep.
- **`SEC-CI-04` (MEDIUM)** — `.github/workflows/metarang-core.yml:16-20`: Top-level `permissions` grants broad `write` scopes (`contents`, `pull-requests`, `issues`, `security-events`) globally instead of least-privilege per-job permissions.

## 3. Mandatory Verification & Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID`, and `Closes WORLD-OF-METARANG/ci-actions#<issue>`.
- **Mandatory Local Verification Command:**
  ```bash
  python3 -m pytest -v tests/
  ```
- **Zero-Override Invariants:** Enforce LF line endings, 40-char Commit SHA pinning for all third-party GitHub Actions, SHA-256 digests (`hashlib.sha256`), and zero inline SAST or secret-scanner bypass annotations.

## 4. Autonomous Gemini CLI & MCP Tooling
- Inspect `code-graph/snapshots/repos/ci-actions.symbols.json` and call `get_repo_evidence_pack("ci-actions")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any contract, workflow, or policy boundary.

---

<!-- METARANG-GOV-GRAPH:START -->
## Live Governance Graph & Agent Preflight (`v2.3.0`)
- **Preflight CLI:** `python3 ../task-hub/scripts/metarang_preflight.py --repos ci-actions --format markdown --live-leases`
- **Edge MCP Tool:** `metarang_get_live_governance_context({ "repos": ["ci-actions"] })`
- **Living Constitution:** [`governance-constitution.json`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json) (`v2.3.0` · `AE-MOD-01`, `AE-HC-02`, `GOV-STAGE-11`, `GOV-RCA-12`)
- **GOV-STAGE-11 Branch Rule:** Non-Dokploy repository (`dokploy_stage_enabled: false`): open DCO-signed PRs directly against `main` with `ci-actions@v2` gates.
- **Upstream Providers:** `assets-3d-models`, `code-graph`, `task-hub`, `ui-ux` · **Downstream `LOCKSTEP` Consumers:** `.github`, `admin-panel`, `ai-mcp-server`, `ai-npc-engine`, `app-reactjs`, `assets-3d-models`, `blockchain-abi`, `contracts-citizen-levels`, `contracts-sovereign-assets`, `core-algorithms`, `core-microservices`, `dao-governance`, `defi-uniswap-liquidity`, `faqhub-api`, `faqhub-web`, `geo-maps`, `github-bale-router`, `i18n-engine`, `map-api`, `map-web`, `metarang-media`, `multiverse-foundation`, `repo-topology`, `security-http3-api`, `shop-3d-api`, `shop-3d-web`, `sso-core`, `sso-web`, `task-hub`, `token-psc`, `token-psd`, `ui-ux`, `web-nextjs`, `world-3d-client`, `world-3d-server`
- **Cataloged `ALG-*` Guards (`CG-ALGO-01`):** `ALG-DAO-06`, `ALG-MFL-10` ([registry](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json))
- **Local Verification Commands:** `pytest -v tests/`
- **Master Google Sheet (10 Live Commenter Tabs):** [Discussions_Queue](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [Repo_Registry](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [Issues_Queue](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [Dashboard_Summary](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [Repo_Readmes_Master](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [Org_Audit_Snapshots](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [Contributors_Master](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [Forensic_Bugs_Tracker](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [Historical_Tasks_Catalog](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [Core_Algorithms_Registry](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
