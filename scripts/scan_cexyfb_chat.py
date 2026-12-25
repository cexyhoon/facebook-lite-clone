#!/usr/bin/env python3
"""Collect focused Facebook Lite 542 chat UI/action diagnostics for CexyFB."""
from pathlib import Path
import re

ROOTS = [Path("decoded"), Path("source-tree/assets")]
OUT = Path("chat-diagnostics")
OUT.mkdir(parents=True, exist_ok=True)

PATTERNS = [
    re.compile(r"bump|nudge", re.I),
    re.compile(r"mention|tagged_user|user_mention", re.I),
    re.compile(r"thread.?theme|chat.?theme|message.?theme|theme.?color", re.I),
    re.compile(r"messenger|thread.?view|inbox|chat.?head", re.I),
    re.compile(r"send.?message|message.?send|graphql|bloks", re.I),
]
PATH_HINT = re.compile(r"chat|messag|thread|inbox|composer|bloks|theme", re.I)
TEXT_SUFFIXES = {".smali", ".xml", ".json", ".txt", ".js", ".html", ".properties", ".yaml", ".yml"}
MAX_MATCHES = 2500
matches = 0
path_hits = set()

with (OUT / "keyword-context.txt").open("w", encoding="utf-8") as report:
    for root in ROOTS:
        if not root.exists():
            continue
        for path in root.rglob("*"):
            if not path.is_file():
                continue
            rel = str(path)
            if PATH_HINT.search(rel):
                path_hits.add(rel)
            if path.suffix.lower() not in TEXT_SUFFIXES:
                continue
            try:
                lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
            except OSError:
                continue
            for i, line in enumerate(lines):
                tags = [p.pattern for p in PATTERNS if p.search(line)]
                if not tags:
                    continue
                matches += 1
                if matches > MAX_MATCHES:
                    break
                start, end = max(0, i - 4), min(len(lines), i + 5)
                report.write(f"\n===== {rel}:{i+1} [{', '.join(tags)}] =====\n")
                for n in range(start, end):
                    report.write(f"{n+1}: {lines[n]}\n")
            if matches > MAX_MATCHES:
                break
        if matches > MAX_MATCHES:
            break

(OUT / "chat-related-paths.txt").write_text(
    "\n".join(sorted(path_hits)) + "\n", encoding="utf-8"
)
(OUT / "scan-summary.txt").write_text(
    f"Keyword context matches: {min(matches, MAX_MATCHES)}\n"
    f"Path-name candidates: {len(path_hits)}\n"
    "This is reconnaissance only; no chat behavior was patched.\n",
    encoding="utf-8",
)
print((OUT / "scan-summary.txt").read_text(encoding="utf-8"))
