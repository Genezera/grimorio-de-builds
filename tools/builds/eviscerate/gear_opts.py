# -*- coding: utf-8 -*-
# Opções por slot com nível mínimo, custo e nota de encaixe na build (executado dentro de bdata.py: usa L e common.ECO).
# Nível = requisito da base do item (RePoE); preço e mods = poe.ninja. A nota (s) é o meu julgamento de encaixe para Eviscerate + Engage
# (dano físico da espada, + nível de Melee, Armour/Evasion, vida, movimento): não é um número do jogo. Barato = Grátis + Barato; Completo = todos.
# Custo: free < 0,05 Div · cheap < 1 · value < 30 · lux (ou item do autor sem preço).
import common as _c, glob as _g, json as _j, os as _os, re as _re

# nível exigido do unique = o que o poe.ninja mostra no item (levelRequired); o menor entre as variantes (Tense/Runeforged/Runemastered...). 0 vira 1.
_REQ = {}
for _f in _g.glob(_os.path.join(_os.path.dirname(_c.__file__), "..", "dl", "eco_Unique*.json")):
    for _l in _j.load(open(_f, encoding="utf-8"))["lines"]:
        if _l.get("levelRequired") not in (None, ""):
            _REQ.setdefault(_l["name"], set()).add(int(_l["levelRequired"]))
_LV = _re.compile(r"\s*\((?:[^()]*?, )?(?:nível|level) \d+\)|, (?:nível|level) \d+(?=\))")


def O(n, kind, lv, s, why, cost=None, tip=None):
    """n = nome (unique) ou descrição (rare); kind 'u'|'r'; lv = nível mínimo; s = nota de encaixe 0-100; why = (pt, en)."""
    price = None
    if kind == "u":
        e = _c.ECO.get(n) or {}
        price = e.get("price")
        if n in _REQ:
            lv = max(1, min(_REQ[n]))
            why = tuple(_re.sub(r"\s*\((?:([^()]*?), )?(?:nível|level) \d+\)", lambda m: f" ({m.group(1)})" if m.group(1) else "", w) for w in why)     # o nível já aparece no selo
        cost = cost or ("free" if price is not None and price < .05 else "cheap" if price is not None and price < 1 else "value" if price is not None and price < 30 else "lux")
    return dict(n=n, k=kind, lv=lv, c=cost or "free", s=s, p=round(price, 3) if price is not None else None, w=L(*why), tip=tip)


GEAR_OPTS = {
 "sword": [
  O("Corroded Longsword", "r", 1, 25, ("A espada de duas mãos do vendor no nível 1. Troque cedo.", "The vendor two-handed sword at level 1. Replace it early.")),
  O("Shiversting", "u", 5, 78, ("60–89% de dano físico, dano de frio adicionado e mana recuperada pelo golpe físico, por quase nada. Resolve a mana e o dano do Ato 1, e você não pode ser congelado. Não vem do autor: é a opção barata que achamos nos preços.", "60–89% physical damage, added cold damage and mana leeched from physical hits, for almost nothing. Solves Act 1's mana and damage, and you can't be Frozen. Not from the author: it's the cheap option we found in the prices.")),
  O(L("Rippled Longsword com 2 Lesser Iron Rune", "Rippled Longsword with 2 Lesser Iron Runes"), "r", 16, 62, ("A base do autor do Ato 1 em diante: qualquer rare com % de dano físico ou físico adicionado.", "The author's base from Act 1 on: any rare with % physical damage or added physical.")),
  O("Edge of Confluence", "u", 27, 80, ("80–117% de dano físico e 10–20% de velocidade de ataque, sem desvantagem. Leva você até o 45. Sugestão nossa, pelo preço.", "80–117% physical damage and 10–20% attack speed, with no drawback. Carries you to 45. Our suggestion, because of the price.")),
  O(L("Flourished Longsword rare", "Rare Flourished Longsword"), "r", 33, 76, ("Base do autor no Ato 3: % de dano físico, físico adicionado, velocidade.", "The author's Act 3 base: % physical damage, added physical, speed.")),
  O(L("Arming Longsword rare", "Rare Arming Longsword"), "r", 45, 80, ("Para a Eviscerate: o máximo de dano físico que você achar. + nível de Melee já aparece (+3 com ilvl 36).", "For Eviscerate: the most physical damage you can find. + Melee levels already show up (+3 at ilvl 36).")),
  O(L("Montante rare com 2 Greater Iron Rune", "Rare Montante with 2 Greater Iron Runes"), "r", 56, 83, ("Base do autor para o fim da campanha. A área maior de ataque ajuda a limpar.", "The author's base for the end of the campaign. The larger attack area helps clear.")),
  O("Sable Edge", "u", 65, 93, ("250–348% de dano físico, +2–3 níveis em todas as skills de Melee e leech que não some com a vida cheia. Pelos mods é a compra que mais combina com a Eviscerate nesta faixa de preço. Não está no guia do autor: é sugestão nossa.", "250–348% physical damage, +2–3 levels to all Melee skills and leech that isn't removed at full life. By its mods it's the best match for Eviscerate at this price. It isn't in the author's guide: it's our suggestion.")),
  O(L("Greatsword rare ilvl 82: % físico, físico adicionado e + níveis de Melee", "Rare ilvl 82 Greatsword: % physical, added physical and + Melee levels"), "r", 73, 97, ("A base do autor no endgame: a de maior dano máximo entre as espadas (81–190). Pede 114 de Força e 41 de Destreza antes do Giant's Blood. O autor também aceita Holy Longsword (75) e Khanda (77).", "The author's endgame base: the highest maximum damage of any sword (81–190). Needs 114 Strength and 41 Dexterity before Giant's Blood. The author also accepts Holy Longsword (75) and Khanda (77)."), cost="value"),
 ],
 "sword2": [
  O(L("Uma espada de duas mãos parecida com a principal", "A two-handed sword close to your main one"), "r", 65, 74, ("Só com o Giant's Blood. O autor avisa: vale quando as duas têm dano físico parecido. Se a segunda for fraca, use uma só.", "Only with Giant's Blood. The author's warning: it's worth it when both have similar physical damage. If the second one is weak, use just one.")),
  O("Sable Edge", "u", 65, 90, ("Uma segunda igual: mesmo dano nas duas mãos e mais +2–3 níveis de Melee. Sugestão nossa.", "A second copy: the same damage in both hands and another +2–3 Melee levels. Our suggestion.")),
  O(L("Segunda Greatsword rare com + níveis de Melee", "Second rare Greatsword with + Melee levels"), "r", 73, 97, ("O que o autor usa: duas Greatswords com dano físico e níveis parecidos.", "What the author uses: two Greatswords with similar physical damage and levels."), cost="value"),
 ],
 "set2": [
  O(L("A espada que você acabou de trocar", "The sword you just replaced"), "r", 22, 60, ("A Conduit of the Stormy Seas arremessa a arma do Set 2, e ela fica fora de uso. Por isso é uma segunda espada, com o melhor dano que sobrar.", "Conduit of the Stormy Seas throws the Set 2 weapon and it becomes unusable. That's why this is a second sword, with the best damage you have left over.")),
  O(L("Arced Blade com 2 Iron Rune", "Arced Blade with 2 Iron Runes"), "r", 27, 70, ("A do autor nos Atos 2 e 3 (até o 31, use Lesser Iron Rune). Depois da troca ela segura o Whispers of the Damned.", "The author's in Acts 2 and 3 (use Lesser Iron Runes until 31). After the swap it holds Whispers of the Damned.")),
  O(L("Arvil's Wheel (com a espada do Set 1 travada no Set 2)", "Arvil's Wheel (with the Set 1 sword locked into Set 2)"), "r", 65, 80, ("30–49% de duração de efeito de skill: a Sandblast usada no Set 2 dura mais. Cerca de 0,003 Divine. Com uma espada de duas mãos, só cabe com o Giant's Blood.", "30–49% skill effect duration: Sandblast cast on Set 2 lasts longer. Around 0.003 Divine. With a two-handed sword it only fits with Giant's Blood.")),
  O("Benevolence", "u", 54, 94, ("Espada de uma mão que dá a skill Tear Through Reality: um dash para pular de pack em pack. É a versão atual do autor. Com ela no Set 2, a Sandblast vai para o Set 1.", "One-handed sword that grants Tear Through Reality: a dash to jump from pack to pack. It's the author's current version. With it on Set 2, Sandblast goes to Set 1.")),
  O(L("Benevolence + Crest of Ardura", "Benevolence + Crest of Ardura"), "r", 54, 97, ("O escudo dá 30–49% de recuperação de cooldown: o dash e os Warcries voltam antes. A espada custa ~0,8 Divine e o escudo ~0,014.", "The shield gives 30–49% cooldown recovery: the dash and Warcries come back sooner. The sword costs ~0.8 Divine and the shield ~0.014."), cost="cheap"),
 ],
 "set3": [
  O("Greentusk", "u", 41, 99, ("Duas iguais, uma em cada mão. A da mão esquerda faz a Engage aplicar Parried; a da direita consome sem remover. É a única peça obrigatória da build. Dá para equipar no 10: compre as duas cedo e guarde.", "Two copies, one in each hand. The off-hand one makes Engage apply Parried; the main-hand one consumes it without removing it. It's the build's only mandatory piece. You can equip it at 10: buy both early and stash them.")),
  O(L("Uma Greentusk só, na off-hand", "A single Greentusk, in the off-hand"), "r", 41, 70, ("Funciona com uma, segundo o autor: a Engage aplica e depois consome. Rende menos cargas; compre a segunda assim que puder.", "It works with one, says the author: Engage applies and then consumes. You get fewer charges; buy the second as soon as you can.")),
 ],
 "helmet": [
  O(L("Capacete com vida", "Helmet with life"), "r", 1, 50, ("Vida e resistências. Suba a base com o nível: Brimmed Helm (5) → Guarded (11) → Visored (16) → Shielded (33).", "Life and resistances. Move the base up with your level: Brimmed Helm (5) → Guarded (11) → Visored (16) → Shielded (33).")),
  O("Wings of Caelyn", "u", 1, 66, ("+20–30 de Destreza e 1 de Rage por golpe corpo a corpo.", "+20–30 Dexterity and 1 Rage per melee hit.")),
  O("Ironride", "u", 16, 72, ("60–80% de Armour e Evasion, +30–50 de vida e mana e resistência a raio.", "60–80% Armour and Evasion, +30–50 life and mana and lightning resistance.")),
  O("Thrillsteel", "u", 27, 80, ("Onslaught o tempo todo: mais velocidade de ataque e de movimento. Pede 40 de Força.", "Onslaught all the time: more attack and movement speed. Needs 40 Strength.")),
  O("The Honoured Dead", "u", 45, 86, ("10% de movimento, 100–150% de Armour e Evasion, +115–155 de vida e resistência a caos, quase de graça. Sugestão nossa.", "10% movement, 100–150% Armour and Evasion, +115–155 life and chaos resistance, almost free. Our suggestion.")),
  O("Blood Price", "u", 51, 92, ("O do autor no Endgame: +180–219 de vida, Blood Magic (as skills passam a custar vida e a mana deixa de importar) e dano físico a partir desse custo. Barato já nos Mapas.", "The author's in Endgame: +180–219 life, Blood Magic (skills cost life and mana stops mattering) and physical damage from that cost. Already cheap in Maps.")),
  O(L("Capacete Str/Dex rare ilvl 65+ com vida e resistências", "Rare Str/Dex helmet ilvl 65+ with life and resistances"), "r", 65, 82, ("Cryptic Helm (70) ou Gladiatorial Helm (80): vida, Armour e Evasion, resistências. É o que o autor volta a usar quando o Atalui's Bloodletting dispensa o Blood Price.", "Cryptic Helm (70) or Gladiatorial Helm (80): life, Armour and Evasion, resistances. It's what the author goes back to once Atalui's Bloodletting replaces Blood Price."), cost="cheap"),
  O("Decree of Acuity", "u", 65, 88, ("O capacete do personagem atual do autor: 150–240% de Armour e Evasion e parte da Evasion vira Armour. Deixa você Blind, com o efeito invertido a seu favor.", "The helmet on the author's current character: 150–240% Armour and Evasion and part of Evasion becomes Armour. It makes you Blind, with the effect reversed in your favour.")),
 ],
 "body": [
  O("Coat of Red", "u", 1, 85, ("80–100% de Armour e Evasion e +80–100 de vida: a melhor defesa barata do começo. O preço: 25% de chance de sangrar quando atingido.", "80–100% Armour and Evasion and +80–100 life: the best cheap defence early on. The cost: 25% chance to bleed when hit.")),
  O(L("Body rare Str/Dex com vida e resistências", "Str/Dex rare body with life and resistances"), "r", 1, 60, ("Suba a base com o nível: Rogue (11) → Vagabond (16) → Scale Mail (37).", "Move the base up with your level: Rogue (11) → Vagabond (16) → Scale Mail (37).")),
  O("Pariah's Embrace", "u", 26, 86, ("+50 de Spirit, Armour e Evasion, +10–15 em todos os atributos. Com ela você liga o Wind Dancer antes das quests.", "+50 Spirit, Armour and Evasion, +10–15 to all attributes. With it you can run Wind Dancer before the quests.")),
  O("Belly of the Beast", "u", 33, 88, ("100–150% de Armour e Evasion, +100–150 de vida e o flask de vida cura na hora.", "100–150% Armour and Evasion, +100–150 life and life flasks heal instantly.")),
  O(L("Body rare Str/Dex ilvl 65+ (Dastard Armour)", "Rare Str/Dex body ilvl 65+ (Dastard Armour)"), "r", 65, 90, ("A opção de orçamento do autor: vida alta, Armour e Evasion, e Deflection ou Armour que vale contra dano elemental.", "The author's budget option: high life, Armour and Evasion, and Deflection or Armour that applies to elemental damage."), cost="cheap"),
  O("Morior Invictus", "u", 65, 97, ("Mais resistente, escolha do autor para conteúdo pesado: Armour, Evasion e Energy Shield, com bônus por socket preenchido. O autor usa vida, defesas globais, atributos e resistências por socket.", "Tankier, the author's pick for heavy content: Armour, Evasion and Energy Shield, with bonuses per filled socket. The author uses life, global defences, attributes and resistances per socket.")),
  O("The Fallen Formation", "u", 54, 93, ("+60 de Spirit. Mais rápida e com mais dano que a Morior Invictus, porém mais frágil. O autor só a usa com 39+ de Spirit no amuleto, para ligar Defiance Banner e War Banner.", "+60 Spirit. Faster and with more damage than Morior Invictus, but squishier. The author only uses it with 39+ Spirit on the amulet, to run Defiance Banner and War Banner.")),
 ],
 "gloves": [
  O(L("Luvas com vida ou dano adicionado", "Gloves with life or added damage"), "r", 1, 52, ("Dano físico adicionado a ataques, velocidade de ataque, vida.", "Added physical damage to attacks, attack speed, life.")),
  O("Jarngreipr", "u", 6, 82, ("Dano físico adicionado, 4–8% de velocidade de ataque, +30–50 de vida, e a Força serve para os outros atributos de armas e skills Melee.", "Added physical damage, 4–8% attack speed, +30–50 life, and Strength satisfies the other attribute requirements of Melee weapons and skills.")),
  O("Lochtonial Caress", "u", 16, 78, ("10–15% de velocidade de skill e +40–60 de vida.", "10–15% skill speed and +40–60 life.")),
  O("Deathblow", "u", 33, 84, ("100–150% de Armour e Evasion, velocidade de ataque, vida e mana por morte e Culling Strike.", "100–150% Armour and Evasion, attack speed, life and mana per kill and Culling Strike.")),
  O(L("Luvas Str/Dex rare com +1 ou +2 níveis de Melee", "Rare Str/Dex gloves with +1 or +2 Melee levels"), "r", 41, 93, ("O mod que o autor mais quer aqui: a Eviscerate cresce muito com nível. +2 existe a partir do ilvl 41.", "The mod the author wants most here: Eviscerate scales a lot with levels. +2 exists from ilvl 41."), cost="cheap"),
  O(L("Massive Mitts rare ilvl 80+: +2 Melee, vida, resistências", "Rare Massive Mitts ilvl 80+: +2 Melee, life, resistances"), "r", 80, 97, ("As luvas do autor no endgame. A base é só de Armour (101 de Força), e o notable Leather Bound Gauntlets transforma essa Armour em Evasion também.", "The author's endgame gloves. The base is Armour only (101 Strength), and the Leather Bound Gauntlets notable turns that Armour into Evasion as well."), cost="value"),
 ],
 "boots": [
  O(L("Botas com movimento", "Boots with movement"), "r", 1, 58, ("Velocidade de movimento é o mod mais importante das botas (o autor repete isso em todas as fases). O filtro dele para o vendor está na aba Eviscerate & Cargas.", "Movement speed is the most important boot mod (the author repeats it in every stage). His vendor filter is on the Eviscerate & Charges tab.")),
  O("The Knight-errant", "u", 6, 68, ("10% de movimento e 60–99% de Armour e Evasion.", "10% movement and 60–99% Armour and Evasion.")),
  O("Briarpatch", "u", 11, 72, ("10–20% de movimento e +40–60 de vida.", "10–20% movement and +40–60 life.")),
  O("Birth of Fury", "u", 33, 80, ("20% de movimento, +40–60 de vida e resistência a fogo. Pede 45 de Força.", "20% movement, +40–60 life and fire resistance. Needs 45 Strength.")),
  O("Darkray Vectors", "u", 41, 76, ("+1 no máximo de Frenzy Charges: três golpes a mais por Eviscerate com a barra cheia. Em troca, só 5% de movimento por carga, e você gasta as cargas o tempo todo. Sugestão nossa para testar em boss, não vem do autor.", "+1 maximum Frenzy Charge: three more Strikes per Eviscerate with a full bar. In exchange, only 5% movement per charge, and you spend charges all the time. Our suggestion to try on bosses, not from the author.")),
  O(L("Botas Str/Dex rare com 25–30% de movimento e vida", "Rare Str/Dex boots with 25–30% movement and life"), "r", 46, 85, ("25% aparece no ilvl 46, 30% no 65 e 35% no 82.", "25% appears at ilvl 46, 30% at 65 and 35% at 82."), cost="cheap"),
  O(L("Blacksteel Sabatons rare ilvl 82: 35% de movimento", "Rare Blacksteel Sabatons ilvl 82: 35% movement"), "r", 80, 96, ("As botas do autor no endgame, com vida e resistências.", "The author's endgame boots, with life and resistances."), cost="value"),
 ],
 "amulet": [
  O(L("Amuleto com vida e atributos", "Amulet with life and attributes"), "r", 1, 52, ("Destreza é o atributo que costuma faltar no começo: Jade Amulet.", "Dexterity is usually the attribute you lack early on: Jade Amulet.")),
  O("Surefooted Sigil", "u", 8, 68, ("+40–60 de vida, Destreza e um rolamento 1 metro mais longo.", "+40–60 life, Dexterity and a dodge roll 1 metre longer.")),
  O("Idol of Uldurn", "u", 24, 76, ("+60–80 de vida, Destreza e 10–15% de Spirit, por quase nada.", "+60–80 life, Dexterity and 10–15% Spirit, for almost nothing.")),
  O(L("Amuleto rare com +2 níveis de Melee e vida", "Rare amulet with +2 Melee levels and life"), "r", 41, 92, ("+2 existe a partir do ilvl 41. Anoint barato do autor: Honed Blade.", "+2 exists from ilvl 41. The author's cheap anoint: Honed Blade."), cost="cheap"),
  O("Defiance of Destiny", "u", 56, 80, ("Recupera 20–29% da vida que falta antes de cada golpe que você leva. Opção defensiva, sugestão nossa.", "Recovers 20–29% of missing life before each hit you take. A defensive option, our suggestion.")),
  O(L("Amuleto rare ilvl 75+: +3 Melee, vida e Spirit, com Fervour", "Rare amulet ilvl 75+: +3 Melee, life and Spirit, with Fervour"), "r", 75, 98, ("O do autor. Fervour no anoint: +1 no máximo de Frenzy Charges.", "The author's. Fervour as the anoint: +1 maximum Frenzy Charge."), cost="value"),
 ],
 "rings": [
  O(L("Anéis com dano físico adicionado ou resistência", "Rings with added physical damage or resistance"), "r", 1, 58, ("Iron Ring no começo; Ruby (8), Topaz (16) e Amethyst (20) para fechar resistências.", "Iron Ring at the start; Ruby (8), Topaz (16) and Amethyst (20) to close resistances.")),
  O("Blackheart", "u", 1, 76, ("Dano de caos adicionado aos ataques, regeneração e 25% de chance de Intimidate. Dois por menos de 0,03 Divine.", "Added chaos damage to attacks, regeneration and 25% chance to Intimidate. Two for under 0.03 Divine.")),
  O(L("Anéis rare: físico adicionado, vida e resistências", "Rare rings: added physical, life and resistances"), "r", 45, 86, ("Vida primeiro, depois físico adicionado. Resistência a caos entra aqui.", "Life first, then added physical. Chaos resistance goes here."), cost="cheap"),
  O(L("Amethyst Ring e Topaz Ring rares ilvl 75+", "Rare Amethyst Ring and Topaz Ring ilvl 75+"), "r", 75, 95, ("Os do autor: vida, físico adicionado e o que faltar de resistência ou atributo.", "The author's: life, added physical and whatever resistance or attribute is missing."), cost="value"),
 ],
 "belt": [
  O(L("Cinto com vida", "Belt with life"), "r", 1, 50, ("Vida, resistências e Força.", "Life, resistances and Strength.")),
  O("Meginord's Girdle", "u", 1, 80, ("+40–50 de Força e 30–45% de resistência a frio. Usar o flask de vida gera Glory (que o War Banner e a Sandblast usam) e, com 200 de Força, também dá Rage.", "+40–50 Strength and 30–45% cold resistance. Using your life flask generates Glory (which War Banner and Sandblast use) and, with 200 Strength, also gives Rage.")),
  O("Ryslatha's Coil", "u", 31, 86, ("30–38% mais dano físico máximo nos ataques e 30% menos no mínimo, com +80–100 de vida. Combina com espadas de faixa larga, como a Greatsword. Sugestão nossa.", "30–38% more maximum physical attack damage and 30% less minimum, with +80–100 life. Suits swords with a wide damage range, like the Greatsword. Our suggestion.")),
  O(L("Heavy Belt rare com vida, Força e resistências", "Rare Heavy Belt with life, Strength and resistances"), "r", 50, 85, ("O do autor até o Mageblood.", "The author's until Mageblood."), cost="cheap"),
  O("Headhunter", "u", 50, 97, ("Rouba os mods dos rares que você mata. Alternativa ao Mageblood na lista do autor.", "Steals the mods of the rares you kill. An alternative to Mageblood on the author's list.")),
  O("Mageblood", "u", 55, 99, ("O cinto do autor no investimento alto: os Legacies ficam sempre ativos (ele cita a velocidade de movimento). Não é necessário para a build funcionar.", "The author's high-investment belt: its Legacies are always active (he mentions the movement speed). Not needed for the build to work.")),
 ],
 "charms": [
  O("Sapphire Charm", "r", 5, 48, ("Defesa contra frio nos primeiros bosses. Troque pelo elemento do boss.", "Cold defence for the first bosses. Swap it for the boss's element.")),
  O("Stone Charm", "r", 8, 60, ("Contra stun: a build bate de perto e fica parada na Ready Stance.", "Against stun: the build hits up close and stands still in Ready Stance.")),
  O("Silver Charm", "r", 10, 58, ("Contra lentidão.", "Against slows.")),
  O("Thawing Charm", "r", 12, 66, ("Contra Freeze. Fica até o endgame.", "Against Freeze. It stays until endgame.")),
  O("Antidote Charm", "r", 24, 60, ("Contra veneno.", "Against poison.")),
  O("Rite of Passage", "u", 50, 96, ("Luxo do autor: ao matar rares e uniques você fica possuído por espíritos de animais (velocidade, dano e defesa).", "The author's luxury: killing rares and uniques gets you possessed by animal spirits (speed, damage and defence).")),
 ],
 "flasks": [
  O(L("Life Flask e Mana Flask do seu nível", "Life Flask and Mana Flask of your level"), "r", 1, 70, ("Troque a cada base: 4, 10, 16, 23, 30, 40, 50 e 60. A mana aperta com a Eviscerate: não atrase esse flask.", "Swap at every base: 4, 10, 16, 23, 30, 40, 50 and 60. Mana gets tight with Eviscerate: don't fall behind on that flask.")),
  O("Lavianga's Spirits", "u", 49, 78, ("Mana constante sem apertar nada (recupera 70–80% menos). Só faz sentido antes do Blood Price. Sugestão nossa.", "Constant mana without pressing anything (recovers 70–80% less). Only makes sense before Blood Price. Our suggestion.")),
  O("Cradle of Blood", "u", 60, 95, ("Substitui o flask de mana quando suas skills já custam vida. O buff Bloodwell dá dano físico extra: use antes do boss.", "Replaces the mana flask once your skills cost life. Its Bloodwell buff gives extra physical damage: use it before a boss.")),
 ],
}
SLOT_OPTS = ["sword", "sword2", "set2", "set3", "helmet", "body", "gloves", "boots", "amulet", "rings", "belt", "charms", "flasks"]
