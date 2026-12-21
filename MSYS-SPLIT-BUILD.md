# Lite1 542 base APK build

The current Lite1 workflow targets Facebook Lite **542.0.0.7.103** and builds a separate ARM64 base APK with package name `com.cexyhoon.facebooklite1`.

## Source

The workflow extracts `Lite-arm64-unpacked.apk` from `Lite-arm64-unpacked.zip` and validates its package, version, secondary DEX files and ARM64 native library before decoding it.

The workflow preserves the original secondary DEX payloads in `assets/secondary-program-dex-jars/`, runs `scripts/prepare_lite1.py`, rebuilds with Apktool 2.11.1 using AAPT2, verifies the rebuilt manifest and DEX metadata, then zipaligns and signs the base APK.

## Signing secrets

Configure these repository Actions secrets:

- `LITE1_KEYSTORE_BASE64` — base64-encoded release keystore containing alias `lite1`.
- `LITE1_KEYSTORE_PASSWORD` — keystore and key password.

Never commit the keystore or its password to the repository.

## Build output

Run the **Build Lite1 APK (542)** workflow manually from the Actions tab. The artifact `Lite1-542-APK-ARM64` contains:

- `Lite1-542.apk` — signed ARM64 base APK, package `com.cexyhoon.facebooklite1`.

## MSYS feature splits

The repository currently has no verified 542-matching MSYS feature split archive. The previously collected `Lite543-msys-splits.zip` belongs to version 543 and must **not** be combined with the 542 base APK.

This workflow therefore uploads only the 542 base APK. MSYS-dependent features may remain unavailable until matching 542 split APKs are obtained and independently verified against the 542 base version and signing identity.

This is a private compatibility test build. It does not replace or modify the original `com.facebook.lite` package.
