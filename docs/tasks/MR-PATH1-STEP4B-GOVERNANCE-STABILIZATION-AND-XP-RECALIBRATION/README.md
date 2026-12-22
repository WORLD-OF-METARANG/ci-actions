# MR-PATH1-STEP4B-GOVERNANCE-STABILIZATION-AND-XP-RECALIBRATION — `ci-actions` Stabilization

- **Task-UID:** `MR-PATH1-STEP4B-GOVERNANCE-STABILIZATION-AND-XP-RECALIBRATION`
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)
- **Master Issue:** `WORLD-OF-METARANG/task-hub#158`

## English Summary
1. **Docs-Only Diff-Scoped Guard Extended to `push` + Post-Merge Doc-Sync Fix:**
   - Extended strict Markdown-only diff scoping (`git diff --name-only ${{ github.event.before }} ${{ github.sha }}`) to `push` events in `.github/workflows/reusable-security-gate.yml` and `.github/workflows/reusable-auto-ci.yml`.
   - Fixed `.github/workflows/reusable-post-merge-doc-sync.yml` (`multiverse-foundation` run `51039413487`): expanded `loop_guard` to recognize pure-Markdown doc pushes (`README.*.md`, `GEMINI.md`, `AGENTS.md`, `docs/**/*.md`) and staged only existing managed paths before verifying `! git diff --cached --quiet`.
2. **Deterministic Gemini API Backoff (`5s`, `15s`, `30s`) & Append-Only Comments:**
   - Added 3-attempt deterministic backoff `[5000, 15000, 30000]` ms on transient `429/500/502/503/504`/network errors in `reusable-ai-spec-gate.yml` and `agents/redteam_agent.py`.
   - Removed `updateComment` in `reusable-ai-spec-gate.yml`, replacing it with same-`head_sha` append-only idempotency (`0` `PATCH` edits per `GOV-PR-TIMELINE-02`).
3. **Precision Scope for `CI-05` (`AUTH-SILENT-CATCH`):**
   - Scoped `scripts/auth_contract_gate.py` and `configs/semgrep-custom-rules.yml` by inspecting the preceding `try { ... }` block so non-auth infrastructure/cache degradation catches (`caches.default`, `edgeCache`, `ephemeralCache`) in files like `github-bale-router/worker.js` are not falsely flagged while genuine auth/SSO/login/cookie/session silent catches (`LoginMenuModule.tsx`) remain strictly blocked.
4. **Canonical Caller `v2.5.0` (Zero Bot-Label Run Storms):**
   - Removed `labeled` from `on.pull_request.types` in `.github/workflows/metarang-core.yml` while preserving `concurrency` cancellation.

## خلاصه فارسی
پایدارسازی مخزن `ci-actions` شامل تعمیم گیت مستندات به رویداد `push` و رفع خطای `post-merge-doc-sync` در `multiverse-foundation`، افزودن بازتلاش نمایی قطعی (`5s`, `15s`, `30s`) روی فراخوانی‌های Gemini API و رعایت دیدگاه‌های پیوست‌شونده بدون `PATCH`، دقیق‌سازی قاعده `CI-05` (`AUTH-SILENT-CATCH`) جهت جلوگیری از خطای کاذب روی کش‌های زیرساختی با حفظ مسدودسازی واقعی خطاهای احراز هویت، و ارتقای `metarang-core.yml` به نسخه `v2.5.0` بدون طوفان اجرای برچسب‌گذاری ربات.

## Local Verification
```bash
python3 -B -m pytest -v tests/
python3 -B scripts/auth_contract_gate.py ../github-bale-router/worker.js
```
