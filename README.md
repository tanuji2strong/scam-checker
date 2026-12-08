# 防詐小幫手 (scam-checker)

Built as a final project for a generative AI course at National Chi Nan University (NCNU), using the most common scam types reported to Taiwan's 165 anti-fraud hotline.

![tests](https://github.com/tanuji2strong/scam-checker/actions/workflows/test.yml/badge.svg)

Paste a suspicious Traditional Chinese message and get a risk level, the scam type, and the phrases in the message that look like scam signs.

**Live demo:** <https://scam-checker-qgzf.onrender.com> (free hosting: the first visit after a quiet period takes about a minute)

![Result card for a fake-police message](screenshots/screenshot.png)

Example, for `恭喜中獎！請點擊連結領獎`:

```json
{"risk": "high", "scam_type": "prize", "red_flags": ["恭喜中獎", "請點擊連結領獎"], "judge": "llm", "id": 3}
```

## How one check works

1. The web page (`index.html`) sends the message to `POST /check`.
2. The LLM judge (`check.py`) asks Qwen on Groq. If the call fails, the reply is not valid JSON, or it contains a value that is not allowed, a keyword judge answers instead.
3. The risk level, scam type and judge are saved as one row (`db.py`). The message text and flagged phrases are not stored. If saving fails, the result is still returned, with `"id": null`.
4. The page shows the result as a card colored by risk.

Built with Python, FastAPI, MySQL, Docker Compose, pytest and GitHub Actions. The live demo runs on Render with a TiDB Cloud database.

## Run it with Docker

You need Docker and a [Groq API key](https://console.groq.com/keys).

```bash
git clone https://github.com/tanuji2strong/scam-checker.git
cd scam-checker
cp .env.example .env          # then fill in GROQ_API_KEY and DB_PASSWORD
docker compose up --build
```

Open <http://127.0.0.1:8000>. The table is created the first time the database starts.

To see counts by risk level, scam type and judge:

```bash
docker compose exec -T db sh -c 'mysql -u"$MYSQL_USER" -p"$MYSQL_PASSWORD" "$MYSQL_DATABASE"' < stats.sql
```

## Deploying

The steps for Render and TiDB Cloud are in [DEPLOY.md](DEPLOY.md).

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

- The daily limit (`DAILY_LIMIT`, default 200) is shared by everyone, so one person can use it all. If the database is down, the limit is not enforced.
- Messages are sent to Groq for analysis.
