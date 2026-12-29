# -*- coding: utf-8 -*-
"""Avisos que toda página publicada tem de mostrar. harden.py aplica em todas, no HTML estático (aparecem mesmo sem JavaScript):
  - a frase da GGG de que o projeto não é oficial, em todas as páginas;
  - "Revisado para o patch X em DD/MM/AAAA" em cada guia e, se o jogo já está em outra série, um aviso com o que mudou nos dados (patch_diff.py)."""
import json, os, re
from html import escape

import release

HERE = os.path.dirname(os.path.abspath(__file__))
GGG = "This product isn't affiliated with or endorsed by Grinding Gear Games in any way."      # texto exigido pela GGG: não traduzir nem editar
BLOCK = re.compile(r"\n?<!--(status|legal)-->.*?<!--/\1-->", re.S)
_diff = {}


def diff(bid):
    if not _diff:
        with open(os.path.join(HERE, "dl", "patch_diff.json"), encoding="utf-8") as f: _diff.update(json.load(f)["guides"])
    return _diff.get(bid)


def names(xs, limit=12):
    xs = [escape(x) for x in xs]
    return ", ".join(xs[:limit]) + (f" +{len(xs) - limit}" if len(xs) > limit else "")


def changes(bid, en):
    """Linhas do resumo "o que mudou" de um guia."""
    d, T = diff(bid), (lambda pt, eng: eng if en else pt)
    if not d: return []
    gone = [n for n, c in d["gems"].items() if c["kind"] in ("gone", "unobtainable")]
    dmg = sorted(((n, c["damage"]) for n, c in d["gems"].items() if c.get("damage")), key=lambda x: x[1])
    uniq = [n for n, c in d["uniques"].items() if c["kind"] == "changed"]
    ugone = [n for n, c in d["uniques"].items() if c["kind"] == "gone"]
    last, out = list(d["tree"]["phases"].values())[-1], []
    if gone: out.append((T("Não existem mais ou não podem mais ser obtidos", "Removed or no longer obtainable"), names(gone)))
    if dmg: out.append((T("Dano base no nível 20", "Base damage at level 20"), ", ".join(f"{escape(n)} {'+' if v > 0 else '−'}{abs(v)}%" for n, v in dmg)))
    if ugone: out.append((T("Uniques que não existem mais", "Uniques that no longer exist"), names(ugone)))
    if uniq: out.append((T("Uniques com mods, base ou nível diferentes", "Uniques with different modifiers, base or level"), names(uniq)))
    out.append((T("Árvore final", "Final tree"), T(
        f"{last['gone']} de {last['total']} passivas removidas, {last['changed']} com texto diferente e cerca de {last['extra']} pontos a mais para religar o caminho (estimativa). A árvore desta página ainda é a do {release.series(d['patch'])}.",
        f"{last['gone']} of {last['total']} passives removed, {last['changed']} with different text and about {last['extra']} extra points to reconnect the path (estimate). The tree on this page is still the {release.series(d['patch'])} one.")))
    if d["interludes"]: out.append(("Interludes", T("O 1.0 trocou os Interludes pelos Atos 5 e 6: a ordem de quests e de Spirit depois do Ato 4 precisa de revisão.", "1.0 replaced the Interludes with Acts 5 and 6: quest and Spirit order after Act 4 needs review.")))
    return out


def status(bid, en):
    """Faixa de revisão da página; vazio para páginas sem patch próprio (a inicial)."""
    if bid not in release.reviews(): return ""
    r, cur, T = release.guide(bid), release.current(), (lambda pt, eng: eng if en else pt)
    when = r["date"] if en else release.br(r["date"])
    head = T(f"Revisado para o patch {r['patch']} em {when}", f"Reviewed for patch {r['patch']} on {when}")
    if not r["outdated"]: return f'<aside class="status-note" aria-label="{T("Revisão", "Review")}"><p><b>{head}</b></p></aside>'
    now = f"{cur['patch']} ({escape(cur['league'])})"
    if r.get("kind") == "league":
        body = T(f"Esta página é da liga {escape(r['league'])}, que não é a atual. O jogo está no {now}.", f"This page covers the {escape(r['league'])} league, which is not the current one. The game is on {now}.")
        more = ""
    else:
        body = T(f"Ainda não foi revisado para o {now}. Skills, passivas e números podem estar diferentes no jogo.", f"Not yet reviewed for {now}. Skills, passives and numbers may differ in game.")
        rows = "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in changes(bid, en))
        more = f'<details><summary>{T("O que mudou nos dados desde a revisão", "What changed in the data since the review")}</summary><dl>{rows}</dl><p>{T("Comparação automática de dados, sem teste em jogo.", "Automatic data comparison, not tested in game.")}</p></details>' if rows else ""
    return f'<aside class="status-note old" aria-label="{T("Aviso de revisão", "Review notice")}"><p><b>{head}</b> {body}</p>{more}</aside>'


def apply(h, bid, en):
    """Coloca (ou atualiza) os dois avisos no HTML da página. Rodar de novo não muda nada."""
    h = BLOCK.sub("", h)
    s = status(bid, en)
    if s:
        assert "</header>" in h, bid
        h = h.replace("</header>", f"</header>\n<!--status-->{s}<!--/status-->", 1)
    legal = f'\n<!--legal--><p class="ggg-note" lang="en">{GGG}</p><!--/legal-->'
    for anchor in ('<p class="foot" id="foot"></p>', '<main id="app"></main>', "</main>"):          # guia · páginas de liga · página inicial
        if anchor in h: return h.replace(anchor, anchor + legal, 1)
    raise ValueError(f"{bid}: sem lugar para o aviso da GGG")
