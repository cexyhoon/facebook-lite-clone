#!/usr/bin/env python3
import glob
import json
import os
import re
import xml.etree.ElementTree as ET

ROOT = "decoded"
OLD = "com.facebook.lite"
VARIANT = os.environ.get("LITE_VARIANT", "1")
if VARIANT not in {"0", "1", "2", "3", "4", "5", "6", "7", "8", "9"}:
    raise SystemExit(f"Unsupported Lite variant: {VARIANT}")
NEW = f"com.cexyhoon.facebooklite{VARIANT}"
APP_LABEL = f"Lite{VARIANT}"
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
rewritten_fbns_categories = 0
for node in manifest.iter():
    if node.tag not in uses_permission_tags:
        for attr, value in list(node.attrib.items()):
            if value in permission_map:
                node.set(attr, permission_map[value])

    # FBNS sends RECEIVE broadcasts with setPackage(clone_package) AND
    # addCategory(clone_package). The decoded manifest still carries the
    # original package category, so Android will not match that callback.
    if node.tag == "category":
        category_name = node.get(ANDROID + "name", "")
        if category_name == OLD:
            node.set(ANDROID + "name", NEW)
            rewritten_fbns_categories += 1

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

if rewritten_fbns_categories < 1:
    raise SystemExit("FBNS self-category was not rewritten; refusing to build a broken callback filter.")
print(f"Reassigned {rewritten_fbns_categories} FBNS self-category value(s) to {NEW}.")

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


# Add privacy-safe Meta FBNS registration breadcrumbs without changing
# target methods' register counts. Each marker lives in a tiny helper method,
# so the original methods' v-register/parameter encoding remains untouched.
def patch_fbns_method(path_suffix, signature, markers):
    candidates = [path for path in smali_files if path.endswith(path_suffix)]
    if len(candidates) != 1:
        raise SystemExit(
            f"Expected exactly one FBNS source {path_suffix}; found {len(candidates)}: {candidates}"
        )
    path = candidates[0]
    with open(path, encoding="utf-8") as handle:
        source = handle.read()
    start = source.find(signature)
    if start < 0 or source.find(signature, start + 1) >= 0:
        raise SystemExit(f"Expected exactly one FBNS method {signature} in {path}")
    end = source.find(".end method", start)
    if end < 0:
        raise SystemExit(f"Could not find end of FBNS method {signature}")
    method = source[start:end]
    if "Lite1FBNSDiag" in method:
        raise SystemExit(f"FBNS diagnostics already exist in {path}: {signature}")

    class_match = re.search(r"(?m)^\.class[^\n]*? (L[^;]+;)$", source)
    if not class_match:
        raise SystemExit(f"Could not determine Smali class descriptor in {path}")
    class_descriptor = class_match.group(1)
    helper_methods = []
    for index, (anchor, message) in enumerate(markers):
        helper_name = "lite1FbnsDiag" + re.sub(r"[^A-Za-z0-9]", "_", message)
        helper = (
            f"\n.method private static {helper_name}()V\n"
            "    .locals 2\n"
            '    const-string v0, "Lite1FBNSDiag"\n'
            f'    const-string v1, "{message}"\n'
            "    invoke-static {v0, v1}, Landroid/util/Log;->i(Ljava/lang/String;Ljava/lang/String;)I\n"
            "    return-void\n"
            ".end method\n"
        )
        helper_methods.append(helper)
        call = f"    invoke-static {{}}, {class_descriptor}->{helper_name}()V"
        if anchor is None:
            locals_match = re.search(r"(?m)^([ \t]*)\.locals[ \t]+\d+[ \t]*$", method)
            if not locals_match:
                raise SystemExit(f"No .locals directive found in {signature}")
            insertion = locals_match.group(0) + "\n" + call
            method = method.replace(locals_match.group(0), insertion, 1)
            continue
        if method.count(anchor) != 1:
            raise SystemExit(
                f"Expected one FBNS anchor in {signature}: {anchor!r}; found {method.count(anchor)}"
            )
        if anchor.lstrip().startswith("goto "):
            method = method.replace(anchor, call + "\n" + anchor, 1)
        else:
            method = method.replace(anchor, anchor + "\n" + call, 1)

    source = source[:start] + method + source[end:]
    source += "".join(helper_methods)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(source)
    print(f"Added register-safe FBNS diagnostics to {path}: {signature}")

patch_fbns_method(
    "/com/facebook/rti/mqtt/manager/MqttBackgroundServiceDelegate.smali",
    ".method public A0H(IILandroid/content/Intent;)V",
    [
        (None, "mqtt_intent_handler_enter"),
        ("    move-result-object v6", "register_caller_identity_extracted"),
        ("    :cond_14\n", "register_identity_accepted"),
        ("    goto :goto_8", "register_identity_rejected"),
    ],
)
patch_fbns_method(
    "/com/facebook/rti/push/service/FbnsServiceDelegate.smali",
    ".method public final A0T(Landroid/content/Intent;)V",
    [
        (None, "registration_intent_enter"),
        ("    move-result-object v11\n", "registration_extras_loaded"),
    ],
)
patch_fbns_method(
    "/com/facebook/rti/push/service/FbnsServiceDelegate.smali",
    ".method public final A0Y(Ljava/lang/String;Ljava/lang/String;)V",
    [
        (None, "registration_publish_enter"),
        ('    const-string v2, "/fbns_reg_req"', "mqtt_publish_attempt"),
        ('    :goto_1\n    const-string/jumbo v7, "reg_fail"', "mqtt_publish_failed"),
        ('    :cond_2\n    const-string/jumbo v7, "reg_fail"', "registration_invalid_input"),
        ("    :cond_3\n    return-void", "mqtt_publish_accepted"),
    ],
)

# Initialize Lite1's Firebase default app synchronously during Application.onCreate.
# The normal app-create callback can be deferred; FCM may start before it runs.
firebase_helper_paths = [
    path for path in smali_files
    if path.endswith("/X/2dS.smali")
]
if len(firebase_helper_paths) != 1:
    raise SystemExit(
        "Expected exactly one X/2dS.smali Firebase initializer; "
        f"found {len(firebase_helper_paths)}: {firebase_helper_paths}"
    )
with open(firebase_helper_paths[0], encoding="utf-8") as handle:
    firebase_helper = handle.read()
if "A01(Landroid/content/Context;)V" not in firebase_helper:
    raise SystemExit("X/2dS.smali does not contain the expected Firebase initializer")

application_smali_paths = [
    path for path in smali_files
    if path.endswith("/com/facebook/lite/ClientApplicationSplittedShell.smali")
]
if len(application_smali_paths) != 1:
    raise SystemExit(
        "Expected exactly one ClientApplicationSplittedShell.smali; "
        f"found {len(application_smali_paths)}: {application_smali_paths}"
    )
application_smali_path = application_smali_paths[0]
with open(application_smali_path, encoding="utf-8") as handle:
    application_smali = handle.read()

on_create_pattern = re.compile(
    r"(?ms)^[ \t]*\.method[ \t]+[^\n]*\bonCreate\(\)V\n(?P<body>.*?)(?=^[ \t]*\.end method)"
)
on_create_matches = list(on_create_pattern.finditer(application_smali))
if len(on_create_matches) != 1:
    raise SystemExit(
        "Expected exactly one Application.onCreate()V method; "
        f"found {len(on_create_matches)}"
    )
on_create = on_create_matches[0]
on_create_body = on_create.group("body")
firebase_init_call = "    invoke-static {p0}, LX/2dS;->A01(Landroid/content/Context;)V"
super_call = "    invoke-super {p0}, Landroid/app/Application;->onCreate()V"
if firebase_init_call not in on_create_body:
    if on_create_body.count(super_call) != 1:
        raise SystemExit("Could not uniquely locate Application.onCreate() super call")
    patched_body = on_create_body.replace(
        super_call, super_call + "\n\n" + firebase_init_call, 1
    )
    application_smali = (
        application_smali[:on_create.start("body")]
        + patched_body
        + application_smali[on_create.end("body"):]
    )
    with open(application_smali_path, "w", encoding="utf-8") as handle:
        handle.write(application_smali)
    print("Added synchronous Firebase initialization to Application.onCreate().")
else:
    print("Synchronous Firebase initialization is already present.")

# Lite1 uses its own Firebase project for independent FCM delivery.
# The Android client config is public by design; never place Admin SDK credentials here.
firebase_config_path = os.path.join("firebase", "lite1", "google-services.json")
with open(firebase_config_path, encoding="utf-8") as handle:
    firebase_config = json.load(handle)
project_info = firebase_config.get("project_info", {})
clients = firebase_config.get("client", [])
client = next(
    (
        item for item in clients
        if item.get("client_info", {}).get("android_client_info", {}).get("package_name") == NEW
    ),
    None,
)
if client is None:
    raise SystemExit(f"Firebase config has no Android client for {NEW}")
api_keys = client.get("api_key", [])
if not api_keys or not api_keys[0].get("current_key"):
    raise SystemExit("Firebase config is missing the Android API key")
firebase_values = {
    "google_api_key": api_keys[0]["current_key"],
    "google_app_id": client.get("client_info", {}).get("mobilesdk_app_id", ""),
    "gcm_defaultSenderId": str(project_info.get("project_number", "")),
    "project_id": project_info.get("project_id", ""),
    "google_storage_bucket": project_info.get("storage_bucket", ""),
    "fcm_fallback_notification_channel_label": "Notifications",
}
missing_firebase_values = [name for name, value in firebase_values.items() if not value]
if missing_firebase_values:
    raise SystemExit("Firebase config is missing required values: " + ", ".join(missing_firebase_values))
firebase_strings_path = os.path.join(ROOT, "res", "values", "strings.xml")
if not os.path.isfile(firebase_strings_path):
    raise SystemExit(f"Missing Android string resources: {firebase_strings_path}")
firebase_tree = ET.parse(firebase_strings_path)
firebase_root = firebase_tree.getroot()
existing_firebase_strings = {
    node.get("name"): node
    for node in firebase_root.findall("string")
    if node.get("name")
}
for name, value in firebase_values.items():
    node = existing_firebase_strings.get(name)
    if node is None:
        node = ET.SubElement(firebase_root, "string", {"name": name})
    node.text = value
firebase_tree.write(firebase_strings_path, encoding="utf-8", xml_declaration=True)
print("Applied Lite1 Firebase project resources: " + ", ".join(firebase_values))

# Keep FCM registration local to Lite1 for this independent test. Never log
# or forward the registration token to Meta or expose it in build diagnostics.
fcm_service_paths = [
    path for path in smali_files
    if path.endswith("/com/google/firebase/messaging/FirebaseMessagingService.smali")
]
if len(fcm_service_paths) != 1:
    raise SystemExit(
        "Expected exactly one FirebaseMessagingService.smali; "
        f"found {len(fcm_service_paths)}: {fcm_service_paths}"
    )
fcm_service_path = fcm_service_paths[0]
with open(fcm_service_path, encoding="utf-8") as handle:
    fcm_service = handle.read()
registration_pattern = re.compile(
    r'(?ms)^    const-string v0, "fcm_registration_id"\n'
    r'.*?^    invoke-static \{v3, v1, v0\}, LX/0Q4;->A01'
    r'\(Landroid/content/Context;Ljava/lang/String;Z\)V$'
)
registration_matches = list(registration_pattern.finditer(fcm_service))
if len(registration_matches) != 1:
    # Emit bounded, non-secret Smali context so the next patch can be based on
    # the exact decoded SDK instructions rather than guessed register names.
    lines = fcm_service.splitlines()
    needles = ("fcm_registration_id", "LX/0Q4;->A01", "LX/0DX;->A0X", "LiteFirebaseMessagingService")
    hits = [i for i, line in enumerate(lines) if any(token in line for token in needles)]
    diagnostic_path = os.path.join("provider-diagnostics", "fcm-smali-context.txt")
    os.makedirs(os.path.dirname(diagnostic_path), exist_ok=True)
    with open(diagnostic_path, "w", encoding="utf-8") as diagnostic:
        diagnostic.write("FirebaseMessagingService path: " + fcm_service_path + "\n")
        diagnostic.write("Registration block occurrences: " + str(len(registration_matches)) + "\n")
        diagnostic.write("Relevant line numbers: " + ", ".join(str(i + 1) for i in hits) + "\n")
        if hits:
            hit = hits[0]
            first, last = max(0, hit - 20), min(len(lines), hit + 50)
            diagnostic.write(f"\n===== lines {first + 1}-{last} =====\n")
            for index in range(first, last):
                diagnostic.write(f"{index + 1:5}: {lines[index]}\n")
    raise SystemExit(
        "Firebase token registration block did not match exactly once; "
        "wrote bounded Smali context to " + diagnostic_path
    )
new_registration = """    const-string v0, "fcm_registration_id"

    invoke-static {v0, v1}, LX/0DX;->A0X(Ljava/lang/String;Ljava/lang/String;)V"""
match = registration_matches[0]
fcm_service = fcm_service[:match.start()] + new_registration + fcm_service[match.end():]

# Firebase's standard notification renderer uses the original package name for
# resource lookups and notification intents. Retarget those references to Lite1.
package_reference_count = fcm_service.count('"com.facebook.lite"')
if package_reference_count < 5:
    raise SystemExit(
        "Expected multiple original-package references in FirebaseMessagingService; "
        f"found {package_reference_count}"
    )
fcm_service = fcm_service.replace('"com.facebook.lite"', f'"{NEW}"')
if '"com.facebook.lite"' in fcm_service:
    raise SystemExit("Original package reference remains in FirebaseMessagingService")

# Verified against the Android 13 crash at FirebaseMessagingService.A04(:1144).
# Android 12+ requires explicit PendingIntent mutability flags.
# Keep the existing FLAG_ONE_SHOT (0x40000000) and add FLAG_IMMUTABLE (0x04000000).
smali_lines = fcm_service.splitlines()
patched_activity = 0
patched_action_broadcast = 0
for index, line in enumerate(smali_lines):
    if "Landroid/app/PendingIntent;->getActivity(" in line and "{v7, v0, v14, v13}" in line:
        for flag_index in range(index - 1, -1, -1):
            if "const/high16 v13, 0x40000000" in smali_lines[flag_index]:
                smali_lines[flag_index] = smali_lines[flag_index].replace(
                    "0x40000000", "0x44000000", 1
                )
                patched_activity += 1
                break
    if "Landroid/app/PendingIntent;->getBroadcast(" in line and "{v7, v11, v1, v0}" in line:
        for flag_index in range(index - 1, -1, -1):
            if "const/high16 v0, 0x40000000" in smali_lines[flag_index]:
                smali_lines[flag_index] = smali_lines[flag_index].replace(
                    "0x40000000", "0x44000000", 1
                )
                patched_action_broadcast += 1
                break

if patched_activity != 1:
    raise SystemExit(
        f"Expected one notification tap PendingIntent flag; patched {patched_activity}"
    )
if patched_action_broadcast != 1:
    raise SystemExit(
        "Expected one notification action PendingIntent flag; "
        f"patched {patched_action_broadcast}"
    )
fcm_service = "\n".join(smali_lines) + "\n"

# Add privacy-safe runtime breadcrumbs around the existing FCM payload and
# notification paths. These log only fixed marker strings; never tokens,
# message bodies, sender IDs, or notification text.
def inject_method_markers(path_suffix, method_signature, expected_locals, new_locals, markers):
    candidates = [path for path in smali_files if path.endswith(path_suffix)]
    if len(candidates) != 1:
        raise SystemExit(
            f"Expected exactly one {path_suffix}; found {len(candidates)}: {candidates}"
        )
    path = candidates[0]
    with open(path, encoding="utf-8") as handle:
        source = handle.read()
    start = source.find(method_signature)
    if start < 0 or source.find(method_signature, start + 1) >= 0:
        raise SystemExit(f"Expected exactly one method {method_signature} in {path}")
    end = source.find(".end method", start)
    if end < 0:
        raise SystemExit(f"Could not find end of {method_signature}")
    method = source[start:end]
    if "Lite1FCMDiag" in method:
        raise SystemExit(f"FCM diagnostic markers already exist in {path}")
    locals_line = f".locals {expected_locals}"
    if method.count(locals_line) != 1:
        raise SystemExit(
            f"Expected one {locals_line} in {method_signature}; "
            f"found {method.count(locals_line)}"
        )
    method = method.replace(locals_line, f".locals {new_locals}", 1)
    for needle, insertion in markers:
        if method.count(needle) != 1:
            raise SystemExit(
                f"Expected one marker anchor in {method_signature}: {needle!r}; "
                f"found {method.count(needle)}"
            )
        method = method.replace(needle, needle + "\n" + insertion, 1)
    source = source[:start] + method + source[end:]
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(source)
    print(f"Added privacy-safe FCM runtime markers to {path}")

def log_marker(tag_reg, message_reg, message):
    return (
        f'    const-string {tag_reg}, "Lite1FCMDiag"\n'
        f'    const-string {message_reg}, "{message}"\n'
        f'    invoke-static {{{tag_reg}, {message_reg}}}, '
        'Landroid/util/Log;->i(Ljava/lang/String;Ljava/lang/String;)I'
    )

inject_method_markers(
    "/X/1ii.smali",
    ".method public static A01(LX/1hJ;)Ljava/lang/Integer;",
    29,
    29,
    [
        (".locals 29", log_marker("v0", "v1", "dispatch_enter")),
    ],
)
inject_method_markers(
    "/X/0m5.smali",
    ".method public static A08(Landroid/app/Notification;Landroid/app/NotificationManager;Landroid/content/Context;Landroid/content/Intent;LX/1Ms;Ljava/lang/String;)Ljava/lang/Integer;",
    10,
    10,
    [
        (".locals 10", log_marker("v0", "v1", "notify_helper_enter")),
    ],
)

print("Patched Firebase PendingIntent flags: FLAG_ONE_SHOT | FLAG_IMMUTABLE")

with open(fcm_service_path, "w", encoding="utf-8") as handle:
    handle.write(fcm_service)
print(
    f"Patched Lite1 FCM token handling and {package_reference_count} "
    f"notification package references in {fcm_service_path}"
)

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
if ":lite1_device_id_fallback_return" in method:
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

    diagnostic.write("\nManifest permission declarations and requests:\n")
    for node in manifest.iter():
        if node.tag in permission_tags or node.tag in uses_permission_tags:
            diagnostic.write(f"{node.tag}: {node.get(ANDROID + 'name', '')}\n")

    # Obfuscated classes may be assigned to a different DEX after Superpack
    # reconstruction. Resolve by basename across every decoded Smali tree.
    for basename in ("6NC.smali", "02W.smali", "010.smali", "04g.smali", "04G.smali", "04F.smali", "041.smali", "05I.smali", "0Cf.smali", "0CV.smali"):
        matches = glob.glob(os.path.join(ROOT, "smali*", "**", basename), recursive=True)
        for path in matches:
            diagnostic.write(f"\n\n===== FULL FILE: {path} =====\n")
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
