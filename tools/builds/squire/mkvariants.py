# -*- coding: utf-8 -*-
"""Gera dl/squire_variants.json: Squire Aurabot (Duelist · Knight), guia da Allie no Mobalytics.

A fonte só começa no nível 66 (Squire Swap) e segue até o Endgame Part 3. As fases 1-65 usam outra fonte do mesmo Duelist:
os Atos 1 a 5/6 do guia do FGKorbyn21 (Bloodied Blade + Charged Slash), sem o que depende da ascendência dele (Conduit of the Stormy Seas).
  · S1..S5 = campanha (árvore do FGKorbyn21 em blocos; os nós de Electrocute ficam para depois da Blade Conduit, nível 31);
  · Swap, Mid, End1, End2, End3 = etapas da Allie, com o equipamento do Squire guardado em v["squire"].
Uso: python mkvariants.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
import moba, ninja  # noqa: E402

START = 50986                                                                       # início da Duelist na árvore 1.0
E = moba.load("eviscerate")
S = moba.load("squire")

SHOCK = [23724, 8875, 7275]                                                          # dois "Electrocute Buildup" e Electrocuting Exposure
ACTS = [set(E["by"][n]["tree"]["m"]) for n in ("Act 1", "Act 2", "Act 3", "Act 4", "Act 5 / 6")]


def blocks(*groups):
    """Ordem de alocação por blocos: cada bloco só entra depois do anterior; um nó sem vizinho ligado espera o bloco seguinte."""
    have, out, wait = {START}, [], []
    for g in groups:
        wait = [n for n in wait + sorted(g) if n not in have]
        moved = True
        while moved:
            moved = False
            for n in sorted(wait, key=lambda n: (not ninja.NODES[str(n)].get("isNotable"), n)):
                if ninja.ADJ.get(n, set()) & have:
                    have.add(n); out.append(n); wait.remove(n); moved = True; break
    assert not wait, wait
    return out


late = set(SHOCK) | {n for n in ACTS[2] - ACTS[1] if ninja.NODES[str(n)]["name"] in ("Electrocute Buildup", "Coursing Energy")}
WALK = blocks(ACTS[0], ACTS[1] - late, ACTS[2] - late, late, ACTS[3], ACTS[4])

out = []
for name, stage, pts in (("S1", "Act 1", 18), ("S2", "Act 2", 38), ("S3", "Act 3", 55), ("S4", "Act 4", 70), ("S5", "Act 5 / 6", None)):
    v = moba.variant(E, stage, name=name, points=pts, order=WALK)
    v["items"] = {k: x for k, x in v["items"].items() if k != "mainHand_set2"}       # a segunda espada era do Conduit of the Stormy Seas
    v["gems"] = [g for g in v["gems"] if g["skill"] != "Conduit of the Stormy Seas"]
    v["tree"]["a"] = []                                                              # a ascendência de cada fase vem de ASC_PHASE (bdata)
    v["tree"]["jewels"] = []                                                         # a joia do planner fica num socket que essa árvore não aloca
    out.append(v)
for name, stage in (("Swap", "Level 66 Squire Swap"), ("Mid", "Midgame"), ("End1", "Endgame Part 1"), ("End2", "Endgame Part 2"), ("End3", "Endgame Part 3")):
    v = moba.variant(S, stage, name=name, start=START)
    have = set(v["tree"]["m"])
    v["tree"]["jewels"] = [j for j in v["tree"]["jewels"] if int(j["nodeSlug"].split("-")[1]) in have]
    out.append(v)
def jewel(node, name, unique, *mods):
    return dict(node=node, n=name, u=unique, base="", mods=list(mods), radius=None, corrupted=False, note="", trade=None)


# O painel de joias mostra a última etapa. Escrevemos as três à mão: assim os mods saem com o texto do jogo e o socket da Polymathy
# (alocado no Endgame 1) não sugere Pale Sovereign's Demand cedo demais, porque ela só chega no Endgame 3.
out[-1]["tree"]["jewels"] = [
    jewel(20785, "Against the Darkness", True, "Notable Passive Skills in Radius also grant % increased Strength"),
    jewel(63132, "Rare Ruby Jewel", False, "2% increased Strength", "increased Effect of Suffixes (Endgame 2)", "Pale Sovereign's Demand (Endgame 3)"),
    jewel(34483, "Rare Emerald Jewel", False, "2% increased Strength", "Minions: increased Attack and Cast Speed", "increased Effect of Suffixes"),
]
moba.write("squire", S, out)
