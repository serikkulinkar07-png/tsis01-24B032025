---
id: 8
date: 2026-12-04
tool: Claude (claude.ai, agent session with GitHub access) + an independent Claude reviewer sub-agent
model: Claude Opus 5.5
stage: review
---
## Prompt summary

Agentic code review (T7): start a separate reviewer agent that has not seen how the code was written, give it only requirements, conventions, repository map, grader rules and the source files; verify every important finding; classify findings as accepted / corrected / rejected with evidence; apply changes in separate commits; document everything in `docs/05_ai_review.md`.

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

### Reviewer sub-agent output

The reviewer's complete output (24 findings F-01 … F-24 with file:line, severity, problem and suggestion, plus its overall assessment) is reproduced verbatim in [`docs/05_ai_review.md`](../docs/05_ai_review.md#reviewers-raw-findings-complete-as-returned) and is not duplicated here.

### Main agent — progress messages and final report

Tool actions shown in the chat: the reviewer sub-agent was started (read-only); then many commands — reproduction scripts for F-01/F-02/F-03/F-06, one commit per finding, behaviour tests for the menu, mutation tests for the new checks, PDF print test, two pixel comparisons with `compare_screens.py`, documentation, push, zip rebuild, preview update. The cloud environment restarted once during the exchange; files were preserved.

> I'll start the independent reviewer now. It gets only the requirements, conventions, repo map, grader rules and the source files, with no history of how the code was written.
>
> The reviewer returned 24 findings. Before deciding on any of them, I'll reproduce the most important ones myself: header overflow (F-01), the masking `overflow-x` (F-02), lazy images the tests never see (F-03), and the landscape menu (F-06).
>
> I reproduced all four: F-01 is real (at 1081 px in Russian the header's right edge is at 1103 px; Kazakh 1087; from 1120 px everything fits). F-02 is real (`body{overflow-x:hidden}` hides the overflow). F-03 is real (at 375 px only `inkar-portrait.webp` was requested). F-06 is real (in landscape 740×360 the open menu ends at y=528).
>
> No overflow at 16 widths × 3 languages, even without the body-level mask.
>
> The outside-click test clicked inside the open menu: on a 360 px-tall screen the menu now fills everything below the header. I'll click an empty spot of the header instead.
>
> Two things came out of that run: outside click now closes the menu, and a bigger keyboard problem the reviewer only partly described — the menu sits before the button in the DOM, so after opening it with the keyboard, Tab jumps past the links. Better fix: move focus to the first link on open and close the menu when focus leaves both the menu and the button.>
> All six menu behaviours now work: focus moves into the menu, all links are reachable, Tab past the last link closes it, and Escape, outside click and link click all close it. Desktop tab order is unchanged.
>
> The new test fails on the old code at 1100 px in Russian and passes on the fixed code. Both kinds of breakage in the broken copy (deleted JPG, renamed WebP) are caught. Contrast is now checked on 87 pairs in 3 languages (min 5.17:1). Page weight with all lazy images is 180 KB.
>
> The comparison found something real besides the expected LinkedIn label: the footer link underline ran through a trailing space added by my F-19 change. Fixed by moving the space into the hidden text. Now the only remaining differences are the LinkedIn label and the known 8 px anti-aliasing column at the KK button.
>
> **Final report (summary of the sections shown in the chat, screenshots `ex08-1` … `ex08-4`):**
> 1. *How the review was run* — separate read-only reviewer; 24 findings (6 medium, 18 low); medium findings reproduced; test findings proved with mutation tests; visual impact checked with `compare_screens.py`.
> 2. *Decisions* — 24 findings, 25 decisions: 18 accepted, 4 corrected (F-04, F-06, F-08, F-23), 3 rejected (F-07, F-10, F-22 part 1). Full table in `docs/05_ai_review.md`.
> 3. *Two mistakes of my own, found by my checks* — the first F-19 version would have erased the hidden text on language switch; then an underline ran through a trailing space (fixed in `a22183f`).
> 4. *Results* — check_site 35 to 49 checks, all pass; quality_checks 21/21, stricter; visual difference only the LinkedIn label; tests.csv 27 to 31 tests; defects D-05 and D-06 fixed.
> 5. *Commits* — 25 commits from `aa0c081` to `1222b8c`, all pushed.
> 6. *Summary* — changed files listed; upload zip and preview updated; next: submission package.


## Output used

- All accepted and corrected changes: site, tests, .htaccess, documents.
- The decision table and raw findings in docs/05_ai_review.md.

## Problems found

- Four real defects that the earlier tests missed (header overflow at 1081-1199 px in ru/kk, masked overflow, lazy images never tested, menu on short screens).
- Some suggested fixes were incomplete or unsuitable; handled as corrected or rejected.
- Two small regressions from the F-19 change were caught by the agent's own checks.

## Changes made

None by me to the code. I read the decision table.

## Verification sources

- docs/05_ai_review.md
- docs/evidence/tests/check_site-local.log (49/49) and quality_checks-local.log (21/21)
- Commits aa0c081 to 1222b8c
- Screenshots of this exchange: ex08-1.png to ex08-4.png in docs/evidence
