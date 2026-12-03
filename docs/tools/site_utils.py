"""Shared helpers for the TSIS #01 check scripts (check_site.py, quality_checks.py)."""
import functools
import http.server
import json
import re
import socketserver
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src"
LANGS = ["kk", "ru", "en"]
SECTIONS = ["intro", "education", "subjects", "activities", "projects", "plans", "contact", "privacy"]


def serve_src(directory=SRC):
    """Serve a folder (default ./src) on a free local port. Returns (server, base_url); call server.shutdown()."""
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass

    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(directory)))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, f"http://127.0.0.1:{httpd.server_address[1]}/"


def load_translations():
    """Parse src/js/i18n.js into {lang: {key: text}} (the file is a JS object literal with JSON values)."""
    text = (SRC / "js" / "i18n.js").read_text(encoding="utf-8")
    body = text.split("window.TRANSLATIONS =", 1)[1].strip().rstrip(";")
    try:
        return json.loads(re.sub(r"\n  (kk|ru|en): \{", r'\n  "\1": {', body))
    except json.JSONDecodeError as err:
        raise SystemExit(
            f"src/js/i18n.js is no longer JSON-compatible ({err}). Keep the format: two-space indented "
            '`  en: {`, double-quoted keys and values, no trailing commas, no comments inside the object.'
        ) from err


# Real overflow test: works even if a stylesheet hides overflow on <body> (review finding F-02).
OVERFLOW_JS = """() => {
  const W = document.documentElement.clientWidth;
  const out = [...document.querySelectorAll('body *')].filter(e => {
    const r = e.getBoundingClientRect();
    return r.width > 0 && r.right > W + 0.5 && getComputedStyle(e).position !== 'fixed' && !e.closest('.hero');
  }).map(e => e.tagName.toLowerCase() + (e.className ? '.' + String(e.className).split(' ')[0] : ''));
  return {scrollWidth: document.documentElement.scrollWidth, bodyScroll: document.body.scrollWidth, width: W, outside: out.slice(0, 5)};
}"""


def attach_monitors(page, errors, failed, insecure):
    """Record console errors, page errors, failed requests, 4xx/5xx and http:// requests (F-13)."""
    page.on("console", lambda m: m.type == "error" and errors.append(m.text))
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("requestfailed", lambda r: failed.append(r.url))
    page.on("response", lambda r: r.status >= 400 and failed.append(f"{r.status} {r.url}"))
    page.on("request", lambda r: r.url.startswith("http://") and "127.0.0.1" not in r.url and insecure.append(r.url))


def static_asset_problems():
    """Every local src/srcset/href in the HTML and url() in the CSS must exist under src/; no http:// anywhere (F-03)."""
    problems = []
    for name in ("index.html", "404.html", "css/style.css"):
        path = SRC / name
        text = path.read_text(encoding="utf-8")
        refs = re.findall(r'(?:src|href)="([^"#][^"]*)"', text) + re.findall(r'srcset="([^"]+)"', text) + re.findall(r"url\(['\"]?([^'\")]+)", text)
        for ref in refs:
            ref = ref.split()[0]
            if ref.startswith(("https://", "mailto:", "data:")):
                continue
            if ref.startswith("http://"):
                problems.append(f"{name}: insecure {ref}")
                continue
            target = (SRC / ref.lstrip("/")) if ref.startswith("/") else (path.parent / ref)
            if not target.resolve().exists():
                problems.append(f"{name}: missing {ref}")
        if "http://" in re.sub(r'xmlns="http://www\.w3\.org/2000/svg"', "", text):
            problems.append(f"{name}: contains http://")
    return problems


LOAD_ALL_IMAGES_JS = """async () => {
  document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager');
  await Promise.all([...document.images].map(i => i.complete ? null : new Promise(r => { i.onload = i.onerror = r; })));
  return [...document.images].map(i => ({src: i.currentSrc.split('/').slice(-2).join('/'), ok: i.complete && i.naturalWidth > 0}));
}"""


def html_i18n_problems():
    """Keys used in index.html must exist in the dictionary, and the HTML default text must equal the English text (F-18)."""
    import html as htmlmod
    en = load_translations()["en"]
    text = (SRC / "index.html").read_text(encoding="utf-8")
    problems = []
    for key, inner in re.findall(r'data-i18n="([^"]+)"[^>]*>([^<]*)<', text):
        if key not in en:
            problems.append(f"missing key {key}")
        elif htmlmod.unescape(inner).strip() != en[key].strip():
            problems.append(f"HTML text differs from en for {key}")
    for attr in re.findall(r'data-i18n-attr="([^"]+)"', text):
        for pair in attr.split(";"):
            key = pair.split(":")[1]
            if key not in en:
                problems.append(f"missing attr key {key}")
    return problems
