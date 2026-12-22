"""The Tyranid swarm (the player, Ash on Ostrava day 55; bestiary/tyranids.md). Called by roll_enemy.py: python3 roll_enemy.py tyranid COUNT

Stage 1 of an invasion (python3 roll_enemy.py tyranid COUNT scouts): only the scouts, and no Warrior is forced.
Bugs carry nothing, so there's no wealth, kit, carry, traits or loot. COUNT is already doubled (size_force.py does it).
They come in BROODS of 10 places. Each brood is one kind of little bug, by rarity (common 70, uncommon 25, rare 5); a middling bug
takes 2 places. A d20 for each full brood: 11+ and one place is a BIG bug, one at most. A swarm of 10 or more always has a
synapse creature: if none was rolled, the first full brood gets a Tyranid Warrior.
"""
import random

# name: (rarity, places, HP, AL, STR range, DEX range, [(weapon, rarity)], note)
LITTLE = {
    "Termagant": ("C", 1, 10, 2, (10, 20), (25, 35), [("Fleshborer", "C"), ("Devourer", "U"), ("Spinefists", "U")], ""),
    "Hormagaunt": ("C", 1, 10, 2, (20, 30), (30, 40), [("Scything talons", "C")], "leaps: 35 m a beat"),
    "Neurogaunt": ("U", 1, 10, 0, (10, 20), (20, 30), [("Claws and teeth", "C")], "carries the synapse"),
    "Gargoyle": ("U", 1, 10, 0, (10, 20), (30, 40), [("Fleshborer", "C")], "flies"),
    "Ripper swarm": ("U", 1, 20, 0, (10, 10), (10, 20), [("Claws and teeth", "C")], "a carpet of them; HP for the lot"),
    "Barbgaunt": ("U", 2, 20, 3, (25, 35), (25, 35), [("Barblauncher", "C")], "hangs back"),
    "Genestealer": ("R", 2, 30, 3, (40, 50), (50, 60), [("Rending claws", "C")], "no guns, no warning"),
    "Von Ryan's Leaper": ("R", 2, 30, 3, (35, 45), (50, 60), [("Scything talons", "C")], "starts hidden, hunts as a pack"),
}
BIG = {
    "Tyranid Warrior": ("C", 1, 50, 6, (55, 65), (35, 45), [("Deathspitter + scything talons", "C"), ("Bonesword and lash whip", "U"),
                        ("Barbed strangler + scything talons", "U"), ("Venom cannon + scything talons", "R")], "SYNAPSE"),
    "Ravener": ("C", 1, 40, 4, (45, 55), (45, 55), [("Scything talons, two pairs", "C"), ("Rending claws + spinefists", "U")], "burrows"),
    "Venomthrope": ("U", 1, 40, 3, (30, 40), (25, 35), [("Toxic lashes", "C")], "spore cloud"),
    "Hive Guard": ("U", 1, 60, 6, (55, 65), (25, 35), [("Impaler cannon", "C")], "hangs back"),
    "Biovore": ("U", 1, 50, 6, (45, 55), (20, 30), [("Spore mine launcher", "C")], "hangs back"),
    "Pyrovore": ("U", 1, 50, 6, (50, 60), (20, 30), [("Flamespurt", "C")], ""),
    "Lictor": ("R", 1, 50, 4, (55, 65), (55, 65), [("Mantis talons and flesh hooks", "C")], "starts hidden"),
    "Zoanthrope": ("R", 1, 30, 7, (10, 20), (40, 50), [("Warp blast", "C")], "SYNAPSE; warp field"),
}
WEIGHTS = {"C": 70, "U": 25, "R": 5}
BROOD = 10
SCOUTS = {"Genestealer", "Von Ryan's Leaper", "Gargoyle", "Lictor", "Ravener"}


def pick(rows, key):
    """One of rows, by rarity."""
    tier = random.choices(list(WEIGHTS), weights=list(WEIGHTS.values()))[0]
    opts = [r for r in rows if key(r) == tier] or [r for r in rows if key(r) == "C"] or list(rows)
    return random.choice(opts)


def bug(table, name):
    _, places, hp, al, st, dx, weapons, note = table[name]
    s, x = random.randint(*st), random.randint(*dx)
    weapon = pick(weapons, lambda r: r[1])[0]
    return {"name": name, "places": places, "hp": hp, "al": al, "str": s, "dex": x, "weapon": weapon, "note": note}


def swarm(count, scouts=False):
    """[(die, big bug or None, how many little ones, little bug)], one row a brood."""
    littles, bigs = ([n for n in t if not scouts or n in SCOUTS] for t in (LITTLE, BIG))
    out = []
    for at in range(0, count, BROOD):
        room = min(BROOD, count - at)
        die = random.randint(1, 20) if room == BROOD else None
        big = bug(BIG, pick(bigs, lambda n: BIG[n][0])) if die and die >= 11 else None
        little = bug(LITTLE, pick(littles, lambda n: LITTLE[n][0]))
        out.append([die, big, room, little])
    if count >= BROOD and not scouts and not any(b and "SYNAPSE" in b["note"] for _, b, _, _ in out):
        out[0][1] = dict(bug(BIG, "Tyranid Warrior"), forced=True)
    for row in out:
        room = row[2] - (1 if row[1] else 0)
        row[2] = max(1, room // row[3]["places"])
    return out


def show(b, n=1):
    note = f" | {b['note']}" if b["note"] else ""
    return (f"{n} x {b['name'].upper()}: {b['weapon']} | HP {b['hp']}{' each' if n > 1 else ''} | AL {b['al']} | "
            f"STR {b['str']} (+{b['str'] // 10}) DEX {b['dex']} (+{b['dex'] // 10}){note}")


def main(count, scouts=False):
    rows = swarm(count, scouts)
    print(f"TYRANID SWARM: {count} places, {len(rows)} broods (little bugs by rarity C 70 / U 25 / R 5; d20 11+ = one big bug in a full brood)")
    print("This is only what's in this area: there are more on this world (bestiary tyranids.md, Never just a few).")
    for i, (die, big, n, little) in enumerate(rows, 1):
        why = f"d20 {die}" if die else "under 10, no big bug"
        if big and big.get("forced"):
            why += "; no synapse creature rolled, so a Warrior leads this one"
        print(f"== BROOD {i} ({why})")
        if big:
            print("   " + show(big))
        print("   " + show(little, n))
    bugs = sum(r[2] + bool(r[1]) for r in rows)
    hp = sum(r[2] * r[3]["hp"] + (r[1]["hp"] if r[1] else 0) for r in rows)
    print(f"TOTAL: {bugs} bugs, {hp} HP. No wealth, no loot, no traits, no surrender.")
