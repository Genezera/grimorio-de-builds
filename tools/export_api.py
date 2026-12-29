# -*- coding: utf-8 -*-
"""Gera os arquivos que a API em PHP importa: api/data/{dataset,builds,items,passives}.json.

A API não conhece os formatos internos de tools/: este arquivo é o contrato entre os dois lados. Só lê dados já coletados.
Itens e passivas são do patch atual. O que um guia usa e não existe mais no jogo sai em removedItems / removedPassives.
O patch 1.0 reaproveitou números de passivas antigas: a passiva só é a mesma se o número e o nome forem iguais.
Uso: python export_api.py"""
import json, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "api", "data")
sys.path.insert(0, HERE)
import patch_diff, release  # noqa: E402

HEADER = ("Sockets: ", "Base Type Id: ", "Crafted: ", "Allow Duplicate Variants: ")   # linhas do Path of Building que não são mods
PRICES = ["Accessories", "Armours", "Charms", "Flasks", "Jewels", "Weapons"]


def load(*p):
    with open(os.path.join(HERE, *p), encoding="utf-8") as f: return json.load(f)


def slug(name):
    plain = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().replace("'", "")
    return re.sub(r"[^a-z0-9]+", "-", plain.lower()).strip("-")


def label(cls):
    """BodyArmour / TowerShield → Tower Shield"""
    return re.sub(r"(?<=[a-z])(?=[A-Z])", " ", cls)


def clean(mod):
    """Tira marcações das fontes: {desecrated}… e [Chave|texto] → texto"""
    return re.sub(r"\[(?:[^\]|]*\|)?([^\]|]*)\]", r"\1", re.sub(r"\{[^{}]*\}", "", mod)).strip()


def clean_mods(mods):
    return [m for m in map(clean, mods) if m and not m.startswith(HEADER)]


def listed():
    """Uniques listados no poe.ninja. Alguns (ex.: Heart of the Well) não vêm no arquivo de uniques do Path of Building.
    Para esses o poe.ninja mostra todos os mods possíveis, não os do item; por isso saem sem mods."""
    return {l["name"]: l for part in PRICES for l in load("dl", f"eco_Unique{part}.json")["lines"]}


def prices():
    """Preço de cada unique no poe.ninja, na moeda principal da coleta (o menor, quando há mais de uma versão).
    O preço da versão corrompida só entra quando é o único: alguns uniques (ex.: Megalomaniac) só existem assim."""
    out, corrupted = {}, {}
    for part in PRICES:
        d = load("dl", f"eco_Unique{part}.json")
        for l in d["lines"]:
            if not l.get("primaryValue"): continue
            to = corrupted if l.get("corrupted") else out
            if l["name"] not in to or l["primaryValue"] < to[l["name"]]["amount"]:
                to[l["name"]] = dict(amount=l["primaryValue"], currency=d["core"]["primary"], listings=l.get("listingCount", 0))
    return corrupted | out


def items(series):
    p, price = load("patches", series + ".json"), prices()
    base_cls = {b["name"]: b["item_class"] for b in load("dl", "repoe_base_items.json").values() if b["release_state"] == "released"}
    uniq_cls = {u["name"]: u["item_class"] for u in load("dl", "repoe_uniques.json").values()}
    out = [dict(slug=slug(n), name=n, kind="base", itemClass=label(base_cls[n]), base=None, level=int(lv or 0), mods=[], price=None)
           for n, lv in p["bases"].items() if n in base_cls]
    for n, u in p["uniques"].items():
        cls = uniq_cls.get(n) or base_cls.get(u["base"])
        out.append(dict(slug="unique-" + slug(n), name=n, kind="unique", itemClass=label(cls) if cls else None, base=u["base"], level=int(u["level"] or 0), mods=clean_mods(u["mods"]), price=price.get(n)))
    for n, l in listed().items():
        if n in p["uniques"]: continue
        cls = uniq_cls.get(n) or base_cls.get(l["baseType"])
        out.append(dict(slug="unique-" + slug(n), name=n, kind="unique", itemClass=label(cls) if cls else None, base=l["baseType"], level=l.get("levelRequired") or 0,
                        mods=[], price=price.get(n)))
    return sorted(out, key=lambda i: i["slug"])


def node_type(n):
    if n.get("classesStart"): return "class_start"
    if n.get("isAscendancyStart"): return "ascendancy_start"
    if n.get("isKeystone"): return "keystone"
    if n.get("isNotable"): return "notable"
    if n.get("isJewelSocket"): return "jewel_socket"
    return "attribute" if n.get("isAttribute") else "small"


def passives(series):
    nodes = {int(k): n for k, n in load("trees", series + ".json")["nodes"].items() if not n.get("isOnlyImage")}
    out = []
    for i, n in sorted(nodes.items()):
        near = sorted({c["id"] for c in n["connections"] if c["id"] in nodes and c["id"] != i})
        out.append(dict(id=i, name=n["name"], type=node_type(n), ascendancy=n.get("ascendancyName"), stats=n["stats"], connections=near))
    return out


def builds(item_slugs, nodes):
    out = []
    for b in load("dl", "registry.json")["builds"]:
        bid = b["folder"]
        phases, uniques, _, alloc = patch_diff.guide_data(bid)
        r, final = release.guide(bid), alloc[phases[-1]["id"]]
        tree = sorted({int(i) for part in ("m", "s1", "s2", "a") for i in final.get(part) or []})
        old = patch_diff.tree(release.series(r["patch"]))
        same = {i for i in tree if i in nodes and str(i) in old and nodes[i].strip() == old[str(i)]["name"].strip()}
        names = list(dict.fromkeys(uniques))
        out.append(dict(slug=bid, title=b["title"], characterClass=b["cls"], ascendancy=b["asc"], tags=b["tags"], easeRating=b["ease"], clearRating=b["clear"], bossRating=b["boss"],
                        reviewedPatch=r["patch"], reviewedLeague=r["league"], reviewedOn=r["date"], outdated=r["outdated"],
                        items=[item_slugs[n] for n in names if n in item_slugs], removedItems=[n for n in names if n not in item_slugs],
                        passives=sorted(same), removedPassives=[dict(id=i, name=old[str(i)]["name"]) for i in tree if i not in same and str(i) in old]))
    return sorted(out, key=lambda b: b["slug"])


def main():
    cur = release.current(); s = release.series(cur["patch"])
    it, nodes = items(s), passives(s)
    slugs = [i["slug"] for i in it]
    assert len(slugs) == len(set(slugs)), "slugs repetidos: " + ", ".join(sorted({x for x in slugs if slugs.count(x) > 1})[:5])
    bs = builds({i["name"]: i["slug"] for i in it if i["kind"] == "unique"}, {n["id"]: n["name"] for n in nodes})
    data = dict(dataset=dict(league=cur["league"], patch=cur["patch"], gameDataOn=cur["data"], pricesOn=cur["prices"]), builds=bs, items=it, passives=nodes)
    os.makedirs(OUT, exist_ok=True)
    for name, rows in data.items():
        lines = json.dumps(rows, ensure_ascii=False) if isinstance(rows, dict) else "[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]"
        with open(os.path.join(OUT, name + ".json"), "w", encoding="utf-8", newline="\n") as f: f.write(lines + "\n")
    print(f"api/data: {len(bs)} builds, {len(it)} itens, {len(nodes)} passivas")


if __name__ == "__main__": main()
