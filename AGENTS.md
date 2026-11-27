# AGENTS.md

Instructions for AI coding agents working on this repository.

## Project

Trilingual personal website for **Nurtugan Nursetov** (KBTU, Information
Systems), built for TSIS #01 in AI-driven Software Engineering (Fall 2026).

Scope: a static, three-language personal website (Home, Education, Portfolio,
About, Contact) that can be deployed to InfinityFree and is fully usable on
desktop and mobile.

Out of scope: authentication, databases, e-commerce, analytics, user accounts,
any server-side runtime, any paid service.

## Ground rules

1. **Never invent facts about the author.** Name, school, major, plans and
   contacts come from `content/content.json`. If a fact is missing, add a
   `"draft": true` marker and report it — do not fabricate achievements,
   grades, dates or projects.
2. **Never publish** the author's phone number, home address, grades, personal
   documents or any third party's data.
3. **All three languages are equal.** Every user-visible string needs Kazakh,
   Russian and English versions with the same meaning and structure.
4. Keep the site **framework-free**: plain HTML, CSS and JavaScript.
5. No third-party requests at runtime (no CDN, no web fonts from Google, no
   analytics). Fonts and icons are self-hosted / inline SVG.

## Commands

```powershell
py -3 tools/build.py        # regenerate public/ from content/content.json
cd public; py -3 -m http.server 8123   # local preview
```

There is no package manager, no `npm install`, no test runner. Verification is
manual plus the checks listed below.

## Repository conventions

- `content/content.json` is the only place where user-facing text lives.
- `public/` is generated. Never edit it manually; edit the generator or the
  content file and rebuild.
- Page files: `index.html`, `education.html`, `portfolio.html`, `about.html`,
  `contact.html` in each of `kz/`, `ru/`, `en/`.
- Language prefixes: `kz` → `lang="kk"`, `ru` → `lang="ru"`, `en` → `lang="en"`.
- CSS: design tokens in `:root`, BEM-ish flat class names, no `!important`
  except in print/utility rules, mobile-first where practical.
- JavaScript: one IIFE in `assets/js/main.js`, progressive enhancement only —
  the site must work with JavaScript disabled.
- Commits: imperative mood, one logical change per commit, reference the task
  (`T4: add education timeline`).

## Accessibility requirements

- Semantic landmarks: `header`, `nav`, `main`, `footer`, one `h1` per page.
- Skip link, visible focus styles, keyboard-operable menu, `aria-expanded` and
  `aria-controls` on the menu toggle, `aria-current` on the active nav item.
- Colour contrast at least 4.5:1 for body text.
- `prefers-reduced-motion` respected; no motion is required to read content.

## Acceptance criteria for a change

A change is done when:

1. `py -3 tools/build.py` runs without errors.
2. The build output lists no new drafts (or the draft is intentional and
   reported).
3. All three languages show the change; no untranslated strings.
4. No console errors, no broken internal links, no missing assets.
5. Layout is checked at 360 px, 768 px and 1280 px widths.
6. Keyboard navigation and the mobile menu still work.
7. The change is described in `docs/ai/AI_LOG.md` if an AI assistant produced
   it.
