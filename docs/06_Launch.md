# T8 — Deployment and launch

**Project:** Personal website (TSIS #01, AI-driven Software Engineering, Fall 2026)
**Author:** Nurtugan Nursetov, 25B031441, KBTU, Information Systems
**Status:** **NOT DEPLOYED YET** — the InfinityFree account has not been
created. Everything below is the prepared procedure and the record template;
no result in this file may be treated as evidence until it is filled in with a
real URL and date.

---

## 1. Target

| Item | Value |
|---|---|
| Host | InfinityFree, free plan |
| Domain | Free subdomain `25b031441.freedev.app` (to be confirmed at registration; the site uses this value in canonical, `hreflang`, `sitemap.xml` and JSON-LD) |
| Transport | HTTPS (InfinityFree free SSL) |
| Document root | `htdocs/` |
| Artefact | the contents of `public/` (17 HTML files + `assets/` + `sitemap.xml` + `robots.txt`) |
| Server runtime | none (static files only) |

## 2. Pre-flight (already done locally)

- [x] `py -3 tools/build.py` — 17 pages, no errors, no drafts.
- [x] `py -3 tools/check_links.py` — 0 problems.
- [x] Lighthouse 1.00 accessibility / best practices / SEO on all 15 pages.
- [x] Responsive check at 360 / 768 / 1280 px on all pages.
- [x] No phone number, address, grades or documents in the output.
- [x] No third-party runtime requests.
- [x] `meta.domain` matches the intended subdomain.

## 3. Upload procedure

1. Register at InfinityFree, create an account and a **free subdomain**
   (`25b031441.freedev.app` or the name actually assigned).
2. Open the control panel → **Online File Manager** (or connect with FTP using
   the credentials from the panel — never commit them).
3. Delete the default `htdocs/index2.html` placeholder.
4. Upload the **contents** of `public/` into `htdocs/` (not the `public`
   folder itself): `index.html`, `404.html`, `kz/`, `ru/`, `en/`, `assets/`,
   `sitemap.xml`, `robots.txt` and the hidden **`.htaccess`** (it enables
   UTF-8, the custom 404 page, compression and cache headers).
5. Enable the free SSL certificate and wait for it to become active.
6. Force HTTPS (control panel option or `.htaccess` redirect) so that the
   canonical URL and the `hreflang` targets are the HTTPS ones.
7. If the assigned subdomain differs from `25b031441.freedev.app`, update
   `meta.domain` in `content/content.json`, rebuild, re-upload, and re-run the
   link checker.

## 4. Post-deployment checks (to execute)

| # | Check | Expected | Result |
|---|---|---|---|
| 1 | `https://<domain>/` opens over HTTPS with a valid certificate | Gateway with three languages | _pending_ |
| 2 | Each language home page opens | `/kz/`, `/ru/`, `/en/` render | _pending_ |
| 3 | Language switch keeps the current page | same page in the other language | _pending_ |
| 4 | Kazakh letters (ә, ғ, қ, ң, ө, ү, һ, і) render correctly | no boxes, no fallback font | _pending_ |
| 5 | All 5 pages × 3 languages load with CSS, JS, fonts, favicon | no 404 in the network panel | _pending_ |
| 6 | Mobile layout at 360 px on a real phone | no horizontal scroll, drawer works | _pending_ |
| 7 | Unknown URL shows the custom 404 page | 404 with three language links | _pending_ |
| 8 | E-mail and Telegram links work | mail client / new tab | _pending_ |
| 9 | No console errors | 0 errors | _pending_ |
| 10 | HTTPS is enforced (`http://` redirects) | 301/302 to `https://` | _pending_ |
| 11 | `sitemap.xml` and `robots.txt` reachable | 200, correct domain | _pending_ |

## 5. Release record (to fill in)

| Field | Value |
|---|---|
| Public URL | _pending_ |
| Final commit ID | _pending_ |
| Release tag / archive | _pending_ |
| Launch date | _pending_ |
| Hosting limitations observed | _pending_ (expected: no SSH, file-count limits, free SSL renewal) |
| Screenshots | _pending_ (desktop + mobile, three languages) |

## 6. Reflection (draft — final version after launch)

> The reflection must be 400–600 words. The text below is a working draft
> based on the process so far; the last paragraph will be completed with the
> real deployment experience.

The project started as a request for "a personal website in three languages"
and a PDF of requirements. The first real decision was not visual but
structural: how to keep Kazakh, Russian and English from drifting apart. Three
options were on the table — a JavaScript translation dictionary, fifteen
hand-written HTML files, or one content file with a small generator. The
generator won because it makes parity a property of the build instead of a
promise, and because it produces plain HTML with correct `lang` attributes and
real URLs. That decision shaped everything that followed: the content model,
the link checker, the sitemap and the language switcher all assume one source
of truth.

The second decision was to publish less. The first draft contained a plausible
course list and an achievements block that the AI had invented to fill the
template. They looked convincing, which is exactly why they were dangerous: a
reviewer would have read them as facts. When the author confirmed he did not
want them, they were deleted rather than marked as drafts. The same rule
removed the phone number that appeared in the original message: the assignment
forbids it, and no design justifies publishing it. The privacy statement on the
Contact page is therefore not decoration — it describes what the code actually
does.

Testing changed the product more than any other phase. Lighthouse found three
real accessibility defects (a mismatched accessible name, a skipped heading
level, and a 4.2:1 contrast ratio), and each was fixed at the source rather
than suppressed. A font audit showed that the three Inter weights were the
same file, so bold text was being synthesised; the downloader now fetches each
weight separately. The most interesting finding came from asking what happens
with JavaScript disabled: on a phone the navigation was hidden behind a button
that could not work. The fix — a `js` class on the root element, with the
drawer rules scoped to it — costs three lines of CSS and keeps the menu
reachable for everyone.

The AI was useful as a generator and as a reviewer, but not as an authority.
It produced the first version of every page in three languages, the build
script, the styles and the tests; it also produced the invented course list,
the placeholder repository URL and a README that claimed the site was already
deployed. Each of those was caught by reading the output or by a check that
fails loudly. The lesson is that the value of the assistant is proportional to
the quality of the constraints it is given: `AGENTS.md`, the content schema and
the link checker did more for correctness than any single prompt.

What remains is the part that cannot be automated: registering the hosting,
uploading the release, checking the site on a real phone over HTTPS, and
watching one other person use it without help. Until that is done, the project
is a verified local build, not a launched website.
