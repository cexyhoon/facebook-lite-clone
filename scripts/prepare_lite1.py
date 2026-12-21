#!/usr/bin/env python3
import glob
import os
import xml.etree.ElementTree as ET

ROOT = "decoded"
OLD = "com.facebook.lite"
NEW = "com.cexyhoon.facebooklite1"
ANDROID = "{http://schemas.android.com/apk/res/android}"

manifest_path = os.path.join(ROOT, "AndroidManifest.xml")
tree = ET.parse(manifest_path)
manifest = tree.getroot()
manifest.set("package", NEW)
manifest.attrib.pop(ANDROID + "sharedUserId", None)
manifest.attrib.pop(ANDROID + "sharedUserLabel", None)

def clone_permission(name):
    if name == OLD or name.startswith(OLD + "."):
        return NEW + name[len(OLD):]
    # Facebook Lite declares permissions in multiple namespaces, including
    # com.facebook.permission.* and com.facebook.receiver.permission.*.
    # Reassign every Facebook-owned permission namespace to this clone.
    if name == "com.facebook" or name.startswith("com.facebook."):
        return NEW + name[len("com.facebook"):]
    return name

# Rewrite every declared custom permission first. Android rejects installation
# when two packages declare the same permission name, even if package IDs differ.
permission_tags = {"permission", "permission-tree", "permission-group"}
permission_map = {}
for node in manifest.iter():
    if node.tag in permission_tags:
        old_name = node.get(ANDROID + "name", "")
        new_name = clone_permission(old_name)
        if new_name != old_name:
            permission_map[old_name] = new_name
            node.set(ANDROID + "name", new_name)

# Rewrite permissions on Lite1-owned components, but preserve uses-permission
# requests for permissions owned by the original Facebook Lite installation.
# Lite1 may need the original signature permission to communicate with the
# original app's exported providers (for example FB_APP_COMMUNICATION).
uses_permission_tags = {"uses-permission", "uses-permission-sdk-23", "uses-permission-sdk-m"}
for node in manifest.iter():
    if node.tag not in uses_permission_tags:
        for attr, value in list(node.attrib.items()):
            if value in permission_map:
                node.set(attr, permission_map[value])

    authorities = node.get(ANDROID + "authorities")
    if authorities:
        rewritten = []
        for authority in authorities.split(";"):
            authority = authority.strip()
            if authority == OLD or authority.startswith(OLD + "."):
                authority = NEW + authority[len(OLD):]
            rewritten.append(authority)
        node.set(ANDROID + "authorities", ";".join(rewritten))

# Fail the build if any declared permission is still in Facebook's namespace.
remaining = []
for node in manifest.iter():
    if node.tag in permission_tags:
        name = node.get(ANDROID + "name", "")
        if name == "com.facebook" or name.startswith("com.facebook."):
            remaining.append(name)
if remaining:
    raise SystemExit("Duplicate Facebook permission declarations remain: " + ", ".join(remaining))

# Keep the original cross-app communication permission request when it exists.
required_cross_app_permission = "com.facebook.permission.prod.FB_APP_COMMUNICATION"
requested_permissions = {
    node.get(ANDROID + "name", "")
    for node in manifest.iter()
    if node.tag in uses_permission_tags
}
if required_cross_app_permission in requested_permissions:
    print("Preserved original Facebook cross-app permission request.")

# Patch clone self-provider authorities by exact URI, not obfuscated class
# names. Class IDs vary between Lite builds; provider URI strings are stable.
provider_replacements = {
    "content://com.facebook.lite.provider.UserValuesProvider/user_values":
        "content://com.cexyhoon.facebooklite1.provider.UserValuesProvider/user_values",
    "content://com.facebook.lite.provider.LiteUserValuesProvider/user_values":
        "content://com.cexyhoon.facebooklite1.provider.LiteUserValuesProvider/user_values",
    "content://com.facebook.lite.ClientMessagePushDedupInfoProvider/mutestatus":
        "content://com.cexyhoon.facebooklite1.ClientMessagePushDedupInfoProvider/mutestatus",
}
smali_files = []
for smali_root in glob.glob(os.path.join(ROOT, "smali*")):
    if os.path.isdir(smali_root):
        smali_files.extend(glob.glob(os.path.join(smali_root, "**", "*.smali"), recursive=True))

replacement_counts = {old: 0 for old in provider_replacements}
for path in smali_files:
    with open(path, encoding="utf-8") as handle:
        content = handle.read()
    changed = False
    for old, new in provider_replacements.items():
        count = content.count(old)
        if count:
            content = content.replace(old, new)
            replacement_counts[old] += count
            changed = True
    if changed:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(content)

missing_uris = [uri for uri, count in replacement_counts.items() if count == 0]
if missing_uris:
    os.makedirs("provider-diagnostics", exist_ok=True)
    with open("provider-diagnostics/provider-scan.txt", "w", encoding="utf-8") as diagnostic:
        diagnostic.write("Smali files scanned: " + str(len(smali_files)) + "\\n")
        for path in smali_files:
            with open(path, encoding="utf-8") as handle:
                for line_number, line in enumerate(handle, 1):
                    if any(token in line for token in ("UserValuesProvider", "ClientMessagePushDedupInfoProvider")):
                        diagnostic.write(f"{path}:{line_number}: {line}")
        diagnostic.write("\\nReplacement counts:\\n")
        for uri, count in replacement_counts.items():
            diagnostic.write(f"{count}: {uri}\\n")
    raise SystemExit("Provider URI(s) not found in decoded Smali: " + "; ".join(missing_uris))

print("Patched provider URIs: " + ", ".join(f"{count} occurrence(s)" for count in replacement_counts.values()))


# Patch the cross-app provider worker: clones cannot access the original app's
# signature-protected providers. Treat SecurityException like the existing
# provider/database failures so this background worker does not crash the app.
worker_path = os.path.join(ROOT, "smali_classes2", "X", "41V.smali")
if not os.path.isfile(worker_path):
    raise SystemExit(f"Expected ARM64 secondary-DEX worker not found: {worker_path}")
with open(worker_path, encoding="utf-8") as handle:
    worker = handle.read()
provider_catches = [
    (".catch Ljava/lang/IllegalArgumentException; {:try_start_1 .. :try_end_1} :catch_1",
     ".catch Ljava/lang/SecurityException; {:try_start_1 .. :try_end_1} :catch_1"),
    (".catch Ljava/lang/IllegalArgumentException; {:try_start_2 .. :try_end_2} :catch_2",
     ".catch Ljava/lang/SecurityException; {:try_start_2 .. :try_end_2} :catch_2"),
]
os.makedirs("provider-diagnostics", exist_ok=True)
with open("provider-diagnostics/41V-before-patch.smali", "w", encoding="utf-8") as diagnostic:
    diagnostic.write(worker)
for anchor, addition in provider_catches:
    if addition not in worker:
        if anchor not in worker:
            catch_lines = [line for line in worker.splitlines() if line.strip().startswith(".catch")]
            with open("provider-diagnostics/41V-catches.txt", "w", encoding="utf-8") as diagnostic:
                diagnostic.write("\\n".join(catch_lines) + "\\n")
            raise SystemExit(
                f"Cannot safely patch provider exception range: {anchor}; "
                + "actual catches: " + " | ".join(catch_lines)
            )
        worker = worker.replace(anchor, anchor + "\\n    " + addition, 1)
with open(worker_path, "w", encoding="utf-8") as handle:
    handle.write(worker)
print("Patched MuteStatusUpdate to tolerate SecurityException from cross-app providers.")

tree.write(manifest_path, encoding="utf-8", xml_declaration=True)

found = False
for path in glob.glob(os.path.join(ROOT, "res", "values*", "*.xml")):
    try:
        res_tree = ET.parse(path)
    except ET.ParseError:
        continue
    changed = False
    for node in res_tree.getroot().iter("string"):
        if node.get("name") == "app_short_name":
            node.text = "Lite1"
            changed = found = True
    if changed:
        res_tree.write(path, encoding="utf-8", xml_declaration=True)

if not found:
    raise SystemExit("Could not find string resource app_short_name; refusing to build with an unchanged label.")

print(f"Prepared clone: {NEW} (label Lite1)")
for original, replacement in sorted(permission_map.items()):
    print(f"Reassigned permission: {original} -> {replacement}")
