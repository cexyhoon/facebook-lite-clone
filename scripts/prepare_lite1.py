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
# android:debuggable belongs on <application>, not the <manifest> root.
application = manifest.find("application")
if application is None:
    raise SystemExit("Manifest has no <application> element")
# Diagnostic-only builds can opt into adb run-as access to app-private files.
# Release builds remain non-debuggable unless explicitly requested at dispatch.
debuggable = os.environ.get("LITE1_DEBUGGABLE", "0").lower() in {"1", "true", "yes"}
if debuggable:
    application.set(ANDROID + "debuggable", "true")
else:
    application.attrib.pop(ANDROID + "debuggable", None)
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

# Always retain focused diagnostics from the decoded original manifest and DEX
# Smali. These are needed to investigate provider access failures at runtime.
os.makedirs("provider-diagnostics", exist_ok=True)
diagnostic_path = os.path.join("provider-diagnostics", "provider-scan.txt")
with open(diagnostic_path, "w", encoding="utf-8") as diagnostic:
    diagnostic.write("Smali files scanned: " + str(len(smali_files)) + "\n")
    diagnostic.write("Provider URI replacement counts:\n")
    for uri, count in replacement_counts.items():
        diagnostic.write(f"{count}: {uri}\n")

    diagnostic.write("\nManifest provider declarations:\n")
    for node in manifest.iter("provider"):
        attrs = {
            key.rsplit("}", 1)[-1]: value
            for key, value in node.attrib.items()
        }
        diagnostic.write("provider " + repr(attrs) + "\n")

    diagnostic.write("\nIgLite/provider Smali references:\n")
    tokens = (
        "IgLiteUserValuesProvider",
        "UserValuesProvider",
        "ClientMessagePushDedupInfoProvider",
        "FB_APP_COMMUNICATION",
        "ForegroundRequirementsManager",
    )
    for path in smali_files:
        with open(path, encoding="utf-8") as handle:
            for line_number, line in enumerate(handle, 1):
                if any(token in line for token in tokens):
                    diagnostic.write(f"{path}:{line_number}: {line}")

    # Include full provider implementation and the exact caller blocks so the
    # runtime access check can be traced without guessing from token matches.
    focused_files = (
        os.path.join(ROOT, "smali_classes2/com/facebook/lite/diode/IgLiteUserValuesProvider.smali"),
        os.path.join(ROOT, "smali_classes2/com/facebook/lite/diode/0Cc.smali"),
        os.path.join(ROOT, "smali_classes2/X/0Cc.smali"),
        os.path.join(ROOT, "smali_classes2/X/0CU.smali"),
        os.path.join(ROOT, "smali_classes2/X/2LR.smali"),
        os.path.join(ROOT, "smali_classes2/X/2LQ.smali"),
        os.path.join(ROOT, "smali_classes2/X/6NC.smali"),
        os.path.join(ROOT, "smali_classes2/X/22a.smali"),
        os.path.join(ROOT, "smali_classes2/X/3XH.smali"),
    )
    for path in focused_files:
        if os.path.isfile(path):
            diagnostic.write(f"\n\n===== FULL FILE: {path} =====\n")
            with open(path, encoding="utf-8") as handle:
                diagnostic.write(handle.read())

    diagnostic.write("\\nManifest permission declarations and requests:\\n")
    for node in manifest.iter():
        if node.tag in permission_tags or node.tag in uses_permission_tags:
            diagnostic.write(f"{node.tag}: {node.get(ANDROID + 'name', '')}\\n")

    # Obfuscated classes may be assigned to a different DEX after Superpack
    # reconstruction. Resolve by basename across every decoded Smali tree.
    for basename in ("6NC.smali", "02W.smali", "010.smali", "04g.smali", "04G.smali", "04F.smali", "041.smali", "05I.smali", "0Cf.smali", "0CV.smali"):
        matches = glob.glob(os.path.join(ROOT, "smali*", "**", basename), recursive=True)
        for path in matches:
            diagnostic.write(f"\\n\\n===== FULL FILE: {path} =====\\n")
            with open(path, encoding="utf-8") as handle:
                diagnostic.write(handle.read())

if missing_uris:
    raise SystemExit("Provider URI(s) not found in decoded Smali: " + "; ".join(missing_uris))

print("Patched provider URIs: " + ", ".join(f"{count} occurrence(s)" for count in replacement_counts.values()))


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
