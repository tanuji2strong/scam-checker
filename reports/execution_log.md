
## Task 0 — 2026-12-11 00:30:22 +0800
- Backup exists: yes
- Backup file count: 35 (including all mirrored project directories)
- Scamchecker backup transcript files: 7
- Exported user/assistant transcripts: ai_transcripts/29500b55-d40d-4aff-912d-4f6a5d2c9e51.md, ai_transcripts/fb3b8fed-cc84-44a8-8ac7-8462ca4e1b7b.md
- Masked pattern inventory: masked_items.txt
- Timeline: timeline.md

### File inventory
- timeline.md
- ai_transcripts/
- masked_items.txt
- actions_status.txt
- execution_log.md

## Task 1 — 2026-12-11 00:30:22 +0800
- Created attribution and evidence package: section6_draft.md
- Evidence files: disclosure_evidence/D1.md through D5.md
- Unsupported-history policy applied: [NO LOG RETAINED — developer statement only]
- Developer understanding blanks left in section6_draft.md; no [JO:] content invented

### File inventory
- section6_draft.md
- disclosure_evidence/D1.md
- disclosure_evidence/D2.md
- disclosure_evidence/D3.md
- disclosure_evidence/D4.md
- disclosure_evidence/D5.md

## Task 2 — 2026-12-11 00:30:22 +0800
- Source `report_draft.md` was absent; created `report_draft_v2.md` from repository/code evidence.
- Removed/avoided Gemini-only claim in the model section.
- Corrected requested character substitutions in the report draft; scan confirmed no remaining `犗犂`, `風隅`, `中獨`, or `重褓` matches.
- Prompt-version search in exported transcripts found no second complete SYSTEM_PROMPT version; added `[JO: describe one real adjustment]`.
- Section 4 distinguishes 3-key model output and 4-key `/check` output; S1-S4 remain human screenshot placeholders.

### File inventory
- report_draft_v2.md

## Task 3 — 2026-12-11 00:30:22 +0800
- `pytest -v`: 13 passed in 0.36 seconds; output in pytest_output.txt.
- Test mapping: test_mapping.md
- API observations: empty=422 string_too_short; 2001 chars=422 string_too_long; daily limit=429.
- Nine existing cases from `check.TESTS` ran three times via run_cases.py.
- No Groq 429 occurred, so no 429 stop condition triggered.
- Observed files: results_run1.json, results_run2.json, results_run3.json, consistency_table.md.
- GitHub Actions status fetched to actions_status.txt.
- Deployed GET times: 27.628185 s, 0.143192 s; recorded in coldstart_note.md.

### File inventory
- pytest_output.txt
- test_mapping.md
- run_cases.py
- run_cases_output.txt
- api_observations.json
- results_run1.json
- results_run2.json
- results_run3.json
- consistency_table.md
- actions_status.txt
- coldstart_note.md

## Task 4 — 2026-12-11 00:30:22 +0800
- Created `.github/workflows/keep-warm.yml` with `*/10 * * * *` and Dec 15–21 active comment.
- Workflow not pushed and no production setting changed.
- DAILY_LIMIT remains unchanged in code; Render override instructions in HUMAN_TASKS.md.

### File inventory
- .github/workflows/keep-warm.yml
- HUMAN_TASKS.md

## Final file inventory
- execution_log.md
- timeline.md
- masked_items.txt
- ai_transcripts/
- disclosure_evidence/
- section6_draft.md
- report_draft_v2.md
- pytest_output.txt
- test_mapping.md
- run_cases.py
- run_cases_output.txt
- api_observations.json
- results_run1.json
- results_run2.json
- results_run3.json
- consistency_table.md
- actions_status.txt
- coldstart1.txt
- coldstart_note.md
- .github/workflows/keep-warm.yml
- HUMAN_TASKS.md

## Correction/Recovery Task A — 2026-12-11 08:37
- Verified `grep`: `judge` is injected in `check.py:118`; `app.py:32-34` calls `judge_llm()`, saves result, and adds `id`.
- `results_run1.json` entry wrapper has keys `message` and `result`; the nested result has 4 keys: `risk`, `scam_type`, `red_flags`, `judge`.
- Rewrote report Section 4 in `report_draft_v3.md`; deleted contradictory app.py judge claim and labelled results run files as judge_llm outputs.

## Correction/Recovery Task B — 2026-12-11 08:37
- Prompt extraction used all transcript JSONL message/tool content; transcript snippets did not establish two distinct complete SYSTEM_PROMPT variants.
- `git log -p --follow -- check.py` showed prompt introduction and formatting/model-line changes, but no separate prompt redesign commit detected; final report states no invented before→after iteration.
- Section 3 in `report_draft_v3.md` documents privacy redesign 8332220/D5 and validation hardening 64b4e09/D4.

## Correction/Recovery Task C — 2026-12-11 08:37
- Updated `section6_draft_v2.md` with W8 chain: proposal 2026-10-30, graded 10/10 2026-11-17, commits 2026-11-19–2026-12-08, final submission opened 2026-12-09.
- W8/final Moodle screenshots remain human tasks pending attachment.
- Added proposal §14 AI disclosure continuity statement.

## Correction/Recovery Task D — 2026-12-11 08:37
- Added P1 red_flag substring filtering after `check_answer()` in `check.py`.
- Added `test_fabricated_red_flag_is_removed` to `test_app.py`.
- Final pytest: 14 passed in 0.42 seconds; evidence in pytest_output.txt.
- Removed re-verification limitation from report and documented validity mechanism.

## Correction/Recovery Task E — 2026-12-11 08:37
- Added 23 synthetic/realistic cases plus 9 repo cases; total 32.
- No claim made that this is a real 165/Cofacts dataset.
- Generated `evaluation_report.md` and `evaluation_report.json`; all labels marked PROVISIONAL.
- Rules-only: accuracy 0.8125, type accuracy 0.7500, red_flag validity 1.0000.
- Rules+LLM: accuracy 0.9688, type accuracy 0.9062, red_flag validity 1.0000.
- Miss scam→low 0; normal→high false alarm 0.

## Correction/Recovery Task F — 2026-12-11 08:37
- Added exact text-only scope-reduction statement to report Section 5, with mandated un納入/未納入 proofreading correction applied.
- Added final text-generation scope pointer to report Section 2.

## Correction/Recovery Task G — 2026-12-11 08:37
- Created `report_draft_v3.md`.
- Replaced garbled terms, translated English section headings to Chinese, stripped report preamble, and retained `[JO:]` blanks as questions.
- Updated `HUMAN_TASKS.md` to developer-only tasks.
- No image-generation code or Colab workflow was created.

## Corrected file inventory
- report_draft_v3.md
- section6_draft_v2.md
- HUMAN_TASKS.md
- evaluation_report.md
- evaluation_report.json
- eval_cases.py
- execution_log.md
- pytest_output.txt
- check.py
- test_app.py

## Task 1–7 Final Audit — 2026-12-11 09:03
- No Groq re-run occurred. The 32-case raw red_flags were not separately recorded in prior stored predictions.
- Updated `check.py` to retain `last_raw_red_flags` before the P1 substring filter without adding keys to `/check` output.
- Updated `eval_cases.py` to prepare raw/pre-filter, post-filter, and removed-red-flags fields for a future run.
- Replaced circular 1.0000 claim with: post-filter validity is 32/32 by construction; pre-filter validity and removed count remain unmeasured.

## Task 2 Final Audit — 2026-12-11 09:03
- Created `label_review_checklist.md` with 32 cases; source is repo-original or synthetic; confirm/reject columns remain blank and all labels remain PROVISIONAL.

## Task 3 Final Audit — 2026-12-11 09:03
- Recomputed from stored `evaluation_report.json` predictions.
- Scam-only type accuracy denominator: 18 scam cases. Rules-only 16/18=0.8889; Rules+LLM 16/18=0.8889.
- Binary denominator: 32 cases (18 scam,14 normal).
- Miss denominator: 18 scam cases; both 0.
- Normal→high denominator:14 normal cases; Rules-only0, Rules+LLM0.
- The stored Rules+LLM confusion matrix FP=1 is a normal→medium false alarm: “中獎名單公布在官方網站，請直接到銀行櫃檯領取”.

## Task 4 Final Audit — 2026-12-11 09:03
- Searched both specified transcript JSONL files for assistant text blocks/tool_use inputs containing the exact prompt phrase.
- D6 was not found: matches were in user/tool_result contexts. No assistant-authored evidence was added.
- Updated `section6_draft_v3.md` attribution row and added a [JO: statement] prompt.

## Task 5–7 Final Audit — 2026-12-11 09:03
- Created self-contained `report_draft_v4.md` with Section 6 inlined.
- Created `evaluation_report_v2.md`.
- Updated `HUMAN_TASKS.md` with URL-bar scope and all remaining developer-only actions.
- Final pytest: 14 passed in 0.36 seconds.

## Final file inventory
- report_draft_v4.md
- evaluation_report_v2.md
- label_review_checklist.md
- section6_draft_v3.md
- HUMAN_TASKS.md
- execution_log.md
- check.py
- eval_cases.py
- evaluation_report.json
- evaluation_report.md
- pytest_output.txt
