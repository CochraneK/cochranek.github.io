"""Check that a second volume cannot change existing bookmarks."""
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest

from assemble import ROOT, assemble
from project_files import FILES
from stage_drop import stage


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
        for project, names in FILES.items():
            for name in names:
                path = self.root / project / name
                path.parent.mkdir(parents=True, exist_ok=True)
                sample = b"DQIV1\0" + bytes(40) if name.endswith(".bin") else project.encode()
                path.write_bytes(sample)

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
        self.assertFalse((self.out / "we-read").exists())
        for project, names in FILES.items():
            for name in names:
                self.assertEqual((self.out / project / name).read_bytes(), (self.root / project / name).read_bytes())

    def test_requires_sealed_invitation_assets(self):
        self.add_volume("vn", "Test")
        (self.root / "diqiu-admin/store/04-p.bin").write_bytes(b"plain image")
        with self.assertRaisesRegex(ValueError, "Unsealed"):
            assemble(self.out, self.root)

    def test_rejects_invitation_secrets_in_scripts(self):
        self.add_volume("vn", "Test")
        (self.root / "diqiu-admin/desk.js").write_bytes(b"DQ1-" + 43*b"x")
        with self.assertRaisesRegex(ValueError, "Private"):
            assemble(self.out, self.root)

    def test_rejects_private_material_in_game(self):
        self.add_volume("vn", "Test")
        for name, secret in (("share.html", b"#invite/" + 32*b"c"),
                             ("index.html", b"DQ1-" + 43*b"x"),
                             ("peerjs.min.js", b"/join/" + 32*b"f"),
                             ("cover.jpg", b"github_pat_" + 40*b"x")):
            with self.subTest(name=name):
                path = self.root / "drop-universe" / name
                path.write_bytes(secret)
                with self.assertRaisesRegex(ValueError, "Private material"):
                    assemble(self.out / name, self.root)
                path.write_bytes(b"public")

    def test_game_must_stay_separate_from_admin(self):
        self.add_volume("vn", "Test")
        (self.root / "drop-universe/store").mkdir()
        (self.root / "drop-universe/store/index.bin").write_bytes(b"encrypted")
        with self.assertRaisesRegex(ValueError, "drop-universe"):
            assemble(self.out, self.root)

    def test_stage_game_only_updates_approved_files_once(self):
        source = self.root.parent / "players"
        shutil.copytree(self.root / "drop-universe", source)
        (source / "guide/sky.jpg").write_bytes(b"unexpected")
        (source / "index.html").write_bytes(b"new game")
        with self.assertRaisesRegex(ValueError, "drop-universe"):
            stage(source, self.root)
        self.assertEqual((self.root / "drop-universe/index.html").read_bytes(), b"drop-universe")
        (source / "guide/sky.jpg").unlink()
        self.assertEqual(stage(source, self.root), ["index.html"])
        self.assertEqual(stage(source, self.root), [])
        self.assertEqual((self.root / "drop-universe/index.html").read_bytes(), b"new game")
        self.assertEqual((self.root / "diqiu-admin/index.html").read_bytes(), b"diqiu-admin")
        self.assertEqual((self.root / "cris/index.html").read_bytes(), b"cris")

    def test_rejects_extra_research_data(self):
        self.add_volume("vn", "Test")
        (self.root / "cris/assets/history.json").write_text("[]", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "cris"):
            assemble(self.out, self.root)

    def test_missing_apk_fails_before_deployment(self):
        self.add_volume("vn", "Test")
        (self.root / "neuropharm/downloads/app-debug.apk").unlink()
        with self.assertRaisesRegex(ValueError, "neuropharm"):
            assemble(self.out, self.root)

    def test_rejects_unexpected_volume_directory(self):
        self.add_volume("vn", "越南近现代史")
        self.add_volume("draft", "Draft")
        with self.assertRaisesRegex(ValueError, "draft"):
            assemble(self.out, self.root)


if __name__ == "__main__":
    unittest.main()
