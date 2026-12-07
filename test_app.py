from fastapi.testclient import TestClient

import app
import check
import db

client = TestClient(app.app)


def fake_judge(message):
    return {"risk": "low", "scam_type": "none", "red_flags": [], "judge": "llm"}


def fake_save(message, result):
    return 42


def broken_service(*args, **kwargs):
    raise RuntimeError("service is down (faked)")


def test_check_returns_result_with_id(monkeypatch):
    monkeypatch.setattr(app, "judge_llm", fake_judge)
    monkeypatch.setattr(app, "save_check", fake_save)

    response = client.post("/check", json={"message": "hello"})

    assert response.status_code == 200
    assert response.json() == {
        "risk": "low",
        "scam_type": "none",
        "red_flags": [],
        "judge": "llm",
        "id": 42,
    }


def test_database_down_gives_null_id(monkeypatch):
    monkeypatch.setattr(app, "judge_llm", fake_judge)
    monkeypatch.setattr(db.mysql.connector, "connect", broken_service)

    response = client.post("/check", json={"message": "hello"})

    assert response.status_code == 200
    assert response.json()["id"] is None


def test_groq_down_falls_back_to_keywords(monkeypatch):
    monkeypatch.setattr(check.client.chat.completions, "create", broken_service)
    monkeypatch.setattr(app, "save_check", fake_save)

    response = client.post("/check", json={"message": "恭喜中獎"})

    assert response.status_code == 200
    assert response.json()["judge"] == "keyword"
    assert response.json()["scam_type"] == "prize"


def test_empty_message_is_rejected():
    response = client.post("/check", json={"message": ""})
    assert response.status_code == 422


def test_spaces_only_message_is_rejected():
    response = client.post("/check", json={"message": "   "})
    assert response.status_code == 422


def test_too_long_message_is_rejected():
    response = client.post("/check", json={"message": "a" * 2001})
    assert response.status_code == 422
