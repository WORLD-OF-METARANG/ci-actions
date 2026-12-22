<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-20T20:34:06Z | 12bb871959cd -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / ci-actions" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/ci-actions" />
  <meta itemprop="programmingLanguage" content="GitHub Actions YAML, Python 3.12, Bash, Semgrep/Trivy/Gitleaks" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="zh-CN" />
</div>

![审计版本](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![组织仓库就绪度](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8条运行流](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**官方语言 (7/7):** [English](../../README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [简体中文](README.zh.md) · [Türkçe](README.tr.md) · [日本語](README.ja.md)

> **架构角色 (`devops-cybersecurity` · `REPO-003`):** 不可变的 `Tier-0-Constitutional` 级核心 DevSecOps、零妥协 CI/CD 与 AI 红队治理引擎，通过经验证的浮动主标签 `@v2` 统一编排 **Metarang 国际开源元宇宙** 全部活跃仓库（当前 41 个，由 `repo-registry.json` 动态管理）。
<!-- METARANG-7LANG-HEADER-END -->

# `WORLD-OF-METARANG/ci-actions` — 核心 DevSecOps、代码治理与零妥协 CI/CD 引擎 (`@v2`)

---

## 1. 架构角色与四维治理分类法 (4D Taxonomy)

`WORLD-OF-METARANG/ci-actions`（`REPO-003` / 运营别名 `REPO-038`，遵循 `AGPL-3.0-only` 许可证）是 **Metarang 国际开源元宇宙** 全部活跃开源仓库（当前 41 个，由 `repo-registry.json` 动态管理）的不可变核心 DevSecOps、Git 治理与持续集成引擎。通过经验证的浮动主标签 `@v2` 接入，本仓库以确定性的 **ci-actions@v2 四重零妥协质量门禁**、多技术栈自动构建与安全扫描、领域专属 Pull Request 护栏以及基于 Gemini AI 的上下文感知红队渗透代理，全面替代传统的单仓库分散式 CI 脚本。

无论是由通过 **时间隧道统一身份认证 (Time-Tunnel SSO)** 登录的人类贡献者提交，还是由自治工程代理发起的每一个 Pull Request，在合并前都必须通过四个强制校验阶段。通过规范验收并合并后，经过验证的贡献者元数据（`Citizen-ID`、`Task-UID` 与 KPI 评分）将自动写入 `WORLD-OF-METARANG/task-hub` 维护的 **XP 贡献积分账本与国际工程履历**。

| 治理维度 | 源码实证基准值 (Ground-Truth) | 证据来源 |
| :--- | :--- | :--- |
| **仓库 ID 与全称** | `REPO-003`（运营别名 `REPO-038`）· `WORLD-OF-METARANG/ci-actions` | `audit-engine/catalog/index-40-repos.json` |
| **维度 1 — 学科分支** | `devops-cybersecurity`（DevOps 与网络安全） | `audit-engine/catalog/index-40-repos.json` |
| **维度 2 — 执行平面 (Plane)** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `audit-engine` 目录与 `metarang.dna.json` |
| **维度 3 — 关键等级 (Tier)** | `Tier-0-Constitutional`（宪法级零层核心） | `audit-engine/catalog/index-40-repos.json` |
| **维度 4 — 审计版本与就绪度** | `AUDIT-v2026.12.19-R3` · 审计就绪评分 **`81%`** | `audit-engine` 基准审计 |
| **基准提交 SHA (`main`)** | `fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708` | `git rev-parse origin/main` |
| **许可证与代码所有权** | `AGPL-3.0-only` · 全局 CODEOWNER `@hosseinqadiri` | `LICENSE`、`.github/CODEOWNERS` |
| **仓库结构规模** | **56** 个受控文件（`0` 个 `.pyc` 二进制）· **14** 个工作流 · **12** 个复合 Action | `origin/main` AST 与 Git 树扫描 |
| **源码与工作流代码量** | **3,009** 行源码/工作流 LOC（含测试总计 `3,210` 行代码 LOC） | 仓库直接 AST 扫描 |
| **已索引符号与导出项** | **44** 个已索引工作流、复合 Action、函数、类与常量 | `code-graph/snapshots/repos/ci-actions.symbols.json` |
| **自动化测试套件** | **2** 个测试文件（`201` LOC，**5** 个 pytest 用例）· `python3 -m pytest -v tests/` | 本地 CI-for-CI 验证运行 |
| **原子锁对等仓库** | `task-hub`, `github-bale-router`, `security-http3-api`, `audit-engine`, `.github`, `code-graph` | 跨仓库爆炸半径拓扑 |

---

## 2. 跨仓库架构与运行流

由于 `ci-actions@v2` 位于 **Metarang 国际开源元宇宙** 执行平面的根节点，任何对可复用工作流签名、复合 Action 输出或集中安全策略文件的破坏性变更都会同步影响全部活跃下游仓库（当前 41 个，由 `repo-registry.json` 动态管理）。以下六个原子锁对等仓库与本仓库保持严格契约耦合：

- **`task-hub`：** 校验 `METARANG-HUB-META` 议题关联、`Task-UID`、`Citizen-ID` 以及 XP/KPI 归因。
- **`audit-engine`：** 在 PR 阶段强制执行 **ci-actions@v2 四重零妥协质量门禁**，并在 Plane A 持续遥测中反向审计 `ci-actions` 自身。
- **`github-bale-router`：** 监听 `configs/gate-status.json` 紧急熔断开关状态，并将治理告警路由至 Bale 运维群组。
- **`security-http3-api`：** 在 PR 期间执行 QUIC/HTTP/3 mTLS 传输策略校验。
- **`.github`：** 以集中化 `@v2` 可复用流水线全面替代旧版组织级工作流模板。
- **`code-graph`：** 集成导出符号快照与跨仓库爆炸半径影响评估。

### 2.1 跨仓库拓扑与爆炸半径架构图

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

### 2.2 Pull Request 运维执行时序图

为避免 AI 红队代理（`Gate 3`）与 AI 规范硬门禁（`Gate 4`）并发触发 Gemini API `HTTP 429` 配额冲突，所有消费端调用方均通过 `needs: [governance, security-gate]` 强制实行串行 AI 排队机制：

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

### 2.3 契约核验快照 (`fab0cb9a3b7c`)

| 已验证契约属性 | 实证基准值 (Ground-Truth) |
| :--- | :--- |
| `reusable_workflows_count` / `total_workflows_count` | `11` 个可复用工作流 (`workflow_call`) / 共 `14` 个工作流 |
| `composite_actions_count` | `12` 个复合 Action |
| `third_party_sha40_pinning_pct` | `100.0%`（由 CI-for-CI 测试强制校验） |
| `lf_line_endings_enforced` | `true`（`.gitattributes` 与二进制字节校验双重保障） |
| `secrets_inherit_occurrences` | `0`（强制显式传递密钥） |
| `gate_status_repo_count` 对比 `actual_org_repo_count` | 已通过 `repo-registry.json` 动态对齐（当前 41 个活跃仓库）（已登记为 `SEC-CI-05`） |

---

## 3. 代码库解剖与完整导出清单

以下完整索引了 `origin/main`（`fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708`）上的全部 **14 个工作流**、**12 个复合 Action**、**3 个 Python 模块**、**6 份 AI 渗透提示词规范**、**5 个集中策略配置**及 **2 个 CI-for-CI 测试套件**（总计 44 个 AST/工作流符号）：

### 3.1 工作流、复合 Action 与 Python 模块（44 个索引符号）

| 文件路径 | 行数 (LOC) | 类型 | 核心符号 / 导出项 |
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

### 3.2 提示词库、安全策略配置与测试模块

| 目录 / 文件 | 职责与技术内容 |
| :--- | :--- |
| `agents/prompts/`（6 个文件） | 基准规范 `core_redteam.md` 外加 5 份技术栈专精渗透提示词：`go_pentester.md`、`laravel_pentester.md`、`nextjs_pentester.md`、`solidity_pentester.md`、`unity_csharp_pentester.md`。 |
| `configs/gate-status.json` | 组织级零妥协状态锁（`gate_enabled: true`、`zero_override: true`、`allow_bypass: false`）与 9 个强制扫描器标识。 |
| `configs/gitleaks.toml` | 在默认 Gitleaks 规则基础上扩展 `metarang-bale-bot-token` 与 `metarang-ethereum-private-key` 检测规则。 |
| `configs/semgrep-custom-rules.yml` | 自定义 SAST 规则，检测不安全 `dangerouslySetInnerHTML`、Go `fmt.Sprintf` SQL 注入、硬编码 JWT 密钥及未固定版本的 GitHub Actions。 |
| `configs/trivy-policy.yaml` | 对 `vuln`、`misconfig` 与 `secret` 扫描器的 `CRITICAL`、`HIGH`、`MEDIUM` 级问题执行阻断（`ignore-unfixed: true`，`exit-code: 1`）。 |
| `configs/nuclei-profile.yaml` | 预发环境非破坏性 DAST 配置（`critical`/`high`/`medium`，排除 `dos`、`intrusive`、`fuzz`、`brute-force`；`rate-limit: 20`，`concurrency: 10`）。 |
| `tests/test_workflows_and_actions.py` | 191 行 CI-for-CI 验证套件（4 个 pytest 用例），覆盖 SHA 固定、LF 换行符、Go 工作区扫描、嵌入式 Python heredoc 及 Next.js 工作流。 |
| `tests/test_infra08_readiness_signoff.py` | 12 行就绪锁测试，断言 `configs/gate-status.json` 中的 `gate_enabled`、`zero_override` 与 `allow_bypass` 不变量。 |

---

## 4. 可复用 `workflow_call` 契约、安全策略与调用方 YAML 示例

全部 11 个可复用工作流均通过 `@v2` 提供强类型 `workflow_call` 接口。核心输入/输出契约如下：

- **`reusable-pr-governance.yml`：** 输出 `is_hub_tracked`、`task_uid`、`citizen_id`、`linked_issue_number` 与 `linked_issue_repo` 供下游 `ai-spec-gate` 消费。
- **`reusable-auto-ci.yml`：** 接收可选参数 `ci_profile`（`auto`、`nextjs-isolated`、`node`、`golang`、`php-laravel`、`solidity-foundry`、`python`、`static-assets`），自动探测 Node.js 22、Go、PHP、Foundry、Python 与 JSON/GeoJSON 资产。
- **`reusable-security-gate.yml`：** 接收布尔值 `enable_redteam`（默认 `true`）与可选密钥 `GEMINI_API_KEY`，并将 6 个作业（`detect-stack`、`scan-secrets`、`scan-sast`、`scan-deps`、`stack-security`、`ai-redteam`）汇聚至强制汇总门禁 `security-summary-gate`。
- **`reusable-ai-spec-gate.yml`：** 接收治理元数据（`is_hub_tracked`、`linked_issue_number`、`linked_issue_repo`、`task_uid`、`citizen_id`）及 `GEMINI_API_KEY`，逐项比对 PR Diff 与关联 `task-hub` 议题的验收标准。
- **`reusable-domain-pr-gates.yml`、`reusable-semantic-release.yml`、`reusable-issue-guard.yml` 与 4 个 Next.js 工作流：** 提供 3D V5.0/UI-UX 专属门禁、基于 Node.js 24 的自动语义化发布、仅限 Bug 议题守卫，以及不重复安全扫描器的独立 Next.js 质量/Lighthouse/Rich Results 流水线。

### 4.1 标准消费端调用文件 (`.github/workflows/metarang-core.yml`)

每个消费仓库均接入零配置调用模板（`v2.3.0`），显式传递密钥并强制串行 AI 队列（`needs: [governance, security-gate]`）：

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

## 5. 精确安装、验证与 CI-for-CI 测试命令

在提交 Pull Request 或移动浮动发布标签 `@v2` 之前，请先在 Python 3.12+ 环境下本地执行确定性 CI-for-CI 测试套件：

```bash
# 1. 安装最小测试依赖 (Python 3.12+)
python3 -m pip install --upgrade pip pyyaml pytest

# 2. 不生成字节码运行全部 5 个 CI-for-CI pytest 测试用例
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -v tests/

# 3. 运行与 CI 环境一致的独立工作流与复合 Action 验证器
python3 tests/test_workflows_and_actions.py
```

### 已验证的 CI-for-CI 测试矩阵（5/5 用例）

1. **`test_zero_override_gate_status_locked`** (`tests/test_infra08_readiness_signoff.py`)：验证 `configs/gate-status.json` 锁定了 `gate_enabled=true`、`zero_override=true` 与 `allow_bypass=false`。
2. **`test_workflows_and_actions_integrity`** (`tests/test_workflows_and_actions.py`)：强制校验 YAML 语法、LF 换行符、第三方 Action 40 位 SHA 固定、内部调用 `@v2`、零 `secrets: inherit`、`security-summary-gate` 必填依赖项以及 Trivy `exit-code: "1"`。
3. **`test_go_scanner_workspace_modes`** (`tests/test_workflows_and_actions.py`)：验证 `actions/stack-go/scan-modules.py` 在 `go.work` 工作区模式与独立测试模块 `GOWORK=off` 模式之间正确切换。
4. **`test_embedded_python_heredocs_and_expressions`** (`tests/test_workflows_and_actions.py`)：拦截 `${{ ... }}` GitHub 表达式中的非法 Bash `:-` 语法，并对全部工作流与 Action 中内嵌的 Python heredoc 执行 AST 语法解析。
5. **`test_nextjs_reusable_workflows`** (`tests/test_workflows_and_actions.py`)：确认全部 4 个 Next.js 可复用工作流均声明 `workflow_call`，且未重复定义 `semgrep`、`gitleaks` 或 `osv` 安全作业。

发布版本标签（`v2.*.*`）时，`.github/workflows/ci-and-floating-tag.yml` 会优先运行 `unit-tests`，仅在 100% 断言通过后才会推进浮动标签 `@v2`。

---

## 6. 环境变量、密钥与策略配置矩阵

`ci-actions` 强制采用显式密钥传递机制，在缺少必需 AI 凭据或配额耗尽时执行安全关闭（`Fail-Closed`）。来自不受信任 Fork 的 PR 在缺少可选密钥时会平稳降级，同时保持确定性第一层扫描器（`Gitleaks`、`Semgrep`、`Trivy` 及技术栈分析器）继续阻断合并。

| 变量 / 配置文件 | 作用域与默认值 | 运行时语义 |
| :--- | :--- | :--- |
| `GEMINI_API_KEY` | 组织级密钥（AI 门禁必填） | 显式传递给 `reusable-security-gate.yml` 与 `reusable-ai-spec-gate.yml`；缺失时 `agents/redteam_agent.py` 以退出码 `1` 终止（`Fail-Closed`）。 |
| `GEMINI_PRIMARY_MODEL` | 环境变量 · 默认 `gemini-2.5-flash` | `agents/redteam_agent.py`（`timeout=30s`）调用的主 Gemini 模型，用于上下文感知 PR 渗透审计。 |
| `GEMINI_FALLBACK_MODEL` | 环境变量 · 默认 `gemini-2.5-pro` | 发生 `QuotaExhaustedError`（`HTTP 429`）时自动切换的备用模型；若双模型配额均耗尽，代理将创建/更新双语 `[Security Gate]` 议题并锁定合并。 |
| `GITHUB_TOKEN` | 内置 Runner 令牌 | 供 `agents/redteam_agent.py` 中的 `gh_api()`、PR 治理检查、SARIF 上传及 `reusable-semantic-release.yml` 使用。 |
| `ORG_AUDIT_TOKEN` | 组织级 PAT（回退 `GITHUB_TOKEN`） | 供 `daily-matrix-audit.yml`（`cron: "0 4 * * *"`）扫描全组织 CI 运行、自动重试一次失败作业、归档状态并自动开单。 |
| `BASE_REF` / `PRIMARY_STACK` / `REPO` / `PR_NUMBER` / `PR_TITLE` | Action 运行时环境变量 | 由 `actions/agent-redteam/action.yml` 注入，用于构建 Diff（`MAX_DIFF_CHARS`）与收集安全敏感上下文（`MAX_CONTEXT_FILES`、`MAX_FILE_CHARS`）。 |
| `configs/gate-status.json` | 全局策略与熔断开关 | 定义 `gate_enabled`、`zero_override`、`allow_bypass`、`total_enforced_repositories` 及 9 个强制扫描器标识。 |
| `configs/gitleaks.toml` | 密钥扫描策略 | 在默认 Gitleaks 规则外新增 Bale 机器人令牌与 64 位十六进制 EVM/Arbitrum 私钥检测规则及全局白名单路径。 |
| `configs/semgrep-custom-rules.yml` | 自定义 SAST 规则集 | 在 `actions/scan-sast/action.yml` 执行期间强制校验 4 条 MetaRang 安全规则（`CWE-79`、`CWE-89`、`CWE-798`、`CWE-829`）。 |
| `configs/trivy-policy.yaml` | 依赖与基础设施即代码策略 | 针对 `CRITICAL`、`HIGH`、`MEDIUM` 级漏洞、配置错误与密钥泄露强制返回 `exit-code: 1`（`ignore-unfixed: true`）。 |
| `configs/nuclei-profile.yaml` | 预发环境 DAST 配置 | 由 `actions/dast-nuclei/action.yml` 使用的限速（`20 req/s`）非破坏性 Nuclei 扫描配置。 |

---

## 7. `ci-actions@v2` 四重零妥协治理与活跃取证审计说明

**ci-actions@v2 四重零妥协质量门禁** 在全组织范围内强制维护五条不可逾越的宪法级红线：

1. **40 位 Commit SHA 固定：** 所有第三方 GitHub Action 必须锁定至不可变的 40 位十六进制提交 SHA；仅 `WORLD-OF-METARANG/ci-actions/*@v2` 与本地 `./actions/*` 例外。
2. **严格 LF 换行符：** `.gitattributes` 与自动化测试拒绝任何 `CRLF` 字节，防止 Linux 复合 Bash 步骤失效。
3. **仅允许显式密钥传递：** 全面禁止在任何工作流中使用全局密钥继承（`secrets: inherit`）。
4. **串行 AI 排队调度：** `ai-spec-gate` 始终声明 `needs: [governance, security-gate]`，保护共享 Gemini 配额不发生并发碰撞。
5. **禁止行内扫描豁免注释：** 消费仓库严禁使用任何行内 SAST、静态分析或密钥扫描豁免标记；所有经审定的策略例外仅集中存放于本仓库的 `configs/` 目录中。

### 7.1 活跃取证审计发现 (`AUDIT-v2026.12.19-R3`)

| 问题编号 | 严重级别 | 代码位置 | 已验证取证结论 |
| :--- | :---: | :--- | :--- |
| **SEC-CI-01** | **HIGH** | `actions/scan-secrets/action.yml:13-17` | 通过 `curl -sSL` 下载 `gitleaks_8.21.2_linux_x64.tar.gz` 并直接安装至 `/usr/local/bin/gitleaks`，未校验固定的 SHA-256 压缩包摘要。 |
| **SEC-CI-02** | **HIGH** | `configs/gitleaks.toml:20-25` | 全局白名单豁免了全部活跃仓库（当前 41 个，由 `repo-registry.json` 动态管理）的 `^\.github/workflows/` 与 `^docs/` 目录，导致工作流 YAML 与文档中的密钥泄露形成盲区。 |
| **SEC-CI-03** | **MEDIUM** | `configs/semgrep-custom-rules.yml:52` | 规则 `metarang-github-actions-unpinned-external-action` 使用 `severity: WARNING` 而非 `ERROR`，使未固定版本的可变第三方标签未能硬阻断 Semgrep。 |
| **SEC-CI-04** | **MEDIUM** | `.github/workflows/metarang-core.yml:16-20` | 顶层 `permissions` 全局授予了过宽的 `write` 权限（`contents`、`pull-requests`、`issues`、`security-events`），未按最小权限下沉至各作业级。 |
| **SEC-CI-05** | **LOW** | `configs/gate-status.json:4` | 已修复：与 `task-hub/schema/repo-registry.json` 动态对齐（当前 41 个活跃仓库）。 |

### 7.2 超大规模就绪度与优先级修复路线图

取证审查同时识别出两项超大规模瓶颈（`PERF-CI-01`：每次 PR 均重复下载 Gitleaks 二进制而未启用缓存；`PERF-CI-02`：30 秒同步 Gemini 调用在 多仓库并发 PR 洪峰下缺乏带抖动的指数退避）以及一项测试缺口（`TEST-CI-01`：`agents/redteam_agent.py` 与 `agents/context_collector.py` 共 337 行代码尚无单元测试）。修复工作通过 `task-hub` 中五项优先级任务推进：

- **P0 — `MR-CI-01-GITLEAKS-SHA256`：** 固定期望 SHA-256 摘要并在安装 Gitleaks 前执行 `sha256sum -c` 校验。
- **P0 — `MR-CI-02-GITLEAKS-ALLOWLIST-TIGHTEN`：** 移除 `configs/gitleaks.toml` 中对 `.github/workflows/` 与 `docs/` 的全局路径豁免。
- **P1 — `MR-CI-03-SEMGREP-ERROR-AND-40REPOS`：** 将未固定 Action 的 Semgrep 规则升级为 `ERROR`，将 `configs/gate-status.json` 更新至 `40`，并收紧作业级权限。
- **P1 — `MR-CI-04-REDTEAM-UNIT-TESTS`：** 为 Gemini `200`/`429`/`500` 响应、缺失密钥 `Fail-Closed` 及 Diff 截断补充确定性 pytest 单元测试，将审计就绪度从 `81%` 提升至 `95%+`。
- **P2 — `MR-CI-05-SCANNER-CACHE`：** 为经验证的 Gitleaks、Semgrep 与 Trivy 二进制引入基于 SHA 键值的工具缓存。

---

## 8. `task-hub` 议题优先流程、XP 归因与治理金库索引

所有架构变更、安全加固与工作流升级均遵循单一入口治理生命周期：

1. **议题优先准入 (Issue-First)：** 在 [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) 中创建或认领已批准的 `Task-UID`。直接在 `ci-actions` 提交的非 Bug 议题将由 `reusable-issue-guard.yml` 自动重定向并关闭。
2. **时间隧道统一身份认证 (Time-Tunnel SSO) 与 DCO 署名：** 通过 **时间隧道统一身份认证 (Time-Tunnel SSO)** 验证 `Citizen-ID`（`HM-xxxxxxx`），使用 `git commit -s`（`Signed-off-by`）签署全部提交，遵循 Conventional Commits（`feat:`、`fix:`、`docs:`、`refactor:`），并在 PR 正文中声明 `Task-UID`、`Citizen-ID` 与 `Closes WORLD-OF-METARANG/ci-actions#<issue>`。
3. **双语任务交接与 XP 记账：** 在 `docs/tasks/<TASK-UID>/README.md` 归档交付说明。完整通过 **ci-actions@v2 四重零妥协质量门禁** 后，系统将自动把经认证的 KPI 分值计入 **XP 贡献积分账本与国际工程履历**。

### 治理金库交叉引用

- **取证审计目录：** [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) (`catalog/devops-cybersecurity/ci-actions/FORENSIC_DOSSIER.md`)
- **AST 符号与爆炸半径快照：** [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) (`snapshots/repos/ci-actions.symbols.json`)
- **网格拓扑与 AI 代理指南：** [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) (`topology/agents-guides/ci-actions.GEMINI.md`)
- **任务治理与 XP 账本：** [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **执行规范、媒体库与 MCP 网关：** [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`WORLD-OF-METARANG/metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) · [`WORLD-OF-METARANG/ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server)

---

<!-- METARANG-GOV-GRAPH:START -->
## 实时治理、跨仓库拓扑与主表（Master Sheet）图谱

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **规范角色与架构层:** `ci-actions` · `core` / `devsecops-automation` (`ci_profile: github-actions`) — Reusable Zero-Override DevSecOps CI/CD gates, SHA-pinned actions & quorum arbiter | موتور مرکزی CI/CD امنیتی، گیت‌های Zero-Override و شورای داوری متارنگ
- **GOV-STAGE-11 交付路径:** 标准受控 `PR -> main` 流程 (`dokploy_stage_enabled: false`)
- **治理控制平面仓库:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [动态治理宪章 `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **上游提供方:** [`assets-3d-models`](https://github.com/WORLD-OF-METARANG/assets-3d-models) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ui-ux`](https://github.com/WORLD-OF-METARANG/ui-ux)
- **下游消费方（`LOCKSTEP` 协同节点）:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`admin-panel`](https://github.com/WORLD-OF-METARANG/admin-panel) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`ai-npc-engine`](https://github.com/WORLD-OF-METARANG/ai-npc-engine) · [`app-reactjs`](https://github.com/WORLD-OF-METARANG/app-reactjs) · [`assets-3d-models`](https://github.com/WORLD-OF-METARANG/assets-3d-models) · [`blockchain-abi`](https://github.com/WORLD-OF-METARANG/blockchain-abi) · [`contracts-citizen-levels`](https://github.com/WORLD-OF-METARANG/contracts-citizen-levels) · [`contracts-sovereign-assets`](https://github.com/WORLD-OF-METARANG/contracts-sovereign-assets) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [`core-microservices`](https://github.com/WORLD-OF-METARANG/core-microservices) · [`dao-governance`](https://github.com/WORLD-OF-METARANG/dao-governance) · [`defi-uniswap-liquidity`](https://github.com/WORLD-OF-METARANG/defi-uniswap-liquidity) · [`faqhub-api`](https://github.com/WORLD-OF-METARANG/faqhub-api) · [`faqhub-web`](https://github.com/WORLD-OF-METARANG/faqhub-web) · [`geo-maps`](https://github.com/WORLD-OF-METARANG/geo-maps) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`i18n-engine`](https://github.com/WORLD-OF-METARANG/i18n-engine) · [`map-api`](https://github.com/WORLD-OF-METARANG/map-api) · [`map-web`](https://github.com/WORLD-OF-METARANG/map-web) · [`metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) · [`multiverse-foundation`](https://github.com/WORLD-OF-METARANG/multiverse-foundation) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`security-http3-api`](https://github.com/WORLD-OF-METARANG/security-http3-api) · [`shop-3d-api`](https://github.com/WORLD-OF-METARANG/shop-3d-api) · [`shop-3d-web`](https://github.com/WORLD-OF-METARANG/shop-3d-web) · [`sso-core`](https://github.com/WORLD-OF-METARANG/sso-core) · [`sso-web`](https://github.com/WORLD-OF-METARANG/sso-web) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`token-psc`](https://github.com/WORLD-OF-METARANG/token-psc) · [`token-psd`](https://github.com/WORLD-OF-METARANG/token-psd) · [`ui-ux`](https://github.com/WORLD-OF-METARANG/ui-ux) · [`web-nextjs`](https://github.com/WORLD-OF-METARANG/web-nextjs) · [`world-3d-client`](https://github.com/WORLD-OF-METARANG/world-3d-client) · [`world-3d-server`](https://github.com/WORLD-OF-METARANG/world-3d-server)
- **已编目核心算法（`GOV-ALGO-10`）:** [`ALG-DAO-06`](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/scripts/arbitration_quorum_gate.py#L506-L755) (evaluate_arbitration_quorum) · [`ALG-MFL-10`](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/scripts/cross_repo_contract_arbiter.py#L374-L522) (evaluate_consumer_arbiters) · [中央注册表](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **10 标签页主 Google Sheet 实时公开链接（Commenter 权限）:** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
