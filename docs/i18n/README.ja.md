<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-20T20:34:06Z | 12bb871959cd -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / ci-actions" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/ci-actions" />
  <meta itemprop="programmingLanguage" content="GitHub Actions YAML, Python 3.12, Bash, Semgrep/Trivy/Gitleaks" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="ja-JP" />
</div>

![監査バージョン](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![組織リポジトリ準備度](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8運用フロー](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**公式言語 (7/7):** [English](../../README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [简体中文](README.zh.md) · [Türkçe](README.tr.md) · [日本語](README.ja.md)

> **アーキテクチャ上の役割 (`devops-cybersecurity` · `REPO-003`):** 検証済みフローティングタグ `@v2` を介して **Metarang オープンソースメタバース** の全アクティブ・リポジトリ（現行41・`repo-registry.json` 動的管理）を統括する、不変の `Tier-0-Constitutional` 級 DevSecOps・ゼロオーバーライド CI/CD・AIレッドチームガバナンスエンジン。
<!-- METARANG-7LANG-HEADER-END -->

# `WORLD-OF-METARANG/ci-actions` — 中央 DevSecOps・ガバナンス・ゼロオーバーライド CI/CD エンジン (`@v2`)

---

## 1. アーキテクチャ上の役割と4次元ガバナンス分類 (4D Taxonomy)

`WORLD-OF-METARANG/ci-actions`（`REPO-003` / 運用エイリアス `REPO-038`、`AGPL-3.0-only` ライセンス）は、**Metarang オープンソースメタバース** の全アクティブ・オープンソースリポジトリ（現行41・`repo-registry.json` 動的管理）全体に憲法レベルのエンジニアリング基準を強制する、不変の中央 DevSecOps・Gitガバナンス・継続的インテグレーションエンジンです。検証済みフローティングメジャータグ `@v2` から利用され、従来のリポジトリ個別 CI スクリプトを決定論的な **ci-actions@v2 4段階ゼロオーバーライド品質ゲート**、マルチスタック自動ビルド・セキュリティ検査、ドメイン固有のプルリクエストガード、および Gemini AI ベースのコンテキスト認識型レッドチーム侵入テストエージェントへと置き換えます。

**タイムトンネル統合認証 (Time-Tunnel SSO)** で認証された人間のコントリビューター、または自律エンジニアリングエージェントが提出するすべてのプルリクエストは、マージ前に4つの必須検証ステージを通過します。仕様適合確認およびマージ完了後、検証済みメタデータ（`Citizen-ID`、`Task-UID`、KPIスコア）は `WORLD-OF-METARANG/task-hub` が管理する **XP貢献台帳および国際エンジニア実績** へ直接記録されます。

| ガバナンス次元 | ソースコード検証済み値 (Ground-Truth) | 証跡ソース |
| :--- | :--- | :--- |
| **リポジトリ ID / スラッグ** | `REPO-003`（運用エイリアス `REPO-038`）· `WORLD-OF-METARANG/ci-actions` | `audit-engine/catalog/index-40-repos.json` |
| **次元 1 — 技術分野** | `devops-cybersecurity` | `audit-engine/catalog/index-40-repos.json` |
| **次元 2 — 実行プレーン (Plane)** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `audit-engine` カタログ・`metarang.dna.json` |
| **次元 3 — 重要度ティア (Tier)** | `Tier-0-Constitutional`（最上位憲法層） | `audit-engine/catalog/index-40-repos.json` |
| **次元 4 — 監査版と準備度** | `AUDIT-v2026.12.19-R3` · 監査準備スコア **`81%`** | `audit-engine` ベースライン監査 |
| **ベースライン Commit SHA (`main`)** | `fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708` | `git rev-parse origin/main` |
| **ライセンスとコード所有権** | `AGPL-3.0-only` · グローバル CODEOWNER `@hosseinqadiri` | `LICENSE`、`.github/CODEOWNERS` |
| **リポジトリ構造規模** | **56** 追跡ファイル（`.pyc` バイナリ `0`）· **14** ワークフロー · **12** コンポジットアクション | `origin/main` AST / Git ツリー解析 |
| **ソース・ワークフロー行数** | **3,009** ソース/ワークフロー LOC（テスト含む総コード `3,210` LOC） | リポジトリ直接 AST スキャン |
| **インデックス済みシンボル** | **44** 件のワークフロー・コンポジットアクション・関数・クラス・定数 | `code-graph/snapshots/repos/ci-actions.symbols.json` |
| **自動テストスイート** | **2** テストファイル（`201` LOC、**5** pytest ケース）· `python3 -m pytest -v tests/` | ローカル CI-for-CI 検証実行 |
| **アトミックロック連携先** | `task-hub`, `github-bale-router`, `security-http3-api`, `audit-engine`, `.github`, `code-graph` | リポジトリ横断影響範囲トポロジ |

---

## 2. リポジトリ横断アーキテクチャと実行フロー

`ci-actions@v2` は **Metarang オープンソースメタバース** 実行プレーンのルートに位置するため、再利用可能ワークフローのシグネチャ、コンポジットアクション出力、または中央ポリシーファイルに対する非互換変更は下流の全アクティブ・リポジトリ（現行41・`repo-registry.json` 動的管理）へ同時に波及します。6つのアトミックロック連携先と厳密な契約結合を維持しています：

- **`task-hub`:** `METARANG-HUB-META` イシュー紐付け、`Task-UID`、`Citizen-ID`、および XP/KPI 帰属を検証します。
- **`audit-engine`:** PR上で **ci-actions@v2 4段階ゼロオーバーライド品質ゲート** を強制し、Plane A 継続テレメトリで `ci-actions` 自身を監査します。
- **`github-bale-router`:** `configs/gate-status.json` の緊急停止スイッチ状態を監視し、ガバナンス通知を Bale 運用ルームへルーティングします。
- **`security-http3-api`:** プルリクエスト時に QUIC/HTTP/3 mTLS ポリシー検証を実行します。
- **`.github`:** 従来の組織全体ワークフローテンプレートを集中管理された `@v2` 再利用パイプラインへ置換します。
- **`code-graph`:** エクスポート済みシンボルスナップショットおよびリポジトリ横断の影響範囲検証を統合します。

### 2.1 リポジトリ横断トポロジおよび影響範囲グラフ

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

### 2.2 プルリクエスト運用実行シーケンス

AIレッドチームエージェント（`Gate 3`）と AI仕様ハードゲート（`Gate 4`）が同時に Gemini API の `HTTP 429` レート制限へ衝突するのを防ぐため、呼び出し側ワークフローは `needs: [governance, security-gate]` による厳格な逐次 AI キューイングを強制します：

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

### 2.3 契約検証スナップショット (`fab0cb9a3b7c`)

| 検証済み契約プロパティ | 実測値 (Ground-Truth) |
| :--- | :--- |
| `reusable_workflows_count` / `total_workflows_count` | `11` 再利用ワークフロー (`workflow_call`) / 全 `14` ワークフロー |
| `composite_actions_count` | `12` コンポジットアクション |
| `third_party_sha40_pinning_pct` | `100.0%`（CI-for-CI テストにより強制） |
| `lf_line_endings_enforced` | `true`（`.gitattributes` およびバイナリバイト検査） |
| `secrets_inherit_occurrences` | `0`（シークレットの明示的引き渡しが必須） |
| `gate_status_repo_count` 対 `actual_org_repo_count` | `repo-registry.json` による動的整合済み（現行41リポジトリ）（`SEC-CI-05` で追跡中） |

---

## 3. コードベース構造および全エクスポート一覧

`origin/main`（`fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708`）上の全 **14 ワークフロー**、**12 コンポジットアクション**、**3 Python モジュール**、**6 AI侵入テスト用プロンプト**、**5 中央ポリシー設定**、および **2 CI-for-CI テストスイート** を以下に完全収録します（AST・ワークフロー計 44 シンボル）：

### 3.1 ワークフロー・コンポジットアクション・Python モジュール（全 44 インデックスシンボル）

| ファイルパス | 行数 (LOC) | 種別 | 主要シンボル / エクスポート |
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

### 3.2 プロンプトライブラリ・セキュリティポリシー設定・テストモジュール

| ディレクトリ / ファイル | 役割および技術内容 |
| :--- | :--- |
| `agents/prompts/`（6 ファイル） | 基準ルーブリック `core_redteam.md` に加え、5つのスタック特化侵入テストプロンプト（`go_pentester.md`、`laravel_pentester.md`、`nextjs_pentester.md`、`solidity_pentester.md`、`unity_csharp_pentester.md`）。 |
| `configs/gate-status.json` | 組織横断のゼロオーバーライドロック（`gate_enabled: true`、`zero_override: true`、`allow_bypass: false`）および9種の必須スキャナー識別子。 |
| `configs/gitleaks.toml` | Gitleaks 標準ルールを `metarang-bale-bot-token` と `metarang-ethereum-private-key` 検出ルールで拡張。 |
| `configs/semgrep-custom-rules.yml` | 安全でない `dangerouslySetInnerHTML`、Go `fmt.Sprintf` SQL インジェクション、ハードコードされた JWT シークレット、未固定 GitHub Actions を検出するカスタム SAST ルール。 |
| `configs/trivy-policy.yaml` | `vuln`、`misconfig`、`secret` スキャナーで `CRITICAL`・`HIGH`・`MEDIUM` 検出時にマージを遮断（`ignore-unfixed: true`、`exit-code: 1`）。 |
| `configs/nuclei-profile.yaml` | ステージング向け非破壊 DAST プロファイル（`critical`/`high`/`medium`、`dos`・`intrusive`・`fuzz`・`brute-force` 除外、`rate-limit: 20`、`concurrency: 10`）。 |
| `tests/test_workflows_and_actions.py` | 191 LOC の CI-for-CI 検証スイート（SHA 固定、LF 改行、Go ワークスペーススキャナー、埋め込み Python heredoc、Next.js ワークフローを検証する 4 pytest ケース）。 |
| `tests/test_infra08_readiness_signoff.py` | `configs/gate-status.json` の `gate_enabled`・`zero_override`・`allow_bypass` 不変条件を検証する 12 LOC の準備度ロックテスト。 |

---

## 4. 再利用可能 `workflow_call` 契約・セキュリティポリシー・呼び出し YAML

全11の再利用可能ワークフローは `@v2` で固定された型付き `workflow_call` インターフェースを公開します。主要な入出力契約は以下の通りです：

- **`reusable-pr-governance.yml`:** 後続の `ai-spec-gate` が参照する `is_hub_tracked`、`task_uid`、`citizen_id`、`linked_issue_number`、`linked_issue_repo` を出力します。
- **`reusable-auto-ci.yml`:** 任意の `ci_profile`（`auto`、`nextjs-isolated`、`node`、`golang`、`php-laravel`、`solidity-foundry`、`python`、`static-assets`）を受け取り、Node.js 22・Go・PHP・Foundry・Python・JSON/GeoJSON 資産を自動検出します。
- **`reusable-security-gate.yml`:** ブール入力 `enable_redteam`（既定 `true`）と任意シークレット `GEMINI_API_KEY` を受け取り、6ジョブ（`detect-stack`、`scan-secrets`、`scan-sast`、`scan-deps`、`stack-security`、`ai-redteam`）を必須の `security-summary-gate` へ集約します。
- **`reusable-ai-spec-gate.yml`:** ガバナンスメタデータ（`is_hub_tracked`、`linked_issue_number`、`linked_issue_repo`、`task_uid`、`citizen_id`）と `GEMINI_API_KEY` を受け取り、PR 差分を連携 `task-hub` イシューの受入基準と照合します。
- **`reusable-domain-pr-gates.yml`、`reusable-semantic-release.yml`、`reusable-issue-guard.yml` および4種の Next.js ワークフロー:** 3D V5.0/UI-UX 専用ガード、Node.js 24 自動 Semantic Release、バグ報告専用イシュー制御、およびセキュリティスキャナーを重複実行しない独立 Next.js 品質・Lighthouse・Rich Results パイプラインを提供します。

### 4.1 標準コンシューマー呼び出し定義 (`.github/workflows/metarang-core.yml`)

すべてのコンシューマーリポジトリは、明示的なシークレット受け渡しと逐次 AI キューイング（`needs: [governance, security-gate]`）を備えたゼロタッチ呼び出し定義（`v2.3.0`）を配置します：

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

## 5. 正確なインストール・検証・CI-for-CI テストコマンド

プルリクエストの作成やフローティングタグ `@v2` の更新を行う前に、Python 3.12+ 環境で決定論的な CI-for-CI テストスイートをローカル実行してください：

```bash
# 1. 最小限のテスト依存パッケージをインストール (Python 3.12+)
python3 -m pip install --upgrade pip pyyaml pytest

# 2. バイトコードを生成せずに全 5 件の CI-for-CI pytest テストを実行
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -v tests/

# 3. CI と同一のスタンドアロン・ワークフロー＆アクション検証スクリプトを実行
python3 tests/test_workflows_and_actions.py
```

### 検証済み CI-for-CI テストマトリクス（5/5 ケース）

1. **`test_zero_override_gate_status_locked`** (`tests/test_infra08_readiness_signoff.py`): `configs/gate-status.json` が `gate_enabled=true`、`zero_override=true`、`allow_bypass=false` をロックしていることを検証します。
2. **`test_workflows_and_actions_integrity`** (`tests/test_workflows_and_actions.py`): 有効な YAML、LF 改行コード、サードパーティアクションの40文字 SHA 固定、内部呼び出しの `@v2` 指定、`secrets: inherit` ゼロ件、`security-summary-gate` 必須依存ジョブ、および Trivy の `exit-code: "1"` を強制検証します。
3. **`test_go_scanner_workspace_modes`** (`tests/test_workflows_and_actions.py`): `actions/stack-go/scan-modules.py` が `go.work` ワークスペースモードと独立テストモジュール向け `GOWORK=off` を適切に切り替えることを確認します。
4. **`test_embedded_python_heredocs_and_expressions`** (`tests/test_workflows_and_actions.py`): `${{ ... }}` GitHub 式内の不正な Bash `:-` 構文を拒否し、全埋め込み Python heredoc を AST パース検証します。
5. **`test_nextjs_reusable_workflows`** (`tests/test_workflows_and_actions.py`): 4つの Next.js 再利用ワークフローすべてが `workflow_call` を公開し、`semgrep`・`gitleaks`・`osv` ジョブを重複定義していないことを確認します。

タグ付きリリース（`v2.*.*`）時には、`.github/workflows/ci-and-floating-tag.yml` がまず `unit-tests` を実行し、100% 合格した場合にのみフローティングタグ `@v2` を移動します。

---

## 6. 環境変数・シークレット・ポリシー設定マトリクス

`ci-actions` はシークレットの明示的引き渡しを強制し、必須 AI 認証情報またはクォータが不足した場合はフェイルクローズ（`Fail-Closed`）で停止します。信頼されていないフォークからの PR は任意シークレット不在時に安全に縮退しつつ、決定論的なレイヤー1スキャナー（`Gitleaks`、`Semgrep`、`Trivy`、スタック別解析器）のブロック動作を維持します。

| 変数 / 設定ファイル | スコープと既定値 | 実行時セマンティクス |
| :--- | :--- | :--- |
| `GEMINI_API_KEY` | 組織シークレット（AI ゲート必須） | `reusable-security-gate.yml` と `reusable-ai-spec-gate.yml` へ明示渡し。不在時、`agents/redteam_agent.py` は終了コード `1`（`Fail-Closed`）で停止します。 |
| `GEMINI_PRIMARY_MODEL` | 環境変数 · 既定 `gemini-2.5-flash` | コンテキスト認識型 PR ペネトレーション監査で `agents/redteam_agent.py`（`timeout=30s`）が呼び出す主 Gemini モデル。 |
| `GEMINI_FALLBACK_MODEL` | 環境変数 · 既定 `gemini-2.5-pro` | `QuotaExhaustedError`（`HTTP 429`）時に自動切替される予備モデル。双方のクォータ枯渇時は二言語の `[Security Gate]` イシューを作成/更新しマージをロックします。 |
| `GITHUB_TOKEN` | 組み込みランナートークン | `agents/redteam_agent.py` の `gh_api()`、PR ガバナンス検証、SARIF アップロード、`reusable-semantic-release.yml` で使用。 |
| `ORG_AUDIT_TOKEN` | 組織 PAT（代替 `GITHUB_TOKEN`） | `daily-matrix-audit.yml`（`cron: "0 4 * * *"`）が組織 CI 実行を巡回し、失敗ジョブの1回再試行・状態アーカイブ・監査イシュー起票を実施するために使用。 |
| `BASE_REF` / `PRIMARY_STACK` / `REPO` / `PR_NUMBER` / `PR_TITLE` | アクション実行時環境変数 | `actions/agent-redteam/action.yml` から注入され、差分（`MAX_DIFF_CHARS`）および機密コンテキスト（`MAX_CONTEXT_FILES`、`MAX_FILE_CHARS`）を生成します。 |
| `configs/gate-status.json` | 全体ポリシーおよび緊急停止スイッチ | `gate_enabled`、`zero_override`、`allow_bypass`、`total_enforced_repositories`、および9種の必須スキャナーを定義します。 |
| `configs/gitleaks.toml` | シークレットスキャンポリシー | Gitleaks 標準ルールに Bale ボットトークンおよび64桁16進 EVM/Arbitrum 秘密鍵検出ルールと共通除外パスを追加します。 |
| `configs/semgrep-custom-rules.yml` | カスタム SAST ルールセット | `actions/scan-sast/action.yml` 実行中に4件の MetaRang セキュリティルール（`CWE-79`、`CWE-89`、`CWE-798`、`CWE-829`）を適用します。 |
| `configs/trivy-policy.yaml` | 依存関係・IaC ポリシー | `CRITICAL`・`HIGH`・`MEDIUM` の脆弱性、設定不備、シークレットに対して `exit-code: 1` を強制します（`ignore-unfixed: true`）。 |
| `configs/nuclei-profile.yaml` | ステージング DAST プロファイル | `actions/dast-nuclei/action.yml` が使用するレート制限付き（`20 req/s`）非破壊 Nuclei スキャン設定です。 |

---

## 7. `ci-actions@v2` 4段階ゼロオーバーライド品質ゲートと現役フォレンジック監査所見

**ci-actions@v2 4段階ゼロオーバーライド品質ゲート** アーキテクチャは、組織全体で以下の5つの憲法級レッドライン不変条件を強制します：

1. **40文字 Commit SHA 固定:** すべてのサードパーティ GitHub Action は不変の40桁16進コミット SHA で固定します（例外は `WORLD-OF-METARANG/ci-actions/*@v2` とローカル `./actions/*` のみ）。
2. **厳格な LF 改行コード:** `.gitattributes` と自動テストが `CRLF` バイトを拒否し、Linux コンポジット Bash ステップの破損を防止します。
3. **明示的シークレット引き渡しのみ:** 全ワークフローで包括的シークレット継承（`secrets: inherit`）を厳禁とします。
4. **逐次 AI キューイング:** `ai-spec-gate` は常に `needs: [governance, security-gate]` を宣言し、共有 Gemini レート制限枠を保護します。
5. **インライン・スキャナー回避注釈の禁止:** コンシューマーリポジトリ内での SAST・静的解析・シークレット検出のインライン抑制コメントを禁止し、承認済みポリシー例外は本リポジトリの `configs/` のみで一元管理します。

### 7.1 現役フォレンジック監査所見 (`AUDIT-v2026.12.19-R3`)

| 所見 ID | 深刻度 | 該当箇所 | 検証済みフォレンジック観察結果 |
| :--- | :---: | :--- | :--- |
| **SEC-CI-01** | **HIGH** | `actions/scan-secrets/action.yml:13-17` | `curl -sSL` で `gitleaks_8.21.2_linux_x64.tar.gz` を取得して `/usr/local/bin/gitleaks` へ導入しているが、固定 SHA-256 チェックサムの照合を行っていない。 |
| **SEC-CI-02** | **HIGH** | `configs/gitleaks.toml:20-25` | 共通許可リストが全アクティブ・リポジトリ（現行41・`repo-registry.json` 動的管理）の `^\.github/workflows/` と `^docs/` を除外しており、ワークフロー YAML や文書内の秘密情報漏洩に死角が生じている。 |
| **SEC-CI-03** | **MEDIUM** | `configs/semgrep-custom-rules.yml:52` | ルール `metarang-github-actions-unpinned-external-action` が `ERROR` ではなく `severity: WARNING` のため、未固定サードパーティタグが Semgrep で強制失敗しない。 |
| **SEC-CI-04** | **MEDIUM** | `.github/workflows/metarang-core.yml:16-20` | トップレベル `permissions` がジョブ単位の最小権限ではなく広範な `write` 権限（`contents`、`pull-requests`、`issues`、`security-events`）を一括付与している。 |
| **SEC-CI-05** | **LOW** | `configs/gate-status.json:4` | `total_enforced_repositories` が`repo-registry.json` による動的整合済み（現行41リポジトリ） のままとなっている（`audit-engine` `REPO-040` が未反映）。 |

### 7.2 ハイパースケール準備度および優先改善ロードマップ

フォレンジック監査では、2件のハイパースケール課題（`PERF-CI-01`: キャッシュ無しでの PR 毎の Gitleaks バイナリ再取得、`PERF-CI-02`: 全アクティブ・リポジトリ同時 PR 集中時にジッター付き指数バックオフを欠く30秒同期 Gemini 呼び出し）と1件のテスト不足（`TEST-CI-01`: `agents/redteam_agent.py`・`agents/context_collector.py` 計337行に対する単体テスト0件）も確認されました。是正は `task-hub` の5つの優先タスクで追跡されています：

- **P0 — `MR-CI-01-GITLEAKS-SHA256`:** Gitleaks バイナリ導入前に期待 SHA-256 ダイジェストを固定し `sha256sum -c` 検証を追加。
- **P0 — `MR-CI-02-GITLEAKS-ALLOWLIST-TIGHTEN`:** `configs/gitleaks.toml` から包括的な `.github/workflows/`・`docs/` パス除外を削除。
- **P1 — `MR-CI-03-SEMGREP-ERROR-AND-40REPOS`:** 未固定アクション検出 Semgrep ルールを `ERROR` へ引き上げ、`configs/gate-status.json` を `40` へ更新し、ジョブ単位権限へ縮小。
- **P1 — `MR-CI-04-REDTEAM-UNIT-TESTS`:** Gemini `200`/`429`/`500` 応答・キー欠如時フェイルクローズ・差分切り詰めに対する決定論的 pytest 単体テストを追加し、監査準備度を `81%` から `95%+` へ向上。
- **P2 — `MR-CI-05-SCANNER-CACHE`:** 検証済み Gitleaks・Semgrep・Trivy バイナリに SHA キー付きツールキャッシュを導入。

---

## 8. `task-hub` イシュー先行ワークフロー・XP 帰属およびガバナンス保管庫

すべてのアーキテクチャ変更、セキュリティ改修、ワークフロー強化は単一入口ガバナンスライフサイクルに従います：

1. **イシュー先行受付 (Issue-First):** [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) にて承認済み `Task-UID` を起票または担当取得します。`ci-actions` に直接起票されたバグ以外のイシューは `reusable-issue-guard.yml` により自動誘導・クローズされます。
2. **タイムトンネル統合認証 (Time-Tunnel SSO) および DCO 署名:** **タイムトンネル統合認証 (Time-Tunnel SSO)** で `Citizen-ID`（`HM-xxxxxxx`）を認証し、全コミットに `git commit -s`（`Signed-off-by`）を付与、Conventional Commits（`feat:`、`fix:`、`docs:`、`refactor:`）を遵守し、PR 本文へ `Task-UID`、`Citizen-ID`、`Closes WORLD-OF-METARANG/ci-actions#<issue>` を明記します。
3. **二言語タスク引き継ぎと XP 記録:** 成果物を `docs/tasks/<TASK-UID>/README.md` に文書化します。**ci-actions@v2 4段階ゼロオーバーライド品質ゲート** をすべて通過すると、検証済み KPI ポイントが自動的に **XP貢献台帳および国際エンジニア実績** へ記録されます。

### ガバナンス保管庫クロスリファレンス

- **フォレンジック監査カタログ:** [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) (`catalog/devops-cybersecurity/ci-actions/FORENSIC_DOSSIER.md`)
- **AST シンボル・影響範囲スナップショット:** [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) (`snapshots/repos/ci-actions.symbols.json`)
- **メッシュトポロジ・AI エージェントガイド:** [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) (`topology/agents-guides/ci-actions.GEMINI.md`)
- **タスクガバナンス・XP 台帳:** [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **エグゼクティブ仕様・メディア・MCP 保管庫:** [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`WORLD-OF-METARANG/metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) · [`WORLD-OF-METARANG/ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server)

---

<!-- METARANG-GOV-GRAPH:START -->
## ライブ・ガバナンス、リポジトリ間トポロジー＆マスターシート・グラフ

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **標準ロールとアーキテクチャ層:** `ci-actions` · `core` / `devsecops-automation` (`ci_profile: github-actions`) — Reusable Zero-Override DevSecOps CI/CD gates, SHA-pinned actions & quorum arbiter | موتور مرکزی CI/CD امنیتی، گیت‌های Zero-Override و شورای داوری متارنگ
- **GOV-STAGE-11 デリバリー経路:** 標準ガバナンス保護 `PR -> main` (`dokploy_stage_enabled: false`)
- **ガバナンス制御プレーン:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [リビング憲法 `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **上流プロバイダー:** [`assets-3d-models`](https://github.com/WORLD-OF-METARANG/assets-3d-models) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ui-ux`](https://github.com/WORLD-OF-METARANG/ui-ux)
- **下流コンシューマー（`LOCKSTEP` ピア）:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`admin-panel`](https://github.com/WORLD-OF-METARANG/admin-panel) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`ai-npc-engine`](https://github.com/WORLD-OF-METARANG/ai-npc-engine) · [`app-reactjs`](https://github.com/WORLD-OF-METARANG/app-reactjs) · [`assets-3d-models`](https://github.com/WORLD-OF-METARANG/assets-3d-models) · [`blockchain-abi`](https://github.com/WORLD-OF-METARANG/blockchain-abi) · [`contracts-citizen-levels`](https://github.com/WORLD-OF-METARANG/contracts-citizen-levels) · [`contracts-sovereign-assets`](https://github.com/WORLD-OF-METARANG/contracts-sovereign-assets) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [`core-microservices`](https://github.com/WORLD-OF-METARANG/core-microservices) · [`dao-governance`](https://github.com/WORLD-OF-METARANG/dao-governance) · [`defi-uniswap-liquidity`](https://github.com/WORLD-OF-METARANG/defi-uniswap-liquidity) · [`faqhub-api`](https://github.com/WORLD-OF-METARANG/faqhub-api) · [`faqhub-web`](https://github.com/WORLD-OF-METARANG/faqhub-web) · [`geo-maps`](https://github.com/WORLD-OF-METARANG/geo-maps) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`i18n-engine`](https://github.com/WORLD-OF-METARANG/i18n-engine) · [`map-api`](https://github.com/WORLD-OF-METARANG/map-api) · [`map-web`](https://github.com/WORLD-OF-METARANG/map-web) · [`metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) · [`multiverse-foundation`](https://github.com/WORLD-OF-METARANG/multiverse-foundation) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`security-http3-api`](https://github.com/WORLD-OF-METARANG/security-http3-api) · [`shop-3d-api`](https://github.com/WORLD-OF-METARANG/shop-3d-api) · [`shop-3d-web`](https://github.com/WORLD-OF-METARANG/shop-3d-web) · [`sso-core`](https://github.com/WORLD-OF-METARANG/sso-core) · [`sso-web`](https://github.com/WORLD-OF-METARANG/sso-web) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`token-psc`](https://github.com/WORLD-OF-METARANG/token-psc) · [`token-psd`](https://github.com/WORLD-OF-METARANG/token-psd) · [`ui-ux`](https://github.com/WORLD-OF-METARANG/ui-ux) · [`web-nextjs`](https://github.com/WORLD-OF-METARANG/web-nextjs) · [`world-3d-client`](https://github.com/WORLD-OF-METARANG/world-3d-client) · [`world-3d-server`](https://github.com/WORLD-OF-METARANG/world-3d-server)
- **登録済みコアアルゴリズム（`GOV-ALGO-10`）:** [`ALG-DAO-06`](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/scripts/arbitration_quorum_gate.py#L506-L755) (evaluate_arbitration_quorum) · [`ALG-MFL-10`](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/scripts/cross_repo_contract_arbiter.py#L374-L522) (evaluate_consumer_arbiters) · [中央レジストリ](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **ライブ 10 タブ Master Google Sheet（公開コメント権限ディープリンク）:** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
