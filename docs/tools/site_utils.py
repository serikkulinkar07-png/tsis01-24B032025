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
