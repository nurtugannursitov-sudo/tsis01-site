# T1 — Requirements baseline and Agile plan

**Project:** Personal website (TSIS #01, AI-driven Software Engineering, Fall 2026)
**Author:** Nurtugan Nursetov, 25B031441, KBTU, Information Systems
**Version:** 1.0 — 26 November 2026 (baseline for Checkpoint #1)

---

## 1. Purpose

Define what the personal website must do, for whom, and under which
constraints — before any code is generated. This document is the baseline for
design (T3), implementation (T4), testing (T6) and the traceability table.

## 2. Target audience and user goals

| Audience | Goal | What they need |
|---|---|---|
| Recruiters and internship reviewers | Quickly judge the candidate's profile | Name, major, university, skills, contact |
| University teachers and classmates | Verify study background and progress | Education, completed courses, projects |
| Friends and acquaintances | Learn about interests | Hobbies, plans, contact |
| The author himself | A public professional identity he controls | Accurate, privacy-safe content, easy updates |

Primary user goal: **within 30 seconds, understand who the author is, what he
studies and how to contact him** — on a phone, in any of the three languages.

## 3. Scope

### In scope

- Five pages: Home, Education, Portfolio, About, Contact.
- Full Kazakh, Russian and English versions of every page.
- Responsive layout for phones, tablets and desktops.
- Contact by email and Telegram (no phone number).
- Privacy statement explaining what is published and what is not.
- Static deployment to InfinityFree over HTTPS.
- Documentation: requirements, design, tests, AI evidence.

### Out of scope

- Authentication, user accounts, comments, CMS.
- Database, server-side code, contact form with storage.
- Payments, advertising, analytics, cookies, tracking.
- Publishing grades, documents, address or phone number.
- Custom paid domain (optional per assignment, not used).
- Blog with an editorial workflow.

## 4. Constraints and assumptions

| ID | Constraint |
|---|---|
| C-01 | Hosting: InfinityFree free plan, free subdomain, HTTPS. No purchases. |
| C-02 | Runtime: static files only (HTML, CSS, JS). No PHP requirement. |
| C-03 | Three languages are mandatory and equal; extra languages optional. |
| C-04 | Deadline: 06.12.2026 23:59:59. No resubmission. |
| C-05 | Work is individual; content must be truthful and privacy-safe. |
| C-06 | Only free AI tooling; the vibe-coding platform name must be disclosed. |
| C-07 | No third-party runtime requests (privacy + performance). |

Assumption A-01: the author confirmed the start year (2025) and chose not to
publish a course list or personal achievements; the "learning portfolio"
content requirement is covered by the project list on the Portfolio page.
Assumption A-02: the subdomain will be `25b031441.freedev.app` (to be
confirmed after registration).

## 5. Risks

| ID | Risk | Impact | Mitigation |
|---|---|---|---|
| R-01 | Fabricated or outdated content (courses, achievements) | High — credibility, grading | `draft` markers, author review, no invented facts |
| R-02 | One language lags behind the others | High — explicit requirement | Single content source, structural parity by build |
| R-03 | Kazakh text renders incorrectly (encoding) | Medium | UTF-8 everywhere, `lang="kk"`, check on deployed site |
| R-04 | Privacy leak (phone, address, third-party photos) | High | Content inventory, classification, review before launch |
| R-05 | Free hosting limitations (no SSH, file limits) | Medium | Static site, File Manager/FTP upload, no build on server |
| R-06 | Broken layout on small screens | Medium | Mobile-first CSS, manual tests at 360/768/1280 px |
| R-07 | Accessibility failures (keyboard, contrast) | Medium | Semantic HTML, skip link, focus styles, contrast checks |
| R-08 | AI-generated dead code or unused dependencies | Low | Inspect every generated file, remove unused CSS/JS |
| R-09 | Losing sources before submission | High | Git repository + archive of the release |

## 6. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | Every page offers a language switcher (KZ / RU / EN) that opens **the same page** in the chosen language. | Must |
| FR-02 | The chosen language is remembered and used when the visitor opens the site root. | Should |
| FR-03 | The Home page shows the author's name, role (Information Systems student, KBTU) and a short introduction, with links to Portfolio and Contact. | Must |
| FR-04 | The Education page shows KBTU, the major, the previous school (No. 83, Aral district, Kyzylorda region) and the start year (2025). | Must |
| FR-05 | The Portfolio page lists projects with a short description, the technologies used and a list of skills. | Must |
| FR-06 | The About page describes interests (games, soulslike genre) and future plans. | Must |
| FR-07 | The Contact page lists an email link and a Telegram link, plus a privacy statement. | Must |
| FR-08 | Email and Telegram links are functional (`mailto:`, `https://t.me/...`); external links open safely (`rel="noopener"`). | Must |
| FR-09 | On screens narrower than 1181 px the navigation collapses into a toggleable menu that closes on Escape, on link activation and on outside click; with JavaScript disabled the navigation stays visible as a list. | Must |
| FR-10 | Every page has a unique `<title>`, meta description, canonical URL and `hreflang` alternates for all three languages. | Should |
| FR-11 | The site is deployable as static files and works over HTTPS without any server-side runtime. | Must |
| FR-12 | The published content never contains the author's phone number, home address, grades or personal documents. | Must |

## 7. Non-functional requirements

| ID | Requirement | Measure / target |
|---|---|---|
| NFR-01 | Accessibility (WCAG 2.1 AA) | Semantic landmarks, one `h1` per page, skip link, visible focus, keyboard-operable menu, text contrast ≥ 4.5:1 |
| NFR-02 | Responsiveness | No horizontal scroll from 320 px to 1920 px; tested at 360, 768, 1280 px |
| NFR-03 | Performance | No third-party requests; first page ≤ 600 KB transferred; fonts subset to latin + cyrillic |
| NFR-04 | Maintainability | One content source for all languages; no duplicated translation strings; CSS uses design tokens |
| NFR-05 | Privacy and security | HTTPS only; no cookies, analytics or tracking; no secrets in the repository; `rel="noopener"` on external links |
| NFR-06 | Usability | Any page reachable in at most 2 clicks; identical navigation and terminology in all languages |
| NFR-07 | Compatibility | Latest Chrome, Edge, Firefox and Safari; site remains readable with JavaScript disabled |
| NFR-08 | SEO | Unique titles/descriptions, `sitemap.xml`, `robots.txt`, Person structured data |
| NFR-09 | Reliability | No broken internal links or missing assets; custom 404 page |
| NFR-10 | Portability | Deployment = copying `public/` into `htdocs/`; no build step on the server |

## 8. User stories and acceptance criteria

### US-01 — Identify the author immediately
*As a recruiter, I want to understand who owns the site at a glance, so that I
can decide whether to read further.*

- **AC-01** Given the Home page is open, when it finishes loading, then the
  `h1` contains the author's name and the page states the role
  "Information Systems student · KBTU".
- **AC-02** Given the Home page, when I look at the header, then my current
  language is marked and the other two languages are one click away.

### US-02 — Switch language without losing my place
*As a Russian-speaking visitor, I want to read the same page in another
language.*

- **AC-03** Given any of the five pages, when I activate "ENG", then the same
  page opens in English and `<html lang>` equals `en`.
- **AC-04** Given the Education page in Russian, when I switch to Kazakh,
  then I stay on the Education page, not on the home page.

### US-03 — Check education
*As a teacher, I want to verify the author's study path.*

- **AC-05** Given the Education page, when it loads, then it lists the
  previous school with region and the university with major and start year.
- **AC-06** Given the Education page, when it loads, then the university entry
  states the major (Information Systems) and the start year (2025).

### US-04 — Review projects and skills
*As a reviewer, I want to see what the author can build.*

- **AC-07** Given the Portfolio page, when it loads, then at least one project
  is shown with a description and technology tags, plus a skills list.

### US-04b — Understand the author's plans
*As a visitor, I want to know what the author is aiming for.*

- **AC-07a** Given the About page, when it loads, then the future plans are
  listed in the same language as the rest of the page.

### US-05 — Contact the author
*As a visitor, I want to contact the author without searching for contacts.*

- **AC-08** Given the Contact page, when I activate the email card, then my
  mail client opens a message to the published address.
- **AC-09** Given the Contact page, when I activate the Telegram card, then
  `https://t.me/nurtu9` opens in a new tab.

### US-06 — Use the site on a phone
*As a mobile visitor, I want the site to be readable and navigable.*

- **AC-10** Given a 360 px wide screen, when any page loads, then there is no
  horizontal scrolling and all text is readable without zooming.
- **AC-11** Given a 360 px screen, when I tap the menu button, then the
  navigation opens, `aria-expanded` becomes `true`, and Escape or a second tap
  closes it.

### US-07 — Navigate with a keyboard or screen reader
*As a visitor using assistive technology, I want to reach every page.*

- **AC-12** Given any page, when I press Tab from the top, then the first
  focusable element is the "skip to content" link and it becomes visible.
- **AC-13** Given the navigation, when a page is active, then its link has
  `aria-current="page"` and the current language link has `aria-current="true"`.

### US-08 — Trust what is published
*As the author, I want the site to publish only information I approved.*

- **AC-14** Given the source repository, when I search for the phone number,
  then no occurrence exists.
- **AC-15** Given the Contact page, when I read the privacy statement, then it
  states what is published, what is not, and that no cookies or analytics are
  used.

## 9. Prioritised backlog

Priorities: **M** = must, **S** = should, **C** = could.
Iteration 1 = foundation and content; Iteration 2 = quality, metadata and launch.

| # | Item | Covers | Priority | Iteration | Status |
|---|---|---|---|---|---|
| 1 | Content model and build pipeline | FR-01, NFR-04 | M | 1 | Done |
| 2 | Home page with hero and language switcher | FR-01, FR-03 | M | 1 | Done |
| 3 | Education page | FR-04 | M | 1 | Done |
| 4 | Portfolio page | FR-05 | M | 1 | Done (3 projects) |
| 5 | About page (interests, plans) | FR-06 | M | 1 | Done |
| 6 | Contact page + privacy statement | FR-07, FR-12 | M | 1 | Done |
| 7 | Responsive layout and mobile menu | FR-09, NFR-02 | M | 1 | Done |
| 8 | Three-language parity | FR-01, NFR-06 | M | 1 | Done |
| 9 | Self-hosted fonts, no third parties | NFR-03, NFR-05 | S | 2 | Done |
| 10 | Metadata, canonical, hreflang, sitemap | FR-10, NFR-08 | S | 2 | Done |
| 11 | Accessibility pass (skip link, focus, contrast) | NFR-01 | M | 2 | Done (Lighthouse 1.00 × 15) |
| 12 | Custom 404 page | NFR-09 | C | 2 | Done |
| 13 | Course list and achievements | FR-04, FR-06 | — | — | Dropped by the author; learning portfolio covered by the Portfolio page |
| 14 | Automated + manual testing (≥ 12 tests) | T6 | M | 2 | 19 tests defined: 18 PASS, 1 partial (TC-17 Firefox/Safari; TC-18 closed on 6 December with a second person's confirmation) |
| 15 | Deploy to InfinityFree, HTTPS check | FR-11 | M | 2 | Done 29 November 2026 — <https://25b031441.freedev.app/> (TC-19, TC-18) |
| 16 | Reflection and submission package | T8 | M | 2 | Reflection written (`docs/06_Launch.md` §6); PDF exports remain |

## 10. Changes after supervision checkpoints

| Checkpoint | Date | What changed |
|---|---|---|
| #1 Requirements approval | not held | Self-review instead. The baseline was written from the brief; the scope was then trimmed on the author's decision — the invented course list and achievements block were removed and the learning-portfolio requirement was mapped to the Portfolio page (assumption A-01, backlog item 13) |
| #2 Design approval | not held | Self-review instead. Sitemap, desktop/mobile wireframes and the two Mermaid diagrams were produced before coding; path-based language trees were chosen over a cookie/JS dictionary (decision D-02), which later fixed the shareable-URL and `hreflang` requirements |
| #3 Prototype review | not held | Self-review instead. The first build was opened locally and then uploaded; the nested `public/` folder upload was found and corrected in the file manager, and the custom 404 page was added after checking an unknown URL |
| #4 Quality review | not held | Self-review instead. Lighthouse ran on all 15 pages; its findings and the manual audit produced defects D-01 … D-08 (accessible name, heading order, contrast token, real font weights, no-JS navigation, placeholder URL, iteration-1 visual issues, intermediate-width overflow). All were fixed and re-tested |
| #5 Launch review | not held | Self-review instead. The site went live over HTTPS on 29 November; the review of the deployed site found the gateway flash, which was fixed on 30 November (E17), and produced the live checks, the screenshots and the compliance matrix |

The assignment expects recorded feedback from five supervision checkpoints. No
checkpoint meetings were held, so the table states that plainly and records what
changed at each stage through self-review instead of inventing dates or
comments. If a meeting does take place before 06.12.2026, its date and outcome
belong in this table.

## 11. Traceability seed

The full table (requirement → design element → test → result) will be kept in
`docs/05_Traceability.md` and finalised in T6.
