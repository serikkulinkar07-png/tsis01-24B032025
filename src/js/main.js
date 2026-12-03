/*
 * Behaviour of the personal website (design: docs/03_design.md).
 * 1. Language switching  (FR-01, FR-02, FR-03)
 * 2. Mobile menu         (FR-12, AC-06)
 * 3. Active section link (navigation feedback)
 * 4. Scroll reveal       (NFR-07, respects prefers-reduced-motion)
 */
(function () {
  "use strict";

  var SUPPORTED = ["kk", "ru", "en"];
  var DEFAULT_LANG = "en";
  var STORAGE_KEY = "lang";
  var dict = window.TRANSLATIONS || {};
  var currentLang = DEFAULT_LANG;

  /* ---------- 1. Language switching ---------- */

  // localStorage can throw (private mode, blocked storage) — never let it break the page.
  function readSavedLang() {
    try { return window.localStorage.getItem(STORAGE_KEY); } catch (e) { return null; }
  }
  function saveLang(lang) {
    try { window.localStorage.setItem(STORAGE_KEY, lang); } catch (e) { /* ignore */ }
  }

  function detectInitialLang() {
    var saved = readSavedLang();
    if (SUPPORTED.indexOf(saved) !== -1) return saved;
    var langs = navigator.languages || [navigator.language || ""];
    for (var i = 0; i < langs.length; i++) {
      var code = String(langs[i]).toLowerCase().slice(0, 2);
      if (SUPPORTED.indexOf(code) !== -1) return code;
    }
    return DEFAULT_LANG;
  }

  // Missing key in a language → fall back to English, then to the text already in the HTML.
  function t(lang, key) {
    var table = dict[lang] || {};
    if (Object.prototype.hasOwnProperty.call(table, key)) return table[key];
    var fallback = dict[DEFAULT_LANG] || {};
    return Object.prototype.hasOwnProperty.call(fallback, key) ? fallback[key] : null;
  }

  function setLanguage(lang) {
    if (SUPPORTED.indexOf(lang) === -1) lang = DEFAULT_LANG;
    currentLang = lang;

    document.documentElement.lang = lang;

    var nodes = document.querySelectorAll("[data-i18n]");
    for (var i = 0; i < nodes.length; i++) {
      var text = t(lang, nodes[i].getAttribute("data-i18n"));
      if (text !== null) nodes[i].textContent = text;
    }

    // data-i18n-attr="aria-label:nav.main;alt:intro.photo_alt"
    var attrNodes = document.querySelectorAll("[data-i18n-attr]");
    for (var j = 0; j < attrNodes.length; j++) {
      var pairs = attrNodes[j].getAttribute("data-i18n-attr").split(";");
      for (var k = 0; k < pairs.length; k++) {
        var parts = pairs[k].split(":");
        if (parts.length !== 2) continue;
        var value = t(lang, parts[1].trim());
        if (value !== null) attrNodes[j].setAttribute(parts[0].trim(), value);
      }
    }

    var title = t(lang, "meta.title");
    if (title) document.title = title;
    var desc = document.querySelector('meta[name="description"]');
    var descText = t(lang, "meta.description");
    if (desc && descText) desc.setAttribute("content", descText);

    var buttons = document.querySelectorAll("[data-lang]");
    for (var b = 0; b < buttons.length; b++) {
      buttons[b].setAttribute("aria-pressed", buttons[b].getAttribute("data-lang") === lang ? "true" : "false");
    }

    updateMenuLabel();
  }

  function initLanguage() {
    var buttons = document.querySelectorAll("[data-lang]");
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].addEventListener("click", function (event) {
        var lang = event.currentTarget.getAttribute("data-lang");
        setLanguage(lang);
        saveLang(lang); // remember only a language the visitor chose (FR-03)
      });
    }
    setLanguage(detectInitialLang());
  }

  /* ---------- 2. Mobile menu ---------- */

  var menuBtn = document.querySelector('[data-testid="menu"]');
  var nav = document.getElementById("site-nav");

  function isMenuOpen() {
    return menuBtn && menuBtn.getAttribute("aria-expanded") === "true";
  }
  function updateMenuLabel() {
    if (!menuBtn) return;
    var label = t(currentLang, isMenuOpen() ? "nav.menu_close" : "nav.menu_open");
    if (label) menuBtn.setAttribute("aria-label", label);
  }
  function setMenu(open) {
    if (!menuBtn || !nav) return;
    menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    nav.classList.toggle("is-open", open);
    updateMenuLabel();
  }

  function initMenu() {
    if (!menuBtn || !nav) return;
    menuBtn.addEventListener("click", function () {
      var open = !isMenuOpen();
      setMenu(open);
      // The nav comes before the button in the DOM, so move keyboard focus into it.
      if (open) { var first = nav.querySelector("a"); if (first) first.focus(); }
    });
    nav.addEventListener("click", function (event) {
      if (event.target.closest("a")) setMenu(false);
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && isMenuOpen()) { setMenu(false); menuBtn.focus(); }
    });
    // Close when the visitor clicks outside the menu or moves keyboard focus out of it.
    document.addEventListener("click", function (event) {
      if (isMenuOpen() && !nav.contains(event.target) && !menuBtn.contains(event.target)) setMenu(false);
    });
    function closeIfFocusLeft(event) {
      var next = event.relatedTarget;
      if (isMenuOpen() && next && !nav.contains(next) && next !== menuBtn) setMenu(false);
    }
    nav.addEventListener("focusout", closeIfFocusLeft);
    menuBtn.addEventListener("focusout", closeIfFocusLeft);
    // Close the mobile menu when the layout switches to desktop. The breakpoint
    // lives only in CSS: on desktop the menu button is hidden (display: none).
    window.addEventListener("resize", function () {
      if (isMenuOpen() && window.getComputedStyle(menuBtn).display === "none") setMenu(false);
    });
  }

  /* ---------- 3. Active section link ---------- */

  function initActiveNav() {
    if (!("IntersectionObserver" in window) || !nav) return;
    var links = nav.querySelectorAll('a[href^="#"]');
    var byId = {};
    for (var i = 0; i < links.length; i++) byId[links[i].getAttribute("href").slice(1)] = links[i];

    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        for (var id in byId) byId[id].removeAttribute("aria-current");
        var link = byId[entry.target.id];
        if (link) link.setAttribute("aria-current", "location");
      });
    }, { rootMargin: "-45% 0px -50% 0px" });

    document.querySelectorAll("main section[id]").forEach(function (s) { observer.observe(s); });
  }

  /* ---------- 4. Scroll reveal ---------- */

  function initReveal() {
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce || !("IntersectionObserver" in window)) return; // content stays visible
    var items = document.querySelectorAll(".reveal");
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    items.forEach(function (el) { observer.observe(el); });
    document.documentElement.classList.add("reveal-ready");
  }

  initLanguage();
  initMenu();
  initActiveNav();
  initReveal();
})();
