# MCP 104

[![PyPI version](https://img.shields.io/pypi/v/mcp-104-openapi)](https://pypi.org/project/mcp-104-openapi/)
[![Python versions](https://img.shields.io/pypi/pyversions/mcp-104-openapi)](https://pypi.org/project/mcp-104-openapi/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/asgard-ai-platform/mcp-104)](https://github.com/asgard-ai-platform/mcp-104/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/asgard-ai-platform/mcp-104)](https://github.com/asgard-ai-platform/mcp-104/issues)
[![GitHub last commit](https://img.shields.io/github/last-commit/asgard-ai-platform/mcp-104)](https://github.com/asgard-ai-platform/mcp-104/commits/main)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)

[English](README.md)

開源的 [MCP (Model Context Protocol)](https://modelcontextprotocol.io/) 伺服器，串接 104人力銀行（104.com.tw）Open API，提供職缺搜尋與升學就業地圖等工具，供 Claude 等 AI Agent 使用。

[Asgard AI Platform](https://github.com/asgard-ai-platform) 開源生態系的一部分。

## 功能特色

- **Phase 1 共 3 個工具**，涵蓋公開職缺搜尋與升學就業地圖
- **OAuth2 per-scope token 自動管理**，in-memory cache，TTL 1 小時，到期前 60 秒自動刷新
- `search_jobs` 與 `get_major_job_distribution` 皆為唯讀（`readOnlyHint=True`）
- 分 Phase 規劃：Phase 2 新增雇主職務管理與履歷查詢 API

## 快速開始

### 安裝

```bash
pip install mcp-104-openapi
```

或使用 uvx（免安裝）：

```bash
uvx mcp-104-openapi
```

設定 API 憑證：

```bash
export API_104_CLIENT_ID=your_client_id
export API_104_CLIENT_SECRET=your_client_secret
```

### 搭配 Claude Code 使用

透過 Claude CLI 加入伺服器：

```bash
claude mcp add --transport stdio mcp-104 -e API_104_CLIENT_ID=your_client_id -e API_104_CLIENT_SECRET=your_client_secret -- uvx mcp-104-openapi
```

### 搭配 Claude Desktop 使用

加入 `claude_desktop_config.json`：

```json
{
  "mcpServers": {
    "mcp-104": {
      "command": "uvx",
      "args": ["mcp-104-openapi"],
      "env": {
        "API_104_CLIENT_ID": "your_client_id",
        "API_104_CLIENT_SECRET": "your_client_secret"
      }
    }
  }
}
```

### 申請 API 憑證

1. 前往 [104 開發者平台](https://developers.104.com.tw/) 註冊
2. 申請所需的 OAuth2 scope：
   - `c_job` — 公開職缺搜尋
   - `career_guidelamp` — 升學就業地圖

### 環境變數

| 變數 | 必要 | 說明 |
|------|------|------|
| `API_104_CLIENT_ID` | 是 | 104 開發者平台的 OAuth2 client ID |
| `API_104_CLIENT_SECRET` | 是 | OAuth2 client secret |

## 工具（3）

| 工具 | Scope | 說明 |
|------|-------|------|
| `get_access_token` | — | 以 client_id + client_secret 換發指定 scope 的 OAuth2 access token |
| `search_jobs` | `c_job` | 搜尋 104人力銀行公開職缺 |
| `get_major_job_distribution` | `career_guidelamp` | 查詢特定校系的就業職務分佈 |

## 開發路線圖

| Phase | Scope | 工具數 | 狀態 |
|-------|-------|--------|------|
| **Phase 1** | `c_job`, `career_guidelamp` | 3 | 已發佈 |
| Phase 2 | `job`, `ehrweb_resume` | 13 | 規劃中 |
| Phase 3 | `salary_collego` | 1 | 規劃中 |
| Phase 4 | HR Max Auth | 13+ | 待評估 |

## Per-Scope OAuth2 設計說明

所有 104 API 共用同一個 token 端點，但每個 API 群組需要**不同的 scope**。
同一組 `client_id` + `client_secret` 可申請多個 scope 的 token，但每個 token 只能用於對應的 API 群組。

Token URL：`POST https://apis.104api.com.tw/oauth2/token`

Token 會依 scope 分別 cache，並在到期前 60 秒自動刷新。

## 開發

### 從原始碼安裝

```bash
git clone https://github.com/asgard-ai-platform/mcp-104.git
cd mcp-104
uv venv && source .venv/bin/activate
uv pip install -e .
```

### 執行測試

```bash
# E2E 測試（需真實憑證）
API_104_CLIENT_ID=xxx API_104_CLIENT_SECRET=yyy RUN_E2E=1 python3 tests/test_all_tools.py

# 測試連線
API_104_CLIENT_ID=xxx API_104_CLIENT_SECRET=yyy python3 scripts/auth/test_connection.py
```

## 授權

MIT — 詳見 [LICENSE](LICENSE)
