# -*- coding: utf-8 -*-
"""Guias do Mobalytics (patch 1.0) → variantes do kit.

`tools/dl/<bid>_source.json` guarda só os fatos do guia de origem: ids da árvore, gems, supports, itens, runas e joias de cada etapa. Os textos do autor não são copiados.
Uso num mkvariants.py:  S = moba.load("viper");  v = moba.variant(S, "Maps", name="Mapas", points=95);  moba.write("viper", S, [v, ...])"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, HERE)
import common, ninja, pob  # noqa: E402

SLOTS = ("helmet", "body", "gloves", "boots", "amulet", "leftRing", "rightRing", "belt", "charm1", "charm2", "charm3", "flask1", "flask2")
def _slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower().replace("'", "")).strip("-")


GEMS = {_slug(n): n for n in pob._gems()}
BASES = {_slug(b["name"]): b["name"] for b in ninja.BASES.values() if b.get("name")}                    # runas, soul cores e idols também são bases no RePoE
# O planner ainda mostra o nome antigo de duas espadas; o jogo (RePoE) usa estes, com a mesma arte e o mesmo nível.
RENAMED = {"Iron Greatsword": "Bastard Sword", "Rippled Greatsword": "Rippled Longsword"}


def gem_name(slug):
    return GEMS.get(slug, slug)


def rune_name(slug):
    return BASES.get(slug, slug)


def _item(x):
    c = (x or {}).get("commonItem")
    if not c:
        return None
    name = RENAMED.get(c["name"], c["name"])
    mods = [d["description"] for d in (c.get("implicitDescriptions") or []) + (c.get("explicitDescriptions") or []) if isinstance(d, dict) and d.get("description")]
    if c.get("isUnique"):
        mods = common.ECO.get(name, {}).get("mods") or mods
    icon = (ninja.UNIQ_ART.get(name) if c.get("isUnique") else None) or ninja.ART_BY_BASE.get(name) or c.get("iconURL")
    return dict(n=name, u=1 if c.get("isUnique") else 0, icon=icon, mods=mods[:8], stats=[], runes=[rune_name(r["slug"]) for r in x.get("runes") or [] if r and r.get("slug")], skill=None)


def _items(eq):
    out = {s: _item(eq.get(s)) for s in SLOTS}
    for hand in ("mainHand", "offHand"):
        for n in (1, 2, 3):
            out[f"{hand}_set{n}"] = _item((eq.get(hand) or {}).get(f"set{n}"))
    return {k: v for k, v in out.items() if v}


def _ids(tree):
    return [int(s.split("-")[1]) for s in (tree or {}).get("selectedSlugs") or []]


def facts(doc, names, url, updated):
    """Documento completo do Mobalytics → só os fatos que o site usa."""
    stages = []
    for v in doc["variants"]:
        tree, gems = v.get("passiveTree") or {}, []
        for g in (v.get("skillGems") or {}).get("gems") or []:
            a = g.get("activeSkill")
            if a:
                gems.append(dict(skill=a["name"], slug=a["gemSlug"], icon=a.get("gemIconURL") or a.get("iconURL"), skillIcon=a.get("iconURL"), weaponSet=g.get("weaponSet"),
                                 sup=[gem_name(s["gemSlug"]) for s in g.get("subSkills") or []], supIcons={gem_name(s["gemSlug"]): s.get("iconURL") for s in g.get("subSkills") or []}))
        stages.append(dict(name=names[v["id"]], items=_items(v.get("equipment") or {}), squire=_items(v.get("squireEquipment") or {}), gems=gems,
                           tree=dict(m=_ids(tree.get("mainTree")), s1=_ids(tree.get("set1Tree")), s2=_ids(tree.get("set2Tree")), a=list(dict.fromkeys(_ids(tree.get("ascendancyTree")))),
                                     jewels=[{k: x for k, x in j.items() if k != "poe2TradeRequest"} for j in tree.get("jewels") or []])))
    return dict(title=doc["name"], author=doc["author"], url=url, updated=updated, stages=stages)


def load(bid):
    ninja.use(bid)
    with open(os.path.join(ROOT, "dl", f"{bid}_source.json"), encoding="utf-8") as f:
        S = json.load(f)
    S["by"] = {s["name"]: s for s in S["stages"]}
    return S


def variant(S, stage, name, points=None, order=None, items=None, start=None, sets=True):
    """Uma fase do guia: a árvore da etapa `stage` cortada em `points`, na ordem `order` (senão na ordem que a classe consegue alocar)."""
    s = S["by"][stage]
    t = s["tree"]
    walk = order or (ninja.grow_order(t["m"], start) if start else t["m"])
    return dict(src="mobalytics", name=name, items={**s["items"], **(items or {})}, gems=s["gems"], squire=s["squire"],
                tree=dict(m=walk[:points] if points else walk, s1=t["s1"] if sets else [], s2=t["s2"] if sets else [], a=t["a"], attr=None, jewels=t["jewels"]), desc="")


def write(bid, S, variants):
    meta = [dict(src="mobalytics", title=S["title"], url=S["url"], author=S["author"], updatedAt=S["updated"], widgets=[], notes=None, profileNotes={}, rotations={})]
    with open(os.path.join(ROOT, "dl", f"{bid}_variants.json"), "w", encoding="utf-8") as f:
        json.dump(dict(guides=meta, variants=variants), f, ensure_ascii=False, indent=1)
    for v in variants:
        print(f"- {v['name']}: árvore {len(v['tree']['m'])}+{len(v['tree']['s1'])}+{len(v['tree']['s2'])} | ascendência {len(v['tree']['a'])} | gems {len(v['gems'])} | itens {len(v['items'])}")
