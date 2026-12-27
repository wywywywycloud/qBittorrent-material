#!/usr/bin/env python3
"""Smoke-test a packaged GUI binary with Python 3.8+ and no third-party modules.

Pass the actual .exe, the executable inside a macOS bundle, Linux AppRun or
the FreeBSD executable. Use a disconnected VM for OS-level network isolation.
This tests startup, not the contents of Options or interaction with the GUI.
"""
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import tempfile


WINDOWS = sys.platform == "win32"
PROFILE = r"""[Application]
FileLogger\Enabled=true
[Appearance]
MaterialStyle=true
[Network]
PortForwardingEnabled=false
[BitTorrent]
Session\InterfaceAddress=127.0.0.1
Session\DHTEnabled=false
Session\DHTBootstrapNodes=
Session\LSDEnabled=false
Session\PeXEnabled=false
Session\AddTrackersEnabled=false
Session\AdditionalTrackers=
Session\AddTrackersFromURLEnabled=false
Session\AdditionalTrackersURL=
[Preferences]
Advanced\updateCheck=false
Connection\ResolvePeerCountries=false
Connection\ResolvePeerHostNames=false
General\Locale=en
General\ExitConfirm=false
General\CloseToTray=false
[WebUI]
Enabled=false
"""
FATAL = re.compile(
    r"^\(C\) |\bfatal\b|segmentation fault|has crashed|unrecoverable error|"
    r"could not (?:find|load) the Qt platform plugin|no Qt platform plugin|"
    r"module .* is not installed|failed to load component|cannot load library|"
    r"QQmlApplicationEngine failed|error while loading shared libraries|"
    r"IP geolocation database|DHT\) support: ON|Local Peer Discovery support: ON|"
    r"Peer Exchange \(PeX\) support: ON", re.I | re.M)


def stop(child):
    """Only address the child we created, or its private Unix process group."""
    if WINDOWS:
        # The Windows GUI has no console signal handler or offscreen HWND.
        if child.poll() is None:
            child.terminate()
    else:
        try:
            os.killpg(child.pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
    try:
        return child.wait(timeout=10)
    except subprocess.TimeoutExpired:
        if WINDOWS:
            child.kill()
        else:
            os.killpg(child.pid, signal.SIGKILL)
        child.wait(timeout=5)
        raise RuntimeError("shutdown timed out")


def run(executable, root):
    suffix = ".ini" if WINDOWS or sys.platform == "darwin" else ".conf"
    config = root / "qBittorrent" / "config" / ("qBittorrent" + suffix)
    config.parent.mkdir(parents=True)
    config.write_text(PROFILE, encoding="utf-8")
    env = dict(os.environ, QT_QPA_PLATFORM="offscreen", QT_QUICK_BACKEND="software",
               HOME=str(root), XDG_CONFIG_HOME=str(root / "config"),
               XDG_CACHE_HOME=str(root / "cache"), XDG_DATA_HOME=str(root / "data"))
    env.pop("QBT_SCENARIO_DIR", None)
    args = [str(executable), "--profile=" + str(root), "--confirm-legal-notice"]
    options = dict(cwd=root, env=env, stdin=subprocess.DEVNULL,
                   stderr=subprocess.STDOUT, start_new_session=not WINDOWS)
    if WINDOWS:
        # src/app/cmdoptions.cpp and main.cpp exclude -v for Windows GUI.
        print("SKIP -v (Windows GUI). Checking the startup version instead.")
    else:
        with (root / "version.txt").open("wb") as stream:
            child = subprocess.Popen(args + ["-v"], stdout=stream, **options)
            try:
                status = child.wait(timeout=20)
            finally:
                if child.poll() is None:
                    stop(child)
        output = (root / "version.txt").read_text(encoding="utf-8", errors="replace")
        if status or FATAL.search(output) or not re.search(r"qBittorrent\s+v?\d+\.\d+", output, re.I):
            raise RuntimeError("invalid -v response: " + output[-2000:])
        print(output.strip())

    console = root / "console.txt"
    with console.open("wb") as stream:
        child = subprocess.Popen(args + ["--no-splash"], stdout=stream, **options)
        try:
            try:
                early = child.wait(timeout=8)
            except subprocess.TimeoutExpired:
                early = None
        finally:
            result = stop(child)

    logs = [console] + list(config.parent.parent.rglob("*.log"))
    text = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in logs)
    version = re.search(r"qBittorrent started\. Version: (v?\d+\.\d+[^.\s]*(?:\.\S+)*)", text)
    listeners = re.findall(r'Successfully listening on IP\. IP: "([^"]+)"', text)
    if (early is not None or (not WINDOWS and result != 0) or FATAL.search(text)
            or not version or set(listeners) != {"127.0.0.1"}
            or not all(key + " support: OFF" in text for key in
                       ("(DHT)", "Local Peer Discovery", "(PeX)"))):
        raise RuntimeError("startup, logs, network settings or exit check failed "
                           "(early={!r}, exit={})\n{}".format(early, result, text[-5000:]))
    print("PASS qBittorrent", version.group(1).rstrip("."),
          "| offscreen/software 8s | loopback only | DHT/LSD/PeX off |",
          "TerminateProcess" if WINDOWS else "SIGTERM, exit 0")


if __name__ == "__main__":
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_file():
        sys.exit("Usage: python3 smoke.py PATH_TO_GUI_EXECUTABLE")
    try:
        with tempfile.TemporaryDirectory(prefix="qbt-smoke-") as directory:
            # Preserve a packaged launcher symlink and its argv[0].
            run(Path(sys.argv[1]).absolute(), Path(directory).resolve())
    except (OSError, RuntimeError, subprocess.SubprocessError) as error:
        sys.exit("FAIL: " + str(error))
