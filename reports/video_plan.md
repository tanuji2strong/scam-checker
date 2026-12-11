# Video plan: 1 minute, silent screen recording + burned-in captions

Captions: `video_subtitles.srt` (last caption ends at 1:00.7). Inputs: `demo_inputs.txt`, use only [1] and [2]. The older 3-minute version is kept as `*_3min`.

| Clip | Time | What to record | Captions |
|---|---|---|---|
| 1 Home page, then paste input [1] | 0:00-0:10 | Live site home page for 2 s, then paste `恭喜中獎！請點擊連結領獎` into the box (don't submit yet) | 防詐小幫手 貼上可疑訊息，判斷風險與類型<br>例：中獎詐騙訊息 恭喜中獎！請點擊連結領獎 |
| 2 Result card | 0:10-0:19 | Click 檢查. Hold on the red 高風險 card (類型 假中獎, 可疑字句, 判斷方式) until the caption ends | 結果：高風險、類型「假中獎」， 並標出訊息中的可疑字句 |
| 3 Normal message | 0:19-0:26 | Clear the box, paste `明天一起吃午餐嗎？`, click 檢查, hold on the green 低風險 card | 再試正常訊息「明天一起吃午餐嗎？」 結果：低風險 |
| 4 Code in two glances | 0:26-0:40 | VS Code: app.py lines 23-33 for about 4 s, then check.py line 110 (model) for about 4 s, then check.py lines 128-130 (except -> judge_keywords) for about 5 s | 後端用 FastAPI，呼叫 Groq 的 qwen/qwen3.8-27b 模型<br>AI 失敗或回覆不合格時， 自動改用關鍵字備援 |
| 5 32-case result | 0:40-0:49 | reports/evaluation_report_v2.md in the VS Code preview (Cmd+Shift+V), scrolled so the metrics table is readable | 32 則測試：關鍵字規則 81.25%， 規則加 AI 96.88%（含邊界案例） |
| 6 Deployed, tested, limits, AI | 0:49-1:01 | Terminal: run pytest, hold on '14 passed' (about 5 s); then the green GitHub Actions page for b627983 (about 7 s) | 已部署上線，pytest 14 項通過； 限制：只處理文字<br>開發中有使用 AI 協助草擬程式， 我負責檢視與測試 |

## Rules
- Record each clip separately, a few seconds longer than its time, then trim in CapCut or DaVinci Resolve.
- Keep the screen still while a caption is showing. Zoom browser and editor to about 150%.
- Wake the site first (open it once) and run pytest once before recording. Never open `.env`.
- Import the clips in order, import `video_subtitles.srt`, burn it in, export MP4, check the length is about 1:00, upload to YouTube (unlisted), test the link in a private window.
- Don't go below about 50 seconds: the rubric asks the video to show the main functions.
- If your real clips run longer or shorter, move the caption times to match; the text can stay.
