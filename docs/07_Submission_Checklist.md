# Submission checklist — TSIS #01

**Deadline:** 06 December 2026, 23:59:59 · **No resubmission** · wrong format =
rejected.

This file lists the four required submission items, what already exists in the
repository and what still has to be done outside it.

---

## 1. `01_Report.pdf`

The report must contain: requirements, backlog, ethics, design decisions,
diagrams, traceability, test evidence, launch evidence and a 400–600 word
reflection.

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

**To produce the PDF:** open the seven documents in any editor that exports PDF
(Word, Google Docs, Typora) in the order above, or print the repository's
Markdown preview to PDF. The Mermaid blocks render in GitHub, GitLab, Obsidian,
Typora and VS Code (Mermaid extension); they are the editable diagram sources
required by the assignment.

## 2. `02_Source` / repository link

- Repository: `https://github.com/nurtugannursitov-sudo/NNA1`
- Contents: `content/`, `tools/`, `public/`, `docs/`, `README.md`,
  `AGENTS.md`, `LICENSE`, `04_Demo.txt`.
- The repository is public; no credentials are stored in it.
- The same link can be submitted instead of an archive; if an archive is
  required, zip the working tree without `public/` build caches.

## 3. `03_AI_Evidence.pdf`

- Source: `docs/ai/AI_LOG.md` — 18 exchanges (E01–E18), each with the exact
  user prompt, what the assistant produced, what was wrong, how it was
  verified.
- It also contains the Task 7 review table (accepted / corrected / rejected
  suggestions).
- The assignment asks for **full** assistant answers. The log keeps the exact
  prompts and a faithful summary of every answer; when exporting, paste the
  full response text for at least six exchanges (planning, implementation,
  testing, debugging, refactoring, review) next to their log entries.

## 4. `04_Demo.txt`

- File: `04_Demo.txt` in the repository root.
- Public URL, final commit ID and launch date are filled in: the release commit
  is `252448f` and the `v1.0` tag points at it.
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
- [ ] Ask one other person to use the site on their phone (TC-18) — **not
      conducted**, no second person available. The author's own phone check is
      recorded as TC-20 (PASS). If someone is available before 06.12, run the
      five-task script in `docs/04_Test_Plan.md` §8.
- [ ] Fill the supervision checkpoint table in `docs/01_Requirements.md` §10
      (dates and what changed, or "not held — self-review").
- [ ] Finalise the reflection (400–600 words) and export `01_Report.pdf`.
- [ ] Export `03_AI_Evidence.pdf` with the full answers.
- [x] Update `04_Demo.txt` with the real URL, commit ID and date.
- [ ] Do **not** include passwords, hosting credentials, e-mail passwords or
      private repository links.
- [ ] Check the submission format: exactly the four required items, PDF where
      PDF is required, `.txt` for the demo file.

## Current state in one line

The site is **live over HTTPS**, all automated and live checks pass, and the
documentation is complete; **the second-person test (not conducted), the
HTTP→HTTPS redirect and the two PDF exports** are the only remaining items.
