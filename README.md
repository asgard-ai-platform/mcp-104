# mcp-104

[![PyPI version](https://img.shields.io/pypi/v/mcp-104)](https://pypi.org/project/mcp-104/)
[![Python](https://img.shields.io/pypi/pyversions/mcp-104)](https://pypi.org/project/mcp-104/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub release](https://img.shields.io/github/v/release/asgard-ai-platform/mcp-104)](https://github.com/asgard-ai-platform/mcp-104/releases)
[![Publish to PyPI](https://github.com/asgard-ai-platform/mcp-104/actions/workflows/publish.yml/badge.svg)](https://github.com/asgard-ai-platform/mcp-104/actions/workflows/publish.yml)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)

MCP server for 104人力銀行 (104.com.tw) Open API. Provides tools for job search, career path analysis, and education-to-employment mapping for AI agents such as Claude.

[繁體中文](README.zh-TW.md)

Part of the [Asgard AI Platform](https://github.com/asgard-ai-platform) open-source ecosystem.

## Features

- **3 tools** in Phase 1 covering public job search and career guidance
- **OAuth2 per-scope token management** with automatic in-memory caching (1-hour TTL)
- All query tools are read-only with `readOnlyHint=True` annotations
- Phase-based roadmap: Phase 2 adds employer job management + resume API

## Tools (Phase 1)

| Tool | Scope | Description |
|------|-------|-------------|
| `get_access_token` | — | Exchange client credentials for OAuth2 access token |
| `search_jobs` | `c_job` | Search public job listings on 104人力銀行 |
| `get_major_job_distribution` | `career_guidelamp` | Query job distribution for a specific college major |

## Roadmap

| Phase | Scope(s) | Tools | Status |
|-------|----------|-------|--------|
| **Phase 1** | `c_job`, `career_guidelamp` | 3 | ✅ Released |
| Phase 2 | `job`, `ehrweb_resume` | 13 | Planned |
| Phase 3 | `salary_collego` | 1 | Planned |
| Phase 4 | HR Max Auth | 13+ | Backlog |

## Quick Start

### Install from PyPI

```bash
pip install mcp-104
```

### Or clone and install locally

```bash
git clone https://github.com/asgard-ai-platform/mcp-104.git
cd mcp-104
uv venv && source .venv/bin/activate
uv pip install -e .
```

### Claude Desktop / Claude Code

Add to your MCP configuration:

```json
{
  "mcpServers": {
    "mcp-104": {
      "command": "python3",
      "args": ["mcp_server.py"],
      "cwd": "/path/to/mcp-104",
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

```bash
# Run unit tests (no API key needed)
python3 -m pytest _tests/test_tools_mock.py -v

# Run E2E tests (requires credentials)
API_104_CLIENT_ID=xxx API_104_CLIENT_SECRET=yyy RUN_E2E=1 python3 tests/test_all_tools.py

# Test connection
API_104_CLIENT_ID=xxx API_104_CLIENT_SECRET=yyy python3 scripts/auth/test_connection.py
```

## License

MIT — see [LICENSE](LICENSE)
