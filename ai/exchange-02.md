---
id: 2
date: 2026-12-04
tool: Claude (claude.ai, agent session with GitHub access)
model: Claude Opus 5.5
stage: planning
---
## Prompt summary

Design stage (T2 + T3): content inventory, public/private/omitted classification, permissions, privacy and ethical risks, contact method; sitemap, desktop and mobile wireframes, sequence and component diagrams in Mermaid, architecture, navigation, language switching, storage, design decisions with trade-offs, reused components. No website code.

## Exact prompt

```
Exchange #2 — stage: PLANNING / DESIGN (T2 Content, privacy and ethics + T3 Software design and UML).

Context: same project and repo as Exchange #1 (https://github.com/serikkulinkar07-png/tsis01-24B032025). Read docs/01_requirements.md and docs/requirements.csv first and keep all IDs traceable. Approved technology: Option A — plain HTML + CSS + vanilla JS, single page, all translations in one dictionary file, src/ deployable to InfinityFree htdocs as-is. Do not write website code yet.

TASKS
T2 → docs/02_content_privacy.md:
1. Content inventory table for kk/ru/en: every section and text block, its source (me), owner, and status; every image/icon/font with source, owner and license.
2. Classify each personal detail as public / private / omitted (e.g. name, university, major, school, interests = public; phone, address, grades, documents = omitted).
3. Permissions: note that no other person's data or photo is published; if teammates are mentioned, only by team, not by name.
4. Risk assessment: oversharing, copyright, false claims, bias in AI-generated text, account security (GitHub, InfinityFree, email — 2FA, no shared passwords).
5. Contact method that exposes no unnecessary personal data.

T3 → docs/03_design.md + docs/diagrams/:
1. Sitemap (Mermaid) and low-fidelity wireframes for desktop and mobile (Mermaid or ASCII in .md files).
2. One use-case or sequence diagram (language switching) and one component diagram, both in editable Mermaid .mmd source.
3. Explain architecture, page/section structure, navigation, language-switching mechanism (data-i18n keys, <html lang>, localStorage) and storage approach.
4. At least 2 design decisions with trade-offs (D-01 plain HTML vs framework, D-02 single page vs separate pages per language, more if useful).
5. Reused components: list any font/icon source with license (prefer self-hosted or system fonts, inline SVG icons).

Commit T2 and T3 separately with meaningful messages, push, report SHAs. Report only what you actually did. Answer in English with headings and tables; end with changed files and what is next.
```

## Complete response

Tool actions shown in the chat: "Edited 2 files, shared 3 files, and 6 more steps" (wrote `02_content_privacy.md`, committed T2; wrote the Mermaid sources and wireframes; rendered them with mermaid-cli — first render of `component.mmd` failed with a parse error, fixed and re-rendered; inspected the PNG; wrote `03_design.md` and `LICENSES.md`; committed T3 and pushed; shared the three rendered diagrams in the chat).

> # Exchange #2: Design (T2 + T3) report
>
> ## 1. Commits (pushed to `main`)
>
> | Commit SHA | Message |
> | --- | --- |
> | `2868f689ae5fd51ba1c4229a5107412e94fb6dc0` | docs(T2): content inventory, privacy classification and ethical risks |
> | `df70ade1f51469ce2fb9da07cf9a719ec8102c95` | docs(T3): design, sitemap, wireframes and Mermaid UML diagrams |
>
> ## 2. T2: `docs/02_content_privacy.md`
>
> | Part | What it contains |
> | --- | --- |
> | Content inventory | 11 text areas (header, metadata, 8 sections, footer), each with source/owner, kk/ru/en coverage and a status. Status is **ready** for most and **needs input** for subjects, the project card and contact links. A separate table lists images, icons and fonts with source, owner and license. |
> | Public / private / omitted | 17 personal details classified. Grades, phone, address, documents and teammates' names are **omitted**. Student ID is **private**: it appears only in repo and submission files, never on the site. Competition names and the program name are published only after you confirm them. |
> | Permissions | No other person's data or photos. Teammates are mentioned only as "my team". |
> | Risk assessment | PR-01…PR-07: oversharing (including photo EXIF and git history), copyright, false claims, AI bias (including weaker Kazakh text), account security (2FA, no reused passwords), email scraping, visitor tracking. Each has likelihood, impact and mitigation. |
> | Contact method | `mailto:` with a university email plus GitHub/LinkedIn over HTTPS. No form, no phone. |
>
> ## 3. T3: `docs/03_design.md` and `docs/diagrams/`
>
> | Requirement | Delivered |
> | --- | --- |
> | Sitemap | `sitemap.mmd`: one page, 8 anchored sections, a 404 page and external links |
> | Wireframes | `wireframe-desktop.md` and `wireframe-mobile.md` (ASCII, low fidelity) |
> | Sequence diagram | `sequence-language.mmd`: page load, choosing a saved or browser language, clicking `lang-kk`, updating `<html lang>`, saving to `localStorage` |
> | Component diagram | `component.mmd`: the `src/` = `htdocs` components, `localStorage` and external links |
> | Architecture / navigation / i18n / storage | File layout, landmark table mapped to FR IDs, mobile menu (`data-testid="menu"`), `data-i18n` key mechanism, fallbacks, storage only in `localStorage` |
> | Design decisions | 5 decisions, each with alternatives and trade-offs: D-01 plain HTML vs framework, D-02 single page vs per-language pages, D-03 no contact form, D-04 system fonts and inline SVG, D-05 English as HTML default |
> | Reused components | System fonts, original SVG icons, no libraries. `LICENSES.md` is updated (mermaid-cli, MIT, used only to render diagrams). |
>
> **Verification:** all three `.mmd` files render without errors in mermaid-cli 11.16.0. The first render of the component diagram failed with a parse error caused by quotes inside an edge label. I fixed it by removing the quotes and rendered again. I looked at the rendered PNG and the layout is correct.
>
> One design point to note for the demo: the language buttons stay in the header at every screen width and are never inside the mobile menu. This is so the grader and visitors can switch language without opening the menu.
>
> ## 4. Summary
>
> **Changed files:** `docs/02_content_privacy.md`, `docs/03_design.md`, `docs/diagrams/` (3 `.mmd` sources, `.svg` and `.png` renders, 2 wireframes), `LICENSES.md`.
>
> **No website code written**, as instructed.
>
> **Next, Exchange #3 (T4 implementation):** build `src/` from this design, with real content where facts are confirmed and clearly visible TODO markers where they are still missing (subjects, project details, contact links).
>
> ---
>
> **Инкар, по-русски:** T2 и T3 готовы и уже на GitHub. Три диаграммы — `sequence-language.png`, `component.png` и `sitemap.png` — отправила тебе файлами, их можно сразу посмотреть. Сделай скриншоты этого ответа (вместе с промптом №2) и пришли их мне. Скажи, когда будешь готова к промпту №3, там будет уже сам сайт. Если успеешь прислать предметы и контакты, на сайте сразу будет настоящий текст вместо TODO.

## Output used

- `docs/02_content_privacy.md`, `docs/03_design.md`, all files in `docs/diagrams/` kept as generated after my review.
- Design decisions D-01…D-05 accepted; they guide the implementation in exchange 3.

## Problems found

- The agent's first render of `component.mmd` failed (quotes inside an edge label); the agent fixed it in the same exchange.
- In the component diagram the HTTPS request arrow points to the hosting box instead of `index.html` — acceptable for a component overview, left as is.
- Several content items are still "needs input" (subjects, project details, contact links) because I have not provided those facts yet.

## Changes made

None to the generated files in this exchange.

## Verification sources

- Commits on GitHub: `2868f68`, `df70ade`.
- Diagrams rendered with mermaid-cli 11.16.0: `docs/diagrams/*.svg`, `*.png`.
- Checked against Lesson 14 slides (T2, T3) and the Submission Guide checklist (diagrams, 2+ design decisions, LICENSES.md).
- Screenshots: `docs/evidence/ex02-1.png` … `ex02-3.png`.
