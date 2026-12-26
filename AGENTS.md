# WORLD-OF-METARANG / ci-actions — AI-Native Architecture & Refactor Manifesto

## 0. Autonomous Preflight Bootloader (Self-Discovering Governance Context)
Before designing, editing, or opening Pull Requests in `WORLD-OF-METARANG/ci-actions` (`REPO-003`), run live preflight discovery to load the Living Governance Constitution (`v2.9.0`), active arbiter rule IDs, contract consumers, and registered core algorithms:
- **Local CLI Preflight:** `PYTHONDONTWRITEBYTECODE=1 python3 ../task-hub/scripts/metarang_preflight.py --repos ci-actions`
- **Edge MCP Tool (`/mcp/dev`):** `metarang_get_live_governance_context({ "repos": ["ci-actions"] })`
- **Living Constitution (`v2.9.0`):** `WORLD-OF-METARANG/executive-specs/constitution/governance-constitution.json`

## 1. Mission & Hyperscale Target
`WORLD-OF-METARANG/ci-actions` (License: `GNU AGPL-3.0-only`) is the immutable central DevSecOps, Governance, and CI/CD engine orchestrating all active open-source repositories of the MetaRang ecosystem (dynamically resolved from `task-hub/schema/repo-registry.json` with zero hardcoded repository counts per `AE-HC-02`) via the floating tag `@v2`.
- **Target Scale:** Hundreds of millions of concurrent global citizens and open-source contributors.
- **Core Philosophy:** Self-evolving infrastructure governed by transparent public decisions (`Public-Decision-DAO`), deterministic `Zero-Override` security, and zero human bottlenecks.

## 2. Tooling Boundary: Gemini CLI vs. Antigravity
AI agents operating on this repository MUST respect the operational boundary:
- **Gemini CLI (Headless & Terminal Automation):** Used for rapid log triage, single-action SHA updates, GitHub CLI (`gh`) orchestration across all active repositories resolved dynamically from `task-hub/schema/repo-registry.json`, and automated CI/CD triage pipelines.
- **Antigravity (Deep Multi-File Agentic Refactoring):** Used for full architectural refactors, cross-workflow DAG redesigns, simultaneous composite action + test-suite rewrites, and schema migrations across the ecosystem.

## 3. Non-Negotiable Invariants (Red-Line Guardrails)
Every human or AI refactor MUST satisfy `tests/test_workflows_and_actions.py` before commit:
1. **40-Char Commit SHA Pinning:** Every 3rd-party GitHub Action MUST be pinned to a verified 40-character commit SHA (`owner/repo@<40-hex-sha> # tag`). Only `WORLD-OF-METARANG/ci-actions/*@v2` and local `./actions/*` are exempt.
2. **LF Line Endings Only:** Strictly `LF` (`\n`) enforced via `.gitattributes` and unit tests. `CRLF` breaks Linux composite bash steps.
3. **No `secrets: inherit`:** Strictly forbidden. Secrets must be passed explicitly; untrusted Fork `pull_request` events must degrade gracefully on missing secrets while keeping deterministic Layer-1 Zero-Override scans blocking.
4. **Sequential AI Queueing:** Consumer `metarang-core.yml` callers MUST run `ai-spec-gate` with `needs: [governance, security-gate]` to prevent concurrent Gemini `429` rate-limit collisions with `agent-redteam`.
5. **Zero-Override Policy:** Inline scanner bypasses (`nosemgrep`, `# nosec`, `gitleaks:allow`) are banned in consumer repositories. Validated exceptions live exclusively in `configs/` here.

## 4. Ultra-Fast AI Refactor Protocol
When performing a full or partial refactor:
1. Inspect `.github/workflows/`, `actions/*/action.yml`, and `configs/`.
2. Apply atomic changes preserving `workflow_call` input/output backward compatibility for `@v2` consumers.
3. Run `python -m pytest -v tests/test_workflows_and_actions.py` (must achieve 100% PASS).
4. Commit using Conventional Commits (`fix:`, `feat:`, `refactor:`). Pushing to `main` triggers `ci-and-floating-tag.yml`, shifting `@v2` ONLY if 100% of unit tests pass.
