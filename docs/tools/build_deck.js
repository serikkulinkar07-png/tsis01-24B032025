// Builds submission/05_presentation.pptx from facts in docs/ (run: node docs/tools/build_deck.js)
const path = require("path");
const fs = require("fs");
const pptxgen = require("pptxgenjs");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa");
// applyTheme writes the theme colours into the .pptx; it comes from the pptx skill used to build the deck.
let applyTheme = async () => console.warn("PPTX_SKILL not set: theme colours not written");
try { ({ applyTheme } = require(process.env.PPTX_SKILL + "/scripts/apply_theme.js")); } catch (e) {}

const ROOT = path.resolve(__dirname, "../..");
const OUT = path.join(ROOT, "submission", "05_presentation.pptx");
const img = (p) => path.join(ROOT, "docs", p);

const THEME = {
  name: "TSIS Inkar Dark",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "0B0D14", lt1: "FFFFFF", dk2: "171A2B", lt2: "B9B6CC",
    accent1: "7C3AED", accent2: "2563EB", accent3: "C4B5FD",
    accent4: "34D399", accent5: "FBBF24", accent6: "F87171",
    hlink: "A78BFA", folHlink: "C4B5FD",
  },
};

async function icon(Comp, color = "#FFFFFF") {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color, size: 256 }));
  const buf = await sharp(Buffer.from(svg)).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_WIDE"; // 13.33 x 7.5
  pres.author = "Inkar Serikkul";
  pres.title = "TSIS #01 — Vibe-Coded Personal Website";
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  const C = pres.SchemeColor;

  pres.defineSlideMaster({
    title: "TITLE_DARK",
    background: { color: C.text1 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.7, y: 2.0, w: 6.6, h: 1.6, fontSize: 44, bold: true, color: C.background1, valign: "bottom", align: "left", margin: 0 }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: 0.7, y: 3.75, w: 6.6, h: 1.6, fontSize: 18, color: C.background2, valign: "top", margin: 0 }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "CONTENT_DARK",
    background: { color: C.text1 },
    margin: [0.5, 0.6, 0.6, 0.6],
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.4, w: 12.1, h: 0.9, fontSize: 34, bold: true, color: C.background1, valign: "middle", align: "left", margin: 0 }, text: "" } },
      { text: { text: "Inkar Serikkul · 24B032025 · TSIS #01", options: { x: 0.6, y: 7.0, w: 6, h: 0.3, fontSize: 10, color: C.background2, margin: 0 } } },
    ],
    slideNumber: { x: 12.2, y: 7.0, w: 0.5, h: 0.3, fontSize: 10, color: C.background2, align: "right" },
  });

  const card = (s, x, y, w, h, name) =>
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.12, fill: { color: C.text2 }, line: { color: C.text2 }, objectName: name });
  const circleIcon = async (s, Comp, x, y, color, name) => {
    s.addShape(pres.shapes.OVAL, { x, y, w: 0.62, h: 0.62, fill: { color }, line: { color }, objectName: name + " circle" });
    s.addImage({ data: await icon(Comp), x: x + 0.15, y: y + 0.15, w: 0.32, h: 0.32, altText: "", objectName: name + " icon" });
  };
  const text = (s, t, o) => s.addText(t, { isTextBox: true, margin: 0, color: C.background1, fontSize: 15, valign: "top", ...o });

  // 1 — Title
  pres.addSection({ title: "Introduction" });
  let s = pres.addSlide({ masterName: "TITLE_DARK", sectionTitle: "Introduction" });
  s.addText("Vibe-Coded Personal Website", { placeholder: "title" });
  s.addText([
    { text: "TSIS #01 · Software Engineering", options: { breakLine: true } },
    { text: "Inkar Serikkul · 24B032025 · KBTU, Information Systems", options: { breakLine: true } },
    { text: "inkar-serikkul.freepage.cc", options: { color: C.accent3, bold: true } },
  ], { placeholder: "body" });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 7.75, y: 2.2, w: 5.0, h: 2.92, rectRadius: 0.2, fill: { color: C.text2 }, line: { color: C.accent1, width: 1.5 }, objectName: "screenshot frame" });
  s.addImage({ path: img("evidence/deploy-live-en-desktop.png"), x: 7.9, y: 2.35, w: 4.7, h: 2.62, altText: "Live website in English, desktop", objectName: "site screenshot" });
  s.addNotes("Introduce the project: a one-page personal website in Kazakh, Russian and English, built with an AI coding assistant (Claude) and hosted on InfinityFree over HTTPS.");

  // 2 — At a glance
  pres.addSection({ title: "Overview" });
  s = pres.addSlide({ masterName: "CONTENT_DARK", sectionTitle: "Overview" });
  s.addText("The project at a glance", { placeholder: "title" });
  const stats = [
    ["3", "languages: kk / ru / en", C.accent1], ["8", "page sections", C.accent2], ["8", "recorded AI exchanges", C.accent1],
    ["33", "tests in tests.csv", C.accent2], ["49/49", "automated checks pass", C.accent4], ["10/10", "manual test by a friend", C.accent4],
  ];
  for (let i = 0; i < stats.length; i++) {
    const x = 0.6 + (i % 3) * 4.1, y = 1.65 + Math.floor(i / 3) * 2.55;
    card(s, x, y, 3.85, 2.25, "stat card " + (i + 1));
    text(s, stats[i][0], { x: x + 0.35, y: y + 0.3, w: 3.2, h: 1.0, fontSize: 54, bold: true, color: stats[i][2], fontFace: "Cambria", valign: "middle" });
    text(s, stats[i][1], { x: x + 0.35, y: y + 1.4, w: 3.2, h: 0.5, fontSize: 16, color: C.background2 });
  }
  s.addNotes("Key numbers. 49/49 is check_site.py, plus 21/21 quality checks. Tests and results are in docs/tests.csv.");

  // 3 — Development history (timeline)
  s = pres.addSlide({ masterName: "CONTENT_DARK", sectionTitle: "Overview" });
  s.addText("Development history", { placeholder: "title" });
  const steps = [
    ["2–3 Dec", "Start", "Bolt free plan ran out; consultation with the teacher; switched to Claude"],
    ["4 Dec", "Plan & design", "Ex 01–02: requirements, privacy, design, diagrams"],
    ["4 Dec", "Build", "Ex 03: first version of the site in 3 languages"],
    ["4 Dec", "Test & fix", "Ex 04–06: tests, defects, photo gallery"],
    ["4–5 Dec", "Refactor & review", "Ex 07–08: clean-up, independent AI review"],
    ["5 Dec", "Launch", "Manual test, upload to InfinityFree, HTTPS checks"],
  ];
  s.addShape(pres.shapes.LINE, { x: 0.95, y: 2.35, w: 11.45, h: 0, line: { color: C.accent1, width: 2 }, objectName: "timeline line" });
  for (let i = 0; i < steps.length; i++) {
    const x = 0.6 + i * 2.05;
    s.addShape(pres.shapes.OVAL, { x: x + 0.2, y: 2.1, w: 0.5, h: 0.5, fill: { color: i === 5 ? C.accent4 : C.accent1 }, line: { color: C.text1, width: 2 }, objectName: "step dot " + (i + 1) });
    text(s, String(i + 1), { x: x + 0.2, y: 2.1, w: 0.5, h: 0.5, fontSize: 14, bold: true, align: "center", valign: "middle" });
    text(s, steps[i][0], { x, y: 1.55, w: 1.9, h: 0.4, fontSize: 13, color: C.accent3, bold: true });
    card(s, x, 2.95, 1.9, 2.75, "step card " + (i + 1));
    text(s, steps[i][1], { x: x + 0.15, y: 3.1, w: 1.6, h: 0.75, fontSize: 16, bold: true });
    text(s, steps[i][2], { x: x + 0.15, y: 3.9, w: 1.6, h: 2.5, fontSize: 14, color: C.background2 });
  }
  s.addNotes("Each step was one formal prompt (Exchange #N) with the exact prompt and complete response saved in ai/exchange-NN.md.");

  // 4 — Key features
  pres.addSection({ title: "Product" });
  s = pres.addSlide({ masterName: "CONTENT_DARK", sectionTitle: "Product" });
  s.addText("Key features", { placeholder: "title" });
  const feats = [
    [fa.FaLanguage, "Three languages", "KK / RU / EN buttons always in the header; <html lang> and title change; the choice is remembered", C.accent1],
    [fa.FaMobileAlt, "Responsive", "Menu button below 1200 px; no horizontal scroll at 375 px; checked on a real phone", C.accent2],
    [fa.FaUniversalAccess, "Accessible", "Skip link, keyboard menu, visible focus, WCAG AA contrast, reduced motion", C.accent1],
    [fa.FaShieldAlt, "Private & secure", "HTTPS, strict CSP, no cookies or trackers from the site, no phone, address or grades", C.accent2],
  ];
  for (let i = 0; i < feats.length; i++) {
    const x = 0.6 + (i % 2) * 6.15, y = 1.6 + Math.floor(i / 2) * 2.6;
    card(s, x, y, 5.9, 2.3, "feature card " + (i + 1));
    await circleIcon(s, feats[i][0], x + 0.35, y + 0.35, feats[i][3], feats[i][1]);
    text(s, feats[i][1], { x: x + 1.2, y: y + 0.4, w: 4.4, h: 0.5, fontSize: 20, bold: true });
    text(s, feats[i][2], { x: x + 1.2, y: y + 1.0, w: 4.4, h: 1.15, fontSize: 15, color: C.background2 });
  }
  s.addNotes("Sections: intro, education, subjects, activities, projects, plans, contact, privacy — all marked with data-section for the grader.");

  // 5 — Architecture
  s = pres.addSlide({ masterName: "CONTENT_DARK", sectionTitle: "Product" });
  s.addText("Simple architecture", { placeholder: "title" });
  card(s, 0.6, 1.6, 7.6, 4.9, "diagram card");
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.8, y: 2.6, w: 7.2, h: 2.9, rectRadius: 0.08, fill: { color: C.background1 }, line: { color: C.background1 }, objectName: "diagram background" });
  s.addImage({ path: img("diagrams/component.png"), x: 0.9, y: 2.7, w: 7.0, h: 2.51, altText: "Component diagram of the website", objectName: "component diagram" });
  text(s, "Component diagram (docs/diagrams/component.mmd)", { x: 0.8, y: 5.75, w: 7.2, h: 0.4, fontSize: 12, color: C.background2 });
  const arch = [
    ["Plain HTML + CSS + JS", "No framework, no build step, no backend"],
    ["One dictionary", "All texts in js/i18n.js for kk, ru and en"],
    ["src/ = htdocs", "The folder is uploaded to the host as it is"],
  ];
  for (let i = 0; i < arch.length; i++) {
    const y = 1.6 + i * 1.7;
    card(s, 8.5, y, 4.2, 1.5, "arch card " + (i + 1));
    text(s, arch[i][0], { x: 8.8, y: y + 0.2, w: 3.7, h: 0.45, fontSize: 18, bold: true, color: C.accent3 });
    text(s, arch[i][1], { x: 8.8, y: y + 0.7, w: 3.7, h: 0.65, fontSize: 15, color: C.background2 });
  }
  s.addNotes("Design decisions D-01…D-05 with trade-offs are in docs/03_design.md.");

  // 6 — Testing
  pres.addSection({ title: "Quality" });
  s = pres.addSlide({ masterName: "CONTENT_DARK", sectionTitle: "Quality" });
  s.addText("Testing and quality", { placeholder: "title" });
  const tests = [
    ["49/49", "check_site.py — markers, languages, 375 px, links, console"], ["21/21", "quality_checks.py — accessibility, contrast, keyboard"],
    ["6", "defects found and fixed (D-01 … D-06)"], ["T-33", "live site checked by hand: HTTPS, 3 languages, phone, 404"],
  ];
  for (let i = 0; i < tests.length; i++) {
    const y = 1.6 + i * 1.25;
    card(s, 0.6, y, 6.6, 1.05, "test row " + (i + 1));
    text(s, tests[i][0], { x: 0.85, y: y + 0.12, w: 1.7, h: 0.8, fontSize: 28, bold: true, color: C.accent4, fontFace: "Cambria", valign: "middle" });
    text(s, tests[i][1], { x: 2.6, y: y + 0.12, w: 4.4, h: 0.8, fontSize: 15, valign: "middle" });
  }
  card(s, 7.55, 1.6, 5.15, 4.9, "manual test card");
  await circleIcon(s, fa.FaUserCheck, 7.9, 1.95, C.accent4, "manual test");
  text(s, "Manual test with a friend", { x: 8.75, y: 2.0, w: 3.8, h: 0.5, fontSize: 20, bold: true });
  text(s, [
    { text: "10 tasks as a multiple-choice quiz; every answer found on the site", options: { bullet: true, breakLine: true } },
    { text: "Result: 10 of 10 correct, rating 5/5", options: { bullet: true, breakLine: true } },
    { text: "Friends said the site is convenient and they learned a lot about me — some did not know about my robotics", options: { bullet: true } },
  ], { x: 7.9, y: 2.85, w: 4.55, h: 3.4, fontSize: 15, color: C.background2, paraSpaceAfter: 8 });
  s.addNotes("Details: docs/04_testing.md and docs/tests.csv (T-01…T-33).");

  // 7 — AI workflow and review
  s = pres.addSlide({ masterName: "CONTENT_DARK", sectionTitle: "Quality" });
  s.addText("Working with AI", { placeholder: "title" });
  card(s, 0.6, 1.6, 6.0, 4.9, "workflow card");
  text(s, "How I worked", { x: 0.95, y: 1.85, w: 5.3, h: 0.5, fontSize: 20, bold: true, color: C.accent3 });
  text(s, [
    { text: "One formal prompt per stage (8 exchanges)", options: { bullet: true, breakLine: true } },
    { text: "Exact prompt and complete response saved in ai/", options: { bullet: true, breakLine: true } },
    { text: "Only facts I confirmed went on the site", options: { bullet: true, breakLine: true } },
    { text: "I checked the repository after every step", options: { bullet: true, breakLine: true } },
    { text: "A separate reviewer agent audited the whole project", options: { bullet: true } },
  ], { x: 0.95, y: 2.6, w: 5.4, h: 3.7, fontSize: 18, paraSpaceAfter: 14 });
  card(s, 6.9, 1.6, 5.8, 4.9, "review chart card");
  s.addChart(pres.charts.BAR, [{ name: "Decisions", labels: ["Accepted", "Corrected", "Rejected"], values: [18, 4, 3] }], {
    x: 7.1, y: 1.75, w: 5.4, h: 4.6, barDir: "bar", showTitle: true, title: "Review: 24 findings → 25 decisions",
    titleColor: "FFFFFF", titleFontSize: 16, titleFontFace: "+mn-lt",
    chartColors: ["7C3AED"], showValue: true, dataLabelPosition: "outEnd", dataLabelColor: "FFFFFF", dataLabelFontSize: 14, dataLabelFontFace: "+mn-lt",
    catAxisLabelColor: "B9B6CC", catAxisLabelFontSize: 14, catAxisLabelFontFace: "+mn-lt", catAxisOrientation: "maxMin",
    valAxisHidden: true, valGridLine: { style: "none" }, catGridLine: { style: "none" }, showLegend: false,
  });
  s.addNotes("Review table R-01…R-25 with reasons and evidence is in docs/05_ai_review.md.");

  // 8 — Challenges
  pres.addSection({ title: "Lessons" });
  s = pres.addSlide({ masterName: "CONTENT_DARK", sectionTitle: "Lessons" });
  s.addText("Challenges", { placeholder: "title" });
  const ch = [
    [fa.FaCompass, "Getting started", "The task has many parts; I spent a long time understanding what to do first", C.accent1],
    [fa.FaExclamationTriangle, "AI guessed facts", "School written as “NSPMS” instead of РФМШ; Python/C++ instead of Java and C++ — I noticed and corrected them", C.accent5],
    [fa.FaServer, "Hosting outage", "InfinityFree control panel was down; I asked the teacher and launched on 5 Dec", C.accent6],
    [fa.FaBug, "Hidden layout bugs", "Header too wide at 1081–1110 px; Tab skipped the menu links — found and fixed", C.accent2],
  ];
  for (let i = 0; i < ch.length; i++) {
    const y = 1.55 + i * 1.3;
    card(s, 0.6, y, 12.1, 1.12, "challenge " + (i + 1));
    await circleIcon(s, ch[i][0], 0.85, y + 0.25, ch[i][3], ch[i][1]);
    text(s, ch[i][1], { x: 1.75, y: y + 0.12, w: 3.1, h: 0.88, fontSize: 18, bold: true, valign: "middle" });
    text(s, ch[i][2], { x: 4.9, y: y + 0.12, w: 7.6, h: 0.88, fontSize: 15, color: C.background2, valign: "middle" });
  }
  s.addNotes("Defects D-01…D-06 in docs/04_testing.md; hosting limitations HL-01…HL-03 in docs/06_deployment.md.");

  // 9 — Launch
  s = pres.addSlide({ masterName: "CONTENT_DARK", sectionTitle: "Lessons" });
  s.addText("Live on HTTPS", { placeholder: "title" });
  s.addImage({ path: img("evidence/deploy-live-kk-desktop.png"), x: 0.6, y: 1.6, w: 6.3, h: 3.66, altText: "Live site in Kazakh on desktop", objectName: "desktop kk" });
  s.addImage({ path: img("evidence/deploy-live-ru-mobile.png"), x: 7.2, y: 1.6, w: 2.3, h: 4.98, altText: "Live site in Russian on a phone", objectName: "mobile ru" });
  s.addImage({ path: img("evidence/deploy-live-ru-mobile-menu.png"), x: 9.8, y: 1.6, w: 2.3, h: 4.98, altText: "Mobile menu open", objectName: "mobile menu" });
  card(s, 0.6, 5.5, 6.3, 1.1, "launch facts");
  text(s, [
    { text: "https://inkar-serikkul.freepage.cc", options: { bold: true, color: C.accent3, breakLine: true } },
    { text: "“Connection is secure” · custom 404 page · tested in kk, ru, en", options: { color: C.background2 } },
  ], { x: 0.85, y: 5.62, w: 5.9, h: 0.9, fontSize: 15, valign: "middle" });
  s.addNotes("Launched 5 December 2026. Screenshots and checks are in docs/06_deployment.md.");

  // 10 — Summary
  s = pres.addSlide({ masterName: "TITLE_DARK", sectionTitle: "Lessons" });
  s.addText("Summary", { placeholder: "title" });
  s.addText("A trilingual personal website, documented from requirements to launch, built with AI and checked by me at every step.", { placeholder: "body" });
  card(s, 7.75, 1.7, 5.0, 4.1, "lesson card");
  await circleIcon(s, fa.FaLightbulb, 8.1, 2.05, C.accent5, "lesson");
  text(s, "Main lesson", { x: 8.95, y: 2.12, w: 3.6, h: 0.5, fontSize: 20, bold: true });
  text(s, "Working with AI starts with understanding the task myself and giving it exact facts. Otherwise it fills the gaps with guesses.", { x: 8.1, y: 2.95, w: 4.3, h: 1.6, fontSize: 16, color: C.background2 });
  text(s, "Report: 01_Report.pdf · AI evidence: 03_AI_Evidence.pdf · Code: GitHub tsis01-24B032025", { x: 8.1, y: 4.75, w: 4.3, h: 0.8, fontSize: 12, color: C.accent3 });
  s.addNotes("Next improvement: more projects and photos from KBTU studies, and a Lighthouse check of the live site.");

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("written", OUT);
})();
