# -*- coding: utf-8 -*-
# Oficina de crafting do Whirling Viper (executado dentro de bdata.py: usa L, BOOK). Tiers e ilvl do cache do PoE2DB (tools/dl/web/mods_*.json).
# Só as peças em que vale gastar currency: a adaga de físico, a adaga do Set 2 (Poison), o amuleto, os anéis, o capacete de Energy Shield e as botas.
import craftkit
K = craftkit.Kit(BOOK); S = K.S; P, X, DS, DP, C = K.P, K.X, K.D, K.DP, K.C

CK_ITEMS = [
 K.item("dagger", L("Adaga de físico (Set 1)", "Physical dagger (Set 1)"), "Daggers", L("Físico adicionado e % de físico: é o número que o Impale guarda.", "Added physical and % physical: it's the number the Impale stores."),
        L("Obsidian Dagger (33) na campanha; Midnight Dirk (74) nos mapas.", "Obsidian Dagger (33) in the campaign; Midnight Dirk (74) in maps."),
        L("Campanha: os dois mods de físico em qualquer tier. Mapas: 155%+ e “Adds 16+”, com crítico.", "Campaign: both physical mods at any tier. Maps: 155%+ and “Adds 16+”, with crit."),
        L("+ nível de Melee Skills ajuda só o Viper Strike e o Dagger Stab: não sobe o Whirling Blades, que é skill de projétil.", "+ levels of Melee Skills only help Viper Strike and Dagger Stab: they don't raise Whirling Blades, which is a Projectile skill."),
        ["Adds .* Physical Damage$", "increased Physical Damage$", "Critical Hit Chance$", "Maximum Impales", "Level of all Attack Skills", "increased Attack Speed"], ["Viper's Pledge", "Seske's Spoon"]),
 K.item("dagger2", L("Cinquedea (Set 2)", "Cinquedea (Set 2)"), "Daggers", L("Velocidade de ataque e magnitude de Damaging Ailments: esta adaga só extrai e envenena.", "Attack speed and Damaging Ailment magnitude: this dagger only extracts and poisons."),
        L("Cinquedea (nível 61), duas iguais.", "Cinquedea (level 61), two of the same."), L("20%+ de velocidade e 20%+ de magnitude já resolvem.", "20%+ speed and 20%+ magnitude already do the job."),
        L("Não pague por físico aqui: o Impale já guardou o dano da adaga do Set 1.", "Don't pay for physical here: the Impale already stored the Set 1 dagger's damage."),
        ["increased Attack Speed", "Damaging Ailments", "Ailments you inflict"]),
 K.item("amulet", L("Amuleto", "Amulet"), "Amulets", L("Spirit para as reservas e + nível de skills de projétil.", "Spirit for the reservations and + projectile skill levels."), L("Solar Amulet (nível 30, Spirit no implícito).", "Solar Amulet (level 30, Spirit on the implicit)."),
        L("38+ de Spirit e +2 de projétil. O +3 é luxo.", "38+ Spirit and +2 projectile. +3 is a luxury."), L("O +2 só existe em item de nível 41+ e o +3 em 75+: confira o nível do item antes de gastar.", "+2 only exists at item level 41+ and +3 at 75+: check the item level before spending."),
        ["to Spirit$", "Level of all Projectile", "Critical Hit Chance$", "to maximum Life$"]),
 K.item("rings", L("Anéis", "Rings"), "Rings", L("Físico adicionado, vida, Leech e resistências.", "Added physical, life, Leech and resistances."), L("Amethyst Ring (caos) e Prismatic Ring (todas).", "Amethyst Ring (chaos) and Prismatic Ring (all)."),
        L("Físico + vida + duas resistências.", "Physical + life + two resistances."), L("Velocidade de ataque em anel só vem do Swift Alloy, que remove um mod ao acaso.", "Attack speed on rings only comes from a Swift Alloy, which removes a random mod."),
        ["Physical Damage to Attacks", "to maximum Life$", "Leech", "increased Attack Speed", "Resistance$"], ["Death Rush", "Blackheart"]),
 K.item("helmet", L("Capacete", "Helmet"), "Helmets_int", L("Energy Shield puro e crítico.", "Pure Energy Shield and crit."), L("Jade Tiara (nível 50, 71 de Inteligência).", "Jade Tiara (level 50, 71 Intelligence)."),
        L("% de Energy Shield + crítico + uma resistência.", "% Energy Shield + crit + one resistance."), L("O nó Subterfuge Mask conta o Energy Shield do capacete: a base só de Inteligência é a que rende mais.", "The Subterfuge Mask notable counts helmet Energy Shield: an Intelligence-only base pays the most."),
        ["increased Energy Shield$", "to maximum Energy Shield$", "Critical Hit Chance$", "to maximum Life$", "Resistance$"]),
 K.item("boots", L("Botas", "Boots"), "Boots_dex_int", L("Movimento primeiro, depois vida e resistências.", "Movement first, then life and resistances."), L("Base de Destreza/Inteligência; Daggerfoot Shoes (80) no fim.", "Dexterity/Intelligence base; Daggerfoot Shoes (80) at the end."),
        L("25% no 46, 30% no 65.", "25% at 46, 30% at 65."), L("35% só existe em item de nível 82.", "35% only exists at item level 82."), ["Movement Speed", "to maximum Life$", "increased Evasion and Energy Shield", "Resistance$"], ["Beetlebite", "Wanderlust", "Duskblight"]),
]
CK_DETAIL = {
 "dagger": dict(
  base=L("Midnight Dirk branca, item de nível 75+ (82 para o melhor tier de % de físico). Na campanha, qualquer Obsidian Dagger.", "White Midnight Dirk, item level 75+ (82 for the best % physical tier). In the campaign, any Obsidian Dagger."),
  targets=[[P, "(155–169)% increased Physical Damage", 75], [P, "Adds (21–31) to (36–53) Physical Damage", 65], [X, "(47–56)% increased Critical Hit Chance", 59], [DS, "You can apply +(20–30) Maximum Impales on targets", 65], [X, "+2 to Level of all Attack Skills (Perfect Essence of Battle)", 72]],
  mats=["Orb of Transmutation", "Orb of Augmentation", "Regal Orb", "Exalted Orb", "Omen of Sinistral Exaltation", "Omen of Dextral Exaltation", "Preserved Jawbone", "Omen of the Liege", "Omen of Abyssal Echoes", "Perfect Essence of Battle", "Artificer's Orb", "Blacksmith's Whetstone"],
  cheap=[K.trade("Dagger · Adds Physical Damage · % increased Physical Damage", "Na campanha, compare pelo dano físico total da adaga.", "In the campaign, compare by the dagger's total physical damage.")],
  value=[S(L("Comece pelo físico", "Start with physical"), L("Base branca → Transmutation + Augmentation até sair físico adicionado ou % de físico → Regal.", "White base → Transmutation + Augmentation until added or % physical → Regal."), L("Saiu só acerto ou elemento: troque de base, elas custam pouco.", "Only accuracy or elements: swap the base, they're cheap.")),
         K.side_exalt("p", "o segundo mod de físico", "the second physical mod"), K.side_exalt("s", "chance de crítico", "critical hit chance"), K.quality("Blacksmith's Whetstone")],
  lux=[K.desecrate("Preserved Jawbone", "Omen of the Liege", "“+20 a 30 Maximum Impales on targets”", "“+20 to 30 Maximum Impales on targets”"),
       S(L("+2 em Attack Skills", "+2 Attack Skills"), L("Perfect Essence of Battle (~0,1 Divine) remove um mod ao acaso e adiciona +2 em todas as Attack Skills como sufixo. Não funciona se o item já usou uma Essence of Abrasion: só cabe um mod crafted.", "Perfect Essence of Battle (~0.1 Divine) removes a random mod and adds +2 to all Attack Skills as a suffix. It fails if the item already used an Essence of Abrasion: only one crafted mod fits."), ""), K.divine]),
 "dagger2": dict(
  base=L("Duas Cinquedea brancas, item de nível 60+ (77 para 26–28% de velocidade).", "Two white Cinquedea, item level 60+ (77 for 26–28% speed)."),
  targets=[[X, "(23–25)% increased Attack Speed", 60], [X, "(20–30)% increased Magnitude of Damaging Ailments you inflict", 55], [X, "(31–45)% increased Magnitude of Damaging Ailments you inflict", 70]],
  mats=["Orb of Transmutation", "Orb of Augmentation", "Regal Orb", "Exalted Orb", "Omen of Dextral Exaltation", "Artificer's Orb", "Soul Core of Tacati"],
  cheap=[K.trade("Cinquedea · Attack Speed · Magnitude of Damaging Ailments")],
  value=[S(L("Velocidade no Magic", "Speed on the Magic item"), L("Transmutation + Augmentation até velocidade de ataque ou magnitude de ailment → Regal.", "Transmutation + Augmentation until attack speed or ailment magnitude → Regal."), ""), K.side_exalt("s", "o outro sufixo", "the other suffix"),
         S(L("Dois sockets, dois Tacati", "Two sockets, two Tacati"), L("Artificer's Orb abre o socket; cada Soul Core of Tacati numa arma dá 25% de magnitude de Poison (~0,3 Divine cada).", "An Artificer's Orb opens the socket; each Soul Core of Tacati on a weapon gives 25% Poison magnitude (~0.3 Divine each)."), "")],
  lux=[K.divine]),
 "amulet": dict(
  base=L("Solar Amulet branco, item de nível 54+ (75 para o +3).", "White Solar Amulet, item level 54+ (75 for the +3)."),
  targets=[[P, "+(47–50) to Spirit", 54], [X, "+3 to Level of all Projectile Skills (T2 +2)", "75 (41)"], [X, "(30–34)% increased Critical Hit Chance", 58], [P, "+(140–159) to maximum Life", 60]],
  mats=["Orb of Transmutation", "Orb of Augmentation", "Regal Orb", "Exalted Orb", "Greater Exalted Orb", "Omen of Sinistral Exaltation", "Omen of Dextral Exaltation", "Divine Orb"],
  cheap=[K.trade("Amulet · “+# to Spirit” ≥ 30 · Life", "Na campanha, 30 de Spirit já liga mais uma Herald.", "In the campaign, 30 Spirit already runs one more Herald.")],
  value=[S(L("Spirit no Magic", "Spirit on the Magic item"), L("Base branca → Transmutation/Augmentation até Spirit (prefixo) → Regal.", "White base → Transmutation/Augmentation until Spirit (prefix) → Regal."), ""), K.side_exalt("s", "+ nível de projéteis", "+ projectile levels")],
  lux=[K.divine]),
 "rings": dict(
  base=L("Amethyst Ring e Prismatic Ring, item de nível 60+ (75 para o melhor físico).", "Amethyst Ring and Prismatic Ring, item level 60+ (75 for the best physical)."),
  targets=[[P, "Adds (10–15) to (18–26) Physical Damage to Attacks", 65], [P, "+(120–139) to maximum Life", 54], [X, "Leech (7–7.9)% of Physical Attack Damage as Life", 38], [C, "(7–9)% increased Attack Speed (Swift Alloy)", 45]],
  mats=["Orb of Transmutation", "Orb of Augmentation", "Regal Orb", "Exalted Orb", "Omen of Sinistral Exaltation", "Omen of Dextral Exaltation", "Swift Alloy"],
  cheap=[K.trade("Ring · Adds Physical Damage to Attacks · Life · Resistance")],
  value=[S(L("Físico ou vida no Magic", "Physical or life on the Magic item"), L("Transmutation + Augmentation → Regal.", "Transmutation + Augmentation → Regal."), ""), K.alloy("Swift Alloy", "7–9% de velocidade de ataque (sufixo)", "7–9% attack speed (suffix)"), K.side_exalt("s", "resistências", "resistances")],
  lux=[K.divine]),
 "helmet": dict(
  base=L("Jade Tiara branca, item de nível 65+.", "White Jade Tiara, item level 65+."),
  targets=[[P, "(92–100)% increased Energy Shield", 65], [P, "+(61–73) to maximum Energy Shield", 60], [X, "(30–34)% increased Critical Hit Chance", 58], [X, "+(41–45)% to Fire Resistance", 82]],
  mats=["Orb of Transmutation", "Orb of Augmentation", "Regal Orb", "Exalted Orb", "Omen of Sinistral Exaltation", "Omen of Dextral Exaltation", "Armourer's Scrap"],
  cheap=[K.trade("Helmet (Energy Shield) · % increased Energy Shield · Critical Hit Chance · Resistance")],
  value=[S(L("% de Energy Shield no Magic", "% Energy Shield on the Magic item"), L("Base branca → Transmutation/Augmentation até % de Energy Shield → Regal.", "White base → Transmutation/Augmentation until % Energy Shield → Regal."), ""), K.side_exalt("s", "crítico e resistências", "crit and resistances"), K.quality("Armourer's Scrap")],
  lux=[K.divine]),
 "boots": dict(
  base=L("Botas de Destreza/Inteligência, item de nível 65+ (82 para 35%).", "Dexterity/Intelligence boots, item level 65+ (82 for 35%)."),
  targets=[[P, "30% increased Movement Speed", 65], [P, "+(140–159) to maximum Life", 60], [X, "+(41–45)% to Fire Resistance", 82], [X, "+(41–45)% to Cold Resistance", 82]],
  mats=["Orb of Transmutation", "Orb of Augmentation", "Regal Orb", "Exalted Orb", "Omen of Sinistral Exaltation", "Omen of Dextral Exaltation"],
  cheap=[K.trade("Boots (Evasion/ES) · Movement Speed ≥ 25 · Life ≥ 60")],
  value=[S(L("Movimento no Magic", "Movement on the Magic item"), L("Base branca → Transmutation/Augmentation até Movement Speed → Regal.", "White base → Transmutation/Augmentation until Movement Speed → Regal."), ""), K.side_exalt("s", "resistências", "resistances")],
  lux=[K.divine]),
}
CRAFT_KIT = dict(items=CK_ITEMS, detail=CK_DETAIL)
