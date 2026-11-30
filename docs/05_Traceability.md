# T6 — Requirements traceability

**Project:** Personal website (TSIS #01, AI-driven Software Engineering, Fall 2026)
**Author:** Nurtugan Nursetov, 25B031441, KBTU, Information Systems
**Version:** 1.0 — 29 November 2026

Every acceptance criterion from `docs/01_Requirements.md` is traced to the
design element that satisfies it, the file that implements it, the test that
proves it and the result. Test IDs refer to `docs/04_Test_Plan.md`.

## 1. Acceptance criteria → design → implementation → test

| AC | Criterion (short) | Design element | Implementation | Test | Result |
|---|---|---|---|---|---|
| AC-01 | Home `h1` shows the name and the role "Information Systems student · KBTU" | Hero block (§2.1 of `03_Design.md`) | `tools/build.py: page_home`, `content.json → content.*.pages.home` | TC-03, TC-09 | PASS |
| AC-02 | Current language is marked, the other two are one click away | Language switcher in the header | `render_header`, `lang-list a[aria-current="true"]` | TC-03, TC-04 | PASS |
| AC-03 | Activating "ENG" opens the same page in English with `<html lang="en">` | Path-based language trees | `href_for()` + `render_head` | TC-04 | PASS |
| AC-04 | Switching from Education in RU to KZ stays on Education | Same-page language links | `render_header` builds `kz/education.html` from the current page key | TC-04 | PASS |
| AC-05 | Education lists the previous school with region and the university with major and start year | Education timeline | `page_education`, `content.*.pages.education.timeline` | TC-03, manual read | PASS |
| AC-06 | The university entry states the major (Information Systems) and the start year (2025) | Timeline item 2 | `content.json` (all three languages) | manual read, TC-02 | PASS |
| AC-07 | Portfolio shows at least one project with description and technology tags, plus a skills list | Project cards + skills list | `page_portfolio` | TC-03, manual read | PASS (3 projects) |
| AC-07a | About lists future plans in the page language | Plans block on About | `page_about`, `content.*.pages.about.plans` | TC-03 | PASS |
| AC-08 | Activating the e-mail card opens a message to the published address | Contact card | `page_contact` (`mailto:`) | TC-11 | PASS |
| AC-09 | Activating the Telegram card opens `https://t.me/nurtu9` in a new tab | Contact card | `page_contact` (`target="_blank" rel="me noopener"`) | TC-11 | PASS |
| AC-10 | At 360 px there is no horizontal scrolling and text is readable | Mobile layout, ≤ 620 px rules | `style.css` §18 | TC-05, TC-14 | PASS |
| AC-11 | Tapping the menu button opens the navigation, `aria-expanded` becomes `true`, Escape or a second tap closes it | Mobile drawer | `main.js: initNav`, `aria-expanded` in `render_header` | TC-06 | PASS |
| AC-12 | The first focusable element is the skip link and it becomes visible on focus | Skip link | `render_layout`, `.skip-link:focus` | TC-07 | PASS |
| AC-13 | The active page link has `aria-current="page"`; the current language has `aria-current="true"` | Header state | `render_header` | TC-03 | PASS |
| AC-14 | The phone number does not occur anywhere in the repository | Privacy rule | `check_links.py: PHONE_PATTERN` | TC-02 | PASS (0 matches) |
| AC-15 | The privacy statement says what is published, what is not, and that no cookies/analytics are used | Privacy block on Contact | `content.*.pages.contact.privacy` | manual read, TC-11 | PASS |

## 2. Functional requirements

| FR | Requirement | Implemented by | Verified by | Status |
|---|---|---|---|---|
| FR-01 | Language switcher on every page, same page in the chosen language | `render_header`, `href_for` | TC-03, TC-04 | MET |
| FR-02 | Chosen language remembered at the site root | Inline gateway script in `render_gateway` + `main.js: initLanguageMemory` | TC-13 | MET |
| FR-03 | Home shows name, role, intro, links to Portfolio and Contact | `page_home` | TC-03 | MET |
| FR-04 | Education shows KBTU, major, school No. 83, region, start year 2025 | `page_education` | AC-05, AC-06 | MET |
| FR-05 | Portfolio lists projects with descriptions, technologies and a skills list | `page_portfolio` | AC-07 | MET |
| FR-06 | About describes interests and plans | `page_about` | AC-07a | MET |
| FR-07 | Contact lists e-mail, Telegram and a privacy statement | `page_contact` | AC-08, AC-09, AC-15 | MET |
| FR-08 | Links are functional; external links open safely | `page_contact`, `page_portfolio` | TC-11 | MET |
| FR-09 | Below 1181 px the navigation becomes a toggleable menu that closes on Escape, link activation and outside click | `main.js: initNav`, CSS §18 | TC-06 | MET |
| FR-10 | Unique title, description, canonical and three `hreflang` alternates per page | `render_head` | TC-02, TC-10 | MET |
| FR-11 | Deployable as static files, works over HTTPS without a server runtime | `public/` output, `README.md` | TC-01, TC-19 | MET (live at <https://25b031441.freedev.app/>) |
| FR-12 | No phone number, address, grades or documents published | Content model + `check_links.py` | TC-02, AC-14 | MET |

## 3. Non-functional requirements

| NFR | Requirement | Evidence | Status |
|---|---|---|---|
| NFR-01 | WCAG 2.1 AA targets | Skip link, landmarks, one `h1`, focus styles, contrast 16.25/7.00/5.77/8.80; Lighthouse accessibility 1.00 × 15 pages | MET |
| NFR-02 | Responsive 320–1920 px | 45 measurements at 360/768/1280, no overflow; a 390 px live render (`docs/evidence/07-mobile-390.png`) and the author's phone (TC-18) | MET |
| NFR-03 | No third-party requests, ≤ 600 KB first page | 1 host only; 145 KB cold load of the English home page | MET |
| NFR-04 | One content source, no duplicated strings, tokens in CSS | `content/content.json` + generator; `:root` tokens | MET |
| NFR-05 | HTTPS, no cookies/analytics, no secrets, `rel="noopener"` | Live HTTPS certificate, privacy statement, resource list, repository scan | MET (HTTP→HTTPS redirect is a panel setting, still open) |
| NFR-06 | Any page in ≤ 2 clicks, identical navigation | Header nav on every page | MET |
| NFR-07 | Chrome, Edge, Firefox, Safari; readable without JS | Chromium 158 (Chrome + Edge); no-JS test TC-14 | PARTIAL (Firefox/Safari not run) |
| NFR-08 | Unique metadata, sitemap, robots, structured data | `sitemap.xml`, `robots.txt`, JSON-LD Person; Lighthouse SEO 1.00 | MET |
| NFR-09 | No broken links/assets, custom 404 | `check_links.py`, TC-12 | MET |
| NFR-10 | Deployment = copy `public/`, no server build | `README.md`, live upload through the file manager | MET |

## 4. Assignment tasks → evidence

| Task | Required evidence | Where it is |
|---|---|---|
| T1 Requirements and Agile plan | Audience, scope, constraints, risks, ≥ 8 FR, ≥ 6 NFR, ≥ 6 user stories with Given/When/Then, backlog, 2 iterations | `docs/01_Requirements.md` |
| T2 Content, privacy, ethics | Inventory for three languages, public/private/omitted, risk assessment, contact without oversharing | `docs/02_Content_Privacy_Ethics.md` |
| T3 Design and UML | Sitemap, desktop/mobile wireframes, sequence + component diagrams (Mermaid), architecture, language mechanism, storage, ≥ 2 design decisions, reuse/licences | `docs/03_Design.md` |
| T4 Vibe-coded implementation | Semantic HTML, separated content, repository, README, AGENTS.md, removed placeholders | `public/`, `tools/`, `README.md`, `AGENTS.md` |
| T5 Trilingual experience | Three complete trees, switcher on every page, correct `lang`, UTF-8, proofread | TC-03, TC-04, TC-05 |
| T6 Testing, security, quality | Traceability, ≥ 12 executed tests, defects and fixes, security checks | `docs/04_Test_Plan.md`, this document |
| T7 AI workflow and agentic review | ≥ 6 exchanges with exact prompts, accepted/corrected/rejected suggestions | `docs/ai/AI_LOG.md` |
| T8 Deployment and launch | Public URL, commit ID, date, screenshots, limitations, 400–600 word reflection | `docs/06_Launch.md` (live at <https://25b031441.freedev.app/>) |

## 5. Coverage summary

| Area | Total | Verified | Partial / pending |
|---|---|---|---|
| Acceptance criteria | 16 | 16 | 0 |
| Functional requirements | 12 | 12 | 0 |
| Non-functional requirements | 10 | 8 | 2 (HTTP→HTTPS redirect; Firefox/Safari) |
| Test cases | 19 | 17 | 2 (TC-17 partial: no Firefox/Safari; TC-18 partial: real device passed, no second person) |

No requirement is silently unmet: everything that is not yet verified is
listed with its blocker in `docs/04_Test_Plan.md` §8.
