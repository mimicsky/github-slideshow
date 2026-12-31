"""The carry system (designed by the player, Ash on Ostrava day 52): what fits on a person, and the roll for it.

The rules are in DND_CODEX Part 8, Gear rules, Carry (sizes, base carry, the carry gear table, the d20 carry table,
ammo, fitting); this file is that section in code, and the two must match. roll_enemy.py calls roll() for every
person after his weapons, armour, extra and attachments; roll_ally.py prints the traits after it. Roll order (the
player): weapons (the Icon check on the main weapon) and gear, then carry gear, then ammo, then the random item, then the
fit, then traits (an Icon and finishes print with the weapons, before these: codex Gear rules, Icon weapons and Finish).
It prints four lines (five with a bag):
  ++ CARRY  how many pieces (d4, -1 poor, +1 rich or wealthy) and the d20 for each; the automatic ones (a heavy
            harness for a heavy gun, a shield strap for a shield) and any carry gear his kit names (a sling, a
            bandolier, a bag: a satchel, a chest rig)
  ++ AMMO   d4 spare mags, cells or packs for every gun, each one a mini (shotgun shells: 30 to a mini)
  ++ RANDOM ITEM  one d12 for the TYPE of one odd thing he has (the DM picks the item); it fits as 1 mini (a pocket);
            11-12 are FOOD (day 54): a cultist's food is UNTESTED (codex Part 8, Loot, Food on a body)
  ++ IN THE BAG  bonus d12s for a bag he rolled (the player, day 56): satchel 1, backpack 2, big backpack 3
  ++ FIT    where everything rides, and what's DROPPED because it doesn't fit
Quick test: python3 carry.py "kit text" [WEALTH]
"""
import random, re
import attachments
from attachments import TYPES, MTYPES

# --- carry gear (the codex table): primary, sidearm and mini slots, and what it takes (None: anything that size) ---
GEAR = {
 "Belt": (0, 1, 2, None),
 "Pouch": (0, 0, 2, None),
 "Fanny pouch": (0, 0, 2, None),             # 2 minis, or 1 sidearm-size thing instead; front or back, so two at most (day 56)
 "Sling pouch": (0, 0, 4, None),             # across the chest (day 56)
 "Dump pouch": (0, 0, 4, None),              # or 6 empty mags; bought, never rolled (day 56)
 "Arm pouch": (0, 0, 1, None),               # tied round the bicep: one an arm (day 56)
 "Forearm band": (0, 0, 1, None),            # a mag on the forearm: one an arm (day 56)
 "Calf wrap": (0, 0, 1, None),               # or a light blade or holdout pistol: one a leg (day 56)
 "Helmet band": (0, 0, 1, None),             # something small and flat; one (day 56)
 "Thigh belt": (0, 0, 4, None),              # a strap round the thigh with four small pouches: one a leg (day 56)
 "Armour rig": (0, 1, 8, None),              # worn over armour; no armour, it's an ordinary rig (day 56)
 "Rig": (0, 1, 4, None),
 "Holster": (0, 1, 0, "weapon"),            # hip or thigh: a sidearm weapon
 "Sling": (1, 0, 0, None),
 "Primary holster": (1, 0, 0, None),
 "Backpack": (1, 0, 10, None),
 "Big backpack": (2, 0, 15, None),
 "Shoulder rig": (0, 1, 2, None),
 "Blade frog / sheath": (0, 1, 0, "blade"),  # a light or medium blade
 "Back scabbard": (1, 0, 0, "blade"),        # a blade of any size; a heavy blade there counts as its primary
 "Tear-off med pouch": (0, 0, 4, "med"),  # day 60 (kit.md)
 "Lining pocket": (0, 0, 1, None),  # day 60 (kit.md)
 "Pin strap": (0, 0, 2, "grenade"),  # day 60 (kit.md)
 "Slate cuff": (0, 1, 0, "slate"),  # day 60 (kit.md)
 "Sealed pouch": (0, 0, 2, None),  # day 60 (kit.md)
 "Small-of-back holster": (0, 1, 0, "gun"),  # day 60 (kit.md)
 "Stimm cuff": (0, 0, 2, "med"),  # day 60 (kit.md)
 "Heater pouch": (0, 0, 1, "food"),  # day 60 (kit.md)
 "Trigger scabbard": (0, 1, 0, "blade"),     # one-handed swords; the first swing out of it +2, +5 HP (kit.md, day 60)
 "Charging scabbard": (0, 1, 0, "blade"),    # a power sword or knife: fills its cell (kit.md, day 60)
 "Bandolier": (0, 0, 6, None),
 "Grenade harness": (0, 0, 4, "grenade"),
 "Shell belt": (0, 0, 1, "loose"),           # loose rounds: 30 shells = 1 mini's worth
 "Satchel": (0, 0, 6, None),
 "Heavy harness": (0, 0, 4, "feed"),         # + one heavy weapon (both primary slots); the 4 minis are its feed
 "Barricade straps": (1, 0, 0, "barricade"),  # what a folded barricade rides on; comes with it (day 60)
 "Shield strap": (0, 0, 0, None),            # one shield, on the arm or across the back
}
# The d20 carry table: belt, pouch, holster and sling two faces each, the rest one, smallest to biggest. A pouch (3-4) rolls a d6 for
# its kind (day 56).
TABLE = [(2, "Belt"), (4, "Pouch"), (6, "Holster"), (8, "Sling"), (9, "Rig"), (10, "Armour rig"),
         (11, "Shoulder rig"), (12, "Bandolier"), (13, "Satchel"), (14, "Blade frog / sheath"), (15, "Shell belt"),
         (16, "Grenade harness"), (17, "Primary holster"), (18, "Back scabbard"), (19, "Backpack"), (20, "Big backpack")]
# The random item (the player, day 52; a d12 from day 54, 11-12 food): one d12 a person, after the ammo. The die gives the TYPE only; the DM picks the
# item to fit the person (examples are in the codex, not here: the roller spawns nothing). It fits as 1 mini (none if tiny).
RANDOM_ITEM = {1: "JUNK", 2: "KEEPSAKE", 3: "SPARE MAGS (extra for his gun)", 4: "LOOSE ROUNDS (sometimes for a gun he doesn't carry)",
               5: "EXTRA MONEY (the amount fits his wealth)", 6: "VALUABLE", 7: "HEIRLOOM (something old with a name or a story on it)",
               8: "CONSUMABLE", 9: "TRINKET OR TOOL",
               10: "STORY INFO (only from threads already in play: never a new twist; the twist budget rules, codex Part 8, 5)",
               11: "FOOD: ONE PORTION (a meal for one: a ration bar, a heel of bread, a tin, dried meat or fish)",
               12: "FOOD: TWO PORTIONS (two meals, one pocket)"}
# Orks have their own d12 (the player, day 55: pockets for the orks; bestiary/orks.md, Pockets). Same shape, types only. No spare mags: they never reload.
ORK_ITEM = {1: "SHINY JUNK", 2: "TROPHY (off someone he killed)", 3: "BITZ (scrap and parts; salvage)",
            4: "SOMEONE ELSE'S ROUNDS (looted: real ammo, works in a human's gun)", 5: "TEEF (and a few looted Thrones)",
            6: "LOOT (worth something, off a dead man)", 7: "HEIRLOOM (a dead man's, or a famous ork's tooth)",
            8: "CONSUMABLE (ork-made: read orks.md, Pockets, before a human tries it)", 9: "TRINKET OR TOOL",
            10: "STORY INFO (off a body: he can't read it; only from threads already in play, the twist budget rules, codex Part 8, 5)",
            11: "FOOD: ONE PORTION (squig or fungus; it may still be alive)", 12: "FOOD: TWO PORTIONS (two meals, one pocket; one may bite)"}
# Food on a body (the player, Ash on Ostrava day 54): the random item's 11-12, in a pocket like any random item. A
# cultist's food is UNTESTED: the DM rolls the taint d6 hidden at looting, by how deep he is (codex Part 8, Loot, Food on a body).
BELIEVER = re.compile(r"blessed|bomb zealot|zealot|leader|commander|icon bearer|psyker")
ONE_EACH = {"Tear-off med pouch", "Lining pocket", "Pin strap", "Slate cuff", "Small-of-back holster", "Stimm cuff", "Belt", "Rig", "Shoulder rig", "Sling pouch", "Armour rig", "Helmet band"}  # one to a body: a second is rolled again (DM default, day 52)
SMALL_KIND = {1: "Arm pouch", 2: "Forearm band", 3: "Calf wrap", 4: "Helmet band"}  # a pouch d6 of 4 rolls a d4: a small one
ODD_POUCH = {1: "Tear-off med pouch", 2: "Lining pocket", 3: "Pin strap", 4: "Slate cuff", 5: "Sealed pouch", 6: "Small-of-back holster", 7: "Stimm cuff", 8: "Heater pouch"}  # a pouch d6 of 1 on anybody not poor rolls a d8 (day 60)
POUCH_KIND = {1: "Pouch", 2: "Pouch", 3: "Fanny pouch", 4: "Arm pouch", 5: "Thigh belt", 6: "Sling pouch"}  # the d6 (day 56)
TWO_EACH = {"Fanny pouch", "Arm pouch", "Forearm band", "Calf wrap", "Thigh belt"}  # front and back, one an arm, one a leg
CHEST = {"Rig", "Armour rig"}                # one rig on the chest, either kind (day 56)
BAG_LOOT = {"Satchel": 1, "Backpack": 2, "Big backpack": 3}  # bonus random items for a bag he rolled (the player, day 56)
PACKS = {"Backpack", "Big backpack"}         # one pack on the back, either kind
RANK = {"M": 0, "S": 1, "P": 2, "H": 3}

# --- what a kit's words are ---
HEAVY_GUN = re.compile(r"heavy bolter|autocannon|lascannon|multi-laser|multilaser|heavy (?:belt )?stubber(?! pistol)|"
                       r"heavy flamer|multi-melta|mortar|missile|hellstrike|rocket launcher")
HEAVY_MELEE = re.compile(r"two-handed|great|eviscerator|thunder hammer|relic blade|odachi|sledge|crusher|claymore|"
                         r"bastard sword|bardiche|glaive|danish axe|quarterstaff|\bstaff\b|\bstave\b|twinbite|double-bladed|"
                         r"zweihander|longchop|heavy (?:scrap |war )?axe|pipe pick|grox-prod|push axe|breaching axe|"
                         r"headsman|war maul|halberd|huge")
SIDEARM_GUN = re.compile(r"machine pistol|chain-fed autopistol|sawn-off|pistol|revolver|hand cannon|bolt-pipe")
OTHER_GUN = re.compile(r"rifle|carbine|\bgun\b|shotgun|launcher|blaster|incinerator|cannon|repeater|\bsmg\b|grenade tube|"
                       r"stubbers?\b|harpoon|thumper")
NOT_CARRIED = re.compile(r"turret|sentry|gauntlet|wrist|bayonet|servo|^'|claws|limbs|\bcart\b")  # mounted, worn, or a body part
BLUNT = re.compile(r"maul|mace|hammer|fist|glove|knuckle(?!.*(knife|blade))|club|baton|prod|flail|cosh|truncheon|bat\b|pry-bar|girder|morning star")
LOOSE = re.compile(r"(?<!auto-)revolver|hand cannon|lever|break-action|bolt-action|hunting stub")
WORN = re.compile(r"throwing nets?\b|\bset of [3-8]\b|strapped|lashed|chained to|vest of|wired with|tanks? harness|wrapped|jump pack|lift pack|grav-chute|"
                  r"refractor|conversion field|\bward|amulet|charm|insignia|rosette|cloak|flight suit|greatcoat|carapace|"
                  r"\bplates?\b|flak|armour|\brags\b|chameleoline|servo|augmetic|machine body|quiver|claws|limbs|hound|\bdogs?\b|"
                  r"mastiff|beasts?|\brats\b|leash|\bcap\b")
STRAPPED = re.compile(r"strapped|lashed|chained to|vest of|wired with")
BULKY = re.compile(r"\bbarricades?\b|vox-caster|vox caster|command vox|turret|sentry|banner|standard|colours|\bflag\b|on a pole|backpack cell")
BIG = re.compile(r"med-?kit|medicae kit|auspex|scanner|demo (?:charge|satchel)|demo satchels|breaching charges?|mining charges?|"
                 r"krak charge|vox[- ]?jammer(?! grenade)|cutting torch|repair kit|map-slate|door-locker|lock-breaker|"
                 r"magnoculars|\bicon\b|trauma packs?|interceptor ward|stummer|bear trap|jaw trap|melta trap")
AMMO = re.compile(r"\b(rounds|shells|packs|cells|canisters|belts|mags|magazines|boxes|drums|missiles|darts)\b|"
                  r"(?:\bx?\d+|spare|extra) [\w' -]*?\b(pack|cell|canister|belt|mag|magazine|box|drum|missile)\b|speedloader|cylinder")
GRENADE = re.compile(r"grenade|\bfrags?\b|\bkraks?\b|smoke|fire bottles?|fire bomb|pipe-bombs?|tin-can|cracker|gas bottle|"
                     r"melta bombs?|haywire|\bmines?\b")
MINI = re.compile(r"\bcuffs\b|stimm|\bdoses?\b|\bdrugs?\b|slaught|frenzon|quicksilver|antitoxin|dressings?|bandage|tourniquet|morphia|"
                  r"detonator|lock-?picks?|multi-key|spoof-tags?|vox-bead|lho|amasec|ration|candles|prayer[- ]?book|grimoire|"
                  r"synthskin|salve|antitox|trip beam|wire kit|spice|id chits|\bseal\b|keys|gemstones|\bjar\b|cure-all|tonic|flare|dead-man's grip|garrotte|syringe spike")
PLURAL_2 = re.compile(r"\b(rounds|shells|packs|cells|canisters|belts|mags|magazines|boxes|drums|missiles|darts|grenades|frags|kraks|"
                      r"bottles|pipe-bombs|bombs|mines|stimms|doses|drugs|dressings)\b")  # 'stimms' with no number: 2
WORDS = {"a": 1, "an": 1, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6}


def item(size, label, *tags, plural=None, shells=0):
    return {"size": size, "label": label, "plural": plural, "tags": set(tags), "shells": shells}


def count_of(low, plural_ok):
    m = re.search(r"\bx(\d+)\b", low) or re.match(r"(\d+) ", low)
    if m:
        return int(m.group(1))
    m = re.match(r"(a pair of|one|two|three|four|five|six) ", low)
    if m:
        return 2 if m.group(1) == "a pair of" else WORDS[m.group(1)]
    if re.match(r"box of ", low):
        return 1
    return 2 if plural_ok and PLURAL_2.search(low) else 1


def clean(text):
    text = re.sub(r"\bx\d+\b", "", text)
    text = re.sub(r"^(?:\d+|a pair of|a|an|the|his|her|their|one|two|three|four|five|six|paired|with)\s+", "", text.strip(), flags=re.I)
    text = re.sub(r"\s+", " ", text).strip(" ,;")
    return text[:1].upper() + text[1:]


def singular(text):
    words = text.split(" ")
    for i, w in enumerate(words):
        if len(w) > 3 and w.endswith("s") and not w.endswith("ss"):
            words[i] = w[:-2] if re.search(r"(xes|ches|shes)$", w) else w[:-1]
            break
    return " ".join(words)


def weapon(frag, piece):
    """One weapon fragment: (item, gun type or None, count) or None."""
    w = _weapon(frag, piece)
    if w:
        if "scorpion mk ii" in piece.lower() and w[1] == "smg":
            w[0]["size"] = "S"  # the compact Scorpion folds to a sidearm's place (day 56)
        w[0]["src"] = piece.lower()  # its whole kit piece ('..., drum pattern'), for its ammo
    return w


def _weapon(frag, piece):
    low = re.sub(r"^.*?: ", "", frag.lower()).strip()
    if NOT_CARRIED.search(low):
        return None
    t = next((t for t, p in TYPES if re.search(p, low)), None)
    melee = None if t else next((m for m, p in MTYPES if re.search(p, low) and "bayonet" not in low), None)
    if not t and not melee:
        if re.search(r"buckler|pavise|\btarge\b", low):
            melee = "sh"
        elif re.search(r"shuriken|throwing star|knives|spear|trident", low):
            melee = "bl"
        elif re.search(r"entrenching tool|jian", low):
            melee = "bt"
        elif SIDEARM_GUN.search(low):
            t = "sp"
        elif OTHER_GUN.search(low) or HEAVY_GUN.search(low):
            t = "gun"
        else:
            return None
    n = 2 if re.match(r"(two|2|paired|a pair of)\s", low) or "in each hand" in low else 1
    label = clean(re.sub(r"^.*?: ", "", frag).split(" in each hand")[0])
    if n > 1:
        label = singular(label)
    if melee == "sh":
        return item("X", label, "shield"), None, n
    if melee:
        heavy = bool(HEAVY_MELEE.search(low)) and "one-handed" not in piece.lower()
        blade = melee in ("bl", "ch", "pl") or (melee == "pw" and not BLUNT.search(low))
        tags = ("weapon", "melee") + (("blade",) if blade else ())
        return item("P" if heavy else "S", label, *tags), None, n
    if HEAVY_GUN.search(low) or t in ("hv", "mo") or (t == "hs" and "pistol" not in low):
        return item("H", label, "weapon", "gun", "heavy"), t, n
    if t in ("lp", "sp", "bp", "pp", "np", "hf") or SIDEARM_GUN.search(low):
        return item("S", label, "weapon", "gun"), t, n
    return item("P", label, "weapon", "gun"), t, n


def kit_item(frag):
    """One non-weapon fragment: [items] (empty if it's worn, a body, or flavour)."""
    frag = re.sub(r"^.*?: ", "", frag).strip()
    low = frag.lower()
    if not low or low == "nothing" or WORN.search(low):
        return []
    for rx, size, tags, plural_ok in ((BULKY, "P", ("kit",), "barricade" in low), (BIG, "S", ("kit",), True), (AMMO, "M", ("ammo",), True),
                                      (GRENADE, "M", ("grenade",), True), (MINI, "M", ("kit",), True)):
        if rx.search(low):
            k = count_of(low, plural_ok)
            text = clean(frag)
            text = text[:1].lower() + text[1:]  # gear in lower case, weapons capitalised
            tg = set(tags) | ({"grenade"} if re.search(r"\bfrag|\bkrak", low) else set()) | ({"loose"} if "shells" in low else set()) | ({"barricade"} if "barricade" in low else set()) | ({"slate"} if re.search(r"auspex|scanner|slate", low) else set()) | \
                ({"med"} if re.search(r"stimm|dressing|bandage|tourniquet|morphia|antitox|synthskin|salve|trauma|\bdoses?\b", low) else set()) | ({"food"} if re.search(r"ration|tin of", low) else set())
            one = singular(text) if k > 1 else text
            return [item(size, one, *tg, plural=text if k > 1 else None) for _ in range(k)]
    return []


def kit_carriers(piece):
    """Carry gear a kit already names (not rolled): a sling, a bandolier, a bag (a satchel), a chest rig, a drug satchel."""
    low = piece.lower()
    found = []
    if re.search(r"(?<!under)(?<!gun)\bsling\b", low):
        found.append("Sling")
    if "bandolier" in low:
        found.append("Bandolier")
    if re.search(r"\bbag of\b", low) or "drug satchel" in low:
        found.append("Satchel")
    if "chest rig" in low:
        found.append("Rig")
    if "tool pack" in low:  # an engineer's (day 60)
        found.append("Backpack")
    m = re.search(r"(\d+|\ba) (?:cheap |hard )?barricades?\b", low)
    if m:
        found += ["Barricade straps"] * (1 if m.group(1) == "a" else int(m.group(1)))
    return found


def parse(texts):
    """Everything a person carries, from his kit and gear texts: (weapons [(item, type, count)], kit items, carriers)."""
    weapons, kit, carriers = [], [], []
    for text in texts:
        if not text or text.upper().startswith("STRAPPED ON"):
            continue  # a bomb zealot's charges are strapped on: worn, no slot
        text = re.sub(r"\[.*?\]", "", text)
        text = re.sub(r"\((\d+)\)", r"x\1", text)
        text = re.sub(r"\(([^()]*)\)", lambda m: " two-handed" if "two-handed" in m.group(1) else "", text)
        text = re.sub(r"\([^()]*\)", "", text)
        for chunk in text.split(" | "):
            for piece in chunk.split(" + "):
                carriers += kit_carriers(piece)
                piece = re.sub(r"\b(bag|bandolier) of\b|(?:\bon )?(?:\ba )?chest rig|drug satchel", "", piece, flags=re.I)
                worn = bool(STRAPPED.search(piece.lower()))  # a bomb-runner's charges are on him, not carried
                for part in re.split(r" with |; ", piece):
                    for sub in part.split(" and "):
                        for frag in sub.split(", "):
                            if not frag.strip() or frag.strip().startswith("'"):
                                continue  # a 'Pattern' name, not a thing
                            w = weapon(frag, piece)
                            if w:
                                weapons.append(w)
                            elif not worn:
                                kit += kit_item(frag)
    return weapons, kit, carriers


def ammo_for(it, t):
    """One gun's spares: (singular, plural, tags, shells) for one mini, or None (bows)."""
    low = it["label"].lower()
    src = low + " " + it.get("src", "")
    if t == "bw" or re.search(r"\bbow\b|crossbow", low):
        return None
    if "heavy" in it["tags"]:
        for rx, s in ((r"drum", "drum"), (r"bolter|stubber", "belt"), (r"autocannon", "ammo box"), (r"lascannon", "lascannon pack"),
                      (r"multi-laser|multilaser", "power pack"), (r"mortar", "mortar round"), (r"missile|hellstrike|rocket", "missile"),
                      (r"flamer", "fuel tank"), (r"melta", "melta canister")):
            if re.search(rx, src if rx == "drum" else low):
                return s, s + "s", {"ammo", "feed"}, 0
        return "feed box", "feed boxes", {"ammo", "feed"}, 0
    if t in ("lp", "lr") or re.search(r"\blas|hellgun|hellpistol|long-las", low):
        s = attachments.pack_for(src)  # what a gun eats is written once, in attachments.py (day 60)
        if s is None:
            return "backpack cell", "backpack cells", {"ammo"}, 0
        return s, s + "s", {"ammo"}, 0
    if t in ("pp", "pg") or "plasma" in low:
        return "plasma cell", "plasma cells", {"ammo"}, 0
    if t == "mg" or "melta" in low or "inferno" in low:
        return "melta canister", "melta canisters", {"ammo"}, 0
    if t in ("hf", "fl") or re.search(r"flamer|incinerator|torch|sprayer", low):
        return "fuel canister", "fuel canisters", {"ammo"}, 0
    if t == "gl" or re.search(r"grenade|thumper", low):
        return "launcher grenade", "launcher grenades", {"ammo", "grenade"}, 0
    if re.search(r"rocket", low):
        return "rocket", "rockets", {"ammo"}, 0
    if t == "sg" or re.search(r"shotgun|scattergun|sawn-off|shot-revolver", low):
        if re.search(r"drum|ripper|cyclone|box", src):
            return "drum", "drums", {"ammo"}, 0
        return "30 shells", "shells", {"ammo", "loose"}, 30
    if t in ("np", "nr") or "needle" in low:
        return "dart clip", "dart clips", {"ammo"}, 0
    if LOOSE.search(low):
        return "reload of loose rounds", "reloads of loose rounds", {"ammo", "loose"}, 0
    if t in ("bp", "br") or "bolt" in low:
        return "bolt mag", "bolt mags", {"ammo"}, 0
    return "mag", "mags", {"ammo"}, 0


def slots(name):
    p, s, m, takes = GEAR[name]
    if name == "Heavy harness":
        return [{"size": "H", "takes": "heavy", "item": None}] + [{"size": "M", "takes": "feed", "item": None} for _ in range(m)]
    if name == "Shield strap":
        return [{"size": "X", "takes": "shield", "item": None}]
    return [{"size": z, "takes": takes, "item": None} for z, k in (("P", p), ("S", s), ("M", m)) for _ in range(k)]


def fits(it, slot):
    """Could this place hold this thing (if it were empty)? Its size, and what the place takes."""
    if slot["size"] == "X" or it["size"] == "X":
        return slot["size"] == "X" and "shield" in it["tags"]
    if it["size"] == "H":
        return slot["size"] == "H"
    if slot["size"] == "H":
        return False
    if slot["takes"] and slot["takes"] not in it["tags"]:
        return False
    return RANK[it["size"]] <= RANK[slot["size"]]  # a slot takes one smaller thing instead (DM default, day 52)


PACKS_P = [("Backpack", "P"), ("Big backpack", "P")]
LATE_P = PACKS_P  # a sling or primary holster holds only a primary (a gun, a heavy blade, bulky kit)
HAND = [("in hand", "P")]  # any one weapon; the hand goes last, to whatever weapon has no other place
MINIS = [(c, "M") for c in ("Pin strap", "Stimm cuff", "Tear-off med pouch", "Heater pouch", "Lining pocket", "Sealed pouch", "pockets", "Pouch", "Arm pouch", "Forearm band", "Fanny pouch", "Thigh belt", "Calf wrap", "Helmet band", "Sling pouch", "Belt", "Rig", "Armour rig", "Shoulder rig", "Bandolier", "Satchel", "Backpack", "Big backpack")] + \
        [(c, "S") for c in ("Belt", "Rig", "Armour rig", "Shoulder rig")] + LATE_P


def order(it):
    """Where this thing may go, first choice first: its own places first (a weapon's sling, holster, frog or scabbard;
    a grenade's harness), then the general ones, and for a weapon the hand last."""
    z, tg = it["size"], it["tags"]
    if z == "H":
        return [("Heavy harness", "H")]
    if z == "X":
        return [("Shield strap", "X")]
    if z == "P" and "weapon" in tg:
        return ([("Back scabbard", "P")] if "blade" in tg else []) + [("Sling", "P"), ("Primary holster", "P")] + PACKS_P + HAND
    if z == "P":
        return ([("Barricade straps", "P")] if "barricade" in tg else []) + PACKS_P + [("Primary holster", "P"), ("Sling", "P")]
    if z == "S" and "gun" in tg:
        return [("Holster", "S"), ("Small-of-back holster", "S"), ("Shoulder rig", "S"), ("Belt", "S"), ("Rig", "S"), ("Armour rig", "S")] + LATE_P + HAND
    if z == "S" and "blade" in tg:
        return [("Trigger scabbard", "S"), ("Charging scabbard", "S"), ("Blade frog / sheath", "S"), ("Belt", "S"), ("Rig", "S"), ("Armour rig", "S"), ("Shoulder rig", "S"),
                ("Back scabbard", "P"), ("Holster", "S")] + LATE_P + HAND
    if z == "S" and "weapon" in tg:
        return [("Belt", "S"), ("Rig", "S"), ("Armour rig", "S"), ("Shoulder rig", "S"), ("Holster", "S")] + LATE_P + HAND
    if z == "S":
        return ([("Slate cuff", "S")] if "slate" in tg else []) + [("Belt", "S"), ("Rig", "S"), ("Armour rig", "S"), ("Shoulder rig", "S")] + LATE_P
    first = ([("Heavy harness", "M")] if "feed" in tg else []) + ([("Grenade harness", "M")] if "grenade" in tg else []) + \
            ([("Shell belt", "M")] if "loose" in tg else [])
    return first + MINIS


def places(it, carriers):
    """Every place this thing may go, first choice first (full or not)."""
    return [s for cname, size in order(it) for c in carriers if c["name"] == cname
            for s in c["slots"] if s["size"] == size and fits(it, s)]


def place(it, carriers, tried):
    """Give this thing a free place if there is one; if not, move something already placed to another place it fits,
    to make room (a small search, one move leading to the next). Whatever was placed stays placed; if there's no room,
    nothing moves."""
    opts = places(it, carriers)
    free = next((s for s in opts if s["item"] is None), None)
    if free:
        free["item"] = it
        return True
    for s in opts:
        if id(s) in tried or s["item"]["size"] == "H":  # a heavy outside its harness holds two places: it stays put
            continue
        tried.add(id(s))
        if place(s["item"], carriers, tried):  # the one there moves on...
            s["item"] = it                     # ...and this takes its place
            return True
    return False


def two_places(it, carriers):
    """A heavy with no harness free: two free primary places (a big backpack's, or in hand and one more)."""
    for c in carriers:
        free = [s for s in c["slots"] if s["size"] == "P" and s["item"] is None and s["takes"] is None]
        if c["name"] == "Big backpack" and len(free) >= 2:
            free[0]["item"] = free[1]["item"] = it
            return True
    hand = carriers[0]["slots"][0]
    other = next((s for c in carriers[2:] for s in c["slots"] if s["size"] == "P" and s["item"] is None
                  and s["takes"] is None), None)
    if hand["item"] is None and other:
        hand["item"] = other["item"] = it
        return True
    return False


def fit(items, pieces, main=None):
    """Put everything somewhere, in the roll order, dropping as little as it can. Returns (carriers, dropped).
    Each thing takes its own place first and the hand last, and moves what's already placed if that makes room (the
    shotgun goes on the sling so the hand can take the baton). Nothing placed is dropped for a later thing, so the roll
    order still decides what loses out. Last, the main weapon goes in hand if what's there can go somewhere else, and
    everything settles into the places it likes best that are still free."""
    carriers = [{"name": "in hand", "slots": [{"size": "P", "takes": "weapon", "item": None}]},
                {"name": "pockets", "slots": [{"size": "M", "takes": None, "item": None} for _ in range(2)]}] + \
               [{"name": p, "slots": slots(p)} for p in pieces]
    dropped = []
    for it in items:  # the roll order
        if not place(it, carriers, set()) and not (it["size"] == "H" and two_places(it, carriers)):
            dropped.append(it)
    hand = carriers[0]["slots"][0]
    spot = next((s for c in carriers[1:] for s in c["slots"] if s["item"] is main), None) if main else None
    if spot:
        held = hand["item"]
        hand["item"], spot["item"] = main, None
        if held is not None and not place(held, carriers, {id(hand)}):
            hand["item"], spot["item"] = held, main  # it has nowhere else to go: it stays in hand
    tidy(carriers)
    for it in [d for d in dropped if d["size"] == "S"]:  # an empty fanny pouch takes one sidearm-size thing instead of its 2 minis
        pouch = next((c for c in carriers if c["name"] == "Fanny pouch" and all(s["item"] is None for s in c["slots"])), None)
        if pouch:
            for s in pouch["slots"]:
                s["item"] = it
            dropped = [d for d in dropped if d is not it]
    return carriers, dropped


def tidy(carriers):
    """Anything with a free place it likes better moves there (the hand stays as it is; nothing is added or dropped)."""
    moved = True
    while moved:
        moved = False
        for c in carriers[1:]:
            for s in c["slots"]:
                it = s["item"]
                if it is None or it["size"] == "H":
                    continue
                best = next((o for o in places(it, carriers) if o is s or o["item"] is None), s)
                if best is not s:
                    best["item"], s["item"], moved = it, None, True


def group(items):
    """'3 las packs', '90 shells', 'Autopistol x2'."""
    out, seen = [], []
    for it in items:
        if not any(it is s for s in seen):  # a heavy in hand and on the sling is one gun
            seen.append(it)
    keys = []
    for it in seen:
        k = (it["label"], it["shells"])
        if k not in keys:
            keys.append(k)
    for label, shells in keys:
        same = [i for i in seen if (i["label"], i["shells"]) == (label, shells)]
        n = len(same)
        if shells:
            out.append(f"{shells * n} shells")
        elif n == 1:
            out.append(label)
        elif same[0]["plural"]:
            out.append(f"{n} {same[0]['plural']}")
        else:
            out.append(f"{label} x{n}")
    return ", ".join(out)


def cult_food_note(league=None, who=""):
    """Day 54: a cultist's food is untested; the band for the DM's hidden taint d6 by how deep he is."""
    if league != "cultist":
        return ""
    band = "a BELIEVER: tainted on 1-4" if BELIEVER.search(who.lower()) else "rank and file: tainted on 1-3"
    return (f" | CULT FOOD, UNTESTED: the DM rolls the taint d6 HIDDEN at looting ({band}; "
            f"if he's really a dupe, not a believer: a 1 only; the DM's call)")


def roll(kit, gear, level, two_man=False, league=None, who="", armoured=True):
    """The carry lines for one person. kit: his weapon text; gear: his extra, found, epic and other carried things.
    armoured: False if he wears none (an armour rig is then an ordinary rig)."""
    weapons, kit_items, named = parse([kit] + [g for g in gear if g])
    # carry gear: how many, which
    d4 = random.randint(1, 4)
    mod = -1 if level == "poor" else 1 if level in ("rich", "wealthy") else 0
    n = max(0, d4 + mod)
    pieces, rolls = list(named), []
    for _ in range(n):
        for _ in range(20):
            d = random.randint(1, 20)
            p = next(name for top, name in TABLE if d <= top)
            if p == "Pouch":
                k = random.randint(1, 6)
                p = POUCH_KIND[k]
                d = f"{d}, pouch d6 {k}"
                if k == 1 and level != "poor" and league != "ork":
                    k = random.randint(1, 8)
                    p = ODD_POUCH[k]
                    d += f", d8 {k}"
                elif k == 4:
                    k = random.randint(1, 4)
                    p = SMALL_KIND[k]
                    d += f", d4 {k}"
            if p == "Blade frog / sheath" and level != "poor" and league != "ork" and not {"Trigger scabbard", "Charging scabbard"} & set(pieces):
                hip = [w["label"].lower() for w, t, k in weapons if w["size"] == "S" and "blade" in w["tags"]]  # a one-handed blade (day 60)
                rare = "Charging scabbard" if any(re.search(r"power (sword|knife|blade)", x) for x in hip) else \
                    "Trigger scabbard" if any(re.search(r"(?<!chain)sword|sabre|cutlass|falchion|scimitar|gladius|katana|wakizashi|ninjato", x) for x in hip) else None
                if rare:
                    k = random.randint(1, 6)
                    d = f"{d}, scabbard d6 {k}"
                    p = rare if k == 6 else p
            if p == "Armour rig" and not armoured:
                p = "Rig"  # nothing to wear it over
            if (p in ONE_EACH and p in pieces) or (p in PACKS and PACKS & set(pieces)) or (p in CHEST and CHEST & set(pieces)) \
                    or (p in TWO_EACH and pieces.count(p) >= 2):
                rolls.append(f"d20 {d} {p} (has one: again)")
                continue
            rolls.append(f"d20 {d} {p}")
            pieces.append(p)
            break
    bags = [p for p in pieces[len(named):] if p in BAG_LOOT]  # bags he rolled, not a bag his kit fills
    guns = [(w, t, k) for w, t, k in weapons if "gun" in w["tags"]]
    auto = []
    if any("heavy" in w["tags"] for w, t, k in guns):
        auto.append("Heavy harness")
    auto += ["Shield strap"] * sum(k for w, t, k in weapons if "shield" in w["tags"])
    pieces += auto
    sign = f" {'-' if mod < 0 else '+'} 1 {level}" if mod else ""
    head = f"   ++ CARRY (d4 {d4}{sign} = {n}): " + ("; ".join(rolls) if rolls else "base carry only (1 primary in hand, 2 minis in pockets)")
    if auto:
        head += " | automatic: " + ", ".join(auto)
    if named:
        head += " | named in the kit: " + ", ".join(named)
    # ammo: d4 spares a gun
    ammo, notes = [], []
    for w, t, k in guns if league != "ork" else []:  # orks never reload (the player, day 55: the Waaagh!)
        a = ammo_for(w, t)
        for i in range(k):
            name = w["label"] + (f" #{i + 1}" if k > 1 else "")
            if not a:
                notes.append(f"{name}: none (its arrows are in the kit)")
                continue
            s, pl, tags, shells = a
            if t in ("lp", "lr", "smg") and s.endswith((" pack", " cell")) and s != "plasma cell":  # a las gun: what it eats with what it rolled (day 60)
                s = attachments.EATS.get(name, s)
                if s in (None, "backpack cell"):
                    notes.append(f"{name}: none (it runs off the cell on his back)")
                    continue
                pl = s + "s"
            r = random.randint(1, 4)
            got = [item("M", s, *tags, plural=pl, shells=shells) for _ in range(r)]
            ammo += got
            notes.append(f"{name} d4 {r} = {group(got)}")
    ammo_line = "   ++ AMMO (d4 spares a gun, each a mini; shells 30 to a mini): " + ("; ".join(notes) if notes else "none: orks never reload (the Waaagh!)" if league == "ork" and guns else "no guns")
    # the random item: the type only; the DM picks the item
    d10 = random.randint(1, 12)  # a d12 from day 54: 11-12 are food
    item_line = (f"   ++ RANDOM ITEM (d12 {d10}): {(ORK_ITEM if league == 'ork' else RANDOM_ITEM)[d10]}; the DM picks the item to fit the person (usually logical, "
                 f"sometimes odd on purpose); 1 mini in the fit, none if it's tiny (DM's call)")
    extra_item = item("M", "random item", "kit", "random")
    # the bag (the player, day 56): a bag he rolled holds bonus random items, types only, the same d12
    bag_line, bonus = None, []
    if bags:
        dice = [random.randint(1, 12) for _ in range(sum(BAG_LOOT[b] for b in bags))]
        bonus = [item("M", "bag item", "kit", "random", plural="bag items") for _ in dice]
        types = ORK_ITEM if league == "ork" else RANDOM_ITEM
        bag_line = ("   ++ IN THE BAG (" + ", ".join(f"{b} +{BAG_LOOT[b]}" for b in bags) + "): " + "; ".join(f"d12 {d} {types[d]}" for d in dice) +
                    "; the DM picks each item" + (cult_food_note(league, who) if max(dice) >= 11 else ""))
    # fit: weapons biggest first (kit order within a size), then the gear, then the ammo, then the random item (the roll order)
    feed_heavy = any("heavy" in w["tags"] for w, t, k in guns)
    for it in kit_items:
        if feed_heavy and "ammo" in it["tags"]:
            it["tags"].add("feed")
    wl = [dict(w, tags=set(w["tags"])) for w, t, k in weapons for _ in range(k)]
    main = next((w for w in wl if w["size"] == "P"), None) or next((w for w in wl if w["size"] == "S"), None)  # in hand
    rest = [w for w in wl if w is not main]
    things = [w for w in rest if w["size"] == "H"] + [w for w in rest if w["size"] == "X"] + ([main] if main else []) + \
             [w for w in rest if w["size"] == "P"] + [w for w in rest if w["size"] == "S" and "gun" in w["tags"]] + \
             [w for w in rest if w["size"] == "S" and "gun" not in w["tags"]] + \
             [i for z in ("P", "S", "M") for i in kit_items if i["size"] == z] + ammo + [extra_item] + bonus
    carriers, dropped = fit(things, pieces, main)
    where = []
    for c in carriers:
        got = [s["item"] for s in c["slots"] if s["item"] is not None]
        if got:
            where.append(f"{c['name']}: {group(got)}")
    loader = [d for d in dropped if two_man and "feed" in d["tags"]]
    dropped = [d for d in dropped if not any(d is x for x in loader)]
    if league == "ork":  # an ork always keeps his blade (the player, day 55): no slot for it, it goes through his belt
        blades = [d for d in dropped if any(d is w for w in wl) and not d["tags"] & {"gun", "shield"}]
        dropped = [d for d in dropped if not any(d is b for b in blades)]
        if blades:
            where.append(f"shoved through his belt: {group(blades)}")
    fit_line = "   ++ FIT: " + " · ".join(where)
    if any(p == "Shield strap" for p in pieces) and PACKS & set(pieces):
        fit_line += " (the shield on the arm: slung on the back it blocks the pack)"
    if loader:
        fit_line += f" | THE LOADER CARRIES: {group(loader)}"
    fit_line += f" | DROPPED (doesn't fit): {group(dropped)}" if dropped else " | everything fits"
    if any(d is extra_item for d in dropped):
        fit_line += " (the random item stays if it's tiny)"
    if d10 >= 11:
        item_line += cult_food_note(league, who)
    return [head, ammo_line, item_line] + ([bag_line] if bag_line else []) + [fit_line]


if __name__ == "__main__":
    import sys
    lvl = sys.argv[2] if len(sys.argv) > 2 else "steady"
    for line in roll(sys.argv[1] if len(sys.argv) > 1 else "Lasgun | Combat knife", sys.argv[3:], lvl):
        print(line)
