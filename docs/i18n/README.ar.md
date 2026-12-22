<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-20T20:34:06Z | 12bb871959cd -->
<div dir="rtl" lang="ar-SA" itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / ci-actions" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/ci-actions" />
  <meta itemprop="programmingLanguage" content="GitHub Actions YAML, Python 3.12, Bash, Semgrep/Trivy/Gitleaks" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="ar-SA" />

![إصدار التدقيق](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![جاهزية ٤٠ مستودعاً](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![٨ تدفقات تشغيلية](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**اللغات الرسمية (٧/٧):** [English](../../README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [简体中文](README.zh.md) · [Türkçe](README.tr.md) · [日本語](README.ja.md)

> **الدور المعماري (`devops-cybersecurity` · `REPO-003`):** محرك DevSecOps الدستوري غير القابل للتعديل من الفئة `Tier-0-Constitutional` لتشغيل التكامل المستمر دون استثناءات ووكيل الفريق الأحمر بالذكاء الاصطناعي لإدارة جميع مستودعات **عالم متارنغ (ميتافيرس الألوان)** الأربعين عبر الوسم العائم المعتمد `@v2`.
<!-- METARANG-7LANG-HEADER-END -->

# `WORLD-OF-METARANG/ci-actions` — المحرك المركزي لعمليات DevSecOps والحوكمة والتكامل المستمر (`@v2`)

---

## ١. الدور المعماري والتصنيف الحوكمي رباعي الأبعاد (4D Taxonomy)

يمثّل المستودع `WORLD-OF-METARANG/ci-actions` (`REPO-003` / المعرّف التشغيلي البديل `REPO-038` بموجب رخصة `AGPL-3.0-only`) المحرك المركزي غير القابل للتعديل لعمليات DevSecOps وحوكمة Git والتكامل المستمر الذي يفرض المعايير الهندسية الدستورية عبر جميع مستودعات **عالم متارنغ (ميتافيرس الألوان)** الأربعين مفتوحة المصدر. يتم استهلاك هذا المستودع عبر الوسم الرئيسي العائم المعتمد `@v2`، ليحل محل سكربتات CI التقليدية لكل مستودع بمنظومة حتمية من **بوابات الجودة والأمان الأربع ci-actions@v2**، مع تحقق آلي متعدد المكدسات، وحراس Pull Request خاصين بالنطاق، ووكيل اختبار اختراق للفريق الأحمر واعٍ بالسياق يعتمد على Gemini AI.

يمرّ كل طلب سحب (Pull Request) يقدّمه المساهمون البشريون الموثّقون عبر **بوابة الدخول الموحد نفق الزمن (SSO)** أو وكلاء الهندسة الذاتيون بأربع مراحل تحقق إلزامية قبل الدمج. وعند إتمام الدمج والتحقق من المواصفات، تُغذّى بيانات المساهم الموثّقة (`Citizen-ID` و`Task-UID` ونتائج KPI) مباشرةً في **سجل نقاط الخبرة XP والسيرة الدولية** المدار ضمن `WORLD-OF-METARANG/task-hub`.

| البُعد الحوكمي | القيمة الموثّقة من الشيفرة المصدرية (Ground-Truth) | مصدر الدليل |
| :--- | :--- | :--- |
| **معرّف المستودع والاسم** | `REPO-003` (المعرّف التشغيلي `REPO-038`) · `WORLD-OF-METARANG/ci-actions` | `audit-engine/catalog/index-40-repos.json` |
| **البُعد ١ — الفرع العلمي** | `devops-cybersecurity` (عمليات التطوير والأمن السيبراني) | `audit-engine/catalog/index-40-repos.json` |
| **البُعد ٢ — مستوى التنفيذ (Plane)** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | فهرس `audit-engine` و`metarang.dna.json` |
| **البُعد ٣ — فئة الحرجية (Tier)** | `Tier-0-Constitutional` (دستوري من الفئة صفر) | `audit-engine/catalog/index-40-repos.json` |
| **البُعد ٤ — إصدار التدقيق والجاهزية** | `AUDIT-v2026.12.19-R3` · درجة جاهزية التدقيق **`81%`** | التدقيق الأساسي لـ `audit-engine` |
| **بصمة التثبيت الأساسية (`main`)** | `fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708` | `git rev-parse origin/main` |
| **الرخصة وملكية الشيفرة** | `AGPL-3.0-only` · المالك العام `@hosseinqadiri` | `LICENSE` و`.github/CODEOWNERS` |
| **البصمة الهيكلية للمستودع** | **٥٦** ملفاً متتبَّعاً (`0` ثنائيات `.pyc`) · **١٤** سير عمل · **١٢** إجراءً مركّباً | مسح شجرة Git وAST لفرع `origin/main` |
| **حجم الشيفرة وسير العمل** | **3,009** سطر مصدر/سير عمل (`3,210` إجمالي أسطر الشيفرة شاملةً الاختبارات) | المسح المباشر لشجرة AST |
| **الرموز والمخرجات المفهرسة** | **٤٤** سير عمل وإجراءً مركّباً ودالة وفئة وثابتاً مفهرساً | `code-graph/snapshots/repos/ci-actions.symbols.json` |
| **حزمة الاختبارات الآلية** | **٢** ملف اختبار (`201` سطر، **٥** حالات pytest) · `python3 -m pytest -v tests/` | تشغيل التحقق المحلي CI-for-CI |
| **الأقران المقترنون بقفل ذري** | `task-hub`, `github-bale-router`, `security-http3-api`, `audit-engine`, `.github`, `code-graph` | طوبولوجيا نطاق الانفجار عبر المستودعات |

---

## ٢. البنية عبر المستودعات وتدفقات التنفيذ

نظراً لأن `ci-actions@v2` يقع في جذر مستوى التنفيذ الخاص بـ **عالم متارنغ (ميتافيرس الألوان)**، فإن أي تعديل غير متوافق في واجهة سير عمل قابل لإعادة الاستخدام أو مخرج إجراء مركّب أو ملف سياسة مركزي يؤثر آنياً على جميع المستودعات الأربعين التابعة. وترتبط ستة مستودعات مقترنة بقفل ذري بعقود صارمة مع هذا المستودع:

- **`task-hub`:** يتحقق من ربط تذاكر `METARANG-HUB-META` ومعرّفات `Task-UID` و`Citizen-ID` وإسناد نقاط KPI/XP.
- **`audit-engine`:** يفرض **بوابات الجودة والأمان الأربع ci-actions@v2** على طلبات السحب ويدقّق مستودع `ci-actions` نفسه ضمن القياس المستمر في Plane A.
- **`github-bale-router`:** يراقب حالة مفتاح الإيقاف الطارئ في `configs/gate-status.json` ويوجه تنبيهات الحوكمة إلى غرف عمليات Bale.
- **`security-http3-api`:** ينفّذ التحقق من سياسات QUIC/HTTP/3 mTLS أثناء مراجعة طلبات السحب.
- **`.github`:** يستبدل قوالب سير العمل التنظيمية القديمة بخطوط أنابيب مركزية قابلة لإعادة الاستخدام تحت `@v2`.
- **`code-graph`:** يدمج لقطات الرموز المستخرجة وفحوصات أثر نطاق الانفجار عبر المستودعات.

### ٢.١ مخطط الطوبولوجيا ونطاق الانفجار عبر المستودعات

```mermaid
flowchart TB
    subgraph Consumers["40 WORLD-OF-METARANG Repositories"]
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

### ٢.٢ تسلسل التنفيذ التشغيلي لطلبات السحب

لتفادي تصادم حصص `HTTP 429` المتزامن في واجهة Gemini API بين وكيل الفريق الأحمر (`البوابة ٣`) وبوابة التحقق الصارم من المواصفات بالذكاء الاصطناعي (`البوابة ٤`)، تفرض ملفات الاستدعاء في المستودعات المستهلكة صفّاً متسلسلاً صارماً عبر `needs: [governance, security-gate]`:

```mermaid
sequenceDiagram
    autonumber
    participant PR as Consumer PR (Any of 40 Repos)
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

### ٢.٣ لقطة التحقق من العقود (`fab0cb9a3b7c`)

| خاصية العقد المتحقّق منها | القيمة الموثّقة (Ground-Truth) |
| :--- | :--- |
| `reusable_workflows_count` / `total_workflows_count` | `11` سير عمل قابل لإعادة الاستخدام (`workflow_call`) / `14` إجمالي مسارات العمل |
| `composite_actions_count` | `12` إجراءً مركّباً (Composite Actions) |
| `third_party_sha40_pinning_pct` | `100.0%` (مفروضة بصرامة عبر اختبارات CI-for-CI) |
| `lf_line_endings_enforced` | `true` (عبر `.gitattributes` وفحص البايتات الثنائي) |
| `secrets_inherit_occurrences` | `0` (تمرير الأسرار صراحةً إلزامي بالكامل) |
| `gate_status_repo_count` مقابل `actual_org_repo_count` | `39` معلنة مقابل `40` مستودعاً نشطاً (مرصودة في `SEC-CI-05`) |

---

## ٣. تشريح قاعدة الشيفرة والجرد الكامل للمصدَّرات والوحدات

تمت فهرسة جميع **١٤ سير عمل** و**١٢ إجراءً مركّباً** و**٣ وحدات Python** و**٦ موجهات اختبار اختراق متخصصة بالذكاء الاصطناعي** و**٥ ملفات سياسات أمنية مركزية** و**٢ حزمتي اختبارات CI-for-CI** على فرع `origin/main` (`fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708`) أدناه (بإجمالي ٤٤ رمز AST وسير عمل):

### ٣.١ مسارات العمل والإجراءات المركّبة ووحدات Python (٤٤ رمزاً مفهرساً)

| مسار الملف | الأسطر (LOC) | النوع | الرموز والمصدَّرات الأساسية |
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

### ٣.٢ مكتبة الموجهات، تكوينات السياسات الأمنية ووحدات الاختبار

| المجلد / الملف | الدور والمحتوى التقني |
| :--- | :--- |
| `agents/prompts/` (٦ ملفات) | المعيار الأساسي `core_redteam.md` بالإضافة إلى ٥ موجهات متخصصة بالمكدسات: `go_pentester.md`، `laravel_pentester.md`، `nextjs_pentester.md`، `solidity_pentester.md` و`unity_csharp_pentester.md`. |
| `configs/gate-status.json` | قفل عدم التجاوز التنظيمي (`gate_enabled: true`، `zero_override: true`، `allow_bypass: false`) مع قائمة معرّفات ٩ ماسحات أمنية إلزامية. |
| `configs/gitleaks.toml` | يوسّع قواعد Gitleaks الافتراضية بكاشفات مخصصة لرموز `metarang-bale-bot-token` ومفاتيح `metarang-ethereum-private-key`. |
| `configs/semgrep-custom-rules.yml` | قواعد SAST مخصصة لاكتشاف الاستخدام غير الآمن لـ `dangerouslySetInnerHTML`، وحقن SQL عبر `fmt.Sprintf` في Go، وأسرار JWT المضمَّنة، وإجراءات GitHub غير المثبَّتة. |
| `configs/trivy-policy.yaml` | يحظر النتائج من مستويات `CRITICAL` و`HIGH` و`MEDIUM` عبر ماسحات `vuln` و`misconfig` و`secret` (`ignore-unfixed: true`، `exit-code: 1`). |
| `configs/nuclei-profile.yaml` | ملف فحص DAST آمن وغير تدميري لبيئة Staging (`critical`/`high`/`medium`، يستبعد `dos` و`intrusive` و`fuzz` و`brute-force`؛ `rate-limit: 20` و`concurrency: 10`). |
| `tests/test_workflows_and_actions.py` | حزمة تحقق CI-for-CI من ١٩١ سطراً (٤ حالات pytest لتثبيت SHA ونهايات LF وماسح Go workspace وكتل heredoc للبايثون ومسارات Next.js). |
| `tests/test_infra08_readiness_signoff.py` | اختبار جاهزية من ١٢ سطراً يتحقق من ثوابت `gate_enabled` و`zero_override` و`allow_bypass` في `configs/gate-status.json`. |

---

## ٤. عقود `workflow_call` القابلة لإعادة الاستخدام، السياسات الأمنية ومثال YAML

توفّر جميع مسارات العمل الـ ١١ القابلة لإعادة الاستخدام واجهات `workflow_call` محددة الأنواع ومثبّتة على `@v2`. تشمل العقود الرئيسية للمدخلات والمخرجات:

- **`reusable-pr-governance.yml`:** يُصدر المخرجات `is_hub_tracked` و`task_uid` و`citizen_id` و`linked_issue_number` و`linked_issue_repo` ليستهلكها `ai-spec-gate` لاحقاً.
- **`reusable-auto-ci.yml`:** يقبل المدخل الاختياري `ci_profile` (`auto`، `nextjs-isolated`، `node`، `golang`، `php-laravel`، `solidity-foundry`، `python`، `static-assets`) ويكتشف تلقائياً بيئات Node.js 22 وGo وPHP وFoundry وPython وملفات JSON/GeoJSON.
- **`reusable-security-gate.yml`:** يقبل المدخل المنطقي `enable_redteam` (الافتراضي `true`) والسر الاختياري `GEMINI_API_KEY`؛ ويجمع ست وظائف (`detect-stack`، `scan-secrets`، `scan-sast`، `scan-deps`، `stack-security`، `ai-redteam`) داخل البوابة الإلزامية `security-summary-gate`.
- **`reusable-ai-spec-gate.yml`:** يستقبل مدخلات بيانات الحوكمة (`is_hub_tracked`، `linked_issue_number`، `linked_issue_repo`، `task_uid`، `citizen_id`) مع `GEMINI_API_KEY` ويقيّم فروق PR مقابل معايير القبول في تذكرة `task-hub` المرتبطة.
- **`reusable-domain-pr-gates.yml` و`reusable-semantic-release.yml` و`reusable-issue-guard.yml` ومسارات Next.js الأربع:** توفر حراس 3D V5.0 وUI/UX، والإصدار الدلالي التلقائي على Node.js 24، وحصر التذاكر بالأخطاء البرمجية، ومسارات جودة وأداء Next.js المعزولة دون تكرار الماسحات الأمنية.

### ٤.١ ملف الاستدعاء القياسي للمستودعات المستهلكة (`.github/workflows/metarang-core.yml`)

يعتمد كل مستودع مستهلك ملف الاستدعاء الآلي (`v2.3.0`) مع تمرير صريح للأسرار وترتيب متسلسل للذكاء الاصطناعي (`needs: [governance, security-gate]`):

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

## ٥. أوامر التثبيت والتحقق واختبارات CI-for-CI الدقيقة

قبل فتح طلب سحب أو ترقية الوسم العائم `@v2`، نفّذ حزمة اختبارات CI-for-CI الحتمية محلياً على Python 3.12+:

```bash
# ١. تثبيت الاعتماديات الدنيا للاختبارات (Python 3.12+)
python3 -m pip install --upgrade pip pyyaml pytest

# ٢. تشغيل جميع حالات pytest الخمس دون كتابة ملفات bytecode
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -v tests/

# ٣. تشغيل أداة التحقق المستقلة لمسارات العمل والإجراءات المركّبة
python3 tests/test_workflows_and_actions.py
```

### مصفوفة اختبارات CI-for-CI الموثّقة (٥/٥ حالات)

1. **`test_zero_override_gate_status_locked`** (`tests/test_infra08_readiness_signoff.py`): يتحقق من أن `configs/gate-status.json` يُقفل القيم `gate_enabled=true` و`zero_override=true` و`allow_bypass=false`.
2. **`test_workflows_and_actions_integrity`** (`tests/test_workflows_and_actions.py`): يفرض صحة YAML، ونهايات الأسطر LF، وتثبيت SHA من ٤٠ محرفاً لإجراءات الطرف الثالث، وتثبيت `@v2` للاستدعاءات الداخلية، وعدم وجود `secrets: inherit`، واعتماديات الوظيفة الإلزامية `security-summary-gate`، وقيمة `exit-code: "1"` في Trivy.
3. **`test_go_scanner_workspace_modes`** (`tests/test_workflows_and_actions.py`): يتحقق من تبديل `actions/stack-go/scan-modules.py` بدقة بين وضع مساحة العمل `go.work` ووضع `GOWORK=off` لوحدات الاختبار المستقلة.
4. **`test_embedded_python_heredocs_and_expressions`** (`tests/test_workflows_and_actions.py`): يرفض صيغة Bash غير الصالحة `:-` داخل تعبيرات `${{ ... }}` ويفحص نحوياً جميع كتل heredoc للبايثون المضمّنة عبر AST.
5. **`test_nextjs_reusable_workflows`** (`tests/test_workflows_and_actions.py`): يؤكد أن جميع مسارات Next.js الأربع القابلة لإعادة الاستخدام تعرّف `workflow_call` ولا تكرّر وظائف `semgrep` أو `gitleaks` أو `osv`.

عند إنشاء إصدارات موسومة (`v2.*.*`)، يشغّل `.github/workflows/ci-and-floating-tag.yml` وظيفة `unit-tests` أولاً ولا يحرّك الوسم العائم `@v2` إلا بعد نجاح ١٠٠٪ من التحققات.

---

## ٦. مصفوفة البيئة والأسرار والتكوينات

يفرض مستودع `ci-actions` تمرير الأسرار بشكل صريح ويعتمد سلوك الإغلاق الآمن (`Fail-Closed`) عند غياب بيانات اعتماد الذكاء الاصطناعي أو نفاد حصتها. تتعامل طلبات السحب من الفوركات غير الموثوقة بسلاسة عند غياب الأسرار الاختيارية مع إبقاء ماسحات الطبقة الأولى الحتمية (`Gitleaks` و`Semgrep` و`Trivy` ومحللات المكدسات) مانعة للدمج.

| المتغير / ملف التكوين | النطاق والقيمة الافتراضية | دلالات التشغيل |
| :--- | :--- | :--- |
| `GEMINI_API_KEY` | سر تنظيمي (مطلوب لبوابات الذكاء الاصطناعي) | يُمرَّر صراحةً إلى `reusable-security-gate.yml` و`reusable-ai-spec-gate.yml`؛ يخرج `agents/redteam_agent.py` برمز `1` (إغلاق آمن) عند غيابه. |
| `GEMINI_PRIMARY_MODEL` | متغير بيئي · الافتراضي `gemini-2.5-flash` | نموذج Gemini الأساسي الذي يستدعيه `agents/redteam_agent.py` (`timeout=30s`) لاختبار الاختراق الواعي بالسياق. |
| `GEMINI_FALLBACK_MODEL` | متغير بيئي · الافتراضي `gemini-2.5-pro` | النموذج الاحتياطي التلقائي عند `QuotaExhaustedError` (`HTTP 429`)؛ عند نفاد حصة النموذجين يفتح/يحدّث الوكيل تذكرة `[Security Gate]` ثنائية اللغة ويقفل الدمج. |
| `GITHUB_TOKEN` | رمز المشغّل المدمج | يُستخدم بواسطة `gh_api()` في `agents/redteam_agent.py` وفحوصات حوكمة PR ورفع SARIF و`reusable-semantic-release.yml`. |
| `ORG_AUDIT_TOKEN` | رمز PAT تنظيمي (البديل `GITHUB_TOKEN`) | يُستخدم في `daily-matrix-audit.yml` (`cron: "0 4 * * *"`) لمسح تشغيلات CI للمؤسسة وإعادة المحاولة مرة واحدة وأرشفة الحالة وفتح تذاكر التدقيق. |
| `BASE_REF` / `PRIMARY_STACK` / `REPO` / `PR_NUMBER` / `PR_TITLE` | متغيرات وقت تشغيل الإجراء | تُحقن عبر `actions/agent-redteam/action.yml` لبناء الفروق (`MAX_DIFF_CHARS`) وجمع ملفات السياق الحساسة (`MAX_CONTEXT_FILES`، `MAX_FILE_CHARS`). |
| `configs/gate-status.json` | السياسة العالمية ومفتاح الإيقاف الطارئ | يحدّد `gate_enabled` و`zero_override` و`allow_bypass` و`total_enforced_repositories` ومعرّفات الماسحات التسعة الإلزامية. |
| `configs/gitleaks.toml` | سياسة فحص الأسرار | يوسّع قواعد Gitleaks الافتراضية بكاشفات رمز بوت Bale والمفاتيح الخاصة EVM/Arbitrum ذات الـ ٦٤ محرفاً ست عشرياً مع مسارات القائمة المسموحة. |
| `configs/semgrep-custom-rules.yml` | مجموعة قواعد SAST المخصصة | يفرض ٤ قواعد أمنية لمنظومة متارنغ (`CWE-79` و`CWE-89` و`CWE-798` و`CWE-829`) أثناء `actions/scan-sast/action.yml`. |
| `configs/trivy-policy.yaml` | سياسة الاعتماديات والبنية كشيفرة | يفرض `exit-code: 1` على ثغرات وسوء تكوين وأسرار مستويات `CRITICAL` و`HIGH` و`MEDIUM` (`ignore-unfixed: true`). |
| `configs/nuclei-profile.yaml` | ملف فحص DAST لبيئة Staging | ملف Nuclei غير تدميري ومحدود المعدل (`20 req/s`) يستهلكه `actions/dast-nuclei/action.yml`. |

---

## ٧. حوكمة بوابات الجودة والأمان الأربع وملاحظات التدقيق الجنائي النشطة

تفرض بنية **بوابات الجودة والأمان الأربع ci-actions@v2** خمسة ثوابت دستورية غير قابلة للتنازل عبر المنظمة بالكامل:

1. **تثبيت بصمة Commit SHA من ٤٠ محرفاً:** يُثبَّت كل إجراء GitHub من طرف ثالث على بصمة SHA ثابتة من ٤٠ محرفاً؛ ولا يُستثنى سوى `WORLD-OF-METARANG/ci-actions/*@v2` و`./actions/*` المحلية.
2. **نهايات أسطر LF الصارمة:** يرفض `.gitattributes` والاختبارات الآلية أي بايت `CRLF` منعاً لفشل خطوات bash المركّبة على لينكس.
3. **الأسرار الصريحة حصراً:** يُحظر تماماً وراثة الأسرار العامة (`secrets: inherit`) في جميع مسارات العمل.
4. **الصف المتسلسل للذكاء الاصطناعي:** يُصرّح `ai-spec-gate` دائماً بـ `needs: [governance, security-gate]` لحماية حصص معدل Gemini المشتركة.
5. **منع تعليقات تعطيل الماسحات داخل الشيفرة:** يُمنع استخدام أي تعليقات مضمّنة لتعطيل ماسحات SAST أو التحليل الثابت أو كاشفات الأسرار في المستودعات المستهلكة؛ وتُحفظ الاستثناءات الموثّقة حصرياً داخل مجلد `configs/` في هذا المستودع.

### ٧.١ نتائج التدقيق الجنائي النشطة (`AUDIT-v2026.12.19-R3`)

| معرّف النتيجة | الخطورة | الموقع | الملاحظة الجنائية الموثّقة |
| :--- | :---: | :--- | :--- |
| **SEC-CI-01** | **HIGH** | `actions/scan-secrets/action.yml:13-17` | ينزّل `gitleaks_8.21.2_linux_x64.tar.gz` عبر `curl -sSL` ويثبّته في `/usr/local/bin/gitleaks` دون التحقق من بصمة SHA-256 مثبَّتة للأرشيف. |
| **SEC-CI-02** | **HIGH** | `configs/gitleaks.toml:20-25` | تستثني القائمة المسموحة العامة المسارين `^\.github/workflows/` و`^docs/` في جميع المستودعات الأربعين، ما يخلق نقطة عمياء لتسرب الأسرار في ملفات YAML والتوثيق. |
| **SEC-CI-03** | **MEDIUM** | `configs/semgrep-custom-rules.yml:52` | تستخدم القاعدة `metarang-github-actions-unpinned-external-action` مستوى `severity: WARNING` بدلاً من `ERROR`، ما يسمح للوسوم القابلة للتغيير بتجاوز الفشل الصارم في Semgrep. |
| **SEC-CI-04** | **MEDIUM** | `.github/workflows/metarang-core.yml:16-20` | تمنح `permissions` العليا صلاحيات `write` واسعة (`contents` و`pull-requests` و`issues` و`security-events`) على مستوى الملف بدلاً من أقل امتياز لكل وظيفة. |
| **SEC-CI-05** | **LOW** | `configs/gate-status.json:4` | لا تزال قيمة `total_enforced_repositories` عالقة عند `39` بدلاً من `40` مستودعاً نشطاً حالياً (مع إغفال `audit-engine` ذي المعرّف `REPO-040`). |

### ٧.٢ الجاهزية فائقة النطاق وخارطة طريق المعالجة ذات الأولوية

كشف الفحص الجنائي أيضاً عن اختناقين في النطاق الفائق (`PERF-CI-01`: إعادة تنزيل ثنائي Gitleaks في كل PR دون تخزين مؤقت؛ `PERF-CI-02`: استدعاءات Gemini المتزامنة بمهلة ٣٠ ثانية دون تراجع أسي عشوائي أثناء موجات PR في ٤٠ مستودعاً) وفجوة تغطية اختبارات (`TEST-CI-01`: صفر اختبارات وحدة لـ ٣٣٧ سطراً في `agents/redteam_agent.py` و`agents/context_collector.py`). وتُتابع المعالجة عبر خمس مهام ذات أولوية في `task-hub`:

- **P0 — `MR-CI-01-GITLEAKS-SHA256`:** تثبيت بصمة SHA-256 والتحقق عبر `sha256sum -c` قبل تثبيت ثنائي Gitleaks.
- **P0 — `MR-CI-02-GITLEAKS-ALLOWLIST-TIGHTEN`:** إزالة الاستثناءات الشاملة لمساري `.github/workflows/` و`docs/` من `configs/gitleaks.toml`.
- **P1 — `MR-CI-03-SEMGREP-ERROR-AND-40REPOS`:** ترقية قاعدة Semgrep للإجراءات غير المثبّتة إلى `ERROR`، وتحديث `configs/gate-status.json` إلى `40`، وتقييد الصلاحيات على مستوى كل وظيفة.
- **P1 — `MR-CI-04-REDTEAM-UNIT-TESTS`:** إضافة اختبارات وحدة pytest حتمية لحالات Gemini `200`/`429`/`500` وسلوك الإغلاق الآمن واقتطاع السياق لرفع الجاهزية من `81%` إلى أكثر من `95%`.
- **P2 — `MR-CI-05-SCANNER-CACHE`:** إضافة تخزين مؤقت مفهرس ببصمة SHA لثنائيات Gitleaks وSemgrep وTrivy الموثّقة.

---

## ٨. سير عمل `task-hub` وإسناد نقاط XP ومراجع خزائن الحوكمة

تتبع جميع التغييرات المعمارية والمعالجات الأمنية وتحسينات مسارات العمل دورة حياة الحوكمة ذات نقطة الدخول الواحدة:

1. **الاستقبال القائم على التذاكر (Issue-First):** فتح أو استلام `Task-UID` معتمد داخل [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub). وتُغلق التذاكر غير المخصصة للأخطاء المفتوحة مباشرةً على `ci-actions` وتُوجَّه تلقائياً عبر `reusable-issue-guard.yml`.
2. **بوابة الدخول الموحد نفق الزمن (SSO) وإسناد DCO:** المصادقة بمعرّف المواطن `Citizen-ID` (`HM-xxxxxxx`) عبر **بوابة الدخول الموحد نفق الزمن (SSO)**، وتوقيع كل التزام بـ `git commit -s` (`Signed-off-by`)، والالتزام بـ Conventional Commits (`feat:`، `fix:`، `docs:`، `refactor:`)، وتصريح `Task-UID` و`Citizen-ID` و`Closes WORLD-OF-METARANG/ci-actions#<issue>` في وصف طلب السحب.
3. **التسليم ثنائي اللغة وتسجيل XP:** توثيق المخرجات ضمن `docs/tasks/<TASK-UID>/README.md`. ويؤدي اجتياز **بوابات الجودة والأمان الأربع ci-actions@v2** تلقائياً إلى تسجيل نقاط KPI الموثّقة في **سجل نقاط الخبرة XP والسيرة الدولية**.

### المراجع المتقاطعة لخزائن الحوكمة

- **فهرس التدقيق الجنائي:** [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) (`catalog/devops-cybersecurity/ci-actions/FORENSIC_DOSSIER.md`)
- **لقطة رموز AST ونطاق الانفجار:** [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) (`snapshots/repos/ci-actions.symbols.json`)
- **طوبولوجيا الشبكة ودليل وكيل الذكاء الاصطناعي:** [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) (`topology/agents-guides/ci-actions.GEMINI.md`)
- **حوكمة المهام وسجل XP:** [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **المواصفات التنفيذية وخزائن الوسائط وMCP:** [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`WORLD-OF-METARANG/metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) · [`WORLD-OF-METARANG/ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server)

---

<!-- METARANG-GOV-GRAPH:START -->
## مخطط الحوكمة الحي وطوبولوجيا المستودعات وجدول البيانات المركزي

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **الدور المعماري والطبقة:** `ci-actions` · `core` / `devsecops-automation` (`ci_profile: github-actions`) — Reusable Zero-Override DevSecOps CI/CD gates, SHA-pinned actions & quorum arbiter | موتور مرکزی CI/CD امنیتی، گیت‌های Zero-Override و شورای داوری متارنگ
- **مسار التسليم GOV-STAGE-11:** مسار قياسي محكوم بالبوابات `PR -> main` (`dokploy_stage_enabled: false`)
- **مستودعات مستوى التحكم الحوكمي:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [الدستور الحي `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **المزودون الأعلى (Upstream):** [`assets-3d-models`](https://github.com/WORLD-OF-METARANG/assets-3d-models) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ui-ux`](https://github.com/WORLD-OF-METARANG/ui-ux)
- **المستهلكون الأدنى (أقران `LOCKSTEP`):** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`admin-panel`](https://github.com/WORLD-OF-METARANG/admin-panel) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`ai-npc-engine`](https://github.com/WORLD-OF-METARANG/ai-npc-engine) · [`app-reactjs`](https://github.com/WORLD-OF-METARANG/app-reactjs) · [`assets-3d-models`](https://github.com/WORLD-OF-METARANG/assets-3d-models) · [`blockchain-abi`](https://github.com/WORLD-OF-METARANG/blockchain-abi) · [`contracts-citizen-levels`](https://github.com/WORLD-OF-METARANG/contracts-citizen-levels) · [`contracts-sovereign-assets`](https://github.com/WORLD-OF-METARANG/contracts-sovereign-assets) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [`core-microservices`](https://github.com/WORLD-OF-METARANG/core-microservices) · [`dao-governance`](https://github.com/WORLD-OF-METARANG/dao-governance) · [`defi-uniswap-liquidity`](https://github.com/WORLD-OF-METARANG/defi-uniswap-liquidity) · [`faqhub-api`](https://github.com/WORLD-OF-METARANG/faqhub-api) · [`faqhub-web`](https://github.com/WORLD-OF-METARANG/faqhub-web) · [`geo-maps`](https://github.com/WORLD-OF-METARANG/geo-maps) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`i18n-engine`](https://github.com/WORLD-OF-METARANG/i18n-engine) · [`map-api`](https://github.com/WORLD-OF-METARANG/map-api) · [`map-web`](https://github.com/WORLD-OF-METARANG/map-web) · [`metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) · [`multiverse-foundation`](https://github.com/WORLD-OF-METARANG/multiverse-foundation) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`security-http3-api`](https://github.com/WORLD-OF-METARANG/security-http3-api) · [`shop-3d-api`](https://github.com/WORLD-OF-METARANG/shop-3d-api) · [`shop-3d-web`](https://github.com/WORLD-OF-METARANG/shop-3d-web) · [`sso-core`](https://github.com/WORLD-OF-METARANG/sso-core) · [`sso-web`](https://github.com/WORLD-OF-METARANG/sso-web) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`token-psc`](https://github.com/WORLD-OF-METARANG/token-psc) · [`token-psd`](https://github.com/WORLD-OF-METARANG/token-psd) · [`ui-ux`](https://github.com/WORLD-OF-METARANG/ui-ux) · [`web-nextjs`](https://github.com/WORLD-OF-METARANG/web-nextjs) · [`world-3d-client`](https://github.com/WORLD-OF-METARANG/world-3d-client) · [`world-3d-server`](https://github.com/WORLD-OF-METARANG/world-3d-server)
- **الخوارزميات الأساسية المسجلة (`GOV-ALGO-10`):** [`ALG-DAO-06`](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/scripts/arbitration_quorum_gate.py#L506-L755) (evaluate_arbitration_quorum) · [`ALG-MFL-10`](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/scripts/cross_repo_contract_arbiter.py#L374-L522) (evaluate_consumer_arbiters) · [السجل المركزي](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **جدول Google المركزي ذو 10 علامات تبويب (روابط مباشرة للتعليق):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->

</div>
