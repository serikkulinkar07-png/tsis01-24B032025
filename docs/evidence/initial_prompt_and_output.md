# T4 evidence — exact initial prompt and first usable output

Requirement (Lesson 14, T4): "Use an AI coding assistant to generate a first version from your requirements and design. Save the exact initial prompt and the first usable output."

| Item | Value |
| --- | --- |
| Tool | Claude (claude.ai, agent session with GitHub access) |
| Model | Claude Opus 5.5 |
| Date | 4 December 2026 |
| Exchange | [ai/exchange-03.md](../../ai/exchange-03.md) |
| First usable output (code) | [first-output/](first-output/) — snapshot of `src/` at commit `56aa749` |
| First usable output (screenshots) | [first-output-screens/](first-output-screens/) — desktop 1366 px and mobile 375 px, EN / RU / KK, menu open, full pages |

Earlier context: requirements (exchange 01) and design (exchange 02) were written first, so the initial code prompt refers to those documents instead of repeating them. An earlier attempt on another platform (Bolt) was abandoned when its free plan ran out; none of its code is used here.

## Exact initial prompt (verbatim)

```
Exchange #3 — stage: IMPLEMENTATION (T4 Vibe-coded implementation, T5 three languages). This is the INITIAL code-generation prompt: save it verbatim and the first usable output as T4 evidence.

Context: repo https://github.com/serikkulinkar07-png/tsis01-24B032025. Follow docs/01_requirements.md, docs/requirements.csv, docs/02_content_privacy.md and docs/03_design.md exactly (Option A: plain HTML + CSS + vanilla JS, single page, translations in js/i18n.js, src/ = InfinityFree htdocs).

BUILD src/ per the design:
- index.html, 404.html, .htaccess (force HTTPS, ErrorDocument 404), favicon.svg, css/style.css, js/i18n.js, js/main.js.
- Header: initials logo, nav to 8 sections, buttons data-testid="lang-kk" / "lang-ru" / "lang-en" always visible in the header, mobile menu button data-testid="menu" (aria-expanded).
- Sections with id and data-section: intro, education, subjects, activities, projects, plans, contact, privacy.
- Language switch updates all [data-i18n] texts, <html lang>, <title>, meta description; remembers choice in localStorage (try/catch); initial = saved → browser language → en. English text written in the HTML as default.
- Content: only confirmed facts from Exchange #1, plus:
  • Completed subjects (no grades): Programming Principles — fundamentals of programming in Python/C++; Databases — SQL and database design; Web Development — HTML, CSS, JavaScript; Discrete Mathematics — logic, sets, graphs; IELTS preparation — academic English (reading, writing, listening, speaking); Kazakh Language — professional vocabulary and terminology in my native language.
  • Project Smart Companion / Smart Truck Kit: transportation-related school team project; my role: the idea and the design. Do not add technologies or results.
  • Contact: email serikkul.inkar07@gmail.com (mailto), LinkedIn https://www.linkedin.com/in/inkar-serikkul-10b0bb454, GitHub https://github.com/serikkulinkar07-png. No phone, no form.
  • Photo: my portrait (attached earlier in this chat) in the intro section — resize/compress for the web, strip EXIF, meaningful translated alt text.
- Style: premium dark theme, purple–blue gradient accents, elegant typography with system fonts, generous spacing, subtle scroll-reveal animations respecting prefers-reduced-motion, visible focus, skip link, WCAG AA contrast, no horizontal scroll at 375px.
- No external requests, no CDN, no trackers, no http:// assets.

EVIDENCE
- Save this exact prompt and a description of the first usable output in docs/evidence/initial_prompt_and_output.md; save a snapshot copy of the first generated src/ in docs/evidence/first-output/ and screenshots of the page (desktop + 375px mobile, EN/RU/KK).
- Quickly verify: all three languages have identical dictionary keys, all required data-testid/data-section markers exist, the page opens without console errors.

Update README.md, AGENTS.md and LICENSES.md (photo). Commit in meaningful steps, push, report SHAs. Send me the screenshots so I can see the site. Answer in English with headings and tables; end with changed files, open TODOs and what is next.
```

## First usable output — what was generated

| File | Content |
| --- | --- |
| `index.html` | Semantic single page: skip link, sticky header (logo, nav, language group, menu button), `main` with 8 sections (`id` = `data-section`), footer |
| `js/i18n.js` | `window.TRANSLATIONS` with `en`, `ru`, `kk` — 83 identical keys each |
| `js/main.js` | Language switching (texts, attributes, `<html lang>`, title, description, `aria-pressed`, `localStorage` in try/catch, initial language detection), mobile menu (`aria-expanded`, Escape, close on link), active-section highlight, scroll reveal (disabled for reduced motion) |
| `css/style.css` | Design tokens, dark theme with violet–blue gradient, cards, timeline, responsive breakpoints 1080 / 860 / 600 / 360 px, motion rules |
| `img/inkar-portrait.jpg` / `.webp` | Owner's portrait, cropped 4:5, 640×800, 58 KB / 33 KB, no EXIF |
| `404.html`, `.htaccess`, `favicon.svg` | Error page in three languages, HTTPS redirect + security headers, SVG favicon |

### How it was verified before the first commit

`python3 docs/tools/check_site.py` (Playwright, Chromium 158) — **35 / 35 checks passed** locally: dictionary key parity, meta tags, all `data-testid` buttons, all eight `data-section` blocks, `alt` on images, `<html lang>` changes, language remembered after reload, anchors exist, external links HTTPS, no horizontal scroll at 375 px in all languages, menu opens and closes, no console errors, no failed or insecure requests.

### Honest notes

- Two small fixes were made by the agent after looking at its own first screenshots and **before** the first commit: the Privacy section used a narrower container than the other sections (misaligned), and the mobile menu background was slightly transparent. The snapshot is the committed version after these fixes.
- The privacy text was made more precise during generation: InfinityFree may set its own security cookie, so the site says "the site itself sets no cookies".
- `.htaccess` cannot be tested locally (no Apache); it is verified after deployment.
- Kazakh text was drafted by the AI and still needs my review (risk RK-01).
