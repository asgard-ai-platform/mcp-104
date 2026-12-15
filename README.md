# MCP 104

[![PyPI version](https://img.shields.io/pypi/v/mcp-104-openapi)](https://pypi.org/project/mcp-104-openapi/)
[![Python versions](https://img.shields.io/pypi/pyversions/mcp-104-openapi)](https://pypi.org/project/mcp-104-openapi/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/asgard-ai-platform/mcp-104)](https://github.com/asgard-ai-platform/mcp-104/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/asgard-ai-platform/mcp-104)](https://github.com/asgard-ai-platform/mcp-104/issues)
[![GitHub last commit](https://img.shields.io/github/last-commit/asgard-ai-platform/mcp-104)](https://github.com/asgard-ai-platform/mcp-104/commits/main)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)

[繁體中文](README.zh-TW.md)

An open-source [MCP (Model Context Protocol)](https://modelcontextprotocol.io/) server for the 104人力銀行 (104.com.tw) Open API. It provides tools for job search and education-to-employment mapping for AI agents such as Claude.

Part of the [Asgard AI Platform](https://github.com/asgard-ai-platform) open-source ecosystem.

## What This Does

- **3 tools** in Phase 1 covering public job search and education-to-employment mapping
- **OAuth2 per-scope token management** with automatic in-memory caching (1-hour TTL, refreshed 60 seconds before expiry)
- `search_jobs` and `get_major_job_distribution` are read-only (`readOnlyHint=True`)
- Phase-based roadmap: Phase 2 adds employer job management and resume API

## Quick Start

### Install

```bash
pip install mcp-104-openapi
```

Or use uvx (no install needed):

```bash
uvx mcp-104-openapi
```

Set your API credentials:

```bash
export API_104_CLIENT_ID=your_client_id
export API_104_CLIENT_SECRET=your_client_secret
```

### Use with Claude Code

Add the server via the Claude CLI:

```bash
claude mcp add --transport stdio mcp-104 -e API_104_CLIENT_ID=your_client_id -e API_104_CLIENT_SECRET=your_client_secret -- uvx mcp-104-openapi
```

### Use with Claude Desktop

Add to your `claude_desktop_config.json`:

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

### Get API Credentials

1. Register at [104 Developer Portal](https://developers.104.com.tw/)
2. Apply for the required OAuth2 scopes:
   - `c_job` — public job search
   - `career_guidelamp` — education-to-employment mapping

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `API_104_CLIENT_ID` | Yes | OAuth2 client ID from 104 Developer Portal |
| `API_104_CLIENT_SECRET` | Yes | OAuth2 client secret |

## Tools (3)

| Tool | Scope | Description |
|------|-------|-------------|
| `get_access_token` | — | Exchange client credentials for a scope-specific OAuth2 access token |
| `search_jobs` | `c_job` | Search public job listings on 104人力銀行 |
| `get_major_job_distribution` | `career_guidelamp` | Query job distribution for a specific college major |

## Roadmap

| Phase | Scope(s) | Tools | Status |
|-------|----------|-------|--------|
| **Phase 1** | `c_job`, `career_guidelamp` | 3 | Released |
| Phase 2 | `job`, `ehrweb_resume` | 13 | Planned |
| Phase 3 | `salary_collego` | 1 | Planned |
| Phase 4 | HR Max Auth | 13+ | Backlog |

## Per-Scope OAuth2 Design

All 104 APIs share the same token endpoint but require **different scopes** per API group.
The same `client_id` + `client_secret` can request tokens for multiple scopes, but each token only works for its designated API group.

Token URL: `POST https://apis.104api.com.tw/oauth2/token`

```python
# Example token request
{
  "grant_type": "client_credentials",
  "client_id": "...",
  "client_secret": "...",
  "scope": "c_job"   # or "career_guidelamp", "job", etc.
}
```

Tokens are automatically cached per scope and refreshed 60 seconds before expiry.

## Development

### Setup from Source

```bash
git clone https://github.com/asgard-ai-platform/mcp-104.git
cd mcp-104
uv venv && source .venv/bin/activate
uv pip install -e .
```

### Run Tests

```bash
# Run E2E tests (requires credentials)
API_104_CLIENT_ID=xxx API_104_CLIENT_SECRET=yyy RUN_E2E=1 python3 tests/test_all_tools.py

# Test connection
API_104_CLIENT_ID=xxx API_104_CLIENT_SECRET=yyy python3 scripts/auth/test_connection.py
```

## License

MIT — see [LICENSE](LICENSE)
