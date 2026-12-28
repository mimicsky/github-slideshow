"""The T'au Empire (the player's queue, Ash on Ostrava day 55; bestiary/tau.md). Called by roll_enemy.py:

  python3 roll_enemy.py tau COUNT [kroot | farsight]
  python3 roll_enemy.py tau N role=NAME      (N of one unit, any on the page: a Riptide, Kroot hounds, a shield drone...)

  kroot:    a Kroot kinband on its own, no T'au.        farsight: the Enclaves: more suits, no Ethereal.
They come in TEAMS of 5 places, by rarity (common 70, uncommon 25, rare 5). The
first team is always T'au (except kroot). A d20 for each full team: 11+ and one place is SUPPORT (a suit, a Fireblade, a Krootox...).
Drones come on top. Issue kit, so no wealth and no carry roll; a d12 pocket item each (type only, the DM picks). COUNT is size_force.py's (the rich column: few of them, well armed).
"""
import os
import random
import sys

# name: (AP, damage, shots, note)
GUNS = {
    "Pulse rifle": (7, "2d6 + 5", 2, "counts the distance one band nearer"),
    "Pulse carbine": (6, "2d6 + 5", 3, "past ~60 m: -4"),
    "Pulse blaster": (9, "3d6 + 4", 2, "inside ~10 m; to ~30 m AP 6, 2d6 + 5; nothing past it"),
    "Pulse pistol": (6, "2d6 + 3", 2, "one-handed"),
    "Rail rifle": (13, "3d6 + 6", 1, "one band nearer"),
    "Ion rifle": (8, "2d6 + 5", 3, "overcharge: AP 10, 3d6 + 4, a natural 1 burns him for 10"),
    "Longshot pulse rifle": (8, "3d6 + 4", 1, "two bands nearer; picks its man out of a crowd"),
    "Neutron blaster": (9, "2d6 + 5", 2, "past ~60 m: -4"),
    # the player's Star Wars list, as T'au pulse guns (Ash on Ostrava day 56; tau.md, The newer pulse guns)
    "Scout's pulse pistol": (6, "2d6 + 3", 2, "one-handed; +2 to hide"),
    "Boarding pulse pistol": (6, "2d6 + 3", 3, "one-handed; past ~30 m: -4; won't hole a hull"),
    "Duellist's pulse pistol": (8, "3d6 + 4", 1, "one-handed; a natural 1 and it's dead for a beat"),
    "Heavy pulse pistol": (9, "3d6 + 4", 1, "one-handed at STR 25; past ~30 m: -4"),
    "Rapid pulse carbine": (5, "2d6 + 3", 5, "past ~30 m: -4"),
    "Folding pulse carbine": (6, "2d6 + 5", 3, "folds: one-handed at -1; past ~60 m: -4"),
    "Hunter's pulse carbine": (7, "2d6 + 5", 3, "+1 on the first shot; past ~60 m: -4"),
    "Long pulse rifle": (7, "2d6 + 5", 2, "two bands nearer if he's braced or hasn't moved"),
    "Assault pulse carbine": (7, "2d6 + 5", 3, "folds: one-handed at -1; past ~60 m: -2"),
    "Marksman's pulse rifle": (8, "2d6 + 5", 2, "one band nearer; +1 aimed"),
    "Heavy pulse repeater": (7, "2d6 + 5", 5, "braced or -2; -2 on the shots of whoever it's firing at"),
    "Honour rifle": (7, "2d6 + 5", 3, "one band nearer"),
    "Burst cannon": (6, "2d6 + 5", 5, "-2 on the shots of whoever it's firing at"),
    "T'au plasma rifle": (11, "3d6 + 4", 2, "never overheats"),
    "Fusion blaster": (14, "4d6 + 8", 1, "nothing past ~40 m"),
    "Missile pod": (8, "2d6 + 5", 2, "~3 m round it"),
    "Cyclic ion blaster": (8, "2d6 + 5", 4, "overcharge as an ion rifle"),
    "Heavy rail rifle": (14, "4d6 + 8", 1, "two bands nearer; 2 hull points"),
    "High-yield missile pods": (8, "2d6 + 5", 4, "~3 m round each"),
    "Fusion collider": (14, "4d6 + 8", 2, "nothing past ~40 m"),
    "Cyclic ion raker": (8, "2d6 + 5", 6, "overcharge as an ion rifle"),
    "Lasgun": (3, "2d6 + 3", 4, ""),
    "Kroot rifle": (4, "2d6 + 3", 2, "bladed stock"),
    "Kroot carbine": (4, "2d6 + 3", 3, "past ~60 m: -4"),
    "Tanglebomb launcher": (4, "2d6 + 3", 1, "~5 m; DEX vs 13 or stuck fast for a beat"),
    "Farstalker firearm": (4, "2d6 + 5", 2, "one band nearer if he hasn't moved"),
    "Kroot hunting rifle": (6, "2d6 + 5", 1, "scoped: two bands nearer if he hasn't moved"),
    "Kroot scattergun": (5, "2d6 + 3", 2, "inside ~15 m; to ~30 m AP 1; nothing past it"),
    "Dvorgite skinner": (6, "2d6 + 5", 1, "~15 m cone, cover doesn't count"),
    "Londaxi tribalest": (8, "3d6 + 4", 1, ""),
    "Repeater cannon": (8, "2d6 + 5", 3, ""),
    "Kroot long gun": (8, "3d6 + 4", 1, "one band nearer"),
}
# name: (rarity, places a team, bodies a place, HP, AL, STR range, DEX range, [(gun, rarity)], leader, note)
TEAMS = {
    "Strike Team": ("C", 1, 50, 4, (10, 20), (25, 35), [("Pulse rifle", "C"), ("Pulse carbine", "U"), ("Long pulse rifle", "U"), ("Marksman's pulse rifle", "U"), ("Assault pulse carbine", "U"), ("Folding pulse carbine", "U")], "Shas'ui, with a markerlight and a pulse pistol", "the firing line"),
    "Breacher Team": ("U", 1, 50, 4, (15, 25), (25, 35), [("Pulse blaster", "C"), ("Rapid pulse carbine", "U"), ("Boarding pulse pistol", "U")], "Shas'ui, with a markerlight and a pulse pistol", "the only T'au who come to you"),
    "Pathfinder Team": ("U", 1, 50, 3, (10, 20), (30, 40), [("Pulse carbine", "C"), ("Hunter's pulse carbine", "U")], "Shas'ui", "scouts: every one has a markerlight and a scout's pulse pistol"),
    "Kroot Carnivores": ("C", 1, 50, 0, (35, 45), (35, 45), [("Kroot rifle", "C"), ("Kroot carbine", "U")], "Long-quill", "through the cover, then blades"),
    "Kroot Farstalkers": ("U", 1, 50, 2, (35, 45), (40, 50), [("Farstalker firearm", "C")], "Kill-broker", "start hidden; two hounds with them"),
    "Gue'vesa": ("U", 1, 50, 2, (20, 35), (20, 35), [("Lasgun", "C"), ("Pulse carbine", "U"), ("Folding pulse carbine", "U")], "Gue'vesa'ui", "humans who joined; talk like it"),
    "Vespid Stingwings": ("R", 1, 50, 4, (30, 40), (40, 50), [("Neutron blaster", "C")], "Strain leader", "fly, ~40 m a beat"),
}
PISTOLS = [("Pulse pistol", "C"), ("Duellist's pulse pistol", "U"), ("Heavy pulse pistol", "U")]  # a leader's sidearm (day 56)
FIRE = ("Strike Team", "Breacher Team", "Pathfinder Team")
KROOT = ("Kroot Carnivores", "Kroot Farstalkers")
# name: (rarity, bodies, HP, AL, STR range, DEX range, [(weapons, rarity)], note)
SUPPORT = {
    "Crisis Battlesuit": ("C", 1, 80, 7, (70, 80), (30, 40), [("2 x Burst cannon", "C"), ("Burst cannon + Missile pod", "C"), ("2 x T'au plasma rifle", "U"), ("2 x Fusion blaster", "U")], "jumps ~40 m a beat; fires both guns"),
    "Cadre Fireblade": ("U", 1, 60, 4, (20, 30), (40, 50), [("Pulse rifle", "C")], "markerlight; his team fires one more shot each"),
    "Firesight Marksman": ("U", 1, 60, 4, (15, 25), (40, 50), [("Pulse pistol", "C")], "starts hidden; markerlight; his three sniper drones do the shooting"),
    "Broadside Battlesuit": ("U", 1, 90, 8, (75, 85), (25, 35), [("Heavy rail rifle", "C"), ("High-yield missile pods", "C")], "~10 m a beat; long range"),
    "Stealth Battlesuit": ("U", 3, 60, 7, (45, 55), (35, 45), [("Burst cannon", "C"), ("Fusion blaster", "U")], "start hidden; +4 to hit past ~15 m"),
    "Ghostkeel Battlesuit": ("R", 1, 110, 8, (85, 95), (35, 45), [("Fusion collider", "C"), ("Cyclic ion raker", "C")], "starts hidden; +4 to hit past ~15 m"),
    "Ethereal": ("R", 1, 50, 0, (15, 25), (40, 50), [("Honour blade", "C")], "nobody who sees him breaks; Down, a d6 (the page)"),
}
KSUPPORT = {
    "Kroot hound": ("C", 4, 30, 0, (35, 45), (45, 55), [("Bite", "C")], "~50 m a beat; smells what's hidden"),
    "Krootox Rider": ("C", 1, 80, 2, (75, 85), (20, 30), [("Repeater cannon", "C")], "a gun on an ape; fists up close"),
    "Kroot Shaper": ("U", 1, 60, 2, (45, 55), (45, 55), [("Ritual blades", "C")], "d6: 1-2 War, 3-4 Trail, 5-6 Flesh Shaper (and a Kroot scattergun)"),
    "Krootox Rampager": ("U", 1, 80, 2, (80, 90), (25, 35), [("Krootox fists", "C")], "charges, ~35 m a beat"),
    "Kroot Lone-spear": ("R", 1, 80, 2, (50, 60), (45, 55), [("Kroot long gun", "C")], "starts hidden; rides a Kalamandra"),
}
DRONES = {
    "Gun drone": ("C", 1, 20, 4, (0, 0), (20, 20), [("Pulse carbine", "C")], "floats"),
    "Marker drone": ("C", 1, 20, 4, (0, 0), (30, 30), [("Markerlight", "C")], "floats"),
    "Shield drone": ("U", 1, 20, 4, (0, 0), (20, 20), [("No weapon", "C")], "takes one hit a beat for its team, no roll"),
}
SPECIAL_DRONES = {  # a Pathfinder team's second drone (the player asked how drones work, day 55)
    "Pulse accelerator drone": ("C", 1, 20, 4, (0, 0), (20, 20), [("No weapon", "C")], "its team's pulse guns count the distance one band nearer still, and carbines lose the -4 past ~60 m"),
    "Grav-inhibitor drone": ("C", 1, 20, 4, (0, 0), (20, 20), [("No weapon", "C")], "pushes back anyone who comes at its team: nobody can sprint within ~15 m of it, and -2 in melee against its team"),
    "Recon drone": ("U", 1, 30, 4, (0, 0), (20, 20), [("Burst cannon", "C")], "shoots at -2; finds anyone hidden within ~30 m; cover counts one step lighter against its team"),
    "Guardian drone": ("U", 1, 20, 4, (0, 0), (20, 20), [("No weapon", "C")], "a thin field over its team: a d6 for each hit on one of them, a 6 stops it"),
}
SNIPER = {"Sniper drone": ("-", 1, 20, 4, (0, 0), (30, 30), [("Longshot pulse rifle", "C")], "one of a Firesight Marksman's three; hidden till it fires; -4 once he's Down")}
PLACED = {  # the vehicle d6, or the story
    "Riptide Battlesuit": ("-", 1, 130, 9, (95, 100), (30, 40), [("Heavy burst cannon", "C"), ("Ion accelerator", "C")], "the 5-6 when a tank rolls; 2 actions a beat"),
    "Stormsurge": ("-", 1, "hull 14", "tank", (100, 100), (20, 20), [("Pulse blast cannon", "C")], "story only"),
}
OTHER = {**SUPPORT, **KSUPPORT, **DRONES, **SPECIAL_DRONES, **SNIPER, **PLACED}
# Worn (the player, day 55: armour for the T'au; the page, The armour)
ARMOUR = {"Strike Team": "combat armour", "Breacher Team": "combat armour", "Pathfinder Team": "recon armour", "Kroot Carnivores": "hide and harness",
          "Kroot Farstalkers": "scavenged leathers", "Gue'vesa": "flak", "Vespid Stingwings": "crystal plates", "Crisis Battlesuit": "XV8",
          "Cadre Fireblade": "combat armour", "Firesight Marksman": "combat armour", "Broadside Battlesuit": "XV88", "Stealth Battlesuit": "XV25", "Ghostkeel Battlesuit": "XV95",
          "Ethereal": "robes", "Kroot Shaper": "scavenged leathers", "Krootox Rider": "the beast's hide", "Krootox Rampager": "the beast's hide", "Kroot Lone-spear": "the beast's hide", "Riptide Battlesuit": "XV104"}
# Pockets (the player, day 55): one d12 a person, the TYPE only; the DM picks the item (codex Part 8, Random item). Gue'vesa roll the human table.
TAU_ITEM = {1: "junk", 2: "keepsake", 3: "FULL CELL for his gun", 4: "part-used cell (a d6: 1-3 a third, 4-6 two thirds)", 5: "trade goods", 6: "valuable",
            7: "heirloom", 8: "consumable", 9: "trinket or tool", 10: "STORY INFO (threads already in play only)", 11: "food, 1 portion", 12: "food, 2 portions"}
KROOT_ITEM = {**TAU_ITEM, 2: "trophy", 3: "full pouch of Kroot rounds", 4: "loose Kroot rounds", 5: "his pay so far"}
HUMAN_ITEM = {**TAU_ITEM, 3: "spare pack or cell for his gun", 4: "loose rounds or a part-used pack", 5: "extra money"}
PEOPLE = ("Crisis Battlesuit", "Firesight Marksman", "Cadre Fireblade", "Broadside Battlesuit", "Stealth Battlesuit", "Ghostkeel Battlesuit", "Ethereal", "Krootox Rider", "Kroot Shaper", "Kroot Lone-spear")
WEIGHTS = {"C": 70, "U": 25, "R": 5}
TEAM = 5


def pick(rows, key):
    tier = random.choices(list(WEIGHTS), weights=list(WEIGHTS.values()))[0]
    opts = [r for r in rows if key(r) == tier] or [r for r in rows if key(r) == "C"] or list(rows)
    return random.choice(opts)


def one(name):
    _, n, hp, al, st, dx, weapons, note = OTHER[name]
    return {"name": name, "n": n, "hp": hp, "al": al, "str": random.randint(*st), "dex": random.randint(*dx),
            "weapon": pick(weapons, lambda r: r[1])[0], "note": note}


def team(name, places):
    _, per, hp, al, st, dx, guns, leader, note = TEAMS[name]
    gun = pick(guns, lambda r: r[1])[0]
    n = places * per
    special = []
    worn = ARMOUR[name]
    if name == "Gue'vesa":  # who they are, a d6 a team (the player, day 55): said no and were taken, said yes, or earned it
        d6 = random.randint(1, 6)
        if d6 <= 2:
            gun, al, worn, leader, note = "Lasgun", 0, "a grey work coat", "Gue'vesa'ui, in flak (AL 2): he said yes, and he's watching them", "PENITENTS: they said no and were captured; break check 1-10 they drop their guns and come over to you; they can be called over mid-fight (tau.md: 10 winning, 13 a real chance, 17 losing; +2 while their overseer's up)"
        elif d6 >= 5:
            gun, al, worn, leader, note = "Pulse rifle", 4, "combat armour cut for a human", "Gue'vesa'vre, with a markerlight", "PROVEN: humans in Fire Warrior kit, with something to show"
    if name == "Pathfinder Team" and n >= 3:
        special = [random.choice(("Rail rifle", "Ion rifle"))]
    elif name == "Strike Team" and n >= 4:
        special = ["Heavy pulse repeater"] if random.randint(1, 6) >= 5 else []
    elif name == "Kroot Carnivores" and n >= 5:
        special = ["Tanglebomb launcher"] if random.randint(1, 6) >= 4 else []
    elif name == "Kroot Farstalkers" and n >= 3:
        special = [random.choice(("Dvorgite skinner", "Londaxi tribalest")), "Kroot hunting rifle"] + (["Kroot scattergun"] if n >= 4 and random.randint(1, 6) >= 5 else [])
    if "a pulse pistol" in leader:
        side = pick(PISTOLS, lambda r: r[1])[0]
        leader = leader.replace("a pulse pistol", f"a {side[0].lower() + side[1:]} (AP {GUNS[side][0]}, {GUNS[side][1]}, {GUNS[side][2]} shot{'s' if GUNS[side][2] > 1 else ''}; {GUNS[side][3]})")
    drones = []
    if name in FIRE and places >= 3:
        drones = [one(pick(list(DRONES), lambda k: DRONES[k][0]))]
        if name == "Pathfinder Team":
            drones.append(one(pick(list(SPECIAL_DRONES), lambda k: SPECIAL_DRONES[k][0])))
    pets = [dict(one("Kroot hound"), n=2)] if name == "Kroot Farstalkers" and n >= 3 else []
    return {"name": name, "n": n, "hp": hp, "al": al, "str": random.randint(*st), "dex": random.randint(*dx), "gun": gun, "special": special, "worn": worn,
            "leader": leader if n >= 3 else "none", "note": note, "drones": drones + pets, "support": None, "d20": None}


def cadre(count, mode=""):
    """[team] for this many places."""
    out, left = [], count
    while left > 0:
        size = min(TEAM, left)
        left -= size
        names = KROOT if mode == "kroot" else FIRE if not out else tuple(TEAMS)
        name = pick(list(names), lambda k: TEAMS[k][0])
        roll = random.randint(1, 20) if size == TEAM else 0
        need = 8 if mode == "farsight" else 11
        support = None
        if roll >= need:
            size -= 1
            table = KSUPPORT if name in KROOT else SUPPORT
            opts = [k for k in table if not (mode == "farsight" and k == "Ethereal") and not (k == "Ethereal" and any(t["support"] and t["support"]["name"] == k for t in out))]
            support = one(pick(opts, lambda k: table[k][0]))
        t = team(name, size)
        t["support"], t["d20"] = support, roll
        if support and support["name"] == "Ethereal" and size >= 2:
            t["special"] = ["Honour rifle", "Honour rifle"]  # two of the team are his guard
        if support and support["name"] == "Firesight Marksman":
            t["drones"].append(dict(one("Sniper drone"), n=3))
        out.append(t)
    return out


def gun_line(name):
    parts = [p.replace("2 x ", "") for p in name.split(" + ")]
    return "; ".join(f"{p} AP {GUNS[p][0]}, {GUNS[p][1]}, {GUNS[p][2]} shot{'s' if GUNS[p][2] > 1 else ''}" + (f" ({GUNS[p][3]})" if GUNS[p][3] else "")
                     for p in parts if p in GUNS)


def pockets(name, n):
    table = HUMAN_ITEM if name == "Gue'vesa" else KROOT_ITEM if name.startswith("Kroot") else TAU_ITEM
    return " · ".join(f"{d} {table[d]}" for d in (random.randint(1, 12) for _ in range(n)))


def show(u, n=None):
    n = n or u["n"]
    line = f"   {n} x {u['name'].upper()}: {u['weapon']} | HP {u['hp']}{' each' if n > 1 else ''} | AL {u['al']}{' (' + (u.get('worn') or ARMOUR[u['name']]) + ')' if u.get('worn') or u['name'] in ARMOUR else ''} | STR {u['str']} (+{u['str'] // 10}) DEX {u['dex']} (+{u['dex'] // 10}) | {u['note']}"
    print(line + (f"\n      {gun_line(u['weapon'])}" if gun_line(u["weapon"]) else ""))
    if u["name"] in PEOPLE or u["name"] in TEAMS:
        print(f"      pockets (d12 each; the DM picks the thing): {pockets(u['name'], n)}")


def main(args):
    if not args or not args[0].isdigit() or int(args[0]) < 1:
        sys.exit(__doc__)
    count = int(args[0])
    want = next((a.split("=", 1)[1].lower().replace("_", " ") for a in args[1:] if a.startswith("role=")), None)
    if want:
        name = next((k for k in OTHER if want in k.lower()), None)
        if name:
            show(one(name), count)
            return show(one("Sniper drone"), 3 * count) if name == "Firesight Marksman" else None
        name = next((k for k in TEAMS if want in k.lower()), None)
        if not name:
            sys.exit(f"no unit called {want!r}: " + ", ".join(list(TEAMS) + list(OTHER)))
        t = team(name, 1)
        return show(dict(t, weapon=t["gun"]), count)
    mode = next((a for a in ("kroot", "farsight") if a in [x.lower() for x in args[1:]]), "")
    teams = cadre(count, mode)
    print(f"T'AU {'KINBAND (Kroot only)' if mode == 'kroot' else 'CADRE' + (', Farsight Enclaves' if mode else '')}: {count} places, {len(teams)} teams of up to {TEAM} places")
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from roll_ally import show_traits
    for i, t in enumerate(teams, 1):
        why = f"d20 {t['d20']}" if t["d20"] else "a short team, no support"
        print(f"== TEAM {i}: {t['n']} x {t['name'].upper()} ({why}) | led by: {t['leader']} | {t['note']}")
        print(f"   {t['gun']} | HP {t['hp']} each | AL {t['al']} ({t['worn']}) | STR {t['str']} (+{t['str'] // 10}) DEX {t['dex']} (+{t['dex'] // 10})\n      {gun_line(t['gun'])}")
        for g in t["special"]:
            print(f"   one of them has a {g} instead: {gun_line(g)}")
        if t["leader"] != "none":
            show_traits(2, False, False)
        print(f"   pockets (d12 each; the DM picks the thing): {pockets(t['name'], t['n'])}")
        for x in t["drones"]:
            show(x)
        if t["support"]:
            print("   SUPPORT:")
            show(t["support"])


if __name__ == "__main__":
    main(sys.argv[1:])
