"""Package and test the UCRT64 build from the repository root."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile


root = Path.cwd()
prefix = Path(sys.prefix)
tools = prefix / "bin"
system = Path(os.environ["SystemRoot"])
stage = root / "package"
archive = root / "out" / "qBittorrent-material-Windows-x64.zip"
style = root / "src/gui/desktopstyle"


def deploy():
    stage.mkdir()
    exe = stage / "qbittorrent.exe"
    shutil.copy2(root / "build" / exe.name, exe)
    subprocess.run([
        tools / "windeployqt.exe", "--release", "--qmldir", style,
        "--exclude-plugins", "qsqlibase,qsqlmysql,qsqlodbc,qsqlpsql",
        "--dir", stage, "--qml-deploy-dir", stage / "qml", exe
    ], check=True)
    # The archive smoke test uses Qt's offscreen backend.
    shutil.copy2(prefix / "share/qt6/plugins/platforms/qoffscreen.dll", stage / "platforms")
    # Some MSYS2 packages omit the translation index used by windeployqt.
    for catalog in (prefix / "share/qt6/translations").glob("qtbase_*.qm"):
        (stage / "translations").mkdir(exist_ok=True)
        shutil.copy2(catalog, stage / "translations")
    (stage / "qt.conf").write_text(
        "[Paths]\nPrefix=.\nPlugins=.\nQmlImports=qml\nTranslations=translations\n",
        encoding="utf-8")
    for path in ("platforms/qwindows.dll", "qml/QtQuick/Controls/Material/qmldir",
                 "qml/QtQuick/Controls/Material/qtquickcontrols2materialstyleplugin.dll"):
        if not (stage / path).is_file():
            raise FileNotFoundError(f"Missing Qt runtime file: {path}")

    # Start with every deployed plugin as well as the executable. Plugins
    # loaded by Qt can depend on libraries absent from the EXE import table.
    pending = [exe, *stage.rglob("*.dll")]
    imports = set()
    missing = set()
    while pending:
        binary = pending.pop()
        output = subprocess.check_output([tools / "objdump.exe", "-p", binary],
                                         text=True, errors="replace")
        for name in re.findall(r"DLL Name:\s*(\S+)", output):
            if name.lower() in imports:
                continue
            imports.add(name.lower())
            if (stage / name).is_file() or name.lower().startswith(("api-ms-", "ext-ms-")):
                continue
            src = tools / name
            if src.is_file():
                pending.append(Path(shutil.copy2(src, stage / name)))
            elif not (system / "System32" / name).is_file():
                missing.add(name)
    if missing:
        raise RuntimeError(f"Unresolved imports: {sorted(missing)}")
    print(f"Checked {len(imports)} imports", flush=True)


def credits():
    for path in root.glob("COPYING*"):
        if path.is_file():
            shutil.copy2(path, stage)
    shutil.copy2(style / "DESIGN-LICENSE.md", stage)
    # Map deployed DLL names to installed UCRT64 package manifests.
    files = {path.name.lower() for path in stage.rglob("*.dll")}
    packages = {"qt6-base", "qt6-declarative", "qt6-svg", "qt6-tools",
                "boost", "boost-libs", "libtorrent-rasterbar", "openssl", "sqlite", "zlib"}
    versions = []
    database = prefix.parent / "var/lib/pacman/local"
    for manifest in database.glob("mingw-w64-ucrt-x86_64-*/files"):
        paths = manifest.read_text(encoding="utf-8", errors="replace").splitlines()
        if any(s.rsplit("/", 1)[-1].lower() in files for s in paths):
            versions.append(manifest.parent.name)
            packages.add(manifest.parent.name.removeprefix("mingw-w64-ucrt-x86_64-").rsplit("-", 2)[0])
    for name in sorted(packages):
        licenses = prefix / "share/licenses" / name
        if licenses.is_dir():
            shutil.copytree(licenses, stage / "licenses" / name)
    (stage / "THIRD-PARTY.txt").write_text(
        "qBittorrent uses Qt and Qt Quick Controls Material, libtorrent-rasterbar,\n"
        "Boost, OpenSSL, SQLite, zlib and other libraries distributed by MSYS2.\n"
        "Third-party components retain their original copyrights and licenses.\n"
        "See licenses/ for the notices supplied by the installed packages.\n"
        "Package sources: https://github.com/msys2/MINGW-packages\n\n"
        + "\n".join(sorted(versions)) + "\n", encoding="utf-8")


def verify_archive():
    env = {k: v for k, v in os.environ.items()
           if not k.upper().startswith(("QT_", "QML", "QT6_", "MSYS", "MINGW", "PYTHON"))}
    env["PATH"] = os.pathsep.join(map(str, (system / "System32", system)))
    with tempfile.TemporaryDirectory() as work:
        with zipfile.ZipFile(archive) as bundled:
            bundled.extractall(work)
        exe = Path(work) / "qbittorrent.exe"
        subprocess.run([sys.executable, root / ".github/material/smoke.py", exe],
                       cwd=work, env=env, check=True)


if __name__ == "__main__":
    deploy()
    credits()
    archive.parent.mkdir(exist_ok=True)
    shutil.make_archive(str(archive.with_suffix("")), "zip", stage)
    print(f"Created {archive} ({archive.stat().st_size:,} bytes)", flush=True)
    verify_archive()
