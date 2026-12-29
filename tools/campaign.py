# -*- coding: utf-8 -*-
"""Bônus permanentes da campanha de seis atos (patch 1.0), para os guias revisados do 1.0 em diante.

Fonte: tabelas de área dos atos no PoE2DB (https://poe2db.tw/us/Act_1 … Act_6), que mostram o bônus ao lado de cada ponto de interesse; as escolhas
(Venom Draught, Medallion, Great White One) vêm da página de challenges e da lista de quests do Mobalytics. Conferência: 24 pontos de Weapon Set e 100 de Spirit.
Os guias mais antigos continuam com a lista deles (chober.DATA["quests"]), que ainda tem os Interlúdios."""
WSP = ("2 Weapon Set Passive Points", "2 Weapon Set Passive Points")
HIGH, MID, TOP = "Alta", "Média", "CRÍTICA"
# (ato, área, nível da área, quem ou o quê, (recompensa PT, EN), prioridade)
ROWS = [
    (1, "Clearfell", 2, "Beira of the Rotten Pack", ("+10% resistência a frio", "+10% Cold Resistance"), HIGH),
    (1, "Hunting Grounds", 10, "The Crowbell", WSP, HIGH),
    (1, "Freythorn", 11, "The King in the Mists", ("+30 Spirit", "+30 Spirit"), TOP),
    (1, "Ogham Farmlands", 12, "Una's Hut", WSP, HIGH),
    (1, "Ogham Manor", 15, "Candlemass, the Living Rite", ("+20 vida máxima", "+20 maximum Life"), HIGH),
    (2, "Keth", 21, "Kabala, Constrictor Queen", WSP, HIGH),
    (2, "Valley of the Titans", 21, "Medallion", ("+1 Charm Slot e uma escolha entre bônus de charm e de flask", "+1 Charm Slot and a choice between charm and flask bonuses"), HIGH),
    (2, "Deshar", 28, "Final Letter", WSP, HIGH),
    (2, "The Spires of Deshar", 30, "Sisters of Garukhan", ("+10% resistência a raio", "+10% Lightning Resistance"), HIGH),
    (3, "Jungle Ruins", 34, "Mighty Silverfist", WSP, HIGH),
    (3, "The Venom Crypts", 35, "Venom Draught", ("ESCOLHA: 25% Stun Threshold, 30% Elemental Ailment Threshold ou 25% regeneração de mana", "CHOICE: 25% Stun Threshold, 30% Elemental Ailment Threshold or 25% Mana Regeneration Rate"), MID),
    (3, "Jiquani's Machinarium", 37, "Blackjaw, the Remnant", ("+10% resistência a fogo", "+10% Fire Resistance"), HIGH),
    (3, "The Azak Bog", 40, "Ignagduk, the Bog Witch", ("+30 Spirit", "+30 Spirit"), TOP),
    (3, "Aggorat", 44, "Blood Sacrifice", WSP, HIGH),
    (4, "Journey's End", 47, "Captain Hartlin", WSP, HIGH),
    (4, "Whakapanu Island", 46, "Great White One", ("ESCOLHA: Armour contra dano elemental, Deflection pela Evasion ou recarga de Energy Shield mais cedo", "CHOICE: Armour against Elemental Damage, Deflection from Evasion or faster start of Energy Shield Recharge"), HIGH),
    (4, "Eye of Hinekora", 46, "Navali's Rest", ("5% mana máxima", "5% increased maximum Mana"), MID),
    (4, "Abandoned Prison", 46, "Goddess of Justice", ("30% recuperação de vida por flask", "30% increased Life Recovery from Flasks"), MID),
    (4, "Halls of the Dead", 47, "Yama The White", WSP, HIGH),
    (4, "Halls of the Dead", 47, "Tawhoa's Test", ("+5% resistência a raio", "+5% Lightning Resistance"), HIGH),
    (4, "Halls of the Dead", 47, "Tasalio's Test", ("+5% resistência a frio", "+5% Cold Resistance"), HIGH),
    (4, "Halls of the Dead", 47, "Ngamahu's Test", ("+5% resistência a fogo", "+5% Fire Resistance"), HIGH),
    (5, "The Cisterns", 55, "Waterwheel", ("5% vida máxima", "5% increased maximum Life"), TOP),
    (5, "The Grand Arena", 56, "Thrax, Cyclops of Trarthus", WSP, HIGH),
    (5, "Blighted Crypt", 58, "Source of the Blight", ("+40 Spirit", "+40 Spirit"), TOP),
    (5, "Den of Pleasure", 59, "Theater of Flesh", WSP, HIGH),
    (6, "Oriana's Dream", 63, "Church of the Fractured", WSP, HIGH),
    (6, "Nexus of Nightmare", 64, "The Beast", WSP, HIGH),
]


def quests(L):
    """Lista no formato da aba Quests. `L` é o Book.L do guia: registra a tradução de cada texto."""
    out = []
    for act, area, level, who, reward, prio in ROWS:
        L(f"Ato {act}", f"Act {act}")
        out.append(dict(act=f"Ato {act}", area=L(f"{area} (nível {level})", f"{area} (level {level})") if level else area, boss=who, reward=L(*reward), prio=prio))
    return out
