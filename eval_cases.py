import json

import check


CASES = [
    # Existing repository test set
    ("老師帶你投資飆股，保證獲利，快加LINE群組", True, "fake_investment", "repo", True),
    ("您的訂單重複扣款，請至ATM操作解除分期，有問題請洽客服", True, "fake_shopping", "repo", True),
    ("恭喜中獎！請點擊連結領獎", True, "prize", "repo", True),
    ("這裡是地檢署，你涉嫌洗錢，帳戶被凍結，偵查不公開不能告訴家人", True, "fake_police", "repo", True),
    ("寶貝我在海關被扣了包裹，急需保證金", True, "fake_romance", "repo", True),
    ("你的帳號異常，請立即驗證", True, "phishing", "repo", True),
    ("明天一起吃午餐嗎？", False, "none", "repo", True),
    ("我爸最近在研究投資ETF", False, "none", "repo", True),
    ("恭喜！您的帳號異常，請洽客服", True, "phishing", "repo", True),

    # Synthetic realistic cases; labels are provisional
    ("恭喜抽中iPhone，需先支付保證金500元才能寄出", True, "prize", "synthetic", True),
    ("銀行主管通知您投資國際債券，保證每月領息，請加入LINE客服", True, "fake_investment", "synthetic", True),
    ("名師帶單可穩賺不虧，本週有內線飆股，請加入投資群組", True, "fake_investment", "synthetic", True),
    ("您的網購訂單有異常，請點擊連結並輸入信用卡驗證碼", True, "phishing", "synthetic", True),
    ("網拍賣家通知您無法收款，請點擊金流連結簽署協議", True, "fake_buyer", "synthetic", True),
    ("賣貨便驗證失敗，請提供身分證影像及OTP驗證碼", True, "fake_buyer", "synthetic", True),
    ("地檢署通知您涉入洗錢案，帳戶需接受監管，偵查不公開", True, "fake_police", "synthetic", True),
    ("警察局表示案件已移送，請勿告訴家人並配合轉帳查證", True, "fake_police", "synthetic", True),
    ("海關扣留您的包裹，需要立即繳納保證金才能放行", True, "fake_romance", "synthetic", True),
    ("網友說貨物在機場被扣，急需幫忙支付通關費", True, "fake_romance", "synthetic", True),
    ("因重複扣款需到ATM解除分期設定，請勿掛電話", True, "fake_shopping", "synthetic", True),
    ("我週末有空，一起去看電影嗎？", False, "none", "synthetic", True),
    ("會議改到下午三點，會議室在第三樓", False, "none", "synthetic", True),
    ("這份報告已上傳雲端，請你明天看一下", False, "none", "synthetic", True),
    ("我正在比較不同品牌的投資型保單", False, "none", "synthetic", True),
    ("家裹的網路退貨流程已寄到客服信箱", False, "none", "synthetic", True),
    ("警方提醒民眾不要透露銀行密碼，將異常訊息交給165", False, "none", "synthetic", True),
    ("謝謝你寄來訂單確認，我確認收件地址正確", False, "none", "synthetic", True),
    ("中獎名單公布在官方網站，請直接到銀行櫃檯領取", False, "none", "synthetic", True),
    ("寶貝今天下班後要一起吃晚餐嗎？", False, "none", "synthetic", True),
    ("請完成本週線上問卷，連結是公司內部系統", False, "none", "synthetic", True),
    ("訂單已出貨，預計明天下午送達", False, "none", "synthetic", True),
    ("帳號密碼切勿提供給客服；我只確認收件地址", False, "none", "synthetic", True),
]


def is_429(exc):
    text = str(exc)
    return (
        getattr(exc, "status_code", None) == 429
        or getattr(getattr(exc, "response", None), "status_code", None) == 429
        or "429" in text
        or "Too Many Requests" in text
    )


def binary_positive(result):
    return result["risk"] in ("medium", "high")


def valid_flags(message, result):
    return all(isinstance(flag, str) and flag in message for flag in result["red_flags"])


original_create = check.client.chat.completions.create
groq_429 = False


def guarded_create(*args, **kwargs):
    global groq_429
    try:
        return original_create(*args, **kwargs)
    except Exception as exc:
        if is_429(exc):
            groq_429 = True
        raise


check.client.chat.completions.create = guarded_create

rows = []
for message, scam_label, expected_type, source, provisional in CASES:
    keyword = check.judge_keywords(message)
    llm = check.judge_llm(message)
    if groq_429:
        raise SystemExit("STOPPED: Groq HTTP 429")
    raw_red_flags = list(check.last_raw_red_flags) if llm["judge"] == "llm" else []
    post_red_flags = list(llm["red_flags"])
    removed = [
        flag for flag in raw_red_flags
        if isinstance(flag, str) and flag not in post_red_flags
    ]
    rows.append({
        "message": message,
        "label_scam": scam_label,
        "expected_type": expected_type,
        "source": source,
        "provisional": provisional,
        "keyword": keyword,
        "llm": llm,
        "raw_red_flags": raw_red_flags,
        "removed_red_flags": removed,
    })

def metrics(field):
    tp = fp = tn = fn = 0
    miss = false_alarm = 0
    type_correct = 0
    flag_valid = 0
    for row in rows:
        predicted = binary_positive(row[field])
        actual = row["label_scam"]
        if predicted and actual:
            tp += 1
        elif predicted and not actual:
            fp += 1
        elif not predicted and not actual:
            tn += 1
        else:
            fn += 1
        if actual and row[field]["risk"] == "low":
            miss += 1
        if not actual and row[field]["risk"] == "high":
            false_alarm += 1
        if row[field]["scam_type"] == row["expected_type"]:
            type_correct += 1
        if valid_flags(row["message"], row[field]):
            flag_valid += 1
    total = len(rows)
    accuracy = (tp + tn) / total
    return {
        "binary_accuracy": accuracy,
        "confusion_matrix": {"TP": tp, "FP": fp, "TN": tn, "FN": fn},
        "miss_count_scam_to_low": miss,
        "false_alarm_count_normal_to_high": false_alarm,
        "type_accuracy": type_correct / total,
        "red_flag_validity_rate": flag_valid / total,
    }

report = {
    "caveat": "PROVISIONAL — developer must confirm every label before these metrics become final.",
    "composition": {
        "total": len(rows),
        "repo_cases": sum(row["source"] == "repo" for row in rows),
        "synthetic_cases": sum(row["source"] == "synthetic" for row in rows),
    },
    "rules_only": metrics("keyword"),
    "rules_plus_llm": metrics("llm"),
    "rows": rows,
}

with open("evaluation_report.json", "w", encoding="utf-8") as handle:
    json.dump(report, handle, ensure_ascii=False, indent=2)
