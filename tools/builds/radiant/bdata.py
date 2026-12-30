# -*- coding: utf-8 -*-
"""Duelist · Master at Arms: Radiant Grief Leveling (guia para upar um segundo personagem, serve em qualquer classe).

Fonte: guia da Allie no Mobalytics (tools/dl/radiant_source.json, atualizado em 28/12/2026). Ela dá as skills, os itens e a árvore em três etapas (Act 1, Level 16 to Act 4, Act 5 & 6)
e termina no 65. O que é NOSSO: a divisão em seis fases, a ordem dos 86 pontos da árvore depois de Burn Away, o plano de atributos, os itens de reserva (gear_opts.py) e a fase 66–100, que só
diz para sair daqui. Níveis de gem e descrições: Path of Building; requisitos de item: poe.ninja, PoE2DB e RePoE; preços: poe.ninja (nada é digitado à mão: ver _price)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
import common

BOOK = common.Book(); L, G, U, T = BOOK.L, BOOK.G, BOOK.U, BOOK.T; EN_PAIRS = BOOK.EN_PAIRS; BOOK.common_pairs()
V, VAR = common.variants("radiant")

GUIDE_URL = "https://mobalytics.gg/poe-2/builds/allie-s-all-class-radiant-grief-leveling-guide"
POB_URL = "https://pobb.in/LRqDIycGV5-v"

CONFIG = dict(dir="radiant", build="radiant", store="radiant1", emoji="🔥", pill="Duelist · Master at Arms",
              fonts="family=Cinzel:wght@500;700;900&family=Oxanium:wght@500;600;700&family=Exo+2:ital,wght@0,400;0,500;0,600;1,400")
TXT = {
 "pt": dict(TITLE="Radiant Grief Leveling", DESC="Guia interativo para upar qualquer classe do nível 1 ao 65 com a Radiant Grief: a Radiance incendeia tudo em volta enquanto você corre. Exemplo na Duelist Master at Arms. Path of Exile 2",
            H1S="Do nível 1 ao 65 correndo · adagas no Ato 1, Radiance no resto · serve em qualquer classe", H1="Radiant Grief Leveling",
            LEAD="Guia para upar um segundo personagem quando você já tem alguns Divines. Você joga de adaga até o 16, veste a Radiant Grief e daí em diante a aura dela incendeia tudo em volta enquanto você corre até o fim da campanha. No 65 você revende os itens e troca de guia. Diga seu nível e o que já comprou, e a página mostra o próximo passo."),
 "en": dict(TITLE="Radiant Grief Leveling", DESC="Interactive guide to level any class from 1 to 65 with Radiant Grief: Radiance Ignites everything around you while you run. Shown on a Duelist Master at Arms. Path of Exile 2",
            H1S="Level 1 to 65 at a run · daggers in Act 1, Radiance for the rest · works on any class", H1="Radiant Grief Leveling",
            LEAD="A guide to level a second character once you have a few Divines to spare. You play daggers until 16, put on Radiant Grief, and from then on its aura Ignites everything around you while you run to the end of the campaign. At 65 you resell the items and switch guides. Enter your level and what you already bought, and the page shows the next step."),
}
TABS = [["agora", "Agora", "Now"], ["meu", "Meu personagem", "My character"], ["mech", "Radiance & Compras", "Radiance & Shopping"], ["rota", "Rota 1→100", "Route 1→100"],
        ["skills", "Skills & Supports", "Skills & Supports"], ["gear", "Itens", "Items"], ["uniques", "Uniques", "Uniques"], ["arvore", "Árvore de Passivas", "Passive Tree"],
        ["asc", "Ascendência", "Ascendancy"], ["quests", "Quests", "Quests"], ["tricks", "Truques", "Tricks"], ["diag", "Diagnóstico", "Troubleshooting"], ["fontes", "Fontes", "Sources"]]

CLASS, ASC, START = "Duelist", "Master at Arms", 50986
ORDER = ["a1", "a2", "a3", "a4", "a5", "maps"]
VMAP = {"a1": "A1", "a2": "A2", "a3": "A3", "a4": "A4", "a5": "A5", "maps": "Fim"}
FULLMAP = {k: k for k in ORDER}
CHEAPMAP = {"a1": "a1", "a2": "a2", "a3": "a3", "a4": "a4", "a5": "a4", "maps": "a5"}
PHASE_ACT = {"a1": 1, "a2": 2, "a3": 3, "a4": 4, "a5": 6, "maps": 6}
ITEM_NOTE = {}


# ------------------------------------------------------------------ preços: sempre da coleta (dl/eco_*.json e dl/ex_*.json), nunca escritos à mão
def _currency():
    out = {}
    for f in ("Currency", "Runes", "SoulCores", "Delirium"):
        with open(os.path.join(HERE, "..", "..", "dl", f"ex_{f}.json"), encoding="utf-8") as h: d = json.load(h)
        names = {i["id"]: i["name"] for i in d.get("items", [])}
        for l in d["lines"]: out[names.get(l["id"], l["id"])] = l["primaryValue"]
    return out


CUR = _currency()
PRICE_DAY = common.release.current()["prices"]


def _price(name, n=1):
    return n * (common.ECO[name]["price"] if name in common.ECO else CUR[name])


def _num(x):
    return "menos de 0,01" if x < .01 else f"{x:.2f}".replace(".", ","), "under 0.01" if x < .01 else f"{x:.2f}"


def div(x, unit=True):
    """Texto de preço nos dois idiomas."""
    pt, en = _num(x)
    return L(f"~{pt} Div" if pt[0].isdigit() and unit else pt + (" Div" if unit else ""), f"~{en} Div" if en[0].isdigit() and unit else en + (" Div" if unit else ""))


# (nível, nome, quantidade, slot PT, slot EN)
SHOP = [
 (1, "Winter's Bite", 2, "Adagas", "Daggers"), (1, "The Wanderer", 1, "Body", "Body"), (1, "Seven-League Step", 1, "Botas", "Boots"), (1, "Northpaw", 1, "Luvas", "Gloves"),
 (1, "Blackheart", 2, "Anéis", "Rings"), (1, "The Everlasting Gaze", 1, "Amuleto", "Amulet"), (1, "Midnight Braid", 1, "Cinto", "Belt"), (5, "Greymake", 1, "Capacete", "Helmet"),
 (16, "Radiant Grief", 1, "Capacete", "Helmet"), (16, "The Searing Touch", 1, "Cajado", "Staff"), (16, "Candlemaker", 1, "Luvas", "Gloves"), (16, "Byrnabas", 1, "Cinto", "Belt"), (16, "Cracklecreep", 1, "Anel", "Ring"),
 (20, "Blackflame", 1, "Anel", "Ring"), (24, "Astramentis", 1, "Amuleto", "Amulet"), (45, "Solerai's Radiance", 1, "Cinto", "Belt"), (52, "Fireflower", 1, "Amuleto (opcional)", "Amulet (optional)"),
 (61, "Collapsing Horizon", 1, "Quarterstaff", "Quarterstaff"),
]
SHOP_CUR = [("Lesser Body Rune", 8), ("Body Rune", 2), ("Greater Body Rune", 2), ("Soul Core of Citaqualotl", 3), ("Lesser Glacial Rune", 2), ("Desert Rune", 2), ("Greater Desert Rune", 2),
            ("Greater Jeweller's Orb", 5), ("Perfect Jeweller's Orb", 1), ("Diluted Liquid Guilt", 2), ("Diluted Liquid Ire", 4)]
UNIQUE_SUM = sum(_price(n, q) for _, n, q, _, _ in SHOP)
CUR_SUM = sum(_price(n, q) for n, q in SHOP_CUR)
TOTAL = UNIQUE_SUM + CUR_SUM
PRICEY = ("The Wanderer", "Seven-League Step", "Astramentis", "Greymake")
LEAN = UNIQUE_SUM - sum(_price(n) for n in PRICEY)                        # o conjunto sem as quatro peças de conforto
TPT, TEN = _num(TOTAL); LPT, LEN_ = _num(LEAN); WPT, WEN = _num(_price("The Wanderer")); PJPT, PJEN = _num(_price("Perfect Jeweller's Orb"))
DPT, DEN = common.release.br(PRICE_DAY), PRICE_DAY
RPT, REN = _num(_price("Radiant Grief"))
TXT["pt"]["LEAD"] += f" Comprar a lista inteira custa ~{TPT} Div (estimativa de {DPT}); sem The Wanderer, Seven-League Step, Astramentis e Greymake, os outros uniques somam ~{LPT} Div."
TXT["en"]["LEAD"] += f" Buying the whole list costs ~{TEN} Div (estimate from {DEN}); without The Wanderer, Seven-League Step, Astramentis and Greymake, the other uniques add up to ~{LEN_} Div."

HINT = {
 "Greymake": L("4x Lesser Body Rune (30 de vida cada, sem requisito de nível)", "4x Lesser Body Rune (30 life each, no level requirement)"),
 "Radiant Grief": L("2x Body Rune no 16 (60 de vida cada) → 2x Greater Body Rune no 30 (75 cada)", "2x Body Rune at 16 (60 life each) → 2x Greater Body Rune at 30 (75 each)"),
 "The Wanderer": L("2x Soul Core of Citaqualotl (6% de todas as resistências elementais cada)", "2x Soul Core of Citaqualotl (6% to all Elemental Resistances each)"),
 "Northpaw": L("1x Lesser Body Rune", "1x Lesser Body Rune"),
 "Candlemaker": L("1x Soul Core of Citaqualotl", "1x Soul Core of Citaqualotl"),
 "Winter's Bite": L("1x Lesser Glacial Rune em cada (3–5 de dano de frio)", "1x Lesser Glacial Rune in each (3–5 cold damage)"),
 "The Searing Touch": L("2x Desert Rune no 16 (14% do dano como fogo extra cada) → 2x Greater Desert Rune no 30 (16% cada)", "2x Desert Rune at 16 (14% of damage as extra fire each) → 2x Greater Desert Rune at 30 (16% each)"),
 "Collapsing Horizon": L("Nenhuma: a runa de fogo em quarterstaff só vale para ataques", "None: a fire rune in a quarterstaff only works for attacks"),
}


def socket_hint(slot, name):
    return [HINT[name]] if name in HINT else None


SP30 = L("30 Spirit", "30 Spirit")
SP50 = L("50 Spirit (30 + 20 da Vitality I)", "50 Spirit (30 + 20 from Vitality I)")

# ------------------------------------------------------------------ por que cada support (números do Path of Building)
SUPWHY = {
 "Rage III": L("5 de Rage por golpe corpo a corpo e 10% de velocidade de ataque enquanto a Rage não está cheia.", "5 Rage per melee hit and 10% attack speed while your Rage isn't full."),
 "Rapid Attacks II": L("20% de velocidade de ataque.", "20% attack speed."),
 "Close Combat II": L("Até 30% mais dano quanto mais perto o alvo está; a Viper Strike bate colada.", "Up to 30% more damage the closer the target is; Viper Strike hits at point-blank."),
 "Pursuit III": L("35% mais dano corpo a corpo por 4 s depois de acertar um projétil de ataque: a Ethereal Knives fora do Stealth liga isso.", "35% more melee damage for 4 s after landing a projectile attack: Ethereal Knives used outside Stealth turns it on."),
 "Retreat III": L("35% mais dano de projétil depois de acertar um golpe corpo a corpo: a outra metade do par com a Pursuit.", "35% more projectile damage after landing a melee hit: the other half of the Pursuit pair."),
 "Impale": L("Cada faca que acerta deixa um Impale a mais (a skill já deixa um), que a Viper Strike extrai depois. Só conta fora do Stealth: as facas espectrais não acertam o alvo.", "Each knife that hits leaves one more Impale (the skill already leaves one), which Viper Strike extracts later. It only counts outside Stealth: spectral knives don't hit the target."),
 "Chaos Attunement": L("Ganha 20% do dano como caos, em troca de custo de mana maior.", "Gains 20% of damage as chaos, for a higher mana cost."),
 "Scouring Flame": L("50% mais Ignite Magnitude, o maior multiplicador desta lista. Cobra Runic Ward em proporção ao custo de mana, e a Radiance não tem custo. Não sai de Uncut Support Gem: compre no trade.", "50% more Ignite Magnitude, the largest multiplier on this list. It charges Runic Ward in proportion to the mana cost, and Radiance has no cost. It can't be cut from an Uncut Support Gem: buy it on trade."),
 "Ignite III": L("O Ignite causa o dano 30% mais rápido: mais dano por segundo com a mesma força.", "The Ignite deals its damage 30% faster: more damage per second at the same strength."),
 "Fire Mastery": L("+1 nível na skill de fogo.", "+1 level to the fire skill."),
 "Fire Attunement": L("Ganha 25% do dano como fogo; a perda em frio e raio não importa aqui.", "Gains 25% of damage as fire; the cold and lightning loss doesn't matter here."),
 "Swift Affliction II": L("30% mais dano ao longo do tempo e 10% menos duração; a Radiance reaplica o Ignite, então a duração não faz falta.", "30% more damage over time and 10% less duration; Radiance reapplies the Ignite, so you don't miss the duration."),
 "Magnified Area II": L("45% de área: mais inimigos dentro da Radiance, da Frost Bomb ou da Blazing Glare.", "45% area: more enemies inside Radiance, Frost Bomb or Blazing Glare."),
 "Potent Exposure": L("30% mais efeito na Exposure que a Frost Bomb aplica.", "30% more effect on the Exposure Frost Bomb applies."),
 "Considered Casting": L("35% mais dano de Spell, conjurando 15% mais devagar.", "35% more Spell damage, casting 15% slower."),
 "Elemental Focus": L("25% mais dano elemental sem causar ailments; quem incendeia é a Radiance, não a Ember Fusillade.", "25% more elemental damage with no ailments; Radiance does the Igniting, not Ember Fusillade."),
 "Elemental Penetration": L("O hit ignora 30% das resistências elementais do alvo.", "The hit ignores 30% of the target's elemental resistances."),
 "Compressed Duration II": L("35% menos duração: a orb some antes e solta a Lightning Infusion mais cedo.", "35% less duration: the orb expires sooner and drops its Lightning Infusion earlier."),
 "Acute Affliction": L("Entra só pelos 30% a menos de duração: outra orb que acaba logo.", "Used only for its 30% less duration: one more way to end the orb early."),
 "Overabundance II": L("+1 no limite de orbs, com 40% menos duração. Aqui as duas partes ajudam.", "+1 to the orb limit, with 40% less duration. Both halves help here."),
 "Cooldown Recovery II": L("A Blazing Glare volta 40% mais rápido e cega de novo.", "Blazing Glare comes back 40% faster and Blinds again."),
 "Fire Exposure": L("Quando a skill incendeia, também aplica Exposure por 8 s.", "When the skill Ignites, it also applies Exposure for 8 s."),
 "Prolonged Duration II": L("35% mais duração no Withered.", "35% more Withered duration."),
 "Vitality I": L("Regenera 1% da vida por segundo, mas reserva mais 20 de Spirit.", "Regenerates 1% of life per second, but reserves another 20 Spirit."),
}

# ------------------------------------------------------------------ fases
RAD_WHY = L("Vem da Radiant Grief, não ocupa Uncut e não reserva Spirit. Incendeia tudo em volta sozinha. O nível dela sobe com o seu: nível 5 no 14, 10 no 36, 15 no 64.",
            "Comes from Radiant Grief, uses no Uncut Gem and reserves no Spirit. It Ignites everything around you by itself. Its level rises with yours: level 5 at 14, 10 at 36, 15 at 64.")
RADIANCE = ["Scouring Flame", "Ignite III", "Swift Affliction II", "Fire Attunement", "Fire Mastery"]
EMBER = ["Considered Casting", "Elemental Focus", "Elemental Penetration", "Fire Mastery"]
ORBS = ["Overabundance II", "Compressed Duration II", "Acute Affliction"]
BOMB = ["Potent Exposure", "Magnified Area II"]
BOSS_ROT = [L("Boss 1: Frost Bomb no chão, perto dele", "Boss 1: Frost Bomb on the ground, next to it"),
            L("Boss 2: três Orb of Storms e espere sumirem (~3 s): cada uma deixa uma Lightning Infusion", "Boss 2: three Orbs of Storms, then wait for them to expire (~3 s): each leaves a Lightning Infusion"),
            L("Boss 3: segure Ember Fusillade até o máximo de Embers, solte e espere a rajada sair", "Boss 3: hold Ember Fusillade to maximum Embers, let go and wait for the volley"),
            L("Boss 4: repita a Ember Fusillade duas vezes, recoloque a Frost Bomb e as orbs. Fique colado: a Radiance bate o tempo todo", "Boss 4: repeat Ember Fusillade twice, then put Frost Bomb and the orbs back. Stay close: Radiance is hitting the whole time")]

PHASES = [
 dict(id="a1", name=L("Ato 1 (1–15)", "Act 1 (1–15)"), lv=[1, 15], tag=L("Adagas: Shroud, Ethereal Knives e Viper Strike", "Daggers: Shroud, Ethereal Knives and Viper Strike"),
  carry=L("Você: Viper Strike", "You: Viper Strike"), dmgSplit=[100, 0],
  goal=L("Chegar ao 16 com a troca pronta. A Radiant Grief só equipa no 16, então o Ato 1 é de adaga. Na primeira cidade corte Viper Strike. Em Clearfell, o Mysterious Campsite dá um Uncut nível 1: corte Shroud. No Burrow, o boss minhoca dá um Uncut nível 2: corte Ethereal Knives (pede nível 3). Em Freythorn, o King in the Mists dá 30 de Spirit e o Spirit Gem da Jagged Edge. Vista tudo o que é nível 1 logo ao sair da praia e o Greymake no 5.",
         "Reach 16 with the swap ready. Radiant Grief only equips at 16, so Act 1 is played with daggers. In the first town cut Viper Strike. In Clearfell, the Mysterious Campsite gives a level 1 Uncut: cut Shroud. In the Burrow, the worm boss gives a level 2 Uncut: cut Ethereal Knives (needs level 3). In Freythorn, the King in the Mists gives 30 Spirit and the Spirit Gem for Jagged Edge. Put on every level 1 item as soon as you leave the beach, and Greymake at 5."),
  rotation=[L("Pack: Shroud para dentro dele e Viper Strike saindo do Stealth (Ambush): os 3 golpes seguintes também explodem", "Pack: Shroud into it, then Viper Strike out of Stealth (Ambush): the next 3 blows explode too"),
            L("Matou alguém? A Shroud volta na hora: use de novo para o próximo pack", "Killed something? Shroud is back at once: use it again for the next pack"),
            L("Rare ou boss: Shroud, uma ou duas Ethereal Knives ainda em Stealth (deixam Spectral Impales), depois Viper Strike", "Rare or boss: Shroud, one or two Ethereal Knives while still in Stealth (they leave Spectral Impales), then Viper Strike"),
            L("Sem Shroud no boss: alterne Ethereal Knives e Viper Strike até ela voltar (9 s)", "No Shroud on the boss: alternate Ethereal Knives and Viper Strike until it's back (9 s)")],
  gems=[
   G("Viper Strike", ["Rapid Attacks II", "Close Combat II", "Rage III", "Pursuit III"], L("Dano principal", "Main damage"), L("Uncut nível 1. Estocada com Poison; bate com as duas adagas. Se o alvo está longe, você avança até ele. Suba o nível dela com todo Uncut melhor que cair.", "Level 1 Uncut. A stab with Poison; it hits with both daggers. If the target is far away you dash to it. Level it with every better Uncut you find."), "free"),
   G("Shroud", [], L("Movimento e Ambush", "Movement and Ambush"), L("Uncut nível 1, do Mysterious Campsite. Avança, entra em Stealth e deixa uma Shade que cega. Kill zera o cooldown.", "Level 1 Uncut, from the Mysterious Campsite. Dashes, enters Stealth and leaves a Shade that Blinds. A kill resets its cooldown."), "free", since=2),
   G("Ethereal Knives", ["Impale", "Rapid Attacks II", "Chaos Attunement", "Retreat III"], L("Impale em Rare e boss", "Impale on Rares and bosses"), L("Uncut nível 2, do boss do Burrow. Em Stealth as facas não causam dano, mas deixam Spectral Impales e não te revelam.", "Level 2 Uncut, from the Burrow boss. In Stealth the knives deal no damage, but they leave Spectral Impales and don't reveal you."), "free", since=3),
   G("Jagged Edge", [], L("Dano extra ao extrair Impale", "Extra damage when you extract Impales"), L("Extrair Impales cobre suas adagas de lascas que somam dano físico. Spirit Gem nível 4, 30 Spirit.", "Extracting Impales coats your daggers in shards that add physical damage. Level 4 Spirit Gem, 30 Spirit."), "core", 1, SP30, since=11),
  ],
  cheap=["Winter's Bite", "Northpaw", "Blackheart", "The Everlasting Gaze", "Midnight Braid", "Foxshade", "Goldrim"],
  full=["Winter's Bite", "The Wanderer", "Seven-League Step", "Greymake", "Northpaw", "Blackheart", "The Everlasting Gaze", "Midnight Braid"],
  stats=[L("Dano adicionado a ataques", "Added damage to attacks"), L("Vida", "Life"), L("Inteligência e Destreza para o 16", "Intelligence and Dexterity for 16")],
  tree=L("Vá direto para Burn Away: são 18 pontos na Duelist, o que você tem no nível 15 com as duas quests de pontos do Ato 1. O caminho passa por Relentless, Sturdy Metal e Brutal. Nos nove nós de atributo, escolha 6 de Inteligência e 3 de Destreza: é o que a troca do 16 pede. A Força já vem de Relentless e Brutal (10 cada).",
         "Go straight to Burn Away: 18 points on the Duelist, which is what you have at level 15 with Act 1's two point quests. The way there goes through Relentless, Sturdy Metal and Brutal. On the nine attribute nodes pick 6 Intelligence and 3 Dexterity: that's what the swap at 16 asks for. Strength already comes from Relentless and Brutal (10 each)."),
  avoid=[L("Comprar peças do Ato 1 com runa normal ou Greater já encaixada: a runa sobe o requisito para 15 ou 30 e você não consegue vestir no nível 1", "Buying Act 1 pieces with a normal or Greater Rune already socketed: the rune raises the requirement to 15 or 30 and you can't wear them at level 1"),
         L("Guardar a Shroud: ela é ataque, movimento e volta a cada kill", "Saving Shroud: it's offence, movement and comes back on every kill"),
         L("Esquecer Freythorn: sem o King in the Mists você fica sem os 30 de Spirit", "Skipping Freythorn: without the King in the Mists you miss the 30 Spirit")],
  exit=[L("Nível 16, com Radiant Grief, The Searing Touch, Candlemaker, Byrnabas e Cracklecreep no baú", "Level 16, with Radiant Grief, The Searing Touch, Candlemaker, Byrnabas and Cracklecreep in your stash"), L("35 de Inteligência e 25 de Destreza SEM contar o Greymake, que sai junto", "35 Intelligence and 25 Dexterity NOT counting Greymake, which leaves in the swap")]),

 dict(id="a2", name=L("Ato 2 (16–23)", "Act 2 (16–23)"), lv=[16, 23], tag=L("A troca: Radiant Grief e Blackflame", "The swap: Radiant Grief and Blackflame"),
  carry="Radiance", dmgSplit=[80, 20],
  goal=L("No nível 16 pare na cidade e troque tudo de uma vez: Greymake por Radiant Grief, as duas Winter's Bite por The Searing Touch, Northpaw por Candlemaker, Midnight Braid por Byrnabas e um Blackheart pela Cracklecreep. Guarde as adagas: as três skills de adaga param de funcionar com cajado. Peça ao Hooded One para reformar a Jagged Edge e corte Withering Presence no lugar. Daqui em diante, andar é atacar. No nível 20, troque o segundo Blackheart pela Blackflame.",
         "At level 16 stop in town and swap everything at once: Greymake for Radiant Grief, both Winter's Bites for The Searing Touch, Northpaw for Candlemaker, Midnight Braid for Byrnabas and one Blackheart for Cracklecreep. Put the daggers away: all three dagger skills stop working with a staff. Have the Hooded One reshape Jagged Edge and cut Withering Presence instead. From here on, walking is attacking. At level 20, swap the second Blackheart for Blackflame."),
  rotation=[L("Pack: corra pelo meio segurando Sprint; a Radiance incendeia quem está perto e a staff espalha o fogo", "Pack: run through the middle holding Sprint; Radiance Ignites whoever is close and the staff spreads the fire"),
            L("Rare: pare e fique perto até morrer. É de onde vem o XP que você perde pulando packs", "Rare: stop and stay close until it dies. That's where you recover the XP lost by skipping packs"), *BOSS_ROT],
  gems=[
   G("Radiance", RADIANCE, L("Dano principal (automático)", "Main damage (automatic)"), RAD_WHY, "free"),
   G("Ember Fusillade", EMBER, L("Dano em boss", "Boss damage"), L("Uncut nível 5. Junta até 7 Embers no ar; quando você para, saem todos. Uma Lightning Infusion faz a rajada soltar raios que saltam.", "Level 5 Uncut. Stacks up to 7 Embers in the air; when you stop, they all fire. A Lightning Infusion makes the volley release beams that chain."), "free"),
   G("Orb of Storms", ORBS, L("Lightning Infusion para a Ember Fusillade", "Lightning Infusion for Ember Fusillade"), L("Uncut nível 5. Não é pelo dano: os três supports encurtam a orb para ela sumir e deixar a Infusion. A terceira orb vem do Byrnabas.", "Level 5 Uncut. It's not about damage: its three supports shorten the orb so it expires and leaves the Infusion. The third orb comes from Byrnabas."), "free"),
   G("Frost Bomb", BOMB, L("Exposure no boss", "Exposure on the boss"), L("Baixa as resistências elementais do boss: ajuda a Ember Fusillade sempre e a Radiance até o nível 20. Corte com um Uncut do seu nível: a Exposure não pega em inimigos acima do nível 20 com a gem no 1, 32 no 5 e 39 no 7.", "Lowers the boss's elemental resistances: it always helps Ember Fusillade, and Radiance until level 20. Cut it from an Uncut of your level: the Exposure doesn't work on enemies above level 20 with the gem at 1, 32 at 5 and 39 at 7."), "free"),
   G("Withering Presence", ["Prolonged Duration II"], L("Withered automático", "Automatic Withered"), L("Aplica Withered em volta: a partir do 20 o Ignite é caos e aproveita. Spirit Gem nível 4, 30 Spirit. NÃO ponha Vitality I ainda: ela pede mais 20.", "Applies Withered around you: from 20 on the Ignite is chaos and benefits. Level 4 Spirit Gem, 30 Spirit. Do NOT add Vitality I yet: it needs 20 more."), "core", 1, SP30),
  ],
  cheap=["Radiant Grief", "The Searing Touch", "Candlemaker", "Byrnabas", "Cracklecreep", "Blackflame", "Igniferis"],
  full=["Radiant Grief", "The Searing Touch", "Candlemaker", "Byrnabas", "Cracklecreep", "Blackflame", "The Wanderer", "Seven-League Step", "The Everlasting Gaze"],
  stats=[L("35 de Inteligência, 25 de Destreza", "35 Intelligence, 25 Dexterity"), L("Dano de fogo e Ignite Magnitude", "Fire damage and Ignite Magnitude"), L("Vida", "Life")],
  tree=L("Dez pontos depois de Burn Away: três nós de Elemental Damage e dois de Fire Damage. No nível 24 vem o próximo notable, Burning Nature. Os nós de atributo desta parte vão para Inteligência, que acompanha o nível da Ember Fusillade.",
         "Ten points after Burn Away: three Elemental Damage nodes and two Fire Damage nodes. At level 24 comes the next notable, Burning Nature. This stretch's attribute nodes go to Intelligence, which follows Ember Fusillade's level."),
  avoid=[L("Buscar Spell Damage: a Radiance não é Spell e ignora esse mod", "Chasing Spell Damage: Radiance isn't a Spell and ignores that modifier"),
         L("Vestir a Radiant Grief e descobrir que falta atributo: o Greymake sai no mesmo minuto", "Putting on Radiant Grief and finding out you lack attributes: Greymake leaves at that same minute"),
         L("Ligar Withering Presence com Vitality I: juntas pedem 50 de Spirit e você tem 30", "Running Withering Presence with Vitality I: together they need 50 Spirit and you have 30")],
  exit=[L("Blackflame no dedo (20)", "Blackflame on your finger (20)"), L("Nível 24, com o Astramentis pronto e ungido", "Level 24, with Astramentis ready and anointed")]),

 dict(id="a3", name=L("Atos 2 e 3 (24–44)", "Acts 2 and 3 (24–44)"), lv=[24, 44], tag=L("Astramentis, runas Greater e 60 de Spirit", "Astramentis, Greater Runes and 60 Spirit"),
  carry="Radiance", dmgSplit=[80, 20],
  goal=L("O Astramentis entra no 24 e acaba com a conta de atributos: a partir daqui você sobe qualquer gem sem olhar requisito. No 30 as runas Greater passam a equipar: troque as da Radiant Grief e da The Searing Touch. O segundo bônus de Spirit (+30, Ignagduk no Azak Bog, perto do 40) libera a Vitality I. Continue parando em todo Rare: é uma fase longa e fácil de atravessar subnivelado.",
         "Astramentis comes in at 24 and ends the attribute maths: from here you can level any gem without checking requirements. At 30 Greater Runes become usable: swap the ones in Radiant Grief and The Searing Touch. The second Spirit bonus (+30, Ignagduk in the Azak Bog, around 40) unlocks Vitality I. Keep stopping for every Rare: it's a long phase and easy to cross underlevelled."),
  rotation=[L("Pack: segure Sprint e passe por dentro", "Pack: hold Sprint and run through it"), L("Rare: pare, fique perto, dê a volta nele", "Rare: stop, stay close, circle around it"), *BOSS_ROT],
  gems=[
   G("Radiance", RADIANCE, L("Dano principal (automático)", "Main damage (automatic)"), RAD_WHY, "free"),
   G("Ember Fusillade", EMBER, L("Dano em boss", "Boss damage"), L("Suba o nível dela com todo Uncut que cair. No nível de gem 11 (personagem 41) o máximo passa de 7 para 8 Embers.", "Level it with every Uncut you find. At gem level 11 (character 41) the maximum goes from 7 to 8 Embers."), "free"),
   G("Orb of Storms", ORBS, L("Lightning Infusion para a Ember Fusillade", "Lightning Infusion for Ember Fusillade"), L("Sem mudança: três orbs com o Byrnabas. As Infusions vêm até você de qualquer distância.", "No change: three orbs with Byrnabas. Infusions come to you from any distance."), "free"),
   G("Frost Bomb", BOMB, L("Exposure para a Ember Fusillade", "Exposure for Ember Fusillade"), L("Recoloque a cada 6 s no boss. Suba o nível dela junto com a Ember Fusillade: a Exposure só pega em inimigos até o nível 43 com a gem no 8, 52 no 10 e 56 no 11.", "Drop it again every 6 s on the boss. Level it together with Ember Fusillade: the Exposure only works on enemies up to level 43 with the gem at 8, 52 at 10 and 56 at 11."), "free"),
   G("Withering Presence", ["Prolonged Duration II"], L("Withered automático", "Automatic Withered"), L("Com a Blackflame, o Withered não expira em quem está Ignited por você: ele só acumula. 30 Spirit.", "With Blackflame, Withered doesn't expire on enemies you have Ignited: it only stacks up. 30 Spirit."), "core", 1, SP30, until=39),
   G("Withering Presence", ["Prolonged Duration II", "Vitality I"], L("Withered e regeneração", "Withered and regeneration"), L("Com 60 de Spirit a Vitality I cabe: 1% da vida por segundo. 30 + 20 de Spirit.", "With 60 Spirit Vitality I fits: 1% of life per second. 30 + 20 Spirit."), "core", 1, SP50, since=40),
  ],
  cheap=["Radiant Grief", "The Searing Touch", "Candlemaker", "Byrnabas", "Cracklecreep", "Blackflame", "Beacon of Azis"],
  full=["Radiant Grief", "The Searing Touch", "Candlemaker", "Byrnabas", "Cracklecreep", "Blackflame", "Astramentis", "The Wanderer", "Seven-League Step"],
  stats=[L("Dano de fogo e elemental", "Fire and elemental damage"), L("Ignite Magnitude", "Ignite Magnitude"), L("Resistências", "Resistances")],
  tree=L("Burning Nature no 24, Rhythm of Fire por volta do 33, Total Incineration no 35 e All Natural (5% de todas as resistências e 30% de dano elemental) perto do 43. Pontos de atributo: livres, o Astramentis já paga tudo; ponha em Força, que dá vida.",
         "Burning Nature at 24, Rhythm of Fire around 33, Total Incineration at 35 and All Natural (5% to all resistances and 30% elemental damage) around 43. Attribute points: free, Astramentis already pays for everything; put them in Strength, which gives life."),
  avoid=[L("Ligar a Vitality I antes do segundo bônus de Spirit", "Turning on Vitality I before the second Spirit bonus"), L("Passar reto pelos Rares e chegar ao Ato 4 abaixo do nível da área", "Running past Rares and reaching Act 4 below the area's level"),
         L("Trocar o Byrnabas por um cinto de vida: você perde a terceira orb", "Swapping Byrnabas for a life belt: you lose the third orb")],
  exit=[L("60 de Spirit das quests", "60 Spirit from quests"), L("Nível 45, com a Solerai's Radiance já com 4 supports na Blazing Glare", "Level 45, with Solerai's Radiance already holding 4 supports in Blazing Glare")]),

 dict(id="a4", name=L("Atos 4 e 5 (45–60)", "Acts 4 and 5 (45–60)"), lv=[45, 60], tag=L("Solerai's Radiance: o boss cego queima quase no dobro", "Solerai's Radiance: a Blinded boss burns almost twice as fast"),
  carry="Radiance", dmgSplit=[90, 10],
  goal=L("No 45 troque o Byrnabas pela Solerai's Radiance. Ela dá a Blazing Glare: quando um inimigo te acerta, uma onda de fogo cega quem está em volta, e Ignite em inimigo cego causa dano 80–100% mais rápido. Por isso o jeito de matar boss muda: fique perto e deixe os golpes fracos dele pegarem. No 52 a Fireflower é opcional: mais dano, mas você toma 100 de fogo por inimigo incendiado e perde os atributos do Astramentis. Se está morrendo, use a Fireflower só nos bosses, ou nunca.",
         "At 45 swap Byrnabas for Solerai's Radiance. It grants Blazing Glare: when an enemy hits you, a wave of fire Blinds everything around you, and Ignites on a Blinded enemy deal damage 80–100% faster. So the way you kill bosses changes: stay close and let their weak hits land. At 52 Fireflower is optional: more damage, but you take 100 fire damage per enemy Ignited and lose Astramentis's attributes. If you're dying, wear Fireflower only on bosses, or never."),
  rotation=[L("Pack: segure Sprint e passe por dentro", "Pack: hold Sprint and run through it"), L("Rare: pare perto dele e leve um golpe para cegar", "Rare: stop next to it and take a hit to Blind it"),
            L("Boss: fique colado e deixe os golpes leves pegarem (Blazing Glare cega); desvie só dos telegrafados", "Boss: stay glued to it and let light hits land (Blazing Glare Blinds); dodge only the telegraphed ones"),
            L("Boss, se quiser acelerar: Frost Bomb, duas orbs e uma Ember Fusillade cheia", "Boss, if you want it faster: Frost Bomb, two orbs and a full Ember Fusillade")],
  gems=[
   G("Radiance", RADIANCE, L("Dano principal (automático)", "Main damage (automatic)"), L("Nada muda nos supports. O Light Radius da Solerai's Radiance aumenta a área e o Ignite dela.", "No support changes. Solerai's Radiance's Light Radius raises its area and its Ignite."), "free"),
   G("Blazing Glare", ["Cooldown Recovery II", "Fire Exposure", "Magnified Area II", "Ignite III"], L("Cega quem te acerta", "Blinds whoever hits you"), L("Vem do cinto. Dispara sozinha quando você toma um hit, uma vez por segundo. Um Greater Jeweller's Orb abre os quatro supports.", "Comes from the belt. Fires by itself when you're hit, once per second. One Greater Jeweller's Orb opens its four supports."), "free"),
   G("Ember Fusillade", EMBER, L("Dano extra em boss", "Extra boss damage"), L("Agora é complemento, não obrigação: boa enquanto o boss está fora de alcance.", "Now it's a complement, not a duty: good while the boss is out of reach."), "free"),
   G("Orb of Storms", ORBS, L("Lightning Infusion", "Lightning Infusion"), L("Sem o Byrnabas o limite cai para duas orbs.", "Without Byrnabas the limit drops to two orbs."), "free"),
   G("Frost Bomb", BOMB, L("Exposure para a Ember Fusillade", "Exposure for Ember Fusillade"), L("Só vale a barra se você ainda usa Ember Fusillade no boss. Mantenha a gem no nível 12 ou mais: ela alcança inimigos até o nível 61.", "Only worth the slot if you still use Ember Fusillade on bosses. Keep the gem at level 12 or higher: that covers enemies up to level 61."), "free"),
   G("Withering Presence", ["Prolonged Duration II", "Vitality I"], L("Withered e regeneração", "Withered and regeneration"), L("50 de Spirit. A Source of the Blight (Ato 5) leva você a 100: sobra metade.", "50 Spirit. The Source of the Blight (Act 5) takes you to 100: half is left over."), "core", 1, SP50),
  ],
  cheap=["Radiant Grief", "The Searing Touch", "Candlemaker", "Solerai's Radiance", "Cracklecreep", "Blackflame", "Beacon of Azis"],
  full=["Radiant Grief", "The Searing Touch", "Candlemaker", "Solerai's Radiance", "Cracklecreep", "Blackflame", "Astramentis", "Fireflower", "The Wanderer", "Seven-League Step"],
  stats=[L("Ignite Magnitude", "Ignite Magnitude"), L("Resistência a fogo (Fireflower)", "Fire resistance (Fireflower)"), L("Vida e recuperação de flask", "Life and flask recovery")],
  tree=L("É a parte de Ignite: Slow Burn no 46, Intense Flames no 47, Immolation e Explosive Impact (15% de área) no 56. Se for usar a Fireflower, reveja os nós de atributo antes: sem o Astramentis você precisa de uns 20 deles bem escolhidos (tabela na aba Radiance & Compras).",
         "This is the Ignite stretch: Slow Burn at 46, Intense Flames at 47, Immolation and Explosive Impact (15% area) at 56. If you're going to wear Fireflower, review your attribute nodes first: without Astramentis you need about 20 of them well chosen (table in the Radiance & Shopping tab)."),
  avoid=[L("Continuar fugindo de todo golpe do boss: sem hit não há Blind", "Still running from every boss hit: no hit means no Blind"), L("Pôr a Fireflower com a resistência a fogo abaixo do cap", "Wearing Fireflower with fire resistance below the cap"),
         L("Levar golpe telegrafado achando que é a mecânica: serve qualquer hit, inclusive o mais fraco", "Eating a telegraphed slam thinking it's the mechanic: any hit works, the weakest included")],
  exit=[L("100 de Spirit das quests", "100 Spirit from quests"), L("84 de Destreza e 34 de Inteligência para a Collapsing Horizon", "84 Dexterity and 34 Intelligence for Collapsing Horizon")]),

 dict(id="a5", name=L("Ato 6 (61–65)", "Act 6 (61–65)"), lv=[61, 65], tag=L("Collapsing Horizon e o fim da campanha", "Collapsing Horizon and the end of the campaign"),
  carry="Radiance", dmgSplit=[90, 10],
  goal=L("No 61 troque a The Searing Touch pela Collapsing Horizon: 100% de dano elemental e +2 a 4 níveis na Radiance e nas outras skills elementais. Ela pede 84 de Destreza: com o Astramentis você provavelmente já tem; com a Fireflower são 15 nós de Destreza só para isso. Pegue as duas últimas quests de pontos (Church of the Fractured e The Beast) e termine a campanha. Já escolha para qual guia você vai.",
         "At 61 swap The Searing Touch for Collapsing Horizon: 100% Elemental Damage and +2 to 4 levels on Radiance and your other elemental skills. It needs 84 Dexterity: with Astramentis you probably have it; with Fireflower that's 15 Dexterity nodes for this alone. Take the last two point quests (Church of the Fractured and The Beast) and finish the campaign. Choose now which guide you're moving to."),
  rotation=[L("Pack: igual, segurando Sprint", "Pack: the same, holding Sprint"), L("Boss: fique perto, leve hits fracos para cegar, use a Life Flask sem economizar", "Boss: stay close, take weak hits to Blind, use your Life Flask freely"),
            L("Ember Fusillade continua funcionando com o quarterstaff: ela é Spell", "Ember Fusillade still works with the quarterstaff: it's a Spell")],
  gems=[
   G("Radiance", RADIANCE, L("Dano principal (automático)", "Main damage (automatic)"), L("Ganha os níveis da Collapsing Horizon e da Fireflower.", "Gains the levels from Collapsing Horizon and Fireflower."), "free"),
   G("Blazing Glare", ["Cooldown Recovery II", "Fire Exposure", "Magnified Area II", "Ignite III"], L("Cega quem te acerta", "Blinds whoever hits you"), L("Sem mudança.", "No change."), "free"),
   G("Ember Fusillade", EMBER, L("Dano extra em boss", "Extra boss damage"), L("Também ganha os níveis. Perde o bônus de Spell da staff.", "Also gains the levels. Loses the staff's Spell bonus."), "free"),
   G("Orb of Storms", ORBS, L("Lightning Infusion", "Lightning Infusion"), L("Duas orbs.", "Two orbs."), "free"),
   G("Frost Bomb", BOMB, L("Exposure para a Ember Fusillade", "Exposure for Ember Fusillade"), L("Só no boss, com a gem no nível 13 ou mais (inimigos até o nível 66).", "Bosses only, with the gem at level 13 or higher (enemies up to level 66)."), "free"),
   G("Withering Presence", ["Prolonged Duration II", "Vitality I"], L("Withered e regeneração", "Withered and regeneration"), L("50 de Spirit.", "50 Spirit."), "core", 1, SP50),
  ],
  cheap=["Radiant Grief", "Collapsing Horizon", "Candlemaker", "Solerai's Radiance", "Cracklecreep", "Blackflame"],
  full=["Radiant Grief", "Collapsing Horizon", "Candlemaker", "Solerai's Radiance", "Cracklecreep", "Blackflame", "Astramentis", "Fireflower", "The Wanderer", "Seven-League Step"],
  stats=[L("84 de Destreza", "84 Dexterity"), L("Resistências no cap", "Resistances capped"), L("Vida", "Life")],
  tree=L("Últimos nós da árvore de leveling: Stormbreaker, Melting Flames, Firestarter e Overexposure. Com a Blackflame eles ajudam mais a Ember Fusillade que o Ignite, então não corra atrás: os pontos vão ser devolvidos no 66.",
         "The leveling tree's last nodes: Stormbreaker, Melting Flames, Firestarter and Overexposure. With Blackflame they help Ember Fusillade more than the Ignite, so don't chase them: you'll refund these points at 66."),
  avoid=[L("Gastar Greater Desert Rune na Collapsing Horizon: nela o bônus é só de ataque", "Spending Greater Desert Runes on Collapsing Horizon: there the bonus is for attacks only"), L("Comprar item novo para esta fase além do quarterstaff: ela dura cinco níveis", "Buying anything new for this phase besides the quarterstaff: it lasts five levels")],
  exit=[L("Campanha terminada, 24 pontos de quest e 100 de Spirit", "Campaign finished, 24 quest points and 100 Spirit"), L("Guia de endgame escolhido", "Endgame guide chosen")]),

 dict(id="maps", name=L("Fim do guia (66–100)", "End of the guide (66–100)"), lv=[66, 100], tag=L("Revenda, respec e troque de guia", "Resell, respec and switch guides"),
  carry="Radiance", dmgSplit=[90, 10],
  goal=L("Este guia termina no 65. A autora montou esta versão só para levar um personagem até os mapas e manda trocar a árvore ao chegar lá. O que fazer agora: 1) abra o guia da sua classe (tabela na aba Radiance & Compras); na Duelist são o Flash Step Eviscerate, que também é Master at Arms, ou o Squire Aurabot, que é Knight. 2) Junte gold e as gems do novo guia. 3) Devolva os pontos com o Hooded One e refaça a árvore. 4) Só então revenda The Wanderer, Seven-League Step e Astramentis, que são quase todo o dinheiro. Até ter as peças novas, você ainda consegue fazer os primeiros mapas assim.",
         "This guide ends at 65. The author built this version only to get a character to maps, and says to respec the tree once there. What to do now: 1) open your class's guide (table in the Radiance & Shopping tab); for the Duelist that's Flash Step Eviscerate, also a Master at Arms, or Squire Aurabot, a Knight. 2) Gather gold and the new guide's gems. 3) Refund your points at the Hooded One and rebuild the tree. 4) Only then resell The Wanderer, Seven-League Step and Astramentis, which are nearly all of the money. Until you have the new pieces you can still run the first maps like this."),
  rotation=[L("Só enquanto junta as peças do próximo guia: jogue igual ao Ato 6", "Only while you gather the next guide's pieces: play as in Act 6"), L("Fique em mapas de tier baixo; o dano daqui não acompanha os altos", "Stay in low tier maps; this damage doesn't keep up in high ones")],
  gems=[
   G("Radiance", RADIANCE, L("Dano até o respec", "Damage until you respec"), L("Sai junto com a Radiant Grief.", "Leaves together with Radiant Grief."), "free"),
   G("Blazing Glare", ["Cooldown Recovery II", "Fire Exposure", "Magnified Area II", "Ignite III"], L("Cega quem te acerta", "Blinds whoever hits you"), L("Sai junto com o cinto.", "Leaves together with the belt."), "free"),
   G("Withering Presence", ["Prolonged Duration II", "Vitality I"], L("Withered e regeneração", "Withered and regeneration"), L("Reforme no Hooded One quando o próximo guia pedir o Spirit.", "Reshape it at the Hooded One when the next guide needs the Spirit."), "core", 1, SP50),
  ],
  cheap=[L("Nada novo: guarde os Divines para o próximo guia", "Nothing new: save your Divines for the next guide")],
  full=[L("Nada novo: revenda e compre as peças do guia de endgame da sua classe", "Nothing new: resell and buy the pieces for your class's endgame guide")],
  stats=[L("Os do próximo guia", "The next guide's")],
  tree=L("Respec completo para a árvore do próximo guia. Refaça tudo numa parada só, na cidade, com as gems e a arma nova já na mão.", "A full respec into the next guide's tree. Redo it all in one stop, in town, with the new gems and weapon already in hand."),
  avoid=[L("Vender os itens antes de ter a arma e as gems do próximo guia", "Selling the items before you hold the next guide's weapon and gems"), L("Investir mais Divines neste conjunto", "Putting more Divines into this set"), L("Insistir em mapas altos com ele", "Forcing high tier maps with it")],
  exit=[L("Você já está seguindo outro guia", "You're already following another guide")]),
]
PH = {p["id"]: p for p in PHASES}
BOX = {
 "a1": ("3", ["Viper Strike", "Ethereal Knives", "Shroud"], L("Três skills de adaga. As três exigem adaga na mão.", "Three dagger skills. All three need a dagger in hand.")),
 "a2": ("1", ["Radiance"], L("Sempre ligada, sem botão. O resto da barra é só para boss.", "Always on, no button. The rest of the bar is for bosses only.")),
 "a3": ("1", ["Radiance"], L("Sempre ligada. Ember Fusillade, Orb of Storms e Frost Bomb só em boss.", "Always on. Ember Fusillade, Orb of Storms and Frost Bomb on bosses only.")),
 "a4": ("2", ["Radiance", "Blazing Glare"], L("Uma vem do capacete, a outra do cinto. As duas disparam sozinhas.", "One comes from the helmet, the other from the belt. Both fire by themselves.")),
 "a5": ("2", ["Radiance", "Blazing Glare"], L("Igual, com os níveis da Collapsing Horizon.", "The same, with Collapsing Horizon's levels.")),
 "maps": ("2", ["Radiance", "Blazing Glare"], L("Só até você trocar de guia.", "Only until you switch guides.")),
}
for pid, (n, types, note) in BOX.items():
    PH[pid]["skeletons"] = {"n": n, "types": types, "note": note}
for pid, note in {"a1": L("Jagged Edge (30) usa todo o Spirit do King in the Mists.", "Jagged Edge (30) uses all the Spirit from the King in the Mists."),
                  "a2": L("Withering Presence (30) usa tudo. Radiance não reserva Spirit. Sem Vitality I por enquanto.", "Withering Presence (30) uses it all. Radiance reserves no Spirit. No Vitality I for now."),
                  "a3": L("30 até o Azak Bog (~40). Depois 60: Withering Presence (30) + Vitality I (20) = 50.", "30 until the Azak Bog (~40). Then 60: Withering Presence (30) + Vitality I (20) = 50."),
                  "a4": L("50 de 60, e 100 depois da Source of the Blight (~58). A sobra não tem uso neste guia.", "50 of 60, and 100 after the Source of the Blight (~58). This guide has no use for the rest."),
                  "a5": L("50 de 100.", "50 of 100."), "maps": L("50 de 100: o resto já é do próximo guia.", "50 of 100: the rest belongs to the next guide.")}.items():
    PH[pid]["spiritNote"] = note

MILESTONES = {
 1: L("Antes de criar o personagem: compre e prepare tudo (lista na aba Radiance & Compras).", "Before creating the character: buy and prepare everything (list in the Radiance & Shopping tab)."),
 2: L("Mysterious Campsite (Clearfell): Uncut nível 1 para a Shroud.", "Mysterious Campsite (Clearfell): level 1 Uncut for Shroud."),
 3: L("Boss do Burrow: Uncut nível 2 para a Ethereal Knives.", "Burrow boss: level 2 Uncut for Ethereal Knives."),
 5: L("Greymake: +25 a 45 em cada atributo neste nível.", "Greymake: +25 to 45 to each attribute at this level."),
 11: L("King in the Mists (Freythorn): +30 Spirit e Jagged Edge.", "King in the Mists (Freythorn): +30 Spirit and Jagged Edge."),
 15: L("Burn Away. Confira Inteligência e Destreza sem o Greymake.", "Burn Away. Check Intelligence and Dexterity without Greymake."),
 16: L("A troca: Radiant Grief, The Searing Touch, Candlemaker, Byrnabas, Cracklecreep.", "The swap: Radiant Grief, The Searing Touch, Candlemaker, Byrnabas, Cracklecreep."),
 20: L("Blackflame no lugar do último Blackheart.", "Blackflame in place of the last Blackheart."),
 24: L("Astramentis e Burning Nature.", "Astramentis and Burning Nature."),
 30: L("Runas Greater na Radiant Grief e na The Searing Touch.", "Greater Runes in Radiant Grief and The Searing Touch."),
 40: L("Ignagduk (Azak Bog): +30 Spirit. Ligue a Vitality I.", "Ignagduk (Azak Bog): +30 Spirit. Turn on Vitality I."),
 45: L("Solerai's Radiance no lugar do Byrnabas: deixe o boss te acertar.", "Solerai's Radiance in place of Byrnabas: let the boss hit you."),
 52: L("Fireflower (opcional): confira atributos e resistência a fogo.", "Fireflower (optional): check attributes and fire resistance."),
 58: L("Source of the Blight (Blighted Crypt): +40 Spirit.", "Source of the Blight (Blighted Crypt): +40 Spirit."),
 61: L("Collapsing Horizon: 84 de Destreza.", "Collapsing Horizon: 84 Dexterity."),
 65: L("Fim da campanha: escolha o próximo guia.", "End of the campaign: choose your next guide."),
 66: L("Respec, revenda e troca de guia.", "Respec, resell and switch guides."),
}

ASCENDANCY = [
 dict(order=1, node="Manifold Master", when=L("1º Trial (~nível 28), se você vai para o Flash Step Eviscerate", "1st Trial (~level 28), if you're heading to Flash Step Eviscerate"), text=L("Um Weapon Set a mais e uma Weapon Mastery grátis por set. Custa os 2 pontos do Trial.", "One more Weapon Set and one free Weapon Mastery per set. Costs the Trial's 2 points."), why=L("Não muda nada na Radiance. Pegar cedo só poupa trabalho: o guia Eviscerate usa este nó.", "It does nothing for Radiance. Taking it early just saves work: the Eviscerate guide uses this node.")),
 dict(order=2, node="Lessons in War", when=L("Alternativa do 1º Trial", "Alternative for the 1st Trial"), text=L("Escolhe uma skill dos tempos de Warband e abre passivas ligadas a ela. A opção Redblade abre From the Ashes, que espalha seus Ignites em 1,5 m por 0,5 s.", "Pick a skill from your Warband days and open passives tied to it. The Redblade option opens From the Ashes, which spreads your Ignites within 1.5 m for 0.5 s."), why=L("É o mesmo efeito que a The Searing Touch já dá: só faria falta no 61, quando ela sai. E pede mais pontos do que o 1º Trial dá.", "It's the same effect The Searing Touch already gives: you'd only miss it at 61, when the staff leaves. It also needs more points than the 1st Trial gives.")),
 dict(order=3, node="Traditions of Combat", when=L("2º Trial (~nível 45)", "2nd Trial (~level 45)"), text=L("Escolhe uma cultura. A opção Karui Artefacts dá +200 de vida máxima.", "Pick a culture. The Karui Artefacts option gives +200 maximum Life."), why=L("O único nó que ajuda de verdade aqui, pela vida. Custa os 4 pontos dos dois primeiros Trials (o caminho passa por Formative Years).", "The only node that truly helps here, for the life. It costs all 4 points from the first two Trials (the path goes through Formative Years).")),
]
ASC_UNLOCK = [28, 28, 45]
PHASE_START = {}
ASC_PHASE = {k: [] for k in ORDER}

KEY_PASSIVES = [
 dict(node="Burn Away", type="Notable", text=L("15% de dano de fogo, 10% de Ignite Magnitude e penetração de 10% de resistência a fogo.", "15% increased Fire Damage, 10% increased Ignite Magnitude and penetrates 10% Fire Resistance."), when=L("Nível 15 (18 pontos)", "Level 15 (18 points)"), why=L("O primeiro alvo da árvore. A penetração vale para os hits da Ember Fusillade, não para o Ignite.", "The tree's first target. The penetration works for Ember Fusillade's hits, not for the Ignite.")),
 dict(node="Burning Nature", type="Notable", text=L("25% de dano de fogo e 15% de duração do Ignite.", "25% increased Fire Damage and 15% increased Ignite Duration."), when=L("Nível 24", "Level 24"), why=L("O segundo alvo, segundo a autora. Depois dele a ordem importa menos.", "The second target, according to the author. After it the order matters less.")),
 dict(node="Rhythm of Fire", type="Notable", text=L("20% de dano de fogo.", "20% increased Fire Damage."), when=L("Nível 33", "Level 33"), why=L("Aumenta o hit que serve de base para o Ignite.", "Raises the hit the Ignite is based on.")),
 dict(node="Total Incineration", type="Notable", text=L("10% de duração do Ignite e 25% de dano com hits contra inimigos Ignited.", "10% increased Ignite Duration and 25% increased Damage with Hits against Ignited Enemies."), when=L("Nível 35", "Level 35"), why=L("Seus alvos estão sempre Ignited, então vale para a Ember Fusillade o tempo todo.", "Your targets are always Ignited, so it works for Ember Fusillade all the time.")),
 dict(node="All Natural", type="Notable", text=L("5% de todas as resistências elementais e 30% de dano elemental.", "5% to all Elemental Resistances and 30% increased Elemental Damage."), when=L("Nível 43", "Level 43"), why=L("Dano e defesa no mesmo ponto.", "Damage and defence in the same point.")),
 dict(node="Slow Burn", type="Notable", text=L("20% de Ignite Magnitude e 20% de duração do Ignite.", "20% increased Ignite Magnitude and 20% increased Ignite Duration."), when=L("Nível 46", "Level 46"), why=L("Ignite Magnitude multiplica o resultado: continua valendo com a Blackflame.", "Ignite Magnitude multiplies the result: it still works with Blackflame.")),
 dict(node="Immolation", type="Notable", text=L("25% de Ignite Magnitude e 10 de Força.", "25% increased Ignite Magnitude and 10 Strength."), when=L("Nível 56", "Level 56"), why=L("O maior nó de Ignite Magnitude desta árvore.", "This tree's largest Ignite Magnitude node.")),
 dict(node="Explosive Impact", type="Notable", text=L("15% de área; inimigos em chamas que você mata têm 5% de chance de explodir em um décimo da vida deles.", "15% increased Area of Effect; Burning enemies you kill have a 5% chance to explode for a tenth of their Life."), when=L("Nível 56", "Level 56"), why=L("Mais raio na Radiance.", "A larger Radiance.")),
]
TREE_STAGES = [
 dict(lv="1–15", focus=L("18 pontos até Burn Away", "18 points to Burn Away"), dmg="Viper Strike", **{"def": L("Armour e regeneração no caminho", "Armour and regeneration on the way")}, spirit="Jagged Edge", dont=L("Pôr todos os atributos em Destreza: a troca do 16 pede 35 de Inteligência", "Putting every attribute into Dexterity: the swap at 16 needs 35 Intelligence")),
 dict(lv="16–23", focus=L("Elemental Damage e Fire Damage", "Elemental Damage and Fire Damage"), dmg="Radiance", **{"def": L("Vida nas runas", "Life from runes")}, spirit="Withering Presence", dont=L("Nós de Spell Damage", "Spell Damage nodes")),
 dict(lv="24–44", focus=L("Burning Nature, Rhythm of Fire, All Natural", "Burning Nature, Rhythm of Fire, All Natural"), dmg="Radiance", **{"def": L("Resistências (All Natural)", "Resistances (All Natural)")}, spirit=L("+ Vitality I no 40", "+ Vitality I at 40"), dont=L("Desviar por vida: a Wanderer e as runas cobrem", "Detouring for life: The Wanderer and runes cover it")),
 dict(lv="45–60", focus=L("Slow Burn, Immolation, Explosive Impact", "Slow Burn, Immolation, Explosive Impact"), dmg="Radiance", **{"def": L("Vida e resistência a fogo", "Life and fire resistance")}, spirit="50 / 100", dont=L("Vestir a Fireflower sem rever os atributos", "Wearing Fireflower without reviewing attributes")),
 dict(lv="61–65", focus=L("O que sobrar", "Whatever is left"), dmg="Radiance", **{"def": L("Resistências no cap", "Resistances capped")}, spirit="50 / 100", dont=L("Refazer a árvore agora: espere o 66", "Rebuilding the tree now: wait for 66")),
 dict(lv="66–100", focus=L("Respec para o próximo guia", "Respec into the next guide"), dmg="—", **{"def": "—"}, spirit="—", dont=L("Continuar nesta árvore nos mapas", "Staying on this tree in maps")),
]

_ARM, _ACC, _WEA = L("Armadura", "Armour"), L("Acessório", "Accessory"), L("Arma", "Weapon")
UNIQUES = [
 U("Winter's Bite", "Dagger", _WEA, "a1", L("Freeze garantido no primeiro golpe em cada inimigo; hits em inimigo Frozen deixam 5 Impales; o dano de frio conta como físico para o Impale.", "Guaranteed Freeze on the first blow against each enemy; hits on a Frozen enemy leave 5 Impales; its cold damage counts as physical for the Impale."), L("Compre duas, sem runa acima de Lesser. Uma Lesser Glacial Rune em cada.", "Buy two, with no rune above Lesser. One Lesser Glacial Rune in each."), L("Duas adagas brancas do vendor.", "Two white vendor daggers.")),
 U("The Wanderer", "Body Armour", _ARM, "a1", L("20% mais XP (menos 1% a cada 5 níveis), sem penalidade de movimento e a keystone Wayfarer: +5 de Armour e Evasion e +1% de resistências elementais por waypoint descoberto.", "20% increased XP (minus 1% per 5 levels), no movement penalty and the Wayfarer keystone: +5 Armour and Evasion and +1% elemental resistances per waypoint discovered."), L("Dois Soul Core of Citaqualotl. Ative todo waypoint por onde passar. É a peça mais cara do conjunto e a que mais devolve na revenda.", "Two Soul Cores of Citaqualotl. Touch every waypoint you pass. It's the set's priciest piece and returns the most on resale."), L("Foxshade, Coat of Red ou um body com vida.", "Foxshade, Coat of Red or a body with life.")),
 U("Seven-League Step", L("Botas", "Boots"), _ARM, "a1", L("40% de movimento e mais nada.", "40% increased Movement Speed and nothing else."), L("Nível 1: use do começo ao fim e revenda.", "Level 1: wear it from start to finish and resell."), L("Wanderlust ou Briarpatch no 11.", "Wanderlust or Briarpatch at 11.")),
 U("Greymake", L("Capacete", "Helmet"), _ARM, "a1", L("+30–50 em cada atributo, menos 1 por nível seu, e 4 sockets.", "+30–50 to each attribute, minus 1 per level you have, and 4 sockets."), L("Do 5 ao 15, com quatro Lesser Body Rune. No 16 ele já dá só 14–34 e sai.", "From 5 to 15, with four Lesser Body Runes. At 16 it's down to 14–34 and leaves."), L("Goldrim no 10.", "Goldrim at 10.")),
 U("Northpaw", L("Luvas", "Gloves"), _ARM, "a1", L("Dano físico adicionado aos ataques e chance de crítico base de 7%.", "Added physical damage to attacks and a 7% base critical hit chance."), L("Uma Lesser Body Rune. Sai no 16.", "One Lesser Body Rune. Leaves at 16."), L("Luvas com vida.", "Gloves with life.")),
 U("Blackheart", "Ring", _ACC, "a1", L("Dano de caos nos ataques, regeneração de vida e 25% de chance de Intimidate.", "Chaos damage to attacks, life regeneration and a 25% chance to Intimidate."), L("Dois até o 16, um até o 20.", "Two until 16, one until 20."), L("Anel rare com dano adicionado.", "A rare ring with added damage.")),
 U("The Everlasting Gaze", "Amulet", _ACC, "a1", L("Mana e regeneração de mana.", "Mana and mana regeneration."), L("Até o Astramentis (24).", "Until Astramentis (24)."), L("Amuleto rare com Inteligência e Destreza.", "A rare amulet with Intelligence and Dexterity.")),
 U("Midnight Braid", L("Cinto", "Belt"), _ACC, "a1", L("Todas as resistências elementais e metade do dano sofrido volta como mana.", "All elemental resistances, and half the damage you take comes back as mana."), L("Até o Byrnabas (16).", "Until Byrnabas (16)."), L("Cinto com vida.", "A belt with life.")),
 U("Foxshade", "Body Armour", _ARM, "a1", L("Evasion, Destreza e 20% de movimento com a vida cheia.", "Evasion, Dexterity and 20% movement speed on full life."), L("Reserva barata da Wanderer. Não está na lista da autora.", "A cheap stand-in for The Wanderer. Not on the author's list."), L("Qualquer body com vida.", "Any body with life."), 4),
 U("Goldrim", L("Capacete", "Helmet"), _ARM, "a1", L("+25–35% de todas as resistências elementais. Pede 17 de Destreza.", "+25–35% to all Elemental Resistances. Needs 17 Dexterity."), L("Reserva barata do Greymake, do 10 ao 15. Não paga atributos: some-os na árvore.", "A cheap stand-in for Greymake, from 10 to 15. It gives no attributes: get them from the tree."), L("Capacete com vida.", "A helmet with life.")),
 U("Radiant Grief", L("Capacete", "Helmet"), _ARM, "a2", L("Concede a Radiance. 30% de Light Radius, que aqui também aumenta a área da Radiance e a Ignite Magnitude. Vida, Evasion e resistência a fogo.", "Grants Radiance. 30% Light Radius, which here also raises Radiance's area and Ignite Magnitude. Life, Evasion and fire resistance."), L("Compre sem corromper e com requisito 16 (a versão Runemastered pede 38). O nível da Radiance na loja não importa, ele acompanha o seu. Um Perfect Jeweller's Orb abre cinco supports.", "Buy one uncorrupted and requiring level 16 (the Runemastered version asks for 38). The Radiance level shown on the listing doesn't matter, it follows yours. One Perfect Jeweller's Orb opens five supports."), L("Nenhuma: sem ela não existe esta build.", "None: without it this build doesn't exist.")),
 U("The Searing Touch", "Staff", _WEA, "a2", L("100% de Ignite Magnitude e de Flammability; seus Ignites pulam para quem está a 1,5 m; dá também a skill Solar Orb.", "100% Ignite Magnitude and Flammability; your Ignites jump to enemies within 1.5 m; also grants the Solar Orb skill."), L("Do 16 ao 60. Duas runas Desert (Greater no 30). O poe.ninja mostra nível 78 na lista, mas o item pede 16.", "From 16 to 60. Two Desert Runes (Greater at 30). poe.ninja lists level 78, but the item asks for 16."), L("Staff rare com dano ganho como fogo extra.", "A rare staff with damage gained as extra fire."), 16),
 U("Candlemaker", L("Luvas", "Gloves"), _ARM, "a2", L("30–50% de dano de fogo, resistência a fogo e a skill Candlemaker's Incinerate (não usada aqui).", "30–50% increased Fire Damage, fire resistance and the Candlemaker's Incinerate skill (unused here)."), L("Do 16 ao fim. Um Soul Core of Citaqualotl devolve parte da resistência a frio que ela tira.", "From 16 to the end. One Soul Core of Citaqualotl returns part of the cold resistance it takes."), L("Luvas com vida e resistências.", "Gloves with life and resistances.")),
 U("Byrnabas", L("Cinto", "Belt"), _ACC, "a2", L("Mana, regeneração, resistência a raio ou a frio conforme a versão, imunidade a Shock ou Chill e +1 no limite de Storm Skills.", "Mana, regeneration, lightning or cold resistance depending on the version, immunity to Shock or Chill and +1 to the Limit of Storm Skills."), L("Do 16 ao 44. Escolha a versão da resistência que falta.", "From 16 to 44. Pick the version with the resistance you're missing."), L("Midnight Braid.", "Midnight Braid.")),
 U("Cracklecreep", "Ring", _ACC, "a2", L("20–30% de dano de fogo, regeneração de vida e de mana. Base com resistência a fogo.", "20–30% increased Fire Damage, life and mana regeneration. Fire resistance base."), L("Do 16 ao fim.", "From 16 to the end."), L("Anel rare com dano de fogo.", "A rare ring with fire damage.")),
 U("Blackflame", "Ring", _ACC, "a2", L("O Ignite causa dano de caos, 80–100% de Ignite Magnitude, 60–75% menos duração; o Withered não expira em quem você incendiou.", "Your Ignite deals chaos damage, 80–100% Ignite Magnitude, 60–75% less duration; Withered doesn't expire on enemies you Ignited."), L("Do 20 ao fim, no lugar do último Blackheart.", "From 20 to the end, in place of the last Blackheart."), L("Nenhuma equivalente: fique com o Blackheart até ela.", "Nothing equivalent: keep Blackheart until then.")),
 U("Igniferis", "Amulet", _ACC, "a2", L("25% de Light Radius e resistência a fogo.", "25% Light Radius and fire resistance."), L("Troca opcional do 16 ao 23, se a mana já sobra. Não está na lista da autora.", "Optional swap from 16 to 23, if you have mana to spare. Not on the author's list."), L("The Everlasting Gaze.", "The Everlasting Gaze.")),
 U("Astramentis", "Amulet", _ACC, "a3", L("+50–97 em todos os atributos, mais 5–7 da base.", "+50–97 to all attributes, plus 5–7 from the base."), L("Do 24 em diante. Unja com Flamekeeper. Revende bem.", "From 24 on. Anoint it with Flamekeeper. Resells well."), L("Beacon of Azis no 30, com os atributos vindo da árvore.", "Beacon of Azis at 30, with attributes coming from the tree.")),
 U("Beacon of Azis", "Amulet", _ACC, "a3", L("30% de Light Radius e +40–45 de Spirit.", "30% Light Radius and +40–45 Spirit."), L("Com ele a Vitality I já cabe no 30. Não está na lista da autora.", "With it Vitality I already fits at 30. Not on the author's list."), "Astramentis"),
 U("Solerai's Radiance", L("Cinto", "Belt"), _ACC, "a4", L("Concede a Blazing Glare; Ignites em alvos cegos causam dano 80–100% mais rápido; 10–20% de Light Radius e resistência a fogo.", "Grants Blazing Glare; Ignites on Blinded targets deal damage 80–100% faster; 10–20% Light Radius and fire resistance."), L("No 45, com um Greater Jeweller's Orb já usado na Blazing Glare.", "At 45, with a Greater Jeweller's Orb already used on Blazing Glare."), L("Continue com o Byrnabas e a rotação de Ember Fusillade.", "Stay on Byrnabas and the Ember Fusillade rotation.")),
 U("Fireflower", "Amulet", _ACC, "a4", L("+1–3 níveis de skills de fogo, regeneração de mana e Spirit. Você toma 100 de dano de fogo quando incendeia um inimigo.", "+1–3 levels to Fire Skills, mana regeneration and Spirit. You take 100 fire damage when you Ignite an enemy."), L("Opcional, do 52 em diante. Compre com +3 se a diferença de preço for pequena. Pode entrar só nos bosses.", "Optional, from 52 on. Buy a +3 if the price gap is small. You can wear it only for bosses."), L("Fique com o Astramentis.", "Stay on Astramentis.")),
 U("Collapsing Horizon", "Quarterstaff", _WEA, "a5", L("100% de dano elemental e +2–4 níveis em todas as skills elementais.", "100% increased Elemental Damage and +2–4 levels to all Elemental Skills."), L("No 61. Pede 84 de Destreza e 34 de Inteligência. Sem runa de fogo.", "At 61. Needs 84 Dexterity and 34 Intelligence. No fire rune."), L("Continue com a The Searing Touch: faltam só cinco níveis.", "Stay on The Searing Touch: there are only five levels left.")),
]
GEAR = [
 dict(slot=_WEA, cheap="Winter's Bite", value="The Searing Touch", full="Collapsing Horizon", affix=L("Ignite Magnitude; dano elemental; dano como fogo extra", "Ignite Magnitude; elemental damage; damage as extra fire"), note=L("Adagas até o 15, cajado do 16 ao 60, quarterstaff do 61 em diante", "Daggers until 15, staff from 16 to 60, quarterstaff from 61 on")),
 dict(slot=L("Capacete", "Helmet"), cheap="Greymake", value="Radiant Grief", full="Radiant Grief", affix="—", note=L("Radiant Grief do 16 ao fim, sem exceção", "Radiant Grief from 16 to the end, no exceptions")),
 dict(slot="Body Armour", cheap="Foxshade", value="The Wanderer", full="The Wanderer", affix=L("Vida; resistências", "Life; resistances"), note=L("A Wanderer é conforto e XP, não dano", "The Wanderer is comfort and XP, not damage")),
 dict(slot=L("Luvas", "Gloves"), cheap="Northpaw", value="Candlemaker", full="Candlemaker", affix="—", note=""),
 dict(slot=L("Botas", "Boots"), cheap="Wanderlust", value="Seven-League Step", full="Seven-League Step", affix=L("Movimento", "Movement speed"), note=""),
 dict(slot=L("Amuleto", "Amulet"), cheap="The Everlasting Gaze", value="Astramentis", full="Fireflower", affix=L("Atributos; Spirit; Light Radius", "Attributes; Spirit; Light Radius"), note=L("Flamekeeper por anoint no Astramentis e na Fireflower", "Flamekeeper anointed on Astramentis and Fireflower")),
 dict(slot=L("Anéis", "Rings"), cheap="Blackheart", value="Cracklecreep", full="Blackflame", affix=L("Dano de fogo; resistências", "Fire damage; resistances"), note=""),
 dict(slot=L("Cinto", "Belt"), cheap="Midnight Braid", value="Byrnabas", full="Solerai's Radiance", affix="—", note=""),
 dict(slot="Charms", cheap="Silver Charm", value="Dousing Charm", full="Dousing Charm", affix="—", note=L("A autora não lista charms: escolha nossa", "The author lists no charms: our pick")),
 dict(slot="Flasks", cheap=L("Life Flask do seu nível", "A Life Flask of your level"), value="Transcendent Life Flask", full="Ultimate Life Flask", affix=L("Recuperação", "Recovery"), note=L("A autora não lista flasks: escolha nossa", "The author lists no flasks: our pick")),
]
exec(open(os.path.join(HERE, "gear_opts.py"), encoding="utf-8").read())
for _g1, _k in zip(GEAR, SLOT_OPTS):
    _g1["opts"] = GEAR_OPTS[_k]
_B, _V = L("Barato", "Cheap"), L("Valor", "Value")
BUY_ORDER = [
 dict(p=1, item="Radiant Grief", phase=L("Nível 16", "Level 16"), cost=_B, impact=L("A build inteira", "The whole build")),
 dict(p=2, item="Perfect Jeweller's Orb", phase=L("Nível 16", "Level 16"), cost=_B, impact=L("Cinco supports na Radiance (um Greater abre quatro, por bem menos)", "Five supports on Radiance (a Greater opens four, for far less)")),
 dict(p=3, item="The Searing Touch", phase=L("Nível 16", "Level 16"), cost=_B, impact=L("100% de Ignite Magnitude e fogo que se espalha", "100% Ignite Magnitude and fire that spreads")),
 dict(p=4, item="Blackflame", phase=L("Nível 20", "Level 20"), cost=_B, impact=L("80–100% de Ignite Magnitude; ignora resistência a fogo", "80–100% Ignite Magnitude; ignores fire resistance")),
 dict(p=5, item=L("2x Winter's Bite", "2x Winter's Bite"), phase=L("Nível 1", "Level 1"), cost=_B, impact=L("O Ato 1 inteiro", "All of Act 1")),
 dict(p=6, item="Solerai's Radiance", phase=L("Nível 45", "Level 45"), cost=_B, impact=L("Dano em boss quase dobra", "Boss damage almost doubles")),
 dict(p=7, item="Candlemaker + Cracklecreep + Byrnabas", phase=L("Nível 16", "Level 16"), cost=_B, impact=L("Dano de fogo e a terceira orb", "Fire damage and the third orb")),
 dict(p=8, item="Seven-League Step", phase=L("Nível 1", "Level 1"), cost=_B, impact=L("40% de movimento a campanha toda", "40% movement speed for the whole campaign")),
 dict(p=9, item="Astramentis", phase=L("Nível 24", "Level 24"), cost=_V, impact=L("Fim dos problemas de atributo", "No more attribute problems")),
 dict(p=10, item="Greymake", phase=L("Nível 5", "Level 5"), cost=_B, impact=L("Atributos e 120 de vida no Ato 1", "Attributes and 120 life in Act 1")),
 dict(p=11, item="Collapsing Horizon", phase=L("Nível 61", "Level 61"), cost=_B, impact=L("Só cinco níveis de uso", "Only five levels of use")),
 dict(p=12, item="Fireflower", phase=L("Nível 52", "Level 52"), cost=_B, impact=L("Opcional: dano em troca de vida", "Optional: damage for life")),
 dict(p=13, item="The Wanderer", phase=L("Nível 1", "Level 1"), cost=_V, impact=L("XP, defesa e mais da metade do gasto", "XP, defences and over half the spending")),
]
TRICKS = [
 {"cat": L("Compras", "Shopping"), "lvl": L("Fácil", "Easy"), "title": L("Confira o requisito de nível de cada unique", "Check the level requirement on every unique"), "body": L("Uma runa encaixada sobe o requisito do item: normal pede 15, Greater 30, Perfect 50. No trade há Winter's Bite e The Wanderer que pedem 15 ou 50, e Radiant Grief e The Searing Touch que pedem 30. Outra armadilha: as versões Runemastered e Runeforged do mesmo unique usam uma base melhor e pedem muito mais (Radiant Grief 38, Winter's Bite 50). Filtre pelo nível máximo do momento em que você vai vestir a peça.", "A socketed rune raises the item's requirement: normal asks for 15, Greater 30, Perfect 50. On trade there are Winter's Bites and Wanderers asking for 15 or 50, and Radiant Griefs and Searing Touches asking for 30. Another trap: the Runemastered and Runeforged versions of the same unique use a better base and ask for much more (Radiant Grief 38, Winter's Bite 50). Filter by the maximum level of the moment you'll put the piece on.")},
 {"cat": L("Compras", "Shopping"), "lvl": L("Fácil", "Easy"), "title": L("Radiant Grief: nível 16, sem corromper", "Radiant Grief: level 16, uncorrupted"), "body": L("O nível da Radiance acompanha o do personagem, então pagar mais por uma cópia com Radiance alta não compra nada. Item corrompido não aceita runa, e a lista da autora conta com dois sockets: olhe quantos a sua tem antes de comprar. Se vier com menos, um Artificer's Orb adiciona.", "Radiance's level follows your character's, so paying more for a copy with a high Radiance buys nothing. A corrupted item takes no runes, and the author's list counts on two sockets: look at how many yours has before buying. If it has fewer, an Artificer's Orb adds one.")},
 {"cat": L("Preparo", "Preparation"), "lvl": L("Fácil", "Easy"), "title": L("Prepare tudo antes de criar o personagem", "Prepare everything before creating the character"), "body": L("Com o personagem principal: encaixe as runas, use o Perfect Jeweller's Orb na Radiance e um Greater na Blazing Glare, faça os anoints e guarde num baú só, na ordem dos níveis. O tempo que você ganha neste guia vem de não parar.", "On your main character: socket the runes, use the Perfect Jeweller's Orb on Radiance and a Greater on Blazing Glare, do the anoints and store it all in one tab, in level order. The time this guide saves comes from not stopping.")},
 {"cat": L("Preparo", "Preparation"), "lvl": L("Médio", "Medium"), "title": L("Anoint: Flamekeeper", "Anoint: Flamekeeper"), "body": L("20% de dano de fogo e 15% de Ignite Magnitude por centavos: Diluted Liquid Guilt + 2x Diluted Liquid Ire, em cada amuleto. Ponha no Astramentis e, se for usar, também na Fireflower.", "20% increased Fire Damage and 15% increased Ignite Magnitude for next to nothing: Diluted Liquid Guilt + 2x Diluted Liquid Ire per amulet. Put it on Astramentis and, if you'll wear it, on Fireflower too.")},
 {"cat": L("Preparo", "Preparation"), "lvl": L("Fácil", "Easy"), "title": L("Support Gems nível 5 cortam qualquer tier", "Level 5 Support Gems cut any tier"), "body": L("A autora pede 27 Uncut Support Gems de nível 5 para não ter de pensar. Muitos supports da lista são de tier 1 a 4 e saem de Uncut mais barato. Supports não têm nível mínimo: cada um só pede 5 do atributo dele, e esses 5 se somam.", "The author asks for 27 level 5 Uncut Support Gems so you don't have to think. Many supports on the list are tier 1 to 4 and can be cut from a cheaper Uncut. Supports have no minimum level: each only asks for 5 of its attribute, and those 5s add up.")},
 {"cat": L("Preparo", "Preparation"), "lvl": L("Fácil", "Easy"), "title": L("Não achou Scouring Flame por preço bom?", "Can't find a well priced Scouring Flame?"), "body": L("Use Magnified Area II no lugar: a Radiance perde força e ganha 45% de área. A build anda do mesmo jeito.", "Use Magnified Area II instead: Radiance loses strength and gains 45% area. The build runs the same.")},
 {"cat": L("Ritmo", "Pace"), "lvl": L("Fácil", "Easy"), "title": L("Correr sim, pular Rare não", "Run, but never skip a Rare"), "body": L("Com 40% de movimento você deixa muito monstro para trás e o nível cai em relação à área. Pare em todo Rare. Se mesmo assim ficar 3 ou mais níveis abaixo da área, limpe uma zona inteira antes do boss do ato.", "With 40% movement speed you leave a lot of monsters behind and fall below the area's level. Stop for every Rare. If you're still 3 or more levels under the area, clear one full zone before the act boss.")},
 {"cat": L("Ritmo", "Pace"), "lvl": L("Fácil", "Easy"), "title": L("Ative todo waypoint", "Touch every waypoint"), "body": L("A Wayfarer, da Wanderer, dá +5 de Armour e Evasion e +1% de resistências elementais por waypoint descoberto. Um waypoint pulado é defesa a menos.", "Wayfarer, from The Wanderer, gives +5 Armour and Evasion and +1% elemental resistances per waypoint discovered. A skipped waypoint is lost defence.")},
 {"cat": "Boss", "lvl": L("Médio", "Medium"), "title": L("Do 45 em diante, leve um golpe fraco", "From 45 on, take a weak hit"), "body": L("A Blazing Glare só dispara quando te acertam. Escolha o golpe leve do boss, deixe pegar, e o Ignite passa a queimar 80–100% mais rápido enquanto ele está cego. Continue desviando dos telegrafados.", "Blazing Glare only fires when you're hit. Pick the boss's light attack, let it land, and the Ignite burns 80–100% faster while it's Blinded. Keep dodging the telegraphed ones.")},
 {"cat": L("Outras classes", "Other classes"), "lvl": L("Fácil", "Easy"), "title": L("Cada classe tem a árvore dela", "Each class has its own tree"), "body": L("A árvore desta página é a de Duelist, que Mercenary segue igual. A autora publicou um PoB por ponto de partida: Duelist, Mercenary, Warrior e Druid em pobb.in/LRqDIycGV5-v (siga só o ramo que sai da sua classe até Burn Away, depois Burning Nature); Ranger e Huntress em pobb.in/E1sw9arxP9ea; Monk e Shadow em pobb.in/XXxgZW61qy82; Sorceress em pobb.in/kQQ-kj0OCCnj; Witch em pobb.in/j2nlc9QWBMbI. Itens, gems e rotação não mudam.", "The tree on this page is the Duelist's, which a Mercenary follows as is. The author published one PoB per starting point: Duelist, Mercenary, Warrior and Druid at pobb.in/LRqDIycGV5-v (follow only the branch from your class to Burn Away, then Burning Nature); Ranger and Huntress at pobb.in/E1sw9arxP9ea; Monk and Shadow at pobb.in/XXxgZW61qy82; Sorceress at pobb.in/kQQ-kj0OCCnj; Witch at pobb.in/j2nlc9QWBMbI. Items, gems and rotation don't change.")},
 {"cat": L("Economia", "Economy"), "lvl": L("Fácil", "Easy"), "title": L("Revenda na hora certa", "Resell at the right time"), "body": L(f"Quase todo o dinheiro está em quatro peças: The Wanderer, Seven-League Step, Astramentis e Greymake. O Greymake pode voltar à venda no 16. As outras, só depois do respec. Pela conta da autora, a perda final fica em 1 a 2 Divines.", f"Nearly all of the money sits in four pieces: The Wanderer, Seven-League Step, Astramentis and Greymake. Greymake can go back on sale at 16. The others only after the respec. By the author's count, the final loss is 1 to 2 Divines.")},
]
TROUBLESHOOT = [
 (L("Cheguei no 16 e não consigo vestir a Radiant Grief ou o cajado", "I'm 16 and can't equip Radiant Grief or the staff"), L("Duas causas. Atributo: a Radiant Grief pede 25 de Destreza, a The Searing Touch 31 de Inteligência, a Candlemaker 17, e o Greymake acabou de sair. Troque nós de atributo na árvore ou use um amuleto rare com os dois. Nível: se o item pede 30, ele veio com runa Greater; só espere ou compre outro.", "Two causes. Attributes: Radiant Grief needs 25 Dexterity, The Searing Touch 31 Intelligence, Candlemaker 17, and Greymake just left. Change attribute nodes on the tree or wear a rare amulet with both. Level: if the item asks for 30, it came with a Greater Rune; wait or buy another.")),
 (L("Os supports ficaram vermelhos depois da troca", "My supports turned red after the swap"), L("Cada support soma 5 no atributo dele. O conjunto do 16 pede 35 de Inteligência, 20 de Força e 15 de Destreza só em supports. Se faltar, deixe primeiro os cinco da Radiance e tire os da Orb of Storms. No 24 o Astramentis resolve.", "Each support adds 5 to its attribute's total. The level 16 setup needs 35 Intelligence, 20 Strength and 15 Dexterity in supports alone. If you're short, keep Radiance's five first and drop Orb of Storms's. At 24 Astramentis fixes it.")),
 (L("Minhas skills de adaga sumiram ou estão bloqueadas", "My dagger skills vanished or are locked"), L("É o esperado: Viper Strike, Ethereal Knives e Shroud exigem adaga, e no 16 você passou para um cajado. Tire as três da barra.", "That's expected: Viper Strike, Ethereal Knives and Shroud need a dagger, and at 16 you moved to a staff. Take all three off the bar.")),
 (L("A Radiance mata devagar", "Radiance kills slowly"), L("Confira nesta ordem: 1) os cinco supports estão nela? 2) você está no 20 e com a Blackflame? 3) a arma é a The Searing Touch? 4) você está perto o bastante? O raio é curto: passe por dentro do pack, não ao lado. 5) seu nível está abaixo da área? A Radiance sobe com o seu nível.", "Check in this order: 1) does it have all five supports? 2) are you 20 and wearing Blackflame? 3) is your weapon The Searing Touch? 4) are you close enough? The radius is short: run through the pack, not past it. 5) are you under the area's level? Radiance rises with yours.")),
 (L("Estou morrendo no Ato 1", "I'm dying in Act 1"), L("Quatro Lesser Body Rune no Greymake dão 120 de vida, que é muito para o Ato 1. Sem ele, troque o body por um Coat of Red (+80–100 de vida). Em boss, saia do Stealth só para bater e guarde a rolagem para o golpe grande.", "Four Lesser Body Runes in Greymake give 120 life, a lot for Act 1. Without it, swap your body for a Coat of Red (+80–100 life). On bosses, leave Stealth only to strike and keep your dodge roll for the big hit.")),
 (L("A Ethereal Knives não causa dano em Stealth", "Ethereal Knives deals no damage in Stealth"), L("É assim mesmo: saindo da Shroud ela só deixa Spectral Impales. O dano aparece quando a Viper Strike acerta depois e extrai os Impales. Fora do Stealth as facas machucam normalmente.", "That's how it works: out of Shroud it only leaves Spectral Impales. The damage shows when Viper Strike hits afterwards and extracts them. Outside Stealth the knives hurt as normal.")),
 (L("O boss demora demais entre o 16 e o 44", "Bosses take too long between 16 and 44"), L("A Radiance sozinha resolve em algo como 15 a 20 segundos, segundo a autora. Para acelerar: três orbs, espere elas sumirem e deixarem as Infusions, e só então segure a Ember Fusillade até o máximo. Soltar antes do máximo joga fora o bônus de 5% por Ember. Confira também o nível da Frost Bomb: com a gem velha, a Exposure não pega no boss. E fique perto o tempo todo.", "Radiance alone takes something like 15 to 20 seconds, according to the author. To speed up: three orbs, wait for them to expire and leave their Infusions, and only then hold Ember Fusillade to the maximum. Letting go early throws away the 5% per Ember bonus. Check Frost Bomb's level too: with an old gem, the Exposure doesn't work on the boss. And stay close the whole time.")),
 (L("O boss não fica cego com a Solerai's Radiance", "The boss isn't getting Blinded with Solerai's Radiance"), L("A Blazing Glare só dispara quando um hit te acerta, e alcança 3 metros. Se você desvia de tudo ou luta de longe, ela nunca dispara.", "Blazing Glare only fires when a hit lands on you, and it reaches 3 metres. If you dodge everything or fight from range, it never fires.")),
 (L("Perco muita vida depois da Fireflower", "I lose a lot of life after putting on Fireflower"), L("Ela devolve 100 de dano de fogo por inimigo incendiado, e a Radiance incendeia o pack inteiro de uma vez. Leve a resistência a fogo ao cap, use a Life Flask durante os packs ou volte para o Astramentis e guarde a Fireflower para bosses.", "It returns 100 fire damage per enemy Ignited, and Radiance Ignites the whole pack at once. Cap your fire resistance, use your Life Flask during packs, or go back to Astramentis and keep Fireflower for bosses.")),
 (L("Apareceram skills que o guia não cita", "Skills the guide doesn't mention showed up"), L("Elas vêm dos uniques: Solar Orb (The Searing Touch), Candlemaker's Incinerate (Candlemaker), Storm Caster (Byrnabas), Blessing of Lunaris (The Everlasting Gaze). Nenhuma faz parte da rotação: deixe fora da barra.", "They come from the uniques: Solar Orb (The Searing Touch), Candlemaker's Incinerate (Candlemaker), Storm Caster (Byrnabas), Blessing of Lunaris (The Everlasting Gaze). None is part of the rotation: leave them off the bar.")),
 (L("Não fecho o Spirit", "Spirit doesn't add up"), L("Withering Presence custa 30 e a Vitality I soma 20. Com os 30 do Ato 1 só cabe a primeira. As duas juntas pedem o segundo bônus (Ignagduk, no Azak Bog) ou um Beacon of Azis no 30.", "Withering Presence costs 30 and Vitality I adds 20. Act 1's 30 only fits the first. Both together need the second bonus (Ignagduk, in the Azak Bog) or a Beacon of Azis at 30.")),
]
ATLAS_CHECK = [
 dict(stage=L("Antes de sair do Ato 6", "Before leaving Act 6"), goal=L("24 pontos de quest, 100 de Spirit e o próximo guia aberto", "24 quest points, 100 Spirit and your next guide open"), gear="Collapsing Horizon"),
 dict(stage=L("Primeiros mapas", "First maps"), goal=L("Só para juntar gold e as gems que faltam", "Only to gather gold and the gems you're missing"), gear="Radiant Grief"),
 dict(stage=L("O respec", "The respec"), goal=L("Arma, gems e gold prontos; tudo numa parada só", "Weapon, gems and gold ready; all in one stop"), gear=L("As peças do outro guia", "The other guide's pieces")),
 dict(stage=L("Depois", "After"), goal=L("Revender The Wanderer, Seven-League Step e Astramentis", "Resell The Wanderer, Seven-League Step and Astramentis"), gear="—"),
]
CRAFT = [
 L("Esta build se compra pronta. Craft só faz sentido para tapar um buraco até o unique da lista chegar.", "This build is bought finished. Crafting only makes sense to plug a hole until the unique on the list arrives."),
 L("Amuleto do 16 ao 23: Lapis ou Jade Amulet branco, Transmutation e Augmentation até sair Inteligência ou Destreza.", "Amulet from 16 to 23: white Lapis or Jade Amulet, Transmutation and Augmentation until you get Intelligence or Dexterity."),
 L("Resistência faltando do Ato 4 em diante: um anel de resistência no lugar da Cracklecreep, nunca no lugar da Blackflame.", "Short on resistance from Act 4 on: a resistance ring in place of Cracklecreep, never in place of Blackflame."),
 L("Runas: Lesser não têm requisito de nível, normais pedem 15, Greater 30. Troque as da Radiant Grief e do cajado no 30.", "Runes: Lesser have no level requirement, normal ones ask for 15, Greater 30. Swap the ones in Radiant Grief and the staff at 30."),
]
CASES = [
 (L("Este é o meu primeiro personagem", "This is my first character"), L("Então este não é o seu guia: ele depende de comprar uniques com Divines que você ainda não tem. Comece por um guia de endgame da sua classe, que também ensina a campanha, e volte aqui no segundo personagem.", "Then this isn't your guide: it depends on buying uniques with Divines you don't have yet. Start with an endgame guide for your class, which also covers the campaign, and come back here for your second character.")),
 (L("Não quero pagar a The Wanderer", "I don't want to pay for The Wanderer"), L(f"Não pague: ela custa ~{WPT} Div, mais que todo o resto somado, e não aumenta o dano. Use Foxshade ou qualquer body com vida. Você perde até 20% de XP, a defesa dos waypoints e nada mais.", f"Then don't: it costs ~{WEN} Div, more than everything else combined, and adds no damage. Use Foxshade or any body with life. You lose up to 20% XP, the waypoint defences and nothing else.")),
 (L("Tenho pouco dinheiro: qual é o mínimo?", "I'm short on money: what's the minimum?"), L(f"Tire The Wanderer, Seven-League Step, Astramentis e Greymake: o resto dos uniques soma ~{LPT} Div em {DPT}. O dano fica quase igual; você corre menos e precisa resolver os atributos na árvore.", f"Drop The Wanderer, Seven-League Step, Astramentis and Greymake: the remaining uniques add up to ~{LEN_} Div on {DEN}. Damage stays nearly the same; you run slower and have to solve attributes on the tree.")),
 (L("Comprei a Radiant Grief antes do 16", "I bought Radiant Grief before 16"), L("Guarde no baú já com os supports e as runas de nível 15. Ela não equipa antes do 16.", "Keep it in the stash with its supports and level 15 runes already in. It doesn't equip before 16.")),
 (L("Passei do 20 sem a Blackflame", "I'm past 20 without Blackflame"), L("Compre já: é o maior ganho por preço depois da própria Radiant Grief. Até ela chegar, o Ignite é de fogo e a Frost Bomb no boss ajuda a Radiance também.", "Buy it now: it's the biggest gain for its price after Radiant Grief itself. Until it arrives the Ignite is fire, and Frost Bomb on the boss helps Radiance too.")),
 (L("Já estou no 45 sem a Solerai's Radiance", "I'm already 45 without Solerai's Radiance"), L("Siga com o Byrnabas e a rotação de três orbs: funciona até o fim, só mata boss mais devagar.", "Stay on Byrnabas and the three orb rotation: it works to the end, it just kills bosses slower.")),
 (L("Quero começar no meio, com um personagem já criado", "I want to start midway, on an existing character"), L("Pode, a partir do 16: compre a lista do seu nível, faça o respec até Burn Away e Burning Nature e entre na fase certa. O Ato 1 é a única parte de adaga.", "You can, from 16 on: buy the list for your level, respec to Burn Away and Burning Nature and join at the right phase. Act 1 is the only dagger part.")),
]
SOURCES = [
 dict(name="Allie: All Class Radiant Grief Leveling Guide (Mobalytics)", use=L("Fonte principal: skills, supports, itens, runas, ordem das trocas e as três etapas da árvore. Guia atualizado em 28/12/2026", "Main source: skills, supports, items, runes, swap order and the tree's three stages. Guide updated on 2026-12-28"), url=GUIDE_URL),
 dict(name=L("PoB da autora: Duelist, Mercenary, Warrior e Druid", "Author's PoB: Duelist, Mercenary, Warrior and Druid"), use=L("Árvore com os três pontos de partida; siga só o da sua classe", "Tree with all three starting points; follow only your class's"), url=POB_URL),
 dict(name=L("PoB da autora: Ranger e Huntress", "Author's PoB: Ranger and Huntress"), use=L("Árvore de leveling", "Leveling tree"), url="https://pobb.in/E1sw9arxP9ea"),
 dict(name=L("PoB da autora: Monk e Shadow", "Author's PoB: Monk and Shadow"), use=L("Árvore de leveling", "Leveling tree"), url="https://pobb.in/XXxgZW61qy82"),
 dict(name=L("PoB da autora: Sorceress", "Author's PoB: Sorceress"), use=L("Árvore de leveling", "Leveling tree"), url="https://pobb.in/kQQ-kj0OCCnj"),
 dict(name=L("PoB da autora: Witch", "Author's PoB: Witch"), use=L("Árvore de leveling", "Leveling tree"), url="https://pobb.in/j2nlc9QWBMbI"),
 dict(name="Path of Building (PoE2)", use=L("Descrições, tiers, Spirit e números das gems e supports", "Descriptions, tiers, Spirit and numbers of gems and supports"), url="https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2"),
 dict(name="PoE2DB", use=L("Requisitos dos uniques, efeito e nível das runas, regras do Ignite, tiers de mods", "Unique requirements, rune effects and levels, Ignite rules, modifier tiers"), url="https://poe2db.tw/us/Radiant_Grief"),
 dict(name="RePoE2", use=L("Requisitos das bases e pontos da árvore", "Base requirements and passive tree data"), url="https://github.com/repoe-fork/repoe-poe2"),
]
FIXES = [
 L("Este é um guia de campanha. A fonte vai do nível 1 ao Ato 6; a fase 66–100 é nossa e existe só para dizer como sair daqui.", "This is a campaign guide. The source covers level 1 to Act 6; the 66–100 phase is ours and exists only to say how to leave."),
 L("As seis fases são divisão nossa. A autora usa três: Act 1, Level 16 to Act 4 e Act 5 & 6.", "The six phases are our split. The author uses three: Act 1, Level 16 to Act 4 and Act 5 & 6."),
 L("Árvore: os 86 nós são os do planner da autora para este ponto de partida. A ordem é nossa depois de Burn Away: Burning Nature primeiro, como ela pede, e o resto pelo dano que cada ponto traz. Cada fase mostra só os pontos que um personagem daquele nível tem (nível menos 1, mais 2 por quest).", "Tree: the 86 nodes are the author's planner for this starting point. The order after Burn Away is ours: Burning Nature first, as she asks, and the rest by the damage each point brings. Each phase shows only the points a character of that level has (level minus 1, plus 2 per quest)."),
 L("A autora diz para trocar as runas por Greater no 35. O requisito delas é 30, então a troca aqui está no 30.", "The author says to swap to Greater Runes at 35. Their requirement is 30, so here the swap is at 30."),
 L("O planner da autora ainda mostra o Byrnabas nos Atos 5 e 6, mas o texto dela troca por Solerai's Radiance no 45. Seguimos o texto.", "The author's planner still shows Byrnabas in Acts 5 and 6, but her text swaps it for Solerai's Radiance at 45. We follow the text."),
 L("A fonte lista Vitality I na Withering Presence desde o 16. As duas reservam 50 de Spirit e até perto do nível 40 você tem 30: por isso ela entra depois aqui.", "The source lists Vitality I on Withering Presence from 16. Together they reserve 50 Spirit and until around level 40 you have 30: that's why it comes later here."),
 L("A fonte inclui penetração de fogo entre o que escala a Radiance. Pela regra do Ignite, penetração vale para o hit e não para o Ignite: tratamos Burn Away como 15% de dano de fogo e 10% de Ignite Magnitude.", "The source counts fire penetration among what scales Radiance. By the Ignite rules penetration applies to the hit and not to the Ignite: we treat Burn Away as 15% fire damage and 10% Ignite Magnitude."),
 L("Inferência nossa, não testada no jogo: com a Blackflame o Ignite é dano de caos, então Exposure e redução de resistência a fogo deixam de ajudá-lo e só servem à Ember Fusillade. A autora diz que a Frost Bomb ajuda as duas.", "Our inference, not tested in game: with Blackflame the Ignite is chaos damage, so Exposure and lowered fire resistance stop helping it and only serve Ember Fusillade. The author says Frost Bomb helps both."),
 L("Não confirmado: se um inimigo com Ignite de caos conta como Burning, o que decide se Intense Flames e Explosive Impact funcionam por completo; e quantos sockets cada cópia da Radiant Grief traz.", "Not confirmed: whether an enemy with a chaos Ignite counts as Burning, which decides if Intense Flames and Explosive Impact fully work; and how many sockets each copy of Radiant Grief has."),
 L("A terceira Orb of Storms com o Byrnabas vem da rotação da autora; os dados não dizem com todas as letras que a orb é uma Storm Skill.", "The third Orb of Storms with Byrnabas comes from the author's rotation; the data doesn't spell out that the orb is a Storm Skill."),
 L("The Searing Touch: a lista do poe.ninja mostra nível 78, mas o requisito do próprio item é 16. Usamos 16. Com a Dusk Vigil acontece o mesmo: a lista mostra 52, o item não pede nível (PoE2DB). Ela aparece aqui no 16 porque só serve com a Radiant Grief.", "The Searing Touch: the poe.ninja list shows level 78, but the item's own requirement is 16. We use 16. The same happens with Dusk Vigil: the list shows 52, the item has no level requirement (PoE2DB). It shows up here at 16 because it's only useful with Radiant Grief."),
 L("Os dados não mostram requisito de nível no Soul Core of Citaqualotl, e a autora o encaixa na The Wanderer antes do nível 1. Se o jogo mostrar um requisito, encaixe quando chegar nele.", "The data shows no level requirement on Soul Core of Citaqualotl, and the author sockets it in The Wanderer before level 1. If the game shows a requirement, socket it when you reach it."),
 L("Custo total: soma dos preços coletados, uma cópia de cada item da lista. Fora da conta: Scouring Flame e as 27 Support Gems, que não têm preço nos nossos dados. A autora fala em 5 a 10 Divines.", "Total cost: the sum of collected prices, one copy of each item on the list. Not counted: Scouring Flame and the 27 Support Gems, which have no price in our data. The author says 5 to 10 Divines."),
 L("Foxshade, Goldrim, Igniferis, Beacon of Azis, Gifts from Above, Dusk Vigil, charms e flasks são sugestões nossas. O nível dos Trials é estimativa.", "Foxshade, Goldrim, Igniferis, Beacon of Azis, Gifts from Above, Dusk Vigil, charms and flasks are our suggestions. Trial levels are estimates."),
 L("Não publicamos DPS nem vida efetiva: a fonte não traz medição.", "We publish no DPS or effective life: the source has no measurements."),
]
UI = dict(
 setNote=L("rares com atributos, vida e resistência para tapar buracos.", "rares with attributes, life and resistance to plug holes."),
 carry=r"^(Radiance|Viper Strike)$", box=L("SKILLS", "SKILLS"), spiritWhat=L("(buffs persistentes)", "(persistent buffs)"),
 mechBtn=L("Abrir Radiance & Compras", "Open Radiance & Shopping"), dmg2=L("skills de boss", "boss skills"), dmgBar=L("Dano automático / skills de boss (estimativa)", "Automatic damage / boss skills (estimate)"),
 dmgLegend=L("dano das skills de boss (proporção estimada, sem medição)", "boss skill damage (estimated ratio, not measured)"),
 earlyGone=L("As skills iniciais já saíram da barra: você passou do nível {u}.", "Starting skills already left the bar: you're past level {u}."),
 earlyNote=L("Versão de começo; muda no nível ~{u}.", "Early version; it changes around level {u}."),
 treeIntro=L("Árvore de leveling da Duelist no patch {patch}, igual para Mercenary. Primeiro Burn Away, depois Burning Nature. Outras classes: use o PoB da autora (aba Truques ou Fontes). Esta árvore é provisória: ela inteira é devolvida no 66.", "The Duelist's leveling tree on patch {patch}, the same for a Mercenary. Burn Away first, then Burning Nature. Other classes: use the author's PoB (Tricks or Sources tab). This tree is temporary: all of it is refunded at 66."),
 set1=L("não usado", "unused"), set2=L("não usado", "unused"), asc="Master at Arms", cls="Duelist",
 respecTip=L("Só há um respec: completo, no 66, para a árvore do próximo guia. Antes disso, no máximo reescolha nós de atributo no 16, no 52 e no 61.", "There's only one respec: a full one, at 66, into the next guide's tree. Before that, at most re-pick attribute nodes at 16, 52 and 61."),
 routeIntro=L("Cinco fases até o fim da campanha e uma sexta que diz como sair. Adagas até o 15, Radiance do 16 em diante.", "Five phases to the end of the campaign and a sixth that tells you how to leave. Daggers until 15, Radiance from 16 on."),
 socketPrio=[L("Radiance: Perfect Jeweller's (5 supports)", "Radiance: Perfect Jeweller's (5 supports)"), L("Viper Strike e Ethereal Knives: Greater (4), se sobrar", "Viper Strike and Ethereal Knives: Greater (4), if you have spares"), L("Ember Fusillade: Greater (4)", "Ember Fusillade: Greater (4)"), L("Blazing Glare: Greater (4), antes do 45", "Blazing Glare: Greater (4), before 45"), L("Orb of Storms: Lesser (3) basta", "Orb of Storms: a Lesser (3) is enough")],
 permIntro=L("Faça todas, mesmo com pressa: elas valem para o próximo guia também. Em Spirit e pontos de passiva não há escolha a fazer. Nas quests com escolha a autora não indica nenhuma: decida pelo guia de endgame da sua classe.", "Do them all, even in a hurry: they count for the next guide too. Spirit and passive points have no choice to make. On quests with a choice the author names none: decide by your class's endgame guide."),
 atlasCards=[[L("Não invista aqui", "Don't invest here"), L("Cada Divine posto neste conjunto depois do 65 é um Divine a menos no próximo.", "Every Divine put into this set after 65 is one less for the next.")],
             [L("O que levar para o próximo guia", "What to take into the next guide"), L("Os 100 de Spirit, os 24 pontos de quest, a Seven-League Step até ter botas com vida, e o dinheiro da revenda.", "The 100 Spirit, the 24 quest points, Seven-League Step until you have boots with life, and the resale money.")]],
 foot=L("Baseado no guia da Allie no Mobalytics; dados de Path of Building, PoE2DB e RePoE2; preços do poe.ninja", "Based on Allie's guide on Mobalytics; data from Path of Building, PoE2DB and RePoE2; prices from poe.ninja"),
)
CHAR = dict(
 intro=L("Marque o que já comprou e preencha os números. Do 14 em diante a página avisa se falta atributo para a troca do 16. Tudo fica salvo neste navegador.", "Tick what you already bought and fill in the numbers. From 14 on the page warns you if you lack attributes for the swap at 16. Everything is saved in this browser."),
 nums=[["spirit", L("Spirit máximo", "Max Spirit"), L("ex.: 60", "e.g. 60")], ["int", L("Inteligência (sem o Greymake)", "Intelligence (without Greymake)"), L("ex.: 35", "e.g. 35")], ["dex", L("Destreza (sem o Greymake)", "Dexterity (without Greymake)"), L("ex.: 25", "e.g. 25")], ["fire", L("Resistência a fogo", "Fire resistance"), "75"]],
 tiles=[[L("Spirit reservado", "Spirit reserved"), "used"], [L("Spirit livre", "Spirit free"), "free"], [L("Inteligência", "Intelligence"), "int"], [L("Destreza", "Dexterity"), "dex"]],
 halve="", halveLabel="", halveTip="",
 buffs=[dict(key="je", name="Jagged Edge", cost=30), dict(key="wp", name="Withering Presence", cost=30), dict(key="vit", name="Vitality I", cost=20)],
 own=[["gear", n, n] for n in ("Winter's Bite", "The Wanderer", "Seven-League Step", "Greymake", "Northpaw", "Blackheart", "The Everlasting Gaze", "Midnight Braid", "Radiant Grief", "The Searing Touch", "Candlemaker",
                               "Byrnabas", "Cracklecreep", "Blackflame", "Astramentis", "Solerai's Radiance", "Fireflower", "Collapsing Horizon")] + [
  ["gem", "viper", "Viper Strike"], ["gem", "shroud", "Shroud"], ["gem", "ek", "Ethereal Knives"], ["gem", "je", "Jagged Edge (30)"], ["gem", "wp", "Withering Presence (30)"], ["gem", "vit", "Vitality I (20)"],
  ["gem", "ember", "Ember Fusillade"], ["gem", "orb", "Orb of Storms"], ["gem", "bomb", "Frost Bomb"], ["gem", "scour", "Scouring Flame"],
  ["tree", "burnaway", "Burn Away"], ["tree", "burning", "Burning Nature"]],
 rules=[
  dict(when=dict(lvMin=1, lvMax=15, notOwn=["Radiant Grief"]), lvl="warn", t=L("Compre a Radiant Grief agora", "Buy Radiant Grief now"), d=L("Sem corromper, requisito de nível 16. Deixe pronta com runas e supports: a troca tem de acontecer no minuto do 16.", "Uncorrupted, level 16 requirement. Have it ready with runes and supports: the swap should happen the minute you hit 16."), tab="gear"),
  dict(when=dict(lvMin=1, lvMax=15, notOwn=["Winter's Bite"]), lvl="tip", t=L("Duas Winter's Bite", "Two Winter's Bites"), d=L("São o Ato 1 inteiro por centavos de Divine. Confira se pedem nível 1.", "They're all of Act 1 for a sliver of a Divine. Check that they ask for level 1."), tab="gear"),
  dict(when=dict(lvMin=2, lvMax=15, notOwn=["shroud"]), lvl="warn", t="Shroud", d=L("Uncut nível 1 do Mysterious Campsite, em Clearfell.", "Level 1 Uncut from the Mysterious Campsite, in Clearfell."), tab="skills"),
  dict(when=dict(lvMin=4, lvMax=15, notOwn=["ek"]), lvl="tip", t="Ethereal Knives", d=L("Uncut nível 2 do boss do Burrow, em Clearfell.", "Level 2 Uncut from the Burrow boss, in Clearfell."), tab="skills"),
  dict(when=dict(lvMin=14, lvMax=23, numLt=["int", 31]), lvl="bad", t=L("Falta Inteligência para o cajado", "Not enough Intelligence for the staff"), d=L("A The Searing Touch pede 31, e os supports juntos pedem 35. Mude nós de atributo ou use um amuleto rare.", "The Searing Touch needs 31, and the supports together need 35. Change attribute nodes or wear a rare amulet."), tab="mech"),
  dict(when=dict(lvMin=14, lvMax=23, numLt=["dex", 25]), lvl="bad", t=L("Falta Destreza para a Radiant Grief", "Not enough Dexterity for Radiant Grief"), d=L("Ela pede 25. São no máximo três nós de atributo na Duelist.", "It needs 25. That's at most three attribute nodes on the Duelist."), tab="mech"),
  dict(when=dict(lvMin=16, notOwn=["Radiant Grief"]), lvl="bad", t=L("Sem Radiant Grief não há build", "No Radiant Grief, no build"), d=L(f"Continue de adaga e compre a sua: custa {RPT} Div.", f"Stay on daggers and buy yours: it costs {REN} Div."), tab="gear"),
  dict(when=dict(lvMin=16, own=["Radiant Grief"], notOwn=["The Searing Touch", "Collapsing Horizon"]), lvl="warn", t="The Searing Touch", d=L("100% de Ignite Magnitude no nível 16. A lista diz 78, o item pede 16.", "100% Ignite Magnitude at level 16. The list says 78, the item asks for 16."), tab="gear"),
  dict(when=dict(lvMin=16, own=["Radiant Grief"], notOwn=["scour"]), lvl="tip", t="Scouring Flame", d=L("50% mais Ignite Magnitude na Radiance. Só no trade; sem ela, Magnified Area II.", "50% more Ignite Magnitude on Radiance. Trade only; without it, Magnified Area II."), tab="skills"),
  dict(when=dict(lvMin=20, notOwn=["Blackflame"]), lvl="warn", t="Blackflame", d=L("O maior salto de dano depois da troca do 16. Entra no lugar do último Blackheart.", "The biggest damage jump after the swap at 16. Takes the last Blackheart's place."), tab="gear"),
  dict(when=dict(lvMin=24, lvMax=60, notOwn=["Astramentis"]), lvl="tip", t="Astramentis", d=L("Resolve todos os atributos. Sem ele, use Beacon of Azis (30) e conte os nós da árvore.", "Solves every attribute. Without it, use Beacon of Azis (30) and count your tree's nodes."), tab="gear"),
  dict(when=dict(lvMin=24, notOwn=["burning"], lvMax=65), lvl="tip", t="Burning Nature", d=L("O segundo alvo da árvore, a partir do nível 24.", "The tree's second target, from level 24."), tab="arvore"),
  dict(when=dict(lvMin=42, lvMax=65, own=["wp"], notOwn=["vit"]), lvl="tip", t="Vitality I", d=L("Com 60 de Spirit ela já cabe na Withering Presence.", "With 60 Spirit it now fits on Withering Presence."), tab="skills"),
  dict(when=dict(lvMin=45, lvMax=65, notOwn=["Solerai's Radiance"]), lvl="warn", t="Solerai's Radiance", d=L("Ignite 80–100% mais rápido em inimigo cego. Muda o jeito de matar boss.", "Ignites 80–100% faster on Blinded enemies. It changes how you kill bosses."), tab="gear"),
  dict(when=dict(lvMin=52, own=["Fireflower"], numLt=["fire", 75]), lvl="bad", t=L("Fireflower sem resistência a fogo no cap", "Fireflower without capped fire resistance"), d=L("Cada inimigo incendiado devolve 100 de dano de fogo em você.", "Each enemy you Ignite returns 100 fire damage to you."), tab="gear"),
  dict(when=dict(lvMin=59, lvMax=65, numLt=["dex", 84]), lvl="warn", t=L("Destreza para a Collapsing Horizon", "Dexterity for Collapsing Horizon"), d=L("Ela pede 84 no nível 61.", "It needs 84 at level 61."), tab="mech"),
  dict(when=dict(lvMin=66), lvl="bad", t=L("Este guia acabou", "This guide is over"), d=L("Escolha o guia de endgame da sua classe (aba Radiance & Compras), faça o respec e revenda os itens.", "Pick your class's endgame guide (Radiance & Shopping tab), respec and resell the items."), tab="mech"),
 ],
)
ADAPT_SWAPS = [
 dict(pids=["a2"], when=dict(own=["viper"], notOwn=["Radiant Grief"]), gemsFrom="a1", note=L("Sem a Radiant Grief: mostrando as skills de adaga do Ato 1.", "No Radiant Grief: showing Act 1's dagger skills.")),
 dict(pids=["a4"], when=dict(own=["Byrnabas"], notOwn=["Solerai's Radiance"]), gemsFrom="a3", note=L("Sem a Solerai's Radiance: mostrando a versão com Byrnabas e três orbs.", "No Solerai's Radiance: showing the version with Byrnabas and three orbs.")),
]
TREE_RULES = [
 dict(when=dict(lvMin=1, lvMax=18, notOwn=["burnaway"]), t=L("Vá direto para Burn Away antes de qualquer desvio.", "Go straight to Burn Away before any detour."), node="Burn Away"),
 dict(when=dict(lvMin=24, lvMax=65, notOwn=["burning"]), t=L("Burning Nature: 25% de dano de fogo.", "Burning Nature: 25% increased Fire Damage."), node="Burning Nature"),
 dict(when=dict(lvMin=66), t=L("Respec: siga a árvore do guia de endgame da sua classe.", "Respec: follow your class's endgame guide's tree.")),
]
for _r in TREE_RULES: _r.setdefault("node", "")
TIMING_KEY = {n: n for n in ("Winter's Bite", "The Wanderer", "Seven-League Step", "Greymake", "Radiant Grief", "The Searing Touch", "Blackflame", "Astramentis", "Solerai's Radiance", "Fireflower", "Collapsing Horizon")}
TIMING_KEY.update({"Viper Strike": "viper", "Shroud": "shroud", "Ethereal Knives": "ek", "Jagged Edge": "je", "Withering Presence": "wp", "Ember Fusillade": "ember"})


def _req(n, extra_pt, extra_en):
    pt, en = _num(_price(n))
    u = "~" if pt[0].isdigit() else ""
    return L(f"{extra_pt}; {u}{pt} Div", f"{extra_en}; {u}{en} Div")


T("item", "Winter's Bite", 1, _req("Winter's Bite", "Glass Shank, sem requisito; compre duas", "Glass Shank, no requirement; buy two"), L("Do 1 ao 15.", "From 1 to 15."), L("Freeze garantido e Impales: é o dano do Ato 1.", "Guaranteed Freeze and Impales: it's Act 1's damage."), "—", L("Depois do 16, venda ou guarde.", "After 16, sell or store them."))
T("item", "The Wanderer", 1, _req("The Wanderer", "Leather Vest, sem requisito", "Leather Vest, no requirement"), L("Do 1 ao 65.", "From 1 to 65."), L("XP e defesa por waypoint.", "XP and defence per waypoint."), "—", L("Comprar no meio da campanha ainda ajuda, mas o bônus de XP cai 1% a cada 5 níveis.", "Buying it midway still helps, but the XP bonus drops 1% every 5 levels."))
T("item", "Seven-League Step", 1, _req("Seven-League Step", "Featherweight Boots, sem requisito", "Featherweight Boots, no requirement"), L("Do 1 ao 65.", "From 1 to 65."), L("40% de movimento.", "40% movement speed."), "—", L("Vale em qualquer nível.", "Worth it at any level."))
T("item", "Greymake", 5, _req("Greymake", "Brimmed Helm nível 5", "Level 5 Brimmed Helm"), L("Do 5 ao 15.", "From 5 to 15."), L("Atributos e quatro sockets de vida.", "Attributes and four life sockets."), L("Guarde até o 5.", "Store it until 5."), L("Depois do 12 não vale mais comprar.", "After 12 it's not worth buying any more."))
T("item", "Radiant Grief", 16, _req("Radiant Grief", "Lace Hood nível 16, 25 de Destreza", "Level 16 Lace Hood, 25 Dexterity"), L("No minuto do 16.", "The minute you hit 16."), L("A Radiance: a build começa aqui.", "Radiance: the build starts here."), L("Prepare runas e supports e espere.", "Prepare runes and supports and wait."), L("Troque assim que puder, em qualquer nível.", "Swap as soon as you can, at any level."))
T("item", "The Searing Touch", 16, _req("The Searing Touch", "Pyrophyte Staff nível 16, 31 de Inteligência", "Level 16 Pyrophyte Staff, 31 Intelligence"), L("Junto com a Radiant Grief.", "Together with Radiant Grief."), L("100% de Ignite Magnitude e fogo que se espalha.", "100% Ignite Magnitude and fire that spreads."), L("Runas Desert normais, não Greater: elas pediriam nível 30.", "Normal Desert Runes, not Greater: those would ask for level 30."), L("Vale até o 60.", "Worth it until 60."))
T("item", "Blackflame", 20, _req("Blackflame", "Amethyst Ring nível 20", "Level 20 Amethyst Ring"), L("No 20.", "At 20."), L("Ignite de caos com 80–100% de Ignite Magnitude.", "Chaos Ignite with 80–100% Ignite Magnitude."), "—", L("Compre em qualquer nível.", "Buy it at any level."))
T("item", "Astramentis", 24, _req("Astramentis", "Stellar Amulet nível 24", "Level 24 Stellar Amulet"), L("No 24.", "At 24."), L("Todos os requisitos resolvidos.", "Every requirement solved."), L("Unja com Flamekeeper enquanto espera.", "Anoint it with Flamekeeper while you wait."), L("Útil até o 65.", "Useful until 65."))
T("item", "Solerai's Radiance", 45, _req("Solerai's Radiance", "Plate Belt nível 45", "Level 45 Plate Belt"), L("No 45.", "At 45."), L("Blazing Glare: Blind e Ignite quase no dobro da velocidade.", "Blazing Glare: Blind, and Ignites at almost twice the speed."), L("Fique com o Byrnabas pela terceira orb.", "Stay on Byrnabas for the third orb."), "—")
T("item", "Fireflower", 52, _req("Fireflower", "Solar Amulet nível 52", "Level 52 Solar Amulet"), L("Do 52 em diante, opcional.", "From 52 on, optional."), L("+1–3 níveis de skills de fogo.", "+1–3 levels to Fire Skills."), L("Resolva a resistência a fogo e os atributos antes.", "Sort out fire resistance and attributes first."), L("Perto do 65, não compre.", "Close to 65, don't buy it."))
T("item", "Collapsing Horizon", 61, _req("Collapsing Horizon", "Aeonic Quarterstaff nível 61, 84 de Destreza e 34 de Inteligência", "Level 61 Aeonic Quarterstaff, 84 Dexterity and 34 Intelligence"), L("No 61.", "At 61."), L("Dano elemental e níveis de skill.", "Elemental damage and skill levels."), L("Junte a Destreza.", "Gather the Dexterity."), L("Se já está no 64, pule.", "If you're already 64, skip it."))
T("skill", "Shroud", 2, L("Uncut nível 1", "Level 1 Uncut"), L("Clearfell, Mysterious Campsite.", "Clearfell, Mysterious Campsite."), L("Movimento, Stealth e Ambush.", "Movement, Stealth and Ambush."), "—", L("Sai no 16.", "Leaves at 16."))
T("skill", "Ethereal Knives", 3, L("Uncut nível 2, personagem 3", "Level 2 Uncut, character level 3"), L("Clearfell, boss do Burrow.", "Clearfell, Burrow boss."), L("Impales em Rare e boss.", "Impales on Rares and bosses."), "—", L("Sai no 16.", "Leaves at 16."))
T("skill", "Jagged Edge", 11, L("Spirit Gem nível 4, 30 Spirit", "Level 4 Spirit Gem, 30 Spirit"), L("Depois do King in the Mists.", "After the King in the Mists."), L("Dano físico extra ao extrair Impales.", "Extra physical damage when you extract Impales."), L("Precisa dos 30 de Spirit.", "Needs the 30 Spirit."), L("No 16 vira Withering Presence.", "At 16 it becomes Withering Presence."))
T("skill", "Ember Fusillade", 16, L("Uncut nível 5, 28 de Inteligência", "Level 5 Uncut, 28 Intelligence"), L("Junto com a troca do 16.", "Together with the swap at 16."), L("Dano de boss até a Solerai's Radiance.", "Boss damage until Solerai's Radiance."), "—", L("Fica na barra até o fim, com uso menor.", "Stays on the bar to the end, used less."))
T("skill", "Withering Presence", 16, L("Spirit Gem nível 4, 30 Spirit", "Level 4 Spirit Gem, 30 Spirit"), L("No 16, reformando a Jagged Edge no Hooded One.", "At 16, by reshaping Jagged Edge at the Hooded One."), L("Withered em volta, que a Blackflame aproveita a partir do 20.", "Withered around you, which Blackflame uses from 20 on."), "—", "—")

_shop = [[str(lv), L(f"{q}x {n}", f"{q}x {n}") if q > 1 else n, L(pt, en), HINT.get(n, "—") if n not in ("Collapsing Horizon",) else L("Sem runa", "No rune"), div(_price(n, q))] for lv, n, q, pt, en in SHOP]
_cur = [[f"{q}x", n, div(_price(n, q))] for n, q in SHOP_CUR]
NEXT = [
 ("Duelist", L("Flash Step Eviscerate (Master at Arms) ou Squire Aurabot (Knight)", "Flash Step Eviscerate (Master at Arms) or Squire Aurabot (Knight)"), "11 / 11 / 7", L("5 de Int, 3 de Dex", "5 Int, 3 Dex"), "LRqDIycGV5-v"),
 ("Mercenary", L("Tactician Pin2Win*, Cleaving Thunder*, Frost Cyclone* ou Spear Twister*", "Tactician Pin2Win*, Cleaving Thunder*, Frost Cyclone* or Spear Twister*"), "11 / 11 / 7", L("5 de Int, 3 de Dex", "5 Int, 3 Dex"), "LRqDIycGV5-v"),
 ("Warrior", "Smith of Kitava Shield Wall*", "15 / 7 / 7", L("5 de Int, 4 de Dex", "5 Int, 4 Dex"), "LRqDIycGV5-v"),
 ("Druid", L("Oracle Spell Totem* ou Mana Storm*", "Oracle Spell Totem* or Mana Storm*"), "11 / 7 / 11", L("4 de Int, 4 de Dex", "4 Int, 4 Dex"), "LRqDIycGV5-v"),
 ("Ranger", "Pathfinder Decompose*", "7 / 15 / 7", L("5 de Int, 2 de Dex", "5 Int, 2 Dex"), "E1sw9arxP9ea"),
 ("Huntress", "Mighty Silverfist*", "7 / 15 / 7", L("5 de Int, 2 de Dex", "5 Int, 2 Dex"), "E1sw9arxP9ea"),
 ("Shadow", "Whirling Viper", "7 / 11 / 11", L("4 de Int, 3 de Dex", "4 Int, 3 Dex"), "XXxgZW61qy82"),
 ("Monk", L("Tornado Sprinkler*, Oil Barrage Teleport* ou Hyper Speed Monk*", "Tornado Sprinkler*, Oil Barrage Teleport* or Hyper Speed Monk*"), "7 / 11 / 11", L("4 de Int, 3 de Dex", "4 Int, 3 Dex"), "XXxgZW61qy82"),
 ("Witch", "Infernalist Comet*", "7 / 7 / 15", L("4 de Int, 4 de Dex", "4 Int, 4 Dex"), "j2nlc9QWBMbI"),
 ("Sorceress", L("Ainda não temos guia de Sorceress", "We don't have a Sorceress guide yet"), "7 / 7 / 15", L("4 de Int, 4 de Dex", "4 Int, 4 Dex"), "kQQ-kj0OCCnj"),
]
MECH = dict(
 title=L("Radiance & Compras", "Radiance & Shopping"),
 intro=L("Como o dano funciona, o que comprar, quanto custa e para onde ir depois. Se você só ler uma coisa: a Radiance é um hit de fogo que só existe para criar um Ignite forte. Aumente o fogo do hit e a Ignite Magnitude, e ignore Spell Damage.",
         "How the damage works, what to buy, what it costs and where to go next. If you read only one thing: Radiance is a fire hit that exists only to create a strong Ignite. Raise the hit's fire and the Ignite Magnitude, and ignore Spell Damage."),
 sections=[
  dict(type="cards", cards=[
   [L("1. De onde vem o dano", "1. Where the damage comes from"), L("A Radiance incendeia em volta como se causasse um hit de fogo. O Ignite queima por segundo 20% do dano desse hit. Então duas coisas somam: o que aumenta o hit (dano de fogo, dano elemental, fogo extra, nível da skill) e o que aumenta o Ignite depois (Ignite Magnitude, dano ao longo do tempo, Ignite mais rápido).", "Radiance Ignites around you as though it dealt a fire hit. The Ignite burns each second for 20% of that hit's damage. So two things stack: what raises the hit (fire damage, elemental damage, extra fire, skill level) and what raises the Ignite afterwards (Ignite Magnitude, damage over time, faster Ignites).")],
   [L("2. O que NÃO funciona", "2. What does NOT work"), L("Spell Damage, velocidade de conjuração e crítico não fazem nada pela Radiance: ela não é Spell e não dá crítico. Penetração também não vale para o Ignite, só para hits. Esses mods ainda ajudam a Ember Fusillade, que é Spell.", "Spell Damage, cast speed and critical hits do nothing for Radiance: it isn't a Spell and never crits. Penetration doesn't apply to the Ignite either, only to hits. Those modifiers still help Ember Fusillade, which is a Spell.")],
   [L("3. Light Radius vira dano", "3. Light Radius becomes damage"), L("Na Radiant Grief, aumento de Light Radius vale também para a área da Radiance e para a Ignite Magnitude. São 30% do capacete e 10–20% da Solerai's Radiance. Por isso amuletos como Igniferis e Beacon of Azis viram opções de dano aqui.", "On Radiant Grief, increased Light Radius also applies to Radiance's area and to Ignite Magnitude. That's 30% from the helmet and 10–20% from Solerai's Radiance. It's why amulets like Igniferis and Beacon of Azis become damage options here.")],
   [L("4. Blackflame: o fogo vira caos", "4. Blackflame: fire becomes chaos"), L("Com ela o Ignite causa dano de caos. A resistência a fogo do boss deixa de importar e o Withered passa a aumentar o Ignite: a Withering Presence acumula sem expirar em quem está Ignited por você. Dano de fogo continua valendo, porque o hit da Radiance ainda é de fogo.", "With it the Ignite deals chaos damage. The boss's fire resistance stops mattering and Withered now raises the Ignite: Withering Presence stacks without expiring on enemies you Ignited. Fire damage still counts, because Radiance's hit is still fire.")],
   [L("5. Solerai's Radiance: apanhe para bater", "5. Solerai's Radiance: get hit to hit harder"), L("Do 45 em diante, todo hit que você toma solta a Blazing Glare (uma vez por segundo, 3 metros), que cega. Em alvo cego o Ignite causa dano 80–100% mais rápido. Inimigo cego também não consegue te aplicar ailments de dano.", "From 45 on, every hit you take releases Blazing Glare (once per second, 3 metres), which Blinds. On a Blinded target the Ignite deals damage 80–100% faster. A Blinded enemy also can't inflict damaging ailments on you.")],
   [L("6. Ato 1: congelar, empalar, extrair", "6. Act 1: freeze, impale, extract"), L("O primeiro golpe da Winter's Bite em cada inimigo congela. Hits em alvo congelado deixam cinco Impales. Quando o Freeze acaba, a Viper Strike extrai e causa o dano guardado. A Ethereal Knives em Stealth soma Spectral Impales, mais fortes. O Poison vem do dano físico e de caos dos anéis e das luvas, porque a adaga só tem frio.", "Winter's Bite's first blow against each enemy Freezes. Hits on a Frozen target leave five Impales. When the Freeze ends, Viper Strike extracts them and deals the stored damage. Ethereal Knives in Stealth adds Spectral Impales, which are stronger. The Poison comes from the physical and chaos damage on your rings and gloves, because the dagger only has cold.")],
  ]),
  dict(type="rotation", blocks=[
   [L("Nível 1–15 (adagas)", "Levels 1–15 (daggers)"), [L("Shroud para dentro do pack", "Shroud into the pack"), L("Viper Strike saindo do Stealth", "Viper Strike out of Stealth"), L("Matou: Shroud de novo", "Kill: Shroud again"), L("Rare e boss: Shroud, 1 ou 2 Ethereal Knives, Viper Strike", "Rares and bosses: Shroud, 1 or 2 Ethereal Knives, Viper Strike")]],
   [L("Nível 16–44: boss", "Levels 16–44: bosses"), [L("Frost Bomb ao lado dele (refaça a cada 6 s)", "Frost Bomb next to it (again every 6 s)"), L("Três Orb of Storms; espere ~3 s", "Three Orbs of Storms; wait ~3 s"), L("Ember Fusillade segurada até o máximo, solte, espere sair", "Hold Ember Fusillade to the maximum, let go, wait for the volley"), L("Mais duas Ember Fusillades e volte às orbs", "Two more Ember Fusillades, then back to the orbs")]],
   [L("Nível 45+: boss", "Level 45+: bosses"), [L("Fique colado no boss", "Stay glued to the boss"), L("Deixe um golpe leve pegar: Blazing Glare cega", "Let a light hit land: Blazing Glare Blinds"), L("Desvie do golpe grande, volte para perto", "Dodge the big one, come back in"), L("Opcional: Ember Fusillade quando ele se afasta", "Optional: Ember Fusillade when it moves away")]],
   [L("Packs, do 16 ao fim", "Packs, from 16 to the end"), [L("Segure Sprint e passe por dentro", "Hold Sprint and run through"), L("Pare em todo Rare até ele morrer", "Stop at every Rare until it dies")]],
  ]),
  dict(type="table", h=L("Lista de compras, na ordem em que você veste", "Shopping list, in the order you wear it"), p=L(f"Preços coletados em {DPT}. Uniques e moedas somam ~{TPT} Div, uma estimativa: preço de liga muda todo dia. Só a The Wanderer é ~{WPT} Div. Não entram na soma a Scouring Flame nem as Support Gems (sem preço nos nossos dados).", f"Prices collected on {DEN}. Uniques and currency add up to ~{TEN} Div, an estimate: league prices change every day. The Wanderer alone is ~{WEN} Div. Not in the sum: Scouring Flame and the Support Gems (no price in our data)."),
       cols=[L("Nível", "Level"), L("Item", "Item"), "Slot", L("Runas", "Runes"), L("Preço", "Price")], rows=_shop),
  dict(type="table", h=L("Moedas, runas e anoint", "Currency, runes and anoint"), p=L("A autora também pede 27 Uncut Support Gems de nível 5. Quatro Greater Jeweller's vão para Viper Strike, Ethereal Knives, Ember Fusillade e Blazing Glare; o quinto é reserva, porque a Orb of Storms só tem três supports e um Lesser Jeweller's basta. As 2 Body Rune normais não estão na lista de compras da autora, só no texto dela: duas Lesser que sobram também servem na Radiant Grief até o 30.", "The author also asks for 27 level 5 Uncut Support Gems. Four Greater Jeweller's go into Viper Strike, Ethereal Knives, Ember Fusillade and Blazing Glare; the fifth is a spare, because Orb of Storms has only three supports and a Lesser Jeweller's is enough. The 2 normal Body Runes aren't on the author's shopping list, only in her text: two leftover Lesser ones also work in Radiant Grief until 30."),
       cols=[L("Qtd.", "Qty."), L("Moeda", "Currency"), L("Preço", "Price")], rows=_cur),
  dict(type="table", h=L("Atributos: a conta que trava a troca", "Attributes: the maths that blocks the swap"), p=L("Valores da Duelist. Cada nó de atributo da árvore dá 5 à sua escolha. Cada support soma 5 no atributo dele.", "Duelist values. Each attribute node on the tree gives 5 of your choice. Each support adds 5 to its attribute's total."),
       cols=[L("Nível", "Level"), L("O que pede", "What asks for it"), L("Inteligência", "Intelligence"), L("Destreza", "Dexterity"), L("Como pagar", "How to pay for it")], rows=[
   ["1–4", L("Viper Strike e dois supports de Destreza", "Viper Strike and two Dexterity supports"), "4–7", "10", L("Já nasce com 11 de Destreza", "You start with 11 Dexterity")],
   ["5–15", L("Quatro supports em cada skill", "Four supports on each skill"), "17", "30", "Greymake"],
   ["16", L("Cajado, capacete, luvas e supports", "Staff, helmet, gloves and supports"), "35", "25", L("6 nós de Int e 3 de Dex (os 9 do caminho até Burn Away)", "6 Int nodes and 3 Dex (the 9 on the way to Burn Away)")],
   ["22", L("Ember Fusillade nível 7", "Level 7 Ember Fusillade"), "41", "25", L("Mais um nó de Int", "One more Int node")],
   ["24+", L("Tudo", "Everything"), "—", "—", L("Astramentis: +55 a 104 em cada um", "Astramentis: +55 to 104 to each")],
   ["52", L("Com Fireflower: Ember Fusillade nível 13", "With Fireflower: level 13 Ember Fusillade"), "92", "25", L("17 nós de Int e 3 de Dex", "17 Int nodes and 3 Dex")],
   ["61", L("Com Fireflower: Collapsing Horizon", "With Fireflower: Collapsing Horizon"), "92", "84", L("17 nós de Int e 15 de Dex, de 36 na árvore", "17 Int nodes and 15 Dex, out of the tree's 36")],
  ]),
  dict(type="table", h=L("Outras classes: ponto de partida e próximo guia", "Other classes: starting point and next guide"), p=L("Os nós são os que faltam só para vestir o cajado (31 de Int) e a Radiant Grief (25 de Dex) no 16. * = guia escrito para uma versão anterior do jogo; a página dele traz o aviso.", "The nodes are what you need just to wear the staff (31 Int) and Radiant Grief (25 Dex) at 16. * = guide written for an earlier version of the game; its page carries the notice."),
       cols=[L("Classe", "Class"), L("Depois do 65", "After 65"), L("Str / Dex / Int inicial", "Starting Str / Dex / Int"), L("Nós de atributo no 16", "Attribute nodes at 16"), L("PoB da autora (pobb.in/…)", "Author's PoB (pobb.in/…)")], rows=[list(r) for r in NEXT]),
  dict(type="steps", h=L("O roteiro da troca no nível 16", "The level 16 swap, step by step"), steps=[
   [L("1. No 15, some os atributos", "1. At 15, add up your attributes"), L("Tire o Greymake por um segundo e olhe: 35 de Inteligência e 25 de Destreza.", "Take Greymake off for a second and look: 35 Intelligence and 25 Dexterity.")],
   [L("2. Vista nesta ordem", "2. Equip in this order"), L("Radiant Grief, The Searing Touch, Candlemaker, Byrnabas, Cracklecreep.", "Radiant Grief, The Searing Touch, Candlemaker, Byrnabas, Cracklecreep.")],
   [L("3. Radiance", "3. Radiance"), L("Ela aparece no painel de skills sozinha. Confira os cinco supports.", "It appears on the skill panel by itself. Check its five supports.")],
   [L("4. Hooded One", "4. The Hooded One"), L("Reforme a Jagged Edge por gold: ela volta a ser um Uncut. Corte Withering Presence. Atenção: reformar uma skill com sockets extras devolve o Uncut com dois sockets.", "Reshape Jagged Edge for gold: it goes back to being an Uncut Gem. Cut Withering Presence. Careful: reshaping a skill that has extra sockets sets it back to two.")],
   [L("5. Barra nova", "5. New bar"), L("Tire as skills de adaga. Ponha Ember Fusillade, Orb of Storms e Frost Bomb.", "Remove the dagger skills. Put on Ember Fusillade, Orb of Storms and Frost Bomb.")],
   [L("6. Corra", "6. Run"), L("Volte para a campanha segurando Sprint.", "Back to the campaign, holding Sprint.")],
  ]),
  dict(type="steps", h=L("O roteiro da saída no nível 66", "Leaving at level 66, step by step"), steps=[
   [L("1. Escolha o guia", "1. Choose the guide"), L("Use a tabela de classes acima. A ascendência escolhida nos Trials tem de ser a dele.", "Use the class table above. The ascendancy you picked in the Trials has to be the one it uses.")],
   [L("2. Compre antes de desmontar", "2. Buy before you dismantle"), L("Arma, gems principais e resistências do conjunto novo.", "Weapon, main gems and resistances for the new set.")],
   [L("3. Respec", "3. Respec"), L("Hooded One: devolva os pontos e refaça a árvore inteira numa parada só. Custa gold; guarde o que cair no Ato 6.", "The Hooded One: refund your points and redo the whole tree in one stop. It costs gold; save what drops in Act 6.")],
   [L("4. Revenda", "4. Resell"), L("The Wanderer, Seven-League Step e Astramentis primeiro. O resto vale pouco: guarde para o próximo personagem.", "The Wanderer, Seven-League Step and Astramentis first. The rest is worth little: keep it for your next character.")],
  ]),
  dict(type="spirit", h=L("Spirit", "Spirit"), p=L("Marque o que você usa. A Radiance não reserva nada.", "Tick what you use. Radiance reserves nothing."), note=L("Ato 1: Jagged Edge. Do 16: Withering Presence. Vitality I só com 60.", "Act 1: Jagged Edge. From 16: Withering Presence. Vitality I only with 60.")),
  dict(type="timeline", h=L("Linha do tempo", "Timeline"), items=[
   dict(lv=1, t=L("Adagas e botas", "Daggers and boots"), d=L("Duas Winter's Bite, Seven-League Step e o resto do Ato 1.", "Two Winter's Bites, Seven-League Step and the rest of Act 1.")),
   dict(lv=5, t="Greymake", d=L("Atributos e 120 de vida.", "Attributes and 120 life.")),
   dict(lv=11, t="Jagged Edge", d=L("Primeiros 30 de Spirit.", "First 30 Spirit.")),
   dict(lv=16, t="Radiant Grief", d=L("A troca: daqui em diante, andar é atacar.", "The swap: from here on, walking is attacking.")),
   dict(lv=20, t="Blackflame", d=L("Ignite de caos.", "Chaos Ignite.")),
   dict(lv=24, t="Astramentis", d=L("Fim da conta de atributos.", "The end of attribute maths.")),
   dict(lv=30, t=L("Runas Greater", "Greater Runes"), d=L("Radiant Grief e The Searing Touch.", "Radiant Grief and The Searing Touch.")),
   dict(lv=40, t="Vitality I", d=L("Segundo bônus de Spirit.", "Second Spirit bonus.")),
   dict(lv=45, t="Solerai's Radiance", d=L("Deixe o boss te acertar.", "Let the boss hit you.")),
   dict(lv=52, t="Fireflower", d=L("Opcional.", "Optional.")),
   dict(lv=61, t="Collapsing Horizon", d=L("Última peça.", "Last piece.")),
   dict(lv=66, t=L("Respec e troca de guia", "Respec and switch guides"), d=L("O guia acaba aqui.", "The guide ends here.")),
  ]),
 ],
)

exec(open(os.path.join(HERE, "bcraft.py"), encoding="utf-8").read())


def build(QUESTS_PT):
    quests = [dict(q) for q in QUESTS_PT]                                    # a autora não indica nenhuma escolha de quest: a lista do kit passa sem mudança
    return dict(phases=PHASES, milestones=MILESTONES, gear=GEAR, uniques=UNIQUES, idols=[],
                sets={}, jewelSets={}, optimizations=[], tricks=TRICKS, fixes=FIXES, sources=SOURCES, keyPassives=KEY_PASSIVES, treeStages=TREE_STAGES,
                buyOrder=BUY_ORDER, supWhy=SUPWHY, guideUrl=GUIDE_URL, troubleshoot=[dict(q=a, a=b) for a, b in TROUBLESHOOT], quests=quests,
                atlas={}, atlasCheck=ATLAS_CHECK, ascendancy=ASCENDANCY, ascUnlock=ASC_UNLOCK, timing=BOOK.TIMING, timingCases=[dict(q=a, a=b) for a, b in CASES],
                craft=CRAFT, current={"note": "", "items": []}, meta=None, beasts=[], auraPriority=[], hunt=None,
                ui=UI, char=CHAR, mech=MECH, adaptSwaps=ADAPT_SWAPS, treeRules=TREE_RULES, timingKey=TIMING_KEY, phaseAct=PHASE_ACT, treeOrder=ORDER + ["uber"], craftKit=CRAFT_KIT)
