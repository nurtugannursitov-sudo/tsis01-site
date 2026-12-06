# Personal website — TSIS #01

**AI-driven Software Engineering, Fall 2026**  
**Kazakh-British Technical University**

| Field | Value |
|---|---|
| Author | Nurtugan Nursetov (Нұрсейтов Нұртуған) |
| Student ID | 25B031441 |
| Programme | Information Systems, KBTU |
| Public URL | <https://25b031441.freedev.app/> |
| Repository | <https://github.com/nurtugannursitov-sudo/tsis01-site> |
| Release | tag `v1.0`, commit `0d55bec` |
| Launch date | 29 November 2026 (redeployed 30 November with the gateway fix) |
| Stack | plain HTML5, CSS3, vanilla JavaScript; Python 3 only for the build |
| Languages | Kazakh (`lang="kk"`), Russian (`lang="ru"`), English (`lang="en"`) |
| AI tool | OpenCode desktop coding agent, DeepSeek V4.1 Flash Free |

## What this report contains

The report follows the assessed tasks in the order the assignment asks for:
requirements and backlog, content and ethics, design and diagrams,
traceability, test evidence, and launch evidence with the reflection. The
appendices add the requirement-by-requirement audit and the submission
checklist.

| Required element | Where it is |
|---|---|
| Requirements, user stories, acceptance criteria | Part 1, §6–§8 |
| Prioritised backlog and iterations | Part 1, §9 |
| Ethics, privacy and content inventory | Part 2 |
| Design decisions and trade-offs | Part 3, §6 |
| Diagrams (editable Mermaid source) | Part 3, §3–§4 |
| Traceability: criterion → test → result | Part 4 |
| Test evidence, defects and corrections | Part 5 |
| Launch evidence, limitations and reflection | Part 6 |
| AI workflow and agentic review | Part 7 |
| Compliance audit of every assignment bullet | Appendix A |

## How this document was produced

`py -3 tools/build_report.py` concatenates the Markdown sources from `docs/`
and demotes their headings, so the report can never drift from the documents
it summarises. The diagrams are rendered to PNG from their Mermaid source at
build time; the editable source is kept below each image and in
`docs/03_Design.md`. To make a PDF, open this file in any Markdown editor that
exports PDF (Typora, VS Code with a Markdown PDF extension, or Pandoc) and
export, or run `py -3 tools/build_report.py --pdf`, which prints it through the
local Chrome installation.

---

<div class="page-break"></div>

## Contents

- **Part 1 — Requirements baseline and Agile plan (T1)**
    - 1. Purpose
    - 2. Target audience and user goals
    - 3. Scope
    - 4. Constraints and assumptions
    - 5. Risks
    - 6. Functional requirements
    - 7. Non-functional requirements
    - 8. User stories and acceptance criteria
    - 9. Prioritised backlog
    - 10. Changes after supervision checkpoints
    - 11. Traceability seed
- **Part 2 — Content, privacy and ethics (T2)**
    - 1. Method
    - 2. Sources of truth
    - 3. Content inventory — text
    - 4. Content inventory — assets
    - 5. External references
    - 6. Personal data classification
    - 7. Privacy and ethics risk assessment
    - 8. Contact without oversharing
    - 9. Ethics of the AI-generated text
    - 10. Verification
- **Part 3 — Software design and UML models (T3)**
    - 1. Sitemap
    - 2. Low-fidelity wireframes
    - 3. Language-switch sequence
    - 4. Component diagram
    - 5. Architecture
    - 6. Design decisions and trade-offs
    - 7. Reuse and licences
    - 8. Accessibility design
    - 9. Responsive design
- **Part 4 — Requirements traceability (T6)**
    - 1. Acceptance criteria → design → implementation → test
    - 2. Functional requirements
    - 3. Non-functional requirements
    - 4. Assignment tasks → evidence
    - 5. Coverage summary
- **Part 5 — Testing, security and quality (T6)**
    - 1. Scope
    - 2. Environment
    - 3. Approach
    - 4. Entry and exit criteria
    - 5. Test cases and results
    - 6. Defects found and fixed
    - 7. Security and dependability checks
    - 8. Pending tests and why
    - 9. Evidence index
- **Part 6 — Deployment, launch evidence and reflection (T8)**
    - 1. Target
    - 2. Pre-flight (done locally)
    - 3. Upload procedure (executed)
    - 4. Post-deployment checks
    - 5. Release record
    - 6. Reflection
    - 7. Known limitations and next steps
- **Part 7 — AI workflow and agentic review (T7)**
    - E.1 Exchange index
    - E.2 Review decisions
- **Appendix A — Requirement-by-requirement compliance audit**
    - 1. Assignment-wide rules (slides 7–13)
    - 2. T1 — Requirements baseline and Agile plan (slides 18–19)
    - 3. T2 — Content, privacy and ethics (slides 20–21)
    - 4. T3 — Software design and UML (slides 22–23)
    - 5. T4 — Vibe-coded implementation (slides 24–25)
    - 6. T5 — Three-language experience (slides 26–27)
    - 7. T6 — Testing, security and quality (slides 28–29)
    - 8. T7 — AI workflow and agentic review (slides 30–31)
    - 9. T8 — Deployment and launch (slides 32–33)
    - 10. Required website content (slides 34–35)
    - 11. Submission package (slides 43–44)
    - 12. Definition of done (slides 49–50)
    - 13. Checkpoints (slide 48)
    - 14. Open items, in priority order
- **Appendix B — Submission checklist**
    - 1. 01_Report.pdf
    - 2. 02_Source / repository link
    - 3. 03_AI_Evidence.pdf
    - 4. 04_Demo.txt
    - Before you submit
    - Current state in one line
- **Appendix C — Launch screenshots**

---

# Part 1 — Requirements baseline and Agile plan (T1)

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

---

# Part 2 — Content, privacy and ethics (T2)

---

## 1. Method

Three questions were answered for every piece of content **before** it was
published:

1. **Where does it come from?** (source and owner)
2. **Who may see it?** (public / private / omitted)
3. **What happens if it is wrong or copied?** (risk)

The only content source is `content/content.json`; `tools/build.py` renders it
into `public/`. Nothing is typed directly into the generated HTML, so the
inventory below is exhaustive: if a string is not in this table, it is not on
the site.

## 2. Sources of truth

| Source | What it provided | Verification |
|---|---|---|
| Author's messages in the OpenCode session | Name, student ID, university, major, start year, school, region, interests, plans, contacts | Author wrote each fact himself; nothing was inferred |
| Author's public GitHub repository `nurtugannursitov-sudo/NNA1` | The two Pygame projects (`TSIS3`, `TSIS4`) and their feature lists | Files read through the GitHub API; descriptions mention only features found in the source |
| `TSIS_01_Lesson14.pdf` (course assignment) | Site requirements, forbidden data, submission format | Text extracted to `docs/assignment_raw_text.txt` |
| KBTU public facts | University name, city, programme name | Public institutional information, not personal data |
| AI assistant (OpenCode, DeepSeek V4.1 Flash Free) | Draft wording, structure, translations | Every page read by the author; unverifiable statements deleted (see §7) |

## 3. Content inventory — text

Legend: **KK / RU / EN** = the string exists in all three languages with the
same meaning and structure.

| # | Content block | Where | Languages | Source / owner | Status |
|---|---|---|---|---|---|
| C-01 | Name, initials, brand line "KBTU · Information Systems" | Header, footer, every page | KK / RU / EN | Author | Public |
| C-02 | Home hero: role, short introduction, two calls to action | `/index.html` | KK / RU / EN | Author + AI draft | Public |
| C-03 | Three home cards: Education, Portfolio, About | `/index.html` | KK / RU / EN | Author | Public |
| C-04 | "Now" strip (what the author is doing today) | `/index.html` | KK / RU / EN | Author | Public |
| C-05 | Education timeline: school No. 83 (Aral district, Kyzylorda region) and KBTU (Almaty, 2025 — present) | `/education.html` | KK / RU / EN | Author | Public |
| C-06 | Three project cards with descriptions and technology tags | `/portfolio.html` | KK / RU / EN | Author (own repositories) | Public |
| C-07 | Skills list (HTML, CSS, JavaScript, Git, AI assistance, Python/Pygame) | `/portfolio.html` | KK / RU / EN | Author | Public |
| C-08 | Interests: games, soulslike genre, technology | `/about.html` | KK / RU / EN | Author | Public |
| C-09 | Future plans: driving licence, finish KBTU, IT job, family | `/about.html` | KK / RU / EN | Author | Public |
| C-10 | Contact channels: e-mail, Telegram | `/contact.html`, footer | KK / RU / EN | Author | Public |
| C-11 | Privacy statement (what is published, what is not, no cookies) | `/contact.html` | KK / RU / EN | Author + AI draft | Public |
| C-12 | Navigation, buttons, form-free UI labels, `aria-label`s | All pages | KK / RU / EN | Author + AI draft | Public |
| C-13 | Page titles, meta descriptions, `og:` tags | All pages | KK / RU / EN | Author + AI draft | Public |
| C-14 | Language gateway text ("Choose your language") | `/index.html` | KK / RU / EN | AI draft | Public |
| C-15 | 404 page text | `/404.html` | KK / RU / EN | AI draft | Public |
| C-16 | Person structured data (JSON-LD): name, job title, university, e-mail, Telegram, repository | `/kz/index.html`, `/ru/index.html`, `/en/index.html` | — | Author | Public |

## 4. Content inventory — assets

| # | Asset | Path | Author / owner | Licence | Third-party request at runtime? |
|---|---|---|---|---|---|
| A-01 | Inter 400/500/600, latin + cyrillic + cyrillic-ext | `assets/fonts/inter-*.woff2` | Rasmus Andersson / Google Fonts | SIL Open Font License 1.1 | No — self-hosted |
| A-02 | Cormorant Garamond 600, latin + cyrillic + cyrillic-ext | `assets/fonts/cormorant-600-*.woff2` | Christian Thalmann / Google Fonts | SIL Open Font License 1.1 | No — self-hosted |
| A-03 | Favicon (monogram) | `assets/img/favicon.svg` | Created for this project | MIT (same as repository) | No |
| A-04 | Avatar / hero sigil (monogram) | `assets/img/avatar.svg` | Created for this project | MIT | No — removed when the hero moved to A-08 |
| A-05 | Interface icons (arrows, menu bars) | Inline SVG / text glyphs in HTML | Created for this project | MIT | No |
| A-06 | Stylesheet | `assets/css/style.css`, `assets/css/fonts.css` | Created for this project | MIT | No |
| A-07 | Script | `assets/js/main.js` | Created for this project | MIT | No |
| A-08 | Portrait photograph of the author | `content/portrait.jpg` → `assets/img/portrait.jpg` | The author (own studio photo) | Published with the author's permission, not MIT | No — self-hosted, 138 KB JPEG |

No stock photos, no icon packs, no third-party CSS or JS libraries are used.

## 5. External references

| Link | Where | Why it is safe | `rel` |
|---|---|---|---|
| `mailto:nurtugannursitov@gmail.com` | Contact page, footer | Author's public professional address | — |
| `https://t.me/nurtu9` | Contact page, footer, JSON-LD | Author's public Telegram handle | `me noopener` |
| `https://github.com/nurtugannursitov-sudo/NNA1/tree/main/TSIS3` | Portfolio | Author's own public repository | `noopener` |
| `https://github.com/nurtugannursitov-sudo/NNA1/tree/main/TSIS4` | Portfolio | Author's own public repository | `noopener` |

`tools/check_links.py` rejects any other external host, so a future edit cannot
silently add a tracker or a hot-linked image.

## 6. Personal data classification

| Data | Class | Decision | Reason |
|---|---|---|---|
| Full name | Public | Published in three scripts (Kk/Ru/En) | The site is a professional identity |
| Student ID `25B031441` | Private (URL only) | Used only in the free subdomain, never displayed as text | Required by the assignment naming convention; shown alone it identifies the account, so it is not combined with any other identifier |
| University, major, start year | Public | Published | Core assignment content |
| School number, district, region | Public | Published (no street address) | Education history; the author approved it |
| City (Almaty) | Public | Published as the university location | Not a home address |
| E-mail | Public | Published | Needed to contact the author |
| Telegram handle | Public | Published | Needed to contact the author |
| **Phone number** | **Omitted** | Never published, never committed | Explicitly forbidden by the assignment and by `AGENTS.md`; a phone number enables spam, doxxing and SIM-swap attacks |
| Home address | Omitted | Never requested, never stored | Direct physical-safety risk |
| Grades, GPA, transcripts | Omitted | Not collected | Forbidden by the assignment; also meaningless without context |
| Passport / ID document, birth date | Omitted | Not collected | Identity-theft risk |
| Photographs of the author | Public (author's decision) | One headshot on the home hero, supplied by the author | He asked for it to be added; a formal studio portrait reveals nothing beyond his face, and the file is re-encoded so its EXIF data (device, date, GPS) is dropped |
| Family members, friends, teachers | Omitted | Not mentioned by name | Third parties have not consented |
| Health, religion, ethnicity, politics | Omitted | Not collected | Sensitive data with no purpose on a study site |
| Cookies, analytics, IP logs | Not collected | No cookies, no analytics, no third-party scripts | Privacy statement on the Contact page says so explicitly |

Rule applied: **the site publishes only what a recruiter needs to evaluate the
author and to contact him** — nothing that could be used to impersonate,
locate or harass him.

## 7. Privacy and ethics risk assessment

Scale: likelihood and impact are Low / Medium / High; the residual risk is
after the mitigation was implemented and verified.

| ID | Risk | Example | Likelihood | Impact | Mitigation | Residual |
|---|---|---|---|---|---|---|
| P-01 | Oversharing | Publishing the phone number or home address | Medium | High | Classification in §6; phone pattern check in `check_links.py`; author review | Low |
| P-02 | Accidental leak through metadata | EXIF GPS in a photo, author name in a PDF | Low | High | The one published photo was re-encoded from the original, which drops EXIF (device, date, GPS); no documents are published | Low |
| P-03 | Third-party data without consent | Naming classmates, teachers or family | Low | High | No third party is named anywhere | Low |
| P-04 | Silent tracking | Google Fonts, analytics, embedded video | Medium | Medium | Fonts self-hosted; no `<iframe>`, no external script; link checker rejects unknown hosts | Low |
| P-05 | Copyright | Using a stock photo or an icon pack without a licence | Low | Medium | Only self-created SVG and OFL-licensed fonts; licences listed in §4 | Low |
| P-06 | False claims | Invented courses, grades or achievements | High | High | Course list and achievements were deleted instead of being kept as placeholders; project descriptions were derived from the actual source code | Low |
| P-07 | Bias in generated text | Gendered or exaggerated wording, "genius" claims | Medium | Medium | Author read every page; claims limited to verifiable facts; no superlatives | Low |
| P-08 | Translation drift | One language says something the others do not | Medium | Medium | One JSON source, structural parity enforced by the build, author proofreading | Low |
| P-09 | Account security | Weak password on hosting or GitHub, token in the repository | Medium | High | No secrets in the repo (`.gitignore`, no `.env`), 2FA on GitHub, hosting password stored in a password manager, never in the submission | Medium (deployment pending) |
| P-10 | Impersonation | Someone copies the site and the identity | Low | Medium | Public repository with commit history proves authorship; domain is registered to the author's account | Low |
| P-11 | Contact-form abuse | Spam through a public form | — | — | No form and no server-side code: contact happens in the visitor's own mail client or Telegram | None |
| P-12 | Data removal request | A visitor asks to delete something | Low | Low | Privacy statement names the e-mail address for removal requests | Low |

## 8. Contact without oversharing

- **E-mail** (`mailto:`) — the visitor's own mail client opens; the site never
  sees or stores the message.
- **Telegram** (`https://t.me/nurtu9`) — opens in a new tab with
  `rel="me noopener"`.
- **No contact form** — a form would require a server, storage and a spam
  defence, all out of scope; it would also create a false expectation that
  messages are private.
- **No phone number** — the assignment forbids it, and it is the single most
  abused piece of personal data.

## 9. Ethics of the AI-generated text

| Question | Answer |
|---|---|
| What did the AI write? | First drafts of all page copy, navigation labels, meta descriptions and the three translations. |
| Was it published unchecked? | No. Every page was read by the author in all three languages; facts came from the author, not from the model. |
| Were facts invented? | Once — a plausible course list and an achievements block. Both were **deleted** when the author confirmed he did not want them (see `docs/ai/AI_LOG.md`, E09). |
| Is the text biased? | Reviewed for gendered language, exaggerated claims and cultural assumptions; the copy stays factual and neutral. Kazakh and Russian are written as first-class languages, not as translations of an English "original". |
| Who owns the result? | The author. The code is MIT-licensed; the texts are the author's own. |
| Is the AI disclosed? | Yes — in the README, in `AGENTS.md`, in this document and in the AI-use record required by the assignment. |

## 10. Verification

| Check | Command / method | Result |
|---|---|---|
| Phone number absent | `py -3 tools/check_links.py` (`PHONE_PATTERN`) | 0 matches in 17 pages |
| No visible placeholders | same script (`TODO` scan outside comments) | 0 matches |
| No unexpected external hosts | same script (`ALLOWED_EXTERNAL`) | 0 violations |
| All local assets exist | same script (`href`/`src` resolution) | 0 broken references |
| No cookies or storage beyond the language key | browser DevTools → Application | Only `localStorage["tsis.lang"]` |
| No third-party network requests | browser Performance panel | 1 host (the site itself) |
| Privacy statement present in all languages | browser check of `/kz|ru|en/contact.html` | Present, identical structure |

---

# Part 3 — Software design and UML models (T3)

---

## 1. Sitemap

![Diagram 1 — rendered from the source below](evidence/diagrams/diagram-2b7c8b2479.png)

*Diagram 1 — rendered. The editable Mermaid source follows.*

```mermaid
graph TD
    Root["/ — language gateway<br/>(static, 3 choices)"]

    Root --> KZ["/kz/ — Қазақша"]
    Root --> RU["/ru/ — Русский"]
    Root --> EN["/en/ — English"]
    Root -.-> E404["404.html — custom error page"]

    KZ --> KZ1["index.html — Басты бет"] --> KZ2["education.html — Білім"]
    KZ2 --> KZ3["portfolio.html — Портфолио"] --> KZ4["about.html — Мен туралы"]
    KZ4 --> KZ5["contact.html — Байланыс"]

    RU --> RU1["index.html — Главная"] --> RU2["education.html — Образование"]
    RU2 --> RU3["portfolio.html — Портфолио"] --> RU4["about.html — Обо мне"]
    RU4 --> RU5["contact.html — Контакты"]

    EN --> EN1["index.html — Home"] --> EN2["education.html — Education"]
    EN2 --> EN3["portfolio.html — Portfolio"] --> EN4["about.html — About"]
    EN4 --> EN5["contact.html — Contact"]
```

Fifteen content pages, one gateway and one error page — 17 HTML files in
total. The three language trees are structurally identical by construction:
the same template renders them. The arrows inside each language group follow
the order of the header navigation; every page also links to every other page
of its language through that navigation, so the arrows describe reading order,
not the only route.

## 2. Low-fidelity wireframes

### 2.1 Desktop — Home (≥ 1181 px)

```
┌──────────────────────────────────────────────────────────────────────┐
│ skip-link (hidden until focused)                                     │
├──────────────────────────────────────────────────────────────────────┤
│ [НН] Nurtugan Nursetov      Home Education Portfolio About Contact   │
│      KBTU · Info Systems                             ҚАЗ  РУС  [ENG] │  sticky
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│   01 · Personal site                       ┌───────────────────────┐ │
│   Nurtugan Nursetov                        │                       │ │
│   Information Systems student · KBTU       │   portrait photo      │ │
│   ─────────────────────────                │   (circle, 360 px)    │ │
│   Short introduction, two lines.           │                       │ │
│                                            └───────────────────────┘ │
│   [ View portfolio → ]   [ Contact me ]                              │
│                                                                      │
├──────────────────────────────────────────────────────────────────────┤
│  ┌────────────┐   ┌────────────┐   ┌────────────┐                    │
│  │ Education  │   │ Portfolio  │   │ About me   │   3 equal cards    │
│  │ 2 lines    │   │ 2 lines    │   │ 2 lines    │                    │
│  │ Read →     │   │ Read →     │   │ Read →     │                    │
│  └────────────┘   └────────────┘   └────────────┘                    │
├──────────────────────────────────────────────────────────────────────┤
│  Now — one line about current studies                                │
├──────────────────────────────────────────────────────────────────────┤
│  footer: © 2026 · e-mail · Telegram · Privacy        (single row)    │
└──────────────────────────────────────────────────────────────────────┘
```

### 2.2 Mobile — Home (≤ 620 px)

```
┌───────────────────────────────┐
│ [НН] Nurtugan      [☰ Menu]   │  sticky, 64 px
├───────────────────────────────┤
│  (menu closed by default)     │
│                               │
│  01 · Personal site           │
│  Nurtugan Nursetov            │
│  Information Systems          │
│  student · KBTU               │
│  ───────────────────          │
│  Short introduction,          │
│  three to four lines.         │
│                               │
│  ┌─────────────────────────┐  │
│  │   portrait photo        │  │  order: -1, above the text
│  └─────────────────────────┘  │
│                               │
│  [ View portfolio → ]         │  full-width buttons
│  [ Contact me ]               │
│                               │
├───────────────────────────────┤
│  ┌─────────────────────────┐  │
│  │ Education        Read → │  │  1 column
│  └─────────────────────────┘  │
│  ┌─────────────────────────┐  │
│  │ Portfolio        Read → │  │
│  └─────────────────────────┘  │
│  ┌─────────────────────────┐  │
│  │ About me         Read → │  │
│  └─────────────────────────┘  │
├───────────────────────────────┤
│  Now — one line               │
├───────────────────────────────┤
│  footer (stacked, centred)    │
└───────────────────────────────┘

Menu open:
┌───────────────────────────────┐
│ [НН] Nurtugan      [✕ Menu]   │  aria-expanded="true"
├───────────────────────────────┤
│  Home                         │
│  Education                    │
│  Portfolio                    │
│  About                        │
│  Contact                      │
│  ──────────────────────────   │
│  ҚАЗ   РУС   ENG              │
└───────────────────────────────┘
```

### 2.3 Desktop — inner page (Education as the example)

```
┌──────────────────────────────────────────────────────────────────────┐
│ header (identical on every page)                                     │
├──────────────────────────────────────────────────────────────────────┤
│  01                                                                  │
│  Education                          ← h1, one per page               │
│  My study path from school to university.                            │
│                                                                      │
│  ┌─ 01 ────────────────────────────────────────────────────────────┐ │
│  │ SCHOOL                                                          │ │
│  │ Secondary school No. 83                                         │ │
│  │ Kyzylorda region, Aral district                                 │ │
│  │ Secondary education.                                            │ │
│  └─────────────────────────────────────────────────────────────────┘ │
│  ┌─ 02 ────────────────────────────────────────────────────────────┐ │
│  │ 2025 — PRESENT                                                  │ │
│  │ Kazakh-British Technical University (KBTU)                      │ │
│  │ Almaty · Information Systems, bachelor's programme              │ │
│  └─────────────────────────────────────────────────────────────────┘ │
├──────────────────────────────────────────────────────────────────────┤
│ footer                                                               │
└──────────────────────────────────────────────────────────────────────┘
```

Portfolio and Contact use a card grid (3 columns ≥ 961 px, 2 columns
621–960 px, 1 column ≤ 620 px); About uses a two-column prose grid that
collapses to one column at 960 px.

### 2.4 Mobile — inner page

```
┌───────────────────────────────┐
│ header + [☰ Menu]             │
├───────────────────────────────┤
│  01                           │
│  Education                    │
│  My study path…               │
│                               │
│  ┌─ 01 ────────────────────┐  │
│  │ SCHOOL                  │  │
│  │ Secondary school No. 83 │  │
│  │ Kyzylorda region…       │  │
│  └─────────────────────────┘  │
│  ┌─ 02 ────────────────────┐  │
│  │ 2025 — PRESENT          │  │
│  │ KBTU                    │  │
│  │ Information Systems     │  │
│  └─────────────────────────┘  │
├───────────────────────────────┤
│ footer (stacked)              │
└───────────────────────────────┘
```

## 3. Language-switch sequence

The switcher is a set of ordinary links — it works with JavaScript disabled.

![Diagram 2 — rendered from the source below](evidence/diagrams/diagram-8568ec04ca.png)

*Diagram 2 — rendered. The editable Mermaid source follows.*

```mermaid
sequenceDiagram
    actor V as Visitor
    participant P as Page /ru/education.html
    participant JS as main.js
    participant LS as localStorage
    participant B as Build output

    V->>P: clicks "ENG"
    P->>JS: click on [data-lang-link="en"]
    JS->>LS: setItem("tsis.lang", "en")
    P->>B: navigate to /en/education.html
    B-->>V: same page, <html lang="en">, English copy
    Note over JS: On the gateway "/", main.js reads tsis.lang,<br/>then navigator.language, and redirects once.<br/>"/?choose=1" always shows the chooser.
```

## 4. Component diagram

![Diagram 3 — rendered from the source below](evidence/diagrams/diagram-33897f22a9.png)

*Diagram 3 — rendered. The editable Mermaid source follows.*

```mermaid
graph LR
    subgraph Authoring["Authoring (local)"]
        CJ["content/content.json<br/>single source of truth"]
        BP["tools/build.py<br/>renderer"]
        CL["tools/check_links.py<br/>static checks"]
        FF["tools/fetch_fonts.py<br/>one-off font download"]
        CJ --> BP
        BP --> CL
        FF --> FONTS
    end

    subgraph Output["public/ (deployed as-is)"]
        HTML["17 HTML pages<br/>kz/ ru/ en/ + / + 404"]
        CSS["assets/css/style.css<br/>assets/css/fonts.css"]
        JS["assets/js/main.js"]
        FONTS["assets/fonts/*.woff2<br/>12 files, self-hosted"]
        IMG["assets/img/*.svg"]
        SEO["sitemap.xml, robots.txt"]
        HTML --> CSS
        HTML --> JS
        HTML --> FONTS
        HTML --> IMG
        HTML --> SEO
    end

    subgraph Runtime["Visitor's browser"]
        NAV["HTML + CSS rendering"]
        MENU["Mobile menu<br/>(progressive enhancement)"]
        LANG["Language memory<br/>localStorage: tsis.lang"]
        HTML --> NAV
        JS --> MENU
        JS --> LANG
    end

    HOST["InfinityFree<br/>static hosting, HTTPS"] --> Runtime
    Output --> HOST
```

There is no server-side component, no database and no API: the deployed
artefact is a directory of static files.

## 5. Architecture

### 5.1 Repository layout

```
content/content.json      all user-facing text, three languages
tools/build.py            static site generator (Python 3, stdlib only)
tools/check_links.py      automated checks (links, metadata, privacy)
tools/fetch_fonts.py      one-off self-hosting of the two fonts
public/                   generated site — this is what gets deployed
  index.html              language gateway
  kz/ ru/ en/             5 pages per language
  404.html                custom error page
  assets/css|js|fonts|img
  sitemap.xml robots.txt
docs/                     requirements, design, tests, AI log
```

### 5.2 Build pipeline

1. `build.py` loads and validates `content/content.json`.
2. For each language it renders `head` (title, description, canonical,
   `hreflang` for `kk`/`ru`/`en`/`x-default`, Open Graph, JSON-LD), header
   (brand, navigation, language switcher), page body and footer.
3. Page bodies are produced by five functions (`page_home`,
   `page_education`, `page_portfolio`, `page_about`, `page_contact`) from the
   same data shape, which guarantees structural parity.
4. The build also writes the gateway, `404.html`, `sitemap.xml` and
   `robots.txt`, and prints a warning for every `"draft": true` item.
5. `check_links.py` then verifies the output: every local reference exists,
   one `h1`, `<title>`, description, `lang`, three `hreflang`s, no phone
   number, no visible `TODO`, no unknown external host.

### 5.3 Page structure (semantic)

```
body
├─ a.skip-link                     → #main
├─ header.site-header
│   ├─ a.brand                     (monogram + name + role)
│   ├─ button[data-nav-toggle]     aria-expanded, aria-controls="site-nav"
│   └─ nav#site-nav[data-nav]
│       ├─ ul.nav-list             (5 links, aria-current="page")
│       └─ ul.lang-list            (ҚАЗ / РУС / ENG, aria-current="true")
├─ main#main
│   ├─ header.page-head            h1 + lead
│   └─ section …                   cards / timeline / prose / contact grid
└─ footer.site-footer
```

### 5.4 Navigation model

- Five top-level pages; every page is reachable in **one click** from any
  other page (two from the gateway).
- The current page is marked with `aria-current="page"` and a visible accent.
- The language switcher always links to **the same page** in the other
  language, never to the home page.
- Below 1181 px the navigation becomes a drawer: `aria-expanded` is toggled,
  the menu closes on `Escape` (focus returns to the button), on link
  activation, on an outside click, and when the viewport grows past 1180 px.
- The footer repeats the contact links and the privacy link.

### 5.5 Language mechanism

| Layer | Mechanism |
|---|---|
| URLs | Directory prefix: `/kz/`, `/ru/`, `/en/` — real, shareable, indexable URLs |
| Markup | `<html lang="kk|ru|en">`, `<link rel="alternate" hreflang=…>` for all three plus `x-default` |
| Content | `content/content.json` → `content.kk / content.ru / content.en`, identical key structure |
| Switching | Plain `<a href>` between the three trees — no JavaScript needed |
| Memory | `localStorage["tsis.lang"]` is written on click; a small inline script in the gateway's `<head>` reads it (then `navigator.language`) and redirects **before the chooser is painted**, so the visitor never sees a flash of the wrong page |
| Escape hatch | `/?choose=1` always shows the language chooser |
| Failure mode | JavaScript disabled → the gateway shows three links; the site works normally |

### 5.6 Data storage

| Data | Where it lives | Why |
|---|---|---|
| Page text, metadata, contacts | `content/content.json` (build time) | One editable source, no duplication |
| Visitor's language preference | `localStorage["tsis.lang"]` | No cookie, no server, no personal data |
| Everything else | Nowhere | No database, no form, no analytics, no logs under the author's control |

The only persisted value is a three-letter language code. It never leaves the
browser and is not personal data.

### 5.7 Security and dependability

- HTTPS is provided by InfinityFree; the site itself has no mixed content
  (no external requests at all).
- No secrets, tokens or credentials in the repository; `.gitignore` excludes
  local artefacts. Hosting credentials are not part of the submission.
- No user input is processed, so there is no injection surface; the only
  dynamic values in HTML are escaped through `esc()` in the generator.
- External links use `rel="noopener"` (and `rel="me"` for identity links).
- Failure behaviour: unknown URL → `404.html` with links back to the three
  language homes; missing JavaScript → full content and navigation still
  work.
- Sources are backed up in Git and in a release archive.

## 6. Design decisions and trade-offs

### D-01 — Build-time generation from one JSON file

| Option | Pros | Cons |
|---|---|---|
| **Chosen:** `content.json` + Python generator | One source of truth; structural parity guaranteed; real URLs; plain HTML output | A build step before every deploy |
| Client-side i18n (JS dictionary) | No build step | Content invisible without JS; one `<html lang>`; poor SEO |
| 15 hand-written HTML files | No tooling | Duplicated markup; translations drift; edits in 15 places |

**Trade-off accepted:** a small local build step in exchange for guaranteed
three-language parity — the requirement most likely to fail silently.

### D-02 — Path-based languages instead of a cookie or query parameter

| Option | Pros | Cons |
|---|---|---|
| **Chosen:** `/kz/`, `/ru/`, `/en/` | Shareable and indexable URLs; correct `lang`; works without JS; `hreflang` is meaningful | Three copies of the page tree in the output |
| `?lang=ru` | One page tree | Bad SEO, ugly URLs, breaks when a link drops the parameter |
| Cookie-only switching | Invisible URLs | Requires JS and a server or a flash of the wrong language; bad for sharing |

**Trade-off accepted:** more files in `public/` (they are generated, not
maintained) in exchange for correct semantics and shareability.

### D-03 — Self-hosted fonts instead of Google Fonts CDN

| Option | Pros | Cons |
|---|---|---|
| **Chosen:** 12 woff2 files in `assets/fonts/` | No third-party request; works offline; privacy statement stays true; consistent rendering | +174 KB in the repository; fonts must be updated manually |
| Google Fonts `<link>` | Zero maintenance | Third-party request, IP disclosure, breaks the "no tracking" promise, fails behind some networks |

**Trade-off accepted:** repository size in exchange for privacy and
reliability. Only latin + cyrillic + cyrillic-ext subsets are kept; the
browser downloads only the subsets a page needs.

### D-04 — Plain CSS with design tokens instead of a framework

Bootstrap or Tailwind were allowed. Plain CSS was chosen because the site has
five simple page types, and a framework would add 30–300 KB plus a build
toolchain for no benefit. Tokens in `:root` (colours, spacing, radii, type
scale) keep the stylesheet maintainable and make the dark theme consistent.
**Trade-off:** no ready-made components — about 1 100 lines of CSS written and
reviewed by hand.

### D-05 — Dark theme as the only theme

The author asked for a dark visual style. A single theme keeps contrast
verification simple (every pair is measured once) and avoids a theme toggle
that would need its own persistence and testing. **Trade-off:** no light mode;
all contrast ratios were verified against the dark surfaces (text 16.25:1,
muted 7.0:1, dim 5.77:1, accent 8.8:1 — all above WCAG AA 4.5:1).

## 7. Reuse and licences

| Reused element | Author | Licence | How it is used |
|---|---|---|---|
| Inter (400/500/600) | Rasmus Andersson | SIL OFL 1.1 | Self-hosted woff2, latin + cyrillic subsets |
| Cormorant Garamond (600) | Christian Thalmann | SIL OFL 1.1 | Self-hosted woff2, display headings |
| Python standard library | Python Software Foundation | PSF licence | Build and check scripts |
| Design references (Mihail Eric, Lex Fridman, Karpathy) | — | — | Inspiration for layout only; no code, text or assets copied |

Everything else — HTML templates, CSS, JavaScript, SVG monograms, diagrams
and texts — was produced for this project and is MIT-licensed (see
`LICENSE`). The studio photograph on the home page was supplied by the author
and is published with his permission; it is not covered by the MIT licence and
must not be reused.

## 8. Accessibility design

- Landmarks: `header`, `nav`, `main`, `footer`; one `h1` per page and a
  descending heading order (`h1 → h2 → h3` only where nested).
- Skip link is the first focusable element and becomes visible on focus.
- Focus styles are explicit (`:focus-visible`, 2 px accent outline, 3 px
  offset); the menu is operable with `Enter`, `Space` and `Escape`.
- Contrast: all text pairs ≥ 4.5:1; the accent is used for links and never as
  the only carrier of meaning.
- `prefers-reduced-motion: reduce` disables transitions and transforms.
- Images are decorative SVGs with `aria-hidden="true"`; no informative image
  lacks a text alternative.
- The layout does not depend on JavaScript, colour or hover.

## 9. Responsive design

| Breakpoint | Behaviour |
|---|---|
| ≥ 1181 px | Horizontal navigation, 3-column card grid, 2-column prose |
| 961–1180 px | Navigation collapses into the drawer; cards stay 3 columns |
| 621–960 px | Hero becomes one column (sigil first), cards 2 columns, prose 1 column |
| ≤ 620 px | Single column everywhere, full-width buttons, smaller type scale, tighter spacing |

Verified with no horizontal scrolling at 360, 768 and 1280 px on all five
pages of all three languages (see `docs/04_Test_Plan.md`, TC-05).

---

# Part 4 — Requirements traceability (T6)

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
| Test cases | 19 | 18 | 1 (TC-17 partial: no Firefox/Safari; TC-18 closed with a second person's confirmation) |

No requirement is silently unmet: everything that is not yet verified is
listed with its blocker in `docs/04_Test_Plan.md` §8.

---

# Part 5 — Testing, security and quality (T6)

---

## 1. Scope

| In scope | Out of scope |
|---|---|
| 15 content pages (5 pages × 3 languages), gateway, 404 | Server-side code (there is none) |
| Navigation, language switching, mobile menu | User accounts and authentication |
| Responsiveness at 360 / 768 / 1280 px | Payment, analytics |
| Accessibility (WCAG 2.1 AA targets), metadata, SEO | Load testing (static files) |
| Links, assets, privacy checks | Post-deployment checks are recorded in `docs/06_Launch.md` §4 |

## 2. Environment

| Item | Value |
|---|---|
| OS | Windows 11 (10.0.26200) |
| Python | 3.15.2 |
| Browser (automated) | Chromium 158.0.8127.37 (in-app browser tool) |
| Browser (manual) | Chrome 158.0.8127.37, Edge 158.0.4370.45 |
| Server | `py -3 -m http.server 8123 --bind 127.0.0.1` in `public/` |
| Live site | <https://25b031441.freedev.app/> (InfinityFree, HTTPS) |
| Accessibility/SEO audit | Lighthouse 12.x (built into the browser tool) |
| Test data | None — the site has no forms, no accounts, no input |

The local server serves exactly the same files that will be uploaded to
InfinityFree, so local results transfer to the deployed site except for
hosting-specific behaviour (HTTPS certificate, 404 handling, compression).

## 3. Approach

1. **Automated static checks** — `tools/check_links.py` after every build:
   broken references, one `h1`, `<title>`, description, `lang`, three
   `hreflang`s, phone-number pattern, visible `TODO`, unexpected external
   hosts.
2. **Automated browser checks** — scripted Chromium: layout measurements at
   three widths on all pages, menu state transitions, language switching,
   console errors, gateway and 404 behaviour.
3. **Lighthouse** — accessibility, best-practices and SEO on all 15 pages.
4. **Manual review** — the author reads every page in three languages and
   checks the visual result, including the live site on his own phone; a
   second person opened the same site and confirmed that it works (TC-18).

## 4. Entry and exit criteria

- **Entry:** `py -3 tools/build.py` completes with no errors and no draft
  warnings.
- **Exit (met):** every automated test passes, Lighthouse accessibility ≥ 0.95
  on all pages, no open severity-1/2 defects.
- **Exit (not met):** the second-person pass is an informal confirmation
  rather than a task-by-task session (§8). Everything else is met: the
  real-device part passed (TC-18) and the post-deployment pass is complete
  (`docs/06_Launch.md` §4).

## 5. Test cases and results

Status: **PASS** = executed with the stated result; **PARTIAL** = executed with a
known gap; **PENDING** = planned but not executable in this environment.

| ID | Area | Covers | What was done | Expected | Actual | Status |
|---|---|---|---|---|---|---|
| TC-01 | Build integrity | NFR-04, NFR-10 | `py -3 tools/build.py` | 17 pages, no errors, no drafts | `Built 17 HTML pages for 3 languages` | PASS |
| TC-02 | Static checks | FR-10, FR-12, NFR-09 | `py -3 tools/check_links.py` | 0 problems | `OK: 17 HTML pages, no broken references, no privacy leaks` | PASS |
| TC-03 | Navigation | FR-01, NFR-06 | Opened all 15 pages, read the header nav and `aria-current` | 5 links on every page, current page marked | 5 links on every page; exactly one `aria-current="page"` per page | PASS |
| TC-04 | Language switch | FR-01, AC-03, AC-04 | On `/ru/about.html` clicked `ENG` | `/en/about.html`, `<html lang="en">`, same page | `/en/about.html`, `lang="en"`, `h1` = "About" | PASS |
| TC-05 | Responsiveness | FR-09, NFR-02, AC-10 | Rendered all 15 pages in 360, 768, 1280 px frames and compared `scrollWidth` with `innerWidth` | No horizontal overflow at any width | 45/45 page-width combinations: no overflow | PASS |
| TC-06 | Mobile menu | FR-09, AC-11 | At 360 px: clicked the toggle, read `aria-expanded`, pressed `Escape` | Opens, `aria-expanded="true"`, closes on Escape, focus returns to the button | Exactly that; menu height 351 px, focus returned to the toggle | PASS |
| TC-07 | Keyboard / skip link | NFR-01, AC-12 | Read the DOM focus order and the `.skip-link:focus` rule | Skip link is the first focusable element and becomes visible on focus | Skip link is first (`firstFocusable: true`); `:focus` sets `top: 12px` (from `-100px`); no other element precedes it | PASS |
| TC-08 | Colour contrast | NFR-01 | Computed WCAG ratios for every text/background pair; Lighthouse `color-contrast` | ≥ 4.5:1 | text 16.25, muted 7.00, dim 5.77, accent 8.80 — 0 Lighthouse findings | PASS |
| TC-09 | Accessibility audit | NFR-01 | Lighthouse on 15 pages | ≥ 0.95, no serious findings | 1.00 on all 15 pages, 0 failures | PASS |
| TC-10 | Metadata / SEO | FR-10, NFR-08 | Lighthouse SEO + manual read of `<head>` | Unique titles, descriptions, canonical, 3 `hreflang` + `x-default` | 1.00 on all 15 pages; titles unique; `sitemap.xml` and `robots.txt` present | PASS |
| TC-11 | Contact links | FR-07, FR-08, AC-08, AC-09 | Read the rendered links and their `rel` attributes on all three Contact pages | `mailto:` to the published address, `t.me/nurtu9` in a new tab, `noopener` set | `mailto:nurtugannursitov@gmail.com`; `https://t.me/nurtu9` with `rel="me noopener"`; both in all three languages | PASS |
| TC-12 | Error page | NFR-09 | Opened `/404.html` | Custom page, `h1` "404", links to the three languages | Title "404 — Page not found", one `h1`, links to `kz/`, `ru/`, `en/` | PASS |
| TC-13 | Gateway and language memory | FR-02 | Opened `/`, `/?choose=1`; set and cleared `localStorage["tsis.lang"]` | Gateway offers three languages; `?choose=1` always shows it; the stored choice is used without a visible flash | 3 gateway links; `?choose=1` bypasses the redirect; with `tsis.lang=kz` the root lands on `/kz/index.html`; the redirect runs from an inline `<head>` script, so the chooser is not painted | PASS |
| TC-14 | JavaScript disabled | NFR-07 | Removed the `js` class at 360, 768, 1280 px | Content readable, navigation reachable, no overflow | Navigation renders as a visible list (320 px tall at 360 px), no overflow, toggle hidden | PASS |
| TC-15 | Console and network | NFR-03, NFR-09 | Read the console and resource list on every page | 0 errors, 1 host only | 0 errors, 0 warnings; all requests to the site's own origin | PASS |
| TC-16 | Performance budget | NFR-03 | Cold load of `/en/index.html` (fresh origin) | ≤ 600 KB transferred | 145 KB total (HTML 7 KB, CSS 27 KB, JS 4 KB, 5 font files) | PASS |
| TC-17 | Cross-browser | NFR-07 | Chrome and Edge (same Chromium engine) | Identical rendering | Identical rendering, no console errors | PARTIAL — Firefox and Safari not available on this machine |
| TC-18 | Manual usability test | T6 (assignment) | 1) The author opened the live HTTPS site on his own phone and walked through Home, Education, Portfolio, Contact, the drawer and the language switch. 2) A second person (a friend of the author) opened the same live site on his own device and reported on 6 December that everything works | No blocking issue | Both passes found no defect. The second person's pass was informal: he confirmed that the site opens and works, but the five scripted tasks (find education, switch language, open a project, contact, read privacy) were not ticked off one by one, so the record says exactly that instead of inventing task-level results | PASS — real device by the author, plus a second person's confirmation |
| TC-19 | Deployed-site checks | T8, FR-11 | Opened the live HTTPS site: gateway, 15 pages, language switch, 404, sitemap, robots, console | Same results over HTTPS | 15/15 pages with correct `lang`/titles, 12 fonts, 0 console errors; 404 and sitemap served; root redirects to the browser language | PASS |

### 5.1 Lighthouse results (29 November 2026)

All 15 content pages were audited after the final build:

| Page | Accessibility | Best practices | SEO |
|---|---|---|---|
| `kz/index.html` | 1.00 | 1.00 | 1.00 |
| `kz/education.html` | 1.00 | 1.00 | 1.00 |
| `kz/portfolio.html` | 1.00 | 1.00 | 1.00 |
| `kz/about.html` | 1.00 | 1.00 | 1.00 |
| `kz/contact.html` | 1.00 | 1.00 | 1.00 |
| `ru/index.html` | 1.00 | 1.00 | 1.00 |
| `ru/education.html` | 1.00 | 1.00 | 1.00 |
| `ru/portfolio.html` | 1.00 | 1.00 | 1.00 |
| `ru/about.html` | 1.00 | 1.00 | 1.00 |
| `ru/contact.html` | 1.00 | 1.00 | 1.00 |
| `en/index.html` | 1.00 | 1.00 | 1.00 |
| `en/education.html` | 1.00 | 1.00 | 1.00 |
| `en/portfolio.html` | 1.00 | 1.00 | 1.00 |
| `en/about.html` | 1.00 | 1.00 | 1.00 |
| `en/contact.html` | 1.00 | 1.00 | 1.00 |

### 5.2 Responsive matrix (TC-05)

| Page | 360 px | 768 px | 1280 px |
|---|---|---|---|
| Home | no overflow, drawer | no overflow, drawer | no overflow, inline nav |
| Education | no overflow, drawer | no overflow, drawer | no overflow, inline nav |
| Portfolio | no overflow, drawer | no overflow, drawer | no overflow, inline nav |
| About | no overflow, drawer | no overflow, drawer | no overflow, inline nav |
| Contact | no overflow, drawer | no overflow, drawer | no overflow, inline nav |

The same matrix was executed for `kz/`, `ru/` and `en/` (45 measurements).
The navigation breakpoint was additionally probed at 1025, 1108, 1180, 1181,
1280 and 1440 px on the Russian pages (the longest labels): no overflow at any
width, the drawer appears up to 1180 px and the inline navigation from 1181 px.

## 6. Defects found and fixed

| ID | Found in | Defect | Severity | Fix | Re-test |
|---|---|---|---|---|---|
| D-01 | Lighthouse | Brand link had `aria-label="Name — Home"`, so the visible text was not part of the accessible name (`label-content-name-mismatch`) | 2 | Removed the `aria-label`, added a visually hidden "— Home" to the visible text | Lighthouse 1.00 |
| D-02 | Lighthouse | Heading order skipped a level: `h1 → h3` on Home cards and the Education timeline | 2 | Cards and timeline titles are now `h2`; class-based styling unchanged | Lighthouse 1.00 |
| D-03 | Lighthouse | Contact labels used `#7d7588` on `#15121b` = 4.2:1 | 2 | Token `--text-dim` raised to `#948ca3` (5.77:1 on surfaces) | Lighthouse 1.00 |
| D-04 | Font audit | Inter 400/500/600 were the same file, so 500/600 were synthesised (faux bold) | 3 | `fetch_fonts.py` now requests each weight separately; 12 distinct files | Hashes differ; `document.fonts.check()` true for 400 and 600 |
| D-05 | No-JS review | On screens ≤ 1180 px the navigation was hidden and only the JS toggle could open it | 2 | `js` class on `<html>`; drawer rules apply only with JS, otherwise the nav renders as a visible list | TC-14 passes at 360/768/1280 |
| D-06 | `check_links.py` | `meta.repo` still contained `TODO: add repository URL` and became visible in JSON-LD | 2 | Replaced with the public repository URL and added to `sameAs` | `check_links.py` passes |
| D-07 | Iteration 1 | Kicker repeated the `h1`; draft notes were visible; mobile menu was translucent; missing space before "→"; Russian pages used the Kazakh spelling; oversized mobile hero; nav wrapped at ~900 px | 2–3 | All fixed in iteration 1 (see `docs/ai/AI_LOG.md`, E05) | Re-checked at 360/768/1280 |
| D-08 | Final audit | Between 1025 and ~1167 px the desktop navigation of the Russian pages overflowed the viewport by up to 35 px (long labels: "Образование", "Портфолио", "Контакты") | 2 | The drawer breakpoint was raised from 1024 to 1180 px in CSS and in `main.js`; the inline navigation now needs 1167 px | Re-measured at 1025/1108/1180/1181/1280/1440 px: no overflow |

No severity-1 (blocking) defect is open.

## 7. Security and dependability checks

| Check | Method | Result |
|---|---|---|
| HTTPS | Live site opened over `https://`; certificate valid; no mixed content | MET — `https://25b031441.freedev.app/` loads with a valid certificate; `http://` is not yet redirected to `https://` (hosting panel setting, `docs/06_Launch.md` §4 item 10) |
| Input validation | No forms, no query parameters processed (except `?choose=1`, which is a boolean) | Not applicable; nothing is accepted or stored |
| Secrets | Repository scan (`.env`, keys, tokens) and `.gitignore` | None present |
| External links | `rel="noopener"` on all `target="_blank"` links | Present on all |
| Graceful failure | Unknown URL, JS disabled, storage blocked | 404 page, visible nav fallback, `try/catch` around `localStorage` |
| Backup | Git history + release archive | Repository with 6+ commits; archive at submission |
| Third parties | Resource list in DevTools | 1 host (own origin) |

## 8. Pending tests and why

| Test | Blocker | Plan |
|---|---|---|
| TC-18 — "another person" part | Closed on 6 December 2026: the author asked a friend to open the live site, and the friend reported that everything works. No defect was found. | Nothing to do. The report states that the second person's pass was an informal confirmation, not a task-by-task usability session, so no result is claimed beyond "the site opens and works" |
| TC-17 — Firefox / Safari | Not installed on this machine | Optional: repeat the smoke test in Firefox before submission |

TC-19 (deployed-site checks) was executed on 29 November 2026 and passed; the
full table is in `docs/06_Launch.md` §4. One hosting-level item remains open:
`http://` is not redirected to `https://` (a panel setting, not a code defect).

These are marked PENDING rather than PASS on purpose: an unexecuted test is
not evidence.

## 9. Evidence index

| Evidence | Where |
|---|---|
| Build and check output | terminal transcripts, `docs/ai/AI_LOG.md` (E05, E10–E12) |
| Lighthouse JSON/HTML reports | generated by the browser tool during this session (scores reproduced in §5.1) |
| Responsive measurements | §5.2 and the browser-tool session log |
| Screenshots of the live site | `docs/evidence/` (desktop, gateway, 404, 390 px phone-width render) |
| Defect fixes | commits in the Git history, one per logical change |
| AI prompts that produced the tests | `docs/ai/AI_LOG.md` |

---

# Part 6 — Deployment, launch evidence and reflection (T8)

**Status:** **DEPLOYED** — 29 November 2026, <https://25b031441.freedev.app/>

---

## 1. Target

| Item | Value |
|---|---|
| Host | InfinityFree, free plan |
| Domain | Free subdomain `25b031441.freedev.app` (matches `meta.domain`) |
| Transport | HTTPS (free certificate active) |
| Document root | `htdocs/` |
| Artefact | the contents of `public/` (17 HTML files + `assets/` + `sitemap.xml` + `robots.txt` + `.htaccess`) |
| Server runtime | none (static files only) |

## 2. Pre-flight (done locally)

- [x] `py -3 tools/build.py` — 17 pages, no errors, no drafts.
- [x] `py -3 tools/check_links.py` — 0 problems.
- [x] Lighthouse 1.00 accessibility / best practices / SEO on all 15 pages.
- [x] Responsive check at 360 / 768 / 1280 px on all pages.
- [x] No phone number, address, grades or documents in the output.
- [x] No third-party runtime requests.
- [x] `meta.domain` matches the registered subdomain.

## 3. Upload procedure (executed)

1. Registered at InfinityFree and created the free subdomain
   `25b031441.freedev.app`.
2. Opened the control panel → **Online File Manager**.
3. Deleted the default `index2.html` and the "files for your website should be
   uploaded here!" placeholder.
4. Uploaded the **contents** of `public/` into `htdocs/`: `index.html`,
   `404.html`, `kz/`, `ru/`, `en/`, `assets/`, `sitemap.xml`, `robots.txt` and
   the hidden `.htaccess` (UTF-8, custom 404, compression, cache headers).
5. Activated the free SSL certificate.
6. Opened the HTTPS URL and ran the checks in §4.

> Note: the first upload placed the `public` folder itself inside `htdocs`, so
> the site root had no `index.html`. The folder was opened, its contents moved
> up one level with the file manager's **Move** action, and the empty folder
> removed.

## 4. Post-deployment checks

| # | Check | Expected | Result |
|---|---|---|---|
| 1 | `https://25b031441.freedev.app/` over HTTPS | Gateway with three languages | **PASS** — gateway rendered, 3 links, valid certificate |
| 2 | Each language home page opens | `/kz/`, `/ru/`, `/en/` render | **PASS** — all three, correct titles |
| 3 | Language switch keeps the current page | same page in the other language | **PASS** — `/ru/education.html` → `/en/education.html`, `lang="en"`, `localStorage["tsis.lang"]="en"` |
| 4 | Kazakh letters render correctly | ә, ғ, қ, ң, ө, ү, һ, і without boxes | **PASS** — 12 font faces loaded, `lang="kk"` pages render |
| 5 | All 5 pages × 3 languages load with CSS, JS, fonts, favicon | no 404 in the network panel | **PASS** — 15/15 pages, 0 broken images, 12 fonts |
| 6 | Mobile layout on a narrow screen | no horizontal scroll, drawer works | **PASS** — the author opened the live site on his phone and the drawer, pages and language links work (TC-18); a 390 px render of two live pages is in `docs/evidence/07-mobile-390.png` (`scrollWidth` ≤ 390, drawer button visible) |
| 7 | Unknown URL shows the custom 404 page | 404 with three language links | **PASS** — `/does-not-exist-123` → title "404 — Page not found", 3 links (`docs/evidence/06-404.png`) |
| 8 | E-mail and Telegram links work | `mailto:` / new tab | **PASS** — correct `href`, `rel="me noopener"` (not clicked to avoid opening external apps) |
| 9 | No console errors | 0 errors | **PASS** — 0 on all 15 pages |
| 10 | HTTPS is enforced (`http://` redirects) | 301/302 to `https://` | **NOT ENABLED** — `http://` still answers 200; needs the hosting "force HTTPS" setting or a rewrite rule (§7) |
| 11 | `sitemap.xml` and `robots.txt` reachable | 200, correct domain | **PASS** — both served, sitemap uses the real domain |
| 12 | Returning visitor is redirected without a flash | stored choice wins, chooser not painted | **PASS** — re-checked live on 30 November: with `tsis.lang=en` the root landed directly on `/en/index.html` (`lang="en"`), and the inline script + `.redirecting` rule are present in the served files |

Root behaviour: opening `/` with an empty storage redirects to the browser's
language (`/ru/index.html` in the test browser); `/?choose=1` always shows the
chooser. Since the 2026-11-30 redeploy the redirect runs from a small inline
script in the gateway's `<head>`, so the chooser is not painted first and no
flash is visible. Re-checked on the live site on 30 November: with
`localStorage["tsis.lang"]="en"` the root opened `/en/index.html` directly.

## 5. Release record

| Field | Value |
|---|---|
| Public URL | <https://25b031441.freedev.app/> |
| Release commit | `0d55bec37dfe37a5f871da3c0699f90af5df120c` (`0d55bec`), tagged `v1.0` |
| Launch date | 2026-11-29; redeployed 2026-11-30 with the gateway fix |
| Latest deployment | 2026-12-06 - `public/` from `c78a7ee` (hero portrait) uploaded to `htdocs`: `kz/index.html`, `ru/index.html`, `en/index.html`, `assets/css/style.css`, new `assets/img/portrait.jpg`, `avatar.svg` removed. Checked live: `/ru/index.html` serves `<img class="hero-photo" src="../assets/img/portrait.jpg">` and the photograph renders. A later commit, `9442283`, points the structured data of the three home pages at the new repository; those three files still have to be re-uploaded with the `.htaccess` below |
| Repository | <https://github.com/nurtugannursitov-sudo/tsis01-site> — full history, tag `v1.0`. The hashes changed when the history was first exported from the local repository to GitHub, so the short ids written down before 6 December (`252448f`, `e1ffb2f`, …) map to the current ones (`0d55bec`, `c78a7ee`, …); the mapping table is in `docs/ai/AI_LOG.md` E23 |
| Commits after the release | documentation, the compliance matrix, the report and the evidence screenshots; `public/` changed once, for the portrait (E21) |
| Hosting limitations observed | no SSH; the file manager is the only upload path; InfinityFree answers non-browser clients with a JavaScript challenge (`aes.js`), so automated HTTP checks must use a real browser; HTTP is not redirected to HTTPS by default |
| Screenshots | `docs/evidence/` — seven files: desktop pages (home, education, portfolio, contact), gateway, 404 and a 390 px phone-width render; capture method and URLs in `docs/evidence/README.md`. Re-captured on 2026-12-06 from the updated deployment, so they show the portrait rather than the monogram of the 30 November build |

## 6. Reflection

The project started as a request for a personal website in three languages and
a PDF of requirements. The first real decision was not visual but structural:
how to keep Kazakh, Russian and English from drifting apart. Three options were
on the table — a JavaScript translation dictionary, fifteen hand-written HTML
files, or one content file with a small generator. The generator won because it
makes parity a property of the build instead of a promise, and because it
produces plain HTML with correct `lang` attributes and real URLs. That decision
shaped everything that followed: the content model, the link checker, the
sitemap and the language switcher all assume one source of truth.

The second decision was to publish less. The first draft contained a plausible
course list and an achievements block that the AI had invented to fill the
template. They looked convincing, which is exactly why they were dangerous: a
reviewer would have read them as facts. When the author confirmed he did not
want them, they were deleted rather than marked as drafts. The same rule
removed the phone number that appeared in the original message. The privacy
statement on the Contact page is therefore not decoration — it describes what
the code actually does.

Testing changed the product more than any other phase. Lighthouse found three
real accessibility defects (a mismatched accessible name, a skipped heading
level and a 4.2:1 contrast ratio), and each was fixed at the source. A font
audit showed that the three Inter weights were the same file, so bold text was
being synthesised; the downloader now fetches each weight separately. The most
interesting finding came from asking what happens with JavaScript disabled: on
a phone the navigation was hidden behind a button that could not work. The fix
— a `js` class on the root element with the drawer rules scoped to it — costs
three lines of CSS and keeps the menu reachable for everyone.

The AI was useful as a generator and as a reviewer, but not as an authority. It
produced the first version of every page in three languages, the build script,
the styles and the tests; it also produced the invented course list, the
placeholder repository URL and a README that claimed the site was already
deployed. Each of those was caught by reading the output or by a check that
fails loudly. The lesson is that the value of the assistant is proportional to
the quality of the constraints it is given: `AGENTS.md`, the content schema and
the link checker did more for correctness than any single prompt.

The last step was the one the assistant could not do: registering the hosting,
moving the files into `htdocs` through the browser file manager and waiting for
the certificate. The upload itself was uneventful, but two things only appeared
on the live server — HTTP was not redirected to HTTPS, and InfinityFree answers
non-browser clients with a JavaScript challenge, so a command-line check is not
proof. All fifteen pages, the custom 404, the sitemap and the language switch
were then verified in a real browser on the live domain, with twelve font files
loading and no console errors. The manual test with a second person is still
pending and is recorded as pending, not as done.

## 7. Known limitations and next steps

| Item | Impact | Action |
|---|---|---|
| HTTP is not redirected to HTTPS | A visitor can use an insecure URL | Checked on 2026-12-06: the server still answers `http://` with the page plus the anti-bot challenge, no redirect. The rule below is now in `public/.htaccess`; either upload it or switch on "force HTTPS" in the hosting panel, then re-test |
| Manual test with a second person | Assignment T6 asks for one other person | Closed on 6 December 2026: a friend opened the live site and confirmed that everything works. The confirmation was informal — no task-by-task results are claimed (TC-18) |
| No supervision checkpoint meetings | T1 asks for changes after each checkpoint | Recorded as "not held — self-review" in `docs/01_Requirements.md` §10, with what changed at every stage |
| Firefox and Safari not tested | NFR-07 partially verified | Smoke test in Firefox before submission |
| InfinityFree anti-bot challenge | Automated crawlers may be challenged | Hosting behaviour, outside the project's control; sitemap and robots are still served |
| No custom domain | Not required by the assignment | Not planned |

Optional rule for `public/.htaccess` (add, upload, then test both `http://` and
`https://`; remove it if the HTTPS version starts redirecting in a loop). Since
2026-12-06 this rule is already in `public/.htaccess`, so the fix is either the
hosting-panel switch or uploading that one file:

```apache
<IfModule mod_rewrite.c>
  RewriteEngine On
  RewriteCond %{HTTPS} !=on
  RewriteCond %{HTTP:X-Forwarded-Proto} !https
  RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [R=301,L]
</IfModule>
```

---

# Part 7 — AI workflow and agentic review (T7)

**Tool:** OpenCode desktop coding agent  
**Model:** DeepSeek V4.1 Flash Free (as reported by the tool)  
**Period:** 26 November — 3 December 2026

The full prompts, the summaries of what the assistant produced, the problems
found in its output and the verification of every fix are kept in
`docs/ai/AI_LOG.md` (24 exchanges, E01–E24). The complete request/response
pairs for ten exchanges are exported verbatim as
`03_AI_Evidence.pdf` by `py -3 tools/build_ai_evidence.py`; this part lists the
exchanges and the review decisions.

## E.1 Exchange index

| ID | Date | Stage | Topic |
|---|---|---|---|
| E01 | 2026-11-26 | Planning / requirements input | Assignment analysis and project setup |
| E02 | 2026-11-26 | Design | Architecture decision for three languages |
| E03 | 2026-11-26 | Implementation | Trilingual content model |
| E04 | 2026-11-26 | Implementation | Dark visual design and responsive CSS |
| E05 | 2026-11-26 | Testing / debugging | Visual review in a real browser (debugging) |
| E06 | 2026-11-26 | Review / maintainability | Repository documentation and agent instructions |
| E07 | 2026-11-27 | Refactoring / content iteration | Content structure change after author feedback |
| E08 | 2026-11-27 | Content / implementation | Portfolio projects added from the author's GitHub repository |
| E09 | 2026-11-27 | Content review | Removing unverified content after author decision |
| E10 | 2026-11-29 | Documentation / design | Content, privacy and design documentation (T2 / T3) |
| E11 | 2026-11-29 | Testing / debugging | Lighthouse audit and the defects it produced |
| E12 | 2026-11-29 | Refactoring / quality | Font instance bug (faux bold) |
| E13 | 2026-11-29 | Testing / progressive enhancement | Navigation with JavaScript disabled |
| E14 | 2026-11-29 | Review / privacy | Placeholder URL caught by the link checker |
| E15 | 2026-11-29 | Testing / debugging | Intermediate-width overflow found in the final audit |
| E16 | 2026-11-29 | Launch (T8) | Deployment to InfinityFree and live verification |
| E17 | 2026-11-30 | Debugging / UX fix | Removing the flash of the language chooser |
| E18 | 2026-11-30 | Review / compliance | Requirement-by-requirement audit before submission |
| E19 | 2026-11-30 | Review / evidence integrity | Clarifying the phone test and the checkpoints |
| E20 | 2026-12-03 | Documentation / submission packaging | Assembling the single submission report |
| E21 | 2026-12-06 | T7 evidence export, T8 launch verification | Replacing the hero monogram with the author's photograph |
| E23 | 2026-12-06 | T4/T8 source delivery | Publishing the source to its own GitHub repository |
| E24 | 2026-12-06 | T6 manual testing | Closing TC-18 with a second person's confirmation |

## E.2 Review decisions

The table below is the Task 7 record: five accepted suggestions, three
corrected and five rejected, each with the evidence that supports the
decision.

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

---


# Appendix A — Requirement-by-requirement compliance audit

**Public URL:** <https://25b031441.freedev.app/> (release `v1.0`, commit `0d55bec`)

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
| Exact initial prompt and the first usable output saved | MET | The initial prompt is verbatim in E01–E02 of `docs/ai/AI_LOG.md`; ten full request/response pairs, including the first working output, are exported verbatim in `03_AI_Evidence.pdf` (`docs/ai/03_AI_Evidence.md`) |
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
| Manual user testing with at least one other person | MET | The author opened the live site on his own phone and found no issues; a friend then opened the same site on his own device and confirmed on 6 December 2026 that everything works (TC-18). The second pass was informal — no task-by-task results are claimed, and the report says so |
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
| Release tagged or archived | MET | Tag `v1.0` (commit `0d55bec`); release archive prepared from `public/` |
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
| `01_Report.pdf` | MET | Assembled by `py -3 tools/build_report.py --pdf`, 47 pages, committed at the repository root |
| `02_Source` or repository link | MET | <https://github.com/nurtugannursitov-sudo/tsis01-site> — source, README, `AGENTS.md`, diagram source (Mermaid in Markdown), `LICENSE`, full history with tag `v1.0` |
| `03_AI_Evidence.pdf` | MET | Ten full request/response pairs exported from the session database by `py -3 tools/build_ai_evidence.py` (12 pages, `docs/ai/03_AI_Evidence.md`); phone number redacted |
| `04_Demo.txt` | MET | Public URL, commit `0d55bec`, launch date, no credentials needed, known limitations |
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

1. **HTTP→HTTPS redirect** — the rule is in `public/.htaccess`; upload that
   file or switch on "force HTTPS" in the InfinityFree panel, then re-run check
   10 in `docs/06_Launch.md`.
2. **Checkpoint entries** — recorded as "not held — self-review" in
   `docs/01_Requirements.md` §10; update only if a meeting actually happens.

Done since the previous revision: `01_Report.pdf` (47 pages) and
`03_AI_Evidence.pdf` (10 exchanges, 12 pages) are both exported and committed,
the portrait is live, the launch screenshots were re-captured, the source is
published at `tsis01-site`, and TC-18 was closed by a second person's
confirmation on 6 December.

---

# Appendix B — Submission checklist

rejected.

This file lists the four required submission items, what already exists in the
repository and what still has to be done outside it.

---

## 1. `01_Report.pdf`

The report must contain: requirements, backlog, ethics, design decisions,
diagrams, traceability, test evidence, launch evidence and a 400–600 word
reflection.

**Ready to export:** `docs/00_Report.md` is generated by
`py -3 tools/build_report.py` and already contains every section in the right
order, with the cover page, contents, AI-workflow summary and screenshots.
Open it in Typora, the VS Code "Markdown PDF" extension or Pandoc and export
to `01_Report.pdf`; no manual assembly is needed. The table below shows which
source each part came from.

| Section | Source in this repository | State |
|---|---|---|
| Requirements, stories, backlog | `docs/01_Requirements.md` | ready |
| Content, privacy, ethics | `docs/02_Content_Privacy_Ethics.md` | ready |
| Design, sitemap, wireframes, diagrams | `docs/03_Design.md` (Mermaid source, editable) | ready |
| Test plan, results, defects | `docs/04_Test_Plan.md` | ready (2 tests pending) |
| Traceability | `docs/05_Traceability.md` | ready |
| Requirement-to-evidence audit | `docs/08_Compliance_Matrix.md` | ready |
| Launch evidence | `docs/06_Launch.md` | ready (live); screenshots in `docs/evidence/` |
| Reflection (400–600 words) | `docs/06_Launch.md` §6 | ready (544 words) |

**To produce the PDF:** open `docs/00_Report.md` (already assembled) in any
editor that exports PDF and export. If you prefer to rebuild it by hand, the
order is the one above; the Mermaid blocks render in GitHub, GitLab, Obsidian,
Typora and VS Code (Mermaid extension) and are the editable diagram sources
required by the assignment.

## 2. `02_Source` / repository link

- Repository: `https://github.com/nurtugannursitov-sudo/tsis01-site`
- Contents: `content/`, `tools/`, `public/`, `docs/`, `README.md`,
  `AGENTS.md`, `LICENSE`, `04_Demo.txt`.
- The repository is public; no credentials are stored in it.
- The same link can be submitted instead of an archive; if an archive is
  required, zip the working tree without `public/` build caches.

## 3. `03_AI_Evidence.pdf`

- Source: `docs/ai/AI_LOG.md` — 24 exchanges (E01–E24), each with the exact
  user prompt, what the assistant produced, what was wrong, how it was
  verified.
- The exported file `03_AI_Evidence.pdf` (12 pages) holds **ten** full
  prompt/response pairs taken from the session database of the tool, covering
  the brief, the assignment PDF, the build, a scope correction, deployment,
  HTTPS, a defect report, testing and the portrait. Only the phone number is
  redacted. `docs/ai/03_AI_Evidence.md` is the editable source and
  `py -3 tools/build_ai_evidence.py` regenerates both files.
- It also contains the Task 7 review table (accepted / corrected / rejected
  suggestions) — see Part 7 of the report.

## 4. `04_Demo.txt`

- File: `04_Demo.txt` in the repository root.
- Public URL, final commit ID and launch date are filled in: the release commit
  is `0d55bec` and the `v1.0` tag points at it.
- No test credentials are needed: the site has no authentication.
- After every redeployment, re-upload `index.html`, `assets/js/main.js` and
  `assets/css/style.css` — the gateway fix lives in those three files.

---

## Before you submit

- [x] Register the InfinityFree account and the free subdomain.
- [x] Upload the **contents** of `public/` into `htdocs/` (including `.htaccess`).
- [x] Enable HTTPS and open the live site.
- [ ] Enable the HTTP→HTTPS redirect (panel setting) and re-test.
- [ ] Run the remaining post-deployment checks in `docs/06_Launch.md` §4 (item 10).
- [x] Capture the T8 screenshots (gateway, desktop pages, phone-width render,
      404) into `docs/evidence/`; listed in `docs/06_Launch.md` §5.
- [x] Run the "another person" part of TC-18 — a friend opened the live site on
      6 December 2026 and confirmed that everything works; recorded in
      `docs/04_Test_Plan.md` as an informal confirmation without task-level
      results.
- [x] Fill the supervision checkpoint table in `docs/01_Requirements.md` §10
      (recorded as "not held — self-review", with what changed at each stage).
- [x] Export `01_Report.pdf` from the generated `docs/00_Report.md`
      (committed at the repository root, 47 pages, rebuilt by
      `py -3 tools/build_report.py --pdf`).
- [x] Export `03_AI_Evidence.pdf` with the full answers
      (`py -3 tools/build_ai_evidence.py`, 10 exchanges, 12 pages).
- [x] Update `04_Demo.txt` with the real URL, commit ID and date.
- [ ] Do **not** include passwords, hosting credentials, e-mail passwords or
      private repository links.
- [ ] Check the submission format: exactly the four required items, PDF where
      PDF is required, `.txt` for the demo file.

## Current state in one line

The site is **live over HTTPS**, all automated and live checks pass, both PDFs
are exported, and the documentation is complete; **the HTTP→HTTPS redirect** is
the only remaining item.

---

# Appendix C — Launch screenshots

Captured on 30 November 2026 from the live HTTPS site with headless
Chrome 158. File names, viewports and what each shot proves are listed
in `docs/evidence/README.md`.

![Home page in English at 1280 px](evidence/01-home-en.png)

*Home page in English at 1280 px*

![Education page in Kazakh at 1280 px](evidence/02-education-kz.png)

*Education page in Kazakh at 1280 px*

![Portfolio page in Russian at 1280 px](evidence/03-portfolio-ru.png)

*Portfolio page in Russian at 1280 px*

![Contact page in English at 1280 px](evidence/04-contact-en.png)

*Contact page in English at 1280 px*

![Language gateway at 1280 px](evidence/05-gateway.png)

*Language gateway at 1280 px*

![Custom 404 page served by the host](evidence/06-404.png)

*Custom 404 page served by the host*

![Kazakh home and English contact pages at 390 × 844](evidence/07-mobile-390.png)

*Kazakh home and English contact pages at 390 × 844*