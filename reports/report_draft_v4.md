# 期末專案報告：防詐小幫手

姓名：陳學仁　學號：112321052

- 線上展示：https://scam-checker-qgzf.onrender.com/（Render 免費方案，閒置後首次載入可能需約 20 至 30 秒喚醒）
- 原始碼：https://github.com/tanuji2strong/scam-checker
- 展示影片（YouTube，3 分鐘內）：[JO: 上傳 YouTube 後貼上影片網址]

#### 一、 介紹你使用的模型 (Introduction to the Model Used)

1. 後端透過 Python 套件 `aisuite` 呼叫 Groq。現行 `check.py` 明確指定：

```text
groq:qwen/qwen3.8-27b
```

程式設定 `temperature=0`，並建立單一 `aisuite as ai` client。

選用理由可從程式架構確認：需求是判讀繁體中文訊息並回傳固定分類，因此模型需要具備中文語意理解能力，同時 API 延遲、免費額度與固定輸出成本需被納入公開展示。`temperature=0` 用於提高重複執行的一致性，不代表模型準確率必定最高。系統仍保留關鍵字備援，且所有模型回覆都經後端驗證。

2. 實際 System Prompt：

```text
You check Chinese text messages for scams, based on common scam types in Taiwan.

Reply with one JSON object only. No explanation, no markdown, no code fences.
The JSON must have exactly these 3 keys:
- "risk": one of "low", "medium", "high"
- "scam_type": one of "fake_investment", "fake_shopping", "fake_buyer", "fake_police", "fake_romance", "phishing", "prize", "none"
- "red_flags": a list of short phrases copied exactly from the message, character for character. Do not rewrite or translate them.

Scam types:
- fake_investment: stock tips, "teachers", guaranteed profit, investment groups or apps
- fake_shopping: fake shop or customer service, order or payment errors, ATM steps, canceling installments
- fake_buyer: a "buyer" on a selling platform who sends a link to verify or sign a payment service
- fake_police: someone claiming to be police, prosecutors, or a government office; frozen accounts, money laundering, secrecy
- fake_romance: an online partner who needs money for customs, packages, or emergencies
- phishing: account or login warnings that ask you to click, log in, or verify
- prize: you won something and must click, pay a fee, or give data to claim it

Risk levels:
- high: asks for money, personal data, a click, or moving to another app, usually with pressure or urgency
- medium: some suspicious signs, but no clear request yet
- low: a normal message

Mentioning a topic like investing, shopping, or police is not a red flag by itself. Judge what the message asks the reader to do.
If the message is normal, reply with risk "low", scam_type "none", and red_flags [].

Example 1
Message: 你好，我是你賣場的買家，我這邊無法下單，客服說你要點擊以下連結完成簽署金流服務：http://bit.ly/xxxx
Reply: {"risk": "high", "scam_type": "fake_buyer", "red_flags": ["無法下單", "點擊以下連結", "簽署金流服務"]}

Example 2
Message: 下週的報告我放在雲端了，你有空看一下
Reply: {"risk": "low", "scam_type": "none", "red_flags": []}
```

3. 動態 User Prompt 結構：

```text
{"role": "user", "content": message}
```

其中 `message` 是經 `ConfigDict(str_strip_whitespace=True)` 去除首尾空白、且經 1 至 2000 字驗證後的使用者文字。程式未另外包裝標題、來源或固定模板；原始訊息直接作為 user message。

#### 二、 說明你在這次專案想達成的目的 (Project Objectives)

[JO: 設計動機：用 1 至 2 句寫下你為什麼選擇防詐這個主題，請寫真實原因]

1. 目標使用者為一般民眾、長者、學生及需要快速判讀陌生文字訊息的使用者。此工具解決的問題是使用者接收投資、購物、買家、檢警、交友、釣魚或中獎訊息後，難以依要求動作快速判斷風險。

2. 最終專案範圍以文字生成與文字判讀為主；圖像生成模組未納入。使用者貼入訊息後，FastAPI 檢查輸入與每日限額，再呼叫 Groq Qwen 判斷風險、詐騙類型及原文可疑片語。若 AI 或資料庫失敗，系統仍提供備援判斷或前端可用的結果。介面以綠、橙、紅邊框呈現低、中、高風險，實用目標是提供初步判讀，不取代 165、警政、銀行或專業查證。

#### 三、 以文字+截圖的方式來呈現專案重點 (Project Highlights & Process)

技術流程：

```text
使用者輸入
→ index.html textarea 接收訊息
→ fetch POST /check，Content-Type: application/json
→ FastAPI CheckRequest 驗證空白及長度
→ 今日檢查次數未達 DAILY_LIMIT
→ check.py 呼叫 Groq Qwen
→ json.loads 解析並以 check_answer 驗證欄位
→ 失敗時 judge_keywords 作為備援
→ db.save_check 儲存統計欄位
→ index.html 渲染風險卡片及紅旗片語
```

Prompt 工程技巧包括：System/User role 分離、兩個 few-shot 例子、只回傳固定三鍵 JSON、不使用 Markdown code fence、有限列舉值、原文紅旗片語及基於行動要求的判斷規則。要求僅輸出 JSON，不得包含說明或 Markdown，後端再以 `check_answer()` 驗證型別與列舉值，以降低格式錯誤及不可預期分類。

保留 transcript 與 `git log -p --follow -- check.py` 的檢查未找到兩個不同且完整的 `SYSTEM_PROMPT` 正文版本；可確認的變更包括初始建立及後續套用驗證與隱私設計，並未保留一次有明確失敗證據的提示詞 before→after 迭代紀錄。應依提交 `8332220` 與 `64b4e09` 描述已驗證調整，不可臆造提示詞迭代故事。
測試與自動化：`test_app.py` 共 14 項測試，以假的 Groq 與資料庫回覆驗證失敗情境；本機 pytest 全數通過，GitHub Actions 於提交 `b627983` 通過。

- **[S5: 終端機顯示 pytest 14 passed]**
- **[S6: GitHub Actions 頁面顯示提交 b627983 通過（含網址列）]**

調整：驗證 LLM 回覆（提交 `64b4e09`）。問題：系統提示只要求模型「只回 JSON」，但程式沒有檢查 `risk` 是否為 low/medium/high、`scam_type` 是否在七類或 `none` 之內、`red_flags` 是否為文字列表，不合法的回覆可能直接進到結果卡片。修改：新增 `check_answer()`，在 `judge_llm()` 解析 JSON 後檢查，任何一項不合法就丟出錯誤，由原有的 `try/except` 改用 `judge_keywords` 關鍵字備援。驗證：`test_app.py` 以假的 Groq 回覆測試 `test_bad_risk_falls_back_to_keywords`、`test_unknown_scam_type_falls_back_to_keywords`、`test_red_flags_not_text_falls_back_to_keywords`，結果的 `judge` 皆為 `keyword`；`test_allowed_llm_reply_is_used` 確認合法回覆照常使用。pytest 14 項通過，GitHub Actions 為綠燈。

另一項已驗證的調整（等待伺服器喚醒的提示，提交 `747aefb`）見第六節。

#### 四、 專案最終成果 (Final Results)

成功輸出包含低、中、高風險、七類詐騙分類與 `none`、原文紅旗片語及判斷來源；介面沒有 Scam Probability Score，而是三級分類。

資料流中的輸出形狀分三層：

- 模型 Contract：Groq completion 的模型回覆只要求三個欄位：`risk`、`scam_type`、`red_flags`。
- `judge_llm()`：於 `check.py:116-118` 解析 JSON、驗證欄位，並加入 `judge`，因此為四個鍵：`risk`、`scam_type`、`red_flags`、`judge`。
- `/check`：由 `app.py:32-34` 呼叫 `judge_llm()`，再呼叫 `save_check(result)`；儲存成功時加入數字 `id`，儲存失敗時加入 `id:null`。因此完整 `/check` 回傳為五個鍵。

**S1：明顯詐騙的觀察輸出**

輸入：

```text
恭喜中獎！請點擊連結領獎
```

`judge_llm()` 輸出，觀察自三次執行的 `results_run1.json` 至 `results_run3.json`：

```json
{"risk":"high","scam_type":"prize","red_flags":["恭喜中獎","請點擊連結領獎"],"judge":"llm"}
```

這是四鍵的 `judge_llm()` 輸出，不是未經處理的模型 raw completion。三次執行的風險、類型、判斷來源皆一致。

`/check` 回傳：儲存成功時另加數字 `id`；資料庫失敗時使用 `id:null`：

```json
{"risk":"high","scam_type":"prize","red_flags":["恭喜中獎","請點擊連結領獎"],"judge":"llm","id":null}
```

**S2：良性訊息的觀察輸出**

輸入：

```text
明天一起吃午餐嗎？
```

`judge_llm()` 輸出：

```json
{"risk":"low","scam_type":"none","red_flags":[],"judge":"llm"}
```

對應的完整 `/check` 回傳會在成功儲存時加入數字 `id`，或在資料庫失敗時加入 `id:null`。

截圖：

- **[S1: 部署介面輸入「恭喜中獎！請點擊連結領獎」及高風險結果]**
- **[S2: 部署介面輸入「明天一起吃午餐嗎？」且顯示低風險]**
- **[S3: DevTools Network 顯示 `/check` 原始回覆]**
- **[S4: check.py 顯示模型字串 `groq:qwen/qwen3.8-27b`]**

評估已擴充為 32 筆測試集，完整結果見 `evaluation_report_v2.md`。32 筆標籤已由開發者於 2026-12-11 確認，確認時維持原指派。定量摘要為：32筆二元準確率中，Rules-only為0.8125、Rules+LLM為0.9688；詐騙案例類型準確率的分母均為18筆，兩者皆為16/18=0.8889；Miss 兩系統皆為 0；normal→high false alarm 兩系統亦皆為 0。Rules+LLM 的唯一二元錯誤是一則正常訊息被保守判為 medium（混淆矩陣 FP=1），不屬 normal→high；案例分析見 evaluation_report_v2.md。後置紅旗有效率為32/32=1.0000，但此值由 substring filter 構造，不能代表模型 raw fabrication rate。
#### 五、 專案反思說明 (Project Reflection)

**開發挑戰與解決方法**

1. Render 免費服務休眠與 API 延遲：現行前端在 5 秒後顯示「伺服器正在喚醒中」，並用 5 秒計時控制等待訊息。Task 3 部署 GET 量測第一次為 27.628 s、第二次為 0.143 s；見 `coldstart_note.md`。
2. AI/API 或資料庫失敗：`check.py` 的 `try/except` 啟用關鍵字備援；`db.py` 會捕捉儲存例外並回傳 `null id`，後端仍回傳判斷。`test_app.py` 分別驗證 Groq down、DB down及不合法回覆。
3. 輸入邊界：Pydantic 限制 1 至 2000 字，空字串及超長輸入由 FastAPI 產生 422；Task 3 觀察為 `string_too_short` 與 `string_too_long`。
4. 日額度：`DAILY_LIMIT` 預設為 200；達上限時在呼叫判斷器前回傳 429。Task 3 的本地 TestClient 觀察為 `{"detail":"daily limit reached"}`。

**設計取捨**

- 為降低 API 成本與展示不確定性，採固定單次推論、低溫度及關鍵字備援，犧牲深入推理或多模型整合。
- 為降低資料洩漏風險，現行保存邏輯不傳遞原始訊息或紅旗；犧牲逐案審計與原始訊息的進一步分析。
- 為簡化部署與維護，使用原生 HTML/CSS/JavaScript 而非前端框架；犧牲模組化 UI 工具與複雜互動。



圖像生成範圍調整是在報告整理階段於 2026-12-11 作出；Nov–Dec 的原始開發 commits 未記載此決定，因此不得將其描述為開發期間已完成或已於版本提交時正式結案。當前32筆評估集由23筆synthetic案例與9筆repo-original案例組成，與發想中的真實公開資料來源需求不同，不可視為精確165/Cofacts資料集。

**目前限制與未來改進**

「與 W8 發想之範圍調整（圖像生成模組）：原 W8 期末專案發想規劃『文字生成＋圖像生成』：以 SDXL-Turbo 產生警示圖卡背景、PIL 疊加中文重點。本期末版本優先完成並深化文字判讀核心（FastAPI 部署、輸入驗證、關鍵字備援、不儲存原始訊息之隱私設計、pytest 與 GitHub Actions 自動化測試），未納入圖像生成模組。取捨理由：(1) 部署平台 Render 免費方案無 GPU；SDXL-Turbo 需 GPU 推論，納入需另以 Colab 預產背景並快取，增加維運與展示不確定性。(2) 為於期限內交付可穩定運作、可重現、可測試之系統，優先確保文字判讀可靠性與評估。(3) PIL 文字層原型已於發想階段完成（發想報告圖 3）；SDXL-Turbo 背景整合列為未來工作。故本期末版本為文字生成專案，圖像生成列於未來改進。」


- 不支援圖片、附件、語音、網址展開及跨平台訊息中繼資料。
- 紅旗片語已在 `judge_llm()` 回傳後依原訊息進行字串子字串驗證；只有存在於原訊息中的字串會保留，並由 `test_fabricated_red_flag_is_removed` 驗證。
- 原有九則手寫案例不足以代表正式準確率；後續32筆測試集仍包含23筆合成案例；標籤已由開發者確認，但部分標籤有判斷空間：Rules+LLM 的兩個詐騙類型誤判（「您的網購訂單有異常，請點擊連結並輸入信用卡驗證碼」與「賣貨便驗證失敗，請提供身分證影像及OTP驗證碼」）落在 phishing、fake_shopping、fake_buyer 的界線上，唯一的二元誤判（標為正常的「中獎名單公布在官方網站，請直接到銀行櫃檯領取」）也是邊界案例，因此 96.88% 與 88.89% 不應被讀為精確的模型準確率。
- 每日限額是全站共用，不是依使用者配額。
- 未驗證正式 A/B 模型比較；只存在現行 Groq/Qwen 設定。
- 未來可加入標註資料集、precision/recall、網址與網域檢查、圖片文字辨識及提示注入防護。

除 repo 與提交紀錄外，另有以下操作：於 TiDB Cloud 建立資料庫、資料表與受限的應用程式帳號；於 Render 控制台設定服務與環境變數；2026-12-08 以 SQL 清除線上資料庫中舊的訊息文字；於本機執行 `eval_cases.py` 呼叫 Groq 進行 32 筆評估。除上述外，沒有其他未保留於 repo 的部署、資料清理或模型執行變更。

#### 六、AI-Assisted Development Disclosure (Plagiarism Rule)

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
| 關鍵字判斷器與 Groq LLM 判斷器 | 保留 transcript 無法提供原始 System Prompt 建立對話；兩個指定 JSONL 的匹配僅出現在 user/tool_result 內，未找到符合 Task 4 的 assistant text block 或 tool_use input。`[NO LOG RETAINED — developer statement only]`。 開發者陳述：現行 System Prompt 由開發者撰寫，過程中有 AI 協助；該段 AI 對話紀錄已遺失，此為開發者自述，沒有紀錄可佐證。 | 2026-11-23 提交 `dc0ce1a` 加入 keyword fallback 與 temperature 0；可由程式與 commit 驗證。 | Commit: dc0ce1a |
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
- 元件：`judge_llm()` 中的紅旗過濾。模型被要求只回「原訊息中逐字出現的片語」，但這只是提示詞要求，不是保證；過濾在 `check_answer()` 通過後，只保留確實是原訊息子字串的紅旗。驗證：新增 `test_fabricated_red_flag_is_removed`（假回覆含「不存在於原訊息的片語」，結果只剩「中獎」）；本機 pytest 14 項通過，GitHub Actions 為綠燈。32 筆評估的後置紅旗有效率為 32/32，但這是過濾造成的結果，不代表模型本身不會編造片語。
- 問題：Render 免費方案閒置後，第一次請求要等很久（2026-12-11 以 curl 量測：第一次 27.628 秒、第二次 0.143 秒，見 `coldstart_note.md`），而原本的頁面在等待期間沒有任何說明，看起來像當機。修正：提交 `747aefb` 在 `index.html` 加入計時器，5 秒後把狀態文字改成「伺服器正在喚醒中，可能需要約 1 分鐘，請稍候…」，結果回來後清除計時器。驗證：同一網址再次請求為 0.143 秒，即伺服器已醒來。

## 結論

AI assistant 協助草擬與整合部分程式及操作步驟；開發者負責 review、execute、commit 或拒絕建議，並以 pytest、Git log、headless/browser test 和實際部署設定驗證結果。對於保留紀錄不足以確認的 AI 貢獻，報告不推測、不補寫為事實。

## W8 AI Disclosure continuity

proposal §14（W8 AI disclosure）與本 Section 6 均應如實描述 AI coding assistant 的草稿、開發者 review、除錯及測試責任。W8 Moodle 截圖應作為提交證據；不得將截圖未覆蓋的內容補寫為已證明事實。

#### 七、 Demo 影片內容（約 1 分鐘，附字幕）

- [0:00-0:10] 開場與輸入：顯示已部署的頁面，貼上 `恭喜中獎！請點擊連結領獎`。
- [0:10-0:19] 結果：高風險、類型為假中獎，並標出原訊息中的可疑字句。
- [0:19-0:26] 正常訊息 `明天一起吃午餐嗎？` 得到低風險。
- [0:26-0:40] 程式：`app.py` 的 FastAPI `/check`、`check.py` 的 `groq:qwen/qwen3.8-27b`，以及 AI 失敗時的關鍵字備援。
- [0:40-0:49] 32 筆比較：Rules-only 81.25%，Rules+LLM 96.88%，含邊界案例。
- [0:49-1:01] 部署與限制：pytest 14 項通過、已部署；只處理文字；開發中有使用 AI 協助，由開發者檢視與測試。
