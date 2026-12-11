2026-11-19 686dd80 step A
2026-11-19 bdd0c39 step b
2026-11-19 73058b5 phase 1 done
2026-11-19 73caad7 fixes
2026-11-19 dba7c64 llm
2026-11-19 cc1f360 lanjut
2026-11-19 b39a82e lol
2026-11-23 dc0ce1a Add keyword fallback and temperature 0 to LLM judge
2026-11-23 551ad33 Add checks table schema and DB connection test
2026-11-23 c619e2e Label each result with the judge that produced it
2026-11-23 c2db8de Add requirements.txt
2026-11-23 12b55a8 Add save_check to store a check in MySQL
2026-11-23 b46e5e1 all here lol
2026-11-23 a70aacf save_check has error hhandling
2026-11-23 b189073 Save each LLM check to MySQL
2026-11-23 eceb039 Add stats queries for risk, scam type, and judge
2026-11-29 d29cba5 Guard test loop and add FastAPI and pytest to requirements
2026-11-29 e5e9ebc Add FastAPI app with POST /check
2026-11-29 f0e180c Limit message to 1-2000 characters
2026-12-03 e0ffab7 Ignore __pycache__
2026-12-07 2087ffc Save each check and add web page
2026-12-07 6de8d2f Add API tests with Groq and MySQL faked
2026-12-07 4c45c5f Run app and MySQL with Docker Compose
2026-12-07 eade881 Fix .gitignore: .venv and __pycache__ were merged into one line
2026-12-08 a3fe4aa Run tests with GitHub Actions
2026-12-08 517f177 Add README, env example, and judge results
2026-12-08 62cb703 Prepare Render and TiDB deploy with a daily limit
2026-12-08 3f23d12 Hide record number on the result card
2026-12-08 8332220 Stop storing message text and link the live demo
2026-12-08 747aefb Explain the wait when the server is waking up
2026-12-08 64b4e09 Validate LLM replies, tidy the result card and README
2026-12-08 95bd8d3 Remove early test scripts and update screenshot
