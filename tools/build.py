#!/usr/bin/env python3
"""Static site generator for the TSIS #01 personal website.

Single source of truth: content/content.json
Output: public/  (deployable to InfinityFree htdocs as-is)

Usage:
    py -3 tools/build.py
"""

from __future__ import annotations

import html
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT_FILE = ROOT / "content" / "content.json"
OUT = ROOT / "public"
ASSETS = OUT / "assets"

FILE_NAMES = {
    "home": "index.html",
    "education": "education.html",
    "portfolio": "portfolio.html",
    "about": "about.html",
    "contact": "contact.html",
}

PAGE_ORDER = ["home", "education", "portfolio", "about", "contact"]

todo: list[str] = []


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def load_content() -> dict:
    with CONTENT_FILE.open(encoding="utf-8") as handle:
        return json.load(handle)


def href_for(prefix: str, page: str) -> str:
    return f"{prefix}/{FILE_NAMES[page]}" if prefix else FILE_NAMES[page]


def abs_url(domain: str, prefix: str, page: str) -> str:
    return f"https://{domain}/{prefix}/{FILE_NAMES[page]}" if prefix else f"https://{domain}/"


# ---------------------------------------------------------------- components


def render_head(
    *,
    title: str,
    description: str,
    lang: dict,
    page: str,
    domain: str,
    asset_prefix: str,
    canonical: str,
    langs: list[dict],
    json_ld: str = "",
) -> str:
    alternates = "\n".join(
        f'    <link rel="alternate" hreflang="{item["htmlLang"]}" href="{abs_url(domain, item["prefix"], page)}">'
        for item in langs
    )
    return f"""  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="author" content="{esc(lang["meta_name"])}">
  <meta name="color-scheme" content="dark">
  <script>document.documentElement.classList.add("js")</script>
  <link rel="canonical" href="{canonical}">
{alternates}
    <link rel="alternate" hreflang="x-default" href="https://{domain}/">
  <link rel="icon" href="{asset_prefix}assets/img/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{asset_prefix}assets/css/fonts.css">
  <link rel="stylesheet" href="{asset_prefix}assets/css/style.css">
  <script src="{asset_prefix}assets/js/main.js" defer></script>
{json_ld}"""


def render_header(lang: dict, page: str, langs: list[dict]) -> str:
    ui = lang["ui"]
    nav_items = []
    for key in PAGE_ORDER:
        current = ' aria-current="page"' if key == page else ""
        nav_items.append(
            f'          <li><a href="{FILE_NAMES[key]}"{current}>{esc(ui["nav"][key])}</a></li>'
        )
    nav_html = "\n".join(nav_items)

    lang_items = []
    for item in langs:
        current = ' aria-current="true"' if item["code"] == lang["code"] else ""
        lang_items.append(
            f'          <li><a href="../{item["prefix"]}/{FILE_NAMES[page]}"'
            f' lang="{item["htmlLang"]}" hreflang="{item["htmlLang"]}"'
            f' data-lang-link="{item["prefix"]}"{current}>'
            f'{esc(item["label"])}</a></li>'
        )
    lang_html = "\n".join(lang_items)

    return f"""  <a class="skip-link" href="#main">{esc(ui["skip"])}</a>
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="index.html">
        <span class="brand-mark" aria-hidden="true">{esc(lang["initials"])}</span>
        <span class="brand-text">
          <span class="brand-name">{esc(lang["meta_name"])}</span>
          <span class="brand-sub">KBTU · {esc(lang["brand_sub"])}</span>
        </span>
        <span class="visually-hidden">— {esc(ui["nav"]["home"])}</span>
      </a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="primary-nav"
              aria-label="{esc(ui["menu"])}" data-nav-toggle>
        <span class="nav-toggle-box" aria-hidden="true"><span></span></span>
      </button>
      <nav class="nav" id="primary-nav" aria-label="{esc(ui["menu"])}" data-nav>
        <ul class="nav-list">
{nav_html}
        </ul>
        <ul class="lang-list" aria-label="{esc(ui["language"])}">
{lang_html}
        </ul>
      </nav>
    </div>
  </header>"""


def render_footer(lang: dict, year: int) -> str:
    ui = lang["ui"]
    return f"""  <footer class="site-footer">
    <div class="container footer-inner">
      <div>
        <p class="footer-tagline">{esc(ui["footer"]["tagline"])}</p>
        <p class="footer-meta">© {year} {esc(lang["meta_name"])} · {esc(ui["footer"]["rights"])}</p>
      </div>
      <ul class="footer-links">
        <li><a href="mailto:{esc(lang["email"])}">{esc(lang["email"])}</a></li>
        <li><a href="https://t.me/{esc(lang["telegram"])}" rel="me noopener" target="_blank">Telegram</a></li>
        <li><a href="contact.html#privacy">{esc(ui["footer"]["privacy"])}</a></li>
      </ul>
    </div>
  </footer>"""


def render_layout(
    *,
    lang: dict,
    page: str,
    body: str,
    langs: list[dict],
    domain: str,
    year: int,
    json_ld: str = "",
) -> str:
    data = lang["pages"][page]
    prefix = lang["prefix"]
    title = f'{data["title"]} — {lang["meta_name"]}'
    return f"""<!DOCTYPE html>
<html lang="{lang["htmlLang"]}">
<head>
{render_head(
        title=title,
        description=data["description"],
        lang=lang,
        page=page,
        domain=domain,
        asset_prefix="../",
        canonical=abs_url(domain, prefix, page),
        langs=langs,
        json_ld=json_ld,
    )}
</head>
<body class="page-{page}">
{render_header(lang, page, langs)}
  <main id="main" class="container">
{body}
  </main>
{render_footer(lang, year)}
</body>
</html>
"""


# ---------------------------------------------------------------- pages


def page_home(lang: dict) -> str:
    data = lang["pages"]["home"]
    cards = []
    for card in data["cards"]:
        cards.append(
            f"""        <article class="card">
          <h2 class="card-title">{esc(card["title"])}</h2>
          <p class="card-text">{esc(card["text"])}</p>
          <a class="card-link" href="{FILE_NAMES[card["link"]]}">{esc(card["link_label"])}<span aria-hidden="true"> →</span></a>
        </article>"""
        )
    now_items = "".join(f"\n            <li>{esc(item)}</li>" for item in data["now"]["items"])
    return f"""    <section class="hero">
      <div class="hero-copy">
        <p class="kicker">{esc(data["kicker"])}</p>
        <h1 class="hero-title">{esc(data["title_big"])}</h1>
        <p class="hero-role">{esc(data["role"])}</p>
        <p class="lead">{esc(data["lead"])}</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="portfolio.html">{esc(data["cta_primary"])}</a>
          <a class="btn btn-ghost" href="contact.html">{esc(data["cta_secondary"])}</a>
        </div>
      </div>
      <div class="hero-sigil" aria-hidden="true">
        <svg viewBox="0 0 320 320" role="presentation" focusable="false">
          <defs>
            <radialGradient id="ember" cx="50%" cy="45%" r="55%">
              <stop offset="0%" stop-color="#f0b878" stop-opacity=".55"/>
              <stop offset="60%" stop-color="#c2703f" stop-opacity=".12"/>
              <stop offset="100%" stop-color="#c2703f" stop-opacity="0"/>
            </radialGradient>
          </defs>
          <circle cx="160" cy="160" r="150" fill="url(#ember)"/>
          <circle cx="160" cy="160" r="112" fill="none" stroke="#3a3143" stroke-width="1"/>
          <circle cx="160" cy="160" r="88" fill="none" stroke="#2b2433" stroke-width="1" stroke-dasharray="2 7"/>
          <circle cx="160" cy="160" r="58" fill="#141119" stroke="#4a3f56" stroke-width="1"/>
          <text x="160" y="176" text-anchor="middle" font-family="Cormorant Garamond, Georgia, serif"
                font-size="52" fill="#e9c9a0" letter-spacing="2">{esc(lang["initials"])}</text>
        </svg>
      </div>
    </section>

    <section class="cards" aria-label="{esc(lang["ui"]["nav"]["home"])}">
{chr(10).join(cards)}
    </section>

    <section class="now" aria-labelledby="now-title">
      <h2 class="now-title" id="now-title">{esc(data["now"]["label"])}</h2>
      <ul class="now-list">{now_items}
      </ul>
    </section>
"""


def page_education(lang: dict) -> str:
    data = lang["pages"]["education"]
    steps = []
    for index, item in enumerate(data["timeline"], start=1):
        steps.append(
            f"""        <li class="timeline-item">
          <span class="timeline-index" aria-hidden="true">{index:02d}</span>
          <div class="timeline-body">
            <p class="timeline-period">{esc(item["period"])}</p>
            <h2 class="timeline-title">{esc(item["title"])}</h2>
            <p class="timeline-place">{esc(item["place"])}</p>
            <p class="timeline-text">{esc(item["text"])}</p>
          </div>
        </li>"""
        )
    return f"""    <header class="page-head">
      <p class="kicker" aria-hidden="true">01</p>
      <h1 class="page-title">{esc(data["title"])}</h1>
      <p class="lead">{esc(data["lead"])}</p>
    </header>

    <ol class="timeline">
{chr(10).join(steps)}
    </ol>
"""


def page_portfolio(lang: dict) -> str:
    data = lang["pages"]["portfolio"]
    projects = []
    for project in data["projects"]:
        tags = "".join(f'<li class="tag">{esc(tag)}</li>' for tag in project["tags"])
        link = ""
        if project.get("link"):
            link = (
                f'\n          <a class="card-link" href="{esc(project["link"])}" rel="noopener" target="_blank">'
                f'{esc(project["link_label"])}<span aria-hidden="true"> ↗</span></a>'
            )
        projects.append(
            f"""        <article class="card project-card">
          <h3 class="card-title">{esc(project["title"])}</h3>
          <p class="card-text">{esc(project["text"])}</p>
          <ul class="tags" aria-label="Stack">{tags}</ul>{link}
        </article>"""
        )
    skills = "".join(f"\n            <li>{esc(item)}</li>" for item in data["skills"]["items"])
    return f"""    <header class="page-head">
      <p class="kicker" aria-hidden="true">02</p>
      <h1 class="page-title">{esc(data["title"])}</h1>
      <p class="lead">{esc(data["lead"])}</p>
    </header>

    <section class="section" aria-labelledby="projects-title">
      <h2 class="section-title" id="projects-title">{esc(data["projects_title"])}</h2>
      <div class="cards">
{chr(10).join(projects)}
      </div>
    </section>

    <section class="section" aria-labelledby="skills-title">
      <h2 class="section-title" id="skills-title">{esc(data["skills"]["title"])}</h2>
      <ul class="chips">{skills}
      </ul>
    </section>
"""


def page_about(lang: dict) -> str:
    data = lang["pages"]["about"]
    blocks = "".join(
        f"""        <article class="prose-card">
          <h2 class="prose-title">{esc(block["title"])}</h2>
          <p>{esc(block["text"])}</p>
        </article>"""
        for block in data["blocks"]
    )
    achievements = data.get("achievements")
    extra = ""
    if achievements and achievements.get("items"):
        items = "".join(f"\n            <li>{esc(item)}</li>" for item in achievements["items"])
        extra = f"""
    <section class="section" aria-labelledby="achievements-title">
      <h2 class="section-title" id="achievements-title">{esc(achievements["title"])}</h2>
      <ul class="chips">{items}
      </ul>
    </section>"""

    plans = "".join(f"\n            <li>{esc(item)}</li>" for item in data["plans"]["items"])
    plans_section = f"""
    <section class="section" aria-labelledby="plans-title">
      <h2 class="section-title" id="plans-title">{esc(data["plans"]["title"])}</h2>
      <ol class="plan-list">{plans}
      </ol>
    </section>"""

    return f"""    <header class="page-head">
      <p class="kicker" aria-hidden="true">03</p>
      <h1 class="page-title">{esc(data["title"])}</h1>
      <p class="lead">{esc(data["lead"])}</p>
    </header>

    <section class="section" aria-label="{esc(data["title"])}">
      <div class="prose">
{blocks}
      </div>
    </section>{plans_section}{extra}
"""


def page_contact(lang: dict) -> str:
    data = lang["pages"]["contact"]
    return f"""    <header class="page-head">
      <p class="kicker" aria-hidden="true">04</p>
      <h1 class="page-title">{esc(data["title"])}</h1>
      <p class="lead">{esc(data["lead"])}</p>
    </header>

    <section class="section" aria-labelledby="channels-title">
      <h2 class="section-title" id="channels-title">{esc(data["channels"]["title"])}</h2>
      <div class="contact-grid">
        <a class="contact-card" href="mailto:{esc(lang["email"])}">
          <span class="contact-label">{esc(data["channels"]["email_label"])}</span>
          <span class="contact-value">{esc(lang["email"])}</span>
        </a>
        <a class="contact-card" href="https://t.me/{esc(lang["telegram"])}" rel="me noopener" target="_blank">
          <span class="contact-label">{esc(data["channels"]["telegram_label"])}</span>
          <span class="contact-value">@{esc(lang["telegram"])}</span>
        </a>
      </div>
    </section>

    <section class="section privacy" id="privacy" aria-labelledby="privacy-title">
      <h2 class="section-title" id="privacy-title">{esc(data["privacy"]["title"])}</h2>
      <p class="privacy-text">{esc(data["privacy"]["text"])}</p>
    </section>
"""


PAGE_RENDERERS = {
    "home": page_home,
    "education": page_education,
    "portfolio": page_portfolio,
    "about": page_about,
    "contact": page_contact,
}


# ---------------------------------------------------------------- gateway / extras

# Runs before the chooser is painted: if the visitor already has a language
# (stored choice or browser language), the redirect happens without the
# "flash" of the language page. Kept as a plain string so the f-strings below
# do not have to escape every brace.
GATEWAY_REDIRECT = """  <script>
  (function () {
    try {
      if (new URLSearchParams(location.search).has("choose")) { return; }
      var stored = null;
      try { stored = localStorage.getItem("tsis.lang"); } catch (e) {}
      var target = null;
      if (stored === "kz" || stored === "ru" || stored === "en") {
        target = stored;
      } else {
        var browser = (navigator.language || "en").toLowerCase();
        if (browser.indexOf("kk") === 0 || browser.indexOf("kz") === 0) { target = "kz"; }
        else if (browser.indexOf("ru") === 0) { target = "ru"; }
      }
      if (target) {
        document.documentElement.className += " redirecting";
        location.replace(target + "/index.html");
      }
    } catch (e) {}
  })();
  </script>"""


def render_gateway(data: dict, langs: list[dict], year: int) -> str:
    meta = data["meta"]
    gateway = data["gateway"]
    items = []
    for item in langs:
        gateway_text = gateway[item["code"]]
        items.append(
            f"""        <li>
          <a class="gateway-link" href="{item["prefix"]}/index.html" lang="{item["htmlLang"]}" hreflang="{item["htmlLang"]}" data-lang-link="{item["prefix"]}">
            <span class="gateway-name">{esc(item["name"])}</span>
            <span class="gateway-code" aria-hidden="true">{esc(item["label"])}</span>
            <span class="visually-hidden">{esc(gateway_text["enter"])}</span>
          </a>
        </li>"""
        )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(meta["name"]["en"])} — Personal website</title>
  <meta name="description" content="Personal website of {esc(meta["name"]["en"])}, Information Systems student at KBTU.">
  <meta name="color-scheme" content="dark">
{GATEWAY_REDIRECT}
  <link rel="canonical" href="https://{meta["domain"]}/">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="assets/css/fonts.css">
  <link rel="stylesheet" href="assets/css/style.css">
  <script src="assets/js/main.js" defer></script>
</head>
<body class="gateway-body" data-gateway>
  <main class="gateway">
    <div class="gateway-card">
      <span class="brand-mark brand-mark-lg" aria-hidden="true">{esc(meta["initials"])}</span>
      <h1 class="gateway-title">{esc(gateway["en"]["title"])}</h1>
      <p class="gateway-text">{esc(gateway["en"]["text"])}</p>
      <ul class="gateway-langs">
{chr(10).join(items)}
      </ul>
    </div>
  </main>
  <noscript>
    <style>.gateway-langs a {{ opacity: 1; }}</style>
  </noscript>
</body>
</html>
"""


def render_404(data: dict, langs: list[dict]) -> str:
    meta = data["meta"]
    links = "".join(
        f'\n        <li><a href="{item["prefix"]}/index.html" lang="{item["htmlLang"]}">{esc(item["name"])}</a></li>'
        for item in langs
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>404 — Page not found</title>
  <meta name="description" content="This page does not exist. Choose Kazakh, Russian or English to continue.">
  <meta name="robots" content="noindex">
  <meta name="color-scheme" content="dark">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="assets/css/fonts.css">
  <link rel="stylesheet" href="assets/css/style.css">
</head>
<body class="gateway-body">
  <main class="gateway">
    <div class="gateway-card">
      <span class="brand-mark brand-mark-lg" aria-hidden="true">{esc(meta["initials"])}</span>
      <h1 class="gateway-title">404</h1>
      <p class="gateway-text">This page does not exist. Choose a language to continue:</p>
      <ul class="gateway-langs">{links}
      </ul>
    </div>
  </main>
</body>
</html>
"""


def render_robots(domain: str) -> str:
    return f"""User-agent: *
Allow: /

Sitemap: https://{domain}/sitemap.xml
"""


def render_sitemap(domain: str, langs: list[dict]) -> str:
    entries = [f"https://{domain}/"]
    for lang in langs:
        for page in PAGE_ORDER:
            entries.append(abs_url(domain, lang["prefix"], page))
    urls = "\n".join(f"  <url><loc>{url}</loc></url>" for url in entries)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{urls}
</urlset>
"""


def render_json_ld(meta: dict) -> str:
    payload = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": meta["name"]["en"],
        "alternateName": meta["name"]["ru"],
        "email": f"mailto:{meta['email']}",
        "url": f"https://{meta['domain']}/",
        "jobTitle": "Information Systems student",
        "affiliation": {
            "@type": "CollegeOrUniversity",
            "name": "Kazakh-British Technical University",
        },
        "sameAs": [
            f"https://t.me/{meta['telegram']}",
            meta["repo"],
        ],
    }
    return (
        '  <script type="application/ld+json">\n'
        + json.dumps(payload, ensure_ascii=False, indent=2)
        + "\n  </script>"
    )


# ---------------------------------------------------------------- build


def build() -> int:
    data = load_content()
    meta = data["meta"]
    langs = data["langs"]
    domain = meta["domain"]
    year = 2026

    if not OUT.exists():
        OUT.mkdir(parents=True)

    for lang in langs:
        lang_dir = OUT / lang["prefix"]
        lang_dir.mkdir(exist_ok=True)
        bundle = data["content"][lang["code"]]
        ctx = dict(lang)
        ctx["meta_name"] = meta["name"][lang["code"]]
        ctx["initials"] = meta["initials"]
        ctx["brand_sub"] = lang["brandSub"]
        ctx["email"] = meta["email"]
        ctx["telegram"] = meta["telegram"]
        ctx["ui"] = bundle["ui"]
        ctx["pages"] = bundle["pages"]
        for page in PAGE_ORDER:
            body = PAGE_RENDERERS[page](ctx)
            json_ld = render_json_ld(meta) if page == "home" else ""
            document = render_layout(
                lang=ctx,
                page=page,
                body=body,
                langs=langs,
                domain=domain,
                year=year,
                json_ld=json_ld,
            )
            (lang_dir / FILE_NAMES[page]).write_text(document, encoding="utf-8", newline="\n")

    (OUT / "index.html").write_text(render_gateway(data, langs, year), encoding="utf-8", newline="\n")
    (OUT / "404.html").write_text(render_404(data, langs), encoding="utf-8", newline="\n")
    (OUT / "robots.txt").write_text(render_robots(domain), encoding="utf-8", newline="\n")
    (OUT / "sitemap.xml").write_text(render_sitemap(domain, langs), encoding="utf-8", newline="\n")

    pages = len(langs) * len(PAGE_ORDER) + 2
    print(f"Built {pages} HTML pages for {len(langs)} languages into {OUT}")
    if todo:
        print("\nDraft content that still needs real data:")
        for item in dict.fromkeys(todo):
            print(f"  - {item}")
    return 0


if __name__ == "__main__":
    sys.exit(build())
