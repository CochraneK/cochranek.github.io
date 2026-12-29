"""Check that a second volume cannot change existing bookmarks."""
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest

from assemble import ROOT, assemble


class CatalogTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "repo"
        self.out = Path(tmp.name) / "site"
        (self.root / ".github").mkdir(parents=True)
        shutil.copyfile(ROOT / ".github/catalog.html", self.root / ".github/catalog.html")
        for name in ("index.html", "compass.svg", "covers/test.webp", "history-country-pages/index.html"):
            path = self.root / name
            path.parent.mkdir(exist_ok=True)
            path.touch()

    def add_volume(self, code, title):
        folder = self.root / "history-country" / code
        folder.mkdir(parents=True)
        (folder / "index.html").write_text(f"<title>{title} · 原版</title>", encoding="utf-8")
        for name in ("assets/map.webp", "downloads/timeline.pdf", "preview.jpg", "seal.svg"):
            path = folder / name
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(code.encode())

    def test_second_volume_keeps_existing_links(self):
        self.add_volume("vn", "越南近现代史")
        # Sort before vn so choosing the first folder would break the test.
        self.add_volume("aa", "A &amp; B")
        assemble(self.out, self.root)
        books = self.out / "history-country"
        catalog = (books / "countries/index.html").read_bytes()
        self.assertNotIn(b"\r", catalog)
        html = catalog.decode()
        self.assertEqual(html.count('href="../aa/"'), 1)
        self.assertEqual(html.count('href="../vn/"'), 1)
        self.assertIn("<strong>A &amp; B</strong>", html)
        self.assertIn("<strong>越南近现代史</strong>", html)
        for name in ("index.html", "assets/map.webp", "downloads/timeline.pdf", "preview.jpg", "seal.svg"):
            self.assertEqual((books / name).read_bytes(), (books / "vn" / name).read_bytes())
        self.assertEqual((books / "aa/assets/map.webp").read_bytes(), b"aa")
        self.assertEqual((self.out / "history-country-pages/downloads/timeline.pdf").read_bytes(), b"vn")
        self.assertFalse((self.out / ".github").exists())

    def test_rejects_unexpected_volume_directory(self):
        self.add_volume("vn", "越南近现代史")
        self.add_volume("draft", "Draft")
        with self.assertRaisesRegex(ValueError, "draft"):
            assemble(self.out, self.root)


if __name__ == "__main__":
    unittest.main()
