"""
104 升學就業地圖工具

openapi/8 — 升學就業地圖 API
Base URL: https://apis.104api.com.tw/career_guidelamp/1.0
Auth: Bearer Token（scope: career_guidelamp）
說明：查詢特定校系的就業職務分佈
"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from config.settings import get_headers, get_url, SCOPE_GUIDELAMP
from tools.base_tool import api_get


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_major_job_distribution(
    schoolId: str = Field(
        description="學校 ID（由 104 升學地圖系統定義，e.g. 國立台灣大學的 ID）"
    ),
    majorId: str = Field(
        description="科系 ID（由 104 升學地圖系統定義，對應特定院系）"
    ),
    exp: Optional[str] = Field(
        default=None,
        description="年資篩選（可選，e.g. '1' = 1年以下, '3' = 1-3年）",
    ),
) -> dict:
    """
    查詢指定校系的就業職務分佈（升學就業地圖 API）。
    需已申請 career_guidelamp scope。

    回傳：各職類的就業人數比例與相關統計，
    可用於了解特定科系畢業生的職涯走向。
    """
    try:
        headers = get_headers(SCOPE_GUIDELAMP)
    except RuntimeError as exc:
        return {"error": str(exc), "code": 401}

    url = get_url("career_guidelamp", endpoint_key="major_job_distribution")
    params = {
        "schoolId": schoolId,
        "majorId": majorId,
        "exp": exp,
    }

    return api_get(url, headers=headers, params=params)
