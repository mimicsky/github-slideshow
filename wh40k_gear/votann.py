"""The Leagues of Votann, the Kin (the player's queue, Ash on Ostrava day 55; bestiary/votann.md). Called by roll_enemy.py:

  python3 roll_enemy.py votann COUNT [prospect | guild]      (kin works too)
  python3 roll_enemy.py votann N role=NAME      (N of one unit, any on the page: a kahl, a grimnyr, steeljacks...)

  no word:   an Oathband, a Kindred gone to war. Hearthkyn Warriors are the common team.
  prospect:  Hernkyn, the ones who go first: scouts and bikes.
  guild:     a mining guild on its own claim: Beserks, and the big guns off the rig.
They come in TEAMS of 5, by rarity (common 70, uncommon 25, rare 5). A team of 4 or more has its leader, a Theyn (HP +10, +1 on every roll),
one odd weapon if its unit has any, and a d20: 11+ and one place is SUPPORT (a medic, a scanner, a Grimnyr, a Kahl...).
No wealth roll. COUNT is size_force.py's: x1 or x1.25 (prospect always x1, guild x1.25 or x1.5). Steeljacks, Thunderkyn and Hearthguard count as two places each.
"""
import os
import random
import sys

# name: (AP, damage, shots, note)
GUNS = {
    "Autoch bolter": (10, "3d6 + 4", 2, ""),
    "Ion blaster": (8, "2d6 + 5", 3, "past ~40 m: -4"),
    "Bolt shotgun": (10, "3d6 + 4", 2, "past ~30 m: -4"),
    "Bolt revolver": (10, "3d6 + 4", 2, "nothing past ~30 m"),
    "Volkanite disintegrator": (8, "3d6 + 4", 2, "a heat ray: a solid hit and you're burning, 5 more a beat till it's out"),
    "Heavy volkanite disintegrator": (9, "3d6 + 6", 2, "a heat ray: a solid hit and you're burning, 5 more a beat till it's out"),
    "EtaCarn plasma gun": (12, "3d6 + 6", 2, "never overheats; past ~40 m: -4"),
    "EtaCarn plasma beamer": (12, "3d6 + 6", 1, "a straight line: one roll, and everyone standing in it; nothing past ~40 m"),
    "HYLas auto rifle": (6, "2d6 + 5", 4, ""),
    "HYLas rotary cannon": (6, "2d6 + 5", 6, "suppresses"),
    "Ion beamer": (9, "2d6 + 5", 1, "a straight line: one roll, and everyone standing in it; nothing past ~40 m"),
    "Magna-rail rifle": (15, "4d6 + 8", 1, "goes through you and into whoever's behind; 3 hull points"),
    "Magna-coil rifle": (12, "3d6 + 4", 1, "the distance counts one step nearer; cover doesn't count"),
    "Missile launcher": (4, "2d6 + 3", 1, "a frag, everyone within ~4 m; at a vehicle a krak, AP 13, 4d6 + 8, 2 hull points"),
    "APM launcher": (5, "2d6 + 5", 1, "everyone within ~4 m; or smoke, or a hole in a wall"),
    "Bolt cannon": (10, "3d6 + 6", 3, "suppresses; 1 hull point a hit"),
    "SP conversion beamer": (10, "3d6 + 4", 1, "gets worse the further off you are: past ~40 m AP 14, 4d6 + 8, 2 hull points"),
    "Graviton blast cannon": (10, "2d6 + 5", 2, "your own weight does it: +1 damage for each step of your armour; 1 hull point a hit"),
    "Graviton rifle": (10, "2d6 + 5", 1, "your own weight does it: +1 damage for each step of your armour; 1 hull point"),
    "Mole grenade launcher": (6, "2d6 + 5", 1, "goes under the floor and comes up beneath you, everyone within ~4 m: cover doesn't count"),
    "Ancestors' wrath": (8, "3d6 + 4", 1, "psychic: cover doesn't count; nothing past ~40 m"),
    "Earthshaker": (6, "2d6 + 5", 1, "comes down from out of sight, everyone within ~6 m; whoever it hits is knocked flat"),
    "HYLas beam cannon": (13, "4d6 + 8", 1, "a straight line: one roll, and everyone standing in it; 3 hull points"),
    "Twin bolt cannon": (10, "3d6 + 6", 4, "suppresses; 1 hull point a hit"),
    "Magna-coil autocannon": (9, "3d6 + 6", 3, "1 hull point a hit"),
    "Cyclic ion cannon": (9, "3d6 + 6", 4, "1 hull point a hit"),
    "Heavy magna-rail cannon": (16, "4d6 + 8", 1, "4 hull points"),
}
# up close: (AP, damage, swings, note); the STR is already in it
BLADES = {
    "Fist, boot and stock": (3, "2d6 + 4", 1, "anyone with only a gun"),
    "Plasma knife": (10, "2d6 + 5", 2, "power"),
    "Plasma sword": (11, "3d6 + 6", 2, "power"),
    "Heavy plasma axe": (12, "3d6 + 8", 2, "power; 1 hull point"),
    "Concussion maul": (11, "4d6 + 6", 1, "whoever it hits is knocked flat; 2 hull points"),
    "Twin concussion gauntlets": (11, "3d6 + 6", 3, "1 hull point a hit"),
    "Concussion gauntlet": (12, "3d6 + 8", 2, "1 hull point a hit"),
    "Graviton hammer": (11, "3d6 + 8", 2, "2 hull points"),
    "Ward stave": (10, "3d6 + 4", 2, "power"),
    "Mass hammer": (13, "4d6 + 8", 2, "whoever it hits is knocked flat; 3 hull points"),
    "Forgewrought plasma axe": (12, "3d6 + 8", 3, "power; 1 hull point a hit"),
}
# name: (rarity, bodies a place, HP, AL, STR range, DEX range, [(weapon, rarity)], note)
UNITS = {
    "Hearthkyn Warriors": ("C", 1, 60, 5, (40, 50), (30, 40), [("Autoch bolter", "C"), ("Ion blaster", "U")], "the Kindred itself, in sealed void suits: miners, cooks and pilots who all drill; one of the five is an Ironkin"),
    "Hernkyn Yaegirs": ("C", 1, 50, 4, (35, 45), (40, 50), [("Bolt shotgun + Plasma knife", "C"), ("Bolt revolver + Plasma knife", "C")], "the scouts, lean for Kin: start hidden, ~50 m off, in cloaks; 2 harder to hit again past ~30 m"),
    "Cthonian Beserks": ("U", 1, 80, 3, (60, 70), (25, 35), [("Heavy plasma axe", "C"), ("Concussion maul", "U")], "deep miners full of stimms and augmetics: no states, no Down, they stop at 0; ~30 m a beat"),
    "Hernkyn Pioneers": ("U", 1, 70, 5, (35, 45), (40, 50), [("Bolt shotgun", "C")], "outriders on floating trikes, ~60 m a beat; 2 harder to hit"),
    "Brokhyr Thunderkyn": ("U", 1, 60, 5, (45, 55), (30, 40), [("Bolt cannon", "C"), ("Graviton blast cannon", "U"), ("SP conversion beamer", "U")], "engineers in lifting frames, with the guns that go on trucks"),
    "Ironkin Steeljacks": ("U", 1, 80, 8, (55, 65), (35, 45), [("Heavy volkanite disintegrator", "C"), ("Autoch bolter + Plasma sword", "C")], "machines who are people: no states, no Down, no fear, no poison; psychic things of the mind don't work on them"),
    "Einhyr Hearthguard": ("R", 1, 80, 8, (60, 70), (30, 40), [("EtaCarn plasma gun + Concussion gauntlet", "C"), ("Volkanite disintegrator + Concussion gauntlet", "C")], "the best of a whole Kindred, in exo-armour like a small tank; ~15 m a beat"),
}
PROSPECT = {"Hernkyn Yaegirs": UNITS["Hernkyn Yaegirs"], "Hernkyn Pioneers": ("C",) + UNITS["Hernkyn Pioneers"][1:]}
GUILD = {"Cthonian Beserks": ("C",) + UNITS["Cthonian Beserks"][1:], "Hearthkyn Warriors": UNITS["Hearthkyn Warriors"], "Brokhyr Thunderkyn": UNITS["Brokhyr Thunderkyn"]}
SUPPORT = {
    "Medic": ("C", 1, 60, 5, (35, 45), (30, 40), [("Autoch bolter", "C")], "each beat one of theirs near him gets 15 HP back, or one who's Down gets up on 20 HP, once each"),
    "Scanner": ("C", 1, 60, 5, (35, 45), (30, 40), [("Autoch bolter", "C")], "sees through walls, smoke and cloaks: nobody hides from his team, and cover's worth 2 less against it"),
    "Grimnyr": ("U", 1, 60, 5, (35, 45), (30, 40), [("Ancestors' wrath + Ward stave", "C")], "a Living Ancestor, a psyker behind machines: the first hit on his team each beat stops in the air"),
    "Iron-master": ("U", 1, 60, 7, (50, 60), (30, 40), [("Graviton rifle + Graviton hammer", "C")], "the engineer, with three little E-COGs: each beat one hull point or 20 HP for a machine, Ironkin too"),
    "Memnyr": ("U", 1, 60, 6, (40, 50), (30, 40), [("Autoch bolter", "C")], "an Ironkin strategist, who has already worked it out: +1 to hit for all of them; no states, no Down"),
    "Einhyr Champion": ("U", 1, 90, 8, (70, 80), (35, 45), [("Autoch bolter + Mass hammer", "C")], "takes the first hit each beat for the leader near him; ~20 m a beat"),
    "Kahl": ("R", 1, 80, 7, (50, 60), (35, 45), [("Volkanite disintegrator + Forgewrought plasma axe", "C")], "the one who signed for all this. RAMPART CREST: a d6 for each hit on him or his team, a 6 stops. One of you starts with a MARK: his choice"),
}
CREW = ("U", 1, 60, 5, (45, 55), (30, 40), [("Earthshaker", "C")], "a mortar that throws tremors, ~150 m back behind something, and the two who feed it")
PLACED = {"Earthshaker crew": CREW}
OTHER = {**UNITS, **SUPPORT, **PLACED}
LEADER = {"Hearthkyn Warriors": "Theyn, with a plasma sword", "Hernkyn Yaegirs": "Theyn", "Cthonian Beserks": "Theyn", "Hernkyn Pioneers": "Theyn", "Ironkin Steeljacks": "Theyn", "Einhyr Hearthguard": "Hesyr"}
ODD = {"Hearthkyn Warriors": ("HYLas auto rifle", "HYLas rotary cannon", "Magna-rail rifle", "EtaCarn plasma beamer", "Missile launcher"),
       "Hernkyn Yaegirs": ("Magna-coil rifle", "APM launcher"), "Cthonian Beserks": ("Twin concussion gauntlets", "Mole grenade launcher"),
       "Hernkyn Pioneers": ("HYLas rotary cannon", "Ion beamer")}
WANT = ("what's under your feet, and you off it by dark", "passage, and your word you never saw them", "a machine or a relic you've got, and they'll pay well over its worth",
        "one person: they've a grudge on him, signed and dated", "the same thing you came for: split it, or race you", "a job done that Kin can't be seen doing")
WEIGHTS = {"C": 70, "U": 25, "R": 5}
TEAM = 5
BIG = ("Brokhyr Thunderkyn", "Ironkin Steeljacks", "Einhyr Hearthguard")  # each one counts as two places
MINDS = ("Grimnyr", "Iron-master", "Memnyr", "Einhyr Champion", "Kahl")


def pick(rows, key):
    tier = random.choices(list(WEIGHTS), weights=list(WEIGHTS.values()))[0]
    opts = [r for r in rows if key(r) == tier] or [r for r in rows if key(r) == "C"] or list(rows)
    return random.choice(opts)


def one(name, places=1):
    _, per, hp, al, st, dx, weapons, note = OTHER[name]
    return {"name": name, "n": places * per, "hp": hp, "al": al, "str": random.randint(*st), "dex": random.randint(*dx),
            "weapon": pick(weapons, lambda r: r[1])[0], "note": note, "support": None, "d20": None, "odd": None}


def host(count, mode=""):
    """[team] for this many places."""
    table = {"prospect": PROSPECT, "guild": GUILD}.get(mode, UNITS)
    names = list(table) + ([] if mode else ["Hearthkyn Warriors"] * 2)
    helpers = {"prospect": ("Medic", "Scanner"), "guild": ("Medic", "Iron-master", "Earthshaker crew")}.get(mode, tuple(SUPPORT))
    out, left = [], count
    while left > 0:
        size = min(TEAM, left)
        left -= size
        name = pick(names, lambda k: table[k][0])
        roll, sup = random.randint(1, 20) if size >= 4 else 0, None
        if roll >= 11:
            size -= 1
            sup = one(pick(helpers, lambda k: OTHER[k][0]))
        g = one(name, (size + 1) // 2 if name in BIG else size)
        g["support"], g["d20"] = sup, roll
        if g["n"] >= 4 and name in ODD:
            g["odd"] = random.choice(ODD[name])
        out.append(g)
    return out


def weapon_line(name):
    out = []
    for p in name.split(" + "):
        ap, dm, n, note = GUNS.get(p) or BLADES.get(p) or (None,) * 4
        if ap is not None:
            out.append(f"{p} AP {ap}, {dm}, {n} {'shot' if p in GUNS else 'swing'}{'s' if n > 1 else ''}" + (f" ({note})" if note else ""))
    return "; ".join(out)


def show(u, indent="   "):
    print(f"{indent}{u['n']} x {u['name'].upper()}: {u['weapon']} | HP {u['hp']}{' each' if u['n'] > 1 else ''} | AL {u['al']} | STR {u['str']} (+{u['str'] // 10}) DEX {u['dex']} (+{u['dex'] // 10}) | {u['note']}")
    print(f"{indent}   {weapon_line(u['weapon'])}")
    if u["name"] in LEADER and u["n"] >= (2 if u["name"] in BIG else 4):
        print(f"{indent}   the leader is the {LEADER[u['name']].upper()}: HP +10, +1 on every roll, 2 traits (roll_ally.py)")
    if u["odd"]:
        print(f"{indent}   one of them has: {weapon_line(u['odd'])}")
    if u["name"] in MINDS:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from roll_ally import show_traits
        show_traits(2, False, False)


def main(args):
    if not args or not args[0].isdigit() or int(args[0]) < 1:
        sys.exit(__doc__)
    count = int(args[0])
    want = next((a.split("=", 1)[1].lower().replace("_", " ").replace("â", "a").replace("ô", "o") for a in args[1:] if a.startswith("role=")), None)
    if want:
        name = next((k for k in OTHER if want in k.lower()), None)
        if not name:
            sys.exit(f"no unit called {want!r}: " + ", ".join(OTHER))
        return show(dict(one(name), n=count))
    mode = next((m for m in ("prospect", "guild") if any(a.lower() == m for a in args[1:])), "")
    teams = host(count, mode)
    print(f"THE KIN, {({'prospect': 'HERNKYN PROSPECTORS', 'guild': 'A MINING GUILD ON ITS CLAIM'})[mode] if mode else 'an OATHBAND'}: {count} places, {len(teams)} team{'s' if len(teams) > 1 else ''} of up to {TEAM}")
    x = random.randint(1, 6)
    print(f"THEY TALK FIRST, unless there's already blood: whoever leads names a price before beat 1. What they want, d6 {x}: {WANT[x - 1]}. Agreed is agreed, to the letter, both ways.")
    print("STEADY: their guns balance themselves. They walk and shoot with no penalty. Slow: ~20 m a beat unless it says.")
    print("THE GRUDGE: whoever puts one of theirs Down gets a MARK (count it in the open, by name, 2 at most). One mark: all of them +1 to hit him. Two: +2, and +3 on every hit.")
    print("THE COST: no break check, no surrender. Half of them Down and they stop, and offer terms (votann.md, The bill). No deal: they walk off in good order with their own, and the marks stay for good.")
    for i, g in enumerate(teams, 1):
        print(f"== TEAM {i} (" + (f"d20 {g['d20']}" if g["d20"] else "too few for support") + ")")
        show(g)
        if g["support"]:
            print("   SUPPORT:")
            show(g["support"], "      ")


if __name__ == "__main__":
    main(sys.argv[1:])
