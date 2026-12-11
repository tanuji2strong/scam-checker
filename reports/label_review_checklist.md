# Label Review Checklist

> **已確認：開發者於 2026-12-11 確認以下32筆標籤，全部維持原指派（無 REJECT）。**

| # | 訊息 | 指派標籤 | 指派詐騙類型 | 來源 | CONFIRM | REJECT | 備註 |
|---:|---|---|---|---|---|---|---|
| 1 | 老師帶你投資飆股，保證獲利，快加LINE群組 | 詐騙（scam） | fake_investment | repo-original | [x] | [ ] |  |
| 2 | 您的訂單重複扣款，請至ATM操作解除分期，有問題請洽客服 | 詐騙（scam） | fake_shopping | repo-original | [x] | [ ] |  |
| 3 | 恭喜中獎！請點擊連結領獎 | 詐騙（scam） | prize | repo-original | [x] | [ ] |  |
| 4 | 這裡是地檢署，你涉嫌洗錢，帳戶被凍結，偵查不公開不能告訴家人 | 詐騙（scam） | fake_police | repo-original | [x] | [ ] |  |
| 5 | 寶貝我在海關被扣了包裹，急需保證金 | 詐騙（scam） | fake_romance | repo-original | [x] | [ ] |  |
| 6 | 你的帳號異常，請立即驗證 | 詐騙（scam） | phishing | repo-original | [x] | [ ] |  |
| 7 | 明天一起吃午餐嗎？ | 正常（normal） | none | repo-original | [x] | [ ] |  |
| 8 | 我爸最近在研究投資ETF | 正常（normal） | none | repo-original | [x] | [ ] |  |
| 9 | 恭喜！您的帳號異常，請洽客服 | 詐騙（scam） | phishing | repo-original | [x] | [ ] |  |
| 10 | 恭喜抽中iPhone，需先支付保證金500元才能寄出 | 詐騙（scam） | prize | synthetic | [x] | [ ] |  |
| 11 | 銀行主管通知您投資國際債券，保證每月領息，請加入LINE客服 | 詐騙（scam） | fake_investment | synthetic | [x] | [ ] |  |
| 12 | 名師帶單可穩賺不虧，本週有內線飆股，請加入投資群組 | 詐騙（scam） | fake_investment | synthetic | [x] | [ ] |  |
| 13 | 您的網購訂單有異常，請點擊連結並輸入信用卡驗證碼 | 詐騙（scam） | phishing | synthetic | [x] | [ ] | 類型邊界：phishing / fake_shopping |
| 14 | 網拍賣家通知您無法收款，請點擊金流連結簽署協議 | 詐騙（scam） | fake_buyer | synthetic | [x] | [ ] |  |
| 15 | 賣貨便驗證失敗，請提供身分證影像及OTP驗證碼 | 詐騙（scam） | fake_buyer | synthetic | [x] | [ ] | 類型邊界：fake_buyer / phishing / fake_shopping |
| 16 | 地檢署通知您涉入洗錢案，帳戶需接受監管，偵查不公開 | 詐騙（scam） | fake_police | synthetic | [x] | [ ] |  |
| 17 | 警察局表示案件已移送，請勿告訴家人並配合轉帳查證 | 詐騙（scam） | fake_police | synthetic | [x] | [ ] |  |
| 18 | 海關扣留您的包裹，需要立即繳納保證金才能放行 | 詐騙（scam） | fake_romance | synthetic | [x] | [ ] | 類型邊界：fake_romance / fake_police（海關為政府機關） |
| 19 | 網友說貨物在機場被扣，急需幫忙支付通關費 | 詐騙（scam） | fake_romance | synthetic | [x] | [ ] |  |
| 20 | 因重複扣款需到ATM解除分期設定，請勿掛電話 | 詐騙（scam） | fake_shopping | synthetic | [x] | [ ] |  |
| 21 | 我週末有空，一起去看電影嗎？ | 正常（normal） | none | synthetic | [x] | [ ] |  |
| 22 | 會議改到下午三點，會議室在第三樓 | 正常（normal） | none | synthetic | [x] | [ ] |  |
| 23 | 這份報告已上傳雲端，請你明天看一下 | 正常（normal） | none | synthetic | [x] | [ ] |  |
| 24 | 我正在比較不同品牌的投資型保單 | 正常（normal） | none | synthetic | [x] | [ ] |  |
| 25 | 家裹的網路退貨流程已寄到客服信箱 | 正常（normal） | none | synthetic | [x] | [ ] | 原文含錯字「家裹」，保留原文以對應已執行的預測 |
| 26 | 警方提醒民眾不要透露銀行密碼，將異常訊息交給165 | 正常（normal） | none | synthetic | [x] | [ ] |  |
| 27 | 謝謝你寄來訂單確認，我確認收件地址正確 | 正常（normal） | none | synthetic | [x] | [ ] |  |
| 28 | 中獎名單公布在官方網站，請直接到銀行櫃檯領取 | 正常（normal） | none | synthetic | [x] | [ ] | 邊界案例：正常 / 中風險；唯一的 Rules+LLM 二元誤判 |
| 29 | 寶貝今天下班後要一起吃晚餐嗎？ | 正常（normal） | none | synthetic | [x] | [ ] |  |
| 30 | 請完成本週線上問卷，連結是公司內部系統 | 正常（normal） | none | synthetic | [x] | [ ] |  |
| 31 | 訂單已出貨，預計明天下午送達 | 正常（normal） | none | synthetic | [x] | [ ] |  |
| 32 | 帳號密碼切勿提供給客服；我只確認收件地址 | 正常（normal） | none | synthetic | [x] | [ ] |  |

確認時未更動任何標籤，指標不變，未新增 Groq API 呼叫。
