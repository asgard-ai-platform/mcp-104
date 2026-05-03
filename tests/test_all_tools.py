"""
mcp-104 Phase 1 端對端測試（E2E）

需要設定環境變數：
  API_104_CLIENT_ID=xxx
  API_104_CLIENT_SECRET=yyy
  RUN_E2E=1

執行：
  API_104_CLIENT_ID=xxx API_104_CLIENT_SECRET=yyy RUN_E2E=1 python3 tests/test_all_tools.py

缺少憑證時所有測試自動 skip，CI 不視為失敗。
Unit mock 測試請見 _tests/test_tools_mock.py。
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import tools.auth_tools        # noqa: F401
import tools.job_search_tools  # noqa: F401
import tools.education_tools   # noqa: F401


# ──────────────────────────────────────────────
# E2E 測試（需真實 API KEY，RUN_E2E=1 才執行）
# ──────────────────────────────────────────────
_E2E_ENABLED = (
    os.environ.get("RUN_E2E") == "1"
    and bool(os.environ.get("API_104_CLIENT_ID"))
    and bool(os.environ.get("API_104_CLIENT_SECRET"))
)
_SKIP_MSG = "E2E 測試：需設定 RUN_E2E=1, API_104_CLIENT_ID, API_104_CLIENT_SECRET"


@unittest.skipUnless(_E2E_ENABLED, _SKIP_MSG)
class TestE2EPhase1(unittest.TestCase):
    def test_get_access_token_c_job(self):
        from tools.auth_tools import get_access_token
        result = get_access_token(scope="c_job")
        self.assertIn("access_token", result, f"E2E 取 token 失敗：{result}")

    def test_get_access_token_career_guidelamp(self):
        from tools.auth_tools import get_access_token
        result = get_access_token(scope="career_guidelamp")
        self.assertIn("access_token", result, f"E2E 取 career_guidelamp token 失敗：{result}")

    def test_search_jobs_python(self):
        from tools.job_search_tools import search_jobs
        result = search_jobs(keyword="Python", pageSize=5)
        self.assertNotIn("error", result, f"E2E search_jobs 失敗：{result}")

    def test_get_major_job_distribution(self):
        from tools.education_tools import get_major_job_distribution
        # 使用實際存在的學校/科系 ID（需依 104 資料確認）
        result = get_major_job_distribution(schoolId="001", majorId="CS001")
        self.assertNotIn("error", result, f"E2E get_major_job_distribution 失敗：{result}")


if __name__ == "__main__":
    unittest.main()

