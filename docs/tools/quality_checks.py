#!/usr/bin/env python3
"""
Extra quality checks for TSIS #01 (exchange 04): accessibility rules, WCAG contrast,
keyboard navigation, reduced motion, graceful failure (no JS, blocked storage), 404 page,
other viewport widths, translation completeness, page weight, content checks per AC.

Usage:
  python3 docs/tools/quality_checks.py [URL] [--out DIR]
Writes DIR/quality-results.json and screenshots (default DIR = docs/evidence/tests).
Chromium only (Firefox/WebKit are not installed in the build environment).
"""
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

from site_utils import LOAD_ALL_IMAGES_JS, ROOT, load_translations, serve_src

RESULTS = {}


def record(key, ok, detail):
    RESULTS[key] = {"pass": bool(ok), "detail": detail}
    print(("PASS " if ok else "FAIL ") + key + f"  — {detail}")


# ---- WCAG contrast (computed in the page) --------------------------------
CONTRAST_JS = r"""
() => {
  const parse = c => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const p = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number); return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1]; };
  const hex = h => [parseInt(h.slice(1,3),16), parseInt(h.slice(3,5),16), parseInt(h.slice(5,7),16), 1];
  const blend = (top, bottom) => { const a = top[3]; return [0,1,2].map(i => top[i]*a + bottom[i]*(1-a)).concat(1); };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v/12.92 : Math.pow((v+0.055)/1.055, 2.4); };
    return 0.2126*f(c[0]) + 0.7152*f(c[1]) + 0.0722*f(c[2]); };
  const ratio = (a, b) => { const l1 = lum(a), l2 = lum(b); return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05); };
  // Gradient grounds are approximated by their lightest / both end colours (worst case is reported).
  const root = getComputedStyle(document.documentElement);
  const gradientGround = el => {
    if (el.matches('.btn-primary, .lang-btn[aria-pressed="true"], .brand-mark'))
      return [hex(root.getPropertyValue('--grad-start').trim()), hex(root.getPropertyValue('--grad-end').trim())];
    if (el.matches('.card, .project, .contact-link')) return [hex(root.getPropertyValue('--surface').trim())];
    if (el === document.body || el === document.documentElement) return [hex(root.getPropertyValue('--bg').trim())];
    return null;
  };
  const grounds = el => {
    const layers = [];
    for (let n = el; n; n = n.parentElement) {
      const g = gradientGround(n);
      if (g) { return g.map(base => layers.reduceRight((acc, l) => blend(l, acc), base)); }
      const bg = parse(getComputedStyle(n).backgroundColor);
      if (bg && bg[3] > 0) { if (bg[3] >= 1) return [layers.reduceRight((acc, l) => blend(l, acc), bg)]; layers.push(bg); }
    }
    return [layers.reduceRight((acc, l) => blend(l, acc), hex(root.getPropertyValue('--bg').trim()))];
  };
  const targets = [
    ['body text (hero lead)', '.hero-lead'], ['muted text (section lead)', '.section-lead'],
    ['nav link', '.site-nav a:not([aria-current])'], ['lang button inactive', '.lang-btn[aria-pressed="false"]'],
    ['lang button active', '.lang-btn[aria-pressed="true"]'], ['primary button', '.btn-primary'],
    ['ghost button', '.btn-ghost'], ['eyebrow', '.eyebrow'], ['hero fact chip', '.hero-facts li'],
    ['card label', '.card-label'], ['card heading', '.card h3'], ['subject description', '.subject p'],
    ['dot list item', '.dot-list li'], ['interest chip', '.chip-list li'], ['timeline label', '.timeline-label'],
    ['timeline text', '.timeline p'], ['contact kind', '.contact-kind'], ['contact value', '.contact-value'],
    ['privacy text', '.section-privacy .card p'], ['footer text', '.site-footer p'], ['footer link', '.site-footer a'],
    ['section number', '.section-num'],
    ['project fact label', '.project-facts dt'], ['project fact text', '.project-facts dd'],
    ['project role label', '.project-role strong'], ['gallery caption', '.evidence-item figcaption'],
    ['gallery link', '.gallery-link a'], ['gallery title', '.gallery-title'],
    ['hero title (light end of gradient)', '.hero-title']
  ];
  return targets.map(([name, sel]) => {
    const els = [...document.querySelectorAll(sel)]; if (!els.length) return {name, sel, missing: true};
    return els.map(el => measure(name, sel, el)).sort((a, b) => a.ratio - b.ratio)[0];
  });
  function measure(name, sel, el) {
    const cs = getComputedStyle(el);
    const fg = el.matches('.hero-title') ? hex('#93c5fd') : parse(cs.color);  // gradient text: darkest stop
    const size = parseFloat(cs.fontSize); const bold = parseInt(cs.fontWeight) >= 700;
    const large = size >= 24 || (bold && size >= 18.66);
    const rs = grounds(el).map(b => ratio(blend(fg, b), b));
    const worst = Math.min(...rs);
    return {name, sel, color: cs.color, fontSize: size, large, ratio: Math.round(worst*100)/100, need: large ? 3 : 4.5};
  }
}
"""

# ---- simple accessibility rule audit (offline, axe-like subset) ----------
A11Y_JS = r"""
() => {
  const issues = [];
  const name = el => (el.getAttribute('aria-label') || el.textContent || el.getAttribute('title') || '').trim();
  if (!/^(kk|ru|en)$/.test(document.documentElement.lang)) issues.push('html lang invalid');
  if (document.querySelectorAll('h1').length !== 1) issues.push('h1 count = ' + document.querySelectorAll('h1').length);
  let prev = 1; document.querySelectorAll('h1,h2,h3,h4').forEach(h => { const l = +h.tagName[1]; if (l > prev + 1) issues.push('heading level skip at ' + h.textContent.trim().slice(0,30)); prev = l; });
  ['header','nav','main','footer'].forEach(t => { if (!document.querySelector(t)) issues.push('missing landmark ' + t); });
  document.querySelectorAll('img').forEach(i => { if (!i.hasAttribute('alt')) issues.push('img without alt'); });
  document.querySelectorAll('button').forEach(b => { if (!name(b)) issues.push('button without name'); });
  document.querySelectorAll('a').forEach(a => { if (!name(a)) issues.push('link without name ' + a.href); });
  const ids = {}; document.querySelectorAll('[id]').forEach(e => { ids[e.id] = (ids[e.id] || 0) + 1; });
  Object.entries(ids).forEach(([k, v]) => { if (v > 1) issues.push('duplicate id ' + k); });
  document.querySelectorAll('[aria-controls]').forEach(e => { if (!document.getElementById(e.getAttribute('aria-controls'))) issues.push('aria-controls target missing'); });
  document.querySelectorAll('[aria-labelledby]').forEach(e => { if (!document.getElementById(e.getAttribute('aria-labelledby'))) issues.push('aria-labelledby target missing'); });
  document.querySelectorAll('a[target=_blank]').forEach(a => { if (!/noopener/.test(a.rel)) issues.push('target=_blank without noopener ' + a.href); });
  document.querySelectorAll('section[data-section]').forEach(s => { if (!s.querySelector('h1,h2')) issues.push('section without heading ' + s.id); });
  const small = [...document.querySelectorAll('button, .site-nav a, .btn, .contact-link')].filter(e => e.offsetParent).map(e => e.getBoundingClientRect()).filter(r => r.height < 24 || r.width < 24);
  if (small.length) issues.push(small.length + ' targets smaller than 24px');
  return issues;
}
"""


def main():
    args = sys.argv[1:]
    out = ROOT / "docs" / "evidence" / "tests"
    if "--out" in args:
        i = args.index("--out"); out = Path(args[i + 1]); del args[i:i + 2]
    out.mkdir(parents=True, exist_ok=True)
    httpd = None
    url = args[0] if args else None
    if not url:
        httpd, url = serve_src()
    dictionary = load_translations()

    with sync_playwright() as p:
        br = p.chromium.launch()

        # 1. Accessibility rules + contrast (desktop, each language)
        page = br.new_page(viewport={"width": 1366, "height": 860})
        page.goto(url, wait_until="networkidle")
        for lang in ["en", "ru", "kk"]:
            page.get_by_test_id(f"lang-{lang}").click()
            issues = page.evaluate(A11Y_JS)
            record(f"a11y_rules_{lang}", not issues, issues or "no rule violations (16 rules)")
        contrast, low = [], []
        page.evaluate("document.querySelectorAll('.reveal').forEach(e => e.classList.add('is-visible'))")
        for lang in ["en", "ru", "kk"]:
            page.get_by_test_id(f"lang-{lang}").click()
            page.wait_for_timeout(800)  # let colour and reveal transitions finish
            rows = page.evaluate(CONTRAST_JS)
            for r in rows:
                r["lang"] = lang
            contrast += rows
            low += [c for c in rows if not c.get("missing") and c["ratio"] < c["need"]]
        page.get_by_test_id("lang-en").click()
        missing = [c["sel"] for c in contrast if c.get("missing")]
        record("contrast_wcag_aa", not low and not missing, {"checked": len(contrast), "below": low, "missing": missing,
               "min": min(c["ratio"] for c in contrast if not c.get("missing"))})
        (out / "contrast.json").write_text(json.dumps(contrast, indent=2), encoding="utf-8")

        # 2. Content per acceptance criterion
        page.get_by_test_id("lang-ru").click()
        ru_nav = page.locator("#site-nav").inner_text()
        record("ac01_russian_texts", "Образование" in ru_nav and "Предметы" in ru_nav and page.locator("#subjects-title").inner_text() == "Пройденные предметы", ru_nav.replace("\n", " | "))
        page.screenshot(path=str(out / "t01-ru.png"))
        page.get_by_test_id("lang-kk").click()
        record("ac02_kk_lang_title", page.evaluate("document.documentElement.lang") == "kk" and "ҚБТУ" in page.title(), page.title())
        page.screenshot(path=str(out / "t02-kk.png"))
        # untranslated strings: in kk/ru no data-i18n node may still show its English text (except identical proper names)
        for lang in ["kk", "ru"]:
            page.get_by_test_id(f"lang-{lang}").click()
            same = page.evaluate("""(en) => [...document.querySelectorAll('[data-i18n]')]
                .filter(n => n.textContent === en[n.dataset.i18n]).map(n => n.dataset.i18n)""", dictionary["en"])
            allowed = {k for k in dictionary["en"] if dictionary["en"][k] == dictionary[lang][k]}
            record(f"no_untranslated_{lang}", set(same) <= allowed, {"same_as_en": same, "identical_by_design": sorted(allowed)})
        page.get_by_test_id("lang-en").click()
        page.locator("#site-nav a[href='#education']").click()
        page.wait_for_timeout(900)
        in_view = page.evaluate("Math.abs(document.getElementById('education').getBoundingClientRect().top) < 120")
        edu_ok = {}
        for lang in ["en", "ru", "kk"]:
            page.get_by_test_id(f"lang-{lang}").click()
            edu = page.locator("[data-section=education]").inner_text()
            d = dictionary[lang]
            edu_ok[lang] = all(d[k] in edu for k in ["education.kbtu_name", "education.kbtu_text", "education.school_name"])
        page.get_by_test_id("lang-en").click()
        record("ac04_education_link", in_view and all(edu_ok.values()), {"in_view": in_view, "kbtu+major+year+school per language": edu_ok})
        page.screenshot(path=str(out / "t04-education.png"))
        subj = {}
        for lang in ["en", "ru", "kk"]:
            page.get_by_test_id(f"lang-{lang}").click()
            items = page.eval_on_selector_all(".subject", "els => els.map(e => [e.querySelector('h3').textContent.trim(), e.querySelector('p').textContent.trim()])")
            subj[lang] = items
        record("ac05_subjects", all(len(v) == 6 and all(a and b for a, b in v) for v in subj.values()), {k: len(v) for k, v in subj.items()})
        page.get_by_test_id("lang-en").click()
        page.locator("#subjects").scroll_into_view_if_needed(); page.wait_for_timeout(900)
        page.locator("#subjects").screenshot(path=str(out / "t05-subjects.png"))
        text = page.locator("body").inner_text()
        phone = re.findall(r"\+?\d[\d\s()-]{8,}\d", text)
        hrefs = page.eval_on_selector_all("[data-section=contact] a", "els => els.map(e => e.getAttribute('href'))")
        record("ac07_contact_safe", not phone and all(h.startswith(("https://", "mailto:")) for h in hrefs), {"links": hrefs, "phone_like": phone})
        privacy = {}
        for lang, words in {"en": ["cookies", "analytics", "forms"], "ru": ["cookie", "аналитику", "формы"], "kk": ["cookie", "аналитика", "формалар"]}.items():
            page.get_by_test_id(f"lang-{lang}").click()
            t = page.locator("[data-section=privacy]").inner_text()
            privacy[lang] = all(w in t for w in words)
        cookies = page.context.cookies()
        record("ac08_privacy_statement", all(privacy.values()) and not cookies, {"statement_ok": privacy, "cookies_set": cookies})
        page.get_by_test_id("lang-en").click()
        proj = page.locator("[data-section=projects]").inner_text()
        problem_text = page.locator('[data-i18n="projects.p1_problem"]')
        has_problem = problem_text.count() == 1 and len(problem_text.inner_text().strip()) > 20
        record("ac09_project_card", "My role" in proj and "idea and the design" in proj and has_problem,
               {"has_role": "My role" in proj, "states_problem": has_problem, "text": proj.replace("\n", " | ")})

        # 3. Keyboard navigation
        page.goto(url, wait_until="networkidle")
        page.keyboard.press("Tab")
        page.wait_for_timeout(400)  # skip link slides in (0.2 s transition)
        skip = page.evaluate("[document.activeElement.className, document.activeElement.getBoundingClientRect().top]")
        page.screenshot(path=str(out / "t12-skip-link.png"))
        page.keyboard.press("Enter")
        main_focused = page.evaluate("document.activeElement.id === 'main'")
        page.goto(url, wait_until="networkidle")
        order = []
        for _ in range(14):
            page.keyboard.press("Tab")
            order.append(page.evaluate("(e => (e.dataset.testid || e.getAttribute('href') || e.className || e.tagName))(document.activeElement)"))
        outline = page.evaluate("getComputedStyle(document.activeElement).outlineStyle")
        page.screenshot(path=str(out / "t12-focus-visible.png"))
        record("keyboard_desktop", skip[0] == "skip-link" and skip[1] >= 0 and main_focused and "lang-kk" in order and outline != "none",
               {"first_tab": skip, "skip_to_main": main_focused, "tab_order": order, "focus_outline": outline})
        mob = br.new_page(viewport={"width": 375, "height": 780})
        mob.goto(url, wait_until="networkidle")
        menu = mob.get_by_test_id("menu")
        menu.focus(); mob.keyboard.press("Enter")
        opened = menu.get_attribute("aria-expanded")
        mob.keyboard.press("Escape")
        record("keyboard_menu_escape", opened == "true" and menu.get_attribute("aria-expanded") == "false" and mob.evaluate("document.activeElement.dataset.testid") == "menu",
               {"opened": opened, "after_escape": menu.get_attribute("aria-expanded")})

        # 4. Other widths
        widths = {}
        for w in [320, 768, 1024, 1920]:
            pg = br.new_page(viewport={"width": w, "height": 900})
            pg.goto(url, wait_until="networkidle")
            for lang in ["kk", "ru", "en"]:
                pg.get_by_test_id(f"lang-{lang}").click()
                sw, cw = pg.evaluate("[document.documentElement.scrollWidth, document.documentElement.clientWidth]")
                widths[f"{w}-{lang}"] = sw <= cw
            if w == 768:
                pg.screenshot(path=str(out / "t22-tablet-768.png"))
            pg.close()
        record("no_overflow_other_widths", all(widths.values()), widths)

        # 5. Reduced motion
        ctx = br.new_context(reduced_motion="reduce", viewport={"width": 1366, "height": 860})
        rm = ctx.new_page(); rm.goto(url, wait_until="networkidle")
        st = rm.evaluate("[document.documentElement.classList.contains('reveal-ready'), getComputedStyle(document.querySelector('.reveal')).opacity, getComputedStyle(document.documentElement).scrollBehavior]")
        record("reduced_motion", st[0] is False and st[1] == "1" and st[2] == "auto", {"reveal_ready": st[0], "opacity": st[1], "scroll_behavior": st[2]})
        ctx.close()

        # 6. Graceful failure: JavaScript disabled
        ctx = br.new_context(java_script_enabled=False, viewport={"width": 1366, "height": 860})
        nj = ctx.new_page(); nj.goto(url)
        record("no_js_fallback", nj.locator("[data-section]").count() == 8 and "Completed subjects" in nj.locator("body").inner_text() and nj.locator(".reveal").first.is_visible(),
               "English content visible without JavaScript")
        nj.screenshot(path=str(out / "t14-no-js.png"))
        ctx.close()

        # 7. Graceful failure: storage blocked
        ctx = br.new_context(viewport={"width": 1366, "height": 860})
        ctx.add_init_script("Object.defineProperty(window, 'localStorage', { get() { throw new Error('blocked'); } });")
        sb = ctx.new_page(); errs = []
        sb.on("pageerror", lambda e: errs.append(str(e)))
        sb.goto(url, wait_until="networkidle")
        sb.get_by_test_id("lang-kk").click()
        record("storage_blocked", sb.evaluate("document.documentElement.lang") == "kk" and not errs, {"page_errors": errs})
        ctx.close()

        # 8. 404 page
        p4 = br.new_page(viewport={"width": 375, "height": 780})
        r = p4.goto(url + "404.html", wait_until="networkidle")
        ok404 = r.status == 200 and p4.locator("h1").inner_text() == "Page not found" and p4.locator("a[href='/']").count() == 1
        sw, cw = p4.evaluate("[document.documentElement.scrollWidth, document.documentElement.clientWidth]")
        p4.screenshot(path=str(out / "t16-404.png"))
        missing = p4.goto(url + "does-not-exist", wait_until="load")
        record("page_404", ok404 and sw <= cw and missing.status == 404, {"404_page": ok404, "missing_url_status": missing.status, "note": "ErrorDocument mapping in .htaccess needs Apache — checked after deployment"})

        # 9. Page weight
        wp = br.new_page(); sizes = []
        wp.on("response", lambda resp: sizes.append((resp.url, len(resp.body()))))
        wp.goto(url, wait_until="networkidle")
        wp.evaluate(LOAD_ALL_IMAGES_JS)
        wp.wait_for_timeout(500)
        total = sum(s for _, s in sizes)
        record("page_weight", total < 1_500_000, {"bytes": total, "requests": len(sizes)})
        br.close()

    if httpd:
        httpd.shutdown()
    (out / "quality-results.json").write_text(json.dumps(RESULTS, indent=2, ensure_ascii=False), encoding="utf-8")
    passed = sum(r["pass"] for r in RESULTS.values())
    print(f"\n{passed}/{len(RESULTS)} quality checks passed")
    return 0 if passed == len(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())
