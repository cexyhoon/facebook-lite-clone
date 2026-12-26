#!/usr/bin/env python3
import glob
import os
import xml.etree.ElementTree as ET

ROOT = "decoded"
OLD = "com.facebook.lite"
NEW = os.environ.get("CEXYFB_PACKAGE", "com.cexyhoon.cexyfb")
APP_LABEL = os.environ.get("CEXYFB_LABEL", "CexyFB")
if NEW != "com.cexyhoon.cexyfb":
    raise SystemExit(f"Unexpected CexyFB package name: {NEW}")
if APP_LABEL != "CexyFB":
    raise SystemExit(f"Unexpected CexyFB app label: {APP_LABEL}")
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
debuggable = os.environ.get("CEXYFB_DEBUGGABLE", "0").lower() in {"1", "true", "yes"}
if debuggable:
    application.set(ANDROID + "debuggable", "true")
else:
    application.attrib.pop(ANDROID + "debuggable", None)

# The diagnostics provider is injected only into explicitly requested debug APKs.
# It writes app-private structural traces; it never reads message/input text.
diagnostics_provider = "com.cexyhoon.cexyfb.diag.RuntimeDiagnosticsProvider"
diagnostics_activity = "com.cexyhoon.cexyfb.diag.RuntimeDiagnosticsActivity"
for node in list(application.findall("provider")):
    if node.get(ANDROID + "name") == diagnostics_provider:
        application.remove(node)
for node in list(application.findall("activity")):
    if node.get(ANDROID + "name") == diagnostics_activity:
        application.remove(node)
if debuggable:
    ET.SubElement(application, "provider", {
        ANDROID + "name": diagnostics_provider,
        ANDROID + "authorities": NEW + ".runtime-diagnostics",
        ANDROID + "exported": "false",
        ANDROID + "enabled": "true",
        ANDROID + "initOrder": "100",
    })
    activity = ET.SubElement(application, "activity", {
        ANDROID + "name": diagnostics_activity,
        ANDROID + "label": "CexyFB Diagnostics",
        ANDROID + "exported": "true",
        ANDROID + "excludeFromRecents": "false",
    })
    intent_filter = ET.SubElement(activity, "intent-filter")
    ET.SubElement(intent_filter, "action", {ANDROID + "name": "android.intent.action.MAIN"})
    ET.SubElement(intent_filter, "category", {ANDROID + "name": "android.intent.category.LAUNCHER"})
    print("Enabled embedded runtime diagnostics provider and launcher screen (debug APK only).")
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

# Rewrite permissions on CexyFB-owned components, but preserve uses-permission
# requests for permissions owned by the original Facebook Lite installation.
# CexyFB may need the original signature permission to communicate with the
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
        f"content://{NEW}.provider.UserValuesProvider/user_values",
    "content://com.facebook.lite.provider.LiteUserValuesProvider/user_values":
        f"content://{NEW}.provider.LiteUserValuesProvider/user_values",
    "content://com.facebook.lite.ClientMessagePushDedupInfoProvider/mutestatus":
        f"content://{NEW}.ClientMessagePushDedupInfoProvider/mutestatus",
}
smali_files = []
for smali_root in glob.glob(os.path.join(ROOT, "smali*")):
    if os.path.isdir(smali_root):
        smali_files.extend(glob.glob(os.path.join(smali_root, "**", "*.smali"), recursive=True))

# MSYS reads device_id from the clone package's preference file through
# 0DX.A0H(). FbLitePhoneIdStore still writes it to the legacy
# com.facebook.lite preference file, so narrowly fall back for this key only.
device_id_smali = [
    path for path in smali_files
    if path.endswith("/X/0DX.smali")
]
if len(device_id_smali) != 1:
    raise SystemExit(
        "Expected exactly one X/0DX.smali for the device_id compatibility patch; "
        f"found {len(device_id_smali)}: {device_id_smali}"
    )

device_id_path = device_id_smali[0]
with open(device_id_path, encoding="utf-8") as handle:
    device_id_content = handle.read()

method_start_token = (
    ".method public final A0k(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)"
    "Ljava/lang/String;"
)
method_starts = [
    index for index in range(len(device_id_content))
    if device_id_content.startswith(method_start_token, index)
]
if len(method_starts) != 1:
    raise SystemExit(
        f"Expected exactly one A0k method in {device_id_path}; found {len(method_starts)}"
    )

method_start = method_starts[0]
method_end = device_id_content.find(".end method", method_start)
if method_end < 0:
    raise SystemExit("Could not find the end of X/0DX.A0k()")

method = device_id_content[method_start:method_end]
if "Landroid/content/Context;->getSharedPreferences" not in method:
    raise SystemExit("Unexpected A0k implementation; refusing device_id patch")
if ":cexyfb_device_id_fallback_return" in method:
    raise SystemExit("A0k device_id fallback patch is already present")

return_instruction = "    return-object v0"
if method.count(return_instruction) != 1:
    raise SystemExit("Expected exactly one return-object v0 in A0k")

fallback = """    if-nez v0, :lite1_device_id_fallback_return

    const-string v1, "device_id"

    invoke-virtual {v1, p2}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-eqz v1, :lite1_device_id_fallback_return

    iget-object v1, p0, LX/0DX;->A00:Landroid/content/Context;

    const-string p1, "com.facebook.lite"

    const/4 v0, 0x0

    invoke-virtual {v1, p1, v0}, Landroid/content/Context;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;

    move-result-object v0

    invoke-interface {v0, p2, p3}, Landroid/content/SharedPreferences;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    :lite1_device_id_fallback_return
"""
method = method.replace(return_instruction, fallback + return_instruction, 1)
device_id_content = (
    device_id_content[:method_start]
    + method
    + device_id_content[method_end:]
)
with open(device_id_path, "w", encoding="utf-8") as handle:
    handle.write(device_id_content)

# Fail early if the exact key-only fallback is not present in the generated Smali.
with open(device_id_path, encoding="utf-8") as handle:
    verify_method = handle.read().split(method_start_token, 1)[1].split(".end method", 1)[0]
required_device_id_patch = (
    'const-string v1, "device_id"',
    'const-string p1, "com.facebook.lite"',
    '->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;',
    ':lite1_device_id_fallback_return',
)
if not all(token in verify_method for token in required_device_id_patch):
    raise SystemExit("A0k device_id fallback verification failed")
print(f"Patched and verified device_id-only legacy preference fallback: {device_id_path}")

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
            node.text = APP_LABEL
            changed = found = True
    if changed:
        res_tree.write(path, encoding="utf-8", xml_declaration=True)

if not found:
    raise SystemExit("Could not find string resource app_short_name; refusing to build with an unchanged label.")

print(f"Prepared clone: {NEW} (label {APP_LABEL})")
for original, replacement in sorted(permission_map.items()):
    print(f"Reassigned permission: {original} -> {replacement}")
