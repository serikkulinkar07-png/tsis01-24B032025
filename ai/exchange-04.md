---
id: 4
date: 2026-12-04
tool: Claude (claude.ai, agent session with GitHub access)
model: Claude Opus 5.5
stage: testing
---
## Prompt summary

T6 testing: extend automated checks (accessibility, contrast, keyboard, reduced motion, 404, second browser engine), write `tests.csv` with every AC traced, prepare a manual test sheet without invented results, write `04_testing.md` with a security review, and fix real defects in separate commits.

## Exact prompt

```
Exchange #4 — stage: TESTING (T6 Testing, security and quality).

Context: repo https://github.com/serikkulinkar07-png/tsis01-24B032025, site in src/, automated checker docs/tools/check_site.py, requirements and AC in docs/requirements.csv. Hosting: InfinityFree, domain inkar-serikkul.freepage.cc — upload is blocked right now because the InfinityFree control panel is unreachable (status banner), so deployed-site tests will be added after upload.

TASKS
1. Run the automated checks locally and extend them where useful: accessibility (axe-core or an equivalent rule check if available offline, otherwise a documented manual checklist), colour contrast of main text/background pairs (WCAG AA), keyboard navigation (Tab order, skip link, focus visible, Escape closes menu), reduced-motion behaviour, 404 page, a second browser engine (Firefox or WebKit) if available.
2. Write docs/tests.csv in the exact Guide format (test_id, ac_id, category, steps, expected, actual, result, date, evidence, fix): at least 12 real tests; every AC-01…AC-09 appears at least once; extra security/quality tests with empty ac_id. Record only tests that were actually executed, with real results; evidence = file paths to screenshots or logs you saved in docs/evidence/.
3. Prepare the manual user-testing sheet for me and one other person (tasks to do, what to observe, where to write results) — do not invent its results.
4. Write docs/04_testing.md: automated checks, manual user testing (plan; results to be added), defects and corrections, and the security/dependability review (HTTPS, input validation, secret handling, no authentication, graceful failure, backup of source).
5. Fix any real defects you find, each in its own commit with the defect ID.

Report only what you actually ran. Commit and push, report SHAs. Answer in English with headings and tables; end with changed files, what is still open and what is next.
```

## Complete response

Tool actions shown in the chat: "Ran a command" (checked for Firefox, WebKit and axe-core — none available), then many steps (wrote `quality_checks.py`; first run crashed on parsing `i18n.js`, fixed; ran checks; made the test read CSS gradient colours and wait for transitions; committed the before-fix results; fixed D-01; re-ran both checkers; security scan of tree and git history; wrote `tests.csv`, `manual-test-sheet.md`, `04_testing.md`; pushed; updated the private preview page and the upload zip). The agent's progress messages between steps and the final report:

> Firefox/WebKit and axe-core aren't installed and network is off, so I'll write offline rule checks in Chromium and document the gap.
>
> Three failures. Analysis before fixing:
> - **contrast**: white text on the violet→blue gradient really is below 4.5:1 at the blue end (3.68). That's a real defect (D-01). The 1.99 for the active language button is partly a timing artifact, because the colour transition was still running.
> - **keyboard_desktop**: the skip link was measured mid-transition (`top: -60` while it slides in). That's a test timing problem, not a site defect.
> - **ac09**: the project card has no "problem" statement because I don't have that fact. It's a real content gap that needs Inkar's input (D-02).
>
> First I'll make the test read the gradient colours from CSS and wait for the transitions, then record the "before" run.
>
> The keyboard test passes once the transition has finished, which confirms it was a timing problem. Now I'll commit the tooling, then fix D-01 in its own commit.
>
> The fix looks right visually. Commit D-01 and run the security scans.
>
> # Exchange #4: Testing (T6) report
>
> ## 1. Commits (pushed to `main`)
>
> | Commit SHA | Message |
> | --- | --- |
> | `11c832c51dedd196ae3e01cf2e809ba3133740ba` | refactor(css): expose gradient end colours as `--grad-start` / `--grad-end` tokens |
> | `ba3a0e2f875116c3936e6f4c14dae7b68504623c` | test: add quality checks (a11y rules, contrast, keyboard, motion, failure modes, 404, widths) |
> | `b953332a19e57cf0040789df2d7b79e71515442a` | **fix(D-01)**: raise contrast of white text on accent gradient to WCAG AA |
> | `4c731da2bc166d293700b4ae2a0c2d02826421ba` | test: save local test logs, screenshots and security scan |
> | `78e8c6e24ce22b597b69c5d72e922a33ebffc2f4` | docs(T6): traceability tests.csv (21 tests), testing report and manual test sheet |
>
> ## 2. What I ran
>
> | Check | Result |
> | --- | --- |
> | `check_site.py`: grader markers, languages, 375 px, menu, console, requests | **35/35 PASS** |
> | `quality_checks.py` (new): 16 offline accessibility rules in 3 languages, contrast of 22 text/ground pairs, untranslated strings, AC content, keyboard (skip link, tab order, focus ring, Escape), widths 320/768/1024/1920, reduced motion, no JavaScript, blocked `localStorage`, 404 page, page weight | Before fix: 19/21. **After fix: 20/21** |
> | Security scan of the working tree and **full git history** | **PASS**. No credentials, no phone numbers, only HTTPS hosts (github.com, linkedin.com), EXIF empty. Every match was checked by hand: they were SVG coordinates and the SVG XML namespace. |
>
> **Not run, and why:**
> - **axe-core:** not installed, and there is no network to install it. I replaced it with the 16-rule offline audit.
> - **Firefox and WebKit:** those engines are missing in this environment. They are left to manual testers.
> - **Lighthouse:** not available. I measured page weight instead: 89.7 KB in 5 requests.
> - **Deployed-site tests and `.htaccess`:** blocked by the InfinityFree outage (HL-01).
>
> ## 3. Defects
>
> | ID | Problem | Status |
> | --- | --- | --- |
> | **D-01** | White text on the violet→blue gradient had 3.68:1 contrast, below WCAG AA. It affected the active language button and "Contact me". | **Fixed** (`b953332`). The gradient is now `#7c3aed → #2563eb`, with a minimum of **5.17:1**. Re-tested. |
> | **D-02** | The project card does not say what problem Smart Companion solves (AC-09). | **Open.** It needs one sentence from you. I will not invent it. |
> | *(test bug)* | The first keyboard test measured the skip link while it was still sliding in. | Test corrected. This was not a site defect. |
>
> ## 4. `docs/tests.csv`
>
> The file has **21 executed tests** in the Guide's exact format: **20 PASS, 1 FAIL (T-09 → D-02)**.
> - **Every AC-01…AC-09 has a test** (checked by script).
> - 12 extra tests have no `ac_id`: accessibility, contrast, keyboard, motion, no JavaScript, blocked storage, 404, widths, performance, security and Chromium compatibility.
> - Every test has a real evidence path in `docs/evidence/tests/`.
>
> ## 5. Other files
>
> - **`docs/manual-test-sheet.md`:** 10 tasks (M-01…M-10) mapped to the ACs, with observation fields and a feedback form. No results are filled in; you and your tester will add them.
> - **`docs/04_testing.md`:** automated checks, the "not run" list with reasons, a manual-testing plan with an empty results table, the defect table, and a security and dependability review covering HTTPS, input validation (there are no inputs; `lang` is checked against a whitelist), secrets, no authentication, security headers, graceful failure and backups.
>
> ## 6. Summary
>
> **Changed files:** `src/css/style.css`, `src/favicon.svg`, `docs/tools/quality_checks.py`, `docs/tests.csv`, `docs/04_testing.md`, `docs/manual-test-sheet.md`, `docs/evidence/tests/*`, `README.md`, `AGENTS.md`.
>
> **Still open:**
> 1. **D-02:** one sentence about the problem the project solved.
> 2. **Manual testing** with you and at least one other person, on a phone and in a non-Chrome browser if possible.
> 3. **Upload** once InfinityFree works, then deployed-site tests.
> 4. Kazakh text review, confirmation of Python/C++, and the group code.
>
> **Next:** Exchange #5 (debugging). It will cover deployment problems found on the live host, D-02 and the results of manual testing.
>
> ---
>
> **Инкар, по-русски:** тестирование готово, на сайте нашлась и исправлена одна настоящая проблема: кнопки были недостаточно контрастными. Я прислала новый `site-upload.zip` с исправлением: загружай на хостинг **его**, а не старый. Превью тоже обновила.
>
> Что нужно от тебя:
> 1. **Скриншоты** промпта №4 и этого ответа.
> 2. **Одно предложение:** какую проблему решал проект Smart Companion / Smart Truck Kit. Например: «помогал водителям грузовиков…» — как было на самом деле.
> 3. **Ручной тест с другим человеком** (друг, одногруппница, родственник). Открой `docs/manual-test-sheet.md` на GitHub: там 10 простых заданий. Человек выполняет их на своём телефоне, ты записываешь, что получилось, и присылаешь мне. Это обязательное требование, и выдумывать результаты нельзя.

## Output used

- `docs/tools/quality_checks.py`, `docs/tests.csv`, `docs/04_testing.md`, `docs/manual-test-sheet.md`, `docs/evidence/tests/*` kept as generated.
- D-01 fix (darker gradient) accepted after I looked at the updated preview.

## Problems found

- A real accessibility defect (D-01, contrast 3.68:1) — found by the new test and fixed.
- One test was wrong at first (measured the skip link mid-animation); the agent recognised it as a test bug, not a site bug.
- Some planned checks could not run (axe-core, Firefox/WebKit, Lighthouse, deployed site) — documented as "not run" instead of being claimed.
- D-02 (project problem statement) stays open until I give the fact.

## Changes made

None by me in this exchange.

## Verification sources

- Commits: `11c832c`, `ba3a0e2`, `b953332`, `4c731da`, `78e8c6e`.
- Logs: `docs/evidence/tests/check_site-local.log` (35/35), `quality_checks-local.log` (20/21), `quality-results-before-fix.json`, `quality-results-after-fix.json`, `security-scan.txt`.
- WCAG 2.1 contrast formula (relative luminance) implemented in the check; AC list in `docs/requirements.csv`.
- Screenshots of this exchange: `docs/evidence/ex04-1.png` … `ex04-5.png`.
