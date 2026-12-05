# Testing, security and quality

Traceability table (every AC → test → result): [tests.csv](tests.csv) — 31 executed tests (T-24 … T-27 added in exchange 06; T-28 … T-31 added after the agentic review in exchange 08). T-09 failed on 4 Dec (D-02) and is kept as a historical record; its re-test T-22 passes. All defects are now fixed.
All automated results are reproducible with the commands below; logs and screenshots are in [evidence/tests/](evidence/tests/).

## Automated checks

Environment: Playwright for Python with **Chromium 158** (desktop 1366 px and mobile emulation 320–1920 px), local static server serving `src/`. Run on 4 December 2026.

| Tool | Command | What it checks | Result |
| --- | --- | --- | --- |
| `docs/tools/check_site.py` | `python3 docs/tools/check_site.py [URL]` | Grader markers (`lang-*`, `menu`, 8 `data-section`), meta tags, `<html lang>` switching, remembered language, anchors, HTTPS links, 375 px overflow in 3 languages, menu, console errors, failed/insecure requests, dictionary key parity | **49/49 PASS** after exchange 08 (was 35 checks; the review added overflow-by-position, image loading, static file, i18n parity, title, AC-06 scroll and mobile error checks) ([log](evidence/tests/check_site-local.log)) |
| `docs/tools/quality_checks.py` | `python3 docs/tools/quality_checks.py [URL]` | Offline accessibility rules (16), WCAG contrast (22 pairs), untranslated strings, AC content checks, keyboard (skip link, tab order, focus, Escape), widths 320/768/1024/1920, reduced motion, no-JS fallback, blocked storage, 404 page, page weight | 19/21 at first run → 20/21 after D-01 → **21/21 PASS** after D-02 ([log](evidence/tests/quality_checks-local.log), [json](evidence/tests/quality-results-after-fix.json)) |
| Security scan (shell, git history) | see [security-scan.txt](evidence/tests/security-scan.txt) | Credentials, phone numbers, env files, third-party hosts, `http://`, `noopener`, EXIF | **PASS** (matches reviewed: SVG coordinates and XML namespace only) |

### Not available / not run

| Check | Why | Plan |
| --- | --- | --- |
| axe-core | Not installed and the build environment has no network to install it | Replaced by the 16-rule offline audit; can be run later in the browser (e.g. axe DevTools) on the deployed site |
| Firefox and WebKit (Safari) engines | Playwright browsers for them are not installed in the environment | Manual testing on real devices (Safari on iPhone, Chrome/Firefox) — see manual testing |
| Lighthouse score (NFR-05) | Not installed | Run in Chrome DevTools on the deployed site; page weight already measured (89.7 KB) |
| Automated `check_site.py` against the deployed site | The AI sandbox cannot reach the host (outbound proxy), and the host's browser check (HL-03) blocks clients without JavaScript/cookies | Same checks done manually in Chrome and on a phone on 5 Dec 2026 — T-33, all passed |

## Manual user testing

Plan: Inkar and at least one other person follow [manual-test-sheet.md](manual-test-sheet.md) (tasks M-01 … M-10, mapped to AC-01 … AC-09) on their own devices, preferably on the deployed site and including one phone and one non-Chrome browser.

### Results

Done on 5 December 2026 with one other person, "Tester A" (a friend of the owner). The ten tasks were given as a multiple-choice quiz: each answer had to be found on the site, options A–D. The questions match tasks M-01 … M-10. Tester A sent the answers and a rating by messenger: [manual-test-tester-a.png](evidence/manual-test-tester-a.png), [manual-test-tester-a-rating.png](evidence/manual-test-tester-a-rating.png).

| Tester | Device / browser | Tasks passed | Problems observed |
| --- | --- | --- | --- |
| Tester A | Not recorded | 10 / 10 correct | None reported. Feedback: answering was easy because the site is well structured and clear; the tester learned about the owner's achievements from the site. Rating: **5 / 5** ("everything needed is here"). |

Limits: one tester only; device and time per task were not recorded; the site was not yet on the public host, so the owner's preview was used. No new defects.

## Defects and corrections

| ID | Found by | Description | Severity | Fix | Commit | Status |
| --- | --- | --- | --- | --- | --- | --- |
| D-01 | T-11 contrast check | White text on the violet→blue gradient (active language button, "Contact me") had 3.68:1 at the blue end — below WCAG AA 4.5:1 | Medium | Darker gradient `#7c3aed → #2563eb` (min 5.17:1); favicon updated to match | `b953332` | Fixed, re-tested |
| D-02 | T-09 content check | Project card did not state the problem the Smart Companion / Smart Truck Kit project addresses (AC-09) | Low | Owner provided the facts (problem, solution, result, role); card rewritten in kk/ru/en with Problem / Solution / Result rows; Moscow trip now described as a prize for the project | `938cd96` | Fixed, re-tested (T-22) |
| D-04 | Owner review | Previous school written as "NSPMS"; correct name is РФМШ (Republican Physics and Mathematics School) | Low | School name became an i18n key in kk/ru/en; docs and wireframes corrected; test ac04 updated | `14b5b97` | Fixed, re-tested (T-24) |
| D-05 | Agentic review F-01 | Between 1081 and ~1110 px the RU/KK header was wider than the viewport; the EN button was clipped and `body{overflow-x:hidden}` hid it from tests | Medium | Menu collapses below 1200 px; body overflow no longer masked; new 1100–1280 px element-position test | `aa0c081`, `80bd4ff`, `fb7c5de` | Fixed, re-tested (T-28) |
| D-06 | Agentic review F-06 + own verification | On short landscape screens the open menu was taller than the screen; keyboard Tab skipped the menu links (menu is before the button in the DOM) | Medium | Menu max-height + scroll; focus moves into the menu; closes on Escape, outside click, Tab-out, link click | `be7b822` | Fixed, re-tested (T-29) |
| D-03 | Owner review | Programming Principles described as "Python/C++"; the owner studied Java and C++ | Low | Description corrected in kk/ru/en | `772ed85` | Fixed, re-tested (T-23) |
| — | Test script | First keyboard check measured the skip link while it was still sliding in (top −60 px) and failed | — | Test waits 400 ms for the transition; not a site defect | `test:` commit | Test corrected |

## HTTPS, input validation, secrets, authentication, failure handling, backup

| Area | Status | Evidence |
| --- | --- | --- |
| HTTPS | All links and assets are HTTPS or same-origin; `.htaccess` redirects http → https; free SSL active on the subdomain | T-20, T-33; Chrome "Connection is secure" on the live site |
| Input validation | The site has **no forms or user input** (design decision D-03), so there is nothing to validate on the server; the only stored value (`lang`) is checked against the whitelist `kk/ru/en` before use | `src/js/main.js` `detectInitialLang()` / `setLanguage()` |
| Secret handling | No secrets exist in the project; hosting and GitHub passwords are never written to the repo; full history scanned | T-20, [security-scan.txt](evidence/tests/security-scan.txt) |
| Authentication | None — the site is fully public and contains only public data (see 02_content_privacy.md), so there is no cosmetic login | 01_requirements.md exclusions |
| Security headers | `X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options`, `Permissions-Policy` in `.htaccess` (applied only if the host allows `mod_headers`) | `src/.htaccess`; on-host check pending |
| Graceful failure | Works without JavaScript (English content), with blocked storage, with reduced motion; friendly 404 page; missing dictionary key falls back to English | T-14 … T-17 |
| Backup of source | Public GitHub repository (every change committed), deployed copy on InfinityFree, local copy on the owner's computer; release tag `v1.0` planned | git history |
