# Changelog

## [0.1.0] - 2026-05-04

### Added
- Initial Phase 1 release with 3 tools
- **Authentication tool (1)**: `get_access_token` — OAuth2 client_credentials token 換發（支援所有 scope）
- **Job search tool (1)**: `search_jobs` — 搜尋 104人力銀行公開職缺（scope: `c_job`）
- **Education tool (1)**: `get_major_job_distribution` — 查詢校系就業職務分佈（scope: `career_guidelamp`）
- Per-scope OAuth2 token cache with 1-hour TTL and 60-second pre-expiry refresh
- `_spec/api-tools-list.md` — 完整 API 清單（10 definitions、62 tools、4 phase 分類）
- `_spec/tool-manifest.json` — 結構化工具定義（Phase 1–4 全部 29 tools）
- `_spec/raw/` — 10 份原始 OpenAPI JSON spec
- Unit tests: 18 pass / 2 skip（E2E 需真實憑證）

### Design Notes
- Phase 1 僅實作唯讀查詢，最低申請 `c_job` + `career_guidelamp` 兩個 scope
- 各 scope 需分別向 104 開發者平台申請：https://developers.104.com.tw/
- HR Max API（Phase 4）使用完全不同的企業認證機制，待 Phase 4 另行實作
