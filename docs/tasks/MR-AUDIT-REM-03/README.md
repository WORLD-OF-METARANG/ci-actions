# Task Handoff — `MR-AUDIT-REM-03` (`WORLD-OF-METARANG/ci-actions`)

- **Task-UID:** `MR-AUDIT-REM-03`
- **Umbrella Issue:** Refs WORLD-OF-METARANG/task-hub#79
- **Specialist Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)
- **Constitution Baseline:** `v2.9.0` (`AE-MOD-01`, `AE-HC-02`, `GOV-PRIV-13`, `GOV-DATA-14`, `GOV-AUTONOMY-15`)

## 1. Two-Stage Technical Architecture (English)

### Stage 1 — `SEC-CI-01..05` Security Hardening (Merged via PR `#62`)
- Verified 64-hex SHA-256 tarball checksum (`sha256sum -c`) for `gitleaks` in `actions/scan-secrets/action.yml` (`SEC-CI-01`).
- Removed `.github/workflows/` and `docs/` allowlist blind spots from `configs/gitleaks.toml` (`SEC-CI-02`).
- Elevated `metarang-github-actions-unpinned-external-action` to `ERROR` in `configs/semgrep-custom-rules.yml` (`SEC-CI-03`).
- Scoped least-privilege job permissions in `.github/workflows/metarang-core.yml` (`SEC-CI-04`) and added `@v2` tag parity verification (`SEC-CI-05`).

### Stage 2 — `M0.5` Decoupled `detect-stack` Coverage & Check-Run Calibration
- **Required Check Context Restoration:** Restored `name: unit-tests` on the `unit-tests` job in `.github/workflows/ci-and-floating-tag.yml` to satisfy `enforce_admins: true` branch protection.
- **Single-Source AST-Guarded Stack Probe:** Added `actions/detect-stack/detect_stack_probe.py` (`<= 125 LOC`, pure Python stdlib `ast`/`json`/`pathlib`) wired into `actions/detect-stack/action.yml` and `reusable-auto-ci.yml`:
  - `subproject_node_dir`: Discovers depth-1 Node subprojects with non-placeholder `scripts.test` + `package-lock.json` when root `package.json` is absent, driving `ci-node-subproject` and confined `$TARGET_DIR` audits in `actions/stack-node/action.yml`.
  - `has_pytest_tests`: Enables zero-manifest `pytest` execution when `ast.parse` confirms all unguarded imports in `tests/` resolve to Python stdlib, `pytest`/`yaml`, or local modules while preserving exit-code-5 safety on manifest-only repositories (`assets-3d-models`).
- **Default-Deny Permissions & DNA v2.1.0:** Enforced workflow-root `permissions: {}` across all workflows in `.github/workflows/`, added `metarang.dna.json` (`2.1.0`), and removed hardcoded repository counts (`AE-HC-02`).

## ۲. معماری فنی دو مرحله‌ای (فارسی)

- **مرحله اول (PR `#62`):** رفع کامل یافته‌های امنیتی `SEC-CI-01..05` شامل اعتبارسنجی SHA-256 باینری `gitleaks`، حذف استثناهای کور در `gitleaks.toml`، ارتقای قانون پین ۴۰ کاراکتری در Semgrep به سطح `ERROR` و همگام‌سازی تگ `@v2`.
- **مرحله دوم (کالیبراسیون `M0.5`):** بازیابی نام دقیق چک اجباری `unit-tests` در `ci-and-floating-tag.yml`، پیاده‌سازی ماژول واحد `detect_stack_probe.py` مبتنی بر تحلیل `ast.parse` برای اجرای ایمن تست‌های `pytest` در مخازن بدون مانیفست و زیرپروژه‌های سطح اول Node (`ci-node-subproject` و `stack-node`) با حفظ ایمنی خروج کد ۵ برای مخازن بدون فایل تست، اعمال سیاست `permissions: {}` در سطح ریشه تمامی ورک‌فلوها، افزودن `metarang.dna.json` نسخه `2.1.0` و حذف شمارنده‌های ثابت مخازن مطابق قانون `AE-HC-02`.

## 3. Local Verification Commands
```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/
PYTHONDONTWRITEBYTECODE=1 python3 ../task-hub/scripts/metarang_preflight.py --repos ci-actions
```
