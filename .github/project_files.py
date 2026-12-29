"""Files accepted from each independent website, checked before commit and deploy."""
from pathlib import Path
import sys


FILES = {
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
    if project == "neuropharm":
        page = (folder / "index.html").read_bytes()
        if page != (folder / "psychopharm.html").read_bytes():
            raise ValueError("NeuroPharm entry points differ")


if __name__ == "__main__":
    validate(sys.argv[1], Path(sys.argv[2]))
