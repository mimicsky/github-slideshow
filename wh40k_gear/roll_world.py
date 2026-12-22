"""Roll who is on one world, from the sector's threat card ONLY (the player, Ash on Ostrava day 55; DND_CODEX Part 8, The world roll).

Usage: python3 roll_world.py "WORLD" [card=FILE] [sector=NAME] [show]
  Saved hidden under the card, in the same file; nothing is printed. show: print it instead, save nothing (tests only).
  card=FILE    where the card is saved: a campaign's DM notes, or roll_sector.py's output (default: the Ostrava campaign's dm-notes.md)
  sector=NAME  which card, if the file holds more than one (default: the last one in it)

The sector roll sets the list; a world only rolls from it. A race the sector didn't roll can't be on a world in it.
  MAIN ENEMY    an even roll across the card's enemies (the story's named ones included)
  SECOND ENEMY  a d6, 5-6: one more, a different one
  AN ALLY       a d6, 4-6: one of the card's allies who is here for someone on this world
A HIDDEN NECRON TOMB  is never the only enemy: nobody knows it's there, so the second enemy, the one everybody sees, is certain.
Cultists and commoners are on every world, as on every card. The story beats the dice: a world it has already settled isn't rolled.
Hidden: the result goes in the DM notes under the card.
"""
import os, random, re, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from factions import F

LABEL = {"cultist": "cultists", "commoner": "commoners", "pirate": "pirates", "raider": "raiders", "traitor": "traitor soldiers",
         "traitor_elite": "traitor elites", "ork": "orks", "tyranid": "Tyranids", "tau": "the T'au", "necron": "Necrons"}


def d(n):
    return random.randint(1, n)


def league_of(name):
    f = next((f for f in F if name.startswith(f["name"]) or f["name"].startswith(name)), None)
    return LABEL.get(f["type"], f["type"]) if f else "the story's own"


def read_card(path, sector=""):
    """(sector name, [(enemy, league)], [(ally, here for)], {ork group: how they got here}) off the last card in the file (or the named one)."""
    lines = [re.sub(r"^[\s\-*]+", "", l.rstrip("\n")) for l in open(path, encoding="utf-8")]
    starts = [i for i, l in enumerate(lines) if l.startswith("SECTOR THREAT CARD:") and sector.lower() in l.lower()]
    if not starts:
        sys.exit(f"no threat card{' for ' + sector if sector else ''} in {path}: roll the sector first (roll_sector.py SECTOR)")
    name, enemies, allies, orks = lines[starts[-1]].split(":", 1)[1].strip(), [], [], {}
    for l in lines[starts[-1] + 1:]:
        if l.startswith(("TOTAL:", "SECTOR THREAT CARD:", "## ")):
            break
        if l.startswith("FREE, the story's enemies:"):
            enemies += [(n.strip(), league_of(n.strip())) for n in l.split(":", 1)[1].split(";") if n.strip()]
        m = re.match(r"\d+\. (ENEMY|ALLY)\s*\(.*?\): (.*?) \[(?:here for (?:the )?)?(.*?)\]", l)
        if m:
            (enemies if m[1] == "ENEMY" else allies).append((m[2].strip(), m[3].strip()))
        if l.startswith("HOW THEY GOT HERE:") and enemies:  # the line under an ork group on the card
            orks[enemies[-1][0]] = l.split(":", 1)[1].strip()
    return name, enemies, allies, orks


def bare(label):
    return re.sub(r"^the ", "", label)


def world(card):
    """The rolls: (who's here [(name, league, line)], the ally or None, the ally's line)."""
    _, enemies, allies, how = card
    r = d(len(enemies))
    on = [(*enemies[r - 1], f"d{len(enemies)} {r}")]
    x = d(6)
    rest = [e for e in enemies if e != enemies[r - 1]]
    tomb = "HIDDEN" in how.get(on[0][0], "")  # nobody knows it's there: there's always someone else they can see
    if (x >= 5 or tomb) and rest:
        r = d(len(rest))
        on.append((*rest[r - 1], f"d6 {x}{', but the tomb is hidden' if tomb and x < 5 else ''}, then d{len(rest)} {r}"))
    second = f"d6 {x}"
    here_for = {"cultists", "commoners"} | {bare(l) for _, l, _ in on}
    x = d(6)
    fit = [a for a in allies if bare(a[1]) in here_for]
    if x >= 4 and fit:
        r = d(len(fit))
        return on, second, (*fit[r - 1], f"d6 {x}, then d{len(fit)} {r}")
    return on, second, (None, None, f"d6 {x}" + (", but nobody on the card is here for them" if x >= 4 else ""))


def main():
    names = [a for a in sys.argv[1:] if "=" not in a and a != "show"]
    opt = dict(a.split("=", 1) for a in sys.argv[1:] if "=" in a)
    if not names:
        sys.exit(__doc__)
    path = opt.get("card", os.path.join(here, "..", "campaigns", "ash-on-ostrava", "dm-notes.md"))
    card = read_card(path, opt.get("sector", ""))
    if not card[1]:
        sys.exit("the card has no enemies on it: check how it's written (roll_sector.py's own lines)")
    on, second, (ally, why, line) = world(card)
    out = [f"WORLD ROLL: {names[0]} (off the card: {card[0]}; nothing that isn't on it; cultists and commoners always)"]
    print = out.append
    print(f"MAIN ENEMY ({on[0][2]}): {on[0][0]} [{on[0][1]}]")
    print(f"SECOND ENEMY ({on[1][2]}): {on[1][0]} [{on[1][1]}]" if len(on) > 1 else f"SECOND ENEMY ({second}): none")
    print(f"ALLY ({line}): {ally} [here for the {bare(why)}]" if ally else f"ALLY ({line}): none")
    leagues = {bare(l) for _, l, _ in on}
    for group in [n for n, l, _ in on if bare(l) == "orks"]:
        x = d(6)
        known = ally and why and bare(why) == "orks"
        print(f"  HOW {group} GOT HERE: " + (f"the card says: {card[3][group]}" if group in card[3] else f"d6 {x}: " + (
            "WILD: NOBODY KNOWS (roll_enemy.py ork N wild; size_force.py MISSION wildork)" if x <= 2 and not known else "an INVASION: everyone knows" if x <= 5 else "an ORK HOME: everyone knows")))
    for group in [n for n, l, _ in on if bare(l) == "Necrons"]:
        print(f"  {group}: " + card[3].get(group, "the story says who knows") + ". Set the stage (necrons.md, The tomb)")
    if "Tyranids" in leagues:
        print("  TYRANIDS: set the stage (tyranids.md): the scouts, which nobody knows about, or a landing or worse, which everyone does")
    if "show" in sys.argv[1:]:
        sys.stdout.write("\n".join(out) + "\n")
        return
    lines = open(path, encoding="utf-8").read().split("\n")
    if any(f"WORLD ROLL: {names[0]} (" in l for l in lines):
        sys.exit(f"{names[0]} is already rolled: it keeps its roll (DM notes, under the card)")
    a = [i for i, l in enumerate(lines) if f"SECTOR THREAT CARD: {card[0]}" in l][-1]
    z = next(i for i in range(a, len(lines)) if re.match(r"[\s\-*]*TOTAL:", lines[i]))
    lines[z + 1:z + 1] = ["- " + " | ".join(x.strip() for x in out)]
    open(path, "w", encoding="utf-8").write("\n".join(lines))
    sys.stdout.write(f"WORLD ROLLED, HIDDEN: {names[0]}. Saved in the DM notes under the card; nothing is shown.\n")


if __name__ == "__main__":
    main()
