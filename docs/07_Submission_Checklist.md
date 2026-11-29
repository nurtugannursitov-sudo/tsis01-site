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
| Launch evidence | `docs/06_Launch.md` | **blocked** — needs a real URL |
| Reflection (400–600 words) | `docs/06_Launch.md` §6 | draft, finalise after launch |

**To produce the PDF:** open the six documents in any editor that exports PDF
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

- Source: `docs/ai/AI_LOG.md` — 15 exchanges (E01–E15), each with the exact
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
- Public URL, final commit ID and launch date are marked **PENDING** and must
  be filled in after deployment.
- No test credentials are needed: the site has no authentication.

---

## Before you submit

- [ ] Register the InfinityFree account and the free subdomain.
- [ ] If the subdomain differs from `25b031441.freedev.app`, update
      `meta.domain` in `content/content.json`, rebuild and re-upload.
- [ ] Upload the **contents** of `public/` into `htdocs/`.
- [ ] Enable HTTPS and force the redirect.
- [ ] Run the 11 post-deployment checks in `docs/06_Launch.md` §4 and fill in
      the table.
- [ ] Ask one other person to use the site on their phone (TC-18); record what
      they found and fix anything blocking.
- [ ] Fill in the release record in `docs/06_Launch.md` §5.
- [ ] Finalise the reflection (400–600 words) and export `01_Report.pdf`.
- [ ] Export `03_AI_Evidence.pdf` with the full answers.
- [ ] Update `04_Demo.txt` with the real URL, commit ID and date.
- [ ] Do **not** include passwords, hosting credentials, e-mail passwords or
      private repository links.
- [ ] Check the submission format: exactly the four required items, PDF where
      PDF is required, `.txt` for the demo file.

## Current state in one line

The site, its documentation and all automated evidence are complete and
verified locally; **deployment, the second-person test and the PDF exports are
the only remaining work**, and all three need a human or an external account.
