# qBittorrent · Classic and Material

[Open the interactive design review](https://wywywywycloud.github.io/qBittorrent-material/)

Compare the upstream Classic client at `148efd301` with the proposed Material style
at `66ba6b9c3`. Both builds use Qt 6.12 on Windows. Select a screenshot to view it at full size.

| View | Classic | Material |
| --- | --- | --- |
| Speed · Light | [![Classic speed settings in light mode](quick/111.png)](quick/294.png) | [![Material speed settings in light mode](quick/169.png)](quick/336.png) |
| Speed · Dark | [![Classic speed settings in dark mode](quick/082.png)](quick/273.png) | [![Material speed settings in dark mode](quick/140.png)](quick/315.png) |
| Transfers · Light | [![Classic transfers in light mode](quick/220.png)](quick/220.png) | [![Material transfers in light mode](quick/260.png)](quick/260.png) |
| Transfers · Dark | [![Classic transfers in dark mode](quick/202.png)](quick/202.png) | [![Material transfers in dark mode](quick/240.png)](quick/240.png) |

[Compare the rate limit fields](https://wywywywycloud.github.io/qBittorrent-material/#alignment).
Classic stacks upload and download limits in each group. Material puts the two
directions side by side and uses the same columns for both groups.

## Material layouts

The following screenshots show the proposed style across four languages.
Sizes are the actual window dimensions in device-independent pixels (DIP).

| Language | Theme | Scale | Size | Schedule | Selection | Error | Behavior | Queue |
| --- | --- | ---: | --- | --- | --- | --- | --- | --- |
| ar | Dark | 200% | 760 × 525 | [on](layouts/ar-Dark-200-on.png) · [off](layouts/ar-Dark-200-off.png) | [selection](layouts/ar-Dark-200-selection.png) | — | [behavior](layouts/ar-Dark-200-behavior.png) | [queue](layouts/ar-Dark-200-queue.png) |
| de | Light | 150% | 860 × 545 | [on](layouts/de-Light-150-on.png) · [off](layouts/de-Light-150-off.png) | [selection](layouts/de-Light-150-selection.png) | — | [behavior](layouts/de-Light-150-behavior.png) | [queue](layouts/de-Light-150-queue.png) |
| en | Dark | 150% | 920 × 650 | [on](layouts/en-Dark-150-on.png) · [off](layouts/en-Dark-150-off.png) | [selection](layouts/en-Dark-150-selection.png) | [invalid](layouts/en-Dark-150-invalid.png) | [behavior](layouts/en-Dark-150-behavior.png) | [queue](layouts/en-Dark-150-queue.png) |
| en | Light | 100% | 779 × 591 | [on](layouts/en-Light-100-on.png) · [off](layouts/en-Light-100-off.png) | [selection](layouts/en-Light-100-selection.png) | [invalid](layouts/en-Light-100-invalid.png) | [behavior](layouts/en-Light-100-behavior.png) | [queue](layouts/en-Light-100-queue.png) |
| ru | Dark | 125% | 610 × 720 | [on](layouts/ru-Dark-125-on.png) · [off](layouts/ru-Dark-125-off.png) | [selection](layouts/ru-Dark-125-selection.png) | [invalid](layouts/ru-Dark-125-invalid.png) | [behavior](layouts/ru-Dark-125-behavior.png) | [queue](layouts/ru-Dark-125-queue.png) |
| ru | Light | 200% | 962 × 525 | [on](layouts/ru-Light-200-on.png) · [off](layouts/ru-Light-200-off.png) | [selection](layouts/ru-Light-200-selection.png) | [invalid](layouts/ru-Light-200-invalid.png) | [behavior](layouts/ru-Light-200-behavior.png) | [queue](layouts/ru-Light-200-queue.png) |

[Explore the Russian layout at 125%](https://wywywywycloud.github.io/qBittorrent-material/#narrow).
In a 610 DIP window, the longest seeding option wraps its value below its label.
Both tracker headings fit in the settings pane.

## What to look for

- The settings sidebar marks the active page independently of keyboard focus.
- The [Qt Quick Controls Material style](https://doc.qt.io/qt-6/qtquickcontrols-material.html)
  supplies the Dense variant, switch, time fields and day picker. In a narrow window
  the day picker moves below the times.
- The input accepts Latin, Arabic-Indic and Persian digits. If a time is invalid,
  a range message appears and leaving the field restores the last valid time.

## Test coverage

The Windows layout check covered eight Material settings pages in 12 profiles.
All 30 groups of related controls aligned. None of the 96 page views needed
horizontal scrolling. The English windows were 640, 845 and 1150 DIP wide.
Russian and Arabic windows were 700 and 950 DIP wide.

The English validation message needs translation. Screen readers and system
high contrast settings still need testing on real desktops.
