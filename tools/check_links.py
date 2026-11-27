#!/usr/bin/env python3
"""Static checks for the generated site (part of T6 automated testing).

Checks:
  * every local href/src points to an existing file
  * every page has exactly one <h1>, a <title>, a meta description and <html lang>
  * every page has the three hreflang alternates
  * no phone number, no "TODO" placeholder text in visible markup
  * no external http(s) requests except allowed contact links

Usage:
    py -3 tools/check_links.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
CONTENT = ROOT / "content" / "content.json"

SITE_DOMAIN = "https://" + json.loads(CONTENT.read_text(encoding="utf-8"))["meta"]["domain"]
ALLOWED_EXTERNAL = (
    "https://t.me/",
    SITE_DOMAIN,
    "https://github.com/nurtugannursitov-sudo/",  # author's public repositories
)

PHONE_PATTERN = re.compile(r"\+7[\s(]?\d{3}")
TODO_PATTERN = re.compile(r"\bTODO\b")


def check_file(path: Path) -> list[str]:
    problems: list[str] = []
    text = path.read_text(encoding="utf-8")
    rel = path.relative_to(PUBLIC).as_posix()

    # internal references
    for attr in ("href", "src"):
        for match in re.finditer(attr + r'="([^"]+)"', text):
            url = match.group(1)
            if url.startswith(("#", "mailto:", "tel:", "data:")):
                continue
            if url.startswith("http"):
                if not url.startswith(ALLOWED_EXTERNAL):
                    problems.append(f"{rel}: unexpected external URL {url}")
                continue
            target = (path.parent / url.split("#")[0].split("?")[0]).resolve()
            if not target.exists():
                problems.append(f"{rel}: broken reference {url}")

    # document invariants
    if len(re.findall(r"<h1\b", text)) != 1:
        problems.append(f"{rel}: expected exactly one <h1>")
    if "<title>" not in text:
        problems.append(f"{rel}: missing <title>")
    if 'name="description"' not in text:
        problems.append(f"{rel}: missing meta description")
    if not re.search(r'<html lang="[a-z]{2}"', text):
        problems.append(f"{rel}: missing or invalid <html lang>")

    # language alternates (gateway and 404 are exempt)
    if rel not in {"index.html", "404.html"}:
        for code in ("kk", "ru", "en"):
            if f'hreflang="{code}"' not in text:
                problems.append(f"{rel}: missing hreflang={code}")

    # privacy and placeholders
    if PHONE_PATTERN.search(text):
        problems.append(f"{rel}: phone-number pattern found")
    visible = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    if TODO_PATTERN.search(visible):
        problems.append(f"{rel}: visible TODO marker")

    return problems


def main() -> int:
    pages = sorted(PUBLIC.rglob("*.html"))
    problems: list[str] = []
    for page in pages:
        problems.extend(check_file(page))

    if problems:
        print(f"FAILED: {len(problems)} problem(s)")
        for problem in problems:
            print("  -", problem)
        return 1

    print(f"OK: {len(pages)} HTML pages, no broken references, no privacy leaks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
