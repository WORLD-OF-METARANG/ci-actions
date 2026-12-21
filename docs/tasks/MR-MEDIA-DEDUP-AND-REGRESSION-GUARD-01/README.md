# Task Handoff — `MR-MEDIA-DEDUP-AND-REGRESSION-GUARD-01` (`WORLD-OF-METARANG/ci-actions`)

- **Task-UID:** `MR-MEDIA-DEDUP-AND-REGRESSION-GUARD-01`
- **Master Hub Issue:** https://github.com/WORLD-OF-METARANG/task-hub/issues/124
- **Sub-Issue:** https://github.com/WORLD-OF-METARANG/ci-actions/issues/22
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)

## English Summary
- Enhanced `arbiter:audit-engine` inside `scripts/arbitration_quorum_gate.py` so any non-docs bugfix PR (carrying label `bug`, branch prefix `fix/` / `bugfix/` / `hotfix/`, or Conventional Commit title `fix:` / `fix(...)`) that modifies runtime code (`*.js`, `*.mjs`, `*.cjs`, `*.ts`, `*.tsx`, `*.py`, `*.go`, `*.php`, `*.sol`, `*.cs`) MUST add or update at least one test file (`*test*`, `*spec*`, `tests/**`, `__tests__/**`); otherwise the arbiter casts a blocking `VETO`.
- Wired `pr_head_ref` and `pr_labels` into `arbitration-input.json` inside `.github/workflows/reusable-arbitration-gate.yml`.
- Added unit tests in `tests/test_workflows_and_actions.py` verifying passing bugfix+test PRs, vetoed bugfix-without-test PRs across label/branch/title triggers, and docs-only `fix(docs):` exemptions.

## خلاصه فارسی
- داور `arbiter:audit-engine` در فایل `scripts/arbitration_quorum_gate.py` ارتقا یافت تا هر PR غیرمستنداتی رفع باگ (با برچسب `bug`، پیشوند شاخه `fix/` یا عنوان `fix(...)`) که کد اجرایی را تغییر می‌دهد ملزم به افزودن یا به‌روزرسانی حداقل یک فایل تست رگرسیون باشد؛ در غیر این صورت رأی بازدارنده `VETO` صادر می‌شود.
- فیلدهای `pr_head_ref` و `pr_labels` در ورک‌فلو `.github/workflows/reusable-arbitration-gate.yml` به ورودی داور متصل شدند و تست‌های واحد کامل در `tests/test_workflows_and_actions.py` اضافه گردید.

## Local Verification
```bash
python3 -m pytest -v tests/
```
