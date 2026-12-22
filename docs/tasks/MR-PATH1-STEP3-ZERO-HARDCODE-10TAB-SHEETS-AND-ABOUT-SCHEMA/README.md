# Task Handoff — `MR-PATH1-STEP3-ZERO-HARDCODE-10TAB-SHEETS-AND-ABOUT-SCHEMA`

- **Task-UID:** `MR-PATH1-STEP3-ZERO-HARDCODE-10TAB-SHEETS-AND-ABOUT-SCHEMA`
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)
- **Master Hub Issue:** `WORLD-OF-METARANG/task-hub#152`
- **Sub-Issue:** `WORLD-OF-METARANG/ci-actions#37`

## English Summary
- Enforced Living Constitution `v2.3.0` (`GOV-MODULAR-07`) arbiter rule codes **`AE-MOD-01`**, **`AE-HC-02`**, **`AE-ISO-03`**, and **`AE-SIM-04`** inside `scripts/arbitration_quorum_gate.py` (`arbiter:audit-engine`).
- Updated `tests/test_constitution_arbiter_parity.py` to assert 100% parity between enforced `AE-*` codes and `executive-specs/constitution/governance-constitution.json`.
- Added dedicated unit tests in `tests/test_ae_mod_rules.py`.

## خلاصه فارسی
<div dir="rtl">

قواعد چهارگانه ماژولاریت و ضدهاردکد (`AE-MOD-01`، `AE-HC-02`، `AE-ISO-03` و `AE-SIM-04`) در `scripts/arbitration_quorum_gate.py` پیاده‌سازی شد و تست‌های واحد `tests/test_ae_mod_rules.py` و هم‌ترازی قانون اساسی در `tests/test_constitution_arbiter_parity.py` تکمیل گردید.

</div>

## Local Verification
```bash
python3 -B -m unittest discover -s tests -v
```
