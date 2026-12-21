# MR-STAGE1-CROSSREPO-ARBITER-TH04-AND-DOSSIER-LINKS — TH-04 Priority-Lease & Cross-Repo Consumer Arbiters

- **Master Hub Issue:** https://github.com/WORLD-OF-METARANG/task-hub/issues/139
- **Sub-Issue:** https://github.com/WORLD-OF-METARANG/ci-actions/issues/30
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)

## فارسی — خلاصه تحویل
- موتور `scripts/cross_repo_contract_arbiter.py` برای شناسایی تغییرات ناسازگار API/DTO/Auth/CORS/CSP/Proto/ABI/SDK و صدور رأی داوران مصرف‌کننده (`arbiter:consumer:<repo>`) همراه با گیت همگام‌سازی موازی `LOCKSTEP_READY` پیاده‌سازی شد.
- `scripts/arbitration_quorum_gate.py` و `.github/workflows/reusable-arbitration-gate.yml` به الگوریتم صف اولویت‌دار تک‌اجاره‌دار `TH-04` (`LEASE_HOLDER` در برابر `TH-04-QUEUED`)، تشخیص PRهای منسوخ/تکراری (`PR #24` pattern) و اتصال خودکار PRهای `dependabot[bot]` به شناسه نگهداری `MR-MAINT-DEPS-<REPO>` ارتقا یافتند.
- تست‌های رگرسیون `tests/test_stage1_th04_and_consumer_arbiter.py` اضافه و ۱۰۰٪ پاس شدند.

## English — Deliverable Summary
- Added `scripts/cross_repo_contract_arbiter.py` to detect breaking public contract changes and spawn dynamic downstream consumer arbiters (`arbiter:consumer:<repo>`) with `LOCKSTEP_READY` parallel-merge verification.
- Upgraded `scripts/arbitration_quorum_gate.py` and `.github/workflows/reusable-arbitration-gate.yml` with deterministic `TH-04` Priority-Lease (`LEASE_HOLDER` vs `TH-04-QUEUED`), stale duplicate/workflow PR superseding, and automatic `MR-MAINT-DEPS-<REPO>` binding for authorized Dependabot PRs.
- Added comprehensive pytest coverage in `tests/test_stage1_th04_and_consumer_arbiter.py`.

## Verification Commands
```bash
pytest -v tests/
```
