"""The look, rolled (the player, Ash on Ostrava day 54; the coins from day 60: 'have you been doing the random flip thingy or no?').

Every role in bestiary/roles.md has a Look. For each person this picks a few of its details and flips a coin for each: KEEP it as
written, or FLIP it (the opposite, or that thing gone wrong). Three for a specialist, one for a grunt. The DM then adds their own on top,
off the traits, the league, the wealth, the gear and the story. roll_enemy.py prints it; by hand: python3 -B looks.py "witch hunter" 3
"""
import os, random, re, sys

here = os.path.dirname(os.path.abspath(__file__))
NAMES = {"plasma gunner": "plasma / melta gunner", "psyker": "rogue psyker", "vox": "vox / auspex", "tech-adept": "tech-adept / heretek", "brute": "brute / mutant"}
_L = {}


def details(role):
    """The Look of a role, cut into its details; [] if it has none (the orks' classes, day 55)."""
    if not _L:
        t = open(os.path.join(here, "bestiary", "roles.md"), encoding="utf-8").read()
        for m in re.finditer(r"^## (.+?)\n(.*?)(?=^## |\Z)", t, re.S | re.M):
            k = re.search(r"\*\*Look(?: \([^)]*\))?:\*\* (.+?)(?=\n\n|\n- |\Z)", m[2], re.S)
            if k:
                _L[m[1].lower()] = " ".join(k[1].split()).replace("**", "")
    look = _L.get(NAMES.get(role, role), "")
    out = []
    for s in re.split(r"(?<=[.;:?!])\s+", look):
        for bit in re.split(r",\s+(?![^()]*\))", s):
            bit = bit.strip(" .;:")
            if out and (len(out[-1].split()) < 3 or bit.startswith(("and ", "or ", "but ")) or len(bit.split()) < 2):
                out[-1] += ", " + bit
            elif bit:
                out.append(bit)
    return out


def line(role, n=3):
    """'\"a hood\" KEEP | \"soft boots\" FLIP ...' for one person, or '' if the role has no Look."""
    d = details(role)
    return " | ".join(f'"{x}" {random.choice(("KEEP", "FLIP"))}' for x in random.sample(d, min(n, len(d))))


if __name__ == "__main__":
    print(line(sys.argv[1].lower(), int(sys.argv[2]) if len(sys.argv) > 2 else 3) or "no Look for that role")
