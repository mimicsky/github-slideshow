"""Everybody's moves: the gear abilities somebody has from what's in his hands (catalogue/abilities.md is the full text).
The player asked for this on day 47, day 49 and day 60: allies AND enemies use them. roll_enemy.py prints them for every enemy, the team
manual and the sheet have the Light's. One a beat each; each one's ready again 3 beats later. The fight card says how often.
  python3 -B moves.py "Lasgun, Kantrael M36 | Combat knife | Frag grenade" [DEX] [STR]"""
import re, sys
L = lambda rx: re.compile(rx, re.I)
FULLAUTO = r"smg|submachine|machine pistol|full auto|lmg|machine gun|autogun(?!.{0,25}(?:burst|marksman|sniper))|solid (?!warden|grunt|kennel|stag|stripper|errand|quickstep|trice|poacher|ditty|deserter|hammerfall)[a-z]+'? pattern"
M = [ # name, what in the kit gives it, what it does (plain, short), when to use it
 ('Plant', L(r"(?<!fist )(?<!wedge-)\bshield\b(?! viewing| notch| boss| arm)|pavise|scutum|bulwark|door-shield"), "sets the shield and stops: full cover from the front, and one friend can shoot from behind it", "somebody's caught in the open, or walking up on a gun"),
 ('Pinned Fire', L(r"heavy (?:belt )?stubber|heavy bolter|autocannon|multi-?laser|rotary|" + FULLAUTO), "hoses a ~5 m patch: everyone in it is -1 next beat, and whoever breaks cover gets shot at", "a friend has to move, or a doorway has to stay shut"),
 ('Trigger Finger', L(r"las ?gun|las ?carbine|hell ?gun|las ?pistol|hell ?pistol|long-las|stub (?:pistol|automatic)|autopistol|semi-auto|accatran carbine|bolt ?gun|bolt pistol|boltgun|columnus|autogun, agripinaa"), "2 more shots and +1 on all of them; a miss is -2, and the kick's 1 worse", "an easy target that has to go right now"),
 ('Precision Sacrifice', L(r"gun|pistol|rifle|carbine|smg|stubber|bolter|revolver|laser|lmg"), "gives up shots for +1 each on the one that's left, up to +3", "far off, or a target in heavy cover"),
 ('Fan the Hammer', L(r"(?<!auto-)revolver(?!.*(?:trinity|hammerfall))|hand cannon|magnum six"), "the whole cylinder at once, -2 a shot, then it's empty", "inside 10 m and out of time"),
 ('Slam', L(r"pump shotgun|shotgun, pump|combat pump|breach (?:harrow|ironclad|mainstay|duckboard)"), "one more shot, -2 on each, and it can jam", "a crowded room"),
 ('Spin-cock', L(r"lever-action|frontier|outrider"), "the whole string one-handed at -3 (STR 35)", "the other hand's busy"),
 ('Deadeye', L(r"pistol|revolver"), "the whole beat: every shot at a head, up to three people, and a hit is a crit (DEX 70)", "two or three of them bunched up and looking the other way"),
 ('Bayonet Charge', L(r"bayonet"), "runs in and stabs at +2, knocks them back, then one shot point blank", "it's clear ahead, and they're reloading"),
 ('Heavy Attack', L(r"knife|sword|sabre|axe|maul|mace|hammer|blade|club|cutlass|machete|cleaver|baton|chain ?sword|falchion|gladius|spear|glaive|kukri|shovel|cosh|pry-bar|bat\b|claw|flail|sickle|billhook|dirk|dagger|choppa|\bstar\b|jian|glove|trident|pick\b|prod\b|staff\b|stave\b|fork\b|knuckle"), "one big swing: no blocking it, AP +2 and +10 HP, but it's +3 easier to dodge", "somebody who keeps blocking, or armor the blade can't cut"),
 ('Wide Slash', L(r"two-handed|greatsword|great ?axe|great chain|bardiche|glaive|halberd|danish axe|eviscerator|odachi|crusher|pipe pick|grox-prod|heavy scrap axe"), "one flat swing that hits the next man too", "two of them side by side"),
 ('Saw Lock', L(r"chain ?sword|chain ?axe|chain-axe|chain knife|chain short-sword|chain glaive|eviscerator|chain-bayonet|requiem"), "on a block, the teeth grab: win on STR and their weapon's on the floor", "any block, his or theirs"),
 ('Field Burst', L(r"power (?:sword|axe|maul|knife|fist|mace|blade|falchion|odachi|sabre|klaw|claw)|thunder hammer|relic blade"), "dumps the whole field in one swing: +10 HP, and the other one loses the next swing; then it's a plain blade for a beat", "the one in the best armor"),
 ('Throw', L(r"(?:combat|mono-|power|chain|trench|fighting|scout|kasr holn) ?knife|hatchet|hand axe|shank|kukri|dagger|dirk"), "throws the blade ~10 m at -2; then it's gone", "out of ammo, and somebody's running"),
 ('Cook Off', L(r"\bfrags?\b|\bkraks?\b|frag grenade|krak grenade|smoke grenade|choke gas|gas grenade|fire bottle"), "holds it, then throws at +1: no diving clear. A 1 or 2 goes off in the hand", "they're dug in, or they keep throwing them back"),
 ('Dive', L(r"jump pack|lift pack"), "a ~30 m leap, very hard to hit on the way; half the shots that beat", "getting in, or getting out"),
]
def have(kit, DEX=0, STR=0):
    """[(name, does, when)] for a kit string; items split by ' | ' or ' + '"""
    kit = re.sub(r'\(no gun\)|gunship[^|]*|gun-?link[^|]*', '', kit); items = [x for x in re.split(r' \| | \+ ', kit) if not re.search(r'\b(?:rounds|mags?|spare las packs|holster)\b', x, re.I) or re.search(r'pistol,|gun,|rifle,', x, re.I)]; o = []
    one = r"siege (?:breaker|hinge|burden|murmur|judgement)|farsight|helbore|launcher|flamer|torch|melta|mortar|harpoon"          # fires one round a beat: no string to give up
    for n, rx, does, when in M:
        hit = [x for x in items if rx.search(x)]
        if n in ('Precision Sacrifice', 'Trigger Finger', 'Pinned Fire', 'Fan the Hammer'): hit = [x for x in hit if not re.search(one, x, re.I)]
        if n == 'Trigger Finger': hit = [x for x in hit if not re.search(r"las-?smg|las-?lmg|lmg|machine pistol|wasp|volley|scatter|shotlas|burst", x, re.I)]
        if n == 'Heavy Attack': hit = [x for x in hit if not re.search(r"shield$|gun|pistol", re.sub(r"\(.*?\)", '', x), re.I)]
        if not hit or n == 'Deadeye' and DEX < 70 or n == 'Spin-cock' and STR < 35: continue
        o.append((n, does, when))
    return o
def line(kit, DEX=0, STR=0): return '; '.join(f'{n} ({w})' for n, _, w in have(kit, DEX, STR))
if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    for n, d, w in have(a[0], *(int(x) for x in a[1:3])): print(f'{n}: {d}. When: {w}.')
