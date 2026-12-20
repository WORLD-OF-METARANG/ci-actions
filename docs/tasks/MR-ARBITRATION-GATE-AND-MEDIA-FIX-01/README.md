# Task Handoff: `MR-ARBITRATION-GATE-AND-MEDIA-FIX-01` (`WORLD-OF-METARANG/ci-actions`)

- **Task-UID:** `MR-ARBITRATION-GATE-AND-MEDIA-FIX-01`
- **Hub Issue:** `Refs WORLD-OF-METARANG/task-hub#120`
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)

## English Summary
1. **Eliminated All `run-shell-injection` Patterns (Code Scanning Alerts `#3` & `#4`):**
   - Lifted every `${{ ... }}` expression inside `run:` shell blocks into explicit step `env:` variables across `.github/workflows/reusable-auto-ci.yml`, `.github/workflows/reusable-domain-pr-gates.yml`, `.github/workflows/reusable-nextjs-isolated-tests.yml`, `.github/workflows/reusable-security-gate.yml`, and `actions/stack-go/action.yml`.
   - Added `sast-main-sarif-sync` to `.github/workflows/ci-and-floating-tag.yml` so pushes to `main` upload a clean 0-finding `metarang-semgrep-sast` SARIF report to `refs/heads/main`, resolving legacy Code Scanning alerts automatically.
   - Added `test_zero_run_shell_injection_expressions()` to `tests/test_workflows_and_actions.py` as a permanent regression guard.
2. **Control-Plane 5-Vault Governance Arbitration Gate (`governance-arbitration-quorum`):**
   - Added `scripts/arbitration_quorum_gate.py` and `.github/workflows/reusable-arbitration-gate.yml` implementing the 5 specialized control-plane arbiters (`arbiter:task-hub`, `arbiter:ci-actions`, `arbiter:repo-topology-code-graph`, `arbiter:audit-engine`, `arbiter:executive-specs-docs`) with single-arbiter VETO blocking.
3. **PR Metadata & `Refs WORLD-OF-METARANG/task-hub#<N>` Hygiene:**
   - Updated `.github/workflows/reusable-pr-governance.yml` and `templates/pr/_legal-header.md` to accept `Refs WORLD-OF-METARANG/task-hub#<N>` and block missing-`#` typos (`WORLD-OF-METARANG/task-hub120`).

## خلاصه فارسی
1. **حذف کامل الگوهای `run-shell-injection` (بستن هشدارهای `#3` و `#4`):** تمامی عبارات `${{ ... }}` داخل بلوک‌های `run:` در ۵ فایل ورک‌فلو/اکشن به متغیرهای `env:` منتقل شدند و جاب همگام‌سازی SARIF روی `main` به `ci-and-floating-tag.yml` اضافه گردید.
2. **گیت داوری حاکمیتی ۵ داور کنترل‌پلین (`governance-arbitration-quorum`):** ورک‌فلو `reusable-arbitration-gate.yml` و اسکریپت `scripts/arbitration_quorum_gate.py` برای رأی‌گیری و حق وتو (VETO) اضافه شدند.
3. **استانداردسازی ارجاع ایشو با `#`:** گیت حاکمیتی و تمپلیت PR اکنون `Refs WORLD-OF-METARANG/task-hub#<N>` را پشتیبانی کرده و از حذف اشتباه `#` جلوگیری می‌کنند.

## Verification
```bash
python3 -m pytest -v tests/test_workflows_and_actions.py
```
