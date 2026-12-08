from fastapi.testclient import TestClient

import app
import check
import db

client = TestClient(app.app)


def fake_judge(message):
    return {"risk": "low", "scam_type": "none", "red_flags": [], "judge": "llm"}


def fake_save(result):
    return 42


def count_zero():
    return 0


def broken_service(*args, **kwargs):
    raise RuntimeError("service is down (faked)")


def test_check_returns_result_with_id(monkeypatch):
    monkeypatch.setattr(app, "count_checks_today", count_zero)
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
    monkeypatch.setattr(app, "count_checks_today", count_zero)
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


def test_daily_limit_stops_before_the_judge(monkeypatch):
    calls = []

    def recording_judge(message):
        calls.append(message)
        return fake_judge(message)

    def count_five():
        return 5

    monkeypatch.setenv("DAILY_LIMIT", "5")
    monkeypatch.setattr(app, "count_checks_today", count_five)
    monkeypatch.setattr(app, "judge_llm", recording_judge)

    response = client.post("/check", json={"message": "hello"})

    assert response.status_code == 429
    assert len(calls) == 0


def test_hosted_database_settings_are_used(monkeypatch):
    seen = {}

    def recording_connect(**settings):
        seen.update(settings)

    monkeypatch.setenv("DB_PORT", "4000")
    monkeypatch.setenv("DB_SSL_CA", "/path/to/ca.crt")
    monkeypatch.setattr(db.mysql.connector, "connect", recording_connect)

    db.connect()

    assert seen["port"] == 4000
    assert seen["ssl_ca"] == "/path/to/ca.crt"
    assert seen["ssl_verify_cert"] is True
    assert seen["ssl_verify_identity"] is True


def test_message_text_is_not_stored(monkeypatch):
    saved = []

    class FakeCursor:
        lastrowid = 7

        def execute(self, sql, values):
            saved.extend(values)

    class FakeConnection:
        def cursor(self):
            return FakeCursor()

        def commit(self):
            pass

        def close(self):
            pass

    def fake_connect():
        return FakeConnection()

    monkeypatch.setattr(db, "connect", fake_connect)
    result = {"risk": "high", "scam_type": "prize", "red_flags": ["secret words"], "judge": "llm"}

    new_id = db.save_check(result)

    assert new_id == 7
    assert saved == ["", "high", "prize", "[]", "llm"]
