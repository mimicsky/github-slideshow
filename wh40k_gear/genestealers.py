"""The Genestealer Cults (the player's queue, Ash on Ostrava day 55; bestiary/genestealers.md). Called by roll_enemy.py:

  python3 roll_enemy.py genestealer COUNT [nest | garrison]      (gsc works too)
  python3 roll_enemy.py genestealer N role=NAME      (N of one unit, any on the page: aberrants, a magus, the patriarch...)

  no word:   a cult with a town under it: everyone in the family.
  nest:      a young cult: the ones who can't pass for people (Acolytes, Metamorphs, Purestrains, Aberrants).
  garrison:  the cult is inside a PDF barracks or an enforcer precinct: mostly Brood Brothers and Neophytes.
They come in TEAMS of 5, by rarity (common 70, uncommon 25, rare 5). A team of 4 or more has its leader (HP +10, +1 on every roll), one odd
weapon if its unit has any, and a d20: 11+ and one place is SUPPORT. A force of 10 or more always has one MIND in charge.
No wealth roll. COUNT is size_force.py's. Aberrants and Purestrains count as two places each.
"""
import os
import random
import sys

# name: (AP, damage, shots, note). It's all Imperial: miners', enforcers' and PDF guns
GUNS = {
    "Autogun": (3, "2d6 + 3", 4, ""),
    "Lasgun": (3, "2d6 + 3", 4, ""),
    "Shotgun": (4, "2d6 + 3", 2, "past ~30 m: -4"),
    "Autopistol": (2, "2d6 + 2", 3, "nothing past ~30 m"),
    "Hand flamer": (5, "2d6 + 5", 1, "fire, ~2 m across: cover doesn't count; nothing past ~10 m"),
    "Flamer": (5, "2d6 + 5", 1, "fire, ~3 m across: cover doesn't count; nothing past ~15 m"),
    "Webber": (0, "0", 1, "no damage: you're glued down, no moving and no shooting till someone spends a beat cutting you out; nothing past ~20 m"),
    "Grenade launcher": (4, "2d6 + 3", 1, "a frag, everyone within ~4 m; at a vehicle a krak, AP 13, 4d6 + 8, 2 hull points"),
    "Heavy stubber": (6, "2d6 + 5", 6, "suppresses"),
    "Seismic cannon": (8, "3d6 + 4", 3, "shakes you apart from inside; 1 hull point a hit; past ~40 m: AP 5"),
    "Mining laser": (13, "4d6 + 8", 1, "cuts rock: 2 hull points; past ~60 m: -4"),
    "Demolition charge": (13, "4d6 + 8", 1, "thrown ~15 m, everyone within ~4 m; 3 hull points; he has one"),
    "Three stub pistols": (5, "2d6 + 5", 6, "three arms, three guns, two people at once; nothing past ~40 m"),
    "Silent rifle": (8, "3d6 + 4", 1, "no sound, no flash; the distance counts two steps nearer; a solid hit finds a gap, armour doesn't count"),
    "Needle pistol": (2, "2d6 + 2", 2, "POISON: CON vs 13 each beat, or 5 more; nothing past ~30 m"),
    "Heavy mining laser": (14, "4d6 + 8", 1, "3 hull points"),
    "Twin autocannon": (9, "3d6 + 6", 3, "1 hull point a hit"),
}
# up close: (AP, damage, swings, note); the STR is already in it
BLADES = {
    "Knife or stock": (3, "2d6 + 2", 1, "anyone with only a gun"),
    "Cult claws and knife": (6, "2d6 + 4", 3, "three arms"),
    "Heavy rock saw": (12, "4d6 + 6", 1, "a drill, a saw or a cutter, both hands and the third; 2 hull points"),
    "Crowbars and chains": (4, "2d6 + 4", 2, "in passing: that or the gun, not both"),
    "Whips, talons and claws": (7, "2d6 + 5", 3, "it grew them"),
    "Rending claws": (8, "2d6 + 3", 3, "a raw 15+ goes through any armour; can't be parried, only blocked or dodged"),
    "Power pick and hammer": (12, "3d6 + 8", 2, "power; 2 hull points"),
    "Locus blades": (8, "2d6 + 6", 4, "he acts before you, whoever's turn it is"),
    "Bonesword and toxin claw": (11, "3d6 + 6", 3, "power; POISON: CON vs 13 each beat, or 5 more"),
    "Force stave": (11, "3d6 + 4", 2, "power"),
    "Patriarch's claws": (11, "3d6 + 7", 5, "a raw 15+ goes through any armour; can't be parried"),
}
# name: (rarity, bodies a place, HP, AL, STR range, DEX range, [(weapon, rarity)], note)
UNITS = {
    "Neophytes": ("C", 1, 50, 2, (20, 30), (20, 30), [("Autogun", "C"), ("Shotgun", "U"), ("Lasgun", "U")], "miners, dockers, clerks, nurses: fourth generation, and they pass for anyone"),
    "Acolytes": ("C", 1, 50, 2, (30, 40), (30, 40), [("Autopistol + Cult claws and knife", "C"), ("Hand flamer + Cult claws and knife", "U")], "a third arm under the coat, a ridge on the brow; ~30 m a beat, straight at you"),
    "Brood Brothers": ("C", 1, 50, 3, (20, 30), (25, 35), [("Lasgun", "C")], "born human, kissed once: PDF, enforcers, guards, with the training to go with it"),
    "Jackals": ("U", 1, 60, 2, (25, 35), (35, 45), [("Shotgun + Crowbars and chains", "C")], "a pack on dirtbikes, ~60 m a beat: past you, not at you; 2 harder to hit"),
    "Metamorphs": ("U", 1, 50, 2, (35, 45), (40, 50), [("Whips, talons and claws", "C")], "the family gone wrong on purpose; ~35 m a beat"),
    "Purestrains": ("U", 1, 30, 3, (40, 50), (50, 60), [("Rending claws", "C")], "the real thing, four arms: always start UNDER; ~40 m a beat; no states, no Down; THE KISS"),
    "Aberrants": ("R", 1, 90, 4, (55, 65), (15, 25), [("Power pick and hammer", "C")], "two and a half metres of bad blood: no states, no Down, and the first hit on it each beat does half; ~25 m a beat"),
}
NEST = {"Acolytes": UNITS["Acolytes"], "Metamorphs": UNITS["Metamorphs"], "Purestrains": UNITS["Purestrains"], "Aberrants": ("U",) + UNITS["Aberrants"][1:]}
GARRISON = {"Brood Brothers": UNITS["Brood Brothers"], "Neophytes": UNITS["Neophytes"], "Jackals": UNITS["Jackals"]}
SUPPORT = {
    "Heavy team": ("C", 1, 50, 2, (30, 40), (20, 30), [("Heavy stubber", "C"), ("Seismic cannon", "U"), ("Mining laser", "U")], "the big gun off the mine wall: -2 on the shots if they moved"),
    "Iconward": ("C", 1, 60, 3, (30, 40), (30, 40), [("Autopistol + Cult claws and knife", "C")], "carries the banner: every one of them in sight of it ignores Hurt and Badly hurt"),
    "Clamavus": ("U", 1, 50, 2, (20, 30), (30, 40), [("Autopistol", "C")], "the voice, with speakers on its back: our vox is only screaming while it's up (-1 to all of us, no help on the way)"),
    "Kelermorph": ("U", 1, 60, 3, (25, 35), (60, 70), [("Three stub pistols", "C")], "the gunslinger from the stories: +2 on every shot"),
    "Sanctus": ("U", 1, 50, 2, (25, 35), (60, 70), [("Silent rifle", "C")], "the assassin: starts hidden ~80 m off and never fires twice from one place; goes for the psyker, then the leader"),
    "Locus": ("U", 1, 60, 4, (40, 50), (60, 70), [("Locus blades", "C")], "a bodyguard who hasn't moved all evening: takes the first hit each beat for the mind near it"),
    "Saboteur": ("U", 1, 50, 2, (25, 35), (35, 45), [("Autopistol + Demolition charge", "C")], "it was here before you: three charges already laid, set off when someone's near (DEX vs 15, or AP 13, 4d6 + 8)"),
    "Biophagus": ("U", 1, 50, 2, (25, 35), (30, 40), [("Autopistol", "C")], "the doctor: the team it's with gets +3 on every hit and 10 HP back a beat"),
}
MIND = {  # who's in charge, a d6: a force of 10 or more always has one
    "Primus": ("R", 1, 70, 4, (40, 50), (45, 55), [("Needle pistol + Bonesword and toxin claw", "C")], "the general: one order a beat, one team goes twice"),
    "Magus": ("R", 1, 60, 3, (20, 30), (35, 45), [("Autopistol + Force stave", "C")], "the prophet, a psyker: each beat one of you within ~40 m, WIS vs 14 or you lose the beat, standing there listening"),
    "Nexos": ("U", 1, 50, 2, (20, 30), (30, 40), [("Autopistol", "C")], "the planner with the map table: any team still under comes up exactly where you don't want it, ~10 m behind you"),
}
PLACED = {"Patriarch": ("-", 1, 90, 7, (75, 85), (60, 70), [("Patriarch's claws", "C")], "the father of all of it: a boss (bosses.md, Genestealer Cults); no states; THE KISS")}
OTHER = {**UNITS, **SUPPORT, **MIND, **PLACED}
LEADER = {"Neophytes": "Shift boss", "Acolytes": "Acolyte leader", "Brood Brothers": "Sergeant", "Jackals": "Pack leader", "Metamorphs": "Metamorph leader"}
ODD = {"Neophytes": ("Flamer", "Webber", "Grenade launcher"), "Brood Brothers": ("Grenade launcher", "Flamer"), "Acolytes": ("Heavy rock saw", "Demolition charge"), "Jackals": ("Demolition charge",)}
WEIGHTS = {"C": 70, "U": 25, "R": 5}
TEAM = 5
BIG = ("Aberrants", "Purestrains")  # each one counts as two places


def pick(rows, key):
    tier = random.choices(list(WEIGHTS), weights=list(WEIGHTS.values()))[0]
    opts = [r for r in rows if key(r) == tier] or [r for r in rows if key(r) == "C"] or list(rows)
    return random.choice(opts)


def one(name, places=1):
    _, per, hp, al, st, dx, weapons, note = OTHER[name]
    return {"name": name, "n": places * per, "hp": hp, "al": al, "str": random.randint(*st), "dex": random.randint(*dx),
            "weapon": pick(weapons, lambda r: r[1])[0], "note": note, "support": None, "d20": None, "odd": None, "under": None}


def host(count, mode=""):
    """[team] for this many places. The mind in charge, if there is one, is the first team's support."""
    table = {"nest": NEST, "garrison": GARRISON}.get(mode, UNITS)
    out, left = [], count
    while left > 0:
        size = min(TEAM, left)
        left -= size
        name = pick(list(table), lambda k: table[k][0])
        roll, sup = random.randint(1, 20) if size >= 4 else 0, None
        if count >= 10 and not out:
            size -= 1
            x = random.randint(1, 6)
            sup = one("Primus" if x <= 3 else "Magus" if x <= 5 else "Nexos")
        elif roll >= 11:
            size -= 1
            sup = one(pick(list(SUPPORT), lambda k: SUPPORT[k][0]))
        g = one(name, (size + 1) // 2 if name in BIG else size)
        g["support"], g["d20"] = sup, roll
        if g["n"] >= 4 and name in ODD:
            g["odd"] = random.choice(ODD[name])
        g["under"] = 6 if name == "Purestrains" else random.randint(1, 6)
        out.append(g)
    return out


def weapon_line(name):
    out = []
    for p in name.split(" + "):
        ap, dm, n, note = GUNS.get(p) or BLADES.get(p) or (None,) * 4
        if ap is not None:
            out.append(f"{p}" + (f" AP {ap}, {dm}, {n} {'shot' if p in GUNS else 'swing'}{'s' if n > 1 else ''}" if dm != "0" else f", {n} shot") + (f" ({note})" if note else ""))
    return "; ".join(out)


def show(u, indent="   "):
    print(f"{indent}{u['n']} x {u['name'].upper()}: {u['weapon']} | HP {u['hp']}{' each' if u['n'] > 1 else ''} | AL {u['al']} | STR {u['str']} (+{u['str'] // 10}) DEX {u['dex']} (+{u['dex'] // 10}) | {u['note']}")
    print(f"{indent}   {weapon_line(u['weapon'])}")
    if u["n"] >= 4 and u["name"] in LEADER:
        print(f"{indent}   the leader is the {LEADER[u['name']].upper()}: HP +10, +1 on every roll, 2 traits (roll_ally.py)")
    if u["odd"]:
        print(f"{indent}   one of them has: {weapon_line(u['odd'])}")
    if u["name"] in MIND:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from roll_ally import show_traits
        show_traits(2, False, False)


def main(args):
    if not args or not args[0].isdigit() or int(args[0]) < 1:
        sys.exit(__doc__)
    count = int(args[0])
    want = next((a.split("=", 1)[1].lower().replace("_", " ") for a in args[1:] if a.startswith("role=")), None)
    if want:
        name = next((k for k in OTHER if want in k.lower()), None)
        if not name:
            sys.exit(f"no unit called {want!r}: " + ", ".join(OTHER))
        return show(dict(one(name), n=count))
    mode = next((m for m in ("nest", "garrison") if any(a.lower() == m for a in args[1:])), "")
    teams = host(count, mode)
    print(f"GENESTEALER CULT{', ' + {'nest': 'A YOUNG NEST', 'garrison': 'INSIDE THE GARRISON'}[mode] if mode else ''}: {count} places, {len(teams)} team{'s' if len(teams) > 1 else ''} of up to {TEAM}")
    print("UNDER YOUR FEET: a team that's UNDER comes up on beat 2, ~15-20 m from us, out of a drain, a hatch or the floor, and the climb is its whole beat (Purestrains climb and strike together). Someone watching the grates (or an auspex) sees where, a beat early. THEIR AMBUSH: they come up on beat 1, and the ones up top (~40 m) act first. An ambush is always x2.5, never x3.")
    print("ONE MIND: no break check, no surrender. What one sees, they all know. Kill one quietly and it's a d6: 1-3 they all felt it.")
    print("THE MIND CALLS IT: half of them Down and whoever's in charge is still up: the rest go back down the holes in one beat, and they'll know you next time. The mind Down: they all lose the next beat, and then nobody ever leaves: they fight to the last.")
    print("ALL OF OURS DOWN: they kill nobody. You wake up hours later where you fell, and three of you, by die, have made the kiss's roll (genestealers.md, The kiss).")
    print("THE KISS (Purestrains, the Patriarch): someone Down with one on him for a whole beat, and nobody stopping it: a hidden CON vs 15, or he's one of theirs and doesn't know it (genestealers.md, The kiss).")
    if count < 10:
        print("NOBODY'S IN CHARGE HERE (fewer than 10): no mind, so they fight to the last.")
    for i, g in enumerate(teams, 1):
        print(f"== TEAM {i} (under? d6 {g['under']}: {'UNDER' if g['under'] >= 4 else 'up top, in plain sight'}" + (f"; d20 {g['d20']}" if g["d20"] else "; too few for support") + ")")
        show(g)
        if g["support"]:
            print("   IN CHARGE:" if g["support"]["name"] in MIND else "   SUPPORT:")
            show(g["support"], "      ")


if __name__ == "__main__":
    main(sys.argv[1:])
