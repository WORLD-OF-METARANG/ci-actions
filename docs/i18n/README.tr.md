<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-20T20:34:06Z | 12bb871959cd -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / ci-actions" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/ci-actions" />
  <meta itemprop="programmingLanguage" content="GitHub Actions YAML, Python 3.12, Bash, Semgrep/Trivy/Gitleaks" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="tr-TR" />
</div>

![Denetim Sürümü](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![Kurum Depo Hazırlığı](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operasyonel Akış](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Resmi Diller (7/7):** [English](../../README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [简体中文](README.zh.md) · [Türkçe](README.tr.md) · [日本語](README.ja.md)

> **Mimari Rol (`devops-cybersecurity` · `REPO-003`):** Doğrulanmış `@v2` hareketli etiketi üzerinden aktif **Metarang Açık Kaynak Metaverse** depolarının tamamını (güncel 41 depo, `repo-registry.json` ile dinamik yönetimli) yöneten değiştirilemez `Tier-0-Constitutional` DevSecOps, istisnasız CI/CD ve yapay zekâ Red Team yönetişim motoru.
<!-- METARANG-7LANG-HEADER-END -->

# `WORLD-OF-METARANG/ci-actions` — Merkezi DevSecOps, Yönetişim ve İstisnasız CI/CD Motoru (`@v2`)

---

## 1. Mimari Rol ve 4B Yönetişim Taksonomisi (4D Taxonomy)

`WORLD-OF-METARANG/ci-actions` (`REPO-003` / operasyonel takma ad `REPO-038`, `AGPL-3.0-only` lisanslı), aktif **Metarang Açık Kaynak Metaverse** depolarının tamamında (güncel 41 depo, `repo-registry.json` ile dinamik yönetimli) anayasal mühendislik standartlarını uygulayan değiştirilemez merkezi DevSecOps, Git Yönetişimi ve Sürekli Entegrasyon motorudur. Doğrulanmış `@v2` ana hareketli etiketi aracılığıyla tüketilen bu depo, eski depo-bazlı CI betiklerini deterministik **ci-actions@v2 Dörtlü Zorunlu Kalite Kapısı**, çoklu teknoloji yığını derleme ve güvenlik doğrulaması, alana özgü Pull Request koruyucuları ve bağlam farkındalıklı Gemini AI Red Team sızma testi ajanı ile değiştirir.

**Zaman Tüneli Tekli Oturum Açma (SSO)** üzerinden kimliği doğrulanan insan katkıcılar veya otonom mühendislik ajanları tarafından açılan her Pull Request, birleştirilmeden önce dört zorunlu doğrulama aşamasından geçer. Birleştirme ve şartname doğrulaması tamamlandığında, doğrulanmış katkıcı üst verileri (`Citizen-ID`, `Task-UID` ve KPI puanları) doğrudan `WORLD-OF-METARANG/task-hub` içinde tutulan **XP Katkı Defteri ve Uluslararası Özgeçmiş** kayıtlarına işlenir.

| Yönetişim Boyutu | Kaynak Koddan Doğrulanmış Değer (Ground-Truth) | Kanıt Kaynağı |
| :--- | :--- | :--- |
| **Depo Kimliği ve Adı** | `REPO-003` (Operasyonel takma ad `REPO-038`) · `WORLD-OF-METARANG/ci-actions` | `audit-engine/catalog/index-40-repos.json` |
| **Boyut 1 — Bilim Dalı** | `devops-cybersecurity` | `audit-engine/catalog/index-40-repos.json` |
| **Boyut 2 — Yürütme Düzlemi (Plane)** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `audit-engine` kataloğu ve `metarang.dna.json` |
| **Boyut 3 — Kritiklik Katmanı (Tier)** | `Tier-0-Constitutional` | `audit-engine/catalog/index-40-repos.json` |
| **Boyut 4 — Denetim Sürümü ve Hazırlık** | `AUDIT-v2026.12.19-R3` · **`81%`** Denetim Hazırlık Puanı | `audit-engine` temel denetimi |
| **Temel Commit SHA (`main`)** | `fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708` | `git rev-parse origin/main` |
| **Lisans ve Kod Sahipliği** | `AGPL-3.0-only` · Küresel CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Depo Yapısal Ayak İzi** | **56** izlenen dosya (`0` `.pyc` ikili dosya) · **14** iş akışı · **12** bileşik aksiyon | `origin/main` AST ve Git ağacı taraması |
| **Kaynak ve İş Akışı Hacmi** | **3.009** kaynak/iş akışı satırı (testler dâhil toplam `3.210` kod satırı) | Doğrudan depo AST taraması |
| **Dizinlenmiş Semboller ve Çıktılar** | **44** dizinlenmiş iş akışı, bileşik aksiyon, fonksiyon, sınıf ve sabit | `code-graph/snapshots/repos/ci-actions.symbols.json` |
| **Otomatik Test Paketi** | **2** test dosyası (`201` LOC, **5** pytest testi) · `python3 -m pytest -v tests/` | Yerel CI-for-CI doğrulama koşumu |
| **Atomik Kilit Eşleri** | `task-hub`, `github-bale-router`, `security-http3-api`, `audit-engine`, `.github`, `code-graph` | Depolar arası etki yarıçapı topolojisi |

---

## 2. Depolar Arası Mimari ve Yürütme Akışları

`ci-actions@v2`, **Metarang Açık Kaynak Metaverse** yürütme düzleminin kökünde yer aldığından yeniden kullanılabilir bir iş akışı imzasında, bileşik aksiyon çıktısında veya merkezi politika dosyasında yapılan her uyumsuz değişiklik aynı anda aktif alt depoların tamamını (güncel 41 depo) etkiler. Altı atomik kilit eşi bu depo ile sıkı sözleşme bağlantısına sahiptir:

- **`task-hub`:** `METARANG-HUB-META` konu bağlantısını, `Task-UID`, `Citizen-ID` ve XP/KPI atıflarını doğrular.
- **`audit-engine`:** PR'larda **ci-actions@v2 Dörtlü Zorunlu Kalite Kapısı** kontrollerini uygular ve Plane A sürekli telemetrisinde `ci-actions` deposunun kendisini denetler.
- **`github-bale-router`:** `configs/gate-status.json` acil durdurma anahtarını izler ve yönetişim uyarılarını Bale operasyon odalarına yönlendirir.
- **`security-http3-api`:** Pull Request'ler sırasında QUIC/HTTP/3 mTLS politika doğrulamasını çalıştırır.
- **`.github`:** Eski organizasyon çapındaki iş akışı şablonlarını merkezi `@v2` yeniden kullanılabilir hatlarla değiştirir.
- **`code-graph`:** Dışa aktarılan sembol anlık görüntülerini ve depolar arası etki yarıçapı kontrollerini entegre eder.

### 2.1 Depolar Arası Topoloji ve Etki Yarıçapı Grafiği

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

### 2.2 Operasyonel Pull Request Yürütme Dizisi

AI Red Team ajanı (`Kapı 3`) ile AI Şartname Sert Kapısı (`Kapı 4`) arasında eşzamanlı Gemini API `HTTP 429` kota çakışmalarını önlemek için tüketici çağırıcılar `needs: [governance, security-gate]` ile katı sıralı yapay zekâ kuyruklaması uygular:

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

### 2.3 Sözleşme Doğrulama Özeti (`fab0cb9a3b7c`)

| Doğrulanmış Sözleşme Özelliği | Gerçek Değer (Ground-Truth) |
| :--- | :--- |
| `reusable_workflows_count` / `total_workflows_count` | `11` yeniden kullanılabilir (`workflow_call`) / `14` toplam iş akışı |
| `composite_actions_count` | `12` bileşik aksiyon |
| `third_party_sha40_pinning_pct` | `100.0%` (CI-for-CI testleriyle sıkı biçimde zorunlu) |
| `lf_line_endings_enforced` | `true` (`.gitattributes` + ikili bayt denetimi) |
| `secrets_inherit_occurrences` | `0` (açık gizli anahtar aktarımı zorunludur) |
| `gate_status_repo_count` / `actual_org_repo_count` | `repo-registry.json` üzerinden dinamik senkronize (41 aktif depo) (`SEC-CI-05` altında izleniyor) |

---

## 3. Kod Tabanı Anatomisi ve Tam Dışa Aktarım Envanteri

`origin/main` (`fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708`) üzerindeki tüm **14 iş akışı**, **12 bileşik aksiyon**, **3 Python modülü**, **6 yapay zekâ sızma testi istemi**, **5 merkezi politika yapılandırması** ve **2 CI-for-CI test paketi** aşağıda dizinlenmiştir (toplam 44 AST/iş akışı sembolü):

### 3.1 İş Akışları, Bileşik Aksiyonlar ve Python Modülleri (44 Dizinlenmiş Sembol)

| Dosya Yolu | Satır (LOC) | Tür | Birincil Semboller / Çıktılar |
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

### 3.2 İstem Kitaplığı, Güvenlik Politika Dosyaları ve Test Modülleri

| Dizin / Dosya | Rol ve Teknik İçerik |
| :--- | :--- |
| `agents/prompts/` (6 dosya) | `core_redteam.md` temel ölçütüne ek 5 yığına özgü sızma testi istemi: `go_pentester.md`, `laravel_pentester.md`, `nextjs_pentester.md`, `solidity_pentester.md`, `unity_csharp_pentester.md`. |
| `configs/gate-status.json` | Organizasyon çapında istisnasız güvenlik kilidi (`gate_enabled: true`, `zero_override: true`, `allow_bypass: false`) ve 9 zorunlu tarayıcı kimliği. |
| `configs/gitleaks.toml` | Varsayılan Gitleaks kurallarını `metarang-bale-bot-token` ve `metarang-ethereum-private-key` algılayıcılarıyla genişletir. |
| `configs/semgrep-custom-rules.yml` | Güvensiz `dangerouslySetInnerHTML`, Go `fmt.Sprintf` SQL enjeksiyonu, sabit kodlanmış JWT gizli anahtarları ve sabitlenmemiş GitHub Actions için özel SAST kuralları. |
| `configs/trivy-policy.yaml` | `vuln`, `misconfig` ve `secret` tarayıcılarında `CRITICAL`, `HIGH` ve `MEDIUM` bulgularını engeller (`ignore-unfixed: true`, `exit-code: 1`). |
| `configs/nuclei-profile.yaml` | Yıkıcı olmayan hazırlık (staging) DAST profili (`critical`/`high`/`medium`, `dos`, `intrusive`, `fuzz`, `brute-force` hariç; `rate-limit: 20`, `concurrency: 10`). |
| `tests/test_workflows_and_actions.py` | 191 satırlık CI-for-CI doğrulama paketi (SHA sabitleme, LF satır sonları, Go çalışma alanı tarayıcısı, gömülü Python heredoc ve Next.js iş akışları için 4 pytest testi). |
| `tests/test_infra08_readiness_signoff.py` | `configs/gate-status.json` içindeki `gate_enabled`, `zero_override` ve `allow_bypass` değişmezlerini doğrulayan 12 satırlık hazırlık kilidi testi. |

---

## 4. Yeniden Kullanılabilir `workflow_call` Sözleşmeleri, Politikalar ve Çağırıcı YAML

11 yeniden kullanılabilir iş akışının tamamı `@v2` üzerinden tipli `workflow_call` arayüzleri sunar. Temel girdi/çıktı sözleşmeleri şunlardır:

- **`reusable-pr-governance.yml`:** Alt aşamadaki `ai-spec-gate` tarafından kullanılmak üzere `is_hub_tracked`, `task_uid`, `citizen_id`, `linked_issue_number` ve `linked_issue_repo` çıktılarını üretir.
- **`reusable-auto-ci.yml`:** İsteğe bağlı `ci_profile` (`auto`, `nextjs-isolated`, `node`, `golang`, `php-laravel`, `solidity-foundry`, `python`, `static-assets`) girdisini kabul eder ve Node.js 22, Go, PHP, Foundry, Python ile JSON/GeoJSON varlıklarını otomatik algılar.
- **`reusable-security-gate.yml`:** Mantıksal `enable_redteam` (varsayılan `true`) ve isteğe bağlı `GEMINI_API_KEY` gizli anahtarını alır; altı işi (`detect-stack`, `scan-secrets`, `scan-sast`, `scan-deps`, `stack-security`, `ai-redteam`) zorunlu `security-summary-gate` altında toplar.
- **`reusable-ai-spec-gate.yml`:** Yönetişim üst verilerini (`is_hub_tracked`, `linked_issue_number`, `linked_issue_repo`, `task_uid`, `citizen_id`) ve `GEMINI_API_KEY` anahtarını alarak PR farklarını bağlı `task-hub` kabul kriterlerine göre değerlendirir.
- **`reusable-domain-pr-gates.yml`, `reusable-semantic-release.yml`, `reusable-issue-guard.yml` ve 4 Next.js iş akışı:** 3D V5.0/UI-UX koruyucularını, Node.js 24 tabanlı otomatik Semantic Release sürecini, yalnızca hata bildirimine izin veren konu korumasını ve güvenlik tarayıcılarını yinelemeden izole Next.js kalite/Lighthouse/Rich Results hatlarını sağlar.

### 4.1 Standart Tüketici Çağırıcı Dosyası (`.github/workflows/metarang-core.yml`)

Her tüketici depo, açık gizli anahtar aktarımı ve sıralı yapay zekâ kuyruklaması (`needs: [governance, security-gate]`) içeren sıfır yapılandırmalı çağırıcıyı (`v2.3.0`) kullanır:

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

## 5. Kesin Kurulum, Doğrulama ve CI-for-CI Test Komutları

Bir Pull Request açmadan veya `@v2` hareketli sürüm etiketini kaydırmadan önce deterministik CI-for-CI test paketini Python 3.12+ üzerinde yerel olarak çalıştırın:

```bash
# 1. Minimum test bağımlılıklarını kurun (Python 3.12+)
python3 -m pip install --upgrade pip pyyaml pytest

# 2. Bytecode oluşturmadan tüm 5 CI-for-CI pytest testini çalıştırın
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -v tests/

# 3. CI ortamında çalışan bağımsız iş akışı ve bileşik aksiyon doğrulayıcısını çalıştırın
python3 tests/test_workflows_and_actions.py
```

### Doğrulanmış CI-for-CI Test Matrisi (5/5 Test)

1. **`test_zero_override_gate_status_locked`** (`tests/test_infra08_readiness_signoff.py`): `configs/gate-status.json` dosyasının `gate_enabled=true`, `zero_override=true` ve `allow_bypass=false` ayarlarını kilitli tuttuğunu doğrular.
2. **`test_workflows_and_actions_integrity`** (`tests/test_workflows_and_actions.py`): Geçerli YAML sözdizimini, LF satır sonlarını, üçüncü taraf aksiyonlarda 40 karakterlik SHA sabitlemesini, dahili çağrılarda `@v2` kullanımını, sıfır `secrets: inherit` kuralını, zorunlu `security-summary-gate` bağımlılıklarını ve Trivy `exit-code: "1"` ayarını zorunlu kılar.
3. **`test_go_scanner_workspace_modes`** (`tests/test_workflows_and_actions.py`): `actions/stack-go/scan-modules.py` betiğinin `go.work` çalışma alanı modu ile bağımsız test modülleri için `GOWORK=off` modu arasında doğru geçiş yaptığını doğrular.
4. **`test_embedded_python_heredocs_and_expressions`** (`tests/test_workflows_and_actions.py`): `${{ ... }}` GitHub ifadeleri içindeki geçersiz Bash `:-` sözdizimini reddeder ve tüm gömülü Python heredoc bloklarını AST ile ayrıştırır.
5. **`test_nextjs_reusable_workflows`** (`tests/test_workflows_and_actions.py`): 4 yeniden kullanılabilir Next.js iş akışının tamamının `workflow_call` sunduğunu ve `semgrep`, `gitleaks` veya `osv` işlerini yinelemediğini doğrular.

Etiketli sürümlerde (`v2.*.*`), `.github/workflows/ci-and-floating-tag.yml` önce `unit-tests` işini çalıştırır ve yalnızca %100 başarı sağlanırsa `@v2` hareketli etiketini günceller.

---

## 6. Ortam Değişkenleri, Gizli Anahtarlar ve Yapılandırma Matrisi

`ci-actions` açık gizli anahtar aktarımını zorunlu kılar ve gerekli yapay zekâ kimlik bilgileri ya da kotaları mevcut olmadığında güvenli kapalı (`Fail-Closed`) modda çalışır. Güvenilmeyen çatal (fork) PR'ları isteğe bağlı gizli anahtarlar eksik olduğunda kontrollü biçimde degradasyona uğrarken, deterministik Katman-1 tarayıcıları (`Gitleaks`, `Semgrep`, `Trivy` ve yığın çözümleyicileri) engelleyici kalmaya devam eder.

| Değişken / Yapılandırma Dosyası | Kapsam ve Varsayılan | Çalışma Zamanı Davranışı |
| :--- | :--- | :--- |
| `GEMINI_API_KEY` | Organizasyon Gizli Anahtarı (AI kapıları için zorunlu) | `reusable-security-gate.yml` ve `reusable-ai-spec-gate.yml` içine açıkça aktarılır; eksikse `agents/redteam_agent.py` çıkış kodu `1` ile (`Fail-Closed`) sonlanır. |
| `GEMINI_PRIMARY_MODEL` | Ortam değişkeni · varsayılan `gemini-2.5-flash` | Bağlam farkındalıklı PR sızma testi için `agents/redteam_agent.py` (`timeout=30s`) tarafından çağrılan birincil Gemini modeli. |
| `GEMINI_FALLBACK_MODEL` | Ortam değişkeni · varsayılan `gemini-2.5-pro` | `QuotaExhaustedError` (`HTTP 429`) durumunda devreye giren yedek model; her iki modelin kotası dolarsa ajan iki dilli `[Security Gate]` kaydı açar/günceller ve birleştirmeyi kilitler. |
| `GITHUB_TOKEN` | Yerleşik çalıştırıcı belirteci | `agents/redteam_agent.py` içindeki `gh_api()`, PR yönetişim kontrolleri, SARIF yüklemeleri ve `reusable-semantic-release.yml` tarafından kullanılır. |
| `ORG_AUDIT_TOKEN` | Organizasyon PAT (yedek `GITHUB_TOKEN`) | `daily-matrix-audit.yml` (`cron: "0 4 * * *"`) tarafından organizasyon CI koşumlarını taramak, başarısız işleri bir kez yinelemek, arşivlemek ve denetim kaydı açmak için kullanılır. |
| `BASE_REF` / `PRIMARY_STACK` / `REPO` / `PR_NUMBER` / `PR_TITLE` | Aksiyon çalışma zamanı değişkenleri | Farkı (`MAX_DIFF_CHARS`) ve hassas bağlamı (`MAX_CONTEXT_FILES`, `MAX_FILE_CHARS`) oluşturmak için `actions/agent-redteam/action.yml` tarafından enjekte edilir. |
| `configs/gate-status.json` | Küresel politika ve acil durdurma anahtarı | `gate_enabled`, `zero_override`, `allow_bypass`, `total_enforced_repositories` ve 9 zorunlu tarayıcı kimliğini tanımlar. |
| `configs/gitleaks.toml` | Gizli bilgi tarama politikası | Varsayılan Gitleaks kurallarını Bale bot belirteci ve 64-hex EVM/Arbitrum özel anahtar algılayıcıları ile küresel izin listesi yollarıyla genişletir. |
| `configs/semgrep-custom-rules.yml` | Özel SAST kural seti | `actions/scan-sast/action.yml` sırasında 4 MetaRang güvenlik kuralını (`CWE-79`, `CWE-89`, `CWE-798`, `CWE-829`) uygular. |
| `configs/trivy-policy.yaml` | Bağımlılık ve IaC politikası | `CRITICAL`, `HIGH` ve `MEDIUM` düzeyindeki güvenlik açıkları, yanlış yapılandırmalar ve gizli bilgiler için `exit-code: 1` uygular (`ignore-unfixed: true`). |
| `configs/nuclei-profile.yaml` | Hazırlık ortamı DAST profili | `actions/dast-nuclei/action.yml` tarafından kullanılan hız sınırlı (`20 req/s`), yıkıcı olmayan Nuclei tarama profili. |

---

## 7. `ci-actions@v2` Dörtlü Zorunlu Kalite Kapısı ve Aktif Adli Denetim Bulguları

**ci-actions@v2 Dörtlü Zorunlu Kalite Kapısı** mimarisi organizasyon genelinde beş anayasal kırmızı çizgi değişmezini uygular:

1. **40 Karakterlik Commit SHA Sabitlemesi:** Her üçüncü taraf GitHub Aksiyonu değiştirilemez 40 hex karakterlik commit SHA'sına sabitlenir; yalnızca `WORLD-OF-METARANG/ci-actions/*@v2` ve yerel `./actions/*` istisnadır.
2. **Kesin LF Satır Sonları:** `.gitattributes` ve otomatik testler Linux bileşik bash hatalarını önlemek için `CRLF` baytlarını reddeder.
3. **Yalnızca Açık Gizli Anahtar Aktarımı:** Küresel gizli anahtar mirası (`secrets: inherit`) tüm iş akışlarında kesinlikle yasaktır.
4. **Sıralı Yapay Zekâ Kuyruklaması:** `ai-spec-gate`, paylaşılan Gemini hız kotalarını korumak için her zaman `needs: [governance, security-gate]` bildirir.
5. **Satır İçi Tarayıcı Atlama Yasağı:** Tüketici depolarda SAST, statik analiz veya gizli bilgi tarayıcısı bastırma açıklamaları yasaktır; doğrulanmış politika istisnaları yalnızca bu deponun `configs/` dizininde yer alır.

### 7.1 Aktif Adli Denetim Bulguları (`AUDIT-v2026.12.19-R3`)

| Bulgu Kimliği | Önem | Konum | Doğrulanmış Adli Gözlem |
| :--- | :---: | :--- | :--- |
| **SEC-CI-01** | **HIGH** | `actions/scan-secrets/action.yml:13-17` | `gitleaks_8.21.2_linux_x64.tar.gz` arşivini `curl -sSL` ile indirip sabitlenmiş bir SHA-256 sağlama toplamını doğrulamadan `/usr/local/bin/gitleaks` yoluna kuruyor. |
| **SEC-CI-02** | **HIGH** | `configs/gitleaks.toml:20-25` | Küresel izin listesi aktif depoların tamamında (güncel 41 depo) `^\.github/workflows/` ve `^docs/` yollarını muaf tutarak iş akışı YAML ve dokümantasyon dosyalarında gizli bilgi sızıntısı kör noktası oluşturuyor. |
| **SEC-CI-03** | **MEDIUM** | `configs/semgrep-custom-rules.yml:52` | `metarang-github-actions-unpinned-external-action` kuralı `ERROR` yerine `severity: WARNING` kullanarak değişken üçüncü taraf etiketlerinin Semgrep'te sert başarısızlıktan kaçmasına izin veriyor. |
| **SEC-CI-04** | **MEDIUM** | `.github/workflows/metarang-core.yml:16-20` | Üst düzey `permissions` bloğu, iş bazında en az ayrıcalık yerine küresel olarak geniş `write` izinleri (`contents`, `pull-requests`, `issues`, `security-events`) veriyor. |
| **SEC-CI-05** | **LOW** | `configs/gate-status.json:4` | `total_enforced_repositories` değeri `repo-registry.json` üzerinden dinamik senkronize (41 aktif depo) olarak kalmış (`audit-engine` `REPO-040` eksik). |

### 7.2 Hiperölçek Hazırlığı ve Önceliklendirilmiş İyileştirme Yol Haritası

Adli inceleme ayrıca iki hiperölçek darboğazı (`PERF-CI-01`: önbellek olmadan her PR'da Gitleaks ikili indirmesi; `PERF-CI-02`: çoklu depo PR fırtınalarında titreşimli üstel geri çekilmeden yoksun 30 saniyelik senkron Gemini çağrıları) ve bir test boşluğu (`TEST-CI-01`: `agents/redteam_agent.py` ve `agents/context_collector.py` içindeki 337 satır için 0 birim testi) saptamıştır. İyileştirme `task-hub` üzerinde beş öncelikli görevle izlenmektedir:

- **P0 — `MR-CI-01-GITLEAKS-SHA256`:** Gitleaks ikilisini kurmadan önce beklenen SHA-256 özetini sabitleyin ve `sha256sum -c` ile doğrulayın.
- **P0 — `MR-CI-02-GITLEAKS-ALLOWLIST-TIGHTEN`:** `configs/gitleaks.toml` dosyasından genel `.github/workflows/` ve `docs/` muafiyetlerini kaldırın.
- **P1 — `MR-CI-03-SEMGREP-ERROR-AND-40REPOS`:** Sabitlenmemiş aksiyon Semgrep kuralını `ERROR` düzeyine yükseltin, `configs/gate-status.json` sayısını `40` yapın ve iş düzeyinde izinler tanımlayın.
- **P1 — `MR-CI-04-REDTEAM-UNIT-TESTS`:** Denetim hazırlığını `%81`'den `%95+` düzeyine çıkarmak için Gemini `200`/`429`/`500` yanıtları, eksik anahtar `Fail-Closed` davranışı ve fark kesme için deterministik pytest birim testleri ekleyin.
- **P2 — `MR-CI-05-SCANNER-CACHE`:** Doğrulanmış Gitleaks, Semgrep ve Trivy ikilileri için SHA anahtarlı araç önbelleklemesi ekleyin.

---

## 8. `task-hub` Görev Odaklı İş Akışı, XP Atfı ve Yönetişim Kasaları

Tüm mimari değişiklikler, güvenlik iyileştirmeleri ve iş akışı güncellemeleri tek giriş noktalı yönetişim yaşam döngüsünü izler:

1. **Görev Öncelikli Giriş (Issue-First):** [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) içinde onaylı bir `Task-UID` açın veya üstlenin. Doğrudan `ci-actions` üzerinde açılan hata dışı kayıtlar `reusable-issue-guard.yml` tarafından otomatik yönlendirilir.
2. **Zaman Tüneli Tekli Oturum Açma (SSO) ve DCO İmzası:** **Zaman Tüneli Tekli Oturum Açma (SSO)** ile `Citizen-ID` (`HM-xxxxxxx`) kimliğinizi doğrulayın, her commit'i `git commit -s` (`Signed-off-by`) ile imzalayın, Conventional Commits (`feat:`, `fix:`, `docs:`, `refactor:`) biçimini kullanın ve PR gövdesinde `Task-UID`, `Citizen-ID` ile `Closes WORLD-OF-METARANG/ci-actions#<issue>` bilgilerini belirtin.
3. **İki Dilli Teslim ve XP Kaydı:** Teslimatları `docs/tasks/<TASK-UID>/README.md` altında belgeleyin. **ci-actions@v2 Dörtlü Zorunlu Kalite Kapısı** aşamalarının tamamından geçmek, doğrulanmış KPI puanlarını otomatik olarak **XP Katkı Defteri ve Uluslararası Özgeçmiş** sistemine kaydeder.

### Yönetişim Kasası Çapraz Referansları

- **Adli Denetim Kataloğu:** [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) (`catalog/devops-cybersecurity/ci-actions/FORENSIC_DOSSIER.md`)
- **AST Sembol ve Etki Yarıçapı Anlık Görüntüsü:** [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) (`snapshots/repos/ci-actions.symbols.json`)
- **Ağ Topolojisi ve Yapay Zekâ Ajan Kılavuzu:** [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) (`topology/agents-guides/ci-actions.GEMINI.md`)
- **Görev Yönetişimi ve XP Defteri:** [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **Yürütme Şartnameleri, Medya ve MCP Kasaları:** [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`WORLD-OF-METARANG/metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) · [`WORLD-OF-METARANG/ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server)

---

<!-- METARANG-GOV-GRAPH:START -->
## Canlı Yönetişim, Çapraz Depo Topolojisi ve Master Sheet Grafiği

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **Resmî Rol ve Mimari Katman:** `ci-actions` · `core` / `devsecops-automation` (`ci_profile: github-actions`) — Reusable Zero-Override DevSecOps CI/CD gates, SHA-pinned actions & quorum arbiter | موتور مرکزی CI/CD امنیتی، گیت‌های Zero-Override و شورای داوری متارنگ
- **GOV-STAGE-11 Teslimat Hattı:** Standart yönetişim kapılı `PR -> main` (`dokploy_stage_enabled: false`)
- **Yönetişim Kontrol Düzlemi Depoları:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [Yaşayan Anayasa `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **Üst Akış Sağlayıcılar:** [`assets-3d-models`](https://github.com/WORLD-OF-METARANG/assets-3d-models) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ui-ux`](https://github.com/WORLD-OF-METARANG/ui-ux)
- **Alt Akış Tüketiciler (`LOCKSTEP` Eşleri):** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`admin-panel`](https://github.com/WORLD-OF-METARANG/admin-panel) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`ai-npc-engine`](https://github.com/WORLD-OF-METARANG/ai-npc-engine) · [`app-reactjs`](https://github.com/WORLD-OF-METARANG/app-reactjs) · [`assets-3d-models`](https://github.com/WORLD-OF-METARANG/assets-3d-models) · [`blockchain-abi`](https://github.com/WORLD-OF-METARANG/blockchain-abi) · [`contracts-citizen-levels`](https://github.com/WORLD-OF-METARANG/contracts-citizen-levels) · [`contracts-sovereign-assets`](https://github.com/WORLD-OF-METARANG/contracts-sovereign-assets) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [`core-microservices`](https://github.com/WORLD-OF-METARANG/core-microservices) · [`dao-governance`](https://github.com/WORLD-OF-METARANG/dao-governance) · [`defi-uniswap-liquidity`](https://github.com/WORLD-OF-METARANG/defi-uniswap-liquidity) · [`faqhub-api`](https://github.com/WORLD-OF-METARANG/faqhub-api) · [`faqhub-web`](https://github.com/WORLD-OF-METARANG/faqhub-web) · [`geo-maps`](https://github.com/WORLD-OF-METARANG/geo-maps) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`i18n-engine`](https://github.com/WORLD-OF-METARANG/i18n-engine) · [`map-api`](https://github.com/WORLD-OF-METARANG/map-api) · [`map-web`](https://github.com/WORLD-OF-METARANG/map-web) · [`metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) · [`multiverse-foundation`](https://github.com/WORLD-OF-METARANG/multiverse-foundation) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`security-http3-api`](https://github.com/WORLD-OF-METARANG/security-http3-api) · [`shop-3d-api`](https://github.com/WORLD-OF-METARANG/shop-3d-api) · [`shop-3d-web`](https://github.com/WORLD-OF-METARANG/shop-3d-web) · [`sso-core`](https://github.com/WORLD-OF-METARANG/sso-core) · [`sso-web`](https://github.com/WORLD-OF-METARANG/sso-web) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`token-psc`](https://github.com/WORLD-OF-METARANG/token-psc) · [`token-psd`](https://github.com/WORLD-OF-METARANG/token-psd) · [`ui-ux`](https://github.com/WORLD-OF-METARANG/ui-ux) · [`web-nextjs`](https://github.com/WORLD-OF-METARANG/web-nextjs) · [`world-3d-client`](https://github.com/WORLD-OF-METARANG/world-3d-client) · [`world-3d-server`](https://github.com/WORLD-OF-METARANG/world-3d-server)
- **Kataloglanmış Çekirdek Algoritmalar (`GOV-ALGO-10`):** [`ALG-DAO-06`](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/scripts/arbitration_quorum_gate.py#L506-L755) (evaluate_arbitration_quorum) · [`ALG-MFL-10`](https://github.com/WORLD-OF-METARANG/ci-actions/blob/main/scripts/cross_repo_contract_arbiter.py#L374-L522) (evaluate_consumer_arbiters) · [Merkezî Kayıt Defteri](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **Canlı 10 Sekmeli Master Google Sheet (Herkese Açık Yorumcu Bağlantıları):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
