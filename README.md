# 🎙️ Bar Pistolwhip'd

![Android](https://img.shields.io/badge/platform-Android-3DDC84?logo=android&logoColor=white)
![Version](https://img.shields.io/badge/version-1.0.3-blue)
![Build](https://img.shields.io/badge/build-GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)
![License](https://img.shields.io/badge/upstream%20license-GPL--3.0--only-informational)

A no-nonsense Android microphone recorder with a Quick Settings tile and recording controls in its persistent notification — now branded as **Bar Pistolwhip'd**.

This is a derivative build of [BAR by Patryk Miś](https://github.com/PatrykMis/BAR), with a focused notification Stop-action fix and distinct app identity. The upstream project remains credited; this repository maintains the reproducible changes used to build the APK.

## 🎯 Why This Exists

I wanted a recorder that can be started from Android Quick Settings and controlled without having to reopen the app just to stop and save a recording. The notification Stop action was added to close that gap and was physically tested before this branding release.

## ✨ What It Does

- **Quick Settings recording tile** — start recording from the Android shade.
- **Persistent recording notification** — provides recording controls while recording.
- **Pause / Resume** — pause and continue an active recording from its notification.
- **Stop and save** — stop through the notification; the recorder follows its normal finalization path and saves the recording.
- **Distinct derivative identity** — the Android app label and in-app product-name resources use **Bar Pistolwhip'd**.
- **Existing settings retained** — recording configuration remains based on upstream BAR; unrelated recording behavior has not been redesigned.

## 📦 Releases

The installable APK and SHA-256 checksum are published as assets on the matching GitHub Release.

- **Latest target:** [Bar Pistolwhip'd 1.0.3](../../releases/tag/v1.0.3) — branding update; device verification required.
- [All releases](../../releases)

APK filename for this release: `Bar Pistolwhip'd 1.0.3.apk`.

These are debug/sideloading builds signed with Gradle's debug key. They are not production-signed or Play Store releases.

## 📱 Install & Use

1. Download the APK from the [v1.0.3 release](../../releases/tag/v1.0.3).
2. Install it on Android. If Android requests permission to install from this source, allow the installer you used.
3. Grant microphone permission and allow notifications.
4. Add the recorder tile to Quick Settings if it is not already present.
5. Tap the tile to start recording.
6. Use Pause / Resume / Stop in the persistent recording notification.
7. After Stop, confirm the recording is saved in the configured output location.

**Compatibility:** upstream project minimum Android version is API 33 (Android 13). The derivative retains application ID `com.patrykmis.bar.debug` so it remains an update of the earlier derivative builds.

## 🧪 Testing & Acceptance

| Check | Status |
|---|---|
| v1.0.1 notification Stop action on physical phone | Passed by user |
| v1.0.2 CI build and release publication | Passed |
| v1.0.3 branding patch and metadata verification | Included in release workflow |
| v1.0.3 Gradle build and automated checks | Verify in Actions |
| v1.0.3 installer, Settings > Apps, launcher and app drawer name | Requires device check |
| v1.0.3 Start / Pause / Resume / Stop / saved-file regression | Requires device check |

CI success confirms that the source compiled and the APK was generated; it does not prove physical-device behavior. The app's displayed name and recording behavior must be checked on the target phone before this release is considered fully accepted.

## 🛠️ Repository & Build

This repository contains reproducible patches and versioned GitHub Actions workflows. The Android application source is checked out from a pinned upstream commit during each release build; upstream source is not silently copied into this repository.

```text
.
├── .github/
│   └── workflows/
│       ├── release-1.0.0.yml
│       ├── release-1.0.1.yml
│       ├── release-1.0.2.yml
│       └── release-1.0.3.yml
├── scripts/
│   ├── apply-notification-stop-patch.py
│   └── apply-bar-pistolwhipd-branding.py
└── README.md
```

### Reproduce the release build

The workflow uses Ubuntu, JDK 25, and the upstream Gradle wrapper.

From a checkout of this repository:

```bash
git clone https://github.com/pistolwhip-justin/BAR-Released.git
cd BAR-Released
git checkout <release-source-commit>
git clone https://github.com/PatrykMis/BAR.git upstream/BAR
cd upstream/BAR
git checkout 4b6a49ab3e53e1862bd49f07ac4007c1cba8af5e
cd ../..
python3 scripts/apply-notification-stop-patch.py
python3 scripts/apply-bar-pistolwhipd-branding.py
cd upstream/BAR
./gradlew build --no-daemon
```

The canonical release build is the version-specific GitHub Actions workflow. It verifies the patched app name and version, builds and checks the APK, calculates SHA-256, and publishes the APK and checksum to an immutable versioned release.

### Release safety

- Every version has its own workflow and release tag.
- Published releases and assets are never overwritten.
- The workflow refuses to modify an existing incomplete release.
- The release tag is created from the exact source commit used by the workflow.
- APK binaries are not committed to the repository.
- No signing keys or credentials belong in source control.

## 🧭 Development Notes

- Keep changes focused and preserve working recording behavior.
- Preserve the upstream package, namespace, source attribution, copyright notices, and license.
- The product name is **Bar Pistolwhip'd**. The upstream project name **BAR** remains only where needed for attribution or technical/source identification.
- The Stop action must continue to stop the recording cleanly, release microphone access, and save the file.
- Update this README with every release phase.

## 📜 Upstream License & Acknowledgment

Bar Pistolwhip'd is derived from [BAR](https://github.com/PatrykMis/BAR) by Patryk Miś and contributors. The upstream project is licensed under **GPL-3.0-only**. Its license and copyright notices must remain intact. This derivative does not claim upstream authorship or endorsement.

## ⚠️ Limitations

- Debug signing is intended for testing and sideloading.
- A successful automated build is not a substitute for physical-device validation.
- The Android application ID and source namespace retain upstream identifiers for compatibility.
- The derivative branding does not imply that upstream update services, if any, have been redirected; any updater behavior must be inspected before enabling it.

---

Last updated: 2026-12-25
