# -*- coding: utf-8 -*-
"""Fonte única de liga e patch. Nenhum outro arquivo do gerador deve escrever a liga ou o patch atual por extenso.

  current()    liga (dl/meta_snapshot.json, coletada do poe.ninja) e patch (dl/game_version.json, lido do RePoE por sync_game.py)
  stamp(...)   escreve isso nos dados de uma página
  guide(bid)   patch e liga para os quais o guia foi revisado, e quando (reviews.json — a única parte escrita à mão)
  outdated(x)  o patch x é de outra série que não a atual? (0.5 × 1.0; uma correção dentro da mesma série não vence um guia)
  tree_file(bid)  árvore passiva da série em que o guia foi revisado: um guia só muda de árvore quando é revisado"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(*p):
    with open(os.path.join(HERE, *p), encoding="utf-8") as f: return json.load(f)


def series(patch):
    return ".".join(patch.split(".")[:2])


def current():
    s, v = _load("dl", "meta_snapshot.json"), _load("dl", "game_version.json")
    return dict(league=s["league"], slug=s["url"], patch=v["patch"], data=v["fetched"], prices=v["prices"], price_league=v["priceLeague"])


def reviews():
    return _load("reviews.json")


def outdated(patch):
    return series(patch) != series(current()["patch"])


def guide(bid):
    r = reviews()[bid]
    return dict(r, outdated=outdated(r["patch"]))


def br(iso):
    """2026-12-29 → 29/12/2026"""
    return "/".join(reversed(iso.split("-")))


NOTES = {"0.5": [["0.5.5", "4000864"], ["0.5.5b", "4004106"]]}              # tópicos oficiais por série (pathofexile.com/forum/view-thread/<id>)


def stamp(data, bid, lang):
    """Põe nos dados da página o patch do guia (reviews.json) e a liga e a data dos preços (coleta). O texto do guia usa {patch} quando cita a árvore."""
    r, cur = reviews()[bid], current()
    day = (lambda d: d) if lang == "en" else br
    data.update(patchNo=r["patch"], patch=f"{r['patch']} · {r['league']} league" if lang == "en" else f"{r['patch']} · Liga {r['league']}", updated=day(r["date"]),
                league=cur["price_league"], snap=day(cur["prices"]), notes=NOTES.get(series(r["patch"]), []))
    now = dict(name=f"poe.ninja — {cur['price_league']}", url="https://poe.ninja/poe2/economy/" + cur["slug"],
               use=f"Unique and currency prices, collected on {day(cur['prices'])}" if lang == "en" else f"Preços de uniques e moedas, coletados em {day(cur['prices'])}")
    data["sources"] = [now, *data["sources"]]
    if data.get("ui"): data["ui"]["treeIntro"] = data["ui"]["treeIntro"].replace("{patch}", r["patch"])
    return data


def tree_file(bid=None):
    patch = reviews()[bid]["patch"] if bid else current()["patch"]
    return os.path.join(HERE, "trees", series(patch) + ".json")
