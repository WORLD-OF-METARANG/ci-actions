<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / ci-actions" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/ci-actions" />
  <meta itemprop="programmingLanguage" content="GitHub Actions Reusable Workflows v2" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="en-US" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![40-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Official Languages (7/7):** [English](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/docs/i18n/README.ja.md)
> **Architectural Role (`DevSecOps & Git Governance`):** Centralized Zero-Override four-gate CI/CD workflows (PR Governance, Auto-CI, SAST/Trivy/Gitleaks Security, and Gemini AI Spec Gate).
<!-- METARANG-7LANG-HEADER-END -->

# WORLD-OF-METARANG — Central CI/CD & DevSecOps Engine (`ci-actions@v2`)

Centralized reusable GitHub Actions workflows, security scanners, domain PR guards, and AI Red Team agents for **WORLD-OF-METARANG** (34+ repos). All actions are SHA-pinned and **Node.js 24** compatible.

## 6-Layer Governance & DevSecOps Pipeline

| Layer | Workflow | Jobs & Checks | Target Repos |
| :--- | :--- | :--- | :--- |
| **1. Governance** | `reusable-pr-governance.yml` | Conventional Commits, `Citizen-ID`, DCO, License, PR template | All 34+ repos |
| **2. AI Spec** | `reusable-ai-spec-gate.yml` | `gemini-spec-hard-gate`: Spec check vs `task-hub` & XP trigger | All 34+ repos |
| **3. Auto CI** | `reusable-auto-ci.yml` | `ci-node`, `ci-golang`, `ci-php-laravel`, `ci-solidity-foundry`, `ci-python`, `ci-assets-json-check` | Auto-detected |
| **4. Domain** | `reusable-domain-pr-gates.yml` | `gate-3d-v5-analysis` (LFS 100MB, 4K glTF), `gate-ui-ux-guard` | `assets-3d-models`, `ui-ux` |
| **5. Security** | `reusable-security-gate.yml` | Gitleaks, Semgrep/SARIF, Trivy, `gosec`/`Slither`/`npm audit`, Gemini Red Team | All repos |
| **6. Release** | `reusable-semantic-release.yml` | Auto `CHANGELOG.md`, tags & GitHub Releases (skips `chore(ledger):`) | All repos (`main`) |

## Policy & Kill-Switch
* **Caller Workflow:** Copy `.github/workflows/metarang-core.yml` into any org repository.
* **Secret:** `GEMINI_API_KEY` (Org Secret).
* **Blocking:** `CRITICAL`, `HIGH`, `MEDIUM` block merge; `LOW` warns only.
* **Kill-Switch:** Set `"gate_enabled": false` in `configs/gate-status.json`.

## خلاصه اجرایی (فارسی)
مخزن `ci-actions@v2` موتور مرکزی CI/CD، حاکمیت کد و امنیت (DevSecOps) سازمان `WORLD-OF-METARANG` و جایگزین کامل مخزن قبلی `security-gate` است. با اتصال فایل `metarang-core.yml` در هر مخزن، هر ۶ لایه کنترلی بالا به‌صورت خودکار اجرا می‌شوند.
