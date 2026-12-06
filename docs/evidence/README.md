# Launch evidence — screenshots

Captured on **6 December 2026** from the deployed site
<https://25b031441.freedev.app/> with headless Chrome 158
(`--headless=new`, `--virtual-time-budget=12000`, `--hide-scrollbars`,
`--force-prefers-reduced-motion`).
No image was edited; only the browser window size differs between shots.
The set replaces the 30 November captures, which showed the monogram before the
author's photograph was added to the home hero.

| File | Page | Viewport | What it proves |
|---|---|---|---|
| `01-home-en.png` | `/en/index.html` | 1280 × 1000 | Desktop layout, header navigation, language switcher with `ENG` marked, the author's portrait in the hero and the cards |
| `02-education-kz.png` | `/kz/education.html` | 1280 × 1000 | Kazakh tree with correct glyphs (ә, ғ, қ, ң, ө, ү, һ, і), timeline of school → KBTU |
| `03-portfolio-ru.png` | `/ru/portfolio.html` | 1280 × 1000 | Russian tree, project cards with technology tags, skills |
| `04-contact-en.png` | `/en/contact.html` | 1280 × 1000 | Contact channels and the privacy statement |
| `05-gateway.png` | `/?choose=1` | 1280 × 800 | The language gateway with three equal choices |
| `06-404.png` | `/does-not-exist-123` | 1280 × 800 | The custom 404 page served by the host (`.htaccess`) |
| `07-mobile-390.png` | `/kz/index.html` and `/en/contact.html` side by side | 390 × 844 each | Phone layout: drawer button visible, text wraps inside 390 px, `scrollWidth = 390` (375 when a classic scrollbar is shown), `overflow = false` |

## How `07-mobile-390.png` was made

Headless Chrome does not apply a mobile viewport from `--window-size` alone,
so the two pages were loaded in 390 × 844 iframes of a small local harness
(`tools/evidence/mobile-frame.html`), which also measures and prints
`scrollWidth` for each frame. The harness reports:

```
kz: innerWidth=390, scrollWidth=390, overflow=false
en: innerWidth=390, scrollWidth=390, overflow=false
```

To reproduce, from the repository root:

```powershell
py -3 -m http.server 8124
# open http://localhost:8124/tools/evidence/mobile-frame.html
```

The author also opened the site on his own phone (TC-20). A photograph from
that device can be added here if the reviewer wants non-emulated evidence.
