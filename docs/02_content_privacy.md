# Content, privacy and ethics

Traceability: FR-04..FR-11, NFR-03, NFR-04, risks RK-02 and RK-04 in [01_requirements.md](01_requirements.md).
Status values: **ready** = confirmed facts available; **needs input** = waiting for facts from the owner (listed in exchange 01); **planned** = optional item.

## Content inventory (kk, ru, en)

Every text block exists in all three languages in one dictionary file (`src/js/i18n.js`). Source of all facts: Inkar Serikkul (owner). Translations: drafted with AI assistance, reviewed by the owner (Kazakh review: owner, see RK-01).

| Section (`data-section`) | Text blocks | Source / owner | kk | ru | en | Status |
| --- | --- | --- | --- | --- | --- | --- |
| Header / navigation | Site name, 8 menu labels, language buttons, menu button label | Owner | yes | yes | yes | ready |
| Page metadata | `<title>`, meta description | Owner | yes | yes | yes | ready |
| `intro` | Name, headline "Technology meets Business", short introduction, button to Education | Owner | yes | yes | yes | ready |
| `education` | KBTU, Information Systems, 3rd year; previous school РФМШ (Republican Physics and Mathematics School; written as "NSPMS" by mistake before D-04) | Owner | yes | yes | yes | ready |
| `subjects` | 6 completed subjects with one-line descriptions (Programming Principles — Java and C++, Databases, Web Development, Discrete Mathematics, IELTS preparation, Kazakh Language) | Owner | yes | yes | yes | ready |
| `activities` | Robotics and team competitions, volunteering, teamwork, team trip to Moscow; achievements (robotics results, one-year study-abroad preparation opportunity); interests (swimming, chess, Turkish TV series) | Owner | yes | yes | yes | ready (Moscow trip = prize for the Smart Companion project; competition names not published) |
| `projects` | Smart Companion / Smart Truck Kit card: problem, solution (pulse-reading wristband + car aroma diffuser), result (working prototype, prizes), owner's role (idea and design) | Owner | yes | yes | yes | ready — teammates not named |
| `plans` | Continue IT education; move toward Business Analysis and business-oriented technology roles | Owner | yes | yes | yes | ready |
| `contact` | Short invitation text, email, LinkedIn, GitHub | Owner | yes | yes | yes | ready |
| `privacy` | Privacy statement: what is published, what is omitted, no cookies / analytics / forms; language choice stored only in the visitor's browser | Owner | yes | yes | yes | ready |
| Footer | Copyright line, "built with AI assistance" note, link to repository | Owner | yes | yes | yes | ready |

### Images, icons and fonts

| Item | Source | Owner | License | Status |
| --- | --- | --- | --- | --- |
| Owner portrait (hero) | Photo provided by the owner; cropped, resized, EXIF removed | Inkar Serikkul | Owner's own photo, published with her consent | ready |
| Initials badge "IS" (fallback for no photo) | Created in CSS for this project | Inkar Serikkul | Original work, same license as the site | ready |
| Evidence photos: prototype, team at FIRST LEGO League Kazakhstan 2022, owner's team-member portrait (`img/evidence/`) | Team Instagram https://www.instagram.com/robotix_fm/ (cropped, no Instagram interface, EXIF removed) | Team Robotix_fm (photographer unknown) | Published with the team's permission | ready |
| Section and contact icons | Inline SVG drawn for this project (simple geometric shapes) | Inkar Serikkul | Original work | ready |
| Brand icons (GitHub, LinkedIn) if used | Will be listed in LICENSES.md with source and license before use | Respective trademark owners | Trademark use only to link to the profile | planned |
| Favicon | Inline SVG with initials, created for this project | Inkar Serikkul | Original work | ready |
| Fonts | System font stacks (no downloaded font files) | Operating-system vendors | Installed on the visitor's device; nothing is redistributed | ready |
| Third-party code | None (no frameworks, no CDN) | — | — | ready |

## Public / private / omitted

| Personal detail | Classification | Reason |
| --- | --- | --- |
| Full name (Inkar Serikkul) | public | Needed to identify the site owner |
| University (KBTU), major (Information Systems), year of study | public | Required content |
| Previous school (РФМШ) | public | Required content; school name only, no years or class |
| Completed subjects (names and descriptions) | public | Required content; **without grades** |
| Grades, GPA, transcripts | omitted | Explicitly forbidden by the Guide |
| Student ID (24B032025) | private | Appears only in the repository name and submission files, as the course requires; not shown on the site |
| Activities, achievements, interests (as listed in the inventory) | public | Required content; stated without exaggeration |
| Names of specific competitions, prize amounts | omitted | Not provided; only "a trip to Moscow and a cash prize" is stated, as confirmed by the owner |
| Moscow trip | public (general mention: team trip) | No dates, travel details or other people |
| Study-abroad preparation opportunity | public (general description); program name only if the owner confirms | Avoid exposing selection or financial details |
| Email (owner chose her personal Gmail address) | public | Contact route; spam risk accepted by the owner (PR-06); no phone |
| GitHub / LinkedIn profile | public, if the owner confirms | Professional links |
| Phone number | omitted | Forbidden by the Guide |
| Home address, city district, date of birth | omitted | Forbidden / unnecessary |
| Certificates, documents, ID scans | omitted | Forbidden by the Guide |
| Personal photo | public only if the owner provides and approves one | Optional; no photos of other people |
| Family members, friends, teammates' names | omitted | Not needed; captions say "team Robotix_fm" only |
| Teammates' faces in the team photo | public (one photo) | Teammates gave permission to publish the team photo (4 Dec 2026, confirmed by the owner); names are not given; participant badges are not readable at web size |
| Login credentials (GitHub, InfinityFree, email) | private | Never stored in the repository |

## Permissions

- One team photo shows teammates; **the teammates allowed it to be published** (asked by the owner on 4 Dec 2026). No other person's name or personal data is published.
- Teammates in robotics and the Smart Companion / Smart Truck Kit project are mentioned only as "my team", never by name.
- Photos of the owner: her own portrait (hero) and her team-member portrait from the team page. Certificates and diplomas are not published (documents).
- The site owner confirms every published fact before release (checked again at the launch review).

## Risk assessment: oversharing, copyright, false claims, bias, account security

| ID | Risk | Example | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- | --- | --- |
| PR-01 | Oversharing | Grades, phone or location slip into text, images (EXIF metadata) or git history | Medium | High | Classification table above; strip EXIF from the photo; scan the repo for phone/email patterns before each push; never commit and later delete private data (history keeps it) |
| PR-02 | Copyright | Copying icons, photos or text from other sites | Low | Medium | Only original inline SVG, system fonts and the owner's own photo; every reused item listed in LICENSES.md |
| PR-03 | False claims | AI adds awards, technologies or results that did not happen | High | High | Prompts allow only confirmed facts; owner reviews all generated text in three languages; unknown details stay out of the site |
| PR-04 | Bias in AI-generated text | Inflated or gendered wording, uneven quality between languages (Kazakh weaker), stereotypes about interests | Medium | Medium | Neutral factual tone; same structure in every language; owner reviews the Kazakh text; recorded in AI exchanges |
| PR-05 | Account security | Hosting or GitHub account takeover leads to defacement | Low | High | Unique strong passwords, 2FA on GitHub and email, InfinityFree password not reused and not stored in the repo, FTP credentials never committed |
| PR-06 | Spam / scraping of email | A plain email address is harvested by bots | Medium | Low | Use the university address (already public within KBTU); no personal email; no contact form |
| PR-07 | Visitor privacy | Tracking without consent | Low | Medium | No cookies, analytics or third-party scripts; only `localStorage` key `lang` in the visitor's own browser, explained in the privacy section |

## Contact method

- A `mailto:` link to the owner's **university email address** (to be confirmed by the owner) and links to professional profiles (GitHub, optionally LinkedIn), all over HTTPS.
- No contact form, so the site collects and stores no visitor data and needs no input validation on a server.
- No phone number, messenger or home address.
- External profile links open with `rel="noopener noreferrer"`.
