# -*- coding: utf-8 -*-
"""Gera dl/eviscerate_variants.json: Flash Step Eviscerate, Duelist · Master at Arms (guia do FGKorbyn21 no Mobalytics, dl/eviscerate_source.json).

Cada fase usa uma etapa do guia, cortada no que um personagem daquele nível tem de verdade (nível − 1 + pontos de Weapon Set das quests, tools/campaign.py):
  · campanha: a árvore das etapas Act 1 → Act 3, na ordem 'dano primeiro', cada etapa por cima da anterior;
  · fase 41–51: a árvore da Campaign Eviscerate Swap cortada; 52–64 já é a etapa inteira;
  · mapas, endgame e máximo: etapas Endgame Swap, Mid e High Investment inteiras (os totais de pontos delas fecham nos níveis 77, 93 e 100).
O Manifold Master transforma 6 pontos comuns em pontos de Weapon Set: por isso as etapas finais têm 30 por set (24 das quests + 6).
Adaptações nossas: itens acima do nível da fase trocados pela base do nível (na troca do 41, armadura e joalheria são as da etapa Act 4); runas que ainda não caem
no nível da fase trocadas pela versão menor; Greentusk sempre no Set 3; a joia do planner movida para um socket alocado.
Uso: python mkvariants.py"""
import copy, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
import moba, ninja, pobxml  # noqa: E402

S = moba.load("eviscerate")
N, ADJ = ninja.NODES, ninja.ADJ
START, ASC_START = 50986, 62386
QUEST_WS = [(10, 2), (12, 4), (21, 6), (28, 8), (34, 10), (44, 12), (47, 14), (47, 16), (56, 18), (59, 20), (63, 22), (64, 24)]
DAMAGE = ("damage", "attack speed", "skill speed", "area of effect", "stun buildup", "shock", "electrocute", "rage", "lightning resistance")
DEFENCE = ("armour", "evasion", "threshold", "life", "strength", "dexterity", "attribute")


def quest_points(level):
    return max([p for lv, p in QUEST_WS if lv <= level] or [0])


def score(n):
    node, s = N[str(n)], 0.0
    for line in node.get("stats") or []:
        low = line.lower()
        s += 10 if any(k in low for k in DAMAGE) else 5 if any(k in low for k in DEFENCE) else 1
    return s * (2 if node.get("isNotable") else 1)


def grow(*stages):
    """Uma ordem só para várias etapas: esgota os nós da primeira antes de abrir os da seguinte, sempre conectado ao início."""
    have, order = {START}, []
    for st in stages:
        todo = [n for n in S["by"][st]["tree"]["m"] if n not in have]
        while todo:
            prev, queue = {h: None for h in have}, list(have)
            for u in queue:
                for v in ADJ.get(u, ()):
                    if v in todo and v not in prev: prev[v] = u; queue.append(v)
            paths = []
            for t in todo:
                if t in prev:
                    path, x = [], t
                    while x not in have: path.append(x); x = prev[x]
                    paths.append(path[::-1])
            if not paths: raise SystemExit(f"{st}: {len(todo)} nós sem ligação com o início")
            best = max(paths, key=lambda p: (sum(map(score, p)) / len(p), -len(p)))
            have.update(best); order += best; todo = [n for n in todo if n not in have]
    return order


def base(name, runes=()):
    return dict(n=name, u=0, icon=ninja.ART_BY_BASE.get(name), mods=[], stats=[], runes=list(runes), skill=None)


def unique(name, b, runes=()):
    d = pobxml.eco_item(name, b); d["runes"] = list(runes); return d


def ruby(node):
    """A joia que o planner do autor mostra (Ruby: dano melee, área, Rage on Hit, Stun Threshold), num socket que a fase aloca."""
    j = copy.deepcopy(S["by"]["Endgame Eviscerate Swap"]["tree"]["jewels"][0]); j["nodeSlug"] = f"node-{node}"; return j


TUSK = {"mainHand_set3": unique("Greentusk", "Sanctuary Sword"), "offHand_set3": unique("Greentusk", "Sanctuary Sword")}
CONDUIT, STORM = [42459, 635], [9029, 5252]
SWAP = [45394, 30726, 34463, 50042]                                      # Formative Years e Manifold Master: os 4 pontos dos dois primeiros Trials
MASTERIES = [32805, 49122, 46444]                                        # Ruin, Pinpoint e Determination: de graça com o Manifold Master
FULL = SWAP + [27144, 34566, 1718, 1276, 57008]                          # Traditions of Combat (com a escolha Vaal Artefacts, que não custa ponto) e Defensive Styles: 3º e 4º Trials
CAMPAIGN = grow("Act 1", "Act 2", "Act 3")
ACT4 = {k: S["by"]["Act 4"]["items"][k] for k in ("helmet", "body", "gloves", "boots", "amulet", "leftRing", "rightRing", "belt")}


def rune_for(rune, level):
    """Nível em que as runas comuns começam a cair (drop_level do RePoE2): Iron, Desert e Storm no 31, Body no 37; antes disso, a versão Lesser."""
    low = {"Iron Rune": 31, "Desert Rune": 31, "Storm Rune": 31, "Glacial Rune": 31, "Body Rune": 37}
    return f"Lesser {rune}" if level < low.get(rune, 0) else rune

# (nome, etapa do guia, nível final, árvore principal, corte da principal, corte dos sets, ascendência, itens da fase, itens que saem, sockets com joia)
PHASES = [
    ("A1 começo", "Act 1", 9, CAMPAIGN, 8, 0, [],
     {"mainHand_set1": base("Bastard Sword"), "helmet": base("Brimmed Helm"), "body": base("Chain Mail"), "flask1": base("Medium Life Flask"), "flask2": base("Medium Mana Flask")}, ["charm1"], []),
    ("A1 fim", "Act 1", 21, CAMPAIGN, 26, 0, [],
     {"mainHand_set1": base("Rippled Longsword", ["Lesser Iron Rune", "Lesser Iron Rune"]), "flask1": base("Grand Life Flask"), "flask2": base("Grand Mana Flask")}, [], []),
    ("A2", "Act 2", 30, CAMPAIGN, 37, 0, CONDUIT, {}, [], []),
    ("A3", "Act 3", 40, CAMPAIGN, 49, 0, CONDUIT + STORM,
     {"mainHand_set1": base("Flourished Longsword", ["Iron Rune", "Iron Rune"]), "helmet": base("Shielded Helm", ["Desert Rune"]), "body": base("Scale Mail", ["Storm Rune", "Body Rune"]),
      "gloves": base("Doubled Gauntlets", ["Storm Rune"]), "boots": base("Stacked Sabatons", ["Body Rune"]), "charm2": base("Thawing Charm")}, [], []),
    ("Troca 41", "Campaign Eviscerate Swap", 51, "respec", None, 22, SWAP + MASTERIES,
     {"mainHand_set1": base("Arming Longsword", ["Iron Rune", "Iron Rune"]), "mainHand_set2": base("Arced Blade", ["Iron Rune", "Iron Rune"]),
      "flask1": base("Gargantuan Life Flask"), "flask2": base("Gargantuan Mana Flask"), **ACT4, **TUSK}, ["offHand_set2"], []),
    ("A5-A6", "Campaign Eviscerate Swap", 64, None, None, None, SWAP + MASTERIES,
     {"mainHand_set2": base("Arced Blade", ["Iron Rune", "Iron Rune"]), "offHand_set2": None, **TUSK}, ["offHand_set2"], [2491]),
    ("Mapas", "Endgame Eviscerate Swap", 77, None, None, None, FULL + MASTERIES, {}, [], []),
    ("Endgame", "Eviscerate Mid Investment", 93, None, None, None, FULL + MASTERIES, {}, [], []),
    ("Máximo", "Eviscerate High Investment", 100, None, None, None, FULL + MASTERIES, {}, [], []),
]


def connected(nodes, start):
    return not set(nodes) - pobxml.walk_greedy_reach(nodes, start)


def set_order(nodes, main):
    """Pontos de Weapon Set em ordem de valor, só os que ligam na árvore principal já alocada."""
    have, order, prev_len = {START} | set(main), [], -1
    while len(order) != prev_len:
        prev_len = len(order)
        paths, prev, queue = [], {h: None for h in have}, list(have)
        for u in queue:
            for v in ADJ.get(u, ()):
                if v in nodes and v not in prev: prev[v] = u; queue.append(v)
        for t in nodes:
            if t in prev and t not in have:
                path, x = [], t
                while x not in have: path.append(x); x = prev[x]
                paths.append(path[::-1])
        if paths:
            best = max(paths, key=lambda p: (sum(map(score, p)) / len(p), -len(p)))
            have.update(best); order += best
    return order


def respec_cut(stage, total, ws):
    """Etapa com Weapon Sets cortada: escolhe juntos os nós principais e os do Set 1 que cabem em `total` pontos, com até `ws` no set.
    Um nó principal só pode depender de nós principais; um do Set 1 pode sair de qualquer um dos dois."""
    main, s1 = set(S["by"][stage]["tree"]["m"]), set(S["by"][stage]["tree"]["s1"])
    have, om, o1 = {START}, [], []
    while True:
        prev, queue, paths = {h: None for h in have}, [h for h in have if h not in s1] + [h for h in have if h in s1], []
        for u in queue:
            for v in ADJ.get(u, ()):
                if v not in prev and (v in s1 or (v in main and u not in s1)): prev[v] = u; queue.append(v)
        for t in (main | s1) - have:
            if t not in prev: continue
            path, x = [], t
            while x not in have: path.append(x); x = prev[x]
            if len(om) + len(o1) + len(path) <= total and len(o1) + sum(n in s1 for n in path) <= ws: paths.append(path[::-1])
        if not paths: return om, o1
        best = max(paths, key=lambda p: (sum(score(n) * (1.5 if n in s1 else 1) for n in p) / len(p), -len(p), p))
        have.update(best); om += [n for n in best if n in main]; o1 += [n for n in best if n in s1]


def sockets(nodes):
    return [n for n in nodes if N[str(n)].get("isJewelSocket")]


out = []
for name, stage, level, walk, cut, set_cut, asc, items, drop, jewels in PHASES:
    src = S["by"][stage]["tree"]
    s1 = None
    if walk == "respec": walk, s1 = respec_cut(stage, level - 1 + quest_points(level) + 1, set_cut)
    order = walk or pobxml.walk_greedy(src["m"], START, score=score)
    v = moba.variant(S, stage, name, points=cut, order=order, items={k: x for k, x in items.items() if x})
    for slot in drop: v["items"].pop(slot, None)
    v["items"] = {k: {**x, "runes": [rune_for(r, level) for r in x.get("runes") or [] if r]} if x else x for k, x in v["items"].items()}
    t = v["tree"]
    for k in ("s1", "s2"): t[k] = set_order(src[k], t["m"])[:set_cut]
    if s1: t["s1"], t["s2"] = s1, t["s2"][:len(s1)]
    t["a"], t["jewels"] = list(asc), [ruby(n) for n in sockets(t["m"])]
    ws, manifold = max(len(t["s1"]), len(t["s2"])), 50042 in asc
    total, budget = len(t["m"]) + ws, level - 1 + quest_points(level) + (1 if 34463 in asc else 0)
    assert total <= budget, f"{name}: {total} pontos, o nível {level} tem {budget}"
    assert ws <= quest_points(level) + (6 if manifold else 0), f"{name}: {ws} pontos de Weapon Set"
    assert connected(t["m"], START) and all(connected(t["m"] + t[k], START) for k in ("s1", "s2")), f"{name}: árvore desconectada"
    assert connected([n for n in asc if n not in MASTERIES], ASC_START), f"{name}: ascendência desconectada"
    print(f"{name}: {total}/{budget} pontos no nível {level}, sockets {sockets(t['m'])}")
    out.append(v)
moba.write("eviscerate", S, out)
