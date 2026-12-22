# Facebook Lite 542 — Lite1 to Lite0

Independent ARM64 clones based on Facebook Lite **542.0.0.7.103**.

> **Stable baseline:** Lite1 is the verified working build. Its original APK is preserved as a release asset without rebuilding or modifying it. Lite2–Lite9 and Lite0 are separate package variants generated from the same Lite 542 source and the same signing key.

## Downloads

| App | Android package | Download |
|---|---|---|
| Lite1 (stable baseline) | `com.cexyhoon.facebooklite1` | [Download Lite1 APK](https://github.com/cexyhoon/facebook-lite-clone/releases/download/lite1-v542.0.0.7.103/Lite1.apk) |
| Lite2 | `com.cexyhoon.facebooklite2` | [Download Lite2 APK](https://github.com/cexyhoon/facebook-lite-clone/releases/download/lite2-v542.0.0.7.103/Lite2.apk) |
| Lite3 | `com.cexyhoon.facebooklite3` | [Download Lite3 APK](https://github.com/cexyhoon/facebook-lite-clone/releases/download/lite3-v542.0.0.7.103/Lite3.apk) |
| Lite4 | `com.cexyhoon.facebooklite4` | [Download Lite4 APK](https://github.com/cexyhoon/facebook-lite-clone/releases/download/lite4-v542.0.0.7.103/Lite4.apk) |
| Lite5 | `com.cexyhoon.facebooklite5` | [Download Lite5 APK](https://github.com/cexyhoon/facebook-lite-clone/releases/download/lite5-v542.0.0.7.103/Lite5.apk) |
| Lite6 | `com.cexyhoon.facebooklite6` | [Download Lite6 APK](https://github.com/cexyhoon/facebook-lite-clone/releases/download/lite6-v542.0.0.7.103/Lite6.apk) |
| Lite7 | `com.cexyhoon.facebooklite7` | [Download Lite7 APK](https://github.com/cexyhoon/facebook-lite-clone/releases/download/lite7-v542.0.0.7.103/Lite7.apk) |
| Lite8 | `com.cexyhoon.facebooklite8` | [Download Lite8 APK](https://github.com/cexyhoon/facebook-lite-clone/releases/download/lite8-v542.0.0.7.103/Lite8.apk) |
| Lite9 | `com.cexyhoon.facebooklite9` | [Download Lite9 APK](https://github.com/cexyhoon/facebook-lite-clone/releases/download/lite9-v542.0.0.7.103/Lite9.apk) |
| Lite0 | `com.cexyhoon.facebooklite0` | [Download Lite0 APK](https://github.com/cexyhoon/facebook-lite-clone/releases/download/lite0-v542.0.0.7.103/Lite0.apk) |

The release links become active as each GitHub Actions build publishes its APK.

## Build details

- Source app: Facebook Lite 542.0.0.7.103
- Architecture: ARM64-v8a
- Android package IDs: unique per clone, allowing side-by-side installation
- Signing: all variants use the repository's same release keystore so future updates retain signature continuity
- Build pipeline: GitHub Actions matrix; each variant is independently verified, aligned, signed, and published as a GitHub Release

## Build status

[Open GitHub Actions](https://github.com/cexyhoon/facebook-lite-clone/actions)

## Installation

Download the APK for the variant you want, open it on Android, and approve installation. Different Lite variants can coexist because their package IDs are different.

## Important

Lite1 is the known-good baseline. Do not replace its release asset with an untested build. Test new variants independently before treating them as stable.
