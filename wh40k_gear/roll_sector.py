"""Roll a sector's threat card (the player, Ash on Ostrava day 55; DND_CODEX Part 8, The sector threat roll).

Usage: python3 roll_sector.py SECTOR              roll the card and SAVE IT HIDDEN in the DM notes; nothing on it is printed
       python3 roll_sector.py SECTOR arrive       an open slot fills: the dice say who (70/30, as below)
       python3 roll_sector.py SECTOR arrive=ork   an open slot fills: the story says which league (or arrive=ally); add double for two forces at once
  kind=NAME   the story says what kind of sector it is (contested, imperium, game, held); without it a d20 does
  notes=FILE  where the card is kept (default: the Ostrava campaign's dm-notes.md)      show  print it instead, save nothing (tests only)
  SECTOR is a key in sectors.json: ostrava, default...

WHAT KIND OF SECTOR (the player, day 55: 'just all cultists', 'an Imperium controlled sector'), a d20 first (the odds are the DM's):
  1-11 CONTESTED  the nine rolls as below
  12-15 IMPERIUM  the Imperium holds it: 7-9 allies (6 + a d3), 0-2 enemies, always 3 open slots, and what comes in is an enemy
  16-17 GAME      the Great Game: every enemy is a cult, one for each god first, at war with each other. 2 allies, 4 cults, 3 at 70/30
  18-20 HELD      one enemy's ground: every enemy roll is the same league (cultists make it the Great Game; never Necrons, either Eldar, a Genestealer cult or the Votann). 2, 4, 3 at 70/30
NINE ROLLS (contested): 1-3 are always ALLIES, 4-6 are always ENEMIES, 7-9 roll a d100 each: 1-70 an enemy, 71-100 an ally.
On top of the nine, free: cultists and commoners (always there) and whoever the story already named (sectors.json "story").
An ENEMY roll: a d100 on the sector's league weights, then the named team inside that league (factions.py). Cultists roll
  their god first (the sector's god weights), then a cult of that god (weighted by the sector's "cults": 4 common, 2 uncommon,
  1 rare or not listed).
THE FIRST ALLY is always the Militarum (the player, day 55: 'basically everywhere'), a d6 for what kind, and it can be on any world.
SPACE MARINES are rare and they ANSWER things (the player, day 55): with orks (not wild ones), Tyranids or woken Necrons on the card and no Marines yet, an arrival is a
  Space Marine strike force on a d6 of 4-6, and it needs no open slot. arrive=marines when the story says so.
An ALLY roll: which enemy on the card they're here for (an even roll across the leagues in play, the always-there ones
  included), then a d6 on that league's ally table. The enemies are settled first, so the allies have someone to be here for.
OPEN SLOTS (the player, day 55): a d3 more, left undecided. The story fills them: orks come in, Space Marines arrive. They count for nothing until then.
  A DOUBLE: a d6 when an enemy comes in, a 6 (4-6 where the Imperium holds) and two forces of it come at once. Never Necrons, either Eldar, a Genestealer cult or the Votann.
Anything already on the card is rolled again. A new sector: add its key to sectors.json from its lore (leagues and gods add up to 100).
Hidden: the card goes in the DM notes; the player learns it in play.
"""
import json, os, random, re, sys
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
         "traitor_elite": "traitor elites", "ork": "orks", "tyranid": "Tyranids", "tau": "the T'au", "necron": "Necrons", "eldar": "the Eldar",
         "drukhari": "the Dark Eldar", "genestealer": "the Genestealer Cults", "votann": "the Leagues of Votann"}
ALLIES = {  # d6: (top number, who)
    "cultist": [(3, "an Ordo Hereticus cell (an Inquisitor's team)"), (5, "a Sisters of Battle mission"),
                (6, "an Ecclesiarchy war-crusade (Frateris militia and a preacher)")],
    "traitor": [(3, "a Militarum regiment's garrison"), (5, "a Militarum fortress or firebase"), (6, "a Tempestus Scions company")],
    "pirate": [(4, "a Navy patrol squadron"), (5, "a naval station"), (6, "a Rogue Trader")],
    "ork": [(5, "a Militarum front line"), (6, "a Space Marine strike force (rare, big)")],
    "tau": [(4, "a Militarum regiment holding the border"), (6, "an Ordo Xenos team or a Deathwatch kill-team")],
    "necron": [(2, "a Mechanicus explorator fleet (it wants what they have)"), (6, "an Ordo Xenos team or a Deathwatch kill-team")],
    "votann": [(3, "a Rogue Trader who does business with them"), (5, "a Mechanicus explorator team that wants what they've got"), (6, "a Militarum garrison on the same rock")],
    "genestealer": [(3, "an Ordo Xenos team or a Deathwatch kill-team, watching somebody"), (5, "an Arbites precinct that's noticed something"), (6, "a PDF garrison (and some of it is theirs)")],
    "drukhari": [(3, "a Militarum garrison that's already lost a town"), (5, "a Navy patrol hunting the raiders"), (6, "an Ordo Xenos team or a Deathwatch kill-team")],
    "eldar": [(4, "an Ordo Xenos team or a Deathwatch kill-team"), (5, "a Militarum regiment holding the border"), (6, "a Rogue Trader (who trades with them, and won't say so)")],
    "tyranid": [(3, "a Militarum army, dug in and losing"), (5, "an Ordo Xenos team or a Deathwatch kill-team"),
                (6, "a Space Marine strike force (rare, big)")],
    "commoner": [(3, "a PDF garrison"), (6, "an Arbites precinct")],
}
HOLD = [(20, "a Militarum regiment's garrison"), (32, "a Militarum fortress or firebase"), (47, "a PDF garrison"), (59, "an Arbites precinct"), (70, "a Navy patrol squadron"), (77, "a naval station"),
        (85, "a Sisters of Battle mission"), (90, "an Ordo Hereticus cell (an Inquisitor's team)"), (95, "a Mechanicus forge"), (99, "a Rogue Trader"), (100, "a Space Marine outpost (rare, big)")]  # d100: who holds an Imperium sector
GUARD = [(3, "a Militarum regiment's garrison"), (5, "a Militarum fortress or firebase"), (6, "a Tempestus Scions company")]  # d6: the first ally, always
MARINES = "a Space Marine strike force (rare, big)"
KINDS = {"contested": (11, "contested: a bit of everyone"), "imperium": (15, "the Imperium holds it"), "game": (17, "the Great Game: the gods' cults are at war over it"), "held": (20, "one enemy's ground")}
KIND = None  # the story's word on it (kind=NAME)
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


def enemy(card, only=None, god=None):
    r, league = (0, only) if only else table(s["leagues"])
    line = LABEL[league] if only else f"league d100 {r} {LABEL[league]}"
    pool = [f for f in F if f["type"] == league and not f.get("crew")]
    if league == "cultist":
        if god:
            line += f", {god.capitalize()}'s"
        else:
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


def holder(card):
    x = d(100)
    return next(n for top, n in HOLD if x <= top), "imperium", f"d100 {x}"


def guard(card):
    x = d(6)
    return next(n for top, n in GUARD if x <= top), "imperium", f"the Militarum is everywhere, d6 {x}"


def ork_way(known):
    """How the orks got here (the player, day 55; orks.md): wild orks are a secret, unless an ally is already here for them."""
    x = d(6)
    if x <= 2 and known: return f"d6 {x}, but an ally is here for them, so people know: an INVASION"
    return f"d6 {x}: " + ("WILD, no clan: NOBODY KNOWS (roll_enemy.py ork N wild)" if x <= 2 else "an INVASION: everyone knows" if x <= 5 else "an ORK HOME: everyone knows, it's on the charts")


def necron_way(known):
    """Whether anyone knows (the player, day 55; necrons.md): a dynasty can sleep under a world with nobody the wiser."""
    x = d(6)
    return f"d6 {x}: " + ("HIDDEN, asleep under one of the worlds: NOBODY KNOWS (roll_enemy.py necron N asleep, till something wakes them)" + ("; the ally here for them is looking for it, and won't say why" if known else "") if x <= 4 else "KNOWN, and awake: everyone who matters knows")


def eldar_way(known):
    """How the Eldar got here (day 55; eldar.md): mostly a webway gate nobody knows about."""
    x = d(6)
    return f"d6 {x}: " + ("UNSEEN, a webway gate on one of the worlds: NOBODY KNOWS, people only see what's missing" + ("; the ally here for them suspects" if known else "") if x <= 4 else "CORSAIRS are working the edges: traders know (roll_enemy.py eldar N corsair)" if x == 5 else "a CRAFTWORLD is passing through: the Navy knows, and isn't saying")


def drukhari_way(known):
    """How the Dark Eldar got here (day 55; drukhari.md): mostly small raids at night that nobody understands."""
    x = d(6)
    return f"d6 {x}: " + ("UNSEEN, a webway gate nobody's found, small raids at night: NOBODY KNOWS, people just go missing" + ("; the ally here for them suspects" if known else "") if x <= 4 else "RAIDING in the open, whole towns: everyone knows")


def genestealer_way(known):
    """How far a Genestealer cult has got (day 55; genestealers.md): it looks like good people until the night it rises."""
    x = d(6)
    return f"d6 {x}: " + ("UNSEEN, a young NEST, a few families in a cellar: NOBODY KNOWS" if x <= 2 else "UNSEEN, GROWN: a mine, a parish, half a garrison: NOBODY KNOWS, the locals say they're the best workers on the world" if x <= 5 else "RISING, in the streets, in one night: everyone knows, and the Tyranids are on their way") + ("; the ally here for them suspects" if known and x <= 5 else "")


def votann_way(known):
    """What the Kin are doing here (day 55; votann.md): the one league on a card that isn't an enemy yet."""
    x = d(6)
    return f"d6 {x}: " + ("a CLAIM: a dig on rock nobody was using; the people near it know them" if x <= 2 else "HIRED: guns, guards or drillers for somebody on this card, on a contract" if x <= 4 else "a GRUDGE: after one ship, one house or one person; everyone will know soon" if x == 5 else "an OATHBAND, an army: something they need is under a world with people on it; everyone knows") + "; NOT AN ENEMY YET: they talk first"


def fresh(roll, taken, *a):
    """Roll until it's something new on the card; say what was rerolled. After 40 tries the repeat stands: they're here in strength."""
    again = []
    for _ in range(40):
        name, league, line = roll(taken, *a)
        if name not in taken:
            taken.add(name)
            return name, league, line + (f" (rerolled, already here: {', '.join(dict.fromkeys(again))})" if again else "")
        again.append(name)
    name += f" (force {1 + sum(t.startswith(name) for t in taken)})"
    taken.add(name)
    return name, league, line


def how(name, league, known):
    way = {"ork": ork_way, "necron": necron_way, "eldar": eldar_way, "drukhari": drukhari_way, "genestealer": genestealer_way, "votann": votann_way}.get(league)
    return ["   HOW THEY GOT HERE: " + way(known)] if way else []


def row(i, side, why, got):
    name, league, line = got
    tail = f"[{LABEL[league]}]" if side == "enemy" else f"[here for the {LABEL.get(league, 'Imperium')}]"
    return f"{i}. {side.upper():5} ({why}): {name} {tail}  ({line})"


def new_card():
    x = d(20)
    kind = KIND or s.get("kind") or next(k for k, (top, _) in KINDS.items() if x <= top)
    only = None
    while kind == "held" and only in (None, "necron", "eldar", "drukhari", "genestealer", "votann"):
        only = table(s["leagues"])[1]
    if only == "cultist":
        kind = "game"
    out = [f"SECTOR THREAT CARD: {s['name']}", f"KIND: {KINDS[kind][1]}{': ' + LABEL[only] if kind == 'held' else ''} ({'the story' if KIND or s.get('kind') else f'd20 {x}'})", "FREE, always there: cultists (small local cults); commoners (gangs, militias, mobs)"]
    story = [f for n in s["story"] for f in F if f["name"].startswith(n)]
    if story:
        out.append("FREE, the story's enemies: " + "; ".join(f["name"] for f in story))
    if s["story_allies"]:
        out.append("FREE, the story's allies: " + "; ".join(s["story_allies"]))
    a = 6 + d(3) if kind == "imperium" else 3 if kind == "contested" else 2
    e = 9 - a if kind == "imperium" else 6 - a
    sides = ["ally"] * a + ["enemy"] * e
    why = ["guaranteed ally"] * a + ["guaranteed enemy"] * e
    for _ in range(9 - a - e):
        r = d(100)
        sides.append("enemy" if r <= 70 else "ally")
        why.append(f"d100 {r}: {sides[-1]}")
    taken = {f["name"] for f in story}
    foes = [i for i, side in enumerate(sides) if side == "enemy"]
    gods = random.sample(["khorne", "nurgle", "slaanesh", "tzeentch"], 4)
    got = {i: fresh(enemy, taken, *(("cultist", gods[n] if n < 4 else None) if kind == "game" else (only,))) for n, i in enumerate(foes)}
    play = ["cultist", "commoner"]
    for league in [f["type"] for f in story] + [got[i][1] for i in got]:
        if league not in play:
            play.append(league)
    got[0] = fresh(guard, taken)
    got.update({i: fresh(holder, taken) if kind == "imperium" else fresh(ally, taken, play) for i, side in enumerate(sides) if side == "ally" and i})
    for i, side in enumerate(sides):
        out.append(row(i + 1, side, why[i], got[i]))
        if side == "enemy":
            out += how(*got[i][:2], any(got[k][1] == got[i][1] for k, x in enumerate(sides) if x == "ally"))
    x = 3 if kind == "imperium" else d(3)
    out.append(f"OPEN SLOTS: {x} of {x} left (undecided: the story fills them)")
    out.append(f"TOTAL: {sides.count('enemy')} enemy forces, {sides.count('ally')} allies. Leagues in play: {', '.join(LABEL[x] for x in play)}")
    return out


def find(lines):
    """(first, last) line of this sector's card in the notes, or None."""
    a = next((i for i in range(len(lines) - 1, -1, -1) if re.match(r"[\s\-*]*SECTOR THREAT CARD: " + re.escape(s["name"]), lines[i])), None)
    return None if a is None else (a, next(i for i in range(a, len(lines)) if re.match(r"[\s\-*]*TOTAL:", lines[i])))


def save_new(path):
    lines = open(path, encoding="utf-8").read().split("\n")
    if find(lines):
        sys.exit(f"{s['name']} already has a card in {path}: it stands (use arrive to fill an open slot)")
    title = f"Sector threat card: {s['name']}"
    block = [f"## {title}", "", "Hidden (codex Part 8, The sector threat roll). World rolls go under it.", ""] + [("- " if not re.match(r"\s|\d", l) else "  ") + l for l in new_card()] + [""]
    heads = [i for i, l in enumerate(lines) if l.startswith("## Sector threat card")]
    at = next((i for i in range(heads[-1] + 1, len(lines)) if lines[i].startswith("## ")), len(lines)) if heads else len(lines)
    lines[at:at] = block
    toc = [i for i, l in enumerate(lines) if l.startswith("| [Sector threat card")]
    if toc:
        slug = re.sub(r"[^a-z0-9 _-]", "", title.lower()).replace(" ", "-")
        lines.insert(toc[-1] + 1, f"| [{title}](#{slug}) | who is out there, enemies and allies (hidden) |")
    open(path, "w", encoding="utf-8").write("\n".join(lines))
    print(f"SECTOR ROLLED, HIDDEN: {s['name']}. Saved in the DM notes; nothing on it is shown.")


def arrive(path, want, double=False):
    from roll_world import read_card, bare
    lines = open(path, encoding="utf-8").read().split("\n")
    if not find(lines):
        sys.exit(f"no card for {s['name']} in {path}: roll the sector first")
    a, z = find(lines)
    slot = next((i for i in range(a, z) if "OPEN SLOTS:" in lines[i]), None)
    m = re.search(r"OPEN SLOTS: (\d+) of (\d+)", lines[slot]) if slot is not None else None
    _, enemies, allies, ways, kind = read_card(path, s["name"])
    big = [bare(l) for n, l in enemies if bare(l) == "Tyranids" or bare(l) == "orks" and "WILD" not in ways.get(n, "") or bare(l) == "Necrons" and "HIDDEN" not in ways.get(n, "")]
    call = big and not any("Space Marine" in n for n, _ in allies)  # something big enough to bring the Marines, and none here yet
    full = not m or int(m[1]) < 1
    if full and want != "marines" and not (call and not want):
        sys.exit("no open slot left on this card: the sector is full (something has to be wiped out first)")
    x = d(6)
    marines = want == "marines" or call and not want and (x >= 4 or full)
    taken = {n for n, _ in enemies + allies}
    back = {v: k for k, v in LABEL.items()} | {bare(v): k for k, v in LABEL.items()}
    play = list(dict.fromkeys(["cultist", "commoner"] + [back[l] for _, l in enemies if l in back]))
    if want and want not in LABEL and want not in ("ally", "marines") or want == "commoner":
        sys.exit(f"arrive= one of: ally, marines, {', '.join(k for k in LABEL if k != 'commoner')}")
    r = d(100)
    held = "Imperium holds" in kind
    side = "ally" if marines or want == "ally" or not want and r > 70 and not held else "enemy"
    why = f"ARRIVED, {'the story' if want else 'the Imperium holds it, so an enemy' if held else f'd100 {r}'}"
    if marines:
        why = "ARRIVED, " + ("the story" if want else f"d6 {x}: the Marines answer")
        got, extra = (MARINES, back.get(big[0], "imperium") if big else "imperium", "no open slot used"), []
    elif side == "enemy":
        if want:
            s["leagues"] = {want: 100}
        got = fresh(enemy, taken)
        extra = ["     HOW THEY GOT HERE: they've just come: an INVASION, everyone knows"] if got[1] == "ork" else ["     HOW THEY GOT HERE: they were here all along, and they've just WOKEN: the story says who has noticed"] if got[1] == "necron" else ["     HOW THEY GOT HERE: UNSEEN, they've just come through a webway gate: the story says who has noticed"] if got[1] in ("eldar", "drukhari") else ["     HOW THEY GOT HERE: they were here all along, for years, and it's started: RISING, everyone knows, and the Tyranids are on their way"] if got[1] == "genestealer" else ["     HOW THEY GOT HERE: they've just come: " + votann_way(False)] if got[1] == "votann" else []
    else:
        got, extra = fresh(ally, taken, play), []
    x = d(6)
    double = side == "enemy" and got[1] not in ("necron", "eldar", "drukhari", "genestealer", "votann") and (double or x >= (4 if held else 6))
    n = 1 + max(int(x[1]) for l in lines[a:z] if (x := re.match(r"\s*(\d+)\. ", l)))
    if not marines:
        lines[slot] = lines[slot].replace(m[0], f"OPEN SLOTS: {int(m[1]) - 1} of {m[2]}")
    t = re.search(r"(\d+) enemy forces, (\d+) allies", lines[z])
    lines[z] = lines[z].replace(t[0], f"{int(t[1]) + (side == 'enemy') + double} enemy forces, {int(t[2]) + (side == 'ally')} allies")
    if side == "enemy" and LABEL[got[1]] not in lines[z]:
        lines[z] += ", " + LABEL[got[1]]
    new = ["  " + row(n, side, why, got)] + extra
    if double:
        new += ["  " + row(n + 1, side, f"A DOUBLE, d6 {x}: both at once", fresh(enemy, taken, got[1]))] + extra
    lines[slot:slot] = new
    open(path, "w", encoding="utf-8").write("\n".join(lines))
    print("SOMETHING ARRIVED, HIDDEN: an open slot is filled in the DM notes. Read it there, then let the story show it.")


if __name__ == "__main__":
    opts = sys.argv[2:]
    notes = next((a.split("=", 1)[1] for a in opts if a.startswith("notes=")), os.path.join(here, "..", "campaigns", "ash-on-ostrava", "dm-notes.md"))
    came = next((a for a in opts if a == "arrive" or a.startswith("arrive=")), None)
    KIND = next((a.split("=", 1)[1].lower() for a in opts if a.startswith("kind=")), None)
    if KIND and KIND not in KINDS:
        sys.exit(f"kind= one of: {', '.join(KINDS)}")
    if "show" in opts:
        print("\n".join(new_card()))
    elif came:
        arrive(notes, came.partition("=")[2].lower(), "double" in opts)
    else:
        save_new(notes)
