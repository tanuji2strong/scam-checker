# JO blanks: evidence-grounded drafts (NOT yet in the report)

Each draft uses only facts I checked in git, `test_app.py`, `coldstart_note.md` or my own project notes.
Nothing is inserted into `report_draft_v4.md` / `report.tex` until you reply "use D-x" (or edit the text).
Before you adopt a draft, make sure every sentence is true for YOU. Delete or change anything that is not.

---

## D-A  Section 三: "describe one real adjustment" (report line 87)

Source: commit `64b4e09` (2026-12-08), `check.py` `check_answer()`, `test_app.py`.

> 調整：驗證 LLM 回覆（提交 `64b4e09`）。問題：系統提示只要求模型「只回 JSON」，但程式沒有檢查 `risk` 是否為 low/medium/high、`scam_type` 是否在七類或 `none` 之內、`red_flags` 是否為文字列表，不合法的回覆可能直接進到結果卡片。修改：新增 `check_answer()`，在 `judge_llm()` 解析 JSON 後檢查，任何一項不合法就丟出錯誤，由原有的 `try/except` 改用 `judge_keywords` 關鍵字備援。驗證：`test_app.py` 以假的 Groq 回覆測試 `test_bad_risk_falls_back_to_keywords`、`test_unknown_scam_type_falls_back_to_keywords`、`test_red_flags_not_text_falls_back_to_keywords`，結果的 `judge` 皆為 `keyword`；`test_allowed_llm_reply_is_used` 確認合法回覆照常使用。pytest 14 項通過，GitHub Actions 為綠燈。

Check before adopting:
- I did NOT find a log showing that you saw a bad reply in real use. The text above calls it a risk, not an incident. If you did see one, add what happened.
- The commit is co-authored by Claude. If you want the sentence "AI 協助撰寫此函式，我負責要求、執行測試並提交" added, that is true only if it matches what you did.

## D-B  Section 五 end: "[JO: confirm]" (report line 176)

The blank asks: is there any extra private deployment, data cleanup or model run that is NOT in the repo/commits?
From my project notes (2026-12-08), these exist outside git. Confirm or correct each:

1. TiDB Cloud (Singapore): database, table and a limited `.app` user were created by you in TiDB's own console/SQL.
2. Render: the service and its environment variables (Groq key, database settings) were set in the Render dashboard. Only `render.yaml` and `DEPLOY.md` are in the repo.
3. On 2026-12-08 you ran SQL to delete the old stored message text from the live TiDB (row count afterwards: 0).
4. The 32-case evaluation was run locally with `eval_cases.py` against the live Groq API (3 runs, `results_run1.json` to `results_run3.json`).

Draft:

> 除 repo 與提交紀錄外，另有以下操作：於 TiDB Cloud 建立資料庫、資料表與受限的應用程式帳號；於 Render 控制台設定服務與環境變數；2026-12-08 以 SQL 清除線上資料庫中舊的訊息文字；於本機執行 `eval_cases.py` 呼叫 Groq 進行 32 筆評估。除上述外，沒有其他未保留於 repo 的部署、資料清理或模型執行變更。

Last sentence is a claim only you can make.

## D-C  Section 六 bullet 1: component you verified (report line 218)

Component: the red-flag post-filter in `judge_llm()` (commit `b627983`, 2026-12-11).

> 元件：`judge_llm()` 中的紅旗過濾。模型被要求只回「原訊息中逐字出現的片語」，但這只是提示詞要求，不是保證；過濾在 `check_answer()` 通過後，只保留確實是原訊息子字串的紅旗。驗證：新增 `test_fabricated_red_flag_is_removed`（假回覆含「不存在於原訊息的片語」，結果只剩「中獎」）；本機 pytest 14 項通過，GitHub Actions 為綠燈。32 筆評估的後置紅旗有效率為 32/32，但這是過濾造成的結果，不代表模型本身不會編造片語。

Check: "我實際修改…" needs your own sentence. If you only asked for it and ran the tests, say exactly that.

## D-D  Section 六 bullet 2: error / input that exposed a problem (report line 219)

Source: commit `747aefb`, `index.html` diff, `coldstart_note.md`.

> 問題：Render 免費方案閒置後，第一次請求要等很久（2026-12-11 以 curl 量測：第一次 27.628 秒、第二次 0.143 秒，見 `coldstart_note.md`），而原本的頁面在等待期間沒有任何說明，看起來像當機。修正：提交 `747aefb` 在 `index.html` 加入計時器，5 秒後把狀態文字改成「伺服器正在喚醒中，可能需要約 1 分鐘，請稍候…」，結果回來後清除計時器。驗證：同一網址再次請求為 0.143 秒，即伺服器已醒來。

Check: the page's message says "約 1 分鐘" but the two measurements were 22.8 s and 27.6 s. Either edit the message or leave it as is (Render's own wake time can be longer than what I measured).
Check: I did not verify in a browser that the message appears at 5 s. If you want that sentence in the report, try it once (DevTools, throttle, or wait for the site to sleep).

## Questions only you can answer

1. **SYSTEM_PROMPT authorship** (report table row 1, `[JO: statement]`). The retained transcripts do not show who wrote it (`SYSTEM_PROMPT` appears 0 times in them). My notes only say that before 2026-12-07 your rule was "you write the first attempt, AI gives hints", and after that it became "AI writes, you understand". Which is true for the prompt in `check.py`: you wrote it, AI drafted it, or both? Reply in one sentence, I'll format it.
2. **Name and student ID** for the title block (currently a red `[JO: 姓名／學號]`). Tell me the exact text.
3. **Video URL**: after you upload.
