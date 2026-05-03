"""
104人力銀行 API 設定模組

認證方式：OAuth2 client_credentials
所有 API 共用同一 token endpoint，但各 API 需要不同的 scope：
  - c_job           → 人力銀行 Open API（職缺搜尋）
  - career_guidelamp→ 升學就業地圖 API
  - job             → Job API v1.1（雇主職務管理，Phase 2）
  - ehrweb_resume   → Ehrweb Resume API（履歷查詢，Phase 2）
  - salary_collego  → 薪資情報 API（Phase 3）

環境變數：
  API_104_CLIENT_ID      - OAuth2 client_id
  API_104_CLIENT_SECRET  - OAuth2 client_secret
"""
import os
import time

import requests

# ──────────────────────────────────────────────
# Credentials（從環境變數讀取）
# ──────────────────────────────────────────────
CLIENT_ID: str = os.environ.get("API_104_CLIENT_ID", "")
CLIENT_SECRET: str = os.environ.get("API_104_CLIENT_SECRET", "")

# ──────────────────────────────────────────────
# Scope 常數
# ──────────────────────────────────────────────
SCOPE_JOBS = "c_job"
SCOPE_GUIDELAMP = "career_guidelamp"
SCOPE_JOB_API = "job"             # Phase 2
SCOPE_RESUME = "ehrweb_resume"    # Phase 2
SCOPE_SALARY = "salary_collego"   # Phase 3

# ──────────────────────────────────────────────
# Base URLs
# ──────────────────────────────────────────────
TOKEN_URL = "https://apis.104api.com.tw/oauth2/token"

BASE_URLS: dict[str, str] = {
    "jobs":          "https://apis.104api.com.tw/jobs/1.0",
    "career_guidelamp": "https://apis.104api.com.tw/career_guidelamp/1.0",
    "job_api":       "https://apis.104api.com.tw/job/1.1",      # Phase 2
    "ehrweb_resume": "https://apis.104api.com.tw/ehrweb_resume/1.0",  # Phase 2
    "collego":       "https://apis.104api.com.tw/collego/1.0",  # Phase 3
}

# ──────────────────────────────────────────────
# Endpoints（Phase 1）
# ──────────────────────────────────────────────
ENDPOINTS: dict[str, str] = {
    # openapi/5 — 人力銀行 Open API
    "search_jobs": "/jobs",
    # openapi/8 — 升學就業地圖 API
    "major_job_distribution": "/major/jobListV2",
}

# ──────────────────────────────────────────────
# Token Cache（per scope，in-memory，thread-safe 不需要因為 MCP 是單執行緒）
# ──────────────────────────────────────────────
_token_cache: dict[str, dict] = {}
_CACHE_BUFFER_SECS = 60  # 到期前 60 秒更新


def get_token(scope: str) -> str:
    """
    取得指定 scope 的 access token。
    自動快取（1 小時有效，到期前 60 秒更新）。
    缺少 CLIENT_ID / CLIENT_SECRET 時 raise RuntimeError。
    """
    if not CLIENT_ID or not CLIENT_SECRET:
        raise RuntimeError(
            "API_104_CLIENT_ID 與 API_104_CLIENT_SECRET 未設定。"
            "請在 .env 中設定這兩個環境變數。"
        )

    cached = _token_cache.get(scope)
    if cached and time.monotonic() < cached["expires_at"]:
        return cached["token"]

    resp = requests.post(
        TOKEN_URL,
        data={
            "grant_type": "client_credentials",
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "scope": scope,
        },
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        timeout=30,
    )
    resp.raise_for_status()
    payload = resp.json()
    access_token: str = payload["access_token"]
    expires_in: int = int(payload.get("expires_in", 3600))

    _token_cache[scope] = {
        "token": access_token,
        "expires_at": time.monotonic() + expires_in - _CACHE_BUFFER_SECS,
    }
    return access_token


def get_headers(scope: str) -> dict[str, str]:
    """取得含 Bearer Token 的 HTTP headers（自動取得 / 刷新 token）"""
    token = get_token(scope)
    return {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }


def get_url(base_key: str, endpoint_key: str | None = None, path: str = "") -> str:
    """
    組合完整 URL。
    - base_key: BASE_URLS 的 key
    - endpoint_key: ENDPOINTS 的 key（與 path 二擇一）
    - path: 直接指定路徑（如 '/jobs'）
    """
    base = BASE_URLS[base_key]
    if endpoint_key:
        return f"{base}{ENDPOINTS[endpoint_key]}"
    return f"{base}{path}"
