---
id: 7
date: 2026-12-04
tool: Claude (claude.ai, agent session with GitHub access)
model: Claude Opus 5.5
stage: refactoring
---
## Prompt summary

Refactoring without visible changes: find dead code, duplicated values and duplicated helpers by script, apply only safe refactorings in separate commits, and prove with checks and pixel comparison that the visitor sees no difference.

## Exact prompt

```
Exchange #7 — stage: REFACTORING (T4 clean-up and maintainability, NFR-06).

Context: repo https://github.com/serikkulinkar07-png/tsis01-24B032025. The site works and all checks pass (check_site.py 35/35, quality_checks.py 21/21). Before the agentic review, the code must be cleaned up without changing what the visitor sees.

TASKS
1. Inspect src/ (index.html, css/style.css, js/main.js, js/i18n.js, 404.html, .htaccess) and docs/tools/*.py. List concrete refactoring candidates in a table (file, line/area, problem, proposed change, risk) — for example: dead or unused CSS rules, duplicated values (e.g. the 1080 px menu breakpoint written in both CSS and JS), duplicated helper code between the two test scripts, unused i18n keys or keys used in HTML but missing from the dictionary, leftover template placeholders (.gitkeep, submission/README.md), inconsistent naming.
2. Apply only safe refactorings that keep behaviour and appearance identical. Do not change content or the grader markers (data-testid, data-section).
3. Prove nothing changed for the visitor: re-run check_site.py and quality_checks.py, and compare before/after screenshots (desktop and 375 px) pixel-by-pixel or explain any difference.
4. Update AGENTS.md / README.md if commands or conventions changed.

Commit each refactoring separately with refactor(...) messages, push, report SHAs. Report only what you actually ran. Answer in English with headings and tables; end with changed files and what is next.
```

## Complete response

Tool actions shown in the chat: "Listing unused CSS, HTML and translation keys" (inventory script and "before" screenshots), then commands for each refactoring with a check run after each, a resize behaviour test for R-2, three rounds of pixel comparison (including control runs of the old code against itself), the new tools and logs, AGENTS/README updates, push, zip rebuild and preview update. During the exchange the cloud environment restarted once; files were preserved. The agent's progress messages and the final report:

> I'll take "before" screenshots first (reduced motion so animations don't create false differences), then inventory the code with scripts rather than by eye.
>
> The inventory is done. The code is fairly clean, and these are the real candidates:
> - R-1: a dead `border-image` rule.
> - R-2: the 1080 px breakpoint written in both CSS and JS.
> - R-3: duplicated server and i18n-parsing helpers in the two test scripts.
> - R-4: a leftover `.gitkeep`.
> - R-5: an unused `subject-list` class.
>
> No unused or missing i18n keys and no unused CSS classes were found. I'll apply the changes one commit at a time.
>
> Now R-2: JS no longer hard-codes 1080. It closes the menu when CSS has hidden the menu button, so the breakpoint lives only in CSS.
>
> R-3: a shared `site_utils.py` for the local server and the dictionary loader used by both test scripts.
>
> Pixel comparison shows differences only inside the gallery photo area, plus one small region near the top of the KK desktop shot. Before calling it a regression I'll look at the actual differing pixels.
>
> Neither difference comes from the refactoring:
> 1. **Top:** a few anti-aliased pixels at the edge of the active KK button, from timing of the colour transition.
> 2. **Gallery:** in the "after" run the lazy portrait simply hadn't finished loading (empty frame). That's a flaw in my screenshot script, not the site.
>
> To prove it, I'll make the script wait until every image has loaded and re-shoot **both** versions: "before" from commit `129857e` checked out in a temp folder.
>
> The same code compared with itself also differs, so the screenshots are nondeterministic. The cause is `decoding="async"`: an image can be "complete" before it's painted. I'll wait for `img.decode()` on every image and compare again, including a run of the same code against itself.
>
> Files survived the environment restart. One tiny difference remains: an 8×35 px column on the KK button at 375 px. I'll check whether the old code also differs from itself there.
>
> The old code differs from **itself** in that same 8 px column, by at most 10/255 on one channel. So it's rendering noise, and a second old run is pixel-identical to the new code. The refactoring changed nothing a visitor can see.
>
> Now I'll save the comparison tool and log, ignore `__pycache__`, and commit R-3.
>
> Last steps: update AGENTS and README, push, rebuild the zip and update the preview.
>
> # Exchange #7: Refactoring report
>
> ## 1. Commits (pushed to `main`)
>
> | Commit SHA | Message |
> | --- | --- |
> | `b6f7b6723157aba72abb2b8ac4c277353df6ab5e` | refactor(css): remove dead `border-image` declaration on `.project` (R-1) |
> | `804ca4cc2723903472ec4cecdbc4ac299b554d77` | refactor(html): drop unused `subject-list` class (R-5) |
> | `57cbed097bb75d808b2169b058dda680f73823ee` | chore: remove leftover template `.gitkeep` from `docs/evidence` (R-4) |
> | `2dd65f25d18431e30ef8159c37b34ec22150a62b` | refactor(js): derive desktop layout from CSS instead of duplicating the 1080px breakpoint (R-2) |
> | `c34d263331478daf96ee872735287fa9777a51fb` | refactor(test): share local server and i18n loader between check scripts (R-3) |
> | `0e521f95ca1ab413150eb61057a035727fbebd1b` | test: add visual regression tool and record before/after comparison |
> | `86a651cd6491c2ab0ae8c4eab1ed2f52c3e66e56` | docs: shared test helpers, visual regression command, CSS-only breakpoints |
>
> ## 2. Inventory (found by script, not by eye)
>
> Checked: CSS classes vs. HTML/JS, HTML classes without CSS, i18n keys in the dictionary vs. used in HTML/JS, duplicated numbers, leftover template files, duplicated code in tests.
>
> | ID | File / area | Problem | Change | Risk | Decision |
> | --- | --- | --- | --- | --- | --- |
> | R-1 | `style.css`, `.project` | `border-image: none` does nothing (it is the default value) | Removed | None | **Done** |
> | R-2 | `main.js` resize handler + `style.css` | 1080 px breakpoint written in **both** CSS and JS. Changing one would silently break the menu. | JS now closes the menu when CSS hides the menu button, so the number lives only in CSS | Low; behaviour tested | **Done** |
> | R-3 | `check_site.py`, `quality_checks.py` | Two copies of the local server and two **different** i18n parsers (regex vs JSON) | New `docs/tools/site_utils.py` used by both | Low; results re-checked | **Done** |
> | R-4 | `docs/evidence/.gitkeep` | Template placeholder in a folder that now has files | Deleted | None | **Done** |
> | R-5 | `index.html` | `subject-list` class with no CSS or JS using it | Removed | None | **Done** |
> | — | i18n | Unused or missing keys? | 100 keys per language: 0 unused, 0 missing | — | Nothing to do |
> | — | CSS | Classes used nowhere? | 0 found | — | Nothing to do |
> | R-6 | `submission/README.md` | Template placeholder text "Add here: …" | Replace when the submission files are created | None | **Deferred**: the folder is still empty |
> | R-7 | `main.js` | Mix of `for` loops and `.forEach` | Not changed | Churn without real benefit | **Rejected** |
> | R-8 | `style.css` | Similar uppercase-label styles in 4 places | Not merged | Risk of tiny visual changes | **Rejected** |
>
> ## 3. Proof that visitors see no change
>
> | Check | Result |
> | --- | --- |
> | `check_site.py` | **35/35** (it now uses the shared JSON parser: 100 keys per language) |
> | `quality_checks.py` | **21/21** |
> | R-2 behaviour | Menu opened at 375 px **stays open at 1000 px and closes at 1366 px**, the same as before |
> | Pixel comparison of `src/` at `129857e` (before) vs now, at 1366 and 375 px, EN and KK | See below |
>
> The pixel comparison took three tries, and I'm reporting all of them:
> 1. **First run:** differences inside the gallery. A lazy portrait hadn't finished loading. That was a flaw in my screenshot script.
> 2. **Second run** (waiting for `img.complete`): the gallery still differed, and **the same code compared with itself also differed**, so the screenshots were nondeterministic.
> 3. **Third run** (also waiting for `img.decode()`): 3 of 4 views **IDENTICAL**. The 4th had an 8×35 px column at the KK button edge (max 10/255). A control run of the **old code against itself** differs in exactly that column, and a second old run equals the new code pixel for pixel. So this is rendering noise, not a change.
>
> The log is saved in `docs/evidence/tests/refactor-visual-compare.log`. The tool is now reusable as `docs/tools/compare_screens.py`.
>
> ## 4. Summary
>
> **Changed files:** `src/css/style.css`, `src/index.html`, `src/js/main.js`, `docs/tools/site_utils.py` (new), `docs/tools/check_site.py`, `docs/tools/quality_checks.py`, `docs/tools/compare_screens.py` (new), `.gitignore` (new), `docs/evidence/.gitkeep` (deleted), `docs/evidence/tests/*`, `AGENTS.md`, `README.md`.
>
> The upload zip is rebuilt and the preview is updated. Nothing changed visually, so the previous `site-upload.zip` is also fine.
>
> **Next:** Exchange #8 (agentic review). The agent reviews the code against requirements, security, accessibility and maintainability; the findings go into the R-table in `05_ai_review.md` with at least 3 accepted, 1 corrected and 1 rejected.
>
> ---
>
> **Инкар, по-русски:** код почищен, а внешне сайт не изменился, это доказано попиксельным сравнением. Сделай **скриншоты** промпта №7 и этого ответа. Заодно напиши, проверила ли ты **казахские подписи к фото** из прошлого шага. После этого будет последний обмен, №8 (agentic review), и потом сборка отчёта и презентации.

## Output used

- Refactorings R-1 … R-5 kept; R-6 deferred; R-7 and R-8 rejected with reasons.
- New `docs/tools/site_utils.py` and `docs/tools/compare_screens.py`; `.gitignore`.
- Convention "breakpoints only in CSS" added to AGENTS.md.

## Problems found

- The first two screenshot comparisons gave false differences because of lazy and asynchronously decoded images — a flaw in the comparison script, found by comparing the same code with itself.
- An 8×35 px anti-aliasing difference at the language button appears even between two runs of unchanged code; documented as rendering noise.

## Changes made

None by me. I confirmed the Kazakh captions and the FIRST LEGO League line added in exchange 06 are correct (second Kazakh review).

## Verification sources

- Commits: `b6f7b67`, `804ca4c`, `57cbed0`, `2dd65f2`, `c34d263`, `0e521f9`, `86a651c`.
- `docs/evidence/tests/refactor-visual-compare.log`, `check_site-local.log` (35/35), `quality_checks-local.log` (21/21).
- Screenshots of this exchange: `docs/evidence/ex07-1.png` … `ex07-4.png`.
