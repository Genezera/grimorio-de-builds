# -*- coding: utf-8 -*-
# Oficina de crafting do Radiant Grief Leveling (executado dentro de bdata.py: usa L, BOOK). Tiers e ilvl do cache do PoE2DB (tools/dl/web/mods_*.json).
# A build é quase toda de uniques. O kit cobre só o que serve de reserva para quem não vai comprar alguma peça: adaga (Ato 1), staff, amuleto, anéis, cinto e botas.
import craftkit
K = craftkit.Kit(BOOK); S = K.S; P, X, DS, DP, C = K.P, K.X, K.D, K.DP, K.C

_TRAP = L("Você vai trocar esta peça em poucas horas: pare no Regal. Exalted e Omen aqui saem mais caros que o unique da lista.", "You'll replace this piece in a few hours: stop at the Regal. Exalteds and Omens here cost more than the unique on the list.")
CK_ITEMS = [
 K.item("dagger", L("Adaga (só Ato 1)", "Dagger (Act 1 only)"), "Daggers", L("Dano adicionado e velocidade de ataque para a Viper Strike.", "Added damage and attack speed for Viper Strike."), L("Qualquer adaga branca do seu nível, duas delas.", "Any white dagger of your level, two of them."),
        L("Pare em dano físico ou de frio adicionado.", "Stop at added physical or cold damage."), L("As Winter's Bite custam centavos de Divine e dispensam craft: só crafte se elas não estiverem à venda.", "Winter's Bite costs a tiny fraction of a Divine and needs no crafting: only craft if none are for sale."),
        ["Adds .* Physical Damage$", "Adds .* Cold Damage$", "increased Attack Speed", "increased Physical Damage$"], ["Winter's Bite"]),
 K.item("staff", L("Staff (reserva da The Searing Touch)", "Staff (stand-in for The Searing Touch)"), "Staves", L("Dano ganho como fogo extra: é o mod de staff que vale para a Radiance.", "Damage gained as extra fire: it's the staff modifier that works for Radiance."), L("Staff branca do seu nível (ilvl 16 ou mais).", "White staff of your level (ilvl 16 or higher)."),
        L("Pare com Gain % of Damage as Extra Fire Damage.", "Stop at Gain % of Damage as Extra Fire Damage."), L("Spell Damage e + nível de Fire Spell não ajudam a Radiance: ela não é Spell. Só ajudam a Ember Fusillade.", "Spell Damage and + Fire Spell levels don't help Radiance: it isn't a Spell. They only help Ember Fusillade."),
        ["Extra Fire Damage$", "increased Flammability Magnitude", "Level of all Fire Spell", "increased Cast Speed", "to Intelligence$"], ["The Searing Touch"]),
 K.item("amulet", L("Amuleto", "Amulet"), "Amulets", L("Inteligência, Destreza e resistências: abrem a troca do 16 enquanto o Astramentis não chega.", "Intelligence, Dexterity and resistances: they open the swap at 16 while you wait for Astramentis."), L("Lapis Amulet (Inteligência) ou Jade Amulet (Destreza), bases de nível 8.", "Lapis Amulet (Intelligence) or Jade Amulet (Dexterity), level 8 bases."),
        L("Pare com um mod de atributo e um de resistência.", "Stop at one attribute modifier and one resistance."), _TRAP, ["to all Attributes$", "to Intelligence$", "to Dexterity$", "to all Elemental Resistances$", "to Spirit$", "to maximum Life$"], ["The Everlasting Gaze", "Astramentis", "Fireflower"]),
 K.item("rings", L("Anéis", "Rings"), "Rings", L("Dano de fogo, ou a resistência que faltar.", "Fire damage, or whatever resistance you're missing."), L("Ruby, Sapphire ou Topaz Ring, conforme a resistência que falta.", "Ruby, Sapphire or Topaz Ring, depending on the resistance you're missing."),
        L("Pare com % de dano de fogo ou duas resistências.", "Stop at % Fire Damage or two resistances."), L("Nunca tire a Blackflame depois do 20: ela é o maior bloco de Ignite Magnitude do conjunto depois da staff.", "Never take Blackflame off after 20: it's the set's biggest block of Ignite Magnitude after the staff."),
        ["increased Fire Damage$", "to all Attributes$", "to Fire Resistance$", "to Cold Resistance$", "to Lightning Resistance$", "to maximum Life$"], ["Blackheart", "Cracklecreep", "Blackflame"]),
 K.item("belt", L("Cinto", "Belt"), "Belts", L("Vida e resistências até a Solerai's Radiance.", "Life and resistances until Solerai's Radiance."), L("Qualquer cinto do seu nível.", "Any belt of your level."),
        L("Pare com vida e uma resistência.", "Stop at life and one resistance."), _TRAP, ["to maximum Life$", "to Lightning Resistance$", "to Cold Resistance$", "to Strength$"], ["Midnight Braid", "Byrnabas", "Solerai's Radiance"]),
 K.item("boots", L("Botas", "Boots"), "Boots_dex", L("Movimento: a build mata andando.", "Movement speed: the build kills by walking."), L("Bota de Destreza do seu nível; ilvl 33 já rola 20%.", "Dexterity boots of your level; ilvl 33 can already roll 20%."),
        L("Pare em 20% de movimento.", "Stop at 20% movement speed."), L("A Seven-League Step tem 40% no nível 1 e revende bem: compare antes de gastar currency.", "Seven-League Step has 40% at level 1 and resells well: compare before spending currency."),
        ["Movement Speed", "to maximum Life$", "to Fire Resistance$", "to Cold Resistance$", "to Lightning Resistance$"], ["Seven-League Step"]),
]
_MATS = ["Orb of Transmutation", "Orb of Augmentation", "Regal Orb"]


def _magic(pt, en):
    return S(L("Magic e Regal", "Magic, then Regal"), L(f"Base branca, Orb of Transmutation e Orb of Augmentation até sair {pt}. Se a peça ainda for durar 10 níveis ou mais, feche com um Regal Orb.", f"White base, Orb of Transmutation and Orb of Augmentation until you get {en}. If the piece will still last 10 levels or more, finish with a Regal Orb."),
             L("Não saiu? Outra base branca custa menos que insistir na mesma.", "Didn't get it? Another white base costs less than insisting on this one."))


CK_DETAIL = {
 "dagger": dict(base=L("Duas adagas brancas.", "Two white daggers."), targets=[[P, "Adds (6-9) to (10-16) Cold Damage", 16], [P, "Adds (4-6) to (7-11) Physical Damage", 8], [P, "Adds (3-5) to (6-9) Cold Damage", 8]], mats=_MATS,
  cheap=[K.trade("Winter's Bite", "Duas saem por uma fração de Divine.", "Two cost a fraction of a Divine.")], value=[_magic("dano adicionado", "added damage")], lux=[K.divine]),
 "staff": dict(base=L("Staff branca, ilvl 16 ou mais.", "White staff, ilvl 16 or higher."), targets=[[P, "Gain (31-36)% of Damage as Extra Fire Damage", 16], [P, "Gain (37-42)% of Damage as Extra Fire Damage", 33], [X, "(61-70)% increased Flammability Magnitude", 30]], mats=_MATS + ["Artificer's Orb"],
  cheap=[K.trade("Staff · Gain % of Damage as Extra Fire Damage", "Confira o requisito de nível: runas Greater sobem ele para 30.", "Check the level requirement: Greater Runes raise it to 30.")], value=[_magic("dano ganho como fogo extra", "damage gained as extra fire")], lux=[K.divine]),
 "amulet": dict(base=L("Lapis Amulet ou Jade Amulet branco.", "White Lapis Amulet or Jade Amulet."), targets=[[X, "+(9-12) to Intelligence", 11], [X, "+(9-12) to Dexterity", 11], [X, "+(5-7) to all Attributes", 11], [P, "+(30-33) to Spirit", 16]], mats=_MATS,
  cheap=[K.trade("Amulet · Intelligence · Dexterity", "Do nível 16 ao 23 qualquer rare com os dois atributos resolve.", "From level 16 to 23 any rare with both attributes does the job.")], value=[_magic("Inteligência, Destreza ou todos os atributos", "Intelligence, Dexterity or all attributes")], lux=[K.divine]),
 "rings": dict(base=L("Ruby, Sapphire ou Topaz Ring.", "Ruby, Sapphire or Topaz Ring."), targets=[[P, "(19-23)% increased Fire Damage", 33], [X, "+(8-10) to all Attributes", 22], [X, "+(21-25)% to Cold Resistance", 38], [X, "+(21-25)% to Lightning Resistance", 37]], mats=_MATS,
  cheap=[K.trade("Ring · Total Elemental Resistance · Life")], value=[_magic("dano de fogo ou a resistência que falta", "fire damage or the resistance you're missing")], lux=[K.divine]),
 "belt": dict(base=L("Cinto branco do seu nível.", "White belt of your level."), targets=[[P, "+(80-99) to maximum Life", 38], [X, "+(21-25)% to Lightning Resistance", 37], [X, "+(17-20) to Strength", 33]], mats=_MATS,
  cheap=[K.trade("Belt · Life · Resistance")], value=[_magic("vida", "life")], lux=[K.divine]),
 "boots": dict(base=L("Bota de Destreza branca, ilvl 33 ou mais.", "White Dexterity boots, ilvl 33 or higher."), targets=[[P, "20% increased Movement Speed", 33], [P, "+(80-99) to maximum Life", 38], [X, "+(21-25)% to Cold Resistance", 38]], mats=_MATS,
  cheap=[K.trade("Boots · Movement Speed ≥ 20 · Life")], value=[_magic("movimento", "movement speed")], lux=[K.divine]),
}
CRAFT_KIT = dict(items=CK_ITEMS, detail=CK_DETAIL)
