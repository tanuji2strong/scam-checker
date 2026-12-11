# 防詐小幫手 (scam-checker) project brief

Last updated: Nov 23, 2026. This file is the source of truth for the project's state. When something changes, the whole file is replaced with an updated version.

## 1. What this project is

A scam-message checker. Someone pastes a suspicious message and gets back a risk level, the scam type, and the exact phrases in the message that look like scam signs (red flags).

- Course: 生成式AI：文字與圖像生成的原理與實務 (1151-T05006), individual final project. The proposal (期末專案發想) was submitted Nov 6, 2026. The due date has not been given yet.
- Repo: GitHub `scam-checker` (user tanuji2strong). Local folder: `~/Documents/Projects/scamchecker` on my MacBook Pro.
- Purposes, in order:
  1. Learning by building: I can build and explain every part myself. My past projects were mostly AI-written, and this project is the fix for that.
  2. Proof for internship and job applications: Python, MySQL, Linux, Git, Docker, CI, and deployment, which every lane I applied to shares (security, QA, IT/infra, backend).
  3. The course grade.

## 2. Environment and resume routine

- MacBook Pro, VS Code, Python 3.14, virtual environment in `.venv`.
- Packages: `aisuite[groq]`, `python-dotenv`, `mysql-connector-python`.
- MySQL server 26.10.0 installed with Homebrew and kept running with `brew services`. Database `scamchecker`, app user `scamchecker` (least privilege: full access to that database only). Root has no password (local only).
- `.env` holds `GROQ_API_KEY`, `GEMINI_API_KEY` (commented out for now), `DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`. `.env` and `.venv/` are in `.gitignore`. `git ls-files .env` confirmed `.env` was never committed.

Resume routine:

```bash
cd ~/Documents/Projects/scamchecker
source .venv/bin/activate      # prompt shows (.venv)
brew services list             # mysql should say "started"
python hello_db.py             # prints a version tuple like ('26.10.0',)
git status                     # ideally "nothing to commit, working tree clean"
```

Useful MySQL commands (paste the `.env` password at the prompt; nothing shows while pasting):

```bash
mysql -u scamchecker -p scamchecker -e "DESCRIBE checks;"
mysql -u scamchecker -p scamchecker -e "SELECT * FROM checks;"
mysql -u root                  # admin login, for user or password fixes
```

## 3. System design

### What happens during one check (target end state)

1. Web page: the user pastes a message. The page sends it to `POST /check` in the FastAPI app.
2. Judge (`check.py`): sends the message to Groq (Qwen). If Groq fails or returns broken JSON, the keyword judge answers instead. The result is a dict: `{risk, scam_type, red_flags, judge}`.
3. Save check (`db.py`): writes the result as one row in the MySQL `checks` table.
4. The app returns the result dict to the page, which shows it as an HTML/CSS result card (colored by risk, red flags listed).

The FastAPI app and MySQL run as two containers in Docker Compose (W4). Groq is the only outside service.

### How code reaches the live demo

MacBook, then `git push` to GitHub, then GitHub Actions runs pytest (W5), then a free host serves the live demo (W6).

### Design ideas used

| Idea | Where it shows up |
|---|---|
| Each part has one job and a fixed input and output | Both judges return the same dict, so they can be swapped |
| Outside services fail, so plan B | Keyword fallback when Groq fails; if MySQL fails, the check still shows its result |
| The app is separate from the data | The app keeps nothing between requests; MySQL keeps the history |
| Secrets and least access | Keys in `.env`, never in code; the app's MySQL user only reaches its own database |
| Tests fake the outside services | pytest fakes the Groq call (W3) |
| Limits are part of the design | Groq free tier returns 429 errors at the limit; a public demo needs a daily cap |

## 4. Plan

About 15 project hours a week, around two part-time jobs and classes. The warehouse job starts in early January, so the target end is Dec 31, 2026.

| Week | Dates | Task | Spec written by | Status |
|---|---|---|---|---|
| W1 | Nov 19-25 | Tasks 1-2: keyword judge, LLM judge with fallback | Claude | Done Nov 19 |
| W2 | Nov 26-Dec 2 | Task 3: MySQL `checks` table, stats queries, parameterized queries | Claude (see section 6) | In progress, started early. Step 3A done |
| W3 | Dec 3-9 | Task 4: FastAPI + web page with HTML result card + pytest (Groq faked) | Options with Claude's lean, I choose | Not started |
| W4 | Dec 10-16 | Task 5: Docker Compose (app + MySQL) | Me, Claude reviews | Not started |
| W5 | Dec 17-23 | Task 6: GitHub Actions running pytest | Me, Claude reviews | Not started |
| W6 | Dec 24-31 | Deploy + README + course report | Me | Not started |

Time risk: W3 is the heaviest (FastAPI, first web page, and pytest are all new). W4 is also heavy (Docker is new). Cushions: the week of lead from W1 and the small W5.

## 5. Done work

### Task 1: keyword judge (`judge_keywords` in `check.py`)

- `KEYWORDS` dict of 7 scam types based on 165打詐儀錶板's top types: `fake_investment`, `fake_shopping`, `fake_buyer`, `fake_police`, `fake_romance`, `phishing`, `prize`.
- Nested loops over `KEYWORDS.items()`. Hits are appended to `red_flags`. Per-type score with king-of-the-hill tracking (strict `>`, ties go to the first-listed type). `best_type` starts as `"none"`.
- Risk comes from `len(red_flags)`: 0 is low, 1-2 is medium, 3 or more is high.
- Returns a dict so other code (printing, MySQL, the web page, pytest) can use the result as data, and so the LLM judge can replace it without changing anything outside the judge.

### Task 2: LLM judge (`judge_llm` in `check.py`)

- Groq free tier through aisuite, model string `"groq:qwen/qwen3.8-27b"` (chosen for Chinese). Backup model: `openai/gpt-oss-120b`. Going over the free limits gives a 429 error, not a charge.
- `temperature=0` for consistency (same message, same verdict, repeatable report numbers), not for accuracy.
- The client is created once at the top. The reply is parsed with `json.loads(response.choices[0].message.content)`.
- `try/except Exception`: on a failed call or broken JSON, it prints a note and returns `judge_keywords(message)`. Tested with a fake model name.
- `SYSTEM_PROMPT` (written by Claude at my request, counts as SHOW SOLUTION for the prompt; full text in `hello_llm.py`): JSON only with no code fences, exactly 3 keys with allowed values, a one-line definition per scam type, risk-level definitions, a rule that a topic alone is not a red flag, red flags copied exactly from the message, and two few-shot examples that don't overlap the 9 tests.

### The 9 test messages

| # | Message | Keyword judge | LLM judge (Nov 19 side-by-side run) |
|---|---|---|---|
| 1 | 老師帶你投資飆股，保證獲利，快加LINE群組 | high, fake_investment | same |
| 2 | 您的訂單重複扣款，請至ATM操作解除分期，有問題請洽客服 | high, fake_shopping | same |
| 3 | 恭喜中獎！請點擊連結領獎 | high, prize | same |
| 4 | 這裡是地檢署，你涉嫌洗錢，帳戶被凍結，偵查不公開不能告訴家人 | high, fake_police | same |
| 5 | 寶貝我在海關被扣了包裹，急需保證金 | high, fake_romance | same |
| 6 | 你的帳號異常，請立即驗證 | medium, phishing | high, phishing |
| 7 | 明天一起吃午餐嗎？ | low, none | low, none |
| 8 | 我爸最近在研究投資ETF | medium, fake_investment (deliberate false positive) | low, none (the clearest LLM win for the report) |
| 9 | 恭喜！您的帳號異常，請洽客服 | high, fake_shopping (tests using the top type's score, not the total) | medium, phishing (said high, phishing in an earlier run before temperature=0) |

Keyword red flags are single words. LLM red flags are longer phrases. All of them are exact pieces of the message, which lets the page highlight them later.

## 6. Task 3: MySQL `checks` table (in progress)

The spec was written by Claude (counts as SHOW SOLUTION for the spec only). The code is mine.

### Table (created Nov 23, in `schema.sql`)

```sql
CREATE TABLE checks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    checked_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    message TEXT NOT NULL,
    risk ENUM('low','medium','high') NOT NULL,
    scam_type VARCHAR(30) NOT NULL,
    red_flags JSON NOT NULL,
    judge ENUM('llm','keyword') NOT NULL
);
```

Each column answers one question: which check (`id`), when (`checked_at`), what was pasted (`message`), how dangerous (`risk`), what kind (`scam_type`), which phrases (`red_flags`, `[]` when none), and who answered (`judge`). `scam_type` is `VARCHAR` so an unexpected LLM value doesn't make the save fail.

### Code plan

- `schema.sql`: the `CREATE TABLE`, run once with `mysql -u scamchecker -p scamchecker < schema.sql`. In W4, Docker can run it automatically when MySQL first starts.
- Each judge labels its own result: `judge_keywords` adds `"judge": "keyword"`, and `judge_llm` adds `"judge": "llm"` after `json.loads`. The fallback path needs no change.
- `db.py`: `save_check(message, result)` with a parameterized `INSERT` (`%s` placeholders, values passed separately), `json.dumps` for `red_flags`, `commit`, returns the new row's ID. If MySQL fails, it prints a note and returns `None`, so the check still shows its result.
- The loop in `check.py` calls `save_check(message, result)` after each judge call. In W3, the FastAPI endpoint calls it instead.
- `stats.sql`: 3 queries. Checks per risk level, scam types from most to least common, and how often the keyword fallback answered.

### Build steps

| Step | What | How I know it worked | Status |
|---|---|---|---|
| 3A | Write `schema.sql`, run it | `DESCRIBE checks;` shows the 7 columns | Done Nov 23 (commit suggested; confirm it was pushed) |
| 3B | Add the `"judge"` key in both judges | Printed results show `judge`; a fake model name gives `'judge': 'keyword'` | Next |
| 3C | Write `save_check` in `db.py`, test with one message | One row in `SELECT * FROM checks;` | |
| 3D | Call it from the loop, run all 9 tests | 9 rows, values match the printed results | |
| 3E | Write the 3 queries in `stats.sql` | Numbers match a hand count | |
| 3F | Risky tests, then commit and push | Done checks 4-7 below pass | |

### Done checks for task 3

1. `DESCRIBE checks;` shows the 7 columns.
2. Running `check.py` over the 9 tests adds 9 rows with correct values (test 7: low, none, `[]`).
3. Each stats query returns numbers that match a hand count of the 9 results.
4. Injection test: a message like `I'm your bank'); DROP TABLE checks; --` saves as plain text, and the table still exists.
5. Fallback recorded: with a fake model name, the new rows say `keyword`.
6. MySQL down (`brew services stop mysql`): `check.py` still prints all 9 results plus a "save failed" note.
7. `schema.sql`, `db.py`, and the `check.py` changes are pushed, and `.env` is not in the commit.

## 7. Decisions log

| Date | Decision | Reason |
|---|---|---|
| Nov 19 | Groq + Qwen through aisuite, temperature 0 | Free, no card, good at Chinese; consistency for the report |
| Nov 19 | Keyword judge kept as the fallback and the baseline | Plan B when the LLM fails; comparison for the report |
| Nov 23 | Generated image card (防詐警示圖卡) dropped | Image generation isn't required for the course; the useful part of the card is the text |
| Nov 23 | Result shown as an HTML/CSS card on the page | More stable (no outside service, no quota), exact Chinese text, almost no extra work |
| Nov 23 | `red_flags` stored as a JSON column | Simplest; none of the stats questions count individual flags. A separate `red_flags` table is a possible stretch if there's time |
| Nov 23 | Full message text saved for now | Real samples for the report and debugging; to revisit before the public deploy (privacy) |
| Nov 23 | MySQL failure doesn't block the result | Same idea as the LLM fallback: the verdict matters more than the history row |
| Nov 23 | Specs written as concrete options with Claude's lean, not open questions | Open spec questions were too unfamiliar to answer |

Leaning for W3 (not decided): a JSON endpoint (`POST /check` returns the result dict) plus a small `fetch()` call on the page, so pytest can test the endpoint directly. Plain HTML, CSS, and a few lines of JavaScript; no framework.

## 8. Open items

- Security: the Groq and Gemini keys were pasted into a chat on Nov 23 and should be rotated (delete, recreate, update `.env`). Low risk (free tiers), cheap fix.
- Course due date: not given yet. The plan assumes Dec 31 or later.
- Report: compare Groq vs Gemini (Gemini key is ready; check whether aisuite's Google provider takes an AI Studio key or wants Google Cloud/Vertex), run each test about 3 times, decide the rule for what counts as "correct" (tests 6 and 9 have no single right answer), optional harder tests (a real bank notice, a keyword-free scam), and one sentence on why the proposal's image card became an HTML card.
- W6 hosting gap: where MySQL lives once deployed. Render's free tier has no MySQL, and Aiven's free MySQL is retired. Options: move the Oracle Cloud Always Free VM earlier (needs a real card) or find another free MySQL host when W6 comes.
- Before going public: a daily usage cap so strangers can't use up the Groq quota, a strong new database password, and the message-text privacy decision.
- After finishing: show the project once to a human (for example, my project supervisor) for a hiring-manager view.

## 9. Interview use

Being able to redraw the runtime design from memory and explain why each part exists is the test of readiness. Practice questions:

- Your app calls an LLM. What happens if it's slow or down?
- Why MySQL? What's stored in each row?
- How would you stop one user from using up your quota?
- How do you prevent SQL injection here?
