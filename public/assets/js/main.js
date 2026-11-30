/* ==========================================================================
   TSIS #01 — main.js
   Progressive enhancement only: the site is fully usable without JavaScript.
   ========================================================================== */
(function () {
  "use strict";

  var STORAGE_KEY = "tsis.lang";

  /* ---------------------------------------------------------------- storage */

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

  /* ------------------------------------------------------------------ init */

  function init() {
    initNav();
    initLanguageMemory();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
