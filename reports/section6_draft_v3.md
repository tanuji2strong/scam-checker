# 六、AI-Assisted Development Disclosure

本專案於開發過程中使用 AI coding assistant 協助草擬程式、測試及部署步驟。下表僅列可由保留紀錄確認的 AI 貢獻；未能由紀錄確認的歷史事項均標記為 `[NO LOG RETAINED — developer statement only]`。

## 開發時序

- `686dd80` 至 `b39a82e`：2026-11-19 的初期判斷器與修正提交；依 commit timeline 可確認專案早期已建立程式基礎。
- `dc0ce1a`：2026-11-23 加入 LLM keyword fallback 與 `temperature=0`。
- `551ad33` 至 `eceb039`：2026-11-23 建立資料表、儲存功能與統計查詢。
- `d29cba5` 至 `2087ffc`：2026-11-29 至 2026-12-07 建立 FastAPI、輸入限制、頁面及網頁整合。
- `6de8d2f` 至 `64b4e09`：2026-12-07 至 2026-12-08 建立測試、Docker、GitHub Actions 與 LLM 回覆驗證。
- `62cb703` 至 `95bd8d3`：2026-12-08 完成 Render/TiDB 部署準備、結果卡片及隱私修改。
- W8：`期末專案發想`於 2026-10-30 提交，並於 2026-11-17 獲評分 10/10（證據：待開發者附 W8 Moodle 截圖；截圖完成前不補稱其他時間點）。
- 開發提交：依 commit timeline，程式開發從 2026-11-19 至 2026-12-08；此區間受 `686dd80` 至 `95bd8d3` 覆蓋。
- 正式期末提交頁面於 2026-12-09 開放（證據：待開發者附 W8/final Moodle 截圖）。

**時序結論：已證明的連續鏈為「W8 期末專案發想於2026-10-30提交→2026-11-17取得10/10→開發提交於2026-11-19至2026-12-08進行→期末提交於2026-12-09開放」。圖像模組範圍調整亦連續至本期末文字專案版本。**

## Attribution Table

| 元件 | AI 貢獻（transcript 引用） | 開發者貢獻（僅列有 commit/test 佐證者） | 證據編號 |
|---|---|---|---|
| 關鍵字判斷器與 Groq LLM 判斷器 | 保留 transcript 無法提供原始 System Prompt 建立對話；兩個指定 JSONL 的匹配僅出現在 user/tool_result 內，未找到符合 Task 4 的 assistant text block 或 tool_use input。`[NO LOG RETAINED — developer statement only]`。 [JO: statement] 請依個人記憑說明誰撰寫或要求產出現行 System Prompt，但不得主張保留紀錄所未證明的模型或逐字版本。 | 2026-11-23 提交 `dc0ce1a` 加入 keyword fallback 與 temperature 0；可由程式與 commit 驗證。 | Commit: dc0ce1a |
| FastAPI `POST /check` | transcript 顯示 AI 在收到「u do it」後提出並實作 judge→save→reply→id 流程（D1，source lines 120-169）。 | 開發者於後續提交 `e5e9ebc` 加入 FastAPI app 與 `/check`，於 `2087ffc` 完成頁面及儲存整合；pytest 驗證 status 200、null id 與 429。 | D1；Commit: e5e9ebc、2087ffc；test_app.py |
| 前端輸入欄與結果卡片 | transcript 顯示 AI 產出 `index.html`、`fetch()`、`textContent` 與狀態檢查方案（D2，source lines 172-215）。 | 開發者提交 `2087ffc`，並以 headless Chrome 的人工確認及後續測試驗證頁面整合。 | D2；Commit: 2087ffc |
| pytest 與失敗模擬 | transcript 顯示 AI 回報建立了可在無 `.env` 下執行的 6 個測試（D3，source lines 218-240）。 | 開發者提交 `6de8d2f` 加入 API tests；提交 `64b4e09` 增加不合法 LLM 回覆測試；`test_app.py` 可直接驗證。 | D3；Commit: 6de8d2f、64b4e09；test_app.py |
| LLM 回覆驗證 | 保留對話中有要求新增 risk/scam_type/red_flags 驗證（D4，source lines 1727-1755）；完整實作助理回覆未保留。 | 開發者提交 `64b4e09`；`test_app.py` 以 faked Groq 驗證 bad risk、unknown scam type 與非文字 red_flags。 | D4；Commit: 64b4e09；test_app.py |
| MySQL 儲存與隱私處理 | transcript 顯示 AI 提供清除舊訊息內容的 SQL 執行指示（D5，source lines 1939-2025）；實際資料庫變更由開發者執行。 | 提交 `8332220` 將保存邏輯改為不存原始訊息；`test_app.py` 的 `test_message_text_is_not_stored` 驗證只有空字串、空 red_flags array 被寫入。 | D5；Commit: 8332220；test_app.py |
| Docker Compose 與 GitHub Actions | 保留 transcript 未提供完整原始工具選擇與結果對話；無法逐項列出 AI 貢獻。 | 提交 `4c45c5f` 加入 Docker Compose；提交 `a3fe4aa` 加入 GitHub Actions；工作流程實際設定可由 repo 驗證。 | Commit: 4c45c5f、a3fe4aa；.github/workflows/test.yml |
| Render 與 TiDB 部署 | 保留 transcript 未提供完整 AI 部署指令或輸出；無法逐項列出 AI 貢獻。 | 提交 `62cb703` 加入部署設定與每日限制；repo 中可驗證 `render.yaml`、`DEPLOY.md` 和部署環境變數骨架。 | Commit: 62cb703；render.yaml；DEPLOY.md |
| 本次 Copilot CLI 報告整理 | 本會話由開發者要求執行轉錄匯出、證據分頁、報告修訂與部署觀察，並要求所有歷史聲明附來源。 | 開發者負責最終選擇、驗證、截圖及所有 `[JO:]` 空白內容；本會話未執行 git push、production change 或 destructive command。 | Manifest: Copilot CLI report session, 2026-12-11; execution_log.md |

## 開發者檢視、除錯與精煉

開發者不是只轉貼 AI 建議，而是以提交和測試驗證實作：

- 使用 `test_app.py` 驗證空訊息、2001 字元、無效 AI 回覆、資料庫失敗、每日限制及資料庫 SSL 設定。
- 使用 commit history 確認程式實際送入 FastAPI、MySQL、Docker 和 GitHub Actions 的時間順序。
- [JO: 請以自己的話回答：這個元件負責做什麼？你實際修改或驗證了哪些內容？請依 commit 或 pytest 行為回答。]
- [JO: 請以自己的話回答：哪個錯誤訊息或變更輸入暴露了問題？修正後用什麼結果驗證成功？]

## 結論

AI assistant 協助草擬與整合部分程式及操作步驟；開發者負責 review、execute、commit 或拒絕建議，並以 pytest、Git log、headless/browser test 和實際部署設定驗證結果。對於保留紀錄不足以確認的 AI 貢獻，報告不推測、不補寫為事實。

## W8 AI Disclosure continuity

proposal §14（W8 AI disclosure）與本 Section 6 均應如實描述 AI coding assistant 的草稿、開發者 review、除錯及測試責任。W8 Moodle 截圖應作為提交證據；不得將截圖未覆蓋的內容補寫為已證明事實。

