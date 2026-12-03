---
id: 1
date: 2026-12-04
tool: Claude (claude.ai, agent session with GitHub access)
model: Claude Opus 5.5
stage: planning
---
## Prompt summary

T1 planning: initialise the repository from the course template, write the requirements baseline (audience, goals, scope, constraints, risks, exclusions, backlog with 2 iterations) and `docs/requirements.csv`, propose a technology approach, list missing facts, commit and push. No website code.

The prompt was drafted with the help of a separate planning conversation with the same assistant, then sent by me unchanged.

## Exact prompt

```
Exchange #1 — stage: PLANNING (T1 Requirements baseline and Agile plan).

I am Inkar Serikkul (Student ID 24B032025, group [Tuesday 16:00-19:00]), 3rd-year Information Systems student at KBTU. You are my AI coding agent for "Software Engineering — TSIS #01: Vibe-Coded Personal Website". We build the site from scratch. Deadline: Sunday 6 December 2026, 23:59 (UTC+5). Do not write website code in this exchange.

CONTEXT
- Official requirements: TSIS_01_Submission_Guide.pdf and Lesson_14 PDF (already uploaded in this chat) — the source of truth.
- Required repo structure: tsis01-template.zip (already uploaded). Keep all names exactly.
- Repo: https://github.com/serikkulinkar07-png/tsis01-24B032025 (public, empty, connected).

CONFIRMED FACTS ABOUT ME (use only these; never invent)
- KBTU, Information Systems, 3rd year. Previous school: NSPMS.
- Career interest: Business Analysis, intersection of IT and business; plan to continue IT education toward business-analysis roles.
- School: robotics, team competitions, volunteering, teamwork; transportation-related team project (Smart Companion / Smart Truck Kit); team trip to Moscow.
- Achievements: robotics competitions and team results; an opportunity that gave one year of preparation for studying abroad.
- Interests: swimming, chess, Turkish TV series.
- Design wish: premium dark theme, subtle purple–blue accents, elegant typography, subtle animations.

GRADER RULES TO PLAN FOR
- data-testid lang-kk / lang-ru / lang-en on every main page (+ data-testid="menu" if in a mobile menu); <html lang> switches to kk/ru/en.
- data-section: intro, education, subjects, activities, projects, plans, contact, privacy.
- UTF-8, viewport, meaningful <title>, alt on all images, no horizontal scroll at 375px, HTTPS only, no broken links.
- InfinityFree free subdomain over HTTPS; src/ = files exactly as uploaded to htdocs.
- Public repo: no phone, address, grades, documents, secrets, test logins — including history.

TASKS
1. Initialise the repo from the template; commit "chore: init repository from course template".
2. Write docs/01_requirements.md: audience, user goals, scope, constraints, risks, exclusions, prioritized backlog with ≥2 iterations.
3. Write docs/requirements.csv in the exact Guide format: ≥8 FR, ≥6 NFR, ≥6 US each with Given/When/Then AC; IDs FR-01, NFR-01, US-01, AC-01.
4. Propose the technology approach (≥2 options with trade-offs, considering InfinityFree and the src/ rule) and recommend one.
5. List the facts you still need from me.
6. Commit T1 with a meaningful message, push, report commit SHAs.

RULES: report only what you actually did and verified; no fabricated facts, tests, exchanges or checkpoints. Answer in English with headings and tables; end with a summary of changed files and what is next.
```

## Complete response

Tool actions shown in the chat: "Edited 2 files, ran 3 commands" (copy template + first commit; write `docs/01_requirements.md` and `docs/requirements.csv`; CSV validation script; update `submission.json`, second commit and push).

> # Exchange #1: Planning (T1) report
>
> ## 1. Repository initialised
>
> I copied the template from `tsis01-template.zip` into the empty repository and kept every file and folder name exactly as given. I verified the result with `ls` and `git log`.
>
> | Commit SHA | Message |
> | --- | --- |
> | `f402ea007f9fc81f1684c33f65a15c5e050b8a4d` | chore: init repository from course template |
> | `65fe4ece17245d2b7659e46e949aa4e42c6f7c54` | docs(T1): add requirements baseline, backlog and requirements.csv |
>
> Both commits are pushed to `main` on `serikkulinkar07-png/tsis01-24B032025`.
>
> ## 2. `docs/01_requirements.md`
>
> The file has these parts:
> - **Target audience:** the teacher/grader, recruiters, classmates, and family.
> - **User goals:** five goals.
> - **Scope:** what is in and out of scope.
> - **Constraints C-01 … C-07:** deadline, free InfinityFree hosting, public repo with no private data, `src/` = `htdocs`, the grader markers, truthful content only, and a free AI tool.
> - **Risks RK-01 … RK-06:** each with likelihood, impact and mitigation.
> - **Exclusions:** no login, backend, data-storing form, phone, address, grades, paid services or tracking.
> - **Prioritized backlog** split into two iterations.
>
> It also says honestly that no supervision checkpoint has happened yet.
>
> ## 3. `docs/requirements.csv`
>
> The file uses the exact column format from the Guide. I checked it with a Python script.
>
> | Type | Count | Required |
> | --- | --- | --- |
> | FR | 12 | ≥ 8 |
> | NFR | 8 (responsiveness, accessibility, privacy, security, performance, maintainability, usability, compatibility) | ≥ 6 |
> | US | 9 | ≥ 6 |
> | AC | 9 (Given / When / Then) | one per US |
>
> The script also confirmed:
> - every user story has at least one acceptance criterion;
> - items are split across iterations 1 and 2;
> - every row has 6 columns.
>
> ## 4. Technology approach
>
> | Option | Pros | Cons |
> | --- | --- | --- |
> | **A. Plain HTML + CSS + vanilla JS**, translations in one `i18n.js` dictionary | No build step, so `src/` is exactly what goes to `htdocs`. Works on InfinityFree as-is. Small and fast. You can explain every line in the demo. | More manual code for components. Text is filled in by JS, so without JS the page stays in the default language. |
> | **B. Vite + React + TypeScript**, built output copied to `src/` | Reusable components and type safety. | Needs a build step, so `src/` holds minified bundles while the real code lives in another folder, which conflicts with the `src/` rule. It is heavier and harder to explain line by line. |
> | **C. PHP with `?lang=` pages** | Each language gets its own server-rendered URL, which is good for SEO. | Slower on the free host. Can't be checked offline. More attack surface, since input must be validated. |
>
> **Recommendation: Option A.** It fits the `src/` rule directly, carries the least deployment risk on InfinityFree, and is the easiest to explain in the demo. The choice will be recorded as design decision D-01 in T3.
>
> ## 5. Facts still needed from Inkar
>
> | # | Needed for | What exactly |
> | --- | --- | --- |
> | 1 | submission.json | **Group code.** "Tuesday 16:00-19:00" looks like a timeslot rather than a group code. Please confirm. I left the field empty for now. |
> | 2 | FR-06 subjects | 5–8 completed KBTU subjects, one line each on what you learned |
> | 3 | FR-10 contact | Which links to publish: email (a university email is recommended), LinkedIn, and is your GitHub profile OK to show? |
> | 4 | FR-08 projects | Smart Companion / Smart Truck Kit: the problem, the idea, how it works, and your role |
> | 5 | FR-07 activities | The robotics competitions or team results you allow me to name, and what the Moscow trip was for |
> | 6 | FR-07 achievements | The name of the study-abroad preparation opportunity, if it can be published |
> | 7 | FR-04 intro | A photo for the hero section (optional). Without one, the site uses an initials badge. |
> | 8 | RK-01 | Who will review the Kazakh text (you or someone else) |
>
> ## 6. Summary
>
> **Changed files:** `docs/01_requirements.md`, `docs/requirements.csv`, `submission.json` (student_id, full_name, repo_url, vibe_platform); all template files were added.
>
> **Not done in this exchange, as instructed:** no website code.
>
> **Next: Exchange #2** will cover T2 and T3: content inventory and privacy classification, sitemap, wireframes, Mermaid UML and design decisions.
>
> ---
>
> **Инкар, коротко по-русски:** этап T1 готов и уже лежит на твоём GitHub, загляни в репозиторий. Сделай скриншот этого ответа. Дальше пришли мне ответы на пункты из таблицы «Facts still needed», хотя бы группу, предметы и контакты. Тогда я дам промпт №2 (дизайн и приватность).

## Output used

- `docs/01_requirements.md` and `docs/requirements.csv` kept as generated after my review.
- Technology Option A (plain HTML + CSS + vanilla JS) accepted for the next exchanges.
- The list of missing facts used as my to-do list.

## Problems found

- I wrote a timeslot ("Tuesday 16:00-19:00") instead of a group code; the agent noticed it and left `group` empty in `submission.json` instead of guessing.
- Requirements that depend on facts I have not given yet (FR-06 subjects, FR-08 project details) were moved to iteration 2.

## Changes made

None to the generated files in this exchange.

## Verification sources

- Commits visible on GitHub: `f402ea0`, `65fe4ec`.
- CSV checked by script (counts, 6 columns, every US has an AC).
- Requirements compared with `TSIS_01_Submission_Guide.pdf` (file formats) and Lesson 14 slides (T1).
- Screenshots: `docs/evidence/ex01-1.png` … `ex01-5.png`.
