"""
104 職缺搜尋工具

openapi/5 — 人力銀行 Open API
Base URL: https://apis.104api.com.tw/jobs/1.0
Auth: Bearer Token（scope: c_job）
說明：查詢 104 公開職缺列表，分頁總上限 3000 筆
"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from config.settings import get_headers, get_url, SCOPE_JOBS
from tools.base_tool import api_get


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def search_jobs(
    keyword: Optional[str] = Field(default=None, description="關鍵字（職稱、公司、技能等），最長 50 字"),
    ro: Optional[int] = Field(
        default=None,
        description="工作性質：0=全部, 1=全職, 2=兼職, 3=高階, 4=派遣",
    ),
    area: Optional[str] = Field(
        default=None,
        description="地區代碼（逗號分隔多個，e.g. 6001001001,6001001002）",
    ),
    jobcat: Optional[str] = Field(
        default=None,
        description="職務類別代碼（逗號分隔，最多 10 項）",
    ),
    indcat: Optional[str] = Field(
        default=None,
        description="公司產業代碼（逗號分隔，最多 5 項）",
    ),
    edu: Optional[int] = Field(
        default=None,
        description="學歷要求：1=高中職以下, 2=高中職, 3=專科, 4=大學, 5=碩士, 6=博士",
    ),
    jobexp: Optional[str] = Field(
        default=None,
        description="工作年資：1=1年以下, 3=1-3年, 5=3-5年, 10=5-10年, 99=10年以上",
    ),
    wktm: Optional[int] = Field(
        default=None,
        description="工時：1=日班, 2=夜班, 3=日夜輪班, 4=假日班, 5=大夜班",
    ),
    rostatus: Optional[int] = Field(
        default=None,
        description="遠端工作：0=不限, 1=遠端, 2=部分遠端",
    ),
    lat: Optional[float] = Field(default=None, description="搜尋中心緯度（地理搜尋，需同時提供 lon 與 dist）"),
    lon: Optional[float] = Field(default=None, description="搜尋中心經度"),
    dist: Optional[int] = Field(default=None, description="搜尋半徑（公里）"),
    page: Optional[int] = Field(default=1, description="頁碼，從 1 開始"),
    pageSize: Optional[int] = Field(default=20, description="每頁筆數，最大值視 API 設定"),
    order: Optional[int] = Field(default=None, description="排序方式代碼"),
    asc: Optional[int] = Field(default=None, description="0=降冪（預設）, 1=升冪"),
) -> dict:
    """
    搜尋 104人力銀行公開職缺。
    不需 API KEY 即可了解可用參數；實際呼叫需要 API_104_CLIENT_ID 與 API_104_CLIENT_SECRET
    且已申請 c_job scope。

    回傳：職缺列表（含 jobNo、jobName、custNo、custName、salaryDesc、
    appearDate、link.job 等）以及 _meta（total、page）。
    """
    try:
        headers = get_headers(SCOPE_JOBS)
    except RuntimeError as exc:
        return {"error": str(exc), "code": 401}

    url = get_url("jobs", endpoint_key="search_jobs")
    params = {
        "keyword": keyword,
        "ro": ro,
        "area": area,
        "jobcat": jobcat,
        "indcat": indcat,
        "edu": edu,
        "jobexp": jobexp,
        "wktm": wktm,
        "rostatus": rostatus,
        "lat": lat,
        "lon": lon,
        "dist": dist,
        "page": page,
        "pageSize": pageSize,
        "order": order,
        "asc": asc,
    }

    result = api_get(url, headers=headers, params=params)

    # 標準化 _meta 分頁資訊
    if "data" in result and isinstance(result.get("data"), dict):
        meta = result["data"].pop("_meta", {})
        result.setdefault("_meta", {
            "total": meta.get("total"),
            "page": meta.get("page"),
        })

    return result
