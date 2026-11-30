# T6 — Test plan, executed tests and defects

**Project:** Personal website (TSIS #01, AI-driven Software Engineering, Fall 2026)
**Author:** Nurtugan Nursetov, 25B031441, KBTU, Information Systems
**Version:** 1.0 — 29 November 2026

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
   checks the visual result; a second person test is still pending (§8).

## 4. Entry and exit criteria

- **Entry:** `py -3 tools/build.py` completes with no errors and no draft
  warnings.
- **Exit (met):** every automated test passes, Lighthouse accessibility ≥ 0.95
  on all pages, no open severity-1/2 defects.
- **Exit (not met):** the manual test with a second person was not conducted
  (§8). The post-deployment pass is complete (`docs/06_Launch.md` §4).

## 5. Test cases and results

Status: **PASS** = executed with the stated result; **PARTIAL** = executed with a
known gap; **PENDING** = planned but not executable in this environment;
**NOT CONDUCTED** = the test was not performed and the gap is disclosed.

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
| TC-18 | Manual test with another person | T6 (assignment) | A second person uses the site on their own phone and reports issues | No blocking issue found | **Not conducted** — no second person was available before submission; the author re-checked the live site on his own phone and reports that everything works, which is TC-20, not TC-18 | NOT CONDUCTED |
| TC-19 | Deployed-site checks | T8, FR-11 | Opened the live HTTPS site: gateway, 15 pages, language switch, 404, sitemap, robots, console | Same results over HTTPS | 15/15 pages with correct `lang`/titles, 12 fonts, 0 console errors; 404 and sitemap served; root redirects to the browser language | PASS |
| TC-20 | Real phone check by the author | T8, AC-10, AC-11, NFR-02 | The author opened the live HTTPS site on his own phone and used the pages and the menu | Readable, navigable, no blocking defect | The author reports the site "works properly on the phone"; pages, menu and language links usable. Reported 30 November 2026 | PASS (author's report) |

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
| TC-18 — manual test with a second person | No second person was available. The author tested the live site on his own phone (TC-20, PASS) and found no issues. | If a classmate, friend or relative is available before 06.12.2026, one of them opens the site on a phone, performs five tasks (find education, switch language, open a project, contact, read privacy) and the result is recorded here. Otherwise the gap stays disclosed in the report, the launch document and §7 of this plan — the assignment asks for a **different** person, so the author's own check cannot replace it |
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
