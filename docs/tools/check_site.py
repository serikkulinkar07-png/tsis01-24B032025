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
import functools
import http.server
import json
import re
import socketserver
import sys
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src"
SECTIONS = ["intro", "education", "subjects", "activities", "projects", "plans", "contact", "privacy"]
LANGS = ["kk", "ru", "en"]

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(("PASS " if ok else "FAIL ") + name + (f"  — {detail}" if detail else ""))


def dictionary_keys():
    text = (SRC / "js" / "i18n.js").read_text(encoding="utf-8")
    keys = {}
    for lang, body in re.findall(r"\n  (kk|ru|en): \{(.*?)\n  \}", text, re.S):
        keys[lang] = set(re.findall(r'"([a-z0-9_.]+)":', body))
    base = keys.get("en", set())
    for lang in LANGS:
        missing = base - keys.get(lang, set())
        extra = keys.get(lang, set()) - base
        check(f"i18n keys identical: {lang}", not missing and not extra,
              f"{len(keys.get(lang, []))} keys; missing={sorted(missing)} extra={sorted(extra)}")


def serve_src(port=0):
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = functools.partial(Quiet, directory=str(SRC))
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", port), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, f"http://127.0.0.1:{httpd.server_address[1]}/"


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

    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 1366, "height": 860}, locale="en-US")
        page = ctx.new_page()
        console_errors, failed, insecure = [], [], []
        page.on("console", lambda m: m.type == "error" and console_errors.append(m.text))
        page.on("pageerror", lambda e: console_errors.append(str(e)))
        page.on("requestfailed", lambda r: failed.append(r.url))
        page.on("response", lambda r: r.status >= 400 and failed.append(f"{r.status} {r.url}"))
        page.on("request", lambda r: r.url.startswith("http://") and "127.0.0.1" not in r.url and insecure.append(r.url))

        page.goto(url, wait_until="networkidle")

        check("meta charset utf-8", page.locator('meta[charset="utf-8" i]').count() == 1)
        check("meta viewport", page.locator('meta[name="viewport"]').count() == 1)
        check("meaningful <title>", len(page.title()) > 10, page.title())
        for lang in LANGS:
            check(f"button data-testid=lang-{lang} visible", page.get_by_test_id(f"lang-{lang}").is_visible())
        for s in SECTIONS:
            check(f"data-section={s}", page.locator(f'[data-section="{s}"]').count() >= 1)
        imgs = page.locator("img")
        no_alt = [imgs.nth(i).get_attribute("src") for i in range(imgs.count())
                  if not (imgs.nth(i).get_attribute("alt") or "").strip()]
        check("every <img> has alt", not no_alt, f"{imgs.count()} images; without alt: {no_alt}")

        texts = {}
        for lang in LANGS:
            page.get_by_test_id(f"lang-{lang}").click()
            html_lang = page.evaluate("document.documentElement.lang")
            texts[lang] = (page.locator("#education-title").inner_text(), page.title())
            check(f"switch to {lang}: <html lang>", html_lang == lang, html_lang)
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

        # Mobile 375 px
        m = browser.new_context(viewport={"width": 375, "height": 780}, is_mobile=True, has_touch=True, locale="en-US")
        mp = m.new_page()
        mp.on("console", lambda msg: msg.type == "error" and console_errors.append(msg.text))
        mp.goto(url, wait_until="networkidle")
        for lang in LANGS:
            mp.get_by_test_id(f"lang-{lang}").click()
            sw, cw = mp.evaluate("[document.documentElement.scrollWidth, document.documentElement.clientWidth]")
            check(f"375px no horizontal scroll ({lang})", sw <= cw, f"scrollWidth={sw} clientWidth={cw}")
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
        mp.wait_for_timeout(800)
        check("menu link closes menu (AC-06)", menu.get_attribute("aria-expanded") == "false")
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
