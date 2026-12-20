# MR-DOCS-AUTOSYNC-01 — Docs-Only CI Gate, Stale-PR Anti-Regression Guard & Post-Merge Auto-Doc Sync (`ci-actions`)

## English Summary
- **Strict Docs-Only CI Path Filter (`reusable-auto-ci.yml`, `reusable-security-gate.yml`):** Detects PRs where 100% of changed files match `README.md`, `profile/README.md`, `GEMINI.md`, `AGENTS.md`, `docs/i18n/README.<lang>.md`, or `docs/tasks/<UID>/README.md`. Keeps `governance`, `scan-secrets` (Gitleaks), `ai-redteam`, `ai-spec-gate`, and new blocking `ci-docs-7lang-parity` active while cleanly skipping code build/SAST/SCA jobs. Any PR modifying even 1 non-doc file runs 100% of blocking code, SAST, and SCA gates.
- **Blocking 7-Language Parity Validator (`scripts/validate_docs_7lang_parity.py`):** Verifies LF endings, closed Schema.org `<div itemscope itemtype="https://schema.org/SoftwareSourceCode">...</div>`, 3 valid `audit-engine` SVG badges, standardized `> **Architectural Role ...**` callout, single-line 7-language switcher with absolute URLs, and `dir="rtl"` on `fa`/`ar`.
- **UI/UX Guard Alignment (`reusable-domain-pr-gates.yml`):** Permits `GEMINI.md`, `AGENTS.md`, `docs/i18n/`, and `docs/tasks/` to unblock `ui-ux#23`.
- **Stale-PR Anti-Regression Guard & Lagging-PR Helper (`reusable-pr-governance.yml`, `scripts/preserve_main_readme_on_lagging_pr.py`):** Blocks non-docs PRs from downgrading monotonic `<!-- METARANG-DOC-REV: <ISO_UTC> | <COMMIT_SHA> -->` headers on `main` and ships a deterministic script restoring `origin/main`'s README + `docs/i18n/**` while preserving `docs/tasks/<TASK-UID>/README.md`.
- **Governance Post-Merge Auto-Doc Sync (`reusable-post-merge-doc-sync.yml`, `scripts/post_merge_doc_sync.py`):** Loop-safe (`[skip-doc-sync]`) post-merge synthesizer updating bounded `<!-- METARANG-AUTO-SECTION:<NAME>:START/END -->` sections and `METARANG-DOC-REV`.

## خلاصه فارسی
- **فیلتر سخت‌گیرانه Docs-Only در CI/Security:** برای پول‌ریکویست‌های صرفاً مستندات، گیت‌های `governance`، `scan-secrets`، `ai-redteam`، `ai-spec-gate` و گیت مسدودساز جدید `ci-docs-7lang-parity` اجرا می‌شوند و گیت‌های بیلد/SAST/SCA کد تنها در صورت ۱۰۰٪ مستندات بودن رد می‌شوند.
- **محافظ ضد-رگرسیون README برای PRهای عقب‌مانده:** از بازنویسی نسخه جدیدتر `README.md` روی `main` با کنترل صعودی `METARANG-DOC-REV` جلوگیری می‌کند و اسکریپت قطعی `scripts/preserve_main_readme_on_lagging_pr.py` را ارائه می‌دهد.
- **سینک خودکار مستندات پس از مرج:** ورک‌فلو `reusable-post-merge-doc-sync.yml` با مکانیزم ضدحلقه `[skip-doc-sync]` بخش‌های محدود مستندات و نسخه `METARANG-DOC-REV` را پس از مرج به‌روزرسانی می‌کند.

## Local Verification
```bash
python3 -m pytest -v tests/test_workflows_and_actions.py
```
