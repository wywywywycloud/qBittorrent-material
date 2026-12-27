# qBittorrent-material releases

Use the [fork's releases](https://github.com/wywywywycloud/qBittorrent-material/releases)
and check the version, architecture and VM results in the release notes.
A GitHub Actions build artifact is a candidate until it has been verified and
included in a release.

Each release includes a SHA-256 manifest and a signed Sigstore attestation.
Use GitHub CLI to check the downloaded file before opening it.

```sh
gh attestation verify FILE --repo wywywywycloud/qBittorrent-material --source-ref refs/heads/material
```

Use the same command with the checksum file. For offline verification, add
the corresponding bundle using `--bundle PLATFORM.sigstore.json` and a trusted
root as described in [GitHub's guide](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/verify-attestations-offline).

GitHub's attestation identifies the source repository, workflow and commit.
It is separate from Windows Authenticode, Apple Developer ID, notarization and
the upstream project's OpenPGP key. macOS packages use an ad-hoc signature for
local integrity. The OS may warn about an unrecognized publisher.

| Target | Package | Test environment |
| --- | --- | --- |
| Windows x64 | ZIP with runtime libraries | Windows Server 2025 |
| Linux x86-64 | AppImage | Ubuntu 24.04 |
| macOS arm64 | DMG | macOS 15 |
| FreeBSD amd64 | tar.xz with a list of required system packages | FreeBSD 15.1 |

The build runs the native test suite and Qt Quick interaction tests on each VM.
The startup check uses the offscreen Qt platform with a temporary profile.
This covers initialization and loading the runtime. It does not test transfers,
every desktop environment, screen readers or hardware acceleration.

Upstream also lists OS/2. This edition needs Qt 6.10 with Qt Quick Controls.
The [OS/2 Qt port](https://github.com/bitwiseworks/qtbase-os2) targets Qt 5.
We have no verified build or supported package for OS/2.
