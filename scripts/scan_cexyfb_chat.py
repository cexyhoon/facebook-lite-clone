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
    "bump": re.compile(r"(?i)(bump|unbump|nudge|longpressinbox)"),
    "mention": re.compile(r"(?i)(user_mention|mention_user|mention_people|message_mention|tagged_user|(?<![a-z0-9_])mention(?![a-z0-9_]))"),
    "chat_theme": re.compile(r"(?i)(thread.?theme|chat.?theme|message.?theme|theme.?color|theme.?id|messenger.?theme|themed.?color|color.?theme|chat.?background|thread.?background)"),
}
OP_HINT = re.compile(r"(?i)(messag|thread|messenger|chat|theme|mention|bump|unbump|nudge)")
PATH_HINT = re.compile(r"(?i)(chat|messag|thread|inbox|composer|theme|mention|nudge|bump)")
MAX_CONTEXT = 5000
counts = {key: 0 for key in FEATURES}
path_hits = set()
contexts = []
feature_methods = []
bundled_app_ids = set()
feature_event_strings = set()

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
        # Collect relevant Bloks route IDs and telemetry/event constants.
        if "BundledAppIdsImpl.smali" in rel:
            for line in lines:
                value = re.search(r'"([^"]+)"', line)
                if value and re.search(r"(?i)(messag|thread|chat|mention|bump|unbump|nudge|theme)", value.group(1)):
                    feature_event_strings.add(value.group(1))
        # Capture full Smali methods containing feature keywords; short line windows
        # are insufficient to identify the owning UI/action handler.
        if path.suffix.lower() == ".smali":
            for i, line in enumerate(lines):
                if "BundledAppIdsImpl.smali" in rel and "const-string" in line and re.search(r'(?i)(chat|messag|thread|mention|bump|nudge)', line):
                    value = re.search(r'"([^"]+)"', line)
                    if value:
                        bundled_app_ids.add(value.group(1))
                tags = [name for name, pattern in FEATURES.items() if pattern.search(line)]
                if not tags:
                    continue
                start = i
                while start >= 0 and not lines[start].lstrip().startswith(".method"):
                    start -= 1
                end = i
                while end < len(lines) and not lines[end].strip().startswith(".end method"):
                    end += 1
                if start >= 0 and end < len(lines):
                    feature_methods.append((rel, start + 1, tags, lines[start:end + 1]))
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

# Inventory Bloks assets and extract embedded action/route strings. Many Lite
# Bloks bundles are binary or minified and are not covered by text suffixes.
asset_inventory = []
asset_string_hits = []
asset_roots = [Path("source-tree/assets"), Path("decoded/assets")]
asset_pattern = re.compile(rb"(?i)(bump|unbump|nudge|mention|thread.?theme|chat.?theme|message.?theme|messaging\.thread\.screen|useraction|action\.selector)")
for asset_root in asset_roots:
    if not asset_root.exists():
        continue
    for asset in asset_root.rglob("*"):
        if not asset.is_file():
            continue
        try:
            size = asset.stat().st_size
            if size > 64 * 1024 * 1024:
                continue
            raw = asset.read_bytes()
        except OSError:
            continue
        if re.search(r"(?i)(bloks|messag|thread|chat|bundle|module)", str(asset)):
            asset_inventory.append(f"{asset}\t{size} bytes")
        for match in asset_pattern.finditer(raw):
            start = max(0, match.start() - 120)
            end = min(len(raw), match.end() + 180)
            snippet = raw[start:end].decode("utf-8", "replace")
            snippet = re.sub(r"[^\x20-\x7e\t]", " ", snippet)
            asset_string_hits.append((str(asset), match.group(0).decode("ascii", "replace"), snippet))
            if len(asset_string_hits) >= 12000:
                break
        if len(asset_string_hits) >= 12000:
            break
    if len(asset_string_hits) >= 12000:
        break
(OUT / "bloks-asset-inventory.txt").write_text("\n".join(sorted(set(asset_inventory))) + "\n", encoding="utf-8")
with (OUT / "bloks-embedded-action-strings.txt").open("w", encoding="utf-8") as report:
    seen_asset_hits = set()
    for asset, token, snippet in asset_string_hits:
        key = (asset, token, snippet)
        if key in seen_asset_hits:
            continue
        seen_asset_hits.add(key)
        report.write(f"\n===== {asset} [{token}] =====\n{snippet}\n")

# Capture the native Bloks route/action dispatch vocabulary and its owning Smali locations.
dispatch_strings = []
dispatch_pattern = re.compile(r'(?i)(bloks|useraction|action.?selector|route.?id|dispatch.?action|execute.?action|graphql.?mutation|thread.?screen)')
for root in ROOTS:
    if not root.exists():
        continue
    for path in root.rglob("*.smali"):
        try:
            for line_no, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
                if "const-string" not in line:
                    continue
                value = re.search(r'"([^"]+)"', line)
                if value and dispatch_pattern.search(value.group(1)):
                    dispatch_strings.append(f"{path}:{line_no}: {value.group(1)}")
        except OSError:
            continue
(OUT / "bloks-dispatch-strings.txt").write_text("\n".join(sorted(set(dispatch_strings))) + "\n", encoding="utf-8")

# Capture complete native Bloks bridge/action-dispatch methods, not only string constants.
# These methods show which action names are actually registered or executed locally.
bridge_method_pattern = re.compile(
    r"(?i)(MessagingBloksBridgeImpl|executeAction|execute_action|dispatchAction|"
    r"dispatch_action|ActionDispatcher|UserAction|user_action|action_selector|"
    r"actionSelector|BloksAction|bk\.action\.)"
)
bridge_methods = []
for root in ROOTS:
    if not root.exists():
        continue
    for path in root.rglob("*.smali"):
        try:
            lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            continue
        i = 0
        while i < len(lines):
            if not lines[i].lstrip().startswith(".method"):
                i += 1
                continue
            start = i
            while i < len(lines) and not lines[i].strip().startswith(".end method"):
                i += 1
            if i >= len(lines):
                break
            body = lines[start:i + 1]
            joined = "\n".join(body)
            if bridge_method_pattern.search(joined):
                bridge_methods.append((str(path), start + 1, body))
            i += 1

with (OUT / "bloks-dispatch-methods.txt").open("w", encoding="utf-8") as report:
    seen = set()
    for rel, line_no, body in bridge_methods:
        key = (rel, line_no)
        if key in seen:
            continue
        seen.add(key)
        report.write(f"\n===== {rel}:{line_no} =====\n")
        report.write("\n".join(f"{line_no + offset}: {line}" for offset, line in enumerate(body)))
        report.write("\n")

# Exact bridge hits are more useful than generic "action" keyword matches.
exact_bridge_hits = []
for root in ROOTS:
    if not root.exists():
        continue
    for path in root.rglob("*.smali"):
        try:
            lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            continue
        needles = ("MessagingBloksBridgeImpl", "fblite.bloks.messaging.useraction",
                   "useraction.logger", "dispatchActionOnVisibleScreen")
        hit_lines = [i for i, line in enumerate(lines) if any(n.lower() in line.lower() for n in needles)]
        if not hit_lines:
            continue
        for hit in hit_lines:
            start = hit
            while start >= 0 and not lines[start].lstrip().startswith(".method"):
                start -= 1
            end = hit
            while end < len(lines) and not lines[end].strip().startswith(".end method"):
                end += 1
            if start >= 0 and end < len(lines):
                exact_bridge_hits.append((str(path), start + 1, hit + 1, lines[start:end + 1]))

with (OUT / "bloks-exact-bridge-hits.txt").open("w", encoding="utf-8") as report:
    seen = set()
    for rel, method_line, hit_line, body in exact_bridge_hits:
        key = (rel, method_line)
        if key in seen:
            continue
        seen.add(key)
        report.write(f"\n===== {rel}: method line {method_line}, exact hit line {hit_line} =====\n")
        report.write("\n".join(f"{method_line + offset}: {line}" for offset, line in enumerate(body)))
        report.write("\n")

# Extract exact Messenger route-owning methods. A route in the bundled-ID registry
# is only a supported screen identifier; the method body shows where it is used.
route_pattern = re.compile(
    r"com\.bloks\.www\.fblite\.messaging\."
    r"(?:inbox\.screen|thread\.screen|thread\.settings|"
    r"thread\.message\.bottom\.sheet|thread\.settings\.[a-z.]+)"
)
route_methods = []
for root in ROOTS:
    if not root.exists():
        continue
    for path in root.rglob("*.smali"):
        try:
            lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            continue
        i = 0
        while i < len(lines):
            if not lines[i].lstrip().startswith(".method"):
                i += 1
                continue
            start = i
            while i < len(lines) and not lines[i].strip().startswith(".end method"):
                i += 1
            if i >= len(lines):
                break
            body = lines[start:i + 1]
            joined = "\n".join(body)
            hits = sorted(set(route_pattern.findall(joined)))
            if hits:
                route_methods.append((str(path), start + 1, hits, body))
            i += 1

with (OUT / "bloks-route-methods.txt").open("w", encoding="utf-8") as report:
    seen = set()
    for rel, line_no, hits, body in route_methods:
        key = (rel, line_no)
        if key in seen:
            continue
        seen.add(key)
        report.write(f"\n===== {rel}:{line_no} [{', '.join(hits)}] =====\n")
        report.write("\n".join(f"{line_no + offset}: {line}" for offset, line in enumerate(body)))
        report.write("\n")


# Resolve exact feature action-name references, without assuming numeric IDs
# are globally unique: the APK has multiple independent dispatcher ID namespaces.
action_names = (
    "bk.action.fblite.FetchLocalMentionSuggestions",
    "bk.action.fblite.msg.ExpireNewFriendBumpThread",
    "bk.action.fblite.msg.VerifyBumpedCommunityChatThreads",
    "msg.action.msyslite.MuteMention",
)
action_name_hits = []
feature_token_hits = []
token_pattern = re.compile(r"(?i)(bump|unbump|nudge|mention|chat.?theme|thread.?theme|message.?theme)")
byte_token_pattern = re.compile(rb"(bump|unbump|nudge|mention|chat.?theme|thread.?theme|message.?theme)", re.I)
for root in ROOTS:
    if not root.exists():
        continue
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        try:
            raw = path.read_bytes()
        except OSError:
            continue
        if path.suffix.lower() in TEXT_SUFFIXES:
            lines = raw.decode("utf-8", "ignore").splitlines()
            for line_no, line in enumerate(lines, 1):
                for action_name in action_names:
                    if action_name in line:
                        start_line = line_no - 1
                        while start_line >= 0 and not lines[start_line].lstrip().startswith(".method"):
                            start_line -= 1
                        end_line = line_no - 1
                        while end_line < len(lines) and not lines[end_line].strip().startswith(".end method"):
                            end_line += 1
                        body = lines[start_line:end_line + 1] if start_line >= 0 and end_line < len(lines) else [line]
                        action_name_hits.append((str(path), line_no, action_name, body))
                if token_pattern.search(line):
                    feature_token_hits.append(f"{path}:{line_no}: {line.strip()[:500]}")
        elif path.suffix.lower() not in {".apk", ".dex"}:
            # Search raw strings in bundled/opaque assets, preserving a small context window.
            for match in byte_token_pattern.finditer(raw):
                left, right = max(0, match.start() - 100), min(len(raw), match.end() + 160)
                snippet = raw[left:right].decode("utf-8", "replace")
                snippet = re.sub(r"[^\x20-\x7e\t]", " ", snippet)
                feature_token_hits.append(f"{path}: {snippet[:500]}")
                if len(feature_token_hits) >= 20000:
                    break
        if len(feature_token_hits) >= 20000:
            break

with (OUT / "feature-action-name-references.txt").open("w", encoding="utf-8") as report:
    seen = set()
    for rel, line_no, action_name, body in action_name_hits:
        key = (rel, line_no, action_name)
        if key in seen:
            continue
        seen.add(key)
        report.write(f"\n===== {rel}:{line_no} [{action_name}] =====\n")
        report.write("\n".join(body) + "\n")
with (OUT / "feature-token-occurrences.txt").open("w", encoding="utf-8") as report:
    report.write("\n".join(sorted(set(feature_token_hits))) + "\n")


# Follow local mention-handler references and action numeric IDs beyond the name registry.
mention_ref_pattern = re.compile(
    r"(?i)(getMentionsHandler|mMentionHandler|LX/0wN;|LX/3cf;|"
    r"updateDisplayedMentionsSuggestions|fblite_contact_mentions_data_module|"
    r"MentionsSuggestionData|NativeMentionHandler|MentionHandler)"
)
action_ids = {
    "0x58b4": "FetchLocalMentionSuggestions",
    "0x5ce1": "ExpireNewFriendBumpThread",
    "0x4a30": "VerifyBumpedCommunityChatThreads",
    "0x5690": "MuteMention",
}
mention_ref_methods = []
action_id_methods = []
theme_type_methods = []
for root in ROOTS:
    if not root.exists():
        continue
    for path in root.rglob("*.smali"):
        try:
            lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            continue
        i = 0
        while i < len(lines):
            if not lines[i].lstrip().startswith(".method"):
                i += 1
                continue
            start = i
            while i < len(lines) and not lines[i].strip().startswith(".end method"):
                i += 1
            if i >= len(lines):
                break
            body = lines[start:i + 1]
            joined = "\n".join(body)
            if mention_ref_pattern.search(joined):
                mention_ref_methods.append((str(path), start + 1, body))
            found_ids = [f"{ident}={name}" for ident, name in action_ids.items()
                         if re.search(re.escape(ident), joined)]
            if found_ids:
                action_id_methods.append((str(path), start + 1, found_ids, body))
            if re.search(r"(?i)(ThemedColorDrawable|ThemedColorUtils|chat.?theme|thread.?theme|message.?theme)", joined):
                theme_type_methods.append((str(path), start + 1, body))
            i += 1

def write_method_report(filename, entries, label):
    with (OUT / filename).open("w", encoding="utf-8") as report:
        seen = set()
        for entry in entries:
            rel, line_no, *rest = entry
            body = rest[-1]
            extra = rest[0] if len(rest) > 1 else None
            key = (rel, line_no)
            if key in seen:
                continue
            seen.add(key)
            report.write(f"\n===== {rel}:{line_no} [{extra if extra else label}] =====\n")
            report.write("\n".join(f"{line_no + offset}: {line}" for offset, line in enumerate(body)))
            report.write("\n")

write_method_report("mention-handler-reference-methods.txt", mention_ref_methods, "mention handler")
write_method_report("feature-action-id-references.txt", action_id_methods, "action id")
write_method_report("chat-theme-type-methods.txt", theme_type_methods, "theme type")


# Trace mention selection/composer integration and resolve Static-DI action factories.
mention_callsites = []
mention_core_methods = []
bump_di_mapping = []
bump_action_classes = set()
for root in ROOTS:
    if not root.exists():
        continue
    for path in root.rglob("*.smali"):
        try:
            lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            continue
        if path.name == "3cf.smali":
            i = 0
            while i < len(lines):
                if not lines[i].lstrip().startswith(".method"):
                    i += 1
                    continue
                start = i
                while i < len(lines) and not lines[i].strip().startswith(".end method"):
                    i += 1
                if i < len(lines):
                    mention_core_methods.append((str(path), start + 1, lines[start:i + 1]))
                i += 1
            continue
        i = 0
        while i < len(lines):
            if not lines[i].lstrip().startswith(".method"):
                i += 1
                continue
            start = i
            while i < len(lines) and not lines[i].strip().startswith(".end method"):
                i += 1
            if i >= len(lines):
                break
            body = lines[start:i + 1]
            joined = "\n".join(body)
            if re.search(r"(?i)(getMentionHandler|LX/3cf;->|LX/3cf;-><init>|LiteEditTextView;->getMentionHandler)", joined):
                mention_callsites.append((str(path), start + 1, body))
            i += 1

    # X/2ZG is a Static-DI factory. Resolve each action ID's low-seven-bit
    # selector to the concrete class instantiated by its packed-switch arm.
    for path in root.rglob("2ZG.smali"):
        try:
            lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            continue
        method_text = "\n".join(lines)
        for ident, name in action_ids.items():
            selector = int(ident, 16) & 0x7f
            label = f":pswitch_{selector:x}"
            positions = [i for i, line in enumerate(lines) if line.strip() == label]
            for pos in positions:
                block = []
                j = pos + 1
                while j < len(lines) and not lines[j].strip().startswith((":pswitch_", ".end method", ".packed-switch", ".end packed-switch")):
                    block.append(lines[j])
                    j += 1
                classes = re.findall(r"new-instance\s+\w+,\s+(LX/[A-Za-z0-9_$]+;)", "\n".join(block))
                for cls in classes:
                    bump_action_classes.add(cls)
                    bump_di_mapping.append((ident, name, selector, cls, str(path), pos + 1, block))

# Resolve every method belonging to the DI factory classes and all callers
# that instantiate or invoke those classes. This is still static evidence,
# not proof that a server-side action is exposed by the current chat UI.
bump_class_methods = []
bump_class_callsites = []
if bump_action_classes:
    for root in ROOTS:
        if not root.exists():
            continue
        for path in root.rglob("*.smali"):
            try:
                lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
            except OSError:
                continue
            i = 0
            while i < len(lines):
                if not lines[i].lstrip().startswith(".method"):
                    i += 1
                    continue
                start = i
                while i < len(lines) and not lines[i].strip().startswith(".end method"):
                    i += 1
                if i >= len(lines):
                    break
                body = lines[start:i + 1]
                joined = "\n".join(body)
                if any(path.stem == cls.split("/")[-1].rstrip(";") for cls in bump_action_classes):
                    bump_class_methods.append((str(path), start + 1, body))
                if any(re.search(re.escape(cls) + r"-><init>|new-instance\s+\w+,\s+" + re.escape(cls), joined) for cls in bump_action_classes):
                    bump_class_callsites.append((str(path), start + 1, body))
                i += 1

def write_simple_methods(filename, entries):
    with (OUT / filename).open("w", encoding="utf-8") as report:
        seen = set()
        for rel, line_no, body in entries:
            key = (rel, line_no)
            if key in seen:
                continue
            seen.add(key)
            report.write(f"\n===== {rel}:{line_no} =====\n")
            report.write("\n".join(f"{line_no + offset}: {line}" for offset, line in enumerate(body)))
            report.write("\n")

write_simple_methods("mention-core-all-methods.txt", mention_core_methods)
write_simple_methods("mention-integration-call-sites.txt", mention_callsites)
write_simple_methods("bump-action-class-methods.txt", bump_class_methods)
write_simple_methods("bump-action-class-call-sites.txt", bump_class_callsites)
with (OUT / "bump-static-di-map.txt").open("w", encoding="utf-8") as report:
    for ident, name, selector, cls, rel, line_no, block in bump_di_mapping:
        report.write(f"\n===== {ident} {name} selector=0x{selector:02x} class={cls} at {rel}:{line_no} =====\n")
        report.write("\n".join(block) + "\n")



# Resolve concrete Bump DI action class definitions and inspect Messenger composer
# classes. A DI factory binding is not a send action; inspect the target class body.
bump_class_definitions = []
bump_class_reference_files = []
messenger_composer_methods = []
messenger_composer_files = []
for root in ROOTS:
    if not root.exists():
        continue
    for path in root.rglob("*.smali"):
        try:
            lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            continue
        joined_file = "\n".join(lines)
        file_has_composer = (
            "LiteEditTextView" in joined_file
            and re.search(r"(?i)(messaging|messenger|thread|inbox|composer)", str(path) + joined_file)
        )
        if file_has_composer:
            messenger_composer_files.append((str(path), joined_file[:12000]))
        if bump_action_classes:
            matched = [cls for cls in bump_action_classes if re.search(r"\.class\b.*" + re.escape(cls), joined_file)]
            if matched:
                bump_class_definitions.append((str(path), matched, joined_file))
            refs = [cls for cls in bump_action_classes if cls in joined_file]
            if refs:
                bump_class_reference_files.append((str(path), refs, joined_file[:12000]))
        i = 0
        while i < len(lines):
            if not lines[i].lstrip().startswith(".method"):
                i += 1
                continue
            start = i
            while i < len(lines) and not lines[i].strip().startswith(".end method"):
                i += 1
            if i >= len(lines):
                break
            body = lines[start:i + 1]
            joined = "\n".join(body)
            if (
                "LiteEditTextView" in joined
                and re.search(r"(?i)(messaging|messenger|thread|inbox|composer)", str(path) + joined)
            ):
                messenger_composer_methods.append((str(path), start + 1, body))
            i += 1

with (OUT / "bump-action-class-definitions.txt").open("w", encoding="utf-8") as report:
    for rel, classes, body in bump_class_definitions:
        report.write(f"\n===== {rel} [{', '.join(classes)}] =====\n{body}\n")
with (OUT / "bump-action-class-reference-files.txt").open("w", encoding="utf-8") as report:
    for rel, classes, body in bump_class_reference_files:
        report.write(f"\n===== {rel} [{', '.join(classes)}] =====\n{body}\n")
write_simple_methods("messenger-composer-methods.txt", messenger_composer_methods)
with (OUT / "messenger-composer-files.txt").open("w", encoding="utf-8") as report:
    for rel, body in messenger_composer_files:
        report.write(f"\n===== {rel} =====\n{body}\n")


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

# Full method bodies expose the actual call sites and dispatch paths.
with (OUT / "feature-methods.txt").open("w", encoding="utf-8") as report:
    seen = set()
    for rel, line_no, tags, body in feature_methods:
        key = (rel, line_no)
        if key in seen:
            continue
        seen.add(key)
        report.write(f"\n===== {rel}:{line_no} [{', '.join(tags)}] =====\n")
        report.write("\n".join(f"{line_no + offset}: {line}" for offset, line in enumerate(body)))
        report.write("\n")

(OUT / "feature-event-and-route-strings.txt").write_text(
    "\n".join(sorted(feature_event_strings)) + ("\n" if feature_event_strings else ""),
    encoding="utf-8",
)

(OUT / "bundled-chat-app-ids.txt").write_text(
    "\n".join(sorted(bundled_app_ids)) + ("\n" if bundled_app_ids else ""),
    encoding="utf-8",
)
summary = [
    "Targeted keyword matches:",
    *(f"{key}: {value}" for key, value in counts.items()),
    f"Path-name candidates: {len(path_hits)}",
    f"Persisted chat/message operation names: {len(operation_names)}",
    f"Feature event/route string candidates: {len(feature_event_strings)}",
    "Reconnaissance only; no chat behavior was patched.",
]
(OUT / "scan-summary.txt").write_text("\n".join(summary) + "\n", encoding="utf-8")
print("\n".join(summary))
