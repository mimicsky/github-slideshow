"""The Tyranid swarm (the player, Ash on Ostrava day 55; bestiary/tyranids.md). Called by roll_enemy.py:

  python3 roll_enemy.py tyranid COUNT [scouts] [monsters=N]
  python3 roll_enemy.py tyranid N role=NAME      (N of one bug, any on the page: a Hierophant, a Sporocyst, spore mines...)

  scouts:     stage 1 of an invasion: only the bugs that go ahead of the fleet, and no Warrior is forced.
  monsters=N: N monsters on top of the count (size_force.py says how many; they take the place of vehicles).
Bugs carry nothing, so there's no wealth, kit, carry, traits or loot. COUNT is already doubled (size_force.py does it).
They come in BROODS of 10 places. Each brood is one kind of little bug, by rarity (common 70, uncommon 25, rare 5); a middling bug
takes 2 places. A d20 for each full brood: 11+ and one place is a BIG bug, one at most. One synapse creature at least for every
full 20 places (and one for any swarm of 10+): where the dice give fewer, Tyranid Warriors make it up.
"""
import random
import sys

# name: (rarity, places, HP, AL, STR range, DEX range, [(weapon, rarity)], note)
LITTLE = {
    "Termagant": ("C", 1, 10, 2, (10, 20), (25, 35), [("Fleshborer", "C"), ("Devourer", "U"), ("Spinefists", "U")], ""),
    "Hormagaunt": ("C", 1, 10, 2, (20, 30), (30, 40), [("Scything talons", "C")], "leaps: 35 m a beat"),
    "Neurogaunt": ("U", 1, 10, 0, (10, 20), (20, 30), [("Claws and teeth", "C")], "carries the synapse"),
    "Gargoyle": ("U", 1, 10, 0, (10, 20), (30, 40), [("Fleshborer", "C")], "flies"),
    "Ripper swarm": ("U", 1, 20, 0, (10, 10), (10, 20), [("Claws and teeth", "C")], "a carpet of them; HP for the lot"),
    "Spore mine": ("U", 1, 1, 0, (0, 0), (10, 10), [("Spore burst", "C")], "floats ~10 m a beat; any hit pops it"),
    "Barbgaunt": ("U", 2, 20, 3, (25, 35), (25, 35), [("Barblauncher", "C")], "hangs back"),
    "Genestealer": ("R", 2, 30, 3, (40, 50), (50, 60), [("Rending claws", "C")], "no guns, no warning"),
    "Von Ryan's Leaper": ("R", 2, 30, 3, (35, 45), (50, 60), [("Scything talons", "C")], "starts hidden, hunts as a pack"),
}
BIG = {
    "Tyranid Warrior": ("C", 1, 50, 6, (55, 65), (35, 45), [("Deathspitter + scything talons", "C"), ("Bonesword and lash whip", "U"),
                        ("Barbed strangler + scything talons", "U"), ("Venom cannon + scything talons", "R")], "SYNAPSE"),
    "Ravener": ("C", 1, 40, 4, (45, 55), (45, 55), [("Scything talons, two pairs", "C"), ("Rending claws + spinefists", "U")], "burrows"),
    "Venomthrope": ("U", 1, 40, 3, (30, 40), (25, 35), [("Toxic lashes", "C")], "spore cloud"),
    "Hive Guard": ("U", 1, 60, 6, (55, 65), (25, 35), [("Impaler cannon", "C"), ("Shockcannon", "C")], "hangs back, guards the nest"),
    "Tyrant Guard": ("U", 1, 60, 7, (60, 70), (25, 35), [("Scything talons + rending claws", "C"), ("Crushing claws + rending claws", "U"),
                     ("Bone cleaver, lash whip + rending claws", "U")], "blind; takes the hits for the nearest synapse creature"),
    "Biovore": ("U", 1, 50, 6, (45, 55), (20, 30), [("Spore mine launcher", "C")], "hangs back"),
    "Pyrovore": ("U", 1, 50, 6, (50, 60), (20, 30), [("Flamespurt", "C")], "bursts when it dies"),
    "Lictor": ("R", 1, 50, 4, (55, 65), (55, 65), [("Mantis talons and flesh hooks", "C")], "starts hidden"),
    "Zoanthrope": ("R", 1, 30, 7, (10, 20), (40, 50), [("Warp blast", "C")], "SYNAPSE; warp field"),
    "Tyranid Prime": ("R", 1, 70, 7, (60, 70), (50, 60), [("Rending claw, lash whip and scything talons", "C")], "SYNAPSE; its brood attacks once per 2 bugs"),
    "Winged Tyranid Prime": ("R", 1, 70, 6, (60, 70), (55, 65), [("Prime talons", "C")], "SYNAPSE; flies; its brood attacks once per 2 bugs"),
}
MONSTERS = {  # on top of the count, never doubled; 2 actions a beat
    "Carnifex": ("C", 0, 80, 8, (80, 100), (20, 30), [("Crushing claws and bio-plasma", "C")], "goes through walls"),
    "Exocrine": ("C", 0, 110, 7, (70, 90), (50, 60), [("Bio-plasmic cannon", "C")], "stands still, it fires twice"),
    "Haruspex": ("C", 0, 90, 8, (80, 100), (20, 30), [("Shovelling claws, grasping tongue and ravenous maw", "C")], "eats"),
    "Trygon": ("C", 0, 110, 7, (75, 95), (35, 45), [("Trygon talons and bio-electric pulse", "C")], "burrows; a brood follows through its tunnel"),
    "Mawloc": ("C", 0, 110, 7, (75, 95), (30, 40), [("Mawloc talons and distensible jaws", "C")], "burrows; comes up under people; nearly blind"),
    "Maleceptor": ("R", 0, 90, 8, (60, 80), (30, 40), [("Psychic overload and massive talons", "C")], "SYNAPSE; warp field"),
}
PLACED = {  # never rolled: the story puts them there
    "Tyrannocyte": ("-", 0, 80, 6, (50, 60), (25, 35), [("Five deathspitters", "C")], "floats; lands up to 20 of the count, or one monster"),
    "Sporocyst": ("-", 0, 80, 7, (10, 10), (25, 35), [("Five deathspitters", "C")], "rooted; grows spore mines"),
    "Mucolid spore": ("-", 0, 20, 0, (0, 0), (10, 10), [("Mucolid burst", "C")], "floats at aircraft"),
    "Hierophant": ("-", 0, "hull 18", "tank", (100, 100), (20, 30), [("Two dire bio-cannons, bio-plasma torrent and titanic talons", "C")], "a Titan"),
}
ALL = {**LITTLE, **BIG, **MONSTERS, **PLACED}
WEIGHTS = {"C": 70, "U": 25, "R": 5}
BROOD = 10
PER_LEADER = 20  # one synapse creature at least for this many places (tested day 55: with only one, it's shot on beat 1 and the swarm folds)
SCOUTS = {"Genestealer", "Von Ryan's Leaper", "Gargoyle", "Lictor", "Ravener", "Trygon", "Mawloc"}


def pick(rows, key):
    """One of rows, by rarity."""
    tier = random.choices(list(WEIGHTS), weights=list(WEIGHTS.values()))[0]
    opts = [r for r in rows if key(r) == tier] or [r for r in rows if key(r) == "C"] or list(rows)
    return random.choice(opts)


def bug(name):
    _, places, hp, al, st, dx, weapons, note = ALL[name]
    s, x = random.randint(*st), random.randint(*dx)
    weapon = pick(weapons, lambda r: r[1])[0]
    return {"name": name, "places": places, "hp": hp, "al": al, "str": s, "dex": x, "weapon": weapon, "note": note}


def choose(table, scouts=False):
    """A bug off one table, by rarity."""
    return bug(pick([n for n in table if not scouts or n in SCOUTS], lambda n: table[n][0]))


def swarm(count, scouts=False):
    """[[die, big bug or None, how many little ones, little bug]], one row a brood."""
    out = []
    for at in range(0, count, BROOD):
        room = min(BROOD, count - at)
        die = random.randint(1, 20) if room == BROOD else None
        big = choose(BIG, scouts) if die and die >= 11 else None
        out.append([die, big, room, choose(LITTLE, scouts)])
    if count >= BROOD and not scouts:
        leads = lambda row: bool(row[1]) and "SYNAPSE" in row[1]["note"]
        short = max(1, count // PER_LEADER) - sum(map(leads, out))
        for row in sorted((r for r in out if r[0] and not leads(r)), key=lambda r: bool(r[1]))[:max(0, short)]:
            row[1] = dict(bug("Tyranid Warrior"), forced=True)
    for row in out:
        room = row[2] - (1 if row[1] else 0)
        row[2] = max(1, room // row[3]["places"])
    return out


def show(b, n=1):
    hp = b["hp"] if isinstance(b["hp"], str) else f"HP {b['hp']}{' each' if n > 1 else ''}"
    armour = f"AL {b['al']}" if isinstance(b["al"], int) else f"{b['al']} armour"
    note = f" | {b['note']}" if b["note"] else ""
    return f"{n} x {b['name'].upper()}: {b['weapon']} | {hp} | {armour} | STR {b['str']} (+{b['str'] // 10}) DEX {b['dex']} (+{b['dex'] // 10}){note}"


def main(args):
    args = [a.lower() for a in args]
    opt = dict(a.split("=", 1) for a in args if "=" in a)
    count = next((int(a) for a in args if a.isdigit()), 10)
    if "role" in opt:
        want = opt["role"].replace("_", " ")
        name = next((n for n in ALL if n.lower() == want), None) or next((n for n in ALL if want in n.lower()), None)
        if name is None:
            sys.exit(f"no bug called {want!r}. The bugs: {', '.join(ALL)}")
        print(show(bug(name), count))
        return
    scouts = "scouts" in args
    rows = swarm(count, scouts)
    monsters = [choose(MONSTERS, scouts) for _ in range(int(opt.get("monsters", 0)))]
    print(f"TYRANID SWARM{' (SCOUTS)' if scouts else ''}: {count} places, {len(rows)} broods (little bugs by rarity C 70 / U 25 / R 5; d20 11+ = one big bug in a full brood)")
    print("This is only what's in this area: there are more on this world (bestiary tyranids.md, Never just a few).")
    for m in monsters:
        print("== MONSTER, on top of the count\n   " + show(m))
    for i, (die, big, n, little) in enumerate(rows, 1):
        why = f"d20 {die}" if die else "under 10, no big bug"
        if big and big.get("forced"):
            why += "; too few leaders rolled, so a Warrior leads this one"
        print(f"== BROOD {i} ({why})")
        if big:
            print("   " + show(big))
        print("   " + show(little, n))
    bugs = sum(r[2] + bool(r[1]) for r in rows) + len(monsters)
    hp = sum(r[2] * r[3]["hp"] + (r[1]["hp"] if r[1] else 0) for r in rows) + sum(m["hp"] for m in monsters)
    print(f"TOTAL: {bugs} bugs, {hp} HP. No wealth, no loot, no traits; never a break check, never a surrender.")
