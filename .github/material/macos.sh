#!/usr/bin/env bash
set -euo pipefail
mkdir -p out package
cp -R build/qbittorrent.app package/
cp COPYING* src/gui/desktopstyle/DESIGN-LICENSE.md package/
mkdir -p package/qbittorrent.app/Contents/PlugIns/platforms
cp "$(qmake -query QT_INSTALL_PLUGINS)/platforms/libqoffscreen.dylib" package/qbittorrent.app/Contents/PlugIns/platforms/
# qBittorrent uses SQLite. Do not copy SDK drivers that need external database clients.
drivers="$(qmake -query QT_INSTALL_PLUGINS)/sqldrivers"
test -s "$drivers/libqsqlite.dylib"
mkdir "$RUNNER_TEMP/extra-drivers"
restore_drivers() {
  for driver in "$RUNNER_TEMP/extra-drivers"/*.dylib; do
    if [[ -f "$driver" ]]; then mv "$driver" "$drivers/"; fi
  done
}
trap restore_drivers EXIT
for driver in "$drivers"/*.dylib; do
  if [[ "$driver" != "$drivers/libqsqlite.dylib" ]]; then mv "$driver" "$RUNNER_TEMP/extra-drivers/"; fi
done
macdeployqt package/qbittorrent.app -qmldir=src/gui/desktopstyle -always-overwrite -no-strip
restore_drivers
trap - EXIT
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
app="$mountdir/qbittorrent.app"
codesign --verify --deep --strict --verbose "$app"
test -s "$app/Contents/PlugIns/sqldrivers/libqsqlite.dylib"
test -s "$app/Contents/Resources/qml/QtQuick/Controls/Material/libqtquickcontrols2materialstyleplugin.dylib"
test -s "$app/Contents/Resources/qml/QtQuick/Layouts/libqquicklayoutsplugin.dylib"
# Keep the IPC socket under the macOS UNIX domain socket length limit.
export TMPDIR="$(mktemp -d /tmp/qbt.XXXXXXXX)"
unset QT_PLUGIN_PATH QML2_IMPORT_PATH QML_IMPORT_PATH DYLD_LIBRARY_PATH DYLD_FRAMEWORK_PATH
python3 .github/material/smoke.py "$mountdir/qbittorrent.app/Contents/MacOS/qbittorrent"
