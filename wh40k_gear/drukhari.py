"""The Dark Eldar (the player's queue, Ash on Ostrava day 55; bestiary/drukhari.md). Called by roll_enemy.py:

  python3 roll_enemy.py drukhari COUNT [cult | coven]      (dark_eldar works too)
  python3 roll_enemy.py drukhari N role=NAME      (N of one unit, any on the page: incubi, mandrakes, an archon, a talos...)

  no word:  a kabal's raid, everyone it could hire. Kabalite Warriors are three common teams in five.
  cult:     a Wych Cult: gladiators, skyboards, jetbikes and beasts.
  coven:    a Haemonculus Coven: what the surgeons made.
They come in TEAMS of 5, by rarity (common 70, uncommon 25, rare 5). A team of 4 or more has its leader (HP +10, +1 on every roll), one odd
weapon if its unit has any, and a d20: 11+ and one place is SUPPORT (a heavy gunner, a Sslyth, a Haemonculus, an Archon...).
No wealth roll. COUNT is size_force.py's: x1.25-1.5. Grotesques count as two places each.
"""
import os
import random
import sys

# name: (AP, damage, shots, note)
GUNS = {
    "Splinter rifle": (4, "2d6 + 2", 3, "POISON"),
    "Splinter pistol": (4, "2d6 + 2", 2, "POISON; nothing past ~30 m"),
    "Shardcarbine": (4, "2d6 + 2", 4, "POISON; past ~40 m: -4"),
    "Splinter pods": (4, "2d6 + 2", 3, "POISON; nothing past ~40 m"),
    "Splinter cannon": (5, "2d6 + 5", 5, "POISON"),
    "Twin splinter cannon": (5, "2d6 + 5", 8, "POISON"),
    "Stinger pistol": (4, "2d6 + 2", 1, "POISON, the strong kind: vs 16, not 13; nothing past ~30 m"),
    "Shredder": (5, "3d6 + 4", 1, "a cloud of wire ~3 m across: cover doesn't count; nothing past ~40 m"),
    "Blaster": (14, "4d6 + 8", 1, "DARK LIGHT: nothing past ~40 m; 2 hull points"),
    "Blast pistol": (13, "3d6 + 6", 1, "DARK LIGHT: nothing past ~15 m"),
    "Dark lance": (14, "4d6 + 8", 1, "DARK LIGHT: 3 hull points"),
    "Disintegrator": (11, "3d6 + 6", 3, "a piece of a stolen sun; 1 hull point a hit"),
    "Heat lance": (14, "4d6 + 8", 1, "melta: nothing past ~30 m; 2 hull points"),
    "Liquifier gun": (6, "2d6 + 5", 1, "a spray of acid ~3 m across: cover doesn't count; nothing past ~15 m"),
    "Baleblast": (5, "2d6 + 5", 2, "cold fire thrown from the hand: cover doesn't count; nothing past ~30 m"),
    "Spirit syphon": (8, "2d6 + 5", 1, "drinks the life out of everyone ~3 m across; nothing past ~30 m"),
}
# up close: (AP, damage, swings, note); the STR is already in it
BLADES = {
    "Bayonet blades": (4, "2d6 + 3", 2, "anyone with only a gun"),
    "Hekatarii blade": (6, "2d6 + 4", 3, ""),
    "Razorflails": (6, "2d6 + 4", 5, ""),
    "Hydra gauntlets": (8, "2d6 + 6", 4, ""),
    "Shardnet and impaler": (6, "2d6 + 5", 3, "the first hit nets you: no defence roll until you've spent a beat cutting out"),
    "Klaive": (11, "3d6 + 6", 3, "power"),
    "Hellglaive": (6, "2d6 + 7", 2, "in passing: that or the pods, not both"),
    "Bladevanes": (6, "2d6 + 5", 2, "in passing: that or the gun, not both"),
    "Glimmersteel blade": (7, "2d6 + 5", 3, ""),
    "Claws and teeth": (6, "2d6 + 5", 3, ""),
    "Wrack tools": (5, "2d6 + 4", 3, "POISON"),
    "Monstrous cleaver": (7, "3d6 + 6", 3, ""),
    "Sslyth blades": (6, "2d6 + 6", 4, ""),
    "Scissorhand": (6, "2d6 + 4", 4, "POISON"),
    "Archite glaive": (11, "3d6 + 6", 4, "power"),
    "Huskblade": (12, "3d6 + 7", 3, "power; it dries you out: a stimm won't wake someone it put Down, only a medicae bed"),
    "Agoniser": (14, "2d6 + 5", 3, "a whip made of pain: armour doesn't count"),
    "Tentacles": (5, "2d6 + 4", 2, ""),
    "Macro-scalpels": (11, "4d6 + 6", 3, "2 hull points"),
}
# name: (rarity, bodies a place, HP, AL, STR range, DEX range, [(weapon, rarity)], note)
UNITS = {
    "Kabalite Warriors": ("C", 1, 50, 4, (20, 30), (45, 55), [("Splinter rifle", "C")], "the raid itself: proud, patient, good shots"),
    "Wyches": ("C", 1, 50, 2, (25, 35), (65, 75), [("Splinter pistol + Hekatarii blade", "C")], "gladiators, ~40 m a beat; in melee they're +3 on defence; COMBAT DRUGS, a d6 for the team"),
    "Wracks": ("C", 1, 60, 2, (40, 50), (30, 40), [("Wrack tools", "C")], "people who asked to be cut up: no states, no Down, they stop at 0; ~30 m a beat"),
    "Incubi": ("U", 1, 50, 7, (40, 50), (55, 65), [("Klaive", "C")], "hired blades in full helmets: silent, and they don't take captives; ~30 m a beat"),
    "Hellions": ("U", 1, 50, 3, (30, 40), (60, 70), [("Splinter pods + Hellglaive", "C")], "a gang on skyboards, ~50 m a beat; 2 harder to hit in the air"),
    "Reavers": ("U", 1, 60, 4, (30, 40), (60, 70), [("Splinter rifle + Bladevanes", "C")], "racers on jetbikes, ~70 m a beat: past you, not at you; 2 harder to hit"),
    "Scourges": ("U", 1, 50, 5, (25, 35), (55, 65), [("Shardcarbine", "C")], "real wings, sewn on; ~50 m a beat; they stay up high; 2 harder to hit"),
    "Khymerae": ("U", 1, 40, 2, (40, 50), (50, 60), [("Claws and teeth", "C")], "warp beasts, skinned and starved, with a Beastmaster; ~40 m a beat; not all here: a d6 a hit, a 6 goes through nothing"),
    "Mandrakes": ("R", 1, 50, 0, (35, 45), (60, 70), [("Baleblast + Glimmersteel blade", "C")], "shadows with hands: start hidden, step out of any dark; can't be seen to shoot past ~40 m; 4 harder to hit"),
    "Grotesques": ("R", 1, 110, 3, (65, 75), (20, 30), [("Monstrous cleaver", "C")], "what's left of someone who annoyed a surgeon, three metres tall: no states, no Down; ~30 m a beat"),
}
CULT = {"Wyches": UNITS["Wyches"], "Hellions": ("C",) + UNITS["Hellions"][1:], "Reavers": UNITS["Reavers"], "Khymerae": UNITS["Khymerae"]}
COVEN = {"Wracks": UNITS["Wracks"], "Grotesques": ("U",) + UNITS["Grotesques"][1:]}
SUPPORT = {
    "Heavy gunner": ("C", 1, 50, 4, (20, 30), (45, 55), [("Splinter cannon", "C"), ("Dark lance", "U")], "a Kabalite with the big gun: -2 on his shots if he moved"),
    "Sslyth": ("C", 1, 90, 5, (55, 65), (40, 50), [("Shardcarbine + Sslyth blades", "C")], "a snake with four arms, hired because it can't be bribed twice: takes the first hit each beat for the leader near it"),
    "Haemonculus": ("U", 1, 70, 3, (30, 40), (45, 55), [("Stinger pistol + Scissorhand", "C")], "the surgeon, thousands of years old: 10 HP back a beat for himself and the team he's with"),
    "Succubus": ("U", 1, 60, 2, (35, 45), (75, 85), [("Splinter pistol + Archite glaive", "C"), ("Blast pistol + Archite glaive", "U")], "the star of the arena, ~40 m a beat; in melee she's +4 on defence"),
    "Cronos": ("U", 1, 130, 6, (50, 60), (25, 35), [("Spirit syphon + Tentacles", "C")], "a floating engine that eats pain and shares it: the PAIN count is 2 higher while it's up; ~20 m a beat; no states"),
    "Archon": ("R", 1, 70, 5, (40, 50), (70, 80), [("Splinter pistol + Huskblade", "C"), ("Blast pistol + Agoniser", "U")], "the one who owns the raid. SHADOWFIELD: a d6 for each hit, a 2-6 never landed; the first 1 breaks it for good"),
}
PLACED = {  # the vehicle d6, or the story
    "Talos": ("-", 1, 180, 7, (75, 85), (25, 35), [("Twin splinter cannon + Macro-scalpels", "C")], "a torture table that flies, with somebody still in it; ~20 m a beat; +2 to hit it; no states"),
    "Venom": ("-", 1, "hull 3", "light", (30, 40), (60, 70), [("Twin splinter cannon", "C")], "the light vehicle: carries 5, ~80 m a beat; -3 to hit it (airborne); a flickerfield: a d6 for each hit, a 6 never landed"),
}
OTHER = {**UNITS, **SUPPORT, **PLACED}
LEADER = {"Kabalite Warriors": "Sybarite", "Wyches": "Hekatrix", "Wracks": "Acothyst", "Incubi": "Klaivex", "Hellions": "Helliarch", "Reavers": "Arena Champion",
          "Scourges": "Solarite", "Khymerae": "Beastmaster", "Mandrakes": "Nightfiend"}
ODD = {"Kabalite Warriors": ("Shredder", "Blaster"), "Wyches": ("Razorflails", "Hydra gauntlets", "Shardnet and impaler"), "Wracks": ("Liquifier gun",),
       "Scourges": ("Heat lance",), "Reavers": ("Heat lance",)}
DRUGS = ("one more swing each", "+1 on every roll", "+3 on every hit", "~60 m a beat, not 40", "no states", "TWO of these: roll again twice, and the first to go Down stays dead")
WEIGHTS = {"C": 70, "U": 25, "R": 5}
TEAM = 5
BIG = ("Grotesques",)  # each one counts as two places
MINDS = ("Haemonculus", "Succubus", "Archon")


def pick(rows, key):
    tier = random.choices(list(WEIGHTS), weights=list(WEIGHTS.values()))[0]
    opts = [r for r in rows if key(r) == tier] or [r for r in rows if key(r) == "C"] or list(rows)
    return random.choice(opts)


def one(name, places=1):
    _, per, hp, al, st, dx, weapons, note = OTHER[name]
    return {"name": name, "n": places * per, "hp": hp, "al": al, "str": random.randint(*st), "dex": random.randint(*dx),
            "weapon": pick(weapons, lambda r: r[1])[0], "note": note, "support": None, "d20": None, "odd": None, "drug": None}


def host(count, mode=""):
    """[team] for this many places."""
    table = {"cult": CULT, "coven": COVEN}.get(mode, UNITS)
    names = list(table) + ([] if mode else ["Kabalite Warriors"] * 2)
    helpers = {"cult": ("Heavy gunner", "Succubus"), "coven": ("Haemonculus", "Cronos")}.get(mode, tuple(SUPPORT))
    out, left = [], count
    while left > 0:
        size = min(TEAM, left)
        left -= size
        name = pick(names, lambda k: table[k][0])
        roll, sup = random.randint(1, 20) if size >= 4 else 0, None
        if roll >= 11:
            size -= 1
            sup = one(pick(helpers, lambda k: SUPPORT[k][0]))
        g = one(name, (size + 1) // 2 if name in BIG else size)
        g["support"], g["d20"] = sup, roll
        if g["n"] >= 4 and name in ODD:
            g["odd"] = random.choice(ODD[name])
        if name == "Wyches":
            g["drug"] = random.randint(1, 6)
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
    if u["n"] >= 4 and u["name"] in LEADER:
        print(f"{indent}   the leader is the {LEADER[u['name']].upper()}: HP +10, +1 on every roll, 2 traits (roll_ally.py)" + (" | a person, not a beast: HP 60, AL 3, an agoniser" if u["name"] == "Khymerae" else ""))
    if u["odd"]:
        print(f"{indent}   one of them has: {weapon_line(u['odd'])}")
    if u["drug"]:
        extra = "" if u["drug"] < 6 else f" ({DRUGS[random.randint(0, 4)]}; {DRUGS[random.randint(0, 4)]})"
        print(f"{indent}   COMBAT DRUGS, d6 {u['drug']}: {DRUGS[u['drug'] - 1]}{extra}")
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
        return show(dict(one(name), n=count, drug=random.randint(1, 6) if name == "Wyches" else None))
    mode = next((m for m in ("cult", "coven") if any(a.lower() == m for a in args[1:])), "")
    teams = host(count, mode)
    print(f"DARK ELDAR, {'a ' + {'cult': 'WYCH CULT', 'coven': 'HAEMONCULUS COVEN'}[mode] if mode else 'a KABAL raid'}: {count} places, {len(teams)} team{'s' if len(teams) > 1 else ''} of up to {TEAM}")
    print("THEY PICK THE FIGHT: if they come to you, they land ~20-40 m off and act first on beat 1, unless someone on watch caught them. If you come to them, the usual order.")
    print("PAIN, one for each of ours Down (keep the count in the open): 1+ they ignore Hurt and Badly hurt; 3+ they're +1 on every roll; 5+ they get 10 HP back a beat.")
    print("POISON (splinters): a solid hit finds a gap, armour doesn't count. Any hit that gets through goes on hurting: each beat CON vs 13, or 5 more; a success or an antitoxin ends it.")
    print("THEY WANT YOU ALIVE: nobody Down is finished off. One of them grabs him (a beat), and he's gone the beat after, unless the carrier goes Down.")
    number = min(6, max(1, -(-count // 4)))
    print(f"THEY CAME FOR {number}: once that many of ours are Down they stop pressing, pick them up and go. Everyone Down: they take {number} and leave the rest. No break check: half of THEM Down and the rest go, empty-handed.")
    for i, g in enumerate(teams, 1):
        print(f"== TEAM {i} (" + (f"d20 {g['d20']}" if g["d20"] else "too few for support") + ")")
        show(g)
        if g["support"]:
            print("   SUPPORT:")
            show(g["support"], "      ")


if __name__ == "__main__":
    main(sys.argv[1:])
