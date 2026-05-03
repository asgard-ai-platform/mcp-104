"""
mcp-104 API 資料結構檢視工具

查詢各端點並印出回應結構，用於開發時了解資料格式。
用法:
  python scripts/auth/inspect_data_structure.py              # 檢視所有 Phase 1 端點
  python scripts/auth/inspect_data_structure.py search_jobs  # 只檢視指定端點
"""
import sys
import os
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from config.settings import get_headers, get_url, SCOPE_JOBS, SCOPE_GUIDELAMP
from tools.base_tool import api_get


def inspect(label: str, url: str, headers: dict, params: dict | None = None):
    print(f"\n{'='*60}")
    print(f"Endpoint: {label}")
    print(f"URL: {url}")
    print(f"Params: {params}")
    print(f"{'='*60}")

    result = api_get(url, headers=headers, params=params or {})

    if "error" in result:
        print(f"Error: {result['error']} (code={result.get('code')})")
        return

    print(json.dumps(result, ensure_ascii=False, indent=2)[:3000])
    if len(json.dumps(result)) > 3000:
        print("... (truncated)")


def main():
    target = sys.argv[1] if len(sys.argv) > 1 else None

    endpoints = {
        "search_jobs": {
            "url": get_url("jobs", endpoint_key="search_jobs"),
            "headers": get_headers(SCOPE_JOBS),
            "params": {"keyword": "Python", "pageSize": 2},
        },
        "major_job_distribution": {
            "url": get_url("career_guidelamp", endpoint_key="major_job_distribution"),
            "headers": get_headers(SCOPE_GUIDELAMP),
            "params": {"schoolId": "001", "majorId": "CS001"},
        },
    }

    if target:
        if target not in endpoints:
            print(f"Unknown endpoint: {target}. Available: {list(endpoints.keys())}")
            sys.exit(1)
        ep = endpoints[target]
        inspect(target, ep["url"], ep["headers"], ep.get("params"))
    else:
        for name, ep in endpoints.items():
            inspect(name, ep["url"], ep["headers"], ep.get("params"))


if __name__ == "__main__":
    main()
