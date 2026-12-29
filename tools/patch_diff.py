# -*- coding: utf-8 -*-
"""Compara cada guia com os dados do patch atual e diz o que sumiu, o que mudou e se a árvore do guia ainda dá para seguir.

"Antes" = patch em que o guia foi revisado (reviews.json) · "agora" = patch de dl/game_version.json. Só lê dados: não altera guia nenhum.
Limite: compara dados, não joga a build. Um guia sem nada na lista ainda precisa de teste antes de ser marcado como revisado.
Saída: dl/patch_diff.json (usado pelas páginas) e docs/patch-changes.md. Uso: python patch_diff.py"""
import functools, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "kit")]
import common, release  # noqa: E402

DAMAGE = re.compile(r"(minimum|maximum)_(base|added)_\w+_damage$")


@functools.lru_cache(None)
def patch(series):
    with open(os.path.join(HERE, "patches", series + ".json"), encoding="utf-8") as f: return json.load(f)


@functools.lru_cache(None)
def tree(series):
    with open(os.path.join(HERE, "trees", series + ".json"), encoding="utf-8") as f: return json.load(f)["nodes"]


def guide_data(bid):
    """(fases, uniques, todos os textos, alocação da árvore por fase) de qualquer guia."""
    if bid == "silverfist":
        os.chdir(HERE)
        import chober as B
        folder = HERE
    elif bid == "oracle":
        sys.path.insert(0, os.path.join(HERE, "oracle"))
        import odata as B
        folder = os.path.join(HERE, "oracle")
    else:
        B, folder = common.load_build(bid), os.path.join(HERE, "builds", bid)
    with open(os.path.join(folder, "assets.json"), encoding="utf-8") as f: alloc = json.load(f)["alloc"]
    texts = json.dumps([getattr(B, k, None) for k in ("PHASES", "GEAR", "BUY_ORDER", "TRICKS", "KEY_PASSIVES", "TREE_STAGES", "MILESTONES", "CRAFT")], ensure_ascii=False, default=str)
    return B.PHASES, [u["n"] for u in B.UNIQUES], texts, alloc


def pct(a, b):
    return round((b / a - 1) * 100) if a else None


def gem_change(old, new):
    """None se nada mudou; senão o que mudou no gem, do mais grave para o menos."""
    if not new: return dict(kind="gone")
    if old["tier"] and not new["tier"]: return dict(kind="unobtainable")
    at = "lv20" if old["lv20"] and new["lv20"] else "lv1"                       # só compara o mesmo nível dos dois lados
    a, b, out = old[at], new[at], {}
    if old["tier"] != new["tier"]: out["tier"] = [old["tier"], new["tier"]]
    if a.get("baseMultiplier") and b.get("baseMultiplier") and a["baseMultiplier"] != b["baseMultiplier"]: out["damage"] = pct(a["baseMultiplier"], b["baseMultiplier"])
    else:
        hit = [k for k in a if DAMAGE.search(k) and k in b]
        x, y = sum(a[k] for k in hit), sum(b[k] for k in hit)
        if x and x != y and pct(x, y): out["damage"] = pct(x, y)
    other = sorted(k for k in a.keys() & b.keys() if a[k] != b[k] and k not in ("baseMultiplier", "levelRequirement") and not DAMAGE.search(k))
    if other: out["stats"] = {k: [a[k], b[k]] for k in other}
    if out: return dict(kind="changed", **out)
    return dict(kind="text") if old["desc"] and new["desc"] and old["desc"] != new["desc"] else None


def compare_gems(phases, old, new):
    where, out, unknown = {}, {}, set()
    for p in phases:
        for g in p["gems"]:
            for n in [g["skill"], *g["sup"]]: where.setdefault(n, []).append(p["id"])
    for n, ids in where.items():
        o = old["gems"].get(n)
        if not o:
            unknown.add(n); continue
        c = gem_change(o, new["gems"].get(n))
        if c: out[n] = dict(c, support=o["support"], phases=sorted(set(ids), key=ids.index))
    return out, sorted(unknown), len(where)


def compare_uniques(names, old, new, on_sale):
    out, unknown = {}, []
    for n in names:
        o, u = old["uniques"].get(n), new["uniques"].get(n)
        if not o:
            unknown.append(n); continue
        if not u:
            if n not in on_sale: out[n] = dict(kind="gone")
            else: unknown.append(n)
            continue
        c = {}
        if o["level"] and u["level"] and o["level"] != u["level"]: c["level"] = [o["level"], u["level"]]
        if o["base"] != u["base"]: c["base"] = [o["base"], u["base"]]
        a, b = {m.lower() for m in o["mods"]}, {m.lower() for m in u["mods"]}
        if a != b: c["mods"] = dict(out=[m for m in o["mods"] if m.lower() not in b], new=[m for m in u["mods"] if m.lower() not in a])
        if c: out[n] = dict(kind="changed", **c)
    return out, unknown


def compare_bases(texts, old, new):
    """Bases citadas nos textos que não existem mais com esse nome (as mais longas primeiro, para não achar um nome dentro de outro)."""
    out = {}
    for n in sorted(set(old["bases"]) - set(new["bases"]), key=len, reverse=True):
        if " " in n and re.search(r"(?<![A-Za-z])" + re.escape(n) + r"(?![A-Za-z])", texts):
            out[n] = new["renamed"].get(n)
            texts = texts.replace(n, "")
    return out


@functools.lru_cache(None)
def links(series):
    g = {}
    for k, n in tree(series).items():
        for c in n.get("connections", []): g.setdefault(k, set()).add(str(c["id"])); g.setdefault(str(c["id"]), set()).add(k)
    return g


def reachable(nodes, near, picked):
    """Nós escolhidos que ligam ao início da classe (o que o guia usa: só o início vizinho de um nó escolhido conta) passando só por nós escolhidos."""
    seen = {n for n in picked if any(nodes.get(v, {}).get("classesStart") for v in near.get(n, ()))}
    todo = list(seen)
    while todo:
        for v in near.get(todo.pop(), ()):
            if v in picked and v not in seen: seen.add(v); todo.append(v)
    return seen


def repair(nodes, near, picked):
    """(pontos a mais para religar tudo, nós sem caminho nenhum): liga o pedaço solto mais próximo, um de cada vez, pelo caminho mais curto da árvore."""
    have, extra = reachable(nodes, near, picked), 0
    while have and picked - have:
        prev, todo, hit = {n: None for n in have}, list(have), None
        for u in todo:
            if u in picked and u not in have: hit = u; break
            for v in near.get(u, ()):
                n = nodes.get(v)
                if v not in prev and n is not None and not n.get("classesStart") and not n.get("ascendancyName"): prev[v] = u; todo.append(v)
        if not hit: break
        while hit and hit not in have:
            extra += hit not in picked; have.add(hit); hit = prev[hit]
        have |= reachable_from(near, picked, have)
    return extra, len(picked - have)


def reachable_from(near, picked, have):
    seen, todo = set(have), list(have)
    while todo:
        for v in near.get(todo.pop(), ()):
            if v in picked and v not in seen: seen.add(v); todo.append(v)
    return seen


def compare_tree(alloc, was, now):
    old, new = tree(was), tree(now)
    by_phase, gone, changed = {}, {}, {}
    for pid, a in alloc.items():
        nodes = {str(n) for k in ("m", "s1", "s2", "a") for n in a.get(k, []) if str(n) in old}
        lost = {n for n in nodes if n not in new}
        diff = {n for n in nodes - lost if sorted(old[n].get("stats") or []) != sorted(new[n].get("stats") or [])}
        main = {n for n in nodes if not old[n].get("ascendancyName")}
        main = reachable(old, links(was), main)                                  # os que o guia já alcançava antes (joias podem alocar nós soltos)
        extra, stuck = repair(new, links(now), main - lost)
        by_phase[pid] = dict(total=len(nodes), gone=len(lost), changed=len(diff), extra=extra, stuck=stuck)
        big = lambda n: old[n].get("isNotable") or old[n].get("isKeystone")
        for n in filter(big, lost): gone[old[n]["name"]] = bool(old[n].get("ascendancyName"))
        for n in filter(big, diff): changed[old[n]["name"]] = dict(name=new[n]["name"], old=old[n].get("stats") or [], new=new[n].get("stats") or [], asc=bool(old[n].get("ascendancyName")))
    return dict(phases=by_phase, gone=gone, changed=changed)


def on_sale():
    names = {u["name"] for u in json.load(open(os.path.join(HERE, "dl", "repoe_uniques.json"), encoding="utf-8")).values()}
    return names | set(common.ECO)


def compare(bid):
    was, now = release.series(release.guide(bid)["patch"]), release.series(release.current()["patch"])
    old, new = patch(was), patch(now)
    phases, uniq, texts, alloc = guide_data(bid)
    gems, no_gem, total = compare_gems(phases, old, new)
    uniques, no_uniq = compare_uniques(uniq, old, new, on_sale())
    return dict(patch=release.guide(bid)["patch"], gems=gems, gemTotal=total, uniques=uniques, uniqueTotal=len(uniq), bases=compare_bases(texts, old, new),
                tree=compare_tree(alloc, was, now), interludes=len(re.findall(r"Interl[uú]d", texts)), unchecked=no_gem + no_uniq)


def pick(d, *kinds, support=None):
    return [n for n, c in d.items() if c["kind"] in kinds and (support is None or c.get("support") == support)]


def report(res):
    cur = release.current()
    L = [f"# O que mudou nos guias até o patch {cur['patch']}", "",
         "Gerado por `tools/patch_diff.py`: compara os dados com que cada guia foi escrito com os do patch atual. É comparação de dados, não teste em jogo.",
         "\"Sem conferência\" = nome que a fonte antiga ou a nova não tem (skill dada por item, por exemplo). Dano = multiplicador ou dano base no nível 20.",
         "Pontos para religar = estimativa: caminho mais curto até os nós do guia que perderam a ligação. No 1.0 muitos soquetes de joia saíram do caminho e entraram nos grupos de passivas.", "",
         "| Guia | Gems/supports que sumiram | Dano ou números mudaram | Uniques que sumiram | Uniques mudados | Árvore final: nós removidos · mudados · pontos a mais para religar |", "|---|---|---|---|---|---|"]
    for b, r in res.items():
        t = list(r["tree"]["phases"].values())[-1]
        L.append(f"| {b} | {len(pick(r['gems'], 'gone', 'unobtainable'))} de {r['gemTotal']} | {len(pick(r['gems'], 'changed'))} | {len(pick(r['uniques'], 'gone'))} de {r['uniqueTotal']} | {len(pick(r['uniques'], 'changed'))} | {t['gone']} · {t['changed']} · {t['extra']} (de {t['total']}) |")
    for b, r in res.items():
        L += ["", f"## {b} (escrito para o {r['patch']})", ""]
        for n in pick(r["gems"], "gone"): L.append(f"- **Não existe mais:** {n} ({'support' if r['gems'][n]['support'] else 'gem'}; fases {', '.join(r['gems'][n]['phases'])})")
        for n in pick(r["gems"], "unobtainable"): L.append(f"- **Não dá mais para obter:** {n} ({'support' if r['gems'][n]['support'] else 'gem'}; fases {', '.join(r['gems'][n]['phases'])})")
        for n in pick(r["gems"], "changed"):
            c, w = r["gems"][n], []
            if "damage" in c: w.append(f"dano {c['damage']:+d}%")
            if "tier" in c: w.append(f"tier {c['tier'][0]} → {c['tier'][1]}")
            w += [f"`{k}` {a} → {z}" for k, (a, z) in list(c.get("stats", {}).items())[:4]]
            if len(c.get("stats", {})) > 4: w.append(f"mais {len(c['stats']) - 4} números")
            L.append(f"- {n}: {'; '.join(w)}")
        if pick(r["gems"], "text"): L.append("- Só o texto da descrição mudou: " + ", ".join(pick(r["gems"], "text")))
        for n, c in r["uniques"].items():
            if c["kind"] == "gone": L.append(f"- **Unique que não existe mais:** {n}"); continue
            w = [f"nível {c['level'][0]} → {c['level'][1]}"] if "level" in c else []
            if "base" in c: w.append(f"base {c['base'][0]} → {c['base'][1]}")
            if "mods" in c: w.append(f"saiu: {' / '.join(c['mods']['out']) or '—'}; entrou: {' / '.join(c['mods']['new']) or '—'}")
            L.append(f"- Unique {n}: {'; '.join(w)}")
        for n, z in r["bases"].items(): L.append(f"- Base {n}: " + (f"agora se chama {z}" if z else "não existe mais com esse nome"))
        t = r["tree"]
        L.append("- Árvore por fase (removidos · mudados · pontos a mais para religar, de total): " + "; ".join(f"{p} {v['gone']} · {v['changed']} · {v['extra']} de {v['total']}" + (f" ({v['stuck']} sem caminho)" if v["stuck"] else "") for p, v in t["phases"].items()))
        if t["gone"]: L.append("- Notáveis e keystones removidos: " + ", ".join(sorted(t["gone"])))
        if t["changed"]: L.append("- Notáveis e keystones mudados: " + ", ".join(sorted(n if c["name"] == n else f"{n} (agora {c['name']})" for n, c in t["changed"].items())))
        if r["interludes"]: L.append(f"- Cita os Interludes {r['interludes']} vezes; o 1.0 trocou os Interludes pelos Atos 5 e 6")
        if r["unchecked"]: L.append("- Sem conferência: " + ", ".join(r["unchecked"]))
    return "\n".join(L) + "\n"


def main():
    res = {b: compare(b) for b, r in release.reviews().items() if r.get("kind") != "league" and release.outdated(r["patch"])}
    with open(os.path.join(HERE, "dl", "patch_diff.json"), "w", encoding="utf-8", newline="\n") as f: json.dump(dict(patch=release.current()["patch"], guides=res), f, ensure_ascii=False, indent=1)
    with open(os.path.join(HERE, "..", "docs", "patch-changes.md"), "w", encoding="utf-8", newline="\n") as f: f.write(report(res))
    print(f"{len(res)} guias comparados → docs/patch-changes.md")


if __name__ == "__main__":
    main()
