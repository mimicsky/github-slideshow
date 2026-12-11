# Named special teams (player-set, session 8). Rolled by roll_enemy.py on 2d20 of 31+.
# type: which enemy pool they use. god: cultists only. favoured: their usual guns.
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
]
