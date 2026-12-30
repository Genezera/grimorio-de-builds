# -*- coding: utf-8 -*-
# Opções por slot com nível mínimo, custo e nota de encaixe na build (executado dentro de bdata.py: usa L e common.ECO).
# Nível = requisito do item sem runas (poe.ninja / RePoE); preço = poe.ninja (Divines); mods = poe.ninja. A nota (s) é o nosso julgamento de encaixe para upar com a Radiance
# (dano de fogo, elemental, Ignite Magnitude, Light Radius, movimento e atributos), não um número do jogo. As peças da autora têm as notas mais altas.
# Custo: free < 0,05 Div · cheap < 1 · value < 30 · lux. Rares não têm preço nos dados: a faixa deles é estimativa.
import common as _c, glob as _g, json as _j, os as _os

_REQ = {}
for _f in _g.glob(_os.path.join(_os.path.dirname(_c.__file__), "..", "dl", "eco_Unique*.json")):
    for _l in _j.load(open(_f, encoding="utf-8"))["lines"]:
        if _l.get("levelRequired") not in (None, ""):
            _REQ.setdefault(_l["name"], set()).add(int(_l["levelRequired"]))
_REQ["Foxshade"] = {4}                       # base Quilted Vest: nível 4 e 10 de Destreza (RePoE); o poe.ninja não mostra requisito
_REQ["Dusk Vigil"] = {16}                   # o poe.ninja diz 52, mas o item não pede nível (PoE2DB: Requires Level 1; base Ashen Staff no RePoE). 16 é quando ele passa a servir: antes disso as skills são de adaga
_REQ["The Searing Touch"] = {16}            # o campo levelRequired do poe.ninja diz 78; o requisito do item no próprio poe.ninja (16-30), no PoE2DB e na base Pyrophyte Staff (RePoE) é 16


def O(n, kind, lv, s, why, cost=None, tip=None):
    """n = nome (unique) ou descrição (rare); kind 'u'|'r'; lv = nível mínimo; s = nota de encaixe 0-100; why = (pt, en)."""
    price = None
    if kind == "u":
        assert n in _c.ECO, n
        price = _c.ECO[n].get("price")
        lv = max(1, min(_REQ[n])) if n in _REQ else lv
        cost = cost or ("free" if price is not None and price < .05 else "cheap" if price is not None and price < 1 else "value" if price is not None and price < 30 else "lux")
    return dict(n=n, k=kind, lv=lv, c=cost or "free", s=s, p=round(price, 3) if price is not None else None, w=L(*why), tip=tip)


GEAR_OPTS = {
 "weapon": [
  O(L("Duas adagas brancas do vendor", "Two white daggers from the vendor"), "r", 1, 30, ("Viper Strike, Ethereal Knives e Shroud só funcionam com adaga. Duas brancas bastam para começar se as Winter's Bite ainda não chegaram.", "Viper Strike, Ethereal Knives and Shroud only work with daggers. Two white ones are enough to start if your Winter's Bites aren't here yet.")),
  O("Winter's Bite", "u", 1, 92, ("Compre duas. 8–10 a 15–18 de dano de frio cada, Freeze garantido no primeiro golpe em cada inimigo e cinco Impales por hit em quem está congelado.", "Buy two. 8–10 to 15–18 cold damage each, a guaranteed Freeze on the first blow against each enemy and five Impales per hit on anything Frozen.")),
  O("The Searing Touch", "u", 16, 95, ("Cajado: 100% de Ignite Magnitude, 100% de Flammability Magnitude, Ignites que se espalham em 1,5 m e 51–62% mais dano de fogo de Spell para a Ember Fusillade. Pede 31 de Int.", "Staff: 100% Ignite Magnitude, 100% Flammability Magnitude, Ignites that spread within 1.5 m and 51–62% more Spell Fire Damage for Ember Fusillade. Needs 31 Int.")),
  O(L("Staff rare com dano ganho como fogo extra", "Rare staff with damage gained as extra fire"), "r", 16, 62, ("Só se você não quer uniques: o mod Gain % of Damage as Extra Fire vale para a Radiance; Spell Damage não vale.", "Only if you don't want uniques: the Gain % of Damage as Extra Fire modifier works for Radiance; Spell Damage doesn't."), cost="cheap"),
  O("Dusk Vigil", "u", 16, 70, ("30–50% do dano ganho como fogo extra (vale para a Radiance). Perde os 100% de Ignite Magnitude da The Searing Touch: só vale se você não tiver a outra. O item não pede nível nem atributo, então também salva quem chegou ao 16 sem Inteligência. Opção nossa.", "30–50% of damage gained as extra fire (works for Radiance). It loses The Searing Touch's 100% Ignite Magnitude: only worth it if you don't have the other. The item asks for no level or attribute, so it also saves you if you reach 16 without the Intelligence. Our option.")),
  O("Collapsing Horizon", "u", 61, 97, ("Quarterstaff: 100% de dano elemental e +2–4 níveis nas skills elementais. Pede 84 de Dex e 34 de Int. A runa de fogo nela só ajuda ataques: não gaste.", "Quarterstaff: 100% Elemental Damage and +2–4 levels to Elemental Skills. Needs 84 Dex and 34 Int. A fire rune on it only helps attacks: don't spend one.")),
 ],
 "helmet": [
  O(L("Capacete branco com vida", "White helmet with life"), "r", 1, 25, ("Só para os quatro primeiros níveis.", "Only for the first four levels.")),
  O("Greymake", "u", 5, 90, ("+30–50 em Força, Destreza e Inteligência, menos 1 por nível seu. Tem 4 sockets: quatro Lesser Body Rune dão 120 de vida. É ele que paga os atributos do Ato 1.", "+30–50 Strength, Dexterity and Intelligence, minus 1 per level you have. It has 4 sockets: four Lesser Body Runes give 120 life. It pays for Act 1's attributes.")),
  O("Goldrim", "u", 10, 55, ("+25–35% de todas as resistências elementais. Pede 17 de Dex. Reserva barata se você não comprou o Greymake.", "+25–35% to all Elemental Resistances. Needs 17 Dex. A cheap stand-in if you didn't buy Greymake.")),
  O("Radiant Grief", "u", 16, 100, ("A build inteira. Dá a Radiance (o nível dela sobe com o seu), 30% de Light Radius, +30–50 de vida e 25–35% de resistência a fogo. Pede 25 de Dex. Compre sem corromper e com requisito de nível 16: a versão Runemastered pede 38.", "The whole build. It grants Radiance (its level rises with yours), 30% Light Radius, +30–50 life and 25–35% fire resistance. Needs 25 Dex. Buy one that's uncorrupted and asks for level 16: the Runemastered version needs 38.")),
 ],
 "body": [
  O(L("Body com vida e resistências", "Body armour with life and resistances"), "r", 1, 45, ("Vida e a resistência que faltar. Serve em qualquer nível.", "Life and whatever resistance you're missing. Fine at any level.")),
  O("Foxshade", "u", 1, 66, ("20% de movimento com a vida cheia, Evasion e +20–30 de Destreza. Pede 10 de Dex. Sem a Wanderer, é a opção barata que mais ajuda a correr.", "20% movement speed on full life, Evasion and +20–30 Dexterity. Needs 10 Dex. Without The Wanderer, it's the cheap option that helps you run the most.")),
  O("Coat of Red", "u", 1, 64, ("+80–100 de vida e 80–100% de Armour e Evasion, por quase nada. Boa se você está morrendo no Ato 1.", "+80–100 life and 80–100% Armour and Evasion for almost nothing. Good if you're dying in Act 1.")),
  O("Ashrend", "u", 11, 70, ("+40–60 de vida, 30–40% de resistência a fogo e você não pode ser Ignited. Pede 21 de Dex.", "+40–60 life, 30–40% fire resistance and you can't be Ignited. Needs 21 Dex.")),
  O("The Wanderer", "u", 1, 98, ("20% mais XP (menos 1% a cada 5 níveis) e a Wayfarer, que dá +5 de Armour e Evasion e +1% de resistências elementais por waypoint descoberto. É mais da metade do custo do conjunto: a primeira peça a cortar se o orçamento apertar, e a última a revender.", "20% increased XP (minus 1% per 5 levels) and Wayfarer, which grants +5 Armour and Evasion and +1% elemental resistances per waypoint discovered. It's more than half the set's cost: the first piece to cut on a tight budget, and the last one to resell.")),
 ],
 "gloves": [
  O(L("Luvas com vida e resistências", "Gloves with life and resistances"), "r", 1, 45, ("Vida e a resistência que faltar.", "Life and whatever resistance you're missing.")),
  O("Northpaw", "u", 1, 86, ("3–5 a 8–10 de dano físico nos ataques. As Winter's Bite não têm dano físico: esse dano é o que alimenta o Poison da Viper Strike.", "3–5 to 8–10 physical damage to attacks. Winter's Bite deals no physical damage: this is what feeds Viper Strike's Poison.")),
  O("Candlemaker", "u", 12, 94, ("30–50% de dano de fogo, Flammability dobrada e 20–40% de resistência a fogo; tira 10–20% de resistência a frio. Pede 17 de Int.", "30–50% increased Fire Damage, doubled Flammability and 20–40% fire resistance; takes 10–20% cold resistance away. Needs 17 Int.")),
 ],
 "boots": [
  O(L("Botas com movimento", "Boots with movement speed"), "r", 1, 45, ("Movimento primeiro: a build limpa andando. Depois vida.", "Movement first: the build clears by walking. Then life.")),
  O("Wanderlust", "u", 11, 64, ("20% de movimento e você ignora Slows. Pede 17 de Int.", "20% movement speed and you ignore Slows. Needs 17 Int.")),
  O("Briarpatch", "u", 11, 60, ("10–20% de movimento e +40–60 de vida. Pede 17 de Dex.", "10–20% movement speed and +40–60 life. Needs 17 Dex.")),
  O("Seven-League Step", "u", 1, 100, ("40% de movimento no nível 1. É a peça que mais encurta a campanha e a que mais guarda valor depois da Wanderer.", "40% movement speed at level 1. It shortens the campaign the most and, after The Wanderer, holds the most value.")),
 ],
 "amulet": [
  O(L("Amuleto rare com atributos e resistências", "Rare amulet with attributes and resistances"), "r", 1, 50, ("Inteligência e Destreza primeiro: são elas que travam a troca do 16.", "Intelligence and Dexterity first: they're what blocks the swap at 16.")),
  O("The Everlasting Gaze", "u", 1, 84, ("+40–60 de mana e 40–60% de regeneração de mana. Resolve a mana do Ato 1.", "+40–60 mana and 40–60% mana regeneration. It solves Act 1's mana.")),
  O("Igniferis", "u", 1, 78, ("25% de Light Radius, que na Radiant Grief vira área e Ignite Magnitude, e resistência a fogo. Melhor que a Gaze do 16 ao 23 se a mana já estiver boa. Opção nossa, não é da lista da autora.", "25% Light Radius, which Radiant Grief turns into area and Ignite Magnitude, and fire resistance. Better than the Gaze from 16 to 23 if your mana is already fine. Our option, not on the author's list.")),
  O("Astramentis", "u", 24, 96, ("+55–104 em todos os atributos. Acaba com qualquer problema de requisito até o fim. Unge com Flamekeeper.", "+55–104 to all attributes. It ends every requirement problem until the end. Anoint it with Flamekeeper.")),
  O("Beacon of Azis", "u", 30, 80, ("+40–45 de Spirit e 30% de Light Radius por quase nada. É a alternativa barata ao Astramentis se os nós de atributo da árvore já pagarem seus requisitos. Opção nossa.", "+40–45 Spirit and 30% Light Radius for almost nothing. The cheap alternative to Astramentis if your tree's attribute nodes already cover your requirements. Our option.")),
  O("Fireflower", "u", 52, 95, ("+1–3 níveis nas skills de fogo, inclusive na Radiance. Em troca, você toma 100 de dano de fogo a cada inimigo que incendeia e perde os atributos do Astramentis.", "+1–3 levels to Fire Skills, Radiance included. In return you take 100 fire damage for each enemy you Ignite and lose Astramentis's attributes.")),
 ],
 "rings": [
  O(L("Anel rare com atributos, vida e resistências", "Rare ring with attributes, life and resistances"), "r", 1, 45, ("Troque um dos anéis por um destes se faltar resistência no Ato 4 em diante.", "Swap one of the rings for this if you're short on resistance from Act 4 on.")),
  O("Blackheart", "u", 1, 86, ("Compre dois. 4–6 a 8–10 de dano de caos nos ataques: alimenta o Poison da Viper Strike. Um deles fica até o nível 20.", "Buy two. 4–6 to 8–10 chaos damage to attacks: it feeds Viper Strike's Poison. One of them stays until level 20.")),
  O("Cracklecreep", "u", 8, 90, ("20–30% de dano de fogo e regeneração de mana. Entra no 16 e fica até o fim.", "20–30% increased Fire Damage and mana regeneration. Comes in at 16 and stays until the end.")),
  O("Blackflame", "u", 20, 99, ("80–100% de Ignite Magnitude e o Ignite passa a ser dano de caos: a resistência a fogo do boss deixa de contar. O maior salto da campanha depois do 16.", "80–100% Ignite Magnitude and the Ignite becomes Chaos Damage: the boss's fire resistance stops mattering. The biggest jump of the campaign after 16.")),
  O("Gifts from Above", "u", 35, 76, ("20–30% de Light Radius: área e Ignite Magnitude ao mesmo tempo. Compare com a Cracklecreep. Opção nossa.", "20–30% Light Radius: area and Ignite Magnitude at once. Compare it with Cracklecreep. Our option.")),
 ],
 "belt": [
  O(L("Cinto rare com vida e resistências", "Rare belt with life and resistances"), "r", 1, 45, ("Vida e a resistência que faltar.", "Life and whatever resistance you're missing.")),
  O("Midnight Braid", "u", 1, 82, ("+10–15% de todas as resistências, +30–50 de mana e metade do dano sofrido volta como mana.", "+10–15% to all Elemental Resistances, +30–50 mana and half the damage you take comes back as mana.")),
  O("Byrnabas", "u", 14, 92, ("+40–60 de mana, resistência a raio ou a frio (existem as duas versões) e +1 no limite de Storm Skills, que é a terceira Orb of Storms da rotação.", "+40–60 mana, lightning or cold resistance (both versions exist) and +1 to the Limit of Storm Skills, which is the rotation's third Orb of Storms.")),
  O("Solerai's Radiance", "u", 45, 98, ("Dá a Blazing Glare, que cega quem te acerta. Ignite em inimigo cego causa dano 80–100% mais rápido. Também soma 10–20% de Light Radius e 30–50% de resistência a fogo.", "Grants Blazing Glare, which Blinds whoever hits you. Ignites on Blinded enemies deal damage 80–100% faster. It also adds 10–20% Light Radius and 30–50% fire resistance.")),
 ],
 "charms": [
  O("Silver Charm", "r", 10, 60, ("Ativa quando você sofre Slow. O slot vem do cinto (Midnight Braid, Byrnabas e Solerai's Radiance trazem 1 ou 2) e a quest do Medallion, no Ato 2, soma mais um. A autora não lista charms.", "Triggers when you're Slowed. The slot comes from your belt (Midnight Braid, Byrnabas and Solerai's Radiance have 1 or 2) and the Medallion quest in Act 2 adds one more. The author lists no charms.")),
  O("Dousing Charm", "r", 32, 62, ("Ativa quando você é Ignited. Útil contra os bosses de fogo da segunda metade.", "Triggers when you're Ignited. Useful against the second half's fire bosses.")),
 ],
 "flasks": [
  O("Lesser Life Flask", "r", 1, 40, ("Use a melhor base que cair; a build quase não gasta mana andando.", "Use the best base that drops; the build spends almost no mana while walking.")),
  O("Greater Life Flask", "r", 10, 46, ("Base de nível 10.", "Level 10 base.")),
  O("Grand Life Flask", "r", 16, 52, ("Base de nível 16.", "Level 16 base.")),
  O("Giant Life Flask", "r", 23, 58, ("Base de nível 23.", "Level 23 base.")),
  O("Colossal Life Flask", "r", 30, 64, ("Base de nível 30.", "Level 30 base.")),
  O("Transcendent Life Flask", "r", 50, 74, ("Base de nível 50. Do 52 em diante ela paga o dano que a Fireflower devolve em você.", "Level 50 base. From 52 on it pays for the damage Fireflower returns to you.")),
  O("Ultimate Life Flask", "r", 60, 84, ("Base de nível 60: a última antes dos mapas.", "Level 60 base: the last one before maps.")),
 ],
}
SLOT_OPTS = ["weapon", "helmet", "body", "gloves", "boots", "amulet", "rings", "belt", "charms", "flasks"]
