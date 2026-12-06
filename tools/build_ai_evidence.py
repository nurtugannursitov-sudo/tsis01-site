"""Export the full prompt/response pairs for the AI-evidence PDF (T7).

The project was built in a single OpenCode session. The application keeps that
session in a local SQLite database; this script reads it (read-only), takes the
requested exchanges, and writes two files:

    docs/ai/03_AI_Evidence.md   — human-readable transcript
    03_AI_Evidence.pdf          — printable copy for the submission package

Only the text that a reader saw in the chat is exported: the user's message and
the assistant's text answers. Tool calls, file diffs and the system prompt are
left out; they are implementation detail, not the dialogue the assignment asks
for. Personal data that the assistant was asked not to publish (the author's
phone number) is redacted.

Run from the repository root:

    py -3 tools/build_ai_evidence.py            # Markdown and PDF
    py -3 tools/build_ai_evidence.py --md-only  # Markdown only
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import sqlite3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_MD = ROOT / "docs" / "ai" / "03_AI_Evidence.md"
OUT_HTML = ROOT / "docs" / "ai" / "03_AI_Evidence.html"
OUT_PDF = ROOT / "03_AI_Evidence.pdf"

DB = Path(os.path.expanduser("~")) / ".local" / "share" / "opencode" / "opencode.db"
SESSION = "ses_decdf8211ffe3KQmtw7zbvO0qI"

# (message id, why this exchange matters) — ids are stable, they are the
# primary keys in the session database.
EXCHANGES = [
    ("msg_218138996001batRKHZNYokrml", "The assignment PDF is given to the assistant and read"),
    ("msg_2182231dd00117e2pr2rDb1gYh", "The requirements brief: personal data, visual style, stack, and the decision to record AI evidence"),
    ("msg_21c0556b9001yRRCnAHe6gOaib", "Start of the build: content model, generator, first pages"),
    ("msg_21c1a7f510013LJXEkgJH7MLy7", "Scope correction: study start year is 2025, no course list or achievements published"),
    ("msg_223b1bfaa001yJc9c1t3paoA54", "Documentation, tests and the trilingual build"),
    ("msg_227bcd968001qB7Cr5sdWTdlUV", "Deployment to InfinityFree and the free SSL certificate"),
    ("msg_227c3694c001prT4LtXO6RKQ8B", "Where the SSL and redirect controls are in the hosting panel"),
    ("msg_22d34f3e7001ZjoSJwe7b9z1D2", "Defect report from the author: the language gateway flashes before it is answered"),
    ("msg_22d4e5ee20017lasWf3HGs2Lpc", "Test evidence: TC-18 on a real phone, checkpoints not held"),
    ("msg_2481f5954001uZ8YO3ZVh0bQTa", "The author replaces the hero monogram with his photograph"),
]

PHONE = re.compile(
    r"\+?7[\s\-()]*\d{3}[\s\-()]*\d{3}[\s\-]?\d{2}[\s\-]?\d{2}"
    r"|8[\s\-()]*747[\s\-()]*154[\s\-()]*87[\s\-()]*40"
)
REDACTED = "[phone number withheld]"


def connect() -> sqlite3.Connection:
    if not DB.exists():
        raise SystemExit(f"Session database not found: {DB}")
    conn = sqlite3.connect(f"file:{DB.as_posix()}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    return conn


def rows(conn: sqlite3.Connection) -> list[sqlite3.Row]:
    return list(
        conn.execute(
            "select id, type, seq, time_created, data from session_message "
            "where session_id = ? order by seq",
            (SESSION,),
        )
    )


def reply_after(all_rows: list[sqlite3.Row], index: int) -> tuple[str, str, str]:
    """Return (text, model, first timestamp) of the answer that follows a prompt."""
    chunks: list[str] = []
    model = ""
    stamp = 0
    for row in all_rows[index + 1:]:
        if row["type"] == "user":
            break
        if row["type"] != "assistant":
            continue
        data = json.loads(row["data"])
        meta = data.get("model") or {}
        if meta.get("id") and not model:
            model = f"{meta.get('providerID', '')}/{meta.get('id')}".strip("/")
        if not stamp:
            stamp = row["time_created"]
        for part in data.get("content") or []:
            if part.get("type") == "text" and (part.get("text") or "").strip():
                chunks.append(part["text"].strip())
    return "\n\n".join(chunks), model, stamp


def redact(text: str) -> str:
    return PHONE.sub(REDACTED, text)


def stamp(ms: int) -> str:
    if not ms:
        return "—"
    return dt.datetime.fromtimestamp(ms / 1000).strftime("%d.%m.%Y %H:%M")


def collect() -> list[dict]:
    conn = connect()
    all_rows = rows(conn)
    index = {row["id"]: i for i, row in enumerate(all_rows)}
    title = conn.execute(
        "select title from session_v2 where id = ?", (SESSION,)
    ).fetchone()
    out = []
    for msg_id, why in EXCHANGES:
        if msg_id not in index:
            raise SystemExit(f"Message {msg_id} is not in the session database")
        i = index[msg_id]
        row = all_rows[i]
        prompt = json.loads(row["data"])
        text = redact((prompt.get("text") or "").strip())
        answer, model, answered = reply_after(all_rows, i)
        answer = redact(answer)
        if not answer:
            answer = "_(no text answer was recorded for this request)_"
        out.append(
            {
                "id": msg_id,
                "ask": stamp(row["time_created"]),
                "answered": stamp(answered),
                "prompt": text,
                "answer": answer,
                "model": model or "opencode/deepseek-v4.1-flash-free",
                "why": why,
            }
        )
    print(f"Session: {title['title'] if title else SESSION}")
    return out


def markdown(items: list[dict]) -> str:
    total = sum(len(i["answer"]) for i in items)
    lines = [
        "# AI evidence — full prompt and response pairs",
        "",
        "**Project:** TSIS #01, personal website of Nurtugan Nursetov  ",
        "**Course:** AI-driven Software Engineering, Fall 2026, KBTU  ",
        f"**Exported:** {dt.date.today().isoformat()}  ",
        "**Tool:** OpenCode desktop coding agent (the same tool the site was built with)  ",
        "**Model:** DeepSeek V4.1 Flash Free, as reported by the tool  ",
        f"**Session:** `{SESSION}`  ",
        f"**Exchanges in this file:** {len(items)}  ",
        "",
        "## What this document is",
        "",
        "This is an export of real chat turns, not a retelling. Each section below",
        "contains a request the author typed and the assistant's answer to it,",
        "taken from the local session database that the OpenCode application",
        "writes while it works. The commands, file edits and test runs that the",
        "assistant performed between the turns are not reproduced here; what is",
        "shown is the conversation itself. The complete written record of all 24",
        "exchange groups, with the review decision for each, is",
        "`docs/ai/AI_LOG.md`, and the prompts are indexed in Part 7 of the report.",
        "",
        "Exactly one kind of text is changed:",
        "",
        f"- the author's phone number is replaced with `{REDACTED}`, because the",
        "  assignment forbids publishing it and this file is submitted;",
        "- nothing else is edited. Grammar, typos and language mixing in the",
        "  requests are the author's own.",
        "",
        "## How to reproduce this file",
        "",
        "```powershell",
        "py -3 tools/build_ai_evidence.py",
        "```",
        "",
        "The script reads the session database in read-only mode, selects the",
        "message ids listed in `EXCHANGES`, redacts the phone number and renders",
        "this Markdown and `03_AI_Evidence.pdf`. If the database or a message is",
        "missing, the script stops with an error instead of writing partial",
        "evidence.",
        "",
        "## Index",
        "",
        "| # | Sent | What it shows | Prompt (first line) |",
        "|---|---|---|---|",
    ]
    for n, item in enumerate(items, 1):
        first = item["prompt"].splitlines()[0][:90].replace("|", "\\|")
        lines.append(f"| {n} | {item['ask']} | {item['why']} | {first} |")
    lines += ["", "---", ""]

    for n, item in enumerate(items, 1):
        lines += [
            f"## Exchange {n} — {item['why']}",
            "",
            f"*Sent {item['ask']}; answered {item['answered']}; model "
            f"`{item['model']}`.*",
            "",
            "**Author:**",
            "",
            "```text",
            item["prompt"],
            "```",
            "",
            "**Assistant:**",
            "",
            item["answer"],
            "",
            "---",
            "",
        ]

    lines += [
        "## Summary",
        "",
        f"{len(items)} exchanges, {total:,} characters of assistant text.",
        "The assistant wrote the site's generator, the three language versions,",
        "the documentation and the tests in this session; the author supplied",
        "the requirements, the personal data, the project links and the photo,",
        "and reviewed the result on the live site. The division of work and the",
        "review decisions are recorded in `docs/ai/AI_LOG.md`.",
        "",
    ]
    return "\n".join(lines)


CSS = """
@page { size: A4; margin: 16mm 14mm; }
html { color-scheme: light; }
body { margin: 0; color: #1b1720; font-family: "Segoe UI", Arial, sans-serif;
       font-size: 10.5pt; line-height: 1.55; }
h1 { font-size: 20pt; line-height: 1.2; margin: 0 0 12pt; }
h2 { font-size: 13.5pt; margin: 18pt 0 8pt; page-break-after: avoid; }
p, li { orphans: 3; widows: 3; }
table { width: 100%; border-collapse: collapse; margin: 8pt 0 12pt; font-size: 8.6pt; }
th, td { border: 1px solid #c9c2d4; padding: 3pt 5pt; vertical-align: top; text-align: left; }
th { background: #f1ecf8; }
tr { page-break-inside: avoid; }
code { font-family: Consolas, "Courier New", monospace; font-size: 9pt;
       background: #f4f1f8; padding: 0 2px; }
pre { background: #f8f6fb; border: 1px solid #e0d9ea; border-left: 3px solid #b08968;
      border-radius: 3px; padding: 7pt 8pt; white-space: pre-wrap;
      word-break: break-word; font-size: 8.6pt; line-height: 1.45;
      page-break-inside: avoid; }
pre code { background: none; padding: 0; font-size: 8.6pt; }
hr { border: 0; border-top: 1px solid #ddd; margin: 14pt 0; }
blockquote { margin: 6pt 0 6pt 10pt; padding-left: 8pt;
             border-left: 2px solid #cfc7dd; color: #443d4f; }
h2 { page-break-before: auto; }
"""


def write_html(text: str) -> Path:
    import markdown

    body = markdown.markdown(
        text, extensions=["tables", "fenced_code", "sane_lists"], output_format="html5"
    )
    html = (
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        "<title>AI evidence — TSIS #01</title>\n"
        f"<style>{CSS}</style>\n</head>\n<body>\n{body}\n</body>\n</html>\n"
    )
    OUT_HTML.write_text(html, encoding="utf-8", newline="\n")
    return OUT_HTML


def find_chrome() -> str | None:
    import shutil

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
    result = subprocess.run(
        [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={OUT_PDF}",
            "--virtual-time-budget=20000",
            OUT_HTML.as_uri(),
        ],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0 or not OUT_PDF.exists():
        print("PDF failed:", (result.stderr or "").strip()[:400])
        return False
    print(f"Wrote {OUT_PDF.name} — {OUT_PDF.stat().st_size / 1024:.0f} KB")
    return True


def main() -> int:
    items = collect()
    text = markdown(items)
    OUT_MD.write_text(text, encoding="utf-8", newline="\n")
    words = len(re.findall(r"\w+", text))
    print(f"Wrote {OUT_MD.relative_to(ROOT)} — {len(items)} exchanges, {words} words")
    if "--md-only" not in sys.argv:
        write_pdf(write_html(text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
