---
id: 8
date: 2026-12-04
tool: Claude (claude.ai, agent session with GitHub access) + a Claude reviewer sub-agent
model: Claude Opus 5.5
stage: review
---
## Prompt summary

Agentic code review (T7): start a separate reviewer agent with only context-engineering material (requirements, AGENTS.md, repo map, grader rules, source files), verify every important finding, apply accepted/corrected changes in separate commits, document decisions in `docs/05_ai_review.md`.

## Exact prompt

```
Exchange #8 — stage: REVIEW (T7 agentic code review).

Context: repo https://github.com/serikkulinkar07-png/tsis01-24B032025. All checks pass (check_site.py 35/35, quality_checks.py 21/21). Requirements: docs/requirements.csv; conventions: AGENTS.md.

TASKS
1. Launch a separate reviewer agent (subagent) that has NOT seen how this code was written. Give it only context engineering material: the requirements (requirements.csv), AGENTS.md, the repository map from README.md, the grader rules from the Submission Guide, and the files in src/ and docs/tools/. Ask it to review against four areas: requirements coverage, security, accessibility, maintainability. Each finding must have: ID, file and line, severity, problem, concrete suggestion.
2. Verify every important finding yourself (re-read the code, run a check or test) before deciding. Classify each one: accepted (applied as suggested), corrected (the idea is right but the suggested fix is wrong or incomplete — apply a better fix and explain), rejected (wrong, not applicable or not worth it — explain why with evidence). Do not invent findings to reach the numbers; if the reviewer gives fewer than needed, say so.
3. Apply accepted and corrected changes, each in its own commit referencing the finding ID; re-run check_site.py and quality_checks.py (and compare_screens.py if the look could change).
4. Write docs/05_ai_review.md: context given to the agent, the reviewer's raw findings (complete), and the required table "ID | Suggestion | Decision | Reason | Evidence (commit, file, test)" with at least 3 accepted, 1 corrected and 1 rejected if the real findings allow it.

Push, report SHAs, rebuild the upload zip and update the preview. Report only what you actually ran. Answer in English with headings and tables; end with changed files and what is next.
```

## Complete response

This exchange had two AI outputs:

1. **The reviewer sub-agent's report** — reproduced in full (all 24 findings and its overall assessment) in [`docs/05_ai_review.md`](../docs/05_ai_review.md), section "Reviewer's raw findings".
2. **The main agent's work and final report** — the final report ("Exchange #8: Agentic review report": how the review was run, decisions 18 accepted / 4 corrected / 3 rejected, two of its own mistakes found by its checks, results 49/49 and 21/21, 25 commits, summary) is captured completely in the screenshots [`docs/evidence/ex08-1.png`](../docs/evidence/ex08-1.png) … [`ex08-4.png`](../docs/evidence/ex08-4.png). Every decision with its reason and evidence is in the table in `docs/05_ai_review.md`.

Main steps visible in the chat: reproduced F-01, F-02, F-03, F-06 with its own browser script; applied 14 site fixes and 10 test/tooling changes in separate commits; proved each stronger test with a mutation test (old CSS from `20237af`, a deleted JPG and renamed WebP, a misspelled i18n key); checked visual impact with `compare_screens.py`; found and fixed two of its own mistakes; wrote `docs/05_ai_review.md`; pushed; rebuilt the zip; updated the preview.

## Output used

- 18 accepted and 4 corrected suggestions applied (see the table in `docs/05_ai_review.md`); 3 rejected with reasons.
- Stronger tests: `check_site.py` 49 checks, stricter `quality_checks.py`; `tests.csv` T-28 … T-31; defects D-05 and D-06.

## Problems found

- The reviewer found real defects our tests had missed: header overflow at 1081–1199 px in ru/kk (hidden by `overflow-x:hidden`), an unreachable mobile menu on short screens, untested lazy images.
- One reviewer suggestion (РФМШ in the English text) did not fit English readers and was corrected; the HSTS part of F-08 was postponed until HTTPS works on the host.
- The main agent's first version of F-19 broke hidden text on language switch, and a later version extended a link underline — both caught by its own checks and fixed.

## Changes made

None by me to the code. I reviewed the decision table.

## Verification sources

- Reviewer report and decision table: `docs/05_ai_review.md`.
- Logs: `docs/evidence/tests/check_site-local.log` (49/49), `quality_checks-local.log` (21/21), `contrast.json`.
- Commits listed in `docs/05_ai_review.md` (e.g. `aa0c081`, `be7b822`, `02efcb5`, `1222b8c`).
- WCAG 2.1 (2.5.3, 1.4.10, 3.1.2) for the accessibility findings.
- Screenshots of this exchange: `docs/evidence/ex08-1.png` … `ex08-4.png`.
