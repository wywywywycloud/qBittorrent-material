# Material interface review

These are Windows screenshots from the design branch (base `148efd301`, review `66ba6b9c3`, Qt 6.12).
Each link opens an actual client window. Sizes are in device-independent pixels
after Windows constrained the window to the available display.

| Language | Theme | Scale | Size | Schedule | Selection | Error | Behavior | Queue |
| --- | --- | ---: | --- | --- | --- | --- | --- | --- |
| ar | Dark | 200% | 760 × 525 | [on](layouts/ar-Dark-200-on.png) · [off](layouts/ar-Dark-200-off.png) | [selection](layouts/ar-Dark-200-selection.png) | — | [behavior](layouts/ar-Dark-200-behavior.png) | [queue](layouts/ar-Dark-200-queue.png) |
| de | Light | 150% | 860 × 545 | [on](layouts/de-Light-150-on.png) · [off](layouts/de-Light-150-off.png) | [selection](layouts/de-Light-150-selection.png) | — | [behavior](layouts/de-Light-150-behavior.png) | [queue](layouts/de-Light-150-queue.png) |
| en | Dark | 150% | 920 × 650 | [on](layouts/en-Dark-150-on.png) · [off](layouts/en-Dark-150-off.png) | [selection](layouts/en-Dark-150-selection.png) | [invalid](layouts/en-Dark-150-invalid.png) | [behavior](layouts/en-Dark-150-behavior.png) | [queue](layouts/en-Dark-150-queue.png) |
| en | Light | 100% | 779 × 591 | [on](layouts/en-Light-100-on.png) · [off](layouts/en-Light-100-off.png) | [selection](layouts/en-Light-100-selection.png) | [invalid](layouts/en-Light-100-invalid.png) | [behavior](layouts/en-Light-100-behavior.png) | [queue](layouts/en-Light-100-queue.png) |
| ru | Dark | 125% | 610 × 720 | [on](layouts/ru-Dark-125-on.png) · [off](layouts/ru-Dark-125-off.png) | [selection](layouts/ru-Dark-125-selection.png) | [invalid](layouts/ru-Dark-125-invalid.png) | [behavior](layouts/ru-Dark-125-behavior.png) | [queue](layouts/ru-Dark-125-queue.png) |
| ru | Light | 200% | 962 × 525 | [on](layouts/ru-Light-200-on.png) · [off](layouts/ru-Light-200-off.png) | [selection](layouts/ru-Light-200-selection.png) | [invalid](layouts/ru-Light-200-invalid.png) | [behavior](layouts/ru-Light-200-behavior.png) | [queue](layouts/ru-Light-200-queue.png) |

## Alignment checks

Across 12 combinations of window size, language and theme, all 30 groups of
comparable controls line up. None of the 96 page captures required horizontal
scrolling. The English windows were 640, 845 and 1150 DIP wide. Russian and
Arabic were tested at 700 and 950 DIP. A separate narrow profile at 125%
scaling is shown above.

| Group | Maximum edge difference before | After |
| --- | ---: | ---: |
| Speed · download | 12 DIP | 0 |
| Appearance · language, style, color scheme | 59 DIP | 0 |
| Queue · seven limits | 53 DIP | 0 |
| I2P and proxy · host | 135 DIP | 0 |
| I2P and proxy · port | 101 DIP | 0 |
| Saving management | 183 DIP | 0 |
| Web UI session limits | 132 DIP | 0 |

## What changed during review

The time selection in dark mode had white text on a pale blue background.
In the test harness its contrast rose from 1.70 to 9.02 after changing the
selected text color. The idle outline is visible in both themes. The day picker
moves under the time inputs when the row runs out of space. The input parser
accepts Latin, Arabic-Indic and Persian digits. Invalid times now show a range
and revert to the last valid value on focus loss.

[Qt's Material style](https://doc.qt.io/qt-6/qtquickcontrols-material.html)
provides the Dense variant, switch, text fields and combo box.
We tested 96 style and state combinations in a separate QML harness.
These are review observations, not an accessibility certification.

| Light | Dark |
| --- | --- |
| [![Transfer list in light mode](quick/260.png)](quick/260.png) | [![Transfer list in dark mode](quick/240.png)](quick/240.png) |
| [![Scheduler in light mode](quick/169.png)](quick/336.png) | [![Scheduler in dark mode](quick/140.png)](quick/315.png) |

## Narrow windows

At 610 DIP and 125% scale, the Russian BitTorrent page now fits the 433 DIP viewport.
The previous layout needed 476 DIP. Qt wraps the longest seeding row and the tracker
titles keep the system text size. [Compare the screenshots](https://wywywywycloud.github.io/qBittorrent-material/#narrow).
The scheduler reserves space for the error before editing begins.

## Limits

The new English error message needs translation. Full screen-reader testing
and high-contrast testing on real desktops remain open. The screenshots are
design comparisons, independent of the release VM tests.
