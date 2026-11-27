# AI-use record — TSIS #01

Living log of every meaningful AI exchange. It feeds `03_AI_Evidence.pdf`
(submission package) and Task 7 of the assignment.

**Tool:** OpenCode (desktop coding agent)
**Model:** DeepSeek V4.1 Flash Free (as reported by the tool)
**Period:** 26 November 2026 — ongoing

Rules for this log:

- Record the **exact prompt** (or the user message that produced it) and what
  the assistant produced.
- Record what was **wrong or risky** in the output, not only the successes.
- Record how every important claim was **verified** (build output, browser
  check, manual reading).
- Keep at least 6 meaningful exchanges covering planning, implementation,
  testing, debugging, refactoring and review.

---

## E01 — Assignment analysis and project setup

- **Date:** 2026-11-26
- **Stage:** Planning / requirements input
- **User prompt (verbatim):** "вот пдф прочитай его и сохрани ведь это наша
  работа тоесть тсис" (attached: `Lesson 14[YV] - AI-driven Software
  Engineering - TSIS 01 (1).pdf`)
- **Assistant action:** read the 54-slide PDF, copied it into the project as
  `TSIS_01_Lesson14.pdf`, extracted the text to `docs/assignment_raw_text.txt`
  and wrote a structured brief in `docs/00_Assignment_Brief.md` (scope, eight
  tasks, submission package, checkpoints, definition of done, deadline).
- **Output used:** the brief and the extracted text.
- **Problem found:** the PDF is image-heavy (6 slides have no text layer), and
  the assistant cannot read PDFs directly; text had to be extracted with
  PyMuPDF first.
- **Correction:** none needed after extraction; slide text was complete for
  all requirements.
- **Verification:** compared the extracted text against the task list
  (T1–T8), the submission package (4 files) and the deadline
  (06.12.2026 23:59:59) — all present in the raw text.

## E02 — Architecture decision for three languages

- **Date:** 2026-11-26
- **Stage:** Design
- **User prompt (verbatim):** "1 Нұрсейтов Нұртуған, специальност ИС, школа
  83, Қызылорда облысы Арал ауданы, ... 2 ID:25B031441 3 ВИЗУАЛ БОЛЕЕ В
  ТЕМНОМ СТИЛЕ 4 чистый HTML + CSS + JS 5 делаем через меня (OpenCode) и
  фиксируем AI-evidence"
- **Assistant proposal:** three options were considered:
  1. one page + JavaScript translation dictionary — rejected: content is
     invisible without JS, one `<html lang>`, weak SEO;
  2. hand-written HTML duplicated per language — rejected: 15 files of
     duplicated markup, translations drift apart;
  3. content in `content/content.json` + a small Python generator producing
     plain static HTML — chosen.
- **Output used:** `content/content.json`, `tools/build.py`, `public/`.
- **Trade-off:** a build step is added to the workflow; in exchange there is a
  single source of truth, guaranteed structural parity between languages and
  real URLs (`/kz/`, `/ru/`, `/en/`) with correct `lang` attributes.
- **Verification:** the build produces 15 language pages + gateway + 404 with
  no missing keys; the deployed output is still pure HTML/CSS/JS as required.

## E03 — Trilingual content model

- **Date:** 2026-11-26
- **Stage:** Implementation
- **Prompt:** continuation of E02 (same user message).
- **Assistant output:** page copy for five pages × three languages, plus
  navigation, footer, privacy statement, page metadata and descriptions.
- **Problem found:** the user's message contains a phone number, while the
  assignment forbids publishing phone numbers. The assistant excluded it and
  reported the conflict instead of silently using it.
- **Second problem:** several facts are unknown (exact course list,
  achievements, extracurricular activities). Instead of inventing them, the
  content was marked `"draft": true` and the build prints a warning list.
- **Verification:** `py -3 tools/build.py` prints exactly two draft items per
  language; no fabricated achievements appear on the site.

## E04 — Dark visual design and responsive CSS

- **Date:** 2026-11-26
- **Stage:** Implementation
- **Prompt:** "ВИЗУАЛ БОЛЕЕ В ТЕМНОМ СТИЛЕ" + "чистый HTML + CSS + JS".
- **Assistant output:** `public/assets/css/style.css` — design tokens
  (near-black background, ember accent `#e0a86a`), serif display type
  (Cormorant Garamond) with Inter body text, sticky header, cards, timeline,
  chips, contact cards, mobile drawer, `prefers-reduced-motion` and print
  rules.
- **Problem found:** Google Fonts would add a third-party request, which
  contradicts the privacy statement. Fonts were downloaded once and
  self-hosted as woff2 (latin + cyrillic subsets only) in
  `public/assets/fonts/`.
- **Verification:** `document.fonts` reports Inter and Cormorant as `loaded`;
  the page makes no external requests.

## E05 — Visual review in a real browser (debugging)

- **Date:** 2026-11-26
- **Stage:** Testing / debugging
- **Prompt:** continuation — "продолжай" (keep going).
- **Assistant action:** opened the site in the in-app Chromium, captured
  screenshots at mobile width, checked the console, then rendered a 1280 px
  desktop view through a temporary iframe harness.
- **Defects found and fixed:**
  1. page kicker repeated the `h1` on every subpage → replaced with a
     decorative chapter number (`01`–`04`, `aria-hidden`);
  2. draft notes were rendered as visible boxes on the public pages → moved
     to HTML comments, build warning kept;
  3. the mobile menu background was 98 % opaque, so page text showed through
     → solid background;
  4. "Подробнее→" had no spacing → `margin-left` on the arrow;
  5. Russian pages used the Kazakh spelling "Нұрсейтов" → changed to
     "Нурсейтов Нуртуган";
  6. the mobile hero was too tall (large sigil) → smaller sigil and tighter
     spacing below 620 px;
  7. at ~900 px the desktop navigation wrapped onto two lines → the menu
     collapses below 1024 px, brand and nav labels no longer wrap.
- **Verification:** re-built and re-checked all 17 pages: zero console
  errors, correct titles, menu opens with `aria-expanded="true"`, language
  switcher keeps the current page. `document.fonts.check()` confirms that
  Inter and Cormorant Garamond cover Kazakh letters (cyrillic-ext subset).

## E06 — Repository documentation and agent instructions

- **Date:** 2026-11-26
- **Stage:** Review / maintainability
- **Prompt:** continuation of the same task ("фиксируем AI-evidence").
- **Assistant output:** `README.md` (build, preview, deployment, structure),
  `AGENTS.md` (scope, ground rules, conventions, acceptance criteria),
  `.gitignore`, this AI log.
- **Problem found:** the first README draft claimed the site was already
  deployed; no hosting account exists yet. The claim was removed and replaced
  with a "Live site" line that must be updated after deployment.
- **Verification:** every command in the README was executed in this session
  (`build.py`, `http.server`).

## E07 — Content structure change after author feedback

- **Date:** 2026-11-27
- **Stage:** Refactoring / content iteration
- **User prompt (verbatim):** "планы на будущее который в контактах я бы поставил
  обо мне"
- **Assistant action:** moved the "future plans" block from the Contact page to
  the About page in all three languages, replaced the third home-page card
  ("Plans") with an "About me" card, updated FR-06/FR-07 and the backlog in
  `docs/01_Requirements.md`.
- **Problem found:** the third home card linked to the page that no longer
  contains the plans; leaving it would have created a misleading navigation
  path.
- **Correction:** the card now points to About and its text mentions interests
  and plans; Contact keeps only contact channels and the privacy statement.
- **Verification:** rebuilt the site, `check_links.py` reports 0 problems, the
  Contact page contains no `plans-title` section and the About page does.

---

## E08 — Portfolio projects added from the author's GitHub repository

- **Date:** 2026-11-27
- **Stage:** Content / implementation
- **User prompt (verbatim):** "вот тебе две ссылки на мой проекты из репозиторий
  гит хаб 1 это https://github.com/nurtugannursitov-sudo/NNA1/tree/main/TSIS3
  вторая https://github.com/nurtugannursitov-sudo/NNA1/tree/main/TSIS4 они
  создавались для ендки пп2"
- **Assistant action:** first attempt returned HTTP 404 — the repository was
  private and the public profile contained only an empty `nna` repository. The
  assistant reported the problem and asked the author to make the repository
  public. After that, `TSIS3` and `TSIS4` were read through the GitHub API
  (file tree + source), and two project cards were added to the Portfolio page
  in all three languages.
- **What was read:** `main.py`, `game_objects.py`, `ui.py`, `constants.py`
  (TSIS3) and `main.py`, `entities.py`, `screens.py`, `data.py`,
  `constants.py` (TSIS4). Descriptions mention only features that exist in the
  source: traffic, obstacles, coins, nitro/shield/repair power-ups, difficulty
  levels, leaderboard, JSON storage (TSIS3); levels, obstacles, timed
  power-ups, effects, username screen, personal best, leaderboard, modular
  structure (TSIS4).
- **Problem found:** the first portfolio version used a two-column grid; with
  three projects it left a hole. Changed to the three-column grid and removed
  the now-unused `.cards-2` rule.
- **Second problem:** the link checker rejected the GitHub URLs as unexpected
  external hosts. The author's own public repository prefix was added to the
  allow-list (not a blanket "any external URL" exception).
- **Verification:** both GitHub URLs return HTTP 200; `check_links.py` reports
  0 problems; the cards render in three columns at 1280 px and one column at
  360 px.
- **Open question:** "ендки пп2" is rendered as "PP2 course project" until the
  author confirms the exact course name.

---

## E09 — Removing unverified content after author decision

- **Date:** 2026-11-27
- **Stage:** Content review
- **User prompt (verbatim):** "да я поступил 2025 а остольное не нужно"
- **Assistant action:** confirmed the 2025 start year (already shown in the
  timeline), removed the invented course list from Education and the empty
  achievements block from About in all three languages, and deleted the
  corresponding code paths and now-unused CSS (`.section-lead`, `.note`).
- **Problem found:** the course list had been written by the assistant as a
  plausible example and was never confirmed by the author. Publishing it would
  violate the "no fabricated claims" rule, so it was removed rather than left
  as a draft.
- **Effect on requirements:** FR-04 and FR-06 were narrowed; AC-06 now checks
  the major and the start year. The assignment item "completed subjects or
  selected learning portfolio" is satisfied by the Portfolio page, which
  describes three real projects.
- **Verification:** `py -3 tools/build.py` reports no remaining drafts;
  `check_links.py` passes; the Education page renders as a two-step timeline
  and the About page as interests plus plans.

---

## Pending exchanges (to be added)

- Requirements baseline review with the teacher (Checkpoint #1).
- Agentic code review against the acceptance criteria (Task 7).
- Lighthouse accessibility/SEO audit and the fixes it produces.
- Deployment to InfinityFree and post-deployment checks (Task 8).
