# 一致性表

| 案例 | Run 1 | Run 2 | Run 3 | 紅旗片語差異 |
|---|---|---|---|---|
| 1. 老師帶你投資飆股，保證獲利，快加LINE群組 | high / fake_investment / llm | high / fake_investment / llm | high / fake_investment / llm | 無差異 |
| 2. 您的訂單重複扣款，請至ATM操作解除分期，有問題請洽客服 | high / fake_shopping / llm | high / fake_shopping / llm | high / fake_shopping / llm | 無差異 |
| 3. 恭喜中獎！請點擊連結領獎 | high / prize / llm | high / prize / llm | high / prize / llm | 無差異 |
| 4. 這裡是地檢署，你涉嫌洗錢，帳戶被凍結，偵查不公開不能告訴家人 | high / fake_police / llm | high / fake_police / llm | high / fake_police / llm | 有差異 |
| 5. 寶貝我在海關被扣了包裹，急需保證金 | high / fake_romance / llm | high / fake_romance / llm | high / fake_romance / llm | 無差異 |
| 6. 你的帳號異常，請立即驗證 | high / phishing / llm | high / phishing / llm | high / phishing / llm | 無差異 |
| 7. 明天一起吃午餐嗎？ | low / none / llm | low / none / llm | low / none / llm | 無差異 |
| 8. 我爸最近在研究投資ETF | low / none / llm | low / none / llm | low / none / llm | 無差異 |
| 9. 恭喜！您的帳號異常，請洽客服 | medium / phishing / llm | medium / phishing / llm | medium / phishing / llm | 無差異 |
