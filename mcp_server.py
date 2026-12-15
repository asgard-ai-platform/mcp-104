"""
mcp-104 stdio 入口點

啟動方式：
  python mcp_server.py
  或
  mcp-104-openapi   （透過 pyproject.toml 安裝後）
"""
import sys
import os

# 確保 package root 在 sys.path 最前面
sys.path.insert(0, os.path.dirname(__file__))

from app import mcp  # noqa: E402 — 必須先設定 path

# 載入所有 Phase 1 tools（import side-effect 即完成註冊）
import tools.auth_tools        # noqa: F401
import tools.job_search_tools  # noqa: F401
import tools.education_tools   # noqa: F401


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
