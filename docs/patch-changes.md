# O que mudou nos guias até o patch 1.0.1

Gerado por `tools/patch_diff.py`: compara os dados com que cada guia foi escrito com os do patch atual. É comparação de dados, não teste em jogo.
"Sem conferência" = nome que a fonte antiga ou a nova não tem (skill dada por item, por exemplo). Dano = multiplicador ou dano base no nível 20.
Pontos para religar = estimativa: caminho mais curto até os nós do guia que perderam a ligação. No 1.0 muitos soquetes de joia saíram do caminho e entraram nos grupos de passivas.

| Guia | Gems/supports que sumiram | Dano ou números mudaram | Uniques que sumiram | Uniques mudados | Árvore final: nós removidos · mudados · pontos a mais para religar |
|---|---|---|---|---|---|
| silverfist | 7 de 95 | 15 | 0 de 46 | 17 | 1 · 7 · 68 (de 129) |
| oracle | 6 de 57 | 14 | 0 de 9 | 3 | 0 · 12 · 30 (de 139) |
| tactician | 10 de 55 | 13 | 0 de 6 | 1 | 4 · 12 · 24 (de 153) |
| infernalist | 7 de 106 | 19 | 0 de 18 | 6 | 8 · 25 · 49 (de 144) |
| acolyte | 9 de 70 | 15 | 0 de 33 | 14 | 6 · 8 · 41 (de 146) |
| pathfinder | 6 de 76 | 18 | 0 de 17 | 6 | 1 · 24 · 27 (de 166) |
| smith | 4 de 69 | 7 | 0 de 8 | 3 | 4 · 16 · 30 (de 154) |
| martial | 6 de 77 | 15 | 1 de 27 | 10 | 7 · 27 · 35 (de 156) |
| shaman | 4 de 38 | 7 | 0 de 25 | 13 | 0 · 7 · 66 (de 131) |
| legionnaire | 1 de 34 | 5 | 0 de 11 | 4 | 15 · 29 · 46 (de 131) |
| whirling | 2 de 62 | 7 | 0 de 12 | 4 | 2 · 11 · 40 (de 149) |
| twister | 3 de 36 | 7 | 0 de 21 | 8 | 10 · 26 · 43 (de 167) |
| hyperspeed | 9 de 78 | 10 | 0 de 10 | 3 | 12 · 35 · 25 (de 143) |

## silverfist (escrito para o 0.5.5)

- **Não existe mais:** Elemental Armament III (support; fases a1, a2, a3)
- **Não existe mais:** Projectile Acceleration I (support; fases a1, a2)
- **Não existe mais:** Mark for Death (support; fases a4, ea)
- **Não existe mais:** Rapid Attacks III (support; fases mm)
- **Não dá mais para obter:** Bleed I (support; fases a2, a3)
- **Não dá mais para obter:** Armour Break III (support; fases a3, a4, int, ea)
- **Não dá mais para obter:** Upwelling II (support; fases mm)
- Twister: dano -26%; `Twister: twister_hit_interval_ms` 660 → 1000
- Feeding Frenzy II: `Feeding Frenzy II: feeding_frenzy_minion_damage_+%_final` 30 → 35; `Feeding Frenzy II: feeding_frenzy_minion_damage_taken_+%_final` 15 → 30
- Rapid Attacks II: `Rapid Attacks II: attack_speed_+%` 25 → 20
- Skeletal Warrior: `Minion Info: skeletal_graft_buff_effect_magnitude` 15 → 10
- Skeletal Frost Mage: `Minion Info: skeletal_graft_buff_effect_magnitude` 35 → 10
- Skeletal Arsonist: `Minion Info: skeletal_graft_buff_effect_magnitude` 15 → 20
- Skeletal Sniper: `Minion Info: skeletal_graft_buff_effect_magnitude` 15 → 25
- Skeletal Reaver: `Minion Info: skeletal_graft_buff_effect_magnitude` 6 → 20
- Vulnerability: `Vulnerability: base_skill_effect_duration` 7400 → 9000
- Heightened Curse: tier 1 → 5
- Rage III: `Rage III: support_rage_attack_speed_+%_while_not_at_maximum_rage` 15 → 10
- Skeletal Cleric: `Minion Info: skeletal_graft_buff_effect_magnitude` 30 → 15
- Despair: `Despair: base_skill_effect_duration` 7400 → 9000
- Cooldown Recovery II: `Cooldown Recovery II: support_cooldown_reduction_cooldown_recovery_+%` 30 → 40
- Oil Barrage: `Base: skill_base_oil_exposure_-_to_total_elemental_resistance` 20 → 30; `Empowered: skill_base_oil_exposure_-_to_total_elemental_resistance` 20 → 30; `Oil Ground: skill_base_oil_exposure_-_to_total_elemental_resistance` 20 → 30
- Só o texto da descrição mudou: Retreat III, Rage II, Cold Attunement, Concentrated Area, Parry, Magnified Area I, Heft, Meat Shield I, Prolonged Duration II, Sacrificial Offering, Unearth, Last Gasp, Loyalty, Amanamu's Tithe, Sniper's Mark, Prolonged Duration I, Muster, Minion Mastery, Efficiency II, Azmerian Wolf, Hulking Minions, Romira's Requital, Catha's Brilliance, Wolf Pack, Withering Touch, Brutus' Brain, Tecrod's Revenge, Meat Shield II, Elemental Army, Mark for Death II, Einhar's Beastrite, Culling Strike II, Magnified Area II, Mobility, Salvo, Living Lightning II, Infernal Legion I
- Unique Trenchtimbre: saiu: —; entrou: 25% increased Melee Strike Range with this weapon
- Unique The Hammer of Faith: nível 65 → 61
- Unique Forgotten Warden: saiu: (200-300)% increased Evasion and Energy Shield; entrou: (150-200)% increased Evasion and Energy Shield
- Unique Alpha's Howl: nível 65 → 61; base Armoured Cap → Plumed Cap; saiu: +100 to Spirit; entrou: Grants Skill: Level (1-20) Werewolf Pack / +60 to Spirit / Packleader
- Unique Treefingers: saiu: —; entrou: Ignore Strength Requirements of main hand Weapon
- Unique Darkness Enthroned: saiu: Has (1-3) Charm Slot / Flasks gain 0.17 charges per Second; entrou: Has (1-2) Charm Slot / Flasks gain (0.25-0.33) charges per Second
- Unique Mageblood: saiu: Has (1-3) Charm Slot; entrou: Has (1-2) Charm Slot
- Unique Meginord's Girdle: nível 1 → 40; saiu: (20-30)% increased Life Recovery from Flasks / Has (1-3) Charm Slot / +(10-15)% to Cold Resistance; entrou: (30-40)% increased Life Recovery from Flasks / Has (1-2) Charm Slot / +(30-45)% to Cold Resistance / Gain (5-30) Rage when any Life Flask effect ends if you have at least 200 Strength / Skills which require Glory generate 10 Glory every / second if you have used a Life Flask Recently
- Unique Arakaali's Gift: saiu: Recover Life equal to (15-20)% of Mana Flask's Recovery Amount when used; entrou: Recover Life equal to (40-60)% of Mana Flask's Recovery Amount when used
- Unique Enfolding Dawn: saiu: +(5-15)% to all Elemental Resistances; entrou: +(10-20)% to all Elemental Resistances
- Unique Midnight Braid: base Rawhide Belt → Linen Belt; saiu: (20-30)% increased Life Recovery from Flasks / Has (1-3) Charm Slot / +(5-10)% to all Elemental Resistances; entrou: Has (1-2) Charm Slot / (30-40)% increased Mana Recovery from Flasks / +(10-15)% to all Elemental Resistances / Gain Arcane Surge when you use a Mana Flask
- Unique Umbilicus Immortalis: base Linen Belt → Rawhide Belt; saiu: (20-30)% increased Mana Recovery from Flasks / Has (1-3) Charm Slot / (30-40)% reduced Flask Effect Duration / Minions cannot Die while affected by a Life Flask / (20-30)% increased Flask Charges gained; entrou: Has (1-2) Charm Slot / (30-40)% increased Life Recovery from Flasks / Life Flasks gain 0.5 charges per Second / Undead Minions cannot be killed / Undead Minions deal 5% less damage per 5% of maximum Life they have missing
- Unique Spiteful Floret: saiu: (20-30)% chance to cause Bleeding on Hit; entrou: 50% chance to inflict Bleeding on Hit
- Unique Undying Hate: saiu: Glorifying the defilement of (100-8000) souls in tribute to Amanamu / Glorifying the defilement of (100-8000) souls in tribute to Kulemak / Glorifying the defilement of (100-8000) souls in tribute to Kurgal / Glorifying the defilement of (100-8000) souls in tribute to Tecrod / Glorifying the defilement of (100-8000) souls in tribute to Ulaman; entrou: Glorifying the defilement of (79-30977) souls in tribute to Amanamu / Glorifying the defilement of (79-30977) souls in tribute to Kulemak / Glorifying the defilement of (79-30977) souls in tribute to Kurgal / Glorifying the defilement of (79-30977) souls in tribute to Tecrod / Glorifying the defilement of (79-30977) souls in tribute to Ulaman / Desecration makes this item unstable
- Unique Foxshade: saiu: +(50-70) to Evasion Rating / 10% increased Movement Speed when on Full Life; entrou: +(80-120) to Evasion Rating / 20% increased Movement Speed when on Full Life
- Unique Surefooted Sigil: saiu: +(5-15) to Dexterity; entrou: Skills which leap into the air grant Agility when you land
- Unique Splinter of Lorrata: saiu: Any number of Poisons from this Weapon can affect a target at the same time; entrou: Poison inflicted with this weapon is Necrotic
- Árvore por fase (removidos · mudados · pontos a mais para religar, de total): a1 0 · 3 · 4 de 18; a2 0 · 3 · 5 de 22; a3 0 · 4 · 5 de 33; a4 1 · 7 · 12 de 57; int 1 · 10 · 34 de 68; ea 4 · 10 · 34 de 94; t15 1 · 10 · 43 de 105; mm 1 · 7 · 68 de 129; uber 1 · 7 · 68 de 129
- Notáveis e keystones removidos: Heartstopping
- Notáveis e keystones mudados: Bond of the Mamba, Bond of the Owl, Clean Shot, Disorientation, Honed Instincts, The Soul Meridian
- Cita os Interludes 5 vezes; o 1.0 trocou os Interludes pelos Atos 5 e 6
- Sem conferência: Skeletal Warrior (1 esqueleto), Skeletal Warrior (2º esqueleto), Skeletal Warrior (ou 1 Arsonist), Tame Beast (2º beast: aura Haste), Tame Beast (2º beast: aura), Tame Beast (3º beast: só com Sylvan's Effigy), Tame Beast (Mighty Silverfist → Zekoa), Tame Beast (Mighty Silverfist), Tame Beast (Zekoa, the Headcrusher), Tame Beast (auras ×3), Tame Beast (auras ×5), Tame Beast (vazia), Grip of Kulemak, From Nothing, Prism of Belief, Heart of the Well, Megalomaniac, Flesh Crucible

## oracle (escrito para o 0.5.5)

- **Não existe mais:** Living Lightning (support; fases a2, a3, a4, sw, int, ea)
- **Não existe mais:** Remnant Potency II (support; fases sw, int)
- **Não existe mais:** Projectile Acceleration III (support; fases int, ea)
- **Não dá mais para obter:** Branching Fissures I (support; fases a3, a4, w1, fin)
- **Não dá mais para obter:** Urgent Totems III (support; fases int, ea, w1, fin)
- **Não dá mais para obter:** Remnant Potency III (support; fases w1, fin)
- Volcano: dano +7%; `Eruption: volcano_base_number_of_geysers_allowed` 1 → 3
- Controlled Destruction: `Controlled Destruction: support_controlled_destruction_spell_damage_+%_final` 25 → 30
- Frost Bomb: `Frost Bomb: active_skill_all_elemental_exposure_magnitude` 20 → 30
- Ravenous Swarm: `Ravenous Swarm: base_cooldown_modifiable_repeat_interval_ms` 6000 → 500; `Ravenous Swarm: ravenous_swarm_maximum_swarm_count` 3 → 5
- Corrosion: `Corrosion: armour_break_for_%_of_poison_damage_over_poison_duration` 80 → 30
- Spell Totem: `Spell Totem: spell_totem_damage_+%_final_per_power_charge_consumed` 10 → 20
- Spark: `Base: spark_min_time_between_target_clearing_ms` 660 → 1000; `Cold-Infused: spark_min_time_between_target_clearing_ms` 660 → 1000
- Orb of Storms: tier 3 → 5
- Potent Exposure: `Potent Exposure: exposure_effect_+%` 20 → 30
- Elemental Weakness: `Elemental Weakness: base_skill_effect_duration` 7400 → 9000
- Harmonic Remnants II: `Harmonic Remnants II: remnant_pickup_range_+%` 35 → 60
- Grim Pillars: dano -22%; `Explosion: grim_pillars_number_of_pillars_to_create` 8 → 5; `Pillars: grim_pillars_number_of_pillars_to_create` 8 → 5
- Bitter Dead: dano +126%
- Repulsion: `Repulsion: base_skill_effect_duration` 7400 → 9000; `Ward` 116 → 32
- Só o texto da descrição mudou: Brutality I, Zenith I, Accelerated Growth, Armour Demolisher I, Zenith II, Considered Casting, Concentrated Area, Prolonged Duration I, Deliberation, Overabundance I, Magnified Area I, Efficiency I, Prolonged Duration II, Unleash, Advancing Storm, Magnified Area II, Cold Mastery, Biting Frost II, Efficiency II, Her Declaration, Lightning Mastery, Rakiata's Flow, Elemental Discharge
- Unique Arakaali's Gift: saiu: Recover Life equal to (15-20)% of Mana Flask's Recovery Amount when used; entrou: Recover Life equal to (40-60)% of Mana Flask's Recovery Amount when used
- Unique Earthbound: saiu: (80-120)% increased Spell Damage; entrou: (51-62)% more Spell Damage
- Unique Cloak of Defiance: nível 65 → 61; saiu: —; entrou: Offering Skills have (20-30)% increased Buff effect
- Árvore por fase (removidos · mudados · pontos a mais para religar, de total): a1 0 · 2 · 0 de 18; a2 0 · 3 · 2 de 36; a3 0 · 6 · 2 de 57; a4 0 · 13 · 13 de 73; sw 0 · 5 · 9 de 98; int 0 · 7 · 6 de 117; ea 0 · 4 · 9 de 95; w1 4 · 9 · 24 de 141; fin 0 · 12 · 30 de 139; uber 0 · 12 · 30 de 139
- Notáveis e keystones removidos: Controlling Magic
- Notáveis e keystones mudados: Ancestral Conduits (agora Arohongui's Crescent), Ancestral Reach (agora Tasalio's Torrent), Barbaric Strength, Blood Tearing (agora Ossification), Calculated Hunter, Cut to the Bone, Dampening Shield, Empowering Remains, Entwined Realities, Potent Incantation, Radial Force, Relentless Vindicator, Scarred Faith, Shredding Force, Supportive Ancestors (agora Valako's Tempest), Unnamed Heartwood
- Cita os Interludes 2 vezes; o 1.0 trocou os Interludes pelos Atos 5 e 6

## tactician (escrito para o 0.5.5)

- **Não existe mais:** Pin I (support; fases a1, a2, int)
- **Não existe mais:** Mark for Death (support; fases a2, a3, int)
- **Não existe mais:** Mark of Siphoning (support; fases a2, a3, int)
- **Não existe mais:** Stun III (support; fases cannon, t15, max)
- **Não existe mais:** Mirage Archer (gem; fases cannon, t15, max)
- **Não existe mais:** Ammo Conservation III (support; fases max)
- **Não dá mais para obter:** Pin II (support; fases a3, cannon, t15, max)
- **Não dá mais para obter:** Fire Penetration II (support; fases cannon, t15)
- **Não dá mais para obter:** Armour Break III (support; fases cannon, t15, max)
- **Não dá mais para obter:** Persistent Ground III (support; fases cannon)
- Explosive Grenade: `Explosive Grenade: consume_X_heat_on_skill_use` 15 → 5
- Gas Grenade: `Explosion: active_skill_base_area_of_effect_radius` 20 → 18; `storedUses` 3 → 6
- Frost Bomb: `Frost Bomb: active_skill_all_elemental_exposure_magnitude` 20 → 30
- Rapid Attacks II: `Rapid Attacks II: attack_speed_+%` 25 → 20
- Oil Grenade: `Oil Ground: skill_base_oil_exposure_-_to_total_elemental_resistance` 20 → 30; `Primary Grenade: skill_base_oil_exposure_-_to_total_elemental_resistance` 20 → 30
- Potent Exposure: `Potent Exposure: exposure_effect_+%` 20 → 30
- Cluster Grenade: `Mini Grenades: active_skill_projectile_speed_+%_variation_final_if_multiple_projectiles` 15 → 10; `Mini Grenades: consume_X_heat_on_skill_use` 15 → 5; `Primary Grenade: active_skill_projectile_speed_+%_variation_final_if_multiple_projectiles` 15 → 10; `Primary Grenade: consume_X_heat_on_skill_use` 15 → 5
- Cooldown Recovery II: `Cooldown Recovery II: support_cooldown_reduction_cooldown_recovery_+%` 30 → 40
- Persistent Ground II: tier 3 → 5
- Ignite II: `Ignite II: support_ignition_chance_to_ignite_+%_final` 150 → 40
- Searing Flame II: tier 4 → 3; `Searing Flame II: support_stronger_ignites_hit_damage_+%_final` -30 → -20; `Searing Flame II: support_stronger_ignites_ignite_effect_+%_final` 100 → 75
- Ignite III: `Ignite III: faster_burn_%` 15 → 30; `Ignite III: support_ignition_chance_to_ignite_+%_final` 200 → 50
- Vorana's Siege: `Vorana's Siege: support_voranas_siege_hit_damage_+%_final_vs_isolated_enemies` 20 → 25
- Só o texto da descrição mudou: Multishot I, Elemental Armament I, Multishot II, Elemental Armament II, Double Barrel II, Deliberation, Payload, Short Fuse I, Fire Attunement, Stun II, Magnified Area II, Heft, Ammo Conservation II, Prolonged Duration II, Seraph's Heart, Rakiata's Flow, Uruk's Smelting, Ratha's Assault
- Unique Mageblood: saiu: Has (1-3) Charm Slot; entrou: Has (1-2) Charm Slot
- Árvore por fase (removidos · mudados · pontos a mais para religar, de total): a1 0 · 1 · 0 de 18; a2 0 · 1 · 3 de 39; a3 0 · 5 · 14 de 72; int 0 · 5 · 14 de 79; cannon 4 · 7 · 17 de 122; t15 4 · 11 · 25 de 150; max 4 · 12 · 24 de 153; uber 4 · 12 · 24 de 153
- Notáveis e keystones removidos: Momentum
- Notáveis e keystones mudados: Cruel Methods, Distracting Presence (agora Momentum), Eroding Chains (agora Blistering Sandstorm), Giantslayer, Overwhelm, Smoke Inhalation
- Cita os Interludes 3 vezes; o 1.0 trocou os Interludes pelos Atos 5 e 6

## infernalist (escrito para o 0.5.5)

- **Não existe mais:** Blind I (support; fases a2, a3, a4)
- **Não existe mais:** Remnant Potency I (support; fases a2, a3, a4, maps, recoup)
- **Não existe mais:** Rapid Casting III (support; fases a4, max)
- **Não existe mais:** Blind II (support; fases recoup, frost)
- **Não existe mais:** Projectile Acceleration III (support; fases max)
- **Não dá mais para obter:** Pinpoint Critical (support; fases a4, recoup, max)
- **Não dá mais para obter:** Blindside (support; fases frost)
- Spark: `Base: spark_min_time_between_target_clearing_ms` 660 → 1000; `Cold-Infused: spark_min_time_between_target_clearing_ms` 660 → 1000
- Frost Bomb: `Frost Bomb: active_skill_all_elemental_exposure_magnitude` 20 → 30
- Orb of Storms: tier 3 → 5
- Essence Drain: `Damage over Time: base_chaos_damage_to_deal_per_minute` 26609 → 27288
- Arcane Surge: `Arcane Surge: support_arcane_surge_base_duration_ms` 10000 → 8000; `Arcane Surge: support_arcane_surge_gain_buff_on_%_of_maximum_mana_use_threshold` 100 → 40
- Elemental Weakness: `Elemental Weakness: base_skill_effect_duration` 7400 → 9000
- Heightened Curse: tier 1 → 5
- Harmonic Remnants I: `Harmonic Remnants I: remnant_pickup_range_+%` 35 → 40
- Cooldown Recovery I: `Cooldown Recovery I: support_cooldown_reduction_cooldown_recovery_+%` 25 → 30
- Ignite III: `Ignite III: faster_burn_%` 15 → 30; `Ignite III: support_ignition_chance_to_ignite_+%_final` 200 → 50
- Potent Exposure: `Potent Exposure: exposure_effect_+%` 20 → 30
- Harmonic Remnants II: `Harmonic Remnants II: remnant_pickup_range_+%` 35 → 60
- Cooldown Recovery II: `Cooldown Recovery II: support_cooldown_reduction_cooldown_recovery_+%` 30 → 40
- Frost Wall: `cooldown` 5 → 3; `storedUses` 3 → 1
- Charge Regulation: `Charge Regulation: charge_mastery_skill_speed_+%_with_frenzy_charges` 25 → 19
- Heightened Charges: `Heightened Charges: chance_%_to_double_effect_of_removing_charges` 20 → 25
- Lightning Warp: `Lightning Warp: base_skill_effect_duration` 4000 → 6000
- Vorana's Siege: `Vorana's Siege: support_voranas_siege_hit_damage_+%_final_vs_isolated_enemies` 20 → 25
- Ball Lightning: `Ball Lightning: active_skill_shock_chance_+%_final` 375 → 500
- Só o texto da descrição mudou: Unleash, Overabundance I, Prolonged Duration I, Contagion, Pierce I, Short Fuse I, Prolonged Duration II, Magnified Area I, Efficiency I, Pierce III, Ritualistic Curse, Compressed Duration I, Efficiency II, Short Fuse II, Rising Tempest, Vilenta's Propulsion, Magnified Area II, Fortress II, Doedre's Undoing, Considered Casting, Summon Infernal Hound, Hulking Minions, Meat Shield II, Elemental Army, Energy Retention, Atalui's Bloodletting, Arbiter's Ignition, Lightning Mastery, Living Lightning II, Cold Mastery, Execute III, Uhtred's Omen, Second Wind II, Atziri's Impatience, Uhtred's Augury, Runic Extraction, Mobility, Ice Bite II, Innervate, Uhtred's Rite, Uhtred's Constellation, Multishot II, Concentrated Area, Fork, Morrigan's Insight, Fire Mastery, Remnants of Kalguur
- Unique Sacrosanctum: nível 68 → 67; saiu: +(20-30) to Spirit; entrou: Temporary Minion Skills have +(1-2) to Limit of Minions summoned
- Unique Coward's Legacy: saiu: Has (1-3) Charm Slot / You are considered on Low Life while at 75% of maximum Life or below instead; entrou: Has (1-2) Charm Slot / 5% increased Movement Speed / You are Cursed with Despair / You count as on Low Life
- Unique Earthbound: saiu: (80-120)% increased Spell Damage; entrou: (51-62)% more Spell Damage
- Unique Alpha's Howl: nível 65 → 61; base Armoured Cap → Plumed Cap; saiu: +100 to Spirit; entrou: Grants Skill: Level (1-20) Werewolf Pack / +60 to Spirit / Packleader
- Unique Reverie: saiu: (20-30)% increased Flask Charges gained / 50% less Flask Charges used / (40-60)% less Life Flask Recovery; entrou: (60-70)% less Life Flask Recovery
- Unique Mageblood: saiu: Has (1-3) Charm Slot; entrou: Has (1-2) Charm Slot
- Árvore por fase (removidos · mudados · pontos a mais para religar, de total): a1 0 · 4 · 0 de 17; a2 0 · 6 · 10 de 39; a3 3 · 8 · 6 de 56; a4 3 · 11 · 21 de 81; maps 3 · 24 · 29 de 120; recoup 9 · 28 · 34 de 118; frost 6 · 37 · 38 de 131; max 8 · 25 · 49 de 144; uber 8 · 25 · 49 de 144
- Notáveis e keystones removidos: Careful Assassin, Controlling Magic, Critical Exploit, Heartbreaking, Heartstopping
- Notáveis e keystones mudados: Acceleration, Altered Flesh, Beidat's Will, Blessing of the Moon, Bringer of Flame (agora Infernal Covenant), Critical Overload, Deadly Force (agora Silent Steps), Dizzying Hits, For the Jugular (agora Oath of the Brotherhood), Glazed Flesh, Grinning Immolation (agora Pyromantic Pact), Heart Tissue, Infused Flesh, Lust for Power, Overexposure, Overflowing Power, Pain Attunement, Pliable Flesh, Potent Incantation, Practiced Signs, Pyromantic Pact (agora Vassal of K'Tash), Stupefy, Sudden Escalation, The Power Within, Throatseeker, True Strike (agora Finish the Job)
- Cita os Interludes 2 vezes; o 1.0 trocou os Interludes pelos Atos 5 e 6
- Sem conferência: Grip of Kulemak

## acolyte (escrito para o 0.5.5)

- **Não existe mais:** Blind II (support; fases a4, maps)
- **Não existe mais:** Nova Projectiles I (support; fases archon, max)
- **Não dá mais para obter:** Bleed I (support; fases a1, a2, a3)
- **Não dá mais para obter:** Poison II (support; fases a1, a2, a3)
- **Não dá mais para obter:** Bleed II (support; fases a2, a3)
- **Não dá mais para obter:** Remnant Potency III (support; fases a2, a3, a4, maps, archon, max)
- **Não dá mais para obter:** Bleed III (support; fases a4, maps)
- **Não dá mais para obter:** Poison III (support; fases a4, maps, archon, max)
- **Não dá mais para obter:** Admixture (support; fases maps)
- Poisonburst Arrow: `Poison Burst: base_skill_effect_duration` 3000 → 4000
- Vine Arrow: `Impact: base_skill_effect_duration` 8000 → 12000; `Vines: base_skill_effect_duration` 8000 → 12000; `Vines: poison_vine_arrow_vine_stored_poison_damage_+%_final` -50 → -33
- Toxic Growth: `Explosion: number_of_poisonbloom_arrow_bloom_allowed` 5 → 12; `Mana` 98 → 64; `Pustules: base_number_of_projectiles` 5 → 4; `Pustules: number_of_poisonbloom_arrow_bloom_allowed` 5 → 12
- Harmonic Remnants II: `Harmonic Remnants II: remnant_pickup_range_+%` 35 → 60
- Despair: `Despair: base_skill_effect_duration` 7400 → 9000
- Persistent Ground II: tier 3 → 5
- Plague Bearer: `Plague Bearer: plague_bearer_gains_%_of_damage_from_inflicted_poisons` 4 → 6; `Plague Bearer: plague_bearer_maximum_stored_poison_damage` 15257 → 22886
- Heightened Curse: tier 1 → 5
- Repulsion: `Repulsion: base_skill_effect_duration` 7400 → 9000; `Ward` 116 → 32
- Stoicism II: `Stoicism II: support_no_fear_damage_+%_final_per_second_up_to_30%` 2 → 5
- Exploit Weakness: `manaMultiplier` 30 → 20
- Cooldown Recovery II: `Cooldown Recovery II: support_cooldown_reduction_cooldown_recovery_+%` 30 → 40
- Chaos Attunement: `Chaos Attunement: non_skill_base_all_damage_%_to_gain_as_chaos` 25 → 20
- Vorana's Siege: `Vorana's Siege: support_voranas_siege_hit_damage_+%_final_vs_isolated_enemies` 20 → 25
- Rapid Attacks II: `Rapid Attacks II: attack_speed_+%` 25 → 20
- Só o texto da descrição mudou: Bursting Plague, Prolonged Duration I, Swift Affliction I, Contagion, Herald of Blood, Escalating Poison, Concentrated Area, Deliberation, Gas Arrow, Deadly Poison II, Magnified Area I, Chaos Mastery, Prolonged Duration II, Swift Affliction II, Cursed Ground, Wind Dancer, Rage II, Maim, Magnified Area II, Living Lightning II, Fork, Arakaali's Lust, Efficiency II, Astral Projection, Life Leech III, Execute II, Close Combat II, Retreat III, Multishot II, Salvo
- Unique Meginord's Girdle: nível 1 → 40; saiu: (20-30)% increased Life Recovery from Flasks / Has (1-3) Charm Slot / +(10-15)% to Cold Resistance; entrou: (30-40)% increased Life Recovery from Flasks / Has (1-2) Charm Slot / +(30-45)% to Cold Resistance / Gain (5-30) Rage when any Life Flask effect ends if you have at least 200 Strength / Skills which require Glory generate 10 Glory every / second if you have used a Life Flask Recently
- Unique Surefooted Sigil: saiu: +(5-15) to Dexterity; entrou: Skills which leap into the air grant Agility when you land
- Unique The Lethal Draw: saiu: (15-25)% chance to Pierce an Enemy; entrou: +(15-25)% Surpassing chance to Pierce a target
- Unique Atsak's Sight: saiu: Critical Hits Poison the enemy; entrou: Ambushing Hits inflict Poison
- Unique Death's Harp: saiu: +50% Surpassing chance to fire an additional Arrow / +(50-70)% to Critical Damage Bonus / +(30-40)% to Critical Damage Bonus / Bow Attacks fire 3 additional Arrows / +(250-330)% Surpassing chance to fire an additional Arrow; entrou: Bow Attacks have +50% Surpassing chance to fire an additional Projectile / Bow Attacks have +(250-330)% Surpassing chance to fire an additional Projectile / Projectile Attacks with this weapon advance Death's Chords
- Unique Icefang Orbit: saiu: (10-20)% chance to Poison on Hit / (15-25)% increased Magnitude of Poison you inflict; entrou: (25-35)% increased Magnitude of Poison you inflict
- Unique Quatl's Molt: saiu: +(17-23)% to Chaos Resistance; entrou: Grants Skill: Level (1-20) Serpent Bearer / +(17-31)% to Chaos Resistance
- Unique Mageblood: saiu: Has (1-3) Charm Slot; entrou: Has (1-2) Charm Slot
- Unique Headhunter: saiu: Has (1-3) Charm Slot / +(20-40) to Strength / +(20-40) to Dexterity; entrou: Has (1-2) Charm Slot / +(10-20) to Strength / +(10-20) to Dexterity
- Unique Brutus' Lead Sprinkler: saiu: —; entrou: (15-20)% chance to Sunder Fully Broken Armour on hit
- Unique Original Sin: saiu: —; entrou: Chaos Resistance of Enemies in your Presence is 0
- Unique Irongrasp: nível 16 → 45; base Vagabond Armour → Knight Armour; saiu: +(20-30) to Strength; entrou: +100 to Strength
- Unique Cursecarver: saiu: (80-100)% increased Spell Damage; entrou: (34-44)% more Spell Damage
- Unique Arvil's Wheel: saiu: Grants Skill: Raise Shield; entrou: Grants Skill: Parry
- Árvore por fase (removidos · mudados · pontos a mais para religar, de total): a1 0 · 3 · 0 de 12; a2 0 · 5 · 0 de 38; a3 1 · 15 · 18 de 109; a4 1 · 10 · 27 de 93; maps 1 · 20 · 22 de 142; archon 5 · 8 · 44 de 137; max 6 · 8 · 41 de 146; uber 6 · 8 · 41 de 146
- Notáveis e keystones removidos: Momentum
- Notáveis e keystones mudados: Blinding Strike, Building Toxins, Chayula's Gift, Concussive Attack, Flow Like Water, Leeching Toxins, Lingering Horror, Lucid Dreaming, Quick Fingers
- Cita os Interludes 1 vezes; o 1.0 trocou os Interludes pelos Atos 5 e 6

## pathfinder (escrito para o 0.5.5)

- **Não existe mais:** Blind II (support; fases end, max)
- **Não existe mais:** Remnant Potency I (support; fases end)
- **Não dá mais para obter:** Poison II (support; fases a6, a7, a8, a9, a10, a11)
- **Não dá mais para obter:** Persistent Ground III (support; fases start, end, max)
- **Não dá mais para obter:** Poison III (support; fases end, max)
- **Não dá mais para obter:** Bleed III (support; fases max)
- Poisonburst Arrow: `Poison Burst: base_skill_effect_duration` 3000 → 4000
- Vine Arrow: `Impact: base_skill_effect_duration` 8000 → 12000; `Vines: base_skill_effect_duration` 8000 → 12000; `Vines: poison_vine_arrow_vine_stored_poison_damage_+%_final` -50 → -33
- Stormcaller Arrow: `attackSpeedMultiplier` -20 → -10
- Plague Bearer: `Plague Bearer: plague_bearer_gains_%_of_damage_from_inflicted_poisons` 4 → 6; `Plague Bearer: plague_bearer_maximum_stored_poison_damage` 15257 → 22886
- Toxic Growth: `Explosion: number_of_poisonbloom_arrow_bloom_allowed` 5 → 12; `Mana` 98 → 64; `Pustules: base_number_of_projectiles` 5 → 4; `Pustules: number_of_poisonbloom_arrow_bloom_allowed` 5 → 12
- Persistent Ground II: tier 3 → 5
- Corrosion: `Corrosion: armour_break_for_%_of_poison_damage_over_poison_duration` 80 → 30
- Exploit Weakness: `manaMultiplier` 30 → 20
- Despair: `Despair: base_skill_effect_duration` 7400 → 9000
- Heightened Curse: tier 1 → 5
- Temporal Chains: `Temporal Chains: base_skill_effect_duration` 7400 → 9000
- Cooldown Recovery II: `Cooldown Recovery II: support_cooldown_reduction_cooldown_recovery_+%` 30 → 40
- Harmonic Remnants II: `Harmonic Remnants II: remnant_pickup_range_+%` 35 → 60
- Vorana's Siege: `Vorana's Siege: support_voranas_siege_hit_damage_+%_final_vs_isolated_enemies` 20 → 25
- Uul-Netol's Embrace: `Uul-Netol's Embrace: chaos_damage_%_dealt_as_armour_break` 20 → 5
- Acrimony: `Acrimony: skill_enemies_affected_by_non_ailment_damage_over_time_life_regeneration_rate_+%` -50 → -100; `manaMultiplier` 10 → 20
- Skeletal Sniper: `Minion Info: skeletal_graft_buff_effect_magnitude` 15 → 25
- Enfeeble: `Enfeeble: base_skill_effect_duration` 7400 → 9000
- Só o texto da descrição mudou: Escalating Poison, Concentrated Area, Contagion, Swift Affliction I, Deadly Poison I, Shock, Short Fuse I, Gas Arrow, Multishot I, Magnified Area I, Bursting Plague, Efficiency II, Multishot II, Lasting Shock, Deadly Poison II, Toxic Domain, Impale, Decompose, Prolonged Duration II, Magnified Area II, Minion Mastery, Sacrifice, Expand, Encroaching Ground, Hulking Minions, Focused Curse, Ritualistic Curse, Wind Dancer, Arakaali's Lust, Uhtred's Augury, Kurgal's Leash, Brutus' Brain, Mobility, Cursed Ground, Chaos Mastery, Her Declaration, Uhtred's Omen, Maim
- Unique Surefooted Sigil: saiu: +(5-15) to Dexterity; entrou: Skills which leap into the air grant Agility when you land
- Unique The Lethal Draw: saiu: (15-25)% chance to Pierce an Enemy; entrou: +(15-25)% Surpassing chance to Pierce a target
- Unique Death's Harp: saiu: +50% Surpassing chance to fire an additional Arrow / +(50-70)% to Critical Damage Bonus / +(30-40)% to Critical Damage Bonus / Bow Attacks fire 3 additional Arrows / +(250-330)% Surpassing chance to fire an additional Arrow; entrou: Bow Attacks have +50% Surpassing chance to fire an additional Projectile / Bow Attacks have +(250-330)% Surpassing chance to fire an additional Projectile / Projectile Attacks with this weapon advance Death's Chords
- Unique Trenchtimbre: saiu: —; entrou: 25% increased Melee Strike Range with this weapon
- Unique Shavronne's Satchel: saiu: Has (1-3) Charm Slot / Flasks gain 0.17 charges per Second; entrou: Has (1-2) Charm Slot / Flasks gain (0.25-0.33) charges per Second
- Unique Mageblood: saiu: Has (1-3) Charm Slot; entrou: Has (1-2) Charm Slot
- Árvore por fase (removidos · mudados · pontos a mais para religar, de total): a1 0 · 2 · 0 de 10; a2 0 · 2 · 0 de 10; a3 0 · 2 · 0 de 10; a4 0 · 3 · 0 de 28; a5 0 · 3 · 0 de 28; a6 0 · 6 · 4 de 40; a7 0 · 6 · 4 de 40; a8 0 · 10 · 19 de 68; a9 0 · 19 · 29 de 98; a10 0 · 19 · 29 de 98; a11 0 · 19 · 29 de 98; start 0 · 24 · 27 de 96; end 0 · 31 · 28 de 148; max 1 · 24 · 27 de 166; uber 1 · 24 · 27 de 166
- Notáveis e keystones removidos: Unstable Bond
- Notáveis e keystones mudados: Blinding Strike, Building Toxins, Clean Shot, Combat Alchemy, Hale Traveller, Honed Instincts, Leeching Toxins, Lingering Horror, Seeing Stars, Spaghettification, Spellblade, Staunching, Stupefy, Sustainable Practices, The Soul Meridian
- Sem conferência: Bind Spectre

## smith (escrito para o 0.5.5)

- **Não existe mais:** Rapid Attacks III (support; fases t10, t15, max)
- **Não existe mais:** Stun III (support; fases max)
- **Não dá mais para obter:** Fire Penetration II (support; fases int, maps, t10, t15)
- **Não dá mais para obter:** Armour Break III (support; fases t10, t15, max)
- Shield Wall: `attackTime` 1250 → 1000
- Rapid Attacks II: `Rapid Attacks II: attack_speed_+%` 25 → 20
- Sunder: `Shockwave: sunder_armor_break_extra_magnitude` 20 → 25; `Wave: sunder_armor_break_extra_magnitude` 20 → 25
- Rage III: `Rage III: support_rage_attack_speed_+%_while_not_at_maximum_rage` 15 → 10
- Supercritical: `Supercritical: base_critical_strike_multiplier_+` 100 → 75
- Ignite III: `Ignite III: faster_burn_%` 15 → 30; `Ignite III: support_ignition_chance_to_ignite_+%_final` 200 → 50
- Styrn's Mountain: `Styrn's Mountain: support_knights_legacy_heavy_stun_threshold_+%_final_while_performing_action` 50 → 25
- Só o texto da descrição mudou: Rage I, Boneshatter, Impact Shockwave, Fire Attunement, Brink I, Stun I, Armour Demolisher I, Magnified Area I, Raging Cry, Tireless, Close Combat I, Enduring Impact I, Charge Profusion I, Prolonged Duration I, Elemental Armament I, Fire Exposure, Enraged Warcry I, Lifetap, Stun II, Elemental Armament II, Armour Demolisher II, Deadly Resolve, Rage II, Prolonged Duration II, Enraged Warcry II, Ahn's Citadel, Scouring Flame, Mobility, Charge Profusion II, Eternal Flame II, Magnified Area II, Efficiency II, Fire Mastery, Enduring Impact II, Close Combat II, Physical Mastery
- Unique Nebuloch: nível 33 → 57; base Brigand Mace → Execratus Hammer; saiu: Attacks consume an Endurance Charge to Critically Hit; entrou: Gain 1 Reckoning when Hit by an Enemy / (40-75)% increased Critical Hit Chance / Damaging Attacks which do not already consume Endurance Charges consume an Endurance Charges if able to Gain 150% of damage as Chaos damage
- Unique Guiding Palm of the Heart: saiu: —; entrou: 50% reduced Spirit
- Unique Sacred Flame: saiu: —; entrou: 50% reduced Spirit
- Árvore por fase (removidos · mudados · pontos a mais para religar, de total): a1 0 · 0 · 0 de 18; a2 0 · 0 · 6 de 40; a3 0 · 0 · 16 de 55; a4 3 · 0 · 15 de 79; int 3 · 3 · 21 de 98; maps 3 · 6 · 29 de 112; t10 3 · 11 · 29 de 142; t15 3 · 11 · 29 de 142; max 4 · 16 · 30 de 154; uber 4 · 16 · 30 de 154
- Notáveis e keystones removidos: Momentum
- Notáveis e keystones mudados: Barbaric Strength, Endurance, Engineered Blaze, In Your Face, Overwhelming Strike, Sand in the Eyes, Sundering
- Cita os Interludes 3 vezes; o 1.0 trocou os Interludes pelos Atos 5 e 6

## martial (escrito para o 0.5.5)

- **Não existe mais:** Nova Projectiles I (support; fases swap, maps, endgame, max)
- **Não existe mais:** Stun III (support; fases swap, maps, endgame, max)
- **Não existe mais:** Rapid Attacks III (support; fases endgame, max)
- **Não existe mais:** Blind II (support; fases endgame, max)
- **Não dá mais para obter:** Branching Fissures I (support; fases a3, a4)
- **Não dá mais para obter:** Pinpoint Critical (support; fases maps)
- Glacial Cascade: `attackSpeedMultiplier` -25 → -20
- Ice Bite I: `Ice Bite I: support_ice_bite_base_buff_duration` 5000 → 6000
- Frost Bomb: `Frost Bomb: active_skill_all_elemental_exposure_magnitude` 20 → 30
- Wave of Frost: dano +16%; `Wave of Frost: active_skill_chill_effect_+%_final` 585 → 535; `Wave of Frost: active_skill_hit_damage_freeze_multiplier_+%_final` 585 → 535
- Potent Exposure: `Potent Exposure: exposure_effect_+%` 20 → 30
- Elemental Weakness: `Elemental Weakness: base_skill_effect_duration` 7400 → 9000
- Hollow Focus: `Shockwave: bell_shockwave_cooldown_ms` 100 → 300
- Cooldown Recovery II: `Cooldown Recovery II: support_cooldown_reduction_cooldown_recovery_+%` 30 → 40
- Oil Barrage: `Base: skill_base_oil_exposure_-_to_total_elemental_resistance` 20 → 30; `Empowered: skill_base_oil_exposure_-_to_total_elemental_resistance` 20 → 30; `Oil Ground: skill_base_oil_exposure_-_to_total_elemental_resistance` 20 → 30
- Ricochet II: `Ricochet II: projectile_chance_to_chain_1_extra_time_from_terrain_%` 50 → 100
- Rage III: `Rage III: support_rage_attack_speed_+%_while_not_at_maximum_rage` 15 → 10
- Heightened Charges: `Heightened Charges: chance_%_to_double_effect_of_removing_charges` 20 → 25
- Charge Regulation: `Charge Regulation: charge_mastery_skill_speed_+%_with_frenzy_charges` 25 → 19
- Repulsion: `Repulsion: base_skill_effect_duration` 7400 → 9000; `Ward` 116 → 32
- Lightning Warp: `Lightning Warp: base_skill_effect_duration` 4000 → 6000
- Só o texto da descrição mudou: Concentrated Area, Rage I, Elemental Armament II, Innervate, Deep Freeze, Magnified Area I, Elemental Armament I, Ice Bite II, Herald of Thunder, Rage II, Elemental Focus, Magnified Area II, Salvo, Fork, Blazing Critical, Thrill of the Kill II, Charge Profusion II, Prolonged Duration II, Overabundance II, Mark of Siphoning II, Mobility, Efficiency II, Wind Dancer, Enduring Impact II, Living Lightning II, Culmination II, Ailith's Chimes, Energy Retention, Fluke, Perpetual Charge, Hulking Minions, Romira's Requital, Soul Drain, Mark for Death II, Amanamu's Tithe, Rakiata's Flow, Uhtred's Exodus
- Unique Foxshade: saiu: +(50-70) to Evasion Rating / 10% increased Movement Speed when on Full Life; entrou: +(80-120) to Evasion Rating / 20% increased Movement Speed when on Full Life
- Unique Surefooted Sigil: saiu: +(5-15) to Dexterity; entrou: Skills which leap into the air grant Agility when you land
- Unique Matsya: saiu: —; entrou: Freeze you inflict can be Consumed +1 times before being removed
- Unique Idle Hands: saiu: (40-60)% increased Evasion Rating / +(60-100) to Accuracy Rating / +(5-10) to Intelligence / 25% increased Attack Speed while on Full Mana; entrou: Grants Skill: Level (1-20) Idle Hands / +(30-50) to Evasion Rating / +(30-50) to maximum Energy Shield / +(15-25) to Intelligence / 12% increased Skill Speed while on Full Mana
- **Unique que não existe mais:** The Dancing Mirage
- Unique Atsak's Sight: saiu: Critical Hits Poison the enemy; entrou: Ambushing Hits inflict Poison
- Unique Forgotten Warden: saiu: (200-300)% increased Evasion and Energy Shield; entrou: (150-200)% increased Evasion and Energy Shield
- Unique Myris Uxor: nível 56 → 57; saiu: 100% increased Culling Strike Threshold; entrou: You have Executioner
- Unique Alpha's Howl: nível 65 → 61; base Armoured Cap → Plumed Cap; saiu: +100 to Spirit; entrou: Grants Skill: Level (1-20) Werewolf Pack / +60 to Spirit / Packleader
- Unique Ingenuity: saiu: Has (1-3) Charm Slot; entrou: Has (1-2) Charm Slot
- Unique Headhunter: saiu: Has (1-3) Charm Slot / +(20-40) to Strength / +(20-40) to Dexterity; entrou: Has (1-2) Charm Slot / +(10-20) to Strength / +(10-20) to Dexterity
- Árvore por fase (removidos · mudados · pontos a mais para religar, de total): a1 0 · 3 · 12 de 17; a2 0 · 6 · 11 de 37; a3 0 · 7 · 11 de 52; a4 0 · 7 · 11 de 77; swap 7 · 25 · 29 de 148; maps 7 · 25 · 29 de 149; endgame 7 · 25 · 29 de 152; max 7 · 27 · 35 de 156; uber 7 · 27 · 35 de 156
- Notáveis e keystones removidos: Heartbreaking, Heartstopping, Struck Through
- Notáveis e keystones mudados: Acceleration, Blinding Strike, Concussive Attack, Deadly Force (agora Silent Steps), Dizzying Hits, Dizzying Sweep, Falcon Dive (agora Thrill of the Hunt), Flow Like Water, For the Jugular (agora Oath of the Brotherhood), Moment of Truth, Overflowing Power, Stand and Deliver, Stimulants, Stupefy, Throatseeker, True Strike (agora Finish the Job)
- Cita os Interludes 1 vezes; o 1.0 trocou os Interludes pelos Atos 5 e 6
- Sem conferência: Heart of the Well

## shaman (escrito para o 0.5.5)

- **Não existe mais:** Nova Projectiles I (support; fases a2, a3, a4, maps, endgame, max)
- **Não existe mais:** Remnant Potency I (support; fases a3, a4, maps, endgame, max)
- **Não existe mais:** Lightning Penetration (support; fases maps, endgame, max)
- **Não existe mais:** Cold Penetration (support; fases maps, endgame)
- Spark: `Base: spark_min_time_between_target_clearing_ms` 660 → 1000; `Cold-Infused: spark_min_time_between_target_clearing_ms` 660 → 1000
- Frost Bomb: `Frost Bomb: active_skill_all_elemental_exposure_magnitude` 20 → 30
- Orb of Storms: tier 3 → 5
- Potent Exposure: `Potent Exposure: exposure_effect_+%` 20 → 30
- Harmonic Remnants II: `Harmonic Remnants II: remnant_pickup_range_+%` 35 → 60
- Arctic Armour: `Arctic Armour: active_skill_chill_effect_+%_final` 100 → 300; `Arctic Armour: active_skill_hit_damage_freeze_multiplier_+%_final` 100 → 200
- Cooldown Recovery II: `Cooldown Recovery II: support_cooldown_reduction_cooldown_recovery_+%` 30 → 40
- Só o texto da descrição mudou: Chain I, Shock, Lightning Exposure, Concentrated Area, Cold Exposure, Cold Mastery, Zenith I, Considered Casting, Knockback, Zenith II, Efficiency II, Energy Retention, Lightning Mastery, Execute III, Mysticism II, Remnants of Kalguur
- Unique Stone of Lazhwar: saiu: +(15-25)% to Block Chance while holding a Focus; entrou: (20-30)% increased Mana Cost Efficiency / +5% to Block chance per 10% of maximum Mana you have / Lose 10% of your maximum Mana when you Block
- Unique Doedre's Tenure: saiu: (15-25)% reduced Cast Speed; entrou: Spells have +0.1 seconds to Total Cast Time
- Unique The Eternal Spark: saiu: 40% increased Mana Regeneration Rate while stationary; entrou: 100% more Mana Recovery from Flasks
- Unique The Everlasting Gaze: saiu: —; entrou: Grants Skill: Level (1-20) Blessing of Lunaris / (4-6) Life Regeneration per second / Zealot's Oath
- Unique Uhtred's Chalice: saiu: (50-60)% reduced Charges; entrou: (50-60)% reduced maximum Charges
- Unique Sire of Shards: saiu: (80-120)% increased Spell Damage; entrou: (50-60)% more Spell Damage
- Unique Olroth's Resolve: saiu: Regenerate (2.5-5)% of maximum Runic Ward per second during Effect / Gain Guard equal to Current Runic Ward for 10 seconds when Effect ends; entrou: Lose 50% of current Runic Ward when Effect ends to gain / 200% of that amount as Guard for 10 seconds
- Unique Cloak of Defiance: nível 65 → 61; saiu: —; entrou: Offering Skills have (20-30)% increased Buff effect
- Unique Indigon: nível 65 → 61
- Unique Rathpith Globe: saiu: Non-Channelling Spells have 3% increased Critical Hit Chance per 100 maximum Life / Non-Channelling Spells deal 6% increased Damage per 100 maximum Life; entrou: Non-Channelling Skills have 1% increased Spell Critical Hit Chance per 100 maximum Life / Non-Channelling Skills deal 7% increased Spell Damage per 100 maximum Life
- Unique Taryn's Shiver: saiu: (80-120)% increased Spell Damage; entrou: (53-59)% more Spell Damage
- Unique Runeseeker's Call: saiu: 200% increased effect of Socketed Runes; entrou: 100% increased effect of Socketed Runes
- Unique Mageblood: saiu: Has (1-3) Charm Slot; entrou: Has (1-2) Charm Slot
- Árvore por fase (removidos · mudados · pontos a mais para religar, de total): a1 0 · 4 · 0 de 26; a2 0 · 5 · 0 de 43; a3 0 · 5 · 12 de 59; a4 0 · 5 · 12 de 81; maps 0 · 9 · 18 de 104; endgame 0 · 7 · 66 de 127; max 0 · 7 · 66 de 131; uber 0 · 7 · 66 de 131
- Notáveis e keystones mudados: Abasement, Cruel Fate, Pain Attunement, Relentless Vindicator, Rhythm of Ice, Shimmering Mirage
- Cita os Interludes 1 vezes; o 1.0 trocou os Interludes pelos Atos 5 e 6

## legionnaire (escrito para o 0.5.5)

- **Não existe mais:** Nova Projectiles I (support; fases a2, a3, a4, maps, endgame, max)
- Falling Thunder: `Projectile: active_skill_projectile_speed_+%_variation_final` 50 → 60
- Heightened Charges: `Heightened Charges: chance_%_to_double_effect_of_removing_charges` 20 → 25
- Rapid Attacks II: `Rapid Attacks II: attack_speed_+%` 25 → 20
- Charge Regulation: `Charge Regulation: charge_mastery_skill_speed_+%_with_frenzy_charges` 25 → 19
- Elemental Weakness: `Elemental Weakness: base_skill_effect_duration` 7400 → 9000
- Só o texto da descrição mudou: Elemental Armament I, Perpetual Charge, Elemental Armament II, Herald of Thunder, Shock, Wind Dancer, Life Leech II, Rakiata's Flow, Innervate, Blazing Critical, Thrill of the Kill II, Ice Bite II, Elemental Focus, Lightning Mastery, Life Leech III, Magnified Area II, Freeze
- Unique Redflare Conduit: saiu: —; entrou: (80-100)% increased Evasion and Energy Shield / +3 to Maximum Power Charges
- Unique Powertread: saiu: 12% increased Critical Damage Bonus per Power Charge; entrou: Grants Skill: Level (1-20) Power Leylines / 20% chance when you spawn a Remnant for it to / be a Power Charge Remnant instead
- Unique Darkness Enthroned: saiu: Has (1-3) Charm Slot / Flasks gain 0.17 charges per Second; entrou: Has (1-2) Charm Slot / Flasks gain (0.25-0.33) charges per Second
- Unique Sacred Flame: saiu: —; entrou: 50% reduced Spirit
- Árvore por fase (removidos · mudados · pontos a mais para religar, de total): a1 0 · 2 · 0 de 17; a2 4 · 7 · 1 de 37; a3 4 · 7 · 12 de 55; a4 4 · 7 · 39 de 77; maps 5 · 10 · 42 de 102; endgame 15 · 28 · 38 de 119; max 15 · 29 · 46 de 131; uber 15 · 29 · 46 de 131
- Notáveis e keystones removidos: Careful Assassin, Critical Exploit, Heartbreaking, Heartstopping, Struck Through
- Notáveis e keystones mudados: Acceleration, Crashing Wave, Cruel Methods, Deadly Force (agora Silent Steps), Finishing Blows (agora Press the Advantage), Flow Like Water, For the Jugular (agora Oath of the Brotherhood), Martial Artistry, Moment of Truth, Overflowing Power, Overwhelm, Stand and Deliver, Tainted Strike, The Power Within, Throatseeker, True Strike (agora Finish the Job)
- Cita os Interludes 1 vezes; o 1.0 trocou os Interludes pelos Atos 5 e 6
- Sem conferência: Grip of Kulemak

## whirling (escrito para o 0.5.5)

- **Não existe mais:** Rapid Attacks III (support; fases maps, endgame, max)
- **Não existe mais:** Blind II (support; fases endgame)
- Rapid Attacks II: `Rapid Attacks II: attack_speed_+%` 25 → 20
- Rage III: `Rage III: support_rage_attack_speed_+%_while_not_at_maximum_rage` 15 → 10
- Expanse: `Expanse: base_skill_area_of_effect_+%` 50 → 100
- Cooldown Recovery II: `Cooldown Recovery II: support_cooldown_reduction_cooldown_recovery_+%` 30 → 40
- Arctic Armour: `Arctic Armour: active_skill_chill_effect_+%_final` 100 → 300; `Arctic Armour: active_skill_hit_damage_freeze_multiplier_+%_final` 100 → 200
- Vorana's Siege: `Vorana's Siege: support_voranas_siege_hit_damage_+%_final_vs_isolated_enemies` 20 → 25
- Temporal Chains: `Temporal Chains: base_skill_effect_duration` 7400 → 9000
- Só o texto da descrição mudou: Close Combat I, Elemental Armament I, Frozen Spite, Concentrated Area, Magnified Area II, Biting Frost II, Knockback, Elemental Armament II, Pierce III, Deliberation, Close Combat II, Elemental Focus, Mark for Death II, Mark of Siphoning II, Prolonged Duration II, Emergency Reload, Morrigan's Insight, Ahn's Citadel, Cold Mastery, Slow Potency, Freeze, Multishot II, Minion Mastery, Raging Cry, Enraged Warcry II, Rigwald's Ferocity, Rakiata's Flow, Ritualistic Curse, Uhtred's Augury, Armour Demolisher I
- Unique Rampart Raptor: nível 1 → 5
- Unique Meginord's Girdle: nível 1 → 40; saiu: (20-30)% increased Life Recovery from Flasks / Has (1-3) Charm Slot / +(10-15)% to Cold Resistance; entrou: (30-40)% increased Life Recovery from Flasks / Has (1-2) Charm Slot / +(30-45)% to Cold Resistance / Gain (5-30) Rage when any Life Flask effect ends if you have at least 200 Strength / Skills which require Glory generate 10 Glory every / second if you have used a Life Flask Recently
- Unique Headhunter: saiu: Has (1-3) Charm Slot / +(20-40) to Strength / +(20-40) to Dexterity; entrou: Has (1-2) Charm Slot / +(10-20) to Strength / +(10-20) to Dexterity
- Unique Mageblood: saiu: Has (1-3) Charm Slot; entrou: Has (1-2) Charm Slot
- Árvore por fase (removidos · mudados · pontos a mais para religar, de total): a1 0 · 0 · 0 de 17; a2 0 · 3 · 9 de 41; a3 0 · 10 · 10 de 63; a4 0 · 13 · 16 de 89; maps 0 · 18 · 15 de 108; endgame 2 · 10 · 40 de 142; max 2 · 11 · 40 de 149; uber 2 · 11 · 40 de 149
- Notáveis e keystones removidos: Dance with Death
- Notáveis e keystones mudados: Acceleration, Clean Shot, Combat Alchemy, Crystal Elixir, Engineered Blaze, Honed Instincts, Overwhelm, Pressure Points (agora Hoarfrost), Rapid Reload, Sand in the Eyes, Stimulants
- Cita os Interludes 1 vezes; o 1.0 trocou os Interludes pelos Atos 5 e 6

## twister (escrito para o 0.5.5)

- **Não existe mais:** Projectile Acceleration I (support; fases a3, a4)
- **Não existe mais:** Projectile Acceleration II (support; fases a5, a6, a7, maps)
- **Não existe mais:** Projectile Acceleration III (support; fases endgame, max)
- Frost Bomb: `Frost Bomb: active_skill_all_elemental_exposure_magnitude` 20 → 30
- Twister: dano -26%; `Twister: twister_hit_interval_ms` 660 → 1000
- Ice-Tipped Arrows: tier 5 → 9
- Heightened Charges: `Heightened Charges: chance_%_to_double_effect_of_removing_charges` 20 → 25
- Thunderous Leap: `Thunderous Leap: attack_maximum_action_distance_+` 60 → 50
- Rapid Attacks II: `Rapid Attacks II: attack_speed_+%` 25 → 20
- Cooldown Recovery II: `Cooldown Recovery II: support_cooldown_reduction_cooldown_recovery_+%` 30 → 40
- Só o texto da descrição mudou: Rage I, Retreat I, Prolonged Duration I, Frost Nexus, Perpetual Charge, Salvo, Mark for Death II, Charge Profusion I, Magnified Area I, Verglas, Cold Mastery, Fire Mastery
- Unique Enfolding Dawn: saiu: +(5-15)% to all Elemental Resistances; entrou: +(10-20)% to all Elemental Resistances
- Unique Meginord's Girdle: nível 1 → 40; saiu: (20-30)% increased Life Recovery from Flasks / Has (1-3) Charm Slot / +(10-15)% to Cold Resistance; entrou: (30-40)% increased Life Recovery from Flasks / Has (1-2) Charm Slot / +(30-45)% to Cold Resistance / Gain (5-30) Rage when any Life Flask effect ends if you have at least 200 Strength / Skills which require Glory generate 10 Glory every / second if you have used a Life Flask Recently
- Unique Cat O' Nine Tails: saiu: Has (1-3) Charm Slot; entrou: Has (1-2) Charm Slot
- Unique The Taming: saiu: Wind Skills which can be boosted by Elemental Ground Surfaces can be boosted by multiple Elemental Ground Surfaces / Wind Skills which can be boosted by Elemental Ground Surfaces count / as being boosted by Ignited, Shocked, and Chilled Ground; entrou: Wind Skills which can be boosted by Elemental Ground Surfaces have: / (25-50)% chance to count as being boosted by Ignited Ground, / (25-50)% chance to count as being boosted by Shocked Ground, / (25-50)% chance to count as being boosted by Chilled Ground
- Unique Sacred Flame: saiu: —; entrou: 50% reduced Spirit
- Unique Tangletongue: saiu: +(5-8)% to Critical Hit Chance; entrou: Final Strikes can be performed twice in succession / +(4-6)% to Critical Hit Chance
- Unique The Ordained: saiu: (150-250)% increased Physical Damage / +(5-8)% to Critical Hit Chance; entrou: (100-150)% increased Physical Damage / +(3-7)% to Critical Hit Chance
- Unique Headhunter: saiu: Has (1-3) Charm Slot / +(20-40) to Strength / +(20-40) to Dexterity; entrou: Has (1-2) Charm Slot / +(10-20) to Strength / +(10-20) to Dexterity
- Árvore por fase (removidos · mudados · pontos a mais para religar, de total): a1 0 · 0 · 6 de 17; a2 0 · 0 · 6 de 17; a3 0 · 0 · 12 de 34; a4 0 · 0 · 12 de 37; a5 3 · 4 · 8 de 53; a6 3 · 4 · 8 de 55; a7 7 · 7 · 9 de 77; maps 7 · 7 · 26 de 104; endgame 10 · 26 · 43 de 167; max 10 · 26 · 43 de 167; uber 10 · 26 · 43 de 167
- Notáveis e keystones removidos: Dance with Death, Heartbreaking, Heartstopping, Instability, Struck Through
- Notáveis e keystones mudados: Acceleration, Dizzying Hits, Fervour, Flow Like Water, For the Jugular (agora Oath of the Brotherhood), Frenetic, Sand in the Eyes, Seeing Stars, Spellblade, Stimulants, Stupefy, True Strike (agora Finish the Job), Wellspring

## hyperspeed (escrito para o 0.5.5)

- **Não existe mais:** Upheaval I (support; fases a2)
- **Não existe mais:** Blind II (support; fases endgame, max)
- **Não existe mais:** Lightning Penetration (support; fases endgame)
- **Não existe mais:** Thrill of the Kill (support; fases endgame)
- **Não existe mais:** Rapid Attacks III (support; fases endgame, max)
- **Não dá mais para obter:** Branching Fissures I (support; fases a3, a4, maps)
- **Não dá mais para obter:** Branching Fissures II (support; fases wave)
- **Não dá mais para obter:** Pinpoint Critical (support; fases endgame, max)
- **Não dá mais para obter:** Blindside (support; fases endgame)
- Twister: dano -26%; `Twister: twister_hit_interval_ms` 660 → 1000
- Frost Bomb: `Frost Bomb: active_skill_all_elemental_exposure_magnitude` 20 → 30
- Elemental Weakness: `Elemental Weakness: base_skill_effect_duration` 7400 → 9000
- Heightened Curse: tier 1 → 5
- Rage III: `Rage III: support_rage_attack_speed_+%_while_not_at_maximum_rage` 15 → 10
- Rapid Attacks II: `Rapid Attacks II: attack_speed_+%` 25 → 20
- Hollow Focus: `Shockwave: bell_shockwave_cooldown_ms` 100 → 300
- Cooldown Recovery II: `Cooldown Recovery II: support_cooldown_reduction_cooldown_recovery_+%` 30 → 40
- Falling Thunder: `Projectile: active_skill_projectile_speed_+%_variation_final` 50 → 60
- Volt: `Volt: support_static_charge_charge_gain_per_metre` 2 → 4; `Volt: support_static_charge_maximum_charge` 30 → 40
- Só o texto da descrição mudou: Rage I, Retreat I, Prolonged Duration I, Magnified Area I, Lightning Attunement, Elemental Armament I, Overabundance I, Close Combat I, Herald of Thunder, Longshot I, Electrocute, Shock, Innervate, Elemental Armament II, Magnified Area II, Charge Profusion I, Deliberation, Ancestral Call II, Mana Leech, Concentrated Area, Heft, Wind Dancer, Maim, Compressed Duration I, Oisin's Oath, Living Lightning II, Culmination II, Ailith's Chimes, Close Combat II, Culling Strike II, Prolonged Duration II, Embitter, Blazing Critical, Elemental Focus, Charge Profusion II, Efficiency II, Rigwald's Ferocity, Execute II, Multishot II, Retreat II, Thrill of the Kill II, Rakiata's Flow, Garukhan's Resolve
- Unique Shavronne's Satchel: saiu: Has (1-3) Charm Slot / Flasks gain 0.17 charges per Second; entrou: Has (1-2) Charm Slot / Flasks gain (0.25-0.33) charges per Second
- Unique Ngamahu's Chosen: saiu: (30-40)% increased Charges; entrou: (30-40)% increased maximum Charges
- Unique Mageblood: saiu: Has (1-3) Charm Slot; entrou: Has (1-2) Charm Slot
- Árvore por fase (removidos · mudados · pontos a mais para religar, de total): a1 0 · 4 · 0 de 17; a2 0 · 5 · 0 de 37; a3 0 · 11 · 8 de 55; a4 0 · 13 · 22 de 77; maps 0 · 19 · 22 de 95; wave 13 · 24 · 23 de 113; endgame 13 · 34 · 25 de 142; max 12 · 35 · 25 de 143; uber 12 · 35 · 25 de 143
- Notáveis e keystones removidos: Careful Assassin, Critical Exploit, Heartbreaking, Heartstopping, Struck Through
- Notáveis e keystones mudados: Blinding Strike, Concussive Attack, Crashing Wave, Deadly Force (agora Silent Steps), Dizzying Hits, Dizzying Sweep, Exposed to the Storm, Flow Like Water, For the Jugular (agora Oath of the Brotherhood), Imbibed Power, Martial Artistry, Moment of Truth, Overflowing Power, Serrated Edges (agora Infused Edge), Sharp Sight (agora Honed Blade), Stupefy, Throatseeker, True Strike (agora Finish the Job)
- Cita os Interludes 1 vezes; o 1.0 trocou os Interludes pelos Atos 5 e 6
- Sem conferência: Heart of the Well
