# Task Handoff: `MR-PATH1-STEP1-KV-SHIELD-AND-GOV-STAGE11` (`ci-actions`)

- **Master Hub Issue:** `WORLD-OF-METARANG/task-hub#145`
- **Sub-Issue:** `WORLD-OF-METARANG/ci-actions#34`
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)

## English Summary
1. **Pre-Merge Auth & Session Contract Gate (`CI-05`):**
   - Added `scripts/auth_contract_gate.py` + 4 matching Semgrep rules in `configs/semgrep-custom-rules.yml` (`AUTH-REDIRECT-EXACT`, `AUTH-COOKIE-PATH`, `AUTH-SILENT-CATCH`, `AUTH-CITIZEN-ID-CASE`) + fixture-backed tests in `tests/test_auth_contract_gate.py` validated against real `oauth_redirect.go` and `LoginMenuModule.tsx` defect snippets.
2. **Stage-First Arbitration Rules (`TH-05`, `TH-04` Promotion Protection, `AUD-05`):**
   - Upgraded `scripts/arbitration_quorum_gate.py` and `.github/workflows/reusable-arbitration-gate.yml` (resolving `dokploy_stage_enabled` & `stage_branch` dynamically from `task-hub/schema/repo-registry.json`, passing `pr_base_ref`, overlap `base_ref`, PR comments, and Stage CI status).
   - Enforced `TH-05` stage-first routing, `TH-04` official stage promotion protection (`staging -> main`, `promote/<TASK-UID> -> main`), `CI-05`, and `AUD-05` (`<!-- METARANG-STAGE-K6-EVIDENCE {...} -->` verification).
3. **Eliminated 6x `labeled` CI Storm & Duplicate Governance Failure Comments:**
   - Hardened `.github/workflows/metarang-core.yml` with `concurrency` (`cancel-in-progress: ${{ github.event_name == 'pull_request' }}`), `arbitration-gate`, and `ai-spec-gate.needs: [governance, security-gate]`.
   - Added append-only `<!-- METARANG-GOV-FAIL-DIGEST:<head_sha>:<hash> -->` deduplication in `.github/workflows/reusable-pr-governance.yml` (`0` `PATCH` edits).

## فارسی — خلاصه تحویلی
1. پیاده‌سازی گیت قرارداد احراز هویت `CI-05` (`scripts/auth_contract_gate.py` + ۴ قانون Semgrep + تست‌های مبتنی بر باگ‌های واقعی `oauth_redirect.go` و `LoginMenuModule.tsx`).
2. ارتقای شورای داوری (`arbitration_quorum_gate.py` و `reusable-arbitration-gate.yml`) برای قواعد `TH-05`، محافظت ارتقای رسمی در `TH-04` و شواهد `k6` در `AUD-05`.
3. افزودن بلوک `concurrency` و `arbitration-gate` در `metarang-core.yml` و حذف کامنت‌های تکراری خطای حاکمیتی با نشانگر `METARANG-GOV-FAIL-DIGEST` بدون ویرایش `PATCH`.

## Verification Commands
```bash
PYTHONDONTWRITEBYTECODE=1 pytest -v tests/
```
