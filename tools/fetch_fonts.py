#!/usr/bin/env python3
"""Download and self-host the two project fonts.

The site must not make third-party requests, so the woff2 files are stored in
`public/assets/fonts/` and declared in `public/assets/css/fonts.css`.

Only the subsets that the site actually needs are kept:
  * latin    — English text
  * cyrillic — Russian and Kazakh text

Usage:
    py -3 tools/fetch_fonts.py
"""

from __future__ import annotations

import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONT_DIR = ROOT / "public" / "assets" / "fonts"
CSS_FILE = ROOT / "public" / "assets" / "css" / "fonts.css"

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)

# Google Fonts answers a multi-weight request with a single variable file
# (the same bytes for every weight), so each weight is requested on its own
# to get a real static instance. family query, local slug, weights to keep.
FAMILIES = [
    ("Cormorant+Garamond", "cormorant", ["600"]),
    ("Inter", "inter", ["400", "500", "600"]),
]
# Kazakh letters (ә, ғ, қ, ң, ө, ү, һ) live in the cyrillic-ext range,
# so both Cyrillic subsets are required.
SUBSETS = {"latin", "cyrillic", "cyrillic-ext"}


def fetch(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read()


def main() -> int:
    FONT_DIR.mkdir(parents=True, exist_ok=True)
    for old in FONT_DIR.glob("*.woff2"):
        old.unlink()

    blocks: list[str] = []
    for family, slug, weights in FAMILIES:
        for weight in weights:
            url = f"https://fonts.googleapis.com/css2?family={family}:wght@{weight}&display=swap"
            css = fetch(url).decode("utf-8")
            for subset, block in re.findall(r"/\* ([a-z-]+) \*/\s*(@font-face \{[^}]*\})", css):
                if subset not in SUBSETS:
                    continue
                source = re.search(r"url\((https://[^)]+)\)", block).group(1)
                name = f"{slug}-{weight}-{subset}.woff2"
                (FONT_DIR / name).write_bytes(fetch(source))
                blocks.append(block.replace(source, f"../fonts/{name}"))

    CSS_FILE.write_text("\n".join(blocks) + "\n", encoding="utf-8")
    files = sorted(FONT_DIR.glob("*.woff2"))
    total = sum(item.stat().st_size for item in files)
    print(f"Saved {len(files)} woff2 files ({total / 1024:.0f} KB) and {CSS_FILE.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
