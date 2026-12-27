#!/usr/bin/env bash
set -euo pipefail
mkdir -p out package
cp -R build/qbittorrent.app package/
cp COPYING* src/gui/desktopstyle/DESIGN-LICENSE.md package/
mkdir -p package/qbittorrent.app/Contents/PlugIns/platforms
cp "$(qmake -query QT_INSTALL_PLUGINS)/platforms/libqoffscreen.dylib" package/qbittorrent.app/Contents/PlugIns/platforms/
macdeployqt package/qbittorrent.app -qmldir=src/gui/desktopstyle -always-overwrite -no-strip
find package -path '*/Controls/Material/qmldir' | grep Material
# Ad-hoc signatures for Apple silicon. Release provenance is signed separately.
codesign --force --deep --sign - package/qbittorrent.app
codesign --verify --deep --strict --verbose package/qbittorrent.app
image="out/qBittorrent-material-macOS-$(uname -m).dmg"
hdiutil create -fs HFS+ -srcfolder package -volname qBittorrent-material "$image"
hdiutil verify "$image"
mountdir="$RUNNER_TEMP/MaterialMount"
hdiutil attach -readonly -nobrowse -mountpoint "$mountdir" "$image"
trap 'hdiutil detach "$mountdir"' EXIT
unset QT_PLUGIN_PATH QML2_IMPORT_PATH QML_IMPORT_PATH DYLD_LIBRARY_PATH DYLD_FRAMEWORK_PATH
python3 .github/material/smoke.py "$mountdir/qbittorrent.app/Contents/MacOS/qbittorrent"
