# Builds pools.json. Each item: name, TV price, category, rarity, sellers.
# Rarity: C common, U uncommon, R rare, X exotic (exotic only via the natural-20 roll).
# Sellers: M Munitorum/fleet stores, B black market/chandlers, A Adeptus Mechanicus shrine,
#          F Free Trader / Void Exchange, E Ecclesiarchy / shrine-world sellers.
import json
I = []
def add(cat, rarity, sellers, rows):
    for name, price in rows:
        I.append({"name": name, "tv": price, "cat": cat, "rarity": rarity, "sellers": sellers})

# --- Las ---
add("las","C","MBF",[("Lasgun, Kantrael M36",1),("Lasgun, Lucius No.98 (hotter, eats packs)",1.5),("Laspistol, Kantrael",0.5),("Lascarbine, Accatran Mk IV",1.5)])
add("las","U","MBF",[("Lasgun, Accatran Mk XIV (short, fast)",2),("Heavy laspistol",2),("Lasgun, Agripinaa (sturdy, slow)",1.5),("Recon lascarbine, folding stock",2.5),("Lasgun, Mezoa 'Lucius' long-barrel",2.5)])
add("las","U","MAF",[("Hellgun, Ryza pattern",5),("Hellpistol, Kantrael",4),("Hellgun, Accatran (compact)",5.5)])
add("las","R","MAF",[("Long-las, Mezoa (sniper)",6),("Long-las, Helbore (heavy, single-shot)",8),("Hot-shot volley gun",12),("Lasgun, Mars pattern (Skitarii, galvanic-ready)",6)])
add("las","U","MBF",[("Lascarbine, Accatran Mk VI (burst fire)",2)])
add("las","R","MBF",[("Las-scattergun 'shotlas' (wide spread, short range)",4)])
add("las","R","MF",[("Multi-laser, man-portable (braced, drains packs fast)",15)])
# Player designs (session 8). Full rules in the notes below and in DND_CODEX Part 8.
add("las","U","MBF",[("Las-SMG, 'Sterl' pattern (side-mounted pack; 6-shot chains, misses don't penalise the chain; 2 hits = 1 vs carapace; eats packs)",3)])
add("las","R","MF",[("Las-box, 'Kasr Barr' pattern light las-LMG (box pack; 6-shot chains; through carapace on a solid hit; heat: chain of 4+ = 1 heat, vent at 3; bipod)",8)])
add("ammo","U","MF",[("Las-box pack (for the Kasr Barr)",0.75)])
add("las","R","FA",[("Heavy laspistol, 'Nocturne Ember' pattern (side pack, long barrel; ignites on a raw 17+; heavy trigger: -1 quick-draw, chains of 3 max)",14)])
add("las","R","MFA",[("Lasgun, 'Kasr Duet' twin-focus pattern (two crystals, one barrel: a hit lands like a hellgun; 2 charge a pull; chains of 2; braced pad stock; rail)",7)])
add("las","U","MBF",[("Long-las, 'Kasr Sprinter' stripped pattern (skeleton stock and grip, 3x sight; +1 aimed 20-60 m; move and aim; light trigger, NO SAFETY: drop-prone)",4.5)])
# Player design (session 9): the Kasr Wasp las machine pistol. Rules in catalogue/las.md.
add("las","U","MBF",[("Las machine pistol, 'Kasr Wasp' pattern (one-handed; pack in the grip, 30 shots; chains of 10 at -1 each; laspistol punch)",3)])
# Player designs (session 9): Ryza cable lasgun and the las backpack cell. Rules in catalogue/las.md.
add("las","R","AF",[("Lasgun, Ryza Mechanicus cable pattern (needs a backpack cell; chains of 5, misses free; light)",4)])
add("gear","R","AF",[("Las backpack cell, Mechanicus pattern (120 shots; pack heat; powers cable-fed las)",4)])
# Player design (session 9): the Krieg-pattern lasgun. Rules in catalogue/las.md.
add("las","U","M",[("Lasgun, Krieg pattern (Mars-built; through flak on any hit, 15 shots a pack; fixed bayonet; scope mount; stock pack slot)",4)])
# Player design (session 9): the Kasr Rain las-LMG. Rules in catalogue/las.md.
add("las","U","MF",[("Las-LMG, 'Kasr Rain' suppression pattern (100-shot box; chains of 12; lasgun punch; suppression -2; heat on 8+)",6)])
# Player design (session 9): the Kasr Lance charge long-las. Rules in catalogue/las.md.
add("las","R","MAF",[("Charge long-las, 'Kasr Lance' pattern (charge to level 3 over two beats; built-in scope; pack in the stock; vent after level 3)",12)])
add("las","R","BF",[("Duelling laspistol, noble-house pattern",8),("Archeotech lasgun 'sunfire' (worn, works)",30)])
# --- Solid shot ---
# Scrap guns (player request, session 9). Rules in catalogue/scrap.md.
add("stub","C","B",[("Pipe pistol (zip gun; one shot, a beat to reload; may burst on a 1)",0.25)])
add("stub","C","B",[("Nailer (scrap scattergun; one blast, hits 2 within 5 m; carrier always has a bag of scrap)",0.5)])
add("stub","U","B",[("Rivet gun (scrap; chains of 3, heavy stub punch within 15 m; tank can burst)",1.5)])
add("stub","C","B",[("Torch-thrower (scrap flamer; 5 m line, sets alight; 4 bursts; can ruptures on 1-2)",1)])
add("stub","U","B",[("Sump harpoon (scrap spear-gun; silent; pins on a through-hit; cut the cable to free)",1)])
add("las","U","B",[("Battery las (scrap; hellgun punch, one shot a beat, 15 shots; heat; shocks on a 1)",2)])
add("explosive","C","B",[("Pipe-bomb mortar (scrap tube lobber; open ground only; frag over cover to 40 m; crew of two)",0.75)])
add("stub","U","B",[("Bolt-pipe (scrap; one bolt round, hits like a boltgun; -2 recoil; splits on a 1)",1)])
add("stub","C","B",[("Pipe rifle (scrap bolt-action; 5 rounds, chains of 2; falls apart on a 1)",0.5)])
add("stub","C","B",[("Rattler (scrap SMG; 20-round stick, chains of 5; runs away on a 1)",0.75)])
add("stub","C","B",[("Junk shotgun (scrap double-pipe; one or both barrels; both fire on a 1)",0.5)])
add("stub","C","MB",[("Autogun, Agripinaa",1),("Autopistol",1),("Stub revolver",0.5),("Stub automatic",0.75),("Combat shotgun, pump",1.5),("Pump shotgun, \'Harrow\' pattern (6-shell tube; no attachment slots)",0.75),("Service stub pistol, \'Steadfast\' pattern (12-round mag; threaded barrel only)",0.75),("Pocket revolver, \'Trinity\' pattern (tiny 3-shot revolver; +2 to hide; no attachment slots)",0.4)])
add("stub","C","MBF",[("Hunting rifle, \'Solid Stag\' pattern (bolt action, autogun rounds, 5-round magazine; strings of 2; +1 aimed past ~30 m)",1)])
add("stub","U","MBF",[("Combat shotgun, semi-auto",2),("Ripper gun / drum-fed shotgun",3),("Sawn-off shotgun",1),("Hand cannon, 'Magnum Six' pattern",2),("Scrap autogun with drum",1.5)])
add("stub","U","B",[("Silenced stub pistol",2.5),("Holdout stub pistol",1),("Hive-gang 'scattergun'",1),("Ganger's chain-fed autopistol",2)])
# Player design (session 8): auto-revolver. Full rules in DND_CODEX Part 8.
add("stub","U","MBF",[("Auto-revolver, 'Hammerfall' pattern, stub barrel (8-round cylinder, autogun rounds; hold-trigger chains up to 8, no hit bonuses in the chain)",2),("Auto-revolver, 'Hammerfall' pattern, long barrel (as stub; +1 on single aimed shots past 20 m)",2.5)])
add("gear","C","MBF",[("Speedloader (auto-revolver)",0.25)])
# Player designs (session 9): Solid Hive, Siege Breaker, Ironside Frontier. Rules in catalogue/stub.md.
add("stub","U","MBF",[("Compact autogun, 'Solid Hive' pattern (top 50-round mag; chains of 8; +1 within 10 m, -2 past 30 m)",3)])
add("stub","R","MBF",[("Anti-materiel rifle, 'Siege Breaker' pattern (heavy belt stubber rounds, 5-round box; through cover; 2 steps a hit; braced)",15)])
add("stub","U","MBF",[("Lever-action stub rifle, 'Ironside Frontier' pattern (12-round tube; never jams; chains of 6, or 3 double-lever shots)",2.5)])
add("stub","U","BF",[("Twin-barrel autopistol, 'Ironside Hydra' pattern (stub; 40-round mag; strings of 16; heat 1 per 8; jams on a 1-2; +1 quick-draw)",3)])
add("stub","U","BF",[("Silenced submachine gun, 'Ironside Whisper' pattern (subsonic stub; not heard past 10 m; strings of 6, no recoil)",4),("Boarding SMG, Navy 'Gyre' pattern (gyro: no recoil in zero-g; caseless; strings of 8)",5)])
add("stub","U","B",[("Rotary SMG, 'Hive Spinner' pattern (spin up a beat, then strings of 12; 60-round drum; loud)",3)])
add("stub","R","B",[("Riot SMG, Arbites pattern (shock rounds: CON 13 or stunned; 50-round drum; strings of 6)",6)])
add("stub","U","MBF",[("Heavy SMG, 'Magnum Orlock' pattern (steel and wood; heavy stub, through flak on any hit; 45-round mag; strings of 8; never jams; no attachments)",3)])
add("stub","U","MF",[("Bullpup SMG, 'Ironside Adder' pattern (stub; 32-round mag behind the grip; strings of 10, first 4 shots no recoil; +1 quick-draw; reload a full beat)",4)])
add("stub","R","BF",[("Submachine gun, 'Ironside Scorpion' pattern (fastest: strings of 18, recoil 2; 40-round mag; every attachment slot)",5)])
add("stub","L","BF",[("Needle SMG, Venenum Temple pattern (silent toxin darts; strings of 4; the dart decides the save)",120)])
add("las","U","MF",[("Las bullpup SMG, 'Kasr Volt' pattern (lasgun punch; strings of 8; 40 shots a pack; heat 1 per 10)",4)])
add("stub","C","MB",[("Stamped submachine gun, 'Munitorum Mk I' pattern (mass-produced stub SMG; safe and auto only, strings of 8; wire stock; threaded muzzle; cannibalise two into one)",1)])
add("stub","U","MBF",[("Submachine gun, 'Ironside Locust' pattern (stub; 30-round mag; auto strings of 8, bursts of 4 as two rounds, semi +1 stock out; folding stock)",3)])
add("stub","R","AF",[("Phosphor blast pistol (Mechanicus; 6-chamber phosphor cylinder; strings of 3; a hit lights them up, +1 to shots at them; solid hit sets alight)",14)])
add("ammo","U","A",[("Phosphor cylinder (6 rounds, phosphor blast pistol)",0.5)])
# Player design (session 9): the Ironside Trident combi-pistol. Rules in catalogue/stub.md.
add("stub","R","BF",[("Combi-pistol, 'Ironside Trident' pattern (twin autogun barrels, 40-round mag, chains of 6; under-barrel bolt shot last, -1)",12)])
# Darktide-inspired autoguns, player-detailed (session 8). Full rules in DND_CODEX Part 8.
add("stub","C","MBF",[("Infantry autogun, 'Columnus' pattern (30-round curved mag; single/burst/auto)",1.25)])
add("stub","U","MBF",[("Braced autogun, 'Graia' pattern (60-round box, bipod; full auto chains of 8; suppression braced; heat)",2.5)])
add("stub","U","MBF",[("Vigilante autogun, 'Solid Warden' pattern (20-round straight mag; semi-auto chains of 4; light trigger, drop-prone; vented; threaded muzzle; rails)",2)])
add("stub","U","MBF",[("Shredder autopistol, Ius pattern (Darktide; 30-round mag; full-auto chains of 8, no hit bonuses; autopistol punch)",1.5)])
add("stub","U","MBF",[("Headhunter autogun, Agripaa pattern (Darktide; 15-round mag; semi-auto marksman; +2 aimed past 30 m; chains of 2)",3)])
add("stub","U","MBF",[("Combat shotgun, 'Breach Sweeper' duckbill pattern (one-piece metal body; 8-shell tube; semi-auto chains of 4; flat spread hits up to 3 abreast within 10 m; -2 past 15 m)",3)])
add("stub","U","BF",[("Machine pistol, 'Solid Hornet' pattern (autogun rounds, 40-round mag; chains of 10, no hit bonuses; hair trigger; jams on shot dice 1-4 from the 13th continuous round; dumps the mag when dropped)",2.5)])
add("mod","U","MBF",[("Muzzle brake (threaded muzzles: a miss in a chain gives no -1; the flash gives you away in the dark)",1.5)])
add("stub","R","MB",[("Web pistol, Arbites pattern (entangles, no damage; 4 shots a canister)",8)])
add("ammo","U","MB",[("Web canister (4 shots)",1)])
add("stub","R","BF",[("Needle rifle (silent, ~150 m, 8-dart magazine; +2 aimed, +1 more past 30 m; the dart sets the save)",18)])
add("ammo","U","BF",[("Needle rifle toxin darts (8)",2),("Needle darts, black-tip (10)",3),("Needle darts, panic (10)",3),("Needle darts, tracker (5)",3)])
add("ammo","R","BF",[("Needle darts, shard (10; through carapace on any hit, heavy carapace on a solid hit)",4),("Needle darts, widow (10)",5),("Needle darts, truth (5)",5)])
add("ammo","U","MBF",[("Stub/auto rounds, HP (box)",1),("Stub/auto rounds, AP (box; through carapace on a solid hit inside ~15 m)",1.5),("Stub/auto rounds, HV (box)",1),("Stub rounds, flat-tip (box)",0.75),("Autogun rounds, CAP ceramite-tipped armour-piercing (box; through carapace on a solid hit at any range)",2)])
add("stub","R","MBF",[("Vraks-pattern sniper autorifle",7),("Lucius-pattern 'Ironclad' shotgun (heavy pump; tight choke, recoil 0; Slam jams only on 1-3)",4),("Arbites combat shotgun (shock shells)",6)])
# --- Bolt ---
add("bolt","U","MF",[("Bolt pistol, Godwyn-Deaz (officer)",12)])
add("bolt","R","MF",[("Boltgun, Godwyn pattern",25),("Boltgun, Phobos pattern",28),("Bolt pistol, Ryza pattern",14)])
add("bolt","R","MF",[("Boltgun, Locke Mk IIb 'Spearhead' (Darktide)",26)])
add("bolt","R","MBF",[("Bolt-shotgun, 'Breacher' pattern (single-shot breech, loose bolt rounds; 1-2 shots a beat by recoil)",10)])
add("bolt","R","EF",[("Sororitas bolt pistol (Godwyn-De'az)",16),("Sororitas boltgun",30)])
add("bolt","R","B",[("Bolt pistol, rebored (unstable)",8)])
# Player designs (session 8): Astartes bolters. Too big for a human (DND_CODEX Part 8).
# X = epic/exotic (natural-20 only); L = legendary (natural 20, then a second d20 of 18-20).
add("bolt","X","BF",[("Astartes bolt carbine (Space Marine; human: braced only, -4)",55),("Astartes bolt rifle (Space Marine; human: braced only, -4)",60),("Astartes auto bolt rifle (Space Marine; human: braced only, -4)",65)])
add("bolt","L","BF",[("Astartes heavy bolt rifle (Space Marine; human: braced only, -4)",90),("Astartes heavy bolter (Space Marine; human: mounted only, -4)",120)])
# Officio Assassinorum gear (player-set: all epic or legendary). Rules: catalogue/assassinorum.md.
add("stub","X","BF",[("Macragge service pistol (Ultramarines; heavy stub, 12 rounds, laser/light module, compensator)",35)])
add("stub","X","BF",[("Exitus pistol (Vindicare; silent, +1; may self-destruct when first picked up)",60),("Exitus rounds: shield-breaker (each)",10),("Exitus rounds: turbo-penetrator (each)",10),("Exitus rounds: hellfire (each)",10)])
add("stub","L","BF",[("Exitus rifle (Vindicare; +3 aimed, no range or weather penalty)",150),("Neural shredder (Callidus; 10 m cone, CON save or two health steps)",180),("Executioner pistol (Eversor; bolt pistol + toxin needler)",150),("Needlespine blaster (Adamus; silent, ~200 m, +3 aimed, strings of 2; Temple venom darts)",140)])
add("melee","X","BF",[("Poison blades, concealed (Callidus; toxin, hidden on a search)",50)])
add("melee","L","BF",[("Phase sword (Callidus; C'tan blade, ignores armour and shields)",200),("Neuro gauntlet (Eversor; stun + CON save or two health steps)",160),("Nemesii blade (Adamus; +2 strike first and parry; power edge, solid hit two steps; can't be disarmed)",150)])
add("explosive","X","BF",[("Psyk-out grenade (Culexus; no powers for 2 turns in the burst)",20)])
add("gear","L","BF",[("Animus speculum (Culexus; pariah only)",250),("Venenum toxin kit (injectors and poison globes)",120)])
# --- Plasma / melta / flame ---
add("plasma","R","AF",[("Plasma SMG, 'Sol Spark' pattern (low-yield bolts; strings of 8, hits like a hellgun; 30 shots a standard cell; heat 1 per 6)",22)])
add("plasma","R","MAF",[("Plasma pistol, Ryza pattern",25),("Plasma gun, Mars pattern",30),("Plasma gun, Ryza pattern",32)])
add("plasma","U","MAF",[("Plasma cell",6)])
add("plasma","R","AF",[("Plasma repeater, 'Sol Furnace' break-action lever pattern (one plasma cell in the breech: 8 shots, 12 tuned; 2 lever actions a beat (shot or pump, any mix), up to 3 pumps for a charged shot, each pump uses a shot; held charge builds heat)",30)])
add("plasma","R","AF",[("Tuned plasma cell (12 shots, not 8)",10)])
add("plasma","R","AF",[("Plasma blaster, twin-cell 'Lumen' pattern (2 cells; chains up to 4; heat 1 per 4 shots; pistol punch)",35)])
add("plasma","R","MAF",[("Plasma pistol, 'Needle' pattern (compact, long barrel; slow heat: 1 per 4 shots; 12 shots a cell; lighter punch)",18)])
add("melta","R","MAFE",[("Meltagun (two steps through any armour inside ~15 m; any vehicle; 6 shots a canister)",35),("Inferno pistol (Sororitas; meltagun hit within 8 m, two steps; 6 shots a canister; heat vents at 2)",40)])
add("melta","U","MF",[("Melta charge (spare)",5)])
add("flame","U","MBEF",[("Flamer, Ryza pattern (~13 m gout, ~5 m wide; no roll to hit; 6 bursts a tank)",8),("Hand flamer",6),("Promethium canister",1),("Ecclesiarchy 'cleansing' flamer",9)])
add("flame","R","MF",[("Heavy flamer (~20 m gout; two steps in the ~6 m core; 8 bursts; STR 30+ to move)",20),("Incinerator (blessed fuel)",25)])
# --- Launchers / heavy ---
add("launcher","U","MF",[("Grenade launcher, stand-alone",5),("Grenade launcher, revolver-drum",8)])
add("heavy","C","MBF",[("Heavy belt stubber",4),("Heavy belt stubber, tripod",5)])
# Player design (Ash on Ostrava day 44): rules in catalogue/heavy.md.
add("heavy","R","MBF",[("Brute stubber, 'Bone'ead Deddog' pattern (brutes only, STR 50+; heavy belt stubber belts; strings of 8; recoil 1 on the move; -2 past ~30 m)",6)])
add("heavy","R","MBF",[("Twin-linked heavy belt stubber, 'Bullgryn' pattern (brutes only, STR 50+; strings of 16, -1 a shot, no sight; -3 suppression; belt box, 3 strings, 2 beats to seat)",12)])
add("ammo","C","MBF",[("Twin-linked belt box (two heavy belt stubber belts)",2)])
add("heavy","R","MF",[("Hellstrike launcher, 'Bone'ead' pattern (Ogryn; brutes only, STR 50+; one Valkyrie Hellstrike a shot, reload a beat; two steps through power armour, ~4 m blast; backblast)",30)])
# Ammo audit (Ash on Ostrava day 45): refills for guns whose ammo was missing. Exotics stay scarce on purpose.
add("ammo","U","B",[("Shock shells (box; Arbites combat shotgun)",1.5),("Subsonic stub rounds (box; Ironside Whisper)",0.75)])
add("ammo","R","B",[("Shock-round drum (50; Arbites riot SMG)",2)])
add("ammo","U","MF",[("Caseless stub rounds (box; Navy Gyre boarding SMG)",1),("Frag missile (missile launcher)",2)])
add("ammo","R","MF",[("Heavy bolter belt",10),("Autocannon shells (belt)",4),("Krak missile (missile launcher)",4)])
add("ammo","U","M",[("Mortar rounds (6)",2)])
add("ammo","U","MB",[("RPG rounds (2)",2)])
add("ammo","R","MA",[("Lascannon power pack",5)])
add("vehicle","R","MF",[("Valkyrie bolt-rocket reload (6 rockets)",12)])
add("explosive","U","MBF",[("Mining charge",2)])
add("ammo","C","B",[("Rivets (hopper of 20; rivet gun)",0.1),("Spare harpoon spear (sump harpoon; when a cable is cut)",0.2),("Pipe-bomb (pipe-bomb mortar or thrown)",0.1),("Vehicle battery (battery las: 15 shots; recharges at a coupling in ~2 hours)",0.5)])
add("ammo","R","MF",[("Hellstrike missile (Valkyrie or Bone'ead launcher)",8)])
add("heavy","U","MBF",[("Mortar with 6 rounds",12)])
add("heavy","R","MF",[("Heavy bolter, Guard pattern, 1 belt (crew-served; strings of 6; a hit +1 step; braced or tripod)",40),("Missile launcher (2 frag, 1 krak; one a beat; krak through power armour; backblast)",25),("Autocannon (strings of 3; two steps on a person, power armour on a solid hit; APCs; braced or tripod)",35),("Lascannon, man-portable (two steps on a person; 1 hull point; braced or tripod; 6-shot packs)",45),("Multilaser (crew)",30),("Rocket-propelled grenade tube (2 rounds)",10)])
# --- Explosives ---
add("explosive","C","MBF",[("Frag grenade",1),("Smoke grenade",1)])
add("explosive","U","MBF",[("Krak grenade",2),("Photon flash grenade",2),("Choke gas grenade",1.5),("Breaching charge (door blown in; ~2 m behind: a step and -2)",2),("Det-tape (5 m)",1),("Demolition satchel (~4 m blast, two steps; dive halves)",4),("Incendiary grenade",2)])
add("explosive","R","MAF",[("Melta bomb (planted on mag-clamps; 3 hull points; through anything)",6),("Plasma grenade",6),("Haywire grenade (machine-killer)",8),("Stun grenade (Arbites)",2.5)])
add("explosive","R","MAF",[("Plasma tripwire mine (laser trip, plasma-cell charge)",10)])
add("explosive","U","MBF",[("Thrown demo satchel with paired detonator (mag-clamp, throw or set; beeps when armed)",5)])
add("explosive","U","MBF",[("Air-frag 'blender' grenade (heavy shrapnel, 2-second fuse, ricochets)",2)])
add("explosive","R","BF",[("Phosphex canister (forbidden)",15),("Shrapnel mine",3)])
# --- Ammunition ---
add("ammo","C","MBF",[("Las pack",0.25),("Stub/auto rounds (box)",0.5),("Shotgun shells (box)",0.5),("Heavy belt stubber belt",1)])
add("ammo","U","MAF",[("Hot-shot pack (Guard)",1),("Hot-shot pack (Mechanicus pattern; one armour tier harder, 20 shots)",3),("Bolt rounds (10)",8),("Stubber drum magazine",1.5),("Man-stopper shells (box; armour-piercing slugs: one target, through carapace on a solid hit inside ~15 m)",1),("Dragon's breath shells (box; incendiary: shot at -1 on his next shot, hit -2; a raw 17+ sets him alight)",2),("Extended las pack",0.75),("Extended hot-shot pack",1.5)])
add("ammo","R","MF",[("Kraken-pattern bolt rounds (10, Astartes; through an APC's armour, +1 aimed past ~30 m)",20),("Hellfire shells (box; bio-acid: a hit that gets through, CON vs 10 or one more step)",4)])
add("ammo","U","MBF",[("Heavy belt stubber belt, hollow point (expanding: brutal on flesh and flak, carapace shrugs it)",2),("Heavy belt stubber belt, inferno (incendiary: a raw 17+ sets them alight)",3)])
add("ammo","R","MAF",[("Heavy belt stubber belt, tungsten-core (AP: through heavy carapace at any range)",6),("Heavy belt stubber belt, hellfire (bio-acid: a hit that gets through, CON vs 10 or one more step)",10)])
# --- Melee ---
add("melee","C","MB",[("Combat knife",0.25),("Bayonet",0.25),("Entrenching tool",0.25),("Trench club",0.25),("Cadian machete",0.5)])
add("melee","U","MBF",[("Navy cutlass",2),("Chainsword",6),("Chain axe",8),("Shock maul",7),("Mono-knife",3),("Krieg trench shovel (sharpened)",0.5),("Officer's sabre",3),("Chain knife",3),("Shock baton (Arbites)",4)])
add("melee","R","MAF",[("Power maul",25),("Power sword",30),("Power axe",30),("Power knife",15),("Chainsword, Lucius heavy",10),("Eviscerator (two-handed chainsword)",22),("Thunder hammer (damaged)",40)])
# Player design (session 8): plasteel throwing knives. Full rules in DND_CODEX Part 8.
add("melee","U","MBF",[("Combat chain-knife, 'Forge Gnaw' pattern (combat-knife frame, chain blade, spine motor, hilt lever; +1 strike first; chainsword bite)",3)])
add("melee","U","MBF",[("Injector stiletto, 'Forge Sting' pattern (straight stiletto blade with an injection channel; pommel vial, 1 dose; skeleton hilt, green cord wrap; throwable)",2)])
add("gear","U","BF",[("Injector vial: toxin (1 dose; CON save or drop a health step)",1),("Injector vial: paralytic (1 dose; CON save or can't move or act next beat)",1.5)])
add("gear","X","EF",[("Psy-ward amulet (blessed parchment; burns to take one hit that would hurt the wearer)",45)])
add("goods","R","B",[("Chaos ward-mark (cult charm; takes one hit, the god's way, at a price)",15)])
add("goods","R","B",[("Chaos psyker staff (cultist witch's focus; psyker only; touching it is dangerous)",25)])
add("goods","R","B",[("Chaos grimoire (forbidden book; the DM decides what it does; the Inquisition wants it)",12)])
add("explosive","U","B",[("Cult gas bottle (glass, plastek cage and sealed cap; shatters on impact; gas by cult: plague, rage, euphoria or visions)",1.5)])
add("melee","R","MAF",[("Power fist, Guard pattern (human-sized; through power armour; slow, +2 to block or parry it)",35)])
add("melee","X","BF",[("Astartes power fist (Space Marine; too big for a human hand: trade or trophy)",70),("Neo Scar scimitar (White Scars neophyte training blade, one-handed; ceramite edge, +1 strike first, no hilt)",45),("Fenrisian gift-blade (Space Wolf ceremonial longsword; pelt grip, gold mountain pommel)",55),("The 2nd Fist (Imperial Fists huntsman knife; plasteel, saw back, choil, gold guard, yellow grip)",30),("Blood Blade of Baal (Blood Angels trial short sword; ceramite, gold wing hilt, ruby blood drop, full tang)",45)])
add("melee","R","AF",[("Las-fist, 'Kasr Knuckle' pattern (power fist with a lasgun barrel and crystal; trigger in the fist; -3 to shoot, none point-blank)",40)])
add("melee","X","BF",[("Power claw, 'Forge Talon' pattern (four curved power blades; charge and expel into a stabbed target)",60)])
add("melee","R","F",[("Force wakizashi, 'Forge Veil' pattern (psyker only; skeleton grip, no guard; warp-shield intake, Perils 1-3 each beat)",35)])
add("melee","R","BF",[("Plasteel throwing knives, 'Callidus' pattern, wavy blade (set of 6; through carapace on a solid hit; wound -2 to treat)",4)])
add("melee","C","MB",[("Hive shank (scrap knife)",0.1),("Scrap throwing knives (set of 4)",0.4),("Combat axe, Rashad pattern (fast, light)",1)])
# Player design (Ash on Ostrava day 44): rules in catalogue/melee.md.
add("melee","C","B",[("Pipe pick (scrap war pick; two-handed; through carapace on a solid hit; the point snaps off in the plate on a d6 of 1)",0.25)])
add("melee","C","B",[("Railroad spike knife (scrap; +2 to hide; stab only; a hit forces CON 12 or the wound festers, -1 till cleaned)",0.1)])
add("melee","U","B",[("Syringe spike (scrap injector; long needle, stab only, no parry; 3 doses, one a hit)",0.75)])
add("melee","C","B",[("Scrap axe (hull-plate blade on a pipe; through flak on a solid hit; head shears on a natural 1)",0.2),("Heavy scrap axe (girder head on a pipe; two-handed, STR 25+; through flak, carapace on 18+; head flies off on a natural 1)",0.4)])
add("melee","C","B",[("Chain-flail (scrap; wraps a block or parry: next swing +1; disarms on a raw 17+)",0.3),("Rivet knuckles (rail plate; can't be disarmed; +2 to hide)",0.2),("Rivet knuckle spike attachment (stabs through flak; carapace on a raw 19-20)",0.1),("Saw-cleaver (scrap; +1 step on flesh and flak; sticks in carapace)",0.5)])
add("melee","C","MB",[("Grox-prod (farm shock prod; two-handed, long; CON 13 or stunned; 6 jolts)",1)])
add("kit","C","B",[("Cogitator shield (scrap; +2 block, half cover; sparks; one shock bash a fight; -1 DEX rolls)",1.5)])
add("kit","U","AMF",[("Mag-strip holster, small (pistols, knives; +2 first draw)",0.75),("Mag-strip holster, medium (carbines, machine pistols, swords; +2 first draw)",1),("Mag-strip holster, large (long guns, heavy blades; +2 first draw)",1.5)])
add("kit","R","AF",[("Compact power shield, 'Praesidium' pattern (folds to a buckler; on: +2 block, 3/4 cover, refractor from the front; 2 cells, 60 charge, 1 a beat and 1 a hit)",35)])
add("explosive","C","B",[("Fire bottle (scrap firebomb; ~15 m; 2 m pool, dive 12 or alight; dud on a d6 of 1)",0.1)])
add("explosive","R","AF",[("Sticky warp-shock grenade (Mechanicus; 3 s fuse; can't be thrown back; ~10 m warp shockwave: blown back and knocked flat, ~3 m also a step; daemons two steps)",25)])
add("melee","R","MAF",[("Thunder hammer, Crucis pattern (intact; heavy, slow; thunderclap: two steps and knocked flat)",50),("Power falchion (duelling blade)",28),("Omnissian power sword (Mechanicus)",32),("Transonic blades, paired (Skitarii)",30)])
# Player design (Ash on Ostrava day 44): rules in catalogue/melee.md.
add("melee","R","AEF",[("Relic blade, 'Thorian' pattern (two-handed ceramite greatblade; charge a beat: 3 swings as a power weapon, +1 step a hit; zealot champions and the Sororitas)",40)])
add("melee","R","A",[("Omnissian axe (Mechanicus power axe; cog head; +1 step on machines; +2 tech rolls for a tech-priest)",38)])
add("melee","R","AM",[("Hydraulic push axe, 'Forge Ram' pattern (two-handed; after a hit, punch: one armour tier more and +1 step, once a beat, 6 a canister; STR 30+)",12),("Pressure canister (hydraulic push axe, 6 punches)",0.5)])
add("melee","U","MF",[("Heavy war axe, 'Forge Gate' pattern (two-handed plasteel, double head: a missed or blocked swing returns at +1; spear butt +1 strike first; STR 30+)",8)])
add("melee","U","MF",[("Tactical hand axe, 'Fenris' pattern (light bearded plasteel axe; chains of 4; hook disarms on a raw 18+; throwable)",2)])
add("melee","U","MF",[("Tactical breaching axe, 'Forge Sapper' pattern (plasteel, full tang; one or two hands; +2 STR to force doors; can't break)",4)])
add("melee","R","BF",[("Great chain axe, 'Butcher' pattern (two-handed; through heavy carapace, power armour on 18+; +1 step on flesh; STR 30+)",18)])
add("melee","R","AF",[("Power odachi, 'Eversor' pattern (light curved ceramite blade, shredding teeth; power stud; one or two hands; CON 13 or a step more)",50)])
add("melee","R","AF",[("Seeker shurikens, Mechanicus pattern (4; folding plasteel stars; ~15 m; dig in on a hit, -1 till torn out; return on a miss)",8)])
add("melee","R","AF",[("Collapsing spear, 'Ordo Sicarius' pattern (folds to a forearm cylinder, +2 hide; reach +1 strike first; thrown ~20 m)",12)])
add("melee","R","F",[("Blaze force sword (psyker only)",45),("Blaze force greatsword (psyker only)",60)])
# Force weapons for every tier (Ash on Ostrava day 45): rules in catalogue/melee.md.
add("melee","C","B",[("Witch-knife (scrap; a psyker focus; +1 Perils trigger on charged powers)",5)])
add("melee","U","B",[("Scrap force sword (Catachan-style short sword with a crystal; psyker focus; burns daemons; +1 Perils trigger)",8)])
add("melee","U","M",[("Psykana force stave (sanctioned issue; through carapace on a solid hit; -1 Perils trigger)",20)])
add("melee","R","MF",[("Captain's force stave (gold-chased; through carapace on any hit; +1 power rolls; -1 Perils trigger; marks an officer)",40)])
add("melee","L","F",[("Librarius aide's stave (Astartes-forged gift; WIS 50+ psykers only; no charge, no Perils; hits as a power weapon)",150)])
add("melee","R","E",[("Blessed power maul (Ecclesiarchy)",28),("Sororitas power sword",32)])
add("melee","R","B",[("Assassin's mono-wire garrotte",6),("Needle-blade (toxin)",8)])
# --- Armour ---
add("armour","C","MB",[("Flak vest",0.5),("Flak armour set",1),("Flak helmet",0.25),("Rebreather (mouth and nose: immune to breathed gas)",0.5)])
add("armour","U","MBF",[("Carapace armour set",8),("Carapace chest plate",4),("Mesh armour (light, quiet)",5),("Boarding shield",4),("Void-suit, Navy (sealed, ~2 h air, mag-boots; counts as flak; a tear leaks)",4),("Hazard suit (plague-rated)",5),("Arbites carapace",10)])
add("armour","C","MB",[("Makeshift shield (wood and scrap; +1 block, 1/3 cover, breaks after 2-3 heavy hits)",1)])
add("armour","U","MBF",[("Forged shield (+2 block, half cover)",6)])
add("mod","U","MBF",[("Shield viewing slot (shoot a pistol through without losing cover)",1.5),("Shield spikes (charge shield-first: +3 on the charge, +1 shield melee after)",2)])
add("armour","R","MB",[("Arbitrator shield (Adeptus Arbites riot shield; +2 block, portable cover, pistol notch)",10)])
add("armour","R","MAF",[("Storm trooper carapace set",15),("Storm shield (power field)",30),("Refractor field",25),("Conversion field (damaged)",35),("Skitarii armour (augmetic fit)",18)])
# Player design (Ash on Ostrava day 45): rules in DND_CODEX, Iron halo (human pattern).
add("armour","L","AF",[("Iron halo, human pattern (field ring on a back or belt frame; stops what power armour stops, heavier hits on 5-6; 5 hits a beat)",150)])
add("armour","R","MF",[("Tempestus Scion helmet (rebreather, auspex; +2 Perception, +1 shooting)",25)])
# The back gun-scabbard / heavy sling mount folded into the carry system (the player, Ash on Ostrava day 52): DND_CODEX, Carry.
add("gear","U","MBF",[("Primary holster (carry gear: 1 primary across the back)",1),("Heavy harness (carry gear: 1 heavy weapon + 4 minis of its feed)",1)])
add("gear","C","MBF",[("Mag belt / bandolier (+4 packs or mags ready)",0.5),("Melee sheath / scabbard (fits the weapon)",0.25),("Belt side-pouch (2 grenades or small kit)",0.25),("Pistol holster (hip or chest)",0.25)])
add("armour","R","E",[("Sororitas power armour, damaged",50),("Rosarius (blessed field, small)",30)])
# --- Optics / sights / mods ---
add("mod","U","MBF",[("Reflex sight",3),("Telescopic sight (+2 long shots; -1 hip/snap and inside 15 m)",3),("Photo-visor (low-light)",2),("Magnoculars (+4 Perception past ~50 m)",1.5),("Weapon sling, padded",0.25),("Quick-draw holster",0.5),("Silencer (stub/auto; quieter; recoil -1; -1 quick-draw; fouls faster)",2),("Extended magazine (+50% shots)",1),("Bayonet lug kit",0.25),("Laser designator",3)])
add("mod","U","MBF",[("Pressure-pin safety (hair triggers: not drop-prone while pinned)",0.5),("Pistol drum, auto/machine pistol (2x shots; -1 quick-draw)",1),("Pistol drum, stub (2x shots; -1 quick-draw)",0.75),("Las drum, pistol double-cell (2x shots; -1 quick-draw)",1.5),("Laser sight (+1 hip within ~20 m or +1 after a swap within ~30 m; beam shows)",1.5),("Laser and lumen combo module",2),("Pistol reflex sight (+2 aimed pistol shots within ~30 m; -1 past 30 m)",2)])
add("mod","C","MB",[("Under-mount lumen",0.5),("Ergo grip sleeve (never slips; -2 to disarm you)",0.25)])
add("mod","U","MBF",[("Heavy foregrip (+2 aimed; misses -2; -1 swap)",1.5),("Handstop foregrip (+2 first shot; free swaps; -1 aimed)",1.5),("Heavy suppressor (stub/auto; near-silent; recoil -2; -1 quick-draw and swap; fouls faster)",3),("Compensator (recoil -2; +1 more after hits; -1 aimed)",2),("Tac rifle stock (+1 first, +1 aimed, -2 swap)",1.5),("Custom barrel, stub pistol/SMG (+1 aimed)",1.5)])
add("mod","U","MBF",[("Offset backup sight (cancels scope close penalty; -1 quick-draw)",1),("Low-light optic (no darkness penalty; flash blinds 1 beat)",2),("Match trigger (+1 aimed; -1 hip/snap)",1),("Hair trigger (+1 first shot; drop-prone unless pinned)",1),("Underslung shotgun, masterkey (1-2 blasts; -1 aimed)",3)])
add("mod","R","MAF",[("Underslung grenade launcher (one grenade shot; -1 aimed)",5)])
add("mod","C","MB",[("Burst limiter (recoil -1; strings max 3)",0.5),("Folding stock (+1 quick-draw; -1 aimed)",1),("Flash hider (no muzzle flash in the dark)",0.5),("Weighted grip (recoil -1; -1 quick-draw)",0.5)])
add("mod","C","MB",[("Ergo foregrip (+1 first shot only)",1),("Light rifle stock (+2 swap; -1 aimed)",1)])
add("mod","C","MBF",[("Bipod (+2 aimed braced or prone; a beat to set)",1.5)])
# Player designs (day 35): holo sight, grenade bandolier. Rules in catalogue/kit.md.
# The heartbeat scanner, arc calculator and blacklight tracking visor are CUSTOM (day 47: Tamsin's schematics;
# no trader carries them): not in the pools. See catalogue/attachments.md, Custom builds.
add("mod","U","MBF",[("Holo sight (+1 aimed within ~50 m; -1 hip shots)",2.5)])
add("gear","C","MBF",[("Grenade bandolier (+6 grenades ready; half-beat drum reload)",0.5)])
add("mod","U","MBF",[("Extended magazine kit, autogun or stub (+50% rounds)",1.5)])
# Day 47: flamer tanks and fuels (the player's ideas). Rules in catalogue/scrap.md.
add("ammo","U","MBF",[("Big flamer tank (twice the bursts; -1 dodges; bursts catch ~3 m)",2)])
add("ammo","R","ABF",[("Thermite fuel (a can; flamers: +1 step, through ceramite, power armour on a solid hit; half reach)",5)])
add("ammo","R","B",[("Cut phosphex (a can; forbidden: can't be beaten out, burns 2 beats; the ground burns)",20)])
add("ammo","U","BF",[("Sulphur fuel (a can; flamers: +1 step on a hit; choking fumes)",2)])
# Day 47: bows, quivers and arrows (the player's designs). Rules in catalogue/bows.md.
add("bow","C","BF",[("Recurve bow, 'Reedhawk' pattern (silent; strings of 2; -2 past ~40 m)",0.5)])
add("bow","U","BF",[("Compound bow, 'Hunter Kestrel' pattern (STR 30+; strings of 1; arrows a step further; +1 aimed)",2)])
add("kit","C","BF",[("Quiver (20 arrows)",0.25)])
add("ammo","C","BF",[("Scrap arrows (5; break on any armour; made from scrap)",0.05),("Metal arrows (10; dent flak; can break on carapace)",0.25)])
add("ammo","U","BF",[("Steel arrows (10; through flak; dent carapace)",0.5)])
add("ammo","C","MBF",[("Heavy stub rounds (crate; hand cannon, Orlock, Macragge calibre: flak at any range)",1)])
# Day 47: armour tiers, helmets and full helmets (the player, audit C14). Rules in catalogue/kit.md, Armour.
add("armour","U","MBF",[("Reinforced flak helmet",0.75),("Reinforced flak vest",2),("Reinforced flak set",3),("Carapace helmet (open)",1.5),("Carapace full helmet (-1 Perception without a lens)",3)])
add("armour","R","MF",[("Heavy carapace helmet (open)",3),("Heavy carapace full helmet (-1 Perception without a lens)",5),("Heavy carapace chest plate",8),("Heavy carapace set",14),("Ceramite-forged helmet (open)",5),("Ceramite-forged full helmet (-1 Perception without a lens)",8),("Ceramite-forged chest plate",12),("Ceramite-forged set",22)])
add("armour","C","MBF",[("Gas mask (whole face: immune to breathed gas, eyes covered; -1 Perception)",0.25)])
add("gear","C","MBF",[("Gas mask or rebreather filter (about an hour of heavy gas)",0.1)])
add("gear","C","MF",[("Void-suit air bottle (~2 hours)",0.5),("Void-suit patch kit (5 patches)",0.25)])
add("armour","R","AF",[("Conversion field (intact; blocks on 4-6 with a flash)",60)])
add("mod","U","MF",[("Range-finder magnoculars (+4 Perception past ~50 m; a called range gives +1 on the next shot past ~30 m)",3)])
add("gear","R","BF",[("Fitted chameleoline cloak (cut for one set of armour: the cloak's bonus over carapace or heavier)",25)])
add("gear","U","MF",[("Grapnel launcher (hook to ~30 m; winch 10 m a beat)",4)])
add("gear","U","MBF",[("Rappel harness (over any armour; down 10 m a beat, no penalty on shots)",1)])
add("explosive","U","MAB",[("Remote detonator (4 receivers; wires into any charge or trip wire; ~300 m)",1.5),("Detonator receiver (spare)",0.25)])
# Day 47: the player's street gear (burst pistol, derringer, tin-can bomb, cracker bundle, steak knife, taped flashlight).
add("stub","U","MBF",[("Burst pistol, \'Ironside Trice\' pattern (3-round bursts; 15-round mag; full slots)",2)])
add("stub","C","B",[("Holdout stub pistol, \'Cutpurse\' pattern (derringer: one round, +3 to hide)",0.25)])
add("explosive","C","B",[("Tin-can bomb (light it; ~3 m weak frag; the timing\'s off, duds on a 1)",0.1)])
add("explosive","C","B",[("Cracker bundle (firecracker flashbang: -2 within ~4 m; duds on 1-2)",0.1)])
add("melee","C","MB",[("Kitchen steak knife (no armour; bends, dulls after 5 hits)",0.05)])
add("mod","C","MB",[("Taped flashlight (a lumen on any gun; the beat\'s move to flick)",0.1)])
# Day 47: the las eco pack (the player's idea). Rules in catalogue/las.md.
add("ammo","C","MBF",[("Las eco pack (120 shots; weaker: flak shrugs it past ~15 m)",0.5)])
# Day 47: off-brand bolt rounds (the player's idea). Rules in catalogue/bolt.md.
add("ammo","C","BF",[("Off-brand bolt rounds (25; less pen: power armour shrugs them, a crit just one step)",2.5)])
add("ammo","R","BAF",[("Meltacore bolt rounds (10; through tank armour; +1 heat a string; +1 recoil)",25)])
add("ammo","U","MF",[("Storm bolt rounds (10; a near miss still hits; hits land like frags)",10)])
add("ammo","R","BF",[("Vengeance bolt rounds (5; +1 step against power armour; through APC armour; a natural 1 cooks off)",30)])
# Day 47: autocannon shells and multi-laser packs (DM's ideas, the player's OK). Rules in catalogue/heavy.md.
add("ammo","U","MF",[("Autocannon flak shells (belt; airborne: ignore -3, near misses clip; no extra step on the ground)",4)])
add("ammo","R","MAF",[("Autocannon penetrator shells (belt; through a tank's side or rear; +1 recoil)",8)])
add("ammo","U","MBF",[("Autocannon incendiary HE shells (belt; ~2 m splash, raw 17+ sets alight; no extra step)",5)])
add("ammo","R","AF",[("Overcharged multi-laser pack (one armour tier harder; 6 shots)",6)])
add("ammo","U","MF",[("Extended multi-laser pack (36 shots; -1 swapping)",4)])
# Day 47: lascannon packs (the player's ideas). Rules in catalogue/heavy.md.
add("ammo","U","MAF",[("Extended lascannon pack (10 shots; -1 swapping)",8),("Lascannon battery pack (40 shots; set down, the gunner stays within ~3 m)",15)])
add("ammo","R","AF",[("Mechanicus lascannon pack (a vehicle hit: 2 hull points; +1 heat a shot)",20)])
# Day 47: melta canisters (the player's ideas). Rules in catalogue/plasma.md.
add("ammo","U","MAF",[("Big melta canister (14 shots; -1 quick-draw and swapping)",8)])
add("ammo","R","BAF",[("Astartes melta canister (a hit on a vehicle: 2 hull points; -1 on the next melta shot)",15),("Mechanicus melta canister (3 steps inside ~8 m; -1 on the next melta shot; 4 shots)",12),("Incinerator canister (3 steps inside ~8 m, 2 hull points, sets alight; a crit: straight to Down; -2 next shot; 3 shots)",25)])
# Day 47: the ancient plasma cell (the player's idea). Rules in catalogue/plasma.md.
add("ammo","R","AF",[("Ancient plasma cell (through power armour on any hit, +1 step; 1 heat a shot; can't be refilled)",25)])
add("mod","R","ABF",[("Las auto-fire crystal (basic lasgun: strings up to 12; heat on 8+)",10)])
add("mod","U","MAF",[("Sweep emitter (multi-laser or las-LMG: one string across up to 3 abreast)",5)])
add("mod","U","MBF",[("Lumen foregrip (+1 first shot; a lumen with a free switch)",1.5)])
add("mod","U","MF",[("Floodbeam lumen (a powerful lumen: ~50 m beam; blinds -3; strobe)",3)])
# Day 47: the repeater crystal (bought for Brenner's Accatran, schematic 12). Rules in catalogue/kit.md.
add("mod","R","AF",[("Repeater crystal, las (strings up to 7; no chain bonuses in the string)",8)])
add("mod","U","MBF",[("Diamantine whetstone (any edged blade: +1 pierce for the next 2 hits; ~10 uses)",1)])
add("mod","R","MF",[("Underslung chain-bayonet (rifle-mounted chainsword)",10)])
add("mod","R","MAF",[("Range-finder sight (+1 shooting past ~30 m)",10),("Power weapon tuning kit (steadies the field; +1 parry; cell lasts twice as long)",12),("Shock-coil kit (any weapon: +1 on your next roll against a target you hit, +2 for heavy weapons; 6 charges a fight)",8)])
add("mod","R","MAF",[("Hot-shot conversion kit (lasgun)",5),("Overcharge capacitor (las)",8),("Mechanicus focusing lens",10),("Auto-targeter (augur sight)",12),("Heat-sink shroud (las)",4),("Chainsword teeth, adamantium (set)",12),("Motor housing, high-tolerance",9)])
# --- Gear / tech ---
add("gear","C","MB",[("Micro-bead",0.5),("Chrono",0.5),("Lumen (torch)",0.25),("Field rations (crate)",0.5),("Water purifier",0.5),("Rope (20 m)",0.25),("Lho-sticks (carton)",0.25),("Imperial Infantryman's Uplifting Primer",0.1)])
add("gear","U","MBF",[("Map-slate",1),("Auspex (hand)",6),("Vox-caster (manpack; ~50 km and orbit; relays beads)",5),("Flares (box of 10)",0.5),("Grav-chute",6),("Climbing rig and grapnel (20 m rope; climb 5 m a beat, -2 on shots)",1.5),("Demolitions kit / bag",1.5),("Large field pack",1),("Drag harness",0.5),("Multi-key / lockbreaker",2),("Cutting torch",3),("Med-kit (10 uses; Hurt to Fine outside a fight; +2 on plague saves)",3),("Stimm (dose)",0.5),("Antitoxin (dose)",1)])
add("gear","R","B",[("Spook (dose; wakes latent psychic power, Perils 1-6)",6)])
add("gear","C","B",[("Obscura (dose; hive narcotic, trade value)",0.5),("Spur (dose; ganger stimulant, +1 everything, early crash)",0.5)])
add("gear","U","MB",[("Kalma (dose; nerve calmer, fearless, -1 strike first)",1),("Morphia (dose; painkiller, one health step better)",1)])
add("gear","U","B",[("Onslaught (dose; two moves a turn, -2 shooting)",1.5)])
add("gear","R","AF",[("Glanding implant (needs an augmetic surgeon; one combat-drug effect a fight)",20)])
add("gear","R","MAF",[("Concentrated stimm (dose)",2),("Concentrated antitoxin (dose)",4),("Combat drug 'Frenzon', concentrated (+3 melee; backfire 1-2)",4)])
add("gear","R","MAF",[("SCIHU stim (knockout: coma 2-4 days; unwilling target needs a melee hit, CON 15+ resists; wake one health step better; lasting injuries heal in half the time)",4)])
add("gear","U","MB",[("Combat drug 'Quicksilver' (speed: +2 Athletics and moving)",1.5),("Combat drug 'Dead Shot' (focus: +2 shooting)",1.5),("Combat drug 'Frenzon' (rage: +2 melee)",1.5),("Combat drug 'Slaught' (reflexes: +2 strike first and dodge, +1 STR)",1.5),("Combat drug 'Adrenaline' (senses: +4 Perception, +1 shooting)",1.5)])
add("gear","R","MAF",[("Servo-skull, burner (built-in micro-flamer)",35)])
add("gear","U","B",[("Forged Munitorum ID chits",2),("Lock-picks, hive pattern",1),("Spoof-tag (fakes a transponder)",6),("Black-market data-slate",1)])
add("gear","R","MAF",[("Cogitator spike",4),("Servo-skull (utility, used)",20),("Servo-skull (medicae)",25),("Gun-skull (armed servo-skull; fires d20+3 a beat; eye feed)",30),("Bio-scanner (finds life within 30 m; +2 medic treatment up close)",8),("Psy-occulus (warp detector, 50 m; strength and direction)",15),("Jump pack (Guard pattern)",30),("Jump pack, Kasrkin pattern",45),("Chameleoline cloak (+5 hide in the dark, +2 moving; reflects in bright light; over flak)",12),("Medicae servitor (old)",30)])
add("gear","R","E",[("Purity seal (blessed)",2),("Aquila rosary",1),("Reliquary fragment",10),("Blessed sacred oils (flask)",2),("Vial of shrine water",1)])
# --- Augmetics ---
add("augmetic","U","AB",[("Augmetic eye (basic)",8),("Augmetic hand (basic)",8),("Respirator implant",6)])
add("augmetic","R","A",[("Augmetic arm, Mechanicus",20),("Subdermal armour",25),("Augmetic legs (pair)",30),("Mind-impulse link",22)])
# Player pick (session 9): blessed incense grenade. Rules in catalogue/explosives.md.
add("explosive","R","E",[("Blessed incense grenade (5 m holy smoke, 3 beats: warp things -2 and burn; allies +2 vs fear)",4)])
# Player pick (session 9): vox-jammer grenade. Rules in catalogue/explosives.md.
add("explosive","R","AF",[("Vox-jammer grenade (30 m, 3 beats: all vox and data-links dead, both sides)",5)])
add("explosive","R","MAF",[("Spec flash grenade (impact; room ~8 m blinded and deafened 1 beat: -3 shots, no block or parry; anyone looking at it 2 beats, -6)",3)])
# Player pick (session 9): web grenade. Rules in catalogue/explosives.md.
add("explosive","U","MF",[("Web grenade, Arbites pattern (3 m; webbed: no moving, -2; harmless)",2)])
# Player design (session 9): psyker overload grenade. Rules in catalogue/explosives.md.
add("explosive","R","AF",[("Psyker overload grenade (psykers in 5 m roll: 1-10 down 3 beats then Badly hurt; 11-17 bleed, no powers 2 beats)",10)])
# Player design (session 9): hand scanner. Rules in catalogue/kit.md.
add("gear","R","AF",[("Hand scanner, Ordo pattern (threat level of one person or object up close)",12)])
# Player design (session 9): one-handed officer's thunder hammer. Rules in catalogue/melee.md.
add("melee","R","MAE",[("Thunder hammer, one-handed officer's pattern (stagger; thunderclap once a fight)",45)])
# Player designs (session 9): Catachan weapons. Rules in catalogue/kit.md.
add("explosive","U","MBF",[("Thumper (Catachan break-action grenade launcher; one round a beat; never jams)",3)])
add("melee","U","MBF",[("Catachan butcher knife (mercury-filled; hits like a short sword)",1.5)])
add("stub","R","MF",[("Catachan shotgun (semi-auto 16-gauge, 8-round tube, chains of 4)",6)])
add("ammo","R","MF",[("Catachan mercury shells, 16-gauge (box of 10; poison on a flesh hit)",0.5)])
# Player design (session 9): augmetic eyes. Full rules in catalogue/kit.md.
add("augmetic","R","AF",[("Bionic eye (+1 aimed; face recognition)",15),("Sensor eye (+2 sight; scanner; +2 scanned/long shots)",22),("Shooting eye (+2 long, +3 aimed; gun-link HUD)",30)])
add("augmetic","R","MA",[("Commissar eye (flash-proof; infrared; +1 shots; tactical scan; data sync)",40)])
add("kit","U","M",[("Helm pict-capture (brass helm lens + belt spool; records a day; live feed to linked HUD eyes)",1)])
add("augmetic","X","AF",[("Champion eye (all eye features; +5 shots and sight)",90)])
# --- Salvage / parts ---
add("salvage","C","MBA",[("Scrap metal (crate)",0.5),("Plasteel ingot",2)])
add("salvage","U","ABF",[("Ceramite plate",3),("Servo-motor",3),("Machine-core",6),("Mechanicus sacred oils (flask)",1),("Spare coupling (Mechanicus)",2),("Power cell (station)",0.5),("Adamantium shard",6)])
add("salvage","R","A",[("Cogitator relic",12),("Machine-spirit core (old weapon)",15),("Promethium crucible charge",10)])
# --- Vehicle / ship ---
add("vehicle","U","MF",[("Valkyrie multilaser charge pack",3),("Valkyrie fuel (load)",2),("Chimera spare track section",3)])
add("vehicle","R","MF",[("Valkyrie bolt-rocket pods, pair (6 rockets that burst into bolt rounds)",35)])
add("heavy","R","MF",[("Las-cannon, medium tripod emplacement (man-portable lascannon punch; +2 a shot; a beam a beat on a coupling or battery)",35)])
add("vehicle","R","MF",[("Valkyrie rocket pod (the pod ~4 TV and 2 Hellstrikes loaded; reloads 8 TV a missile)",20),("Valkyrie heavy bolter door-guns (pair)",45),("Void-shield emitter (salvage)",40),("Augur array (small ship)",30)])
# --- Luxury / trade goods ---
add("goods","C","BFE",[("Amasec (case)",2),("Recaff (sack)",0.5)])
add("goods","U","BF",[("Spire wine (case)",2),("Off-world spice",3),("Noble's signet (fence)",4),("Silk bolt",2),("Grox-hide leather",1)])
add("goods","R","BF",[("Gemstones (pouch)",10),("Ancient coin hoard",15)])

# --- Exotic: only on a natural 20 ---
add("exotic","X","BFAEM",[
 ("Ork 'shoota' (confiscated, crude, loud)",3),("Ork 'choppa' (crude cleaver)",2),("Eldar shuriken pistol (1 magazine)",40),
 ("Eldar shuriken catapult (no ammo)",35),("Tau pulse carbine (half charge)",35),("Tau pulse rifle (no charge)",30),
 ("Kroot rifle (bladed stocks)",12),("Dark Eldar splinter pistol (poison, 1 mag)",35),("Necron gauss flayer fragment (inert)",50),
 ("Archeotech laspistol (Dark Age, unknown maker)",60),("Astartes combat knife (Space Marine)",15),("Astartes bolt pistol (huge, heavy)",45),
 ("Sororitas inferno pistol (no charge)",30),("Needle pistol (noble's, 6 darts)",20),
 ("Digital weapon ring (one shot, Jokaero)",60),("Webber (Mechanicus, rare)",20),("Arc rifle (Skitarii)",25),
 ("Radium carbine (Skitarii, toxic)",20),("Volkite serpenta (Dark Age pistol)",70),("Grav-pistol (no charge)",55),
 ("Ork 'burna' (flamer, leaks)",8),("Genestealer cult mining laser (heavy)",15),("Hrud fusil (temporal, unstable)",50),
 ("Squat plasma axe (heirloom)",45),("Inquisitorial hexagrammic ward",25),("Tarot of the Emperor (deck, psychic)",30),
 ("Xenos crystal shard (Eldar, warm)",40),("Rogue Trader's warrant fragment (forged)",20),("Mechadendrite (single, salvage)",15),
])
json.dump(I, open("pools.json","w"), indent=1)
print(len(I), "items")

# --- Enemy loot pools (session 8, player-set) ---
# What each enemy type carries when killed or looted. Rolled per enemy by roll_enemy.py.
# Each slot lists (item, rarity). "Found or made" items are homemade or scavenged
# pieces that only enemies carry; they can have quirks.
E = {
 "cultist": {
  "weapon": [("Pipe rifle (scrap)","C"),("Rattler (scrap SMG)","C"),("Junk shotgun (scrap double-pipe)","C"),("Nailer (scrap scattergun)","C"),("Torch-thrower (scrap flamer)","C"),("Rivet gun (scrap)","U"),("Battery las (scrap)","U"),("Sump harpoon (scrap)","U"),("Bolt-pipe (scrap, one bolt round)","R"),("Autogun, Agripinaa","C"),("Stub automatic","C"),("Stub revolver","C"),("Autopistol","C"),("Lasgun, Kantrael M36 (stolen)","C"),
             ("Scrap autogun with drum","U"),("Sawn-off shotgun","U"),("Hive-gang 'scattergun'","U"),("Lasgun, Lucius No.98 (stolen)","U"),
             ("Hellgun, Ryza pattern (stolen Guard issue)","R"),("Flamer, Ryza pattern (stolen)","R")],
  "melee":  [("Hive shank (scrap knife)","C"),("Trench club","C"),("Cadian machete","C"),("Scrap throwing knives (set of 4)","C"),("Pipe pick (scrap war pick)","C"),("Railroad spike knife","C"),("Chain-flail (scrap)","C"),("Scrap axe","C"),("Heavy scrap axe","C"),("Rivet knuckles","C"),("Saw-cleaver","C"),
             ("Chain knife","U"),("Combat axe, Rashad pattern","U"),("Chainsword","U"),("Needle-blade (toxin)","R")],
  "armour": [("Rags, no armour","C"),("Flak vest","C"),("Gas mask / rebreather","C"),("Flak armour set","U"),("Carapace chest plate (stolen)","R")],
  "extra":  [("Nothing","C"),("Frag grenade","C"),("Fire bottle (scrap)","C"),("Black candles and chalk","C"),("Crude iron cult amulet","C"),("Stimm (dose)","U"),
             ("Combat drug 'Frenzon' (dose)","U"),("Choke gas grenade","U"),("Cult gas bottle (gas of their god)","U"),("Cult prayer-book","R")],
  "found":  [("Cult-forged blade (crude, sharp; +1 vs flesh, breaks on a natural 1)","U"),("Jury-rigged autogun (fires full chains; jams on a 1-2)","U"),
             ("Pipe-bomb (frag, short fuse; a natural 1 goes off in hand)","U"),("Cult gas bottle x2 (gas of their god)","U"),("Stolen officer's laspistol","U"),
             ("Desecrated chainsword (spiked, roars; -1 to parry with it)","R"),("Krak grenade (stolen)","R"),("Plasma pistol, Ryza pattern (stolen, slow-filled cell)","R"),("Chaos grimoire (forbidden book)","R"),("Chaos ward-mark (takes one hit, the god's way)","R")],
 },
 "raider": {
  "weapon": [("Pipe rifle (scrap)","C"),("Rattler (scrap SMG)","C"),("Junk shotgun (scrap double-pipe)","C"),("Nailer (scrap scattergun)","C"),("Torch-thrower (scrap flamer)","C"),("Rivet gun (scrap)","U"),("Battery las (scrap)","U"),("Sump harpoon (scrap)","U"),("Bolt-pipe (scrap, one bolt round)","R"),("Autogun, Agripinaa","C"),("Autopistol","C"),("Stub automatic","C"),("Combat shotgun, pump","C"),
             ("Ganger's chain-fed autopistol","U"),("Hive-gang 'scattergun'","U"),("Auto-revolver, 'Hammerfall' pattern, stub barrel","U"),("Braced autogun (heavy barrel)","U"),
             ("Hand cannon, 'Magnum Six' pattern","U"),("Ripper gun / drum-fed shotgun","R"),("Heavy belt stubber","R")],
  "melee":  [("Hive shank (scrap knife)","C"),("Combat knife","C"),("Combat axe, Rashad pattern","C"),("Scrap throwing knives (set of 4)","C"),("Pipe pick (scrap war pick)","C"),("Railroad spike knife","C"),("Chain-flail (scrap)","C"),("Scrap axe","C"),("Heavy scrap axe","C"),("Rivet knuckles","C"),("Saw-cleaver","C"),
             ("Chain knife","U"),("Shock baton (Arbites, stolen)","U"),("Mono-knife","U"),("Chain axe","R")],
  "armour": [("Leathers, no armour","C"),("Flak vest","C"),("Flak armour set","U"),("Mesh armour (light, quiet)","U"),("Arbites carapace (stolen)","R")],
  "extra":  [("Nothing","C"),("Frag grenade","C"),("Fire bottle (scrap)","C"),("Lho-sticks (carton)","C"),("Lock-picks, hive pattern","U"),("Combat drug 'slaught' (dose)","U"),
             ("Combat drug 'Quicksilver' (dose)","U"),("Stimm (dose)","U"),("Forged Munitorum ID chits","R")],
  "found":  [("Bolted-together drum autogun (heavy; +1 suppression, -1 from the hip)","U"),("Spiked knuckle-duster blade","U"),("Speedloader and spare Hammerfall cylinder","U"),
             ("Demo satchel (stolen)","U"),("Silenced stub pistol","R"),("Auto-revolver, 'Hammerfall' pattern, long barrel","R"),("Bolt pistol, rebored (unstable)","R")],
 },
 "pirate": {
  "weapon": [("Pipe rifle (scrap)","C"),("Rattler (scrap SMG)","C"),("Junk shotgun (scrap double-pipe)","C"),("Nailer (scrap scattergun)","C"),("Torch-thrower (scrap flamer)","C"),("Rivet gun (scrap)","U"),("Battery las (scrap)","U"),("Sump harpoon (scrap)","U"),("Bolt-pipe (scrap, one bolt round)","R"),("Combat shotgun, pump","C"),("Autopistol","C"),("Stub revolver","C"),("Lascarbine, Accatran Mk IV","C"),
             ("Combat shotgun, semi-auto","U"),("Auto-revolver, 'Hammerfall' pattern, long barrel","U"),("Heavy laspistol","U"),("Las-scattergun 'shotlas'","U"),
             ("Ripper gun / drum-fed shotgun","U"),("Boltgun, Godwyn pattern (stolen)","R"),("Plasma pistol, Ryza pattern (stolen)","R")],
  "melee":  [("Navy cutlass","C"),("Combat knife","C"),("Boarding axe","C"),("Officer's sabre","U"),("Chainsword","U"),("Shock maul","U"),("Power knife","R"),("Power sword (taken from a captain)","R")],
  "armour": [("Deck coat, no armour","C"),("Flak armour set","C"),("Void-suit, Navy (patched)","U"),("Boarding shield","U"),("Carapace armour set","R")],
  "extra":  [("Nothing","C"),("Frag grenade","C"),("Amasec (bottle)","C"),("Grav-chute","U"),("Spoof-tag (fakes a transponder)","U"),
             ("Off-world spice","U"),("Gemstones (pouch)","R"),("Breaching charge","R")],
  "found":  [("Twin-barrel boarding pistol (2 shotgun shells, one beat to reload)","U"),("Weighted grapple-cutlass","U"),("Captain's flintlock-pattern las pistol (ornate; +1 on single shots)","U"),
             ("Melta bomb (stolen)","R"),("Refractor field (salvaged, flickers)","R"),("Plasteel throwing knives, 'Callidus' pattern (set of 6)","R")],
 },
}
E["traitor"] = {
  "weapon": [("Lasgun, Kantrael M36","C"),("Lasgun, Lucius No.98","C"),("Lascarbine, Accatran Mk IV","C"),("Autogun, Agripinaa","C"),
             ("Infantry autogun, 'Columnus' pattern","U"),("Hellgun, Ryza pattern","U"),("Lasgun, Accatran Mk XIV","U"),("Combat shotgun, semi-auto","U"),
             ("Hellgun, Accatran (compact)","R"),("Lasgun, 'Kasr Duet' twin-focus pattern","R")],
  "melee":  [("Bayonet (fixed)","C"),("Combat knife","C"),("Entrenching tool","C"),("Cadian machete","C"),
             ("Krieg trench shovel (sharpened)","U"),("Chain knife","U"),("Chainsword","U"),("Power knife","R")],
  "armour": [("Flak armour set","C"),("Flak vest and helmet","C"),("Carapace chest plate","U"),("Carapace armour set","U"),("Storm trooper carapace (looted)","R")],
  "extra":  [("Nothing","C"),("Frag grenade","C"),("Spare las packs (3)","C"),("Smoke grenade","C"),("Stimm (dose)","U"),
             ("Krak grenade","U"),("Ration pack and lho","C"),("Defaced regimental insignia","U")],
  "found":  [("Officer's laspistol","U"),("Bolt pistol, Godwyn-Deaz (officer, few rounds)","R"),("Hot-shot packs (2)","U"),
             ("Shotgun with the eagle scratched off","U"),("Plasma pistol, Ryza pattern (taken from a dead officer)","R"),("Melta bomb","R"),
             ("Commissar's power sword (trophy)","R")],
}
# Commoners (player-set, Ash on Ostrava day 45): a militia of ordinary people. Rules in bestiary/commoners.md.
E["commoner"] = {
  "weapon": [("Pipe rifle (scrap)","C"),("Junk shotgun (scrap double-pipe)","C"),("Stub revolver","C"),("Combat shotgun, pump","C"),("Pump shotgun, \'Harrow\' pattern","C"),("Service stub pistol, \'Steadfast\' pattern","C"),("Pocket revolver, \'Trinity\' pattern","C"),("Holdout stub pistol, \'Cutpurse\' pattern","C"),("Hunting rifle, \'Solid Stag\' pattern","C"),
             ("Hunting stub rifle (old, iron sights)","C"),("Sawn-off shotgun","C"),
             ("Autogun, Agripinaa (old militia issue)","U"),("Stamped submachine gun, 'Munitorum Mk I' pattern","U"),("Lever-action stub rifle, 'Ironside Frontier' pattern","U"),("Hunting stub rifle with an old scope","U"),
             ("Lasgun, Lucius No.98 (PDF surplus)","R"),("Submachine gun, 'Ironside Locust' pattern","R")],
  "melee":  [("Farm tool: pitchfork, sickle or billhook","C"),("Hive shank (scrap knife)","C"),("Scrap axe","C"),("Machete","C"),("Grox-prod (farm shock prod)","C"),
             ("Trench club","C"),("Combat knife","U"),("Tactical breaching axe, 'Forge Sapper' pattern","U"),("Chainsword (an old militia officer's)","R")],
  "armour": [("Work clothes, no armour","C"),("Padded work jacket","C"),("Flak vest","U"),("Old PDF flak armour set","U"),("Cogitator shield (scrap)","U"),
             ("Carapace chest plate (a family heirloom)","R")],
  "extra":  [("Nothing","C"),("Fire bottle (scrap)","C"),("Lho-sticks","C"),("Field dressing","C"),("Family aquila charm","C"),
             ("Frag grenade (old PDF stock)","U"),("Stimm (dose)","U"),("Militia vox-bead","U")],
  "found":  [("Grandfather's laspistol (old, kept clean)","U"),("Box of hunting rounds","U"),("A blessed icon from the chapel","U"),
             ("PDF lasgun with three packs","R"),("Mining charge (farm demolition)","R")],
}

# Specialist kits (player-set, session 8): rolled on 16-20 on the enemy's role d20.
# Each role: (main kit, rarity) options; the specialist also rolls armour and an extra.
SPEC = {
 "cultist": {
  "sniper":      [("Long-las, Mezoa (stolen) + laspistol","U"),("Scoped autogun + stub revolver","C"),("Vraks-pattern sniper autorifle","R")],
  "grenadier":   [("Bag of 4 frags + autopistol","C"),("4 pipe-bombs + stub revolver","C"),("Grenade launcher (stolen) + 6 frag rounds","R")],
  "heavy":       [("Heavy belt stubber + 2 belts","U"),("Braced autogun with drum","C"),("Heavy bolter, Guard pattern (stolen, 1 belt)","R")],
  "assassin":    [("Silenced stub pistol + mono-knife","U"),("Needle-blade (toxin) + throwing knives","U"),("Garrotte + chain knife","C")],
  "flamer":      [("Hand flamer + 1 canister","U"),("Flamer, Ryza pattern (stolen) + 2 canisters","R"),("Promethium sprayer (homemade; short reach, leaks on a 1)","C")],
  "demolitions": [("Demo satchel + detonator","U"),("3 krak grenades (stolen)","R"),("Mining charges x2 + stub pistol","C")],
  "medic":       [("Med-kit + 3 stimms + autopistol","C"),("Cult 'blessings' (stimms and drugs) + knife","C")],
  "leader":      [("Chainsword + laspistol (cult preacher)","U"),("Desecrated chainsword + autopistol","U"),("Bolt pistol (stolen) + power knife","R")],
  "psyker":      [("Witch: rogue psyker, crude staff + knife (warp power; Perils on a natural 1)","C"),("Witch with a witch-knife and a stub pistol (scrap focus; +1 Perils trigger)","C"),("Witch with a Chaos psyker staff + knife (fire, lightning, force; Perils 1-3 a beat)","U")],
 },
 "raider": {
  "sniper":      [("Scoped autogun + autopistol","C"),("Long-las, Mezoa + heavy laspistol","U"),("Vraks-pattern sniper autorifle","R")],
  "grenadier":   [("Bandolier of 4 frags + 2 smoke + autopistol","C"),("Grenade launcher + 6 rounds","U")],
  "heavy":       [("Heavy belt stubber + 2 belts","U"),("Ripper gun / drum-fed shotgun","U"),("Bolted-together drum autogun","C")],
  "assassin":    [("Silenced stub pistol + mono-knife","U"),("Throwing knives + chain knife","C"),("Needle-blade (toxin)","R")],
  "flamer":      [("Hand flamer + 1 canister","U"),("Flamer + 2 canisters","R")],
  "demolitions": [("Demo satchel + detonator","U"),("Breaching charges x2","U"),("Melta bomb (stolen)","R")],
  "medic":       [("Med-kit + 3 stimms + autopistol","C"),("Combat drugs (slaught, Quicksilver) + stimm","U")],
  "leader":      [("Gang boss: chain axe + hand cannon","U"),("Hammerfall long barrel + chainsword","U"),("Bolt pistol, rebored + power knife","R")],
  "breacher":    [("Boarding shield + sawn-off shotgun","U"),("Combat shotgun, semi-auto + shock baton","U")],
 },
 "pirate": {
  "sniper":      [("Long-las, Mezoa + laspistol","U"),("Scoped lascarbine + stub revolver","C"),("Long-las, Helbore","R")],
  "grenadier":   [("Bag of 4 frags + 2 smoke + autopistol","C"),("Grenade launcher + 6 rounds","U")],
  "heavy":       [("Heavy belt stubber + 2 belts","U"),("Ripper gun / drum-fed shotgun","U"),("Multi-laser, man-portable","R")],
  "assassin":    [("Silenced stub pistol + mono-knife","U"),("Plasteel throwing knives, 'Callidus' (set of 6) + cutlass","R"),("Garrotte + combat knife","C")],
  "flamer":      [("Hand flamer + 1 canister","U"),("Flamer + 2 canisters","U")],
  "demolitions": [("Breaching charges x2 + pump shotgun","U"),("Demo satchel + detonator","U"),("Melta bomb","R")],
  "medic":       [("Ship's surgeon: med-kit, 3 stimms, autopistol","C"),("Med-kit + antitoxin + laspistol","U")],
  "leader":      [("Pirate captain: power sword + heavy laspistol","R"),("Bosun: chainsword + Hammerfall long barrel","U"),("Officer's sabre + boarding pistol","C")],
  "breacher":    [("Boarding shield + combat shotgun, semi-auto","U"),("Boarding shield + shock maul","U"),("Void-suited boarder: boarding axe + shotgun","C")],
  "vox":         [("Vox-caster + spoof-tag + autopistol","U"),("Auspex + lascarbine","U")],
 },
}
SPEC["traitor"] = {
  "sniper":      [("Long-las, Mezoa + laspistol","U"),("Scoped lasgun + laspistol","C"),("Long-las, Helbore","R")],
  "grenadier":   [("Grenade launcher + 6 frag, 2 krak rounds","U"),("Bag of 4 frags + 2 kraks + lasgun","C")],
  "heavy":       [("Heavy belt stubber + 2 belts (two-man team)","U"),("Heavy bolter, Guard pattern (two-man team)","R"),("Braced autogun, 'Graia' pattern","C")],
  "plasma gunner": [("Plasma gun, Mars pattern (slow-filled cell) + laspistol","R"),("Meltagun + laspistol","R"),("Hellgun with hot-shot packs","U")],
  "flamer":      [("Flamer, Ryza pattern + 2 canisters","U"),("Hand flamer + lasgun","U")],
  "demolitions": [("Demo satchel + detonator + lasgun","U"),("Breaching charges x2 + 2 kraks","U")],
  "medic":       [("Med-kit + 3 stimms + laspistol","C"),("Med-kit, antitoxin, 2 stimms + lascarbine","U")],
  "leader":      [("Renegade sergeant: chainsword + laspistol","U"),("Renegade officer: power sword + bolt pistol","R"),("Renegade sergeant: shotgun + combat knife","C")],
  "vox":         [("Vox-caster + lascarbine (calls in the rest)","U"),("Vox-caster + auspex + laspistol","U")],
}
# Shared roles added (player-set): rogue psyker, breacher, vox/auspex for every type;
# plasma gunner for raiders and pirates too.
PSY = [("Rogue psyker: crude staff + knife (unsanctioned; basic warp powers, Perils 1-3 a beat)","C"),("Rogue psyker: scrap force sword + autopistol (psyker focus; +1 Perils trigger)","U"),("Rogue psyker with a stolen force staff (stronger powers, Perils 1-3 a beat)","R")]
BREACH = [("Boarding shield + sawn-off shotgun","U"),("Combat shotgun, semi-auto + shock baton","U"),("Breaching charge + pump shotgun","C")]
VOX = [("Vox-caster + autopistol (calls in the rest)","U"),("Auspex + lascarbine (sees through walls)","U")]
PLASMA = [("Plasma pistol, Ryza pattern (slow-filled cell) + autopistol","R"),("Plasma gun, Mars pattern (stolen, rushed cell)","R"),("Hot-shot hellgun","U")]
for k in ("raider","pirate","traitor"): SPEC[k].setdefault("psyker", PSY)
for k in ("cultist","traitor"): SPEC[k].setdefault("breacher", BREACH)
for k in ("cultist","raider"): SPEC[k].setdefault("vox", VOX)
for k in ("raider","pirate"): SPEC[k].setdefault("plasma gunner", PLASMA)
# Traitor elites: traitor storm troopers, renegade Inquisition kill-teams. Rolled with
# the elite weights (common 25 / uncommon 50 / rare 25) every time.
E["traitor_elite"] = {
  "weights": {"C": 25, "U": 50, "R": 25},
  "weapon": [("Hellgun, Ryza pattern","C"),("Hellgun, Accatran (compact)","C"),("Hot-shot volley gun","U"),("Lasgun, 'Kasr Duet' twin-focus pattern","U"),
             ("Boltgun, Godwyn pattern","R"),("Plasma gun, Mars pattern","R"),("Combat shotgun, 'Breach Sweeper' duckbill pattern","U")],
  "melee":  [("Combat knife","C"),("Chain knife","C"),("Chainsword","U"),("Shock maul","U"),("Power knife","U"),("Power sword","R")],
  "armour": [("Storm trooper carapace","C"),("Storm trooper carapace and Scion-pattern helmet","U"),("Storm trooper carapace with a refractor field","R")],
  "extra":  [("Frag and krak grenades","C"),("Hot-shot packs (3)","C"),("Photon flash grenade","U"),("Stimm and med-kit","U"),
             ("Melta bomb","R"),("Grav-chute","U"),("Ordo seal (forged or stolen)","R")],
  "found":  [("Hellpistol","U"),("Bolt pistol with a full magazine","U"),("Inferno pistol","R"),("Refractor field","R"),
             ("Psy-ward amulet (stolen from the Ordo)","R"),("Power fist, Guard pattern","R")],
}
SPEC["traitor_elite"] = {
  "sniper":      [("Long-las, Helbore + hellpistol","U"),("Hot-shot long-las with range-finder","R")],
  "grenadier":   [("Grenade launcher with krak and frag + hellgun","U"),("Melta bombs x2 + hellgun","R")],
  "heavy":       [("Heavy bolter (two-man team)","U"),("Multi-laser, man-portable","U"),("Lascannon, man-portable (two-man team)","R")],
  "plasma gunner": [("Plasma gun, Mars pattern (proper cell) + hellpistol","U"),("Meltagun + hellpistol","U")],
  "flamer":      [("Heavy flamer","U"),("Flamer + hand flamer","U")],
  "demolitions": [("Demo satchels x2 + detonator","U"),("Breaching charges x3 + melta bomb","R")],
  "medic":       [("Medicae kit, concentrated stimms + hellpistol","U")],
  "leader":      [("Renegade storm-trooper captain: power sword + plasma pistol","R"),("Renegade Interrogator: bolt pistol + power sword + forged rosette","R"),("Sergeant: chainsword + hellpistol","U")],
  "vox":         [("Vox-caster + auspex + hellgun","U")],
  "breacher":    [("Storm shield + bolt pistol","R"),("Boarding shield + duckbill shotgun","U")],
  "psyker":      [("Renegade sanctioned psyker: force staff + laspistol","R")],
  "assassin":    [("Needle pistol + mono-knife","U"),("Needle rifle + power knife","R")],
}
# Heavy gunner (player-set): one soldier carrying a heavy gun, like Morcant. Traitor
# "heavy" stays the two-man team, renamed; cultists, raiders and pirates' heavies
# were already one-man.
for k in ("traitor","traitor_elite"):
    SPEC[k]["heavy team"] = SPEC[k].pop("heavy")
SPEC["traitor"]["heavy gunner"] = [("Heavy belt stubber + 2 belts, carried","C"),("Braced autogun, 'Graia' pattern","C"),("Ripper gun / drum-fed shotgun","U"),("Las-box, 'Kasr Barr' light las-LMG","R")]
SPEC["traitor_elite"]["heavy gunner"] = [("Las-box, 'Kasr Barr' light las-LMG","U"),("Hot-shot volley gun","U"),("Heavy belt stubber with drum mag, carried","C"),("Multi-laser, man-portable, carried","R")]
# Jumper (player design, Ash on Ostrava session 9): all five types.
SPEC["commoner"] = {
  "leader":      [("Headman: stub revolver and a loud voice","C"),("Militia captain: old PDF officer's laspistol + chainsword","U")],
  "medic":       [("Lay healer: field dressings, two stimms, a prayer book","C")],
  "sniper":      [("Hunter: hunting stub rifle with an old scope","C"),("Hunter: Ironside Frontier lever-action","U")],
  "heavy gunner":[("Braced autogun, 'Graia' pattern","U"),("Old heavy belt stubber from the PDF armoury, 1 belt","R")],
  "grenadier":   [("Bag of 4 fire bottles + stub revolver","C"),("2 mining charges + pump shotgun","U")],
  "tracker":     [("Herder: grox-prod and a hunting rifle","C")],
  "beast handler":[("3 farm hounds + pump shotgun","C")],
  "brute":       [("Big farmhand: heavy scrap axe or a sledgehammer","C")],
  "zealot":      [("Preacher: a blessed icon, a stub pistol, the crowd behind him","C")],
  "vox":         [("Militia vox-caster + autogun","U")],
}
SPEC["cultist"]["jumper"] = [("Scrap jump pack (homemade; sputters on a 1) + chain axe","C"),("Stolen grav-chute rigged to hop + autopistol + machete","U")]
SPEC["raider"]["jumper"] = [("Scrap jump pack + boarding axe + stub pistol","C"),("Stolen Guard jump pack + chainsword","U")]
SPEC["pirate"]["jumper"] = [("Boarders' lift pack + cutlass + autopistol","U"),("Boarders' lift pack + combat shotgun","U")]
SPEC["traitor"]["jumper"] = [("Guard jump pack (stolen) + lasgun","U"),("Guard jump pack + autogun","C")]
SPEC["traitor_elite"]["jumper"] = [("Kasrkin-pattern jump pack + hellgun","R"),("Kasrkin-pattern jump pack + hot-shot lascarbine","U")]
# Duelist (player design, Ash on Ostrava session 9): all five types.
SPEC["cultist"]["duelist"] = [("Stub revolver + machete","C"),("Autopistol + chainsword","U")]
SPEC["raider"]["duelist"] = [("Two-handed boarding axe + stub pistol","C"),("Great cleaver + laspistol","U"),("Chain glaive (two-handed) + autopistol","R")]
SPEC["pirate"]["duelist"] = [("Naval cutlass + autopistol","C"),("Naval sabre + flintlock-pattern las pistol","U")]
SPEC["traitor"]["duelist"] = [("Officer's sabre + laspistol","C"),("Power sword (stolen) + bolt pistol","R")]
SPEC["traitor_elite"]["duelist"] = [("Chainsword + hot-shot laspistol","U"),("Power sword + bolt pistol","R")]
# Arbitrator (player-set, Ash on Ostrava day 44): a fallen Arbites enforcer, traitor elites only. Rules in bestiary/roles.md.
SPEC["traitor_elite"]["arbitrator"] = [("Arbitrator: suppression shield + shock maul + stub revolver, Arbites carapace","C"),("Arbitrator: Arbites combat shotgun (shock shells) + cyber-mastiff, Arbites carapace","U"),("Arbitrator: power maul + suppression shield + web pistol, Arbites carapace","R")]
# Commander, fighter pilot (renamed from pilot, session 9), spotter, tracker, zealot (player picks, Ash on Ostrava session 9).
for k,(cmd,spot,trk,zel) in {
 "cultist": ([("Laspistol + chain knife (cult planner)","C")],[("Magnoculars + autogun","C")],[("Hound leash + shotgun","C"),("Scope-autogun + knife","C")],[("Chainsword + stub pistol, screaming","C"),("Flamer-torch + icon","U")]),
 "raider": ([("Bolt pistol (stolen) + chainsword, the boss","U")],[("Auspex + lasgun","U")],[("Long-las + hunting knife","U"),("Trophy-hung autogun + machete","C")],[("Two-handed axe, prayer-scrawled","C")]),
 "pirate": ([("Ornate las pistol + sabre, the captain's eye","U")],[("Auspex + laspistol","U")],[("Void-hunter's scoped autogun","U")],[("Boarding axe + autopistol, chanting","C")]),
 "traitor": ([("Laspistol + map-slate, officer","C")],[("Magnoculars + lasgun","C")],[("Scout's long-las + knife","U")],[("Chainsword + laspistol, preacher","U")]),
 "traitor_elite": ([("Hot-shot laspistol + command vox","U"),("Bolt pistol + power sword, officer","R")],[("Auspex + hellgun","U"),("Range-finder magnoculars + hot-shot lascarbine","U")],[("Scout's hellgun + knife","U")],[("Power maul + bolt pistol, fanatic","R"),("Chainsword + hellpistol, fanatic","U")]),
}.items():
    SPEC[k]["commander"]=cmd; SPEC[k]["spotter"]=spot; SPEC[k]["tracker"]=trk; SPEC[k]["zealot"]=zel
for k,pil in {"raider":[("Scav-rigged gunship keys + stub pistol","U")],"pirate":[("Assault boat pilot: flight suit + autopistol","U")],"traitor":[("Chimera driver: laspistol","C"),("Valkyrie pilot (deserted): flight suit + laspistol","R")],"traitor_elite":[("Valkyrie pilot: flight suit + hot-shot laspistol","U")]}.items():
    SPEC[k]["fighter pilot"]=pil
for k in ("cultist","raider","pirate"):
    SPEC[k]["heavy gunner"] = SPEC[k].pop("heavy")
# Heavy team for raiders and pirates too; berserker for every type (player-set).
SPEC["raider"]["heavy team"] = [("Heavy belt stubber on a tripod (two-man team)","C"),("Autocannon, salvaged (two-man team)","R"),("Mortar with 6 rounds (two-man team)","U")]
SPEC["pirate"]["heavy team"] = [("Heavy belt stubber on a tripod (two-man team)","C"),("Heavy bolter, stolen (two-man team)","R"),("Multi-laser on a deck mount (two-man team)","U")]
BERSERK = {
  "cultist": [("Great chain axe, Butcher pattern + 2 doses of Frenzon (roaring)","R"),("Chain axe + 4 doses of Frenzon (frothing, chanting)","U"),("Cleaver and spiked club + 3 doses of slaught","C"),("Chainsword + 4 doses of Frenzon","U"),("Eviscerator + 5 doses of Frenzon","R")],
  "raider":  [("Chain axe + 3 doses of slaught","U"),("Two hive shanks + 4 doses of Frenzon","C"),("Spiked knuckle-duster blades + 3 doses of Frenzon","C"),("Chainsword + 5 doses of slaught","R")],
  "pirate":  [("Boarding axe + 3 doses of slaught","C"),("Chain axe + 4 doses of Frenzon","U"),("Two cutlasses + 3 doses of Frenzon","C"),("Power axe + 4 doses of slaught","R")],
  "traitor": [("Chainsword + 3 doses of Frenzon (a broken penal trooper)","U"),("Sharpened trench shovel + 3 doses of slaught","C"),("Chain axe + 4 doses of Frenzon","U")],
  "traitor_elite": [("Power axe + 4 doses of concentrated Frenzon","R"),("Chainsword and power knife + 4 doses of Frenzon","U"),("Eviscerator + 5 doses of Frenzon","R")],
}
for k,v in BERSERK.items(): SPEC[k]["berserker"] = v
# New roles (player-set, session 8): brute, icon bearer, beast handler, tech-adept,
# infiltrator, enforcer, bomb zealot, gunslinger, chem-doctor, bodyguard.
# Behaviour and rules for every role: bestiary/roles.md.
NEW = {
 "brute": {
  "cultist": [("Mutant brute: huge rusted cleaver, slab of scrap armour","C"),("Mutant brute: chained engine-block flail","U"),("Mutant brute: two-handed eviscerator","R")],
  "raider":  [("Brute: sledgehammer and a door for a shield","C"),("Brute: chain axe in each hand","U"),("Brute: stolen Ogryn ripper gun and a club","R")],
  "traitor": [("Renegade Ogryn: ripper gun and slab shield","U"),("Renegade Ogryn: grenadier gauntlet","R"),("Penal brute: maul and a stolen trench club","C")],
  "traitor_elite": [("Renegade Ogryn bodyguard: power maul and slab shield","R"),("Renegade Ogryn: heavy belt stubber, carried","U")],
 },
 "icon bearer": {
  "cultist": [("Cult icon: a chalk gate on a pole of bones + autopistol","C"),("Daemon-touched icon that whispers + chain knife","R"),("God-banner of stitched skin + stub revolver","U")],
  "raider":  [("Gang banner of trophies + autopistol","C"),("War-horn and skull standard + chain knife","U")],
  "pirate":  [("Captain's black flag on a boarding pike + heavy laspistol","C"),("Brass ship's icon + cutlass","U")],
  "traitor": [("Defaced regimental colours + laspistol","C"),("Traitor icon of the eight-pointed star + chainsword","U")],
  "traitor_elite": [("Fallen company colours, the old honours burned + bolt pistol","U"),("Their regiment's real standard, stolen + power sword","R")],
 },
 "beast handler": {
  "cultist": [("Handler with 4 mutant hounds + goad and autopistol","C"),("Handler with 4 warp-hounds (daemon-touched) + whip","R")],
  "raider":  [("Handler with 4 fighting dogs + stub revolver","C"),("Handler with 4 chained mutant beasts + shock prod","U")],
  "pirate":  [("Handler with 2 void-rats the size of dogs + autopistol","C"),("Handler with a cyber-mastiff (stolen Arbites) + shotgun","U")],
  "traitor": [("Dog-handler with 2 war dogs + lasgun","C"),("Handler with 2 cyber-mastiffs + laspistol","U")],
  "traitor_elite": [("Handler with 2 cyber-mastiffs + hellpistol","U"),("Handler with 3 cyber-mastiffs + hellgun","R")],
 },
 "herder": {
  "cultist": [("Herder with a goad-staff + stub revolver, driving their god's herd (roles.md, Herder)","C"),("Herder with a bell or horn on a pole + autopistol, driving their god's herd (roles.md, Herder)","U")],
 },
 "tech-adept": {
  "cultist": [("Heretek: scrap-built auto-turret, cutting torch, autopistol","U"),("Heretek: daemon-bound vox-jammer + servo-arm","R")],
  "raider":  [("Tech-scav: deployable stubber turret + lock-breaker","U"),("Tech-scav: vox jammer + multi-key + autopistol","C")],
  "pirate":  [("Ship's mechanic: door-locker, auto-turret, laspistol","U"),("Ship's mechanic: cutting torch, spoof-tags, shotgun","C")],
  "traitor": [("Renegade enginseer: auto-turret, repair kit, lasgun","U"),("Renegade enginseer: vox jammer, servo-skull, laspistol","R")],
  "traitor_elite": [("Renegade tech-priest: heavy auto-turret, servo-arm, hellpistol","R"),("Combat engineer: vox jammer, auspex, demo charge, hellgun","U")],
 },
 "infiltrator": {
  "raider":  [("Infiltrator: silenced stub pistol, mono-knife, dark rags","U"),("Infiltrator: crossbow-quiet needle pistol, garrotte","R")],
  "traitor": [("Infiltrator: silenced stub pistol, combat knife, chameleoline scraps","U"),("Infiltrator: suppressed Solid Warden autogun, knife","U")],
  "traitor_elite": [("Infiltrator: suppressed autopistol, power knife, chameleoline cloak","R"),("Infiltrator: needle rifle, mono-knife, chameleoline cloak","R"),("Infiltrator: suppressed Solid Warden autogun, knife, cloak","U")],
 },
 "enforcer": {
  "traitor": [("Renegade commissar: bolt pistol and chainsword, greatcoat","U"),("Enforcer: laspistol and power maul, the old Commissariat cap","U")],
  "traitor_elite": [("Fallen commissar: bolt pistol, power sword, carapace greatcoat","R"),("Enforcer: plasma pistol and chainsword","R")],
 },
 "bomb zealot": {
  "cultist": [("Bomb zealot: vest of mining charges, a dead-man's grip","C"),("Bomb zealot: promethium tanks strapped on, a flare","U"),("Bomb zealot: a stolen melta bomb on a chest rig","R")],
  "raider":  [("Bomb-runner: a captured hiver, charges chained to their chest","C"),("Bomb-runner: a gang coward in a vest of pipe-bombs","C"),("Bomb-runner: a prisoner wired with a stolen krak charge","U")],
  "pirate":  [("Bomb-runner: a captured deckhand with mining charges lashed on","C"),("Bomb-runner: a crew coward in a promethium-tank harness","C"),("Bomb-runner: a prisoner with a melta bomb strapped to their back","R")],
 },
 "gunslinger": {
  "raider": [("Gunslinger: two Hammerfall stub revolvers","U"),("Gunslinger: two autopistols","C"),("Gunslinger: Headhunter autogun","U"),("Gunslinger: Solid Warden autogun","C")],
  "pirate": [("Gunslinger: two heavy laspistols","U"),("Gunslinger: two Hammerfall long revolvers","C"),("Gunslinger: Kasr Sprinter long-las","U"),("Gunslinger: semi-auto shotgun","C")],
  "traitor": [("Gunslinger: two Kantrael laspistols","C"),("Gunslinger: two heavy laspistols","U"),("Gunslinger: Mezoa long-las","C"),("Gunslinger: Ryza hellgun (stolen Guard issue)","U"),("Gunslinger: two Hammerfall stub revolvers","C"),("Gunslinger: two plasma pistols","R"),("Gunslinger: two autopistols","C"),("Gunslinger: Accatran Mk XIV recon lasgun (short, fast)","U"),("Gunslinger: Agripinaa autogun","C")],
  "traitor_elite": [("Gunslinger: two hellpistols","U"),("Gunslinger: two Nocturne Ember heavy laspistols","R"),("Gunslinger: Kasr Duet twin-focus lasgun","R"),("Gunslinger: bolt pistol and a duelling laspistol","R")],
 },
 "chem-doctor": {
  "cultist": [("Plague-doctor: rot-stimms, 3 doses of slaught, a jar of the god's 'medicine', autopistol","U"),("Chem-witch: injector stiletto (paralytic), drug satchel, heretic charms","R"),("Chem-doctor: syringe spike loaded with 3 doses of the god's 'medicine', drug satchel, stub pistol","U")],
  "raider":  [("Chem-doc: 4 stimms, 3 combat drugs, injector stiletto, autopistol","C"),("Chem-doc: concentrated stimms, Frenzon, a forbidden tonic, laspistol","U"),("Chem-doc: syringe spike (3 doses of slaught), stimms, autopistol","U")],
  "pirate":  [("Ship's chem-doc: stimms, slaught, Quicksilver, a heretic cure-all, shotgun","C"),("Chem-doc: concentrated stimm, injector stiletto (toxin), ward-mark","U")],
 },
 "bodyguard": {t: [("Bodyguard: boarding shield and shock maul","C"),("Bodyguard: heavy carapace, combat shotgun and a shield","U"),("Bodyguard: storm shield and power maul","R")] for t in ("cultist","raider","pirate","traitor","traitor_elite")},
 "ogryn": {
  "cultist": [("Ogryn: slab shield and a spiked club","C"),("Ogryn: ripper gun, chains wrapped round its fists","U"),("Ogryn: a cult-forged maul and a chain of skulls","U")],
  "raider":  [("Ogryn: slab shield and power maul (stolen)","U"),("Ogryn: ripper gun and a girder","C"),("Ogryn: grenadier gauntlet","R")],
  "pirate":  [("Ogryn: slab shield and boarding maul","C"),("Ogryn: ripper gun","U"),("Ogryn: grenadier gauntlet","R")],
  "traitor": [("Ogryn: slab shield and power maul","U"),("Ogryn: ripper gun","C"),("Ogryn: grenadier gauntlet","R"),("Ogryn: Hellstrike launcher, Bone'ead pattern, and 2 missiles","R"),("Ogryn: twin-linked heavy belt stubber, Bullgryn pattern, and a spare box","U")],
  "traitor_elite": [("Ogryn bone'ead: slab shield and power maul","U"),("Ogryn: ripper gun with a bayonet","U"),("Ogryn: grenadier gauntlet","R")],
 },
}
for role, per in NEW.items():
    for t, kits in per.items(): SPEC[t][role] = kits
for k in E: E[k]["specialists"] = SPEC[k]
json.dump(E, open("enemies.json","w"), indent=1)
print(len(E), "enemy pools")
