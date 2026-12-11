import json

from fastapi.testclient import TestClient

import app
import check


CASES = list(check.TESTS)


def has_429(exc):
    text = str(exc)
    status_code = getattr(exc, "status_code", None)
    response = getattr(exc, "response", None)
    response_status = getattr(response, "status_code", None)
    return (
        status_code == 429
        or response_status == 429
        or "429" in text
        or "Too Many Requests" in text
    )


def write_api_observations():
    test_client = TestClient(app.app)

    empty = test_client.post("/check", json={"message": ""})
    too_long = test_client.post("/check", json={"message": "a" * 2001})

    original_count = app.count_checks_today
    app.count_checks_today = lambda: 5
    try:
        app.DUMMY_DAILY_LIMIT = None
        import os

        os.environ["DAILY_LIMIT"] = "5"
        limited = test_client.post("/check", json={"message": "恭喜中獎"})
    finally:
        app.count_checks_today = original_count

    observations = {
        "empty_status": empty.status_code,
        "empty_json": empty.json(),
        "too_long_status": too_long.status_code,
        "too_long_json": too_long.json(),
        "daily_limit_status": limited.status_code,
        "daily_limit_json": limited.json(),
    }
    with open("api_observations.json", "w", encoding="utf-8") as handle:
        json.dump(observations, handle, ensure_ascii=False, indent=2)


write_api_observations()

original_create = check.client.chat.completions.create
groq_429 = False


def create_with_429_detection(*args, **kwargs):
    global groq_429
    try:
        return original_create(*args, **kwargs)
    except Exception as exc:
        if has_429(exc):
            groq_429 = True
        raise


check.client.chat.completions.create = create_with_429_detection

for run_number in range(1, 4):
    if groq_429:
        break
    results = []
    for message in CASES:
        result = check.judge_llm(message)
        if groq_429:
            break
        results.append({"message": message, "result": result})
    with open(
        f"results_run{run_number}.json",
        "w",
        encoding="utf-8",
    ) as handle:
        json.dump(results, handle, ensure_ascii=False, indent=2)
    if groq_429:
        break
