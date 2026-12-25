"""The Eldar (the player's queue, Ash on Ostrava day 55; bestiary/eldar.md). Called by roll_enemy.py:

  python3 roll_enemy.py eldar COUNT [corsair]
  python3 roll_enemy.py eldar N role=NAME      (N of one unit, any on the page: a farseer, fire dragons, wraithguard, a wraithlord...)

  corsair:  Eldar pirates, no craftworld: Voidreavers and Voidscarred, and whoever they've hired.
They come in TEAMS of 5, by rarity (common 70, uncommon 25, rare 5). A full Aspect team has its Exarch (HP 70, +2 on every roll).
A d20 for each team of 4 or more: 11+ and one place is SUPPORT (a weapon platform, a jetbike, a Warlock, a Farseer...).
No wealth roll: everything they carry is good. COUNT is size_force.py's: x1-1.5, not the rich column. They're dying out. Wraithguard and
Wraithblades count as two places each.
"""
import os
import random
import sys

# name: (AP, damage, shots, note)
GUNS = {
    "Shuriken catapult": (5, "2d6 + 3", 3, "BLADES; past ~60 m: -4"),
    "Avenger shuriken catapult": (6, "2d6 + 3", 4, "BLADES; past ~60 m: -4"),
    "Shuriken pistol": (5, "2d6 + 3", 2, "BLADES; nothing past ~30 m"),
    "Shuriken rifle": (5, "2d6 + 3", 2, "BLADES; one band nearer"),
    "Ranger long rifle": (6, "2d6 + 5", 1, "two bands nearer; a solid hit finds the gap: armour doesn't count"),
    "Lasblaster": (6, "2d6 + 5", 3, ""),
    "Dragon fusion gun": (14, "4d6 + 8", 1, "melta: nothing past ~30 m; 2 hull points"),
    "Reaper launcher": (10, "3d6 + 6", 2, "two bands nearer; cover doesn't count"),
    "Death spinner": (7, "2d6 + 5", 3, "a net of wire: nothing past ~30 m; cover doesn't count"),
    "Laser lance": (12, "3d6 + 6", 1, "nothing past ~15 m; also what it hits with up close"),
    "Wraithcannon": (14, "4d6 + 8", 1, "DISTORTION: armour doesn't count, and a solid hit is straight to Down; nothing past ~40 m; 2 hull points"),
    "Neuro disruptor": (14, "2d6 + 5", 1, "burns the nerves: armour doesn't count; nothing past ~30 m"),
    "Shuriken cannon": (7, "3d6 + 4", 3, "BLADES"),
    "Scatter laser": (5, "2d6 + 5", 6, ""),
    "Starcannon": (11, "3d6 + 6", 2, "plasma"),
    "Bright lance": (14, "4d6 + 8", 1, "one band nearer; 3 hull points"),
    "Destructor": (8, "3d6 + 4", 1, "a blast from the mind: nothing past ~40 m; cover doesn't count"),
}
# up close: (AP, damage, swings, note); the STR is already in it
BLADES = {
    "Aeldari blade": (6, "2d6 + 5", 3, ""),
    "Knife or stock": (4, "2d6 + 3", 1, "anyone with only a gun"),
    "Banshee blade": (11, "3d6 + 5", 3, "power"),
    "Scorpion chainsword": (7, "2d6 + 7", 3, "and the mandiblasters sting first: AP 4, 2d6 + 2, no defence roll"),
    "Harlequin's blade": (8, "2d6 + 6", 4, ""),
    "Harlequin's kiss": (14, "3d6 + 8", 2, "a tube punched into you: armour doesn't count"),
    "Witchblade": (12, "3d6 + 7", 2, "it hits as hard as he thinks it does"),
    "Singing spear": (12, "3d6 + 7", 2, "can be thrown ~30 m, and it comes back"),
    "Star glaive": (12, "3d6 + 7", 3, "power"),
    "Ghostswords": (11, "3d6 + 8", 3, "power"),
    "Ghostaxe": (13, "4d6 + 10", 2, "power"),
    "Ghostglaive": (14, "4d6 + 12", 2, "2 hull points"),
}
# name: (rarity, bodies a place, HP, AL, STR range, DEX range, [(weapon, rarity)], note)
UNITS = {
    "Guardian Defenders": ("C", 1, 50, 4, (20, 30), (45, 55), [("Shuriken catapult", "C")], "the militia: bakers and poets, and they still out-shoot a Guardsman"),
    "Rangers": ("C", 1, 50, 2, (20, 30), (55, 65), [("Ranger long rifle + Shuriken pistol", "C")], "start hidden, ~100 m off; the cloak: 4 harder to hit past ~30 m, not 2"),
    "Dire Avengers": ("C", 1, 50, 6, (25, 35), (55, 65), [("Avenger shuriken catapult", "C")], "Aspect: the line. Walk forward shooting"),
    "Storm Guardians": ("U", 1, 50, 4, (20, 30), (45, 55), [("Shuriken pistol + Aeldari blade", "C")], "militia who go in close; one of them has a fusion gun"),
    "Howling Banshees": ("U", 1, 50, 5, (30, 40), (65, 75), [("Shuriken pistol + Banshee blade", "C")], "Aspect: ~40 m a beat; the scream: the first time they hit you, WIS vs 13, or no defence roll that beat"),
    "Striking Scorpions": ("U", 1, 50, 7, (40, 50), (50, 60), [("Shuriken pistol + Scorpion chainsword", "C")], "Aspect: start hidden, in the shadows, and come out in the middle of you"),
    "Fire Dragons": ("U", 1, 50, 7, (30, 40), (50, 60), [("Dragon fusion gun", "C")], "Aspect: tank killers; a melta bomb each"),
    "Dark Reapers": ("U", 1, 50, 7, (30, 40), (55, 65), [("Reaper launcher", "C")], "Aspect: stand far back and don't move (-2 if they did); not harder to hit"),
    "Swooping Hawks": ("U", 1, 50, 5, (25, 35), (55, 65), [("Lasblaster", "C")], "Aspect: fly, ~50 m a beat; a frag dropped as they pass over"),
    "Warp Spiders": ("R", 1, 50, 7, (30, 40), (55, 65), [("Death spinner", "C")], "Aspect: jump through the warp, ~50 m, anywhere; a d20 each jump, on a 1 one never comes out"),
    "Shining Spears": ("R", 1, 60, 7, (35, 45), (60, 70), [("Laser lance", "C")], "Aspect: jetbikes, ~60 m a beat, in, through and gone"),
    "Wraithguard": ("R", 1, 110, 8, (60, 70), (25, 30), [("Wraithcannon", "C")], "the dead, in bodies of wraithbone; ~15 m a beat; no states, no fear; not harder to hit"),
    "Wraithblades": ("R", 1, 90, 8, (65, 75), (30, 35), [("Ghostswords", "C"), ("Ghostaxe", "C")], "the dead, angry; ~20 m a beat; no states, no fear; not harder to hit; the axe comes with a forceshield: 2 harder to hit"),
    "Harlequins": ("R", 1, 50, 2, (30, 40), (75, 85), [("Shuriken pistol + Harlequin's blade", "C"), ("Shuriken pistol + Harlequin's kiss", "U")], "dancers in masks, ~40 m a beat; 4 harder to hit, not 2"),
}
ASPECT = ("Dire Avengers", "Howling Banshees", "Striking Scorpions", "Fire Dragons", "Dark Reapers", "Swooping Hawks", "Warp Spiders", "Shining Spears")
CORSAIR = {
    "Corsair Voidreavers": ("C", 1, 50, 4, (25, 35), (50, 60), [("Shuriken rifle", "C"), ("Shuriken pistol + Aeldari blade", "C")], "pirates: laughing, painted, no two alike"),
    "Corsair Voidscarred": ("U", 1, 50, 6, (30, 40), (55, 65), [("Shuriken rifle", "C"), ("Shuriken pistol + Aeldari blade", "C")], "the prince's own; one has a long rifle, one a neuro disruptor"),
    "Rangers": UNITS["Rangers"],
    "Harlequins": UNITS["Harlequins"],
}
SUPPORT = {
    "Weapon platform": ("C", 1, 60, 5, (20, 30), (45, 55), [("Shuriken cannon", "C"), ("Scatter laser", "C"), ("Starcannon", "U"), ("Bright lance", "U")], "a floating gun and the Guardian who points it; ~15 m a beat; not harder to hit"),
    "Windrider": ("C", 1, 60, 5, (25, 35), (55, 65), [("Avenger shuriken catapult", "C"), ("Scatter laser", "U")], "a jetbike, ~60 m a beat"),
    "Warlock": ("C", 1, 50, 5, (30, 40), (55, 65), [("Destructor + Witchblade", "C"), ("Destructor + Singing spear", "C")], "a psyker; his team is 2 harder again to hit while he's up"),
    "Farseer": ("U", 1, 60, 6, (30, 40), (60, 70), [("Destructor + Witchblade", "C"), ("Destructor + Singing spear", "C")], "THREE FATE DICE, rolled openly when the fight starts; and one person a beat is doomed: +2 to hit him"),
    "Spiritseer": ("U", 1, 50, 5, (30, 40), (55, 65), [("Destructor + Witchblade", "C")], "calls the dead: brings two Wraithguard"),
    "Autarch": ("R", 1, 70, 7, (40, 50), (65, 75), [("Dragon fusion gun + Star glaive", "C"), ("Reaper launcher + Star glaive", "U")], "their general: +1 to hit for everyone near him, and two orders a beat"),
}
PLACED = {  # the vehicle d6, or the story
    "Wraithlord": ("-", 1, 200, 8, (85, 95), (35, 40), [("Bright lance + Ghostglaive", "C"), ("Shuriken cannon + Ghostglaive", "C")], "a dead hero, eight metres tall; ~25 m a beat; +2 to hit it"),
    "War Walker": ("-", 1, "hull 3", "light", (60, 70), (50, 60), [("Shuriken cannon + Scatter laser", "C"), ("Bright lance + Shuriken cannon", "U")], "the light vehicle, on two legs, with a field: a d6 for each hit, a 5-6 never landed"),
    "Vyper": ("-", 1, "hull 3", "light", (30, 40), (60, 70), [("Shuriken cannon", "C"), ("Starcannon", "U"), ("Bright lance", "U")], "the other light vehicle: a two-man skimmer, ~60 m a beat; -3 to hit it (airborne)"),
}
OTHER = {**UNITS, **CORSAIR, **SUPPORT, **PLACED}
WEIGHTS = {"C": 70, "U": 25, "R": 5}
TEAM = 5
DEAD = ("Wraithguard", "Wraithblades")  # each one counts as two places
MINDS = ("Warlock", "Farseer", "Spiritseer", "Autarch")


def pick(rows, key):
    tier = random.choices(list(WEIGHTS), weights=list(WEIGHTS.values()))[0]
    opts = [r for r in rows if key(r) == tier] or [r for r in rows if key(r) == "C"] or list(rows)
    return random.choice(opts)


def one(name, places=1):
    _, per, hp, al, st, dx, weapons, note = OTHER[name]
    return {"name": name, "n": places * per, "hp": hp, "al": al, "str": random.randint(*st), "dex": random.randint(*dx),
            "weapon": pick(weapons, lambda r: r[1])[0], "note": note, "support": None, "d20": None}


def host(count, mode=""):
    """[team] for this many places."""
    out, left, table = [], count, CORSAIR if mode == "corsair" else UNITS
    while left > 0:
        size = min(TEAM, left)
        left -= size
        name = pick(list(table), lambda k: table[k][0])
        roll, sup = random.randint(1, 20) if size >= 4 else 0, None
        if roll >= 11:
            size -= 1
            sup = one(pick([k for k in SUPPORT if mode != "corsair" or k in ("Weapon platform", "Windrider", "Warlock")], lambda k: SUPPORT[k][0]))
        g = one(name, (size + 1) // 2 if name in DEAD else size)
        g["support"], g["d20"] = sup, roll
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
    al = f"AL {u['al']}" if isinstance(u["al"], int) else f"{u['al']} armour"
    hp = f"HP {u['hp']}{' each' if u['n'] > 1 else ''}" if isinstance(u["hp"], int) else u["hp"]
    print(f"{indent}{u['n']} x {u['name'].upper()}: {u['weapon']} | {hp} | {al} | STR {u['str']} (+{u['str'] // 10}) DEX {u['dex']} (+{u['dex'] // 10}) | {u['note']}")
    print(f"{indent}   {weapon_line(u['weapon'])}")
    if u["name"] in ASPECT and u["n"] >= 4:
        print(f"{indent}   one of them is the EXARCH: HP 70, +2 on every roll, 2 traits (roll_ally.py)")
    if u["name"] in MINDS:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from roll_ally import show_traits
        show_traits(2, False, False)
    if u["name"] == "Farseer":
        print(f"{indent}   FATE DICE: {', '.join(str(random.randint(1, 20)) for _ in range(3))} (d20s: each can take the place of one Eldar's roll, or one roll against an Eldar)")
    if u["name"] == "Spiritseer":
        show(one("Wraithguard", 2), indent + "   ")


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
    mode = "corsair" if any(a.lower().startswith("corsair") for a in args[1:]) else ""
    teams = host(count, mode)
    print(f"ELDAR{' CORSAIRS' if mode else ''}: {count} places, {len(teams)} team{'s' if len(teams) > 1 else ''} of up to {TEAM}")
    print("FIRST: on beat 1 they act before you do, unless they're surprised. NEVER STILL: they move and shoot in the same beat, no penalty, and they're 2 harder to hit. Pinned, held in melee or caught in a blast, they lose that.")
    print("BLADES (shuriken): a natural 18 or more goes through any armour. THEY COUNT THEIR DEAD: no break check. Half of them Down and the rest go, with their fallen and every stone they can reach.")
    for i, g in enumerate(teams, 1):
        print(f"== TEAM {i} (" + (f"d20 {g['d20']}" if g["d20"] else "too few for support") + ")")
        show(g)
        if g["support"]:
            print("   SUPPORT:")
            show(g["support"], "      ")


if __name__ == "__main__":
    main(sys.argv[1:])
