"""
mcp-104 連線測試

驗證 API_104_CLIENT_ID 與 API_104_CLIENT_SECRET 是否有效，換發 c_job scope token。
用法: python scripts/auth/test_connection.py
"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from config.settings import CLIENT_ID, CLIENT_SECRET, get_token, get_headers, get_url, SCOPE_JOBS
from tools.base_tool import api_get


def main():
    print("Testing 104 API connection...")
    print(f"API_104_CLIENT_ID set: {'Yes' if CLIENT_ID else 'No ❌'}")
    print(f"API_104_CLIENT_SECRET set: {'Yes' if CLIENT_SECRET else 'No ❌'}")
    print()

    if not CLIENT_ID or not CLIENT_SECRET:
        print("❌ 請設定 API_104_CLIENT_ID 與 API_104_CLIENT_SECRET 環境變數")
        sys.exit(1)

    print(f"Requesting token for scope: {SCOPE_JOBS} ...")
    try:
        token = get_token(SCOPE_JOBS)
        print(f"✅ Token obtained (first 20 chars): {token[:20]}...")
    except Exception as exc:
        print(f"❌ Token request failed: {exc}")
        sys.exit(1)

    print()
    print("Testing search_jobs API call (keyword='Python', pageSize=1)...")
    headers = get_headers(SCOPE_JOBS)
    url = get_url("jobs", endpoint_key="search_jobs")
    result = api_get(url, headers=headers, params={"keyword": "Python", "pageSize": 1})

    if "error" in result:
        print(f"❌ API call failed: {result['error']}")
        sys.exit(1)

    print(f"✅ API call successful!")
    print(f"   Response keys: {list(result.keys())}")


if __name__ == "__main__":
    main()
