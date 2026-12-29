# -*- coding: utf-8 -*-
"""Atualiza os dados do jogo em dl/ a partir das fontes do projeto: Path of Building (gems, skills, mods, uniques, árvore), RePoE (bases, arte e a versão do patch) e
poe.ninja (preços, nível e mods dos uniques na liga atual).

Tudo é baixado e conferido antes de gravar: se uma fonte falhar, nenhum arquivo muda. Um guia continua com a árvore do patch em que foi revisado; patch_diff.py diz o que mudou para ele.
Uso: python sync_game.py            (tudo; é o que o ciclo semanal faz)
     python sync_game.py --prices   (só preços)"""
import json, os, sys, time, urllib.parse
from concurrent.futures import ThreadPoolExecutor

import gamedata, ninja_meta, release

HERE = os.path.dirname(os.path.abspath(__file__))
DL = os.path.join(HERE, "dl")
POB = "https://raw.githubusercontent.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/%s/src/"
REPOE = "https://repoe-fork.github.io/poe2/"
ECON = "https://poe.ninja/poe2/api/economy/"
SLOTS = ["amulet", "axe", "belt", "body", "boots", "bow", "buckler", "claw", "crestshield", "crossbow", "dagger", "flail", "flask", "focus", "gloves", "helmet", "jewel", "mace",
         "quarterstaff", "quiver", "ring", "sceptre", "spear", "staff", "sword", "talisman", "targe", "towershield", "wand"]
SKILLS = ["act_dex", "act_int", "act_str", "minion", "other", "spectre", "sup_dex", "sup_int", "sup_str"]
UNIQUES = ["UniqueWeapons", "UniqueArmours", "UniqueAccessories", "UniqueJewels", "UniqueFlasks", "UniqueCharms"]
EXCHANGE = ["Currency", "Essences", "Abyss", "Ritual", "Breach", "Runes", "SoulCores", "Delirium", "Idols"]


def price_files(league):
    q = "?league=" + urllib.parse.quote(league) + "&type="
    return {**{f"eco_{t}.json": ECON + "stash/current/item/overview" + q + t for t in UNIQUES},
            **{f"ex_{t}.json": ECON + "exchange/current/overview" + q + t for t in EXCHANGE}}


def game_files(tree, ref="dev"):
    """Arquivos do jogo; ref é o branch ou a versão do Path of Building (sync_game usa sempre a mais recente)."""
    pob = POB % ref
    f = {f"pob/{n}": pob + "Data/" + n for n in ("Gems.lua", "ModCache.lua", "ModCorrupted.lua", "ModItem.lua", "ModItemExclusive.lua")}
    f.update({f"pob/skills_{s}.lua": pob + f"Data/Skills/{s}.lua" for s in SKILLS})
    f.update({f"pob/pob_{s}.lua": pob + f"Data/Bases/{s}.lua" for s in SLOTS})
    f.update({f"pob/pobu_{s}.lua": pob + f"Data/Uniques/{s}.lua" for s in SLOTS})
    f["pob/RenamedBases.lua"] = pob + "Data/RenamedBases_1_0.lua"
    f.update({"repoe_base_items.json": REPOE + "base_items.min.json", "repoe_uniques.json": REPOE + "uniques.min.json",
              f"../trees/{tree}.json": pob + f"TreeData/{tree.replace('.', '_')}/tree.json"})
    return f


def check(name, data):
    """Recusa resposta vazia ou de outro formato (página de erro no lugar do dado)."""
    if name.endswith(".json"):
        d = json.loads(data)
        if "eco_" in name or "ex_" in name:
            if not d.get("lines"): raise ValueError(f"{name}: sem preços")
        elif len(d) < 5: raise ValueError(f"{name}: conteúdo inesperado")
    elif b"return" not in data or b"<html" in data[:300].lower(): raise ValueError(f"{name}: conteúdo inesperado")


def download(files, fetch=ninja_meta.get):
    with ThreadPoolExecutor(8) as ex: got = dict(zip(files, ex.map(fetch, files.values())))
    for name, data in got.items(): check(name, data)
    return got


def main():
    today = time.strftime("%Y-%m-%d")
    vfile = os.path.join(DL, "game_version.json")
    league = json.load(open(os.path.join(DL, "meta_snapshot.json"), encoding="utf-8"))["league"]
    ver = json.load(open(vfile, encoding="utf-8")) if os.path.exists(vfile) else {}
    files = price_files(league)
    if "--prices" not in sys.argv:
        export = ninja_meta.get(REPOE + "version.txt").decode().strip()
        patch = ".".join(export.split(".")[:3])
        files.update(game_files(release.series(patch)))
        ver.update(patch=patch, export=export, fetched=today)
    try: got = download(files)
    except Exception as e: sys.exit(f"dados não atualizados, arquivos anteriores mantidos: {type(e).__name__}: {e}")          # noqa: BLE001
    ver.update(prices=today, priceLeague=league)
    for name, data in {**got, "game_version.json": json.dumps(ver, indent=1, ensure_ascii=False).encode()}.items():
        with open(os.path.join(DL, *name.split("/")), "wb") as f: f.write(data.replace(b"\r\n", b"\n"))
    if "--prices" not in sys.argv: gamedata.save(os.path.join(DL, "pob"), release.series(ver["patch"]))
    print(f"{len(got)} arquivos · patch {ver['patch']} · preços de {league} em {today}")


if __name__ == "__main__":
    main()
