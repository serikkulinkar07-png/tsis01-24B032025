#!/usr/bin/env python3
"""
Automated checks for the TSIS #01 site (docs/04_testing.md).

Usage:
  python3 docs/tools/check_site.py                      # serves ./src on a free local port
  python3 docs/tools/check_site.py https://example.com  # checks a deployed URL
  add --shots DIR to save screenshots (desktop + 375 px, en/ru/kk)

Checks: dictionary keys identical in kk/ru/en; meta charset, viewport and title;
language buttons and <html lang>; all eight data-section blocks; alt on images;
no horizontal scroll at 375 px; mobile menu; no console errors; no http:// assets;
no broken local links/assets; language remembered after reload.
"""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

from site_utils import (LANGS, LOAD_ALL_IMAGES_JS, OVERFLOW_JS, SECTIONS, attach_monitors, load_translations,
                        serve_src, static_asset_problems, html_i18n_problems)

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(("PASS " if ok else "FAIL ") + name + (f"  — {detail}" if detail else ""))


def dictionary_keys():
    keys = {lang: set(table) for lang, table in load_translations().items()}
    base = keys.get("en", set())
    for lang in LANGS:
        missing = base - keys.get(lang, set())
        extra = keys.get(lang, set()) - base
        check(f"i18n keys identical: {lang}", not missing and not extra,
              f"{len(keys.get(lang, []))} keys; missing={sorted(missing)} extra={sorted(extra)}")


def main():
    args = sys.argv[1:]
    shots = None
    if "--shots" in args:
        i = args.index("--shots")
        shots = Path(args[i + 1])
        shots.mkdir(parents=True, exist_ok=True)
        del args[i:i + 2]
    url = args[0] if args else None
    httpd = None
    if not url:
        httpd, url = serve_src()

    dictionary_keys()
    i18n_problems = html_i18n_problems()
    check("HTML i18n keys exist and default text equals English", not i18n_problems, i18n_problems or "all keys and texts match")
    problems = static_asset_problems()
    check("every local file referenced in HTML/CSS exists; no http://", not problems, problems or "all references resolve")

    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 1366, "height": 860}, locale="en-US")
        page = ctx.new_page()
        console_errors, failed, insecure = [], [], []
        attach_monitors(page, console_errors, failed, insecure)

        page.goto(url, wait_until="networkidle")

        check("meta charset utf-8", page.locator('meta[charset="utf-8" i]').count() == 1)
        check("meta viewport", page.locator('meta[name="viewport"]').count() == 1)
        check("meaningful <title>", "Inkar Serikkul" in page.title() and len(page.title()) > 20, page.title())
        for lang in LANGS:
            check(f"button data-testid=lang-{lang} visible", page.get_by_test_id(f"lang-{lang}").is_visible())
        for s in SECTIONS:
            check(f"data-section={s}", page.locator(f'[data-section="{s}"]').count() >= 1)
        imgs = page.locator("img")
        no_alt = [imgs.nth(i).get_attribute("src") for i in range(imgs.count())
                  if not (imgs.nth(i).get_attribute("alt") or "").strip()]
        check("every <img> has alt", not no_alt, f"{imgs.count()} images; without alt: {no_alt}")
        loaded = page.evaluate(LOAD_ALL_IMAGES_JS)
        check("every image (incl. lazy gallery) loads", loaded and all(i["ok"] for i in loaded), loaded)

        texts = {}
        dictionary = load_translations()
        for lang in LANGS:
            page.get_by_test_id(f"lang-{lang}").click()
            html_lang = page.evaluate("document.documentElement.lang")
            texts[lang] = (page.locator("#education-title").inner_text(), page.title())
            check(f"switch to {lang}: <html lang>", html_lang == lang, html_lang)
            check(f"switch to {lang}: <title> = meta.title", page.title() == dictionary[lang]["meta.title"], page.title())
            wrong = page.evaluate("""(d) => [...document.querySelectorAll('[data-i18n]')]
                .filter(n => n.textContent !== d[n.dataset.i18n]).map(n => n.dataset.i18n)""", dictionary[lang])
            check(f"switch to {lang}: every text node shows its {lang} translation", not wrong, wrong or "all nodes match")
            if shots:
                page.screenshot(path=str(shots / f"desktop-{lang}.png"))
        check("texts differ between languages", len({t[0] for t in texts.values()}) == 3, json.dumps(texts, ensure_ascii=False))

        page.get_by_test_id("lang-ru").click()
        page.reload(wait_until="networkidle")
        check("language remembered after reload (AC-03)", page.evaluate("document.documentElement.lang") == "ru")

        links = page.eval_on_selector_all("a[href^='#']", "els => els.map(e => e.getAttribute('href'))")
        missing_anchor = [h for h in links if h != "#" and page.locator(h).count() == 0]
        check("all in-page anchors exist", not missing_anchor, str(missing_anchor))
        ext = page.eval_on_selector_all("a[href^='http']", "els => els.map(e => e.href)")
        check("external links use https", all(h.startswith("https://") for h in ext), str(ext))

        # No element may stick out of the viewport around the menu breakpoint (review finding F-01/F-02)
        for width in (1100, 1150, 1201, 1280):
            page.set_viewport_size({"width": width, "height": 860})
            bad = {}
            for lang in LANGS:
                page.get_by_test_id(f"lang-{lang}").click()
                ov = page.evaluate(OVERFLOW_JS)
                if ov["outside"] or ov["scrollWidth"] > ov["width"]:
                    bad[lang] = ov
            check(f"{width}px header and page fit in kk/ru/en", not bad, bad or "no element past the viewport")
        page.set_viewport_size({"width": 1366, "height": 860})

        # Mobile 375 px
        m = browser.new_context(viewport={"width": 375, "height": 780}, is_mobile=True, has_touch=True, locale="en-US")
        mp = m.new_page()
        attach_monitors(mp, console_errors, failed, insecure)
        mp.goto(url, wait_until="networkidle")
        for lang in LANGS:
            mp.get_by_test_id(f"lang-{lang}").click()
            ov = mp.evaluate(OVERFLOW_JS)
            check(f"375px no horizontal scroll ({lang})",
                  ov["scrollWidth"] <= ov["width"] and ov["bodyScroll"] <= ov["width"] and not ov["outside"], ov)
            if shots:
                mp.screenshot(path=str(shots / f"mobile-{lang}.png"))
        check("375px language buttons visible", all(mp.get_by_test_id(f"lang-{l}").is_visible() for l in LANGS))
        menu = mp.get_by_test_id("menu")
        check("375px menu button visible", menu.is_visible())
        menu.click()
        check("menu opens (aria-expanded=true)", menu.get_attribute("aria-expanded") == "true")
        if shots:
            mp.screenshot(path=str(shots / "mobile-menu-open.png"))
        mp.locator("#site-nav a[href='#subjects']").click()
        mp.wait_for_timeout(1000)
        check("menu link closes menu (AC-06)", menu.get_attribute("aria-expanded") == "false")
        top = mp.evaluate("Math.round(document.getElementById('subjects').getBoundingClientRect().top)")
        check("menu link scrolls to the section (AC-06)", 0 <= top <= 120, f"#subjects top = {top}px")
        if shots:
            mp.get_by_test_id("lang-en").click()
            mp.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('is-visible')); window.scrollTo(0,0)")
            mp.wait_for_timeout(1200)
            mp.screenshot(path=str(shots / "mobile-full.png"), full_page=True)
            page.get_by_test_id("lang-en").click()
            page.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('is-visible'))")
            page.wait_for_timeout(1200)
            page.screenshot(path=str(shots / "desktop-full.png"), full_page=True)

        check("no console errors", not console_errors, str(console_errors[:5]))
        check("no failed requests / 4xx", not failed, str(failed[:5]))
        check("no insecure http:// requests", not insecure, str(insecure[:5]))
        browser.close()

    if httpd:
        httpd.shutdown()
    passed = sum(1 for r in results if r[1])
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
