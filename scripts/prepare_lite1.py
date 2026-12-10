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
# Keep the clone out of the original app's shared Android UID.
manifest.attrib.pop(ANDROID + "sharedUserId", None)
manifest.attrib.pop(ANDROID + "sharedUserLabel", None)

# Give every app-defined Facebook Lite permission a clone-specific name.
# In particular, com.facebook.permission.* is not covered by the package
# prefix rewrite and otherwise collides with permissions owned by Facebook Lite.
permission_map = {}
permission_tags = ("permission", "permission-tree", "permission-group")
for tag in permission_tags:
    for node in manifest.iter(tag):
        name = node.get(ANDROID + "name", "")
        if name == OLD or name.startswith(OLD + "."):
            permission_map[name] = NEW + name[len(OLD):]
        elif name == "com.facebook.permission" or name.startswith("com.facebook.permission."):
            permission_map[name] = NEW + ".permission" + name[len("com.facebook.permission"):]

# Rewrite declarations and every manifest attribute that refers to one of
# those declared permissions (uses-permission, component permission, etc.).
for node in manifest.iter():
    for attr, value in list(node.attrib.items()):
        if value in permission_map:
            node.set(attr, permission_map[value])

    authorities = node.get(ANDROID + "authorities")
    if authorities:
        parts = []
        for authority in authorities.split(";"):
            authority = authority.strip()
            if authority == OLD or authority.startswith(OLD + "."):
                authority = NEW + authority[len(OLD):]
            parts.append(authority)
        node.set(ANDROID + "authorities", ";".join(parts))

# Also rewrite any remaining package-prefixed app permissions.
for tag in ("uses-permission", "uses-permission-sdk-23", "uses-permission-sdk-m"):
    for node in manifest.iter(tag):
        name = node.get(ANDROID + "name", "")
        if name == OLD or name.startswith(OLD + "."):
            node.set(ANDROID + "name", NEW + name[len(OLD):])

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
