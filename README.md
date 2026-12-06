# Personal website — TSIS #01

A trilingual (Kazakh / Russian / English) personal website built as the
Teacher-Supervised Individual Study #01 for **AI-driven Software Engineering**
(Fall 2026, KBTU).

**Live site:** <https://25b031441.freedev.app/> *(InfinityFree, HTTPS)*
**Author:** Nurtugan Nursetov (Нұрсейтов Нұртуған), student ID 25B031441
**Stack:** plain HTML5, CSS3, vanilla JavaScript. No frameworks, no runtime dependencies.

---

## What is inside

| Path | Purpose |
|---|---|
| `content/content.json` | Single source of truth for all three languages |
| `tools/build.py` | Static site generator (Python 3, standard library only) |
| `public/` | Generated, deployable website (upload the **contents** of this folder to `htdocs`) |
| `docs/` | Assignment brief, requirements, design, tests, AI evidence |
| `docs/00_Report.md` | Generated report: all tasks in submission order, ready to export as `01_Report.pdf` |
| `docs/01_Requirements.md` | T1 — requirements, user stories, backlog |
| `docs/02_Content_Privacy_Ethics.md` | T2 — content inventory, data classification, risks |
| `docs/03_Design.md` | T3 — sitemap, wireframes, diagrams, design decisions |
| `docs/04_Test_Plan.md` | T6 — test cases, results, defects |
| `docs/05_Traceability.md` | T6 — acceptance criteria → test → result |
| `docs/06_Launch.md` | T8 — deployment procedure and release record |
| `docs/07_Submission_Checklist.md` | What to submit and what is still pending |
| `docs/08_Compliance_Matrix.md` | Every assignment bullet → evidence → status |
| `docs/evidence/` | Seven screenshots of the live site plus the capture notes |
| `docs/ai/AI_LOG.md` | AI-use record: prompts, outputs, problems, verification |
| `docs/ai/03_AI_Evidence.md` | Exported transcript for `03_AI_Evidence.pdf` |

`public/` is generated output. Do not edit it by hand — change
`content/content.json` or `tools/build.py` and rebuild.

## Requirements

- Python 3.10+ (only for the build step, not for the website itself)

## Build

```powershell
py -3 tools/build.py
```

The script regenerates `public/` and prints a list of content items that are
still drafts. It fails loudly if a page or a translation key is missing.

## Report

```powershell
py -3 tools/build_report.py
```

Regenerates `docs/00_Report.md`, the single Markdown file that holds every
assessed task in submission order (cover, contents, T1–T3, traceability,
tests, launch, AI workflow, compliance audit, checklist, screenshots). Export
it to PDF with Typora, the VS Code "Markdown PDF" extension or Pandoc; the
Mermaid diagrams stay editable text and the screenshots are linked relatively.

## AI evidence

```powershell
py -3 tools/build_ai_evidence.py
```

Reads the OpenCode session database (read-only), exports ten full
prompt/response pairs to `docs/ai/03_AI_Evidence.md` and prints
`03_AI_Evidence.pdf`. The author's phone number is redacted; nothing else is
edited.

## Local preview

```powershell
cd public
py -3 -m http.server 8123
```

Then open <http://127.0.0.1:8123/>. The root page redirects to the visitor's
language; append `?choose=1` to always see the language chooser.

## Project structure

```
kz/  ru/  en/          one folder per language, five pages each
  index.html           Home
  education.html       Education
  portfolio.html       Projects and skills
  about.html           Interests, plans
  contact.html         Contact channels and privacy statement
assets/css/style.css   design tokens, layout, responsive rules
assets/css/fonts.css   self-hosted @font-face declarations
assets/fonts/          Inter + Cormorant Garamond (woff2, latin/cyrillic subsets)
assets/js/main.js      mobile navigation, remembered language choice
assets/img/            favicon and avatar (SVG, no photos)
index.html             language gateway
404.html               custom error page
.htaccess              Apache config: UTF-8, custom 404, compression, caching
robots.txt sitemap.xml
```

## Language model

Each language has its own URL prefix (`/kz/`, `/ru/`, `/en/`) and a real
`<html lang>` value. Language switching is a plain link to the same page in
another language, so it works without JavaScript and preserves the visitor's
place. `hreflang` alternates and a canonical URL are emitted for every page.
The gateway redirects in an inline script before the chooser is painted, so a
returning visitor never sees the language page flash.

## Deployment (InfinityFree)

1. Create a free account and a free subdomain.
2. Upload the **contents of `public/`** into `htdocs/` (File Manager or FTP).
3. Make sure the HTTPS certificate is active and open the HTTPS URL.
4. Verify all three languages, every navigation path, assets and the 404 page.

Nothing in the site requires PHP, a database or server configuration.

## Content status

All published facts come from the author and are confirmed. The build prints a
warning for every item marked `"draft": true` in `content/content.json`; there
are currently **none**.

The course list and the achievements block were removed on the author's
request; the "learning portfolio" part of the assignment is covered by the
Portfolio page.

## Quality checks

```powershell
py -3 tools/check_links.py
```

Verifies that every local reference exists, every page has one `h1`, a title,
a description, a `lang` and three `hreflang` alternates, and that no phone
number, visible `TODO` or unexpected external host appears in the output.

Latest results: 17 pages, 0 problems; Lighthouse 1.00 accessibility /
best practices / SEO on all 15 content pages; no horizontal overflow at 360,
768 and 1280 px.

## License

Source code: MIT (see `LICENSE`). Fonts: SIL Open Font License 1.1
(Inter, Cormorant Garamond). No third-party images or components are used.
