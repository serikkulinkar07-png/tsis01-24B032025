---
id: 6
date: 2026-12-04
tool: Claude (claude.ai, agent session with GitHub access)
model: Claude Opus 5.5
stage: implementation
---
## Prompt summary

New feature (FR-13): photo evidence of my achievements cropped from the team's Instagram, a link to the team page, the FIRST LEGO League 2022 result, and a correction of my school's name (D-04); new requirement, user story, acceptance criterion and tests; licences and permissions documented.

## Exact prompt

```
Exchange #6 — stage: IMPLEMENTATION (new feature: achievement evidence — photos and team Instagram link; content corrections).

Context: repo https://github.com/serikkulinkar07-png/tsis01-24B032025. I want real evidence for my achievements on the site. I uploaded 4 phone screenshots from my team's Instagram earlier in this chat (my portrait with the ROBOTIX logo, the prototype, the team at the competition table, the team profile page).

NEW CONFIRMED FACTS (from me):
- Competition: FIRST LEGO League, Kazakhstan, 2022. Our team Robotix_fm: Champion's Award finalist and 1st place for the Innovation Project (Smart Companion / Smart Truck Kit).
- Team Instagram: https://www.instagram.com/robotix_fm/ (public).
- My school is РФМШ — Republican Physics and Mathematics School (ru: Республиканская физико-математическая школа, РФМШ; kk: Республикалық физика-математика мектебі, РФММ). "NSPMS" on the site and in the docs is wrong (defect D-04).
- Permissions: my teammates allowed the team photo to be published. Photos come from our team's Instagram (owner: team Robotix_fm), used with the team's permission; photographer not known.

TASKS
1. Crop the photos out of the screenshots (no Instagram interface, no captions, no usernames, no likes): prototype, team at the competition, my portrait. Resize/compress for the web, strip EXIF, make WebP + JPEG.
2. Add an evidence gallery to the Projects section (or right after the project card): 3 photos with translated captions and alt text in kk/ru/en, responsive (1 column at 375 px), lazy-loaded below the fold, no layout shift (width/height set).
3. Add the FIRST LEGO League 2022 results to Achievements and a link "Team Instagram" (https, target _blank, rel noopener noreferrer) in kk/ru/en. Do not add other facts.
4. Fix D-04: replace NSPMS with the correct school name everywhere (site in 3 languages and docs).
5. Add new requirement + user story + acceptance criterion (FR-13 / US-10 / AC-10: visitor can see photo evidence of achievements and open the team page), tests in tests.csv, and update 02_content_privacy.md (team photo: permission obtained), LICENSES.md (each photo: source, owner, licence/permission), 01_requirements.md backlog.
6. Run check_site.py and quality_checks.py, check page weight (NFR-05 < 1.5 MB) and the new gallery on desktop and 375 px with screenshots.

Commit in meaningful steps (feat, fix(D-04), docs), push, report SHAs, rebuild the upload zip and update the preview. Report only what you actually ran. Answer in English with headings and tables; end with changed files and what is next.
```

## Complete response

Tool actions shown in the chat: "Read 3 files, ran 4 commands" (measured the screenshots, cropped and inspected the three photos, exported WebP/JPEG, checked EXIF), "Read 2 files, ran 4 commands" (added gallery, achievement and link in kk/ru/en; ran both checkers; took and inspected gallery screenshots), more commands (D-04 fix and re-test, documents, commits), then "Shared 3 files, ran a command, used artifacts" (pushed, rebuilt the zip, updated the preview, sent screenshots). The agent's progress messages and the final report:

> Screenshots are 1290 px wide, not 1188, so I'll scale the coordinates by 1.086.
>
> Crops are clean: no Instagram UI, captions or usernames. Small text on the participant badges is not readable at web size. I'll trim the dark laptop edge from the prototype photo, then export WebP and JPEG without EXIF.
>
> Images are ready: 15–41 KB WebP each, EXIF empty. Now the gallery, the FLL achievement and the Instagram link.
>
> All pass. Page weight is 177 KB on first load (lazy images included where they loaded). Now the visual check of the gallery on desktop and at 375 px.
>
> The gallery works: 3 columns on desktop, 1 column at 375 px, no overflow, captions translated. One small fix: the portrait crops the forehead, so I'll anchor it to the top. Then I'll commit the feature.
>
> D-04: the school name becomes an i18n key. Historical records (`ai/` exchanges, initial-prompt evidence, the original T-04 row) stay verbatim.
>
> Only the historical T-04 row still says NSPMS, which is intended. All site assets together are 178 KB. Commit the docs, push, rebuild the zip and update the preview.
>
> # Exchange #6: Implementation (achievement evidence) report
>
> ## 1. Commits (pushed to `main`)
>
> | Commit SHA | Message |
> | --- | --- |
> | `fe3a1846ca8070954b1044737fe10b6de15e7af4` | **feat(FR-13)**: achievement evidence gallery, FLL 2022 result and team Instagram link |
> | `14b5b97842595b7dc6c9a6341f6bf735acd38120` | **fix(D-04)**: correct previous school name to РФМШ (Republican Physics and Mathematics School) |
> | `573a55f72a092b6ac84522ec700d39590ebe929c` | docs: FR-13/US-10/AC-10, tests T-24..T-27, D-04, photo permissions and licences |
>
> ## 2. Photos
>
> | Photo | Crop | Output |
> | --- | --- | --- |
> | Prototype (blue ROBOTIX box with aroma oils) | Without the Instagram UI, the "4/6" counter and the dark laptop edge | 800×494, WebP 21 KB / JPEG 45 KB |
> | Team at FIRST LEGO League Kazakhstan 2022 | Without the UI and the "3/6" counter; badge text is unreadable at this size | 800×454, WebP 41 KB / JPEG 68 KB |
> | Your team-member portrait | Without the ROBOTIX logo box, the caption and the name label | 800×765, WebP 15 KB / JPEG 41 KB |
>
> **Checks on the images:**
> - The screenshots were 1290 px wide, not 1188 as I first assumed. I noticed this and re-scaled the crop coordinates.
> - I looked at every crop before saving it.
> - EXIF is empty in all 6 files.
> - I did **not** use the profile-page screenshot: it shows Instagram UI and other people's avatars.
>
> ## 3. Site changes
>
> | Change | Details |
> | --- | --- |
> | Gallery in Projects | "Photos from the competition" with 3 `<figure>` elements, translated captions and alt text in kk/ru/en, `loading="lazy"`, `width`/`height` set (no layout shift), 4:3 frames, the portrait anchored to the top. Layout: 3 columns, then 2 at 860 px, then **1 at 600 px**. |
> | Team Instagram link | `https://www.instagram.com/robotix_fm/` (tracking parameter removed), `target="_blank" rel="noopener noreferrer"`, in 3 languages. |
> | Achievements | New line: "FIRST LEGO League Kazakhstan 2022: 1st place for the Innovation Project and Champion's Award finalist (team Robotix_fm)". Nothing else added. |
> | D-04 | The school name is now the i18n key `education.school_name`: **Republican Physics and Mathematics School / Республиканская физико-математическая школа (РФМШ) / Республикалық физика-математика мектебі (РФММ)**. |
>
> ## 4. Verification
>
> | Check | Result |
> | --- | --- |
> | `check_site.py` | **35/35 PASS** |
> | `quality_checks.py` (16 a11y rules in 3 languages, contrast, keyboard, etc.) | **21/21 PASS**. The `ac04` test now expects the correct school name. |
> | Gallery at 1366 px (EN) and 375 px (KK) | Screenshots inspected: 3 → 1 columns, no overflow (375 = 375) |
> | Page weight (NFR-05) | First load **177 KB** in 8 requests. All assets (code + WebP images) total **178 KB**, far below 1.5 MB. |
>
> ## 5. Documentation
>
> | File | Change |
> | --- | --- |
> | `requirements.csv` | **FR-13, US-10, AC-10** added. FR-05 and AC-04 use the correct school name. |
> | `tests.csv` | 27 tests. **T-24** (AC-04 re-test after D-04), **T-25** and **T-26** (AC-10: gallery and link), **T-27** (weight). The original T-04 row stays unchanged as history. Every AC-01…AC-10 is covered (checked by script). |
> | `02_content_privacy.md` | Photo source and owner recorded. **Teammates gave permission** for the team photo; their names are not given; certificates are not published. School name corrected. |
> | `LICENSES.md` | One row per photo: source, owner (team Robotix_fm, photographer unknown), and "used with the team's permission". |
> | `01_requirements.md`, `03_design.md`, wireframes, `04_testing.md` | Backlog item, page-structure table, РФМШ in the wireframes, D-04 in the defect table. |
>
> **Left unchanged on purpose:** "NSPMS" stays in `ai/exchange-01…03` and `docs/evidence/initial_prompt_and_output.md`. Those are verbatim records of what was actually sent.
>
> ## 6. Summary
>
> **Changed files:** `src/index.html`, `src/js/i18n.js`, `src/css/style.css`, `src/img/evidence/*` (6 files), `docs/tools/quality_checks.py`, `docs/requirements.csv`, `docs/tests.csv`, `docs/01_requirements.md`, `docs/02_content_privacy.md`, `docs/03_design.md`, `docs/04_testing.md`, `docs/diagrams/wireframe-*.md`, `LICENSES.md`, `docs/evidence/tests/*`.
>
> **Next:** Exchange #7 (refactoring), then #8 (agentic review). After that: deployment, manual test results, and the submission package.
>
> ---
>
> **Инкар, по-русски:** галерея готова. Посмотри `f13-gallery-en-desktop.png` и `f13-gallery-kk-mobile.png` или открой превью сайта. Я также исправила название школы на РФМШ во всех трёх языках. Проверь, пожалуйста, **новые казахские подписи** к фото и строку про FIRST LEGO League в достижениях. И сделай **скриншоты** промпта №6 и этого ответа.
>
> Для загрузки на InfinityFree теперь нужен **новый** `site-upload.zip`, в нём уже есть фото.

## Output used

- Gallery with three photos, captions and alt text in three languages; team Instagram link; FLL 2022 achievement line.
- Correct school name in kk/ru/en and in the documents.
- New FR-13 / US-10 / AC-10, tests T-24 … T-27, updated privacy and licence records.

## Problems found

- The agent first assumed a wrong screenshot width (1188 px instead of 1290 px) and caught it before cropping.
- The portrait was cropped too tightly at the top in the 4:3 frame; fixed with `object-position`.
- My school name had been wrong since my first prompt ("NSPMS") — my mistake, recorded as D-04.

## Changes made

I asked my teammates for permission to publish the team photo before this exchange and confirmed the facts about the competition. No code changes by me.

## Verification sources

- Commits: `fe3a184`, `14b5b97`, `573a55f`.
- `docs/evidence/tests/check_site-local.log` (35/35), `quality_checks-local.log` (21/21).
- Gallery screenshots: `docs/evidence/tests/f13-gallery-en-desktop.png`, `f13-gallery-kk-mobile.png`, `f13-achievements-ru.png`.
- Team Instagram page https://www.instagram.com/robotix_fm/ (source of the photos and the competition result).
- Screenshots of this exchange: `docs/evidence/ex06-1.png` … `ex06-5.png`.
