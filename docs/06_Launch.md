# T8 — Deployment and launch

**Project:** Personal website (TSIS #01, AI-driven Software Engineering, Fall 2026)
**Author:** Nurtugan Nursetov, 25B031441, KBTU, Information Systems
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
| Manual test with a second person | Assignment T6 asks for one other person | The real-device test passed on the author's phone (TC-18); no second person was available, so the "another person" part is disclosed as uncovered instead of being claimed |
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
