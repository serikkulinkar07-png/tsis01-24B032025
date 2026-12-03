# TSIS #01 personal website — Inkar Serikkul

## Student

| | |
| --- | --- |
| Name | Inkar Serikkul |
| Student ID | 24B032025 |
| University / major | KBTU, Information Systems, 3rd year |
| Course | Software Engineering — TSIS #01 (vibe-coded personal website) |

## Links

| | |
| --- | --- |
| Website (HTTPS) | _added after deployment to InfinityFree_ |
| Repository | https://github.com/serikkulinkar07-png/tsis01-24B032025 |
| Release | tag `v1.0` |
| AI tool | Claude (claude.ai), model Claude Opus 5.5 |

## Scope

A one-page personal website in **Kazakh, Russian and English** with eight sections: intro, education, subjects, activities (activities, achievements, interests), projects, plans, contact and privacy. Plain HTML + CSS + vanilla JavaScript, no build step, no backend, no cookies or trackers. Requirements: [docs/01_requirements.md](docs/01_requirements.md); design: [docs/03_design.md](docs/03_design.md).

## How to run

```bash
# view locally (any static server)
cd src && python3 -m http.server 8000      # open http://localhost:8000

# automated checks (needs: pip install playwright && playwright install chromium)
python3 docs/tools/check_site.py                       # serves ./src locally
python3 docs/tools/check_site.py https://<site-url>/   # checks the deployed site
python3 docs/tools/check_site.py --shots docs/evidence/screens   # + screenshots
python3 docs/tools/quality_checks.py                   # accessibility, contrast, keyboard, failure modes
python3 docs/tools/compare_screens.py OLD_SRC_DIR       # pixel comparison of two versions (refactoring)

# render diagrams (needs @mermaid-js/mermaid-cli)
mmdc -i docs/diagrams/component.mmd -o docs/diagrams/component.svg
```

Deploy: upload the **contents** of `src/` (including `.htaccess`) to InfinityFree `htdocs` with the File Manager or FTP.

## Repository map

```
src/                website = InfinityFree htdocs
  index.html  404.html  .htaccess  favicon.svg
  css/style.css       js/i18n.js (all texts)  js/main.js (behaviour)  img/
docs/
  01_requirements.md … 08_checkpoints.md   requirements.csv  tests.csv
  diagrams/   Mermaid sources (.mmd), renders, wireframes
  evidence/   screenshots, initial prompt and first output
  tools/          check_site.py, quality_checks.py, compare_screens.py, site_utils.py
ai/exchange-NN.md    AI exchanges (exact prompts and complete responses)
submission/          report, AI evidence, demo, presentation
```

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.
