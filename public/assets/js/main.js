/* ==========================================================================
   TSIS #01 — main.js
   Progressive enhancement only: the site is fully usable without JavaScript.
   ========================================================================== */
(function () {
  "use strict";

  var STORAGE_KEY = "tsis.lang";

  /* ---------------------------------------------------------------- storage */

  function readPreference() {
    try {
      return window.localStorage.getItem(STORAGE_KEY);
    } catch (error) {
      return null;
    }
  }

  function savePreference(prefix) {
    try {
      window.localStorage.setItem(STORAGE_KEY, prefix);
    } catch (error) {
      /* private mode or blocked storage — ignore */
    }
  }

  /* ------------------------------------------------------------ mobile nav */

  function initNav() {
    var toggle = document.querySelector("[data-nav-toggle]");
    var nav = document.querySelector("[data-nav]");
    if (!toggle || !nav) {
      return;
    }

    function setOpen(open) {
      toggle.setAttribute("aria-expanded", String(open));
      nav.classList.toggle("is-open", open);
    }

    toggle.addEventListener("click", function () {
      setOpen(toggle.getAttribute("aria-expanded") !== "true");
    });

    nav.addEventListener("click", function (event) {
      if (event.target.closest("a")) {
        setOpen(false);
      }
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && nav.classList.contains("is-open")) {
        setOpen(false);
        toggle.focus();
      }
    });

    document.addEventListener("click", function (event) {
      if (!nav.classList.contains("is-open")) {
        return;
      }
      if (nav.contains(event.target) || toggle.contains(event.target)) {
        return;
      }
      setOpen(false);
    });

    window.addEventListener("resize", function () {
      if (window.innerWidth > 1180) {
        setOpen(false);
      }
    });
  }

  /* ------------------------------------------------------ language memory */

  function initLanguageMemory() {
    document.querySelectorAll("[data-lang-link]").forEach(function (link) {
      link.addEventListener("click", function () {
        savePreference(link.getAttribute("data-lang-link"));
      });
    });
  }

  /* -------------------------------------------------------- language gateway */

  function initGateway() {
    if (!document.body.hasAttribute("data-gateway")) {
      return;
    }

    // Allow "/?choose=1" to always show the language chooser.
    if (new URLSearchParams(window.location.search).has("choose")) {
      return;
    }

    var available = ["kz", "ru", "en"];
    var stored = readPreference();
    var target = null;

    if (stored && available.indexOf(stored) !== -1) {
      target = stored;
    } else {
      var browser = (navigator.language || "en").toLowerCase();
      if (browser.indexOf("kk") === 0 || browser.indexOf("kz") === 0) {
        target = "kz";
      } else if (browser.indexOf("ru") === 0) {
        target = "ru";
      }
    }

    if (target) {
      window.location.replace(target + "/index.html");
    }
  }

  /* ------------------------------------------------------------------ init */

  function init() {
    initNav();
    initLanguageMemory();
    initGateway();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
