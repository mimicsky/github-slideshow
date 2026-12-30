"""The rollable attachment list (set by the player, Ash on Ostrava day 47).

Every traditional attachment (kit.md, las.md, plasma.md), melee part, special ammo load (stub.md, heavy.md) and
every custom build part (catalogue/attachments.md, Custom builds) that can be on an enemy's weapon, with its slot,
the weapons it fits, and its rarity. roll_enemy.py calls describe() for every weapon an enemy carries (guns and
melee, day 47). The rules for the roll:
  - each weapon rolls a d100: poor 20%, steady 25%, good 30%, rich 40%, wealthy 50%; special teams +10%
  - a hit picks an attachment (rarity by the faction's wealth, as loot) that fits the gun and a free slot,
    then rolls again at the same chance; a miss, or nothing left that fits, stops it
  - what the gun already has (a scope, a drum, a silencer, a bayonet) fills its slot: the roll only adds
  - Poor factions never get rares
  - custom parts roll like the rest: an enemy's custom part is his own smith's version
  - special ammo is one more slot ('load'): uncommon, armour-piercing loads rare (the player, day 47)
  - 43 more regular parts (the player approved them all, day 52; catalogue/attachments.md, New parts (day 52)): the
    rail-clad handguard opens a second laser slot (OPENS); the taped knife never goes on with a bayonet (BLOCKS)
  - 3 custom parts, the player's design (day 52; Custom builds, The player's designs): the scan-lock targeter takes the optic
    and laser slots both (BLOCKS, NEEDS_BOTH); the hot-shot supercharger never shares a gun with the Mechanicus pack
    (EXCLUDES); the auto-sensor rides the side rail (siderail, the heartbeat scanner's slot)
Icon weapons and finishes (the player, Ash on Ostrava day 52; DND_CODEX Part 8, Gear rules, Icon weapons and Finish):
  - an ICON (a person's main weapon, on a d100 of 2%, rich 3%, wealthy 4%, special teams +2%) gets 4 to 7
    parts (d4 + 3; the player, day 56; it was every slot), from the gun's main slots first (MAIN_SLOTS), each picked by the
    rules above (fits, rarity by wealth, poor never rare); no d100s. Short of main slots, the small ones make up the number;
    what's built in comes on top
  - a FINISH is a free extra slot on any gun or blade that never uses an attachment slot: story only, no stats.
    25% a weapon (an Icon always has one); a d10 gives the type and a hint, the DM picks the details
Print the list for the sheet: python3 attachments.py md
"""
import functools, random, re

CHANCE = {"poor": 20, "steady": 25, "good": 30, "rich": 40, "wealthy": 50}
ICON_CHANCE = {"poor": 2, "steady": 2, "good": 2, "rich": 3, "wealthy": 4}  # d100 on the main weapon; special teams +2
FINISH_CHANCE = 25  # d100 a gun or blade; an Icon always has one
# The finish d10 (the player, day 52): the roller prints the type and the hint only; the DM picks the details.
FINISHES = {1: ("PAINT JOB", "camo from home, unit colours"), 2: ("PERSONAL MARK", "a star, initials, a symbol"),
            3: ("DECORATED", "gilded, engraved, inlaid: high-born, or stolen, killed or betrayed for?"),
            4: ("KILL TALLY", "notches, scratches"), 5: ("A NAME", "engraved or scratched: the gun's, or someone's"),
            6: ("CHARM", "a trinket, token or feather tied on"), 7: ("WORN", "battered, taped, held together with love"),
            8: ("PRAYER", "a scrawled litany or a seal of his own"), 9: ("TROPHY", "something taken from an enemy, worked in"),
            10: ("MISMATCHED", "parts from other guns, a different stock or barrel")}

# bw bow (day 47: only arrows roll; see catalogue/bows.md).
# Gun types: lp las pistol, lr las rifle/carbine, sp stub pistol, smg, sr stub rifle/autogun, sg shotgun,
# bp bolt pistol, br boltgun, pp plasma pistol, pg plasma gun, np needle pistol, nr needle rifle,
# hf hand flamer, fl flamer, hs heavy belt stubber, hv other heavy weapon, gl grenade launcher, mo mortar, mg meltagun.
PIST = {"lp", "sp", "bp", "pp", "np"}
RIFLE = {"lr", "sr", "br", "pg", "nr"}
SIGHT = PIST | RIFLE | {"smg", "sg", "mg"}
RECOIL = {"sp", "smg", "sr", "sg", "bp", "br", "hs"}
HAND = SIGHT  # guns a hand holds and a grip sleeve fits
# Melee (day 47): ch chain, pw power, bl edged blade, bt blunt, sh shield.
MELEE = {"ch", "pw", "bl", "bt", "st"}  # st: psyker staffs and staves (day 48)
NOGLOVE = r"^(?!.*(glove|fist|knuckle|claws|power claw)).*"  # worn weapons take no grip, strap, pommel or length parts (day 48 audit)
STUBCAL = r"(?<!auto-)revolver|stub pistol|stub automatic|hand cannon|lever|hunting stub|stub rifle|boarding pistol"
AUTOCAL = r"autogun|autopistol|autorifle|auto-revolver|hammerfall|submachine|rattler|machine pistol|chain-fed|solid stag|burst pistol"
NAMES = {"lp": "las pistols", "lr": "las rifles", "sp": "stub pistols", "smg": "SMGs", "sr": "autoguns and stub rifles",
         "sg": "shotguns", "bp": "bolt pistols", "br": "boltguns", "pp": "plasma pistols", "pg": "plasma guns",
         "np": "needle pistols", "nr": "needle rifles", "hf": "hand flamers", "fl": "flamers", "hs": "heavy belt stubbers",
         "hv": "heavy weapons", "gl": "grenade launchers", "mo": "mortars", "mg": "meltaguns",
         "bw": "bows", "ch": "chain weapons", "pw": "power weapons", "bl": "blades", "bt": "blunt weapons", "sh": "shields", "st": "psyker staffs", "pl": "spears"}

K = "kit.md#"
MORE = K + "more-attachments-player-picks-ash-on-ostrava-session-10"
C = "attachments.md#"  # custom builds, same folder
# (key, name, rarity, slot, fits, keyword the gun's name must have or None, needs key or None, custom, rule, link)
A = [
 # --- traditional ---
 ("reflex", "Reflex sight", "U", "optic", SIGHT, None, None, 0, "+2 aimed inside ~30 m; -1 past ~30 m", K + "pistol-reflex-sight"),
 ("holo", "Holo sight", "U", "optic", SIGHT, None, None, 0, "+1 aimed inside ~50 m; -1 hip shots", K + "holo-sight"),
 ("tele", "10x scope", "U", "optic", RIFLE | {"hs"}, None, None, 0, "+2 long shots, +1 more past ~150 m; -1 hip/snap and inside ~15 m", MORE),
 ("lowlight", "Low-light optic", "U", "optic", SIGHT, None, None, 0, "no darkness penalty through it; a flash blinds him a beat", MORE),
 ("rangef", "Range-finder sight", "R", "mount", RIFLE, None, None, 0, "+1 past ~30 m; a box on the side rail: stacks with the optic on top", K + "range-finder-sight"),
 ("offset", "Offset backup sight", "U", "mount", RIFLE, None, "scope", 0, "cancels the scope's close penalty; -1 quick-draw", MORE),
 ("laser", "Laser sight", "U", "laser", SIGHT, None, None, 0, "+1 hip inside ~20 m, or +1 after a swap inside ~30 m (not both); the beam shows", K + "laser-sight-under-mount-lumen-or-both"),
 ("tapedlight", "Taped flashlight", "C", "tape", SIGHT | {"hs", "hf", "fl"}, None, None, 0, "a lumen on any gun, slot or not; the beat's move to flick on or off; can't blind", K + "taped-flashlight"),
 ("floodbeam", "Floodbeam lumen", "U", "laser", SIGHT | {"hs", "fl"}, None, None, 0, "no darkness penalty to ~50 m; in a face inside ~15 m: -3 on their next roll; strobe: -1 on shots in the beam inside ~10 m; seen from ~200 m", K + "floodbeam-lumen"),
 ("lumen", "Under-mount lumen", "C", "laser", SIGHT | {"hs", "fl"}, None, None, 0, "no darkness penalty in the beam; he's lit up too; in a face inside ~5 m in the dark: -2 on their next roll", K + "laser-sight-under-mount-lumen-or-both"),
 ("combo", "Laser and lumen combo", "U", "laser", SIGHT, None, None, 0, "both, switched on alone or together; the lumen can blind (in a face inside ~5 m in the dark: -2 on their next roll)", K + "laser-sight-under-mount-lumen-or-both"),
 ("match", "Match trigger", "U", "trigger", PIST | RIFLE | {"smg", "sg"}, None, None, 0, "+1 aimed; -1 hip/snap", MORE),
 ("hair", "Hair trigger", "U", "trigger", PIST | RIFLE | {"smg", "sg"}, None, None, 0, "+1 on the first shot of every string; drop-prone", MORE),
 ("pin", "Pressure-pin safety", "U", "pin", PIST | RIFLE | {"smg", "sg"}, None, "hair", 0, "the hair trigger isn't drop-prone while pinned", K + "pressure-pin-safety-hair-triggers"),
 ("limiter", "Burst limiter", "C", "limiter", {"smg", "sr", "br", "hs"}, None, None, 0, "recoil -1; strings capped at 3", MORE),
 ("ergofg", "Ergo foregrip", "C", "under", RIFLE | {"smg", "sg"}, None, None, 0, "+1 on the first shot", K + "foregrips-under-barrel-slot"),
 ("rakedfg", "Raked foregrip", "U", "under", RIFLE | {"smg", "sg"}, None, None, 0, "recoil -1; -1 on quick-draws", C + "regular-parts-priced-and-ruled-day-56"),
 ("heavyfg", "Heavy foregrip", "U", "under", RIFLE | {"smg", "sg"}, None, None, 0, "+2 aimed; a chain miss costs -2; Handling -1", K + "foregrips-under-barrel-slot"),
 ("lumengrip", "Lumen foregrip", "U", "under", RIFLE | {"smg", "sg"}, None, None, 0, "+1 on the first shot; a lumen (no darkness penalty in the beam, can blind); the switch is free", K + "foregrips-under-barrel-slot"),
 ("handstop", "Handstop foregrip", "U", "under", RIFLE | {"smg", "sg"}, None, None, 0, "+2 on the first shot; Handling +1; -1 aimed", K + "foregrips-under-barrel-slot"),
 ("bipod", "Bipod", "C", "under", RIFLE | {"hs"}, None, None, 0, "+2 aimed braced or prone; a beat to set up", MORE),
 ("ugl", "Underslung grenade launcher", "R", "under", {"lr", "sr", "br"}, None, None, 0, "one grenade shot without swapping; -1 aimed; a beat to reload", MORE),
 ("masterkey", "Underslung shotgun (masterkey)", "U", "under", {"lr", "sr", "br"}, None, None, 0, "one or two shotgun blasts; -1 aimed", MORE),
 ("bayonet", "Bayonet (fixed)", "C", "bayonet", {"lr", "sr"}, None, None, 0, "a spear thrust in melee: chains 2, +1 to strike first; Bayonet Charge", K + "bayonet"),
 ("chainbay", "Underslung chain-bayonet", "R", "bayonet", {"lr", "sr"}, None, None, 0, "fights as a chainsword (-1 block/parry); -1 hip snap shots; Bayonet Charge", K + "underslung-chain-bayonet"),
 ("tacstock", "Tac rifle stock", "U", "stock", {"lr", "sr", "br", "sg"}, None, None, 0, "+1 first shot, +1 aimed; Handling -2", K + "rifle-stocks-autogun-lasgun-stub-rifle"),
 ("lightstock", "Light rifle stock", "C", "stock", {"lr", "sr", "br", "sg"}, None, None, 0, "Handling +2; -1 aimed", K + "rifle-stocks-autogun-lasgun-stub-rifle"),
 ("foldstock", "Folding stock", "C", "stock", {"lr", "sr", "smg", "sg"}, None, None, 0, "+1 quick-draw; -1 aimed", MORE),
 ("silencer", "Standard silencer", "U", "muzzle", {"sp", "smg", "sr"}, None, None, 0, "quieter; recoil -1; -1 quick-draw; Dirty after ~20 shots", K + "muzzles"),
 ("suppressor", "Heavy suppressor", "U", "muzzle", {"sp", "smg", "sr"}, None, None, 0, "near-silent; recoil -2; -1 quick-draw; Handling -1; Dirty after ~20 shots", K + "muzzles"),
 ("comp", "Compensator", "U", "muzzle", RECOIL | {"bp", "br"}, None, None, 0, "recoil -2; +1 more after each hit; -1 aimed", K + "muzzles"),
 ("brake", "Muzzle brake", "U", "muzzle", RECOIL, None, None, 0, "a chain miss costs no -1; the flash places him after his first string", K + "muzzles"),
 ("flashhider", "Flash hider", "C", "muzzle", RECOIL, None, None, 0, "his shots don't give him away in the dark", MORE),
 ("extmag", "Extended magazine", "U", "mag", {"sp", "smg", "sr"}, None, None, 0, "+50% rounds (autogun and stub only; audit A5)", K + "extended-magazine-kits"),
 ("extlas", "Extended las pack", "U", "mag", {"lp", "lr"}, r"^(?!.*(hellgun|hellpistol|hell revolver|hell shotgun|hot-shot|volley gun)).*", None, 0, "60 shots, not 45", "las.md#extended-las-pack"),
 ("exths", "Extended hot-shot pack", "U", "mag", {"lp", "lr"}, r"hellgun|hellpistol|hell revolver|hell shotgun|hot-shot|volley gun", None, 0, "40 shots, not 30", "las.md#extended-hot-shot-pack"),
 ("drum", "Pistol drum", "U", "mag", {"sp", "smg", "lp"}, None, None, 0, "twice the shots; no quick-draw holster, -1 quick-draw", K + "pistol-drums"),
 ("tunedcell", "Tuned plasma cell", "R", "mag", {"pp", "pg"}, None, None, 0, "12 shots, not 8", "plasma.md#tuned-plasma-cell"),
 ("weighted", "Weighted grip", "C", "grip", {"sp", "smg", "sr", "sg", "bp", "br"}, None, None, 0, "recoil -1; -1 quick-draw", MORE),
 ("sleeve", "Ergo grip sleeve", "C", "sleeve", HAND, None, None, 0, "never slips from his hand; disarms against him -2", K + "ergo-grip-sleeve"),
 ("cbarrel", "Custom barrel", "U", "barrel", {"sp", "smg"}, None, None, 0, "+1 on aimed shots", K + "custom-barrel-stub-pistols-and-smgs-barrel-slot"),
 ("shockcoil", "Shock-coil kit", "R", "coil", HAND | {"hs", "hv"} | MELEE, None, None, 0, "after a hit, +1 on his next roll against that target (6 charges a fight)", K + "shock-coil-kit"),
 ("autocrystal", "Las auto-fire crystal", "R", "action", {"lr"}, r"^(?!.*(hot-shot|hellgun)).*(lasgun|lascarbine)", None, 0, "strings up to 12; no hit bonuses in the string, misses still -1; strings of 8+ build 1 heat, vent at 3", K + "las-auto-fire-crystal"),
 ("sweep", "Sweep emitter", "U", "muzzle", {"hv", "lr"}, r"multi-laser|multilaser|las-box|las-lmg|kasr rain", None, 0, "one string across up to 3 standing abreast; the swap's -1 once per extra target", K + "sweep-emitter"),
 ("repeater", "Repeater crystal", "R", "action", {"lp", "lr"}, None, None, 0, "strings up to 7; no chain bonuses in the string, misses still -1", K + "repeater-crystal"),
 # day 52 (the player approved all 43 parts from catalogue/attachments-draft.md): regular parts, full entries with
 # their flavour in catalogue/attachments.md, New parts (day 52). Guns and sidearms (pistol parts: glow-bead sights,
 # pistol shoulder-stock, knuckle-bow grip, racking hook) here; the melee parts with the melee below.
 ("emberglass", "Ember-glass sight", "R", "optic", SIGHT, None, None, 0, "sees heat: no darkness or smoke penalty on warm targets; blind to cold ones (servitors, the walking dead, machines); any fire in view (a flamer's gout, a burning body, a melta shot) whites it out: -1 through it that beat", "attachments.md#new-parts-the-player-day-52"),
 ("deflring", "Deflection-ring sight", "U", "optic", RIFLE | {"smg", "sg", "hs"}, None, None, 0, "aimed shots count a moving target one band slower (running +2 as +1, walking +1 as nothing, abnormally fast +3 as +2); -1 aimed past ~60 m", "attachments.md#new-parts-the-player-day-52"),
 ("servolens", "Servo-lens sight", "R", "optic", RIFLE | {"hs"}, None, None, 0, "+1 aimed at any range, +1 more past ~60 m; no close-range penalty; -1 quick-draw; on a natural 1 it sulks: no bonus until someone spends a beat on the litany of focus", "attachments.md#new-parts-the-player-day-52"),
 ("glowbead", "Glow-bead sights", "C", "optic", PIST, None, None, 0, "+1 aimed inside ~15 m in the dark or in smoke (he sees his sights; the darkness penalty on the target still applies); nothing in daylight", "attachments.md#new-parts-the-player-day-52"),
 ("periscope", "Corner-glass periscope", "U", "mount", RIFLE, None, None, 0, "from full cover (a corner, a parapet) he shoots without peeking out, so there's no window for their 2 shots; but every shot -3 and no hit bonuses in the string; folding the mirror out is the short move", "attachments.md#new-parts-the-player-day-52"),
 ("cheekweld", "Leather cheek-weld", "C", "cheek", {"lr", "sr", "br", "sg"}, None, None, 0, "+1 on aimed shots after the first in a string, at the same target; -1 on swap shots (his face is glued to the stock)", "attachments.md#new-parts-the-player-day-52"),
 ("pencilbeam", "Pencil-beam lumen", "C", "laser", SIGHT | {"hs", "fl"}, None, None, 0, "no darkness penalty on the one target in the beam, out to ~30 m; he isn't lit up (only someone in the beam's line sees it); can't blind; no help on swap shots", "attachments.md#new-parts-the-player-day-52"),
 ("sear", "Pull-and-release sear", "R", "trigger", {"lp", "lr", "sp", "sr", "np", "nr"}, r"^(?!.*(revolver|hammerfall|pump|lever|bolt-action|break-action|light machine gun|las-lmg|las-box|auto laspistol)).*", None, 0, "fires on the pull and again on the release: +1 shot on every string; +1 recoil; Dirty after ~20 shots, not ~30; doesn't stack with Trigger Finger's extra shots", "attachments.md#new-parts-the-player-day-52"),
 ("gripsafety", "Grip-safety lever", "U", "pin", PIST | RIFLE | {"smg", "sg"}, None, None, 0, "a lever in the back of the grip: the gun fires only while it's squeezed, so it's never drop-prone (hair trigger or not); -1 on the first shot after a quick-draw", "attachments.md#new-parts-the-player-day-52"),
 ("heatgov", "Heat governor", "U", "limiter", {"pp", "pg"}, None, None, 0, "strings capped at 2; heat builds 1 per 3 shots, not 1 per 2", "attachments.md#new-parts-the-player-day-52"),
 ("spout", "Underslung igniter spout", "R", "under", {"lr", "sr", "br"}, None, None, 0, "a hand flamer's gout (~6 m line, targets catch fire) as the beat's main thing, no swap; 2 gouts a canister, a beat to change it; -1 aimed", "attachments.md#new-parts-the-player-day-52"),
 ("hatchclaw", "Hatch-claw foregrip", "C", "under", RIFLE | {"smg", "sg"}, None, None, 0, "+2 on STR to force a hatch, door, crate or grate (the claw); no bonus to shots", "attachments.md#new-parts-the-player-day-52"),
 ("trenchspike", "Trench spike", "C", "bayonet", {"lr", "sr"}, None, None, 0, "a spear thrust in melee as the bayonet (chains 2; Bayonet Charge), but no +1 to strike first; a thrust that lands gets +2 AP", "attachments.md#new-parts-the-player-day-52"),
 ("spadestock", "Spade stock", "U", "stock", {"lr", "sr", "br", "sg"}, None, None, 0, "the butt unfolds into a spade: in loose ground (earth, rubble, ash) a beat of digging makes light cover where he lies, half cover after 3 beats; -1 aimed", "attachments.md#new-parts-the-player-day-52"),
 ("pistolstock", "Pistol shoulder-stock", "U", "stock", PIST, None, None, 0, "+1 aimed past ~15 m; Handling -1; clipping it on or off is the short move", "attachments.md#new-parts-the-player-day-52"),
 ("duckbill", "Duckbill spreader", "U", "muzzle", {"sg"}, r"^(?!.*(sawn-off|duckbill)).*", None, 0, "inside ~10 m a hit also clips one man within ~1 m of the target for 5 HP, where his armour doesn't shrug it; range halved", "attachments.md#new-parts-the-player-day-52"),
 ("dustcap", "Shot-through dust cap", "C", "muzzle", (SIGHT - {"pp", "pg", "mg"}) | {"hs"}, None, None, 0, "capped, the gun can't go Neglected from mud, grit, sand, vacuum or a gale; the first shot blows it off (no penalty); one cap a fight", "attachments.md#new-parts-the-player-day-52"),
 ("twinmags", "Clamped twin magazines", "C", "mag", {"sp", "smg", "sr"}, r"^(?!.*(revolver|hammerfall|hand cannon|lever|break-action|pipe|chain-fed|boarding pistol)).*", None, 0, "two loaded magazines clamped together: every second reload (flipping to the other) is only the short move, and he keeps the old magazine and its rounds; Handling -1", "attachments.md#new-parts-the-player-day-52"),
 ("crankpack", "Crank-dynamo las pack", "U", "mag", {"lp", "lr"}, r"^(?!.*(hellgun|hellpistol|hell revolver|hell shotgun|hot-shot|volley gun)).*", None, 0, "40 shots, not 45; cranked by hand, a dead pack is back to 10 shots in ~10 minutes, anywhere, no charging station", "attachments.md#new-parts-the-player-day-52"),
 ("bracecuff", "Brace-cuff grip", "U", "grip", {"lr", "sr", "br", "smg", "sg"}, None, None, 0, "a cuff locks the gun to his forearm: a long gun fired one-handed (Handling +4, Spin-cock) takes 1 less on every shot; -1 quick-draw", "attachments.md#new-parts-the-player-day-52"),
 ("knucklebow", "Knuckle-bow grip", "C", "grip", PIST, None, None, 0, "a punch with the gun hand hits as rivet knuckles, the pistol still in hand; -1 quick-draw (it snags)", "attachments.md#new-parts-the-player-day-52"),
 ("ashweave", "Ash-weave grip wrap", "U", "sleeve", {"pp", "pg"}, None, None, 0, "an overheat burns him for 5 HP, not a full one (the gun's still out of the fight)", "attachments.md#new-parts-the-player-day-52"),
 ("railclad", "Rail-clad handguard", "U", "handguard", {"lr", "sr", "br", "smg", "sg"}, None, None, 0, "a second laser-slot part fits on its side rail (a laser and a lumen, say); their bonuses stack (the player, day 52); Handling -1", "attachments.md#new-parts-the-player-day-52"),
 ("dartquiver", "Dart-quiver saddle", "U", "saddle", {"nr"}, None, None, 0, "holds 6 darts of a second load: switching the gun to them (or back) is the short move", "attachments.md#new-parts-the-player-day-52"),
 ("qcbarrel", "Quick-change barrel and spare", "U", "barrel", {"hs", "sr"}, r"heavy (belt )?stubber|light machine gun", None, 0, "once a fight, swapping in the cool spare (the beat's main thing) clears Dirty and any heat", "attachments.md#new-parts-the-player-day-52"),
 ("polishedpump", "Polished pump action", "C", "action", {"sg"}, r"pump", None, 0, "Slam jams only on a natural 3 or below, not 5 or below", "attachments.md#new-parts-the-player-day-52"),
 ("hydrobuffer", "Hydraulic recoil buffer", "U", "bolt", {"bp", "br"}, None, None, 0, "the STR it needs is 10 less (a boltgun 20, a bolt pistol 10); Handling -1", "attachments.md#new-parts-the-player-day-52"),
 ("rackhook", "Racking hook", "C", "slide", {"sp", "bp"}, r"^(?!.*revolver).*(autopistol|stub automatic|bolt pistol)", None, 0, "clearing a jam is half a beat, one-handed (clear and fire one shot the same beat), not the whole beat", "attachments.md#new-parts-the-player-day-52"),
 ("jetneedle", "Jet-needle igniter", "U", "igniter", {"hf", "fl"}, None, None, 0, "a tight jet: reaches half as far again, but catches only the first body in the line", "attachments.md#new-parts-the-player-day-52"),
 ("feedchute", "Feed chute and link guide", "U", "feeder", {"hs"}, None, None, 0, "with a loader beside him, the loader links on the next belt: the gunner's reload costs him no beat (it's the loader's main thing)", "attachments.md#new-parts-the-player-day-52"),
 ("coolant", "Coolant bulb", "U", "vent", {"pp", "pg"}, None, None, 0, "once a fight, a squeeze drops heat to 0 (the short move); refilled between fights", "attachments.md#new-parts-the-player-day-52"),
 ("stakes", "Aiming stakes and bubble level", "C", "arc", {"mo"}, None, None, 0, "the first round at a new spot is -1, not -2; resetting the stakes is a beat each time the mortar moves", "attachments.md#new-parts-the-player-day-52"),
 ("silkstring", "Hive-silk bowstring", "U", "string", {"bw"}, r"^(?!.*(crossbow|condemnor))", None, 0, "+1 arrow to every string; range -10 m", "attachments.md#new-parts-the-player-day-52"),
 ("tapedknife", "Taped knife", "C", "tape", {"lr", "sr", "br", "smg", "sg"}, None, None, 0, "a thrust in melee: chains 1, at -1; no Bayonet Charge; works loose on a natural 1 (half a beat to re-tape)", "attachments.md#new-parts-the-player-day-52"),
 # melee (day 47)
 ("tuning", "Power weapon tuning kit", "R", "field", {"pw"}, None, None, 0, "+1 to parry with it; its power cell lasts twice as long (60 power-mode swings)", K + "power-weapon-tuning-kit"),
 ("whetstone", "Diamantine whetstone", "U", "hone", {"bl"}, None, None, 0, "honed before the fight: +1 pierce on its next 2 hits (~10 uses)", K + "diamantine-whetstone"),
 ("spikes", "Spiked shield", "U", "spikes", {"sh"}, None, None, 0, "+3 on a shield-first charge, then +1 attacking with the shield", K + "spiked-shield-mod"),
 ("viewslot", "Shield viewing slot", "U", "slot", {"sh"}, None, None, 0, "sees and shoots a pistol through it without leaving cover; planted, slot fire -2", K + "shield-viewing-slot-mod"),
 ("extender", "Shield extender", "U", "extender", {"sh"}, None, None, 0, "bolt-on wings and a skirt: the shield gives one more level of cover (light to half, half to heavy, heavy to full from the front)", "kit.md#melee-attachments-day-48"),
 # melee, more (the player, day 48): regular and custom; full entries in kit.md, Melee attachments (day 48)
 ("leather", "Leather-wrap grip", "C", "mgrip", MELEE, NOGLOVE, None, 0, "never slips in wet or bloody hands; disarms against him -2", "kit.md#melee-attachments-day-48"),
 ("pstrap", "Wrist pommel strap", "C", "strap", {"bl", "bt", "pw"}, NOGLOVE, None, 0, "knocked from his hand, it's back in it next beat, free", "kit.md#melee-attachments-day-48"),
 ("basket", "Basket hilt", "U", "guard", {"bl", "pw", "bt"}, r"sword|sabre|cutlass|rapier|jian", None, 0, "+1 to parry", "kit.md#melee-attachments-day-48"),
 ("serrated", "Serrated edge", "U", "edge", {"bl"}, None, None, 0, "against no armour a hit does 10 more HP; anyone it downs is -2 on the survival d6 after the fight", "kit.md#melee-attachments-day-48"),
 ("flanged", "Flanged head", "U", "head", {"bt"}, None, None, 0, "on a solid hit, +2 AP", "kit.md#melee-attachments-day-48"),
 ("rim", "Sharpened rim", "U", "rim", {"sh"}, None, None, 0, "a shield bash counts as a blade hit", "kit.md#melee-attachments-day-48"),
 ("scrapspikes", "Scrap spikes", "C", "head", {"bt"}, None, None, 0, "dents and bites: a solid hit when he beats the number by 2+, not 3+", "kit.md#melee-attachments-day-48"),
 ("tristand", "Tri-stand", "U", "stand", {"sh"}, None, None, 0, "planting or lifting the shield is the beat's short move (plant and shoot, or lift and shoot; no other move); planted: full cover from the front, hands free: he shoots from it by peek and duck", "kit.md#melee-attachments-day-48"),
 ("widehilt", "Wide hilt", "C", "guard", {"bl", "pw", "bt"}, r"sword|sabre|cutlass|rapier|jian", None, 0, "+1 to parry; -1 on the first swing of a chain", "kit.md#melee-attachments-day-48"),
 ("spikepommel", "Spiked pommel", "U", "pommel", {"bl", "bt", "pw", "ch"}, r"^(?!.*(two-handed|great|eviscerator|shovel|glaive|sledge|headsman|glove|fist|knuckle)).*", None, 0, "one more swing at the end of every chain: a pommel strike; a hit does no damage, it only staggers (-1 on their next roll) and counts 2 toward wear-down", "kit.md#melee-attachments-day-48"),
 ("regulator", "Staff regulator", "R", "regulator", {"st"}, None, None, 0, "every charged power takes 1 more beat to charge, but no Perils roll while it's fitted", "kit.md#melee-attachments-day-48"),
 ("c_blazeenh", "Blaze force enhancer", "R", "enhancer", {"bl", "st"}, r"force (sword|greatsword|staff|stave|blade)|blaze force|scrap force|witch-knife|\bstaff\b|\bstave\b", None, 1, "imbued (a psyker's hands): a hit does 10 more HP (1.0); a raw 1-3 on an imbued swing and the warp flings it out of his hands (~d6 m; a beat to fetch)", "kit.md#melee-attachments-day-48"),
 ("longreach", "Longer grip or blade", "U", "length", {"bl", "bt", "pw", "ch"}, NOGLOVE, None, 0, "longer reach: moving mid-chain, up to 7 m a beat between swings, not 5", "kit.md#melee-attachments-day-48"),
 ("tsuka", "Tsuka grip", "R", "mgrip", {"bl", "pw", "bt"}, r"sword|sabre|cutlass|odachi|katana|jian", None, 0, "leverage, blade control, some shock absorption: +1 on swings, +1 to parry, +1 on his disarm attempts", "kit.md#melee-attachments-day-48"),
 # melee handling parts (the player, day 48): full entries in kit.md, Melee Handling and handling parts
 ("fuller", "Fullered blade", "U", "fuller", {"bl", "pw"}, r"^(?!.*(glove|fist|knuckle|shovel|cleaver)).*", None, 0, "Handling +1; -1 to parry", "kit.md#melee-handling-and-handling-parts-the-player-day-48"),
 ("skelhaft", "Skeletonized haft", "U", "haft", {"bl", "bt", "pw"}, r"axe|hammer|mace|maul|pick\b|morning star", None, 0, "Handling +2; a natural 1 on a swing or parry cracks it (Handling 0, -1 on swings till fixed)", "kit.md#melee-handling-and-handling-parts-the-player-day-48"),
 ("shorthaft", "Shortened haft", "C", "haft", {"bl", "bt", "pw", "ch"}, r"two-handed|great|eviscerator|glaive|sledge|headsman|thunder hammer|crusher|war hammer", None, 0, "Handling +2; Strength behind the blow needs STR 60+, not 50+", "kit.md#melee-handling-and-handling-parts-the-player-day-48"),
 ("cwpommel", "Counterweight pommel", "C", "pommel", {"bl", "ch", "pw"}, r"^(?!.*(glove|fist|knuckle|axe|shovel)).*(sword|sabre|cutlass|rapier|jian|knife|dagger|blade|machete|stiletto|odachi|katana|wakizashi)", None, 0, "Handling +1", "kit.md#melee-handling-and-handling-parts-the-player-day-48"),
 ("wtdhead", "Weighted head", "U", "head", {"bt"}, None, None, 0, "Handling -2; Strength behind the blow at STR 40+, not 50+", "kit.md#melee-handling-and-handling-parts-the-player-day-48"),
 ("lightbar", "Lightened chain bar", "U", "bar", {"ch"}, None, None, 0, "Handling +1; -1 on Saw Lock's STR contest", "kit.md#melee-handling-and-handling-parts-the-player-day-48"),
 # melee, day 52 (the player approved all 43): catalogue/attachments.md, New parts (day 52)
 ("fieldtrim", "Field-trim governor", "U", "field", {"pw"}, None, None, 0, "only swings that land draw on the cell (misses, blocks and parries are free); the field never fully blooms: no Field Burst", "attachments.md#new-parts-the-player-day-52"),
 ("shockboss", "Shock boss", "U", "spikes", {"sh"}, None, None, 0, "a shield bash that lands stuns: -2 on their next roll; 6 charges a fight", "attachments.md#new-parts-the-player-day-52"),
 ("sleevedhaft", "Plasteel-sleeved haft", "U", "haft", {"bl", "bt", "pw"}, r"axe|hammer|mace|maul|pick\b|glaive", None, 0, "a chain weapon can't Saw Lock it (the teeth skid off); Handling -1", "attachments.md#new-parts-the-player-day-52"),
 ("overbored", "Overbored motor", "U", "motor", {"ch"}, None, None, 0, "+2 on Saw Lock's STR contest; the scream carries: everyone within ~100 m knows where he is; Handling -1", "attachments.md#new-parts-the-player-day-52"),
 ("quillons", "Catching quillons", "U", "guard", {"bl", "pw"}, r"sword|sabre|cutlass|rapier|jian", None, 0, "a parry with it by 5 or more traps their weapon and twists it away (it lands ~2 m off); Handling -1", "attachments.md#new-parts-the-player-day-52"),
 ("monoedge", "Mono-ground edge", "R", "edge", {"bl"}, None, None, 0, "a hit gets +2 AP; a natural 1-2 on a parry with it chips the edge: no bonus until a smith regrinds it (a day)", "attachments.md#new-parts-the-player-day-52"),
 ("hookbeak", "Hooked beak", "U", "head", {"bt"}, r"hammer|mace|pick\b|morning star", None, 0, "the swing after any block (his or theirs) ignores the defender's shield bonus; Handling -1", "attachments.md#new-parts-the-player-day-52"),
 ("hollowpommel", "Hollow pommel", "C", "pommel", {"bl", "bt", "pw"}, r"^(?!.*(two-handed|great|eviscerator|shovel|glaive|sledge|headsman|glove|fist|knuckle|claws|power claw)).*", None, 0, "a screw-cap cache for a stimm, one dose or anything that size: +2 to keep it hidden in a search; a stimm from it needs no bag", "attachments.md#new-parts-the-player-day-52"),
 ("hexwire", "Hexagrammic wire-wrap", "R", "regulator", {"st"}, None, None, 0, "the staff's Perils trigger is one smaller (1-3 becomes 1-2); every quick power -1 (the wire chokes those too)", "attachments.md#new-parts-the-player-day-52"),
 # flamers and mortars, more (the player, day 48): full entries in scrap.md, Flamer and mortar parts (day 48)
 ("sglong", "Long shotgun barrel", "U", "barrel", {"sg", "lr"}, r"^(?!.*(sawn-off|pipe|junk|nailer)).*(shotgun|scattergun|shotlas|ripper)", None, 0, "the close blast reaches ~20 m, not ~15; range half as far again; -1 on quick-draws", "stub.md#long-shotgun-barrel"),
 ("tubestock", "Tube stock", "C", "stock", {"lr", "sr", "br", "smg", "sg"}, None, None, 0, "Handling +2; +1 on shots inside ~10 m; +1 recoil", "kit.md#gun-parts-day-48"),
 ("c_accel", "Shot accelerator", "R", "barrel", {"sp", "smg", "sr", "sg", "hs"}, None, None, 1, "+2 AP (gets through and dents); range half as far again; inside ~15 m a shrugged hit counts 2 toward wear-down and a hit that gets through does 10 more HP; +1 heat every 6 shots, vent at 3", "kit.md#gun-parts-day-48"),
 # optics, lasers, grips and sleeves (the player, day 48): full entries in kit.md
 ("cheek", "Cheek rest", "C", "cheek", {"lr", "sr", "br", "sg"}, None, None, 0, "+1 aimed with an optic on the gun; with iron sights -1 aimed", "kit.md#optics-lasers-grips-and-sleeves-the-player-day-48"),
 ("acog", "Combat scope (3.5x)", "U", "optic", RIFLE | {"smg", "sg", "hs"}, None, None, 0, "+1 aimed past ~15 m; -1 hip inside ~10 m", "kit.md#optics-lasers-grips-and-sleeves-the-player-day-48"),
 ("cqcscope", "CQC scope (1.5x)", "U", "optic", RIFLE | {"smg", "sg"}, None, None, 0, "+1 aimed inside ~30 m and +1 on the first shot after a swap; -1 aimed past ~60 m", "kit.md#optics-lasers-grips-and-sleeves-the-player-day-48"),
 ("var6", "Variable scope (1-6x)", "C", "optic", RIFLE | {"smg", "sg", "hs"}, None, None, 0, "1x: +1 aimed inside ~30 m; 6x: +1 aimed past ~30 m, -1 hip and inside ~15 m; switching uses the short move; -1 quick-draw", "kit.md#optics-lasers-grips-and-sleeves-the-player-day-48"),
 ("var7", "Variable scope (1-7x)", "U", "optic", RIFLE | {"smg", "sg", "hs"}, None, None, 0, "1x: +1 aimed inside ~30 m; 7x: +2 aimed past ~30 m, -1 hip and inside ~15 m; switching uses the short move; -1 quick-draw", "kit.md#optics-lasers-grips-and-sleeves-the-player-day-48"),
 ("var9", "Variable scope (1-9x)", "R", "optic", RIFLE | {"smg", "sg", "hs"}, None, None, 0, "1x: +2 aimed inside ~30 m; 9x: +2 aimed past ~30 m, +1 more past ~150 m, -1 hip inside ~15 m; switching is free; -1 quick-draw", "kit.md#optics-lasers-grips-and-sleeves-the-player-day-48"),
 ("monopod", "Grip monopod", "U", "under", RIFLE | {"smg", "sg"}, None, None, 0, "+1 aimed braced; the leg drops in the beat's move, no set-up beat; Handling -1 while it's down", "kit.md#optics-lasers-grips-and-sleeves-the-player-day-48"),
 ("irlaser", "IR laser", "R", "laser", SIGHT, None, None, 0, "+1 hip inside ~20 m, only with a low-light optic or night goggles; only that kind of gear sees the beam", "kit.md#optics-lasers-grips-and-sleeves-the-player-day-48"),
 ("greenlaser", "Green laser", "U", "laser", SIGHT, None, None, 0, "+2 hip inside ~30 m, day or night; spotted easily: anyone looking for him +2", "kit.md#optics-lasers-grips-and-sleeves-the-player-day-48"),
 ("bluelaser", "Blue laser", "U", "laser", SIGHT, None, None, 0, "+1 hip inside ~20 m; in the dark or smoke +2 out to ~30 m; nothing in bright daylight; the beam shows like a normal laser", "kit.md#optics-lasers-grips-and-sleeves-the-player-day-48"),
 ("scrapscope", "Scrap scope", "C", "optic", RIFLE | {"sg", "hs"}, None, None, 0, "+1 long shots; -1 hip and inside ~15 m; slips on a natural 1: no bonus until half a beat re-seating it", "kit.md#optics-lasers-grips-and-sleeves-the-player-day-48"),
 ("scrapvert", "Scrap vertical grip", "C", "under", RIFLE | {"smg", "sg"}, None, None, 0, "+1 on the first shot; works loose on a natural 1: -1 on shots until half a beat tightening it", "kit.md#optics-lasers-grips-and-sleeves-the-player-day-48"),
 ("scrapv", "Scrap V grip", "C", "under", RIFLE | {"smg", "sg"}, None, None, 0, "+1 hip; snaps off for good on a natural 1", "kit.md#optics-lasers-grips-and-sleeves-the-player-day-48"),
 ("scrapcush", "Scrap cushioned stock", "C", "stock", {"lr", "sr", "br", "smg", "sg"}, None, None, 0, "recoil -1; -1 aimed past ~30 m", "kit.md#optics-lasers-grips-and-sleeves-the-player-day-48"),
 ("roundsleeve", "Rifle round sleeve", "C", "saddle", {"sr"}, r"lever|hunting|pipe rifle|bolt-action|break-action", None, 0, "holds 10 rounds; every top-up from it loads 2 more", "kit.md#optics-lasers-grips-and-sleeves-the-player-day-48"),
 ("shellsleeve", "Shotgun shell sleeve", "C", "saddle", {"sg"}, r"^(?!.*(sawn-off|pistol)).*", None, 0, "holds 7 shells; every top-up from it loads 2 more (4 a half beat becomes 6)", "kit.md#optics-lasers-grips-and-sleeves-the-player-day-48"),
 ("skelguard", "Skeleton handguard", "C", "handguard", {"lr", "sr", "br", "smg", "sg"}, None, None, 0, "Handling +2; +1 recoil", "kit.md#optics-lasers-grips-and-sleeves-the-player-day-48"),
 ("c_biopin", "Bio-scanner firing pin", "R", "biolock", SIGHT | {"hs"}, None, None, 1, "bonded to one owner's hands: nobody else can fire it until it's hacked (INT tech vs 15, a bench, an hour; fail by 5+ fries the pin); bloody or gloved hands: a natural 1 doesn't read, half a beat to wipe and regrip; picked up mid-fight it's hidden (half a beat and Perception vs 13 to spot), fired blind the shooting that beat is gone", "kit.md#optics-lasers-grips-and-sleeves-the-player-day-48"),
 ("c_intsupp", "Full-barrel suppressor", "R", "barrel", {"sp", "smg", "sr"}, None, None, 1, "blocks the muzzle slot; silent; recoil -1; jams on a natural 1; heat 1 at 10 shots, 2 at 20, -1 each beat not firing; fired past heat 2 it jams on 1-5; then after the fight a d6: 1-2 broken (a day at a bench), 3 minor adjustments (30 min at a bench, or -1 next fight), 4-6 fine", "kit.md#optics-lasers-grips-and-sleeves-the-player-day-48"),
 ("sprayer", "Sprayer barrel", "U", "barrel", {"fl", "hf"}, None, None, 0, "an open funnel: the gout reaches half as far but spreads twice as wide at its end (a hand flamer's line becomes a ~3 m fan)", "scrap.md#flamer-and-mortar-parts-day-48"),
 ("mortarbarrel", "Reinforced mortar barrel", "U", "barrel", {"mo"}, None, None, 0, "half as far again: a light mortar to ~450 m, a pipe-bomb mortar to ~60 m", "scrap.md#flamer-and-mortar-parts-day-48"),
 ("c_chamber", "Extra shot chamber", "U", "chamber", {"mo"}, None, None, 1, "a fold-out chamber holding one round: swung in, it fires a second round the same beat (same spot or one within ~10 m); refilling it is the loader's beat", "scrap.md#flamer-and-mortar-parts-day-48"),
 ("antidud", "Anti-dud breech", "U", "breech", {"mo"}, None, None, 0, "fewer duds: a dud happens only if a d6 after it shows 1-3; a dud in the tube is lifted out safely (a beat, no dive)", "scrap.md#flamer-and-mortar-parts-day-48"),
 # mortar rounds (the player, day 48): a rolled load means about half the team's rounds are that type
 ("m_smoke", "Smoke rounds (mortar)", "C", "load", {"mo"}, r"^(?!.*(pipe|lobber|scrap)).*mortar", None, 0, "as a smoke grenade where it lands", "scrap.md#mortar-rounds-day-48"),
 ("m_flare", "Flare rounds (mortar)", "C", "load", {"mo"}, r"^(?!.*(pipe|lobber|scrap)).*mortar", None, 0, "lights ~50 m for 3 beats: no darkness penalty for anyone in it", "scrap.md#mortar-rounds-day-48"),
 ("m_incend", "Incendiary rounds (mortar)", "U", "load", {"mo"}, r"^(?!.*(pipe|lobber|scrap)).*mortar", None, 0, "everyone within ~5 m catches fire; the ground burns 2 beats", "scrap.md#mortar-rounds-day-48"),
 ("m_choke", "Choke gas rounds (mortar)", "U", "load", {"mo"}, r"^(?!.*(pipe|lobber|scrap)).*mortar", None, 0, "an ~8 m cloud for 3 beats: -2 without a mask or rebreather", "scrap.md#mortar-rounds-day-48"),
 ("m_airburst", "Airburst rounds (mortar)", "U", "load", {"mo"}, r"^(?!.*(pipe|lobber|scrap)).*mortar", None, 0, "bursts overhead over ~8 m: 10 HP; only a solid roof helps; duds on a d6 of 1", "scrap.md#mortar-rounds-day-48"),
 ("m_krak", "Krak rounds (mortar)", "R", "load", {"mo"}, r"^(?!.*(pipe|lobber|scrap)).*mortar", None, 0, "one target or vehicle, hits like a krak; -2 to land it", "scrap.md#mortar-rounds-day-48"),
 ("m_cluster", "Cluster rounds (mortar)", "R", "load", {"mo"}, r"^(?!.*(pipe|lobber|scrap)).*mortar", None, 0, "bomblets over ~15 m: everyone in it rolls a d6, 4-6 loses 10 HP; duds on a d6 of 1", "scrap.md#mortar-rounds-day-48"),
 ("m_firebottle", "Fire-bottle loads (scrap mortar)", "C", "load", {"mo"}, r"pipe-bomb mortar|tube lobber|lobber|scrap mortar", None, 0, "a ~2 m pool of fire where it lands; duds on a d6 of 1", "scrap.md#mortar-rounds-day-48"),
 ("m_tincan", "Tin-can loads (scrap mortar)", "C", "load", {"mo"}, r"pipe-bomb mortar|tube lobber|lobber|scrap mortar", None, 0, "as a tin-can bomb (~3 m; 5 HP; flak and heavier shrug it); duds on a d6 of 1", "scrap.md#mortar-rounds-day-48"),
 ("m_cracker", "Cracker-bundle loads (scrap mortar)", "C", "load", {"mo"}, r"pipe-bomb mortar|tube lobber|lobber|scrap mortar", None, 0, "a flashbang: -2 within ~4 m; duds on a d6 of 1-2", "scrap.md#mortar-rounds-day-48"),
 ("c_chargehold", "Charge-hold trigger", "U", "selector", {"lp"}, None, None, 1, "hold the trigger through one shot of a string (it doesn't fire): the next shot gets +2 AP, up to carapace, for 10 HP; once a string", "las.md#charge-hold-trigger-custom"),
 # chain weapons, more (the player, day 48): teeth material, band, tooth shape, spike guard; kit.md, Chain weapon parts (day 48)
 ("ceramteeth", "Ceramite teeth", "R", "material", {"ch"}, None, None, 0, "through ceramite-forged on any hit; power armour on a raw 18+", "kit.md#chain-weapon-parts-day-48"),
 ("adamteeth", "Adamantium teeth", "R", "material", {"ch"}, None, None, 0, "through ceramite-forged on any hit; power armour on a solid hit", "kit.md#chain-weapon-parts-day-48"),
 ("doubleband", "Double band", "U", "band", {"ch"}, None, None, 0, "a hit does 10 more HP; less control: -2 on swings", "kit.md#chain-weapon-parts-day-48"),
 ("spiketeeth", "Long spike teeth", "U", "shape", {"ch"}, None, None, 0, "against no armour or flak a hit does 10 more HP; it gets -2 AP", "kit.md#chain-weapon-parts-day-48"),
 ("flatteeth", "Flat teeth", "U", "shape", {"ch"}, None, None, 0, "it gets +2 AP; against no armour or flak only a solid hit does its damage", "kit.md#chain-weapon-parts-day-48"),
 ("spikeguard", "Spike guard", "U", "chguard", {"ch"}, None, None, 0, "one more swing at the end of every chain: a guard punch; a hit does no damage, it staggers (-1 on their next roll); one end-of-chain strike a chain", "kit.md#chain-weapon-parts-day-48"),
 ("c_cord", "Chain-linked cord", "U", "pommel", {"bl", "bt", "pw", "ch"}, r"^(?!.*(two-handed|great|eviscerator|shovel|glaive|sledge|headsman|glove|fist|knuckle)).*", None, 1, "+1 on the first swing; thrown on its chain ~5 m, back in his hand next beat; the chain caps every throw at 5 m (a throwing balance too)", "kit.md#melee-attachments-day-48"),
 ("c_balance", "Smith-balanced blade", "U", "balance", {"bl"}, None, None, 1, "+1 on every swing", "kit.md#melee-attachments-day-48"),
 ("throwbal", "Throwing balance", "U", "throwbal", {"bl"}, r"^(?!.*(two-handed|heavy|great|headsman|huge)).*(knife|machete|hatchet|cleaver|axe)", None, 0, "can be thrown once like a throwing knife (~10 m)", "kit.md#melee-attachments-day-48"),
 ("c_wristblade", "Leather wrist-sheath (hidden blade)", "U", "rig", {"bl"}, r"knife|dagger|stiletto|shank", None, 1, "can't be disarmed; +5 to keep it hidden; +3 on the first swing against each target (the surprise), even mid-melee", "kit.md#melee-attachments-day-48"),
 ("c_chguard", "Chain guard", "U", "chguard", {"ch"}, None, None, 1, "+1 to parry; his chain can't be jammed by a lost Saw Lock", "kit.md#melee-attachments-day-48"),
 ("c_tritip", "Triangle-tipped point", "U", "point", {"bl", "pw"}, r"knife|dagger|stiletto|sword|sabre|cutlass|shank|blade|spear", None, 1, "a hit that lands: -1 on their next swing; downed by it: -3 on the survival d6", "kit.md#melee-attachments-day-48"),
 ("c_tunedfield", "Tuned field", "U", "field", {"pw"}, None, None, 1, "its cell holds +5 power-mode swings", "kit.md#melee-attachments-day-48"),
 ("10deg", "10-degree edge", "U", "edge", {"bl"}, None, None, 0, "against no armour a hit does 10 more HP; a hit on armour, d6: 5 the edge dulls (no bonus till re-sharpened), 6 the blade breaks", "kit.md#melee-attachments-day-48"),
 ("cappedhead", "Ceramite-capped head", "R", "head", {"bt"}, None, None, 0, "a hit the armour shrugs still counts 2 toward wear-down", "kit.md#melee-attachments-day-48"),
 ("skeleton", "Skeleton grip (melee)", "U", "mgrip", MELEE, NOGLOVE, None, 0, "lighter and quicker: Handling +2 and +1 on parries; disarms against him +2", "kit.md#melee-attachments-day-48"),
 ("c_promethium", "Promethium can and blade line", "R", "coil", {"bl", "ch"}, None, None, 1, "heavy: -2 to parry with it, Handling -1; lit (on/off free): -1 on swings, a hit sets the target alight on a d6 5-6; 1 charge a lit beat, 6 to a can (a fire bottle or a flamer canister refills it)", "kit.md#melee-attachments-day-48"),
 # ammo (day 47): one special load per gun ('load' slot); a magazine holds one load at a time.
 # The player: special ammo is easy to get (uncommon); armour-piercing is better (rare).
 ("a_hp", "HP rounds (hollow point)", "U", "load", {"sp", "smg", "sr"}, None, None, 0, "flak doesn't shrug it even at range; against no armour or flak a solid hit does 10 more HP; reinforced flak and heavier shrug it", "stub.md#stub-and-autogun-rounds-special-loads"),
 ("a_ap", "AP rounds (armour-piercing)", "R", "load", {"sp", "smg", "sr"}, None, None, 0, "flak and reinforced flak don't shrug it; through carapace on a solid hit inside ~15 m; against no armour a crit does 10 HP", "stub.md#stub-and-autogun-rounds-special-loads"),
 ("a_hv", "HV rounds (high velocity)", "U", "load", {"sp", "smg", "sr"}, None, None, 0, "+1 aimed past ~30 m; flak doesn't shrug it at range; each shot counts 2 toward Dirty", "stub.md#stub-and-autogun-rounds-special-loads"),
 ("a_flat", "Flat-tip rounds", "U", "load", {"sp", "sr"}, STUBCAL, None, 0, "a shrugged hit counts as 2 toward wear-down", "stub.md#stub-and-autogun-rounds-special-loads"),
 ("a_cap", "CAP rounds (ceramite-tipped AP)", "R", "load", {"sp", "smg", "sr"}, AUTOCAL, None, 0, "flak and reinforced flak don't shrug it; through carapace on a solid hit at any range; against no armour a crit does 10 HP", "stub.md#stub-and-autogun-rounds-special-loads"),
 ("a_hotshot", "Hot-shot conversion and hot-shot packs", "R", "load", {"lp", "lr"}, r"^(?!.*(hellgun|hellpistol|hell revolver|hell shotgun|hot-shot|volley gun)).*", None, 0, "it becomes a hellgun-type gun: for 10 more HP; hot-shot packs only, at the normal rate", "las.md#hot-shot-conversion-kit"),
 ("a_mechpack", "Mechanicus pattern hot-shot pack", "R", "load", {"lp", "lr"}, r"^(?!.*(hell daybreak|hell warbrand)).*(hellgun|hellpistol|hell revolver|hell shotgun|hot-shot|volley gun)", None, 0, "one armour tier harder (heavy carapace at any range, ceramite-forged inside ~15 m); 20 shots a pack", "las.md#hot-shot-pack-mechanicus-pattern"),
 ("a_ancient", "Ancient plasma cell", "R", "mag", {"pp", "pg"}, None, None, 0, "through power armour on any hit; a hit does 10 more HP; 1 heat a shot; 8 shots, can't be refilled", "plasma.md#ancient-plasma-cell"),
 ("a_bigtank", "Big flamer tank", "U", "mag", {"hf", "fl"}, None, None, 0, "twice the bursts; -1 on dodges; the tank is a target (a 1-4 burst also catches anyone within ~3 m)", "scrap.md#flamer-tanks-and-fuels-special-loads"),
 ("a_sulphur", "Sulphur fuel", "U", "load", {"hf", "fl"}, None, None, 0, "everyone hit loses 10 more HP; fumes: -1 on the next roll in the burned area without a mask", "scrap.md#flamer-tanks-and-fuels-special-loads"),
 ("a_thermite", "Thermite fuel", "R", "load", {"hf", "fl"}, None, None, 0, "10 more HP on a hit; through carapace to ceramite-forged on any hit, power armour on a solid hit; burns through light cover; half the reach", "scrap.md#flamer-tanks-and-fuels-special-loads"),
 ("a_phosphex", "Cut phosphex", "R", "load", {"hf", "fl"}, None, None, 0, "can't be beaten out: burns 2 beats, 10 HP each, unless smothered; the ground burns 2 beats; a natural 1 splashes the flamer", "scrap.md#flamer-tanks-and-fuels-special-loads"),
 ("a_astmelta", "Astartes melta canister", "R", "load", {"mg"}, None, None, 0, "a hit on a vehicle takes 2 hull points, not 1; the kick: -1 on his next melta shot", "plasma.md#melta-canisters-special-loads"),
 ("a_bigmelta", "Big melta canister", "U", "mag", {"mg"}, None, None, 0, "14 shots, not 6; -1 on quick-draws; Handling -1", "plasma.md#melta-canisters-special-loads"),
 ("a_mechmelta", "Mechanicus melta canister", "R", "load", {"mg"}, None, None, 0, "inside ~8 m a hit does 20 more HP; the kick: -1 on his next melta shot; 4 shots", "plasma.md#melta-canisters-special-loads"),
 ("a_incin", "Incinerator canister", "R", "load", {"mg"}, None, None, 0, "inside ~8 m a hit does 20 more HP; vehicles 2 hull points; sets alight, melts light cover; a crit puts anyone straight to Down (enemies -1 on survival); the kick -2; 3 shots", "plasma.md#melta-canisters-special-loads"),
 ("a_offbolt", "Off-brand bolt rounds", "C", "load", {"bp", "br", "hv"}, r"bolt", None, 0, "heavy carapace and ceramite only on a solid hit; power armour shrugs them; a crit does 10 HP", "bolt.md#bolt-rounds-special-loads"),
 ("a_meltacore", "Meltacore bolt rounds", "R", "load", {"bp", "br", "hv"}, r"bolt", None, 0, "through a tank's armour from any side; +1 heat a string, vent at 3; +1 recoil", "bolt.md#bolt-rounds-special-loads"),
 ("a_storm", "Storm bolt rounds", "U", "load", {"bp", "br", "hv"}, r"bolt", None, 0, "a miss by 1-3 still hits; every hit lands like a frag (flak; carapace on a solid hit; heavier shrugs)", "bolt.md#bolt-rounds-special-loads"),
 ("a_vengeance", "Vengeance bolt rounds", "R", "load", {"bp", "br", "hv"}, r"bolt", None, 0, "against power armour a hit does 10 more HP; through an APC's armour; a natural 1 cooks off: he loses 10 HP, the gun is out", "bolt.md#bolt-rounds-special-loads"),
 ("a_eco", "Las eco pack", "C", "load", {"lp", "lr"}, r"^(?!.*(hellgun|hellpistol|hell revolver|hell shotgun|hot-shot|volley gun)).*", None, 0, "120 shots; flak shrugs it past ~15 m, reinforced flak always", "las.md#las-eco-pack"),
 ("a_mechlas", "Mechanicus lascannon pack", "R", "load", {"hv"}, r"lascannon|las-cannon", None, 0, "a hit on a vehicle takes 2 hull points; +1 heat a shot, vent at 3", "heavy.md#lascannon-packs-special-loads"),
 ("a_extlas", "Extended lascannon pack", "U", "mag", {"hv"}, r"lascannon|las-cannon", None, 0, "10 shots, not 6; Handling -1", "heavy.md#lascannon-packs-special-loads"),
 ("a_battlas", "Lascannon battery pack", "U", "mag", {"hv"}, r"lascannon|las-cannon", None, 0, "40 shots; set down and cabled (the beat's move), the gunner stays within ~3 m; a solid hit on it kills it", "heavy.md#lascannon-packs-special-loads"),
 ("a_flak", "Flak shells (autocannon)", "U", "load", {"hv"}, r"autocannon", None, 0, "airborne targets: ignore the -3, a miss by 1-3 still clips him for 5 HP; on the ground no extra damage", "heavy.md#autocannon-shells-special-loads"),
 ("a_penetrator", "Penetrator shells (autocannon)", "R", "load", {"hv"}, r"autocannon", None, 0, "through a tank's side or rear; keeps its 10 more HP on people; +1 recoil", "heavy.md#autocannon-shells-special-loads"),
 ("a_incendhe", "Incendiary HE shells (autocannon)", "U", "load", {"hv"}, r"autocannon", None, 0, "splash: within ~2 m of a hit, DEX dodge or lose 10 HP; a raw 17+ sets alight; no extra HP on the target; APCs shrug it", "heavy.md#autocannon-shells-special-loads"),
 ("a_overml", "Overcharged multi-laser pack", "R", "load", {"hv"}, r"multi-laser|multilaser", None, 0, "one armour tier harder (heavy carapace at any range, ceramite-forged inside ~15 m); 6 shots a pack, not 12", "heavy.md#multi-laser-packs-special-loads"),
 ("a_extml", "Extended multi-laser pack", "U", "mag", {"hv"}, r"multi-laser|multilaser", None, 0, "36 shots, not 12; Handling -1", "heavy.md#multi-laser-packs-special-loads"),
 ("bowstring", "Heavy bowstring", "U", "string", {"bw"}, None, None, 0, "range +20 m; a bow needs 5 more STR to draw (a crossbow none)", "bows.md#bow-parts-day-48"),
 ("bowsight", "Bow sight", "C", "bowsight", {"bw"}, None, None, 0, "+1 on aimed shots past ~20 m", "bows.md#bow-parts-day-48"),
 ("c_arctracker", "Arc tracker (bow)", "U", "tracker", {"bw"}, r"^(?!.*condemnor)", None, 1, "range doubled; arcs over cover: one level lighter; no beams", "bows.md#bow-parts-day-48"),
 ("a_seekerarrow", "Seeker arrows, Mechanicus pattern", "R", "load", {"bw"}, None, None, 0, "lock onto heat: +3 on warm targets; light and half cover do not count; burst: through carapace, the target 20 HP, ~2 m dive or 0.5", "bows.md#explosive-arrows-day-48"),
 ("a_scrapboom", "Scrap explosive arrows", "C", "load", {"bw"}, None, None, 0, "a tin-can bomb on a shaft: -2 and half the reach; goes off as a tin-can bomb with its d6 timing", "bows.md#explosive-arrows-day-48"),
 ("a_scraparrow", "Scrap arrows", "C", "load", {"bw"}, None, None, 0, "through no armour; flak and up shrug them (no wear-down) and they break", "bows.md#arrows"),
 ("a_metalarrow", "Metal arrows", "C", "load", {"bw"}, None, None, 0, "through no armour; dent flak and reinforced flak; can break on carapace and up", "bows.md#arrows"),
 ("a_steelarrow", "Steel arrows", "U", "load", {"bw"}, None, None, 0, "through flak; dent reinforced flak and carapace; can break on reinforced flak and up", "bows.md#arrows"),
 ("a_manstopper", "Man-stopper shells (armour-piercing slug)", "R", "load", {"sg"}, None, None, 0, "one slug, one target, no spread; flak and reinforced flak don't shrug it; through carapace on a solid hit inside ~15 m", "stub.md#shotgun-shells-special-loads"),
 ("a_dragon", "Dragon's breath shells", "U", "load", {"sg"}, None, None, 0, "shot at, the target is flashed: -1 on his next shot; hit, -2 instead; a hit on a raw 17+ sets him alight", "stub.md#shotgun-shells-special-loads"),
 ("a_hellshell", "Hellfire shells", "R", "load", {"sg"}, None, None, 0, "a hit that gets through: CON save vs 10 or 10 more HP", "stub.md#shotgun-shells-special-loads"),
 ("a_kraken", "Kraken bolt rounds", "R", "load", {"bp", "br", "hv"}, r"bolt", None, 0, "through an APC's armour; +1 aimed past ~30 m", "bolt.md#bolt-rounds-special-loads"),
 ("a_hpbelt", "Hollow point stubber belt", "U", "load", {"hs"}, None, None, 0, "against flak or less a solid hit does 10 more HP; carapace and heavier shrug it", "heavy.md#heavy-belt-stubber-belts-special"),
 ("a_inferno", "Inferno belt", "U", "load", {"hs"}, None, None, 0, "a hit on a raw 17+ sets the target alight", "heavy.md#heavy-belt-stubber-belts-special"),
 ("a_tungsten", "Tungsten-core belt", "R", "load", {"hs"}, None, None, 0, "through heavy carapace at any range", "heavy.md#heavy-belt-stubber-belts-special"),
 ("a_hellfire", "Hellfire belt", "R", "load", {"hs"}, None, None, 0, "a hit that gets through: CON save vs 10 or 10 more HP", "heavy.md#heavy-belt-stubber-belts-special"),
 ("a_blacktip", "Black-tip darts", "U", "load", {"np", "nr"}, None, None, 0, "the toxin's save is vs 17; a pass is still -1 on their next roll", "stub.md#needle-darts-special-loads"),
 ("a_panic", "Panic darts", "U", "load", {"np", "nr"}, None, None, 0, "CON vs 15 or drops what's in hand and runs or hides 2 beats", "stub.md#needle-darts-special-loads"),
 ("a_tracker", "Tracker darts", "U", "load", {"np", "nr"}, None, None, 0, "a pinger, not a toxin: followed on an auspex ~1 km for a day", "stub.md#needle-darts-special-loads"),
 ("a_shard", "Shard darts", "R", "load", {"np", "nr"}, None, None, 0, "through carapace on any hit, heavy carapace on a solid hit", "stub.md#needle-darts-special-loads"),
 ("a_widow", "Widow darts", "R", "load", {"np", "nr"}, None, None, 0, "a failed save is dead, no survival roll", "stub.md#needle-darts-special-loads"),
 ("a_truth", "Truth darts", "R", "load", {"np", "nr"}, None, None, 0, "CON vs 15 or ~10 minutes of loose tongue", "stub.md#needle-darts-special-loads"),
 # --- custom (an enemy's is his own smith's version) ---
 ("c_overdrive", "Overdrive", "R", "overdrive", {"ch"}, None, None, 1, "once a mission, ~30 s: armor counts 2 lower against it, advantage in mob pushes; then done for the fight; a natural 1 while running burns the motor", C + "shameholders-overdrive-tamsin"),
 ("c_motor", "Better motor", "U", "motor", {"ch"}, None, None, 1, "crits on 19-20; a natural 1 on a swing throws the chain (a beat to reseat)", C + "kells-chain-axe-schematic-5"),
 ("c_teeth", "Plasteel teeth", "U", "material", {"ch"}, None, None, 1, "through heavy carapace on any hit, ceramite-forged on a solid hit", C + "kells-chain-axe-schematic-5"),
 ("c_hardgrip", "Curved hardwood grip", "C", "mgrip", MELEE, NOGLOVE, None, 1, "can't be knocked from his hand by a solid hit", C + "kells-chain-axe-schematic-5"),
 ("c_bite", "Bite switch", "R", "mselector", {"ch"}, None, None, 1, "BITE: one swing a beat, a hit does 10 more HP; flipped before the swing", C + "kells-chain-axe-schematic-5"),
 ("c_buffer", "Heavy buffer spring and new bolt", "C", "bolt", {"smg"}, None, None, 1, "jams only from the 25th straight round", C + "stinger-tamsin"),
 ("c_slide", "Lightened slide and tower grip", "C", "slide", {"sp"}, "autopistol", None, 1, "strings up to 5; recoil stays 0", C + "daces-autopistol-schematic-1"),
 ("c_select3", "Three-way selector with a rapid feeder", "R", "selector", {"sp"}, "autopistol", None, 1, "SAFE / BURST (strings up to 5) / AUTO (strings up to 8, no hit bonuses; from the 13th straight round a shot die of 1-3 jams); not drop-prone", C + "daces-autopistol-schematic-1"),
 ("c_flbarrel", "Long flamer barrel", "C", "barrel", {"hf"}, None, None, 1, "reach ~10 m; -1 quick-draw", C + "holliss-hand-flamer-schematic-2"),
 ("c_igniter", "Tuned igniter", "U", "igniter", {"hf", "fl"}, None, None, 1, "the gout opens ~2 m wide at the far end and catches anyone close together", C + "holliss-hand-flamer-schematic-2"),
 ("c_hburst", "Heavy-burst switch", "R", "selector", {"hf", "fl"}, None, None, 1, "one pull spends 2 bursts: everyone hit loses 10 more HP; no flame the next beat", C + "holliss-hand-flamer-schematic-2"),
 ("c_cradle", "Dual canister cradle", "U", "mag", {"hf"}, None, None, 1, "8 bursts before a reload", C + "holliss-hand-flamer-schematic-2"),
 ("c_hstock", "Heavy grip and recoil stock", "C", "stock", {"hs"}, None, None, 1, "recoil 0 braced", C + "morcants-heavy-belt-stubber-schematic-3"),
 ("c_sidegrip", "Angled side grip", "C", "grip", {"hs"}, None, None, 1, "recoil 1 on the move", C + "morcants-heavy-belt-stubber-schematic-3"),
 ("c_openbolt", "Open-bolt feeder", "U", "feeder", {"hs"}, None, None, 1, "Dirty after ~60 shots; a Dirty stubber doesn't jam", C + "morcants-heavy-belt-stubber-schematic-3"),
 ("c_recip", "Light reciprocating parts and plasteel spring", "C", "bolt", {"hs"}, None, None, 1, "strings up to 10, no hit bonuses in the string", C + "morcants-heavy-belt-stubber-schematic-3"),
 ("c_rate", "Rate selector (HIGH)", "R", "selector", {"hs"}, None, None, 1, "HIGH: strings up to 12; Dirty at ~30 and jams on a natural 1; recoil 1 braced, 2 moving", C + "morcants-heavy-belt-stubber-schematic-3"),
 ("c_tripod", "Traverse tripod (ARC fire)", "R", "tripod", {"hs"}, None, None, 1, "set up as a main thing, no recoil; ARC: everyone in the arc -2 on their shots next beat, breaking cover draws a free shot", C + "morcants-heavy-belt-stubber-schematic-3"),
 ("c_twintray", "Twin feed tray", "U", "mag", {"hs"}, None, None, 1, "twice the rounds; two belt types, switched with a lever", C + "morcants-heavy-belt-stubber-schematic-3"),
 ("c_walk", "Walking plate", "R", "muzzle", {"hs"}, None, None, 1, "one string across up to 3 standing abreast; the swap's -1 once per extra target", C + "morcants-heavy-belt-stubber-schematic-3"),
 ("c_rig", "One-piece crossdraw rig", "C", "holster", PIST, None, None, 1, "+1 quick-draw", C + "teys-hellpistol-schematic-4"),
 ("c_bridged", "Bridged double-cell belt pack", "U", "mag", {"lp"}, "hellpistol", None, 1, "60 shots on the cable", C + "teys-hellpistol-schematic-4"),
 ("c_safeblade", "Safe-action trigger", "U", "pin", PIST | RIFLE | {"smg", "sg"}, None, "hair", 1, "a small trigger inside the big one: the hair trigger is never drop-prone, with nothing to pull; it doesn't stop a finger that's on it too early", C + "teys-hellpistol-schematic-4"),
 ("c_loop", "Sealed cooling loop", "R", "vent", {"lp", "lr"}, "hellgun|hellpistol|hell revolver|hell shotgun|hot-shot|volley gun", None, 1, "running it hot builds heat only every second string; sealed, nothing to refill; Handling -1", C + "teys-hellpistol-schematic-4"),
 ("bottlerad", "Bottle radiator (scrap)", "C", "vent", {"lp", "lr"}, "hellgun|hellpistol|hell revolver|hell shotgun|hot-shot|volley gun", None, 1, "running it hot builds heat only every second string; the bottle's refilled after every fight; a natural 1 bursts it: no use till it's mended", C + "teys-hellpistol-schematic-4"),
 ("c_longbarrel", "Long barrel", "C", "barrel", {"lr"}, None, None, 1, "+1 aimed past ~30 m; range half as far again; -1 inside ~5 m", C + "vargas-mercy-schematic-6"),
 ("c_lrscope", "Custom long-range scope", "U", "optic", RIFLE, None, None, 1, "+2 aimed past ~30 m (as the 10x scope: -1 hip/snap and inside ~15 m)", C + "vargas-mercy-schematic-6"),
 ("c_dualmount", "Dual riser mount with a canted reflex", "U", "mount", RIFLE, None, "scope", 1, "the scope's close penalty never applies (the reflex: +2 aimed inside ~30 m); one optic at a time; -1 quick-draw", C + "vargas-mercy-schematic-6"),
 ("c_energy", "Energy selector (LIGHT / MED / HEAVY)", "R", "selector", {"lr"}, "hellgun|hot-shot", None, 1, "MED: 2 pack a shot, heavy carapace at any range, +1 heat a string; HEAVY: 3 pack a shot, through ceramite-forged, +2 heat a shot; vent at 3", C + "vargas-mercy-schematic-6"),
 ("c_rangef", "Custom range-finder", "U", "mount", RIFLE, None, "scope", 1, "+2 aimed past ~30 m (rides the scope)", C + "isks-patience-schematic-7"),
 ("c_hbarrel", "Heavy long barrel", "C", "barrel", {"lr", "sr", "nr"}, None, None, 1, "+2 aimed; range half as far again; -1 hip, snap and on the move", C + "isks-patience-schematic-7"),
 ("c_bipod", "Custom bipod", "C", "under", RIFLE | {"hs"}, None, None, 1, "braced or prone, a chain miss costs no -1; a beat to set up", C + "isks-patience-schematic-7"),
 ("c_generator", "Intensified laser generator", "R", "generator", {"lr"}, None, None, 1, "3 pack a shot: +1 aimed, through ceramite-forged; a string of 3 adds 1 heat", C + "isks-patience-schematic-7"),
 ("c_short", "Cut-down short barrel", "C", "barrel", {"lr", "sr"}, None, None, 1, "+1 inside ~15 m; range halved", C + "kells-officer-schematic-8"),
 ("c_skelgrip", "Skeleton grip", "C", "grip", RIFLE, None, None, 1, "Handling +1; -1 aimed past ~30 m", C + "kells-officer-schematic-8"),
 ("c_stockmag", "Stock magazine slot", "C", "stockmag", {"lr"}, None, None, 1, "the first reload each fight costs no beat", C + "kells-officer-schematic-8"),
 ("c_twin", "Twin-shot switch", "R", "selector", {"lr"}, None, None, 1, "TWIN: a hit does its damage, one armour tier harder, 2 hits toward wear-down; 2 pack a shot", C + "kells-officer-schematic-8"),
 ("c_krak", "Underslung krak launcher", "R", "under", {"lr", "sr"}, None, None, 1, "one krak a beat out to ~60 m, rolled like a throw; a beat to reload", C + "tavis-tiny-schematic-9"),
 ("c_shotstock", "Heavy shotgun stock with grenade loops", "C", "stock", {"lr", "sr", "sg"}, None, None, 1, "+1 aimed; Handling -1; 3 grenade loops", C + "tavis-tiny-schematic-9"),
 ("c_medstock", "Hollow medicine-cabinet stock", "C", "stock", {"lr", "sr"}, None, None, 1, "a stimm, a bandage and a tourniquet inside: he patches from the gun; -1 aimed past ~30 m", C + "sallows-carbine-schematic-10"),
 ("c_popgrip", "Hollow pop-lock grip", "C", "grip", HAND, None, None, 1, "one more stimm or bandage inside", C + "sallows-carbine-schematic-10"),
 ("c_charger", "Tuned charger", "U", "action", {"lp", "lr"}, None, None, 1, "strings up to 7; no hit bonuses in the string, misses still -1", C + "sallows-carbine-schematic-10"),
 ("c_gripcover", "Ergonomic grip cover (stock removed)", "C", "stock", {"smg", "sg"}, None, None, 1, "+1 quick-draw; fits a holster", C + "corvanes-shotlas-schematic-11"),
 ("c_charge", "Charge trigger and capacitor", "R", "selector", {"lp", "lr"}, None, None, 1, "a charge beat draws up to 30 pack, next beat one bolt: 25-30 plasma punch, 20-24 hellgun + heavy carapace, 10-19 hellgun; fire it next beat or lose it; 20+: a vent beat", C + "corvanes-shotlas-schematic-11"),
 ("c_heartbeat", "Heartbeat scanner", "R", "siderail", RIFLE | {"smg"}, None, None, 1, "heartbeats through walls to ~30 m; while he watches it, nobody with a heartbeat surprises him", C + "brenners-accatran-schematic-12"),
 ("c_needlebarrel", "Long needle barrel", "C", "barrel", {"np"}, None, None, 1, "range 35 m; +1 aimed; -1 quick-draw", C + "nessas-needle-pistol-schematic-13"),
 ("c_burst3", "Three-round burst with its tower grip", "R", "selector", {"lr"}, None, None, 1, "a string is 2 bursts, each one roll of 3 bolts: a hit does its damage, one armour tier harder, 3 hits toward wear-down; 3 pack a burst", C + "sorels-hellgun-schematic-14"),
 ("c_counter", "Helm-linked ammo counter", "U", "counter", HAND | {"hs", "hv", "hf", "fl"}, None, None, 1, "he always knows his count: never caught dry", C + "sorels-hellgun-schematic-14"),
 ("c_vent", "Third vent channel", "U", "vent", {"pp", "pg"}, None, None, 1, "sheds 1 heat at the end of every beat", C + "ferros-ryza-plasma-pistol-schematic-15"),
 ("c_pcharge", "Plasma charge (hold the trigger)", "R", "selector", {"pp", "pg"}, None, None, 1, "quick: one shot, +10 HP, +2 heat, 2 cell; full: hold a beat, +20 HP, +3 heat, 3 cell", C + "ferros-ryza-plasma-pistol-schematic-15"),
 ("c_gaspiston", "Plasteel spring and gas-piston trigger", "R", "action", {"gl"}, None, None, 1, "2 grenades a string; the second -1 for the kick", C + "holliss-six-bells-schematic-16"),
 ("c_angled", "Angled handguard grip (fitted)", "C", "grip", {"gl"}, None, "c_gaspiston", 1, "no -1 on the second grenade", C + "holliss-six-bells-schematic-16"),
 ("c_arc", "Arc calculator", "R", "arc", {"gl", "mo"}, None, None, 1, "+3 on launcher shots past ~30 m, the first shot or a repeat on the same spot; the beams show in smoke", C + "holliss-six-bells-schematic-16"),
 ("c_lever", "New lever linkage", "U", "action", {"sr"}, "lever", None, 1, "single lever chains up to 7, double up to 4; above 6, no hit bonuses", C + "tamsins-ironside-frontier-schematic-17"),
 ("c_twintubes", "Twin side-by-side tubes", "U", "mag", {"sr"}, "lever", None, 1, "36 rounds; Handling -1", C + "tamsins-ironside-frontier-schematic-17"),
 ("c_tubesel", "Tube selector", "U", "tubesel", {"sr"}, "lever", "c_twintubes", 1, "each tube its own load; flicking it is free", C + "tamsins-ironside-frontier-schematic-17"),
 ("c_pushload", "Push-loaders", "C", "loader", {"sr", "sg"}, "lever|pump|ironclad|harrow", None, 1, "refill a tube in the beat's move", C + "tamsins-ironside-frontier-schematic-17"),
 ("c_box100", "100-round box mags", "U", "mag", {"sr"}, "autogun|columnus", None, 1, "100 rounds; a loaded box: Handling -1 and -1 quick-draw", C + "tamsins-columnus-schematic-18"),
 ("c_superv", "The Super V", "R", "action", {"sr"}, "autogun|columnus", None, 1, "auto strings up to 12, recoil 0; auto still no hit bonuses", C + "tamsins-columnus-schematic-18"),
 ("c_finned", "Short finned barrel", "U", "barrel", {"sr"}, "autogun|columnus", None, 1, "+1 inside ~10 m, range halved; strings of 8+ build 1 heat, the fins shed 1 when it doesn't fire; Handling -1", C + "tamsins-columnus-schematic-18"),
 # the player's designs, day 52 (custom, rare): catalogue/attachments.md, Custom builds, The player's designs (day 52).
 # The auto-sensor's 'rail slot' is the side rail (siderail), the heartbeat scanner's slot: the guns with one.
 ("c_supercharge", "Hot-shot supercharger", "R", "generator", {"lp", "lr"}, r"hellgun|hellpistol|hell revolver|hell shotgun|hot-shot|volley gun", None, 1, "two armour tiers harder (through ceramite plate at any range; through power armour / ceramite-forged inside ~15 m on a solid hit); every shot burns 2 charges (a 30-shot pack gives 15); its cooling loop: no extra heat (heat as normal); not with the Mechanicus pattern hot-shot pack (one or the other)", C + "the-players-designs-day-52"),
 ("c_autotarget", "Scan-lock targeter", "R", "optic", SIGHT | {"hs"}, None, None, 1, "takes the optic and the laser slot both; +2 on every shot, aimed or hip; in heavy smoke, a jamming field or a warp-tainted field it goes blind and gives nothing", C + "the-players-designs-day-52"),
 ("c_autosensor", "Auto-sensor", "R", "siderail", RIFLE | {"smg"}, None, None, 1, "an invisible scanner beam that beeps on a body (a friendly in a different tone); in use: no darkness or smoke penalty on its target; he shoots people he can't see behind smoke, darkness or light concealment (foliage, cloth, a thin plank wall) at normal odds, not through solid walls (brick, steel); never hits a friendly by mistake; one less shot in every string while he uses it", C + "the-players-designs-day-52"),
 # day 56 (the player: 'no gun gets its own round; make a custom attachment for it'): what makes the odd guns odd. Each of
 # those guns comes with its part fitted (BUILTIN); anybody else's gun can roll one.
 ("c_chargecoil", "Charge coil", "R", "coil", {"sr"}, r"battle rifle|marksman|sniper|anti-materiel|hunting rifle", None, 1, "a beat to charge it (the main thing), then the next shot does + 10 damage, and + 10 more on a headshot; 5 charges a las pack", C + "the-odd-guns-parts-day-56"),
 ("c_gravebone", "Gravebone muzzle", "R", "muzzle", {"sp", "smg", "sr", "sg"}, None, None, 1, "HERETICAL (Nurgle). if he hasn't moved this beat, a solid hit and dead hands hold the target till the end of their next beat (STR 15 tears loose, and takes the beat); every fifth person it puts Down costs him 10 HP; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps)", C + "the-odd-guns-parts-day-56"),
 ("c_silverbarrel", "Silver-lined barrel", "R", "barrel", {"sp", "smg", "sr", "sg", "hs"}, None, None, 1, "ordinary bullets come out of it blessed: a blessed weapon against daemons (their flesh can't shrug it); a priest blesses the lining again after each mission", C + "the-odd-guns-parts-day-56"),
 ("c_bell", "Chapel bell", "U", "counter", {"sp", "smg", "sr", "sg"}, None, None, 1, "rings when the gun runs dry: every friend within ~20 m gets +1 on his next roll (+2 on a break check); everybody else hears he's empty too", C + "the-odd-guns-parts-day-56"),
 ("c_furnace", "Furnace barrel", "U", "barrel", {"sp", "smg", "sr"}, None, None, 1, "bullets come out glowing: a solid hit burns on, 3 more damage at the start of their next beat unless somebody digs it out; Dirty after ~20 shots", C + "the-odd-guns-parts-day-56"),
 ("c_snarespool", "Snare spool", "R", "muzzle", {"smg", "sp", "sr"}, None, None, 1, "every shot drags a loop of wire, and a hit leaves it on them, even if armour stops the bullet; 3 loops on one person tie his legs: no short move, no sprint and no diving clear till he cuts loose (his short move with a blade in hand, his main thing without one); hit two people in one string and they're tied to each other, and neither gets more than ~3 m from the other till one of them cuts it; STR 40 or more just snaps it; a spool lasts one magazine", C + "the-odd-guns-parts-day-56"),
 ("c_overfuse", "Overhead fuse-setter", "R", "arc", {"gl"}, None, None, 1, "the round bursts over the spot, not on it: cover with no roof doesn't count; no use under a ceiling", C + "the-odd-guns-parts-day-56"),
 ("c_shatter", "Shatter crown", "R", "muzzle", {"hs"}, None, None, 1, "scores each round so it breaks up when it hits: anyone within ~2 m of the target takes half; AP 1 less", C + "the-odd-guns-parts-day-56"),
 ("c_stakerack", "Arc-stake rack", "R", "under", {"gl"}, None, None, 1, "6 steel stakes, fired off the muzzle in place of a grenade: two that land within ~5 m of each other make a shock fence for 4 beats (crossing it: 2d6 + 3 and no short move); picked up after the fight and charged off a las pack", C + "the-odd-guns-parts-day-56"),
 ("c_arccoil", "Arc coil", "R", "coil", {"smg", "sr", "hs"}, None, None, 1, "when a shot puts somebody Down, a shock jumps to one more person within ~5 m: 2d6 + 3; once a beat; 6 jumps a las pack", C + "the-odd-guns-parts-day-56"),
 ("c_rotgland", "Rot gland", "R", "mag", {"sp", "smg", "sr"}, None, None, 1, "HERETICAL (Nurgle). it wets every bullet: each hit that gets through is 1 infection, and at the start of every beat they lose 1 HP for each one they've got, till they get antitoxin or a medic patches them; the wound glows green: in the dark, everybody's +1 to spot them and to hit them; no good on the dead, daemons or machines; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps)", C + "the-odd-guns-parts-day-56"),
 # day 56, the second lot (the player: 'look through all the guns that have special new abilities and make them attachments that are
 # permanent on the gun'): every special ability on the day-56 guns is a part. X is never rolled.
 ("c_smokewell", "Smoke-capsule well", "R", "mag", {"sp", "smg"}, r"^(?!.*(revolver|hammerfall|hand cannon)).*", None, 1, "put somebody Down and the next reload is free, once a beat: a capsule cracks and black smoke rolls off him (~3 m, till the end of his next beat); he gets a free short move in it, nobody can aim at him, and if he's behind cover when it clears they have to find him again (d20 + WIS against his d20 + DEX and Stealth); needs a loaded spare", C + "the-odd-guns-parts-day-56"),
 ("c_rattooth", "Rat-tooth rifling", "R", "barrel", {"sp", "smg", "sr"}, None, None, 1, "each hit in a row on the same person, in one string, gets through one armour level more than the last; a miss or a new target starts it over", C + "the-odd-guns-parts-day-56"),
 ("c_packlink", "Pack link", "U", "counter", {"sp", "smg", "sr", "sg"}, None, None, 1, "+1 while a friend within ~10 m has a pack link on his gun too (+1 at the most)", C + "the-odd-guns-parts-day-56"),
 ("c_bloodcup", "Blood cup", "R", "grip", {"sp", "smg", "sr", "bp", "br"}, None, None, 1, "HERETICAL (Khorne). when it puts somebody Down he gets 5 HP back, once a beat, never above his full HP; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps)", C + "the-odd-guns-parts-day-56"),
 ("c_deadtrue", "Dead-true barrel", "U", "barrel", {"sg", "sp"}, None, None, 1, "range doubled; -1 on quick-draws; a shotgun with one fires slugs only", C + "the-odd-guns-parts-day-56"),
 ("c_whisper", "Whispering bolt", "R", "action", {"sr"}, r"marksman|sniper|anti-materiel|battle rifle", None, 1, "HERETICAL (Tzeentch). every hit puts its round back in the magazine; a miss uses it up; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps)", C + "the-odd-guns-parts-day-56"),
 ("c_dancer", "Dancer's grip", "U", "grip", {"sp", "lp", "smg"}, None, None, 0, "+1 on quick-draws, and after a run his first shot is -1, not -2", C + "the-odd-guns-parts-day-56"),
 ("c_floatbolt", "Floating bolt", "U", "bolt", {"smg", "sr"}, None, None, 1, "no recoil on the first 5 shots of a string; Dirty after ~20 shots", C + "the-odd-guns-parts-day-56"),
 ("c_twohammer", "Two-shot hammer", "R", "action", {"sr", "smg"}, None, None, 1, "the second shot of every string has no recoil and no chain penalty; Dirty after ~20 shots", C + "the-odd-guns-parts-day-56"),
 ("c_gyro", "Tracking gyro", "R", "siderail", {"sr", "hs"}, None, None, 1, "+1 once he's kept it on the same person for a full beat, +2 after two; a new target starts it over; Handling -1", C + "the-odd-guns-parts-day-56"),
 ("c_windup", "Wind-up drive", "R", "action", {"hs", "lr", "sr"}, r"stubber|machine gun|lmg|hellgun|volley|las-box", None, 1, "the string starts 2 shorter, then grows by 3 every beat he keeps firing, up to 6 longer than normal; stop for a beat and it starts over (a gun that comes with one uses its own numbers)", C + "the-odd-guns-parts-day-56"),
 ("c_burstcam", "Burst cam", "R", "selector", {"smg", "sp"}, None, None, 1, "every pull is a burst on one roll; a solid hit rolls its damage twice; 2 pulls a beat at most", C + "the-odd-guns-parts-day-56"),
 ("c_brass", "Brass catcher", "C", "siderail", {"smg", "sr"}, None, None, 0, "no empties left on the floor: anyone tracking him or reading the spot afterwards is -2", C + "the-odd-guns-parts-day-56"),
 ("c_gripblade", "Under-grip blade", "U", "bayonet", {"sg", "sp"}, None, None, 0, "a light blade under the hand: after a string he gets one swing with it, at -1, at somebody right in front of him", C + "the-odd-guns-parts-day-56"),
 ("c_walkup", "Walk-up cam", "R", "limiter", {"sr"}, None, None, 1, "after two body hits in a row on the same person, the next shot at his head costs +3, not +5", C + "the-odd-guns-parts-day-56"),
 ("c_blur", "Shroud coil", "R", "sleeve", {"smg", "sp", "sr", "lr"}, None, None, 1, "a small field in the grip that his running winds up: when he spends the beat sprinting with it in his hands, shots at him need 3 more to hit; it stops when he does", C + "the-odd-guns-parts-day-56"),
 ("c_bender", "Bending wedge", "X", "under", {"sp"}, r"magnum wedge", None, 1, "XENOS. 6 bent shots a day: a bent shot ignores light, half and heavy cover, shields and anybody in the way, as long as there's a gap to come round; somebody right round a corner is hit at -3, if he knows where they are; no bending inside ~5 m", C + "the-odd-guns-parts-day-56"),
 ("c_twinlift", "Twin-shell lifter", "U", "action", {"sg"}, r"pump", None, 1, "two shells every pull: one roll, + 5 damage, 2 more recoil", C + "the-odd-guns-parts-day-56"),
 ("c_loosebolt", "Loose-fit bolt", "C", "bolt", {"sr", "smg", "sg", "hs"}, None, None, 0, "it goes Dirty after ~60 shots, not ~30", C + "the-odd-guns-parts-day-56"),
 ("c_openslide", "Open-topped slide", "U", "slide", {"sp"}, r"^(?!.*revolver).*", None, 0, "a Dirty gun still doesn't jam; a Neglected one does, as normal", C + "the-odd-guns-parts-day-56"),
 ("c_piton", "Underslung grapnel", "U", "under", {"sr", "lr", "br"}, None, None, 0, "a hook and 20 m of line: he fires it into a wall or a ledge (DEX against the spot; the beat's main thing) and climbs ~5 m a beat; on the rope he's in the open and -2 on his shots, as on any rope; -1 aimed", C + "the-odd-guns-parts-day-56"),
 ("c_downhill", "Downhill sight", "U", "mount", {"sr", "lr", "br"}, None, None, 0, "+1 on shots from above", C + "the-odd-guns-parts-day-56"),
 ("c_frontej", "Front ejector", "U", "action", {"sr", "smg"}, None, None, 1, "no -1 on the first shot when he peeks out of full cover", C + "the-odd-guns-parts-day-56"),
 ("c_slickbolt", "Slick bolt", "U", "bolt", {"sr"}, r"bolt-action|hunting rifle|sniper rifle", None, 1, "a bolt-action fires 1 more shot every string, and a clip goes in with the short move", C + "the-odd-guns-parts-day-56"),
 ("c_dropstock", "Drop-trooper's stock", "U", "stock", {"sr", "lr", "smg", "br"}, None, None, 0, "the penalty for firing in the air is 1 less; -1 on quick-draws", C + "the-odd-guns-parts-day-56"),
 ("c_cogitator", "Ballistic cogitator", "R", "optic", {"sr", "lr", "nr"}, r"marksman|sniper|anti-materiel|battle rifle|long-las|hunting|needle", None, 1, "range doubled, and wind, rain and haze cost him nothing; Handling -1, and -1 on quick-draws", C + "the-odd-guns-parts-day-56"),
 ("c_walkcup", "Walking cup", "U", "stock", {"sr", "br", "hs"}, None, None, 0, "he can walk 10 m, not 5, and still fire his whole string, but from the hip: no aimed shots that beat", C + "the-odd-guns-parts-day-56"),
 ("c_minecass", "Mine cassette", "R", "mag", {"sg"}, r"auto-shotgun|box-fed|combat shotgun", None, 1, "sealed magazines: a spare full one can be set on the floor as a shrapnel mine (a beat)", C + "the-odd-guns-parts-day-56"),
 ("c_magpiewell", "Two-size magazine well", "U", "mag", {"smg"}, r"^(?!.*(gyre|hive spinner)).*(ironside|stub pdw|submachine gun)", None, 1, "takes stub or heavy stub magazines, whichever he puts in; the round decides what it does", C + "the-odd-guns-parts-day-56"),
 ("c_bolthandle", "Oversized bolt handle", "C", "bolt", {"sr", "smg"}, None, None, 0, "clearing a jam is half a beat, not a whole one (clear it and fire one shot the same beat)", C + "the-odd-guns-parts-day-56"),
 ("c_lanyard", "Lanyard ring", "C", "cord", {"sp", "lp", "bp", "np", "pp"}, None, None, 0, "knocked out of his hand, the pistol hangs on its cord: it's back in his hand for nothing", C + "the-odd-guns-parts-day-56"),
 ("c_lunge", "Lunge plate", "C", "lug", {"sr", "lr"}, None, "bayonet", 0, "stiffens a fixed bayonet: +1 on his first thrust at somebody he's already hit with the gun", C + "the-odd-guns-parts-day-56"),
 ("c_falselight", "False-light cradle", "R", "feeder", {"gl"}, None, None, 1, "HERETICAL (Tzeentch). everybody near sees the grenade land where it isn't: a CON save against 13 (a purity seal helps), or he dives right onto it and takes the whole blast; pass it and he can dive clear as normal; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps)", C + "the-odd-guns-parts-day-56"),
 ("focuslens", "Mechanicus focusing lens", "R", "barrel", {"lp", "lr", "smg"}, r"\blas\b|las-|laspistol|lasgun|lascarbine|shotlas|hellpistol|hellgun", None, 0, "+1 aimed; range half as far again", C + "regular-parts-priced-and-ruled-day-56"),
 ("augurtarget", "Auto-targeter", "R", "optic", {"sr", "lr", "br", "smg", "sg", "pg", "nr", "hs"}, None, None, 0, "+1 on every shot, aimed or hip; it goes blind in heavy smoke or a jamming field", C + "regular-parts-priced-and-ruled-day-56"),
 ("heatsink", "Open heat sink", "R", "vent", {"lp", "lr"}, None, None, 0, "the gun holds 6 heat before it has to vent, not 3; he can thumb it open any time and dump all of it: the short move, not a whole beat, and anybody right in front of him gets it in the face for 5 HP; at 6 it opens by itself, and he can't shoot next beat; no use on a gun fed by a backpack: the heat's in the pack", C + "regular-parts-priced-and-ruled-day-56"),
 ("heatshroud", "Heat-sink shroud", "R", "vent", {"lp", "lr"}, None, None, 0, "it sheds 1 heat at the end of every beat he doesn't fire", C + "regular-parts-priced-and-ruled-day-56"),
 ("overcharge", "Overcharge capacitor", "R", "generator", {"lr"}, r"^(?!.*(hellgun|hell shotgun|hot-shot|volley gun)).*", None, 0, "called before he fires: one shot in the string goes one armour tier harder; it takes 2 pack and builds 1 heat", C + "regular-parts-priced-and-ruled-day-56"),
 ("motorhousing", "Motor housing, high-tolerance", "R", "housing", {"ch"}, None, None, 0, "a natural 1 never throws the chain or burns out the motor", C + "regular-parts-priced-and-ruled-day-56"),
 ("c_flatshot", "Flat-shot tube", "R", "barrel", {"gl"}, None, None, 1, "the grenade flies flat and fast, like a bullet: roll it like a shot, and the dive is 17, not 15; it digs in before it goes off, so the burst is ~2 m wide, not ~5", C + "the-odd-guns-parts-day-56"),
 ("c_stackbreech", "Stacking breech", "R", "counter", {"sr"}, r"sniper|anti-materiel|marksman", None, 1, "for the beat's main thing he loads the rest of the magazine nose to tail and fires it all at once: + 5 damage for each round past the first (+ 15 at the most); four charges push it faster, so there's no penalty for distance; and the kick costs him his next short move", C + "the-odd-guns-parts-day-56"),
 ("c_redleash", "Red leash", "R", "sleeve", {"br", "lr", "smg", "sp", "sr"}, None, None, 1, "HERETICAL (Khorne). being hurt makes him better with it, not worse: Hurt is +1 on his shots, not -1, and Badly hurt is +2, not -2; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps)", C + "the-odd-guns-parts-day-56"),
 ("c_sweetthorn", "Sweet-thorn cylinder", "R", "mag", {"sp"}, r"revolver", None, 1, "HERETICAL (Slaanesh). every hit leaves a thorn in them; the third in the same person sets them all off: + 10 damage, and he loses his next short move; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps)", C + "the-odd-guns-parts-day-56"),
 ("c_partnerclip", "Partner's clip", "U", "holster", {"lp", "sp"}, None, None, 1, "it holds a loaded magazine for his other pistol, point up: he pushes the empty pistol down onto it and it's loaded; as long as he has a loaded spare for it, that reload is free", C + "the-odd-guns-parts-day-56"),
 ("c_revtrigger", "Rev trigger", "R", "mselector", {"ch"}, None, None, 1, "he holds it down and the motor climbs while the teeth are biting: every swing that lands winds it up, to 3 at the most; he can spend them all on one swing: +1 to hit for each, and the teeth climb over a shield's rim, so it gives no bonus; a beat without a hit and it winds down", C + "the-odd-guns-parts-day-56"),
 ("c_cautery", "Cautery guard", "U", "heatguard", {"ch"}, None, None, 1, "once a fight, for the short move, he presses the hot guard to a wound: 10 HP back, never above 40, and it stops bleeding; -1 on his next roll", C + "the-odd-guns-parts-day-56"),
 ("c_kinetic", "Kinetic concentrator", "R", "siderail", {"smg", "sr", "lr"}, None, None, 1, "every 3rd shot in a string carries a shock (every 2nd on a las gun); when that one hits, roll a d5, even if armour stops the bullet: 1, they're shocked, -2 on everything next beat, then it's gone; 2, their gun malfunctions, and the DM says how; 3, it zaps them for 2 damage that no armour stops, on top of whatever the bullet did; 4, nothing; 5, it locks them up, and they lose their short move next beat, the DM says how; sealed power armour (Sisters, Space Marines) stops all of it but the 2 damage", C + "the-odd-guns-parts-day-56"),
 ("c_hungry", "Caged spirit", "R", "generator", {"smg"}, None, None, 1, "an old, bad-tempered machine spirit: noise and pain wake it up. After 6 hits, his or theirs, it's awake: for 2 beats it works the bolt itself, and his strings are 4 longer with no recoil; then it sleeps again; putting the gun away sends it to sleep too", C + "the-odd-guns-parts-day-56"),
 ("c_tally", "Self-zeroing sight", "R", "optic", {"sr"}, r"marksman|battle rifle|hunting|stub rifle", None, 1, "it watches where each headshot lands and corrects itself: each one that hits makes the next cost 1 less, down to +2, not +5; a miss and it has to start over; Handling -1", C + "the-odd-guns-parts-day-56"),
 ("c_quickpins", "Quick pins", "U", "pins", {"sr", "smg", "sp", "sg", "lr", "lp", "br", "bp", "hs"}, None, None, 0, "any part on the gun goes on or comes off in ten minutes, anywhere, with no bench", C + "the-odd-guns-parts-day-56"),
 ("c_blight", "Blight cradle", "R", "feeder", {"gl"}, None, None, 1, "HERETICAL (Nurgle). where the grenade bursts it leaves a pool of rot ~3 m wide for 3 beats: anybody in it takes 5 HP a beat, whatever he's wearing (a CON save against 13 stops it for that beat), and somebody who goes Down in it leaves another; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps)", C + "the-odd-guns-parts-day-56"),
 ("c_gasreg", "Gas regulator", "U", "gas", {"sr", "hs"}, None, None, 0, "turned up for a fight, a Dirty gun fires as if it were Clean and a Neglected one as if it were Dirty; +1 recoil while it's up", C + "the-odd-guns-parts-day-56"),
 ("c_carbframe", "Carbine frame", "U", "stock", {"sp", "lp"}, None, None, 0, "a pistol clips into it or out of it as the short move: in it, +1 on aimed shots, it takes a rifle's optic and a foregrip, and Handling -1; out of it, it's a plain sidearm again", C + "the-odd-guns-parts-day-56"),
 ("c_banksight", "Ricochet analysis", "R", "optic", {"lr", "sr"}, None, None, 1, "it shows him where a shot goes after it bounces: if he knows where somebody is and there's a hard wall or floor to use, he can bank one round their cover at -3, and the cover doesn't count; -1 on quick-draws", C + "the-odd-guns-parts-day-56"),
 ("c_titheneedle", "Tithe needle", "R", "grip", {"sp"}, None, None, 1, "a needle goes into his palm: it takes some of his blood (5 HP) and gives him a combat drug back, so his hands go dead steady and every shot in that string is +2; it works on him, not on the bullet; not when he's Badly hurt or worse", C + "the-odd-guns-parts-day-56"),
 ("c_stackcoil", "Stacking coil", "R", "coil", {"sp", "smg"}, None, None, 1, "charge it for the short move, and the next pull lets go three rounds at once: one roll, and a hit rolls its damage twice; once a beat", C + "the-odd-guns-parts-day-56"),
 ("c_foureye", "Spirit analyzer", "R", "optic", {"smg", "sp"}, None, None, 1, "MARK, the short move: up to four people he can see; for 3 beats his shots at them take no -1 for switching between them. SCAN: it reads an item or a face and sends it to a slate; once it has a name for a face it never forgets it, whatever they're wearing. LINK: it can talk to nearly any machine (a lock, a cogitator, a vox, a turret), and the spirit hacks it by itself: d20 + 4 against 15, the beat's main thing, one try a day on each; miss by 5 or more and the machine knows it was touched. Blind in a jamming field", C + "the-odd-guns-parts-day-56"),
 ("c_secondmouth", "Second mouth", "R", "mag", {"sr"}, r"autogun", None, 1, "the gun has two breeches, and a magazine for each: the first one fires; the side one only feeds: in any beat he doesn't fire, up to 12 rounds go out of the side magazine and into the main one, on top, so they come out first and stay what they were (AP is AP); any auto magazine fits the side, his or a dead man's, and putting one in is the short move; while a side magazine's feeding it, a Dirty gun jams on 1-3, not just on a 1", C + "the-odd-guns-parts-day-56"),
 ("c_firecrystal", "Fire crystal", "R", "barrel", {"lr"}, r"lasgun", None, 1, "the gun fires one long beam, not shots: he holds the trigger, one roll a beat, 10 shots off the pack; it gets hotter every beat he keeps it lit, even if he misses: the first beat an ordinary lasgun hit (AP 3); the second a hit rolls its damage twice, at AP 5; the third three times, at AP 7, and it sets them alight; then the crystal needs a beat to cool; if he lets go early it starts cold; keeping the beam on the same person as last beat is +2 to hit, and swinging it onto somebody else is -3, not the usual -1", C + "the-odd-guns-parts-day-56"),
 ("c_returnline", "Return line", "R", "mag", {"lp", "lr"}, r"hellgun|hellpistol|hot-shot", None, 1, "changes the gun from mags to a backpack: 120 shots off a las backpack cell, whose own rules still count (a string of 5 builds 1 heat; vent at 3; hit with 2 or more in it, it can burst); a second pipe in the cable brings that heat back to a second, lower barrel: whenever he likes, he can send all of it out with the first shot of his string, +5 damage for each heat in the pack, +15 at the most; hit or miss, the pack's empty again, and he hasn't lost a beat to venting", C + "the-odd-guns-parts-day-56"),
 ("c_poxbells", "Pox bells", "R", "sleeve", {"sp", "smg", "sr", "sg", "lp", "lr", "bp", "br", "np", "nr", "pp", "pg", "mg"}, None, None, 1, "HERETICAL (Nurgle). he shakes it (his short move), and every poxwalker that can hear the bells does what he wants till he rings again (~50 m, or ~25 m in a loud fight); if he goes Down, or they can't hear him any more, they turn on whatever's alive and nearest, him too; if a herder's ringing against him, they follow the nearer bell; it jingles when he moves: -2 to sneak; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps)", C + "the-odd-guns-parts-day-56"),
 ("c_rotbarrel", "Rot barrel", "R", "barrel", {"sp", "smg", "sr"}, None, None, 1, "HERETICAL (Nurgle). -4 on every shot; AP +1; the rot burns into armour like acid: every 3rd hit on the same person takes 1 off his armour level, even if the armour stopped the bullet, and it stays off for everybody till it's mended; at 0 there's a hole in it; it only burns worn armour up to carapace, nothing heavier, and not hide, force fields or vehicles; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps)", C + "the-odd-guns-parts-day-56"),
 ("c_rapture", "Rapture grip", "R", "grip", {"bp", "br", "lp", "lr", "mg", "np", "nr", "pg", "pp", "sg", "smg", "sp", "sr"}, None, None, 1, "HERETICAL (Slaanesh). when anybody grabs it, spikes come out of the guard and go right through his hand, glove and all: 5 HP, every time; while he's holding it he feels no pain (being Hurt or Badly hurt takes nothing off his rolls, and he can still sprint) and every shot's +1; once he's held it for 3 whole beats of a fight, all of it feels wonderful, the noise, the blood, the dying, even his own wounds: +2 on every roll he makes, on top of the +1; he lets go and it all stops; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps)", C + "the-odd-guns-parts-day-56"),
 ("c_mitehive", "Mite hive", "X", "optic", {"lr"}, r"kasr mandate", None, 1, "a second barrel, and a tank of mites: tiny machines that eat metal and make more of themselves; it holds 5 loads; a body he puts Down with the gun is 1 load by the next beat (they follow the light to it, eat the metal and come back; the armour and guns are scrap), and so is a gun, blade or plate he feeds it by hand, as his main thing; 1 LOAD, his short move: they go after somebody alive that he's hit this beat and eat 1 off their armour level every beat, up to carapace, nothing heavier; they come home when it's all gone or that person's Down, and they're lost if that person spends the main thing getting them off; 3 LOADS, his short move: one shot out of the top barrel, which goes off where it hits like an impact frag (2d6 + 3, AP 4, ~5 m, nobody can dive clear) and takes 1 off everybody's armour level", C + "the-odd-guns-parts-day-56"),
 ("c_cellcradle", "Cell cradle", "U", "mag", {"lp", "lr"}, r"^(?!.*(las-lmg|las-box)).*", None, 0, "it takes a round cell, not a pack: a las cell (36 charges), or a hell cell (24) if it's a hell gun or it's been converted to hot-shot; a reload that keeps the old cell is only the short move (on a bullpup it's still the main thing)", C + "regular-parts-priced-and-ruled-day-56"),
 ("c_twinrcv", "Twin receiver", "R", "action", {"sr"}, r"autogun", None, 1, "TWIN (a switch, free): both barrels fire on every pull: one roll, and a solid hit rolls its damage twice; 2 rounds a pull, 2 more recoil, strings of 3 at the most", C + "the-odd-guns-parts-day-56"),
 ("c_trickle", "Trickle charger", "R", "generator", {"lr", "lp"}, None, None, 1, "the pack fills itself, 5 shots for every beat he doesn't fire; left alone overnight it fills 3 dead packs as well; changing its pack takes the whole beat", C + "the-odd-guns-parts-day-56"),
 # day 57 (the player approved the draft): 11 regular melee and shield parts and 3 custom (attachments.md, Melee and shield parts)
 ("shellhilt", "Shell hilt", "R", "hiltgun", {"bl", "pw"}, r"sword|sabre|cutlass|falchion|machete|odachi|katana|kukri|bowie", None, 0, "after a hit lands he pulls the trigger: +10 HP; one shotgun shell, and reloading it is the beat's main thing; loud; Handling -1", C + "melee-and-shield-parts-day-57"),
 ("dosegroove", "Dose groove", "R", "fuller", {"bl"}, None, None, 0, "holds 3 doses (toxin, sleep, any needle-dart load): a hit that gets through armour gives one, one a beat, with the dose's own save", C + "melee-and-shield-parts-day-57"),
 ("sawback", "Sawback spine", "U", "spine", {"bl"}, r"^(?!.*(axe|hatchet|spear|dagger|stiletto|rapier|claws|shovel)).*(sword|sabre|cutlass|falchion|machete|knife|kukri|tanto|katana|cleaver)", None, 0, "after he blocks with it, their next swing is -1 (the teeth snag their edge); it saws through rope, wire or wood in a beat", C + "melee-and-shield-parts-day-57"),
 ("halfsword", "Half-sword grip", "U", "ricasso", {"bl", "pw"}, r"^(?!.*(axe|glaive|bardiche|staff|sledge|hammer|maul)).*(two-handed|greatsword|greatblade|claymore|zweihander|odachi)", None, 0, "choked up (free to switch): 3 swings a beat, not 2, each 3 HP less", C + "melee-and-shield-parts-day-57"),
 ("pistonhead", "Piston head", "R", "head", {"bt", "pw"}, r"sledge|thunder hammer|great ?(hammer|maul)|two-handed.*(hammer|maul)|(hammer|maul).*two-handed", None, 0, "a solid hit throws them ~3 m onto their back (nothing Ogryn-sized); 3 gas charges", C + "melee-and-shield-parts-day-57"),
 ("telehaft", "Telescoping haft", "U", "haft", {"bl", "bt", "pw"}, r"axe|hammer|mace|maul|pick\b", None, 0, "short: Handling +1, +2 to hide it; long: +1 on the first swing of a chain; free to switch, once a beat; a natural 1 folds it (a beat to lock it out again)", C + "melee-and-shield-parts-day-57"),
 ("quietfield", "Quiet field", "U", "field", {"pw"}, None, None, 0, "no glow or hum till it hits: +2 on the first swing at anyone who hasn't seen it lit", C + "melee-and-shield-parts-day-57"),
 ("muffler", "Muffler box", "U", "muffler", {"ch"}, None, None, 0, "heard at ~15 m, not across the field; -2 on Saw Lock's STR contest", C + "melee-and-shield-parts-day-57"),
 ("flashstrip", "Flash strip", "U", "face", {"sh"}, None, None, 0, "3 flashes a fight, each the beat's short move: everyone in front looking, within ~8 m, is -2 on their next roll", C + "melee-and-shield-parts-day-57"),
 ("breakplates", "Breakaway plates", "R", "face", {"sh"}, None, None, 0, "3 plates: each takes one whole hit that got past the shield from the front; gone, a smith bolts new ones on", C + "melee-and-shield-parts-day-57"),
 ("carbnotch", "Carbine notch", "U", "slot", {"sh"}, None, None, 0, "an SMG or a short carbine one-handed over the shield, at -2", C + "melee-and-shield-parts-day-57"),
 ("c_thruster", "Thruster", "R", "thruster", {"bl", "bt", "pw"}, r"sledge|thunder hammer|great ?(hammer|maul)|two-handed.*(hammer|maul)|(hammer|maul).*two-handed|great ?axe|two-handed.*axe|axe.*two-handed", None, 1, "lit: one swing that beat, and a block doesn't stop it, only a parry; then -2 on his next defence; 3 burns a can", C + "melee-and-shield-parts-day-57"),
 ("c_arcprongs", "Arc prongs", "R", "prongs", {"pw"}, None, None, 1, "a hit that lands also does half its damage to one more enemy within ~2 m; each time costs 3 swings of the cell", C + "melee-and-shield-parts-day-57"),
 ("c_palmlock", "Palm lock", "R", "palmlock", {"bl", "bt", "pw", "ch"}, NOGLOVE, None, 1, "anybody else who grips it: CON 13, or he drops it and loses his next beat", C + "melee-and-shield-parts-day-57"),
 # day 60 (the player's yes, one by one): 9 melee parts and 4 shield parts (attachments.md, Melee and shield parts, day 60)
 ("howlslots", "Howling slots", "U", "fuller", {"bl", "pw"}, r"^(?!.*\bork\b).*(sword|sabre|cutlass|falchion|scimitar|machete|axe)", None, 0, "everybody he puts Down with it moves that group's next break check one closer to breaking, 2 at the most; it can't be swung quietly", C + "melee-and-shield-parts-day-60"),
 ("tassel", "Horsehair tassel", "C", "tassel", {"bl", "pl", "pw"}, r"^(?!.*\bork\b).*(spear|trident|glaive|sword|sabre|cutlass|falchion|scimitar|katana)", None, 0, "+1 on his first swing at anybody who hasn't fought it yet that fight", C + "melee-and-shield-parts-day-60"),
 ("snaptip", "Snap tip", "U", "point", {"bl"}, r"^(?!.*\bork\b)(?!.*(throwing|mono-|needle|syringe|knuckle)).*(knife|dagger|dirk|stiletto|tanto)", None, 0, "when a hit gets through he can break the tip off in the wound: 5 HP at the end of every beat till they pull it out (their short move); the knife's AP is 2 less till a new tip's on (a minute, out of a fight); comes with 3 tips", C + "melee-and-shield-parts-day-60"),
 ("couplehilts", "Coupling hilts", "R", "link", {"bl", "pw"}, r"^(?!.*\bork\b).*(\bpair\b|\bpaired\b)", None, 0, "locked end to end he can answer 3 attackers a beat, not 2, and he's +1 to parry, but he loses the pair's extra swing; locking or splitting them is free, once a beat; the two blades have to match", C + "melee-and-shield-parts-day-60"),
 ("buttspike", "Butt spike", "C", "butt", {"pl", "bl", "bt", "ch", "st"}, r"^(?!.*\bork\b)(?!.*forge gate).*(spear|trident|glaive|bardiche|quarterstaff|\bstaff\b|\bstave\b|(danish|long|great|two-handed)[^,+]*\baxe|\baxe\b[^,+]*two-handed)", None, 0, "the first time he switches target in a chain it costs nothing: no -1, and no minus Handling", C + "melee-and-shield-parts-day-60"),
 ("stopbar", "Stop bar", "U", "lugs", {"pl", "bl"}, r"^(?!.*\bork\b).*(spear|trident|glaive)", None, 0, "a hit that gets through armour holds them on the end of it: no short move and no sprint next beat", C + "melee-and-shield-parts-day-60"),
 ("deadblow", "Dead-blow head", "U", "head", {"bt"}, r"^(?!.*\bork\b)(?!.*(shock|thunder|pernach|power)).*(hammer|mace|maul|sledge)", None, 0, "a block doesn't save them from the weight: they're -1 on their next roll", C + "melee-and-shield-parts-day-60"),
 ("shockcap", "Second capacitor", "R", "capacitor", {"bt"}, r"shock (maul|baton)", None, 0, "once a fight, called before the swing: a hit stuns for 2 beats, not 1, whatever armour's in the way; hit or miss, it doesn't stun at all the next beat", C + "melee-and-shield-parts-day-60"),
 ("fingerlock", "Finger lock", "R", "fingers", {"pw", "ch"}, r"^(?!.*\bork\b).*(power fist|power claw|chain glove)", None, 0, "a solid hit grabs them: they can't move away and they're -2 on everything till they beat him on STR (their main thing); his hand's full till he lets go", C + "melee-and-shield-parts-day-60"),
 ("catchrim", "Catching rim", "U", "rim", {"sh"}, r"^(?!.*(power shield|praesidium)).*shield", None, 0, "after he blocks with it, their next swing is -2", C + "melee-and-shield-parts-day-60"),
 ("groundspikes", "Ground spikes", "C", "stand", {"sh"}, r"^(?!.*(power shield|praesidium)).*shield", None, 0, "while it's planted nothing knocks him down or shoves him back: charges, blasts, thunder hammers, Ogryns", C + "melee-and-shield-parts-day-60"),
 ("magclamp", "Magazine clamp", "U", "rack", {"sh"}, r"^(?!.*(power shield|praesidium)).*shield", None, 0, "reloading a magazine-fed pistol behind it is only the short move, and he keeps the old magazine and its rounds", C + "melee-and-shield-parts-day-60"),
 ("smokerack", "Smoke rack", "U", "face", {"sh"}, r"^(?!.*(power shield|praesidium)).*shield", None, 0, "2 smoke pots, each the short move: a cloud ~8 m wide in front of him for 2 beats, as a smoke grenade; a new pot's 50 Thrones", C + "melee-and-shield-parts-day-60"),
 # day 60, the third batch (the player's yes): 8 melee parts, then 4 heretical ones
 ("knifering", "Knife ring", "U", "ring", {"bl", "pw"}, r"^(?!.*\bork\b)(?!.*(throwing|knuckle|needle|syringe|chain)).*(knife|dagger|dirk|stiletto|tanto)", None, 0, "he can hold and fire any gun, a two-handed one too, with the knife still in that hand; it can't cut while it hangs there, and flipping it back into his fist is free, so he can still stab or parry without putting the gun away", C + "pouches-and-melee-parts-the-third-batch-day-60"),
 ("ashcap", "Ash cap", "C", "pommel", {"bl", "bt", "pw"}, r"^(?!.*(\bork\b|two-handed|great|eviscerator|shovel|glaive|bardiche|sledge|headsman|quarterstaff|glove|fist|knuckle|claws|power claw|\bpair\b|danish|push axe|war axe|claymore|dadao|heavy scrap)).*", None, 0, "once a fight, for the short move, he throws ash in the eyes of somebody in front of him: they save on DEX against 13 to turn away, or they're -2 on their next roll; a visor, goggles or a gas mask stops it; refilled after the fight", C + "pouches-and-melee-parts-the-third-batch-day-60"),
 ("ballspring", "Ballistic spring", "R", "spring", {"bl"}, r"^(?!.*\bork\b)(?!.*(throwing|knuckle|needle|syringe)).*(knife|dagger|dirk|stiletto|tanto)", None, 0, "it fires the blade ~5 m: +2 to hit and +5 HP, and it makes no noise; after that it's an empty handle till he gets the blade back and pushes it in (his main thing)", C + "pouches-and-melee-parts-the-third-batch-day-60"),
 ("harpline", "Harpoon line", "U", "line", {"pl"}, r"^(?!.*\bork\b).*(spear|trident)", None, 0, "thrown ~15 m, it's back in his hand for the short move; if it got through armour he can drag them ~5 m toward him instead (his STR against theirs)", C + "pouches-and-melee-parts-the-third-batch-day-60"),
 ("platesplit", "Plate splitter", "U", "head", {"bl", "pw"}, r"^(?!.*\bork\b)(?!.*(forge ram|push axe)).*\baxe", None, 0, "a hit that gets through leaves the plate open: the next hit on them, by anybody, gets +2 AP", C + "pouches-and-melee-parts-the-third-batch-day-60"),
 ("blastcap", "Blasting cap", "R", "cap", {"bt"}, r"^(?!.*\bork\b)(?!.*(shock|thunder|pernach|power)).*(hammer|mace|maul|sledge)", None, 0, "the next solid hit sets it off: +4 AP and 10 more HP; one cap at a time, and screwing on a new one (50 Thrones) is the main thing; on a natural 1 it goes off by his hands: 10 HP", C + "pouches-and-melee-parts-the-third-batch-day-60"),
 ("quickbar", "Quick-change bar", "U", "bar", {"ch"}, r"^(?!.*(glove|\bork\b)).*", None, 0, "he carries a second set of teeth on a second bar: swapping them in a fight is only the main thing, not a job for a bench", C + "pouches-and-melee-parts-the-third-batch-day-60"),
 ("riposte", "Riposte field", "R", "field", {"pw"}, r"^(?!.*(fist|glove|claw|\bork\b)).*", None, 0, "once a beat, when he parries with it, the field jumps up their weapon: 10 HP, no roll, whatever they're wearing; it costs 5 swings of the cell", C + "pouches-and-melee-parts-the-third-batch-day-60"),
 ("c_skullchain", "Skull chain", "R", "pommel", {"bl", "bt", "pw", "ch"}, r"^(?!.*(\bork\b|two-handed|great|eviscerator|shovel|glaive|bardiche|sledge|headsman|quarterstaff|glove|fist|knuckle|claws|power claw|\bpair\b|danish|push axe|war axe|claymore|dadao|heavy scrap)).*", None, 1, "HERETICAL (Khorne). everybody he puts Down with it is +1 on his swings for the rest of the fight, +3 at the most; while there's an enemy in reach he can't back off or shoot; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps)", C + "pouches-and-melee-parts-the-third-batch-day-60"),
 ("c_flyhive", "Fly hive", "R", "pommel", {"bl", "bt", "pw", "ch"}, r"^(?!.*(\bork\b|two-handed|great|eviscerator|shovel|glaive|bardiche|sledge|headsman|quarterstaff|glove|fist|knuckle|claws|power claw|\bpair\b|danish|push axe|war axe|claymore|dadao|heavy scrap)).*", None, 1, "HERETICAL (Nurgle). every enemy within ~2 m of him is -2 on everything while he's holding it; the flies leave his own cult alone; a sealed helmet makes it -1, and fire kills them for the rest of the fight; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps)", C + "pouches-and-melee-parts-the-third-batch-day-60"),
 ("c_kissedge", "Kissing edge", "R", "edge", {"bl"}, r"^(?!.*\bork\b)(?!.*(throwing|scrap)).*", None, 1, "HERETICAL (Slaanesh). whoever it cuts saves on WIS against 13, or some part of them wants the next one: they're -2 to block, parry or dodge it; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps)", C + "pouches-and-melee-parts-the-third-batch-day-60"),
 ("c_watchstone", "Watching stone", "R", "pommel", {"bl", "pw", "st"}, r"^(?!.*\bork\b)(?!.*(glove|fist|claw)).*(sword|sabre|cutlass|falchion|scimitar|axe|\bstaff\b|\bstave\b)", None, 1, "HERETICAL (Tzeentch). it sees the blow coming and tells him where: once a fight he rolls one swing or one block, parry or dodge again and takes the better one; a d6 with it, and on a 1 it lied: he takes the worse one; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps)", C + "pouches-and-melee-parts-the-third-batch-day-60"),
]
# Simple parts any shop would carry (the player, day 56: 'a trigger, a stock, a grip, most of that stuff you would be able to find in a store'). They
# began as somebody's build; a plain one is a regular part now. Custom = a new mechanism, a new way of firing, or something heretical.
REGULAR = {"c_longbarrel", "c_hbarrel", "c_short", "c_flbarrel", "c_needlebarrel", "c_buffer", "c_slide", "c_recip", "c_hstock", "c_rig", "c_skelgrip", "c_stockmag",
           "c_shotstock", "c_medstock", "c_popgrip", "c_gripcover", "c_angled", "c_pushload", "c_box100", "c_dualmount", "c_hardgrip", "c_wristblade", "c_chguard", "c_cord", "c_teeth"}
A = [a[:7] + (0,) + a[8:] if a[0] in REGULAR else a for a in A]
KEYS = {a[0] for a in A}
# Heretical parts (day 56): only these leagues roll them. roll_enemy.py sets LEAGUE for each enemy; an ally never has one.
GODS = {"c_rapture": "slaanesh", "c_rotbarrel": "nurgle", "c_poxbells": "nurgle", "c_bloodcup": "khorne", "c_rotgland": "nurgle", "c_gravebone": "nurgle", "c_whisper": "tzeentch", "c_falselight": "tzeentch", "c_redleash": "khorne", "c_sweetthorn": "slaanesh", "c_blight": "nurgle", "c_skullchain": "khorne", "c_flyhive": "nurgle", "c_kissedge": "slaanesh", "c_watchstone": "tzeentch"}  # each belongs to a god (the player, day 56)
HERETICAL, HERETICS, LEAGUE, GODNOW = set(GODS), {"cultist", "traitor", "traitor_elite"}, None, None  # GODNOW: the group's god, if it has one: he only gets that god's
BLOCKS = {"c_intsupp": {"muzzle"},  # parts that fill a second slot (the full-barrel suppressor, day 48)
          "tapedknife": {"bayonet"},  # the taped knife: not with a bayonet fixed, and none fixed over it (day 52)
          "c_autotarget": {"laser"}}  # the scan-lock targeter takes the optic and the laser slot both (day 52)
# Parts whose second slot (BLOCKS) the gun must take too (day 52): the scan-lock targeter only goes on a gun with an optic
# AND a laser slot, so a gun that takes only some slots (SLOTLIMIT) has to take both.
NEEDS_BOTH = {"c_autotarget"}
# Parts that never share a gun (day 52): the hot-shot supercharger or the Mechanicus pattern hot-shot pack, one or the other.
# Day 60 (the player: 'make sure some things make sense'): a cell cradle takes no packs; one beam has no string to change; a burst cam or a
# limiter doesn't share a gun with a part that makes the string longer; a gun on a backpack has no pack to reload.
EXCLUDES = {"c_supercharge": {"a_mechpack"}, "c_cellcradle": {"a_mechpack", "a_eco"},
            "c_firecrystal": {"autocrystal", "repeater", "c_charger", "sear", "c_burst3", "c_twin", "c_windup", "c_charge"},
            "c_burst3": {"autocrystal", "repeater", "c_charger", "c_windup", "sear"},
            "limiter": {"c_superv", "c_windup", "sear"},
            "c_burstcam": {"sear", "c_select3", "c_slide", "c_stackcoil", "c_twohammer", "c_floatbolt"},
            "c_returnline": {"a_mechpack", "c_stockmag"}}
# Parts that open a second slot of a kind (day 52): the rail-clad handguard's side rail takes a second laser-slot part
# (a laser and a lumen, say; their bonuses stack). {part key: (the slot it doubles, the name of the second one)}
OPENS = {"railclad": ("laser", "laser2")}
# Custom parts that don't go in the gun roll, and why (shown on the sheet).
NOT_ROLLED = [
 ("Stinger's frame rails; Dace's top and bottom rails", "no rule of their own"),
 ("Sorel's and Six Bells' adjustable tube stocks", "they rule as the light rifle stock, which is on the list"),
 ("Ferro's matched fill", "it's matched to Ferro's own reclamator"),
 ("The Columnus magwell cut", "it takes Stinger's sticks: Tamsin's guns only"),
 ("The Frontier's plasteel tube springs", "no rule of their own"),
 ("Sorel's blacklight visor", "helm gear, not a gun part: the DM gives it to a tracker"),
 ("Varga's drop rig and harness lanyard", "jumper gear, not gun parts: the DM gives them to a jumper"),
]

# Guns with limited attachment slots (day 47): only these slots roll (special ammo always can).
SLOTLIMIT = [(re.compile(r"'ironside teapot'"), {"load", "mag", "muzzle", "stock", "tape", "under"}),  # homemade: no rails (day 56)
             (re.compile(r"'ironside seamstress'"), {"load", "mag", "muzzle", "stock", "tape", "under"}),  # homemade: no rails (day 56)
             (re.compile(r"'ironside hatpin'"), {"load", "mag", "tape"}),  # homemade: no rails (day 56)
             (re.compile(r"'solid poacher'"), {"load", "mag", "tape"}),  # homemade: no rails (day 56)
             (re.compile(r"'solid rattlecan'"), {"load", "muzzle", "stock", "tape", "under"}),  # homemade: no rails (day 56)
             (re.compile(r"'rampart ingot'"), {"load", "muzzle", "stock", "tape", "under"}),  # homemade: no rails (day 56)
             (re.compile(r"'solid ditty'"), {"load", "mag", "muzzle", "stock", "tape", "under"}),  # homemade: no rails (day 56)
             (re.compile(r"'ironside alleycat'"), {"load", "mag", "muzzle", "stock", "tape", "under"}),  # homemade: no rails (day 56)
             (re.compile(r"'solid deserter'"), {"load", "muzzle", "stock", "tape"}),  # homemade: no rails (day 56)
             (re.compile(r"'magnum blacksmith'"), {"load", "muzzle", "tape"}),  # homemade: no rails (day 56)
             (re.compile(r"rampart apprentice"), {"grip", "laser", "load", "muzzle", "optic", "tape"}),  # hand-made: nothing off another gun fits inside it (day 56)
             (re.compile(r"magnum orlock"), {"load"}),  # "no attachment slots at all: it is what it is"
             (re.compile(r"rampart relic"), {"load"}),  # nobody drills a relic (day 56)
             (re.compile(r"solid alpinist"), {a[3] for a in A} - {"under"}),  # the piton gun is under the barrel (day 56)
             (re.compile(r"magnum wedge"), {"muzzle", "grip", "sleeve", "mag", "trigger", "load", "tape"}),  # the lens and the wedge fill the rest (day 56)
             (re.compile(r"scorpion mk ii"), {"optic", "laser", "grip", "mag", "trigger", "load", "tape"}),  # the compact Scorpion (day 56)
             (re.compile(r"farmer's pump|three-shooter|harrow|trinity|holdout|cutpurse|kasr luger"), {"load", "tape"}),
             (re.compile(r"service stub pistol|steadfast"), {"load", "muzzle", "tape"}),
             (re.compile(r"turnstile"), {"optic", "under", "load", "tape"}),
             (re.compile(r"twinstack"), {"optic", "muzzle", "load", "tape"}),
             (re.compile(r"thresher"), {"optic", "laser", "under", "stock", "muzzle", "load", "tape"}),
             (re.compile(r"magistrate"), {"optic", "laser", "sleeve", "load", "tape"}),
             (re.compile(r"jackknife"), {"load"}),
             (re.compile(r"ironhound"), {"optic", "laser", "load", "tape"}),
             (re.compile(r"outrider"), {"laser", "muzzle", "load", "tape"}),
             (re.compile(r"siege ping"), {"trigger", "barrel", "grip", "sleeve", "load"}),  # internal mods only (day 48)
             (re.compile(r"siege hinge"), {"optic", "load", "tape"}),  # its sling is carry gear now (day 52)
             (re.compile(r"magnum gutter|grease gun"), {"load", "tape"}),
             (re.compile(r"hell complete"), {"load"}),  # a full setup: no attachments (day 48)  # scrap SMGs (day 48)
             (re.compile(r"magnum firebrand"), {"muzzle", "laser", "load", "tape"}),
             (re.compile(r"condemnor(?! boltgun)"), {"string", "bowsight"}),  # stakes, not arrows (day 48)  # the stockless lever shotgun (day 48)  # the line shotgun (day 48)  # the folding breacher: no slots (day 48)  # the officer's shell revolver (day 48)  # the drum auto-shotgun (day 48)  # over-under pump: optic and muzzles only (day 48)  # the revolving shotgun: optic and under-barrel only (day 48)
             (re.compile(r"breach latchkey"), {"laser", "sleeve", "load", "tape"}),  # the standoff breacher: no stock, the standoff is the muzzle (day 48)
             (re.compile(r"hell revolver"), {"optic", "laser", "load", "tape"})]  # top and bottom slots only (day 48)  # tape needs no slot
SKIP = re.compile(r"web pistol|bolt-pipe|rivet gun|harpoon|turret|gauntlet|hellstrike|flare|^'")
TYPES = [("bw", r"\b(recurve|compound|long|short|hunting)?\s?bow\b|crossbow"), ("pp", r"plasma pistol"), ("pg", r"plasma gun|plasma carbine|plasma repeater|plasma blaster|plasma smg"), ("bp", r"bolt pistol"),
         ("hv", r"heavy bolter|autocannon|lascannon|multi-laser"), ("hs", r"heavy belt stubber(?! pistol)|heavy stubber"), ("br", r"bolt marksman|boltgun|storm bolter|combi-flamer|combi-melta|combi-plasma|bolt carbine"),
         ("hf", r"hand flamer|wrist flamer"), ("fl", r"flamer|torch-thrower|promethium sprayer"), ("mg", r"meltagun|melta gun|multi-melta|inferno pistol|melta-cutter|improvised melta"),
         ("gl", r"grenade launcher"), ("mo", r"mortar"), ("np", r"needle pistol"), ("nr", r"needle rifle"),
         ("lr", r"shotlas|hell shotgun|las shotgun|hailstorm"), ("smg", r"submachine|machine pistol|rattler|\bsmg\b|\bpdw\b|grease gun|chain-fed autopistol"),
         ("lp", r"laspistol|las pistol|las-shot pistol|hellpistol|kasr luger|hell revolver"),
         ("sp", r"heavy belt stubber pistol|autopistol|revolver|stub pistol|service pistol|combi-pistol|stub automatic|hand cannon|boarding pistol|hammerfall|pipe pistol|three-shooter|burst pistol"),
         ("sg", r"shotgun|sawn-off|scattergun|nailer|ripper gun"),
         ("lr", r"lasgun|lascarbine|hellgun|long-las|las-box|las-lmg|volley gun|battery las"),
         ("sr", r"autogun|autorifle|stub rifle|lever-action|pipe rifle|hunting rifle|anti-materiel|battle rifle|break-action rifle|commissar's carbine|lieutenant's carbine|semi-auto carbine|bullpup autogun|marksman rifle(?!.*twinshot)|light machine gun|sniper rifle|heavy carbine")]
MTYPES = [("sh", r"shield"), ("pw", r"power (sword|axe|maul|knife|fist|mace|blade|odachi|claw)|(?<!scrap )thunder hammer|relic blade"),
          ("ch", r"chainsword|chain axe|chain-axe|chain knife|chain glaive|chain blade|eviscerator|chain glove|chain short-sword"),
          ("bl", r"knife|machete|cutlass|sabre|sword|cleaver|axe|shank|blade|stiletto|shovel|dagger|dirk|kukri|karambit|gladius|ninjato|falchion|scimitar|tiger claws|billhook|sickle|\bkama\b|\bsai\b|tanto|katana|wakizashi|bardiche|glaive|zweihander"),
          ("pl", r"\bspear\b(?!-gun)|(?<!solid )\btrident\b"),  # spears (day 60): only the parts that name them
          ("bt", r"club|maul|mace|hammer|flail|baton|prod|knuckle|girder|pick\b|pry-bar|crowbar|truncheon|cosh|morning star|pernach|\bbat\b|quarterstaff|claw-pole"),
          ("st", r"^(?!.*goad).*(\bstaff\b|\bstave\b)")]
BUILTIN = [("mag", r"cable pattern|kasr tether"), ("muzzle", r"cable pattern"), ("mount", r"range-finder"), ("optic", r"scope|sprinter|kasr lance|exemplar|cognis|kasr sentinel|kasr augur|hell complete|rampart longwatch"), ("mag", r"drum|100-shot box|kasr luger|hell revolver"),
           ("laser", r"kasr tether|cognis"), ("counter", r"exemplar"),
           ("muzzle", r"silenced|suppressed|breach hush"), ("bayonet", r"bayonet|krieg"), ("tripod", r"tripod"),
           ("barrel", r"heavy barrel|long barrel|long-barrel|stub barrel"), ("stock", r"folding stock"),
           ("load", r"arrows|mortar.*(smoke|krak)"),
           ("mgrip", r"pernach"), ("pommel", r"pernach"), ("stock", r"hailstorm|switchback|carousel"), ("under", r"breakwater|kasr augur|thunder' pattern|thunder pattern"), ("bayonet", r"solid stripper"), ("sleeve", r"magnum universal"), ("trigger", r"magnum centurion"), ("mag", r"lieutenant's carbine"),
           ("optic", r"rampart halberd|rampart dragoon|rampart overwatch"), ("mount", r"rampart halberd"), ("muzzle", r"breach latchkey"),
           ("stock", r"solid frost|breach cyclone"), ("cheek", r"solid frost"), ("guard", r"forge corsair")]  # the player's gun list, day 48: issued scopes, cans and built-in stocks  # the pernach's built-in ergo grip and banner (day 48)  # a kit that names its arrows has its load


# What comes on a gun for good (the player, day 56): a part's key from the list, or (name, slot, what it adds) for a plain one. It fills its
# slot and can't be taken off or swapped. The one list the roller, the sheet and the pages all read. Any other gun can still be given the part.
PERMANENT = {
 "Solid Serf": ["c_loosebolt"],
 "Solid Runt": ["foldstock"],
 "Solid Echo": ["c_twohammer"],
 "Solid Alpinist": ["c_piton", "c_downhill", "twinmags"],
 "Solid Tadpole": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing"), "c_frontej"],
 "Solid Regent": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing"), "acog"],
 "Solid Grunt": ["limiter", "c_longbarrel"],
 "Solid Cousin": ["twinmags", "c_bolthandle"],
 "Solid Harvester": ["bipod", ("75-round drum", "mag", "75 rounds; changing it takes the whole beat")],
 "Rampart Conscript": ["bayonet"],
 "Rampart Minute": ["c_slickbolt"],
 "Rampart Relic": ["c_silverbarrel", "c_bell"],
 "Rampart Angel": ["c_dropstock"],
 "Rampart Scout": ["acog", "hair"],
 "Rampart Huntsman": ["match", "roundsleeve"],
 "Rampart Farsight": ["c_cogitator"],
 "Rampart Tractor": ["c_loosebolt"],
 "Rampart Walker": ["c_walkcup"],
 "Ironside Gnat": ["pistolstock"],
 "Ironside Steady": ["foldstock"],
 "Ironside Broomhandle": ["pistolstock", "c_lanyard"],
 "Ironside Vesper": [("Integral barrel", "barrel", "the barrel and the silencer are one piece: nobody past ~3 m hears it"), ("Silenced to the end", "muzzle", "the silencer runs right to the tip: nothing else fits there")],
 "Ironside Duty": ["c_openslide"],
 "Magnum Constrictor": ["match"],
 "Magnum Sandhawk": ["c_accel"],
 "Breach Sickle": ["c_loosebolt"],
 "Breach Duckboard": ["polishedpump"],
 "Breach Cassette": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing"), "c_minecass"],
 "Kasr Prophet": ["c_burst3"],
 "Magnum Nettle": ["c_rotgland"],
 "Rampart Courier": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing"), "c_skelgrip"],
 "Magnum Leech": ["c_bloodcup", "c_gripblade"],
 "Breach Governess": ["c_deadtrue"],
 "Rampart Moonhare": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing"), "c_walkup"],
 "Ironside Ratcatcher": ["c_smokewell", "c_rattooth", "c_packlink"],
 "Solid Gambler": ["bayonet", "c_lunge"],
 "Rampart Gravedigger": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing"), "c_gravebone"],
 "Bastion Ninefold": ["c_falselight", "ergofg", ("One-piece stock", "grip", "part of the body: nothing else fits there")],
 "Siege Murmur": ["c_whisper"],
 "Bastion Dirge": ["c_overfuse"],
 "Siege Firefly": ["c_shatter", "c_hbarrel"],
 "Bastion Voltaic Snare": ["c_stakerack"],
 "Siege Thunderhead": [("60-round drum", "mag", "60 rounds; changing it takes the whole beat"), "c_windup", "c_arccoil"],
 "Rampart Rapier": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing"), "hair"],
 "Magnum Rosary": ["c_dancer"],
 "Solid Gilder": ["handstop", "c_snarespool"],
 "Ironside Shrike": ["c_floatbolt", ("Collapsible stock", "stock", "folded, Handling +1; extended, +1 on aimed shots; switching is free")],
 "Breach Hound": ["duckbill", "shellsleeve", ("One-piece stock", "stock", "part of the body: nothing else fits there"), ("One-piece grip", "grip", "cut from the same piece as the body: nothing else fits there")],
 "Siege Judgement": ["c_chargecoil", ("One-piece stock", "stock", "part of the body: nothing else fits there"), ("One-piece grip", "grip", "cut from the same piece as the body: nothing else fits there")],
 "Solid Kettle": ["c_gyro"],
 "Rampart Hemstitch": ["limiter", "ergofg"],
 "Kasr Current": ["focuslens", "tacstock"],
 "Kasr Crescendo": ["c_windup", "bipod", "tacstock"],
 "Ironside Lynx": ["c_burstcam", ("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing"), ("One-piece grip", "grip", "cut from the same piece as the body: nothing else fits there")],
 "Hell Warbrand": ["c_windup", "c_cellcradle", ("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing"), ("One-piece grip", "grip", "cut from the same piece as the body: nothing else fits there")],
 "Ironside Flank": [("Folding foregrip", "under", "+1 on the first shot of every string"), "c_brass"],
 "Rampart Picket": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing"), "cheekweld", "acog"],
 "Magnum Hushpuppy": ["suppressor", "holo"],
 "Breach Bruiser": ["c_gripblade", ("5-shell drum", "mag", "5 shells, and nothing else fits there")],
 "Solid Barb": ["c_furnace", ("Twin blades", "bayonet", "two blades under the barrel: a medium blade in melee")],
 "Magnum Adjutant": ["knucklebow"],
 "Magnum Legend": ["c_deadtrue", "holo"],
 "Rampart Triad": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing"), "c_walkup", "acog"],
 "Ironside Mirage": ["c_blur", ("Collapsible stock", "stock", "folded, Handling +1; extended, +1 on aimed shots; switching is free")],
 "Magnum Wedge": ["c_bender"],
 "Breach Thunderclap": ["c_twinlift", ("Twin barrels", "barrel", "one shell down each, both at once: nothing else fits on two barrels"), "tacstock"],
 "Solid Drumfire": [("72-round drum", "mag", "72 rounds; changing it takes the whole beat"), ("One-piece stock", "stock", "part of the body: nothing else fits there"), ("One-piece grip", "grip", "cut from the same piece as the stock: nothing else fits there")],
 "Ironside Whisper": [("Integral barrel", "barrel", "the barrel and the silencer are one piece: not heard past ~10 m"), ("Silenced to the end", "muzzle", "the silencer runs right to the tip: nothing else fits there")],
 "Silenced stub pistol": ["silencer"],
 "Magnum Macragge": [("Laser and lumen", "laser", "+1 from the hip inside ~20 m, or +1 after a swap inside ~30 m; a light too"), ("Compensator", "muzzle", "a miss in a string gives no -1")],
 "Breach Sweeper": [("Duckbill", "muzzle", "the pellets spread flat: up to 3 people standing side by side"), ("One-piece stock", "stock", "part of the body: nothing else fits there")],
 "Breach Switchback": [("Skeleton stock", "stock", "+1 on quick-draws")],
 "Breach Thresher": [("30-round drum", "mag", "30 shells; a reload takes the whole beat")],
 "Breach Longshot": [("Long barrel", "barrel", "the close blast reaches ~20 m; range half as far again")],
 "Breach Carousel": [("Bullpup body", "stock", "short and tight: Handling +1")],
 "Breach Breakwater": [("Bayonet", "under", "always fixed: a spear thrust in melee; Bayonet Charge"), "lumen"],
 "Magnum Universal": [("Ghost-ring sights", "iron sights", "+1 on shots inside ~15 m; an optic still fits above them"), "sleeve"],
 "Magnum Centurion": ["hair"],
 "Magnum Shade": [("Integral barrel", "barrel", "the barrel and the silencer are one piece: not heard past ~10 m; 1 less recoil"), ("Silenced to the end", "muzzle", "the silencer runs right to the tip: nothing else fits there")],
 "Solid Stripper": ["bayonet"],
 "Solid Frost": [("Folding stock", "stock", "folded, +1 on quick-draws"), ("Cheek rest", "cheek", "+1 on aimed shots with an optic")],
 "Rampart Longwatch": [("Scope", "optic", "+2 on aimed shots past ~60 m")],
 "Rampart Halberd": [("Fire-control scope", "optic", "1x: +1 on aimed shots inside ~30 m; 7x: +2 past it"), ("Range-finder", "mount", "it's in the scope: +1 more past ~30 m")],
 "Rampart Dragoon": [("4x scope", "optic", "+1 on aimed shots past ~30 m, no close penalty")],
 "Rampart Overwatch": ["tele"],
 "Breach Hush": [("Full suppressor", "muzzle", "not heard past ~10 m")],
 "Breach Cyclone": [("Collapsible stock", "stock", "folded, Handling +1; extended, +1 on aimed shots; switching is free")],
 "Breach Latchkey": [("Standoff", "muzzle", "pressed to a lock or a hinge, one shot opens it, no roll")],
 "Siege Longreach": [("Scope", "optic", "+2 on aimed shots past ~60 m")],
 "Kasr Lance": [("Scope", "optic", "+2 on aimed shots past ~30 m")],
 "Lasgun, Krieg pattern": [("Fixed bayonet", "bayonet", "always fixed: a spear thrust in melee, and +1 on a charge"), ("Stock pack slot", "stockmag", "the first reload each fight costs nothing")],
 "Kasr Sentinel": [("Scope", "optic", "+1 on aimed shots")],
 "Kasr Augur": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing"), ("Optic", "optic", "+1 on aimed shots"), ("Folding foregrip", "under", "+1 on the first shot of every string")],
 "Hell Complete": [("Sight", "optic", "+1 on aimed shots"), ("Grip", "grip", "+1 on the first shot of every string")],
 "Kasr Hailstorm": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing"), ("Spare-pack holder", "stockmag", "a spare pack clips on, and swapping to it is only the short move")],
 "Kasr Tether": ["laser", ("Belt cord", "mag", "no pack slot: a short cord runs to one las pack on his belt")],
 "Hell Sixfold": [("Belt cord", "mag", "no pack slot: a cord runs to a belt pack or a backpack")],
 "Magnum Warrant": [("50-round drum", "mag", "50 rounds, in a flared well: a reload is only the short move")],
 "Lasgun, Ryza Mechanicus cable pattern": [("Cable socket", "mag", "no pack slot: it only runs off a las backpack cell"), ("Muzzle brake", "muzzle", "one piece with the barrel: a miss in a string costs no -1")],
 "Kasr Luger": [("Hair trigger", "trigger", "+1 on the first shot of every string"), ("Belt cord", "mag", "no magazine well: a short cord runs to a las pack on his belt")],
 "Hell Cognis": [("Verifying laser", "laser", "it checks what the locator sees"), ("Auto-locator and laser", "optic", "+5 on every shot; a raw 1-3 on the first shot of a string shorts it")],
 "Kasr Sprinter": [("3x sight", "optic", "+1 on aimed shots, 20 to 60 m")],
 "Kasr Exemplar": [("Round counter", "counter", "he always knows his shots: never caught empty"), ("3x scope", "optic", "+2 on aimed shots past ~15 m; -1 on hip shots inside ~10 m"), ("Better crystal", "crystal", "gets through reinforced flak")],
 "Solid Thunder": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing"), ("Scrap launcher", "under", "one pipe-bomb to ~40 m; refilling it is the beat's main thing")],
 "Ironside Magpie": ["c_magpiewell"],
 "Ironside Seesaw": [("Twin barrels", "barrel", "when it jams only one of them does, and he keeps firing half strings on the other"), ("One-piece stock", "stock", "part of the body: nothing else fits there"), ("One-piece grip", "grip", "cut from the same piece as the body: nothing else fits there")],
 "Ironside Samovar": [("Sealed cylinder", "action", "a silencer works on it, and on no other revolver")],
 "Magnum Colonel": [("Top-break ejector", "action", "it breaks open and throws its empties over his shoulder: with a speedloader, all six go in with the short move")],
 "Solid Chameleon": [("Swap-out receiver", "action", "out of a fight, ten minutes and the parts in its case make it a carbine (Handling +2, strings of 6), a rifle (+1 aimed, strings of 5) or a belt gun (100-round belt, strings of 9, Handling -2, Pinned Fire)")],
 "Solid Kennel": [("Four barrels", "barrel", "inside ~10 m a hit rolls its damage twice")],
 "Breach Trefoil": [("Three barrels", "barrel", "he loads each one with whatever he likes and picks which he fires")],
 "Breach Coachman": [("Both-barrel trigger", "trigger", "one pull fires both: one roll, + 10 damage inside ~10 m; under STR 30 the kick stumbles him: -1 on everything next beat")],
 "Siege Elephant": [("Two barrels, two triggers", "barrel", "the second shot has no recoil")],
 "Ironside Helix": [("64-round coil", "under", "64 rounds in a tube under the barrel; it's the magazine too")],
 "Ironside Burper": [("71-round drum", "mag", "71 rounds before a reload; changing it takes the whole beat, standing still")],
 "Ironside Hopper": [("100-round screw magazine", "mag", "100 rounds in a screw along the top; changing it takes 2 whole beats")],
 "Magnum Typewriter": [("50-round drum", "mag", "50 rounds; changing it takes the whole beat")],
 "Rampart Platter": [("47-round pan", "mag", "it sits on top like a dinner plate; changing it takes the whole beat")],
 "Sol Furnace": [("One-piece stock", "stock", "part of the body: nothing else fits there")],
 "Throne Inquest": [("Stake crossbow", "mount", "one stake on top: firing it is the beat's main thing, loading the next is the short move; a hit on a psyker does 10 more HP and stops his powers next beat")],
 "Solid Trident": [("Bolt barrel", "under", "one bolt round, loaded by hand: it hits like a boltgun, at -1, and ends his shots for that beat")],
 "Combi-flamer": [("Flamer", "under", "one flamer gout, then it's empty")],
 "Combi-melta": [("Meltagun", "under", "one meltagun shot, then it's empty")],
 "Combi-plasma": [("Plasma gun", "under", "two plasma shots, then it's empty")],
 "Graia": [("Folding bipod", "under", "set down, it suppresses: the target takes -2 on its shots")],
 "Siege Rattler": [("Bipod", "under", "set down, it hardly kicks")],
 "Siege Breaker": [("Bipod", "under", "set down there's no penalty; without it, -3")],
 "Bastion Highcrag": ["ergofg", "c_flatshot"],
 "Siege Burden": ["c_stackbreech"],
 "Rampart Orphan": ["c_arccoil"],
 "Rampart Redhand": ["bayonet", "c_redleash", "c_bloodcup"],
 "Magnum Bramble": ["c_sweetthorn"],
 "Ironside Stampede": ["c_windup"],
 "Magnum Squall": ["c_partnerclip"],
 "Requiem": ["c_revtrigger", "c_cautery"],
 "Ironside Galvan": ["c_kinetic"],
 "Ironside Glutton": ["ergofg", "c_hungry"],
 "Rampart Wake": ["c_tally"],
 "Solid Firstborn": ["c_quickpins"],
 "Bastion Blightmother": ["ergofg", "c_blight"],
 "Solid Garrison": ["foldstock"],
 "Breach Gavel": ["c_deadtrue"],
 "Solid Valhalla": ["c_hbarrel", "tacstock"],
 "Solid Overture": ["c_short", ("Collapsible stock", "stock", "folded, Handling +1; extended, +1 on aimed shots; switching is free")],
 "Rampart Leftarm": ["foldstock", "c_quickpins", "c_gasreg"],
 "Rampart Plunge": [("The Super V", "action", "the bolt drops down instead of coming back at him: it's why it kicks 1, not 3"), ("50-round drum", "mag", "50 rounds; changing it takes the whole beat")],
 "Ironside Hermit": ["c_carbframe", ("Folding foregrip", "under", "+1 on the first shot of every string")],
 "Bastion Handful": [("Arming pin", "feeder", "a grenade won't go off within ~5 m of him: it just hits like a club"), ("Wire stock", "stock", "+1 on aimed shots")],
 "Ironside Tiptoe": ["gripsafety", "ergofg", "foldstock"],
 "Ironside Bronco": ["ergofg"],
 "Rampart Carom": ["c_banksight", ("Collapsible stock", "stock", "folded, Handling +1; extended, +1 on aimed shots; switching is free")],
 "Magnum Tithe": ["c_titheneedle"],
 "Magnum Velvet": ["c_stackcoil"],
 "Ironside Argus": ["c_foureye", "shockcoil"],
 "Breach Foreman": [("Rifle lower", "action", "an autogun's stock, grip, trigger and magazine well: whatever fits an autogun there fits this")],
 "Ironside Lunchbox": [("Flick-open frame", "stock", "folded, it's a flat box the size of a lunch tin: +4 to keep it hidden; one shake and it's a gun, as part of the draw")],
 "Solid Hipshot": ["var6", ("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing"), ("One-piece grip", "grip", "cut from the same piece as the body: nothing else fits there")],
 "Kasr Plotter": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing"), ("One-piece stock", "grip", "part of the body: nothing else fits there")],
 "Solid Hive": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing")],
 "Solid Viper": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing")],
 "Solid Dynasty": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing")],
 "Recon lascarbine, folding stock": ["foldstock"],
 "Lasgun, Mezoa 'Lucius' long-barrel": ["c_longbarrel"],
 "Lasgun, Mars pattern": ["focuslens"],
 "Long-las, Mezoa": [("Scope", "optic", "+2 on aimed shots past ~60 m")],
 "Lasgun, Accatran Mk XIV": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing")],
 "Kasr Volt": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing"), "c_kinetic"],
 "Kasr Clarion": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing")],
 "Breach Squire": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing")],
 "Siege Ursa": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing")],
 "Kasr Mandate": ["c_mitehive", "extlas", ("One-piece stock", "stock", "part of the body: nothing else fits there"), ("One-piece grip", "grip", "cut from the same piece as the stock: nothing else fits there")],
 "Rampart Apprentice": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing"), ("One-piece grip", "grip", "cut from the same piece as the body: nothing else fits there")],
 "Breach Metronome": [("Collapsible stock", "stock", "folded, Handling +1; extended, +1 on aimed shots; switching is free")],
 "Rampart Flatiron": [("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing"), ("One-piece grip", "grip", "cut from the same piece as the body: nothing else fits there")],
 "Rampart Yeoman": ["bipod"],
 "Hell Daybreak": ["c_generator", "c_cellcradle", ("Open barrel", "barrel", "it sits bare between two slabs of steel: nothing else fits there"), ("Open jaws", "muzzle", "the slabs stick out past the barrel: nothing fits on the end")],
 "Solid Stray": ["c_secondmouth"],
 "Kasr Kindler": ["c_firecrystal"],
 "Hell Tinker": ["c_returnline"],
 "Ironside Bellona Mk I": ["rakedfg"],
 "Magnum Bellona Mk II": ["rakedfg"],
 "Kasr Crowbar": ["masterkey", ("Bullpup body", "stock", "short and tight: Handling +1; a fresh magazine always takes the main thing"), ("One-piece grip", "grip", "cut from the same piece as the body: nothing else fits there")],
 "Kasr Wellspring": ["c_trickle"],
 "Ironside Stutter": ["c_burstcam", ("Collapsible stock", "stock", "folded, Handling +1; extended, +1 on aimed shots; switching is free")],
 "Magnum Ruckus": [("Collapsible stock", "stock", "folded, Handling +1; extended, +1 on aimed shots; switching is free"), "knucklebow"],
 "Solid Quickstep": ["c_burstcam"],
 "Ironside Encore": [("The Super V", "action", "the bolt drops down instead of coming back at him: it's why a string of nine only kicks 2")],
 "Ironside Hatpin": [("Integral barrel", "barrel", "the barrel and the silencer are one piece: not heard past ~10 m"), ("Silenced to the end", "muzzle", "the silencer runs right to the tip: nothing else fits there")],
 "Solid Poacher": ["c_burstcam"],
 "Solid Ditty": ["limiter"],
}
BARE = {"combi-flamer", "combi-melta", "combi-plasma", "silenced stub pistol", "lasgun, krieg pattern", "lasgun, accatran mk xiv", "lasgun, ryza mechanicus cable pattern", "recon lascarbine, folding stock", "lasgun, mezoa 'lucius' long-barrel", "lasgun, mars pattern", "long-las, mezoa"}  # names with no 'Pattern' in quotes
SLOTNAME = {"optic": "optic", "mount": "second sight", "laser": "laser", "muzzle": "muzzle", "barrel": "barrel", "under": "under-barrel", "bayonet": "bayonet",
            "stock": "stock", "stockmag": "stock", "grip": "grip", "sleeve": "grip wrap", "mag": "magazine", "trigger": "trigger", "limiter": "trigger group", "counter": "breech",
            "siderail": "side rail", "action": "action", "selector": "switch", "bolt": "bolt", "slide": "slide", "coil": "coil", "feeder": "feed", "string": "string", "bowsight": "sight", "tracker": "tracker", "cord": "lanyard", "lug": "bayonet lug", "saddle": "side of the stock", "handguard": "handguard", "housing": "motor", "pins": "takedown pins", "gas": "gas system", "heatguard": "motor guard", "mselector": "second trigger", "generator": "inside the gun", "holster": "holster", "saddle": "side of the stock", "arc": "sight dial", "cheek": "cheek rest", "hiltgun": "hilt", "spine": "back of the blade", "ricasso": "above the guard", "face": "shield face", "palmlock": "grip", "fuller": "cut in the blade", "tassel": "behind the blade", "link": "pommels", "butt": "butt", "lugs": "behind the head", "capacitor": "inside the head", "fingers": "fingers", "rack": "inside the shield", "stand": "bottom edge", "point": "point", "rim": "rim", "head": "head", "ring": "end of the grip", "spring": "inside the grip", "line": "line", "cap": "hammer face", "bar": "bar", "field": "field", "edge": "edge", "pommel": "pommel"}
MAIN_SLOTS = ("optic", "mount", "laser", "muzzle", "barrel", "under", "bayonet", "stock", "grip", "mag", "trigger", "string", "bowsight", "tracker")  # the ones a gun's stats list
ROW = {a[0]: a for a in A}


# WHAT MAKES SENSE ON WHAT (the player, day 60). How a gun is loaded and fired, off its own entry; then the parts that are nonsense on it, and
# why. fits() is the one answer to "can this part go on this gun": the roller, the open slots, the workbench and the new-gun skill all ask it.
HOW = {k: re.compile(v) for k, v in {
    "las_smg": r"las-smg|las machine pistol|las bullpup smg|kasr (wasp|volt|crowbar|current|sterl)",
    "wheel": r"revolver(?!-drum)|hand cannon(?!.*slugga)|hammerfall|turnstile|six shoota|magnum six\b",
    "lever": r"\blever|ironside frontier|breach outrider|breach governess|solid deserter|rampart wake",
    "bolt": r"bolt-action|hunting rifle|hunting stub rifle|solid stag|siege (breaker|judgement|burden|murmur)|sniper rifle|pipe rifle|ironside vesper",
    "break": r"break-action|sawn-off|double-barrel|coachman|trefoil|siege hinge|rampart ingot|breach gavel|siege elephant|boarding pistol|junk shotgun|'scattergun'|boomstikk|pipe pistol|nailer|heavy pipe rifle|cutpurse",
    "pump": r"\bpump\b|mainstay|duckboard|harrow|thunderclap|twinstack|carousel|ironclad|breakwater|jackknife|ironhound",
    "clip": r"solid stripper|rampart relic|broomhandle|siege ping|solid stag|huntsman|rampart conscript|hunting (stub )?rifle(?!.*rampart scout)|pipe rifle",
    "belt": r"solid (simoom|reaper)|rampart (tractor|zipper)",
    "boxgun": r"ripper|drum|thresher|longshot|breach (hush|squire|foreman|bruiser|sickle|cassette|metronome|triplet)|box-fed",
    "boxbelt": r"siege (firefly|thunderhead)|with drum",
    "burst": r"\bburst\b|accatran mk vi\b|solid (trice|quickstep|poacher|grunt|ditty)|magnum leech|ironside (lynx|stutter)|rampart (redhand|rapier|triad)",
    "fast": r"kasr (volt|clarion|crowbar|rain|crescendo|wellspring|mandate|swarm|wasp)|volley gun",
    "slow": r"helbore",
    "slug": r"slug shotgun|breach (gavel|governess)",
    "many": r"twin-barrel|double-barrel|double pattern|triple-barrel|four-barrel|over-under|coachman|trefoil|gavel|twinstack|thunderclap|elephant|kennel|hydra|seesaw|spinner|breach triplet|boarding pistol|junk shotgun",
    "stubby": r"sawn-off|shotgun pistol",
    "bullpup": r"bullpup|hailstorm|kasr (clarion|augur|plotter|volt|crowbar)|hell warbrand",
    "shellpistol": r"boarding pistol|shot-revolver|breach magistrate",
    "nails": r"nailer",
    "corded": r"cable pattern|kasr tether|hell tinker|backpack",
    "worn": r"power claw",
}.items()}
SHELL_LOADS = {"a_manstopper", "a_dragon", "a_hellshell"}
BULLET_LOADS = {"a_hp", "a_ap", "a_hv", "a_flat", "a_cap"}
MAG_PARTS = {"extmag", "drum", "twinmags", "c_smokewell", "c_partnerclip", "c_box100"}
SELF_LOADERS = {"c_floatbolt", "c_frontej", "c_gasreg", "c_burstcam", "c_stackcoil", "limiter", "c_twohammer", "c_windup", "c_slide", "c_openslide", "sear"}
NEVER = [  # (the parts, how the gun works, why not)
    (MAG_PARTS, {"wheel", "lever", "break", "pump", "clip", "belt"}, "it has no magazine to swap"),
    (SELF_LOADERS, {"wheel", "lever", "bolt", "break", "pump"}, "his hand works the action, so there's nothing in there to speed up or slow down"),
    ({"c_loosebolt", "c_bolthandle", "c_brass"}, {"wheel", "break"}, "no bolt, and nothing thrown on the floor"),
    ({"silencer", "suppressor", "c_intsupp"}, {"wheel"}, "the noise gets out round the cylinder"),
    ({"silencer", "suppressor", "c_intsupp", "duckbill"}, {"many"}, "it goes on one barrel, and there's more than one"),
    ({"duckbill", "sglong"}, {"slug"}, "a slug doesn't spread"),
    ({"shellsleeve"}, {"boxgun"}, "loose shells don't go in a box or a drum"),
    ({"cheek", "cheekweld", "shellsleeve"}, {"stubby"}, "there's no stock to put it on"),
    ({"c_stockmag"}, {"bullpup"}, "the works are in the stock"),
    ({"c_cellcradle"}, {"bullpup"}, "the cell sits behind his hand, so it's fewer shots and no quicker"),
    ({"c_burstcam", "limiter", "c_burst3"}, {"burst"}, "it fires bursts as it is"),
    ({"c_charger", "repeater"}, {"fast"}, "it's faster than that already"),
    ({"c_charger", "repeater", "autocrystal", "sear", "c_burst3", "c_twin", "c_charge", "c_chargehold", "c_firecrystal", "a_hotshot"}, {"slow"}, "it's one big shot, and that's the gun"),
    (BULLET_LOADS | {"c_rotgland"}, {"shellpistol"}, "it fires shells, not bullets"),
    (SHELL_LOADS, {"nails"}, "it fires nails"),
    ({"c_twintray", "feedchute", "c_openbolt"}, {"boxbelt"}, "the belt's shut up in a box"),
    ({"a_hotshot", "a_eco", "a_mechpack", "c_stockmag", "c_cellcradle"}, {"corded"}, "it runs off a cord, not a pack"),
    ({"spikepommel", "c_cord", "fuller"}, {"worn"}, "it's worn on the hand: no pommel, and no one blade to cut a groove in"),
]


@functools.lru_cache(None)
def how(src):
    """How this gun is loaded and fired: {'wheel', 'lever', ...}."""
    return {k for k, rx in HOW.items() if rx.search(src)}


def now(src, have):
    """The gun as it is now: a las gun with the hot-shot conversion on it is a hot-shot gun, for every part after that."""
    return src + " (hot-shot)" if "a_hotshot" in have and "hot-shot" not in src else src


def why_not(a, gtype, src):
    """Why this part can't go on this gun, or None if it can. Slots, gods and what's on it already are asked elsewhere."""
    h, kinds = how(src), a[4]
    if "las_smg" in h and gtype == "smg":  # a las gun that's an SMG: SMG furniture and las works, never bullet parts
        if not (("smg" in kinds and kinds & {"lp", "lr"}) or kinds <= {"lp", "lr"}):
            return "it's a las gun: no bullets, no kick, no bang"
    elif "shellpistol" in h and a[0] in SHELL_LOADS:
        pass
    elif gtype not in kinds:
        return "wrong kind of gun"
    if a[5] is not None and not re.search(a[5], src):
        return "not on this one"
    return next((why for parts, ways, why in NEVER if a[0] in parts and ways & h), None)


def fits(a, gtype, src):
    """True if this part makes sense on this gun at all."""
    k = (a[0], gtype, src)
    if k not in _FIT:
        _FIT[k] = why_not(a, gtype, src) is None
    return _FIT[k]


_FIT = {}


@functools.lru_cache(None)
def limits(src):
    """The slots a gun with few slots takes (SLOTLIMIT), one set for each rule on it."""
    return [ok for rx, ok in SLOTLIMIT if rx.search(src)]


@functools.lru_cache(None)
def _perm_keys(text):
    """The keys of the real parts a gun comes with for good (its own shape has no key)."""
    low = text.lower()
    return {p for gun, ps in PERMANENT.items() for p in ps if isinstance(p, str) and (gun.lower() if gun.lower() in BARE else f"'{gun.lower()}'") in low}


def perm_keys(text):
    return set(_perm_keys(text))


def pack_for(src, have=()):
    """What a las or hell gun eats (the player, day 60): las packs; hot-shot packs once it's converted (or it's a Hell gun); las cells
    with a cell cradle; hell cells with both. None = it runs off a backpack, so there's nothing to carry spare."""
    have = set(have) | perm_keys(src)
    if "c_returnline" in have or re.search(r"cable pattern", src):
        return None
    hot = "a_hotshot" in have or bool(re.search(r"\bhell\b|hellgun|hellpistol|hot-shot|volley", src))
    return ("hell " if hot else "las ") + "cell" if "c_cellcradle" in have else "hot-shot pack" if hot else "las pack"


def named(n, k=''):
    """A card's name and kind as one gun the roller can read: ('Hell Daybreak', 'Hellpistol, built like a revolver') is
    "Hellpistol, 'Hell Daybreak' built like a revolver". With the name last it read as two guns (day 60)."""
    head, _, rest = k.partition(", ")
    return f"{head}, '{n}'" + (f" {rest}" if rest else "") if k else n


def permanent(text):
    """[(gun, [(part, slot, what it adds)])] for every gun in this text that comes with something fitted for good."""
    low, out = text.lower(), []
    for gun, parts in PERMANENT.items():
        k = gun.lower()
        if (k if k in BARE else f"'{k}'") in low:
            out.append((gun, [(ROW[p][1], ROW[p][3], ROW[p][8]) if isinstance(p, str) else p for p in parts]))
    return out


def built_in(text):
    """The ++ BUILT IN line for a kit, or ''."""
    return " || ".join(f"{gun}: " + "; ".join(f"{n} ({SLOTNAME.get(sl, sl)}): {ru}" for n, sl, ru in parts) for gun, parts in permanent(text))


def open_slots(text):
    """The main slots a gun has free (its stats list them): what fits its kind, less what's built in and what its own rule shuts."""
    ws = [w for w in guns_in(text) if w[0] not in MELEE and w[0] != "sh"]
    if not ws:
        return []
    t, label, n, taken, src = ws[0]
    return [sl for sl in MAIN_SLOTS if sl not in taken and all(sl in ok for rx, ok in SLOTLIMIT if rx.search(src))
            and any(a[3] == sl and fits(a, t, src) for a in A)]


# Guns and blades that take no attachments (the SKIP guns, and blades the melee types miss): no slots, but each can be an
# Icon or take a finish (the player, day 52). guns_in(text, odd=True) lists them, as type None.
ODD = re.compile(r"rivet gun|harpoon|bolt-pipe|web pistol|flare (?:gun|pistol)|shuriken|throwing star|knives|spear|(?<!solid )trident|"
                 r"entrenching tool|\bjian\b|zappa")


def guns_in(text, odd=False):
    """The weapons in a kit string, in order: [(type, label, count, builtins, src)]. odd: the no-slot ones too (type None)."""
    out = []
    for chunk in text.split(" | "):
        for piece in chunk.split(" + "):
            found = []
            for sub in piece.split(" and "):
                for frag in sub.split(", "):  # one weapon per fragment; turrets, odd scrap guns, 'X' pattern skipped
                    low = re.sub(r"^.*?: ", "", frag.lower())
                    if SKIP.search(low):
                        if odd and ODD.search(low):
                            found.append((None, frag))
                        continue
                    t = next((t for t, p in TYPES if re.search(p, low)), None) or \
                        next((t for t, p in MTYPES if re.search(p, low) and "bayonet" not in low), None)
                    if t or (odd and ODD.search(low)):
                        found.append((t, frag))
            real = sum(1 for t, sub in found if t)  # the odd ones don't change a real weapon's src
            for t, sub in found:
                src = (piece if real == 1 else sub).lower()
                taken = {s for s, p in BUILTIN if re.search(p, src)} | {sl for g, ps in permanent(src) for nm, sl, ru in ps}
                label = re.sub(r"^.*?: ", "", sub).split(",")[0].split(" (")[0].split(" with ")[0].strip()
                label = re.sub(r"^(two|a|an) ", "", label)
                n = 2 if re.search(r"\btwo\s", sub.lower()) else 1  # 'two pistols', not a two-man team
                out.append((t, label, n, taken, src))
    return out


def fitted(taken, src):
    """What a gun starts with: (slots its own parts fill, parts it has)."""
    taken, have = set(taken), perm_keys(src)  # what it comes with counts (day 60): a pin for its hair trigger, a second laser for its rail
    if "optic" in taken and re.search(r"scope|sprinter|kasr lance", src):
        have.add("scope")
    return taken, have


def free_slot(a, taken, have):
    """The free slot this part would fill: its own, or the second one a fitted part opens (OPENS, day 52); None if neither."""
    if a[3] not in taken:
        return a[3]
    return next((second for k, (slot, second) in OPENS.items() if k in have and slot == a[3] and second not in taken), None)


def slots_needed(a):
    """The slots a gun must take for this part (SLOTLIMIT): its own, and its second one for NEEDS_BOTH (day 52)."""
    return {a[3]} | (BLOCKS[a[0]] if a[0] in NEEDS_BOTH else set())


def clashes(a, have):
    """True if this part can't share the gun with one already on it (EXCLUDES, either way round; day 52)."""
    return bool(EXCLUDES.get(a[0], set()) & have) or any(a[0] in v for k, v in EXCLUDES.items() if k in have)


RELOAD_SLOTS = {"mag", "stockmag", "feeder", "saddle"}  # no use on an ork gun: orks never reload (the player, day 55)


def heretic_ok(god):
    """True if this enemy could have a thing of this god's: a heretic, of that god or of no one god."""
    return LEAGUE in HERETICS and GODNOW in (None, "undivided", god)


def gods_on(src, have):
    """The god (or none) a gun belongs to: what's built into it and what it has been given."""
    low = src.lower()
    return {GODS[k] for k in have if k in GODS} | {GODS[p] for gun, parts in PERMANENT.items() for p in parts if isinstance(p, str) and p in GODS and f"'{gun.lower()}'" in low}


def may_carry(text):
    """False for a heretic gun in the wrong hands (another league, an ally, another god's cult): the rollers skip that row."""
    low = text.lower()
    return all(heretic_ok(GODS[p]) for gun, parts in PERMANENT.items() for p in parts if isinstance(p, str) and p in GODS and f"'{gun.lower()}'" in low)


def one_part(gtype, src, taken, have, level, weights, skip=()):
    """One attachment that fits this gun and a free slot, rarity by wealth, fitted (taken and have updated); None if none fits."""
    raw, src = src, now(src, have)  # converted to hot-shot, it takes a hellgun's parts from here on
    gods = gods_on(raw, have)  # a gun belongs to one god at the most (the player, day 60): once it has a thing of his, nobody else's goes on it
    cands = [a for a in A if fits(a, gtype, src) and free_slot(a, taken, have) and a[3] not in skip and a[0] not in have
             and all(slots_needed(a) <= ok for ok in limits(src))
             and (a[0] not in HERETICAL or heretic_ok(GODS[a[0]]))
             and (a[0] not in GODS or not gods or gods == {GODS[a[0]]})
             and (a[6] is None or a[6] in have)
             and (a[0] != "a_hotshot" or all(ROW[k][5] is None or re.search(ROW[k][5], now(src, {"a_hotshot"})) for k in have if k in ROW))  # nothing on it that only a las gun takes
             and not (a[3] in RELOAD_SLOTS and re.search(r"\bork\b", src))
             and not (level == "poor" and a[2] == "R") and not (BLOCKS.get(a[0], set()) & taken) and not clashes(a, have)]
    tiers = [t for t in weights if weights[t] and any(a[2] == t for a in cands)]
    if not tiers:
        return None
    tier = random.choices(tiers, weights=[weights[t] for t in tiers])[0]
    a = random.choice([a for a in cands if a[2] == tier])
    taken.add(free_slot(a, taken, have))
    taken |= BLOCKS.get(a[0], set())
    have.add(a[0])
    if a[0] in ("tele", "c_lrscope"):
        have.add("scope")
    return a


def roll_gun(gtype, src, taken, level, team, weights):
    """Roll one gun's attachments. Returns (d100 rolls, [attachment rows])."""
    chance = CHANCE[level] + (10 if team else 0) + (25 if re.search(r"solid (patriot|firstborn)", src) else 0)  # the M4-style Patriot: +25% (the player, day 48)
    (taken, have), got, rolls = fitted(taken, src), [], []
    for _ in range(8):
        d = random.randint(1, 100)
        rolls.append(d)
        if d > chance:
            break
        a = one_part(gtype, src, taken, have, level, weights)
        if a is None:
            break
        got.append(a)
    return rolls, got


def fill(gtype, src, taken, level, weights):
    """An Icon's parts (the player, day 52; 4 to 7 of them, day 56): (the d4, the parts). d4 + 3, each by the rules above, the
    gun's main slots first; the small ones (and special ammo) only make up the number when the main ones run out. A blade
    uses all its slots. A taped flashlight needs no slot, so it isn't one of them."""
    (taken, have), got, d = fitted(taken, src), [], random.randint(1, 4)
    small = set() if gtype in MELEE else {a[3] for a in A} - set(MAIN_SLOTS)
    for skip in ({"tape"} | small, {"tape"}):
        while len(got) < d + 3:
            a = one_part(gtype, src, taken, have, level, weights, skip=skip)
            if a is None:
                break
            got.append(a)
    return d, got


NOT_A_WEAPON = re.compile(r"\b(rounds|shells|cylinders?|speedloaders?|mags?|magazines?|packs?|cells?|canisters?)\b")


def armed(w):
    """A guns_in row that's a gun or blade: not a shield, not ammo (a 'spare Solid Hammerfall cylinder' isn't a gun)."""
    return w[0] != "sh" and not NOT_A_WEAPON.search(w[1].lower())


def weapons_in(text):
    """The guns and blades in a text, in order (the no-slot ones too): these can be an Icon, and each can take a finish."""
    return [w for w in guns_in(text, odd=True) if armed(w)]


def icon_roll(rows, chance, pick):
    """The Icon check on a person's main weapon (the player, day 52): (d100, the Icon or None). On a hit the main weapon
    is rerolled from the same list (its guns and blades: an Icon is a weapon) with the roller's own pick()."""
    d = random.randint(1, 100)
    if d > chance:
        return d, None
    return d, pick([r for r in rows if weapons_in(r[0])] or rows)


def icon_note(d, chance, icon, was):
    """The ** ICON line under a person (the player, day 52). The roller names nothing: the DM gives the Icon its name and story."""
    t, label, n, taken, src = weapons_in(icon)[0]
    return (f"   ** ICON (icon d100 {d}, 1-{chance} hits): his {label}{' #1' if n > 1 else ''} is an Icon, his main weapon rerolled "
            f"from the same list ({was} → {icon}). 4 to 7 parts (++ ATTACHMENTS), always a finish (++ FINISH). THE DM GIVES "
            f"IT A NAME AND A STORY: who carried it before, what's carved on it, why it matters")


EATS = {}  # las guns in this kit, by name, and what they eat with what they rolled: carry.py rolls the spares off it (the player, day 60)


def describe(text, level, team, weights, icon=False, others=True):
    """One line listing what every weapon in this kit rolled, or '' if nothing. icon: the kit's first gun or blade is
    the person's Icon and gets 4 to 7 parts (d4 + 3); others=False rolls only the Icon (Sisters roll no attachments)."""
    parts = []
    EATS.clear()
    ws = guns_in(text, odd=True)
    main = next((j for j, w in enumerate(ws) if armed(w)), None) if icon else None
    for j, (t, label, n, taken, src) in enumerate(ws):
        for i in range(n):
            name = label + (f" #{i + 1}" if n > 1 else "")
            if j == main and i == 0:
                d, got = fill(t, src, taken, level, weights)
                EATS[name] = pack_for(src, {a[0] for a in got})
                bits = "; ".join(f"{'CUSTOM ' if a[7] else ''}{a[1]} ({a[2]}: {a[8]})" for a in got)
                parts.append(f"ICON {name}: " + (f"{len(got)} parts (d4 {d} + 3{'' if len(got) == d + 3 else f' = {d + 3}, all that fit'}): {bits}" if got else "no attachment slots"))
                continue
            if not others or t is None:  # a no-slot weapon rolls nothing
                continue
            rolls, got = roll_gun(t, src, taken, level, team, weights)
            EATS[name] = pack_for(src, {a[0] for a in got})
            if got:
                bits = "; ".join(f"{'CUSTOM ' if a[7] else ''}{a[1]} ({a[2]}: {a[8]})" for a in got)
                parts.append(f"{name}: {bits} [d100 {', '.join(map(str, rolls))}]")
    return " || ".join(parts)


def finishes(texts, icon=False):
    """The finishes on every gun and blade a person carries (his kit first, then anything found or carried), or ''.
    25% each on a d100; with icon, the kit's first gun or blade is his Icon and always has one (no d100)."""
    parts, first = [], icon
    for text in texts:
        for t, label, n, taken, src in weapons_in(text or ""):
            for i in range(n):
                name = label + (f" #{i + 1}" if n > 1 else "")
                d = None if first else random.randint(1, 100)
                if first:
                    name, first = f"ICON {name}", False
                if d is not None and d > FINISH_CHANCE:
                    continue
                k = random.randint(1, 10)
                kind, hint = FINISHES[k]
                parts.append(f"{name}: {kind} ({hint}) [{'always' if d is None else f'd100 {d}'}, d10 {k}]")
    return " || ".join(parts)


def md():
    rar = {"C": "common", "U": "uncommon", "R": "rare", "X": "epic, never rolled"}
    print("| Attachment | Rarity | Slot | Fits | What it does | Full entry |")
    print("| --- | --- | --- | --- | --- | --- |")
    for key, name, r, slot, fits, kw, needs, custom, rule, link in sorted(A, key=lambda a: (a[7], a[3], a[1])):
        f = ", ".join(sorted(NAMES[x] for x in fits))
        if kw:
            f += f" (only: {kw.replace('|', ' or ')})"
        if needs:
            f += f" (needs {'a scope' if needs == 'scope' else next(a[1] for a in A if a[0] == needs)})"
        tag = " *(Custom)*" if custom else ""
        print(f"| **{name}**{tag} | {rar[r]} | {slot} | {f} | {rule} | [{link.split('#')[0]}]({link}) |")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "md":
        md()
    elif len(sys.argv) > 1 and sys.argv[1] == "builtin":  # the sheet's list of what comes on which gun
        for g, ps in PERMANENT.items():
            print(f"- **{g}:** " + " · ".join(f"**{n}** ({SLOTNAME.get(sl, sl)})" + ("" if isinstance(p, str) else f": {ru}") for p, (n, sl, ru) in zip(ps, permanent(g if g.lower() in BARE else f"'{g}'")[0][1])))
    else:  # quick test: python3 attachments.py "kit text" LEVEL
        w = {"poor": {"C": 80, "U": 20, "R": 0}, "steady": {"C": 70, "U": 25, "R": 5}, "good": {"C": 55, "U": 35, "R": 10},
             "rich": {"C": 40, "U": 45, "R": 15}, "wealthy": {"C": 25, "U": 50, "R": 25}}
        lvl = sys.argv[2] if len(sys.argv) > 2 else "good"
        print(guns_in(sys.argv[1]))
        print(describe(sys.argv[1], lvl, False, w[lvl]))
