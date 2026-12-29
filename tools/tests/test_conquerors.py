# -*- coding: utf-8 -*-
"""Página da liga: dados completos, textos nas duas línguas e progresso ligado a itens que existem. Nenhum teste usa a rede."""
import json, os, re, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path[:0] = [ROOT, os.path.join(ROOT, "conquerors")]
import build_conquerors as page, campaign, ctext  # noqa: E402

ART = os.path.join(ROOT, "..", "shared", "art", "conquerors")


class Data(unittest.TestCase):
    def test_each_faction_has_the_23_buildings_the_challenge_asks_for(self):
        for faction in ctext.FACTIONS: self.assertEqual(sum(b["faction"] == faction for b in page.D["buildings"]), 23, faction)

    def test_every_troop_effect_is_translated(self):
        self.assertEqual([e for t in page.D["troops"] for e in t["effects"] if e not in ctext.EFFECTS], [])

    def test_the_17_materials_exist_and_have_a_price(self):
        self.assertEqual(len(ctext.MATERIALS), 17)
        for name, slot, tier in ctext.MATERIALS:
            self.assertIn(name, page.MATERIAL); self.assertIn(name, page.D["prices"]["divine"]); self.assertIn(slot, ctext.FORGE_SLOT); self.assertIn(tier, ctext.FORGE_TIER)

    def test_material_text_matches_the_game_description(self):
        """O slot e o tier que a página mostra têm de bater com a descrição do item no PoE2DB."""
        words = {"weapon": "Weapon", "v-weapon": "Weapon", "armour": "Armour or Belt", "v-armour": "Armour", "jewellery": "Amulet or Ring", "v-amuletbelt": "Amulet or Belt", "jewel": "Jewel"}
        kinds = {"up": "Upgrading Forgemark", "base": "a Forgemark", "greater": "Greater Forgemark", "perfect": "Perfect Forgemark", "jewel": "a Forgemark", "blood": "a Bloodmark"}
        for name, slot, tier in ctext.MATERIALS:
            text = page.MATERIAL[name]["text"]
            self.assertIn(words[slot], text, name); self.assertIn(kinds[tier], text, name)

    def test_landmarks_use_the_campaign_bonus_table(self):
        area = {(act, who): (place, level) for act, place, level, who, _, _ in campaign.ROWS}
        for act, place, level, _, source in ctext.LANDMARKS:
            if isinstance(source, str): self.assertEqual(area[act, source], (place, level), source)


class Page(unittest.TestCase):
    def test_both_languages_track_the_same_items_and_all_art_exists(self):
        pages = {lang: page.build(lang) for lang in ("pt", "en")}
        keys = {lang: re.findall(r'data-check="([^"]+)"', h) for lang, h in pages.items()}
        self.assertEqual(keys["pt"], keys["en"]); self.assertEqual(len(keys["pt"]), len(set(keys["pt"])))
        for art in set(re.findall(r"shared/art/conquerors/([\w./-]+\.webp)", pages["pt"])): self.assertTrue(os.path.exists(os.path.join(ART, art)), art)

    def test_goals(self):
        goals = dict(re.findall(r'id="(\w+)" data-goal="(\d+)"', page.build("en")))
        self.assertEqual(goals, dict(general="5", collector="14", ascendent="4", master="90", commander="23", forgemaster="12", wayfarer="3", reaper="4"))


if __name__ == "__main__": unittest.main()
