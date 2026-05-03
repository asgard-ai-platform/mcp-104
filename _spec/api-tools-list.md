# mcp-104 — 104人力銀行 API 完整清單

> 爬取日期：2026-05-04  
> 資料來源：https://developers.104.com.tw/swagger-ui/swagger-ui-init.js  
> 官方文件：https://104ha-docs.gitbook.io/104-ha-openapi  
> 原始 spec：`_spec/raw/104_openapi_{id}.json`

---

## ⚠️ Scope 設計說明（重要）

所有 104 API 共用同一個 OAuth2 token endpoint，但每個 API 需申請不同的 **scope**。
不同 scope 需向 104 分別申請，開通後才能使用對應的 API 群組。
未來開發時需注意：**同一份 client_id + client_secret 可能因申請的 scope 不同，而能呼叫或不能呼叫特定 API。**

| Scope 名稱 | 對應 API | Phase |
|-----------|---------|-------|
| `c_job` | 人力銀行 Open API（公開職缺搜尋） | Phase 1 |
| `career_guidelamp` | 升學就業地圖 API | Phase 1 |
| `job` | Job API v1.1（雇主職務管理） | Phase 2 |
| `ehrweb_resume` | Ehrweb Resume API（履歷查詢） | Phase 2 |
| `salary_collego` | 薪資情報 API | Phase 3 |
| HR Max Token/API Key | 104 HR Max APIM（企業內部系統） | Phase 4 |

---

## Definition 清單（Select a definition）

| ID | 名稱 | OAS | Paths | Scope | Phase | 狀態 |
|----|------|-----|-------|-------|-------|------|
| 0  | 認證授權 | 3.0.0 | 1 | — (foundation) | **Phase 1** | `planned` |
| 5  | 人力銀行 Open API | 2.0 | 1 | `c_job` | **Phase 1** | `planned` |
| 8  | 升學就業地圖 API | 2.0 | 1 | `career_guidelamp` | **Phase 1** | `planned` |
| 3  | Job API v1.1 | 2.0 | 4 (8 ops) | `job` | **Phase 2** | `backlog` |
| 9  | Ehrweb Resume API | 2.0 | 5 | `ehrweb_resume` | **Phase 2** | `backlog` |
| 6  | 薪資情報 API | 2.0 | 1 | `salary_collego` | Phase 3 | `backlog` |
| 4  | HRM APIs（打卡） | 2.0 | 2 | HR Max Auth | Phase 4 | `backlog` |
| 7  | 104 HR Max APIM | 2.0 | 40 | HR Max Auth | Phase 4 | `backlog` |
| 11 | 104 eHRMS APIM | 2.0 | 6 | HR Max Auth | Phase 4 | `hold` |
| 10 | Internal APIM Test | 2.0 | 1 | — | — | `skip` |

**狀態說明：**
- `planned` — 已決定實作，列入 Phase 排程
- `backlog` — 已列入未來 Phase，尚未開始
- `hold` — 等待澄清（與其他 definition 重疊，需確認）
- `skip` — 確定不實作

---

## Phase 1 — 公開查詢（3 tools，scope: c_job + career_guidelamp）

> **設計原則**：唯讀查詢，最低權限。需申請 `c_job` 與 `career_guidelamp` 兩個 scope。

### openapi/0 — 認證授權（Auth Foundation）
Base URL: `https://apis.104api.com.tw`  
Auth: 無（此端點本身即為取得 token 所用）  
Request Content-Type: `application/x-www-form-urlencoded`  
Required fields: `grant_type`, `scope`, `client_id`, `client_secret`

| # | Method | Path | Summary | Tool Name | 狀態 |
|---|--------|------|---------|-----------|------|
| 1 | POST | `/oauth2/token` | 以 client_id + client_secret 換發 access token | `get_access_token` | `planned` |

---

### openapi/5 — 人力銀行 Open API（公開職缺搜尋）
Base URL: `https://apis.104api.com.tw/jobs/1.0`  
Auth: Bearer Token（scope: `c_job`）  
說明：查詢 104 公開職缺，分頁上限 3000 筆

| # | Method | Path | Summary | Tool Name | 狀態 |
|---|--------|------|---------|-----------|------|
| 2 | GET | `/jobs` | 搜尋公開職缺列表 | `search_jobs` | `planned` |

**主要搜尋參數：**
- `keyword`（關鍵字，最長 50 字）
- `ro`（工作性質：0=全部, 1=全職, 2=兼職, 3=高階, 4=派遣）
- `area`（地區代碼，逗號分隔）
- `jobcat`（職務類別代碼，最多 10 項）
- `indcat`（公司產業代碼，最多 5 項）
- `edu`（學歷：1-6）
- `jobexp`（年資：1/3/5/10/99）
- `wktm`（工時：1=日班, 2=夜班, 3=日夜輪班, 4=假日班, 5=大夜班）
- `rostatus`（遠端工作）
- `lat`/`lon`/`dist`（地理搜尋）
- `page`/`pageSize`（分頁，總上限 3000 筆）
- `order`（排序方式）, `asc`（升/降冪）

---

### openapi/8 — 升學就業地圖 API（校系就業分佈）
Base URL: `https://apis.104api.com.tw/career_guidelamp/1.0`  
Auth: Bearer Token（scope: `career_guidelamp`）  
說明：查詢特定校系的就業職務分佈

| # | Method | Path | Summary | Tool Name | 狀態 |
|---|--------|------|---------|-----------|------|
| 3 | GET | `/major/jobListV2` | 查詢校系職務分佈 | `get_major_job_distribution` | `planned` |

**參數：**
- `schoolId`（學校 ID，required）
- `majorId`（科系 ID，required）
- `exp`（年資篩選，optional）

---

## Phase 2 — 雇主服務 + 履歷查詢（13 tools）

> **設計原則**：需額外申請 `job`（雇主職務管理寫入權限）與 `ehrweb_resume`（主應配對履歷讀取權限）scope。  
> Ehrweb Resume API 需額外的 `104-Additional-Info` header（用途待確認）。

### openapi/3 — Job API v1.1（雇主端職務管理）
Base URL: `https://apis.104api.com.tw/job/1.1`  
Auth: Bearer Token（scope: `job`）  
說明：可透過 API 直接刊登、修改、刪除職務到 104人力銀行

| # | Method | Path | Summary | Tool Name | 狀態 |
|---|--------|------|---------|-----------|------|
| 4 | GET | `/departments` | 取得部門列表 | `list_departments` | `backlog` |
| 5 | GET | `/job` | 查詢職務列表 | `list_jobs` | `backlog` |
| 6 | POST | `/job` | 新增職務 | `create_job` | `backlog` |
| 7 | GET | `/job/{jobNo}` | 查詢單筆職務 | `get_job` | `backlog` |
| 8 | PUT | `/job/{jobNo}` | 更新職務 | `update_job` | `backlog` |
| 9 | DELETE | `/job/{jobNo}` | 刪除職務 | `delete_job` | `backlog` |
| 10 | PATCH | `/job/{jobNo}` | 開啟或關閉職務 | `toggle_job_status` | `backlog` |
| 11 | POST | `/job/sort-update` | 更新職務日期（刷新排序） | `refresh_job_dates` | `backlog` |

---

### openapi/9 — Ehrweb Resume API（主應配對履歷查詢）
Base URL: `https://apis.104api.com.tw/ehrweb_resume/1.0`  
Auth: Bearer Token（scope: `ehrweb_resume`）+ `104-Additional-Info` header  
說明：主應配對履歷查詢，需購買相關服務

| # | Method | Path | Summary | Tool Name | 狀態 |
|---|--------|------|---------|-----------|------|
| 12 | GET | `/resumes/queryList` | 取得履歷數量與 ID 清單 | `list_resume_ids` | `backlog` |
| 13 | GET | `/resumes/query` | 取得單筆履歷內容 | `get_resume` | `backlog` |
| 14 | GET | `/resumes/queryBatch` | 取得多筆履歷內容 | `get_resumes_batch` | `backlog` |
| 15 | GET | `/files/headshot` | 取得履歷大頭照 | `get_resume_headshot` | `backlog` |
| 16 | GET | `/files/attachment` | 下載履歷附件 | `download_resume_attachment` | `backlog` |

---

## Phase 3 — 薪資情報（1 tool）

> **設計原則**：唯讀查詢，需申請 `salary_collego` scope。

### openapi/6 — 薪資情報 API
Base URL: `https://apis.104api.com.tw/collego/1.0`  
Auth: Bearer Token（scope: `salary_collego`）

| # | Method | Path | Summary | Tool Name | 狀態 |
|---|--------|------|---------|-----------|------|
| 17 | GET | `/api/collego/salary/{jobCat}` | 取得大學科系薪資情報 | `get_college_salary` | `backlog` |

---

## Phase 4 — 104 HR Max 企業系統（42 tools，待評估）

> **設計原則**：企業內部系統，需客戶向 104 申請安裝 OPEN API 並取得 API 管理後台帳號。  
> 認證方式與公開 API 不同：支援 Token 串接模式（帳號密碼登入取 ACCESS_TOKEN）與 API 金鑰模式（固定 IP + 金鑰）。  
> API 權限可細粒度控制，分 api/auth、api/os、api/ed、api/am、api/pb、api/wf、api/sys、api/file 等類別。

### openapi/4 — HRM APIs（企業打卡）
Base URL: `https://apis.104api.com.tw/hrmapi`  
說明：匯入打卡資料到104企業大師，**需購買表單打卡模組**

| # | Method | Path | Summary | Tool Name | 狀態 |
|---|--------|------|---------|-----------|------|
| 18 | POST | `/hrmapi/external/transferCard` | 卡鐘資料傳輸 | `transfer_attendance_card` | `backlog` |
| 19 | POST | `/hrmapi/external/transferTpCard` | 第三方卡鐘資料傳輸 | `transfer_third_party_card` | `backlog` |

---

### openapi/7 — 104 HR Max APIM
Base URL: `https://apis.104api.com.tw`  
說明：HR Max 平台管理 API，含 MDM 產品服務、版更派送、監控、VIP 履歷等

| # | Method | Path | Summary | Tool Name | 狀態 |
|---|--------|------|---------|-----------|------|
| 20 | GET | `/api/global/ping` | 服務健康確認 | `ping` | `backlog` |
| 21 | POST | `/api/salary/getSalaryTrends` | 取得市場薪資行情 | `get_salary_trends` | `backlog` |
| 22 | POST | `/api/vip/login` | VIP 帳號登入 | `vip_login` | `backlog` |
| 23 | POST | `/api/vip/jobs` | 取得有應徵履歷的職缺 | `get_vip_jobs` | `backlog` |
| 24 | POST | `/api/vip/resumeList` | 列出 VIP 履歷 | `list_vip_resumes` | `backlog` |
| 25 | POST | `/api/vip/getSnapshotResume` | 取得履歷快照 | `get_snapshot_resume` | `backlog` |
| 26 | POST | `/api/vip/getPhoto` | 取得 VIP 大頭照 | `get_vip_headshot` | `backlog` |
| 27 | GET | `/api/mdm` | 取得產品服務列表 | `list_mdm_products` | `backlog` |
| 28 | GET | `/api/mdm/{mdmCustomerId}/service/activated` | 取得已啟用服務代碼 | `get_activated_services` | `backlog` |
| 29 | POST | `/api/mdm/{mdmCustomerId}/syncData/{serviceCode}` | 同步特定服務資料 | `sync_service` | `backlog` |
| 30 | POST | `/api/global/custNos` | 取得公司統一編號 | `get_customer_nos` | `backlog` |

---

### openapi/11 — 104 eHRMS APIM（Hold）
> ⚠️ 與 openapi/7 高度重疊（Global ping + MGR Script 派送）。  
> 需確認是否為不同後端系統或相同系統的不同版本，暫緩處理。

---

### openapi/10 — Internal APIM Test
> ❌ 內部測試用，不列入實作

---

## 統計摘要

| Phase | Definition | Scope | Tools | 狀態 |
|-------|-----------|-------|-------|------|
| **Phase 1** | 認證授權 + 人力銀行 Open API + 升學就業地圖 | `c_job`, `career_guidelamp` | **3** | `planned` ✅ |
| **Phase 2** | Job API v1.1 + Ehrweb Resume API | `job`, `ehrweb_resume` | **13** | `backlog` |
| Phase 3 | 薪資情報 API | `salary_collego` | **1** | `backlog` |
| Phase 4 | HR Max APIM + HRM 打卡 | HR Max Auth | **13+** | `backlog` |
| Hold | eHRMS APIM | HR Max Auth | 6 | `hold` |
| Skip | Internal Test | — | 1 | `skip` |
| **合計** | | | **62** | |

---

## 技術備註

1. **Scope 必須隨 token 請求傳入**：POST /oauth2/token 的 `scope` 是 required 欄位，同一組 client_id/secret 可請求不同 scope 的 token（各 token 僅能用於對應的 API 群）
2. **Token 有效期 1 小時**：settings.py 需實作 in-memory cache + 60 秒前更新機制
3. **Rate limit**：每秒最多 30 次請求
4. **Ehrweb Resume API 的 `104-Additional-Info` header**：Phase 2 開始前需向 104 確認格式（可能是 JWT 或特定加密 payload）
5. **openapi/11 vs openapi/7**：base URL 相同，openapi/11 (`apim-gw.104dc.com`) 可能為內部環境，Phase 4 時一併確認
