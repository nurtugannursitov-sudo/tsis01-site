"""Assemble docs/00_Report.md from the task documents.

The report has to contain, in this order: requirements, backlog, ethics,
design decisions, diagrams, traceability, test evidence, launch evidence and
the reflection. The individual documents already hold those sections, so the
script concatenates them under part headings, demotes their headings by one
level and adds a cover page, a contents list, the AI-workflow summary and the
launch screenshots.

Run from the repository root:

    py -3 tools/build_report.py
"""

from __future__ import annotations

import base64
import hashlib
import re
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
OUT = DOCS / "00_Report.md"

PARTS = [
    ("Part 1 — Requirements baseline and Agile plan (T1)", "01_Requirements.md"),
    ("Part 2 — Content, privacy and ethics (T2)", "02_Content_Privacy_Ethics.md"),
    ("Part 3 — Software design and UML models (T3)", "03_Design.md"),
    ("Part 4 — Requirements traceability (T6)", "05_Traceability.md"),
    ("Part 5 — Testing, security and quality (T6)", "04_Test_Plan.md"),
    ("Part 6 — Deployment, launch evidence and reflection (T8)", "06_Launch.md"),
]

APPENDICES = [
    ("Appendix A — Requirement-by-requirement compliance audit", "08_Compliance_Matrix.md"),
    ("Appendix B — Submission checklist", "07_Submission_Checklist.md"),
]

COVER = """# Personal website — TSIS #01

**AI-driven Software Engineering, Fall 2026**  
**Kazakh-British Technical University**

| Field | Value |
|---|---|
| Author | Nurtugan Nursetov (Нұрсейтов Нұртуған) |
| Student ID | 25B031441 |
| Programme | Information Systems, KBTU |
| Public URL | <https://25b031441.freedev.app/> |
| Repository | <https://github.com/nurtugannursitov-sudo/tsis01-site> |
| Release | tag `v1.0`, commit `0d55bec` |
| Launch date | 29 November 2026 (redeployed 30 November with the gateway fix) |
| Stack | plain HTML5, CSS3, vanilla JavaScript; Python 3 only for the build |
| Languages | Kazakh (`lang="kk"`), Russian (`lang="ru"`), English (`lang="en"`) |
| AI tool | OpenCode desktop coding agent, DeepSeek V4.1 Flash Free |

## What this report contains

The report follows the assessed tasks in the order the assignment asks for:
requirements and backlog, content and ethics, design and diagrams,
traceability, test evidence, and launch evidence with the reflection. The
appendices add the requirement-by-requirement audit and the submission
checklist.

| Required element | Where it is |
|---|---|
| Requirements, user stories, acceptance criteria | Part 1, §6–§8 |
| Prioritised backlog and iterations | Part 1, §9 |
| Ethics, privacy and content inventory | Part 2 |
| Design decisions and trade-offs | Part 3, §6 |
| Diagrams (editable Mermaid source) | Part 3, §3–§4 |
| Traceability: criterion → test → result | Part 4 |
| Test evidence, defects and corrections | Part 5 |
| Launch evidence, limitations and reflection | Part 6 |
| AI workflow and agentic review | Part 7 |
| Compliance audit of every assignment bullet | Appendix A |

## How this document was produced

`py -3 tools/build_report.py` concatenates the Markdown sources from `docs/`
and demotes their headings, so the report can never drift from the documents
it summarises. The diagrams are rendered to PNG from their Mermaid source at
build time; the editable source is kept below each image and in
`docs/03_Design.md`. To make a PDF, open this file in any Markdown editor that
exports PDF (Typora, VS Code with a Markdown PDF extension, or Pandoc) and
export, or run `py -3 tools/build_report.py --pdf`, which prints it through the
local Chrome installation.

---

<div class="page-break"></div>

## Contents

{toc}

---

"""

AI_SECTION = """# Part 7 — AI workflow and agentic review (T7)

**Tool:** OpenCode desktop coding agent  
**Model:** DeepSeek V4.1 Flash Free (as reported by the tool)  
**Period:** 26 November — 3 December 2026

The full prompts, the summaries of what the assistant produced, the problems
found in its output and the verification of every fix are kept in
`docs/ai/AI_LOG.md` (23 exchanges, E01–E23). The complete request/response
pairs for ten exchanges are exported verbatim as
`03_AI_Evidence.pdf` by `py -3 tools/build_ai_evidence.py`; this part lists the
exchanges and the review decisions.

## E.1 Exchange index

{exchange_table}

## E.2 Review decisions

The table below is the Task 7 record: five accepted suggestions, three
corrected and five rejected, each with the evidence that supports the
decision.

{review_table}

---

"""


def read(name: str) -> str:
    return (DOCS / name).read_text(encoding="utf-8")


def strip_metadata(text: str) -> str:
    """Drop the per-document title and Project/Author/Version header lines."""
    pattern = re.compile(r"^\*\*(Project|Author|Version|Audited|Deadline):\*\*")
    lines = [line for line in text.splitlines() if not pattern.match(line)]
    if lines and lines[0].startswith("# "):
        lines = lines[1:]
    out: list[str] = []
    for line in lines:
        if line.strip() == "" and out and out[-1].strip() == "":
            continue
        out.append(line)
    return "\n".join(out).strip("\n")


def demote_headings(text: str) -> str:
    """Lower every Markdown heading by one level, but never inside code fences."""
    out: list[str] = []
    fence = False
    for line in text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("```"):
            fence = not fence
            out.append(line)
            continue
        if not fence:
            match = re.match(r"^(#{1,5}) (.*)$", line)
            if match:
                line = "#" * (len(match.group(1)) + 1) + " " + match.group(2)
        out.append(line)
    return "\n".join(out)


def ai_parts() -> tuple[str, str]:
    log = read("ai/AI_LOG.md")
    rows = []
    pattern = re.compile(
        r"^## (E\d+) — (.+?)\n(?:.*?\n)*?- \*\*Date:\*\* (\S+)\n- \*\*Stage:\*\* (.+)$",
        re.MULTILINE,
    )
    for match in pattern.finditer(log):
        ident, title, date, stage = match.groups()
        rows.append(f"| {ident} | {date} | {stage} | {title} |")
    table = "| ID | Date | Stage | Topic |\n|---|---|---|---|\n" + "\n".join(rows)

    review = re.search(
        r"## Review decisions \(Task 7\)\n(.*?)(?=\n## |\Z)", log, re.DOTALL
    )
    review_text = demote_headings(review.group(1).strip()) if review else ""
    return table, review_text


DIAGRAM_DIR = DOCS / "evidence" / "diagrams"
MERMAID_ENDPOINT = "https://mermaid.ink/img/"
BROWSER_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36"
)


def fetch_diagram(source: str) -> str | None:
    """Return a relative path to a rendered PNG, downloading it once."""
    digest = hashlib.sha1(source.encode("utf-8")).hexdigest()[:10]
    DIAGRAM_DIR.mkdir(parents=True, exist_ok=True)
    png = DIAGRAM_DIR / f"diagram-{digest}.png"
    if png.exists() and png.stat().st_size > 0:
        return f"evidence/diagrams/{png.name}"

    payload = base64.urlsafe_b64encode(source.encode("utf-8")).decode("ascii")
    url = f"{MERMAID_ENDPOINT}{payload}?type=png&bgColor=FFFFFF&width=1600"
    request = urllib.request.Request(
        url, headers={"User-Agent": BROWSER_UA, "Accept": "image/png,image/*,*/*"}
    )
    for attempt in range(4):
        try:
            with urllib.request.urlopen(request, timeout=45) as response:
                data = response.read()
        except Exception:  # noqa: BLE001 - offline build must still succeed
            time.sleep(3 * (attempt + 1))
            continue
        if data.startswith(b"\x89PNG"):
            png.write_bytes(data)
            return f"evidence/diagrams/{png.name}"
        time.sleep(3 * (attempt + 1))
    return None


def embed_diagrams(text: str) -> tuple[str, int]:
    """Put a rendered image in front of every Mermaid block, keeping the source."""
    out: list[str] = []
    block: list[str] = []
    inside = False
    index = 0
    rendered = 0
    for line in text.splitlines():
        if not inside and line.lstrip().startswith("```mermaid"):
            inside = True
            block = [line]
            continue
        if inside:
            block.append(line)
            if line.strip() == "```":
                inside = False
                index += 1
                source = "\n".join(block[1:-1])
                path = fetch_diagram(source)
                if path:
                    rendered += 1
                    out.append(f"![Diagram {index} — rendered from the source below]({path})")
                    out.append("")
                    out.append(f"*Diagram {index} — rendered. The editable Mermaid source follows.*")
                    out.append("")
                out.extend(block)
            continue
        out.append(line)
    return "\n".join(out), rendered


def evidence_section() -> str:
    images = [
        ("01-home-en.png", "Home page in English at 1280 px"),
        ("02-education-kz.png", "Education page in Kazakh at 1280 px"),
        ("03-portfolio-ru.png", "Portfolio page in Russian at 1280 px"),
        ("04-contact-en.png", "Contact page in English at 1280 px"),
        ("05-gateway.png", "Language gateway at 1280 px"),
        ("06-404.png", "Custom 404 page served by the host"),
        ("07-mobile-390.png", "Kazakh home and English contact pages at 390 × 844"),
    ]
    chunks = [
        "# Appendix C — Launch screenshots",
        "",
        "Captured on 30 November 2026 from the live HTTPS site with headless",
        "Chrome 158. File names, viewports and what each shot proves are listed",
        "in `docs/evidence/README.md`.",
        "",
    ]
    for name, caption in images:
        chunks.append(f"![{caption}](evidence/{name})")
        chunks.append("")
        chunks.append(f"*{caption}*")
        chunks.append("")
    return "\n".join(chunks)


def write_html(text: str) -> Path:
    """Render the Markdown to a printable HTML file (A4, print stylesheet)."""
    import markdown

    body = markdown.markdown(
        text,
        extensions=["tables", "fenced_code", "sane_lists"],
        output_format="html5",
    )
    css = """
    @page { size: A4; margin: 16mm 14mm; }
    html { color-scheme: light; }
    body { margin: 0; color: #1b1720; font-family: "Segoe UI", Arial, sans-serif;
           font-size: 10.5pt; line-height: 1.55; }
    h1 { font-size: 21pt; line-height: 1.2; margin: 0 0 14pt;
         page-break-before: always; }
    h1:first-of-type { page-break-before: avoid; }
    h2 { font-size: 14.5pt; margin: 20pt 0 8pt; page-break-after: avoid; }
    h3 { font-size: 12.5pt; margin: 16pt 0 6pt; page-break-after: avoid; }
    h4 { font-size: 11pt; margin: 12pt 0 4pt; page-break-after: avoid; }
    p, li { orphans: 3; widows: 3; }
    ul, ol { margin: 4pt 0 8pt; padding-left: 16pt; }
    ul ul { list-style: none; padding-left: 20pt; margin: 2pt 0; }
    ul ul li { margin: 1.5pt 0; }
    table { width: 100%; border-collapse: collapse; margin: 8pt 0 12pt;
            font-size: 8.8pt; }
    th, td { border: 1px solid #c9c2d4; padding: 3pt 5pt; vertical-align: top;
             text-align: left; }
    td:first-child { min-width: 42px; }
    .page-break { page-break-before: always; }
    th { background: #f1ecf8; }
    tr { page-break-inside: avoid; }
    code { font-family: Consolas, "Courier New", monospace; font-size: 9pt;
           background: #f4f1f8; padding: 0 2px; }
    pre { background: #f8f6fb; border: 1px solid #e0d9ea; border-radius: 3px;
          padding: 7pt 8pt; white-space: pre-wrap; word-break: break-word;
          font-size: 8pt; line-height: 1.4; page-break-inside: avoid; }
    pre code { background: none; padding: 0; font-size: 8pt; }
    img { max-width: 100%; max-height: 205mm; border: 1px solid #ddd;
          margin-top: 4pt; }
    img[alt^="Diagram"] { width: 100%; height: auto; border: 0; }
    blockquote { margin: 6pt 0 6pt 10pt; padding-left: 8pt;
                 border-left: 2px solid #cfc7dd; color: #443d4f; }
    hr { border: 0; border-top: 1px solid #ddd; margin: 14pt 0; }
    a { color: #7a4b16; text-decoration: none; }
    """
    html = (
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
        "<title>TSIS #01 — Personal website</title>\n"
        f"<style>{css}</style>\n</head>\n<body>\n{body}\n</body>\n</html>\n"
    )
    path = DOCS / "00_Report.html"
    path.write_text(html, encoding="utf-8", newline="\n")
    return path


def find_chrome() -> str | None:
    candidates = [
        shutil.which("chrome"),
        shutil.which("google-chrome"),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return str(candidate)
    return None


def write_pdf(html_path: Path) -> bool:
    browser = find_chrome()
    if not browser:
        print("PDF skipped: Chrome or Edge was not found on this machine.")
        return False
    pdf = ROOT / "01_Report.pdf"
    result = subprocess.run(
        [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf}",
            "--virtual-time-budget=20000",
            html_path.as_uri(),
        ],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0 or not pdf.exists():
        print("PDF failed:", (result.stderr or "").strip()[:400])
        return False
    size = pdf.stat().st_size / 1024
    print(f"Wrote {pdf.name} — {size:.0f} KB")
    return True


def build_toc(body: str) -> str:
    """Turn the part and section headings of the assembled body into a list."""
    entries: list[tuple[int, str]] = []
    fence = False
    for line in body.splitlines():
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        if line.startswith("# "):
            entries.append((1, line[2:].strip()))
        elif line.startswith("## "):
            entries.append((2, line[3:].strip()))

    out = []
    for level, title in entries:
        title = title.replace("*", "").replace("`", "")
        if level == 1:
            out.append(f"- **{title}**")
        else:
            out.append(f"    - {title}")
    return "\n".join(out)


def build() -> int:
    table, review = ai_parts()
    parts: list[str] = []
    for heading, filename in PARTS:
        parts.append(f"# {heading}\n")
        parts.append(strip_metadata(read(filename)))
        parts.append("\n---\n")
    parts.append(AI_SECTION.format(exchange_table=table, review_table=review))
    for heading, filename in APPENDICES:
        parts.append(f"# {heading}\n")
        parts.append(strip_metadata(read(filename)))
        parts.append("\n---\n")
    parts.append(evidence_section())
    body = "\n".join(parts).rstrip() + "\n"
    text = COVER.replace("{toc}", build_toc(body)) + body
    text, diagram_count = embed_diagrams(text)
    OUT.write_text(text, encoding="utf-8", newline="\n")

    words = len(re.findall(r"\w+", text))
    headings = len(re.findall(r"^#{1,6} ", text, re.MULTILINE))
    images = text.count("![")
    print(
        f"Wrote {OUT.relative_to(ROOT)} — {words} words, {headings} headings, "
        f"{images} images ({diagram_count} diagrams rendered)"
    )

    if "--pdf" in sys.argv:
        write_pdf(write_html(text))
    return 0


if __name__ == "__main__":
    raise SystemExit(build())
