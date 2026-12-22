"""Roll a sector's threat card (the player, Ash on Ostrava day 55; DND_CODEX Part 8, The sector threat roll).

Usage: python3 roll_sector.py SECTOR      (a key in sectors.json: ostrava, default...)

NINE ROLLS: 1-3 are always ALLIES, 4-6 are always ENEMIES, 7-9 roll a d100 each: 1-70 an enemy, 71-100 an ally.
On top of the nine, free: cultists and commoners (always there) and whoever the story already named (sectors.json "story").
An ENEMY roll: a d100 on the sector's league weights, then the named team inside that league (factions.py). Cultists roll
  their god first (the sector's god weights), then a cult of that god (weighted by the sector's "cults": 4 common, 2 uncommon,
  1 rare or not listed).
An ALLY roll: which enemy on the card they're here for (an even roll across the leagues in play, the always-there ones
  included), then a d6 on that league's ally table. The enemies are settled first, so the allies have someone to be here for.
Anything already on the card is rolled again. A new sector: add its key to sectors.json from its lore (leagues and gods add up to 100).
Hidden: the card goes in the DM notes; the player learns it in play.
"""
import json, os, random, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from factions import F

S = json.load(open(os.path.join(here, "sectors.json")))
key = (sys.argv[1] if len(sys.argv) > 1 else "").lower()
if key not in S:
    sys.exit(__doc__ + f"\nSectors: {', '.join(S)}")
s = S[key]
for part in ("leagues", "gods"):
    if sum(s[part].values()) != 100:
        sys.exit(f"{key}: the {part} weights add up to {sum(s[part].values())}, not 100")
for n in list(s["cults"]) + s["story"]:
    if not any(f["name"].startswith(n) for f in F):
        sys.exit(f"{key}: no team called {n!r} in factions.py")

LABEL = {"cultist": "cultists", "commoner": "commoners", "pirate": "pirates", "raider": "raiders", "traitor": "traitor soldiers",
         "traitor_elite": "traitor elites", "ork": "orks", "tyranid": "Tyranids", "tau": "the T'au"}
ALLIES = {  # d6: (top number, who)
    "cultist": [(3, "an Ordo Hereticus cell (an Inquisitor's team)"), (5, "a Sisters of Battle mission"),
                (6, "an Ecclesiarchy war-crusade (Frateris militia and a preacher)")],
    "traitor": [(3, "a Militarum regiment's garrison"), (5, "a Militarum fortress or firebase"), (6, "a Tempestus Scions company")],
    "pirate": [(4, "a Navy patrol squadron"), (5, "a naval station"), (6, "a Rogue Trader")],
    "ork": [(4, "a Militarum front line"), (6, "a Space Marine strike force (rare, big)")],
    "tau": [(3, "a Militarum regiment holding the border"), (5, "an Ordo Xenos team or a Deathwatch kill-team"), (6, "a Space Marine strike force (rare, big)")],
    "tyranid": [(3, "a Militarum army, dug in and losing"), (5, "an Ordo Xenos team or a Deathwatch kill-team"),
                (6, "a Space Marine strike force (rare, big)")],
    "commoner": [(3, "a PDF garrison"), (6, "an Arbites precinct")],
}
ALLIES["traitor_elite"], ALLIES["raider"] = ALLIES["traitor"], ALLIES["pirate"]


def d(n):
    return random.randint(1, n)


def table(weights):
    """A d100 on a weight table: (the die, the pick)."""
    r = at = d(100)
    for k, w in weights.items():
        if at <= w:
            return r, k
        at -= w


def enemy(card):
    r, league = table(s["leagues"])
    line = f"league d100 {r} {LABEL[league]}"
    pool = [f for f in F if f["type"] == league and not f.get("crew")]
    if league == "cultist":
        r, god = table(s["gods"])
        line += f", god d100 {r} {god.capitalize()}"
        pool = [f for f in pool if f["god"] == god]
    w = [next((v for k, v in s["cults"].items() if f["name"].startswith(k)), 1) if league == "cultist" else 1 for f in pool]
    at = r = d(sum(w))
    for f, x in zip(pool, w):
        if at <= x:
            break
        at -= x
    return f["name"], league, line + f", team d{sum(w)} {r}"


def ally(card, leagues):
    r = d(len(leagues))
    league = leagues[r - 1]
    x = d(6)
    who = next(n for top, n in ALLIES[league] if x <= top)
    return who, league, f"here for d{len(leagues)} {r} {LABEL[league]}, d6 {x}"


def ork_way(known):
    """How the orks got here (the player, day 55; orks.md): wild orks are a secret, unless an ally is already here for them."""
    x = d(6)
    if x <= 2 and known: return f"d6 {x}, but an ally is here for them, so people know: an INVASION"
    return f"d6 {x}: " + ("WILD, no clan: NOBODY KNOWS (roll_enemy.py ork N wild)" if x <= 2 else "an INVASION: everyone knows" if x <= 5 else "an ORK HOME: everyone knows, it's on the charts")


def fresh(roll, taken, *a):
    """Roll until it's something new on the card; say what was rerolled. After 40 tries the repeat stands: they're here in strength."""
    again = []
    for _ in range(40):
        name, league, line = roll(taken, *a)
        if name not in taken:
            taken.add(name)
            return name, league, line + (f" (rerolled, already here: {', '.join(dict.fromkeys(again))})" if again else "")
        again.append(name)
    return name + " AGAIN (in strength)", league, line


print(f"SECTOR THREAT CARD: {s['name']}")
print("FREE, always there: cultists (small local cults); commoners (gangs, militias, mobs)")
story = [f for n in s["story"] for f in F if f["name"].startswith(n)]
if story:
    print("FREE, the story's enemies: " + "; ".join(f["name"] for f in story))
if s["story_allies"]:
    print("FREE, the story's allies: " + "; ".join(s["story_allies"]))
sides = ["ally"] * 3 + ["enemy"] * 3
why = ["guaranteed ally"] * 3 + ["guaranteed enemy"] * 3
for _ in range(3):
    r = d(100)
    sides.append("enemy" if r <= 70 else "ally")
    why.append(f"d100 {r}: {sides[-1]}")
taken = {f["name"] for f in story}
got = {i: fresh(enemy, taken) for i, side in enumerate(sides) if side == "enemy"}
play = ["cultist", "commoner"]
for league in [f["type"] for f in story] + [got[i][1] for i in got]:
    if league not in play:
        play.append(league)
got.update({i: fresh(ally, taken, play) for i, side in enumerate(sides) if side == "ally"})
for i, side in enumerate(sides):
    name, league, line = got[i]
    tail = f"[{LABEL[league]}]" if side == "enemy" else f"[here for the {LABEL[league]}]"
    print(f"{i + 1}. {side.upper():5} ({why[i]}): {name} {tail}  ({line})")
    if side == "enemy" and league == "ork":
        print("   HOW THEY GOT HERE: " + ork_way(any(got[k][1] == "ork" for k, x in enumerate(sides) if x == "ally")))
print(f"TOTAL: {sides.count('enemy')} enemy forces, {sides.count('ally')} allies. Leagues in play: {', '.join(LABEL[x] for x in play)}")
