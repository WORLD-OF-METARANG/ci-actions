# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/ci-actions` · `REPO-003`)

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Baseline Commit:** `fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708`  
> **Forensic Vault Reference:** `WORLD-OF-METARANG/audit-engine/catalog/devops-cybersecurity/ci-actions/FORENSIC_DOSSIER.md`

## 0. Autonomous Preflight Bootloader (Self-Discovering Governance Context)
Before designing, editing, or opening Pull Requests in any `WORLD-OF-METARANG` repository, autonomous AI agents (Antigravity / Gemini CLI) MUST extract live governance laws, contract boundaries, active `TH-04` leases, forensic dossiers, and registered algorithms directly from the repositories instead of relying on static prompt memory:
- **Local CLI Preflight:** `PYTHONDONTWRITEBYTECODE=1 python3 ../task-hub/scripts/metarang_preflight.py --repos ci-actions`
- **Edge MCP Tool (`/mcp/dev`):** `metarang_get_live_governance_context({ "repos": ["ci-actions"] })`
- **Living Constitution (`v2.9.0`):** `WORLD-OF-METARANG/executive-specs/constitution/governance-constitution.json`

## 1. Repository Identity, 4D Taxonomy & Blast Radius
- **Repository:** `WORLD-OF-METARANG/ci-actions` (`REPO-003` / operational alias `REPO-038`) · License `AGPL-3.0-only`
- **Science Branch:** `devops-cybersecurity`
- **Execution Plane:** `AI-Governance-Specs` (`declarative-schema-or-ci`)
- **Criticality Tier:** `Tier-0-Constitutional`
- **Atomic-Lock Peers:** `task-hub`, `github-bale-router`, `security-http3-api`, `audit-engine`, `.github`, `code-graph`.

## 2. Ground-Truth Module Boundaries & Forensic Remediation Ledger
- **`.github/workflows/ci-and-floating-tag.yml` (`workflow`):** `CI-for-CI Tests & Floating Major Tag (@v2)` (`unit-tests` required check-run context)
- **`.github/workflows/daily-matrix-audit.yml` (`workflow`):** `Daily Org CI Matrix Audit, Retry & Auto-Issue`
- **`.github/workflows/metarang-core.yml` (`workflow`):** `MetaRang Unified Governance & CI`
- **`.github/workflows/reusable-ai-spec-gate.yml` (`workflow`):** `MetaRang Core: Gemini AI Spec Hard Gate & KPI Evaluator`
- **`.github/workflows/reusable-arbitration-gate.yml` (`workflow`):** `MetaRang Core: Governance Arbitration Quorum (5-Vault Veto Gate)`
- **`.github/workflows/reusable-auto-ci.yml` (`workflow`):** `MetaRang Core: Zero-Touch Auto-Detect Stack CI` (`ci-node-subproject` + AST-guarded `ci-python`)
- **`.github/workflows/reusable-domain-pr-gates.yml` (`workflow`):** `MetaRang Core: Domain-Specific PR Gates (3D V5.0 & UI/UX Guard)`
- **`.github/workflows/reusable-issue-guard.yml` (`workflow`):** `MetaRang Bug-Only Issue Guard`
- **`.github/workflows/reusable-nextjs-*.yml` (`workflow`):** Next.js Code Quality, Rich Results, Isolated Tests & Lighthouse suites
- **`.github/workflows/reusable-pr-governance.yml` (`workflow`):** `MetaRang Core: PR Governance & Mandatory Policy Gate`
- **`.github/workflows/reusable-security-gate.yml` (`workflow`):** `MetaRang Reusable Security Gate` (`subproject_node_dir` + `GEMINI_API_KEY_POOL` support)
- **`.github/workflows/reusable-semantic-release.yml` (`workflow`):** `MetaRang Core: Automated Semantic Release`
- **`actions/detect-stack/detect_stack_probe.py` (`python`):** Single-source stdlib AST-guarded pytest & depth-1 Node subproject probe

### Remediated Forensic Findings (`AUDIT-v2026.12.19-R3` -> `REMEDIATED`)
- **`SEC-CI-01` (REMEDIATED via PR `#62`)** — `actions/scan-secrets/action.yml`: Enforces pinned 64-hex SHA-256 tarball verification (`sha256sum -c`) before installing `gitleaks`.
- **`SEC-CI-02` (REMEDIATED via PR `#62`)** — `configs/gitleaks.toml`: Removed `.github/workflows/` and `docs/` allowlist blind spots across all active repositories governed dynamically via `task-hub/schema/repo-registry.json`.
- **`SEC-CI-03` (REMEDIATED via PR `#62`)** — `configs/semgrep-custom-rules.yml`: Elevated `metarang-github-actions-unpinned-external-action` to `severity: ERROR`.
- **`SEC-CI-04` (REMEDIATED via PR `#62` & `MR-AUDIT-REM-03` Stage-2)** — Enforced workflow-root default-deny `permissions: {}` and explicit least-privilege job-level `permissions:` across all workflows in `.github/workflows/`.
- **`SEC-CI-05` (REMEDIATED via PR `#62` & `MR-AUDIT-REM-03` Stage-2)** — Synchronized `configs/gate-status.json` with dynamic registry enforcement (`AE-HC-02` compliant) and automated `@v2` floating tag parity verification.

## 3. Mandatory Verification & Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID`, and plain `Refs` or `Closes WORLD-OF-METARANG/...#<issue>`.
- **Mandatory Local Verification Command:**
  ```bash
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 -m pytest -v tests/
  ```
- **Zero-Override Invariants:** Enforce LF line endings, 40-char Commit SHA pinning for all third-party GitHub Actions, SHA-256 digests (`hashlib.sha256`), and zero inline SAST or secret-scanner bypass annotations.

## 4. Autonomous Gemini CLI & MCP Tooling
- Inspect `code-graph/snapshots/repos/ci-actions.symbols.json` and call `get_repo_evidence_pack("ci-actions")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any contract, workflow, or policy boundary.

---

<!-- METARANG-GOV-GRAPH:START -->
## Live Governance Graph & Agent Preflight (`v2.9.0`)
- **Preflight CLI:** `PYTHONDONTWRITEBYTECODE=1 python3 ../task-hub/scripts/metarang_preflight.py --repos ci-actions --format markdown --live-leases`
- **Edge MCP Tool:** `metarang_get_live_governance_context({ "repos": ["ci-actions"] })`
- **Living Constitution:** [`governance-constitution.json`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json) (`v2.9.0` · `AE-MOD-01`, `AE-HC-02`, `GOV-STAGE-11`, `GOV-RCA-12`, `GOV-PRIV-13`, `GOV-DATA-14`, `GOV-AUTONOMY-15`)
- **GOV-STAGE-11 Branch Rule:** Non-Dokploy repository (`dokploy_stage_enabled: false`): open DCO-signed PRs directly against `main` with `ci-actions@v2` gates.
- **Upstream Providers:** `assets-3d-models`, `code-graph`, `task-hub`, `ui-ux` · **Downstream `LOCKSTEP` Consumers:** `.github`, `admin-panel`, `ai-mcp-server`, `ai-npc-engine`, `app-reactjs`, `assets-3d-models`, `audit-engine`, `blockchain-abi`, `contracts-citizen-levels`, `contracts-sovereign-assets`, `core-algorithms`, `core-microservices`, `dao-governance`, `defi-uniswap-liquidity`, `executive-specs`, `faqhub-api`, `faqhub-web`, `geo-maps`, `github-bale-router`, `i18n-engine`, `map-api`, `map-web`, `metarang-media`, `multiverse-foundation`, `repo-topology`, `security-http3-api`, `shared-contracts`, `shared-sdk`, `shop-3d-api`, `shop-3d-web`, `sso-core`, `sso-web`, `task-hub`, `token-psc`, `token-psd`, `ui-ux`, `web-nextjs`, `world-3d-client`, `world-3d-server`
- **Cataloged `ALG-*` Guards (`CG-ALGO-01`):** `ALG-DAO-06`, `ALG-MFL-10` ([registry](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json))
- **Local Verification Commands:** `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/`
- **Master Google Sheet (10 Live Commenter Tabs):** [Discussions_Queue](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [Repo_Registry](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [Issues_Queue](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [Dashboard_Summary](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [Repo_Readmes_Master](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [Org_Audit_Snapshots](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [Contributors_Master](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [Forensic_Bugs_Tracker](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [Historical_Tasks_Catalog](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [Core_Algorithms_Registry](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
