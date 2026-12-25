"""Roll who is on one world, from the sector's threat card ONLY (the player, Ash on Ostrava day 55; DND_CODEX Part 8, The world roll).

Usage: python3 roll_world.py "WORLD" [card=FILE] [sector=NAME] [show]
  Saved hidden under the card, in the same file; nothing is printed. show: print it instead, save nothing (tests only).
  card=FILE    where the card is saved: a campaign's DM notes, or roll_sector.py's output (default: the Ostrava campaign's dm-notes.md)
  sector=NAME  which card, if the file holds more than one (default: the last one in it)

The sector roll sets the list; a world only rolls from it. A race the sector didn't roll can't be on a world in it.
  MAIN ENEMY    one of the card's enemies (the story's named ones included), by tickets, not evenly (the player, day 55: 'some of them should be more or less'):
                most leagues 4, traitor elites, the T'au, Genestealer cults and the Votann 3, orks, Tyranids and both kinds of Eldar 2, Necrons 1
  SECOND ENEMY  a d6, 5-6: one more, a different one
  AN ALLY       a d6, 4-6: one of the card's allies who is here for someone on this world
A HIDDEN NECRON TOMB  is never the only enemy: nobody knows it's there, so the second enemy, the one everybody sees, is certain.
  And it's under ONE world: once a world has it, no other world rolls it.
ELDAR, DARK ELDAR OR A GENESTEALER CULT NOBODY HAS SEEN  the same: the second enemy is certain. But they can turn up on any world (a gate, or a mine).
  A hidden Genestealer cult and an ally on one world: a d6 for the ally, and on a 6 somebody high up in it is theirs.
WHERE THE IMPERIUM HOLDS THE SECTOR  a d6 first: 1-4 a quiet world, only the local cults and gangs; an ally on 2-6.
THE GREAT GAME  a second cult on 3-6, and the two are fighting each other when you get there.
Cultists and commoners are on every world, as on every card. The story beats the dice: a world it has already settled isn't rolled.
Hidden: the result goes in the DM notes under the card.
"""
import os, random, re, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from factions import F

LABEL = {"cultist": "cultists", "commoner": "commoners", "pirate": "pirates", "raider": "raiders", "traitor": "traitor soldiers",
         "traitor_elite": "traitor elites", "ork": "orks", "tyranid": "Tyranids", "tau": "the T'au", "necron": "Necrons", "eldar": "the Eldar",
         "drukhari": "the Dark Eldar", "genestealer": "the Genestealer Cults", "votann": "the Leagues of Votann"}


TICKETS = {"traitor elites": 3, "T'au": 3, "Genestealer Cults": 3, "Leagues of Votann": 3, "orks": 2, "Tyranids": 2, "Eldar": 2, "Dark Eldar": 2, "Necrons": 1}  # everyone else 4


def d(n):
    return random.randint(1, n)


def league_of(name):
    f = next((f for f in F if name.startswith(f["name"]) or f["name"].startswith(name)), None)
    return LABEL.get(f["type"], f["type"]) if f else "the story's own"


def read_card(path, sector=""):
    """(sector name, [(enemy, league)], [(ally, here for)], {group: how they got here}, the kind of sector) off the last card in the file (or the named one)."""
    lines = [re.sub(r"^[\s\-*]+", "", l.rstrip("\n")) for l in open(path, encoding="utf-8")]
    starts = [i for i, l in enumerate(lines) if l.startswith("SECTOR THREAT CARD:") and sector.lower() in l.lower()]
    if not starts:
        sys.exit(f"no threat card{' for ' + sector if sector else ''} in {path}: roll the sector first (roll_sector.py SECTOR)")
    name, enemies, allies, orks = lines[starts[-1]].split(":", 1)[1].strip(), [], [], {}
    kind = ""
    for l in lines[starts[-1] + 1:]:
        if l.startswith(("TOTAL:", "SECTOR THREAT CARD:", "## ")):
            break
        if l.startswith("KIND:"):
            kind = l.split(":", 1)[1].strip()
        if l.startswith("FREE, the story's enemies:"):
            enemies += [(n.strip(), league_of(n.strip())) for n in l.split(":", 1)[1].split(";") if n.strip()]
        m = re.match(r"\d+\. (ENEMY|ALLY)\s*\(.*?\): (.*?) \[(?:here for (?:the )?)?(.*?)\]", l)
        if m:
            (enemies if m[1] == "ENEMY" else allies).append((m[2].strip(), m[3].strip()))
        if l.startswith("HOW THEY GOT HERE:") and enemies:  # the line under an ork group on the card
            orks[enemies[-1][0]] = l.split(":", 1)[1].strip()
    return name, enemies, allies, orks, kind


def bare(label):
    return re.sub(r"^the ", "", label)


def pick(groups):
    """One group, by its league's tickets: (the group, the die)."""
    w = [TICKETS.get(bare(l), 4) for _, l in groups]
    at = r = d(sum(w))
    for g, x in zip(groups, w):
        if at <= x:
            return g, f"d{sum(w)} {r}"
        at -= x


def world(card):
    """The rolls: (who's here [(name, league, line)], the ally or None, the ally's line)."""
    _, enemies, allies, how, kind = card
    held, game = "Imperium holds" in kind, "Great Game" in kind
    q, on, rest, x = d(6), [], [], 0
    if enemies and not (held and q <= 4):
        g, die = pick(enemies)
        on = [(*g, die)]
        x = d(6)
        rest = [e for e in enemies if e != g]
    tomb = bool(on) and any(w in how.get(on[0][0], "") for w in ("HIDDEN", "UNSEEN"))  # nobody knows it's there: there's always someone else they can see
    if (x >= (3 if game else 5) or tomb) and rest:
        g, die = pick(rest)
        on.append((*g, f"d6 {x}{', but nobody knows about the first' if tomb and x < 5 else ''}, then {die}"))
    second = f"d6 {x}" if on else f"a quiet world, d6 {q}"
    here_for = {"cultists", "commoners", "Imperium"} | {bare(l) for _, l, _ in on}
    x = d(6)
    fit = [a for a in allies if bare(a[1]) in here_for]
    if x >= (2 if held else 4) and fit:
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
    if not card[1] and "Imperium holds" not in card[4]:
        sys.exit("the card has no enemies on it: check how it's written (roll_sector.py's own lines)")
    text = open(path, encoding="utf-8").read().split("SECTOR THREAT CARD: " + card[0])[-1]
    text = re.split(r"\n## |SECTOR THREAT CARD:", text)[0]
    gone = [n for n, _ in card[1] if "HIDDEN" in card[3].get(n, "") and any(f"{n} [Necrons]" in l for l in text.split("\n") if "WORLD ROLL:" in l)]
    card = (card[0], [e for e in card[1] if e[0] not in gone], *card[2:])  # a tomb is under one world: it's been found a place already
    on, second, (ally, why, line) = world(card)
    out = [f"WORLD ROLL: {names[0]} (off the card: {card[0]}; nothing that isn't on it; cultists and commoners always)"]
    print = out.append
    print(f"MAIN ENEMY ({on[0][2]}): {on[0][0]} [{on[0][1]}]" if on else f"MAIN ENEMY ({second}): nobody off the card, only the local cults and gangs")
    print(f"SECOND ENEMY ({on[1][2]}): {on[1][0]} [{on[1][1]}]" if len(on) > 1 else f"SECOND ENEMY ({second}): none")
    print(f"ALLY ({line}): {ally} [here for the {bare(why)}]" if ally else f"ALLY ({line}): none")
    leagues = {bare(l) for _, l, _ in on}
    if len(on) > 1 and "Great Game" in card[4]:
        print("  THE GREAT GAME: the two are at war with each other. They fight you and each other")
    if len(on) == 1 and "HIDDEN" in card[3].get(on[0][0], ""):
        print("  WHAT EVERYONE SEES: the local cults and gangs. Nobody knows about the tomb")
    if len(on) == 1 and "UNSEEN" in card[3].get(on[0][0], ""):
        print("  WHAT EVERYONE SEES: the local cults and gangs. Nobody knows about " + on[0][1])
    for group in [n for n, l, _ in on if bare(l) == "orks"]:
        x = d(6)
        known = ally and why and bare(why) == "orks"
        print(f"  HOW {group} GOT HERE: " + (f"the card says: {card[3][group]}" if group in card[3] else f"d6 {x}: " + (
            "WILD: NOBODY KNOWS (roll_enemy.py ork N wild; size_force.py MISSION wildork)" if x <= 2 and not known else "an INVASION: everyone knows" if x <= 5 else "an ORK HOME: everyone knows")))
    for group in [n for n, l, _ in on if bare(l) == "Necrons"]:
        print(f"  {group}: " + card[3].get(group, "the story says who knows") + ". Set the stage (necrons.md, The tomb)")
    for group in [n for n, l, _ in on if bare(l) == "Leagues of Votann"]:
        print(f"  {group}: " + card[3].get(group, "the story says what they're doing here") + ". What they want: a d6 (votann.md, They talk first)")
    for group in [n for n, l, _ in on if bare(l) == "Genestealer Cults"]:
        x = d(6)
        print(f"  {group}: " + card[3].get(group, "the story says how far it's got") + ". Pick why it's come up now (genestealers.md, How they got here, and why)" + (f". THE ALLY, d6 {x}: " + ("somebody high up in it is THEIRS" if x == 6 else "clean") if ally and "UNSEEN" in card[3].get(group, "") else ""))
    for group in [n for n, l, _ in on if bare(l) == "Dark Eldar"]:
        print(f"  {group}: " + card[3].get(group, "the story says who knows") + ". Pick why they're here (drukhari.md, How they got here, and why)")
    for group in [n for n, l, _ in on if bare(l) == "Eldar"]:
        print(f"  {group}: " + card[3].get(group, "the story says who knows") + ". Pick why they're here (eldar.md, How they got here, and why)")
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
