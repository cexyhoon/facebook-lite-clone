# Lite1 MSYS split build

The base APK alone does not contain the installed MSYS feature splits. The CI workflow therefore requires a separate archive named `Lite543-msys-splits.zip`.

## Required input archive

Put exactly these ten original ARM64 split APKs at the ZIP root:

- `split_msys.apk`
- `split_msysinfra.apk`
- `split_s_msys_rtc.apk`
- `split_s_boost_msys.apk`
- `split_s_boost_msysinfra.apk`
- `split_s_fizz_mnshttp_msys.apk`
- `split_s_mediastreaming_msys_rtc.apk`
- `split_s_mediastreaming_msysinfra.apk`
- `split_s_mnshttp_msys_rtc.apk`
- `split_shared_fizz_ms_profilo.apk`

All ten must come from the same installed Facebook Lite build as the base APK. The workflow compares each split's package, split name, feature-split flag, version code and version name with the rebuilt base. A mismatch stops the build.

Do not rename split APK contents or decode/rebuild them manually before archiving. The CI script decodes each APK, changes only the package identity and clone-owned manifest identifiers, rebuilds it, aligns it and signs it with the same Lite1 keystore used for the base.

## Build output

The GitHub Actions artifact `Lite1-APK-ARM64` contains:

- `Lite1.apk` — cloned base package
- `split_*.apk` — the ten rebuilt MSYS feature splits

Install the base and all ten splits together on a test device:

```sh
adb install-multiple -r Lite1.apk split_msys.apk split_msysinfra.apk split_s_msys_rtc.apk split_s_boost_msys.apk split_s_boost_msysinfra.apk split_s_fizz_mnshttp_msys.apk split_s_mediastreaming_msys_rtc.apk split_s_mediastreaming_msysinfra.apk split_s_mnshttp_msys_rtc.apk split_shared_fizz_ms_profilo.apk
```

This is a private compatibility test build. It does not modify the original `com.facebook.lite` installation.
