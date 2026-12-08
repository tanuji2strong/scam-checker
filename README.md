# 防詐小幫手 (scam-checker)

![tests](https://github.com/tanuji2strong/scam-checker/actions/workflows/test.yml/badge.svg)

Paste a suspicious Chinese message and get a risk level, the scam type, and the phrases in the message that look like scam signs.

Example, for `恭喜中獎！請點擊連結領獎`:

```json
{"risk": "high", "scam_type": "prize", "red_flags": ["恭喜中獎", "請點擊連結領獎"], "judge": "llm", "id": 3}
```

## How one check works

1. The web page (`index.html`) sends the message to `POST /check`.
2. The LLM judge (`check.py`) asks Qwen on Groq. If the call fails or the reply is not valid JSON, a keyword judge answers instead.
3. The result is saved as one row in MySQL (`db.py`). If saving fails, the result is still returned, with `"id": null`.
4. The page shows the result as a card colored by risk.

Built with Python, FastAPI, MySQL, Docker Compose, pytest and GitHub Actions.

## Run it with Docker

You need Docker and a [Groq API key](https://console.groq.com/keys).

```bash
git clone https://github.com/tanuji2strong/scam-checker.git
cd scam-checker
cp .env.example .env          # then edit .env
docker compose up --build
```

Open <http://127.0.0.1:8000>. The table is created the first time the database starts.

To see counts by risk level, scam type and judge:

```bash
docker compose exec -T db sh -c 'mysql -u"$MYSQL_USER" -p"$MYSQL_PASSWORD" "$MYSQL_DATABASE"' < stats.sql
```

## Tests

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -v
```

The tests fake Groq and MySQL, so they need no API key and no database. GitHub Actions runs them on every push.

## Keyword judge vs LLM judge

Results for 9 test messages are in [results.md](results.md). The two judges differ on 3 of them. The clearest case is `我爸最近在研究投資ETF` (my dad is reading about ETFs): the keyword judge says medium risk because it sees 投資, and the LLM says low risk.

Nine hand-written messages are a small check, not a measure of accuracy.

## Current limits

- There is no public demo yet. Setup steps for one are in [DEPLOY.md](DEPLOY.md).
- The daily limit (`DAILY_LIMIT`, default 200) is shared by everyone, so one person can use it all. If the database is down, the limit is not enforced.
- The full message text is stored in the database.
- The LLM's reply must be valid JSON, but its values are not checked against the allowed list.
