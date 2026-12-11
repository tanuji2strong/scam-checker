# Video plan: silent screen recording + subtitles (max 2:50)

Captions are in `video_subtitles.srt` (last caption ends at 2:47.7). Demo inputs are in `demo_inputs.txt`.

| Time | Part | What is on screen | Caption (what the viewer reads) |
|---|---|---|---|
| 0:00-0:15 | Opening | Live site home page (title + empty text box), cursor still | 大家好，這是我的期末專案 「防詐小幫手」<br>貼上可疑的中文訊息，系統判斷風險等級、 詐騙類型，並標出訊息中的可疑字句 |
| 0:15-0:40 | Input and flow | Paste demo input [1] and click submit (let the card appear), then switch to app.py: show lines 23-33 (/check: limit check at 27-30, judge_llm at 32, save_check at 33) | 輸入一則中獎詐騙訊息： 恭喜中獎！請點擊連結領獎<br>後端用 FastAPI：先檢查長度 （1 至 2000 字）和每日使用上限<br>接著呼叫 judge_llm() 判斷， 再用 save_check() 只存統計欄位 |
| 0:40-1:05 | Model and format | check.py: highlight line 110 (model) and 109 (temperature=0), scroll to SYSTEM_PROMPT (line 35, the 3-key JSON rule), then check_answer (line 91) | 判斷用 aisuite 呼叫 Groq 上的 qwen/qwen3.8-27b，temperature=0<br>System Prompt 要求只回傳 JSON： risk、scam_type、red_flags 三個欄位<br>後端再驗證欄位， 不合格就改用關鍵字備援 |
| 1:05-1:30 | Success case | Back to the browser: the result card for input [1]. Then DevTools > Network > /check > Response (the JSON) | 結果：高風險、類型 prize（中獎）， 可疑字句：恭喜中獎、請點擊連結領獎<br>可疑字句會再比對原訊息， 不在原文裡的會被刪掉<br>回傳 JSON 另含 judge 與 id； 資料庫失敗時 id 為 null，仍會回覆 |
| 1:30-1:55 | 32-case comparison | reports/evaluation_report_v2.md open in a preview: scroll to the metrics table, then the confusion matrix | 我用 32 則訊息做比較 （23 則合成案例、9 則專案原有）<br>只用關鍵字規則：二元準確率 81.25% 規則加 AI：96.88%<br>兩者都沒有漏掉詐騙， 也沒有把正常訊息判成高風險 |
| 1:55-2:20 | One failure case | Paste demo input [4] live (or show it in the results), card shows medium | AI 唯一的二元誤判是這則我標為正常的： 中獎名單公布在官方網站，請直接到銀行櫃檯領取<br>它被判為中風險：有中獎、官網、銀行等詞， 但沒有要求付款或提供個資<br>這是邊界案例，判斷偏保守； 所以 96.88% 不是精確的模型準確率 |
| 2:20-2:50 | Deployment and wrap-up | Render dashboard or the live site; terminal with 'pytest: 14 passed'; GitHub Actions green page | 部署在 Render，資料庫是 TiDB； pytest 14 項通過，Actions 綠燈<br>限制：只處理文字，沒有圖像生成； 每日使用上限是全站共用<br>開發中有使用 AI 協助草擬程式與測試， 我負責檢視、執行並以測試驗證<br>謝謝觀看 |

## Recording rules for a video with no voice
- The screen must hold still while a caption is up. Don't scroll or switch windows during a caption; move between captions.
- Zoom the browser and editor to about 150% so the code is readable at 1080p. Use your cursor or a text selection to point at the line a caption mentions.
- Do a dry run with a timer. If a part runs long, shorten the action, not the caption, then adjust the timestamps in the .srt to match your real recording.
- Wake the site 1-2 minutes before you record (open it once). Close notifications. Record the whole screen with QuickTime (Cmd+Shift+5).

## Before you keep a caption, check you can stand behind it
- 81.25% / 96.88% / 'no missed scams' / 'no normal marked high': from `evaluation_report_v2.md` (labels confirmed by you on 2026-12-11).
- 'pytest 14 passed, Actions green': true as of commit b627983. Re-run `pytest` before recording.
- The AI line (2:34): matches Section 六 of your report. Edit it if your own account differs.
- Removed on purpose: the daily limit number (200). You plan to raise `DAILY_LIMIT` for grading week, so any number would be stale.
