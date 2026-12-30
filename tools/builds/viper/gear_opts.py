# -*- coding: utf-8 -*-
# Opções por slot com nível mínimo, custo e nota de encaixe na build (executado dentro de bdata.py: usa L e common.ECO).
# Nível = requisito da base do item (RePoE) ou do unique (poe.ninja); preço = poe.ninja (Divines); mods = poe.ninja e PoE2DB. A nota (s) é o meu julgamento de encaixe para
# Whirling Blades + Viper Strike (físico na adaga, sangramento, veneno, Spirit, Evasion/Energy Shield, movimento) — não é um número do jogo.
# Custo: free < 0,05 Div · cheap < 1 · value < 30 · lux (ou item de luxo do autor sem preço).
import common as _c, glob as _g, json as _j, os as _os, re as _re

# nível exigido do unique = o que o poe.ninja mostra no item (levelRequired); o menor entre as variantes (Runeforged/Runemastered...). 0 vira 1.
_REQ = {}
for _f in _g.glob(_os.path.join(_os.path.dirname(_c.__file__), "..", "dl", "eco_Unique*.json")):
    for _l in _j.load(open(_f, encoding="utf-8"))["lines"]:
        if _l.get("levelRequired") not in (None, ""):
            _REQ.setdefault(_l["name"], set()).add(int(_l["levelRequired"]))


def O(n, kind, lv, s, why, cost=None, tip=None):
    """n = nome (unique) ou descrição (rare); kind 'u'|'r'; lv = nível mínimo; s = nota de encaixe 0-100; why = (pt, en)."""
    price = None
    if kind == "u":
        price = (_c.ECO.get(n) or {}).get("price")
        if n in _REQ:
            lv = max(1, min(_REQ[n]))
        cost = cost or ("free" if price is not None and price < .05 else "cheap" if price is not None and price < 1 else "value" if price is not None and price < 30 else "lux")
    return dict(n=n, k=kind, lv=lv, c=cost or "free", s=s, p=round(price, 3) if price is not None else None, w=L(*why), tip=tip)


GEAR_OPTS = {
 "dagger": [
  O(L("Glass Shank branca do vendor", "White vendor Glass Shank"), "r", 1, 25, ("4–7 de físico. Serve para as skills funcionarem: troque por qualquer adaga Magic com dano físico.", "4–7 physical. It makes the skills work: replace it with any Magic dagger that has physical damage.")),
  O("Seske's Spoon", "u", 5, 63, ("Soma 6–9 a 11–16 de físico em cima da Crone Knife, +8% de crítico, e 100% de chance de crítico aumentada em Ambush. Por centavos, segura bem o Ato 1 e o começo do 2.", "Adds 6–9 to 11–16 physical on top of the Crone Knife, +8% crit, and 100% increased crit chance on Ambushing Skills. For pennies it carries Act 1 and early Act 2 well.")),
  O(L("Adaga Magic/rare da base do seu nível", "Magic/rare dagger on your level's base"), "r", 10, 58, ("Suba a base: Simple (10) → Skinning (16) → Moon (20). Procure “Adds Physical Damage” primeiro, depois % de físico. O 100% de físico da adaga é o que o Impale guarda.", "Move the base up: Simple (10) → Skinning (16) → Moon (20). Look for “Adds Physical Damage” first, then % physical. The dagger's physical damage is what the Impale stores.")),
  O(L("Engraved Knife com físico", "Engraved Knife with physical"), "r", 27, 71, ("8–33 de físico, e o dano de Ambush é Lucky (rola duas vezes e fica com o melhor): casa com o Whirling Blades saindo do Stealth.", "8–33 physical, and Ambushing damage is Lucky (rolls twice, keeps the best): it suits Whirling Blades coming out of Stealth.")),
  O(L("Obsidian Dagger com físico", "Obsidian Dagger with physical"), "r", 33, 80, ("O Ambush faz sangrar. É isso que liga o Herald of Blood. O autor sugere gamble no vendor e olhar as lojas a cada nível.", "Ambushing Hits inflict Bleeding. That is what switches Herald of Blood on. The author suggests gambling at the vendor and checking shops every level.")),
  O("Viper's Pledge", "u", 39, 82, ("120–140% de físico, +3–6% de crítico e 50% de chance de sangrar em qualquer hit; os projéteis das skills de adaga ainda dão Chain a partir de alvos sangrando. Custa centavos (não está no guia do autor: é opção nossa).", "120–140% physical, +3–6% crit and 50% chance to bleed on any hit; projectiles from Dagger Skills also Chain from Bleeding targets. Costs pennies (not in the author's guide: our option).")),
  O(L("Obsidian Dagger rare com 110%+ de físico", "Rare Obsidian Dagger with 110%+ physical"), "r", 46, 86, ("Físico adicionado + % de físico + crítico. O tier de 110% exige item de nível 46. Passa a Viper's Pledge quando os dois mods de físico estão bons.", "Added physical + % physical + crit. The 110% tier needs item level 46. It beats Viper's Pledge once both physical mods are good."), cost="cheap"),
  O("Belmund's Bane", "u", 61, 90, ("200–292% de físico e cada hit deixa 5 Impales. Winged Dagger: ataques de projétil dão um Chain a mais. O autor lista como topo, mas avisa que NÃO testou. Nunca ponha no Set 2: quem impala não extrai.", "200–292% physical and every hit leaves 5 Impales. Winged Dagger: Projectile Attacks Chain an additional time. The author lists it as top end but says he has NOT tested it. Never put it on Set 2: what Impales can't extract.")),
  O(L("Midnight Dirk rare com 155%+ de físico", "Rare Midnight Dirk with 155%+ physical"), "r", 74, 94, ("Adaga principal do autor nos mapas: sangra no Ambush e tem 17% de crítico base. O mod “+20 a 30 Maximum Impales” (desecrate, item de nível 65+) dobra o limite de Impales no boss.", "The author's main map dagger: bleeds on Ambush and has 17% base crit. The “+20 to 30 Maximum Impales” mod (desecrated, item level 65+) doubles the boss Impale cap."), cost="value"),
 ],
 "dagger_off": [
  O(L("Segunda Glass Shank branca", "Second white Glass Shank"), "r", 1, 25, ("Duas adagas desde o começo: o Ethereal Knives lança 35% mais projéteis e o Viper Strike pode empilhar +1 Poison.", "Two daggers from the start: Ethereal Knives throws 35% more projectiles and Viper Strike can stack +1 Poison.")),
  O(L("Adaga Magic/rare com físico", "Magic/rare dagger with physical"), "r", 5, 56, ("Mesma regra da principal. Se a de agora é melhor que a outra, ela vira a principal.", "Same rule as the main one. If the new one is better than the other, it becomes the main.")),
  O(L("Engraved Knife com físico", "Engraved Knife with physical"), "r", 27, 72, ("Fica na mão esquerda quando a Obsidian Dagger (33) assumir a principal.", "Stays in the off hand once the Obsidian Dagger (33) takes the main hand.")),
  O(L("Bloodletting Dagger com físico", "Bloodletting Dagger with physical"), "r", 39, 84, ("Off-hand do autor a partir do 41: 13–34 de físico, e o Ambush causa Corrupted Blood igual a 21–37% do dano.", "The author's off hand from 41 on: 13–34 physical, and Ambushing Hits inflict Corrupted Blood equal to 21–37% of the damage.")),
  O(L("Ornate Knife rare com 155%+ de físico", "Rare Ornate Knife with 155%+ physical"), "r", 77, 93, ("Off-hand do autor nos mapas: 17–68 de físico e o dano de Ambush é Lucky.", "The author's map off hand: 17–68 physical, and Ambushing damage is Lucky."), cost="value"),
  O(L("Escudo (só Hardcore)", "Shield (Hardcore only)"), "r", 1, 15, ("Dica do autor para Hardcore. Você perde os 35% mais projéteis e o +1 Poison de usar duas adagas.", "The author's Hardcore tip. You lose the 35% more projectiles and the +1 Poison from dual wielding.")),
 ],
 "dagger2": [
  O(L("As mesmas duas adagas do Set 1", "The same two daggers as Set 1"), "r", 1, 60, ("Clique com o botão direito no espaço da arma e marque os dois Weapon Sets: não precisa de um segundo par até o 61.", "Right-click the weapon slot and assign it to both Weapon Sets: you don't need a second pair until 61.")),
  O(L("Duas Cinquedea com velocidade de ataque", "Two Cinquedea with attack speed"), "r", 61, 90, ("Cada uma extrai +1 Impale por hit. Procure velocidade de ataque e magnitude de Damaging Ailments (item de nível 55+; 31%+ só no 70) e ponha Soul Core of Tacati nos sockets (25% de magnitude de Poison cada, ~0,3 Divine).", "Each one extracts +1 Impale per hit. Look for attack speed and Damaging Ailment magnitude (item level 55+; 31%+ only at 70) and socket Soul Core of Tacati (25% Poison magnitude each, ~0.3 Divine)."), cost="cheap"),
 ],
 "helmet": [
  O(L("Capacete com raridade e vida", "Helmet with rarity and life"), "r", 1, 45, ("O autor usa raridade no capacete durante a campanha. Vida vale mais se você estiver morrendo.", "The author runs rarity on the helmet through the campaign. Life is worth more if you're dying.")),
  O("Goldrim", "u", 10, 72, ("+25–35% em todas as resistências elementais e 10% de raridade: resolve as resistências do Ato 2 sozinho.", "+25–35% to all Elemental Resistances and 10% rarity: solves your Act 2 resistances by itself.")),
  O("Atsak's Sight", "u", 28, 79, ("30–40% de crítico, e todo hit de Ambush envenena: o Whirling Blades saindo do Stealth passa a deixar Poison. Evasion e Energy Shield. Opção nossa.", "30–40% crit, and every Ambushing Hit poisons: Whirling Blades out of Stealth starts leaving Poison. Evasion and Energy Shield. Our option.")),
  O(L("Capacete rare de Energy Shield com crítico", "Rare Energy Shield helmet with crit"), "r", 45, 84, ("Vida, % de Energy Shield, crítico e resistências. Base só de Inteligência: o nó Subterfuge Mask (fase do 52) troca cada 1 de ES do capacete por 1 de Evasion.", "Life, % Energy Shield, crit and resistances. An Intelligence-only base: the Subterfuge Mask notable (level 52 phase) turns each 1 helmet ES into 1 Evasion."), cost="cheap"),
  O("Fidelio", "u", 54, 80, ("Depois de sair do Stealth, a chance de Deflect é Lucky, e os inimigos perto ficam Surprised. Barato e divertido, mas tem menos Energy Shield que uma Jade Tiara.", "After leaving Stealth, Deflect chance is Lucky and nearby enemies are Surprised. Cheap and fun, but it has less Energy Shield than a Jade Tiara.")),
  O(L("Jade Tiara rare com 100%+ de Energy Shield", "Rare Jade Tiara with 100%+ Energy Shield"), "r", 65, 92, ("A base do autor (nível 50, 71 de Inteligência): % de Energy Shield, crítico, vida e uma ou duas resistências.", "The author's base (level 50, 71 Intelligence): % Energy Shield, crit, life and one or two resistances."), cost="value"),
 ],
 "body": [
  O(L("Rusted Cuirass ou qualquer base de Armour", "Rusted Cuirass or any Armour base"), "r", 1, 40, ("O autor usa Armour até o 41: não pede atributo no começo. Vida e resistências são o que importa.", "The author wears Armour until 41: it asks for no attributes early. Life and resistances are what matter.")),
  O("Enfolding Dawn", "u", 1, 78, ("+100 de Spirit por centavos: liga Jagged Edge, Herald of Plague e até o Grim Bargain muito antes das quests. Em troca a Inteligência não dá mana extra. Opção nossa, não do autor.", "+100 Spirit for pennies: runs Jagged Edge, Herald of Plague and even Grim Bargain long before the quests do. The price is no mana bonus from Intelligence. Our option, not the author's.")),
  O(L("Maraketh Cuirass rare com vida e resistências", "Rare Maraketh Cuirass with life and resistances"), "r", 20, 66, ("Base de Armour do autor para os níveis 22–40 (pede 34 de Força).", "The author's Armour base for levels 22–40 (needs 34 Strength).")),
  O("Vow of Naoma", "u", 28, 79, ("150–199% de Evasion e Energy Shield, resistência a raio e 20% menos dano se você não foi atingido recentemente. Opção nossa para quem quer trocar de Armour mais cedo.", "150–199% Evasion and Energy Shield, lightning resistance and 20% less damage taken if you haven't been Hit Recently. Our option if you want to leave Armour early.")),
  O(L("Scalper's Jacket rare com vida", "Rare Scalper's Jacket with life"), "r", 41, 82, ("Aqui começa a troca para Evasion e Energy Shield. O nó Spectral Ward dá Energy Shield pela Evasion do corpo.", "The switch to Evasion and Energy Shield starts here. The Spectral Ward notable grants Energy Shield from the body's Evasion."), cost="cheap"),
  O("Sorrowshroud", "u", 51, 84, ("180–240% de Evasion e Energy Shield, 30–50% de crítico em Ambush, e as Shades não expiram: mais iscas e mais Shades para o Beguiling Shades gastar. Opção nossa.", "180–240% Evasion and Energy Shield, 30–50% crit on Ambushing Skills, and Shades never expire: more decoys and more Shades for Beguiling Shades to spend. Our option.")),
  O(L("Reckoner Jacket rare com Deflection e vida", "Rare Reckoner Jacket with Deflection and life"), "r", 65, 93, ("O corpo do autor nos mapas (base nível 61): % de Evasion/ES, Deflection e vida, com uma Warding Rune of Heart (Ward pela vida máxima).", "The author's map body (level 61 base): % Evasion/ES, Deflection and life, with one Warding Rune of Heart (Ward from maximum Life)."), cost="value"),
  O("Cospri's Will", "u", 73, 85, ("Para quem usa só Blasphemy + Repulsion, sem Herald of Blood: a curse passa a pegar inimigos Hexproof. A versão barata pede nível 78; no 73 só a Runemastered, por ~1 Divine.", "For running Blasphemy + Repulsion alone, without Herald of Blood: your curse starts affecting Hexproof enemies. The cheap version needs level 78; at 73 only the Runemastered one, for ~1 Divine.")),
 ],
 "gloves": [
  O(L("Stocky Mitts com físico adicionado", "Stocky Mitts with added physical"), "r", 1, 45, ("“Adds Physical Damage to Attacks” é o melhor mod de luva cedo. Velocidade de ataque é o segundo.", "“Adds Physical Damage to Attacks” is the best early glove mod. Attack speed is second.")),
  O("Northpaw", "u", 1, 62, ("Soma 3–5 a 8–10 de físico a cada ataque desde o nível 1, mais que a própria adaga inicial. Ela fixa o crítico base das armas em 7% (as adagas têm ~15%): troque perto do 16–20.", "Adds 3–5 to 8–10 physical to every attack from level 1, more than the starting dagger itself. It sets base weapon crit to 7% (daggers have ~15%): replace it around 16–20.")),
  O(L("Tempered Mitts com físico e velocidade", "Tempered Mitts with physical and speed"), "r", 16, 68, ("Base do autor para 22–40 (22 de Força): físico adicionado, velocidade de ataque, vida.", "The author's base for 22–40 (22 Strength): added physical, attack speed, life.")),
  O("Snakebite", "u", 33, 76, ("20–30% de chance de Poison e +1 Poison no mesmo alvo. Boa ponte se você não achou luva rare com físico e vida. Opção nossa.", "20–30% chance to Poison and +1 Poison on the same target. A good bridge if you haven't found rare gloves with physical and life. Our option.")),
  O(L("Luvas rares com vida, físico e crítico", "Rare gloves with life, physical and crit"), "r", 41, 84, ("Vida, físico adicionado, velocidade de ataque e crítico. A base (Armour ou Evasion/ES) importa menos que os mods.", "Life, added physical, attack speed and crit. The base (Armour or Evasion/ES) matters less than the mods."), cost="cheap"),
  O("Sine Aequo", "u", 65, 95, ("Imobiliza com 50% de acúmulo em vez de 100%: o Neurotoxin da ascendência trava o alvo com metade do dano, e você bate 30–50% mais forte em alvos imobilizados. Luva final do autor.", "Immobilises at 50% buildup instead of 100%: the ascendancy's Neurotoxin locks the target with half the damage, and you hit Immobilised enemies for 30–50% more. The author's final gloves.")),
  O(L("Secured Wraps rare com vida e físico", "Rare Secured Wraps with life and physical"), "r", 80, 90, ("Luva do autor nos mapas. Vale fazer Verisium Reforging nela para ganhar Runic Ward.", "The author's map gloves. Verisium Reforging them for Runic Ward is worth it."), cost="value"),
 ],
 "boots": [
  O(L("Botas com 10% de movimento", "Boots with 10% movement"), "r", 1, 45, ("Movimento é o único mod que não pode faltar. Confira o vendor a cada nível.", "Movement is the one mod you can't skip. Check the vendor every level.")),
  O("Nightwalker", "u", 5, 66, ("10% de movimento (+10% em Stealth) e 20–30% de dano em Ambush: feita para o ciclo do Shroud. Opção nossa.", "10% movement (+10% while in Stealth) and 20–30% damage with Ambushing Skills: made for the Shroud loop. Our option.")),
  O("Wanderlust", "u", 11, 70, ("20% de movimento e você ignora Slow. Pede 17 de Inteligência.", "20% movement and you ignore Slows. Needs 17 Intelligence.")),
  O("Beetlebite", "u", 16, 77, ("15–20% de movimento e 5–7 a 10–14 de físico em todo ataque, algo que bota nenhuma rare tem. Opção nossa para a campanha.", "15–20% movement and 5–7 to 10–14 physical on every attack, which no rare boots can have. Our campaign option.")),
  O(L("Botas rares com 25% de movimento e vida", "Rare boots with 25% movement and life"), "r", 46, 84, ("25% de movimento exige item de nível 46. Some vida e as resistências que faltarem.", "25% movement needs item level 46. Add life and whatever resistances you're missing."), cost="cheap"),
  O(L("Daggerfoot Shoes rare com 30% de movimento", "Rare Daggerfoot Shoes with 30% movement"), "r", 80, 92, ("A bota do autor nos mapas: movimento, 140+ de vida e resistências. Vale Verisium Reforging para ganhar Runic Ward.", "The author's map boots: movement, 140+ life and resistances. Verisium Reforging them for Runic Ward is worth it."), cost="value"),
  O("Duskblight", "u", 61, 89, ("20–25% de movimento, e 40–50% da Evasion também reduz dano de caos: a escolha final do autor, por centavos. Pede 45 de Força e 45 de Destreza.", "20–25% movement, and 40–50% of Evasion also reduces chaos damage: the author's final pick, for pennies. Needs 45 Strength and 45 Dexterity.")),
 ],
 "amulet": [
  O(L("Qualquer amuleto com vida ou atributos", "Any amulet with life or attributes"), "r", 1, 35, ("Preenche o slot. Um Amber Amulet (nível 8) dá a Força que as peças de Armour pedem.", "Fills the slot. An Amber Amulet (level 8) gives the Strength that Armour pieces ask for.")),
  O(L("Amuleto com +1 em skills de projétil", "Amulet with +1 projectile skills"), "r", 5, 60, ("Existe desde item de nível 5: sobe o Ethereal Knives e, depois, o Whirling Blades.", "Exists from item level 5: raises Ethereal Knives and, later, Whirling Blades.")),
  O(L("Amuleto com 30+ de Spirit", "Amulet with 30+ Spirit"), "r", 16, 82, ("30–33 de Spirit já existe em item de nível 16 (38–42 no 33): é uma Herald a mais antes da quest do 40.", "30–33 Spirit already exists at item level 16 (38–42 at 33): one extra Herald before the level 40 quest."), cost="cheap"),
  O(L("Solar Amulet com Spirit e +2 de projétil", "Solar Amulet with Spirit and +2 projectile"), "r", 41, 92, ("Alvo do autor: Spirit no implícito e no prefixo, +2 em skills de projétil (item de nível 41) e crítico.", "The author's target: Spirit on the implicit and the prefix, +2 projectile skills (item level 41) and crit."), cost="value"),
  O(L("Solar Amulet com +3 de projétil e 47+ de Spirit", "Solar Amulet with +3 projectile and 47+ Spirit"), "r", 75, 98, ("O teto do slot: +3 só existe em item de nível 75+. Complete com vida, crítico e dano crítico.", "The slot's ceiling: +3 only exists at item level 75+. Fill the rest with life, crit chance and crit damage."), cost="lux"),
 ],
 "ring": [
  O(L("Dois Iron Ring com físico", "Two Iron Rings with physical"), "r", 1, 48, ("O implícito já soma físico aos ataques. Procure mais “Adds Physical Damage to Attacks”.", "The implicit already adds physical to attacks. Look for more “Adds Physical Damage to Attacks”.")),
  O("Blackheart", "u", 1, 58, ("4–6 a 8–10 de dano de caos por ataque e um pouco de regeneração. O caos também entra na conta do Poison.", "4–6 to 8–10 chaos damage per attack and a little regeneration. Chaos also counts towards Poison.")),
  O(L("Anéis de resistência com físico e Leech", "Resistance rings with physical and Leech"), "r", 21, 74, ("Topaz, Ruby ou Sapphire conforme a resistência que falta, com físico adicionado e Life Leech (o de 6% começa em item de nível 21).", "Topaz, Ruby or Sapphire for whichever resistance you lack, with added physical and Life Leech (the 6% tier starts at item level 21).")),
  O("Death Rush", "u", 26, 73, ("5% de Life Leech e Onslaught por 4 s a cada morte: velocidade no clear. Perde valor no boss.", "5% Life Leech and Onslaught for 4 s on every kill: clear speed. Loses value on bosses.")),
  O(L("Anéis rares com vida, físico e Leech", "Rare rings with life, physical and Leech"), "r", 46, 85, ("Amethyst (caos) e Prismatic (todas as resistências): vida, físico adicionado, Leech de vida num e de mana no outro.", "Amethyst (chaos) and Prismatic (all resistances): life, added physical, life Leech on one and mana Leech on the other."), cost="cheap"),
  O(L("Anéis rares com Swift Alloy", "Rare rings with Swift Alloy"), "r", 65, 93, ("Vida, físico adicionado e atributos, e por cima 7–9% de velocidade de ataque, que em anel só vem do Swift Alloy (ele troca um mod existente).", "Life, added physical and attributes, plus 7–9% attack speed, which on rings only comes from a Swift Alloy (it replaces an existing mod)."), cost="value"),
 ],
 "belt": [
  O(L("Rawhide Belt com vida ou Força", "Rawhide Belt with life or Strength"), "r", 1, 45, ("Força dá vida e deixa você vestir as peças de Armour do começo.", "Strength gives life and lets you wear the early Armour pieces.")),
  O("Byrnabas", "u", 14, 70, ("+30% ou mais de frio e de raio, mana e regeneração; você não pode ser Shocked nem Chilled.", "+30% or more cold and lightning, mana and regeneration; you can't be Shocked or Chilled.")),
  O(L("Plate Belt com vida e resistências", "Plate Belt with life and resistances"), "r", 25, 76, ("O cinto do autor do 25 aos mapas: vida, Força e as resistências que faltarem.", "The author's belt from 25 into maps: life, Strength and whatever resistances you're missing.")),
  O("Ryslatha's Coil", "u", 31, 80, ("+80–100 de vida e 30–38% MAIS dano físico máximo de ataque (30% menos no mínimo): as adagas têm faixa larga, então o Impale médio sobe. Opção nossa.", "+80–100 life and 30–38% MORE maximum Physical Attack Damage (30% less minimum): daggers have a wide range, so the average Impale goes up. Our option.")),
  O(L("Plate Belt rare com 100+ de vida", "Rare Plate Belt with 100+ life"), "r", 46, 84, ("Vida alta, Força e duas resistências. 140+ de vida a partir de item de nível 60.", "High life, Strength and two resistances. 140+ life from item level 60."), cost="cheap"),
  O("Mageblood", "u", 55, 99, ("Luxo de fim de liga. O autor quer o maior número de efeitos repetidos nesta ordem: Diamond, Silver, Jade, Stibnite, Sulphur, Quicksilver, Gold e, por último, resistências.", "End-of-league luxury. The author wants as many copies of the same effect as possible in this order: Diamond, Silver, Jade, Stibnite, Sulphur, Quicksilver, Gold and, last, resistances.")),
 ],
 "charm": [
  O(L("Sapphire, Topaz ou Ruby Charm", "Sapphire, Topaz or Ruby Charm"), "r", 5, 45, ("Finn dá uma no Ato 1, mas o slot só abre com o Medallion (Valley of the Titans, ~21). Use a do elemento que mais machuca no ato.", "Finn gives you one in Act 1, but the slot only opens with the Medallion (Valley of the Titans, ~21). Use the element that hurts most in the act.")),
  O(L("Thawing e Staunching Charm", "Thawing and Staunching Charm"), "r", 18, 62, ("Freeze e sangramento são o que mais mata quem joga perto dos inimigos.", "Freeze and bleeding are what kill melee-range characters most.")),
  O("Sanguis Heroum", "u", 18, 76, ("Tira o sangramento, cria Consecrated Ground e recarrega sozinha com o tempo.", "Removes bleeding, creates Consecrated Ground and recharges by itself over time.")),
  O("Arakaali's Gift", "u", 24, 80, ("Ao ser envenenado, recupera vida igual a 40–60% do que o seu flask de mana recupera.", "When you're Poisoned, it recovers Life equal to 40–60% of your Mana Flask's recovery.")),
  O("Nascent Hope", "u", 12, 84, ("Tira o Freeze, recomeça a recarga do Energy Shield e ganha carga ao matar.", "Removes Freeze, restarts Energy Shield recharge and gains charges on kill.")),
 ],
 "flask": [
  O(L("Life e Mana Flask do vendor", "Vendor Life and Mana Flasks"), "r", 1, 45, ("Troque a base assim que o nível deixar: 4, 10, 16, 23, 30.", "Upgrade the base as soon as your level allows: 4, 10, 16, 23, 30.")),
  O(L("Gargantuan Life e Mana Flask", "Gargantuan Life and Mana Flask"), "r", 40, 76, ("As bases do autor do 41 em diante. O Shroud com três suportes gasta mana de verdade.", "The author's bases from 41 on. Shroud with three supports really does eat mana.")),
  O("Lavianga's Spirits", "u", 49, 90, ("A mana do flask fica sempre ativa, sem apertar nada (com 70–80% menos recuperação). O autor recomenda para acabar com o problema de mana.", "The mana flask effect is always on, with nothing to press (at 70–80% less recovery). The author recommends it to end mana problems.")),
  O(L("Ultimate Life Flask", "Ultimate Life Flask"), "r", 60, 82, ("Última base comum de Life Flask (nível 60).", "The last regular Life Flask base (level 60)."), cost="cheap"),
 ],
}
SLOT_OPTS = ["dagger", "dagger_off", "dagger2", "helmet", "body", "gloves", "boots", "amulet", "ring", "belt", "charm", "flask"]
