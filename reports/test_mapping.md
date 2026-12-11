# pytest 測試對應

| Task 3 查驗項目 | pytest 名稱 | 證據 |
|---|---|---|
| 空輸入 | `test_empty_message_is_rejected` | 422；`string_too_short` |
| 2001 字元以上 | `test_too_long_message_is_rejected` | 422；`string_too_long` |
| 無效 API 回覆風險值 | `test_bad_risk_falls_back_to_keywords` | fallback to keyword |
| 未知 scam_type | `test_unknown_scam_type_falls_back_to_keywords` | fallback to keyword |
| red_flags 非文字項目 | `test_red_flags_not_text_falls_back_to_keywords` | fallback to keyword |
| 資料庫失敗 | `test_database_down_gives_null_id` | 200、`id: null` |
| 每日限額 | `test_daily_limit_stops_before_the_judge` | 429；judge call count = 0 |
