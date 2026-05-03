"""
HTTP 基礎設施 — 帶重試的 GET/POST 請求執行器

重試策略：
  - Query (GET, 唯讀)：retries=3，指數退避
  - Mutation (POST/PUT/PATCH/DELETE)：retries=1（不重試，避免重複操作）
"""
import time

import requests


def _retry_request(request_fn, retries: int = 3) -> dict:
    """
    帶重試的 HTTP 請求執行器。
    retries=1 表示不重試（mutation 類 tool 使用）。
    """
    for attempt in range(retries):
        try:
            response = request_fn()
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as exc:
            status = exc.response.status_code if exc.response else 0
            if status < 500 or attempt == retries - 1:
                body = ""
                try:
                    body = exc.response.text[:300] if exc.response else ""
                except Exception:
                    pass
                return {"error": str(exc), "code": status, "detail": body}
            time.sleep(2**attempt)
        except requests.exceptions.RequestException as exc:
            if attempt == retries - 1:
                return {"error": str(exc), "code": 0}
            time.sleep(2**attempt)
    return {"error": "Max retries exceeded", "code": 0}


def api_get(url: str, headers: dict, params: dict | None = None, retries: int = 3) -> dict:
    """GET 請求（唯讀查詢，預設 retries=3）"""
    clean_params = {k: v for k, v in (params or {}).items() if v is not None}

    def _req():
        return requests.get(url, headers=headers, params=clean_params, timeout=60)

    return _retry_request(_req, retries=retries)


def api_post(url: str, headers: dict, payload: dict | None = None, retries: int = 1) -> dict:
    """POST 請求（mutation 預設 retries=1）"""

    def _req():
        return requests.post(url, headers=headers, json=payload or {}, timeout=60)

    return _retry_request(_req, retries=retries)


def api_post_form(url: str, data: dict, headers: dict | None = None, retries: int = 1) -> dict:
    """Form-encoded POST（用於 OAuth2 token 端點）"""

    def _req():
        h = headers or {"Content-Type": "application/x-www-form-urlencoded"}
        return requests.post(url, data=data, headers=h, timeout=30)

    return _retry_request(_req, retries=retries)
