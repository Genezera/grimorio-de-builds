# -*- coding: utf-8 -*-
"""Gera conquerors/index.html e en.html: os oito desafios da liga, as batalhas da campanha, facções, fortalezas, tropas e materiais de reforja.
Dados: tools/dl/conquerors.json (sync_conquerors.py) e tools/campaign.py. Textos: tools/conquerors/ctext.py. O progresso fica em shared/conquerors.js."""
import json, math, os, re, sys
from html import escape
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "conquerors"))
import campaign, ctext as T, harden, release
from enhance import asset_version

OUT = Path(HERE).parent / "conquerors"
ART = "../shared/art/conquerors/"
D = json.load(open(os.path.join(HERE, "dl", "conquerors.json"), encoding="utf-8"))
MATERIAL = {m["name"]: m for m in D["materials"]}
BONUS = {who: reward for _, _, _, who, reward, _ in campaign.ROWS}


def build(lang):
    en = lang == "en"
    t = lambda pair: escape(pair[en])                                  # (pt, en) → texto da página
    L = lambda pt, e: escape(e if en else pt)
    num = lambda n: f"{n:,}" if en else f"{n:,}".replace(",", ".")
    day = lambda iso: iso if en else release.br(iso)
    icon = lambda name, cls="", size=40: f'<img class="ico {cls}" src="{ART}{name}" alt="" width="{size}" height="{size}" loading="lazy" decoding="async">'
    review = release.guide("conquerors")

    def ring(size):
        r = size / 2 - 4
        return f'<svg class="ring" width="{size}" height="{size}" viewBox="0 0 {size} {size}" aria-hidden="true"><circle cx="{size/2}" cy="{size/2}" r="{r}" class="rt"/><circle cx="{size/2}" cy="{size/2}" r="{r}" class="rv" stroke-dasharray="0 {2*math.pi*r:.1f}" transform="rotate(-90 {size/2} {size/2})"/></svg>'

    def check(key, title, note="", art=""):
        small = f"<small>{note}</small>" if note else ""
        return f'<label class="chk cq-check"><input type="checkbox" data-check="{escape(key)}"><span class="gem" aria-hidden="true"></span>{art}<span class="lbl"><b>{title}</b>{small}</span></label>'

    def price(name):
        p = D["prices"]
        v = p["divine"].get(name)
        if v is None: return L("sem preço", "no price")
        dec = lambda x: (f"{x:.1f}" if x < 10 else f"{x:.0f}").replace(".", "." if en else ",")
        return f"≈ {dec(v)} Divine" if v >= 1 else f"≈ {dec(max(.1, v * p['exalted']))} Exalted"

    # ---------- desafios
    def checklist(c):
        area = lambda act, place, level: f'{L("Ato", "Act")} {act} · {escape(place)} · {L("nível", "level")} {level}'
        if c["id"] == "general":
            return [check(f"general:{a}", escape(a), f'{L("Ato", "Act")} {act} · {L("nível da área", "area level")} {lv}') for act, a, lv, goal in T.BATTLES if goal]
        if c["id"] == "collector":
            return [check(f"collector:{who}", escape(who), f'{area(act, a, lv)}<br><em>{t(BONUS[src] if isinstance(src, str) else src)}</em>') for act, a, lv, who, src in T.LANDMARKS]
        if c["id"] == "forgemaster":
            cheap = sorted(T.MATERIALS, key=lambda m: D["prices"]["divine"].get(m[0], 99))
            return [check(f"forgemaster:{n}", escape(n), price(n), icon(MATERIAL[n]["art"], "ingredient", 28)) for n, _, _ in cheap]
        return [check(f"{c['id']}:{i}", t(item)) for i, item in enumerate(c["items"])]

    def tool(c):
        if "number" in c:
            return (f'<div class="cq-number"><label for="level">{t(c["number"])}</label><div><button class="btn sm" type="button" data-step="-1" aria-label="{L("Diminuir", "Decrease")}">−</button>'
                    f'<input id="level" type="number" inputmode="numeric" min="0" max="{c["max"]}" value="0" data-number><button class="btn sm" type="button" data-step="1" aria-label="{L("Aumentar", "Increase")}">+</button><b>/ {c["goal"]}</b></div></div>')
        if c["id"] == "commander":
            total = lambda f: sum(b["cost"] for b in D["buildings"] if b["faction"] == f)
            rows = "".join(f'<li>{icon(v["icon"], "", 34)}<span><b>{f}</b><small>{num(total(f))} {L("no total", "in total")}</small></span></li>' for f, v in sorted(T.FACTIONS.items(), key=lambda kv: total(kv[0])))
            return f'<ul class="cq-totals">{rows}</ul><p class="note">{L("A contagem usa a facção escolhida na lista de construções.", "The count uses the faction chosen in the building list.")}</p><a class="btn" href="#stronghold">{L("Marcar construções", "Tick buildings")} <span aria-hidden="true">↓</span></a>'
        extra = ""
        if c["id"] == "forgemaster":
            best = sorted(D["prices"]["divine"].values())[:c["goal"]]
            extra = f'<p class="note">{L("Do mais barato ao mais caro. Os 12 mais baratos somam cerca de", "From cheapest to most expensive. The 12 cheapest add up to about")} {f"{sum(best):.1f}".replace(".", "." if en else ",")} Divine. {L("Preços do poe.ninja em", "poe.ninja prices on")} {day(D["prices"]["date"])}.</p>'
        return f'<div class="cq-checks">{"".join(checklist(c))}</div>{extra}'

    def goal(c):
        return c.get("goal") or {"general": 5, "collector": len(T.LANDMARKS), "commander": 23}.get(c["id"]) or len(c["items"])

    def challenge(i, c):
        return f'''<section class="ch frame" id="{c['id']}" data-goal="{goal(c)}" aria-labelledby="t-{c['id']}"><div class="ch-art" style="--art:url('{ART}{c['art']}')"><span class="num" aria-hidden="true">{i:02d}</span></div>
<header class="ch-head">{icon(c['icon'], 'sigil', 64)}<div class="ch-title"><h2 id="t-{c['id']}">{c['name']}</h2><p class="req"><span>{L('Objetivo', 'Objective')}:</span> {t(c['title'])}</p><p class="reqpt">{t(c['desc'])}</p><div class="chips"><span class="chip">{t(c['phase'])}</span><span class="chip ok done">✓ {L('Concluída', 'Completed')}</span></div></div><div class="ch-prog">{ring(76)}<strong>0/{goal(c)}</strong></div></header>
<div class="ch-body"><div class="col steps"><h3>{L('Como fazer', 'How to complete')}</h3><ol>{''.join(f'<li>{t(s)}</li>' for s in c['steps'])}</ol><h3 class="t2">{L('Dica', 'Tip')}</h3><ul class="tips">{''.join(f'<li>{t(s)}</li>' for s in c['tips'])}</ul></div>
<div class="col tool"><h3>{L('Acompanhe aqui', 'Track it here')}</h3>{tool(c)}</div></div></section>'''

    # ---------- como a liga funciona
    def battles():
        acts = []
        for act in range(1, 6):
            rows = "".join(f'<li{" class=goal" if g else ""}><b>{escape(a)}</b><small>{L("nível", "level")} {lv}{" · The General" if g else ""}</small></li>' for n, a, lv, g in T.BATTLES if n == act)
            acts.append(f'<div class="cq-act"><h4>{L("Ato", "Act")} {act}</h4><ul>{rows}</ul></div>')
        return "".join(acts)

    def building_text(b):
        """Uma linha por construção, escrita a partir dos campos: o texto original em inglês traz também uma frase de ambientação."""
        w, troop = b["what"], re.sub(r" \+\d+$", "", b["troop"])
        plus = re.search(r"\+(\d+)$", b["troop"])
        plus = f" (+{plus[1]})" if plus else ""
        if "Trading Post" in b["name"]:
            pct = {"I": 10, "II": 10, "III": 10, "IV": 20, "V": 20}[b["name"].split()[-1]]
            return L(f"Todas as tropas são produzidas {pct}% mais rápido", f"All troops are produced {pct}% faster")
        if "Ritual Site" in b["name"]:
            pct = {"I": 10, "II": 15, "III": 25}[b["name"].split()[-1]]
            return L(f"Cultist Archer e Cultist Witch: {pct}% mais produção", f"Cultist Archer and Cultist Witch: {pct}% more production")
        if b["name"] == "Red Guard Barracks II": return L("Faridun Heavy Infantry custa 50% menos Gold", "Faridun Heavy Infantry costs 50% less Gold")
        if b["name"] == "Jade Carver": return L("Melhorar tropas custa 40% menos Jade", "Upgrading troops costs 40% less Jade")
        if b["name"] == "Jade Quarry I": return L("Começa a gerar Jade", "Starts generating Jade")
        if "Jade Quarry" in b["name"]: return L("Gera mais Jade", "Generates more Jade")
        if b["name"] == "Spearfighter Garrison II": return L("Produz mais Faridun Spearwoman", "Produces more Faridun Spearwomen")
        if b["name"] == "Pā Bulwark III": return L("Produz mais Ancestral Warrior, Karui Warrior e Ancestral Hornbearer", "Produces more Ancestral Warriors, Karui Warriors and Ancestral Hornbearers")
        if "Allows the recruitment" in w: return L(f"Libera {troop}{plus}", f"Unlocks {troop}{plus}")
        if "Increases the production" in w: return L(f"Produz mais {troop}{plus}", f"Produces more {troop}{plus}")
        if re.search(r"trained into|imbued with Jade|Allows Druids", w): return L(f"Melhora uma tropa para {troop}", f"Upgrades a troop into {troop}")
        raise ValueError(f"construção sem texto: {b['name']}: {w}")

    def stronghold():
        tabs = "".join(f'<button type="button" class="btn" data-faction-tab="{f}" aria-pressed="false">{icon(v["icon"], "", 28)}{f}</button>' for f, v in T.FACTIONS.items())
        panels = ""
        for f in T.FACTIONS:
            rows = sorted((b for b in D["buildings"] if b["faction"] == f), key=lambda b: b["cost"])
            panels += f'<div class="cq-checks cq-build" data-faction-panel="{f}">' + "".join(check(f"build:{f}:{b['name']}", escape(b["name"]), f'{building_text(b)} · {L("custo", "cost")} {num(b["cost"])}') for b in rows) + "</div>"
        return f'<div class="cq-tabs" role="group" aria-label="{L("Facção", "Faction")}">{tabs}</div>{panels}'

    def factions():
        return "".join(f'<article class="mech frame cq-faction">{icon(v["icon"], "big", 72)}<div><h3>{f}</h3><p class="town">{t(v["town"])}</p><p>{t(v["style"])}</p><p><b>{L("Para quem", "For")}:</b> {t(v["pick"])}</p></div></article>' for f, v in T.FACTIONS.items())

    def troops():
        def effect(e):
            m = re.match(r"Deals 100% more Damage to Troops Vulnerable to (\w+)", e)
            return (f"{m[1]} damage" if m else e) if en else T.EFFECTS[e]
        group = {"None": L("Neutra", "Neutral")}
        def row(x):
            cost = " · ".join(filter(None, [f'Atlas {x["atlas"]}' if x["atlas"] else "", f'{L("Fortaleza", "Stronghold")} {x["bastion"]}' if x["bastion"] else ""])) or "—"
            return (f'<tr data-faction="{x["faction"]}" data-tags="{" ".join(x["tags"])}"><th scope="row">{icon(x["art"], "", 40)}<span>{escape(x["name"])}<small>{group.get(x["faction"], x["faction"])} · {" · ".join(x["tags"])}</small></span></th>'
                    f'<td data-l="Power">{x["power"]}</td><td data-l="{L("Vida", "Life")}">{num(x["life"])}</td><td data-l="{L("Dano", "Damage")}">{x["damage"]}</td><td data-l="Gold">{cost}</td><td data-l="{L("Efeito", "Effect")}">{"; ".join(escape(effect(e)) for e in x["effects"]) or "—"}</td></tr>')
        opts = lambda rows: "".join(f'<option value="{v}">{n}</option>' for v, n in rows)
        order = {f: i for i, f in enumerate(["Ezomyte", "Maraketh", "Karui", "None", "Sanguar"])}
        rows = sorted(D["troops"], key=lambda x: (order[x["faction"]], x["power"]))
        return f'''<div class="cq-filter"><label>{L('Facção', 'Faction')}<select data-troops>{opts([("", L("Todas", "All")), ("Ezomyte", "Ezomyte"), ("Maraketh", "Maraketh"), ("Karui", "Karui"), ("None", group["None"]), ("Sanguar", "Sanguar")])}</select></label>
<label>{L('Tipo', 'Type')}<select data-troops>{opts([("", L("Todos", "All"))] + [(k, k) for k in ("Melee", "Ranged", "Human", "Beast", "Undead", "Gargantuan", "Lightweight")])}</select></label><output id="troopCount" aria-live="polite"></output></div>
<div class="cq-scroll" tabindex="0" role="region" aria-label="{L('Tabela de tropas', 'Troop table')}"><table class="troops"><thead><tr><th scope="col">{L('Tropa', 'Troop')}</th><th scope="col">Power</th><th scope="col">{L('Vida', 'Life')}</th><th scope="col">{L('Dano', 'Damage')}</th><th scope="col">Gold</th><th scope="col">{L('Efeito', 'Effect')}</th></tr></thead><tbody>{''.join(map(row, rows))}</tbody></table></div>'''

    def materials():
        rows = "".join(f'<li>{icon(MATERIAL[n]["art"], "", 40)}<span><b>{escape(n)}</b><small>{t(T.FORGE_SLOT[slot])}</small><small>{t(T.FORGE_TIER[tier])}</small></span><em>{price(n)}</em></li>' for n, slot, tier in T.MATERIALS)
        return f'<ul class="cq-mats">{rows}</ul>'

    cards = lambda rows: '<ol class="cq-cards">' + "".join(f'<li class="frame"><h3>{escape(e_t if en else p_t)}</h3><p>{escape(e_b if en else p_b)}</p></li>' for p_t, e_t, p_b, e_b in rows) + "</ol>"
    rewards = {2: ("reward-boots.webp", L("Botas", "Boots")), 4: ("reward-gloves.webp", L("Luvas", "Gloves")), 6: ("reward-body.webp", L("Armadura", "Body Armour")), 8: ("reward-helmet.webp", L("Elmo", "Helmet"))}
    track = "".join(f'<li{" class=big" if k in rewards else ""}><span class="step"><i>{k}</i></span>' + (f'<figure>{icon(rewards[k][0], "", 70)}<figcaption><b>Lordsworn</b><small>{rewards[k][1]}</small></figcaption></figure>' if k in rewards else '<span class="piece" aria-hidden="true">✦</span>') + "</li>" for k in range(1, 9))
    section = lambda id_, title, lead, body: f'<section class="mechs cq-section" id="{id_}"><h2>{title}</h2><p class="lead2">{lead}</p>{body}</section>'
    title = review["league"] + " · " + L("Guia das Challenges", "Challenge Guide")
    desc = L("As oito challenges de Conquerors of Wraeclast em Path of Exile 2 explicadas, com facções, fortalezas, tropas, materiais de reforja e progresso salvo.",
             "The eight Conquerors of Wraeclast challenges in Path of Exile 2 explained, with factions, strongholds, troops, reforging materials and saved progress.")
    css = lambda f: f'<link rel="stylesheet" href="../shared/{f}?v={asset_version(f)}">'
    sibling = "en.html" if en else ""

    return f'''<!doctype html>
<html lang="{'en' if en else 'pt-BR'}" data-page="conquerors"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title><meta name="description" content="{desc}"><meta name="theme-color" content="#0a0606">
<link rel="icon" href="{ART}banner-ezomyte.webp">
<link rel="alternate" hreflang="pt-BR" href="index.html"><link rel="alternate" hreflang="en" href="en.html">
{css('fonts.css')}{css('rites.css')}{css('conquerors.css')}{css('loader.css')}<script src="../shared/loader.js?v={asset_version('loader.js')}"></script>
</head><body><a class="skip" href="#challenges">{L('Ir para: Challenges', 'Jump to: Challenges')}</a>
<div class="void" aria-hidden="true"><div class="totem-bg"></div><div class="fog f1"></div><div class="fog f2"></div><canvas id="embers"></canvas><div class="vignette"></div></div>
<header class="top"><a class="homelink" href="../{'en.html' if en else ''}">← Builds</a><a class="sibling" href="../aldur/{sibling}">✦ Runes of Aldur</a><nav class="lang" aria-label="Idioma / Language"><a href="index.html"{'' if en else ' aria-current="page"'}>PT</a><a href="en.html"{' aria-current="page"' if en else ''}>EN</a></nav></header>
<main id="app">
<section class="hero" id="top"><div class="hero-copy"><p class="kicker"><span class="dia"></span>Path of Exile 2 · {review['patch']} · {L('Liga atual', 'Current league') if review['league'] == release.current()['league'] else L('Liga anterior', 'Previous league')}</p>
<h1><span class="h1a">CONQUERORS</span><span class="h1b">OF WRAECLAST</span></h1><p class="sub">{L('O grimório das 8 challenges', 'The grimoire of 8 challenges')}</p>
<p class="lead">{L('Monte um exército com o Varric, tome castelos e reforje seu equipamento. Cada objetivo explicado, com os números das tropas e o seu progresso salvo neste navegador.', 'Build an army with Varric, take castles and reforge your gear. Every objective explained, with the troop numbers and your progress saved in this browser.')}</p>
<div class="cta"><a class="btn primary" href="#general">{L('Começar pela campanha', 'Start with the campaign')} <span aria-hidden="true">→</span></a><a class="btn" href="#how">{L('Como a liga funciona', 'How the league works')}</a></div>
<p class="ends">{L('Revisado em', 'Reviewed on')} {day(review['date'])} · {L('dados do PoE2DB de', 'PoE2DB data from')} {day(D['fetched'])}</p></div>
<div class="hero-sigil" aria-hidden="true"><svg class="circle c1" viewBox="0 0 400 400"><circle cx="200" cy="200" r="190"/><circle cx="200" cy="200" r="160"/><g>{''.join(f'<line x1="200" y1="14" x2="200" y2="{30 if i % 3 else 42}" transform="rotate({i * 15} 200 200)"/>' for i in range(24))}</g></svg><img class="totem" src="../shared/art/sq-asc.webp" alt="" decoding="async"><div class="count">{ring(132)}<b>0<small>/8</small></b><span>{L('challenges concluídas', 'challenges completed')}</span></div></div></section>
<section class="rewards frame" id="rewards"><h2>{L('Recompensas da liga', 'League rewards')}</h2><ol class="track">{track}</ol><p class="note">{L('O conjunto Lordsworn só pode ser obtido nesta liga. Cada challenge também dá uma peça do totem do Hideout.', 'The Lordsworn set can only be obtained in this league. Every challenge also gives a piece of the Hideout totem.')}</p></section>
<section class="order frame"><h2>{L('Ordem recomendada', 'Recommended order')}</h2><ol>{''.join(f'<li>{t(x)}</li>' for x in T.ORDER)}</ol></section>
<nav class="chnav" id="challenges" aria-label="Challenges"><div class="chnav-in">{''.join(f'<a href="#{c["id"]}">{ring(30)}<span>{c["name"].replace("The ", "")}</span></a>' for c in T.CHALLENGES)}</div></nav>
<div class="chlist">{''.join(challenge(i, c) for i, c in enumerate(T.CHALLENGES, 1))}</div>
{section('stronghold', L('Fortaleza: as 23 construções', 'Stronghold: the 23 buildings'), L('Escolha a facção e marque o que já construiu. A lista vai da mais barata para a mais cara.', 'Choose the faction and tick what you have built. The list goes from cheapest to most expensive.'), stronghold())}
{section('how', L('Como a liga funciona', 'How the league works'), L('Na campanha, toda batalha segue estes quatro passos.', 'In the campaign every battle follows these four steps.'), cards(T.LOOP))}
{section('battles', L('As 22 batalhas da campanha', 'The 22 campaign battles'), L('Em ordem de nível da área. As destacadas contam para o The General.', 'In area level order. The highlighted ones count for The General.'), f'<div class="cq-acts">{battles()}</div>')}
{section('factions', L('Qual facção escolher', 'Which faction to choose'), t(T.FACTION_NOTE), f'<div class="mgrid cq-factions">{factions()}</div>')}
{section('troops', L('Tropas e vantagens', 'Troops and advantages'), L('Power mede quanto a tropa pesa no exército. Tropas sem preço no Atlas vêm de melhorias da fortaleza ou de batalhas da campanha.', 'Power measures how much the troop weighs in the army. Troops with no Atlas price come from stronghold upgrades or campaign battles.'), '<dl class="cq-terms">' + ''.join(f'<div><dt>{escape(k)}</dt><dd>{L(p, e)}</dd></div>' for k, p, e in T.TERMS) + '</dl>' + troops())}
{section('forge', L('Reforja: trocar um mod e travar o novo', 'Reforging: replace a mod and lock the new one'), L('A Reforging Bench chega no Ato 1, com a quest Forged in Blood.', 'The Reforging Bench arrives in Act 1 with the quest Forged in Blood.'), cards(T.FORGE) + materials() + f'<p class="note">{L("Preços: poe.ninja, liga", "Prices: poe.ninja, league")} {D["prices"]["league"]}, {day(D["prices"]["date"])}. {L("São referências, não ofertas garantidas.", "They are references, not guaranteed listings.")}</p>')}
{section('endgame', L('Endgame da liga', 'League endgame'), L('O que abre depois que você chega ao Atlas.', 'What opens once you reach the Atlas.'), cards(T.ENDGAME))}
{section('unknown', L('O que ainda não foi confirmado', 'What is not confirmed yet'), L('Não encontramos fonte segura para estes pontos.', 'We found no reliable source for these points.'), '<ul class="tips">' + ''.join(f'<li>{t(x)}</li>' for x in T.UNKNOWN) + '</ul>')}
<footer class="foot"><h2>{L('Fontes', 'Sources')}</h2><ul>{''.join(f'<li><a href="{u}" target="_blank" rel="noopener noreferrer">{escape(n)} ↗</a></li>' for n, u in T.SOURCES)}</ul><p>{L('Projeto de fã. Arte e ícones © Grinding Gear Games.', 'Fan project. Art and icons © Grinding Gear Games.')}</p><button type="button" class="btn sm ghost" id="reset">{L('Zerar progresso', 'Reset progress')}</button></footer>
</main><script src="../shared/conquerors.js?v={asset_version('conquerors.js')}" defer></script></body></html>
'''


def main():
    OUT.mkdir(exist_ok=True)
    for lang, file in (("pt", "index.html"), ("en", "en.html")): (OUT / file).write_text(build(lang), encoding="utf-8", newline="\n")
    harden.run()
    print("conquerors ok")


if __name__ == "__main__": main()
