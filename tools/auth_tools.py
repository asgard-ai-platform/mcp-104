"""
104 認證工具 — OAuth2 token 換發

openapi/0 — 認證授權
Token URL: https://apis.104api.com.tw/oauth2/token
"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from config.settings import CLIENT_ID, CLIENT_SECRET, TOKEN_URL, SCOPE_JOBS, SCOPE_GUIDELAMP
from tools.base_tool import api_post_form


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, openWorldHint=True))
def get_access_token(
    scope: str = Field(
        description=(
            "申請 token 的 API scope。不同 scope 對應不同的 API 群組：\n"
            "  - c_job           → 人力銀行 Open API（職缺搜尋）\n"
            "  - career_guidelamp→ 升學就業地圖 API\n"
            "  - job             → Job API v1.1（雇主職務管理）\n"
            "  - ehrweb_resume   → Ehrweb Resume API（履歷查詢）\n"
            "  - salary_collego  → 薪資情報 API"
        )
    ),
    grant_type: Optional[str] = Field(
        default="client_credentials",
        description="OAuth2 grant type，固定使用 client_credentials",
    ),
) -> dict:
    """
    以 client_id + client_secret 換發指定 scope 的 access token。
    回傳 access_token、token_type、expires_in（秒）。
    若環境變數未設定則回傳 error。
    """
    if not CLIENT_ID or not CLIENT_SECRET:
        return {
            "error": "API_104_CLIENT_ID 或 API_104_CLIENT_SECRET 未設定",
            "code": 401,
            "hint": "請在 .env 中設定 API_104_CLIENT_ID 與 API_104_CLIENT_SECRET",
        }

    result = api_post_form(
        url=TOKEN_URL,
        data={
            "grant_type": grant_type or "client_credentials",
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "scope": scope,
        },
    )

    # 若成功，附上 scope 資訊
    if "access_token" in result:
        result["scope_requested"] = scope

    return result
