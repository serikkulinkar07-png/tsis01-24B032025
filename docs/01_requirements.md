# Requirements baseline

Project: TSIS #01 personal website of Inkar Serikkul (Student ID 24B032025), KBTU, Information Systems, 3rd year.
Requirement IDs are stable and listed in full in [requirements.csv](requirements.csv).

## Target audience

| Audience | What they need from the site |
| --- | --- |
| Course teacher / grader | Verify required content, three languages and the automated markers (`data-testid`, `data-section`) |
| Recruiters and internship coordinators (business analysis, IT) | Quickly understand education, skills, projects and contact route |
| KBTU classmates and project teammates | Find shared interests and professional links |
| Family and friends in Kazakhstan | Read the site in Kazakh or Russian |

## User goals

1. Read the whole site in Kazakh, Russian or English and switch language from any main page.
2. See education (KBTU, major, previous school РФМШ) and completed subjects in under a minute.
3. Understand activities, achievements, projects and future plans.
4. Contact the owner without the owner exposing private data.
5. Use the site comfortably on a 375 px phone and on a desktop.

## Scope

In scope (iteration 1 and 2):

- A single public personal website with sections: intro, education, subjects, activities (school activities, achievements, interests), projects, plans, contact, privacy.
- Full kk / ru / en content, navigation labels, buttons and page metadata.
- Responsive dark theme with subtle animations.
- Hosting on an InfinityFree free subdomain over HTTPS.
- Engineering evidence: requirements, design, UML, tests, AI exchanges, review, deployment, reflection.

## Constraints

| ID | Constraint |
| --- | --- |
| C-01 | Deadline: Sunday 6 December 2026, 23:59 (UTC+5) |
| C-02 | Hosting: InfinityFree free plan and free subdomain only; nothing may be bought |
| C-03 | Repository is public: no phone number, home address, grades, documents, private photos, secrets or test logins, including in git history |
| C-04 | `src/` must contain the website files exactly as uploaded to `htdocs` |
| C-05 | Automated grader markers: `data-testid="lang-kk|lang-ru|lang-en"` (and `menu` if inside a mobile menu), `<html lang>` switching, `data-section` blocks, UTF-8, viewport, meaningful `<title>`, `alt` on every image, no horizontal scroll at 375 px, HTTPS only |
| C-06 | Only truthful information confirmed by the owner; unknown details stay as visible TODO items in docs, never invented on the site |
| C-07 | Individual work; free AI tool (Claude) used as the vibe-coding assistant |

## Risks

| ID | Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- | --- |
| RK-01 | Kazakh translation is inaccurate | Medium | High | Owner reviews every Kazakh string; terms kept consistent in one dictionary. **4 Dec 2026: owner reviewed the Kazakh text of the first version and found no errors.** **Second review on 4 Dec 2026:** the owner also checked the strings added in exchanges 05–06 (project card, achievements, photo captions, school name) — no errors. |
| RK-02 | Personal data overshared in a public repo | Medium | High | Privacy classification in T2; secret / PII scan before every push |
| RK-03 | InfinityFree free SSL or upload delay near the deadline | Medium | High | Deploy a first version early (iteration 1) and re-check HTTPS |
| RK-04 | AI generates fabricated facts | High | High | Prompts list only confirmed facts; every generated text reviewed by the owner |
| RK-05 | Short timeline (about 3 days) | High | Medium | Two short iterations, must-have items first |
| RK-06 | Grader markers missing or misspelled | Low | High | Automated check script run before tagging v1.0 |

## Exclusions

- No authentication, admin panel, database or backend (no private area is needed, so no private content is published at all).
- No contact form that stores messages (avoids spam and data handling); contact is by public professional links.
- No phone number, home address, grades, certificates or documents.
- No paid domain, paid hosting or paid AI subscription.
- No analytics or third-party tracking scripts.

## Backlog and iterations

Priority: high = must have for grading, medium = should have, low = could have.

| Item | Requirements | Priority | Iteration |
| --- | --- | --- | --- |
| Page skeleton, navigation, all eight `data-section` blocks | FR-04..FR-12 | high | 1 |
| Language switching kk/ru/en with `<html lang>` and remembered choice | FR-01, FR-02, FR-03 | high | 1 |
| Responsive layout and mobile menu (375 px) | NFR-01, FR-12 | high | 1 |
| Privacy statement and safe contact links | FR-10, FR-11, NFR-03 | high | 1 |
| First deployment to InfinityFree over HTTPS | NFR-04 | high | 1 |
| Real content for subjects, projects and contacts from the owner | FR-06, FR-08, FR-10 | high | 2 |
| Owner photo with alt text (optional, if the owner provides one) | FR-04 | medium | 2 |
| Subtle animations respecting reduced-motion | NFR-07 | medium | 2 |
| Accessibility, performance and cross-browser fixes after testing | NFR-02, NFR-05, NFR-08 | high | 2 |
| Achievement evidence: 3 photos from the team Instagram + link to the team page (added after the owner offered real evidence) | FR-13 | medium | 2 |
| Agentic review fixes, final deploy, tag v1.0 | all | high | 2 |
| Additional language (e.g. Turkish) | — | low | not planned |

Changes after each supervision checkpoint are recorded in [08_checkpoints.md](08_checkpoints.md). No checkpoint has taken place yet at the time of writing (4 December 2026).
