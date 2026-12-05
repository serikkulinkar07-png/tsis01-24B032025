# Agent instructions

Instructions for any AI coding agent (or person) changing this repository.

## Scope

- One-page personal website of Inkar Serikkul in kk / ru / en, files in `src/`, deployed as-is to InfinityFree `htdocs`.
- Documentation for TSIS #01 in `docs/`, AI exchanges in `ai/`, submission files in `submission/`.
- Out of scope: login, backend, database, forms, analytics, paid services, extra languages.

## Commands

| Task | Command |
| --- | --- |
| Local preview | `cd src && python3 -m http.server 8000` |
| All automated checks | `python3 docs/tools/check_site.py` (exit code 0 = all pass) |
| Quality checks (a11y, contrast, keyboard, failure modes) | `python3 docs/tools/quality_checks.py [URL]` |
| Check deployed site | `python3 docs/tools/check_site.py https://<site-url>/` |
| Screenshots | `python3 docs/tools/check_site.py --shots <dir>` |
| Visual regression (refactoring must not change pixels) | `git archive <commit> src \| tar -x -C /tmp/old && python3 docs/tools/compare_screens.py /tmp/old/src` |
| Render a diagram | `mmdc -i docs/diagrams/<name>.mmd -o docs/diagrams/<name>.svg` |
| Build report and AI evidence PDFs | `python3 docs/tools/build_pdfs.py` (from `docs/*.md`, CSVs and `ai/`) |
| Build the presentation | `PPTX_SKILL=<pptx skill dir> node docs/tools/build_deck.js` (pptxgenjs) |

## Conventions

- **Plain HTML + CSS + vanilla JS only.** No frameworks, npm packages, CDNs or external fonts in `src/`.
- **All visible text lives in `src/js/i18n.js`.** Every element with text has `data-i18n="section.key"`; translated attributes use `data-i18n-attr="attr:key;attr2:key2"`. Add a key to **all three** languages; the English text is also written in `index.html` as the no-JS default.
- **Grader markers must not change:** `data-testid="lang-kk|lang-ru|lang-en"` (always visible in the header), `data-testid="menu"`, `data-section` = intro, education, subjects, activities, projects, plans, contact, privacy.
- CSS: use the tokens in `:root`; keep the numbered section order of `style.css`; mobile breakpoints 1200 / 860 / 600 / 360 px. **Breakpoints live only in CSS** — JavaScript reads the layout state from computed styles (e.g. whether the menu button is displayed), never from hard-coded widths.
- Test scripts share helpers in `docs/tools/site_utils.py` (local server, i18n loader); do not copy them into new scripts.
- Accessibility: one `h1`, `h2` per section, `alt` on every image, visible focus, `aria-*` on interactive controls, respect `prefers-reduced-motion`.
- Commits: conventional style `type(scope): summary` (`feat`, `fix`, `docs`, `test`, `refactor`, `chore`); one logical change per commit.
- Content: only facts confirmed by the owner. Never invent achievements, technologies, results, names of other people.

## Acceptance criteria

- `python3 docs/tools/check_site.py` passes 100 % locally and against the deployed HTTPS URL.
- Every acceptance criterion in `docs/requirements.csv` maps to at least one test in `docs/tests.csv`.
- No horizontal scrolling at 375 px in any language; switching language updates `<html lang>`.
- Kazakh, Russian and English texts are complete and reviewed by the owner.

## Security and privacy rules

- Public repository: no secrets, passwords, FTP data, test logins, phone number, home address, grades, documents or private photos — including in git history.
- All hosting platforms, URLs and assets use HTTPS. External links use `rel="noopener noreferrer"`.
- Images: strip EXIF before committing.
