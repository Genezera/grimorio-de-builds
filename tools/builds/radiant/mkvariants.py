# -*- coding: utf-8 -*-
"""Gera dl/radiant_variants.json: Radiant Grief Leveling (guia da Allie no Mobalytics, dl/radiant_source.json).

A fonte tem três etapas: Act 1 (sem árvore), Level 16 to Act 4 (63 pontos) e Act 5 & 6 (86 pontos). O que é ADAPTAÇÃO aqui:
  · a árvore de 86 pontos (início Duelist/Mercenary) vira uma ordem 'Burn Away primeiro' e é cortada no que um personagem daquele nível tem de verdade
    (nível − 1 + pontos de quest, tools/campaign.py);
  · a fase 24–44 usa runas Greater a partir do nível em que elas equipam; a fase 'maps' repete o último set: o guia termina no 65.
Uso: python mkvariants.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
import moba, ninja, pobxml  # noqa: E402

START = 50986                                       # início Duelist / Mercenary
S = moba.load("radiant")
N = ninja.NODES
ALL = [n for n in S["by"]["Act 5 & 6"]["tree"]["m"] if n != START]
BURN_AWAY = 53294


def score(n):
    """Só o que serve à Radiance: dano de fogo, elemental e de hit contam no hit que cria o Ignite; Ignite Magnitude multiplica o Ignite; área ajuda um pouco."""
    s = 0.0
    for line in N[str(n)].get("stats") or []:
        m = pobxml._STAT.match(line)
        if not m:
            continue
        v, t = int(m.group(1)), m.group(2).lower()
        if t in ("fire damage", "elemental damage"): s += v
        elif t == "ignite magnitude": s += .8 * v
        elif "area of effect" in t: s += .3 * v
        elif t in ("damage with hits against ignited enemies", "damage for each type of elemental ailment on enemy"): s += .8 * v      # o Ignite usa o dano final do hit
        elif t == "damage with hits against burning enemies": s += .4 * v                                                          # não confirmado se o Ignite de caos conta como Burning
    return s


# a autora manda correr até Burn Away; depois disso, o resto entra por ganho de dano por ponto
_path = pobxml.walk_greedy(ALL, START, score=lambda n: 1000 if n == BURN_AWAY else 0)
RUSH = _path[:_path.index(BURN_AWAY) + 1]
_rest = pobxml.walk_greedy(ALL, START, score=lambda n: 5000 if n in RUSH else score(n))
WALK = RUSH + [n for n in _rest if n not in RUSH]

# ---------------------------------------------------------------- fases: (nome, etapa do guia, pontos que o personagem tem no fim da fase)
# pontos = nível − 1 + 2 por quest de Weapon Set (tools/campaign.py): 15 → 18 · 23 → 28 · 44 → 55 · 60 → 79 · 65 → 88 (a árvore da autora acaba em 86)
PHASES = [("A1", "Act 1", 18), ("A2", "Level 16 to Act 4", 28), ("A3", "Level 16 to Act 4", 55), ("A4", "Level 16 to Act 4", 79),
          ("A5", "Act 5 & 6", 86), ("Fim", "Act 5 & 6", 86)]
G16 = S["by"]["Level 16 to Act 4"]["items"]
G1 = S["by"]["Act 1"]["items"]


def runes(item, *names):
    return dict(item, runes=list(names))


def unique(n, *rn):
    assert n in ninja.UNIQ_ART, n
    return dict(n=n, u=1, icon=ninja.UNIQ_ART[n], mods=moba.common.ECO[n]["mods"][:8], stats=[], runes=list(rn), skill=None)


SOLERAI = unique("Solerai's Radiance")
ITEMS = {
    # a etapa da fonte mostra o fim dela (nível 44); do 16 ao 23 as runas são as de nível 15, o amuleto ainda é o do Ato 1
    "A2": dict(helmet=runes(G16["helmet"], "Body Rune", "Body Rune"), mainHand_set1=runes(G16["mainHand_set1"], "Desert Rune", "Desert Rune"), amulet=G1["amulet"]),
    "A4": dict(belt=SOLERAI), "A5": dict(belt=SOLERAI), "Fim": dict(belt=SOLERAI),          # o texto da autora troca o Byrnabas no 45; o planner dela ainda mostra o Byrnabas no Ato 5 & 6
}

if __name__ == "__main__":
    if "-v" in sys.argv:
        for i, n in enumerate(WALK, 1):
            nd = N[str(n)]; print(i, n, nd.get("name"), "*" if nd.get("isNotable") else "", nd.get("stats"))
    moba.write("radiant", S, [moba.variant(S, stage, name, points=pts, order=WALK, items=ITEMS.get(name), sets=False) for name, stage, pts in PHASES])
