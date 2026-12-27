# qBittorrent-material

A refreshed desktop edition of [qBittorrent](https://www.qbittorrent.org/) by
[wywywywycloud](https://github.com/wywywywycloud). This independent fork tracks
[stable 5.3.2](https://github.com/qbittorrent/qBittorrent/releases/tag/release-5.3.2).

**What changed**

Settings navigation and the speed scheduler use
[Qt Quick Controls Material](https://doc.qt.io/qt-6/qtquickcontrols-material.html).
The Dense desktop variant keeps controls compact. Outlined time fields, visible
keyboard focus and a separate marker for the active page help distinguish
selection from focus in both light and dark themes. At narrow widths the day
selector moves below the times. The transfer list and other dialogs use
Qt Widgets with coordinated colors, spacing and selection feedback.

| Light | Dark |
| --- | --- |
| [![Transfer list in light mode](https://raw.githubusercontent.com/wywywywycloud/qBittorrent-material/4adbb16b0144e91935110946673d16d72604a873/quick/260.png)](https://raw.githubusercontent.com/wywywywycloud/qBittorrent-material/4adbb16b0144e91935110946673d16d72604a873/quick/260.png) | [![Transfer list in dark mode](https://raw.githubusercontent.com/wywywywycloud/qBittorrent-material/4adbb16b0144e91935110946673d16d72604a873/quick/240.png)](https://raw.githubusercontent.com/wywywywycloud/qBittorrent-material/4adbb16b0144e91935110946673d16d72604a873/quick/240.png) |
| [![Schedule in light mode](https://raw.githubusercontent.com/wywywywycloud/qBittorrent-material/4adbb16b0144e91935110946673d16d72604a873/quick/169.png)](https://raw.githubusercontent.com/wywywywycloud/qBittorrent-material/4adbb16b0144e91935110946673d16d72604a873/quick/336.png) | [![Schedule in dark mode](https://raw.githubusercontent.com/wywywywycloud/qBittorrent-material/4adbb16b0144e91935110946673d16d72604a873/quick/140.png)](https://raw.githubusercontent.com/wywywywycloud/qBittorrent-material/4adbb16b0144e91935110946673d16d72604a873/quick/315.png) |

[Interactive design report](https://wywywywycloud.github.io/qBittorrent-material/?v=4adbb16) ·
[Narrow layouts](https://wywywywycloud.github.io/qBittorrent-material/?v=4adbb16#narrow) ·
[Windows preview at 100–200% scaling](https://github.com/wywywywycloud/qBittorrent-material/tree/4adbb16b0144e91935110946673d16d72604a873)

**Try it**

Build with Qt 6.10 or later, including Qt Quick Widgets, Qt Quick Controls and
the Material QML module. Follow [INSTALL](INSTALL) below. Material is on by
default. To return to the classic interface, clear **Tools → Options → Behavior →
Use Material style** and restart. External themes and the OS high contrast
preference take precedence at startup. Use `-DQUICK_MATERIAL=OFF` for a
Widgets-only build. To test alongside an existing client, use a separate
`--profile=<directory>`.

**Updates**

We aim to sync with upstream stable releases roughly every two months.
Critical security and stability fixes are reviewed as soon as they appear and
can ship ahead of that schedule.

[Releases](https://github.com/wywywywycloud/qBittorrent-material/releases) ·
[Builds and VM tests](https://github.com/wywywywycloud/qBittorrent-material/actions/workflows/material.yml) ·
[Report a fork issue](https://github.com/wywywywycloud/qBittorrent-material/issues) ·
[Design by wywywywycloud · GPL-3.0](src/gui/desktopstyle/DESIGN-LICENSE.md)

The documentation below describes upstream qBittorrent. Its PGP key, download
links, badges and support channels belong to the upstream project.
Fork packages use their own [verification procedure](RELEASES.md).

---

# qBittorrent - A BitTorrent client in Qt

[![GitHub Actions CI Status](https://github.com/qbittorrent/qBittorrent/actions/workflows/ci_ubuntu.yaml/badge.svg)](https://github.com/qbittorrent/qBittorrent/actions)
[![Coverity Status](https://scan.coverity.com/projects/5494/badge.svg)](https://scan.coverity.com/projects/5494)

qBittorrent is a [BitTorrent] client programmed in C++ / Qt that uses
[libtorrent] (sometimes called libtorrent-rasterbar) by Arvid Norberg.

It aims to be a good alternative to all other BitTorrent clients
out there. qBittorrent is fast, stable and provides Unicode
support as well as many features.

The free [IP to Country Lite database] by [DB-IP] is used for resolving the countries of peers.
The database is licensed under the [Creative Commons Attribution 4.0 International License].

[BitTorrent]: https://en.wikipedia.org/wiki/BitTorrent
[Creative Commons Attribution 4.0 International License]: https://creativecommons.org/licenses/by/4.0/
[DB-IP]: https://db-ip.com/
[IP to Country Lite database]: https://db-ip.com/db/download/ip-to-country-lite
[libtorrent]: https://libtorrent.org/

## Installation

Refer to the [INSTALL] file.

[INSTALL]: INSTALL

## License

Refer to the [COPYING] file.

[COPYING]: COPYING

## PGP Public Key

Starting from v3.3.4 all source tarballs and binaries are signed. \
The key currently used is 4096R/[5B7CC9A2](https://pgp.mit.edu/pks/lookup?op=get&search=0x6E4A2D025B7CC9A2) with fingerprint `D8F3DA77AAC6741053599C136E4A2D025B7CC9A2`. \
You can also [download it](https://github.com/qbittorrent/qBittorrent/raw/master/5B7CC9A2.asc). \
**PREVIOUSLY** the following key was used to sign the v3.3.4 source tarballs and v3.3.4 Windows installer **only**: 4096R/[520EC6F6](https://pgp.mit.edu/pks/lookup?op=get&search=0xA1ACCAE4520EC6F6) with fingerprint `F4A5FD201B117B1C2AB590E2A1ACCAE4520EC6F6`.

## Misc

For more information please visit:
<https://www.qbittorrent.org>

Check out our wiki at:
<https://wiki.qbittorrent.org>

Use the forum for troubleshooting before reporting bugs:
<https://forum.qbittorrent.org>

Please report any bug (or feature request) to:
<https://bugs.qbittorrent.org>

Official IRC channel:
[#qbittorrent on irc.libera.chat](ircs://irc.libera.chat:6697/qbittorrent)

-----------------------------------------------------

sledgehammer999 \<<sledgehammer999@qbittorrent.org>\>
