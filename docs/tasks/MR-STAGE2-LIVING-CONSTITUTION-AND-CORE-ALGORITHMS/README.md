# Task Handoff — `MR-STAGE2-LIVING-CONSTITUTION-AND-CORE-ALGORITHMS` (`WORLD-OF-METARANG/ci-actions`)

- **Task-UID:** `MR-STAGE2-LIVING-CONSTITUTION-AND-CORE-ALGORITHMS`
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)
- **Master Hub Issue:** `Refs WORLD-OF-METARANG/task-hub#141`
- **Sub-Issue:** `Closes WORLD-OF-METARANG/ci-actions#32`

## English — Architectural Deliverables
1. **Rule `CG-ALGO-01` in `arbiter:repo-topology-code-graph` (`scripts/arbitration_quorum_gate.py` & `.github/workflows/reusable-arbitration-gate.yml`)**:
   - Loads `WORLD-OF-METARANG/core-algorithms/catalog/algorithms-registry.json` (fail-open) during PR arbitration.
   - Emits a structured **Algorithm Impact Notice** (`algo_id`, `file_path`, `invariant_locked`, `patch_fingerprint`, `has_test_coverage_in_pr`) whenever a PR edits a registered algorithm or adds a candidate algorithm module.
   - Casts `VETO` under `CG-ALGO-01` ONLY if an invariant-locked core algorithm is modified without accompanying automated test coverage in the PR.
2. **Post-Merge Algorithm Sync Workflow (`.github/workflows/reusable-post-merge-algo-sync.yml`)**:
   - Detects modified registered or candidate algorithm files on `push` to `main` (skipping `[skip-doc-sync]`) and dispatches `repository_dispatch` (`algorithm-registry-sync`) to `WORLD-OF-METARANG/core-algorithms`.
3. **Living Constitution Parity Guard (`tests/test_constitution_arbiter_parity.py`)**:
   - Verifies 100% of enforced arbiter rule IDs across `arbitration_quorum_gate.py`, `cross_repo_contract_arbiter.py`, and `task-hub` are registered in `executive-specs/constitution/governance-constitution.json`.
4. **Autonomous Preflight Bootloader** added to `GEMINI.md` and `AGENTS.md`.

<div dir="rtl">

## فارسی — خلاصه تحویل مهندسی
۱. افزودن قاعده `CG-ALGO-01` در داور `arbiter:repo-topology-code-graph` با اعلان اثر الگوریتمی و وتوی تغییرات قفل‌ناورد بدون پوشش تست.
۲. افزودن ورک‌فلو قابل استفاده مجدد `reusable-post-merge-algo-sync.yml` برای ارسال خودکار `algorithm-registry-sync` به `core-algorithms` پس از ادغام.
۳. افزودن تست هم‌ترازی قانون اساسی `tests/test_constitution_arbiter_parity.py` و بوت‌لودر پیش‌پرواز در `GEMINI.md` و `AGENTS.md`.

</div>

## Verification
```bash
python3 -B -m unittest discover -s tests -v
```
