<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-20T20:34:06Z | 12bb871959cd -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / ci-actions" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/ci-actions" />
  <meta itemprop="programmingLanguage" content="GitHub Actions YAML, Python 3.12, Bash, Semgrep/Trivy/Gitleaks" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="ru-RU" />
</div>

![Версия аудита](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![Готовность репозиториев организации](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 операционных потоков](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Официальные языки (7/7):** [English](../../README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [简体中文](README.zh.md) · [Türkçe](README.tr.md) · [日本語](README.ja.md)

> **Архитектурная роль (`devops-cybersecurity` · `REPO-003`):** Неизменяемый конституционный движок уровня `Tier-0-Constitutional` для DevSecOps, безотказного CI/CD и ИИ Red Team, оркестрирующий все активные репозитории (41 через `repo-registry.json`) **Метавселенной Метаранг** через проверенный плавающий тег `@v2`.
<!-- METARANG-7LANG-HEADER-END -->

# `WORLD-OF-METARANG/ci-actions` — Центральный движок DevSecOps, управления и CI/CD без исключений (`@v2`)

---

## 1. Архитектурная роль и 4D-таксономия управления

`WORLD-OF-METARANG/ci-actions` (`REPO-003` / операционный псевдоним `REPO-038`, лицензия `AGPL-3.0-only`) — это неизменяемый центральный движок DevSecOps, управления Git и непрерывной интеграции, обеспечивающий соблюдение конституционных инженерных стандартов во всех активных открытых репозиториях (41 через `repo-registry.json`) **Метавселенной Метаранг** (**Метавселенная Метаранг** / `WORLD-OF-METARANG`). Подключаемый через проверенный плавающий мажорный тег `@v2`, этот репозиторий заменяет разрозненные скрипты CI детерминированными конвейерами — **Четыре обязательных шлюза ci-actions@v2**, автоматической мультистековой сборкой и проверкой безопасности, доменными фильтрами Pull Request и контекстно-зависимым ИИ-агентом Red Team на базе Gemini.

Каждый Pull Request, открытый участником, прошедшим аутентификацию через **Единый вход «Туннель времени» (SSO)**, либо автономным инженерным агентом, проходит четыре обязательных этапа проверки перед слиянием. После подтверждения соответствия спецификации и слияния верифицированные метаданные контрибьютора (`Citizen-ID`, `Task-UID` и оценки KPI) напрямую записываются в **Реестр опыта XP и международного резюме** в `WORLD-OF-METARANG/task-hub`.

| Измерение управления | Подтверждённое значение из исходного кода (Ground-Truth) | Источник доказательств |
| :--- | :--- | :--- |
| **Идентификатор и имя репозитория** | `REPO-003` (операционный псевдоним `REPO-038`) · `WORLD-OF-METARANG/ci-actions` | `audit-engine/catalog/index-40-repos.json` |
| **Измерение 1 — Научная ветвь** | `devops-cybersecurity` | `audit-engine/catalog/index-40-repos.json` |
| **Измерение 2 — Плоскость исполнения** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | Каталог `audit-engine` и `metarang.dna.json` |
| **Измерение 3 — Уровень критичности** | `Tier-0-Constitutional` | `audit-engine/catalog/index-40-repos.json` |
| **Измерение 4 — Версия аудита и готовность** | `AUDIT-v2026.12.19-R3` · индекс готовности **`81%`** | Базовый аудит `audit-engine` |
| **Базовый SHA коммита (`main`)** | `fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708` | `git rev-parse origin/main` |
| **Лицензия и владение кодом** | `AGPL-3.0-only` · глобальный CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Структурный объём репозитория** | **56** отслеживаемых файлов (`0` бинарных `.pyc`) · **14** воркфлоу · **12** композитных экшенов | Сканирование дерева Git и AST ветки `origin/main` |
| **Объём исходного кода и YAML** | **3 009** строк кода/воркфлоу (`3 210` строк всего с учётом тестов) | Прямое сканирование AST репозитория |
| **Индексированные символы и экспорты** | **44** индексированных воркфлоу, композитных экшена, функции, класса и константы | `code-graph/snapshots/repos/ci-actions.symbols.json` |
| **Набор автоматических тестов** | **2** тестовых файла (`201` LOC, **5** тестов pytest) · `python3 -m pytest -v tests/` | Локальный прогон CI-for-CI |
| **Узлы атомарной блокировки** | `task-hub`, `github-bale-router`, `security-http3-api`, `audit-engine`, `.github`, `code-graph` | Межрепозиторная топология радиуса поражения |

---

## 2. Межрепозиторная архитектура и потоки выполнения

Поскольку `ci-actions@v2` находится в корне плоскости исполнения **Метавселенной Метаранг**, любое несовместимое изменение сигнатуры переиспользуемого воркфлоу, вывода композитного экшена или центрального файла политики одновременно затрагивает все активные зависимые репозитории (41 через `repo-registry.json`). Шесть узлов атомарной блокировки поддерживают жёсткую контрактную связь с этим репозиторием:

- **`task-hub`:** проверяет привязку задач `METARANG-HUB-META`, `Task-UID`, `Citizen-ID` и начисление KPI/XP.
- **`audit-engine`:** обеспечивает работу **Четырёх обязательных шлюзов ci-actions@v2** на PR и выполняет непрерывный аудит самого `ci-actions` в плоскости Plane A.
- **`github-bale-router`:** отслеживает состояние аварийного выключателя в `configs/gate-status.json` и маршрутизирует уведомления управления в операционные каналы Bale.
- **`security-http3-api`:** запускает проверку политик QUIC/HTTP/3 mTLS при каждом Pull Request.
- **`.github`:** заменяет устаревшие организационные шаблоны воркфлоу централизованными переиспользуемыми пайплайнами `@v2`.
- **`code-graph`:** интегрирует снимки экспортированных символов и проверки межрепозиторного радиуса поражения.

### 2.1 Граф межрепозиторной топологии и радиуса поражения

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

### 2.2 Операционная последовательность проверки Pull Request

Чтобы исключить одновременные коллизии квот `HTTP 429` в Gemini API между агентом ИИ Red Team (`Шлюз 3`) и строгим шлюзом проверки спецификации (`Шлюз 4`), вызывающие воркфлоу потребителей принудительно задают последовательную очередь ИИ через `needs: [governance, security-gate]`:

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

### 2.3 Снимок верификации контрактов (`fab0cb9a3b7c`)

| Верифицированное свойство контракта | Подтверждённое значение (Ground-Truth) |
| :--- | :--- |
| `reusable_workflows_count` / `total_workflows_count` | `11` переиспользуемых (`workflow_call`) / `14` всего воркфлоу |
| `composite_actions_count` | `12` композитных экшенов |
| `third_party_sha40_pinning_pct` | `100.0%` (жёстко проверяется тестами CI-for-CI) |
| `lf_line_endings_enforced` | `true` (`.gitattributes` + побайтовая проверка) |
| `secrets_inherit_occurrences` | `0` (явная передача секретов строго обязательна) |
| `gate_status_repo_count` против `actual_org_repo_count` | синхронизировано динамически через `repo-registry.json` (41 активный репозиторий) (отслеживается в `SEC-CI-05`) |

---

## 3. Анатомия кодовой базы и полный реестр экспортов

Все **14 воркфлоу**, **12 композитных экшенов**, **3 модуля Python**, **6 промпт-спецификаций ИИ-пентестера**, **5 централизованных конфигураций политик** и **2 набора тестов CI-for-CI** на ветке `origin/main` (`fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708`) приведены ниже (всего 44 индексированных символа AST и воркфлоу):

### 3.1 Воркфлоу, композитные экшены и модули Python (44 индексированных символа)

| Путь к файлу | Строк (LOC) | Тип | Основные символы / экспорты |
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

### 3.2 Библиотека промптов, политики безопасности и тестовые модули

| Каталог / файл | Назначение и техническое содержание |
| :--- | :--- |
| `agents/prompts/` (6 файлов) | Базовая методика `core_redteam.md` плюс 5 специализированных промптов по стекам: `go_pentester.md`, `laravel_pentester.md`, `nextjs_pentester.md`, `solidity_pentester.md`, `unity_csharp_pentester.md`. |
| `configs/gate-status.json` | Общеорганизационная блокировка Zero-Override (`gate_enabled: true`, `zero_override: true`, `allow_bypass: false`) и 9 обязательных идентификаторов сканеров. |
| `configs/gitleaks.toml` | Расширяет стандартные правила Gitleaks пользовательскими детекторами `metarang-bale-bot-token` и `metarang-ethereum-private-key`. |
| `configs/semgrep-custom-rules.yml` | Пользовательские правила SAST для небезопасного `dangerouslySetInnerHTML`, SQL-инъекций `fmt.Sprintf` в Go, захардкоженных JWT-секретов и незакреплённых GitHub Actions. |
| `configs/trivy-policy.yaml` | Блокирует находки уровней `CRITICAL`, `HIGH` и `MEDIUM` в сканерах `vuln`, `misconfig` и `secret` (`ignore-unfixed: true`, `exit-code: 1`). |
| `configs/nuclei-profile.yaml` | Неразрушающий DAST-профиль для staging (`critical`/`high`/`medium`, исключает `dos`, `intrusive`, `fuzz`, `brute-force`; `rate-limit: 20`, `concurrency: 10`). |
| `tests/test_workflows_and_actions.py` | Набор проверок CI-for-CI (191 LOC, 4 теста pytest): закрепление SHA, окончания LF, сканер Go workspace, встроенные Python heredoc и воркфлоу Next.js. |
| `tests/test_infra08_readiness_signoff.py` | Тест готовности (12 LOC), проверяющий инварианты `gate_enabled`, `zero_override` и `allow_bypass` в `configs/gate-status.json`. |

---

## 4. Контракты `workflow_call`, политики безопасности и шаблон вызова YAML

Все 11 переиспользуемых воркфлоу предоставляют типизированные интерфейсы `workflow_call`, закреплённые тегом `@v2`. Ключевые контракты входов и выходов:

- **`reusable-pr-governance.yml`:** экспортирует `is_hub_tracked`, `task_uid`, `citizen_id`, `linked_issue_number` и `linked_issue_repo` для последующей передачи в `ai-spec-gate`.
- **`reusable-auto-ci.yml`:** принимает опциональный параметр `ci_profile` (`auto`, `nextjs-isolated`, `node`, `golang`, `php-laravel`, `solidity-foundry`, `python`, `static-assets`) и автоматически распознаёт стеки Node.js 22, Go, PHP, Foundry, Python и ресурсы JSON/GeoJSON.
- **`reusable-security-gate.yml`:** принимает булев параметр `enable_redteam` (по умолчанию `true`) и опциональный секрет `GEMINI_API_KEY`; агрегирует 6 задач (`detect-stack`, `scan-secrets`, `scan-sast`, `scan-deps`, `stack-security`, `ai-redteam`) в обязательный шлюз `security-summary-gate`.
- **`reusable-ai-spec-gate.yml`:** принимает метаданные управления (`is_hub_tracked`, `linked_issue_number`, `linked_issue_repo`, `task_uid`, `citizen_id`) и `GEMINI_API_KEY`, оценивая diff PR на соответствие критериям приёмки связанной задачи в `task-hub`.
- **`reusable-domain-pr-gates.yml`, `reusable-semantic-release.yml`, `reusable-issue-guard.yml` и 4 воркфлоу Next.js:** реализуют специализированные проверки 3D V5.0 и UI/UX, автоматический Semantic Release на Node.js 24, защиту от не-баговых issues и изолированные конвейеры качества/Lighthouse/Rich Results для Next.js без дублирования сканеров безопасности.

### 4.1 Канонический вызывающий воркфлоу (`.github/workflows/metarang-core.yml`)

Каждый репозиторий-потребитель подключает Zero-Touch Caller (`v2.3.0`) с явной передачей секретов и последовательной очередью ИИ (`needs: [governance, security-gate]`):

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

## 5. Точные команды установки, верификации и тестов CI-for-CI

Перед созданием Pull Request или сдвигом плавающего тега `@v2` выполните детерминированный набор тестов CI-for-CI локально на Python 3.12+:

```bash
# 1. Установка минимальных зависимостей для тестов (Python 3.12+)
python3 -m pip install --upgrade pip pyyaml pytest

# 2. Запуск всех 5 тестов CI-for-CI pytest без записи байт-кода
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -v tests/

# 3. Запуск автономного валидатора воркфлоу и композитных экшенов (как в CI)
python3 tests/test_workflows_and_actions.py
```

### Подтверждённая матрица тестов CI-for-CI (5/5 кейсов)

1. **`test_zero_override_gate_status_locked`** (`tests/test_infra08_readiness_signoff.py`): проверяет, что `configs/gate-status.json` фиксирует `gate_enabled=true`, `zero_override=true` и `allow_bypass=false`.
2. **`test_workflows_and_actions_integrity`** (`tests/test_workflows_and_actions.py`): проверяет валидность YAML, окончания строк LF, 40-символьное SHA-закрепление сторонних экшенов, `@v2` для внутренних вызовов, отсутствие `secrets: inherit`, обязательные зависимости `security-summary-gate` и `exit-code: "1"` для Trivy.
3. **`test_go_scanner_workspace_modes`** (`tests/test_workflows_and_actions.py`): проверяет, что `actions/stack-go/scan-modules.py` корректно переключается между режимом `go.work` и `GOWORK=off` для изолированных тестовых модулей.
4. **`test_embedded_python_heredocs_and_expressions`** (`tests/test_workflows_and_actions.py`): отклоняет недопустимый Bash-синтаксис `:-` внутри выражений `${{ ... }}` и проверяет AST всех встроенных Python heredoc-блоков.
5. **`test_nextjs_reusable_workflows`** (`tests/test_workflows_and_actions.py`): подтверждает, что все 4 переиспользуемых воркфлоу Next.js экспортируют `workflow_call` и не дублируют задачи `semgrep`, `gitleaks` или `osv`.

При публикации тегированных релизов (`v2.*.*`) воркфлоу `.github/workflows/ci-and-floating-tag.yml` сначала выполняет `unit-tests` и перемещает плавающий тег `@v2` только при 100% прохождении всех проверок.

---

## 6. Матрица переменных окружения, секретов и конфигураций

Репозиторий `ci-actions` требует явной передачи секретов и работает по принципу безопасного отказа (`Fail-Closed`) при отсутствии ИИ-ключей или исчерпании квот. Недоверенные PR из форков корректно деградируют при отсутствии опциональных секретов, сохраняя блокирующими детерминированные сканеры первого уровня (`Gitleaks`, `Semgrep`, `Trivy` и стековые анализаторы).

| Переменная / файл конфигурации | Область действия и значение по умолчанию | Семантика во время выполнения |
| :--- | :--- | :--- |
| `GEMINI_API_KEY` | Секрет организации (обязателен для ИИ-шлюзов) | Передаётся явно в `reusable-security-gate.yml` и `reusable-ai-spec-gate.yml`; при отсутствии `agents/redteam_agent.py` завершается с кодом `1` (`Fail-Closed`). |
| `GEMINI_PRIMARY_MODEL` | Переменная окружения · по умолчанию `gemini-2.5-flash` | Основная модель Gemini, вызываемая `agents/redteam_agent.py` (`timeout=30s`) для контекстного пентеста PR. |
| `GEMINI_FALLBACK_MODEL` | Переменная окружения · по умолчанию `gemini-2.5-pro` | Резервная модель при `QuotaExhaustedError` (`HTTP 429`); при исчерпании квоты обеих моделей агент создаёт/обновляет двуязычный issue `[Security Gate]` и блокирует слияние. |
| `GITHUB_TOKEN` | Встроенный токен раннера | Используется функцией `gh_api()` в `agents/redteam_agent.py`, проверками PR Governance, загрузкой SARIF и `reusable-semantic-release.yml`. |
| `ORG_AUDIT_TOKEN` | Организационный PAT (резерв `GITHUB_TOKEN`) | Используется `daily-matrix-audit.yml` (`cron: "0 4 * * *"`) для аудита запусков CI по организации, однократного повтора упавших задач, архивации и создания issues. |
| `BASE_REF` / `PRIMARY_STACK` / `REPO` / `PR_NUMBER` / `PR_TITLE` | Переменные среды запуска экшена | Передаются из `actions/agent-redteam/action.yml` для построения diff (`MAX_DIFF_CHARS`) и сбора чувствительного контекста (`MAX_CONTEXT_FILES`, `MAX_FILE_CHARS`). |
| `configs/gate-status.json` | Глобальная политика и аварийный выключатель | Задаёт `gate_enabled`, `zero_override`, `allow_bypass`, `total_enforced_repositories` и 9 обязательных сканеров. |
| `configs/gitleaks.toml` | Политика поиска секретов | Дополняет стандартные правила Gitleaks детекторами токенов Bale-ботов и 64-hex приватных ключей EVM/Arbitrum, а также глобальным списком исключений. |
| `configs/semgrep-custom-rules.yml` | Пользовательские правила SAST | Применяет 4 правила безопасности MetaRang (`CWE-79`, `CWE-89`, `CWE-798`, `CWE-829`) в `actions/scan-sast/action.yml`. |
| `configs/trivy-policy.yaml` | Политика зависимостей и IaC | Задаёт `exit-code: 1` для находок `CRITICAL`, `HIGH` и `MEDIUM` по уязвимостям, ошибкам конфигурации и секретам (`ignore-unfixed: true`). |
| `configs/nuclei-profile.yaml` | Профиль DAST для staging | Неразрушающий профиль Nuclei с ограничением скорости (`20 req/s`) для `actions/dast-nuclei/action.yml`. |

---

## 7. Управление Четырьмя обязательными шлюзами и активные замечания аудита

Архитектура **Четырёх обязательных шлюзов ci-actions@v2** закрепляет пять конституционных инвариантов по всей организации:

1. **Закрепление по 40-символьному Commit SHA:** каждый сторонний GitHub Action фиксируется по неизменяемому 40-символьному hex SHA; исключение составляют лишь `WORLD-OF-METARANG/ci-actions/*@v2` и локальные `./actions/*`.
2. **Строго окончания строк LF:** `.gitattributes` и автотесты блокируют `CRLF` для предотвращения сбоев Linux bash-шагов.
3. **Только явная передача секретов:** глобальное наследование (`secrets: inherit`) полностью запрещено во всех воркфлоу.
4. **Последовательная очередь ИИ:** `ai-spec-gate` всегда указывает `needs: [governance, security-gate]` для защиты общих квот Gemini API.
5. **Запрет встроенных обходов сканеров:** встроенные аннотации подавления SAST, статического анализа или сканеров секретов запрещены в репозиториях-потребителях; проверенные исключения хранятся исключительно в каталоге `configs/` этого репозитория.

### 7.1 Активные результаты технического аудита (`AUDIT-v2026.12.19-R3`)

| ID находки | Критичность | Расположение | Подтверждённое аудиторское наблюдение |
| :--- | :---: | :--- | :--- |
| **SEC-CI-01** | **HIGH** | `actions/scan-secrets/action.yml:13-17` | Загружает `gitleaks_8.21.2_linux_x64.tar.gz` через `curl -sSL` в `/usr/local/bin/gitleaks` без проверки закреплённой контрольной суммы SHA-256 архива. |
| **SEC-CI-02** | **HIGH** | `configs/gitleaks.toml:20-25` | Глобальный список исключений пропускает `^\.github/workflows/` и `^docs/` во всех активных репозиториях (41 через `repo-registry.json`), создавая слепую зону для утечки секретов в YAML и документации. |
| **SEC-CI-03** | **MEDIUM** | `configs/semgrep-custom-rules.yml:52` | Правило `metarang-github-actions-unpinned-external-action` использует `severity: WARNING` вместо `ERROR`, позволяя изменяемым сторонним тегам не блокировать Semgrep. |
| **SEC-CI-04** | **MEDIUM** | `.github/workflows/metarang-core.yml:16-20` | Раздел `permissions` верхнего уровня выдаёт широкие права `write` (`contents`, `pull-requests`, `issues`, `security-events`) глобально вместо принципа минимальных привилегий на уровне каждой задачи. |
| **SEC-CI-05** | **LOW** | `configs/gate-status.json:4` | Решено: динамическая синхронизация с `task-hub/schema/repo-registry.json` (41 активный репозиторий). |

### 7.2 Гипермасштабная готовность и приоритетная дорожная карта исправлений

Аудит также выявил два узких места гипермасштабирования (`PERF-CI-01`: повторная загрузка бинарника Gitleaks на каждом PR без кеширования; `PERF-CI-02`: синхронные 30-секундные вызовы Gemini без экспоненциального отката с джиттером при массовых волнах PR) и пробел в покрытии тестами (`TEST-CI-01`: 0 модульных тестов для 337 строк в `agents/redteam_agent.py` и `agents/context_collector.py`). Устранение ведётся через пять приоритетных задач в `task-hub`:

- **P0 — `MR-CI-01-GITLEAKS-SHA256`:** закрепить контрольную сумму SHA-256 и проверять `sha256sum -c` перед установкой Gitleaks.
- **P0 — `MR-CI-02-GITLEAKS-ALLOWLIST-TIGHTEN`:** удалить широкие исключения `.github/workflows/` и `docs/` из `configs/gitleaks.toml`.
- **P1 — `MR-CI-03-SEMGREP-ERROR-AND-40REPOS`:** повысить строгость правила Semgrep до `ERROR`, обновить `configs/gate-status.json` до `40` и сузить права на уровень задач.
- **P1 — `MR-CI-04-REDTEAM-UNIT-TESTS`:** добавить детерминированные юнит-тесты pytest для ответов Gemini `200`/`429`/`500`, режима `Fail-Closed` и усечения контекста, подняв готовность с `81%` до `95%+`.
- **P2 — `MR-CI-05-SCANNER-CACHE`:** внедрить кеширование проверенных бинарников Gitleaks, Semgrep и Trivy с ключами по SHA.

---

## 8. Процесс Issue-First в `task-hub`, начисление XP и хранилища управления

Все архитектурные изменения, исправления безопасности и обновления воркфлоу проходят единый цикл управления:

1. **Приём через `task-hub` (Issue-First):** создайте или возьмите одобренный `Task-UID` в [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub). Задачи без метки бага, открытые напрямую в `ci-actions`, автоматически перенаправляются воркфлоу `reusable-issue-guard.yml`.
2. **Единый вход «Туннель времени» (SSO) и подпись DCO:** пройдите аутентификацию с `Citizen-ID` (`HM-xxxxxxx`) через **Единый вход «Туннель времени» (SSO)**, подписывайте каждый коммит `git commit -s` (`Signed-off-by`), используйте Conventional Commits (`feat:`, `fix:`, `docs:`, `refactor:`) и указывайте `Task-UID`, `Citizen-ID` и `Closes WORLD-OF-METARANG/ci-actions#<issue>` в описании PR.
3. **Двуязычная передача задачи и запись XP:** документируйте результаты в `docs/tasks/<TASK-UID>/README.md`. Успешное прохождение **Четырёх обязательных шлюзов ci-actions@v2** автоматически фиксирует подтверждённые баллы KPI в **Реестре опыта XP и международного резюме**.

### Перекрёстные ссылки на хранилища управления

- **Каталог технического аудита:** [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) (`catalog/devops-cybersecurity/ci-actions/FORENSIC_DOSSIER.md`)
- **Снимок AST-символов и радиуса поражения:** [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) (`snapshots/repos/ci-actions.symbols.json`)
- **Топология сети и руководство ИИ-агента:** [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) (`topology/agents-guides/ci-actions.GEMINI.md`)
- **Управление задачами и реестр XP:** [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **Исполнительные спецификации, медиа и MCP:** [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`WORLD-OF-METARANG/metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) · [`WORLD-OF-METARANG/ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server)

---

<!-- METARANG-GOV-GRAPH:START -->
## Живой граф управления, межрепозиторной топологии и Master Sheet

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **Каноническая роль и слой:** `ci-actions` · `core` / `devsecops-automation` (`ci_profile: github-actions`) — Reusable Zero-Override DevSecOps CI/CD gates, SHA-pinned actions & quorum arbiter | موتور مرکزی CI/CD امنیتی، گیت‌های Zero-Override و شورای داوری متارنگ
- **Маршрут доставки GOV-STAGE-11:** Стандартный защищённый `PR -> main` (`dokploy_stage_enabled: false`)
- **Репозитории плоскости управления:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [Живая Конституция `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **Поставщики вверх по потоку (Upstream):** [`assets-3d-models`](https://github.com/WORLD-OF-METARANG/assets-3d-models) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ui-ux`](https://github.com/WORLD-OF-METARANG/ui-ux)
- **Потребители вниз по потоку (`LOCKSTEP`):** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`admin-panel`](https://github.com/WORLD-OF-METARANG/admin-panel) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`ai-npc-engine`](https://github.com/WORLD-OF-METARANG/ai-npc-engine) · [`app-reactjs`](https://github.com/WORLD-OF-METARANG/app-reactjs) · [`assets-3d-models`](https://github.com/WORLD-OF-METARANG/assets-3d-models) · [`blockchain-abi`](https://github.com/WORLD-OF-METARANG/blockchain-abi) · [`contracts-citizen-levels`](https://github.com/WORLD-OF-METARANG/contracts-citizen-levels) · [`contracts-sovereign-assets`](https://github.com/WORLD-OF-METARANG/contracts-sovereign-assets) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [`core-microservices`](https://github.com/WORLD-OF-METARANG/core-microservices) · [`dao-governance`](https://github.com/WORLD-OF-METARANG/dao-governance) · [`defi-uniswap-liquidity`](https://github.com/WORLD-OF-METARANG/defi-uniswap-liquidity) · [`faqhub-api`](https://github.com/WORLD-OF-METARANG/faqhub-api) · [`faqhub-web`](https://github.com/WORLD-OF-METARANG/faqhub-web) · [`geo-maps`](https://github.com/WORLD-OF-METARANG/geo-maps) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`i18n-engine`](https://github.com/WORLD-OF-METARANG/i18n-engine) · [`map-api`](https://github.com/WORLD-OF-METARANG/map-api) · [`map-web`](https://github.com/WORLD-OF-METARANG/map-web) · [`metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) · [`multiverse-foundation`](https://github.com/WORLD-OF-METARANG/multiverse-foundation) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`security-http3-api`](https://github.com/WORLD-OF-METARANG/security-http3-api) · [`shop-3d-api`](https://github.com/WORLD-OF-METARANG/shop-3d-api) · [`shop-3d-web`](https://github.com/WORLD-OF-METARANG/shop-3d-web) · [`sso-core`](https://github.com/WORLD-OF-METARANG/sso-core) · [`sso-web`](https://github.com/WORLD-OF-METARANG/sso-web) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`token-psc`](https://github.com/WORLD-OF-METARANG/token-psc) · [`token-psd`](https://github.com/WORLD-OF-METARANG/token-psd) · [`ui-ux`](https://github.com/WORLD-OF-METARANG/ui-ux) · [`web-nextjs`](https://github.com/WORLD-OF-METARANG/web-nextjs) · [`world-3d-client`](https://github.com/WORLD-OF-METARANG/world-3d-client) · [`world-3d-server`](https://github.com/WORLD-OF-METARANG/world-3d-server)
- **Каталогизированные алгоритмы ядра (`GOV-ALGO-10`):** [`ALG-DAO-06`](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/scripts/arbitration_quorum_gate.py#L506-L755) (evaluate_arbitration_quorum) · [`ALG-MFL-10`](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/scripts/cross_repo_contract_arbiter.py#L374-L522) (evaluate_consumer_arbiters) · [Центральный реестр](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **Единая таблица Master Google Sheet (10 вкладок, публичные ссылки):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
