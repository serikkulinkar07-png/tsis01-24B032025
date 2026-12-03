#!/usr/bin/env python3
"""
Visual regression check: render two versions of src/ and compare full-page screenshots pixel by pixel.

Usage: python3 docs/tools/compare_screens.py OLD_SRC_DIR [NEW_SRC_DIR] [--out DIR]
Example (compare with an older commit):
  git archive <commit> src | tar -x -C /tmp/old && python3 docs/tools/compare_screens.py /tmp/old/src
Renders 1366 px and 375 px in EN and KK with reduced motion, waits until every image is loaded
and decoded, then reports IDENTICAL or the bounding box of differing pixels.
"""
import functools
import http.server
import socketserver
import sys
import tempfile
import threading
from pathlib import Path

from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

from site_utils import SRC

VIEWS = [(1366, "en"), (1366, "kk"), (375, "en"), (375, "kk")]


def shoot(root, out):
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(root)))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{httpd.server_address[1]}/"
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for width, lang in VIEWS:
            ctx = browser.new_context(viewport={"width": width, "height": 900}, reduced_motion="reduce")
            page = ctx.new_page()
            page.goto(url, wait_until="networkidle")
            page.get_by_test_id(f"lang-{lang}").click()
            page.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager')")
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            page.wait_for_function("[...document.images].every(i => i.complete && i.naturalWidth > 0)", timeout=15000)
            page.evaluate("Promise.all([...document.images].map(i => i.decode()))")
            page.evaluate("window.scrollTo(0, 0)")
            page.mouse.move(0, 0)
            page.wait_for_timeout(600)
            page.screenshot(path=str(Path(out) / f"{width}-{lang}.png"), full_page=True)
            ctx.close()
        browser.close()
    httpd.shutdown()


def main():
    args = sys.argv[1:]
    out = Path(tempfile.mkdtemp())
    if "--out" in args:
        i = args.index("--out"); out = Path(args[i + 1]); del args[i:i + 2]
    old = Path(args[0]); new = Path(args[1]) if len(args) > 1 else SRC
    (out / "old").mkdir(parents=True, exist_ok=True); (out / "new").mkdir(parents=True, exist_ok=True)
    shoot(old, out / "old"); shoot(new, out / "new")
    same = True
    for width, lang in VIEWS:
        a = Image.open(out / "old" / f"{width}-{lang}.png").convert("RGB")
        b = Image.open(out / "new" / f"{width}-{lang}.png").convert("RGB")
        if a.size != b.size:
            print(f"{width}-{lang}: SIZE DIFFERS {a.size} vs {b.size}"); same = False; continue
        box = ImageChops.difference(a, b).getbbox()
        print(f"{width}-{lang} {a.size}: " + ("IDENTICAL" if not box else f"differs in {box}"))
        same = same and not box
    print("screenshots in", out)
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main())
