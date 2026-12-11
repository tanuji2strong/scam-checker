# 開發者待辦事項

以下任務僅能由開發者本人完成；不包括程式修改或自動化操作。

1. **確認32筆標籤**
   - [ ] 在 `label_review_checklist.md`逐筆確認或拒絕每個指派標籤；確認後才可重新計算最終指標。
   - [ ] 確認失敗案例分析中的單一 normal→medium case。

2. **附件與截圖**
   - [ ] W8 Moodle 截圖：2026-10-30 提交頁面及2026-11-17成績10/10；可附期末提交開放頁面。
   - [ ] S1：輸入「恭喜中獎！請點擊連結領獎」，截取部署介面與高風險結果；URL bar必要。
   - [ ] S2：輸入「明天一起吃午餐嗎？」，截取部署介面與低風險結果；URL bar必要。
   - [ ] S3：DevTools Network截取 `/check` 的原始 JSON 回覆；URL bar必要。
   - [ ] S4：截取本機 `check.py` 中 `groq:qwen/qwen3.8-27b` 模型字串；此為local file，不要求URL bar。
   - [ ] D-series：截取各 `disclosure_evidence/Dn.md`；此為local file，不要求URL bar。

3. **填充報告空白**
   - [ ] 填充 `report_draft_v4.md` 及 `section6_draft_v3.md` 的所有 `[JO:]` 引導空白；只寫本人可驗證的理解與操作，不編造歷史。

4. **Render環境變數**
   - [ ] 在 Render Dashboard覆寫 `DAILY_LIMIT`，設定日期為Dec 15–21。
   - [ ] 記錄修改前值：________。
   - [ ] 記錄修改後值：________。
   - [ ] 記錄修改時間與驗證結果：________。

5. **Workflow發布與收尾**
   - [ ] Review `.github/workflows/keep-warm.yml`。
   - [ ] Review後自行推送；不得推送 `.env`、API key或資料庫密碼。
   - [ ] 2026-12-21後停用或刪除定時schedule。

6. **冷啟動與公開性檢查**
   - [ ] 使用私密視窗量測 Render 第一次及第二次載入時間。
   - [ ] 確認 GitHub repo為Public或符合課程提交要求，並檢查是否意外含密鑰。

7. **測試與CI證據**
   - [ ] 截取14/14 pytest綠色結果。
   - [ ] 截取GitHub Actions綠色workflow結果。

8. **文字示範影片**
   - [ ] 錄製純文字判讀demo，時長不超過2分50秒，不使用圖像生成、SDXL-Turbo或Colab。
