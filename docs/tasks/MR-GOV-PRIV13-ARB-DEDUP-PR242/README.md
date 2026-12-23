# Task Handoff — `MR-GOV-PRIV13-ARB-DEDUP-PR242` (`ci-actions`)

- **Task-UID:** `MR-GOV-PRIV13-ARB-DEDUP-PR242`
- **Master Hub Issue:** `WORLD-OF-METARANG/task-hub#180`
- **Sub-Issue:** `WORLD-OF-METARANG/ci-actions#51`
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)

## English Summary
1. Implements modular `scripts/privilege_escalation_gate.py` (`<= 140 LOC`) enforcing Constitutional Law **`GOV-PRIV-13`** (`PRIV-01..03`) across PHP/Laravel, Go, TypeScript/JS, Python, SQL, and Workflow/CLI diffs while preserving zero false positives on read-only `401`/`403` guards and isolated `tests/` mocks.
2. Wires `privilege_escalation_gate.py` into `reusable-security-gate.yml`, `scripts/arbitration_quorum_gate.py`, and adds an explicit `GOV-PRIV-13` hard-rejection criterion in `reusable-ai-spec-gate.yml` using `system_instruction` separation plus verified bot-authored `<!-- METARANG-AI-REVIEW -->` cache reuse on identical `head_sha`.
3. Hardens `reusable-pr-governance.yml` by closing the `automation:auto-merge` bot-label spoof and enforcing `task-hub/schema/citizen-roster.json` ownership validation (`ID_SPOOF_VETO`).
4. Expands `tests/test_constitution_arbiter_parity.py` and adds `tests/test_gov_priv_13_and_governance_hardening.py`.

<div dir="rtl">

## خلاصه فارسی
۱. پیاده‌سازی ماژول قطعی `scripts/privilege_escalation_gate.py` (زیر ۱۴۰ خط) برای اجرای قانون اساسی **`GOV-PRIV-13`** (`PRIV-01..03`) بدون خطای مثبت کاذب روی گاردهای فقط‌خواندنی `401`/`403` و تست‌های ایزوله.
۲. اتصال گیت به `reusable-security-gate.yml`، `scripts/arbitration_quorum_gate.py` و `reusable-ai-spec-gate.yml` با تفکیک `system_instruction` و بازاستفاده کش دیدگاه ربات `<!-- METARANG-AI-REVIEW -->` روی `head_sha` یکسان.
۳. بستن حفره جعل برچسب `automation:auto-merge` و افزودن احراز مالکیت `Citizen-ID` از `citizen-roster.json` (`ID_SPOOF_VETO`) در `reusable-pr-governance.yml`.

</div>

## Verification Commands
```bash
pytest -v tests/
```
