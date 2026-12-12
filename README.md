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
