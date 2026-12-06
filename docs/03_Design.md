# T3 — Design, architecture and diagrams

**Project:** Personal website (TSIS #01, AI-driven Software Engineering, Fall 2026)
**Author:** Nurtugan Nursetov, 25B031441, KBTU, Information Systems
**Version:** 1.0 — 29 November 2026

---

## 1. Sitemap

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
