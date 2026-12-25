#!/usr/bin/env python3
"""Targeted reconnaissance for Bump, Mention and Chat Theme in Lite 542."""
from pathlib import Path
import json
import re

ROOTS = [Path("decoded"), Path("source-tree/assets")]
OUT = Path("chat-diagnostics")
OUT.mkdir(parents=True, exist_ok=True)
TEXT_SUFFIXES = {".smali", ".xml", ".json", ".txt", ".js", ".html", ".properties", ".yaml", ".yml"}
FEATURES = {
    "bump": re.compile(r"(?i)(?<![a-z0-9_])(bump|nudge)(?![a-z0-9_])"),
    "mention": re.compile(r"(?i)(user_mention|mention_user|mention_people|message_mention|tagged_user|(?<![a-z0-9_])mention(?![a-z0-9_]))"),
    "chat_theme": re.compile(r"(?i)(thread.?theme|chat.?theme|message.?theme|theme.?color|theme.?id|messenger.?theme)"),
}
OP_HINT = re.compile(r"(?i)(messag|thread|messenger|chat|theme|mention|bump|nudge)")
PATH_HINT = re.compile(r"(?i)(chat|messag|thread|inbox|composer|theme|mention)")
MAX_CONTEXT = 5000
counts = {key: 0 for key in FEATURES}
path_hits = set()
contexts = []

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
            tags = [name for name, pattern in FEATURES.items() if pattern.search(line)]
            if not tags:
                continue
            for tag in tags:
                counts[tag] += 1
            if len(contexts) < MAX_CONTEXT:
                start, end = max(0, i - 3), min(len(lines), i + 4)
                contexts.append((rel, i + 1, tags, lines[start:end], start + 1))

with (OUT / "keyword-context.txt").open("w", encoding="utf-8") as report:
    for rel, line_no, tags, lines, first in contexts:
        report.write(f"\n===== {rel}:{line_no} [{', '.join(tags)}] =====\n")
        for offset, line in enumerate(lines):
            report.write(f"{first + offset}: {line}\n")

# Persisted GraphQL operation names are useful clues even when operation bodies are absent.
operation_names = set()
for root in ROOTS:
    if not root.exists():
        continue
    for path in root.rglob("*persist*ids*.json"):
        try:
            data = json.loads(path.read_text(encoding="utf-8", errors="ignore"))
        except Exception:
            continue
        if isinstance(data, dict):
            for key, value in data.items():
                if isinstance(key, str) and OP_HINT.search(key):
                    operation_names.add(key)
                if isinstance(value, dict):
                    name = value.get("operation_name")
                    if isinstance(name, str) and OP_HINT.search(name):
                        operation_names.add(name)

(OUT / "chat-related-paths.txt").write_text(
    "\n".join(sorted(path_hits)) + "\n", encoding="utf-8"
)
(OUT / "persisted-chat-operations.txt").write_text(
    "\n".join(sorted(operation_names)) + "\n", encoding="utf-8"
)
summary = [
    "Targeted keyword matches:",
    *(f"{key}: {value}" for key, value in counts.items()),
    f"Path-name candidates: {len(path_hits)}",
    f"Persisted chat/message operation names: {len(operation_names)}",
    "Reconnaissance only; no chat behavior was patched.",
]
(OUT / "scan-summary.txt").write_text("\n".join(summary) + "\n", encoding="utf-8")
print("\n".join(summary))
