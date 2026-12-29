# -*- coding: utf-8 -*-
"""Atualiza as tabelas de mods por classe de item (dl/web/mods_<Página>.json) a partir do PoE2DB, no máximo quatro páginas por vez.

Só grava depois de baixar e conferir todas: uma página fora do ar ou de outro patch mantém as tabelas anteriores.
Uso: python craft/fetch_mods.py"""
import html, json, os, re, sys, time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import ninja_meta, release  # noqa: E402

OUT = os.path.join(HERE, "..", "dl", "web")
URL = "https://poe2db.tw/us/"
KINDS = ["normal", "corrupted", "desecrated", "breach_otherworldly", "corruption_upgrade", "essence", "perfect_essence"]
MOVED = {"Shields_str": "Tower_Shields", "Shields_str_int": "Crest_Shields"}          # no 1.0 cada tipo de escudo virou uma classe própria
GEN = {"1": "Prefix", "2": "Suffix"}


def text(s):
    s = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<br\s*/?>", " / ", s or "")))
    return re.sub(r"\s+", " ", s.replace("–", "-").replace("—", "-")).strip()


def parse(page):
    """A página traz as tabelas em JSON dentro de `new ModsView({...})`."""
    i = page.index("ModsView(") + len("ModsView(")
    data, _ = json.JSONDecoder().raw_decode(page[i:])
    mods = [dict(kind=k, name=text(m.get("Name")), level=int(m.get("Level") or 1), gen=GEN.get(str(m.get("ModGenerationTypeID")), str(m.get("ModGenerationTypeID"))),
                 family=", ".join(m.get("ModFamilyList") or []), weight=int(m.get("DropChance") or 0), text=text(m.get("str")), spawn=m.get("spawn_no") or [], tags=m.get("fossil_no") or [], code="")
            for k in KINDS for m in data.get(k) or []]
    if not any(m["kind"] == "normal" for m in mods): raise ValueError("página sem mods normais")
    return dict(opt=data.get("opt"), mods=mods)


def fetch(name):
    page = MOVED.get(name, name)
    try: return parse(ninja_meta.get(URL + page).decode("utf-8"))
    except Exception as e: raise ValueError(f"{page}: {e}") from e


def main():
    names = sorted(f[5:-5] for f in os.listdir(OUT) if f.startswith("mods_") and os.path.getsize(os.path.join(OUT, f)) > 10)          # as vazias são páginas sem tabela
    patch = release.current()["patch"]
    front = ninja_meta.get(URL).decode("utf-8")
    if f"Version {patch}" not in front: sys.exit(f"o PoE2DB ainda não cita o patch {patch}: tabelas anteriores mantidas")
    try:
        with ThreadPoolExecutor(4) as ex: got = dict(zip(names, ex.map(fetch, names)))
    except Exception as e: sys.exit(f"{type(e).__name__}: {e} — tabelas anteriores mantidas")                     # noqa: BLE001
    for n, d in got.items():
        with open(os.path.join(OUT, f"mods_{n}.json"), "w", encoding="utf-8", newline="\n") as f: json.dump([d], f, ensure_ascii=False, separators=(",", ":"))
    with open(os.path.join(OUT, "mods.json"), "w", encoding="utf-8", newline="\n") as f: json.dump(dict(patch=patch, fetched=time.strftime("%Y-%m-%d"), pages=len(got)), f)
    print(f"{len(got)} tabelas de mods do patch {patch}")


if __name__ == "__main__":
    main()
