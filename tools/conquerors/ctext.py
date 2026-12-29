# -*- coding: utf-8 -*-
"""Textos da página Conquerors of Wraeclast, em (português, inglês). Números de tropas, construções e preços vêm de tools/dl/conquerors.json.

Origem do que está escrito aqui:
  notas oficiais 1.0.0 a 1.0.1 (GGG) · desafios, áreas e níveis (PoE2DB) · ordem da história do endgame e regras de campo de batalha (guias do Metaroad e do Mobalytics)
O que só vem de relato de jogador está marcado como relato."""

SOURCES = [
    ("PoE2DB · Conquerors of Wraeclast", "https://poe2db.tw/us/Conquerors_of_Wraeclast"),
    ("PoE2DB · Challenges", "https://poe2db.tw/us/Conquerors_of_Wraeclast_challenges"),
    ("GGG · 1.0.1", "https://pathofexile2.com/community/post/24252"),
    ("Metaroad · Riesa", "https://metaroad.gg/poe2/walkthroughs/poe2-conquerors-of-wraeclast-league-guide"),
    ("Mobalytics · Dreamcore", "https://mobalytics.gg/poe-2/guides/conquerors-of-wraeclast-league-mechanic"),
]

ORDER = [
    ("Ato 1: liberte o Varric em Clearfell, junte Supplies e vença Forest Outpost.", "Act 1: free Varric in Clearfell, gather Supplies and win Forest Outpost."),
    ("Campanha: faça as cinco missões do The General e os 14 marcos do The Collector no caminho. Voltar depois custa mais tempo.", "Campaign: do the five missions of The General and the 14 landmarks of The Collector on the way. Going back later takes longer."),
    ("Primeiros mapas: tome The Last Bastion, escolha a facção e comece a gastar em construções (The Commander).", "First maps: claim The Last Bastion, pick your faction and start spending on buildings (The Commander)."),
    ("História da liga: conquiste os três castelos e enfrente a Sevira (The Reaper). Guarde um de cada material de reforja (The Forgemaster).", "League story: take the three castles and fight Sevira (The Reaper). Keep one of each reforging material (The Forgemaster)."),
    ("Por último: nível 90, quarta prova de ascendência e três objetivos do The Wayfarer.", "Last: level 90, the fourth Ascendancy trial and three objectives of The Wayfarer."),
]

# id, nome, (título), (descrição), fase, arte do topo, emblema, passos, dicas
CHALLENGES = [
    dict(id="general", name="The General", phase=("CAMPANHA", "CAMPAIGN"), art="ban-general.webp", icon="banner-ezomyte.webp",
         title=("Cinco missões da campanha", "Five campaign missions"),
         desc=("Vença uma batalha do Varric em cada um dos cinco primeiros atos.", "Win one of Varric's battles in each of the first five acts."),
         steps=[("Junte Supplies nas áreas do ato: são caixas guardadas por monstros.", "Gather Supplies in the act's areas: they are caches guarded by monsters."),
                ("Fale com o Varric na cidade do ato e escolha a missão.", "Talk to Varric in the act's town and choose the mission."),
                ("Posicione as tropas, avance até a linha de trás do inimigo e mate o comandante.", "Place your troops, push into the enemy's back line and kill the commander."),
                ("Pegue a chave que o comandante solta e abra o tesouro antes de sair.", "Pick up the key the commander drops and open the treasury before you leave.")],
         tips=[("São as últimas batalhas de cada ato ou perto disso: marque aqui logo depois de vencer.", "They come at or near the end of each act: tick them here right after you win.")]),
    dict(id="collector", name="The Collector", phase=("CAMPANHA", "CAMPAIGN"), art="../rites/ban-hunter.webp", icon="../rites/triskelion.webp",
         title=("14 bônus permanentes", "14 permanent bonuses"),
         desc=("Pegue o bônus de cada marco opcional da campanha. Todos ficam no personagem para sempre.", "Take the bonus of each optional landmark in the campaign. All of them stay on the character for good."),
         steps=[("Use a lista desta página como mapa: cada linha tem a área, o nível dela e o que você ganha.", "Use the list on this page as a map: each line has the area, its level and what you get."),
                ("Mate o chefe ou interaja com o marco e use o item que ele der.", "Kill the boss or interact with the landmark and use the item it gives."),
                ("Se pular algum, volte pelo waypoint quando estiver mais forte.", "If you skip one, come back by waypoint when you are stronger.")],
         tips=[("Os três que mais importam para qualquer build são os de Spirit: The King in the Mists, Ignagduk e Source of the Blight, 100 de Spirit no total.", "The three that matter most for any build are the Spirit ones: The King in the Mists, Ignagduk and Source of the Blight, 100 Spirit in total.")]),
    dict(id="ascendent", name="The Ascendent", phase=("PROVAS", "TRIALS"), art="../rites/ban-ascendant.webp", icon="../rites/trial-sekhemas.webp",
         title=("Oito pontos de ascendência", "Eight Ascendancy points"),
         desc=("Complete as quatro provas. Cada uma dá dois pontos.", "Complete the four trials. Each grants two points."),
         items=[("Primeira prova", "First Trial"), ("Segunda prova", "Second Trial"), ("Terceira prova", "Third Trial"), ("Prova final", "Final Trial")],
         steps=[("Faça a primeira no Ato 2, em Trial of the Sekhemas, e a segunda no Ato 3, em The Temple of Chaos.", "Do the first in Act 2, at Trial of the Sekhemas, and the second in Act 3, at The Temple of Chaos."),
                ("Volte com chaves de nível mais alto para a terceira e a quarta.", "Come back with higher-level keys for the third and fourth."),
                ("Confira na árvore de ascendência se os oito pontos chegaram.", "Check in the Ascendancy tree that all eight points arrived.")],
         tips=[("A aba Ascendência de cada guia deste site diz em que ordem gastar os pontos.", "The Ascendancy tab of each guide on this site says in what order to spend the points.")]),
    dict(id="master", name="The Master", phase=("PERSONAGEM", "CHARACTER"), art="../rites/ban-master.webp", icon="../rites/rare-icon.webp",
         title=("Alcance o nível 90", "Reach level 90"), desc=("Um único personagem precisa chegar ao nível 90.", "A single character has to reach level 90."),
         number=("Nível atual", "Current level"), goal=90, max=100,
         steps=[("Atualize seu nível no campo desta página.", "Update your level in the field on this page."), ("Suba de nível nos mapas do Atlas.", "Level up in Atlas maps."),
                ("Perto do 90, prefira mapas que sua build limpa sem morrer: a morte tira experiência.", "Close to 90, prefer maps your build clears without dying: death costs experience.")],
         tips=[("Mapas com Envigorating Combat dão mais experiência: os monstros concedem 200% a mais.", "Maps with Envigorating Combat give more experience: monsters grant 200% increased Experience.")]),
    dict(id="commander", name="The Commander", phase=("FORTALEZA", "STRONGHOLD"), art="ban-commander.webp", icon="banner-karui.webp",
         title=("Melhore a fortaleza inteira", "Fully upgrade your castle"), desc=("Construa as 23 melhorias da facção que você escolheu.", "Build all 23 upgrades of the faction you chose."),
         steps=[("Tome The Last Bastion, a leste do Ziggurat no Atlas, e vença Besieged Village.", "Claim The Last Bastion, east of the Ziggurat on the Atlas, and win Besieged Village."),
                ("Escolha a facção quando o jogo pedir.", "Choose your faction when the game asks."),
                ("Compre primeiro as construções baratas que liberam tropas; deixe as caras para o fim.", "Buy the cheap buildings that unlock troops first; leave the expensive ones for last."),
                ("Marque cada construção na lista abaixo.", "Tick each building in the list below.")],
         tips=[("Pela soma da tabela, a fortaleza Ezomyte é a mais barata de completar.", "By the table's total, the Ezomyte stronghold is the cheapest to complete.")]),
    dict(id="forgemaster", name="The Forgemaster", phase=("CRAFTING", "CRAFTING"), art="ban-forgemaster.webp", icon="m-sovereign-iron.webp", goal=12,
         title=("Use 12 dos 17 materiais", "Use 12 of the 17 materials"), desc=("Gaste 12 materiais de reforja diferentes. Cada um conta uma vez.", "Spend 12 different reforging materials. Each counts once."),
         steps=[("Libere a Reforging Bench no Ato 1, com a quest Forged in Blood.", "Unlock the Reforging Bench in Act 1 with the quest Forged in Blood."),
                ("Use os três Sanguar (Resin, Thread e Oil) durante a campanha: eles só funcionam em itens até o nível 35.", "Use the three Sanguar ones (Resin, Thread and Oil) during the campaign: they only work on items up to item level 35."),
                ("Nos mapas, compre os baratos que faltarem e aplique em itens que você não vai usar.", "In maps, buy the cheap ones you miss and apply them to items you will not use.")],
         tips=[("Você não precisa dos cinco mais caros. A lista mostra os preços coletados: complete os 12 com os baratos.", "You do not need the five most expensive ones. The list shows the collected prices: reach 12 with the cheap ones."),
               ("O desafio pede para usar, não só para ter. Marque depois de aplicar.", "The challenge asks you to use them, not just own them. Tick them after applying.")]),
    dict(id="wayfarer", name="The Wayfarer", phase=("ATLAS", "ATLAS"), art="../rites/ban-cartographer.webp", icon="../rites/atlas-breach.webp", goal=3,
         title=("Três de seis objetivos", "Three of six objectives"), desc=("Complete três mecânicas de ligas passadas no Atlas. Você escolhe quais.", "Complete three mechanics from past leagues on the Atlas. You choose which."),
         items=[("Completar 5 mapas dentro de um Rite of the Nameless", "Complete 5 maps within a Rite of the Nameless"), ("Completar um Simulacrum", "Complete a Simulacrum"), ("Completar uma Hive Fortress", "Complete a Hive Fortress"),
                ("Derrotar um chefe das Abyssal Depths", "Defeat an Abyssal Depths Boss"), ("Completar uma Grand Expedition", "Complete a Grand Expedition"), ("Derrotar Xipocado, Royal Architect, no Atziri's Temple", "Defeat Xipocado, Royal Architect in Atziri's Temple")],
         steps=[("Veja quais mecânicas já apareceram no seu Atlas.", "See which mechanics have already shown up on your Atlas."), ("Escolha as três que sua build faz com folga.", "Choose the three your build handles comfortably."),
                ("Marque aqui conforme terminar: ao chegar em três, o desafio fecha.", "Tick them here as you finish: at three, the challenge is done.")],
         tips=[("O guia de Forbidden Rites deste site explica os Rites, mas foi escrito para a liga anterior: confira no jogo o que mudou.", "This site's Forbidden Rites guide explains Rites, but it was written for the previous league: check in game what changed.")]),
    dict(id="reaper", name="The Reaper", phase=("ENDGAME", "ENDGAME"), art="ban-reaper.webp", icon="m-mark-of-silas.webp",
         title=("Quatro chefes da liga", "Four league bosses"), desc=("Derrote os três warlords dos castelos e a Sevira.", "Defeat the three castle warlords and Sevira."),
         items=[("Eldra, Warlord of Rathmire", "Eldra, Warlord of Rathmire"), ("Rithva, Warlord of Lazarin", "Rithva, Warlord of Lazarin"), ("Laukoto, Warlord of Morukoa", "Laukoto, Warlord of Morukoa"), ("Sevira, Sovereign of Silas", "Sevira, Sovereign of Silas")],
         steps=[("Conquiste os castelos Rathmire, Lazarin e Morukoa, em qualquer ordem. Cada um tem uma batalha e um warlord.", "Conquer the castles Rathmire, Lazarin and Morukoa in any order. Each has a battle and a warlord."),
                ("Pegue a Vault Key, abra o cofre e liberte o prisioneiro. Cada castelo dá um dos três Signets.", "Take the Vault Key, open the vault and free the prisoner. Each castle gives one of the three Signets."),
                ("Vença o exército da Sevira no Frozen Lake.", "Beat Sevira's army at the Frozen Lake."),
                ("Entregue os três Signets no The Sanguar Sanctuary e lute contra a Sevira.", "Hand in the three Signets at The Sanguar Sanctuary and fight Sevira.")],
         tips=[("Se seu exército morrer, use o botão que volta ao começo da batalha com todas as tropas.", "If your army dies, use the button that returns you to the start of the battle with all your troops."),
               ("No 1.0.1 a Sevira ganhou 50% mais vida e várias skills dela aplicam Corrupted Blood. Em troca, as tentativas são ilimitadas. A luta não pode mais ser pausada.", "In 1.0.1 Sevira got 50% more Life and several of her skills apply Corrupted Blood. In exchange you have unlimited revives. The fight can no longer be paused."),
               ("Matou a Sevira e o desafio não contou? Fale com o Doryani no Hideout ou digite /recheck_achievements no chat.", "Killed Sevira and got no credit? Talk to Doryani in your Hideout or type /recheck_achievements in chat.")]),
]

# desafio The Collector: (ato, área, nível, marco, quem dá o bônus em tools/campaign.py)
LANDMARKS = [
    (1, "Clearfell", 2, "Beira of the Rotten Pack", "Beira of the Rotten Pack"), (1, "Freythorn", 11, "The King in the Mists", "The King in the Mists"),
    (1, "Ogham Manor", 15, "Candlemass, the Living Rite", "Candlemass, the Living Rite"), (2, "Valley of the Titans", 21, "Medallion", "Medallion"),
    (2, "The Spires of Deshar", 30, "Sisters of Garukhan", "Sisters of Garukhan"), (3, "The Venom Crypts", 35, "Venom Draught", "Venom Draught"),
    (3, "Jiquani's Machinarium", 37, "Blackjaw, the Remnant", "Blackjaw, the Remnant"), (3, "The Azak Bog", 40, "Ignagduk, the Bog Witch", "Ignagduk, the Bog Witch"),
    (4, "Whakapanu Island", 46, "Great White One", "Great White One"), (4, "Abandoned Prison", 46, "Goddess of Justice", "Goddess of Justice"),
    (4, "Eye of Hinekora", 46, "Navali's Rest", "Navali's Rest"), (4, "Halls of the Dead", 47, "Ancestral Tattoos", ("+5% resistência a raio, frio e fogo: um teste para cada", "+5% Lightning, Cold and Fire Resistance: one test for each")),
    (5, "The Cisterns", 55, "Waterwheel", "Waterwheel"), (5, "Blighted Crypt", 58, "Source of the Blight", "Source of the Blight"),
]

# as 22 áreas de batalha da campanha: (ato, área, nível, conta para The General?)
BATTLES = [
    (1, "Forest Outpost", 5, 0), (1, "Corrupted Hamlet", 7, 0), (1, "Crimson Cemetery", 8, 0), (1, "Threatened Village", 13, 0), (1, "Ogham Prison", 15, 1),
    (2, "Bandit Caravan", 20, 0), (2, "Fortified Gate", 23, 0), (2, "Serpent Clan Stronghold", 24, 0), (2, "Sacred Temple", 28, 0), (2, "Arid Reservoir", 32, 1),
    (3, "Imperilled Encampment", 35, 0), (3, "Azak Village", 38, 1), (3, "Menacing Ritual Site", 40, 0), (3, "Foreboding Village", 44, 0),
    (4, "Kinfolk Bestiary", 47, 0), (4, "Lost Men Ritual Site", 47, 0), (4, "Raider Village", 47, 1), (4, "Embattled Tribe", 47, 0),
    (5, "Enslavement Quarry", 55, 0), (5, "Garrisoned Estate", 58, 0), (5, "Twilight Watchtower", 60, 0), (5, "Heretical Temple", 60, 1),
]

LOOP = [
    ("Junte Supplies", "Gather Supplies", "Pequenas caixas guardadas por monstros nas áreas da campanha. Sem Supplies o Varric não começa a batalha. Em grupo, todos recebem o total até o fim do Ato 5; depois disso, quem não é dono da área recebe metade.",
     "Small caches guarded by monsters in campaign areas. Without Supplies Varric will not start the battle. In a party everyone gets the full amount until the end of Act 5; after that, players who do not own the area get half."),
    ("Contrate e posicione", "Recruit and place", "Contrate tropas com Gold e coloque cada uma na frente do inimigo que ela vence. A tabela de tropas mostra as vantagens.",
     "Recruit troops with Gold and put each one in front of the enemy it beats. The troop table shows the advantages."),
    ("Entre na luta", "Join the fight", "Seu personagem luta junto. A função dele é furar até a linha de trás, matar os lutadores mais fortes e depois o comandante.",
     "Your character fights too. Its job is to break into the back line, kill the strongest fighters and then the commander."),
    ("Abra o tesouro", "Open the treasury", "O comandante solta uma chave. Use nos baús do tesouro ali perto antes de sair da área: é de lá que vêm os materiais de reforja.",
     "The commander drops a key. Use it on the treasury chests nearby before you leave the area: that is where the reforging materials come from."),
]

TERMS = [
    ("Adjacent", "Tropa colada: na frente, atrás, à esquerda ou à direita.", "A troop right next to it: in front, behind, left or right."),
    ("Aligned", "Qualquer tropa em linha reta nessas quatro direções.", "Any troop in a straight line in those four directions."),
    ("Vulnerable / Resistant", "Uma tropa de elemento causa 100% mais dano em quem é Vulnerable a ele e 50% menos em quem é Resistant.", "An elemental troop deals 100% more damage to troops Vulnerable to its element and 50% less to Resistant ones."),
    ("Beast", "Recebe 100% mais dano de raio. Contra feras, leve tropas de raio.", "Takes 100% more Lightning damage. Against beasts, bring lightning troops."),
    ("Endurance / Siphoned", "50% mais vida / 50% menos vida.", "50% more Life / 50% less Life."),
    ("Inspired / Invigorated", "50% mais dano / 100% mais dano.", "50% more damage / 100% more damage."),
    ("Veteran / Elite", "Tropas dos Recruitment Outposts com 50% e 100% mais Army Power.", "Troops from Recruitment Outposts with 50% and 100% more Army Power."),
]

FACTIONS = {
    "Ezomyte": dict(town=("River Keep", "River Keep"), icon="banner-ezomyte.webp",
                    style=("Escudos na frente, arqueiros e magos de fogo atrás. Os Hedge e Royal Knights causam 100% mais dano em Undead, e as tropas Sanguar da tabela são Undead.",
                           "Shields in front, archers and fire mages behind. Hedge and Royal Knights deal 100% more damage to Undead, and the Sanguar troops in the table are Undead."),
                    pick=("Primeira fortaleza e história da liga: menor custo total e vantagem contra o exército da Sevira.", "First stronghold and the league story: lowest total cost and an advantage against Sevira's army.")),
    "Maraketh": dict(town=("Desert Rampart", "Desert Rampart"), icon="banner-maraketh.webp",
                     style=("Lanças, dardos e serpentes. É a única com Trading Post, que acelera a produção de todas as tropas: 70% no total dos cinco níveis.",
                            "Spears, javelins and serpents. The only one with a Trading Post, which speeds up production of every troop: 70% over its five levels."),
                     pick=("Quem quer comandantes rodando mapas o tempo todo: eles gastam tropas, e esta facção repõe mais rápido.", "Players who want commanders running maps all the time: they use up troops, and this faction refills faster.")),
    "Karui": dict(town=("Island Stronghold", "Island Stronghold"), icon="banner-karui.webp",
                  style=("Corpo a corpo resistente, frio e fogo. As melhorias de tropa usam Jade, um recurso que só esta facção produz na Jade Quarry.",
                         "Sturdy melee, cold and fire. Troop upgrades use Jade, a resource only this faction produces in its Jade Quarry."),
                  pick=("Quem prefere poucas tropas fortes na frente e aceita investir em Jade antes.", "Players who prefer fewer, stronger troops in front and accept investing in Jade first.")),
}
FACTION_NOTE = ("A GGG não publicou um bônus fixo para nenhuma facção. As sugestões abaixo são a nossa leitura dos custos e das tropas da tabela. Segundo relatos de jogadores, a escolha vale para todos os seus personagens na liga e pode ser trocada depois da história do endgame.",
                "GGG has not published a fixed bonus for any faction. The suggestions below are our reading of the costs and troops in the tables. Players report that the choice covers all your characters in the league and can be changed after the endgame story.")

FORGE = [
    ("Marque", "Mark it", "Use o material no item e escolha o mod que você quer trocar. Pode marcar mais de um mod antes de reforjar.", "Use the material on the item and choose the mod you want to replace. You can mark more than one mod before reforging."),
    ("Reforje uma vez", "Reforge once", "Na Reforging Bench, cada Forgemark vira um mod aleatório que aquele item pode ter. O mod novo fica Fractured: nenhum craft depois o remove.", "At the Reforging Bench each Forgemark becomes a random mod that item can roll. The new mod is Fractured: no later craft removes it."),
    ("Não dá para repetir", "No second try", "Um item que já tem mod Fractured não aceita outro Forgemark. Marque tudo o que quer trocar antes.", "An item that already has a Fractured mod does not accept another Forgemark. Mark everything you want to replace first."),
]
FORGE_TIER = {"up": ("Upgrading: sobe 1 tier do mod marcado · item até o nível 35", "Upgrading: raises the marked mod by 1 tier · item level 35 at most"), "base": ("Mod novo · item até o nível 64", "New mod · item level 64 at most"),
              "greater": ("Greater: mod novo de nível 35 ou mais", "Greater: new mod of level 35 or higher"), "perfect": ("Perfect: mod novo de nível 50 ou mais", "Perfect: new mod of level 50 or higher"),
              "jewel": ("Mod novo em um jewel raro", "New mod on a rare jewel"), "blood": ("Bloodmark: troca um sufixo por um mod exclusivo · só 1 por item", "Bloodmark: replaces a suffix with an exclusive mod · only 1 per item")}
FORGE_SLOT = {"weapon": ("Arma e quiver", "Weapon and quiver"), "armour": ("Armadura e cinto", "Armour and belt"), "jewellery": ("Amuleto e anel", "Amulet and ring"), "jewel": ("Jewel", "Jewel"),
              "v-weapon": ("Arma", "Weapon"), "v-armour": ("Armadura", "Armour"), "v-amuletbelt": ("Amuleto e cinto", "Amulet and belt")}
MATERIALS = [("Sanguar Resin", "weapon", "up"), ("Crimson Iron", "weapon", "base"), ("Sanguine Iron", "weapon", "greater"), ("Sovereign Iron", "weapon", "perfect"),
             ("Sanguar Thread", "armour", "up"), ("Scarlet Hide", "armour", "base"), ("Incurable Hide", "armour", "greater"), ("Undying Hide", "armour", "perfect"),
             ("Sanguar Oil", "jewellery", "up"), ("Vermilion Gold", "jewellery", "base"), ("Auric Gold", "jewellery", "greater"), ("Eternal Gold", "jewellery", "perfect"),
             ("Raw Bloodstone", "jewel", "jewel"), ("Bloodvial of Komaki", "v-weapon", "blood"), ("Bloodvial of Eldra", "v-armour", "blood"), ("Bloodvial of Rithva", "jewellery", "blood"), ("Bloodvial of Sevira", "v-amuletbelt", "blood")]

ENDGAME = [
    ("Comandantes", "Commanders", "Os três prisioneiros que você liberta nos castelos (Althea, Vandros e Castrian) limpam mapas por você em tempo real. Dê tropas e uma fila de Waystones; com Tablets eles trazem recompensas específicas. O 1.0.1 diminuiu o Army Power pedido e gasto por mapa. Jogadores relatam que eles continuam enquanto você está offline.",
     "The three prisoners you free in the castles (Althea, Vandros and Castrian) clear maps for you in real time. Give them troops and a queue of Waystones; with Tablets they bring specific rewards. 1.0.1 lowered the Army Power a map asks for and uses up. Players report that they keep going while you are offline."),
    ("Guerra das facções", "Faction war", "Depois da história, todos os jogadores da sua facção disputam mais de 100 castelos. Um castelo tomado aumenta a raridade dos itens, libera mapas especiais e serve de ponto de partida no Atlas. Castelos que podem ser tomados têm um ícone de trono.",
     "After the story, all players of your faction fight over more than 100 castles. A captured castle increases item rarity, opens special maps and works as a starting point on the Atlas. Castles you can capture have a throne icon."),
    ("Ataque a um castelo", "Attacking a castle", "Vença os Castle Guards em volta para liberar o ataque. Algumas missões pedem uma arma de cerco para derrubar o muro, e o aviso da missão mostra isso. O Mark of Silas coloca uma Bloodmoon no castelo e drena a guarnição com o tempo.",
     "Beat the Castle Guards around it to unlock the attack. Some missions need a siege weapon to break the wall, and the mission's popup says so. Mark of Silas puts a Bloodmoon on the castle and drains its garrison over time."),
    ("Tropas nos mapas", "Troops in maps", "Complete um mapa ligado a um Recruitment Outpost para contratar as tropas dele. O 1.0.0c cortou pela metade o Gold de contratar e melhorar tropas no endgame.",
     "Finish a map connected to a Recruitment Outpost to hire its troops. 1.0.0c halved the Gold cost of recruiting and upgrading troops in the endgame."),
]

UNKNOWN = [
    ("Onde caem os Signets para repetir a luta contra a Sevira. Eles podem ser negociados.", "Where the Signets needed to repeat the Sevira fight drop. They can be traded."),
    ("Se trocar de facção tem custo e o que acontece com as construções feitas.", "Whether changing factions has a cost and what happens to the buildings you made."),
    ("O valor exato do bônus de raridade de cada castelo.", "The exact value of each castle's rarity bonus."),
    ("Se os custos em Gold do PoE2DB já incluem o corte do 1.0.0c. Confira no jogo antes de juntar.", "Whether PoE2DB's Gold costs already include the 1.0.0c cut. Check in game before saving up."),
]

EFFECTS = {   # efeito em inglês (PoE2DB) → português
    "100% more Damage and Life if there are no Adjacent Allied Troops": "100% mais dano e vida sem aliados Adjacent",
    "20% more Damage and Life for each other Vampiric army placement": "20% mais dano e vida por outra tropa Vampiric",
    "50% less Physical Damage Taken": "50% menos dano físico recebido", "90% less Physical Damage Taken": "90% menos dano físico recebido",
    "75% less Damage taken from Enemy Ranged Damage": "75% menos dano de tropas Ranged",
    "Adjacent Allied Troops have Endurance": "Aliados Adjacent ganham Endurance", "Adjacent Enemy Troops cannot Block Damage": "Inimigos Adjacent não bloqueiam",
    "Aligned Allied Troops are Inspired": "Aliados Aligned ficam Inspired", "Aligned Enemy Troops are Siphoned": "Inimigos Aligned ficam Siphoned",
    "Allied Troops in front are Intangible": "Aliados à frente ficam Intangible", "Allied Troops in front are Invigorated": "Aliados à frente ficam Invigorated",
    "Cannot be Dazed": "Não pode ser Dazed", "Dazes close Enemy Troops, preventing them from taking actions": "Aplica Daze em inimigos próximos: eles não agem",
    "Dazes distant Enemy Troops, preventing them from taking actions": "Aplica Daze em inimigos distantes: eles não agem",
    "Deals 100% more Damage to Beasts": "100% mais dano em Beast", "Deals 100% more Damage to Gargantuan": "100% mais dano em Gargantuan", "Deals 100% more Damage to Humans": "100% mais dano em Human",
    "Deals 100% more Damage to Lightweight": "100% mais dano em Lightweight", "Deals 100% more Damage to Undead": "100% mais dano em Undead",
    "Deals 100% more Damage to Troops Vulnerable to Cold. Deals 50% less Damage to Troops Resistant to Cold": "Dano de frio",
    "Deals 100% more Damage to Troops Vulnerable to Fire. Deals 50% less Damage to Troops Resistant to Fire": "Dano de fogo",
    "Deals 100% more Damage to Troops Vulnerable to Lightning. Deals 50% less Damage to Troops Resistant to Lightning": "Dano de raio",
    "Deals Damage twice": "Causa dano duas vezes", "Dies at the end of battle": "Morre no fim da batalha",
    "Empowers Adjacent Melee Troops with Fire Damage": "Dá dano de fogo a aliados Melee Adjacent", "Empowers Adjacent Melee Troops with Lightning Damage": "Dá dano de raio a aliados Melee Adjacent",
    "Limited range but counts as Melee": "Alcance curto, mas conta como Melee", "Not removed from army on death": "Não sai do exército ao morrer", "Resistant to Lightning": "Resistant a raio",
    "Takes no damage from Unholy Magic": "Não recebe dano de Unholy Magic", "Targets distant Enemy Troops": "Mira inimigos distantes", "Uses Unholy Magic": "Usa Unholy Magic",
}
