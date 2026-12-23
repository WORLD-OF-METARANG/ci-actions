# Task Handoff — `MR-AUTON-W2-GOV-DATA-14-AND-SECURITY-HARDENING`

- **Repository:** `WORLD-OF-METARANG/ci-actions`
- **Parent Hub Issue:** `WORLD-OF-METARANG/task-hub#183`
- **Sub-Issue:** `WORLD-OF-METARANG/ci-actions#53`
- **Citizen-ID:** `HM-2000001`

## English Summary
1. Adds modular `scripts/data_sovereignty_gate.py` (`<= 140 LOC`) and `scripts/data_impact_manifest.py` (`<= 140 LOC`) enforcing Constitutional Law **`GOV-DATA-14`** (`DATA-01..04`) and emitting deterministic `<!-- METARANG-DATA-IMPACT-MANIFEST -->` reports, wired into `reusable-arbitration-gate.yml`, `arbitration_quorum_gate.py`, and `reusable-security-gate.yml`.
2. Fixes `A02-03` & `A05-03` in `reusable-security-gate.yml`, `actions/agent-redteam/action.yml`, and `agents/redteam_agent.py`: full merge-base diff (`fetch-depth: 0` + `git fetch origin $BASE_REF`), fail-closed on empty diff for non-empty PRs, `x-goog-api-key` header + `GEMINI_API_KEY_POOL` rotation (`gemini-2.5-flash` -> `gemini-2.5-flash-lite`), `system_instruction` + `<untrusted_pr_diff>` isolation, and deterministic cross-check.
3. Hardens `reusable-ai-spec-gate.yml` (`GOV-DATA-14` rejection rule + XML prompt isolation), removes all untrusted target-repo `scripts/*.py` override fallbacks across the 4 reusable workflows, and verifies `hotfix:emergency-main` / `override:architect` labels were applied personally by `hosseinqadiri`.

## خلاصه فارسی
پیاده‌سازی ماژول‌های قانون اساسی **`GOV-DATA-14`** (`data_sovereignty_gate.py` و `data_impact_manifest.py` هرکدام `<= 140` خط)، رفع خطای Fail-Open در `ai-redteam`، انتقال کلید API به هدر `x-goog-api-key`، ایزوله‌سازی پرامپت در `redteam_agent.py` و `reusable-ai-spec-gate.yml`، حذف کامل اجرای اسکریپت‌های جایگزین مخزن هدف و احراز هویت `hosseinqadiri` برای برچسب‌های `hotfix:emergency-main` و `override:architect`.
