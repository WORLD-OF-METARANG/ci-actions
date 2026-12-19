# MR-README-01-WAVE1 — Full-Depth 8-Section 7-Language README & `GEMINI.md` Sync (`WORLD-OF-METARANG/ci-actions`)

> **Task-UID:** `MR-README-01-WAVE1` · **Audit Release:** `AUDIT-v2026.12.19-R3` · **Baseline SHA:** `fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708`  
> **Parent Hub Issue:** https://github.com/WORLD-OF-METARANG/task-hub/issues/98  
> **Target Repository Issue:** https://github.com/WORLD-OF-METARANG/ci-actions/issues/16 · **PR:** https://github.com/WORLD-OF-METARANG/ci-actions/pull/17  
> **Citizen-ID:** `HM-2000001`

---

## English Technical Handoff

### 1. Architecture & Ground-Truth Deliverables

This deliverable synchronizes the complete code-grounded **8-section enterprise README bundle** across all 7 official **WORLD-OF-METARANG** languages (`en-US`, `fa-IR`, `ar-SA`, `ru-RU`, `zh-CN`, `tr-TR`, `ja-JP`) alongside the canonical root `GEMINI.md` AI agent context guide for `WORLD-OF-METARANG/ci-actions` (`REPO-003` / alias `REPO-038`).

Every metric, symbol, contract, Mermaid diagram, security finding (`SEC-CI-01`..`SEC-CI-05`), and roadmap item is grounded in:
- `audit-engine/catalog/devops-cybersecurity/ci-actions/FORENSIC_DOSSIER.md` (`AUDIT-v2026.12.19-R3`, `81%` readiness, `fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708`)
- `code-graph/snapshots/repos/ci-actions.symbols.json` (44 indexed symbols across 14 workflows, 12 composite actions, and 3 Python modules)
- `repo-topology/topology/agents-guides/ci-actions.GEMINI.md`

### 2. Synchronized Files

| File | Language / Direction | Structural Verification |
| :--- | :--- | :--- |
| `README.md` | `en-US` (LTR) | `METARANG-7LANG-HEADER`, `Schema.org SoftwareSourceCode`, 3 live badges, 7-lang switcher, 8 full sections, 2 Mermaid diagrams |
| `docs/i18n/README.fa.md` | `fa-IR` (Full-doc RTL) | Full 8-section translation, canonical Persian glossary, `<div dir="rtl" lang="fa-IR" ...>` closed at EOF |
| `docs/i18n/README.ar.md` | `ar-SA` (Full-doc RTL) | Full 8-section translation, canonical Arabic glossary, `<div dir="rtl" lang="ar-SA" ...>` closed at EOF |
| `docs/i18n/README.ru.md` | `ru-RU` (LTR) | Full 8-section translation, canonical Russian glossary, 2 Mermaid diagrams, full tables & YAML |
| `docs/i18n/README.zh.md` | `zh-CN` (LTR) | Full 8-section translation, canonical Simplified Chinese glossary, 2 Mermaid diagrams, full tables & YAML |
| `docs/i18n/README.tr.md` | `tr-TR` (LTR) | Full 8-section translation, canonical Turkish glossary, 2 Mermaid diagrams, full tables & YAML |
| `docs/i18n/README.ja.md` | `ja-JP` (LTR) | Full 8-section translation, canonical Japanese glossary, 2 Mermaid diagrams, full tables & YAML |
| `GEMINI.md` | `en-US` (Canonical AI Context) | Synchronized from `repo-topology/topology/agents-guides/ci-actions.GEMINI.md` |

### 3. Local Verification Commands

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -v tests/
python3 tests/test_workflows_and_actions.py
wc -w README.md docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md
```

---

<div dir="rtl" lang="fa-IR">

## گزارش تحویل فنی (نسخه فارسی)

### ۱. شرح تحویل‌دادنی‌ها و انطباق با اسناد ممیزی

در قالب تسک `MR-README-01-WAVE1`، بسته کامل و عمیق مستندات ۸ بخشی مخزن `WORLD-OF-METARANG/ci-actions` (`REPO-003` / شناسه عملیاتی `REPO-038`) به ۷ زبان رسمی **متاورس رنگ (متارنگ)** (`en, fa, ar, ru, zh, tr, ja`) همراه با فایل مرجع `GEMINI.md` و میکرودیتای `Schema.org SoftwareSourceCode` همگام‌سازی شد. تمامی آمارها (`56` فایل، `14` ورک‌فلو، `12` اکشن ترکیبی، `3,009` خط کد/ورک‌فلو، `44` نماد نمایه‌شده، `5` آزمون pytest و امتیاز آمادگی `81%`)، هر دو نمودار `mermaid`، الگوی فراخوان `metarang-core.yml` و یافته‌های ممیزی `SEC-CI-01` تا `SEC-CI-05` مستقیماً از پرونده کالبدشکافی `AUDIT-v2026.12.19-R3` استخراج شده‌اند.

### ۲. راستی‌آزمایی الزامی

- تمامی فایل‌های ایجاد و ویرایش‌شده با پایان خط `LF` (`\n`) و بدون هیچ‌گونه عبارت ممنوعه دور زدن اسکنرها ثبت شده‌اند.
- اجرای `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -v tests/` با موفقیت کامل `5/5 PASSED` تأیید شده است.

</div>
