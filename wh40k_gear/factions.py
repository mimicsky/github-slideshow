# Named special teams (player-set, session 8). Rolled by roll_enemy.py on 2d20 of 31+.
# type: which enemy pool they use. god: cultists only. favoured: their usual guns. melee: the share of grunts who roll melee (else 50/50).
F = [
 # Cultists (by god)
 # Half and half (the player, day 48): a soldier-cult. "gear" names the other league: HALF the group rolls as it (gear, stats, guns),
 # half as the team's own league; all of them PLAY as the team's league.
 {"name":"The Moebian 6th","type":"cultist","god":"nurgle","gear":"traitor_elite","favoured":["Lasgun, Kantrael M36 (rusted)","Infantry autogun, 'Columnus' pattern","Braced autogun, 'Graia' pattern","Flamer, Ryza pattern (stolen)"],
  # Team units (the player, day 47): a member who rolls grunt rolls a d6; 1-2 makes them one of these instead.
  "units":[["Tox flamer: gas tanks of rot + autopistol (cultists.md, Tox flamers)","C"],
           ["Pox hound (creature): a rotted hound in this man's place, 2 states (cultists.md, Pox hounds)","C"],
           ["Poxburster (creature): a bloated walker loosed in the line (cultists.md, Poxbursters)","U"]]},
 {"name":"The Volscani Cataphracts","type":"cultist","gear":"traitor_elite","god":"undivided","favoured":["Hellgun, Ryza pattern (stolen)","Combat shotgun, semi-auto","Lasgun, Lucius No.98"]},
 {"name":"The Blood Pact","type":"cultist","gear":"traitor_elite","god":"khorne","favoured":["Lasgun, Kantrael M36","Autogun, Agripinaa","Combat shotgun, pump"]},
 {"name":"The Sons of Sek","type":"cultist","gear":"traitor_elite","god":"khorne","favoured":["Autogun, Agripinaa","Lasgun, Lucius No.98","Heavy belt stubber"]},
 {"name":"The Prospero Spireguard","type":"cultist","gear":"traitor_elite","god":"tzeentch","favoured":["Lasgun, Lucius No.98 (blue-lacquered)","Hellgun, Ryza pattern (stolen)","Plasma pistol, Ryza pattern"]},
 {"name":"The Adorned","type":"cultist","god":"slaanesh","favoured":["Needle rifle","Duelling laspistol, noble-house pattern","Las-scattergun 'shotlas'"]},
 {"name":"The Cohort of the Enraptured","type":"cultist","god":"slaanesh","favoured":["Las-scattergun 'shotlas'","Lascarbine, Accatran Mk IV","Hand flamer"]},
 # The nine Legion cults (the player, day 55, from the Nine Traitor Legions): human cultists who serve one Traitor Legion each.
 # "melee": the share of grunts who roll melee (a coin flip for everyone else).
 {"name":"The Eye-Sworn (Black Legion cult)","type":"cultist","god":"undivided","favoured":["Autogun, Agripinaa","Lasgun, Kantrael M36 (stolen)","Heavy belt stubber"],
  "units":[["Sworn veteran: stolen hellgun + chainsword (roles.md, Veteran)","U"],["Eye-bearer: the Eye banner on a pole + autopistol (roles.md, Icon bearer)","U"],["Oath-zealot: chain axe + stub revolver (roles.md, Zealot)","C"]]},
 {"name":"The Choir of Excess (Emperor's Children cult)","type":"cultist","god":"slaanesh","favoured":["Las-scattergun 'shotlas'","Needle rifle","Lascarbine, Accatran Mk IV"],
  "units":[["Screamer: howling horn rig + autopistol (cultists.md, Screamers)","C"],["Duellist: duelling sabre + laspistol (roles.md, Duelist)","C"],["Dose-giver: 3 combat drugs + laspistol (roles.md, Chem-doctor)","U"]]},
 {"name":"The Iron-Bound (Iron Warriors cult)","type":"cultist","god":"undivided","favoured":["Heavy belt stubber","Autogun, Agripinaa","Pump shotgun, 'Breach Mainstay' pattern"],
  "units":[["Siege-shield man: boarding shield + pump shotgun (roles.md, Shield trooper)","C"],["Sapper: 2 mines + breaching charge + autopistol (roles.md, Demolitions)","C"],["Mortar man: mortar with 6 rounds (two-man team) (roles.md, Mortar team)","U"]]},
 {"name":"The Night Kin (Night Lords cult)","type":"cultist","god":"undivided","favoured":["Stamped submachine gun, 'Munitorum Mk I' pattern","Autopistol","Crossbow, 'Hunter Windlass' pattern"],
  "units":[["Flayer: flensing knife + chain knife (roles.md, Blademaster)","C"],["Shadow: silenced stub pistol + combat knife (roles.md, Assassin)","U"],["Vox-wailer: vox-caster + autopistol (cultists.md, Vox-wailers)","U"]]},
 {"name":"The Butcher's Brood (World Eaters cult)","type":"cultist","god":"khorne","melee":0.75,"favoured":["Sawn-off shotgun","Autopistol","Stub revolver"],
  "units":[["Nailed one: chain axe + machete (cultists.md, Nailed ones)","C"],["Skull-taker: heavy axe (roles.md, Brute)","U"],["Berserker: chainsword + 3 doses of Frenzon (roles.md, Berserker)","C"]]},
 {"name":"The Gift-Bearers (Death Guard cult)","type":"cultist","god":"nurgle","favoured":["Autogun, Agripinaa","Hand flamer","Combat shotgun, pump"],
  "units":[["Censer-bearer: smoking censer flail + autopistol (cultists.md, Censer-bearers)","C"],["Plague-knife: rusted machete, wet with rot + stub revolver (cultists.md, Plague-knives)","C"],["Poxwalker pack (creature): d6 + 4 poxwalkers in this man's place (cultists.md, Poxwalkers)","U"]]},
 {"name":"The Scarab Occult (Thousand Sons cult)","type":"cultist","god":"tzeentch","favoured":["Lasgun, Lucius No.98 (stolen)","Lascarbine, Accatran Mk IV","Plasma pistol, Ryza pattern"],
  "units":[["Scarab adept: psyker's staff + knife (roles.md, Rogue psyker)","C"],["Seer: scrying glass + laspistol (roles.md, Spotter)","C"],["Dust-sworn: sealed plate + combat blade + lasgun (roles.md, Zealot)","U"]]},
 {"name":"The Dark Congregation (Word Bearers cult)","type":"cultist","god":"undivided","favoured":["Autogun, Agripinaa","Flamer, Ryza pattern (stolen)","Stub revolver"],
  "units":[["Preacher: vox-horn + spiked mace + laspistol (roles.md, Zealot)","C"],["Bomb zealot: vest of mining charges + a dead-man's grip (roles.md, Bomb zealot)","U"],["POSSESSED: a man with a daemon in them, claws and teeth (cultists.md, The Possessed; one a fight, a second one is a Preacher)","R"]]},
 {"name":"The Hydra Cells (Alpha Legion cult)","type":"cultist","god":"undivided","favoured":["Lasgun, Kantrael M36 (stolen)","Autopistol","Semi-auto carbine, 'Solid Stripper' pattern"],
  "units":[["Sleeper: hidden autopistol + combat knife, dressed as a local (cultists.md, The Hydra Cells)","C"],["Saboteur: demo charge + detonator + autopistol (roles.md, Demolitions)","U"],["Infiltrator: silenced stub pistol + mono-knife (roles.md, Infiltrator)","U"]]},
 # Traitor soldiers
 {"name":"The Vraksian Renegade Militia","type":"traitor","favoured":["Lasgun, Kantrael M36","Autogun, Agripinaa","Heavy belt stubber"]},
 {"name":"The Renegade 14th Volpone 'Bluebloods'","type":"traitor","favoured":["Lasgun, Accatran Mk XIV","Hellgun, Ryza pattern","Long-las, Mezoa"]},
 {"name":"The Urdeshi Deserter Storm Troops","type":"traitor","favoured":["Hellgun, Accatran (compact)","Lasgun, 'Kasr Duet' twin-focus pattern","Combat shotgun, semi-auto"]},
 # Pirates
 {"name":"Renegade Privateers","type":"pirate","favoured":["Combat shotgun, semi-auto","Auto-revolver, 'Hammerfall' pattern, long barrel","Lascarbine, Accatran Mk IV"]},
 {"name":"The Kanak Skull Takers (renegade)","type":"pirate","favoured":["Autogun, Agripinaa","Combat shotgun, pump","Scrap autogun with drum"]},
 {"name":"The Savlar Chem-Dog deserters","type":"pirate","favoured":["Lasgun, Kantrael M36 (stolen, patched)","Autogun, Agripinaa","Sawn-off shotgun"]},
 {"name":"Red Corsair reavers","type":"pirate","favoured":["Boltgun, Godwyn pattern (stolen)","Combat shotgun, semi-auto","Hellgun, Ryza pattern"]},
 # Raiders
 {"name":"Renegade Void-Raiders","type":"raider","favoured":["Lascarbine, Accatran Mk IV","Combat shotgun, semi-auto","Heavy laspistol"]},
 {"name":"Crangor's Buccaneers","type":"raider","favoured":["Auto-revolver, 'Hammerfall' pattern, stub barrel","Ripper gun / drum-fed shotgun","Hand cannon, 'Magnum Six' pattern"]},
 {"name":"The Fallen Maelstrom Wardens","type":"raider","favoured":["Hellgun, Ryza pattern","Boltgun, Godwyn pattern (stolen)","Vigilante autogun, 'Solid Warden' pattern"]},
 # The Bounty Hunters (the player, day 53-54): a raider special team like the 6th, a small crew (d3) after one mark;
 # +10 STR/DEX (not +5), Clean guns, the bounty kit each, one plan d6 for the crew (bestiary raiders.md).
 {"name":"The Bounty Hunters","type":"raider","crew":True,"favoured":["Headhunter autogun, Agripaa pattern","Combat shotgun, semi-auto","Hunting rifle, 'Solid Stag' pattern, with a scope","Heavy laspistol","Lascarbine"],"units":[["Hunter: Headhunter autogun + needle pistol (paralytic darts)","U"],["Hunter: combat shotgun, semi-auto + shock maul","U"],["Hunter: two heavy laspistols + mono-knife","U"],["Hunter: scoped autogun + needle pistol (paralytic darts)","U"]]},
 {"name":"Chaos Cultist Scavengers","type":"raider","favoured":["Scrap autogun with drum","Hive-gang 'scattergun'","Ganger's chain-fed autopistol"]},
 # Traitor elites: fallen companies of famous regiments
 {"name":"The Lost 88th Cadian (fallen company)","type":"traitor_elite","favoured":["Lasgun, Kantrael M36","Hellgun, Ryza pattern","Plasma gun, Mars pattern"]},
 {"name":"The Unburied, Death Korps of Krieg (fallen company)","type":"traitor_elite","favoured":["Lasgun, Lucius No.98","Hot-shot volley gun","Heavy flamer"]},
 {"name":"The Sand-Ghosts, Tallarn (fallen company)","type":"traitor_elite","favoured":["Long-las, Mezoa","Lascarbine, Accatran Mk IV","Meltagun"]},
 {"name":"The Disowned, Vostroyan Firstborn (fallen company)","type":"traitor_elite","richer":1,"favoured":["Lasgun, Kantrael M36 (heirloom)","Boltgun, Godwyn pattern","Hellgun, Ryza pattern"]},
 {"name":"The Green Hell deserters, Catachan (fallen company)","type":"traitor_elite","favoured":["Lasgun, Kantrael M36","Flamer, Ryza pattern","Heavy belt stubber","Catachan shotgun"]},
 {"name":"The Broken Badge, renegade Arbites (fallen precinct)","type":"traitor_elite","favoured":["Arbites combat shotgun (shock shells)","Combat shotgun, semi-auto","Web pistol, Arbites pattern"]},
 # Tyranids (the player, day 55): no named teams; this row is only for the sector threat roll. Bestiary tyranids.md.
 {"name":"A Tyranid splinter fleet","type":"tyranid","favoured":[]},
 # The T'au (day 55): these rows are only for the sector threat roll. Bestiary tau.md.
 {"name":"A T'au sept's cadre","type":"tau","favoured":[]},
 {"name":"The Farsight Enclaves (T'au rebels)","type":"tau","favoured":[]},
 {"name":"A Kroot kinband","type":"tau","favoured":[]},
 # The Necrons (day 55): these rows are only for the sector threat roll. Bestiary necrons.md, The dynasties.
 {"name":"The Sautekh Dynasty","type":"necron","favoured":[]},
 {"name":"The Nihilakh Dynasty","type":"necron","favoured":[]},
 {"name":"The Mephrit Dynasty","type":"necron","favoured":[]},
 {"name":"The Novokh Dynasty","type":"necron","favoured":[]},
 {"name":"The Nephrekh Dynasty","type":"necron","favoured":[]},
 {"name":"The Szarekhan Dynasty","type":"necron","favoured":[]},
 {"name":"A Necron dynasty with no name in the records","type":"necron","favoured":[]},
 {"name":"A Destroyer cult (Necrons gone mad)","type":"necron","favoured":[]},
 # The Eldar (day 55): these rows are only for the sector threat roll. Bestiary eldar.md, The craftworlds.
 {"name":"Craftworld Ulthwé (Eldar)","type":"eldar","favoured":[]},
 {"name":"Craftworld Saim-Hann (Eldar)","type":"eldar","favoured":[]},
 {"name":"Craftworld Biel-Tan (Eldar)","type":"eldar","favoured":[]},
 {"name":"Craftworld Iyanden (Eldar)","type":"eldar","favoured":[]},
 {"name":"Craftworld Alaitoc (Eldar)","type":"eldar","favoured":[]},
 {"name":"An Eldar craftworld nobody can name","type":"eldar","favoured":[]},
 {"name":"Eldar corsairs (pirates)","type":"eldar","favoured":[]},
 {"name":"A Harlequin masque (Eldar)","type":"eldar","favoured":[]},
 # Orks (the player, day 55): the clans. Bestiary orks.md.
 {"name":"The Goffs","type":"ork","melee":0.75,"favoured":["Ork hand cannon 'Slugga'","Ork autogun 'Shoota'"],
  "units":[["Skarboy: ork two-handed axe 'Big Choppa' (orks.md, The Goffs)","C"],["'Ard Boy: door-shield + ork cleaver 'Choppa' (orks.md, 'Ard Boy)","U"]]},
 {"name":"The Evil Sunz","type":"ork","favoured":["Ork autogun 'Twin Shoota'","Ork flamer 'Burna'","Ork hand cannon 'Slugga'"],
  "units":[["Warbiker: warbike with twin guns on the front + ork cleaver 'Choppa' (orks.md, The Evil Sunz)","U"],["Speed freek: ork autogun 'Twin Shoota' + ork knife 'Stabba', riding a trukk (orks.md, The Evil Sunz)","C"]]},
 {"name":"The Bad Moons","type":"ork","richer":1,"favoured":["Ork battle rifle 'Snazzgun'","Ork heavy stubber 'Heavy Shoota'","Ork autogun 'Kombi-shoota' (one rokkit under it)"],
  "units":[["Flash Git: ork battle rifle 'Snazzgun' + ork cleaver 'Choppa' (orks.md, The Bad Moons)","C"],["Ammo runt: a gretchin with a sack of belts, trailing a Flash Git (orks.md, Gretchin)","C"]]},
 {"name":"The Deathskulls","type":"ork","favoured":["Ork heavy stubber 'Heavy Shoota'","Ork autocannon 'Deffgun'","Lasgun, Kantrael M36 (looted)"],
  "units":[["Loota: ork autocannon 'Deffgun' (orks.md, The Deathskulls)","U"],["Scrap-picker: looted lasgun + spanner club (orks.md, The Deathskulls)","C"]]},
 {"name":"The Snakebites","type":"ork","melee":0.75,"favoured":["Ork hand cannon 'Slugga'","Ork throwing spear 'Stikka'","Ork autogun 'Shoota'"],
  "units":[["Squig rider: a war-squig under them + ork throwing spear 'Stikka' (orks.md, The Snakebites)","U"],["Beast Snagga: ork two-handed axe 'Big Choppa' + a trophy cloak (orks.md, The Snakebites)","C"]]},
 {"name":"The Blood Axes","type":"ork","favoured":["Ork autogun 'Shoota'","Lasgun, Lucius No.98 (looted)","Ork hand cannon 'Slugga'"],
  "units":[["Kommando: ork hand cannon 'Slugga' with a rag silencer + ork knife 'Stabba' (orks.md, Kommando)","C"],["Kaptin's Boy: ork autogun 'Shoota' + a stolen Guard helmet (orks.md, The Blood Axes)","C"]]},
 {"name":"The Freebooterz","type":"ork","favoured":["Ork hand cannon 'Slugga'","Ork autogun 'Twin Shoota'","Ork autogun 'Kombi-shoota' (one rokkit under it)"],
  "units":[["Boarding Boy: ork cleaver 'Choppa' + ork hand cannon 'Slugga' + grapple hook (orks.md, The Freebooterz)","C"],["Hired Flash Git: ork battle rifle 'Snazzgun' (orks.md, The Bad Moons)","U"]]},
]
