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
     collapses below 1180 px, brand and nav labels no longer wrap.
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

## E10 — Content, privacy and design documentation (T2 / T3)

- **Date:** 2026-11-29
- **Stage:** Documentation / design
- **Prompt:** "продолжай рик сделай все в лучшем виде" (continue and do
  everything to the highest standard).
- **Assistant action:** wrote `docs/02_Content_Privacy_Ethics.md` (content
  inventory for three languages, asset licences, public/private/omitted
  classification, 12 privacy risks) and `docs/03_Design.md` (sitemap,
  desktop/mobile wireframes, language-switch sequence diagram, component
  diagram, architecture, storage model, five design decisions with
  trade-offs, reuse table).
- **Problem found:** the assistant cannot know the provenance of an asset by
  looking at it. Instead of guessing, every asset was traced to a file in the
  repository and to a licence (OFL for fonts, MIT for everything created
  here); anything that could not be traced was not claimed.
- **Verification:** every diagram was rendered from the Mermaid source; every
  file path mentioned in the documents exists in the repository; the
  inventory was cross-checked against `content/content.json`.

## E11 — Lighthouse audit and the defects it produced

- **Date:** 2026-11-29
- **Stage:** Testing / debugging
- **Prompt:** continuation — run the accessibility and SEO audit and fix what
  it finds.
- **Assistant action:** ran Lighthouse on all 15 content pages.
- **Findings and fixes:**
  1. `label-content-name-mismatch` — the brand link had
     `aria-label="Name — Home"` while its visible text was different. The
     attribute was removed and the "— Home" part became visually hidden text.
  2. `heading-order` — Home cards and Education timeline items were `h3`
     directly after the `h1`. They are `h2` now; styling is class-based, so
     nothing moved visually.
  3. `color-contrast` — the contact labels used `#7d7588` on `#15121b`
     (4.2:1). The `--text-dim` token was raised to `#948ca3` (5.77:1 on
     surfaces, 6.15:1 on the page background).
- **Problem found in the verification itself:** the first re-run still
  reported the old failures because the browser served the previous
  stylesheet and HTML from its cache. A second origin (`localhost` instead of
  `127.0.0.1`) produced the true result. Lesson recorded: after a CSS change,
  never trust a cached audit.
- **Result:** accessibility, best practices and SEO = 1.00 on all 15 pages.

## E12 — Font instance bug (faux bold)

- **Date:** 2026-11-29
- **Stage:** Refactoring / quality
- **Prompt:** continuation — check the self-hosted fonts.
- **Assistant action:** compared the MD5 hashes of the twelve woff2 files.
  `inter-400-*`, `inter-500-*` and `inter-600-*` were byte-identical, because
  Google Fonts answers a multi-weight request with one variable file.
  `fetch_fonts.py` now requests each weight separately, which returns a real
  static instance per weight.
- **Verification:** all twelve hashes differ; `document.fonts.check('400 16px
  Inter')` and `document.fonts.check('600 16px Inter')` are both true; 12
  faces load with no console errors; the total font payload is 174 KB for all
  subsets.
- **Note:** the browser now downloads only the subsets a page needs (an English
  page loads the latin files plus the Cyrillic ones used by the "НН" monogram).

## E13 — Navigation with JavaScript disabled

- **Date:** 2026-11-29
- **Stage:** Testing / progressive enhancement
- **Prompt:** continuation — write the test plan and execute it.
- **Problem found:** while writing the "JavaScript disabled" test case, the
  assistant realised the claim was false: below 1181 px the navigation was
  hidden with `display: none` and only the JS toggle could reveal it. A visitor
  with JS disabled had no navigation on a phone.
- **Fix:** an inline script adds a `js` class to `<html>` before the stylesheet
  loads; the drawer rules are scoped to `.js`, and without it the navigation
  renders as a normal list. Three lines of CSS, no extra request.
- **Verification:** at 360, 768 and 1280 px the navigation is visible without
  the class (320 px tall list at 360 px), the toggle is hidden, and there is no
  horizontal overflow; with the class the drawer behaves exactly as before
  (`aria-expanded`, Escape, focus return).

## E14 — Placeholder URL caught by the link checker

- **Date:** 2026-11-29
- **Stage:** Review / privacy
- **Assistant action:** added the public repository to the Person structured
  data (`sameAs`). The value in `content.json` was still
  `TODO: add repository URL`, which `check_links.py` immediately reported as a
  visible TODO on the three home pages.
- **Fix:** the real URL `https://github.com/nurtugannursitov-sudo/NNA1` was
  written into `content.json`; the build was repeated and the checker passed.
- **Why it matters:** the placeholder would have shipped inside the JSON-LD
  block, where it is invisible on screen but visible to search engines.

## E15 — Intermediate-width overflow found in the final audit

- **Date:** 2026-11-29
- **Stage:** Testing / debugging
- **Assistant action:** re-ran the full page audit after the CSS changes and
  noticed that the Russian pages reported `scrollWidth > innerWidth` at the
  browser's current width (1108 px).
- **Root cause:** the desktop navigation needs about 1167 px for the Russian
  labels ("Образование", "Портфолио", "Контакты") plus the brand and the
  language switcher, but the drawer only started below 1024 px. The 1025–1167
  px range therefore overflowed by up to 35 px — a range that the earlier
  360/768/1280 matrix never touched.
- **Fix:** the collapse breakpoint was raised to 1180 px in `style.css` and in
  the `resize` handler of `main.js`.
- **Verification:** re-measured at 360, 768, 1025, 1108, 1180, 1181, 1280 and
  1440 px on the Russian pages: no horizontal overflow; the drawer appears up
  to 1180 px and the inline navigation from 1181 px. The same measurements
  were repeated for Kazakh and English.
- **Lesson:** testing only the three "official" widths hid a defect. The
  breakpoint itself has to be probed from both sides.

## E16 — Deployment to InfinityFree and live verification

- **Date:** 2026-11-29
- **Stage:** Launch (T8)
- **User prompt (verbatim):** a screenshot of the InfinityFree file manager with
  `htdocs` containing a `public` folder, `index2.html` and the hosting
  placeholder file, plus the question "что делать дальше?"
- **Assistant action:** identified that the whole `public` folder had been
  uploaded instead of its contents, and gave the exact sequence: delete
  `index2.html` and the placeholder, open `public`, select all, **Move** to
  `/htdocs`, delete the empty folder, then activate SSL. After the move the
  assistant opened the live site in a real browser and ran the post-deployment
  checks.
- **Problems found on the live server:**
  1. the site root returned the hosting "Your domain is ready!" page until the
     files were moved up one level — the screenshot the user sent afterwards
     was a cached copy of that page;
  2. InfinityFree answers non-browser clients with a JavaScript challenge
     (`/aes.js`), so `Invoke-WebRequest` returned the challenge instead of the
     HTML — automated checks must run in a browser;
  3. `http://` still answers 200 without a redirect to `https://`.
- **Verification:** all 15 pages opened over HTTPS with the correct `lang`,
  unique titles, one `h1`, 12 font faces loaded, no broken images and 0 console
  errors; the custom 404, `sitemap.xml` and `robots.txt` were served; the root
  redirected to the browser language (`/ru/index.html`); switching from
  `/ru/education.html` to `ENG` opened `/en/education.html` with
  `lang="en"` and stored the choice.
- **Open items:** the HTTP→HTTPS redirect (hosting setting or an `.htaccess`
  rule, documented in `docs/06_Launch.md` §7) and the manual test with a second
  person.

---

## E17 — Removing the flash of the language chooser

- **Date:** 2026-11-30
- **Stage:** Debugging / UX fix
- **User prompt (verbatim):** "почему когда я захожу на сайт у меня на секунду
  выскакивает страница выбора языка но потом оно исчезает и язык выберается
  автоматический"
- **Root cause:** the gateway redirect lived in `main.js`, which is loaded with
  `defer`. The browser therefore painted the chooser first and only then ran
  the script that read `localStorage` / `navigator.language` and called
  `location.replace`. The delay was short but visible on a slow connection.
- **Fix:** the redirect moved to a small inline script in the gateway's
  `<head>`; it runs before the body is parsed, and it adds a `redirecting`
  class that keeps the card hidden in case the navigation is delayed. The
  duplicated logic was removed from `main.js` (and the now-unused
  `readPreference` helper with it).
- **Verification:** with `tsis.lang=kz` the root lands on `/kz/index.html`;
  `/?choose=1` still shows the chooser with the card visible; a browser without
  a stored choice and with an unrelated language keeps the chooser instead of
  redirecting to a random language.
- **Note:** the change must be re-uploaded to the host (`index.html`,
  `assets/js/main.js`, `assets/css/style.css`).

---

## E18 — Requirement-by-requirement audit before submission

- **Date:** 2026-11-30
- **Stage:** Review / compliance
- **User prompt (verbatim):** "давай пройдемся по требованиям к тсис и что мы
  сделали и я проверил сайт исправно работает на телефоне"
- **Assistant action:** walked through the 54-slide brief and the four submission
  items, compared every bullet with the repository, and produced
  `docs/08_Compliance_Matrix.md` (requirement → evidence → status). The audit
  found four things that the documents overstated or did not yet contain:
  1. `docs/04_Test_Plan.md` §7 still said HTTPS was "pending — no hosting yet";
  2. the backlog in `docs/01_Requirements.md` still showed deployment as
     "blocked";
  3. the author's own phone check was not recorded as evidence;
  4. no screenshot files existed, although `docs/06_Launch.md` mentioned them.
- **Corrections:** the stale rows were rewritten to the real state; the phone
  check became a test case (now TC-18); the missing screenshots were captured
  and listed in `docs/evidence/`.
- **Rejected shortcut:** the suggestion to record TC-18 ("manual test with at
  least one other person") as fully PASS because the author tested the site
  himself. The assignment says **another person**, so the test is recorded as
  PARTIAL until someone else runs it.
- **Verification:** every claim in the matrix points at a file, a commit or a
  test ID; no status was inferred from a document that only promised the work.

---

## E19 — Clarifying the phone test and the checkpoints

- **Date:** 2026-11-30
- **Stage:** Review / evidence integrity
- **User prompt (verbatim):** "нет ТС 18 я проверил и все работает а о не
  проводилось я говорил про чекпойнт 1 5"
- **Correction to E18:** the author clarified two things. TC-18 was executed —
  on his own phone, and everything works. "It was not held" referred to the
  five **teacher supervision checkpoints**, not to TC-18. The separate TC-20
  entry was merged into TC-18 and the test count went back to 19.
- **What changed:** TC-18 is now one test with an explicit split: the
  real-device part PASSED (author, 30 November 2026), the "at least one other
  person" part is PARTIAL and says so in the status column. The checkpoint
  table in `docs/01_Requirements.md` §10 was filled with "not held — self-review
  instead" for #1–#5 plus what changed at each stage.
- **Rejected option:** deleting the "another person" requirement from the
  wording of TC-18 so that the row could be a clean PASS. That would turn a
  partial result into a claim the reviewer can disprove.
- **Verification:** `04_Test_Plan.md` §5/§8, `05_Traceability.md` §5,
  `06_Launch.md` §7, `08_Compliance_Matrix.md` §7/§14 and `01_Requirements.md`
  §10 all tell the same story.

---

## E20 — Assembling the single submission report

- **Date:** 2026-12-03
- **Stage:** Documentation / submission packaging
- **User prompt (verbatim):** "сделай это" — after the assistant proposed one
  consolidated `docs/00_Report.md` in submission order so the report could not
  drift from the documents.
- **What the assistant produced:** `tools/build_report.py`, which concatenates
  the seven task documents with a cover page, a contents list generated from
  the real headings, the AI-workflow summary and the launch screenshots;
  `--pdf` renders the Markdown to A4 through the local Chrome and writes
  `01_Report.pdf` (48 pages, 2.5 MB). Three Mermaid diagrams are rendered to
  PNG (`docs/evidence/diagrams/`) and the editable source stays below each
  image.
- **Problems found in the first output and corrected:**
  1. every part repeated its own `# Title` because the source heading was kept
     next to the new part heading — the first heading of each source file is
     now stripped;
  2. the cover table lost the "Student ID" row to a bad replacement — restored
     and checked against the screenshot of page 1;
  3. the sitemap diagram laid out as a 3 000 px tall strip at two different
     `graph LR` configurations and was unreadable at page width — replaced with
     a three-column `graph TD` chain, ratio 0.87, which fits one page;
  4. diagram images were printed at their intrinsic size (about 60 mm wide) —
     diagram images now take the full text width;
  5. the ten-line "Tool / Model / Period" block collapsed into one paragraph —
     explicit line breaks added.
- **Rejected option:** putting the diagrams in as PNG only. The assignment
  asks for editable diagram sources, so the Mermaid block stays under every
  rendered image.
- **Verification:** `py -3 tools/build_report.py --pdf` exits 0; the PDF was
  re-rendered page by page (cover, contents, diagrams, Part 7 tables,
  reflection, appendices, screenshots) and inspected; no placeholder text, no
  broken table, no missing image.

---

## E21 — Replacing the hero monogram with the author's photograph

- **Date:** 2026-12-06 (the photograph was sent on 4 December)
- **Stage:** Content change requested by the author
- **User prompt (verbatim):** "добавь это мое фото в сайт" and then, with a
  screenshot of the live Russian home page: "вот тут вместо нн поставь мое
  фото".
- **What the assistant produced:** the author's file was cropped to a square
  and re-encoded to 800 × 800 (`content/portrait.jpg`, 138 KB), `build.py` now
  copies it to `public/assets/img/portrait.jpg`, and the home hero shows it in
  a 360 px circle with the ember ring instead of the `НН` monogram. The
  `alt` text was added in all three languages (`portrait_alt` in
  `content.json`). The unused `avatar.svg` was deleted.
- **Problems found and corrected:**
  1. the first crop kept too much shoulder and background — the square was
     shifted and tightened (0.86 of the width, 6 % from the left);
  2. the mobile circle was 168 px at 360 px width, too small — raised to
     `min(64%, 240px)` (207 px at 360 px);
  3. a decorative `::before` glow extended outside the circle and created a
     horizontal scrollbar on phones — replaced with a `box-shadow`, which does
     not affect layout. Verified: `scrollWidth == innerWidth` at 360, 768 and
     1280 px.
- **Privacy:** the photo is the author's own studio portrait, published at his
  request; re-encoding drops EXIF (device, date, GPS). No address, document or
  third party is visible. `docs/02` §4/§6/§7 were updated.
- **Rejected option:** converting the photo to a warm duotone so it matches the
  dark theme. It would stop looking like the person; the natural colours were
  kept and the circle frame does the integration.
- **Verification:** `build.py` and `check_links.py` pass; the page was rendered
  at 1280, 768 and 360 px and inspected; the image is served from the site
  itself (no external host).
- **Deployment:** the author uploaded the changed files to `htdocs` on
  2026-12-06; the live `/ru/index.html` was fetched again and serves
  `<img class="hero-photo" src="../assets/img/portrait.jpg">`. The evidence
  screenshots in `docs/evidence/` were re-captured from the updated site.

---

## Review decisions (Task 7)

| # | Suggestion | Decision | Reason / evidence |
|---|---|---|---|
| 1 | Generate the site from one JSON content file instead of three hand-written trees | **Accepted** | Guarantees structural parity; verified by the build producing 15 pages with identical key sets |
| 2 | Self-host the fonts instead of using the Google Fonts CDN | **Accepted** | Keeps the "no third-party requests" promise; verified with the network panel (1 host) |
| 3 | Delete the invented course list and achievements instead of keeping them as drafts | **Accepted** | The author confirmed he does not want them; publishing them would be a false claim (E09) |
| 4 | Keep the `aria-label` on the brand link and ignore Lighthouse | **Rejected** | The visible text was not part of the accessible name; the label was removed and the text made explicit instead (E11) |
| 5 | Switch languages with a cookie and a single page tree | **Rejected** | Breaks shareable URLs and `hreflang`; the path-based trees were kept (D-02) |
| 6 | Use Bootstrap for speed | **Rejected** | 30–300 KB and a toolchain for five simple pages; plain CSS with tokens was enough (D-04) |
| 7 | Claim in the README that the site was already deployed | **Corrected** | At that moment no hosting account existed; the claim became a "to be filled after launch" line and was replaced by the real URL only after the 29 November deployment (E06, E16) |
| 8 | Keep the three identical Inter files and rely on synthetic bold | **Corrected** | Faux bold is a visible quality defect; each weight is now downloaded separately (E12) |
| 9 | Generate `01_Report.pdf` from the Markdown sources with one script instead of assembling it by hand | **Accepted** | One command produces the report, so it cannot diverge from `docs/`; verified by rebuilding it after every documentation change (E20) |
| 10 | Draw the sitemap as a `graph LR` with language subgraphs | **Rejected** | The renderer produced a 3 000–6 800 px vertical strip that is unreadable on A4; a three-column `graph TD` chain fits one page (E20) |
| 11 | Print the diagrams at their intrinsic pixel size | **Corrected** | They came out about 60 mm wide and the labels were illegible; diagram images now span the text column (E20) |
| 12 | Replace the `НН` hero monogram with the author's photograph | **Accepted** | The author asked for it and supplied the file; a real face supports the "professional identity" goal of the site (E21) |
| 13 | Warm duotone filter on the portrait to match the dark theme | **Rejected** | It would stop looking like the person; natural colours with a circle frame were enough (E21) |

---

## E22 — Exporting the AI evidence and checking the live deployment

- **Date:** 2026-12-06
- **Stage:** T7 evidence export, T8 launch verification
- **User prompt (verbatim):** "все я загрузил"
- **What the assistant produced:** `tools/build_ai_evidence.py`, which reads
  the OpenCode session database read-only, takes ten prompts with the
  assistant's text answers, redacts the phone number and writes
  `docs/ai/03_AI_Evidence.md` plus `03_AI_Evidence.pdf` (12 pages). The same
  turn confirmed on the live site that the portrait is being served
  (`<img class="hero-photo" src="../assets/img/portrait.jpg">`), re-captured
  the seven launch screenshots, and added the HTTP→HTTPS rule to
  `public/.htaccess`.
- **Problems found and corrected:**
  1. the evidence PDF was first rendered without writing the HTML file, so
     Chrome reported `ERR_FILE_NOT_FOUND` — the call was reordered and the
     build now fails loudly instead of writing an empty PDF;
  2. the screenshot pass initially used a cross-site iframe of the live site;
     the host's anti-bot challenge left the frames blank, so the phone evidence
     is rendered from the identical local build through the existing harness;
  3. a raw-socket check showed `http://` still answers `200` with the
     anti-bot page, i.e. no server-side redirect — recorded instead of assumed
     fixed.
- **Verification:** `build.py` (17 pages) and `check_links.py` (0 broken
  references) pass; the evidence PDF has 12 pages and no phone number; the
  report was rebuilt (50 pages); all three languages show the portrait at 360,
  768 and 1280 px with `scrollWidth == innerWidth`.
- **Rejected option:** writing the evidence PDF by hand from the log
  summaries. The assignment asks for full answers, and a generated export
  cannot drift from the database or be accused of paraphrasing.

---

## E23 — Publishing the source to its own GitHub repository

- **Date:** 2026-12-06
- **Stage:** T4/T8 source delivery
- **User prompt (verbatim):** the link `https://github.com/nurtugannursitov-sudo/tsis01-site`
  in answer to "как сдаём исходники?" and the choice "Новый репозиторий под сайт"
- **What the assistant produced:** checked that the repository named in the
  report, `NNA1`, is a different coursework repository with no site code and
  that the local Git had no remote, created the remote `origin`, rewrote the
  author e-mail in all 22 commits to the GitHub noreply address (the push was
  rejected with `GH007: Your push would publish a private email address`),
  re-created the annotated `v1.0` tag with the same identity and pushed
  `master` to `main` with the tag.
- **Problems found and corrected:**
  1. the report claimed `NNA1` as the site's repository — false, corrected in
     the cover, `docs/06`, `docs/07`, `docs/08`, `04_Demo.txt` and the
     JSON-LD `sameAs` in `content/content.json`;
  2. rewriting the author e-mail changed every hash, so the ids quoted in the
     earlier documents were remapped (table below);
  3. the first tag push was rejected for the same privacy rule — the tag
     object carries its own tagger identity, so it had to be re-created.
- **Hash mapping after the rewrite:** `252448f` → `0d55bec` (release),
  `e1ffb2f` → `c78a7ee` (portrait), `003d929` → `160d5f3`, `3c5a7d8` → `7eb87c9`,
  `e234201` → `c32107c`, `b61f49c` → `9689538`.
- **Verification:** `git ls-remote origin` lists `refs/heads/main` and
  `refs/tags/v1.0`; `build.py`, `check_links.py` and both PDF builds pass after
  the link changes.
- **Rejected option:** pushing the site into `NNA1` (force-push over the other
  course's history, or a loose subfolder). A separate repository keeps the
  history and the tag meaningful.

---

## E24 — Closing TC-18 with a second person's confirmation

- **Date:** 2026-12-06
- **Stage:** T6 manual testing
- **User prompt (verbatim):** "я сказал другу проверить сайт и он сказал что
  все работает"
- **What the assistant produced:** updated TC-18 in `docs/04_Test_Plan.md`
  from PARTIAL to PASS with a precise record — the author's own phone pass plus
  a friend's pass on the live site, explicitly marked as an informal
  confirmation; the test summary changed from 17 PASS / 2 PARTIAL to 18 PASS /
  1 PARTIAL (the remaining one is TC-17, Firefox and Safari); the same change
  was applied to the requirements backlog, the traceability counts, the
  compliance matrix, the launch limitations, the checklist and `04_Demo.txt`.
- **What was deliberately not done:** ticking the five scripted tasks (find
  education, switch language, open a project, contact, read privacy) as if the
  friend had performed them. Nobody recorded those steps, so the report says
  what actually happened.
- **Verification:** `build.py`, `check_links.py` and `build_report.py --pdf`
  pass; the report was rebuilt and the test table shows 18 PASS / 1 PARTIAL.

---

## Pending exchanges (to be added)

- Manual test with a second person (assignment T6) — requires a human.
- Firefox / Safari smoke test — not installed on this machine.
- HTTP→HTTPS redirect confirmation after the hosting setting is enabled.