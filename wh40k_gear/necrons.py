"""The Necrons (the player, Ash on Ostrava day 55; bestiary/necrons.md). Called by roll_enemy.py:

  python3 roll_enemy.py necron COUNT [asleep]
  python3 roll_enemy.py necron N role=NAME      (N of one unit, any on the page: a wraith, a plasmancer, cryptothralls...)

  asleep:  the tomb hasn't woken: only its Canoptek machines are about, and nobody gives orders.
They come in GROUPS of 4 places, by rarity (common 70, uncommon 25, rare 5). The first group is always Warriors or Immortals (asleep: Scarabs or
Wraiths). A d20 for each group of 3 or more: 11+ and one place is SUPPORT (a Royal Warden, a Cryptek, a Destroyer, a Spyder...).
No wealth, no pockets: whatever falls phases out, gun and all. Only the ones with a mind left (the Warden, the Crypteks) get traits. COUNT is size_force.py's: HALF
the Light's own number, rounded up (the player: x0.5, because they're that strong).
"""
import os
import random
import sys

# name: (AP, damage, shots, note)
GUNS = {
    "Gauss flayer": (9, "3d6 + 6", 1, "GAUSS"),
    "Gauss reaper": (10, "3d6 + 6", 2, "GAUSS; nothing past ~30 m"),
    "Gauss blaster": (10, "3d6 + 6", 2, "GAUSS"),
    "Relic gauss blaster": (10, "3d6 + 6", 3, "GAUSS"),
    "Gauss cannon": (12, "4d6 + 8", 3, "GAUSS"),
    "Gauss destructor": (14, "4d6 + 8", 1, "GAUSS; two bands nearer; 3 hull points"),
    "Tesla carbine": (5, "2d6 + 5", 2, "a hit jumps to one more person within ~5 m"),
    "Synaptic disintegrator": (14, "3d6 + 6", 1, "two bands nearer; armour doesn't count"),
    "Rod of covenant": (11, "3d6 + 4", 1, ""),
    "Particle caster": (6, "2d6 + 5", 3, "a pistol: nothing past ~30 m"),
    "Enmitic exterminator": (7, "3d6 + 4", 6, ""),
    "Enmitic disintegrator pistols": (7, "3d6 + 4", 6, "past ~60 m: -4; cover doesn't count"),
    "Staff of light": (10, "3d6 + 4", 3, "past ~60 m: -4"),
    "Plasmic lance": (11, "3d6 + 6", 2, "a hit jumps to one more person within ~5 m"),
    "Aeonstave": (6, "2d6 + 5", 2, "whoever it hits is -2 on his next beat: time drags on him"),
    "Abyssal lance": (6, "2d6 + 5", 2, "nothing past ~40 m"),
    "Particle beamer": (6, "2d6 + 5", 4, ""),
    "Atomiser beams": (8, "2d6 + 5", 2, "nothing past ~30 m"),
}
# up close: (AP, damage, swings, note); the STR is already in it
BLADES = {
    "Gauss bayonet": (8, "2d6 + 8", 1, ""),
    "Warscythe": (14, "4d6 + 10", 2, ""),
    "Hyperphase sword": (13, "3d6 + 8", 3, ""),
    "Flayer claws": (6, "2d6 + 8", 4, ""),
    "Voidblade": (10, "2d6 + 10", 3, ""),
    "Hyperphase threshers": (14, "3d6 + 12", 3, ""),
    "Reap-blades": (13, "3d6 + 8", 3, ""),
    "Feeder mandibles": (14, "d6 + 2", 2, "every hit eats 1 AL off what you're wearing"),
    "Phase claws": (14, "2d6 + 8", 3, "armour doesn't count: they come solid inside you"),
    "Automaton claws": (10, "3d6 + 10", 2, ""),
    "Scythed limbs": (8, "2d6 + 8", 3, ""),
}
# name: (rarity, bodies a place, HP, AL, STR range, DEX range, [(weapon, rarity)], note)
UNITS = {
    "Necron Warriors": ("C", 1, 80, 6, (40, 50), (20, 25), [("Gauss flayer", "C"), ("Gauss reaper", "U")], "the rank and file: walk ~15 m a beat, never run, never take cover"),
    "Immortals": ("C", 1, 90, 7, (50, 60), (30, 35), [("Gauss blaster", "C"), ("Tesla carbine", "C")], "the old soldiers; ~15 m a beat"),
    "Lychguard": ("U", 1, 110, 8, (60, 70), (30, 40), [("Warscythe", "C"), ("Hyperphase sword + dispersion shield", "C")], "bodyguards; ~20 m a beat; the shield: +4 to hit them past ~15 m"),
    "Deathmarks": ("U", 1, 90, 7, (45, 55), (40, 50), [("Synaptic disintegrator", "C")], "start hidden, step out of nowhere at ~60 m; all of them on one marked man"),
    "Flayed Ones": ("U", 1, 80, 6, (50, 60), (40, 50), [("Flayer claws", "C")], "start hidden, wearing people; ~30 m a beat"),
    "Triarch Praetorians": ("R", 1, 110, 8, (55, 65), (35, 45), [("Rod of covenant", "C"), ("Particle caster + Voidblade", "C")], "fly, ~40 m a beat"),
}
TOMB = {
    "Canoptek Scarab swarm": ("C", 3, 20, 4, (20, 30), (40, 50), [("Feeder mandibles", "C")], "~40 m a beat, any way up; eats metal"),
    "Canoptek Wraith": ("U", 1, 110, 7, (60, 70), (45, 55), [("Phase claws", "C")], "~40 m a beat, straight through walls; -2 to hit it"),
}
SUPPORT = {
    "Royal Warden": ("C", 1, 120, 8, (60, 70), (40, 50), [("Relic gauss blaster", "C")], "their officer: every Necron near him is +1 to hit"),
    "Lokhust Destroyer": ("C", 1, 120, 8, (55, 65), (35, 45), [("Gauss cannon", "C")], "half a skimmer: ~40 m a beat; hates everything alive"),
    "Plasmancer": ("U", 1, 90, 7, (45, 55), (40, 50), [("Plasmic lance", "C")], "a Cryptek: lightning"),
    "Technomancer": ("U", 1, 90, 7, (45, 55), (40, 50), [("Staff of light", "C")], "a Cryptek: the fallen get up on a 4-6, and one Necron a beat gets 20 HP back"),
    "Chronomancer": ("U", 1, 90, 7, (45, 55), (40, 50), [("Aeonstave", "C")], "a Cryptek: a d6 for each hit on a Necron near him, a 6 never happened"),
    "Psychomancer": ("U", 1, 90, 7, (45, 55), (40, 50), [("Abyssal lance", "C")], "a Cryptek: fear. One person a beat within ~40 m, WIS vs 13 or he loses the beat"),
    "Skorpekh Destroyer": ("U", 1, 120, 8, (75, 85), (35, 45), [("Hyperphase threshers", "C")], "three legs, ~35 m a beat, straight at you"),
    "Ophydian Destroyer": ("U", 1, 90, 7, (60, 70), (40, 50), [("Reap-blades", "C")], "starts under the floor and comes up in the middle of you"),
    "Lokhust Heavy Destroyer": ("U", 1, 140, 8, (60, 70), (35, 45), [("Gauss destructor", "C"), ("Enmitic exterminator", "C")], "~40 m a beat; kills vehicles"),
    "Canoptek Spyder": ("U", 1, 130, 7, (85, 95), (20, 30), [("Particle beamer", "C")], "one Necron a beat gets 20 HP back, or a new Scarab swarm crawls out of it"),
    "Hexmark Destroyer": ("R", 1, 120, 8, (50, 60), (55, 65), [("Enmitic disintegrator pistols", "C")], "starts hidden; six pistols; one free shot a beat at anyone who moves near him"),
    "Canoptek Reanimator": ("R", 1, 120, 7, (70, 80), (30, 40), [("Atomiser beams", "C")], "while it's up the fallen get up on a 3-6"),
}
TSUPPORT = {"Canoptek Spyder": ("C",) + SUPPORT["Canoptek Spyder"][1:], "Canoptek Reanimator": ("U",) + SUPPORT["Canoptek Reanimator"][1:]}
PLACED = {  # the vehicle d6, or the story
    "Cryptothralls": ("-", 2, 80, 6, (45, 55), (25, 35), [("Scythed limbs", "C")], "a Cryptek's two slaves; each takes a hit a beat for him"),
    "Tomb Blade": ("-", 1, "hull 3", "light", (50, 60), (40, 50), [("Gauss blaster", "C"), ("Tesla carbine", "C")], "the light vehicle: they come in pairs, from out of sight on beat 2"),
}
OTHER = {**UNITS, **TOMB, **SUPPORT, **PLACED}
WEIGHTS = {"C": 70, "U": 25, "R": 5}
GROUP = 4
MINDS = ("Royal Warden", "Plasmancer", "Technomancer", "Chronomancer", "Psychomancer")


def pick(rows, key):
    tier = random.choices(list(WEIGHTS), weights=list(WEIGHTS.values()))[0]
    opts = [r for r in rows if key(r) == tier] or [r for r in rows if key(r) == "C"] or list(rows)
    return random.choice(opts)


def one(name, places=1):
    _, per, hp, al, st, dx, weapons, note = OTHER[name]
    return {"name": name, "n": places * per, "hp": hp, "al": al, "str": random.randint(*st), "dex": random.randint(*dx),
            "weapon": pick(weapons, lambda r: r[1])[0], "note": note, "support": None, "d20": None}


def host(count, mode=""):
    """[group] for this many places."""
    out, left, table = [], count, TOMB if mode == "asleep" else UNITS
    while left > 0:
        size = min(GROUP, left)
        left -= size
        names = list(table) if out or mode == "asleep" else ["Necron Warriors", "Immortals"]
        name = random.choices(names, weights=[2, 1])[0] if len(names) == 2 and not mode else pick(names, lambda k: table[k][0])
        roll, sup = random.randint(1, 20) if size >= 3 else 0, None
        if roll >= 11:
            size -= 1
            t = TSUPPORT if mode == "asleep" else SUPPORT
            sup = one(pick(list(t), lambda k: t[k][0]))
        g = one(name, size)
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
    if u["name"] in MINDS:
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
    mode = "asleep" if "asleep" in [a.lower() for a in args[1:]] else ""
    groups = host(count, mode)
    print(f"NECRONS{', THE TOMB ASLEEP (machines only)' if mode else ''}: {count} places, {len(groups)} group{'s' if len(groups) > 1 else ''} of up to {GROUP}")
    print("LIVING METAL: each one still up gets 20 HP back at the start of its beat. FALLEN: a d6 each beat, 5-6 it stands up at half HP, 1 it phases out. For good: a weapon of AP 10+, or 15 HP past zero, or any hit while it's down.")
    if not mode:
        print("GAUSS: a solid hit on a person is straight to Down, whatever he's wearing (short of power armour).")
    for i, g in enumerate(groups, 1):
        print(f"== GROUP {i} (" + (f"d20 {g['d20']}" if g["d20"] else "too few for support") + ")")
        show(g)
        if g["support"]:
            print("   SUPPORT:")
            show(g["support"], "      ")


if __name__ == "__main__":
    main(sys.argv[1:])
