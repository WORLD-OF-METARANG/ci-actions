#!/usr/bin/env python3
"""WORLD-OF-METARANG Cross-Repository Consumer-Impact Arbiter & Lockstep Gate.

Task-UID: MR-STAGE1-CROSSREPO-ARBITER-TH04-AND-DOSSIER-LINKS

Detects breaking public contract changes in upstream provider repositories
(REST routes/methods, response DTO/JSON fields, auth/CORS/CSP policies, gRPC
.proto definitions, OpenAPI specs, Solidity ABIs, exported SDK types, i18n keys)
and spawns virtual downstream consumer arbiters (`arbiter:consumer:<repo>`) to
enforce backward compatibility or coordinated `LOCKSTEP_READY` companion PRs.
"""

from __future__ import annotations

import json
import pathlib
import re
from typing import Any

DEFAULT_CONSUMER_GRAPH: dict[str, list[str]] = {
    "core-microservices": [
        "web-nextjs",
        "app-reactjs",
        "admin-panel",
        "world-3d-client",
        "world-3d-server",
        "shop-3d-web",
        "faqhub-web",
        "map-web",
    ],
    "sso-core": [
        "sso-web",
        "web-nextjs",
        "app-reactjs",
        "admin-panel",
        "shop-3d-web",
        "faqhub-web",
        "map-web",
        "ai-mcp-server",
    ],
    "shop-3d-api": ["shop-3d-web", "world-3d-client", "admin-panel"],
    "faqhub-api": ["faqhub-web", "web-nextjs"],
    "map-api": ["map-web", "world-3d-client"],
    "shared-contracts": [
        "shared-sdk",
        "core-microservices",
        "sso-core",
        "web-nextjs",
        "app-reactjs",
        "world-3d-client",
        "ai-mcp-server",
    ],
    "shared-sdk": [
        "web-nextjs",
        "app-reactjs",
        "sso-web",
        "shop-3d-web",
        "faqhub-web",
        "map-web",
        "admin-panel",
    ],
    "blockchain-abi": [
        "shared-contracts",
        "shared-sdk",
        "web-nextjs",
        "app-reactjs",
        "world-3d-client",
    ],
    "i18n-engine": [
        "shared-contracts",
        "shared-sdk",
        "web-nextjs",
        "app-reactjs",
        "sso-web",
        "shop-3d-web",
        "faqhub-web",
        "admin-panel",
        "ui-ux",
    ],
}

CLIENT_CONSUMER_REPOS = frozenset({
    "web-nextjs",
    "app-reactjs",
    "shop-3d-web",
    "faqhub-web",
    "sso-web",
    "map-web",
    "admin-panel",
    "world-3d-client",
    "world-3d-server",
    "shared-sdk",
    "shared-contracts",
    "core-microservices",
    "sso-core",
    "ai-mcp-server",
    "ui-ux",
})

ROUTE_PATTERNS = (
    # Go Gin / Echo / Fiber / Chi / net/http
    re.compile(r"""\.(GET|POST|PUT|PATCH|DELETE|Handle|HandleFunc)\s*\(\s*["'](/[^"']*)["']""", re.IGNORECASE),
    # Laravel Route::get('/path', ...)
    re.compile(r"""Route::(get|post|put|patch|delete|any)\s*\(\s*['"](/[^'"]*)['"]""", re.IGNORECASE),
    # OpenAPI YAML path keys
    re.compile(r"""^\s*(/[a-zA-Z0-9_./{}-]+)\s*:\s*$"""),
)

JSON_TAG_RE = re.compile(r"""json:"([a-zA-Z0-9_.-]+)(?:,[^"]*)?" """)
JSON_TAG_SIMPLE_RE = re.compile(r"""json:"([a-zA-Z0-9_.-]+)(?:,[^"]*)?" """)
GO_JSON_FIELD_RE = re.compile(r"""json:"([a-zA-Z0-9_-]+)(?:,[^"]*)?" """)
GO_JSON_TAG_RE = re.compile(r'json:"([a-zA-Z0-9_-]+)(?:,[^"]*)?"')
TS_EXPORT_RE = re.compile(r"""^\s*export\s+(?:async\s+)?(?:function|const|class|interface|type|enum)\s+([A-Za-z0-9_]+)""")
TS_PROP_RE = re.compile(r"""^\s*(?:readonly\s+)?([a-zA-Z_][a-zA-Z0-9_]*)\??\s*:\s*[^=;]+;?""")
PROTO_RPC_RE = re.compile(r"""^\s*rpc\s+([A-Za-z0-9_]+)\s*\(""")
PROTO_MSG_RE = re.compile(r"""^\s*message\s+([A-Za-z0-9_]+)\s*\{""")
PROTO_FIELD_RE = re.compile(r"""^\s*(?:repeated\s+|optional\s+)?[A-Za-z0-9_.]+\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*=\s*(\d+)\s*;""")
SOL_ABI_NAME_RE = re.compile(r'"name"\s*:\s*"([A-Za-z0-9_]+)"')
AUTH_CORS_CSP_RE = re.compile(
    r"(?:Access-Control-Allow-Origin|Access-Control-Allow-Credentials|Set-Cookie|SameSite|Content-Security-Policy|X-MetaRang-|Authorization|connect-src|form-action|frame-src)",
    re.IGNORECASE,
)
CONTRACT_SURFACE_FILE_RE = re.compile(
    r"(?:^|/)(?:routes?|router|handlers?|controllers?|openapi|proto|abis?|contracts?|dto|schemas?|src/contracts|src/sso|src/web3|src/i18n|lang|middleware/(?:auth|cors)|cors|next\.config)(?:/|\.[a-z0-9]+$)|\.(?:proto|sol)$",
    re.IGNORECASE,
)
TEST_OR_DOC_FILE_RE = re.compile(
    r"(?:^|/)(?:tests?|__tests__|docs?)/|\.md$|(?:[._-](?:test|spec)\.)|(?:_test\.go$)",
    re.IGNORECASE,
)
LOCKSTEP_GROUP_RE = re.compile(r"\bLOCKSTEP-[A-Z0-9_-]+-PR\d+\b", re.IGNORECASE)


def _norm_repo(slug: str) -> str:
    return re.sub(r"^WORLD-OF-METARANG/", "", str(slug or "").strip(), flags=re.IGNORECASE)


def _upper_token(slug: str) -> str:
    return re.sub(r"[^A-Z0-9]+", "", _norm_repo(slug).upper()) or "REPO"


def build_lockstep_group_uid(upstream_repo: str, pr_number: int) -> str:
    return f"LOCKSTEP-{_upper_token(upstream_repo)}-PR{int(pr_number or 0)}"


def build_sync_task_uid(upstream_repo: str, consumer_repo: str, pr_number: int) -> str:
    return f"MR-SYNC-{_upper_token(upstream_repo)}-TO-{_upper_token(consumer_repo)}-PR{int(pr_number or 0)}"


def load_consumer_graph(topology_edges_path: str | pathlib.Path | None = None) -> dict[str, list[str]]:
    """Merge canonical provider->consumer graph with live repo-topology edges.json if present."""
    graph: dict[str, set[str]] = {k: set(v) for k, v in DEFAULT_CONSUMER_GRAPH.items()}
    if topology_edges_path:
        p = pathlib.Path(topology_edges_path)
        if p.is_file():
            try:
                doc = json.loads(p.read_text(encoding="utf-8"))
                for edge in doc.get("edges") or []:
                    src = _norm_repo(edge.get("source") or "")
                    tgt = _norm_repo(edge.get("target") or "")
                    rel = str(edge.get("relation_type") or "").lower()
                    if not src or not tgt or src == tgt:
                        continue
                    if rel in ("consumes_api", "consumes_contract", "depends_on_sdk", "embeds_or_integrates"):
                        if tgt in graph and src in CLIENT_CONSUMER_REPOS:
                            graph[tgt].add(src)
            except Exception:
                pass
    return {k: sorted(v) for k, v in graph.items()}


def _split_patch_lines(patch: str) -> tuple[list[str], list[str]]:
    added: list[str] = []
    removed: list[str] = []
    for line in (patch or "").splitlines():
        if line.startswith("+") and not line.startswith("+++"):
            added.append(line[1:])
        elif line.startswith("-") and not line.startswith("---"):
            removed.append(line[1:])
    return added, removed


def _extract_routes(lines: list[str]) -> set[str]:
    found: set[str] = set()
    for ln in lines:
        for pat in ROUTE_PATTERNS:
            m = pat.search(ln)
            if m:
                if len(m.groups()) == 2:
                    found.add(f"{m.group(1).upper()} {m.group(2)}")
                else:
                    found.add(m.group(1))
    return found


def detect_breaking_contract_changes(
    repo: str,
    files: list[dict[str, Any]],
    pr_title: str = "",
    pr_body: str = "",
) -> dict[str, Any]:
    """Inspect changed files/patches for breaking public API, DTO, auth/CORS/CSP, proto, ABI, or SDK changes."""
    clean_repo = _norm_repo(repo)
    breaking_changes: list[dict[str, Any]] = []
    additive_surfaces: list[str] = []

    for f in files or []:
        fname = str(f.get("filename") or "")
        status = str(f.get("status") or "")
        patch = str(f.get("patch") or "")
        if not fname or TEST_OR_DOC_FILE_RE.search(fname):
            continue

        is_surface = bool(CONTRACT_SURFACE_FILE_RE.search(fname)) or fname.endswith(
            (".proto", ".openapi.yaml", ".openapi.json")
        )
        if not is_surface:
            continue

        additive_surfaces.append(fname)
        added, removed = _split_patch_lines(patch)
        added_blob = "\n".join(added)

        # 1. Deleted public contract/API route file
        if status == "removed" and (
            fname.endswith((".proto", "route.ts", "route.js"))
            or re.search(r"(?:^|/)(?:abis|contracts|openapi|routes|handlers|controllers)/", fname, re.IGNORECASE)
        ):
            breaking_changes.append({
                "kind": "CONTRACT_FILE_REMOVED",
                "file": fname,
                "symbol": fname,
                "detail_en": f"Removed public contract/API surface file `{fname}` without compatibility shim.",
                "detail_fa": f"فایل سطح قرارداد/API عمومی `{fname}` بدون لایه سازگاری حذف شده است.",
            })
            continue

        # 2. REST/HTTP route removal or rename without preserving alias
        removed_routes = _extract_routes(removed)
        added_routes = _extract_routes(added)
        for rt in sorted(removed_routes - added_routes):
            path_only = rt.split(" ", 1)[-1]
            # If the exact path still appears in added lines (e.g., backward-compatible alias/redirect), allow
            if path_only in added_blob:
                continue
            breaking_changes.append({
                "kind": "HTTP_ROUTE_BREAKING",
                "file": fname,
                "symbol": rt,
                "detail_en": f"Removed or renamed HTTP route `{rt}` in `{fname}` without backward-compatible alias.",
                "detail_fa": f"مسیر HTTP `{rt}` در فایل `{fname}` بدون حفظ مسیر سازگار (Alias/Redirect) حذف یا تغییر نام داده شده است.",
            })

        # 3. Go struct JSON DTO field removal/rename
        if fname.endswith(".go"):
            rem_tags = set(GO_JSON_TAG_RE.findall("\n".join(removed)))
            add_tags = set(GO_JSON_TAG_RE.findall(added_blob))
            for tag in sorted(rem_tags - add_tags):
                if tag == "-":
                    continue
                breaking_changes.append({
                    "kind": "DTO_FIELD_BREAKING",
                    "file": fname,
                    "symbol": f"json:{tag}",
                    "detail_en": f"Removed or renamed Go JSON DTO field `{tag}` in `{fname}`.",
                    "detail_fa": f"فیلد خروجی JSON به نام `{tag}` در `{fname}` حذف یا تغییر نام یافته است.",
                })

        # 4. TypeScript exported SDK symbol / DTO property removal
        if fname.endswith((".ts", ".tsx", ".mjs", ".js")) and re.search(
            r"(?:^|/)(?:src/contracts|src/sso|src/web3|src/i18n|dto|types|api|sdk)", fname, re.IGNORECASE
        ):
            rem_exports = {m.group(1) for ln in removed for m in [TS_EXPORT_RE.match(ln)] if m}
            add_exports = {m.group(1) for ln in added for m in [TS_EXPORT_RE.match(ln)] if m}
            for sym in sorted(rem_exports - add_exports):
                breaking_changes.append({
                    "kind": "SDK_EXPORT_BREAKING",
                    "file": fname,
                    "symbol": sym,
                    "detail_en": f"Removed or renamed exported SDK/contract symbol `{sym}` in `{fname}`.",
                    "detail_fa": f"نماد عمومی صادرشده `{sym}` در `{fname}` حذف یا تغییر نام یافته است.",
                })
            rem_props = {m.group(1) for ln in removed for m in [TS_PROP_RE.match(ln)] if m}
            add_props = {m.group(1) for ln in added for m in [TS_PROP_RE.match(ln)] if m}
            for prop in sorted(rem_props - add_props):
                if prop in ("return", "const", "let", "var", "if", "for", "switch", "case"):
                    continue
                if re.search(rf"\b{re.escape(prop)}\??\s*:", added_blob):
                    continue
                breaking_changes.append({
                    "kind": "DTO_PROP_BREAKING",
                    "file": fname,
                    "symbol": prop,
                    "detail_en": f"Removed or renamed TypeScript contract property `{prop}` in `{fname}`.",
                    "detail_fa": f"فیلد قراردادی TypeScript به نام `{prop}` در `{fname}` حذف یا تغییر نام یافته است.",
                })

        # 5. gRPC .proto RPC / message / field number breaking change
        if fname.endswith(".proto"):
            rem_rpcs = {m.group(1) for ln in removed for m in [PROTO_RPC_RE.match(ln)] if m}
            add_rpcs = {m.group(1) for ln in added for m in [PROTO_RPC_RE.match(ln)] if m}
            for rpc_name in sorted(rem_rpcs - add_rpcs):
                breaking_changes.append({
                    "kind": "PROTO_RPC_BREAKING",
                    "file": fname,
                    "symbol": f"rpc {rpc_name}",
                    "detail_en": f"Removed or renamed gRPC method `{rpc_name}` in `{fname}`.",
                    "detail_fa": f"متد gRPC به نام `{rpc_name}` در `{fname}` حذف یا تغییر نام یافته است.",
                })
            rem_fields = {(m.group(1), m.group(2)) for ln in removed for m in [PROTO_FIELD_RE.match(ln)] if m}
            add_fields = {(m.group(1), m.group(2)) for ln in added for m in [PROTO_FIELD_RE.match(ln)] if m}
            for field_name, field_num in sorted(rem_fields - add_fields):
                breaking_changes.append({
                    "kind": "PROTO_FIELD_BREAKING",
                    "file": fname,
                    "symbol": f"{field_name}={field_num}",
                    "detail_en": f"Changed/removed protobuf field `{field_name} = {field_num}` in `{fname}`.",
                    "detail_fa": f"فیلد پروتوباف `{field_name} = {field_num}` در `{fname}` حذف یا تغییر شماره داده است.",
                })

        # 6. Solidity ABI function/event removal
        if fname.endswith(".json") and "abi" in fname.lower():
            rem_abi = set(SOL_ABI_NAME_RE.findall("\n".join(removed)))
            add_abi = set(SOL_ABI_NAME_RE.findall(added_blob))
            for fn_name in sorted(rem_abi - add_abi):
                breaking_changes.append({
                    "kind": "ABI_SYMBOL_BREAKING",
                    "file": fname,
                    "symbol": fn_name,
                    "detail_en": f"Removed ABI symbol `{fn_name}` in `{fname}`.",
                    "detail_fa": f"نماد ABI به نام `{fn_name}` در `{fname}` حذف شده است.",
                })

        # 7. Auth / CORS / Cookie / CSP tightening on API or frontend config
        if any(AUTH_CORS_CSP_RE.search(ln) for ln in removed) or (
            fname.endswith("next.config.js") and any("Content-Security-Policy" in ln for ln in added)
        ):
            for ln in added:
                if "Content-Security-Policy" in ln and "form-action 'self'" in ln and "irpsc.com" not in ln and "metarang.com" not in ln:
                    # Flag only if strictly tightening cross-origin SSO form submissions on a frontend
                    if clean_repo in ("web-nextjs", "sso-web", "app-reactjs", "shop-3d-web", "faqhub-web"):
                        breaking_changes.append({
                            "kind": "CSP_SSO_ORIGIN_TIGHTENING",
                            "file": fname,
                            "symbol": "CSP:form-action",
                            "detail_en": f"Strict `form-action 'self'` in `{fname}` may block cross-origin SSO redirects (`accounts.irpsc.com`).",
                            "detail_fa": f"سیاست `form-action 'self'` در `{fname}` ممکن است ارسال فرم/احراز هویت میان‌دامنه‌ای (`accounts.irpsc.com`) را مسدود کند.",
                        })
            for ln in removed:
                if re.search(r"Access-Control-Allow-Origin|Set-Cookie|X-MetaRang-|Authorization", ln, re.IGNORECASE):
                    if not any(re.search(r"Access-Control-Allow-Origin|Set-Cookie|X-MetaRang-|Authorization", a, re.IGNORECASE) for a in added):
                        breaking_changes.append({
                            "kind": "AUTH_CORS_BREAKING",
                            "file": fname,
                            "symbol": "Auth/CORS",
                            "detail_en": f"Removed Auth/CORS header handling in `{fname}` without backward-compatible fallback.",
                            "detail_fa": f"پیکربندی هدر Auth/CORS در `{fname}` بدون جایگزین سازگار حذف شده است.",
                        })
                        break

    has_compat_adapter = bool(
        re.search(r"backward[- ]?compat|compat[- ]?adapter|deprecated alias|non-breaking adapter", f"{pr_title}\n{pr_body}", re.IGNORECASE)
    )
    return {
        "repo": clean_repo,
        "contract_surface_touched": len(additive_surfaces) > 0,
        "touched_surface_files": sorted(set(additive_surfaces)),
        "breaking_changes": breaking_changes,
        "has_breaking_changes": len(breaking_changes) > 0,
        "has_backward_compat_adapter": has_compat_adapter,
    }


def evaluate_consumer_arbiters(context: dict[str, Any]) -> dict[str, Any]:
    """Evaluate dynamic downstream consumer arbiters (`arbiter:consumer:<repo>`) & Lockstep parallel merge gate."""
    repo = _norm_repo(context.get("repo") or "")
    pr_number = int(context.get("pr_number") or context.get("prNumber") or 0)
    pr_title = str(context.get("pr_title") or context.get("prTitle") or "")
    pr_body = str(context.get("pr_body") or context.get("prBody") or "")
    files = list(context.get("files") or [])
    companion_prs: dict[str, dict[str, Any]] = dict(context.get("companion_prs") or context.get("companionPrs") or {})
    consumer_graph = context.get("consumer_graph") or load_consumer_graph(context.get("topology_edges_path"))

    impacted_consumers = list(consumer_graph.get(repo) or [])
    explicit_consumers = context.get("impacted_consumers")
    if isinstance(explicit_consumers, list) and explicit_consumers:
        impacted_consumers = [_norm_repo(c) for c in explicit_consumers if _norm_repo(c)]

    analysis = detect_breaking_contract_changes(repo, files, pr_title, pr_body)
    explicit_lockstep = LOCKSTEP_GROUP_RE.search(f"{pr_title}\n{pr_body}")
    lockstep_group_uid = (
        explicit_lockstep.group(0).upper()
        if explicit_lockstep
        else build_lockstep_group_uid(repo, pr_number)
    )

    votes: list[dict[str, Any]] = []
    required_sync_issues: list[dict[str, Any]] = []

    if not impacted_consumers or not analysis["contract_surface_touched"]:
        return {
            "repo": repo,
            "lockstep_group_uid": lockstep_group_uid,
            "lockstep_status": "NOT_APPLICABLE",
            "analysis": analysis,
            "votes": votes,
            "required_sync_issues": required_sync_issues,
        }

    # For breaking changes without backward-compatible adapter, require green lockstep companion PRs
    if analysis["has_breaking_changes"] and not analysis["has_backward_compat_adapter"]:
        # Limit virtual consumer arbiters to impacted downstream consumers (prioritize web-nextjs, app-reactjs, world-3d-client first)
        priority_order = ("web-nextjs", "app-reactjs", "world-3d-client", "sso-web", "shop-3d-web", "faqhub-web", "map-web", "admin-panel", "shared-sdk")
        ordered_consumers = sorted(
            impacted_consumers,
            key=lambda c: (priority_order.index(c) if c in priority_order else 99, c),
        )
        all_lockstep_green = True
        deltas_summary = "; ".join(f"{bc['kind']}:{bc['symbol']} ({bc['file']})" for bc in analysis["breaking_changes"][:5])

        for consumer in ordered_consumers:
            arbiter_id = f"arbiter:consumer:{consumer}"
            sync_uid = build_sync_task_uid(repo, consumer, pr_number)
            comp = companion_prs.get(consumer) or {}
            comp_pr_num = comp.get("pr_number") or comp.get("prNumber")
            comp_green = bool(comp_pr_num) and bool(comp.get("ci_passed") or comp.get("ciPassed")) and bool(
                comp.get("contract_health_passed", comp.get("contractHealthPassed", True))
            )

            if comp_green:
                votes.append({
                    "arbiter": arbiter_id,
                    "consumer_repo": consumer,
                    "domain": f"Downstream Consumer Compatibility ({consumer})",
                    "domainFa": f"سازگاری مخزن مصرف‌کننده ({consumer})",
                    "vote": "APPROVE",
                    "ruleCodes": ["LOCKSTEP_READY"],
                    "evidence": f"`LOCKSTEP_READY`: `{lockstep_group_uid}` · Companion `{consumer}#{comp_pr_num}` green",
                    "reasons": [
                        f"Coordinated lockstep companion PR `{consumer}#{comp_pr_num}` is green and passes cross-repo-contract-health under `{lockstep_group_uid}`."
                    ],
                    "reasonsFa": [
                        f"پول‌ریکوئست همگام `{consumer}#{comp_pr_num}` تحت گروه `{lockstep_group_uid}` سبز بوده و سازگاری قرارداد تأیید شد (آماده ادغام موازی)."
                    ],
                    "findings": [],
                })
            else:
                all_lockstep_green = False
                sync_spec = {
                    "upstream_repo": repo,
                    "upstream_pr_number": pr_number,
                    "consumer_repo": consumer,
                    "sync_task_uid": sync_uid,
                    "lockstep_group_uid": lockstep_group_uid,
                    "title": f"[{sync_uid}] همگام‌سازی اجباری قرارداد {repo}#{pr_number} در مخزن مصرف‌کننده {consumer} ({lockstep_group_uid}) | رزومه بین الملل متن باز",
                    "breaking_changes": analysis["breaking_changes"],
                }
                required_sync_issues.append(sync_spec)
                finding = {
                    "ruleCode": "CONS-01",
                    "evidence": f"`{lockstep_group_uid}` · {deltas_summary}",
                    "reasonEn": (
                        f"Breaking API/Contract impact detected for downstream consumer `{consumer}` "
                        f"({deltas_summary}) without a backward-compatible adapter or green companion PR under `{lockstep_group_uid}`."
                    ),
                    "reasonFa": (
                        f"تغییر ناسازگار API/قرارداد با ریسک شکست مخزن مصرف‌کننده `{consumer}` شناسایی شد ({deltas_summary}) "
                        f"و آداپتور سازگار یا PR همگام سبز با شناسه `{lockstep_group_uid}` وجود ندارد."
                    ),
                    "remediationEn": (
                        f"Either preserve a backward-compatible adapter/alias in `{repo}`, OR open and turn green the companion PR in `WORLD-OF-METARANG/{consumer}` "
                        f"referencing `{sync_uid}` and `Lockstep-Group-UID: {lockstep_group_uid}` to unlock `LOCKSTEP_READY` parallel merge."
                    ),
                    "remediationFa": (
                        f"یا آداپتور سازگار (Backward-Compatible) در `{repo}` اضافه کنید، یا PR همراه را در `WORLD-OF-METARANG/{consumer}` "
                        f"با ارجاع به `{sync_uid}` و `Lockstep-Group-UID: {lockstep_group_uid}` سبز کنید تا وضعیت `LOCKSTEP_READY` فعال شود."
                    ),
                }
                votes.append({
                    "arbiter": arbiter_id,
                    "consumer_repo": consumer,
                    "domain": f"Downstream Consumer Compatibility ({consumer})",
                    "domainFa": f"سازگاری مخزن مصرف‌کننده ({consumer})",
                    "vote": "VETO",
                    "ruleCodes": ["CONS-01"],
                    "evidence": f"`CONS-01`: {finding['evidence']}",
                    "reasons": [finding["reasonEn"]],
                    "reasonsFa": [finding["reasonFa"]],
                    "findings": [finding],
                })

        return {
            "repo": repo,
            "lockstep_group_uid": lockstep_group_uid,
            "lockstep_status": "LOCKSTEP_READY" if all_lockstep_green else "LOCKSTEP_BLOCKED",
            "analysis": analysis,
            "votes": votes,
            "required_sync_issues": required_sync_issues,
        }

    # Contract surface touched but purely additive / backward-compatible
    for consumer in impacted_consumers[:3]:
        votes.append({
            "arbiter": f"arbiter:consumer:{consumer}",
            "consumer_repo": consumer,
            "domain": f"Downstream Consumer Compatibility ({consumer})",
            "domainFa": f"سازگاری مخزن مصرف‌کننده ({consumer})",
            "vote": "APPROVE",
            "ruleCodes": ["CONS-PASS"],
            "evidence": f"`CONS-PASS`: Additive/compatible contract update ({len(analysis['touched_surface_files'])} file(s))",
            "reasons": [f"Contract surface update in `{repo}` is additive/backward-compatible for `{consumer}`."],
            "reasonsFa": [f"تغییر سطح قرارداد در `{repo}` افزایشی/سازگار با مخزن مصرف‌کننده `{consumer}` است."],
            "findings": [],
        })
    return {
        "repo": repo,
        "lockstep_group_uid": lockstep_group_uid,
        "lockstep_status": "BACKWARD_COMPATIBLE",
        "analysis": analysis,
        "votes": votes,
        "required_sync_issues": [],
    }
