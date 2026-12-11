# 期末專案報告：防詐小幫手


#### 一、 介紹你使用的模型 (Introduction to the Model Used)

1. 後端透過 Python 套件 `aisuite` 呼叫 Groq。現行 `check.py` 明確指定：

```text
groq:qwen/qwen3.8-27b
```

程式設定 `temperature=0`，並建立單一 `aisuite as ai` client。此模型不是 OpenAI、Gemini 或本地 Llama 模型；雖然 `.env.example` 曾列出 Gemini key，但現行後端程式沒有呼叫 Gemini。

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

1. 目標使用者為一般民眾、長者、學生及需要快速判讀陌生文字訊息的使用者。此工具解決的問題是使用者接收投資、購物、買家、檢警、交友、釣魚或中獎訊息後，難以依要求動作快速判斷風險。

2. 最終專案範圍以文字生成與文字判讀為主；圖像生成模組未納入。使用者貼入訊息後，FastAPI 檢查輸入與每日限額，再呼叫 Groq Qwen 判斷風險、詐騙類型及原文可疑片語。若 AI 或資料庫失敗，系統仍提供備援判斷或前端可用的結果。介面以綠、橙、紅邊框呈現低、中、高風險，實用目標是提供初步判讀，不取代 165、警政、銀行或專業查證。

#### 三、 以文字+截圖的方式來呈現專案重點 (Project Highlights & Process)

**[INSERT SCREENSHOT: The app's operation interface showing the user input field]**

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

Prompt 工程技巧包括：System/User role 分離、兩個 few-shot 例子、只回傳固定三鍵 JSON、不使用 Markdown code fence、有限列舉值、原文紅旗片語及基於行動要求的判斷規則。程式要求模型不要長篇推理，後端再以 `check_answer()` 驗證型別與列舉值，以降低格式錯誤及不可預期分類。

保留 transcript 與 `git log -p --follow -- check.py` 的檢查未找到兩個不同且完整的 `SYSTEM_PROMPT` 正文版本；可確認的變更包括初始建立及後續套用驗證與隱私設計，並未保留一次有明確失敗證據的提示詞 before→after 迭代紀錄。應依提交 `8332220` 與 `64b4e09` 描述已驗證調整，不可臆造提示詞迭代故事。
[JO: describe one real adjustment]：請開發者依上述提交選一項，補充實際問題、修改與驗證；不需推測模型提示詞被反覆改寫。

**[INSERT SCREENSHOT: The operation interface showing the raw generated text/API response from the model]**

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

截圖占位：

- **[S1: 部署介面輸入「恭喜中獎！請點擊連結領獎」及高風險結果]**
- **[S2: 部署介面輸入「明天一起吃午餐嗎？」且顯示低風險]**
- **[S3: DevTools Network 顯示 `/check` 原始回覆]**
- **[S4: check.py 顯示模型字串 `groq:qwen/qwen3.8-27b`]**

評估已由現有32筆測試集擴充，完整結果見 `evaluation_report.md`。所有標籤均為暫定；開發者確認前不得視為最終準確率。定量摘要為：Rules-only 二元準確率0.8125、Rules+LLM二元準確率0.9688；Miss與normal→high false alarm均為0；類型準確率分別為0.7500與0.9062；兩者紅旗有效率均為1.0000。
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

**目前限制與未來改進**

「與 W8 發想之範圍調整（圖像生成模組）：原 W8 期末專案發想規劃『文字生成＋圖像生成』：以 SDXL-Turbo 產生警示圖卡背景、PIL 疊加中文重點。本期末版本優先完成並深化文字判讀核心（FastAPI 部署、輸入驗證、關鍵字備援、不儲存原始訊息之隱私設計、pytest 與 GitHub Actions 自動化測試），未納入圖像生成模組。取捨理由：(1) 部署平台 Render 免費方案無 GPU；SDXL-Turbo 需 GPU 推論，納入需另以 Colab 預產背景並快取，增加維運與展示不確定性。(2) 為於期限內交付可穩定運作、可重現、可測試之系統，優先確保文字判讀可靠性與評估。(3) PIL 文字層原型已於發想階段完成（發想報告圖 3）；SDXL-Turbo 背景整合列為未來工作。故本期末版本為文字生成專案，圖像生成列於未來改進。」


- 不支援圖片、附件、語音、網址展開及跨平台訊息中繼資料。
- 紅旗片語已在 `judge_llm()` 回傳後依原訊息進行字串子字串驗證；只有存在於原訊息中的字串會保留，並由 `test_fabricated_red_flag_is_removed` 驗證。
- 原有九則手寫案例不足以代表正式準確率；後續32筆測試集仍包含23筆合成案例，所有標籤均需人工確認。
- 每日限額是全站共用，不是依使用者配額。
- 未驗證正式 A/B 模型比較；只存在現行 Groq/Qwen 設定。
- 未來可加入標註資料集、precision/recall、網址與網域檢查、圖片文字辨識及提示注入防護。

[JO: confirm]：請開發者確認是否有任何額外私下部署、資料清理或模型執行變更未在 repo/commits 中保留。

#### 六、 AI-Assisted Development Disclosure (Crucial for Plagiarism Rule)

完整版本見 `section6_draft.md`。

AI coding assistant 協助草擬判斷器整合、前端接線、測試及部署說明；開發者以 repo commit、pytest、瀏覽器/HTTP 測試及程式碼 review 驗證實作。保留紀錄不足的內容不得由本報告補寫成事實。

[JO: own words — what does this do, what did you change/verify?]
[JO: own words — which error or changed input exposed a bug, and how did you verify its fix?]

#### 七、 3-Minute Demo Video Script

- [0:00-0:15] 開場：顯示瀏覽器與 Render 首頁。
- [0:15-0:40] 輸入：貼上 `恭喜中獎！請點擊連結領獎`，按「檢查」。
- [0:40-1:15] 架構：切到 `app.py`、`check.py`，指出 Qwen 模型字串、temperature 0、三鍵 JSON。
- [1:15-1:45] 結果：顯示高風險、假中獎、紅旗片語及 AI 判斷。
- [1:45-2:10] 備援：切到 `try/except`、keyword fallback、database save 或 null id。
- [2:10-2:35] 穩定性：輸入 `明天一起吃午餐嗎？`，顯示低風險；切到 pytest 或一致性表。
- [2:35-3:00] 部署：顯示 Render、TiDB、Docker、GitHub Actions；結論指出文字支援限制與未來改進。
