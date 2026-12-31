"""Roll an enemy group's roles and gear, from enemies.json.

Usage: python3 roll_enemy.py TYPE COUNT [WEALTH] [GOD] [team=NAME]
       python3 roll_enemy.py wealth TYPE   (roll a faction's wealth at mission start)
  TYPE:  cultist, raider, pirate, traitor (renegade Guard), traitor_elite
         (traitor storm troopers, renegade Inquisition teams), commoner (a militia of
         ordinary people; Poor, Steady, or Good in rich places), ork (day 55; bestiary orks.md: poor column, big and
         strong, bad shots; its specialists always take their preset kit and their class's armour, one at most for every 5 orks; add wild for
         the caveman kind: spears, hides, no tech),
         tyranid (day 55; bestiary tyranids.md; tyranids.py: broods of bugs, no wealth, kit or loot)
         necron (day 55; bestiary necrons.md; necrons.py: half numbers, living metal, no wealth or loot; add asleep for a tomb that hasn't woken)
         votann (the Leagues of Votann, the Kin, day 55; bestiary votann.md; votann.py: teams of 5, they talk first, they keep a grudge, no wealth; add prospect or guild)
         genestealer (the Genestealer Cults, day 55; bestiary genestealers.md; genestealers.py: teams of 5, half of them under the floor, no wealth; add nest or garrison)
         drukhari (the Dark Eldar, day 55; bestiary drukhari.md; drukhari.py: raids for captives, teams of 5, no wealth; add cult or coven)
         eldar (day 55; bestiary eldar.md; eldar.py: few, fast, teams of 5, no wealth; add corsair for the pirates)
         tau (day 55; bestiary tau.md; tau.py: teams of 5, issue kit, no wealth; add kroot or farsight)
  WEALTH: poor, steady, good, rich, wealthy (the faction's level, rolled d100 at mission
         start; default steady, traitors good)
  COUNT: how many enemies in the group (a named enemy alone: 1)
  GOD:   cultists only: khorne, nurgle, slaanesh, tzeentch, undivided (default random)
  role=NAME: force every member into one specialist role (underscores read as spaces); a bounty hunter crew is a
         special team now: team=bounty (day 54)
  team=NAME: force a named special team (part of its name, e.g. team=moebian), when the story
         already says who they are; it uses TYPE's pool but the team's bonuses and units.
Team units (player-set, day 47): when a special team's member rolls grunt, a d6: 1-2 makes them one of
  the team's own units instead (factions.py "units"; the bestiary entry says how they fight); 3-6 a
  regular grunt. A team with no units listed yet gets its list the first time it shows up.

Role, one d20 per enemy (player-set, session 8):
  1-15  grunt: a coin flip (traitors 75/25) makes them RANGED (main gun + melee backup)
        or MELEE (melee weapon + a sidearm or nothing)
  16-20 specialist: a random role from this type's list (sniper, grenadier,
        heavy, assassin, flamer, demolitions, medic, leader, and so on)
Specialists: a coin flip (player-set, day 47): PRESET, the role's own kit (and 1 in 4 also has a melee backup),
or RANDOM: the role's desired weapon is GUARANTEED, drawn from the role's own list by wealth (role_weapons.py: any
sniper rifle for a sniper, any flamer for a flamer, anything quiet for an assassin, a med-kit for a medic), and his
off weapon is random (a gun, sidearm or melee weapon from the type's lists). Roles that ARE their kit (ogryn, herder, heavy team, mortar team, bomb zealot, psyker, beast handler, mutant
charger) and any Ogryn kit always take the whole preset. Ogryn kits get Ogryn stats (STR 60-80), whatever the role.
Every enemy also rolls armour and one extra. THE LEADER ROLL (the player, day 48): anyone who rolls the
best armour tier their league can get rolls a d20: 1-16 keeps it, 17-19 one tier better, 20 one tier better and
rolls again (it can pass the league's best; it stops at heavy adamantium). Gear is weighted
common 70 / uncommon 25 / rare 5.

Better-armed, one open d20 for the group:
  1-8 none; 9-10 one; 11-12 two; 13-14 three; 15-16 four; 17-18 five; 19+ six (capped at the group);
  natural 19-20 (on the die itself, never from bonuses) ELITE TEAM: everyone rolls one rarity step better
  (common 25 / uncommon 50 / rare 25) and each carries a 'found or made' item.
A natural 20 means one of them carries and uses a rare weapon or gear in the fight (rare roll 1;
the looting d20 afterwards is rare roll 2, for stashed items; DND_CODEX Part 8, Loot).
No per-book bonuses (removed by the player, session 9): later books bring more
enemies and smarter tactics, not bigger numbers.
Fight stats (player-set, session 9): each enemy rolls STR and DEX levels (1-100) in
its type's range; +1 to rolls per full 10. A specialist gets +5 levels in the stat
its role uses; a special team gets +5 levels to both.
Faction wealth (player-set, session 9): rolled d100 once per mission or world (or the
first meeting with that faction there). Cultists, raiders, pirates, orks: 1-30 Poor, 31-60
Steady, 61-80 Good, 81-95 Rich, 96-100 Wealthy. Traitors and traitor elites (Good and up):
1-50 Good, 51-85 Rich, 86-100 Wealthy. Commoners (player-set, day 45; never past Good): 1-50 Poor, 51-90 Steady,
91-100 Good. Gear C/U/R: Poor 80/20/0 (found items never rare,
lots of scrap guns), Steady 70/25/5 (some scrap), Good 55/35/10, Rich 40/45/15 and
Wealthy 25/50/25 (armour one tier better). Epic items: each enemy of a Rich faction has a
2% chance, of a Wealthy faction 5%, to carry one (no Assassinorum gear). An elite team is
one level richer.
Gun condition (player-set, session 9): cultists and raiders Dirty or Neglected, pirates and orks Dirty,
traitors Clean (codex Part 8, Gun condition and jams).
Skitarii (player-set, session 9): a traitor or traitor-elite tech-adept rolls a second d20;
18-20 makes it a corrupted Skitarius (kind d6: 1-3 Ranger, 4-5 Vanguard, 6 Sicarian).
Blessed cultists: "blessed" is one of the cultist specialist types. A cultist who
rolls specialist and draws "blessed" rolls the role d20 again: grunt or
specialist as normal; if specialist, draw a type again; drawing "blessed" a
second time makes them a blessed grunt
(wh40k_gear/catalogue/heretic.md, Blessed cultists).
Attachments (player-set, day 47): every weapon an enemy carries (guns and melee) rolls a d100 for an attachment
or a special ammo load: poor 20%,
steady 25%, good 30%, rich 40%, wealthy 50%, special teams +10%; a hit picks one that fits (rarity by wealth;
custom parts are the enemy smith's own version) and rolls again. The list and the rules: attachments.py and
catalogue/attachments.md.
Carry (the player, Ash on Ostrava day 52; DND_CODEX Part 8, Gear rules, Carry; carry.py): after his weapons, gear and
  attachments, every person rolls CARRY GEAR (d4 pieces, -1 poor, +1 rich or wealthy, each a d20 on the carry table; a heavy
  harness for a heavy gun and a shield strap for a shield come automatically), then AMMO (d4 spare mags, cells or packs a gun,
  each a mini; shotgun shells 30 to a mini), then a RANDOM ITEM (a d12 for its type, 11-12 food; the DM picks the item), then the FIT:
  base carry (1 primary in hand, 2 minis in pockets) plus the carry gear; whatever doesn't fit is DROPPED, and it says so.
Icon weapons (the player, Ash on Ostrava day 52; DND_CODEX Part 8, Gear rules, Icon weapons): when a person's MAIN weapon is
  picked (a ranged grunt's gun, a melee grunt's melee weapon, a team unit's weapon, a specialist's role weapon or preset
  kit; a role whose weapon is no gun or blade, like a med-kit, checks his off weapon), an open d100: 1-2 (rich 1-3,
  wealthy 1-4, special teams +2) is an ICON: the main weapon is rerolled from the same list and that's the Icon. It
  gets 4 to 7 attachments (d4 + 3, the main slots first; the player, day 56), always has a finish, and the DM gives it a name and a story (** ICON line).
Finish (the player, day 52; codex Gear rules, Finish): every gun or blade he carries, 25% on a d100 (an Icon always): a
  d10 for the type (++ FINISH line, with the weapons): a free extra slot, never an attachment slot; story only.
  Roll order: weapons (the Icon check on the main weapon) and gear, carry gear, ammo, random item, fit, traits
Food on a body (the player, day 54; DND_CODEX Part 8, Loot, Food on a body; carry.py): the random item's 11-12, in a
  pocket; a cultist's food is UNTESTED (the DM rolls the taint hidden at looting, by how deep he is).
  (finishes print with the weapons; roll_ally.py prints the traits last).
Special teams (player-set): before the fight, 2d20 added; 31-40 means the group is
a named special team of this type (factions.py; bestiary/): +5 STR and DEX levels, +1 on other rolls,
armour one tier better, +3 to the better-armed d20, and half their guns are the
team's favoured weapons. Their look and tactics are in the bestiary.
"""
import json, random, re, sys, os
here = os.path.dirname(os.path.abspath(__file__))
LEVELS = ["poor", "steady", "good", "rich", "wealthy"]
if "tyranid" in [a.lower() for a in sys.argv[1:3]]:  # the swarm carries nothing: its own roller (the player, day 55)
    sys.path.insert(0, here)
    import tyranids
    if sys.argv[1].lower() == "wealth": sys.exit("tyranids have no wealth: they carry nothing")
    tyranids.main(sys.argv[2:])
    sys.exit()
if any(a.lower() in ("votann", "kin") for a in sys.argv[1:3]):  # they talk first, and they keep a list: their own roller (day 55)
    sys.path.insert(0, here)
    import votann
    if sys.argv[1].lower() == "wealth": sys.exit("the Leagues of Votann have no wealth roll: they all carry good gear")
    votann.main(sys.argv[2:])
    sys.exit()
if any(a.lower() in ("genestealer", "genestealers", "gsc") for a in sys.argv[1:3]):  # one mind, under your feet: their own roller (day 55)
    sys.path.insert(0, here)
    import genestealers
    if sys.argv[1].lower() == "wealth": sys.exit("the Genestealer Cults have no wealth roll: they carry what the mine and the garrison had")
    genestealers.main(sys.argv[2:])
    sys.exit()
if any(a.lower() in ("drukhari", "dark_eldar", "darkeldar") for a in sys.argv[1:3]):  # they want you alive: their own roller (day 55)
    sys.path.insert(0, here)
    import drukhari
    if sys.argv[1].lower() == "wealth": sys.exit("the Dark Eldar have no wealth roll: everything they carry is good")
    drukhari.main(sys.argv[2:])
    sys.exit()
if "eldar" in [a.lower() for a in sys.argv[1:3]]:  # few, fast, gone: its own roller (the player, day 55)
    sys.path.insert(0, here)
    import eldar
    if sys.argv[1].lower() == "wealth": sys.exit("eldar have no wealth roll: everything they carry is good")
    eldar.main(sys.argv[2:])
    sys.exit()
if any(a.lower() in ("necron", "necrons") for a in sys.argv[1:3]):  # living metal, half numbers: its own roller (the player, day 55)
    sys.path.insert(0, here)
    import necrons
    if sys.argv[1].lower() == "wealth": sys.exit("necrons have no wealth: nothing they carry stays behind")
    necrons.main(sys.argv[2:])
    sys.exit()
if "tau" in [a.lower().replace("'", "") for a in sys.argv[1:3]]:  # issue kit, teams of 5: its own roller (day 55)
    sys.path.insert(0, here)
    import tau
    if sys.argv[1].lower() == "wealth": sys.exit("the T'au have no wealth roll: everyone is issued the same good kit")
    tau.main(sys.argv[2:])
    sys.exit()
WEIGHTS = {"poor": {"C": 80, "U": 20, "R": 0}, "steady": {"C": 70, "U": 25, "R": 5}, "good": {"C": 55, "U": 35, "R": 10},
           "rich": {"C": 40, "U": 45, "R": 15}, "wealthy": {"C": 25, "U": 50, "R": 25}}
if len(sys.argv) > 1 and sys.argv[1].lower() == "wealth":  # roll a faction's wealth at mission start
    t = (sys.argv[2] if len(sys.argv) > 2 else "cultist").lower()
    d = random.randint(1, 100)
    if t.startswith("traitor"):
        lvl = "good" if d <= 50 else "rich" if d <= 85 else "wealthy"
    elif t.startswith("common"):
        lvl = "poor" if d <= 50 else "steady" if d <= 90 else "good"
    else:
        lvl = "poor" if d <= 30 else "steady" if d <= 60 else "good" if d <= 80 else "rich" if d <= 95 else "wealthy"
    print(f"{t} faction wealth: d100 {d} = {lvl.upper()}")
    sys.exit()
E = json.load(open(os.path.join(here, "enemies.json")))
kind = (sys.argv[1] if len(sys.argv) > 1 else "cultist").lower()
count = int(sys.argv[2]) if len(sys.argv) > 2 else 5
forced_team = [a.split("=", 1)[1].lower() for a in sys.argv[3:] if a.lower().startswith("team=")]
forced_role = [a.split("=", 1)[1].lower().replace("_", " ") for a in sys.argv[3:] if a.lower().startswith("role=")]  # day 53
rest = [a for a in sys.argv[3:] if not a.isdigit() and a.lower() not in LEVELS and not a.lower().startswith("team=") and not a.lower().startswith("role=")]  # an old BOOK number is accepted and ignored
given = [a.lower() for a in sys.argv[3:] if a.lower() in LEVELS]
level = given[0] if given else ("good" if kind.startswith("traitor") else "steady")
if kind.startswith("traitor") and LEVELS.index(level) < 2: level = "good"  # traitors are Good and up
if kind == "commoner" and LEVELS.index(level) > 2: level = "good"  # commoners are never past Good
wild = kind == "ork" and "wild" in [a.lower() for a in rest]  # wild orks (the player, day 55: 'caveman style'; orks.md, How they got here)
if wild:
    rest, level = [a for a in rest if a.lower() != "wild"], "poor"
    O = E["ork"]
    keep = lambda rows, *names: [r for r in rows if any(x in r[0] for x in names)]
    hide = "Flak 'Ide, layers of it (reinforced flak), bone and tusks sewn on"
    E["ork"] = dict(O, weapon=[["Ork throwing spear 'Stikka'", "C"], ["Ork hand cannon 'Slugga'", "U"]], sidearm=[["Ork throwing spear 'Stikka'", "C"]],
                    melee=keep(O["melee"], "'Stabba'", "Lil Choppa", "cleaver 'Choppa'", "Slasha", "Head-smasha", "Big Choppa", "Smasha'", "Grabba Stikk", "Uge Choppa"),
                    armour=keep(O["armour"], "Rags", "Studded", "Flak 'Ide"), extra=keep(O["extra"], "Nothing", "teef", "beer", "Squig on", "Angry squig"),
                    found=[["Lucky skull (an ork takes one headshot on it, then it splits)", "U"], ["Frag grenade, ork 'Stikkbomb' (older than he is)", "U"]],
                    class_armour={"Nob": hide, "Banner Nob": hide, "Skarboy": hide, "Big Skarboy": hide, "Runtherd": hide, "Beast Snagga": hide, "Weirdboy": O["class_armour"]["Weirdboy"]},
                    specialists={"leader": [["Nob: ork two-handed axe 'Big Choppa' + ork throwing spear 'Stikka'", "C"]],
                                 "brute": [["Skarboy: ork great axe 'Uge Choppa'", "C"], ["Big Skarboy: ork two-handed hammer 'Smasha'", "C"]],
                                 "icon bearer": [["Banner Nob: Waaagh! banner on a pole (skulls and feathers) + ork cleaver 'Choppa'", "C"]],
                                 "psyker": [["Weirdboy: copper staff hung with bells", "C"]],
                                 "beast handler": [["Runtherd with 4 squig hounds + ork two-handed claw-pole 'Grabba Stikk'", "C"]],
                                 "beast snagga": [["Beast Snagga Boy: ork throwing spear 'Stikka' (a harpoon on a chain) + ork cleaver 'Choppa'", "C"]]})
    print("WILD ORKS: no clan, no Mek, no bombs worth the name, no vehicles; always poor (orks.md, How they got here)")
god_given = bool(rest)
god = (rest[0].lower() if rest else random.choice(["khorne", "nurgle", "slaanesh", "tzeentch", "undivided"]))
STATS = {"cultist": ((10, 30), (10, 25)), "raider": ((15, 35), (15, 30)), "pirate": ((15, 35), (20, 35)),
         "traitor": ((20, 35), (25, 40)), "traitor_elite": ((25, 45), (35, 50)),
         "commoner": ((10, 30), (10, 25)), "ork": ((35, 55), (10, 25))}  # orks: day 55
STR_ROLES = {"brute", "berserker", "breacher", "bodyguard", "enforcer", "duelist", "zealot", "bomb zealot", "arbitrator",
             "shield trooper", "mauler", "mutant charger", "executioner", "catcher"}
DEX_ROLES = {"sniper", "grenadier", "assassin", "flamer", "demolitions", "jumper", "spotter", "tracker", "fighter pilot",
             "heavy gunner", "heavy team", "plasma gunner", "infiltrator", "gunslinger", "mortar team", "bow master", "rider", "zoner", "commando"}
def stats(role, skitarius=False, ogryn=False):
    if ogryn: role = "ogryn"  # an Ogryn kit under any role (a brute's 'Renegade Ogryn') gets Ogryn stats (day 47 fix)
    (s0, s1), (d0, d1) = ((30, 45), (35, 50)) if skitarius else ((60, 80), (10, 20)) if role == "ogryn" else STATS[stat_kind]
    st, dx = random.randint(s0, s1), random.randint(d0, d1)
    if role in STR_ROLES and role != "ogryn": st += 5
    if role in DEX_ROLES: dx += 5
    if team: st, dx = (st + 10, dx + 10) if team.get("crew") else (st + 5, dx + 5)  # the Bounty Hunters: +10 (day 53-54)
    if role == "blademaster":  # Blademaster (the player, day 54): +5 to the better of STR and DEX (their blade arm)
        if st >= dx: st += 5
        else: dx += 5
    if role == "veteran":  # Veteran (the player, day 48): +10 to the best of STR and DEX
        if st >= dx: st += 10
        else: dx += 10
    return f"STR {st} (+{st // 10}) DEX {dx} (+{dx // 10})"
P = E[kind]
sys.path.insert(0, here)
from factions import F
import attachments
import gunstats, moves, looks
from attachments import describe as attach, CHANCE as ATT_CHANCE, ICON_CHANCE, FINISH_CHANCE, icon_roll, icon_note, weapons_in, finishes
from carry import roll as carry_roll
team_roll = random.randint(1, 20) + random.randint(1, 20)
team = None
if forced_team:  # the story says who they are (day 47)
    named = [f for f in F if forced_team[0].replace("_", " ") in f["name"].lower()]
    team = next((f for f in named if f["type"] == kind), named[0] if named else None)  # this league's team first (day 55)
    if team is None: sys.exit(f"no team matching {forced_team[0]!r} in factions.py")
    if team.get("god"): god = team["god"]
elif team_roll >= 31 and not wild and any(f["type"] == kind for f in F):  # commoners have no named teams
    opts = [f for f in F if f["type"] == kind and (kind != "cultist" or not god_given or f.get("god") == god)] or [f for f in F if f["type"] == kind]
    team = random.choice(opts)
    if team.get("god"): god = team["god"]
crew_note = ""
if team and team.get("crew"):  # the Bounty Hunters (day 54): a crew of d3 after one mark, whatever the band's size
    if not forced_team:
        crew = random.randint(1, 3)
        crew_note = f" | the band's 2d20 brought THE BOUNTY HUNTERS: a crew of d3 {crew} (the DM's call whether the rest of the band is there too: roll them as a plain raider group)"
        count = crew
    crew_note += f" | THE BOUNTY: the dice say there's a price on someone's head (who, on whom, dead or alive, the price: the DM's call, and it has to make sense) | PLAN d6 {random.randint(1, 6)} (raiders.md, The Bounty Hunters)"
stat_kind = kind
raw = random.randint(1, 20)
d20 = min(20, raw + (3 if team else 0))
elite = raw >= 19  # only the natural die makes an elite team; bonuses never do
better = 0 if d20 < 9 else 1 if d20 < 11 else 2 if d20 < 13 else 3 if d20 < 15 else 4 if d20 < 17 else 5 if d20 < 19 else 6
if elite: better = count
better = min(better, count)
if elite: level = LEVELS[min(4, LEVELS.index(level) + 1)]  # an elite team is one level richer
heirloom = bool(team and team.get("richer"))  # a team whose gear rolls a wealth level richer (the Disowned's heirlooms: day 48)
if heirloom: level = LEVELS[min(4, LEVELS.index(level) + team["richer"])]
poor = level == "poor"
w = WEIGHTS[level]
ICON = ICON_CHANCE[level] + (2 if team else 0)  # Icon weapons (the player, day 52): d100 1-ICON on the main weapon
better_armour = bool(team) or level in ("rich", "wealthy")
EPIC_CHANCE = {"rich": 0.02, "wealthy": 0.05}.get(level, 0)  # epic (exotic) items, player-set session 9
EPICS = [i["name"] for i in json.load(open(os.path.join(here, "pools.json"))) if i["rarity"] == "X"
         and not any(x in i["name"] for x in ("Exitus", "Callidus", "Culexus", "Vindicare"))]
# Armour tiers (codex Part 8, Armour: the 11-tier ladder, day 48). A leader roll can reach 9; 10 and 11 are story only.
TIER_SETS = {1: "Flak armour set", 2: "Reinforced flak set", 3: "Carapace inplate", 4: "Carapace armour set (carapace / plasteel tier)",
             5: "Heavy carapace set (heavy carapace / heavy plasteel tier)", 6: "Ceramite plate set", 7: "Ceramite-forged set", 8: "Adamantium plate set",
             9: "Heavy adamantium set"}
# A chem-doctor's doses (the player, day 48): the first six are the d6 for a kit that names none.
DRUGS = {"Frenzon": "+2 melee, -2 to block or parry", "Slaught": "+2 strike first and dodge, +1 STR",
         "Quicksilver": "+2 Athletics and moving", "Dead Shot": "+2 shooting", "Adrenaline": "+4 Perception, +1 shooting",
         "Onslaught": "two moves a beat, -2 shooting", "Rot-stimm": "ignores Hurt and Badly hurt",
         "Forbidden tonic": "heals 10 HP, +1 on all rolls; the crash is to Down", "Spur": "+1 to everything; crashes a beat early",
         "Blood-stimm": "+3 melee; must attack the nearest body"}
def pick(rows):
    rows = [r for r in rows if attachments.may_carry(r[0])] or rows  # a heretic's gun only for heretics, and only for its own god's (day 56)
    if not team and rows is P.get("weapon") and random.random() < {"poor": 0.45, "steady": 0.15}.get(level, 0):  # Poor (and some Steady) keep their scrap guns, now the lists are long (day 56)
        rows = [r for r in rows if "(scrap" in r[0]] or rows
    if team or level not in ("poor", "steady") or (level == "steady" and random.random() < 0.5):
        rows = [r for r in rows if "(scrap" not in r[0]] or rows  # scrap guns: Poor, and some Steady
    tier = random.choices(list(w), weights=list(w.values()))[0]
    opts = [r for r in rows if r[1] == tier] or [r for r in rows if not (poor and r[1] == "R")] or rows
    return random.choice(opts)[0]
def sidearms_for(pool, k):
    return [tuple(r) for r in pool.get("sidearm", [])] or [r for r in pool["weapon"] if any(x in r[0].lower() for x in ("pistol", "revolver", "stub automatic", "sawn-off"))] or [("Hellpistol" if k == "traitor_elite" else "Laspistol", "C")]
sidearms = sidearms_for(P, kind)
# Bomb zealots (player-set): their extra is always 3-5 explosives, all strapped on.
BOMBS = [("Frag grenade","C"),("Pipe-bomb","C"),("Fire bomb (promethium)","C"),("Mining charge","C"),
         ("Krak grenade","U"),("Choke gas grenade","U"),("Cult gas bottle (gas of their god)","U"),("Melta bomb","R")]
# Grenadiers (the player, day 48): one extra random grenade, found or made, from their league's list, by wealth.
GRENADES = {
 "cultist": [("Frag grenade","C"),("Smoke can (scrap)","C"),("Fire bottle (scrap)","C"),("Tin-can bomb (scrap)","C"),
             ("Pipe-bomb (frag, short fuse; a natural 1 goes off in hand)","U"),("Choke gas grenade","U"),
             ("Cult gas bottle (gas of their god)","U"),("Incendiary grenade","U"),("Air-frag 'blender' grenade","U"),
             ("Krak grenade (stolen)","R"),("Plasma grenade (stolen)","R")],
 "raider": [("Frag grenade","C"),("Smoke can (scrap)","C"),("Fire bottle (scrap)","C"),("Tin-can bomb (scrap)","C"),("Smoke grenade","U"),
            ("Choke gas grenade","U"),("Incendiary grenade","U"),("Air-frag 'blender' grenade","U"),
            ("Krak grenade (stolen)","R"),("Plasma grenade (stolen)","R")],
 "pirate": [("Frag grenade","C"),("Smoke grenade","C"),("Fire bottle (scrap)","C"),("Breaching charge","U"),("Krak grenade","U"),
            ("Photon flash grenade","U"),("Incendiary grenade","U"),("Air-frag 'blender' grenade","U"),
            ("Melta bomb (stolen)","R"),("Plasma grenade","R"),("Haywire grenade (machine-killer)","R"),("Vox-jammer grenade","R")],
 "traitor": [("Frag grenade","C"),("Smoke grenade","C"),("Krak grenade","U"),("Photon flash grenade","U"),("Choke gas grenade","U"),
             ("Incendiary grenade","U"),("Air-frag 'blender' grenade","U"),
             ("Melta bomb","R"),("Plasma grenade","R"),("Haywire grenade (machine-killer)","R")],
 "ork": [("Frag grenade, ork 'Stikkbomb'","C"),("2 frag grenades, ork 'Stikkbomb'","C"),("Fire bottle, ork 'Burna Bottle'","U"),
         ("Stun grenade, ork 'Stun Bomb'","U"),("Krak charge on a pole strapped to his back, ork 'Bangstikk'","U"),("Krak grenade, ork 'Tankbusta Bomb'","R")],
 "commoner": [("Fire bottle (scrap)","C"),("Cracker bundle (firecracker flashbang)","C"),("Tin-can bomb (scrap)","C"),
              ("Frag grenade (old PDF stock)","U"),("Smoke grenade (old PDF stock)","U"),("Mining charge (farm demolition)","R")],
 "traitor_elite": [("Frag grenade","C"),("Krak grenade","C"),("Photon flash grenade","U"),("Choke gas grenade","U"),
                   ("Incendiary grenade","U"),("Air-frag 'blender' grenade","U"),("Melta bomb","R"),("Plasma grenade","R"),
                   ("Spec flash grenade","R"),("Haywire grenade (machine-killer)","R"),("Vox-jammer grenade","R"),
                   ("Stun grenade (Arbites)","R"),("Psyker overload grenade","R"),("Sticky warp-shock grenade (Mechanicus)","R")],
}
# Support gear (the player, Ash on Ostrava day 56): one item for every five people, by wealth, on random members.
WARD = "Interceptor ward 'Little Saint' (stops 3 grenades, ~10 m)"
BEAM = "Trip beam pair 'Tattletale' (alarm only; roll where it is: kit.md)"
JAM1, JAM2 = "Vox-jammer rig, Mark 1 (jams everyone, ~30 m)", "Vox-jammer rig, Mark 2 (all but their key phrase, ~30 m)"
WIRE = "Wire kit + a frag grenade (a trap; roll where it is: explosives.md, Traps)"
SUPPORT = {
 "cultist": [("Smoke can (scrap)","C"),("Cracker bundle (firecracker flashbang)","C"),("Smoke grenade (stolen)","C"),("Synthskin patch","U"),(BEAM + " (stolen)","U"),
             ("Vox-jammer grenade (stolen)","R"),(WARD + " (stolen)","R"),
             ("Bear trap (jaw trap)","U"),(WIRE,"U"),("Fire mine","R"),("Nightmare gas grenade","R")],
 "raider": [("Smoke can (scrap)","C"),("Cracker bundle (firecracker flashbang)","C"),("Smoke grenade","C"),("Photon flash grenade","U"),
            ("Synthskin patch","U"),(BEAM,"U"),(JAM1,"R"),("Vox-jammer grenade","R"),(WARD + " (stolen)","R"),
             ("Bear trap (jaw trap)","U"),(WIRE,"U"),("Shrapnel mine","R"),("Fire mine","R"),("Nightmare gas grenade","R")],
 "pirate": [("Smoke grenade","C"),("Synthskin patch","C"),("Photon flash grenade","U"),(BEAM,"U"),(JAM1,"U"),("Trauma pack (one use)","U"),("Vox-jammer grenade","R"),(WARD,"R"),
             (WIRE,"U"),("Shrapnel mine","R"),("Stummer","R"),("Nightmare gas grenade","R")],
 "traitor": [("Smoke grenade","C"),("Synthskin patch","C"),("Photon flash grenade","U"),(BEAM,"U"),(JAM1,"U"),("Trauma pack (one use)","U"),("Vox-jammer grenade","R"),(WARD,"R"),
             (WIRE,"U"),("Shrapnel mine","R"),("Fire mine","R"),("Melta trap","R")],
 "traitor_elite": [("2 smoke grenades","C"),("2 synthskin patches","C"),("Photon flash grenade","U"),("Trauma pack (one use)","U"),(WARD,"U"),(BEAM,"U"),(JAM1,"U"),(JAM2,"R"),
                   ("Spec flash grenade","R"),("Vox-jammer grenade","R"),
             (WIRE,"U"),("Shrapnel mine","R"),("Melta trap","R"),("Stummer","R"),("Spotter skull (servo-skull)","R"),("Nightmare gas grenade","R")],
 "commoner": [("Smoke can (scrap)","C"),("Cracker bundle (firecracker flashbang)","C"),("Synthskin patch","U"),("Smoke grenade (old PDF stock)","U"),
             ("Bear trap (jaw trap)","U")],
}
backers = set(random.sample(range(count), max(count // 5, 1))) if count >= 3 else set()
ranged_share = 0.75 if kind.startswith("traitor") else 0.5  # soldiers mostly fight with guns
# Specialist kits (day 47): roles that are their kit always take the preset; a random kit keeps the role's desired
# weapon (the preset kit's first piece) and randomises the off weapon.
ALLY_ONLY = {"battle priest": ("traitor_elite",)}  # on a league's list only for allies: roll_ally.py (day 60)
ROLE_GOD = {"witch hunter": "khorne"}  # classes only one god's cultists have (day 60)
ALWAYS_PRESET = {"ogryn", "herder", "heavy team", "mortar team", "bomb zealot", "psyker", "beast handler", "mutant charger", "blademaster", "decoy"}
# Role weapons (the player, day 47): a random kit's guaranteed weapon comes from the role's list, by wealth.
from role_weapons import ROLE_WEAPONS
OGRYN_KIT = re.compile(r"^(Renegade )?Ogryn\b|^Ogryn |Bullgryn")
half = None
if team and team.get("gear"):  # half-and-half teams (the player, day 48): half the group rolls as the other league, half as this one
    half = set(random.sample(range(count), count // 2))
    print(f"HALF AND HALF: {team['name']}: {len(half)} roll as {team['gear']}, {count - len(half)} as {kind} (gear, stats, guns); they all PLAY as {kind}s (bestiary {kind}s.md)")
print(f"SPECIAL TEAM: {team['name']} ({'named by the story' if forced_team else f'2d20 {team_roll}'}): " + ("+10" if team.get("crew") else "+5") + " STR/DEX levels, +1 other rolls, armour one tier better, +3 better-armed" + ("; HEIRLOOMS: gear rolls one wealth level richer" if heirloom else "") + crew_note if team else f"(2d20 {team_roll}: a basic group)")
print(f"{kind} x{count}, wealth {level.upper()}" + ("" if given else " (default; roll it: roll_enemy.py wealth TYPE)") + (f", god {god}" if kind == "cultist" else "") + f", group d20: {raw} (+{3 if team else 0} = {d20})" + ("  ELITE TEAM" if elite else f"  better-armed: {better}") + ("  + RARE GEAR IN USE (natural 20)" if raw == 20 else "") + f"  Icon: d100 1-{ICON} on the main weapon")
lucky = set(random.sample(range(count), better))
SQUAD = 5  # orks (the player, day 55): one specialist at most for every full 5 orks, and he runs that 5 as his squad
def ork_class(unit):
    """True if a clan's unit is a specialist class (it takes the squad's one place), not a Boy or a gretchin."""
    return unit.startswith(tuple(c for c in E["ork"]["class_armour"] if c != "Ammo runt") + ("Loota",))
for n in range(count):
    mk = kind  # this member's league for gear, stats and guns
    if half is not None:
        mk = team["gear"] if n in half else kind
        P = E[mk]; sidearms = sidearms_for(P, mk); stat_kind = mk
    role_d20 = random.randint(1, 20)
    shown = role_d20  # the die as printed
    squads = mk == "ork" and not forced_role
    if squads:
        if n % SQUAD == 0:
            dice = [random.randint(1, 20) for _ in range(min(SQUAD, count - n))]
            led = len(dice) == SQUAD and max(dice) >= 16
            text = ", ".join(map(str, dice))
            print(f"== SQUAD {n // SQUAD + 1} (d20s {text}; 16+ is a specialist, one a squad): " +
                  ("led by the first ork here" if led else "no specialist" if len(dice) == SQUAD else f"{len(dice)} left over, no specialist"))
            if led:  # the first 16+ is the specialist and goes first; any more are Boyz
                dice.insert(0, dice.pop(next(i for i, d in enumerate(dice) if d >= 16)))
        shown = dice[n % SQUAD]
        role_d20 = shown if led and n % SQUAD == 0 else min(shown, 15)
    attachments.LEAGUE, attachments.GODNOW = mk, god if mk == "cultist" or (team and team.get("god")) else None  # who may have heretical things (day 56)
    role = None
    blessed = False
    main_pick = icon_d = icon = icon_was = None  # his main weapon (text, the list it came from) and the Icon check (day 52)
    roles = [r for r in P["specialists"] if (mk != "cultist" or ROLE_GOD.get(r, god) == god) and (os.environ.get("ROLL_ALLY") or mk not in ALLY_ONLY.get(r, ()))] + (["blessed"] if mk == "cultist" else [])
    if forced_role:  # role=NAME (day 53): every member takes the forced role
        if forced_role[0] not in P["specialists"]:
            sys.exit(f"no role '{forced_role[0]}' for {mk}; roles: {', '.join(P['specialists'])}")
        role_d20, role = 20, forced_role[0]
    elif role_d20 >= 16:
        role = random.choice(roles)
        if role == "blessed":
            blessed = True
            role_d20 = random.randint(1, 20)  # roll again: grunt or specialist
            if role_d20 >= 16:
                role = random.choice(roles)
                if role == "blessed":
                    role_d20 = 1  # blessed again: a blessed grunt
    if role_d20 >= 16:
        bk = pick(P['melee']) if random.random() < 0.25 else None  # 25% carry a melee backup
        backup = f" | {bk}" if bk else ""
        random_kit = role not in ALWAYS_PRESET and mk != "ork" and random.random() < 0.5  # day 47: 50/50 preset or random kit (orks: always preset, day 55)
        skit = None
        if role == "tech-adept" and kind.startswith("traitor"):
            sk = random.randint(1, 20)
            if sk >= 18:
                k6 = random.randint(1, 6)
                skit = ("RANGER: galvanic rifle" if k6 <= 3 else "VANGUARD: radium carbine (rad-sickness within ~5 m)" if k6 <= 5 else "SICARIAN: paired transonic blades")
                skit = f"corrupted SKITARIUS (tech-adept d20 {sk}, kind d6 {k6}), {skit}; augmetic eyes, machine body (starts at 60 health), heavy plasteel all over, shock-weak; see roles.md"
        if skit:
            kit = skit
        else:
            preset = pick(P['specialists'][role])
            if random_kit and not OGRYN_KIT.search(preset):
                off_rows = P['weapon'] if random.random() < 0.5 else P['melee']
                off = pick(off_rows)
                main = pick(ROLE_WEAPONS[role]) if role in ROLE_WEAPONS else preset.split(' + ')[0]  # the role's list, by wealth
                main_rows = ROLE_WEAPONS.get(role) or [(r[0].split(' + ')[0], r[1]) for r in P['specialists'][role]]
                # The Icon check (day 52) on his role's weapon; a role whose weapon is no gun or blade checks his off weapon.
                if weapons_in(main):
                    icon_d, icon = icon_roll(main_rows, ICON, pick)
                    icon_was, main = main, icon or main
                elif weapons_in(off):
                    icon_d, icon = icon_roll(off_rows, ICON, pick)
                    icon_was, off = off, icon or off
                kit = f"RANDOM KIT: {main} (his role's weapon, guaranteed) + off weapon: {off}"
                backup = ""
            else:
                if weapons_in(preset):  # the Icon check (day 52): a hit rerolls his kit from the role's list; its first gun or blade is the Icon
                    icon_d, icon = icon_roll(P['specialists'][role], ICON, pick)
                    icon_was, preset = preset, icon or preset
                elif bk and weapons_in(bk):  # a kit with no gun or blade: his melee backup is his main weapon
                    icon_d, icon = icon_roll(P['melee'], ICON, pick)
                    icon_was, bk = bk, icon or bk
                    backup = f" | {bk}"
                kit = "PRESET: " + preset
        if role == "blademaster":  # day 54: a d2: 1 dual-wields (light or medium), 2 one weapon (light, medium or heavy)
            from carry import HEAVY_MELEE  # two-handed weapons can't be dual-wielded (codex house rule 5)
            LIGHT_MELEE = re.compile(r"knife|dagger|dirk|stiletto|shank|needle-blade|knuckle|garrotte|kukri|karambit|tanto|baton|cosh|"
                                     r"truncheon|sickle|hatchet|razor|shiv|claws|sap\b")
            usable = [r for r in P["melee"] if not re.search(r"throwing|bayonet", r[0].lower())] or P["melee"]
            weight = lambda w: "heavy" if HEAVY_MELEE.search(w.lower()) else "light" if LIGHT_MELEE.search(w.lower()) else "medium"
            bd2 = random.randint(1, 2)
            if bd2 == 1:
                pair = [r for r in usable if weight(r[0]) != "heavy"] or usable
                w1, w2, same = pick(pair), pick(pair), random.randint(1, 6)
                if same == 6:  # a matched pair (day 60): the only two loose blades Coupling hilts fit
                    w2 = w1
                kit = f"PRESET: BLADEMASTER (d2 1: DUAL-WIELDS; match d6 {same}): {w1} ({weight(w1)}) + {w2} ({weight(w2)}), one in each hand" + (" (a matched pair)" if w1 == w2 else "")
            else:
                w1 = pick(usable)
                kit = f"PRESET: BLADEMASTER (d2 2: ONE WEAPON): {w1} ({weight(w1)})"
            backup = ""
        if "two-man team" in kit:
            kit += " [counts as two: gunner + loader with a lasgun and the ammo]"
        if role == "herder":  # player design, session 10: cultists only; the herd follows their god
            n_d = random.randint(1, 4) + 1
            herd = {"nurgle": f"a swarm of {sum(random.randint(1, 10) for _ in range(2)) + 10} POXWALKERS",
                    "khorne": f"{n_d} BLOODLETTERS (lesser daemons of Khorne)",
                    "slaanesh": f"{n_d} DAEMONETTES (lesser daemons of Slaanesh)",
                    "tzeentch": f"{n_d} PINK HORRORS (lesser daemons of Tzeentch)"}.get(god, f"{n_d} FURIES (lesser daemons, undivided)")
            kit += f" [HERD: {herd}; kill the herder and the herd loses its march]"
        head = f"SPECIALIST {role.upper()} ({'forced: role=' if forced_role else 'd20 '}{'' if forced_role else role_d20}{forced_role[0] if forced_role else ''}): {kit}{backup}"
    elif random.random() < (1 - team["melee"] if team and team.get("melee") else 0.75 if mk.startswith("traitor") else 0.5):  # a team's own melee share (day 55)
        gun = pick(P['weapon'])
        main_pick = (gun, P['weapon'])
        head = f"grunt, ranged (d20 {shown}): {gun} | {pick(P['melee'])}"
    else:
        side = pick(sidearms) if random.random() < 0.5 else "no sidearm"
        blade = pick(P['melee'])
        main_pick = (blade, P['melee'])
        head = f"grunt, melee (d20 {shown}): {blade} | {side}"
    if team and team.get("units") and head.startswith("grunt"):  # team units (day 47)
        u6 = random.randint(1, 6)
        if u6 <= 2:
            rows = team['units']
            if squads and (led or len(dice) < SQUAD):  # the squad's one place is taken (or there's none): Boyz only
                rows = [r for r in rows if not ork_class(r[0])]
            if rows:
                unit = pick(rows)
                main_pick = (unit, rows)
                head = f"TEAM UNIT (d20 {shown}, d6 {u6}): {unit}"
                if squads and ork_class(unit):
                    led = True
                    main_pick = (unit, [r for r in rows if ork_class(r[0])])
    if team and head.startswith("grunt, ranged") and random.random() < 0.5:
        g = random.choice(team["favoured"])
        main_pick = (g, [(f, "C") for f in team["favoured"]])
        head = head.split("): ", 1)[0] + "): " + g + " | " + head.split(" | ", 1)[1]
    if main_pick and "(creature)" not in head and weapons_in(main_pick[0]):  # the Icon check (day 52): his main weapon leads his kit
        icon_d, icon = icon_roll(main_pick[1], ICON, pick)
        if icon:
            icon_was = main_pick[0]
            pre, kit = head.split("): ", 1)
            head = f"{pre}): {icon}{kit[len(icon_was):]}"
    if "(creature)" in head:  # a team's beast or walker: no kit, armour or stats of its own
        rest = [m for m in range(n + 1, count) if m not in backers]
        if n in backers and rest: backers.add(random.choice(rest))  # a beast carries no support gear: it goes to someone else
        print(f"{n+1}. {head}"); continue
    if icon_d is not None:  # the Icon d100, shown openly
        pre, kit = head.split("): ", 1)
        head = f"{pre}; icon d100 {icon_d}{': ICON' if icon else ''}): {kit}"
    armour = pick(P['armour'])
    if better_armour:  # one tier better: draw the armour from the top of the list
        armour = random.choice([r[0] for r in P['armour'] if r[1] in ("U", "R")] or [armour])
    # The leader roll (the player, day 48): the league's best armour tier rolls a d20 for a tier better.
    tiers = {r[0]: (r[2] if len(r) > 2 else 0) for r in P['armour']}
    top, at, lead = max(tiers.values()), tiers.get(armour, 0), []
    while at and at >= top and at < 9 and mk != "ork":  # orks: armour goes with the class (the player, day 55)
        ld = random.randint(1, 20)
        lead.append(str(ld))
        if ld < 17: break
        at += 1
        if ld < 20: break
    if lead:
        if at > tiers[armour]:
            armour = f"{TIER_SETS[at]} ** LEADER ROLL (d20 {', '.join(lead)}): up from {armour}"
        else:
            armour += f" (leader roll d20 {lead[0]}: keeps it)"
    # Skin armour (the player, day 48): a base armour class under whatever is worn; a gap shot still meets the skin.
    kit_text = head.split("): ", 1)[-1].replace("PRESET: ", "")
    linked = next((a for c, a in P.get("class_armour", {}).items() if kit_text.startswith(c)), None)  # orks (day 55)
    if linked: armour = f"{linked} [class]"
    if "SKITARIUS" in head:  # fully armoured: plate and limbs are heavy plasteel, no gaps
        armour = "Skitarii war plate: HEAVY PLASTEEL all over, arms and legs too (the heavy carapace / heavy plasteel tier; no gaps to shoot for)"
    elif OGRYN_KIT.search(kit_text) or (role_d20 >= 16 and role == "ogryn"):
        armour += " + SKIN: reinforced flak (under it; a gap shot meets the skin)"
    elif role_d20 >= 16 and role == "mutant charger" or (role_d20 >= 16 and role == "brute" and mk != "commoner"):
        armour += " + SKIN: flak (under it; a gap shot meets the skin)"
    extra = pick(P['extra'])
    if head.startswith("SPECIALIST BOMB ZEALOT"):
        extra = "STRAPPED ON: " + ", ".join(pick(BOMBS) for _ in range(random.randint(3, 5)))
    cond = random.choice(["Dirty", "Neglected"]) if mk in ("cultist", "raider") else "Dirty" if mk in ("pirate", "ork") else "Clean"  # commoners: Clean (they barely fire them and have time to clean)
    if role_d20 >= 16 and role == "veteran": cond = "Clean (a veteran: never Dirty)"
    if team and team.get("crew"): cond = "Clean (a hunter keeps their tools)"
    line = f"{n+1}. {head} | {armour} | {extra} | {stats(role if role_d20 >= 16 else None, "SKITARIUS" in head, bool(OGRYN_KIT.search(head.split("): ", 1)[-1].replace("PRESET: ", ""))))} | guns {cond}"
    if team and team.get("crew"):  # the bounty kit, every hunter (day 53-54)
        line += " [BOUNTY KIT: manacles, a bounty slate (the mark's pict, the price, dead or alive), 2 smoke grenades (the exit), magnoculars]"
    gren = found = epic = None  # carried things beyond the kit and extra: they go through the carry fit too (day 52)
    if role_d20 >= 16 and role == "grenadier":
        gren = pick(GRENADES[mk])
        line += f"  ** EXTRA GRENADE (grenadier; found/made): {gren}"
    supp = pick(SUPPORT[mk]) if n in backers and mk in SUPPORT else None  # support gear (day 56)
    if supp:
        line += f"  ** SUPPORT: {supp}"
    if role_d20 >= 16 and role == "chem-doctor":  # the player, day 48: the ally gets the drug he rolled, not a flat +2
        named = [d for d in DRUGS if d.lower().split()[0] in head.lower()]
        pool_d = named or list(DRUGS)[:6]
        doses = [random.choice(pool_d) for _ in range(3)]
        line += "  ** DOSES HE GIVES (rolled, in order; each its own effect and backfire, drugs.md): " + "; ".join(f"{d} ({DRUGS[d]})" for d in doses)
    if n in lucky:
        found = random.choice([f for f in P['found'] if not poor or f[1] != 'R'] or P['found'])[0]
        line += f"  ** FOUND/MADE: {found}"
    if EPIC_CHANCE and random.random() < EPIC_CHANCE:
        epic = random.choice(EPICS)
        line += f"  ** EPIC: {epic}"
    if half is not None: line += f"  [rolled as {mk}]"
    if blessed:
        line = line.replace(f"{n+1}. ", f"{n+1}. !! BLESSED by {god}, rerolled: ", 1)
    print(line)
    if icon:  # Icon weapons (the player, day 52): the roller names nothing; the DM does
        print(icon_note(icon_d, ICON, icon, icon_was))
    att = attach(kit_text, level, team, w, icon=bool(icon))  # attachments and ammo on every weapon (day 47); an Icon gets 4 to 7 (day 56)
    if att:
        print(f"   ++ ATTACHMENTS ({ATT_CHANCE[level] + (10 if team else 0)}%{'; the Icon 4 to 7 parts' if icon else ''}): {att}")
    if role == "rider":  # day 60: what they're on
        m6 = random.randint(1, 6)
        ride = "A BIKE (~60 m a beat, hull 2, light armour)" + (", two up: a second raider behind with a gun of their own" if mk == "raider" else "") if m6 <= 3 else \
            ("SOMETHING THAT WAS A HORSE (~40 m a beat, 60 HP, bites whoever's next to it every beat, 2d6 + 3)" if mk == "cultist" else "A HORSE (~40 m a beat, jumps walls, 40 HP)") if m6 <= 5 else \
            "A BUGGY (~60 m a beat, hull 3, a heavy gun and a gunner; the fight's light vehicle, vehicles.md)"
        print(f"   ++ RIDING (d6 {m6}; the story can say instead): {ride}")
    if role == "decoy":  # the player, day 60: weak weapons or melee only
        print("   ++ PUSHED OUT: that one weapon and nothing else: no armour, no finds, no attachments, whatever's rolled here; most never chose it")
    if role == "zoner":  # day 60: the blades are always theirs, whatever kit they rolled
        print("   ++ BLADES (always, on top of the fit): eight of what they throw (their role's weapon); the zone and the good arm are for these only, a gun's for too far or for when they're gone")
    if role == "commando":  # day 60: what's in all those pouches, whatever kit they rolled
        print("   ++ POUCHES (always, on top of the fit): 6 magazines for whatever their side shoots, 2 frag grenades, 2 throwing knives; one thing thrown free each beat" +
              (" | GOES LIGHT: they're in carapace, not that" if re.search(r"heavy|ceramite|adamant|power armour", str(armour), re.I) else ""))
    if role == "skull-master":  # the player, day 60: roll how many first, then each one, then its gun or burner
        d6 = lambda: random.randint(1, 6)
        c = d6(); mod = -1 if level == "poor" else 1 if level in ("rich", "wealthy") else 0
        n_sk = (1, 1, 1, 2, 2, 3, 4, 4)[max(0, min(7, c + mod))]
        GUN = {1: "laspistol (AP 2, 2d6 + 2)", 2: "laspistol (AP 2, 2d6 + 2)", 3: "stub pistol (AP 1, 2d6 + 2)", 4: "stub pistol (AP 1, 2d6 + 2)", 5: "autopistol (AP 4, 2d6 + 2)", 6: "hellpistol (AP 6, 2d6 + 5)"}
        BURN = {1: "torch-pistol (~4 m, 3 bursts)", 2: "torch-pistol (~4 m, 3 bursts)", 3: "torch-pistol (~4 m, 3 bursts)", 4: "hand flamer (~6 m, 4 bursts)", 5: "hand flamer (~6 m, 4 bursts)", 6: "melta-cutter (~3 m, AP 14, 4d6 + 8, 2 cuts)"}
        sk = []
        for k in range(n_sk):
            d = d6() if not (mk == "traitor_elite" and k < 2) else (1, 3)[k]  # an elite's first two: a spotter, then a gun
            s = "SPOTTER (+1 for the side on whoever it marks)" if d <= 2 else "GUN, " if d <= 4 else "BURNER, " if d == 5 else "MEDICAE (a patch a beat, d20 + 4)"
            if d in (3, 4, 5):
                g = d6(); s += f"d6 {g}: " + (GUN if d < 5 else BURN)[g] + (", one shot a beat, d20 + 3" if d < 5 else "")
            sk.append(f"{'up' if k < 2 else 'spare'}: d6 {d} {s}" + (" + the mecha-arm" if mk == "pirate" and k == 0 else " + a frag wired in" if mk == "raider" else ""))
        print(f"   ++ SKULLS (how many, d6 {c}{f' {mod:+d} {level}' if mod else ''} = {n_sk}; two up at once): " + " | ".join(sk))
    if role == "battle priest" and mk == "cultist":  # a cult's priest always has something of their god's on their weapon (the player, day 60)
        own = [(label, a) for gt, label, _, taken, src in attachments.guns_in(kit_text) if gt for a in attachments.A
               if a[0] in attachments.GODS and god in (attachments.GODS[a[0]], "undivided") and a[3] not in taken and attachments.fits(a, gt, src)]
        if own:
            label, a = random.choice(own)
            print(f"   ++ THEIR GOD'S ({god}; a cult's priest always has one): {label}: {a[1]} ({a[8]})")
    fixed = attachments.built_in(" | ".join(x for x in (kit_text, found, epic) if x))  # what his gun comes with for good (day 56)
    if fixed:
        print(f"   ++ BUILT IN (permanent, on top of what's rolled): {fixed}")
    gs = gunstats.lines(" | ".join(x for x in (kit_text, found, epic) if x))  # accuracy, Handling, range of the plain gun (day 60)
    if gs:
        print(f"   ++ GUN STATS (the plain gun; codex Part 8, Gun stats; parts come on top): {gs}")
    mv = moves.line(" | ".join(x for x in (kit_text, extra, gren, supp, found) if x))  # the player, days 47, 49 and 60: enemies use their moves
    if mv:
        print(f"   ++ MOVES (one a beat, each back after 3; the first by beat 2; catalogue/abilities.md): {mv}")
    fin = finishes([kit_text, found, epic], icon=bool(icon))  # finishes print with the weapons (day 52)
    if fin:
        print(f"   ++ FINISH ({FINISH_CHANCE}% a gun or blade, an Icon always; story only, the DM picks the details): {fin}")
    # Carry (the player, day 52): carry gear, then ammo, then the random item, then the fit (traits come after, roll_ally.py)
    for cl in carry_roll(kit_text, [extra, gren, supp, found, epic], level, "two-man team" in head, league=mk,
                         who=head + (" blessed" if blessed else ""),
                         armoured=not re.search(r"no armour|padded|mesh|gas mask|boarding shield|cogitator shield", str(armour), re.I)):  # league/who: cult food (day 54); armoured: an armour rig needs armour under it (day 56)
        print(cl)
    boss = role is not None and head.startswith("SPECIALIST")
    if not os.environ.get("ROLL_ALLY"):  # an ally's traits come from roll_ally.py
        from roll_ally import show_traits
        show_traits(2 if boss else 1, False, False)
    lk = looks.line(role if boss else "grunt (melee)" if head.startswith("grunt, melee") else "grunt (ranged)", 3 if boss else 1) if mk != "ork" else ""
    if lk:  # the player, days 54 and 60: a coin for each detail, then the DM's own on top
        print(f"   ++ LOOK (roles.md; a coin each: keep it, or flip it): {lk} | then the DM's own on top, off the traits, league, wealth, gear and story" + ("" if boss else " (enough for a grunt until Tamsin deals with him)"))
