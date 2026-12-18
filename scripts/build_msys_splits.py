#!/usr/bin/env python3
"""Rebuild and sign the verified Facebook Lite 543 MSYS feature splits for Lite1.

Input ZIP must contain the ten original split APKs at its root:
  split_msys.apk, split_msysinfra.apk, split_s_msys_rtc.apk,
  split_s_boost_msys.apk, split_s_boost_msysinfra.apk,
  split_s_fizz_mnshttp_msys.apk, split_s_mediastreaming_msys_rtc.apk,
  split_s_mediastreaming_msysinfra.apk, split_s_mnshttp_msys_rtc.apk,
  split_shared_fizz_ms_profilo.apk
"""
import argparse
import os
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

OLD_PACKAGE = "com.facebook.lite"
NEW_PACKAGE = "com.cexyhoon.facebooklite1"
ANDROID = "{http://schemas.android.com/apk/res/android}"
EXPECTED = {
    "split_msys.apk": "msys",
    "split_msysinfra.apk": "msysinfra",
    "split_s_msys_rtc.apk": "s_msys_rtc",
    "split_s_boost_msys.apk": "s_boost_msys",
    "split_s_boost_msysinfra.apk": "s_boost_msysinfra",
    "split_s_fizz_mnshttp_msys.apk": "s_fizz_mnshttp_msys",
    "split_s_mediastreaming_msys_rtc.apk": "s_mediastreaming_msys_rtc",
    "split_s_mediastreaming_msysinfra.apk": "s_mediastreaming_msysinfra",
    "split_s_mnshttp_msys_rtc.apk": "s_mnshttp_msys_rtc",
    "split_shared_fizz_ms_profilo.apk": "shared_fizz_ms_profilo",
}
PERMISSION_TAGS = {"permission", "permission-tree", "permission-group"}


def run(args):
    print("+", " ".join(map(str, args)), flush=True)
    subprocess.run(list(map(str, args)), check=True)


def manifest_info(path):
    root = ET.parse(path).getroot()
    return root, {
        "package": root.get("package"),
        "split": root.get("split"),
        "versionCode": root.get(ANDROID + "versionCode"),
        "versionName": root.get(ANDROID + "versionName"),
        "isFeatureSplit": root.get(ANDROID + "isFeatureSplit"),
    }


def rewrite_manifest(path, expected_split, base_version):
    root, info = manifest_info(path)
    if info["package"] != OLD_PACKAGE:
        raise SystemExit(f"{path}: expected package {OLD_PACKAGE}, got {info['package']}")
    if info["split"] != expected_split:
        raise SystemExit(f"{path}: expected split={expected_split}, got {info['split']}")
    if info["isFeatureSplit"] != "true":
        raise SystemExit(f"{path}: not marked android:isFeatureSplit=true")
    for key in ("versionCode", "versionName"):
        if info[key] != base_version[key]:
            raise SystemExit(
                f"{path}: {key} mismatch: split={info[key]!r}, base={base_version[key]!r}"
            )

    root.set("package", NEW_PACKAGE)
    for node in root.iter():
        if node.tag in PERMISSION_TAGS:
            name = node.get(ANDROID + "name", "")
            if name == "com.facebook" or name.startswith("com.facebook."):
                node.set(ANDROID + "name", NEW_PACKAGE + name[len("com.facebook"):])
        authorities = node.get(ANDROID + "authorities")
        if authorities:
            rewritten = []
            for authority in authorities.split(";"):
                authority = authority.strip()
                if authority == OLD_PACKAGE or authority.startswith(OLD_PACKAGE + "."):
                    authority = NEW_PACKAGE + authority[len(OLD_PACKAGE):]
                rewritten.append(authority)
            node.set(ANDROID + "authorities", ";".join(rewritten))
    ET.register_namespace("android", "http://schemas.android.com/apk/res/android")
    ET.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", required=True)
    parser.add_argument("--base-manifest", required=True)
    parser.add_argument("--apktool", required=True)
    parser.add_argument("--zipalign", required=True)
    parser.add_argument("--apksigner", required=True)
    parser.add_argument("--keystore", required=True)
    parser.add_argument("--key-alias", default="lite1")
    parser.add_argument("--password-env", default="KEYSTORE_PASSWORD")
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()

    password = os.environ.get(args.password_env)
    if not password:
        raise SystemExit(f"Missing environment variable {args.password_env}")
    base_root, base = manifest_info(args.base_manifest)
    if base["package"] != NEW_PACKAGE:
        raise SystemExit(f"Base manifest package is not {NEW_PACKAGE}: {base['package']}")
    if not base["versionCode"] or not base["versionName"]:
        raise SystemExit("Base manifest is missing versionCode/versionName")
    base_version = {"versionCode": base["versionCode"], "versionName": base["versionName"]}

    out = Path(args.output_dir)
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    with zipfile.ZipFile(args.archive) as archive:
        names = set(archive.namelist())
        missing = sorted(set(EXPECTED) - names)
        if missing:
            raise SystemExit("Split archive is missing: " + ", ".join(missing))
        unexpected_apks = sorted(
            n for n in names if n.lower().endswith(".apk") and n not in EXPECTED
        )
        if unexpected_apks:
            raise SystemExit("Unexpected APKs in split archive: " + ", ".join(unexpected_apks))
        for name in EXPECTED:
            if Path(name).name != name:
                raise SystemExit(f"Unsafe archive path: {name}")

        with tempfile.TemporaryDirectory(prefix="lite1-msys-") as temp:
            work = Path(temp)
            for filename, split_name in EXPECTED.items():
                source = work / filename
                source.write_bytes(archive.read(filename))
                decoded = work / (split_name + "-decoded")
                unsigned = work / (split_name + "-unsigned.apk")
                aligned = work / (split_name + "-aligned.apk")
                output = out / filename

                run([args.apktool, "d", "--no-src", "-f", source, "-o", decoded])
                manifest = decoded / "AndroidManifest.xml"
                rewrite_manifest(manifest, split_name, base_version)
                run([args.apktool, "b", "--use-aapt2", decoded, "-o", unsigned])

                # Re-open the rebuilt APK and verify identity before signing.
                verify_dir = work / (split_name + "-verify")
                run([args.apktool, "d", "--no-src", "-f", unsigned, "-o", verify_dir])
                _, rebuilt = manifest_info(verify_dir / "AndroidManifest.xml")
                if rebuilt["package"] != NEW_PACKAGE or rebuilt["split"] != split_name:
                    raise SystemExit(f"Rebuilt split identity mismatch: {filename}")
                for key, value in base_version.items():
                    if rebuilt[key] != value:
                        raise SystemExit(f"Rebuilt {filename} {key} mismatch")

                run([args.zipalign, "-p", "-f", "4", unsigned, aligned])
                env = os.environ.copy()
                run([
                    args.apksigner, "sign", "--ks", args.keystore,
                    "--ks-key-alias", args.key_alias,
                    "--ks-pass", f"env:{args.password_env}",
                    "--key-pass", f"env:{args.password_env}",
                    "--out", output, aligned,
                ])
                run([args.apksigner, "verify", "--verbose", output])
                print(f"Built {output} ({split_name})", flush=True)

    print(f"Successfully built {len(EXPECTED)} Lite1 MSYS feature splits in {out}")


if __name__ == "__main__":
    main()
