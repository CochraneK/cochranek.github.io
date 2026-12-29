"""Collect the public site and keep pre-catalog Vietnam bookmarks intact."""
from html import escape, unescape
from pathlib import Path
import re
import shutil
import sys

from project_files import FILES, validate


ROOT = Path(__file__).resolve().parents[1]
PROJECT = "history-country"
LEGACY_VOLUME = "vn"


def copy_entry(source, target):
    if source.is_symlink() or (source.is_dir() and any(p.is_symlink() for p in source.rglob("*"))):
        raise ValueError(f"Unexpected symlink in {source}")
    if source.is_dir():
        shutil.copytree(source, target)
    else:
        shutil.copyfile(source, target)


def volume_link(folder):
    page = (folder / "index.html").read_text(encoding="utf-8")
    title = re.search(r"<title>([^<]+)</title>", page, re.IGNORECASE)
    if not title:
        raise ValueError(f"Missing volume title in {folder}")
    name = escape(unescape(title[1]).split(" · ")[0].strip())
    return (f'<li><a href="../{folder.name}/"><span>{folder.name.upper()}</span>'
            f'<strong>{name}</strong><b aria-hidden="true">→</b></a></li>')


def assemble(out, root=ROOT):
    out.mkdir(parents=True, exist_ok=False)
    for item in ("index.html", "compass.svg", "covers", "history-country-pages"):
        copy_entry(root / item, out / item)
    for name in FILES:
        validate(name, root / name)
        copy_entry(root / name, out / name)
    books = out / PROJECT
    books.mkdir()
    links = []
    for src in sorted((root / PROJECT).iterdir()):
        if not re.fullmatch("[a-z]{2}", src.name) or not src.is_dir():
            raise ValueError(f"Expected a two-letter country directory, got {src.name}")
        folder = books / src.name
        copy_entry(src, folder)
        links.append(volume_link(folder))
    catalog = books / "countries"
    catalog.mkdir()
    template = (root / ".github/catalog.html").read_text(encoding="utf-8")
    (catalog / "index.html").write_text(
        template.replace("<!--volumes-->", "".join(links)), encoding="utf-8", newline="\n"
    )
    # The old entry point must serve the book at the same URL, including hash routes.
    # Only the deployment contains these aliases. Each volume is tracked exactly once.
    legacy = books / LEGACY_VOLUME
    for item in ("index.html", "assets", "downloads", "preview.jpg", "seal.svg"):
        copy_entry(legacy / item, books / item)
    copy_entry(legacy / "downloads", out / "history-country-pages/downloads")
    print(f"Published volumes: {len(links)}. Legacy entry: {LEGACY_VOLUME}.")


if __name__ == "__main__":
    assemble(Path(sys.argv[1]))
