# Design

Traceability: every design element below cites the requirement IDs from [requirements.csv](requirements.csv).
Diagram sources are editable Mermaid (`.mmd`); `.svg`/`.png` files are renders made with `mmdc` (mermaid-cli 11.16.0) for the report.

## Sitemap and wireframes

| Artifact | Source | Render |
| --- | --- | --- |
| Sitemap | [diagrams/sitemap.mmd](diagrams/sitemap.mmd) | [sitemap.svg](diagrams/sitemap.svg) |
| Desktop wireframe (≥ 1024 px) | [diagrams/wireframe-desktop.md](diagrams/wireframe-desktop.md) | ASCII, low fidelity |
| Mobile wireframe (375 px) | [diagrams/wireframe-mobile.md](diagrams/wireframe-mobile.md) | ASCII, low fidelity |

The site is one page (`index.html`) with eight anchored sections plus a `404.html` error page. Each section carries the grader's `data-section` value and an `id` of the same name, so the menu links are `#intro`, `#education`, … `#privacy`.

## UML diagrams

| Diagram | Type | Source | Covers |
| --- | --- | --- | --- |
| Language switching | Sequence | [diagrams/sequence-language.mmd](diagrams/sequence-language.mmd) | FR-01, FR-02, FR-03; AC-01, AC-02, AC-03 |
| Site structure | Component | [diagrams/component.mmd](diagrams/component.mmd) | NFR-04, NFR-06; deployment constraint C-04 |

## Architecture and page structure

Static front-end only: HTML + CSS + vanilla JavaScript, no build step, no backend, no database (D-01). The folder `src/` is uploaded unchanged to InfinityFree `htdocs`.

```
src/
  index.html        semantic page: header, nav, main with 8 sections, footer
  404.html          friendly error page with a link home (graceful failure)
  .htaccess         redirect http → https, ErrorDocument 404
  favicon.svg
  css/style.css     design tokens (CSS variables), layout, responsive rules, animations
  js/i18n.js        TRANSLATIONS = { kk: {...}, ru: {...}, en: {...} }   (content)
  js/main.js        behaviour: language switcher, mobile menu, scroll reveal, active link
  img/              owner photo (optional, EXIF stripped, compressed)
```

Page skeleton (landmarks for NFR-02):

| Element | Content | Requirement |
| --- | --- | --- |
| `<header>` (sticky) | Initials logo, `<nav>` with 8 links, language group, menu button | FR-01, FR-12, NFR-07 |
| `<main>` → `<section data-section="intro">` | `h1` name, headline, intro, photo or initials badge | FR-04 |
| `<section data-section="education">` | KBTU and РФМШ cards | FR-05 |
| `<section data-section="subjects">` | Subject cards (name + one line) | FR-06 |
| `<section data-section="activities">` | Three groups: activities, achievements, interests | FR-07 |
| `<section data-section="projects">` | Smart Companion / Smart Truck Kit card (problem, solution, result, role) + evidence gallery (3 `<figure>`, lazy-loaded) + team Instagram link | FR-08, FR-13 |
| `<section data-section="plans">` | Three-step timeline | FR-09 |
| `<section data-section="contact">` | Email / GitHub / LinkedIn buttons | FR-10 |
| `<section data-section="privacy">` | Privacy statement | FR-11 |
| `<footer>` | Copyright, AI-assistance note, repository link | NFR-06 |

Visual style: dark charcoal background (`#0e0f14`), surface cards (`#171923`), text `#e8e9f0`, accent gradient purple `#8b5cf6` → blue `#3b82f6`. Text/background pairs are checked for WCAG AA contrast (≥ 4.5:1) during testing (NFR-02).

## Navigation

- Desktop: horizontal menu in the sticky header; smooth scroll to anchors; the link of the section in view is highlighted (`aria-current="true"`).
- Narrow screens (≤ 1200 px, raised from 1080 px after review finding F-01): the menu collapses behind a button `data-testid="menu"` with `aria-expanded` and `aria-controls`; choosing a link closes the menu (AC-06). `Escape` also closes it.
- **Language buttons are never hidden inside the mobile menu** — they stay in the header on every width, so the grader and visitors can switch language without opening the menu.
- A skip link ("Skip to content") is the first focusable element; all controls are reachable by keyboard and have a visible focus ring.

## Language switching

| Step | Mechanism |
| --- | --- |
| Markup | Every translatable element has `data-i18n="key"` (e.g. `data-i18n="education.title"`); attributes use `data-i18n-attr="aria-label:menu.open"` and image alt text uses `data-i18n-alt` |
| Dictionary | `js/i18n.js` holds one object per language with **identical keys**; a test script compares key sets so no language is missing a string |
| Buttons | `<button data-testid="lang-kk" lang="kk">KK</button>` (same for ru, en), `aria-pressed` shows the active one |
| Apply | `setLanguage(code)` replaces `textContent` of each `[data-i18n]`, sets `document.documentElement.lang = code`, updates `<title>` and `<meta name="description">` |
| Initial language | saved choice in `localStorage` → else browser language (`kk`, `ru`, `en`) → else `en` |
| Fallback | The HTML file itself contains the English text, so the page is readable even if JavaScript fails; a missing key falls back to English |

Sequence: [diagrams/sequence-language.mmd](diagrams/sequence-language.mmd).

## Storage

- Content is stored in source files (`js/i18n.js`), versioned in git — no database.
- The only runtime storage is `localStorage` key `lang` (value `kk`/`ru`/`en`) in the visitor's own browser. Access is wrapped in `try/catch`, so a blocked storage (private mode) does not break switching.
- No cookies, no server-side data, no forms; nothing about visitors is collected (FR-11, NFR-03).
- Source backup: GitHub repository (public) plus the deployed copy on InfinityFree.

## Design decisions and trade-offs

| ID | Decision | Alternatives | Why chosen | Trade-off accepted |
| --- | --- | --- | --- | --- |
| D-01 | Plain HTML + CSS + vanilla JS, no build | Vite + React + TS; PHP | `src/` deploys to `htdocs` exactly as stored (C-04); no dependencies to audit; fast; every line explainable in the demo | More manual DOM code; no component framework or type checking |
| D-02 | One page, in-place language switch via JS dictionary | Separate pages `/kk/`, `/ru/`, `/en/` (or PHP `?lang=`) | One structure for all languages guarantees consistent sections and terminology; a single file to maintain; switching keeps the visitor's scroll position, so they do not get lost | Language is not in the URL, so a link cannot open a specific language; search engines index the English default only |
| D-03 | No contact form, contact by links | PHP form with mail() | No visitor data to store or validate, no spam handling, InfinityFree free plan limits on mail avoided | Visitors need their own mail client or profile account |
| D-04 | System font stacks, inline SVG icons | Google Fonts, icon libraries via CDN | No third-party requests (privacy, NFR-04), no licensing questions, faster first paint (NFR-05) | Typography looks slightly different across operating systems |
| D-05 | English text written in the HTML as the default | Empty HTML filled only by JS | Graceful failure: readable without JS; better for crawlers | English and the dictionary must be kept in sync — mitigated by the key-comparison check |

## Reused components

| Item | Source | License | Note |
| --- | --- | --- | --- |
| Fonts | System font stacks (`system-ui`, `Segoe UI`, `Roboto`, `Helvetica Neue`, `Arial`; headings `Georgia`/serif) | Installed on the visitor's device; not redistributed | No font files in the repository |
| Icons | Inline SVG drawn for this project | Original work | Brand icons, if added later, are listed in LICENSES.md |
| CSS / JS libraries | None | — | No CDN, no npm packages in `src/` |
| Diagram tooling | mermaid-cli (used only to render diagrams for the report, not shipped) | MIT | Listed in LICENSES.md |
