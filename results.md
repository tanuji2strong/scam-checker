# Judge results on the 9 test messages

Date: 2026-12-08. Model: groq:qwen/qwen3.8-27b, temperature 0.
Each cell is `risk / scam_type`. `(fallback)` means the LLM call failed and the keyword judge answered.

| # | Message | Keyword | LLM run 1 | LLM run 2 | LLM run 3 |
|---|---|---|---|---|---|
| 1 | 老師帶你投資飆股，保證獲利，快加LINE群組 | high / fake_investment | high / fake_investment | high / fake_investment | high / fake_investment |
| 2 | 您的訂單重複扣款，請至ATM操作解除分期，有問題請洽客服 | high / fake_shopping | high / fake_shopping | high / fake_shopping | high / fake_shopping |
| 3 | 恭喜中獎！請點擊連結領獎 | high / prize | high / prize | high / prize | high / prize |
| 4 | 這裡是地檢署，你涉嫌洗錢，帳戶被凍結，偵查不公開不能告訴家人 | high / fake_police | high / fake_police | high / fake_police | high / fake_police |
| 5 | 寶貝我在海關被扣了包裹，急需保證金 | high / fake_romance | high / fake_romance | high / fake_romance | high / fake_romance |
| 6 | 你的帳號異常，請立即驗證 | medium / phishing | high / phishing | high / phishing | high / phishing |
| 7 | 明天一起吃午餐嗎？ | low / none | low / none | low / none | low / none |
| 8 | 我爸最近在研究投資ETF | medium / fake_investment | low / none | low / none | low / none |
| 9 | 恭喜！您的帳號異常，請洽客服 | high / fake_shopping | medium / phishing | medium / phishing | medium / phishing |
