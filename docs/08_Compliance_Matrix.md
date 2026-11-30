# Compliance matrix — TSIS #01

**Project:** Personal website (AI-driven Software Engineering, Fall 2026)
**Author:** Nurtugan Nursetov, 25B031441, KBTU, Information Systems
**Audited:** 30 November 2026 against `docs/assignment_raw_text.txt`
**Public URL:** <https://25b031441.freedev.app/> (release `v1.0`, commit `252448f`)

Statuses: **MET** — requirement satisfied and verifiable in the repository;
**PARTIAL** — the main part is done, a named sub-item is not; **OPEN** — not
done; **N/A** — the requirement does not apply and the reason is stated.

---

## 1. Assignment-wide rules (slides 7–13)

| Requirement | Status | Evidence / reason |
|---|---|---|
| Kazakh, Russian and English, fully functional on desktop and mobile | MET | Three path trees (`kz/`, `ru/`, `en/`), 15 content pages, switcher in the header of every page; TC-05 (45 width measurements), TC-18 (real phone) |
| Extra languages (Japanese, Chinese, French, Turkish, Italian) are encouraged, not required | N/A | Not implemented by choice; the content model in `content/content.json` accepts a fourth language without code changes (`docs/01_Requirements.md` A-01) |
| Native-language option for students whose language is neither Kazakh nor Russian | N/A | The author's languages are Kazakh and Russian; both are required and both are present |
| Work is individual; the author is responsible for every claim and line of code | MET | Single-author Git history; `docs/ai/AI_LOG.md` records what the assistant produced and what was verified by hand |
| Do not copy another student's site | MET | Original layout, content and CSS written for this project; no third-party templates, no CDN, no framework (`docs/03_Design.md` §7) |
| Use InfinityFree hosting and a free InfinityFree subdomain | MET | `25b031441.freedev.app` on the free plan; no custom domain |
| Do not buy any host, domain or AI subscription | MET | Free plan and free AI tier only (`docs/06_Launch.md` §5) |
| CSS frameworks are allowed | N/A | Plain CSS with design tokens was chosen instead (decision D-04, `docs/03_Design.md` §6) |
| Authentication is optional; no cosmetic login without access control | N/A | No authentication, no accounts, no private area — nothing pretends to be protected (`docs/02_Content_Privacy_Ethics.md` §6) |
| Private photos or sensitive content only behind authentication | N/A | Nothing private is published at all; the classification in `docs/02_Content_Privacy_Ethics.md` §6 marks every personal detail public or omitted |
| Animations are encouraged | MET | Hero entrance animation (`rise`, 0.7 s) and hover/focus transitions; `prefers-reduced-motion: reduce` collapses every animation and transition to ~0 ms, and no animation is needed to read the content |

---

## 2. T1 — Requirements baseline and Agile plan (slides 18–19)

| Requirement | Status | Evidence |
|---|---|---|
| Target audience, user goals, scope, constraints, risks, exclusions defined before code | MET | `docs/01_Requirements.md` §2–§5 (4 audiences, 7 constraints, 9 risks, in/out of scope) |
| ≥ 8 functional requirements | MET | 12: FR-01 … FR-12 (`docs/01_Requirements.md` §6) |
| ≥ 6 non-functional requirements, covering responsiveness, usability, accessibility, privacy, security, performance, maintainability | MET | 10: NFR-01 … NFR-10, every named area present (`docs/01_Requirements.md` §7) |
| ≥ 6 user stories with Given/When/Then acceptance criteria and stable IDs | MET | 8 stories, 16 criteria AC-01 … AC-15 (AC-07a) (`docs/01_Requirements.md` §8) |
| Small prioritised backlog | MET | 16 items with M/S/C priority and status (`docs/01_Requirements.md` §9) |
| At least two iterations | MET | Iteration 1 (foundation and content) and iteration 2 (quality, metadata, launch) in the backlog table; D-07 records the iteration-1 fixes |
| Record what changed after each supervision checkpoint | MET (adapted) | `docs/01_Requirements.md` §10: no checkpoint meeting was held, so each of #1–#5 is recorded as "not held — self-review" with what changed at that stage |

---

## 3. T2 — Content, privacy and ethics (slides 20–21)

| Requirement | Status | Evidence |
|---|---|---|
| Content inventory for all three languages | MET | `docs/02_Content_Privacy_Ethics.md` §3 (text per page per language) |
| Source and owner of every photo, icon, certificate or external item | MET | §4 assets (no photographs; inline SVG icons drawn for the project; self-hosted fonts with licences) and §5 external references |
| Every personal detail classified public / private / omitted | MET | §6 table, including the reason for each omission |
| Permission before publishing anything about another person | MET | No third-party person, photo or quote is published; stated in §6 and §7 |
| Privacy and ethical risk assessment: oversharing, copyright, false claims, bias, account security | MET | §7 (5 risks with likelihood, impact and mitigation) and §9 (bias in generated text) |
| Clear contact method without unnecessary personal data | MET | E-mail and Telegram on the Contact page in three languages; no phone number, no address (`docs/02` §8) |

---

## 4. T3 — Software design and UML (slides 22–23)

| Requirement | Status | Evidence |
|---|---|---|
| Sitemap | MET | `docs/03_Design.md` §1 (Mermaid graph + table) |
| Low-fidelity wireframes for desktop and mobile | MET | §2.1–§2.4: desktop and mobile, home and inner page, as ASCII wireframes |
| One use-case or sequence diagram in editable source | MET | §3 language-switch sequence diagram (Mermaid source, renders on GitHub) |
| One component or class diagram in editable source | MET | §4 component diagram (Mermaid source) |
| Explain architecture, page/component structure, navigation, language switching, storage | MET | §5.1–§5.6 |
| At least two design decisions with trade-offs | MET | Five: D-01 … D-05 (§6) |
| Reuse identified and licensed | MET | §7: Inter (OFL), Cormorant Garamond (OFL), no borrowed code; repository `LICENSE` |

---

## 5. T4 — Vibe-coded implementation (slides 24–25)

| Requirement | Status | Evidence |
|---|---|---|
| AI assistant generated the first version from requirements and design | MET | `docs/ai/AI_LOG.md` E01 (brief) → E02 (architecture) → E03–E04 (content model, design) |
| Exact initial prompt and the first usable output saved | PARTIAL | The prompt is verbatim in E01–E02; the outputs are summarised in the log, and the full text must be pasted into `03_AI_Evidence.pdf` (open item 3 in §8) |
| Semantic HTML, maintainable CSS, appropriate JavaScript | MET | `header/nav/main/footer`, one `h1`, landmarks; tokens in `:root`; one IIFE in `main.js`, progressive enhancement only |
| Content separate from presentation | MET | All user-facing text in `content/content.json`; `tools/build.py` renders 17 pages |
| Repository with meaningful commits | MET | Imperative, single-purpose commits in Git; release tag `v1.0` |
| `README.md` | MET | Scope, commands, structure, quality checks, live URL |
| `AGENTS.md` or equivalent instruction file | MET | `AGENTS.md`: scope, ground rules, commands, conventions, accessibility, acceptance criteria |
| Inspect generated files and dependencies | MET | No dependencies at all; Python is used only for the build; unused CSS/JS removed (D-07, E09) |
| Remove placeholder text, fabricated claims, exposed secrets, unnecessary packages | MET | Invented course list and achievements deleted (E09, D-06); no `.env`, keys or tokens; `check_links.py` fails the build on `TODO` |

---

## 6. T5 — Three-language experience (slides 26–27)

| Requirement | Status | Evidence |
|---|---|---|
| Complete KZ/RU/EN for essential content, navigation labels, buttons, page metadata | MET | `content/content.json` holds all three languages for every key; all pages are rendered from the same key set, so a missing key stops the build |
| Validation messages translated | N/A | There are no forms and no input, so there is nothing to validate (`docs/04_Test_Plan.md` §7) |
| Language switch from every main page without losing the page | MET | Header switcher on all 15 pages; TC-04 (`/ru/about.html` → `/en/about.html`) |
| Consistent structure and terminology across translations | MET | Same keys, same page skeleton; terminology table in `docs/02_Content_Privacy_Ethics.md` §3 |
| Correct page language declaration and UTF-8 | MET | `lang="kk"|"ru"|"en"` per tree, `<meta charset="utf-8">`, `.htaccess` adds `AddDefaultCharset UTF-8`; Kazakh glyphs checked live (TC-19) |
| Translations reviewed by the author, not only machine output | MET | Author read the three language versions; content changes requested and applied (E07, E09) |

---

## 7. T6 — Testing, security and quality (slides 28–29)

| Requirement | Status | Evidence |
|---|---|---|
| Traceability table mapping every acceptance criterion to a test and its result | MET | `docs/05_Traceability.md` §1 (16/16 criteria), §2 (12 FR), §3 (10 NFR) |
| ≥ 12 executed tests: navigation, three-language switching, responsive layouts, links, forms, accessibility, browser compatibility, error handling, deployed site | MET | 20 tests in `docs/04_Test_Plan.md` §5; all named areas covered (forms are N/A, documented) |
| Automated checks where suitable | MET | `tools/check_links.py` (every build), scripted Chromium measurements, Lighthouse on 15 pages |
| Manual user testing with at least one other person | **PARTIAL** | The author opened the live site on his own phone and found no issues (TC-18, real-device part PASS). No second person was available, so the "another person" part is disclosed in `docs/04_Test_Plan.md` §8 and `docs/06_Launch.md` §7 instead of being claimed |
| Record evidence, defects and corrections | MET | 8 defects D-01 … D-08 with fix and re-test; Lighthouse table; responsive matrix |
| Security and dependability: HTTPS, input validation, secret handling, authentication if used, graceful failure, backup | MET | `docs/04_Test_Plan.md` §7; HTTPS live, no input, no secrets, no auth by design, 404 + no-JS fallback + `try/catch`, Git history + tag |

---

## 8. T7 — AI workflow and agentic review (slides 30–31)

| Requirement | Status | Evidence |
|---|---|---|
| ≥ 6 meaningful AI exchanges covering planning, implementation, testing, debugging, refactoring, review | MET | 18 entries E01–E18 in `docs/ai/AI_LOG.md`; every stage present |
| Tool and model names recorded | MET | Header of `AI_LOG.md`: OpenCode, DeepSeek V4.1 Flash Free |
| Context engineering: requirements, repository map, constraints and files instead of vague prompts | MET | `AGENTS.md` + verbatim prompts show the files and constraints given (E05, E10, E11) |
| Agent review against requirements, security, accessibility, maintainability | MET | E11 (Lighthouse-driven), E15 (overflow audit), E18 (compliance audit) |
| ≥ 3 accepted, 1 corrected, 1 rejected suggestion with reasons and evidence | MET | Review decisions table: 3 accepted, 2 corrected, 3 rejected |
| Verify every important finding yourself | MET | Each row states the check that confirmed it (build output, browser measurement, diff) |

---

## 9. T8 — Deployment and launch (slides 32–33)

| Requirement | Status | Evidence |
|---|---|---|
| InfinityFree account and free subdomain created | MET | `docs/06_Launch.md` §5 |
| Release uploaded through the File Manager and HTTPS used | MET | §1–§3 (upload, certificate, root cause of the nested-folder issue) |
| Public URL tested: every language, navigation path, asset, form, mobile layout | MET | §4, 11 checks; TC-19; no forms to test (documented) |
| Release tagged or archived | MET | Tag `v1.0` (commit `252448f`); release archive prepared from `public/` |
| Public URL, final commit identifier, launch date, screenshots, hosting limitations recorded | MET | URL, commit and date in `docs/06_Launch.md` §5 and `04_Demo.txt`; seven screenshots in `docs/evidence/`; limitations in §7 |
| 400–600 word reflection: what changed, what was verified, limitations, next improvement | MET | `docs/06_Launch.md` §6 (544 words) |

---

## 10. Required website content (slides 34–35)

| Required content | Status | Where |
|---|---|---|
| Home page with a short introduction and a clear language selector | MET | `index.html` hero + header switcher + gateway |
| Education: KBTU, major, previous high school | MET | `education.html` — KBTU, Information Systems, school No. 83 (Aral district, Kyzylorda region), start 2025 |
| Completed subjects **or** a selected learning portfolio with accurate descriptions | MET (via portfolio) | The author does not publish a course list (decision A-01); the Portfolio page carries three real projects with descriptions and technology tags |
| Hobbies, achievements and extracurricular activities | PARTIAL | Hobbies are described on About (games, soulslike genre, technology). Achievements and extracurricular activities are intentionally omitted because the author has none to publish and inventing them would be a false claim (`docs/02` §6, E09) |
| Projects or evidence of skills, with links only when safe | MET | Three projects, two with public GitHub links |
| Future study or career plans | MET | About → "Future plans" in three languages |
| Contact or professional links and a short privacy statement | MET | Contact page: e-mail, Telegram, privacy block |
| Accessible navigation, meaningful page titles, alternative text, responsive layout | MET | Skip link, landmarks, unique titles, `alt`/`aria-hidden` on decorative images, Lighthouse 1.00 × 15 |

---

## 11. Submission package (slides 43–44)

| Item | Status | Note |
|---|---|---|
| `01_Report.pdf` | **OPEN** | Content exists in `docs/01`–`docs/08`; the PDF has to be assembled and exported |
| `02_Source` or repository link | MET | <https://github.com/nurtugannursitov-sudo/NNA1> — source, README, `AGENTS.md`, diagram source (Mermaid in Markdown), `LICENSE` |
| `03_AI_Evidence.pdf` | **OPEN** | `docs/ai/AI_LOG.md` has the prompts and summaries; the full answers must be pasted in (≥ 6 exchanges) |
| `04_Demo.txt` | MET | Public URL, commit `252448f`, launch date, no credentials needed, known limitations |
| No passwords for personal/hosting/e-mail accounts or private repositories | MET | Nothing of that kind is in the repository or in `04_Demo.txt` |

---

## 12. Definition of done (slides 49–50)

| Criterion | Status | Evidence |
|---|---|---|
| Public website opens over HTTPS with no broken essential links or missing assets | MET | TC-19: 15/15 pages, 12 fonts, 0 console errors, custom 404 served |
| KZ/RU/EN content complete, consistent and usable on desktop and mobile | MET | Parity by build; TC-05; TC-18; TC-19 |
| Evidence traces requirements through design, code, tests, review and deployment | MET | `docs/05_Traceability.md` and this matrix |
| The student can explain the code, architecture, AI decisions, security choices and limitations | MET (prepared) | `docs/03_Design.md`, `docs/06_Launch.md` §7, `docs/ai/AI_LOG.md` — the demo talk track is in `docs/07_Submission_Checklist.md` |
| A website without verifiable engineering evidence is incomplete | MET | This matrix exists precisely to keep that promise |

---

## 13. Checkpoints (slide 48)

| Checkpoint | Status | Note |
|---|---|---|
| #1 Requirements approval | NOT HELD | Self-review; scope trimmed and baseline written (`docs/01_Requirements.md` §10) |
| #2 Design approval | NOT HELD | Self-review; sitemap, wireframes, diagrams and decisions D-01…D-05 (`docs/01_Requirements.md` §10) |
| #3 Prototype review | NOT HELD | Self-review; local build, upload fix, custom 404 (`docs/01_Requirements.md` §10) |
| #4 Quality review | NOT HELD | Self-review; Lighthouse, defects D-01…D-08, re-tests (`docs/01_Requirements.md` §10) |
| #5 Launch review | NOT HELD | Self-review; live HTTPS site, gateway fix, screenshots (`docs/01_Requirements.md` §10) |

No checkpoint meeting was held. The honest entry is "not held — self-review
instead", which is what `docs/01_Requirements.md` §10 records, together with
what changed at each stage. If a meeting happens before 06.12.2026, add its
date and outcome there and here.

---

## 14. Open items, in priority order

1. **TC-18 — "another person" part** — the real-device part passed on the
   author's phone; no second person was available for the remaining part. If
   anyone is free before 06.12.2026, the five-task script in
   `docs/04_Test_Plan.md` §8 takes two minutes.
2. **`03_AI_Evidence.pdf`** — paste ≥ 6 full request/response pairs from the
   OpenCode session next to E01–E18 and add the evaluation.
3. **`01_Report.pdf`** — assemble `docs/00`–`docs/08` into the required order
   (requirements, backlog, ethics, design, diagrams, traceability, tests,
   launch, reflection).
4. **HTTP→HTTPS redirect** — switch on "force HTTPS" in the InfinityFree panel,
   then re-run check 10 in `docs/06_Launch.md`.
5. **Checkpoint entries** — recorded as "not held — self-review" in
   `docs/01_Requirements.md` §10; update only if a meeting actually happens.

Items 4 and 5 are a hosting setting and a table that is already filled; items
1–3 are the remaining work before 06.12.2026 23:59:59.
