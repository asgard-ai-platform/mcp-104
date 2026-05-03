# CLAUDE.md

## 專案概覽
mcp-104 是 104人力銀行 Open API 的 MCP Server，Phase 1 提供 3 個工具：OAuth2 token 換發、公開職缺搜尋、升學就業地圖查詢。

## 架構
- **認證模式**: Mode A（OAuth2 client_credentials，Bearer Token，per-scope）
- **HTTP 方法**: GET（查詢） + POST form-encoded（token 換發）
- **入口**: `mcp_server.py`（stdio transport）
- **單例**: `app.py`（FastMCP）

## ⚠️ 重要設計：Per-Scope OAuth2
所有 104 API 共用 `POST https://apis.104api.com.tw/oauth2/token`，但每個 API 需要不同 scope：
- `c_job` → 人力銀行 Open API（職缺搜尋）
- `career_guidelamp` → 升學就業地圖 API
- `job` → Job API v1.1（Phase 2，雇主端）
- `ehrweb_resume` → Ehrweb Resume API（Phase 2）
- `salary_collego` → 薪資情報（Phase 3）

`config/settings.py` 實作 `_token_cache: dict[scope -> {token, expires_at}]`，到期前 60 秒自動刷新。

## 目錄結構
```
config/settings.py      — CLIENT_ID/SECRET、TOKEN_URL、BASE_URLS、ENDPOINTS、get_token/get_headers/get_url
tools/base_tool.py      — api_get() / api_post() / api_post_form() 共用 HTTP 邏輯（帶重試）
tools/auth_tools.py     — get_access_token（1 tool）
tools/job_search_tools.py — search_jobs（1 tool）
tools/education_tools.py  — get_major_job_distribution（1 tool）
```

## 常用命令
```bash
# 測試連線（需 API 憑證）
API_104_CLIENT_ID=xxx API_104_CLIENT_SECRET=yyy python3 scripts/auth/test_connection.py

# 單元測試（不需 API KEY）
python3 -m pytest _tests/test_tools_mock.py -v

# E2E 測試
API_104_CLIENT_ID=xxx API_104_CLIENT_SECRET=yyy RUN_E2E=1 python3 tests/test_all_tools.py

# 啟動 server
API_104_CLIENT_ID=xxx API_104_CLIENT_SECRET=yyy python3 mcp_server.py
```

## 環境變數
- `API_104_CLIENT_ID` — OAuth2 client ID（必要）
- `API_104_CLIENT_SECRET` — OAuth2 client secret（必要）

## 重要規則
- 所有查詢 tool：`readOnlyHint=True`
- 所有 tool 都是同步 `def`，不是 `async def`
- 參數用 `pydantic.Field(description=...)`
- 不 raise exception，回傳 `{"error": msg, "code": N}`
- `timeout=60` on all requests

## Phase 2+ 開發注意
- Job API（scope: `job`）、Resume API（scope: `ehrweb_resume`）需向 104 分別申請
- Resume API 有額外的 `104-Additional-Info` header，格式待確認
- HR Max（Phase 4）為企業系統，認證機制完全不同，需另立新模組
