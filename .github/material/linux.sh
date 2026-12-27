#!/usr/bin/env bash
set -euo pipefail
mkdir -p out AppDir/usr/share/doc/qBittorrent-material
cp COPYING* src/gui/desktopstyle/DESIGN-LICENSE.md AppDir/usr/share/doc/qBittorrent-material/
DESTDIR="$PWD/AppDir" cmake --install build
for tool in linuxdeploy linuxdeploy-plugin-qt linuxdeploy-plugin-appimage; do
  curl -fsSL --retry 3 -O "https://github.com/linuxdeploy/$tool/releases/download/continuous/$tool-x86_64.AppImage"
done
sha256sum -c <<'END'
36afdc02a991409fc418c110ecc23b1d0e89b792b437551d64a165c585efb0a1  linuxdeploy-x86_64.AppImage
cfc1055b2b9dbc08412b579f20990b7b41a17b61beaa5847dc9477c96c9e9617  linuxdeploy-plugin-qt-x86_64.AppImage
31e9f25d8f6169cd27cf443facf36232f95a47dd890b007adcda375cacc1b098  linuxdeploy-plugin-appimage-x86_64.AppImage
END
chmod +x linuxdeploy*.AppImage
export QML_SOURCES_PATHS="$PWD/src/gui/desktopstyle"
export EXTRA_PLATFORM_PLUGINS="libqoffscreen.so"
export APPIMAGE_EXTRACT_AND_RUN=1
# Do not bundle the optional Qt plugin drivers for external databases.
mkdir -p "$RUNNER_TEMP/unused"
restore_plugins() {
  for plugin in "$RUNNER_TEMP/unused"/*.so; do
    if [[ -f "$plugin" ]]; then
      case "$(basename "$plugin")" in
        libqsql*) mv "$plugin" "$QT_PLUGIN_PATH/sqldrivers/" ;;
        libqtiff.so) mv "$plugin" "$QT_PLUGIN_PATH/imageformats/" ;;
      esac
    fi
  done
}
trap restore_plugins EXIT
for driver in sqldrivers/libqsql{mimer,mysql,oci}.so imageformats/libqtiff.so; do
  if test -f "$QT_PLUGIN_PATH/$driver"; then mv "$QT_PLUGIN_PATH/$driver" "$RUNNER_TEMP/unused/"; fi
done
./linuxdeploy-x86_64.AppImage --appdir AppDir --plugin qt
restore_plugins
trap - EXIT
find AppDir -path '*/Controls/Material/qmldir' | grep Material
# AppImage file managers look for a top-level .DirIcon.
cp dist/unix/menuicons/192x192/apps/qbittorrent.png AppDir/qbittorrent.png
ln -s qbittorrent.png AppDir/.DirIcon
mkdir -p AppDir/apprun-hooks
cp .github/workflows/helper/appimage/export_vars.sh AppDir/apprun-hooks/
image="out/qBittorrent-material-Linux-x86_64.AppImage"
NO_APPSTREAM=1 OUTPUT="$image" ./linuxdeploy-x86_64.AppImage --appdir AppDir --output appimage
unset QT_PLUGIN_PATH LD_LIBRARY_PATH QML2_IMPORT_PATH QML_IMPORT_PATH
"$image" --appimage-extract >/dev/null
test -s squashfs-root/.DirIcon
test -s squashfs-root/usr/qml/QtQuick/Controls/Material/libqtquickcontrols2materialstyleplugin.so
python3 .github/material/smoke.py "$PWD/squashfs-root/AppRun"
