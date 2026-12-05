# Deployment and launch

## Hosting platforms (all must use HTTPS)

| Platform | Purpose | URL | HTTPS |
| --- | --- | --- | --- |
| InfinityFree (free plan, free subdomain) | Public website | https://inkar-serikkul.freepage.cc | yes — Chrome: "Connection is secure" (5 Dec 2026) |
| GitHub | Public source repository | https://github.com/serikkulinkar07-png/tsis01-24B032025 | yes |

## Public URL

https://inkar-serikkul.freepage.cc — subdomain created on 3 December 2026 (InfinityFree "Created at" date), document root `htdocs`.

## Release tag

`v1.0` — created on GitHub on 5 December 2026 after all checks passed (Releases → v1.0). The commit SHA is given in the submission form.

## Launch date

5 December 2026 — files uploaded to `htdocs` with the online File Manager (Upload & Unzip of `site-upload.zip`, built from `src/`); the site opened in the browser at 15:23 (UTC+5).

## Screenshots

| File | What it shows |
| --- | --- |
| [evidence/deploy-infinityfree-status-outage.png](evidence/deploy-infinityfree-status-outage.png) | InfinityFree status page: control panel unreachable since 3 Dec 2026 09:51 UTC, still "Down" when checked |
| [evidence/deploy-live-kk-desktop.png](evidence/deploy-live-kk-desktop.png) | Live site on InfinityFree, desktop, Kazakh (default language): header menu, KK/RU/EN switcher, intro section with photo |
| [evidence/deploy-live-ru-desktop.png](evidence/deploy-live-ru-desktop.png) | Live site, desktop, after clicking RU: menu, badge, intro text and buttons in Russian |
| [evidence/deploy-live-en-desktop.png](evidence/deploy-live-en-desktop.png) | Live site, desktop, after clicking EN: all visible text in English |
| [evidence/deploy-live-ru-mobile.png](evidence/deploy-live-ru-mobile.png) | Live site on a phone (Safari), Russian: compact header with KK/RU/EN and the menu button, photo above the text, no horizontal scroll |
| [evidence/deploy-live-ru-mobile-menu.png](evidence/deploy-live-ru-mobile-menu.png) | Phone, Russian: menu opened with ☰ — 8 section links, close button ✕, language switcher still visible |
| [evidence/deploy-live-https-secure.png](evidence/deploy-live-https-secure.png) | Chrome site info for inkar-serikkul.freepage.cc: "Connection is secure" (HTTPS certificate valid) |
| [evidence/deploy-live-404.png](evidence/deploy-live-404.png) | `/abc` on the live site shows the custom 404 page (`ErrorDocument` from `.htaccess`) with a link home in 3 languages |
| [evidence/deploy-live-address-bar.png](evidence/deploy-live-address-bar.png) | Address bar on the live site: `inkar-serikkul.freepage.cc/?i=1#intro` — the `?i=1` parameter is added by InfinityFree's browser check (HL-03) |

## Checks on hosted site

- 5 Dec 2026: the live site opens on desktop in Kazakh with the menu, language switcher and photo (screenshot above).
- 5 Dec 2026: language switch KK → RU → EN works on the live site on desktop; the mobile layout (phone, Safari) shows the compact header and stacked intro (screenshots above).
- 5 Dec 2026: HTTPS confirmed ("Connection is secure"), the mobile menu opens with all 8 sections, and an unknown path shows the custom 404 page — so `.htaccess` is active on the host.
- All manual checks on the hosted site passed (T-33 in [tests.csv](tests.csv)). The automated `check_site.py` cannot reach the site from the AI's sandbox (outbound proxy blocks the host), so these checks are done manually in the browser.

_Original plan: run `python3 docs/tools/check_site.py https://inkar-serikkul.freepage.cc/` and manually in all three languages on desktop and mobile._

## Hosting limitations

| ID | Limitation | Observed | Effect | Action |
| --- | --- | --- | --- | --- |
| HL-01 | InfinityFree control panel outage ("Control Panel on https://cpanel.infinityfree.com unreachable") | Status page: started 3 Dec 2026 09:51 UTC, briefly resolved 10:11 UTC, reoccurred 12:34 UTC, still "Down" when I checked on 4 Dec 2026 ~03:28 (UTC+5). The account dashboard showed "Unable to determine directory status" and the online File Manager showed an empty root (0 items, no `htdocs`). | Files could not be uploaded; deployment delayed | Wait and retry; try FTP; if still down close to the deadline, ask the teacher about a temporary HTTPS host |
| HL-02 | DNS propagation for new subdomains can take up to 72 hours (InfinityFree notice) | Shown on the domain page | The site may not open everywhere immediately | Upload early; check from more than one network |
| HL-03 | Free hosting adds its own security cookie / browser check | Confirmed 5 Dec 2026: on first visit the host redirects to `/?i=1` after its check (see address-bar screenshot); automated tools without JavaScript/cookies are blocked | Privacy text says "the site itself sets no cookies" | Mentioned in the privacy section |
