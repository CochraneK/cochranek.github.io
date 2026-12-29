"""Files accepted from each independent website, checked before commit and deploy."""
from pathlib import Path
import re
import sys


FILES = {
    "diqiu-admin": {
        "index.html", "desk.js", "desk.css", "harbour.jpg", "store/index.bin", "store/owner.bin",
        *(f"store/{i:02}-{kind}.bin" for i in range(1, 8) for kind in ("p", "g")),
    },
    "drop-universe": {
        "aurora.html", "aurora.jpg", "community.html",
        "cover.jpg", "fleet-poster.png", "forest.jpg",
        "guide.html", "guide/cockpit.jpg", "guide/garden.jpg",
        "guide/jellyfish.jpg", "guide/nebula.jpg", "guide/northbound.jpg",
        "guide/ocean.jpg", "guide/panels-AL-craft.jpg", "guide/panels-AL-robot.jpg",
        "guide/panels-CK-craft.jpg", "guide/panels-CK-robot.jpg", "guide/panels-CM-craft.jpg",
        "guide/panels-CM-robot.jpg", "guide/panels-MK-craft.jpg", "guide/panels-MK-robot.jpg",
        "guide/panels-NW-craft.jpg", "guide/panels-NW-robot.jpg", "guide/panels-SL-craft.jpg",
        "guide/panels-SL-robot.jpg", "guide/panels-SZ-craft.jpg", "guide/panels-SZ-robot.jpg",
        "guide/panels-XY-craft.jpg", "guide/panels-XY-robot.jpg", "guide/panels-air.jpg",
        "guide/panels-anchorage.jpg", "guide/panels-aurora-crown.jpg", "guide/panels-choose-city.jpg",
        "guide/panels-city.jpg", "guide/panels-ck-stars.jpg", "guide/panels-cover.jpg",
        "guide/panels-crown-finder.jpg", "guide/panels-desk-error.jpg", "guide/panels-desk-tune.jpg",
        "guide/panels-earth.jpg", "guide/panels-exit.jpg", "guide/panels-front.jpg",
        "guide/panels-globe.jpg", "guide/panels-hello.jpg", "guide/panels-home.jpg",
        "guide/panels-light.jpg", "guide/panels-look-away-third.jpg", "guide/panels-look-home-third.jpg",
        "guide/panels-mech.jpg", "guide/panels-meeting.jpg", "guide/panels-mk.jpg",
        "guide/panels-north.jpg", "guide/panels-park.jpg", "guide/panels-phone.jpg",
        "guide/panels-pilot.jpg", "guide/panels-previous-arrival.jpg", "guide/panels-previous-map.jpg",
        "guide/panels-quiet-stars.jpg", "guide/panels-room.jpg", "guide/panels-separate.jpg",
        "guide/panels-sky.jpg", "guide/panels-south.jpg", "guide/panels-standing.jpg",
        "guide/panels-target.jpg", "guide/panels-trace.jpg", "guide/panels-travel-notes.jpg",
        "guide/panels-treehello.jpg", "guide/panels-wide.jpg", "guide/play.png",
        "guide/polar-day.jpg", "guide/polar-night.jpg", "guide/realm13.jpg",
        "guide/realm4.jpg", "guide/scan.jpg", "guide/southbound.jpg",
        "guide/water-gate.jpg", "guide/wood-day.jpg", "guide/wood-map.jpg",
        "guide/wood-night.jpg", "harbour-poster.png", "index.html",
        "peerjs.min.js", "play.png", "realms.html",
        "sea.jpg", "share.html", "space.jpg",
    },
    "cris": {
        "index.html", "LICENSE", "assets/html2canvas.min.js", "assets/qrcode.min.js",
    },
    "neuropharm": {
        "index.html", "psychopharm.html", "js/auth.js", "js/sync.js",
        "data/drugs-data.js", "img/download-qr.png", "img/icon-192.png",
        "img/icon-512.png", "service-worker.js", "manifest.json",
        "downloads/app-debug.apk",
    },
}


def validate(project, folder):
    expected = FILES[project]
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError(f"{project}: expected a directory")
    actual = set()
    for path in folder.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"{project}: symbolic links are not allowed")
        if path.is_dir():
            continue
        if not path.is_file() or not path.stat().st_size:
            raise ValueError(f"{project}: invalid or empty file")
        actual.add(path.relative_to(folder).as_posix())
    if actual != expected:
        raise ValueError(f"{project}: unexpected files or missing public assets")
    if project == "drop-universe":
        for name in expected:
            data = (folder / name).read_bytes()
            if re.search(rb"DQ1-[a-z0-9_-]{43}|#invite/[a-z0-9_-]{10,}|/join/[a-f0-9]{32}|"
                         rb"-----BEGIN [^\r\n]*PRIVATE KEY-----|github_pat_[A-Za-z0-9_]{30,}", data, re.I):
                raise ValueError("Private material in game files")
    if project == "diqiu-admin":
        for name in expected:
            data = (folder / name).read_bytes()
            if name.startswith("store/") and (not data.startswith(b"DQIV1\0") or len(data) <= 34):
                raise ValueError("Unsealed invitation file")
            if re.search(rb"DQ1-[A-Za-z0-9_-]{43}|#invite/[a-f0-9]{32}", data):
                raise ValueError("Private invitation material in public files")
    if project == "neuropharm":
        page = (folder / "index.html").read_bytes()
        if page != (folder / "psychopharm.html").read_bytes():
            raise ValueError("NeuroPharm entry points differ")


if __name__ == "__main__":
    validate(sys.argv[1], Path(sys.argv[2]))
