# -*- coding: utf-8 -*-
"""Coleta automática do poe.ninja (builds): liga atual, versão do snapshot, total de personagens e parcela das ascendências mais usadas.

Só usa o que o poe.ninja deixa aberto para programas:
  · /poe2/api/data/index-state        — ligas atuais (até nov/2026 trazia também snapshotVersions);
  · /poe2/builds/<liga>               — a página traz, nas props do componente de busca, snapshotVersions: versão, nome e árvore passiva;
  · /poe2/api/data/build-index-state  — total de personagens e as ascendências mais usadas de cada liga (hoje, as 10 primeiras).
A busca por skill (de onde vinham uso por skill, DPS e EHP) passou para um endereço protegido que recusa programas (403). Ela não é chamada aqui: o último detalhe coletado
fica em tools/dl/meta_detail.json, com a liga e a data dele, e quem o usa (registry.py, discover.py, landing) mostra essa origem.
Saída: tools/dl/meta_snapshot.json. O arquivo só é regravado quando a coleta inteira dá certo, então "fetched" é sempre a data de um dado real.
Uso: python ninja_meta.py [--league conquerorsofwraeclast]"""
import html, json, os, re, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "dl", "meta_snapshot.json")
SITE = "https://poe.ninja/poe2"
UA = {"User-Agent": "Mozilla/5.0 (grimorio-de-builds meta collector)"}


class CollectError(RuntimeError):
    """A resposta do poe.ninja não tem o que a coleta precisa (formato mudou ou liga sem dados)."""


def get(url, tries=3):
    for k in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read()
        except Exception:
            if k == tries - 1: raise
            time.sleep(2 + 3 * k)


def current_league(state, league=None):
    """{name, url} da liga pedida ou, sem pedido, da primeira liga softcore da economia (a atual)."""
    rows = state.get("economyLeagues") or []
    if league: rows = [x for x in rows + (state.get("buildLeagues") or []) if x.get("url") == league]
    cur = next((x for x in rows if x.get("url") and (league or not x.get("hardcore"))), None)
    if not cur: raise CollectError("index-state sem liga atual em economyLeagues")
    return dict(name=cur["name"], url=cur["url"])


def _plain(v):
    """Desfaz a serialização das props do Astro: [0, valor] é um valor e [1, [...]] é uma lista."""
    if isinstance(v, list) and len(v) == 2 and v[0] in (0, 1):
        return [_plain(x) for x in v[1]] if v[0] == 1 else _plain(v[1])
    if isinstance(v, dict): return {k: _plain(x) for k, x in v.items()}
    return v


def page_versions(page):
    """snapshotVersions das props do componente de busca da página de builds."""
    for m in re.finditer(r'props="([^"]*snapshotVersions[^"]*)"', page):
        try:
            rows = _plain(json.loads(html.unescape(m.group(1)))).get("snapshotVersions")
        except ValueError:
            continue
        if rows: return rows
    raise CollectError("a página de builds não traz snapshotVersions")


def snapshot_version(state, league, fetch=get):
    """Versão do snapshot da liga: do index-state quando o campo existe; senão, da página de builds."""
    rows = state.get("snapshotVersions") or page_versions(fetch(f"{SITE}/builds/{urllib.parse.quote(league['url'])}").decode("utf-8"))
    cur = next((x for x in rows if x.get("url") == league["url"] and x.get("version")), None)
    if not cur: raise CollectError(f"sem versão de snapshot para a liga {league['name']}")
    return cur


def ladder(build_state, league):
    """(total de personagens, {ascendência: {n, share}}). n é estimado: total × porcentagem."""
    row = next((x for x in build_state.get("leagueBuilds") or [] if x.get("leagueUrl") == league["url"]), None)
    if not row or not row.get("total") or not row.get("statistics"): raise CollectError(f"build-index-state sem estatísticas da liga {league['name']}")
    return row["total"], {s["class"]: dict(n=round(row["total"] * s["percentage"] / 100), share=round(s["percentage"], 2)) for s in row["statistics"]}


def collect(league=None, fetch=get, today=None):
    state = json.loads(fetch(f"{SITE}/api/data/index-state"))
    cur = current_league(state, league)
    ver = snapshot_version(state, cur, fetch)
    total, asc = ladder(json.loads(fetch(f"{SITE}/api/data/build-index-state")), cur)
    return dict(league=cur["name"], url=cur["url"], overview=ver.get("snapshotName"), snapshot=ver["version"], fetched=today or time.strftime("%Y-%m-%d"), characters=total,
                passiveTree=ver.get("passiveTree"), ascendancies=asc)


def main():
    league = next((sys.argv[i + 1] for i, a in enumerate(sys.argv[:-1]) if a == "--league"), None)
    try:
        out = collect(league)
    except Exception as e:                                                        # noqa: BLE001 — qualquer falha mantém o snapshot anterior e aparece no ciclo
        sys.exit(f"coleta falhou, snapshot anterior mantido: {type(e).__name__}: {e}")
    with open(OUT, "w", encoding="utf-8") as f: json.dump(out, f, ensure_ascii=False, indent=1)
    print(f"{out['league']} · {out['characters']} personagens · {out['passiveTree']} · snapshot {out['snapshot'][:16]}")
    for a, d in out["ascendancies"].items(): print(f"{a:24} {d['share']:5}%  ~{d['n']}")


if __name__ == "__main__":
    main()
