"""Build submission/01_Report.pdf and submission/03_AI_Evidence.pdf from the
Markdown and CSV sources in docs/ and ai/ (the sources stay the single truth).

Usage: python3 docs/tools/build_pdfs.py
Needs: python-markdown, Playwright + Chromium (same as the test scripts).
"""
import base64
import csv
import html
import re
import subprocess
from pathlib import Path

import markdown
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
OUT = ROOT / "submission"
REPO = "https://github.com/serikkulinkar07-png/tsis01-24B032025"
SITE = "https://inkar-serikkul.freepage.cc/"

CSS = """
@page { size: A4; margin: 18mm 16mm 18mm 16mm; }
body { font-family: 'DejaVu Sans', sans-serif; font-size: 9.6pt; line-height: 1.45; color: #1d1d27; }
h1 { font-size: 19pt; color: #3b1d8f; border-bottom: 2px solid #7c3aed; padding-bottom: 4px; margin-top: 0; }
h2 { font-size: 13pt; color: #3b1d8f; margin-top: 18px; }
h3 { font-size: 11pt; margin-top: 14px; }
.chapter { page-break-before: always; }
table { border-collapse: collapse; width: 100%; margin: 8px 0 12px; font-size: 8pt; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th, td { border: 1px solid #c9c6d8; padding: 3px 5px; vertical-align: top; text-align: left; overflow-wrap: break-word; hyphens: manual; }
td:first-child, th:first-child { min-width: 3.6em; }
td code { overflow-wrap: anywhere; }
th { background: #efeaff; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 8pt; background: #f3f1f8; padding: 0 2px; overflow-wrap: anywhere; }
pre { background: #f6f5fa; border: 1px solid #dddae8; padding: 7px; white-space: pre-wrap; overflow-wrap: anywhere; font-size: 7.6pt; line-height: 1.35; }
pre code { background: none; padding: 0; font-size: 7.6pt; }
blockquote { margin: 6px 0; padding: 2px 10px; border-left: 3px solid #a78bfa; color: #2b2b38; background: #faf9fd; }
a { color: #4c1d95; text-decoration: none; }
figure { margin: 10px 0; text-align: center; page-break-inside: avoid; }
figure img { max-width: 100%; max-height: 120mm; border: 1px solid #ddd; }
figcaption { font-size: 8pt; color: #555; margin-top: 3px; }
.cover { height: 250mm; display: flex; flex-direction: column; justify-content: center; }
.cover h1 { font-size: 26pt; border: none; }
.cover .sub { font-size: 13pt; color: #444; margin-bottom: 18px; }
.cover table { width: auto; font-size: 10pt; }
.toc li { margin: 2px 0; }
.meta td:first-child { width: 22%; font-weight: bold; }
.grid { display: flex; flex-wrap: wrap; gap: 8px; }
.grid figure { width: 48%; margin: 4px 0; }
.grid figure img { max-height: 95mm; }
"""


def img_tag(path: Path, caption: str = "") -> str:
    data = base64.b64encode(path.read_bytes()).decode()
    mime = "image/svg+xml" if path.suffix == ".svg" else "image/png"
    cap = f"<figcaption>{html.escape(caption)}</figcaption>" if caption else ""
    return f'<figure><img src="data:{mime};base64,{data}" alt="{html.escape(caption or path.name)}">{cap}</figure>'


def md_to_html(text: str, base: Path) -> str:
    """Convert Markdown; turn relative links into repository URLs."""
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])

    def fix(m):
        href = m.group(1)
        if re.match(r"^(https?:|mailto:|#)", href):
            return m.group(0)
        target = (base / href).resolve()
        try:
            rel = target.relative_to(ROOT).as_posix()
        except ValueError:
            return m.group(0)
        return f'href="{REPO}/blob/main/{rel}"'

    return re.sub(r'href="([^"]+)"', fix, body)


def split_front_matter(text: str):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}, text
    meta = dict(line.split(":", 1) for line in m.group(1).splitlines() if ":" in line)
    return {k.strip(): v.strip() for k, v in meta.items()}, text[m.end():]


def csv_table(path: Path, columns=None) -> str:
    rows = list(csv.DictReader(path.open(encoding="utf-8")))
    cols = columns or list(rows[0].keys())
    head = "".join(f"<th>{html.escape(c)}</th>" for c in cols)
    body = "".join(
        "<tr>" + "".join(f"<td>{html.escape(r.get(c, '') or '')}</td>" for c in cols) + "</tr>" for r in rows
    )
    return f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"


def traceability() -> str:
    reqs = list(csv.DictReader((DOCS / "requirements.csv").open(encoding="utf-8")))
    tests = list(csv.DictReader((DOCS / "tests.csv").open(encoding="utf-8")))
    rows = []
    for r in reqs:
        if r["type"] != "AC":
            continue
        t = [f"{x['test_id']} ({x['result']})" for x in tests if r["id"] in [a.strip() for a in x["ac_id"].split(";")]]
        rows.append((r["id"], r["parent"], r["text"], ", ".join(t) or "—"))
    head = "<tr><th>Acceptance criterion</th><th>User story</th><th>Criterion</th><th>Tests (result)</th></tr>"
    body = "".join("<tr>" + "".join(f"<td>{html.escape(c)}</td>" for c in row) + "</tr>" for row in rows)
    return f"<table>{head}{body}</table>"


def git(*args) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def render(html_body: str, out: Path, title: str):
    doc = f"<!doctype html><html lang='en'><head><meta charset='utf-8'><title>{html.escape(title)}</title><style>{CSS}</style></head><body>{html_body}</body></html>"
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page()
        page.set_content(doc, wait_until="load")
        page.pdf(
            path=str(out), format="A4", print_background=True, display_header_footer=True,
            header_template="<span></span>",
            footer_template=(
                "<div style='font-size:7pt;width:100%;text-align:center;color:#888;font-family:DejaVu Sans'>"
                f"{html.escape(title)} · Inkar Serikkul · 24B032025 · <span class='pageNumber'></span>/<span class='totalPages'></span></div>"
            ),
            margin={"top": "16mm", "bottom": "16mm", "left": "15mm", "right": "15mm"},
        )
        b.close()


def cover(title: str, subtitle: str, toc: list) -> str:
    rows = [
        ("Student", "Inkar Serikkul"), ("Student ID", "24B032025"), ("Group", "Tue, 16 - 19"),
        ("Course", "Software Engineering — TSIS #01: Vibe-Coded Personal Website"),
        ("Website", SITE), ("Repository", REPO), ("AI tool", "Claude (claude.ai), model Claude Opus 5.5"),
    ]
    meta = "".join(f"<tr><td><b>{k}</b></td><td>{html.escape(v)}</td></tr>" for k, v in rows)
    items = "".join(f"<li>{html.escape(t)}</li>" for t in toc)
    return (f"<div class='cover'><h1>{html.escape(title)}</h1><div class='sub'>{html.escape(subtitle)}</div>"
            f"<table class='meta'>{meta}</table><h2>Contents</h2><ol class='toc'>{items}</ol></div>")


def chapter_from_md(path: Path, extra: str = "") -> str:
    return f"<div class='chapter'>{md_to_html(path.read_text(encoding='utf-8'), path.parent)}{extra}</div>"


def build_report():
    ev = DOCS / "evidence"
    dg = DOCS / "diagrams"
    toc = ["Requirements baseline and backlog (T1)", "Content inventory, privacy and ethics (T2)",
           "Design, architecture and diagrams (T3)", "Testing (T6)", "Agentic AI review (T7)",
           "Deployment and launch evidence (T8)", "Reflection", "Supervision checkpoints",
           "Appendix A — requirements.csv", "Appendix B — traceability", "Appendix C — tests.csv",
           "Appendix D — manual test sheet"]
    parts = [cover("TSIS #01 — Report", "Personal website in Kazakh, Russian and English", toc)]
    parts.append(chapter_from_md(DOCS / "01_requirements.md"))
    parts.append(chapter_from_md(DOCS / "02_content_privacy.md"))
    diagrams = (
        "<h2>Diagrams</h2>"
        + img_tag(dg / "sitemap.png", "Sitemap (source: docs/diagrams/sitemap.mmd)")
        + img_tag(dg / "component.png", "Component diagram (source: docs/diagrams/component.mmd)")
        + img_tag(dg / "sequence-language.png", "Sequence diagram — language switch (source: docs/diagrams/sequence-language.mmd)")
        + "<h2>Wireframes</h2>"
        + md_to_html((dg / "wireframe-desktop.md").read_text(encoding="utf-8"), dg)
        + md_to_html((dg / "wireframe-mobile.md").read_text(encoding="utf-8"), dg)
    )
    parts.append(chapter_from_md(DOCS / "03_design.md", diagrams))
    test_figs = "<h2>Manual test evidence</h2><div class='grid'>" + img_tag(
        ev / "manual-test-tester-a.png", "Tester A — answers (10/10)") + img_tag(
        ev / "manual-test-tester-a-rating.png", "Tester A — rating") + "</div>"
    parts.append(chapter_from_md(DOCS / "04_testing.md", test_figs))
    parts.append(chapter_from_md(DOCS / "05_ai_review.md"))
    shots = [("deploy-live-kk-desktop.png", "Live, desktop, Kazakh"), ("deploy-live-ru-desktop.png", "Live, desktop, Russian"),
             ("deploy-live-en-desktop.png", "Live, desktop, English"), ("deploy-live-https-secure.png", "HTTPS: Connection is secure"),
             ("deploy-live-ru-mobile.png", "Live, phone, Russian"), ("deploy-live-ru-mobile-menu.png", "Live, phone, menu open"),
             ("deploy-live-404.png", "Custom 404 page on the host"), ("deploy-infinityfree-status-outage.png", "Hosting outage (HL-01)")]
    deploy_figs = "<h2>Launch screenshots</h2><div class='grid'>" + "".join(img_tag(ev / f, c) for f, c in shots) + "</div>"
    parts.append(chapter_from_md(DOCS / "06_deployment.md", deploy_figs))
    parts.append(chapter_from_md(DOCS / "07_reflection.md"))
    parts.append(chapter_from_md(DOCS / "08_checkpoints.md"))
    parts.append("<div class='chapter'><h1>Appendix A — requirements.csv</h1>" + csv_table(DOCS / "requirements.csv") + "</div>")
    parts.append("<div class='chapter'><h1>Appendix B — traceability (acceptance criteria → tests)</h1>"
                 "<p>Generated from <code>docs/requirements.csv</code> and <code>docs/tests.csv</code>.</p>" + traceability() + "</div>")
    parts.append("<div class='chapter'><h1>Appendix C — tests.csv</h1>" + csv_table(
        DOCS / "tests.csv", ["test_id", "ac_id", "category", "steps", "expected", "actual", "result", "date"]) + "</div>")
    parts.append(chapter_from_md(DOCS / "manual-test-sheet.md"))
    render("".join(parts), OUT / "01_Report.pdf", "TSIS #01 Report")


def build_ai_evidence():
    ex_files = sorted((ROOT / "ai").glob("exchange-*.md"))
    summary_rows = []
    chapters = []
    for f in ex_files:
        meta, body = split_front_matter(f.read_text(encoding="utf-8"))
        title = f"Exchange {int(meta.get('id', '0')):02d} — {meta.get('stage', '')}"
        m = re.search(r"## Prompt summary\n+(.*?)\n## ", body, re.S)
        summary_rows.append((f"{int(meta.get('id', '0')):02d}", meta.get("stage", ""), meta.get("date", ""),
                             (m.group(1).strip() if m else "")))
        meta_tbl = "<table class='meta'>" + "".join(
            f"<tr><td>{html.escape(k)}</td><td>{html.escape(v)}</td></tr>" for k, v in meta.items()) + \
            f"<tr><td>file</td><td>ai/{f.name}</td></tr></table>"
        chapters.append(f"<div class='chapter'><h1>{html.escape(title)}</h1>{meta_tbl}{md_to_html(body, f.parent)}</div>")
    toc = ["How the evidence was recorded", "Initial prompt and first usable output (T4)"] + \
          [f"Exchange {r[0]} — {r[1]}" for r in summary_rows] + ["Evaluation of the AI's work (agentic review decisions)"]
    intro = ("<div class='chapter'><h1>How the evidence was recorded</h1>"
             "<p>All development was done with one AI assistant, Claude (claude.ai, model Claude Opus 5.5) with access to the "
             "GitHub repository. Each meaningful step was sent as one formal prompt (“Exchange #N — stage: …”). For every exchange "
             "the exact prompt and the complete response are stored in <code>ai/exchange-NN.md</code>, together with my evaluation: "
             "which output was used, which problems were found, what was changed and how it was verified. Screenshots of each prompt "
             "and response are in <code>docs/evidence/exNN-*.png</code>. This PDF is generated from those files and says the same thing.</p>"
             "<h2>Exchanges</h2><table><tr><th>#</th><th>Stage</th><th>Date</th><th>Prompt summary</th></tr>"
             + "".join("<tr>" + "".join(f"<td>{html.escape(c)}</td>" for c in r) + "</tr>" for r in summary_rows)
             + "</table></div>")
    initial = chapter_from_md(DOCS / "evidence" / "initial_prompt_and_output.md")
    review = (DOCS / "05_ai_review.md").read_text(encoding="utf-8")
    evaluation = f"<div class='chapter'><h1>Evaluation of the AI's work</h1><p>The project-wide agentic review (exchange 08) and my decisions on every finding, from <code>docs/05_ai_review.md</code>:</p>{md_to_html(review, DOCS)}</div>"
    parts = [cover("TSIS #01 — AI Evidence", "Exact prompts, complete responses and evaluation", toc), intro, initial, *chapters, evaluation]
    render("".join(parts), OUT / "03_AI_Evidence.pdf", "TSIS #01 AI Evidence")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    build_report()
    build_ai_evidence()
    for f in ("01_Report.pdf", "03_AI_Evidence.pdf"):
        print(f, (OUT / f).stat().st_size // 1024, "KB")
