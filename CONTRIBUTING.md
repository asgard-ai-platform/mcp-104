# Contributing to mcp-104

Thank you for your interest in contributing!

## Getting Started

1. Fork and clone the repository
2. Set up your environment:

```bash
uv venv && source .venv/bin/activate
uv pip install -e .
cp .env.example .env
# 填入從 104 開發者平台申請的 client_id 與 client_secret
```

3. Verify the setup:

```bash
python3 scripts/auth/test_connection.py
```

## Adding New Tools

### Phase 2+ 工具

1. 確認對應 API 的 scope 名稱（見 `_spec/api-tools-list.md`）
2. 確認 API 已向 104 申請並取得對應 scope
3. 在 `config/settings.py` 補充 `BASE_URLS` 與 `ENDPOINTS`
4. 在對應的 `tools/{domain}_tools.py` 新增 tool function
5. 遵循現有 pattern：
   - `@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))`
   - 同步 `def`，不使用 `async def`
   - 回傳 `dict`，永遠不 raise exception
   - 參數使用 `pydantic.Field(description=...)`
   - 錯誤時回傳 `{"error": str(exc), "code": N}`
6. 在 `mcp_server.py` 加入新模組的 import
7. 在 `tests/test_all_tools.py` 加入 E2E 測試
8. 更新 `CHANGELOG.md`

## Running Tests

```bash
# Unit tests（不需要 API KEY）
python3 -m pytest _tests/test_tools_mock.py -v

# E2E tests（需要真實 API KEY + 對應 scope）
API_104_CLIENT_ID=xxx API_104_CLIENT_SECRET=yyy RUN_E2E=1 python3 tests/test_all_tools.py
```

## OAuth2 Scope 申請

| Phase | Scope | 申請說明 |
|-------|-------|---------|
| Phase 1 | `c_job` | 公開職缺搜尋 |
| Phase 1 | `career_guidelamp` | 升學就業地圖 |
| Phase 2 | `job` | 雇主職務管理（需為雇主帳號） |
| Phase 2 | `ehrweb_resume` | 主應配對履歷（需購買服務） |
| Phase 3 | `salary_collego` | 薪資情報 |

申請入口：https://developers.104.com.tw/

## Commit Messages

使用 conventional commits：`feat:`, `fix:`, `docs:`, `test:`, `chore:`
