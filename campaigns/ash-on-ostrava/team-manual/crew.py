"""The team manual's profiles and kit boxes, one entry a person. Stats, health and last night's growth are NOT here:
build.py reads them off the campaign sheet and archive.md. NO HIDDEN FACTS: this goes on a page the player reads.
Gun: (name, base gun in the armory book, [(slot, part, what it does)], ammo, note). slot '' = done to the gun, takes no slot."""
AS_OF = "Day 60, about 2155"
WHERE = "The Bright Light, off Gallowmere at last. She jumps for the Rest at ten past ten tonight, four days."
HG, LP = "Hellgun, Cadian", "Laspistol, Kantrael"
LASER = "+1 on hip shots inside ~20 m, or +1 after a target swap inside ~30 m."
HAIR = "+1 on the first shot of a string."
CARA, HEAVY, HELM = "Carapace", "Heavy carapace", "Helm"
P = []
def add(id, name, full, rank, lines, sym, role, pron, age, joined, spec, train, now, bg, per, talk, traits, title="", guns=(), melee=(), armor=(), carry=(), builds=(), group="", star=""):
    P.append(dict(id=id, name=name, full=full, rank=rank, lines=lines, sym=sym, role=role, pron=pron, age=age, joined=joined, spec=spec, train=train, now=now, bg=bg, per=per, talk=talk,
                  traits=list(traits), title=title, guns=[list(g) for g in guns], melee=[list(m) for m in melee], armor=list(armor), carry=list(carry), builds=[list(b) for b in builds], group=group))

add("tamsin", "Tamsin", "Tamsin Rook", "Interrogator, Ordo Hereticus", 0, "I", "Commander", "he/him", "", "Founder",
    "Rifles and hellguns: +2. Level 13 champion. Crits on 19-20. One extra shot on every string, one extra swing on every chain. A reload costs only his short move. Trained in Perception, Athletics, Survival and Intimidation.", "Coaching and calling orders, then the range",
    "Lifted off Gallowmere just after eight. Swore Gavin in.",
    "Cadian, from the under decks of Kasr Holn. His ma and da worked day and night for a few Thrones, and debt men killed them for what they owed, with him there. He joined up and told himself he was going to be something: a corporal in the Cadian Shock Troops, and now an Interrogator of Lady Kesh's Ordo. An officer once told him he could make a change in the world, and he kept the words: \"Be something. Make an impact, stand for what's right, stand and become the Emperor's light.\"",
    "Leads the Light. Very unpredictable. Doesn't trust officers, and says so.", "",
    ["Night owl", "Brave", "Claustrophobic", "Handy"], "",
    guns=[("Vigil", HG, [("", "New coil", ""), ("", "Sling", "Draw a pistol and Vigil hangs on you.")], "30/30 in it, 2 spare packs", "His main gun. Takes the Kasr Holn knife as a bayonet."),
          ("Last Word", "Duelling laspistol, noble-house pattern", [("laser", "Laser sight", LASER), ("trigger", "Hair trigger, as Venn set it", HAIR + " Goes off if it's dropped.")], "45/45", "Venn's duelling laspistol. Right thigh. +3 if it's your only shot that beat."),
          ("Stinger", "Solid Hornet", [("barrel", "Custom barrel", "+1 on aimed shots, +1 past 30 m."), ("bolt", "New bolt and heavy buffer spring", "Only jams past 25 straight rounds."), ("trigger", "Hair trigger with a pressure-pin safety", HAIR + " Safe if it's dropped."), ("", "New frame, rails top and bottom", "")], "2 sticks of 40", "Machine pistol. Off weapon."),
          ("Silenced stub pistol", "Silenced stub pistol", [], "6 AP in it, 3 magazines of 8 AP", "The quiet kit's gun."),
          ("Ironside Frontier", "Ironside Frontier", [], "Standard, HP or HV rounds", "Lever-action rifle. Off weapon."),
          ("Columnus", "Columnus", [], "30 a magazine", "Infantry autogun. Off weapon.")],
    melee=[("Shameholder", "Chainsword", "On his back.", [("overdrive", "Overdrive", "Once a mission: armor counts 2 AL lower, then it's spent for that fight.")]), ("Kasr Holn knife", "Combat knife", "Fits Vigil's bayonet lug."), ("Kukri", "Forge Bend", "Left-hand draw, small of the back. Fresh edge: +1 AP on its next 2 hits. Dace has started its weighted tip."), ("Varo's power sword", "Power sword", "Off weapon, for when he needs heavier than Shameholder.")],
    armor=["Full carapace with Dace's ceramite front: heavy carapace from the front", "Refractor field", "Helm with pict lens", "Quiet kit: mesh armor under a dockhand's coat"],
    carry=["Void-mask, plague rebreather", "The warrant and the rosette", "His Cadian medal, with a purity seal on it: wax only, no words", "Storm Wardens' token", "Shoulder rig, thigh holster, blade frog, back scabbard"],
    builds=[(17, "Ironside Frontier, rebuilt", "Waiting"), (18, "Columnus, rebuilt", "Waiting")], group="Command")

add("kell", "Kell", "Kell", "Lieutenant, Light-bringer", 3, "flag", "Leader", "he/him", "41", "Founder",
    "Close assault with his axe and plasma pistol, and rallying the Light: +4. When he's there giving orders, everyone gets +1.", "Chain axe and shield arm",
    "Has Lew, Wick and Dag's days in hand. Your morning rundown.",
    "A lifetime soldier, Schola-raised from boyhood. Ex-Tempestus Scion, nine years with the Ordos. Won the chain axe at rock-paper-scissors.",
    "Calm, steady, professional: the Light's anchor. Tells you plainly when an order is bad, then carries it out. In battle he's the one people rally to. Modest about himself, protective of everyone else. Dry, deadpan, and fights a grin rather than laugh.",
    "\"Brother\" or \"boss\". Short and clipped, often quiet. Facts, then the next step. Disagrees once, then follows.",
    ["Handy", "Brave", "Eagle-eyed"], "MVFW, Most Valuable Frontline Warrior",
    guns=[("Officer", HG, [("stock", "Ottrick's tube stock", "+1 on aimed shots, together with the fore-grip."), ("under", "Dace's fore-grip, stamped K", "")], "Full", "His main gun."),
          ("Tessaly's plasma pistol", "Plasma pistol, Ryza pattern", [("", "Small cell", "4 shots. A standard cell holds 8.")], "4 shots, 1 spare cell", "Standing order: out when something armored shows up, away when it's down.")],
    melee=[("Chain axe", "Chain axe", ""), ("Schola fighting knife", "Combat knife", "")],
    armor=["Heavy carapace, off the Tender's master", "Scion helmet: +2 Perception, +1 shooting, built-in rebreather"],
    carry=["Axe hip hanger", "Rebreather", "Set aside for him: the Tender's refractor field, once Ferro tunes the flicker out", "Shield arm still to be fitted"],
    builds=[(5, "Chain axe, rebuilt", "Motor and bite switch done. Dace's half to do: teeth and grip"), (8, "Officer, rebuilt", "Waiting")], group="Command")

add("varga", "Varga", "Varga", "Sergeant, Light-bringer", 2, "x", "Jumper", "she/her", "32", "Founder",
    "Aimed rifle shots: +3.", "Rifle and flying (3 h), weights (3 h)", "All healed up. Held the mitts for you, and won money on you.",
    "A Schola orphan. Showing feelings got you punished there, so she learned to keep them behind a dry face. The drill-sergeants tried to train the left hand out of her and failed. Tempestus storm trooper, nine years in Kell's squad: the first real family she had. One of the first three. She chalked THE LIGHT on the range wall.",
    "The Light's best shot and its angel from above. An opinion about most things, and she lets you know. Cares deeply and rarely shows it. Tough about wounds, hates sitting out. A hard, honest coach. Don't touch Mercy.",
    "\"Boss\". Few words, flat and deadpan. Calls distances, a little smug. Care comes out rough.",
    ["Organised", "Hardy", "Glass jaw"], "MVSH, Most Valuable Shooter",
    guns=[("Mercy", HG, [("optic", "Reflex sight", "+2 on aimed shots inside ~30 m; -1 past it."), ("", "Tap-button", ""), ("", "Gun-link port to her eye", "")], "Full", "The red cloth is her last bearer's."), ("Laspistol", LP, [], "45 a pack", ""), ("Sawn-off", "Sawn-off shotgun", [], "Shells", "")],
    melee=[("Power knife", "Power knife", "Light, chains of 3. Cell 30/30.")],
    armor=[CARA, HELM], carry=["Shooting eye: +3 on aimed shots, +2 past ~30 m, and a miss in a string costs nothing", "Lift pack, about 6 bursts a charge", "Rebreather", "No grenades"],
    builds=[(6, "Mercy, rebuilt", "Long scope and power dial done. Dace's half to do: the long barrel with your vents, and the riser"), (19, "Drop rig and lanyard autopistol", "Waiting")], group="Command")

add("dace", "Dace", "Halvic Teodor", "Sergeant, Light-bringer", 2, "shield", "Bodyguard, and the Light's smith", "he/him", "19", "Founder",
    "Shield work, blocks and shield pushes: +2.", "Forge and bench, all 6 hours", "Fine again, both arms. The galley stove still won't light. The grip cover for Corvane's shotlas is cut.",
    "Held a door on Cadia for a man who promised his family would get out. They didn't, and he held it anyway. He renounced the cult and worked off his sentence at the Lantern's forge, collared, till you took the collar off. He took the name Dace to put the past behind him.",
    "The Protector: shield first. Quiet and plain, thinks with his hands, happiest at the forge. Carries shame, the way you do. Soft-hearted, upbeat, a little awkward. Nessa's little brother. Hugging's allowed.",
    "\"Brother\" or \"sword brother\". Short, plain sentences. Flashes of pride. Loud and sure judging a bout.",
    ["Light on their feet", "Fast healer", "Brave"], "LP, the Light's Pride",
    guns=[("Autopistol", "Autopistol", [], "Full", "Fires through the shield's viewing slot.")],
    melee=[("Promise Holder", "plasteel sword", "His masterpiece: +1 on attacks and parries, never dulls, cuts flak, finds the gaps in carapace on a 17 or better."), ("Threshold", "sword", "Servitor-rib steel. Rings \"sound, unbroken, and afraid\"."), ("Requiem", "Requiem", "Off weapon, when you say so: both hands, no shield.")],
    armor=[HEAVY, HELM, "Breaching shield, rebuilt: +2 block, heavy cover from the front, a pistol slot. Abilities: Plant"], carry=["Rebreather"],
    builds=[(1, "Autopistol, rebuilt", "Waiting")], group="Command")

add("sallow", "Sallow", "Sallow", "Sergeant, Light-bringer", 2, "cross", "Medic", "she/her", "38", "Season One",
    "Treating wounds and sickness: +5, the most there is. She patches in a fight with no penalty.", "Field surgery (4 h), light range work (2 h)", "Has Nessa and Morcant in her cots. A better shield is waiting for her in the cage. Nobody's told her about warp hell week.",
    "Schola-raised and trained on the medicae wards. Seven years patching Kell's squad made her the one nobody argues with. She taught you field dressing.",
    "The Light's mom, most of all to you, Kell and Varga. No-nonsense and strict with patients. Goes dead serious the moment someone's hurt. Ruthless about plague and rot. Remembers civilians by name.",
    "\"Boss\", or \"sir\" when she's reporting. Flat, dry, to the point. Hard news very quietly.",
    ["Iron gut", "Pious", "Slow learner"], "MVS, Most Valuable Support",
    guns=[("Nurse", "Lascarbine, Accatran Mk IV", [("optic", "Holo sight", "+1 on aimed shots inside ~50 m."), ("laser", "Laser sight", LASER), ("stock", "Hollow stock", "Holds a stimm, a bandage and a tourniquet. -1 aimed past ~30 m."), ("grip", "Pop-lock grip", "One more in the grip. She patches from the gun."), ("action", "Tuned charger", "Strings up to 7, no hit bonuses in the string."), ("", "Quick-release sling", "Dropping it or bringing it up costs nothing.")], "45 a pack", "Her medic's carbine. Schematic 10, done.")],
    melee=[("Needle-blade", "Needle-blade", "Sedative: a hit through armor, save or asleep.")],
    armor=[CARA, HELM], carry=["The Bag: 8 antitoxin, 8 stimms, morphia, 5 plague-ward filters, the SCIHU stim", "Chest rig with the drag harness", "Belt pouch, rebreather"], builds=[(10, "Nurse", "Done, day 50")], group="Command")

add("corvane", "Corvane", "Lucan Corvane", "Light-bringer", 1, "swords", "Duelist", "he/him", "26", "Season One, a day after Kell's six",
    "Point man: first through a door, first to spot them, boarding melee: +4.", "Sword work on the mat, and duels with you", "Teaching Brenner close-quarters work. First lesson today.",
    "From Kasr Tyrok, a boarding officer on the Steadfast Ninth. Followed Drachen, was stripped of his rank, collared, and sent in first. He earned it back.",
    "Calm, quiet, disciplined, still an officer at heart. Won't take the rank back. A one-on-one is earning his honor back. Likes it when you cheer him on in a fight and won't show it. Rueful, dry humor.",
    "\"Boss\". Formal and measured, full sentences. Short and crisp on the bead. Very soft when something touches him.",
    ["Quick reflexes", "Lucky", "Bad knees", "Been there"], "SMVFW, Second Most Valuable Frontline Warrior",
    guns=[("His revolver", "Stub revolver", [("trigger", "Fast action", "Strings of 3."), ("optic", "Ghost-ring sights", "+1 inside ~15 m."), ("", "Safe-action blade", "Won't go off if it's dropped."), ("", "Plasteel hammer", "")], "", "Rebuilt by Dace. Fan the Hammer, Precision Sacrifice."),
          ("Shotlas", "Las-scattergun 'shotlas'", [("stock", "Folding stock, off the Tender", "+1 on quick-draws, -1 on aimed shots.")], "Belt pack", "One-handed, his duelist gun."), ("Combat shotgun", "Combat shotgun, pump", [], "Shells", "Off weapon.")],
    melee=[("Power sword", "Power sword", "Not named: he says it isn't his to name yet. Cell 30/30."), ("Combat knife", "Combat knife", "")],
    armor=["Heavy carapace, the set you patched", "Helm with pict lens"], carry=["3 spec flashes, 2 choke gas", "Belt pouch, sword scabbard, rebreather"],
    builds=[(11, "Shotlas, rebuilt", "Charge trigger done, and it holds a charge one beat longer. Dace's half to do: grip cover and holster")], group="Light-bringers")

add("hollis", "Hollis", "Hollis", "Light-bringer", 1, "burst", "Grenadier", "he/him", "42", "Season One",
    "Grenade throws and launcher shots: +4. A near miss still does half.", "Drum launcher, arcs and ranges", "Training. He's been promised a strike team.",
    "Kell's second in the old storm trooper squad, twenty years in it. Schola-raised, and its steady older hand.",
    "The grown-up in the room. The Light's hype man and scorekeeper, loudest when someone does something good. Sarcastic, and starts the jokes sometimes. A patient mentor to the young ones. Running rivalry with Tavi.",
    "\"Boss\", and \"lad\" to the young ones. Mild and even. Loud and delighted calling scores.",
    ["Cool under fire", "Quick hands", "Organised"], "Commended",
    guns=[("Hellgun", HG, [("under", "Underslung grenade launcher, off the Tender", "One grenade a beat without swapping. -1 on aimed shots.")], "30 a pack", "Dace fits the launcher."),
          ("Six Bells", "Grenade launcher, revolver-drum", [], "6 frags", "\"Six rounds, and they ring.\""), ("Hand flamer", "Hand flamer", [], "About 2 bursts, 2 spare canisters", "")],
    armor=[CARA, "Helm with pict lens"], carry=["3 frags", "Rebreather"], builds=[(2, "Hand flamer, rebuilt", "Waiting"), (16, "Six Bells, rebuilt", "Waiting")], group="Light-bringers")

add("brenner", "Brenner", "Brenner", "Light-bringer", 1, "rings", "Vox and auspex", "he/him", "30", "Season One",
    "Vox and tech work: +4.", "Ciphers and tech (3 h), close-quarters work with Corvane (3 h)", "Named his gun today. Had his first close-quarters lesson with Corvane, and a bruise off it. Writing up all of Gallowmere for you to take to Kesh.",
    "The vox and hailer man in Kell's old squad. Schola-raised, and always the one who read the manual nobody else would.",
    "The Light's ears and its techie. Factual, a book nerd, very personal about his gear. Always a step ahead and offering it. Says he's useless up close, slightly. He had the best time in the room-clearing drill.",
    "\"Boss\", \"sir\" on duty, \"Sarge\" for Kell. Crisp vox talk. Dry and polite.",
    ["Keen hearing", "Lucky, his own", "Slow healer", "Sharp memory"], "SMVS, Second Most Valuable Support",
    guns=[("First Entry", HG, [("optic", "Holo sight", "+1 on aimed shots inside ~50 m."), ("siderail", "Heartbeat scanner on a 90-degree hinge", "Hears hearts through walls to ~30 m, all round. Focus: one way, ~45 m. He can read it at a run."), ("under", "Vertical grip", "+1 on the first shot."), ("stock", "Tac stock", "+1 on aimed shots, +1 on the first shot; -2 swinging to a new target."), ("action", "Repeater crystal", "8 shots a string."), ("", "Hot-shot conversion", "Hits like a hellgun.")], "4 extended packs, 40 each", "The first entry on its own page of his log, and the first one through a door. Schematic 12, done. You built it.", {"Damage": "2d6 + 5", "AP": "6", "Accuracy": "0", "Handling": "+2", "Range": "60 m", "Shots": "8", "Magazine": "40 a pack", "Kind": "Accatran carbine, hot-shot"})],
    melee=[("Machete", "Cadian machete", ""), ("Mono-knife", "Mono-knife", "Light. Through flak and mesh on any hit.")],
    armor=[CARA, HELM], carry=["Vox-caster", "Auspex rig on his chest, readout on his wrist", "Data-spike, splicer kit, Navy cutting torch", "Belt pouches, rebreather"],
    builds=[(12, "First Entry", "Done, day 58")], group="Light-bringers")

add("isk", "Isk", "Isk", "Light-bringer", 1, "crosshair", "Sniper", "he/him", "34", "Season One",
    "Long aimed shots past ~30 m: +4. No bonus up close.", "Long shots, high ground, grav-chute drops", "Shot level with Varga at two hundred. They've shaken on it.",
    "The marksman in Kell's old squad. Found his faith in the Schola chapel and has worn the prayer token at his collar ever since. His grey cloak is made from his old kit.",
    "Quiet, calm and devout. A long-gun purist, by the book. Glasses everything and calls out what he sees. Hard on himself. Very jealous of Varga. A quiet dreamer.",
    "\"Boss\" or \"sir\". Low and calm on the bead: what's there, where, how far. Loud only when Varga gets something he wanted.",
    ["Hardy", "Fast healer", "Slow learner"], "MVR, Most Valuable Recon. SMVSH, Second Most Valuable Shooter",
    guns=[("Patience", HG, [("barrel", "Long barrel", "+1 on aimed shots; range half as far again."), ("optic", "Low-light scope", "No penalty for the dark."), ("mount", "Custom range-finder", "+2 on aimed shots past ~30 m. Rides the scope."), ("", "Finer focusing lens", "+1 on aimed shots.")], "29/30", "Aimed: +9 inside ~30 m, +13 past it."), ("Laspistol", LP, [], "45 a pack", ""), ("Mezoa long-las", "Long-las, Mezoa", [], "", "Off weapon.")],
    armor=[CARA, "Scion helmet: +2 Perception, +1 shooting, built-in rebreather"], carry=["Guard jump pack, and a spare that needs fixing", "Grey cloak, prayer token", "Rebreather"],
    builds=[(7, "Patience, rebuilt", "Range-finder on. The rest is waiting")], group="Light-bringers")

add("tavi", "Tavi", "Tavi", "Light-bringer", 1, "burst0", "Demolitions", "he/him", "23", "Season One",
    "Demolitions, and reading doors and structures: +4.", "Shooting (3 h), the mat with his Rashad axe (3 h)", "Training.",
    "The youngest of Kell's six. Joined the squad young and has been its kid brother ever since.",
    "Excitable and chatty, loves explosions. A plan B for everything, usually a bang. The Light's teaser and nickname-maker. Beats himself up when something goes wrong on him. Under the noise, he notices things.",
    "\"Boss\". Fast and eager. Swears by the Throne. Quick comebacks.",
    ["Inconspicuous", "Handy", "Pious"], "Commended",
    guns=[("Tiny", HG, [("", "Hot-shot conversion", "Hits like a hellgun.")], "30 a pack", "He loves her.", {"Kind": "Accatran carbine, hot-shot", "Accuracy": "0", "Handling": "+2", "Range": "60 m"})],
    melee=[("Rashad combat axe", "Combat axe, Rashad pattern", "Medium, chains of 2.")], armor=[CARA, "Helm with pict lens"],
    carry=["2 breaching charges, 1 cutting charge", "8 kraks", "Charge bag, rebreather", "No satchel charge aboard"], builds=[(9, "Tiny, rebuilt", "Waiting, last in line")], group="Light-bringers")

add("morcant", "Morcant", "Morcant", "Light-bringer", 1, "bullet", "Heavy gunner", "he/him", "30", "Season One",
    "Braced fire: +2 when he's braced or on the tripod.", "Shooting (3 h), running (3 h)", "Paid you the mat he owed, and dodged one. Bruised: fine by about 1930 tonight. Can smell his own boots now.",
    "The heavy gunner in Kell's old squad. The broken nose came from the Schola boxing ring; Sallow set it straight on day 59. He's been the squad's muscle and loudest laugh ever since.",
    "Big, loud, cheerful, always ready for more. Loves being the heavy. The ringside heckler and the group-hug guy. Food-motivated, a bit superstitious, competitive. Soft underneath.",
    "\"Boss\", and \"lad\" to the young ones. Loud and blunt, often grinning.",
    ["Fast healer", "Quick hands", "Pious"], "MVH, Most Valuable Heavy",
    guns=[("Heavy belt stubber", "Heavy belt stubber", [], "Belts", "He picks which of the three he takes. Pinned Fire."), ("Doorknocker", "Ripper gun / drum-fed shotgun", [], "1 spare drum", "Standing order: out when they're inside ~15 m."),
          ("The Reaper", "Solid Reaper", [("barrel", "Heavy long barrel", "+2 on aimed shots; range half as far again; -1 on hip and snap shots and on the move."), ("muzzle", "Flash hider", "")], "A 200-round belt, 1 magazine", "Your gift, off the Tender.")],
    melee=[("Shock maul", "Shock maul", "")], armor=["Heavy carapace, Wren's", HELM], carry=["Rebreather"], builds=[(3, "Heavy belt stubber, rebuilt", "Waiting")], group="Light-bringers")

add("nessa", "Nessa", "Nessa", "Light-bringer", 1, "dagger", "Infiltrator", "she/her", "29", "Day 1. A Light-bringer since day 13",
    "Crawlways, stealth and locks: +4. And +2 on everything she does with her DEX.", "Stealth and silent movement (3 h), weights (3 h)", "Paid you the mat she owed. Bruised: fine by breakfast. Wants more close-in work with you: \"Again.\"",
    "Void-born on a smuggler's hauler. Ran guns through dock rings for nine years, the last two for Thask, and carries that as shame. The Arbites took her, Kesh took her from them, and you took the collar off.",
    "Cool, dry, sarcastic, almost bored mid-job. Knows how docks and customs really work. The Light is her first real family, and she gets mad if anyone brings it up. Loves coaching and makes people do it again.",
    "\"Boss\". Flat and sardonic. \"Lovely.\" Blunt refusals. \"ROOK!\" when you've made her mad.",
    ["Silver tongue", "Quick reflexes", "Good arm"], "MVA, Most Valuable Assassin",
    guns=[("Black Widow", "Needle pistol", [("barrel", "Long barrel", "+1 on aimed shots; range 35 m; -1 on quick-draws."), ("optic", "Reflex sight", "+2 on aimed shots inside ~30 m."), ("sleeve", "Grip sleeve", "Never slips. Disarms against her -2.")], "10 a magazine", "Her needle pistol, Kesh's pattern. Silent. Schematic 13, done. You built it, and she named it.", {"AP": "1", "Damage": "2d6 + 2", "Accuracy": "0", "Handling": "0", "Range": "25 m", "Recoil": "none", "Shots": "1", "Magazine": "1 dart"}), ("Pump shotgun", "Combat shotgun, pump", [], "12 shells", "Something loud.")],
    melee=[("The Sisters", "", "6 Callidus throwing knives, and a second set of 6 as spares."), ("2 throwing knives", "", "Her own."), ("Power knife", "Power knife", "Cell 30/30."), ("Toxin needle-blade", "Needle-blade", "")],
    armor=["Chest plate over mesh armor: light and quiet", "No helm"], carry=["Darts: 100 widow, 80 standard toxin, 10 panic, 8 shard, 4 tracker, no black-tip", "2 smoke grenades", "2 leathers and the dark rags", "Belt pouch, rebreather"],
    builds=[(13, "Black Widow", "Done, day 58")], group="Light-bringers")

add("sorel", "Sorel", "Sorel", "Light-bringer", 1, "recon", "Tracker", "he/him", "47", "Day 14. A Light-bringer since day 34",
    "Tracking: finding tracks, traps and people who are hiding: +3, and +2 more from his role.", "Tracking with Nessa (3 h), shooting (3 h)", "Training.",
    "Valhallan. Ten years in the Guard with the 49th, two of them clearing the underhive on Tarsus Secundus. Watch-Captain Merrick gave him to you: \"If you took him, I'd miss him.\"",
    "Quiet, slow and honest, and doesn't boast. A hunter: tracks, breath, weight. Back to the wall, door in view. Takes a compliment with pride. Close with Tey, and a patient coach.",
    "\"Sir\", \"boss\" on the bead. Few words, low and plain. Dry, small humor.",
    ["Hard to kill", "Night owl", "Organised"], "",
    guns=[("Thaw", HG, [("optic", "Holo sight", "+1 on aimed shots inside ~50 m."), ("stock", "Tube stock", ""), ("selector", "Burst of 3", "2 bursts a string, each one roll, +2 punch. 15 bursts a pack."), ("counter", "Silent counter", "Reads the pack.")], "30 a pack", "\"Everybody gets found at the thaw.\" Schematic 14, done."), ("Silenced stub pistol", "Silenced stub pistol", [], "", "")],
    melee=[("Shock baton", "Shock baton", "A landed hit stuns a beat.")], armor=[CARA, "Helm with a blacklight visor: +2 tracking and traces"], carry=["Gas mask"], builds=[(14, "Thaw", "Done, day 56")], group="Light-bringers")

add("tey", "Tey", "Corran Tey", "Light-bringer", 1, "arrows", "Gunslinger", "he/him", "20", "Day 14. A Light-bringer since day 34",
    "Pistols: +5, the most there is, and +3 more from his role with any one-handed gun.", "Pistol drill (3 h), weights (3 h). In the warp: stealth with Nessa", "Got Last Wish today, and named it. Next point of pistol focus at drill day 40.",
    "A watchman under Merrick on Ustrennos who signed the pass that let the poisoner past her door. He begged for a chance to make it right, and asked for \"the worst job on your ship\".",
    "Looks up to you and follows you into the fire. Eager and earnest. Wants to be the man who goes toward trouble. Can't watch an execution. Flustered easily, jumpy around Kell and Varga. Talks to his hellpistol.",
    "\"Sir\", sometimes \"boss\". Quick, breathless, eager. A little cheeky once he's comfortable.",
    ["Quick hands", "Light on their feet", "Brave"], "",
    guns=[("Hellpistol", "Hellpistol, Kantrael", [("laser", "Laser sight", LASER)], "30 a pack", "\"The next shot. Not the last one.\""), ("Last Wish", "Hellpistol, Kantrael", [("trigger", "A trigger inside the trigger", "+1 on the first shot. Strings of 4, not 3. Never goes off if it's dropped."), ("mag", "Bridged double pack", "60 shots, and a knob: even or hot. Hot goes through heavy carapace."), ("", "Sealed radiator on the slide", "Running hot, it only heats up every second string.")], "60 in the double pack", "\"The last thing I wished for was for you to say yes.\" Schematic 4, done. You built it, he named it, and it matches Last Word.", {"Magazine": "60"})],
    melee=[("2 chain knives", "Chain knife", "Both at once: chains of 4, +1 on attacks. He's still learning.")], armor=[CARA, HELM], carry=["Ceramite rig: +2 on quick-draws, and he can't shoot himself in the leg", "Gas mask"], builds=[(4, "Last Wish", "Done, day 59")], group="Light-bringers")

add("mira", "Mira", "Mira Dhal", "Light-pilot", 1, "pilot", "Fighter pilot", "she/her", "29", "Day 1. Family since day 17",
    "Precise flying and approaches under fire: +2.", "Intellect work (4 h), light shooting (2 h)", "Training.",
    "Flew well at the Navy flight academy and washed out for hitting an instructor. Kesh brought her to the Light. Knife-bout champion: only you've beaten her.",
    "A pilot first: precise, calm, on the clock. Argues with Teo about flying all the time. Lights up at anything new for the Valk. A temper under the calm.",
    "\"Boss\", \"sir\" on the bead. Clipped flight talk with times and distances.",
    ["Fast learner", "Inconspicuous", "Greedy"], "MVF, Most Valuable Flyer",
    guns=[("Laspistol", LP, [], "45 a pack", "")], armor=["Pilot's flak vest", HELM, "Navy void-suit, torn: Dace patches it first"], carry=["Flies the Valkyrie", "Rebreather"], group="Pilots and ship")

add("teo", "Teo", "Teo Brack", "Light-pilot", 1, "pilot", "Fighter pilot", "he/him", "23", "Day 1",
    "Fast flying and evasion: +2.", "Intellect work (4 h), light shooting (2 h)", "Training.",
    "Ex-void racer and smuggler's runner on the Tallow Run. Kesh brought him. He joined with a shrug and asked what the paint costs him.",
    "Fast, cocky, cheerful. The Bright Light and her guns are his. Goes into joke mode fast when he messes up. A racer's tactics, a bit reckless. Dreams of big guns.",
    "\"Boss\". Light and quick, grinning through most of it. Dead serious only about guns and his ship.",
    ["Eagle-eyed", "Keen hearing", "Jumpy"], "SMVF, Second Most Valuable Flyer",
    guns=[("Laspistol", LP, [], "45 a pack", "")], armor=["Flight jacket over a pilot's flak vest", HELM, "Navy void-suit, torn: Dace patches it first"], carry=["Flies the Bright Light, and the Valkyrie", "3 spoof-tags for the ship", "Rebreather"], group="Pilots and ship")

add("ferro", "Ferro-Ashe", "Ferro-Ashe", "Light-tech-priest", 1, "cog", "Tech-adept", "he/him", "42", "Day 1",
    "Repairs, rites and communing: +4.", "Schematic and bench work, a little range work", "On the turret with you. The gun's straight, the ring turns, and the wire's next.",
    "Cast out of the Mechanicus for asking how when he was told to recite why. Kesh took him when they wouldn't.",
    "Quiet and perceptive. Precise, literal, works in numbers. Sees the machine in everything. An odd kindness that comes out sideways. Tireless at the bench, and learning to feel.",
    "\"Interrogator\". Formal and exact. \"Query.\" \"Affirmative.\" \"Correction.\"",
    ["Cool under fire", "Inconspicuous", "Runner"], "Commended",
    guns=[("Rite Maker", "Plasma pistol, Ryza pattern", [("", "Rebuilt, schematic 15", "A holo sight, a laser and a tuned cell still to come.")], "6 of 8 shots", "\"It can make rites, and turn your grave into a rite.\""), ("Kantrael lasgun", "Lasgun, Kantrael M36", [], "45 a pack", "")],
    melee=[("Shock baton", "Shock baton", "")], armor=["Flak-weave robes", HELM, "A storm trooper carapace set, to rebuild as his own"], carry=["Thermal optics", "Mechadendrites and tools", "Rebreather"], builds=[(15, "Rite Maker", "Done, day 52. Tuned cell on order")], group="Pilots and ship")

add("ollin", "Ollin", "Ollin Brake", "Light's Quartermaster", 1, "check", "Quartermaster", "he/him", "21", "Day 28",
    "Runs the stores and refills everyone when you're back aboard. Not a fighter.", "The stores", "The hold and the cage.",
    "Born on ring four, Ustrennos. A dock hauler. His mam worked the cold stores till the cough took her; his da Hollen has worked the docks for thirty years.",
    "A hard worker: counts every crate in and out, and is up longest. Earnest, a little nervous, honest. Takes care of everyone without being asked.",
    "\"Boss\", \"sir\" when he's nervous. Plain dockside talk. Proud little reports.",
    ["Eagle-eyed", "Strong back", "Jumpy", "Organised"], "Commended",
    guns=[("The captain's las pistol", LP, [("", "Flintlock pattern", "+1 on single shots.")], "1 pack in it, 3 spare", "Your gift, off the Tender's master.")], armor=["Coat"], carry=["Slate", "Rebreather"], group="Pilots and ship")

add("joren", "Joren", "Joren Brisk", "Light Hand", 1, "box", "Ship's crew", "he/him", "28", "Day 23. A Light Hand since day 42",
    "", "The ship's watch", "On the seed vaults with Dannel.",
    "A ring-four Ustrennos boy who hauled cargo for nine years. Owed money to a man who breaks fingers, so he took fifty a night to watch the Light's ship. You shot him in the thigh and took him.",
    "Honest about what he did. Gruff, tired humor. Worries about his mam. Tough and stubborn.", "\"Interrogator\". Plain dock talk, low and quick when he's nervous.",
    ["Hard to kill", "Cool under fire", "Void-sick"], "Commended",
    guns=[("Lasgun", "Lasgun, Kantrael M36", [], "3 packs", "")], melee=[("Bayonet", "Bayonet", "")], armor=[CARA], carry=["IX's long-range vox set"], group="Pilots and ship")

add("dannel", "Dannel", "Dannel Rusk", "Light Hand", 1, "box", "Ship's crew", "he/him", "19", "Day 23. A Light Hand since day 42",
    "", "The ship's watch", "On the seed vaults with Joren.",
    "Grew up in Thask's garden. His mam died of plague, and the cult called it her blooming. He carried that lie for six years, then renounced it. His sister Pell, 11, is free.",
    "Ashamed, scared, and trying to be better. Everything is about Pell. Quietly brave. Proud when he does good work, and can't believe it.", "\"Sir\" or \"Interrogator\". Halting. Barely audible when he wants something.",
    ["Lucky", "Sharp memory", "Glass jaw"], "Commended",
    guns=[("Lasgun", "Lasgun, Kantrael M36", [], "3 packs", "")], melee=[("Bayonet", "Bayonet", "")], armor=[CARA], group="Pilots and ship")

add("pim", "Pim", "Pim Tolly", "Light Trainee", .5, "", "Grunt", "he/him", "17", "Day 48",
    "None yet.", "Training", "Training.",
    "A punt-hand from Kettle Ford who'd never been past Hearthgate. Came down the reeds with a pitchfork and a lamp and took Nessa's dart in the neck. He chose the Light himself.",
    "Eager, earnest, blushes to the ears. Badly wants to prove he can hold a gun. Honest, even against himself.", "\"Sir\", every time. Quick, and too loud when he's nervous.",
    ["Hard to kill", "Fast healer", "Lucky"], "",
    guns=[("Hellgun", HG, [], "2 packs", "")], melee=[("Bayonet", "Bayonet", "")], armor=[CARA, HELM], carry=["Rebreather"], group="Trainees")

add("v", "V", "Varsalona", "Light Trainee", .5, "", "Grunt", "he/him", "About 18", "Day 54",
    "None yet.", "Swings the hammer for Dace while his arm's strapped", "Training.",
    "An orphan who drifted to Mire Cross alone. His ma and pa hated the Imperium. He came to the fire with a gun, ready to fight you, and asked, \"Can I make a difference too?\"",
    "Nervous, earnest, eager to please. Steadier when he's sure. Holds his gun like glass.", "\"Interrogator\". Quick, stammers when he's nervous, plain fen talk.",
    ["Hard to kill", "Light on their feet", "Hawk eye", "Strong will"], "",
    guns=[("Hellgun", HG, [], "2 packs", ""), ("Stubborn", "hunting stub rifle", [("stock", "Medicine-cabinet stock", "A stimm, a bandage, a tourniquet: he patches from the gun. -1 aimed past ~30 m."), ("sleeve", "Ergo grip sleeve", "Never slips. Disarms against him -2."), ("limiter", "Burst limiter", "Recoil -1; strings capped at 3."), ("barrel", "Shot accelerator", "+2 AP; range half as far again.")], "2 reloads of loose rounds", "His pa's hunting rifle.", {"Kind": "Hunting stub rifle", "AP": "1, 3 with the accelerator", "Damage": "2d6 + 3", "Accuracy": "+1 HP", "Handling": "0", "Range": "100 m", "Recoil": "2", "Shots": "3"})],
    melee=[("Combat knife", "Combat knife", ""), ("Truncheon", "Enforcer's truncheon", "")], armor=[CARA, HELM, "His old PDF flak set, stowed"], carry=["Belt, pouch and pack", "Fire bottle", "Rebreather"], group="Trainees")

add("arlo", "Arlo", "Arlo Grebe", "Light Trainee", .5, "", "Berserker", "he/him", "19", "Day 56",
    "Melee focus, from +0. No slaught, ever: his own call.", "The mat, with Varga", "Training.",
    "A gravedigger's son from a small farm town upriver, the youngest of seven boys. He dug alongside his pa from the age of nine. Joined the PDF at 17 because they feed you.",
    "Quiet, very polite, doesn't blink as much as he should. Asks how things are done. Says exactly what he means.", "\"My lord\". Soft and short.",
    ["Swordsman", "Shooter born in heaven", "Weak arc"], "",
    guns=[("Squall", "Magnum Squall", [], "3 magazines of 9", "Sea green. +1 on aimed shots, strings of 2."), ("Adjutant", "Magnum Adjutant", [], "1 magazine of 8", "Chrome. Says FAIR WARNING. Strings of 3. It has a holo sight on it.")],
    melee=[("Chainsword", "Chainsword", "", [("pommel", "Counterweight pommel", "Handling +1.")])], armor=[CARA, HELM], group="Trainees")

add("orrel", "Orrel", "Orrel Quillon", "Light Trainee", .5, "", "Grunt, a rifle on the line", "he/him", "22", "Day 56",
    "None yet.", "Training, and the hold with Ollin", "Training.",
    "A river-porter's son from Hearthgate. Factor Velloc caught him reading labels at 13 and gave him a stool and a stylus. Nine years a clerk at the depot. Never been off the ground before you.",
    "Ink-stained, by the book, sharp. Good with numbers in a way that's nearly strange. Wanted to do one thing he didn't only write down.", "\"Sir\". Quick, squeaky when he's scared, numbers and forms.",
    ["Hard to kill", "Strong will", "Aura holder"], "",
    guns=[("Hellgun", HG, [], "2 packs", "")], melee=[("Combat knife", "Combat knife", "")], armor=[CARA, HELM], carry=["Glasses", "Data-slate and stylus: you let him keep them"], group="Trainees")

add("gavin", "Gavin", "Gavin, 'Dooley' to his old regiment", "Light Trainee", .5, "", "Melee, by jump pack", "he/him", "26", "Day 60",
    "None yet. He's past the Light-bringer stats already.", "Kell's tests are still to come", "Sworn in tonight. He's got a bunk in with Ollin, and a shelf.",
    "A Catachan. There were five of them at home, and two grew up. Eight years in the 212th, most of it in B Company: first through the door, and then he stood in it while the rest went in under his arms. He broke his leg, and B Company walked off and left him. You asked Colonel Maddern for her worst soldier, and you paid for him with a fort and seven thousand pounds of grain.",
    "Soft-spoken, honest and very patient. He's spent most of this year in the brig for fighting, and every one of those fights was over somebody smaller than him. He never told anyone why, because nobody asked till you did.", "\"Sir\". Slow and a bit hoarse. Few words, and he means them.",
    ["Sure-footed", "Night owl", "Good arm"], "",
    guns=[("Hellpistol", "Hellpistol, Kantrael", [("sleeve", "Ergo grip sleeve", "Never slips. Disarms against him -2.")], "3 packs", "")],
    melee=[("Commissar's power sword", "Power sword", "It belonged to a commissar who wouldn't turn when the Sixth did.")],
    armor=[CARA + ", being painted", HELM + ", being painted", "Refractor field, Aegis pattern. He won it at cards"], carry=["The back sheath you made him, double-stitched: +1 on quick-draws with the sword", "Belt, holster and grenade harness", "His grav-chute's on Ferro's bench, waiting for you to rebuild it", "A boy's tin whistle that he means to give back"], group="Trainees")

add("dag", "Dag", "Dag Holloway", "Penitent", 0, "", "Grunt, ranged", "he/him", "About 45", "Day 49",
    "None yet.", "Training. Your deal: at DEX 30 and STR 20, you pay the Tollys", "Collar number 1. Covers the other two with his rifle.",
    "Dunn's debt-collector and fist at Kettle Ford for twenty years. A fist for pay, never a believer. Took your round through the left thigh at the landing, and was won over when you had him mended.",
    "Cold, patient, watches everything. Owns what he did with no excuses. Trusts deeds, not words. Trying to find out who he is without Dunn.", "\"Interrogator\", and \"boy\" to Pim. Very few words.",
    ["Runner", "Sure-footed", "Iron grip"], "",
    guns=[("Lasgun", "Lasgun, Kantrael M36", [], "2 packs", "")], armor=[CARA, HELM], carry=["Nessa's old collar, number 1 on your trigger. It comes off when he's a Light Trainee", "Rebreather", "No line on his shoulder yet. One day, a weapon of his own named Pride"], group="Trainees")

add("lew", "Lew", "Lew Stroud", "Penitent", 0, "", "Grunt, melee", "he/him", "About 35", "Day 59",
    "The melee unit. Asked to go in first.", "The mat with his chainsword, every day", "Collar number 2. First day's training done. Sleeps in the hangar for now.",
    "A dock lad off a rim station who crewed the Hesk Tender with his brother Maddox, a year younger. Every ship wanted one of them; the Hand said both. You killed Maddox on the Tender's ramp. Shameholder opened him up, and Isk's shots put him down. Lew remembers who it was: \"I know who it's with.\" He carried Maddox to the fire himself, and the other nine after him, and he knew all their names.",
    "Big, slow to speak, and honest about what he did. Doesn't ask for much. Asked to go in first, in front of everybody else.", "\"Interrogator\". Plain and slow.",
    ["Bad aim", "Knife master", "Superstitious"], "", melee=[("Chainsword", "Chainsword", "Leather-wrapped grip. Not named: you've forbidden it till he's earned it."), ("Combat knife", "Combat knife", "")], armor=[CARA, HELM], carry=["Collar, number 2 on your trigger", "Rebreather, belt and pouches"], group="Trainees")

add("wick", "Wick", "Wick", "Penitent", 0, "", "Grunt, ranged", "he/him", "About 18", "Day 59",
    "None yet.", "Rifle in the line, every day", "Collar number 3. Told Dace and V himself, and ate. First day's training done. Sleeps in the hangar for now.",
    "Slept on a dock with a dog till Ordway took him aboard the Fair Dealing, four months ago. The ramp went up with the dog on the other side. He was the raid's marksman on day 56. You hit his field twice from six hundred meters.",
    "Jumpy, and honest when it costs him. Good at looking. Not good at telling things. Never put his rifle down.", "\"Sir\". Fast when he's scared.",
    ["Jumpy", "Hawk eye", "Lucky"], "", guns=[("Hellgun", HG, [], "2 packs", "Standard issue. If he makes it, he gets something of his own.")], melee=[("Combat knife", "Combat knife", "His own")], armor=[CARA, HELM], carry=["Collar, number 3 on your trigger", "Rebreather, belt and pouches"], group="Trainees")

TRAITS = {"Bad aim": "-1 on every shot", "Knife master": "+1 in melee with a light weapon", "Superstitious": "-1 after a bad omen", "Been there": "+1 on talking round a prisoner, penitent or traitor who wants a way back", "Hawk eye": "+1 on shots at 100 m or farther", "Night owl": "No penalty for short sleep; +1 on night watches", "Brave": "+1 against fear and intimidation", "Claustrophobic": "-1 in crawlspaces, vents and tight corridors", "Handy": "+1 on field repairs and fixing jams", "Eagle-eyed": "+1 to spot things",
 "Organised": "Once a fight, a reload costs no beat; once a mission, has the one small thing you need", "Hardy": "No penalty from cold, heat or thin air", "Glass jaw": "Shrugged hits wear them down sooner: every 4, not 6", "Light on their feet": "+1 when dodging", "Fast healer": "Recovers from wounds sooner; +1 when they're patched",
 "Iron gut": "+1 against poison, gas and plague", "Pious": "+1 against the warp and corruption", "Slow learner": "-0.1 for every 10 hours of training", "Quick reflexes": "+1 to act first", "Lucky": "Once a mission, rerolls a natural 1", "Bad knees": "-1 on sprints, chases and jumps", "Cool under fire": "Suppression costs -1, not -2",
 "Quick hands": "+1 on quick-draws; clears one jam a fight for free", "Keen hearing": "+1 to notice by sound", "Lucky, his own": "Rerolls a natural 3 or below, 3 times a day", "Slow healer": "Recovers from wounds slower; -1 when he's patched", "Sharp memory": "+1 to recall faces, routes, codes and plans", "Inconspicuous": "+1 on stealth and blending in",
 "Silver tongue": "+1 on persuading and bargaining", "Good arm": "+1 on throws", "Hard to kill": "+1 when a medic patches them up from Down", "Fast learner": "+0.1 extra for every 5 hours of training", "Greedy": "-1 to resist a bribe or shiny kit, above all for her bird", "Jumpy": "-1 against fear; startles at loud noises", "Runner": "+1 on sprints and chases",
 "Strong back": "+1 to haul, carry, climb or breach", "Void-sick": "-1 in the open void or zero gravity", "Swordsman": "+1 in melee with a medium weapon", "Shooter born in heaven": "+1 on every shot", "Weak arc": "-1 on throws", "Strong will": "-1 on anyone's intimidation against them", "Aura holder": "+1 more from aura buffs, like Kell's",
 "Sure-footed": "No penalty on bad footing", "Iron grip": "Can't be disarmed by a solid hit; +1 to hold on"}
BAD = {"Bad aim", "Superstitious", "Claustrophobic", "Glass jaw", "Slow learner", "Bad knees", "Slow healer", "Greedy", "Jumpy", "Void-sick", "Weak arc"}
