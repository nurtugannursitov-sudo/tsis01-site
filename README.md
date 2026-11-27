# Personal website — TSIS #01

A trilingual (Kazakh / Russian / English) personal website built as the
Teacher-Supervised Individual Study #01 for **AI-driven Software Engineering**
(Fall 2026, KBTU).

**Live site:** https://25b031441.freedev.app *(InfinityFree, HTTPS)*
**Author:** Nurtugan Nursetov (Нұрсейтов Нұртуған), student ID 25B031441
**Stack:** plain HTML5, CSS3, vanilla JavaScript. No frameworks, no runtime dependencies.

---

## What is inside

| Path | Purpose |
|---|---|
| `content/content.json` | Single source of truth for all three languages |
| `tools/build.py` | Static site generator (Python 3, standard library only) |
| `public/` | Generated, deployable website (upload **this folder** to `htdocs`) |
| `docs/` | Assignment brief, requirements, design, tests, AI evidence |
| `docs/ai/AI_LOG.md` | AI-use record: prompts, outputs, problems, verification |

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
  about.html           Interests and hobbies
  contact.html         Plans, contacts, privacy statement
assets/css/style.css   design tokens, layout, responsive rules
assets/css/fonts.css   self-hosted @font-face declarations
assets/fonts/          Inter + Cormorant Garamond (woff2, latin/cyrillic subsets)
assets/js/main.js      mobile navigation, language memory, gateway redirect
assets/img/            favicon and avatar (SVG, no photos)
index.html             language gateway
404.html               custom error page
robots.txt sitemap.xml
```

## Language model

Each language has its own URL prefix (`/kz/`, `/ru/`, `/en/`) and a real
`<html lang>` value. Language switching is a plain link to the same page in
another language, so it works without JavaScript and preserves the visitor's
place. `hreflang` alternates and a canonical URL are emitted for every page.

## Deployment (InfinityFree)

1. Create a free account and a free subdomain.
2. Upload the **contents of `public/`** into `htdocs/` (File Manager or FTP).
3. Make sure the HTTPS certificate is active and open the HTTPS URL.
4. Verify all three languages, every navigation path, assets and the 404 page.

Nothing in the site requires PHP, a database or server configuration.

## Content status

Some content is still a draft and is flagged by `tools/build.py`:

- `education.subjects` — the real course list must be confirmed by the author.
- `about.achievements` — must be filled with real achievements and activities.

## License

Source code: MIT (see `LICENSE`). Fonts: SIL Open Font License 1.1
(Inter, Cormorant Garamond). No third-party images or components are used.
