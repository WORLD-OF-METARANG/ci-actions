#!/usr/bin/env python3
"""Mint a short-lived GitHub App installation token for metarang-bot-1001[bot] (<= 140 LOC)."""
from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import time
import urllib.error
import urllib.request
from typing import Any

GITHUB_API = "https://api.github.com"


def _b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def build_app_jwt(app_id: str, private_key_pem: str, now: int | None = None) -> str:
    """Sign a short-lived RS256 GitHub App JWT (max 9 minutes)."""
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import padding

    ts = int(now if now is not None else time.time())
    header = _b64url(json.dumps({"alg": "RS256", "typ": "JWT"}, separators=(",", ":")).encode("utf-8"))
    payload = _b64url(
        json.dumps({"iat": ts - 60, "exp": ts + 540, "iss": str(app_id).strip()}, separators=(",", ":")).encode("utf-8")
    )
    signing_input = f"{header}.{payload}".encode("ascii")
    pem_bytes = private_key_pem.replace("\\n", "\n").encode("utf-8")
    private_key = serialization.load_pem_private_key(pem_bytes, password=None)
    signature = private_key.sign(signing_input, padding.PKCS1v15(), hashes.SHA256())
    return f"{header}.{payload}.{_b64url(signature)}"


def _gh_request(path: str, bearer: str, method: str = "GET", body: dict[str, Any] | None = None) -> dict[str, Any]:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(
        f"{GITHUB_API}{path}",
        data=data,
        method=method,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {bearer}",
            "User-Agent": "WORLD-OF-METARANG-BOT-1001-Executor",
            "X-GitHub-Api-Version": "2022-11-28",
            **({"Content-Type": "application/json"} if data is not None else {}),
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def resolve_org_installation_id(app_jwt: str, org: str = "WORLD-OF-METARANG") -> int:
    info = _gh_request(f"/orgs/{org}/installation", app_jwt, method="GET")
    return int(info["id"])


def mint_installation_token(
    app_id: str,
    private_key_pem: str,
    org: str = "WORLD-OF-METARANG",
    repositories: list[str] | None = None,
) -> dict[str, Any]:
    app_jwt = build_app_jwt(app_id, private_key_pem)
    installation_id = resolve_org_installation_id(app_jwt, org=org)
    payload: dict[str, Any] = {}
    if repositories:
        payload["repositories"] = [r.strip() for r in repositories if r.strip()]
    resp = _gh_request(
        f"/app/installations/{installation_id}/access_tokens",
        app_jwt,
        method="POST",
        body=payload or None,
    )
    return {
        "token": str(resp["token"]),
        "expires_at": str(resp.get("expires_at") or ""),
        "installation_id": installation_id,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Mint metarang-bot-1001[bot] GitHub App token.")
    parser.add_argument("--org", default="WORLD-OF-METARANG")
    parser.add_argument("--repos", default="", help="Comma-separated repository names to scope token.")
    args = parser.parse_args(argv)

    if str(os.environ.get("AUTONOMY_KILL_SWITCH", "false")).strip().lower() == "true":
        print("::error::AUTONOMY_KILL_SWITCH is true — refusing to mint BOT-1001 token.", file=sys.stderr)
        return 2

    app_id = os.environ.get("BOT_1001_APP_ID", "").strip()
    private_key = os.environ.get("BOT_1001_APP_PRIVATE_KEY", "").strip()
    if not app_id or not private_key:
        print("::error::BOT_1001_APP_ID and BOT_1001_APP_PRIVATE_KEY are required.", file=sys.stderr)
        return 1

    repos = [r.strip() for r in args.repos.split(",") if r.strip()]
    try:
        minted = mint_installation_token(app_id, private_key, org=args.org, repositories=repos or None)
    except urllib.error.HTTPError as exc:
        print(f"::error::GitHub App token exchange failed with HTTP {exc.code}", file=sys.stderr)
        return 1

    token = minted["token"]
    print(f"::add-mask::{token}")
    gh_output = os.environ.get("GITHUB_OUTPUT")
    if gh_output:
        with open(gh_output, "a", encoding="utf-8") as fh:
            fh.write(f"token={token}\n")
            fh.write(f"installation_id={minted['installation_id']}\n")
            fh.write(f"expires_at={minted['expires_at']}\n")
    print(f"[BOT-1001] Minted installation token for installation_id={minted['installation_id']} (expires {minted['expires_at']}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
