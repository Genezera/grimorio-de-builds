# -*- coding: utf-8 -*-
# Opções por slot com nível mínimo, custo e nota de encaixe na build (executado dentro de bdata.py: usa L e common.ECO).
# Nível = requisito da base (RePoE) ou do unique (poe.ninja); preço = poe.ninja (Divines); mods = poe.ninja. A nota (s) é o nosso julgamento de encaixe
# (campanha: dano e vida do Duelist; do 66 em diante: Força, vida e resistência), não um número do jogo.
# Custo: free < 0,05 Div · cheap < 1 · value < 30 · lux. Rares não têm preço nos dados: a faixa deles é estimativa.
# Peças do Squire: ele tem um nível a menos que você, então o nível mostrado aqui já é o SEU (requisito do item + 1).
import common as _c, glob as _g, json as _j, os as _os

_REQ = {}
for _f in _g.glob(_os.path.join(_os.path.dirname(_c.__file__), "..", "dl", "eco_Unique*.json")):
    for _l in _j.load(open(_f, encoding="utf-8"))["lines"]:
        if _l.get("levelRequired") not in (None, ""):
            _REQ.setdefault(_l["name"], set()).add(int(_l["levelRequired"]))


def O(n, kind, lv, s, why, cost=None, tip=None, price=None):
    """n = nome (unique) ou descrição (rare); kind 'u'|'r'; lv = nível do rare (o unique usa o do poe.ninja); s = nota de encaixe 0-100; why = (pt, en)."""
    if kind == "u":
        price = (_c.ECO.get(n) or {}).get("price")
        if n in _REQ:
            lv = max(1, min(_REQ[n]))
        cost = cost or ("free" if price is not None and price < .05 else "cheap" if price is not None and price < 1 else "value" if price is not None and price < 30 else "lux")
    return dict(n=n, k=kind, lv=lv, c=cost or "free", s=s, p=round(price, 3) if price is not None else None, w=L(*why), tip=tip)


def Q(n, req, s, why, price=None, cost="free", u=True):
    """Peça do Squire: req = requisito do item; o nível mostrado é o seu (req + 1). price: valor da variante citada no texto."""
    if u and price is None: price = (_c.ECO.get(n) or {}).get("price")
    if price is not None: cost = "free" if price < .05 else "cheap" if price < 1 else "value" if price < 30 else "lux"
    return dict(n=n, k="u" if u else "r", lv=max(28, req + 1), c=cost, s=s, p=round(price, 3) if price is not None else None, w=L(*why), tip=None)


GEAR_OPTS = {
 "weapon": [
  O(L("Espada de duas mãos branca do vendor", "White two-handed sword from the vendor"), "r", 1, 25, ("Bloodied Blade e Charged Slash só funcionam com espada. Qualquer uma serve nos primeiros níveis.", "Bloodied Blade and Charged Slash only work with a sword. Any will do for the first levels.")),
  O("Shiversting", "u", 5, 72, ("Bastard Sword com 60–89% de dano físico, 15–20 a 30–40 de dano de frio e mana ao acertar. Você não pode ser Frozen. Custa quase nada e vale até o fim do Ato 2.", "Bastard Sword with 60–89% physical damage, 15–20 to 30–40 cold damage and mana leech. You cannot be Frozen. It costs next to nothing and lasts to the end of Act 2.")),
  O(L("Rippled Longsword rare: dano físico e velocidade de ataque", "Rare Rippled Longsword: physical damage and attack speed"), "r", 16, 68, ("A base do guia do FGKorbyn21 no Ato 2, com duas Lesser Iron Rune.", "The Act 2 base in FGKorbyn21's guide, with two Lesser Iron Runes.")),
  O("Hiltless", "u", 27, 78, ("Arced Blade com 90–129% de dano físico e 8–12% de velocidade de ataque. Leia o mod Blood-Soaked: alguns ataques cobram vida.", "Arced Blade with 90–129% physical damage and 8–12% attack speed. Read the Blood-Soaked modifier: some attacks cost life.")),
  O(L("Flourished Longsword rare: dano físico e velocidade de ataque", "Rare Flourished Longsword: physical damage and attack speed"), "r", 33, 80, ("A base do Ato 4 na fonte. Troque de espada sempre que a base nova aparecer: é a peça que mais dá dano na campanha.", "The Act 4 base in the source. Change swords whenever a new base shows up: it's the piece that gives the most damage in the campaign.")),
  O(L("Montante rare: dano físico, velocidade e dano de raio", "Rare Montante: physical damage, speed and lightning damage"), "r", 56, 84, ("A última espada da campanha (Atos 5 e 6), com duas Greater Iron Rune. Guarde-a até o respec do 66.", "The last campaign sword (Acts 5 and 6), with two Greater Iron Runes. Keep it until the respec at 66."), cost="cheap"),
  O(L("Chronal Sceptre rare: velocidade e dano dos aliados", "Rare Chronal Sceptre: allies' speed and damage"), "r", 66, 93, ("+100 de Spirit da base e a aura Transience, que acelera o Squire. Procure Attack Speed e Damage para aliados em sua Presence; vida de minion é bônus. Rune: Hawk Idol.", "+100 Spirit from the base and the Transience aura, which speeds up the Squire. Look for Attack Speed and Damage for allies in your Presence; minion life is a bonus. Rune: Hawk Idol."), cost="cheap"),
  O(L("Shrine Sceptre rare com Purity e Aura Magnitudes", "Rare Shrine Sceptre with a Purity and Aura Magnitudes"), "r", 90, 97, ("O cetro do endgame: a Purity cobre uma resistência e o Perfect Essence of Command aumenta as auras (banners e Purity). A Allie só troca quando já tem a The Fallen Formation.", "The endgame sceptre: the Purity covers one resistance and Perfect Essence of Command raises your auras (banners and Purity). Allie only swaps once The Fallen Formation is on."), cost="value"),
 ],
 "shield": [
  O("Doomgate", "u", 12, 55, ("80–100% de chance de Block e 13–17% de resistência a caos, mas 25–40% do dano bloqueado passa. Serve de quebra-galho no 66.", "80–100% increased Block chance and 13–17% chaos resistance, but 25–40% of blocked damage goes through. A stopgap at 66.")),
  O("Redblade Banner", "u", 33, 66, ("20–30% de chance de Block, +20–30 de Força e Stun Threshold. A ponte mais barata até a Svalinn.", "20–30% increased Block chance, +20–30 Strength and Stun Threshold. The cheapest bridge to Svalinn.")),
  O(L("Tower Shield rare: vida, Força, Block e resistências", "Rare Tower Shield: life, Strength, Block and resistances"), "r", 65, 74, ("Do 66 ao 71, se a sua Svalinn pedir nível 72. Magma Barrier e Raise Shield funcionam com ele; Cast on Block não (vem da Svalinn).", "From 66 to 71, if your Svalinn asks for level 72. Magma Barrier and Raise Shield work with it; Cast on Block doesn't (it comes from Svalinn)."), cost="cheap"),
  O("Svalinn", "u", 72, 97, ("A chance de Block tem sorte (rola duas vezes) e só 4–20% do dano bloqueado passa: procure 5% ou menos. Também dá a Cast on Block. No Midgame, a versão com 2 sockets recebe Soul Core of Ticaba e Ox Idol.", "Block chance is Lucky (rolled twice) and only 4–20% of blocked damage goes through: look for 5% or less. It also gives Cast on Block. In Midgame, the 2-socket version takes Soul Core of Ticaba and Ox Idol.")),
 ],
 "helmet": [
  O(L("Capacete de Armour/Evasion com vida e resistências", "Armour/Evasion helmet with life and resistances"), "r", 1, 50, ("Vida primeiro, depois a resistência que faltar. Suba a base: Guarded → Visored (16) → Shielded Helm (33).", "Life first, then the resistance you're missing. Move up the base: Guarded → Visored (16) → Shielded Helm (33).")),
  O("Ezomyte Peak", "u", 12, 72, ("+50–80 de vida, regeneração, 15–25% de área e Unwavering Stance (você não sofre Light Stun).", "+50–80 life, regeneration, 15–25% area and Unwavering Stance (you can't be Light Stunned).")),
  O("Corona of the Red Sun", "u", 36, 70, ("+60–80 de vida, 20–25% de resistência a fogo e um pouco de Leech.", "+60–80 life, 20–25% fire resistance and a bit of Leech.")),
  O("The Honoured Dead", "u", 45, 80, ("10% de movimento, +115–155 de vida e resistência a caos: o melhor capacete barato até o 66.", "10% movement speed, +115–155 life and chaos resistance: the best cheap helmet until 66.")),
  O("The Hallowed Monarch", "u", 54, 97, ("O coração da build: dá a Holyflame Link, +10–15 em todos os atributos e 10–15% das resistências elementais. Quando o Squire (ligado) mata um Rare, ele ganha os modificadores do Rare por 60 s. Compre antes do 66.", "The heart of the build: it gives Holyflame Link, +10–15 to all attributes and 10–15% elemental resistances. When the linked Squire kills a Rare, it gains that Rare's modifiers for 60 s. Buy it before 66.")),
 ],
 "body": [
  O("Coat of Red", "u", 1, 78, ("80–100% de Armour e Evasion e +80–100 de vida: a melhor defesa barata do Ato 1.", "80–100% Armour and Evasion and +80–100 life: the best cheap defence of Act 1.")),
  O(L("Body de Armour/Evasion com vida e resistências", "Armour/Evasion body with life and resistances"), "r", 1, 52, ("Rogue (11) → Vagabond (16) → Scale Mail (37). Vida em toda peça, sempre.", "Rogue (11) → Vagabond (16) → Scale Mail (37). Life on every piece, always.")),
  O("Pariah's Embrace", "u", 26, 82, ("+50 de Spirit, regeneração e +10–15 em todos os atributos: liga a Wind Dancer antes da quest do Ato 3.", "+50 Spirit, regeneration and +10–15 to all attributes: it turns on Wind Dancer before the Act 3 quest.")),
  O("Widow's Reign", "u", 45, 88, ("100–150% de Armour e Evasion, +100–150 de vida e 17–23% de resistência a caos.", "100–150% Armour and Evasion, +100–150 life and 17–23% chaos resistance.")),
  O("Geofri's Sanctuary", "u", 65, 94, ("Seu Energy Shield máximo vira 200–300% da sua Força, e Zealot's Oath passa a regeneração de vida para ele. Custa quase nada: procure o rolamento alto. Runes: Soul Core of Jiquani e Robust.", "Your maximum Energy Shield becomes 200–300% of your Strength, and Zealot's Oath moves life regeneration to it. It costs next to nothing: look for a high roll. Runes: Soul Core of Jiquani and Robust.")),
  O("The Fallen Formation", "u", 54, 98, ("Dá a Enduring Legacy: três banners viram aura o tempo todo. +60 de Spirit. Compre a versão 'Allies Regenerate Life', sem corrupção, para levar a 20% de qualidade. Só vale com o resto do Endgame 1 pronto.", "Gives Enduring Legacy: three banners become permanent auras. +60 Spirit. Buy the 'Allies Regenerate Life' version, uncorrupted, so you can take it to 20% quality. Only worth it with the rest of Endgame 1 ready.")),
 ],
 "gloves": [
  O(L("Luvas com dano físico adicionado, vida e velocidade", "Gloves with added physical damage, life and attack speed"), "r", 1, 55, ("Dano adicionado e velocidade de ataque são os mods que a fonte da campanha pede.", "Added damage and attack speed are the modifiers the campaign source asks for.")),
  O("Jarngreipr", "u", 6, 74, ("Dano físico adicionado, 4–8% de velocidade de ataque e +30–50 de vida. A Força também cumpre os outros requisitos de atributo.", "Added physical damage, 4–8% attack speed and +30–50 life. Strength also meets the other attribute requirements.")),
  O("Lochtonial Caress", "u", 16, 72, ("10–15% de velocidade de skill e +40–60 de vida.", "10–15% skill speed and +40–60 life.")),
  O("Deathblow", "u", 33, 75, ("5–10% de velocidade de ataque, vida e mana por inimigo morto.", "5–10% attack speed, life and mana per enemy killed.")),
  O(L("Destroyer Mitts rare: Força, vida e resistências", "Rare Destroyer Mitts: Strength, life and resistances"), "r", 61, 86, ("Do respec em diante todo slot quer Força: ela é o dano do Squire e o seu Energy Shield.", "From the respec on every slot wants Strength: it's the Squire's damage and your Energy Shield."), cost="cheap"),
  O(L("Elegant Mitts rare com Essence of Horror e 2 sockets", "Rare Elegant Mitts with Essence of Horror and 2 sockets"), "r", 90, 96, ("O mod da Essence of Horror deixa o que está nos sockets 60% mais forte. Emergent Protection (11,4 Div) + Perfect Robust Rune.", "The Essence of Horror modifier makes whatever is in the sockets 60% stronger. Emergent Protection (11.4 Div) + Perfect Robust Rune."), cost="value"),
 ],
 "boots": [
  O(L("Botas com movimento e vida", "Boots with movement speed and life"), "r", 1, 58, ("Movimento é o mod mais importante das botas em qualquer nível.", "Movement speed is the most important boot modifier at any level.")),
  O("The Knight-errant", "u", 6, 64, ("10% de movimento e 60–99% de Armour e Evasion por quase nada.", "10% movement speed and 60–99% Armour and Evasion for next to nothing.")),
  O("The Infinite Pursuit", "u", 16, 76, ("15% de movimento e +80–100 de vida.", "15% movement speed and +80–100 life.")),
  O("Birth of Fury", "u", 33, 82, ("20% de movimento, +40–60 de vida e 20–30% de resistência a fogo.", "20% movement speed, +40–60 life and 20–30% fire resistance.")),
  O("Duskblight", "u", 61, 78, ("20–25% de movimento com muita Armour e Evasion.", "20–25% movement speed with a lot of Armour and Evasion.")),
  O(L("Bulwark Greaves rare: 25% ou mais de movimento, Força, vida e resistências", "Rare Bulwark Greaves: 25%+ movement speed, Strength, life and resistances"), "r", 66, 88, ("As botas do swap. Rune: Greater Robust, depois Perfect Robust.", "The swap boots. Rune: Greater Robust, then Perfect Robust."), cost="cheap"),
  O(L("Bulwark Greaves rare com Essence of Horror e 2 sockets", "Rare Bulwark Greaves with Essence of Horror and 2 sockets"), "r", 90, 96, ("Duas Perfect Robust Rune com 60% mais efeito. O preço muda muito com o movimento.", "Two Perfect Robust Runes with 60% more effect. The price changes a lot with movement speed."), cost="value"),
 ],
 "amulet": [
  O(L("Amuleto com vida e resistências", "Amulet with life and resistances"), "r", 1, 50, ("Vida e a resistência que faltar.", "Life and the resistance you're missing.")),
  O("Surefooted Sigil", "u", 8, 66, ("+40–60 de vida, Destreza e rolamento mais longo.", "+40–60 life, Dexterity and a longer dodge roll.")),
  O("Fixation of Yix", "u", 24, 80, ("+100 de vida e aliados em sua Presence com 10–20% de velocidade de ataque: já ajuda o Squire na campanha.", "+100 life and allies in your Presence with 10–20% attack speed: it already helps the Squire in the campaign.")),
  O("Astramentis", "u", 24, 95, ("+50–97 em todos os atributos: Força para o Squire e requisitos resolvidos. Leve a 20% de qualidade com Adaptive Catalyst e unja Growing Swarm; no Midgame, compre um rolamento alto e unja Gigantic Following.", "+50–97 to all attributes: Strength for the Squire and requirements solved. Take it to 20% quality with Adaptive Catalysts and anoint Growing Swarm; in Midgame, buy a high roll and anoint Gigantic Following.")),
  O(L("Amber Amulet craftado: atributos, Força, % Força e vida", "Crafted Amber Amulet: attributes, Strength, % Strength and life"), "r", 95, 97, ("Passa o Astramentis em Força e ainda traz vida. É o craft mais caro do guia (aba Crafting).", "Beats Astramentis in Strength and also brings life. It's the most expensive craft in this guide (Crafting tab)."), cost="lux"),
 ],
 "rings": [
  O(L("Iron Ring com dano físico adicionado", "Iron Ring with added physical damage"), "r", 1, 58, ("Dano adicionado vale para as duas skills da campanha. Resistência no sufixo.", "Added damage works for both campaign skills. Resistance on the suffix.")),
  O("Death Rush", "u", 26, 76, ("5% de Leech de dano físico e Onslaught por 4 s ao matar.", "5% physical damage Leech and Onslaught for 4 s on kill.")),
  O("Venopuncture", "u", 36, 74, ("Dano físico adicionado e +20–30 de Força.", "Added physical damage and +20–30 Strength.")),
  O(L("Prismatic Ring rare: vida, Força e resistências", "Rare Prismatic Ring: life, Strength and resistances"), "r", 35, 87, ("Os anéis do swap ao Endgame 1. Compre por último, para fechar as resistências que faltarem.", "The rings from the swap to Endgame 1. Buy them last, to close whatever resistances are missing."), cost="cheap"),
  O("Andvarius", "u", 40, 60, ("Opcional: 50–67% de Rarity, mas −20% em todas as resistências elementais. A Allie só usa com as Purities e os banners já ligados.", "Optional: 50–67% Rarity, but −20% to all elemental resistances. Allie only uses it with the Purities and banners already on.")),
  O(L("Refined Breach Ring craftado: atributos, Força e vida, 60% de qualidade", "Crafted Refined Breach Ring: attributes, Strength and life, 60% quality"), "r", 95, 96, ("O anel que a Kalandra's Touch vai copiar (aba Crafting).", "The ring Kalandra's Touch will copy (Crafting tab)."), cost="lux"),
  O("Kalandra's Touch", "u", 95, 98, ("Copia o anel do outro dedo: um craft bom vale por dois. Compre depois do Breach Ring pronto.", "Copies the ring on your other hand: one good craft counts twice. Buy it after the Breach Ring is finished.")),
 ],
 "belt": [
  O("Meginord's Girdle", "u", 1, 72, ("+40–50 de Força e 30–45% de resistência a frio desde o nível 1. As flasks gastam 50% mais carga, mas ganham o dobro. Usou a flask de vida, o War Banner ganha 10 de Glory por segundo por um tempo.", "+40–50 Strength and 30–45% cold resistance from level 1. Flasks use 50% more charges but gain twice as many. Once you use a life flask, War Banner gains 10 Glory per second for a while.")),
  O(L("Cinto com vida e resistências", "Belt with life and resistances"), "r", 1, 54, ("Vida e resistência a fogo são os mods da fonte.", "Life and fire resistance are the source's modifiers.")),
  O("Siegebreaker", "u", 50, 80, ("+60–100 de vida, +20–30 de Força e minions com mais vida e regeneração. Serve do 50 até você achar um rare melhor.", "+60–100 life, +20–30 Strength and minions with more life and regeneration. Good from 50 until you find a better rare.")),
  O(L("Utility Belt rare: vida, Força e resistência a caos", "Rare Utility Belt: life, Strength and chaos resistance"), "r", 54, 87, ("No Midgame, a versão com Minion Area of Effect e Minion Movement Speed melhora o clear do Squire.", "In Midgame, the version with Minion Area of Effect and Minion Movement Speed improves the Squire's clear."), cost="cheap"),
  O(L("Utility Belt que concede uma Purity", "Utility Belt that grants a Purity"), "r", 90, 93, ("A segunda Purity, de um elemento diferente do cetro.", "The second Purity, of a different element from the sceptre."), cost="value"),
  O(L("Sinew Belt rare: Purity, Força e vida", "Rare Sinew Belt: Purity, Strength and life"), "r", 95, 96, ("A base já dá Força no implícito, mas só tem um Charm Slot: você perde um charm.", "The base already gives Strength as an implicit, but it only has one Charm Slot: you lose a charm."), cost="value"),
 ],
 "charms": [
  O(L("Sapphire, Topaz ou Ruby Charm: a resistência do boss", "Sapphire, Topaz or Ruby Charm: the boss's element"), "r", 5, 60, ("Troque o charm conforme o elemento do chefe do ato.", "Swap the charm to match the act boss's element.")),
  O("The Fall of the Axe", "u", 10, 82, ("Ativa quando você sofre Slow e dá Onslaught. No Endgame 2 ele entra no lugar do Dousing/Thawing.", "Triggers when you're Slowed and grants Onslaught. In Endgame 2 it replaces the Dousing/Thawing pair.")),
  O(L("Thawing + Dousing Charm com Guard ao usar", "Thawing + Dousing Charm with Guard on use"), "r", 32, 88, ("Thawing (12) contra Freeze, Dousing (32) contra Ignite: a Allie diz que são as mortes mais comuns.", "Thawing (12) against Freeze, Dousing (32) against Ignite: Allie names them as the most common deaths."), cost="cheap"),
  O(L("Golden Charm (Rarity) ou Silver Charm (Slow)", "Golden Charm (Rarity) or Silver Charm (Slow)"), "r", 50, 84, ("O terceiro charm é escolha sua: Golden para itens, Silver para não ficar lento.", "The third charm is your choice: Golden for loot, Silver so you don't get slowed."), cost="cheap"),
 ],
 "flasks": [
  O(L("Flasks do seu nível (vida e mana)", "Flasks of your level (life and mana)"), "r", 1, 60, ("Suba a base sempre que o vendor tiver a próxima. Na mana, recuperação instantânea é o melhor mod.", "Move the base up whenever the vendor has the next one. On mana, instant recovery is the best modifier.")),
  O(L("Ultimate Life Flask + Ultimate Mana Flask", "Ultimate Life Flask + Ultimate Mana Flask"), "r", 60, 88, ("20% de qualidade com Glassblower's Bauble, pelo menos na de vida. Com Emergency Aid o Squire também usa a sua flask de vida.", "20% quality with Glassblower's Baubles, at least on the life one. With Emergency Aid the Squire also uses your life flask.")),
 ],
 "jewels": [
  O(L("Ruby rare com 2% de Força", "Rare Ruby with 2% Strength"), "r", 90, 80, ("Entra no socket ao lado da Polymathy no Endgame 1. Com o mod de efeito dos sufixos, os 2% viram 3%.", "Goes in the socket next to Polymathy in Endgame 1. With the effect-of-suffixes modifier, 2% becomes 3%."), cost="cheap"),
  O("Against the Darkness", "u", 90, 95, ("Procure 'Notables in Radius also grant % increased Strength'. Fica no socket ao lado da Inspiring Leader.", "Look for 'Notables in Radius also grant % increased Strength'. It goes in the socket next to Inspiring Leader.")),
  O("Pale Sovereign's Demand", "u", 98, 90, ("Troca Força por muita vida e regeneração: procure a versão com Greater Vitae Affinity.", "Trades Strength for a lot of life and regeneration: look for the version with Greater Vitae Affinity.")),
 ],
 "sq_weapon": [
  Q(L("Sua espada antiga", "Your old sword"), 1, 30, ("No 1º Trial, dê ao Squire a espada que você acabou de trocar. É ajuda, não é o plano.", "At the 1st Trial, give the Squire the sword you just replaced. It's a helping hand, not the plan."), u=False),
  Q("Pillar of the Caged God", 4, 66, ("Long Quarterstaff: 1% de área por 10 de Int, 1% de velocidade por 10 de Dex e 10% de dano da arma por 10 de Força. A versão comum serve do 28 ao 55; no 56 pegue a Runemastered (1,43 Div).", "Long Quarterstaff: 1% area per 10 Int, 1% attack speed per 10 Dex and 10% weapon damage per 10 Strength. The plain version is fine from 28 to 55; at 56 get the Runemastered one (1.43 Div).")),
  Q(L("Pillar of the Caged God (Runemastered)", "Pillar of the Caged God (Runemastered)"), 55, 95, ("A arma do swap: dano convertido para frio e mais velocidade base. 2 Greater Storm Rune, depois Perfect Storm; no Midgame, 3 sockets.", "The swap weapon: damage converted to cold and a higher base speed. 2 Greater Storm Runes, then Perfect Storm; in Midgame, 3 sockets."), price=1.43, u=False),
  Q("Brutus' Lead Sprinkler", 46, 88, ("Duas, para o setup de Sunder: 5 a 10 de dano de fogo por 25 de Força. Melhor em boss no começo, clear só razoável.", "Two of them, for the Sunder setup: 5 to 10 fire damage per 25 Strength. Better on bosses early, clear only decent.")),
  Q(L("Dreaming Quarterstaff rare: dano físico alto e +3 em Melee", "Rare Dreaming Quarterstaff: high physical damage and +3 Melee"), 78, 98, ("Endgame 2. A Allie estima que a Pillar só perde para armas de uns 50 a 80 Div. 2 Perfect Iron Rune.", "Endgame 2. Allie estimates that Pillar only loses to weapons worth around 50 to 80 Div. 2 Perfect Iron Runes."), cost="lux", u=False),
 ],
 "sq_helmet": [
  Q(L("Qualquer capacete com atributos", "Any helmet with attributes"), 1, 30, ("Só para não ir vazio até a Crown of Eyes.", "Just so it isn't empty until Crown of Eyes."), u=False),
  Q("Crown of Eyes", 45, 98, ("O aumento de dano de Spell também vale para ataques. Sem ela, a Força do Irongrasp não vira dano. Runes: Bear Idol; no Midgame, + Tzamoto's Soul Core of Ferocity.", "Increases to Spell damage also apply to attacks. Without it, Irongrasp's Strength doesn't become damage. Runes: Bear Idol; in Midgame, + Tzamoto's Soul Core of Ferocity.")),
 ],
 "sq_body": [
  Q(L("Qualquer body com Força", "Any body with Strength"), 1, 30, ("Até o Irongrasp. O Squire já toma 80% menos dano.", "Until Irongrasp. The Squire already takes 80% less damage."), u=False),
  Q("Irongrasp", 45, 98, ("+100 de Força, Iron Grip e Iron Will: a Força aumenta dano de Projectile e de Spell. Runes: Greater Robust, depois Perfect Robust.", "+100 Strength, Iron Grip and Iron Will: Strength raises Projectile and Spell damage. Runes: Greater Robust, then Perfect Robust.")),
 ],
 "sq_gloves": [
  Q(L("Luvas com velocidade de ataque", "Gloves with attack speed"), 1, 34, ("Até a Pledge of Absolution.", "Until Pledge of Absolution."), u=False),
  Q("Pledge of Absolution", 54, 84, ("8–14% de velocidade de ataque e Divine Strikes com a Armour quebrada: os golpes do Squire espirram nos inimigos em volta.", "8–14% attack speed and Divine Strikes while its Armour is broken: the Squire's strikes splash onto nearby enemies.")),
  Q("The Master's Reach", 65, 98, ("O maior upgrade do Midgame: revela Weakness em Rares e Uniques e come uma alma por acerto nela. Rune: Boar Idol; no Endgame 1, Idol of Sirrius.", "The biggest Midgame upgrade: it reveals a Weakness on Rares and Uniques and eats a soul per hit on it. Rune: Boar Idol; in Endgame 1, Idol of Sirrius.")),
 ],
 "sq_boots": [
  Q(L("Botas com movimento", "Boots with movement speed"), 1, 34, ("Ele precisa acompanhar você.", "It has to keep up with you."), u=False),
  Q("Trampletoe", 27, 92, ("20% de movimento e 30% do dano de Overkill passa para quem estiver a 2 metros. Pede 50% mais atributos. Runes: Robust.", "20% movement speed and 30% of Overkill damage hits enemies within 2 metres. Asks for 50% more attributes. Runes: Robust.")),
  Q(L("Trampletoe (Runemastered) com Legacy of Trampletoe", "Trampletoe (Runemastered) with Legacy of Trampletoe"), 65, 96, ("Endgame 3: a rune só entra na versão Runemastered (2 Div, item de nível 40; a rune pede 65).", "Endgame 3: the rune only fits the Runemastered version (2 Div, a level 40 item; the rune needs 65)."), cost="lux", u=False),
 ],
}
SLOT_OPTS = ["weapon", "shield", "helmet", "body", "gloves", "boots", "amulet", "rings", "belt", "charms", "flasks", "jewels", "sq_weapon", "sq_helmet", "sq_body", "sq_gloves", "sq_boots"]
# Sem nível próprio, ou que só vale com o resto do Endgame 1 pronto (The Fallen Formation, item de nível 54): entra no nível da fase que usa.
for _o in GEAR_OPTS["jewels"] + [x for x in GEAR_OPTS["rings"] + GEAR_OPTS["body"] if x["n"] in ("Kalandra's Touch", "The Fallen Formation")]:
    _o["lv"] = {"Against the Darkness": 90, "The Fallen Formation": 90, "Pale Sovereign's Demand": 98, "Kalandra's Touch": 95}.get(_o["n"], _o["lv"])
