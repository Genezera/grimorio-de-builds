# -*- coding: utf-8 -*-
"""Fonte única de liga e patch, avisos das páginas e comparação de patches. Nenhum teste usa a rede."""
import glob, os, re, sys, tempfile, unittest
from unittest.mock import patch

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path[:0] = [ROOT, os.path.join(ROOT, "kit")]
import gamedata, harden, notices, patch_diff, release, sync_game  # noqa: E402

PAGE = '<html><head></head><body><header></header><main><p class="foot" id="foot"></p></main></body></html>'
NOW = dict(league="Liga Nova", patch="1.0.1", data="2026-12-29", prices="2026-12-29", price_league="Liga Nova", slug="liganova")


LEAGUE_PAGE = ("build_conquerors.py", "sync_conquerors.py", "conquerors.js", "conquerors.css", "loader.js")      # a página de uma liga pode dizer o nome dela


class SingleSource(unittest.TestCase):
    def test_generators_never_spell_the_current_league_or_patch(self):
        cur = release.current()
        words = re.compile(re.escape(cur["league"]) + "|" + r"(?<![\d.])" + re.escape(cur["patch"]) + r"(?![\d.])", re.I)
        files = [f for pat in ("*.py", "*.html", "kit/*.py", "oracle/*", "craft/*.py", "builds/*/*.py", "../shared/*.js") for f in glob.glob(os.path.join(ROOT, pat)) if os.path.isfile(f)]
        self.assertGreater(len(files), 60)
        for f in files:
            if f.endswith(("craft-data.js", "assets.json")): continue                       # gerados
            with open(f, encoding="utf-8") as h: text = h.read()
            if os.path.basename(f) in LEAGUE_PAGE: text = text.replace(release.reviews()["conquerors"]["league"], "")
            found = words.search(text)
            self.assertIsNone(found, f"{os.path.relpath(f, ROOT)} escreve {found and found.group()!r}; use release.current()")

    def test_guides_do_not_declare_their_own_patch(self):
        for f in glob.glob(os.path.join(ROOT, "builds", "*", "bdata.py")):
            with open(f, encoding="utf-8") as h: self.assertIsNone(re.search(r"^(LEAGUE|PATCH|UPDATED) *=", h.read(), re.M), f)

    def test_hotfix_does_not_expire_a_guide_but_a_new_series_does(self):
        with patch.object(release, "current", lambda: NOW):
            self.assertFalse(release.outdated("1.0.0"))
            self.assertTrue(release.outdated("0.5.5"))

    def test_stamp_uses_guide_patch_and_current_prices(self):
        with patch.object(release, "current", lambda: NOW):
            pt = release.stamp({"sources": [], "ui": {"treeIntro": "Árvore do {patch}"}}, "twister", "pt")
            en = release.stamp({"sources": []}, "twister", "en")
        self.assertEqual((pt["patch"], pt["league"], pt["snap"], pt["ui"]["treeIntro"]), ("0.5.5 · Liga Forbidden Rites", "Liga Nova", "29/12/2026", "Árvore do 0.5.5"))
        self.assertEqual((en["patch"], en["snap"]), ("0.5.5 · Forbidden Rites league", "2026-12-29"))


class Notices(unittest.TestCase):
    def test_every_published_page_has_the_ggg_sentence(self):
        pages = harden.pages()
        self.assertGreaterEqual(len(pages), 32)
        for p in pages: self.assertIn(notices.GGG, p.read_text(encoding="utf-8"), str(p))

    def test_old_guide_warns_and_reviewed_guide_does_not(self):
        with patch.object(release, "current", lambda: NOW):
            old = notices.status("twister", False)
            with patch.object(release, "reviews", lambda: {"twister": dict(patch="1.0.1", league="Liga Nova", date="2027-01-05")}): ok = notices.status("twister", False)
        self.assertIn("Revisado para o patch 0.5.5 em 22/09/2026", old)
        self.assertIn("Ainda não foi revisado para o 1.0.1 (Liga Nova)", old)
        self.assertIn("Revisado para o patch 1.0.1 em 05/01/2027", ok)
        self.assertNotIn("Ainda não", ok)

    def test_apply_twice_changes_nothing(self):
        once = notices.apply(PAGE, "twister", True)
        self.assertEqual(once, notices.apply(once, "twister", True))
        self.assertEqual(once.count(notices.GGG), 1)


class PatchDiff(unittest.TestCase):
    def gem(self, **k): return {**dict(tier=1, support=False, desc="", lv1={}, lv20={}), **k}

    def test_gem_changes(self):
        g = self.gem
        self.assertEqual(patch_diff.gem_change(g(), None), {"kind": "gone"})
        self.assertEqual(patch_diff.gem_change(g(tier=2), g(tier=0)), {"kind": "unobtainable"})
        self.assertIsNone(patch_diff.gem_change(g(), g()))
        self.assertEqual(patch_diff.gem_change(g(lv20={"baseMultiplier": 2.32}), g(lv20={"baseMultiplier": 1.71}))["damage"], -26)

    def test_only_compares_the_same_gem_level(self):
        old, new = self.gem(lv1={"baseMultiplier": .65}), self.gem(lv1={"baseMultiplier": .65}, lv20={"baseMultiplier": 1.71})
        self.assertIsNone(patch_diff.gem_change(old, new))

    def test_repair_counts_only_the_missing_link(self):
        nodes = {"0": {"classesStart": ["Monk"]}, "1": {}, "2": {}, "3": {}, "4": {}}
        near = {"0": {"1"}, "1": {"0", "2"}, "2": {"1", "3"}, "3": {"2", "4"}, "4": {"3"}}
        self.assertEqual(patch_diff.repair(nodes, near, {"1", "3", "4"}), (1, 0))
        self.assertEqual(patch_diff.repair(nodes, {**near, "2": {"1"}, "3": {"4"}}, {"1", "3", "4"}), (0, 2))

    def test_unique_keeps_only_the_current_version(self):
        lua = "return {\n[[\nBeetlebite\n{version:1}Velour Shoes\n{version:2}Threaded Shoes\nVersion: Pre 1.0.0\nVersion: Current\nImplicits: 0\n{version:1}30% old\n{version:2}{tags:speed}20% new\nboth\n]],\n}"
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "pobu_boots.lua"), "w", encoding="utf-8") as f: f.write(lua)
            self.assertEqual(gamedata.uniques(d, {"Threaded Shoes": 16}), {"Beetlebite": dict(base="Threaded Shoes", level=16, src="base", mods=["20% new", "both"])})


class Sync(unittest.TestCase):
    def test_bad_answer_is_refused_before_writing(self):
        with self.assertRaises(ValueError): sync_game.download({"eco_UniqueWeapons.json": "x"}, fetch=lambda u: b'{"lines": []}')
        with self.assertRaises(ValueError): sync_game.download({"pob/Gems.lua": "x"}, fetch=lambda u: b"<html>return</html>")


if __name__ == "__main__":
    unittest.main()
