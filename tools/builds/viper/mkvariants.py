# -*- coding: utf-8 -*-
"""Gera dl/viper_variants.json: Whirling Viper, Shadow Infiltrator (guia do Screamheart no Mobalytics; fatos em dl/viper_source.json).

O guia de origem tem seis etapas (1–21, 22–32, 33–40, 41 até os mapas, mapas e o topo). As árvores dele nem sempre cabem no nível da etapa (a do 41 tem 72 pontos; a dos mapas, 99),
então cada fase daqui é um CORTE da árvore da etapa com a conta certa de pontos:
  · árvore principal = nível final da fase - 1;   · Weapon Set = pontos que as quests já deram até ali (8 no 28, 10 no 34, 16 no 47, 24 no 64).
A ordem do corte é nossa: primeiro o que a rotação usa (extração de Impale, veneno, projétil), depois defesa. Nenhum nó foi trocado por outro de fora do guia.
Uso: python mkvariants.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
import moba, ninja  # noqa: E402

S = moba.load("viper")
START = 44683
T = {k: S["by"][s]["tree"] for k, s in {"start": "🔰Start Here", "l22": "🔰Lvl 22-32", "l33": "🔰Lvl 33-40", "l41": "🔰Lvl 41-Maps", "maps": "⭐Maps", "over": "💀Overkill"}.items()}

# ---------------------------------------------------------------- vizinhança da árvore (nos dois sentidos) para conferir cada corte
ADJ = {}
for _k, _n in ninja.NODES.items():
    for _c in _n.get("connections") or []:
        ADJ.setdefault(int(_k), set()).add(int(_c["id"])); ADJ.setdefault(int(_c["id"]), set()).add(int(_k))


def ordered(ids, base=()):
    """`ids` na ordem em que dá para alocar a partir do início (ou da árvore principal `base`); para se um nó ficar solto."""
    todo, have, out = list(dict.fromkeys(ids)), {START} | set(base), []
    while todo:
        n = next((x for x in todo if ADJ.get(x, set()) & have), None)
        assert n is not None, f"nós soltos: {[(x, ninja.NODES[str(x)]['name']) for x in todo]}"
        todo.remove(n); have.add(n); out.append(n)
    return out


def without(ids, *drop):
    miss = [d for d in drop if d not in ids]
    assert not miss, f"não estão na lista: {miss}"
    return [i for i in ids if i not in drop]


# ---------------------------------------------------------------- árvore principal: (pontos, nós)
A1 = [10364, 42857, 7576, 33866]
A2 = without(T["start"]["m"], 30634, 63064, 51477, 44914)                                                    # 24 → 20: Mystic Stance e Eye for Trouble ficam de fora
A4 = T["l22"]["m"] + [14262]                                                                                 # 30 do guia + o primeiro nó do caminho da etapa seguinte
A3 = without(A4, 37742, 64462, 53150, 2408, 42118, 12890, 14262)                                             # Shuriken é o ponto do nível 26; Honed Blade vem no 26–32
A5 = T["l33"]["m"] + [30808, 15775, 722, 3419, 30973]                                                        # 34 do guia + a entrada dos nós de adaga
A6 = without(T["l33"]["m"], 2091) + [30808, 15775, 722, 3419, 30973, 49320, 52215, 56366, 31765, 57821, 26034, 42805, 56838, 34324, 35755, 54058, 4423]
A7 = A6 + [51741, 5655, 12237, 64667, 57230, 52695, 60138, 46146, 15829, 42747, 33366, 10944, 55193]         # Oath of the Brotherhood (5 pontos, só mexe com Remnants) fica de fora
SPARE = [42078, 59657, 26556, 23046, 36290, 21227, 52971, 22613, 32399, 40166, 62841, 33989, 17367, 12761, 12249, 19156, 15975, 59538, 47976, 55088, 34168, 49356]
MAPS = without(T["maps"]["m"], *SPARE)
END = without(T["maps"]["m"], 42078, 59657, 26556, 62841, 17367, 12761, 12249, 19156, 32399, 40166)
MAX = T["over"]["m"]

# ---------------------------------------------------------------- pontos de Weapon Set: set 1 = Whirling Blades (projétil e Impale) · set 2 = Viper Strike (veneno)
CONC, SPLIT, MATER = [38676, 27910, 53938, 36931], [6792, 33245, 9151, 42302], [7294, 39307, 37026, 27513]
S1 = {"a3": CONC, "a4": T["l22"]["s1"], "a5": CONC + SPLIT + [12398, 46782], "a6": CONC + SPLIT + [12398, 62001] + MATER + [30634, 63064], "a7": without(T["l41"]["s1"], 25226, 12080, 10451) + [11509, 7465, 17664],
      "maps": without(T["maps"]["s1"], 32443, 16109) + [30634, 63064], "endgame": T["maps"]["s1"], "max": T["over"]["s1"]}
S2 = {"a3": [22517, 59644, 42959], "a4": T["l22"]["s2"], "a5": without(T["l33"]["s2"], 6030, 15986), "a6": without(T["l41"]["s2"], 44360, 41601, 37548, 36085), "a7": T["l41"]["s2"],
      "maps": T["maps"]["s2"], "endgame": T["maps"]["s2"], "max": T["over"]["s2"]}

# ---------------------------------------------------------------- ascendência: ids exatos (2 pontos por Trial)
WORK, HEIST, FORGE, SIGHT, PLAN = [4991, 29322], [37563, 42151], [49902, 15622], [1894, 27091], [36668, 58418]
PHASES = [  # fase, etapa do guia, pontos, árvore, ascendência
    ("a1", "🔰Start Here", 4, A1, []), ("a2", "🔰Start Here", 20, A2, []), ("a3", "🔰Lvl 22-32", 24, A3, []), ("a4", "🔰Lvl 22-32", 31, A4, WORK),
    ("a5", "🔰Lvl 33-40", 39, A5, WORK), ("a6", "🔰Lvl 41-Maps", 50, A6, WORK + HEIST), ("a7", "🔰Lvl 41-Maps", 63, A7, WORK + HEIST),
    ("maps", "⭐Maps", 77, MAPS, WORK + HEIST + FORGE + SIGHT), ("endgame", "⭐Maps", 89, END, WORK + HEIST + FORGE + SIGHT), ("max", "💀Overkill", 99, MAX, WORK + HEIST + FORGE + PLAN)]
QUEST_POINTS = {"a1": 0, "a2": 6, "a3": 6, "a4": 8, "a5": 10, "a6": 16, "a7": 24, "maps": 24, "endgame": 24, "max": 24}


def rare(base, *mods):
    assert base in ninja.ART_BY_BASE, base
    return dict(n=base, u=0, icon=ninja.ART_BY_BASE[base], mods=list(mods), stats=[], runes=[], skill=None)


# As etapas do guia mostram a base do FIM da etapa; aqui cada fase mostra a que já dá para usar.
MOON, SIMPLE, ENGR = rare("Moon Dagger", "increased Physical Damage", "Adds Physical Damage"), rare("Simple Dagger", "Adds Physical Damage"), rare("Engraved Knife", "increased Physical Damage", "Adds Physical Damage")
MIDNIGHT = S["by"]["⭐Maps"]["items"]["mainHand_set1"]
BLOOD, CINQ = S["by"]["🔰Lvl 41-Maps"]["items"]["offHand_set1"], S["by"]["⭐Maps"]["items"]["mainHand_set2"]
ITEMS = {"a2": dict(mainHand_set1=SIMPLE, offHand_set1=SIMPLE), "a3": dict(mainHand_set1=MOON, offHand_set1=MOON, belt=rare("Rawhide Belt")), "a4": dict(mainHand_set1=ENGR, offHand_set1=ENGR),
         "maps": dict(offHand_set1=BLOOD, gloves=S["by"]["🔰Lvl 41-Maps"]["items"]["gloves"], boots=S["by"]["🔰Lvl 41-Maps"]["items"]["boots"])}
for _p in ("a2", "a3", "a4", "a5", "a6"):                                                                       # campanha: as mesmas adagas nos dois Weapon Sets (dica do autor)
    _it = {**S["by"][dict((p[0], p[1]) for p in PHASES)[_p]]["items"], **ITEMS.get(_p, {})}
    ITEMS.setdefault(_p, {}).update(mainHand_set2=_it["mainHand_set1"], offHand_set2=_it["offHand_set1"])
ITEMS["a7"] = dict(mainHand_set2=CINQ, offHand_set2=CINQ)

out = []
for pid, stage, points, main_tree, asc in PHASES:
    v = moba.variant(S, stage, name=pid, items=ITEMS.get(pid))
    m = ordered(main_tree); s1, s2 = ordered(S1.get(pid, []), m), ordered(S2.get(pid, []), m)
    assert len(m) == points, (pid, len(m), points)
    assert max(len(s1), len(s2)) <= QUEST_POINTS[pid], (pid, len(s1), len(s2))
    jewels = [j for j in v["tree"]["jewels"] if int(j["nodeSlug"].split("-")[1]) in m]
    jewels = [dict(j, jewelSlug=j["jewelSlug"].replace("sovereigns", "sovereign's")) for j in jewels]                # o slug da fonte perde o apóstrofo do nome
    v["tree"] = dict(v["tree"], m=m, s1=s1, s2=s2, a=asc, jewels=jewels)
    out.append(v)
for a, b in zip(out, out[1:]):
    print(f"{a['name']} → {b['name']}: +{len(set(b['tree']['m']) - set(a['tree']['m']))} nós, respec de {len(set(a['tree']['m']) - set(b['tree']['m']))}"
          f" | set 1 respec {len(set(a['tree']['s1']) - set(b['tree']['s1']))} | set 2 respec {len(set(a['tree']['s2']) - set(b['tree']['s2']))}")
moba.write("viper", S, out)
