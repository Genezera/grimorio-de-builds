# -*- coding: utf-8 -*-
# Oficina de crafting do Flash Step Eviscerate (executado dentro de bdata.py: usa L, BOOK). Tiers e ilvl do cache do PoE2DB (tools/dl/web/mods_*.json).
# Só as peças em que vale gastar currency: a espada, luvas e amuleto (+ nível de Melee), capacete, botas e body.
import craftkit
K = craftkit.Kit(BOOK); S = K.S; P, X, DS, DP, C = K.P, K.X, K.D, K.DP, K.C

CK_ITEMS = [
 K.item("sword", L("Espada de duas mãos", "Two-handed sword"), "Two_Hand_Swords", L("Dano físico da arma e + níveis de Melee: é daqui que sai quase todo o dano da Eviscerate.", "Weapon physical damage and + Melee levels: almost all of Eviscerate's damage comes from here."),
        L("Greatsword ilvl 82 no endgame; antes disso, a base do seu nível (Arming 45, Montante 56, Regalia 58).", "Ilvl 82 Greatsword in endgame; before that, the base of your level (Arming 45, Montante 56, Regalia 58)."),
        L("Pare com % de dano físico alto + físico adicionado + níveis de Melee. Velocidade é bônus.", "Stop with high % physical damage + added physical + Melee levels. Speed is a bonus."),
        L("Não gaste currency em espada antes do 41: Shiversting (5) e Edge of Confluence (27) custam quase nada. Entre 65 e 80, compare com a Sable Edge antes de craftar.", "Don't spend currency on a sword before 41: Shiversting (5) and Edge of Confluence (27) cost almost nothing. Between 65 and 80, compare with Sable Edge before crafting."),
        ["increased Physical Damage$", "^Adds .* Physical Damage$", "Level of all Melee", "increased Attack Speed", "to Accuracy Rating", "Physical Damage as Life"], ["Sable Edge"]),
 K.item("gloves", L("Luvas", "Gloves"), "Gloves_str_dex", L("+2 níveis de Melee, vida e resistências.", "+2 Melee levels, life and resistances."), L("Base Str/Dex: Doubled Gauntlets (33), Blacksteel Gauntlets (80). O autor também usa Massive Mitts (80), que é só de Armour.", "Str/Dex base: Doubled Gauntlets (33), Blacksteel Gauntlets (80). The author also uses Massive Mitts (80), which is Armour only."),
        L("+2 de Melee + vida + uma resistência.", "+2 Melee + life + one resistance."), L("+2 de Melee já existe no ilvl 41: não espere o endgame para procurar.", "+2 Melee already exists at ilvl 41: don't wait for endgame to look for it."),
        ["Level of all Melee", "to maximum Life$", "increased Armour and Evasion$", "Physical Damage to Attacks", "increased Attack Speed", "Resistance$"], ["Jarngreipr", "Deathblow"]),
 K.item("amulet", L("Amuleto", "Amulet"), "Amulets", L("+ níveis de Melee, vida e Spirit.", "+ Melee levels, life and Spirit."), L("Jade Amulet (Destreza) ou Gold Amulet, ilvl 75+ para +3.", "Jade Amulet (Dexterity) or Gold Amulet, ilvl 75+ for +3."),
        L("+3 de Melee + vida; 39+ de Spirit só se for usar The Fallen Formation.", "+3 Melee + life; 39+ Spirit only if you'll use The Fallen Formation."), L("Faça o anoint por último: Honed Blade é o barato, Fervour (+1 Frenzy Charge) é o objetivo.", "Anoint last: Honed Blade is the cheap one, Fervour (+1 Frenzy Charge) is the goal."),
        ["Level of all Melee", "to maximum Life$", "to Spirit$", "to all Attributes"], ["Idol of Uldurn"]),
 K.item("helmet", L("Capacete", "Helmet"), "Helmets_str_dex", L("Vida, Armour e Evasion, resistências.", "Life, Armour and Evasion, resistances."), L("Base Str/Dex: Shielded (33), Cryptic (70), Gladiatorial (80).", "Str/Dex base: Shielded (33), Cryptic (70), Gladiatorial (80)."),
        L("Vida + % de Armour e Evasion + duas resistências.", "Life + % Armour and Evasion + two resistances."), L("Do 51 até ter o Atalui's Bloodletting, o Blood Price é a escolha do autor: não crafte capacete nesse intervalo.", "From 51 until you own Atalui's Bloodletting, Blood Price is the author's pick: don't craft a helmet in that window."),
        ["to maximum Life$", "increased Armour and Evasion$", "Resistance$"], ["Blood Price", "The Honoured Dead"]),
 K.item("boots", L("Botas", "Boots"), "Boots_str_dex", L("Movimento primeiro, depois vida e resistências.", "Movement first, then life and resistances."), L("Base Str/Dex: Stacked (33), Veteran (65), Blacksteel (80).", "Str/Dex base: Stacked (33), Veteran (65), Blacksteel (80)."),
        L("30% de movimento + vida + resistência.", "30% movement + life + resistance."), L("35% de movimento só existe no ilvl 82.", "35% movement only exists at ilvl 82."), ["increased Movement Speed", "to maximum Life$", "increased Armour and Evasion$", "Resistance$"], ["Birth of Fury"]),
 K.item("body", "Body Armour", "Body_Armours_str_dex", L("Vida alta, Armour e Evasion.", "High life, Armour and Evasion."), L("Dastard Armour (nível 65) ou outra base Str/Dex, com ilvl 75+.", "Dastard Armour (level 65) or another Str/Dex base, at ilvl 75+."),
        L("Vida + % de Armour e Evasion + duas resistências.", "Life + % Armour and Evasion + two resistances."), L("É a ponte até a Morior Invictus: não gaste mais do que ela custa.", "It's the bridge to Morior Invictus: don't spend more than it costs."), ["to maximum Life$", "increased Armour and Evasion$", "to Spirit$", "Resistance$"], ["Belly of the Beast", "Morior Invictus"]),
]
_BASIC = ["Orb of Transmutation", "Orb of Augmentation", "Regal Orb", "Exalted Orb", "Omen of Sinistral Exaltation", "Omen of Dextral Exaltation"]
CK_DETAIL = {
 "sword": dict(
  base=L("Greatsword branca ilvl 82 (nível 73, 81–190 de dano físico).", "White ilvl 82 Greatsword (level 73, 81–190 physical damage)."),
  targets=[[P, "(170–179)% increased Physical Damage", 82], [P, "Adds (34–51) to (58–86) Physical Damage", 75], [P, "(75–79)% increased Physical Damage / +(175–200) to Accuracy Rating", 81], [X, "+5 to Level of all Melee Skills (T2 +4)", "81 (55)"], [X, "(26–28)% increased Attack Speed", 77]],
  mats=_BASIC + ["Artificer's Orb", "Blacksmith's Whetstone", "Greater Iron Rune", "Divine Orb"],
  cheap=[K.trade("Two Hand Sword · Physical DPS · Level of all Melee Skills", "Ordene por Physical DPS: para a Eviscerate é o número que importa na arma.", "Sort by Physical DPS: for Eviscerate that's the weapon number that matters.")],
  value=[S(L("Dano físico no Magic", "Physical damage on the Magic item"), L("Base branca → Transmutation + Augmentation até % de dano físico ou físico adicionado → Regal.", "White base → Transmutation + Augmentation until % physical damage or added physical → Regal."), L("Saiu só mod ruim: recomece com outra base branca.", "Only bad mods: start over with another white base.")),
         K.side_exalt("p", "dano físico", "physical damage"), K.side_exalt("s", "+ níveis de Melee ou velocidade", "+ Melee levels or speed"), K.quality("Blacksmith's Whetstone", "")],
  lux=[K.divine]),
 "gloves": dict(
  base=L("Luvas Str/Dex, ilvl 41+ para +2 de Melee.", "Str/Dex gloves, ilvl 41+ for +2 Melee."),
  targets=[[X, "+2 to Level of all Melee Skills", 41], [P, "+(140–159) to maximum Life", 60], [P, "(92–100)% increased Armour and Evasion", 65], [P, "Adds (12–19) to (22–32) Physical Damage to Attacks", 75], [X, "+(41–45)% to Fire Resistance", 82]],
  mats=_BASIC + ["Armourer's Scrap"],
  cheap=[K.trade("Gloves (Armour/Evasion) · +2 to Level of all Melee Skills · Life ≥ 80")],
  value=[S(L("Nível de Melee no Magic", "Melee level on the Magic item"), L("Transmutation/Augmentation até + nível de Melee → Regal.", "Transmutation/Augmentation until + Melee level → Regal."), ""), K.side_exalt("p", "vida e Armour/Evasion", "life and Armour/Evasion"), K.side_exalt("s", "resistências", "resistances")],
  lux=[K.divine]),
 "amulet": dict(
  base=L("Jade ou Gold Amulet, ilvl 75+ para +3 de Melee (41+ para +2).", "Jade or Gold Amulet, ilvl 75+ for +3 Melee (41+ for +2)."),
  targets=[[X, "+3 to Level of all Melee Skills (T2 +2)", "75 (41)"], [P, "+(140–159) to maximum Life", 60], [P, "+(47–50) to Spirit", 54], [X, "+(23–24) to all Attributes", 82]],
  mats=_BASIC + ["Greater Exalted Orb", "Divine Orb"],
  cheap=[K.trade("Amulet · Level of all Melee Skills ≥ 2 · Life ≥ 80", "Depois faça o anoint: Honed Blade (Guilt, Disgust e Ire) é o barato do autor.", "Then anoint it: Honed Blade (Guilt, Disgust and Ire) is the author's cheap one.")],
  value=[S(L("Nível de Melee no Magic", "Melee level on the Magic item"), L("Transmutation/Augmentation até + nível de Melee → Regal.", "Transmutation/Augmentation until + Melee level → Regal."), ""), K.side_exalt("p", "vida ou Spirit", "life or Spirit"),
         S(L("Anoint: Fervour", "Anoint: Fervour"), L("Fear, Guilt e Isolation dão Fervour: +1 no máximo de Frenzy Charges, ou seja, mais 3 golpes por Eviscerate. Deixe para o amuleto que você vai manter.", "Fear, Guilt and Isolation give Fervour: +1 maximum Frenzy Charge, meaning 3 more Strikes per Eviscerate. Save it for the amulet you'll keep."), "")],
  lux=[K.divine]),
 "helmet": dict(
  base=L("Capacete Str/Dex ilvl 65+.", "Str/Dex helmet ilvl 65+."),
  targets=[[P, "+(160–179) to maximum Life", 65], [P, "(92–100)% increased Armour and Evasion", 65], [X, "+(41–45)% to Lightning Resistance", 82], [X, "+(24–27)% to Chaos Resistance", 81]],
  mats=_BASIC + ["Armourer's Scrap"],
  cheap=[K.trade("Helmet (Armour/Evasion) · Life ≥ 100 · Total Resistance ≥ 60")],
  value=[S(L("Vida no Magic", "Life on the Magic item"), L("Transmutation/Augmentation até vida → Regal.", "Transmutation/Augmentation until life → Regal."), ""), K.side_exalt("s", "resistências", "resistances")],
  lux=[K.divine]),
 "boots": dict(
  base=L("Botas Str/Dex ilvl 65 (30%) ou 82 (35%).", "Str/Dex boots ilvl 65 (30%) or 82 (35%)."),
  targets=[[P, "35% increased Movement Speed (T2 30%)", "82 (65)"], [P, "+(140–159) to maximum Life", 60], [P, "(92–100)% increased Armour and Evasion", 65], [X, "+(41–45)% to Cold Resistance", 82]],
  mats=_BASIC + ["Armourer's Scrap"],
  cheap=[K.trade("Boots (Armour/Evasion) · Movement Speed ≥ 25 · Life ≥ 80")],
  value=[S(L("Movimento no Magic", "Movement on the Magic item"), L("Transmutation/Augmentation até Movement Speed → Regal.", "Transmutation/Augmentation until Movement Speed → Regal."), ""), K.side_exalt("p", "vida", "life"), K.side_exalt("s", "resistências", "resistances")],
  lux=[K.divine]),
 "body": dict(
  base=L("Body Str/Dex ilvl 75+ (Dastard Armour).", "Str/Dex body ilvl 75+ (Dastard Armour)."),
  targets=[[P, "+(200–224) to maximum Life", 75], [P, "(101–110)% increased Armour and Evasion", 75], [P, "+(54–56) to Spirit", 65]],
  mats=_BASIC + ["Armourer's Scrap", "Artificer's Orb"],
  cheap=[K.trade("Body Armour (Armour/Evasion) · Life ≥ 120 · Total Resistance ≥ 60")],
  value=[S(L("Vida no Magic", "Life on the Magic item"), L("Transmutation/Augmentation até vida → Regal.", "Transmutation/Augmentation until life → Regal."), ""), K.side_exalt("p", "Armour e Evasion", "Armour and Evasion"), K.side_exalt("s", "resistências", "resistances")],
  lux=[K.divine]),
}
CRAFT_KIT = dict(items=CK_ITEMS, detail=CK_DETAIL)
