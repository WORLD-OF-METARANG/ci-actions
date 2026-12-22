<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-20T20:34:06Z | 12bb871959cd -->
<div dir="rtl" lang="fa-IR" itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / ci-actions" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/ci-actions" />
  <meta itemprop="programmingLanguage" content="GitHub Actions YAML, Python 3.12, Bash, Semgrep/Trivy/Gitleaks" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="fa-IR" />

![نسخه بازرسی](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![آمادگی مخازن سازمان](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![۸ جریان عملیاتی](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**زبان‌های رسمی (۷/۷):** [English](../../README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [简体中文](README.zh.md) · [Türkçe](README.tr.md) · [日本語](README.ja.md)

> **نقش معماری (`devops-cybersecurity` · `REPO-003`):** موتور تغییرناپذیر سطح `Tier-0-Constitutional` برای DevSecOps، CI/CD بدون استثنا و تیم قرمز هوش مصنوعی که تمام مخازن فعال سازمان (هم‌اکنون ۴۱ مخزن با مدیریت پویا از `repo-registry.json`) **متاورس رنگ (متارنگ)** را از طریق تگ شناور تأییدشده `@v2` هدایت می‌کند.
<!-- METARANG-7LANG-HEADER-END -->

# `WORLD-OF-METARANG/ci-actions` — موتور مرکزی DevSecOps، حاکمیت کد و CI/CD بدون استثنا (`@v2`)

---

## ۱. نقش معماری و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن `WORLD-OF-METARANG/ci-actions` (`REPO-003` / شناسه عملیاتی `REPO-038` با مجوز `AGPL-3.0-only`) موتور مرکزی و تغییرناپذیر DevSecOps، حاکمیت گیت و یکپارچه‌سازی مداوم است که استانداردهای مهندسی بنیادین را در سراسر تمام مخازن فعال سازمان (هم‌اکنون ۴۱ مخزن با مدیریت پویا از `repo-registry.json`) متن‌باز **متاورس رنگ (متارنگ)** اعمال می‌کند. این مخزن که از طریق تگ اصلی شناور و تأییدشده `@v2` مصرف می‌شود، اسکریپت‌های پراکنده CI پیشین را با **دروازه‌های چهارگانه بدون استثنای ci-actions@v2**، ساخت و ممیزی امنیتی چندپشته خودکار، گاردهای اختصاصی Pull Request در سطح دامنه و ایجنت تیم قرمز آگاه از زمینه مبتنی بر Gemini AI جایگزین می‌کند.

تمامی درخواست‌های ادغام (Pull Request) که توسط مشارکت‌کنندگان انسانی احراز هویت‌شده از طریق **احراز هویت یکپارچه تونل زمان (SSO)** یا ایجنت‌های مهندسی خودکار ثبت می‌شوند، پیش از ادغام از چهار مرحله تأیید اجباری عبور می‌کنند. پس از تأیید مشخصات و ادغام، فراداده‌های راستی‌آزمایی‌شده مشارکت‌کننده (`Citizen-ID`، `Task-UID` و امتیازهای KPI) به‌صورت مستقیم در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** در مخزن `WORLD-OF-METARANG/task-hub` ثبت می‌گردد.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-003` (شناسه عملیاتی `REPO-038`) · `WORLD-OF-METARANG/ci-actions` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `devops-cybersecurity` (عملیات توسعه و امنیت سایبری) | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۲ — صفحه اجرا (Plane)** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | کاتالوگ `audit-engine` و `metarang.dna.json` |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-0-Constitutional` (بنیادین سطح صفر) | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی بازرسی **`81%`** | بازرسی پایه `audit-engine` |
| **هش کامیت پایه (`main`)** | `fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708` | `git rev-parse origin/main` |
| **مجوز و مالکیت کد** | `AGPL-3.0-only` · مالک سراسری `@hosseinqadiri` | `LICENSE`، `.github/CODEOWNERS` |
| **ابعاد ساختاری مخزن** | **۵۶** فایل ردیابی‌شده (`0` باینری `.pyc`) · **۱۴** ورک‌فلو · **۱۲** اکشن ترکیبی | اسکن درخت گیت و AST از `origin/main` |
| **حجم کد منبع و ورک‌فلو** | **3,009** خط کد منبع/ورک‌فلو (`3,210` خط کل کد شامل تست‌ها) | اسکن مستقیم AST مخزن |
| **نمادها و خروجی‌های نمایه‌شده** | **۴۴** ورک‌فلو، اکشن ترکیبی، تابع، کلاس و ثابت نمایه‌شده | `code-graph/snapshots/repos/ci-actions.symbols.json` |
| **مجموعه تست خودکار** | **۲** فایل تست (`201` خط کد، **۵** مورد آزمون pytest) · `python3 -m pytest -v tests/` | اجرای محلی CI-for-CI |
| **همتایان قفل اتمی** | `task-hub`, `github-bale-router`, `security-http3-api`, `audit-engine`, `.github`, `code-graph` | توپولوژی شعاع انفجار بین‌مخزنی |

---

## ۲. معماری بین‌مخزنی و جریان‌های اجرایی

از آنجا که `ci-actions@v2` در ریشه صفحه اجرای **متاورس رنگ (متارنگ)** قرار دارد، هرگونه تغییر ناسازگار در امضای یک ورک‌فلو قابل استفاده مجدد، خروجی اکشن ترکیبی یا فایل سیاست مرکزی، به‌صورت هم‌زمان بر تمام مخازن فعال سازمان (هم‌اکنون ۴۱ مخزن با مدیریت پویا از `repo-registry.json`) پایین‌دستی اثر می‌گذارد. شش همتای قفل اتمی اتصال قراردادی مستقیم با این مخزن دارند:

- **`task-hub`:** اعتبارسنجی پیوند ایشو با متادیتای `METARANG-HUB-META`، شناسه‌های `Task-UID` و `Citizen-ID` و ثبت امتیاز KPI/XP.
- **`audit-engine`:** اعمال **دروازه‌های چهارگانه بدون استثنای ci-actions@v2** روی PRها و ممیزی مستمر خود `ci-actions` در صفحه تله‌متری Plane A.
- **`github-bale-router`:** پایش وضعیت کلید توقف اضطراری `configs/gate-status.json` و مسیریابی هشدارهای حاکمیتی به اتاق‌های عملیاتی بله.
- **`security-http3-api`:** اجرای اعتبارسنجی سیاست‌های QUIC/HTTP/3 mTLS هنگام بررسی Pull Requestها.
- **`.github`:** جایگزینی الگوهای قدیمی ورک‌فلو در سطح سازمان با خطوط لوله متمرکز و قابل استفاده مجدد `@v2`.
- **`code-graph`:** یکپارچه‌سازی اسنپ‌شات نمادهای استخراج‌شده و بررسی شعاع انفجار تغییرات بین‌مخزنی.

### ۲.۱ نمودار توپولوژی بین‌مخزنی و شعاع انفجار

```mermaid
flowchart TB
    subgraph Consumers["Active WORLD-OF-METARANG Repositories (41 via repo-registry.json)"]
        CALLER["metarang-core.yml\n(Zero-Touch Caller v2.3.0)"]
    end

    subgraph CoreEngine["ci-actions@v2 (Tier-0 · REPO-003)"]
        G1["Gate 1: governance\nreusable-pr-governance.yml"]
        G2["Gate 2: auto-ci & domain-pr-gates\nNode · Go · PHP · Python · Solidity · Next.js"]
        G3["Gate 3: security-gate\nGitleaks · Semgrep · Trivy · Stack Sec · AI Red Team"]
        G4["Gate 4: ai-spec-gate\ngemini-spec-hard-gate (needs: governance, security-gate)"]
        REL["reusable-semantic-release.yml\n+ reusable-issue-guard.yml"]
        TAG["ci-and-floating-tag.yml\n(pytest 100% PASS -> shift @v2)"]
    end

    subgraph Controls["Central Policies & Verification"]
        CFG["configs/\ngate-status.json · gitleaks.toml · semgrep-custom-rules.yml\ntrivy-policy.yaml · nuclei-profile.yaml"]
        AI["agents/redteam_agent.py\n+ 6 Stack Pentester Prompts"]
    end

    CALLER --> G1
    CALLER --> G2
    CALLER --> G3
    G1 --> G4
    G3 --> G4
    G3 --> CFG
    G3 --> AI
    CALLER -.->|"push main / issues"| REL
    TAG -.->|"publishes verified tag"| Consumers
```

### ۲.۲ توالی عملیاتی بررسی Pull Request

برای جلوگیری از برخورد هم‌زمان سهمیه `HTTP 429` در Gemini API میان ایجنت تیم قرمز (`دروازه ۳`) و دروازه سخت مشخصات هوش مصنوعی (`دروازه ۴`)، فراخوان‌های مخازن مصرف‌کننده صف‌بندی متوالی هوش مصنوعی را با `needs: [governance, security-gate]` اعمال می‌کنند:

```mermaid
sequenceDiagram
    autonumber
    participant PR as Consumer PR (Any Active Repo)
    participant Gov as reusable-pr-governance.yml@v2
    participant Auto as reusable-auto-ci.yml@v2
    participant Sec as reusable-security-gate.yml@v2
    participant Spec as reusable-ai-spec-gate.yml@v2
    participant Gem as Gemini API (2.5-flash / 2.5-pro)

    PR->>Gov: Validate Conventional Title, Citizen-ID, DCO & Linked Issue
    PR->>Auto: Detect Stack & Run Deterministic Tests / JSON Checks
    PR->>Sec: Run Gitleaks + Semgrep + Trivy + Stack Scanners
    Sec->>Gem: agent-redteam (stack pentester prompt + PR diff)
    Gem-->>Sec: Structured Red-Team Verdict
    Note over Gov,Sec: Sequential AI Queueing prevents 429 collisions
    Gov-->>Spec: Outputs (task_uid, linked_issue_number, citizen_id)
    Sec-->>Spec: security-summary-gate PASS
    Spec->>Gem: gemini-spec-hard-gate (Issue AC vs PR Diff)
    Gem-->>Spec: PASS / BLOCK Verdict
```

### ۲.۳ اسنپ‌شات راستی‌آزمایی قرارداد (`fab0cb9a3b7c`)

| ویژگی قراردادی تأییدشده | مقدار واقعی (Ground-Truth) |
| :--- | :--- |
| `reusable_workflows_count` / `total_workflows_count` | `11` ورک‌فلو قابل استفاده مجدد (`workflow_call`) / `14` کل ورک‌فلوها |
| `composite_actions_count` | `12` اکشن ترکیبی (Composite Action) |
| `third_party_sha40_pinning_pct` | `100.0%` (اجباری از طریق تست‌های CI-for-CI) |
| `lf_line_endings_enforced` | `true` (از طریق `.gitattributes` و بررسی بایتی باینری) |
| `secrets_inherit_occurrences` | `0` (ارسال صریح رازها کاملاً اجباری است) |
| `gate_status_repo_count` در برابر `actual_org_repo_count` | هم‌ترازسازی پویا از طریق `task-hub/schema/repo-registry.json` (۴۱ مخزن فعال) |

---

## ۳. کالبدشکافی کدبیس و فهرست کامل خروجی‌ها و ماژول‌ها

تمامی **۱۴ ورک‌فلو**، **۱۲ اکشن ترکیبی**، **۳ ماژول پایتون**، **۶ پرامپت تخصصی تست نفوذ هوش مصنوعی**، **۵ فایل سیاست امنیتی متمرکز** و **۲ مجموعه آزمون CI-for-CI** روی `origin/main` (`fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708`) در جداول زیر نمایه‌سازی شده‌اند (در مجموع ۴۴ نماد AST و ورک‌فلو):

### ۳.۱ ورک‌فلوها، اکشن‌های ترکیبی و ماژول‌های پایتون (۴۴ نماد نمایه‌شده)

| مسیر فایل | خطوط (LOC) | نوع | نمادها و خروجی‌های اصلی |
| :--- | :---: | :--- | :--- |
| `.github/workflows/ci-and-floating-tag.yml` | 38 | `workflow` | `CI-for-CI Tests & Floating Major Tag (@v2)` |
| `.github/workflows/daily-matrix-audit.yml` | 145 | `workflow` | `Daily Org CI Matrix Audit, Retry & Auto-Issue` |
| `.github/workflows/metarang-core.yml` | 60 | `workflow` | `MetaRang Unified Governance & CI` |
| `.github/workflows/reusable-ai-spec-gate.yml` | 238 | `workflow` | `MetaRang Core: Gemini AI Spec Hard Gate & KPI Evaluator` |
| `.github/workflows/reusable-auto-ci.yml` | 181 | `workflow` | `MetaRang Core: Zero-Touch Auto-Detect Stack CI` |
| `.github/workflows/reusable-domain-pr-gates.yml` | 240 | `workflow` | `MetaRang Core: Domain-Specific PR Gates (3D V5.0 & UI/UX Guard)` |
| `.github/workflows/reusable-issue-guard.yml` | 33 | `workflow` | `MetaRang Bug-Only Issue Guard` |
| `.github/workflows/reusable-nextjs-code-quality.yml` | 135 | `workflow` | `MetaRang Reusable: Next.js Code Quality (ESLint, Knip, jscpd & Mocked Build)` |
| `.github/workflows/reusable-nextjs-google-rich-results.yml` | 63 | `workflow` | `MetaRang Reusable: Google Search Console Rich Results Inspection` |
| `.github/workflows/reusable-nextjs-isolated-tests.yml` | 302 | `workflow` | `MetaRang Reusable: Next.js Isolated Test Suite` |
| `.github/workflows/reusable-nextjs-lighthouse.yml` | 131 | `workflow` | `MetaRang Reusable: Next.js Lighthouse Performance Tests` |
| `.github/workflows/reusable-pr-governance.yml` | 156 | `workflow` | `MetaRang Core: PR Governance & Mandatory Policy Gate` |
| `.github/workflows/reusable-security-gate.yml` | 207 | `workflow` | `MetaRang Reusable Security Gate` |
| `.github/workflows/reusable-semantic-release.yml` | 49 | `workflow` | `MetaRang Core: Automated Semantic Release` |
| `actions/agent-redteam/action.yml` | 38 | `composite_action` | `MetaRang Context-Aware AI Red Team Agent` |
| `actions/dast-nuclei/action.yml` | 72 | `composite_action` | `MetaRang DAST Scanner (Nuclei on Staging)` |
| `actions/detect-stack/action.yml` | 62 | `composite_action` | `MetaRang Detect Project Stack` |
| `actions/governance/pr-policy-check/action.yml` | 36 | `composite_action` | `MetaRang PR Governance Policy Check` |
| `actions/scan-deps/action.yml` | 13 | `composite_action` | `MetaRang Dependency & Misconfig Scanner (Trivy)` |
| `actions/scan-sast/action.yml` | 165 | `composite_action` | `MetaRang SAST Scanner (Semgrep + SARIF)` |
| `actions/scan-secrets/action.yml` | 58 | `composite_action` | `MetaRang Secret Scanner (Gitleaks CLI)` |
| `actions/stack-go/action.yml` | 151 | `composite_action` | `MetaRang Go Security Stack (govulncheck + gosec)` |
| `actions/stack-go/scan-modules.py` | 48 | `python` | `workspace_members()`, `main()` |
| `actions/stack-laravel/action.yml` | 14 | `composite_action` | `MetaRang PHP / Laravel Security Stack` |
| `actions/stack-node/action.yml` | 18 | `composite_action` | `MetaRang Node / Next.js Security Stack` |
| `actions/stack-solidity/action.yml` | 19 | `composite_action` | `MetaRang Solidity Security Stack (Slither + Foundry Fuzzing)` |
| `agents/context_collector.py` | 79 | `python` | `SENSITIVE_KEYWORDS`, `ALLOWED_EXTS`, `MAX_DIFF_CHARS`, `MAX_CONTEXT_FILES`, `MAX_FILE_CHARS`, `get_pr_diff()`, `collect_sensitive_context()` |
| `agents/redteam_agent.py` | 258 | `python` | `BLOCKING_SEVERITIES`, `QuotaExhaustedError`, `load_prompts()`, `call_gemini()`, `gh_api()`, `find_existing_pr_issue()`, `upsert_security_issue()`, `close_pr_issue_if_open()`, `format_bilingual_report()`, `main()` |

### ۳.۲ کتابخانه پرامپت‌ها، پیکربندی‌های سیاست امنیتی و ماژول‌های تست

| پوشه / فایل | نقش و محتوای فنی |
| :--- | :--- |
| `agents/prompts/` (۶ فایل) | معیار پایه `core_redteam.md` به‌همراه ۵ پرامپت تخصصی پشته: `go_pentester.md`، `laravel_pentester.md`، `nextjs_pentester.md`، `solidity_pentester.md` و `unity_csharp_pentester.md`. |
| `configs/gate-status.json` | قفل سراسری Zero-Override در سطح سازمان (`gate_enabled: true`، `zero_override: true`، `allow_bypass: false`) و فهرست ۹ شناسه اسکنر اجباری. |
| `configs/gitleaks.toml` | توسعه قوانین پیش‌فرض Gitleaks با آشکارسازهای اختصاصی `metarang-bale-bot-token` و `metarang-ethereum-private-key`. |
| `configs/semgrep-custom-rules.yml` | قوانین سفارشی SAST برای تشخیص `dangerouslySetInnerHTML` ناامن، تزریق SQL با `fmt.Sprintf` در Go، رازهای سخت‌کدشده JWT و اکشن‌های پین‌نشده GitHub. |
| `configs/trivy-policy.yaml` | مسدودسازی یافته‌های `CRITICAL`، `HIGH` و `MEDIUM` در اسکنرهای `vuln`، `misconfig` و `secret` (`ignore-unfixed: true`، `exit-code: 1`). |
| `configs/nuclei-profile.yaml` | پروفایل غیرمخرب DAST برای محیط Staging (سطوح `critical`/`high`/`medium`، حذف برچسب‌های `dos`، `intrusive`، `fuzz`، `brute-force`؛ `rate-limit: 20` و `concurrency: 10`). |
| `tests/test_workflows_and_actions.py` | مجموعه آزمون ۱۹۱ خطی CI-for-CI شامل ۴ مورد آزمون pytest برای پین‌کردن SHA، پایان خط LF، اسکنر فضای کاری Go، بلوک‌های heredoc پایتون و ورک‌فلوهای Next.js. |
| `tests/test_infra08_readiness_signoff.py` | آزمون ۱۲ خطی تأیید قفل آمادگی که ثابت‌های `gate_enabled`، `zero_override` و `allow_bypass` را در `configs/gate-status.json` بررسی می‌کند. |

---

## ۴. قراردادهای `workflow_call`، سیاست‌های امنیتی و الگوی فراخوان YAML

هر ۱۱ ورک‌فلو قابل استفاده مجدد، رابط‌های تایپ‌شده `workflow_call` را از طریق `@v2` ارائه می‌دهند. قراردادهای کلیدی ورودی و خروجی عبارت‌اند از:

- **`reusable-pr-governance.yml`:** خروجی‌های `is_hub_tracked`، `task_uid`، `citizen_id`، `linked_issue_number` و `linked_issue_repo` را برای مصرف پایین‌دستی توسط `ai-spec-gate` تولید می‌کند.
- **`reusable-auto-ci.yml`:** ورودی اختیاری `ci_profile` (مقادیر `auto`، `nextjs-isolated`، `node`، `golang`، `php-laravel`، `solidity-foundry`، `python`، `static-assets`) را می‌پذیرد و پشته‌های Node.js 22، Go، PHP، Foundry، Python و دارایی‌های JSON/GeoJSON را به‌صورت خودکار شناسایی می‌کند.
- **`reusable-security-gate.yml`:** ورودی بولی `enable_redteam` (پیش‌فرض `true`) و راز اختیاری `GEMINI_API_KEY` را دریافت کرده و شش جاب (`detect-stack`، `scan-secrets`، `scan-sast`، `scan-deps`، `stack-security`، `ai-redteam`) را در دروازه اجباری `security-summary-gate` تجمیع می‌کند.
- **`reusable-ai-spec-gate.yml`:** ورودی‌های فراداده حاکمیتی (`is_hub_tracked`، `linked_issue_number`، `linked_issue_repo`، `task_uid`، `citizen_id`) و `GEMINI_API_KEY` را دریافت کرده و diff کد PR را با معیارهای پذیرش ایشوی متصل در `task-hub` تطبیق می‌دهد.
- **`reusable-domain-pr-gates.yml`، `reusable-semantic-release.yml`، `reusable-issue-guard.yml` و ۴ ورک‌فلو Next.js:** گاردهای اختصاصی سه‌بعدی V5.0 و UI/UX، انتشار معنایی خودکار روی Node.js 24، محدودسازی ثبت ایشو به گزارش باگ و تست‌های ایزوله کیفیت/Lighthouse/Rich Results را بدون تکرار اسکنرهای امنیتی فراهم می‌کنند.

### ۴.۱ فایل فراخوان استاندارد مخازن مصرف‌کننده (`.github/workflows/metarang-core.yml`)

هر مخزن مصرف‌کننده فایل فراخوان بدون تنظیم دستی (`v2.3.0`) را با ارسال صریح رازها و صف‌بندی متوالی هوش مصنوعی (`needs: [governance, security-gate]`) نصب می‌کند:

```yaml
name: MetaRang Unified Governance & CI

on:
  pull_request:
    branches: [main, staging]
    types: [opened, edited, synchronize, reopened, labeled]
  push:
    branches: [main]
  issues:
    types: [opened, reopened]

jobs:
  governance:
    if: github.event_name == 'pull_request'
    uses: WORLD-OF-METARANG/ci-actions/.github/workflows/reusable-pr-governance.yml@v2

  auto-ci:
    if: github.event_name == 'pull_request'
    uses: WORLD-OF-METARANG/ci-actions/.github/workflows/reusable-auto-ci.yml@v2

  domain-pr-gates:
    if: github.event_name == 'pull_request'
    uses: WORLD-OF-METARANG/ci-actions/.github/workflows/reusable-domain-pr-gates.yml@v2

  security-gate:
    if: github.event_name == 'pull_request'
    uses: WORLD-OF-METARANG/ci-actions/.github/workflows/reusable-security-gate.yml@v2
    secrets:
      GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}

  ai-spec-gate:
    if: github.event_name == 'pull_request'
    needs: [governance, security-gate]
    uses: WORLD-OF-METARANG/ci-actions/.github/workflows/reusable-ai-spec-gate.yml@v2
    with:
      is_hub_tracked: ${{ needs.governance.outputs.is_hub_tracked }}
      linked_issue_number: ${{ needs.governance.outputs.linked_issue_number }}
      linked_issue_repo: ${{ needs.governance.outputs.linked_issue_repo }}
      task_uid: ${{ needs.governance.outputs.task_uid }}
      citizen_id: ${{ needs.governance.outputs.citizen_id }}
    secrets:
      GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}

  semantic-release:
    if: github.event_name == 'push' && github.ref == 'refs/heads/main'
    uses: WORLD-OF-METARANG/ci-actions/.github/workflows/reusable-semantic-release.yml@v2

  issue-guard:
    if: github.event_name == 'issues'
    uses: WORLD-OF-METARANG/ci-actions/.github/workflows/reusable-issue-guard.yml@v2
```

---

## ۵. دستورات دقیق نصب، اعتبارسنجی و تست‌های CI-for-CI

پیش از باز کردن Pull Request یا جابه‌جایی تگ شناور `@v2`، مجموعه تست قطعی CI-for-CI را به‌صورت محلی روی پایتون `3.12+` اجرا کنید:

```bash
# ۱. نصب پیش‌نیازهای حداقلی آزمون (Python 3.12+)
python3 -m pip install --upgrade pip pyyaml pytest

# ۲. اجرای کامل ۵ آزمون pytest بدون تولید فایل بایت‌کد
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -v tests/

# ۳. اجرای اعتبارسنج مستقل ورک‌فلوها و اکشن‌های ترکیبی (مشابه محیط CI)
python3 tests/test_workflows_and_actions.py
```

### ماتریس تأییدشده تست‌های CI-for-CI (۵/۵ مورد آزمون)

1. **`test_zero_override_gate_status_locked`** (`tests/test_infra08_readiness_signoff.py`): تضمین می‌کند که `configs/gate-status.json` مقادیر `gate_enabled=true`، `zero_override=true` و `allow_bypass=false` را قفل نگه داشته است.
2. **`test_workflows_and_actions_integrity`** (`tests/test_workflows_and_actions.py`): صحت نحو YAML، پایان خط LF، پین‌کردن ۴۰ کاراکتری SHA روی اکشن‌های شخص ثالث، پین `@v2` روی فراخوان‌های داخلی، نبود کامل `secrets: inherit`، وابستگی‌های اجباری جاب `security-summary-gate` و مقدار `exit-code: "1"` در Trivy را اعمال می‌کند.
3. **`test_go_scanner_workspace_modes`** (`tests/test_workflows_and_actions.py`): تأیید می‌کند `actions/stack-go/scan-modules.py` به‌درستی بین حالت فضای کاری `go.work` و حالت `GOWORK=off` برای ماژول‌های تست مستقل جابه‌جا می‌شود.
4. **`test_embedded_python_heredocs_and_expressions`** (`tests/test_workflows_and_actions.py`): نحو نامعتبر `:-` در عبارات `${{ ... }}` گیت‌هاب را رد کرده و تمام بلوک‌های heredoc پایتون تعبیه‌شده در ورک‌فلوها و اکشن‌ها را از طریق AST اعتبارسنجی می‌کند.
5. **`test_nextjs_reusable_workflows`** (`tests/test_workflows_and_actions.py`): اطمینان می‌دهد که هر ۴ ورک‌فلو قابل استفاده مجدد Next.js رابط `workflow_call` دارند و جاب‌های امنیتی `semgrep`، `gitleaks` یا `osv` را تکرار نمی‌کنند.

در انتشارهای تگ‌خورده (`v2.*.*`)، ورک‌فلو `.github/workflows/ci-and-floating-tag.yml` ابتدا `unit-tests` را اجرا کرده و تنها در صورت موفقیت ۱۰۰ درصدی آزمون‌ها، تگ شناور `@v2` را به‌روزرسانی می‌کند.

---

## ۶. ماتریس متغیرهای محیطی، رازها و پیکربندی‌ها

مخزن `ci-actions` ارسال صریح رازها را الزامی کرده و در صورت نبود اعتبارنامه یا اتمام سهمیه هوش مصنوعی به حالت ایمن بسته (`Fail-Closed`) عمل می‌کند. درخواست‌های ادغام از فورک‌های نامعتبر در غیاب رازهای اختیاری به‌صورت کنترل‌شده رفتار می‌کنند، در حالی که اسکنرهای قطعی لایه یک (`Gitleaks`، `Semgrep`، `Trivy` و تحلیلگرهای پشته) همچنان مسدودکننده باقی می‌مانند.

| متغیر / فایل پیکربندی | دامنه و مقدار پیش‌فرض | رفتار اجرایی در زمان اجرا |
| :--- | :--- | :--- |
| `GEMINI_API_KEY` | راز سازمانی (الزامی برای دروازه‌های هوش مصنوعی) | به‌صورت صریح به `reusable-security-gate.yml` و `reusable-ai-spec-gate.yml` ارسال می‌شود؛ در صورت نبود، `agents/redteam_agent.py` با کد خروج `1` متوقف می‌شود. |
| `GEMINI_PRIMARY_MODEL` | متغیر محیطی · پیش‌فرض `gemini-2.5-flash` | مدل اصلی جمینای که توسط `agents/redteam_agent.py` (`timeout=30s`) برای تست نفوذ آگاه از زمینه PR فراخوانی می‌شود. |
| `GEMINI_FALLBACK_MODEL` | متغیر محیطی · پیش‌فرض `gemini-2.5-pro` | مدل پشتیبان خودکار هنگام بروز `QuotaExhaustedError` (`HTTP 429`)؛ اگر سهمیه هر دو مدل پر شود، ایجنت ایشوی دوزبانه `[Security Gate]` باز/به‌روز کرده و ادغام را قفل می‌کند. |
| `GITHUB_TOKEN` | توکن داخلی رانر گیت‌هاب | مورد استفاده `gh_api()` در `agents/redteam_agent.py`، بررسی‌های حاکمیتی PR، آپلود SARIF و `reusable-semantic-release.yml`. |
| `ORG_AUDIT_TOKEN` | توکن سازمانی PAT (پشتیبان `GITHUB_TOKEN`) | مورد استفاده `daily-matrix-audit.yml` (`cron: "0 4 * * *"`) برای اسکن اجراهای CI سازمان، تلاش مجدد یک‌باره، آرشیو وضعیت و ثبت ایشوهای بازرسی. |
| `BASE_REF` / `PRIMARY_STACK` / `REPO` / `PR_NUMBER` / `PR_TITLE` | متغیرهای زمان اجرای اکشن | توسط `actions/agent-redteam/action.yml` برای تولید diff (`MAX_DIFF_CHARS`) و جمع‌آوری فایل‌های حساس زمینه (`MAX_CONTEXT_FILES`، `MAX_FILE_CHARS`) تزریق می‌شوند. |
| `configs/gate-status.json` | سیاست سراسری و کلید توقف اضطراری | وضعیت `gate_enabled`، `zero_override`، `allow_bypass`، `total_enforced_repositories` و ۹ شناسه اسکنر اجباری را تعریف می‌کند. |
| `configs/gitleaks.toml` | سیاست اسکن رازها | قوانین پیش‌فرض Gitleaks را با آشکارساز توکن ربات بله و کلید خصوصی ۶۴ کاراکتری EVM/Arbitrum به‌علاوه مسیرهای فهرست مجاز گسترش می‌دهد. |
| `configs/semgrep-custom-rules.yml` | مجموعه قوانین اختصاصی SAST | چهار قانون امنیتی متارنگ (`CWE-79`، `CWE-89`، `CWE-798`، `CWE-829`) را در `actions/scan-sast/action.yml` اعمال می‌کند. |
| `configs/trivy-policy.yaml` | سیاست وابستگی‌ها و پیکربندی زیرساخت | کد خروج `exit-code: 1` را برای آسیب‌پذیری‌ها، خطاهای پیکربندی و رازهای سطح `CRITICAL`، `HIGH` و `MEDIUM` اعمال می‌کند (`ignore-unfixed: true`). |
| `configs/nuclei-profile.yaml` | پروفایل DAST محیط Staging | پروفایل غیرمخرب Nuclei با محدودیت نرخ (`20 req/s`) که توسط `actions/dast-nuclei/action.yml` اجرا می‌شود. |

---

## ۷. حاکمیت دروازه‌های چهارگانه بدون استثنای `ci-actions@v2` و یافته‌های ممیزی فعال

معماری **دروازه‌های چهارگانه بدون استثنای ci-actions@v2** پنج خط قرمز بنیادین را در سراسر سازمان تضمین می‌کند:

1. **پین‌کردن ۴۰ کاراکتری Commit SHA:** هر اکشن شخص ثالث گیت‌هاب به هش ۴۰ کاراکتری تغییرناپذیر پین می‌شود؛ تنها `WORLD-OF-METARANG/ci-actions/*@v2` و اکشن‌های محلی `./actions/*` مستثنی هستند.
2. **پایان خط اکیداً LF:** فایل `.gitattributes` و تست‌های خودکار هرگونه کاراکتر `CRLF` را برای جلوگیری از شکست اسکریپت‌های بش لینوکسی رد می‌کنند.
3. **ارسال صریح رازها فقط:** وراثت سراسری رازها (`secrets: inherit`) در تمام ورک‌فلوها مطلقاً ممنوع است.
4. **صف‌بندی متوالی هوش مصنوعی:** جاب `ai-spec-gate` همواره `needs: [governance, security-gate]` را تعریف می‌کند تا از برخورد سهمیه مشترک جمینای جلوگیری شود.
5. **ممنوعیت مطلق دور زدن درون‌خطی اسکنرها:** درج هرگونه حاشیه‌نویسی درون‌خطی برای خاموش کردن اسکنرهای SAST، تحلیلگرهای ایستا یا اسکنرهای راز در مخازن مصرف‌کننده ممنوع است؛ استثناهای معتبر صرفاً در پوشه مرکزی `configs/` این مخزن نگهداری می‌شوند.

### ۷.۱ یافته‌های فعال ممیزی کالبدشکافی (`AUDIT-v2026.12.19-R3`)

| شناسه یافته | شدت | موقعیت در کد | مشاهده تأییدشده ممیزی |
| :--- | :---: | :--- | :--- |
| **SEC-CI-01** | **HIGH** | `actions/scan-secrets/action.yml:13-17` | بسته `gitleaks_8.21.2_linux_x64.tar.gz` را با `curl -sSL` دانلود و در `/usr/local/bin/gitleaks` نصب می‌کند بدون آنکه جمع‌کنترلی SHA-256 پین‌شده راستی‌آزمایی شود. |
| **SEC-CI-02** | **HIGH** | `configs/gitleaks.toml:20-25` | فهرست مجاز سراسری مسیرهای `^\.github/workflows/` و `^docs/` را در تمام مخازن فعال سازمان (هم‌اکنون ۴۱ مخزن با مدیریت پویا از `repo-registry.json`) مستثنی کرده و نقطه کور نشت راز در ورک‌فلوها و مستندات ایجاد می‌کند. |
| **SEC-CI-03** | **MEDIUM** | `configs/semgrep-custom-rules.yml:52` | قانون `metarang-github-actions-unpinned-external-action` به‌جای `ERROR` از شدت `WARNING` استفاده می‌کند و اجازه می‌دهد تگ‌های متغیر شخص ثالث در Semgrep مسدود نشوند. |
| **SEC-CI-04** | **MEDIUM** | `.github/workflows/metarang-core.yml:16-20` | بخش `permissions` سطح بالا دامنه‌های گسترده `write` (`contents`، `pull-requests`، `issues`، `security-events`) را به‌جای حداقل دسترسی در سطح هر جاب اعطا می‌کند. |
| **SEC-CI-05** | **LOW** | `configs/gate-status.json:4` | برطرف شد: هم‌ترازسازی پویا با `task-hub/schema/repo-registry.json` (۴۱ مخزن فعال). |

### ۷.۲ آمادگی فرامقیاس و نقشه راه اولویت‌بندی‌شده اصلاحات

بازرسی کالبدشکافی همچنین دو گلوگاه فرامقیاس (`PERF-CI-01`: دانلود مجدد و بدون کش باینری Gitleaks در هر PR؛ `PERF-CI-02`: فراخوانی هم‌گام ۳۰ ثانیه‌ای جمینای بدون عقب‌نشینی نمایی با jitter هنگام موج PR در مخازن فعال سازمان (هم‌اکنون ۴۱ مخزن با مدیریت پویا از `repo-registry.json`)) و یک شکاف پوشش آزمون (`TEST-CI-01`: صفر آزمون واحد برای ۳۳۷ خط کد `agents/redteam_agent.py` و `agents/context_collector.py`) شناسایی کرده است. اصلاح این موارد از طریق پنج تحویل‌دادنی اولویت‌بندی‌شده در `task-hub` پیگیری می‌شود:

- **P0 — `MR-CI-01-GITLEAKS-SHA256`:** پین‌کردن هش SHA-256 و اعتبارسنجی `sha256sum -c` پیش از نصب باینری Gitleaks.
- **P0 — `MR-CI-02-GITLEAKS-ALLOWLIST-TIGHTEN`:** حذف استثناهای کلی `.github/workflows/` و `docs/` از فهرست مجاز `configs/gitleaks.toml`.
- **P1 — `MR-CI-03-SEMGREP-ERROR-AND-40REPOS`:** ارتقای قانون اکشن‌های پین‌نشده Semgrep به `ERROR`، به‌روزرسانی `configs/gate-status.json` به `40` و محدودسازی دسترسی‌ها در سطح جاب.
- **P1 — `MR-CI-04-REDTEAM-UNIT-TESTS`:** افزودن تست‌های واحد قطعی pytest برای کدهای `200`/`429`/`500` جمینای، رفتار fail-closed نبود کلید و برش زمینه diff جهت ارتقای آمادگی از `81%` به بالای `95%`.
- **P2 — `MR-CI-05-SCANNER-CACHE`:** افزودن کش ابزار با کلید SHA برای باینری‌های تأییدشده Gitleaks، Semgrep و Trivy.

---

## ۸. گردش‌کار تسک‌محور `task-hub`، ثبت امتیاز XP و خزانه‌های حاکمیتی

تمامی تغییرات معماری، اصلاحات امنیتی و ارتقای ورک‌فلوها از چرخه حاکمیت تک‌نقطه‌ای پیروی می‌کنند:

1. **پذیرش تسک‌محور (Issue-First):** ثبت یا دریافت یک `Task-UID` تأییدشده در مخزن [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub). ایشوهای غیرباگ ثبت‌شده روی `ci-actions` به‌صورت خودکار توسط `reusable-issue-guard.yml` هدایت و بسته می‌شوند.
2. **احراز هویت یکپارچه تونل زمان (SSO) و امضای DCO:** ورود با `Citizen-ID` (`HM-xxxxxxx`) از طریق **احراز هویت یکپارچه تونل زمان (SSO)**، امضای تمامی کامیت‌ها با `git commit -s` (`Signed-off-by`)، رعایت Conventional Commits (`feat:`، `fix:`، `docs:`، `refactor:`) و درج `Task-UID`، `Citizen-ID` و `Closes WORLD-OF-METARANG/ci-actions#<issue>` در متن Pull Request.
3. **تحویل دوزبانه و ثبت امتیاز XP:** مستندسازی خروجی‌ها در `docs/tasks/<TASK-UID>/README.md`. عبور کامل از **دروازه‌های چهارگانه بدون استثنای ci-actions@v2** به‌صورت خودکار امتیازهای KPI تأییدشده را در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت می‌کند.

### ارجاعات متقابل خزانه‌های حاکمیتی

- **کاتالوگ ممیزی کالبدشکافی:** [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) (`catalog/devops-cybersecurity/ci-actions/FORENSIC_DOSSIER.md`)
- **اسنپ‌شات نمادهای AST و شعاع انفجار:** [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) (`snapshots/repos/ci-actions.symbols.json`)
- **توپولوژی مش و راهنمای ایجنت هوش مصنوعی:** [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) (`topology/agents-guides/ci-actions.GEMINI.md`)
- **حاکمیت تسک‌ها و دفترکل XP:** [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **مشخصات اجرایی و خزانه‌های رسانه و MCP:** [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`WORLD-OF-METARANG/metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) · [`WORLD-OF-METARANG/ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server)

---

<!-- METARANG-GOV-GRAPH:START -->
## گراف زندهٔ حاکمیت، توپولوژی میان‌مخزنی و گوگل‌شیت مرکزی

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **نقش رسمی و لایهٔ معماری:** `ci-actions` · `core` / `devsecops-automation` (`ci_profile: github-actions`) — Reusable Zero-Override DevSecOps CI/CD gates, SHA-pinned actions & quorum arbiter | موتور مرکزی CI/CD امنیتی، گیت‌های Zero-Override و شورای داوری متارنگ
- **مسیر تحویل GOV-STAGE-11:** مسیر استاندارد `PR -> main` با گیت‌های حاکمیتی (`dokploy_stage_enabled: false`)
- **مخزن‌های صفحهٔ کنترل حاکمیت:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [قانون اساسی زنده `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **تأمین‌کنندگان بالادستی:** [`assets-3d-models`](https://github.com/WORLD-OF-METARANG/assets-3d-models) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ui-ux`](https://github.com/WORLD-OF-METARANG/ui-ux)
- **مصرف‌کنندگان پایین‌دستی (همتایان `LOCKSTEP`):** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`admin-panel`](https://github.com/WORLD-OF-METARANG/admin-panel) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`ai-npc-engine`](https://github.com/WORLD-OF-METARANG/ai-npc-engine) · [`app-reactjs`](https://github.com/WORLD-OF-METARANG/app-reactjs) · [`assets-3d-models`](https://github.com/WORLD-OF-METARANG/assets-3d-models) · [`blockchain-abi`](https://github.com/WORLD-OF-METARANG/blockchain-abi) · [`contracts-citizen-levels`](https://github.com/WORLD-OF-METARANG/contracts-citizen-levels) · [`contracts-sovereign-assets`](https://github.com/WORLD-OF-METARANG/contracts-sovereign-assets) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [`core-microservices`](https://github.com/WORLD-OF-METARANG/core-microservices) · [`dao-governance`](https://github.com/WORLD-OF-METARANG/dao-governance) · [`defi-uniswap-liquidity`](https://github.com/WORLD-OF-METARANG/defi-uniswap-liquidity) · [`faqhub-api`](https://github.com/WORLD-OF-METARANG/faqhub-api) · [`faqhub-web`](https://github.com/WORLD-OF-METARANG/faqhub-web) · [`geo-maps`](https://github.com/WORLD-OF-METARANG/geo-maps) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`i18n-engine`](https://github.com/WORLD-OF-METARANG/i18n-engine) · [`map-api`](https://github.com/WORLD-OF-METARANG/map-api) · [`map-web`](https://github.com/WORLD-OF-METARANG/map-web) · [`metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) · [`multiverse-foundation`](https://github.com/WORLD-OF-METARANG/multiverse-foundation) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`security-http3-api`](https://github.com/WORLD-OF-METARANG/security-http3-api) · [`shop-3d-api`](https://github.com/WORLD-OF-METARANG/shop-3d-api) · [`shop-3d-web`](https://github.com/WORLD-OF-METARANG/shop-3d-web) · [`sso-core`](https://github.com/WORLD-OF-METARANG/sso-core) · [`sso-web`](https://github.com/WORLD-OF-METARANG/sso-web) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`token-psc`](https://github.com/WORLD-OF-METARANG/token-psc) · [`token-psd`](https://github.com/WORLD-OF-METARANG/token-psd) · [`ui-ux`](https://github.com/WORLD-OF-METARANG/ui-ux) · [`web-nextjs`](https://github.com/WORLD-OF-METARANG/web-nextjs) · [`world-3d-client`](https://github.com/WORLD-OF-METARANG/world-3d-client) · [`world-3d-server`](https://github.com/WORLD-OF-METARANG/world-3d-server)
- **الگوریتم‌های ثبت‌شدهٔ هسته (`GOV-ALGO-10`):** [`ALG-DAO-06`](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/scripts/arbitration_quorum_gate.py#L506-L755) (evaluate_arbitration_quorum) · [`ALG-MFL-10`](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/scripts/cross_repo_contract_arbiter.py#L374-L522) (evaluate_consumer_arbiters) · [رجیستری مرکزی](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **گوگل‌شیت مرکزی ۱۰ تبه (لینک‌های مستقیم عمومی با سطح Commenter):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->

</div>
