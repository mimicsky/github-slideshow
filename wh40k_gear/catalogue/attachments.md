# Attachments

The Light's attachment sheet (set by the player, Ash on Ostrava day 47). Three parts:
1. **[Fitted and working](#fitted-and-working-every-attachment)** and **[Enemy attachments](#enemy-attachments):** when one counts, and how enemies roll them.
2. **[The rollable list](#the-rollable-list):** every traditional attachment, melee part, special ammo load and custom part an enemy can roll, with its slot and what it fits (the roller rolls it). The 43 parts added day 52 have their full entries, flavour too, under **[New parts (day 52)](#new-parts-the-player-day-52)**.
3. **[Custom builds](#custom-builds):** every part the Light designed and built themselves. The player's three day-52 designs (hot-shot supercharger, scan-lock targeter, auto-sensor) are near the end: **[The player's designs (day 52)](#the-players-designs-day-52)**; the parts behind the odd guns are last: **[The odd guns' parts (day 56)](#the-odd-guns-parts-day-56)**. **Custom, not traditional: no
   trader carries these.**

**The paper trail:** traditional attachments keep their full entries in [kit.md](kit.md) (and [las.md](las.md),
[plasma.md](plasma.md)); custom builds are written here in full, each gun linked to the schematic that made it (the day-48 custom parts have their entries in kit.md, scrap.md and las.md instead), and
**every schematic on the campaign's [`schematics.md`](../../campaigns/ash-on-ostrava/schematics.md) links back here.**

## Fitted and working (every attachment)

**An attachment only does anything while it's fully fitted and working** (the player, day 47). Half on, loose, broken
or still in a pouch, it gives nothing. **Fitting or taking off a quick one in a fight (a bayonet) takes the beat's
move;** everything else is fitted at the bench (an hour or two: [kit.md](kit.md#pistol-and-gun-attachments-player-designs-ash-on-ostrava-session-10)).
Tamsin's scorched-tip knife rides on his belt and only gives Vigil a bayonet once it's fixed on the lug.

## Enemy attachments

**Set by the player, day 47.** When an enemy is rolled, **each of his weapons (guns and melee, day 47) rolls a d100 for an attachment,** by
his faction's wealth:

| Wealth | Chance of an attachment |
| --- | --- |
| Poor | 20% |
| Steady | 25% |
| Good | 30% |
| Rich | 40% |
| Wealthy | 50% |

- **Special teams +10%.**
- **On a hit, roll again at the same chance for another;** keep going until a roll misses.
- **It has to fit the weapon:** the right slot and the right kind of weapon (no silencer on a las, one optic per gun,
  a chain motor only on a chain weapon). If it doesn't fit, roll again on the list.
- **Special ammo rolls too** (the player, day 47): a gun's special load (HP, AP, HV, belts, darts) is one more slot.
  **Special ammo is uncommon: it's easy to get. Armour-piercing loads are rare** (AP, CAP, tungsten-core belts, shard
  darts, man-stopper shells, Kraken bolts, and for las **the hot-shot conversion with hot-shot packs** and **the Mechanicus
  hot-shot pack**, which hit 10 HP harder): they're better.
  **AP, CAP and man-stopper shells are rare only in the enemy roll; in shops they stay uncommon** (the player, day 47). The rest keep their catalogue rarity (hellfire belts, widow and truth darts are rare).
- **What a gun comes with doesn't count** (a kit's listed scope, a gun's built-in parts): the roll only adds.
- **Custom builds roll too, by their rarity** (the player, day 47): **simple fixes are common** (swapped springs, cut
  barrels, grips, stocks), **real bench work is uncommon** (a new motor, a twin tray, a matched cell), and
  **the interesting ones are rare** (new mechanisms and modes: the Super V, an energy selector, a charge trigger, a
  heartbeat scanner). Rarity follows the faction's wealth as for any loot (`roll_enemy.py`: rich C40/U45/R15,
  wealthy C25/U50/R25). **An enemy's custom part is his own smith's version, not Tamsin's design:** no trader carries
  it, someone built it (a story hook). Numbers written for one of the Light (Tamsin's +1 string) use the base.
- The DM uses what's rolled in the fight like any other kit, and it's there to loot afterwards.
- **Icons get 4 to 7 attachments** (the player, Ash on Ostrava day 56; it was every slot, day 52): a person whose main weapon rolls an **Icon** (an open
  d100: 1-2, rich 1-3, wealthy 1-4, special teams +2) gets **d4 + 3 parts, from its main slots first** (the ones its stats box shows), each part picked by
  the rules above (it fits; rarity by wealth; poor never rare), with no d100s; the ++ ATTACHMENTS line marks it **ICON**.
  The rest: [DND_CODEX Part 8, Gear rules, Icon weapons](../../DND_CODEX.md#icon-weapons).
- **A finish is never a slot** (the player, day 52): 25% on any gun or blade (an Icon always), a d10 for its type, story
  only, printed on its own ++ FINISH line ([DND_CODEX Part 8, Gear rules, Finish](../../DND_CODEX.md#finish)).

## The rollable list

**Set by the player, day 47. The roller rolls it:** `python3 wh40k_gear/roll_enemy.py ...` prints an
**++ ATTACHMENTS** line under any enemy whose guns got something (the d100s shown). The list lives in
[`wh40k_gear/attachments.py`](../attachments.py); this table is printed from it (`python3 wh40k_gear/attachments.py md`),
so the two always match. Each row links to the full entry; **custom rows** link to their gun under
[Custom builds](#custom-builds) below, or to their own entry in kit.md, scrap.md or las.md (the day-48 parts).

**How a gun rolls:** d100 against the chance above; on a hit, the rarity comes from the faction's wealth (as loot:
poor C80/U20, steady C70/U25/R5, good C55/U35/R10, rich C40/U45/R15, wealthy C25/U50/R25; **poor never rare**), then
**one attachment of that rarity that fits the gun and a free slot** (one per slot; a gun's own scope, drum, silencer
or bayonet already fills its slot). Then roll again. A part that needs another (an offset sight needs a scope, a
pressure pin needs a hair trigger) only comes once the first is on. **Every weapon rolls** (a gun with **no attachment slots**, like the 'Breach Harrow' farmer's pump, the 'Ironside Trinity' pocket revolver or the 'Ironside Cutpurse' holdout, rolls only special ammo and a taped flashlight (tape needs no slot), as does the officer's 'Kasr Luger'; the hell revolver takes only an optic, a laser or lumen, and special loads; the 'Ironside Steadfast' service pistol only its threaded barrel and ammo; a gunslinger's pair, a
rifle and a sidearm, a machete and a shield). **Melee weapons roll too** (the player, day 47); **26 more melee parts added day 48** (psyker staffs now roll too) (kit.md, Melee attachments (day 48)). **43 more parts added day 52** (the player approved all 43 from [the draft](attachments-draft.md): 34 gun parts, four of them for pistols only, and 9 melee parts; full entries with their flavour: [New parts (day 52)](#new-parts-the-player-day-52)). **Three custom parts too** (the player's design, day 52; rare): the hot-shot supercharger, the scan-lock targeter and the auto-sensor ([Custom builds, The player's designs](#the-players-designs-day-52)).

**Handling** (codex Gear rules, day 48): every '+X or -X on swapping' below is the part's Handling (plus Handling also adds to every string's first shot and +1 m a point to the short move and run and gun; +4 or more fires a two-handed gun one-handed at -2; minus Handling hurts swaps only; parts add up, no cap). Aim aids (the laser sight, the CQC scope) keep their own swap bonus.

**Slots:** optic, mount (the side rail beside the optic: the range-finder sight, or a second sight that rides a scope), cheek, laser (a rail-clad handguard's side rail takes a second, day 52), trigger, pin, limiter, under (under-barrel),
bayonet, stock, stockmag, muzzle, mag, grip, sleeve, handguard, saddle (a round or shell sleeve on the stock), biolock, barrel (the shot accelerator too), coil, action, selector, bolt, slide, igniter, feeder,
tripod, holster, generator, siderail, counter, vent, arc, tubesel, loader, chamber and breech (mortars), string, bowsight and tracker (bows), tape (a taped
flashlight or, day 52, a taped knife: needs no slot), **load** (special ammo); melee:
field, hone, spikes, slot, overdrive, fuller, haft, bar, motor, material (teeth), mgrip, mselector, strap, guard, edge, head, rim, pommel,
balance, throwbal, rig, chguard, point, stand, regulator, enhancer, length, band, shape, extender; day 57: hiltgun, spine, ricasso, thruster, prongs, muffler, palmlock, face (shields); day 60: tassel, link (a matched pair), butt, lugs, capacitor, fingers, rack (shields).

| Attachment | Rarity | Slot | Fits | What it does | Full entry |
| --- | --- | --- | --- | --- | --- |
| **Las auto-fire crystal** | rare | action | las rifles (only: ^(?!.*(hot-shot or hellgun)).*(lasgun or lascarbine)) | strings up to 12; no hit bonuses in the string, misses still -1; strings of 8+ build 1 heat, vent at 3 | [kit.md](kit.md#las-auto-fire-crystal) |
| **Polished pump action** | common | action | shotguns (only: pump) | Slam jams only on a natural 3 or below, not 5 or below | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Repeater crystal** | rare | action | las pistols, las rifles | strings up to 7; no chain bonuses in the string, misses still -1 | [kit.md](kit.md#repeater-crystal) |
| **Aiming stakes and bubble level** | common | arc | mortars | the first round at a new spot is -1, not -2; resetting the stakes is a beat each time the mortar moves | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Double band** | uncommon | band | chain weapons | a hit does 10 more HP; less control: -2 on swings | [kit.md](kit.md#chain-weapon-parts-day-48) |
| **Lightened chain bar** | uncommon | bar | chain weapons | Handling +1; -1 on Saw Lock's STR contest | [kit.md](kit.md#melee-handling-and-handling-parts-the-player-day-48) |
| **Custom barrel** | uncommon | barrel | SMGs, stub pistols | +1 on aimed shots | [kit.md](kit.md#custom-barrel-stub-pistols-and-smgs-barrel-slot) |
| **Cut-down short barrel** | common | barrel | autoguns and stub rifles, las rifles | +1 inside ~15 m; range halved | [attachments.md](attachments.md#kells-officer-schematic-8) |
| **Heavy long barrel** | common | barrel | autoguns and stub rifles, las rifles, needle rifles | +2 aimed; range half as far again; -1 hip, snap and on the move | [attachments.md](attachments.md#isks-patience-schematic-7) |
| **Long barrel** | common | barrel | las rifles | +1 aimed past ~30 m; range half as far again; -1 inside ~5 m | [attachments.md](attachments.md#vargas-mercy-schematic-6) |
| **Long flamer barrel** | common | barrel | hand flamers | reach ~10 m; -1 quick-draw | [attachments.md](attachments.md#holliss-hand-flamer-schematic-2) |
| **Long needle barrel** | common | barrel | needle pistols | range 35 m; +1 aimed; -1 quick-draw | [attachments.md](attachments.md#nessas-needle-pistol-schematic-13) |
| **Long shotgun barrel** | uncommon | barrel | las rifles, shotguns (only: ^(?!.*(sawn-off or pipe or junk or nailer)).*(shotgun or scattergun or shotlas or ripper)) | the close blast reaches ~20 m, not ~15; range half as far again; -1 on quick-draws | [stub.md](stub.md#long-shotgun-barrel) |
| **Mechanicus focusing lens** | rare | barrel | SMGs, las pistols, las rifles (only: \blas\b or las- or laspistol or lasgun or lascarbine or shotlas or hellpistol or hellgun) | +1 aimed; range half as far again | [attachments.md](attachments.md#regular-parts-priced-and-ruled-day-56) |
| **Quick-change barrel and spare** | uncommon | barrel | autoguns and stub rifles, heavy belt stubbers (only: heavy (belt )?stubber or light machine gun) | once a fight, swapping in the cool spare (the beat's main thing) clears Dirty and any heat | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Reinforced mortar barrel** | uncommon | barrel | mortars | half as far again: a light mortar to ~450 m, a pipe-bomb mortar to ~60 m | [scrap.md](scrap.md#flamer-and-mortar-parts-day-48) |
| **Sprayer barrel** | uncommon | barrel | flamers, hand flamers | an open funnel: the gout reaches half as far but spreads twice as wide at its end (a hand flamer's line becomes a ~3 m fan) | [scrap.md](scrap.md#flamer-and-mortar-parts-day-48) |
| **Bayonet (fixed)** | common | bayonet | autoguns and stub rifles, las rifles | a spear thrust in melee: chains 2, +1 to strike first; Bayonet Charge | [kit.md](kit.md#bayonet) |
| **Trench spike** | common | bayonet | autoguns and stub rifles, las rifles | a spear thrust in melee as the bayonet (chains 2; Bayonet Charge), but no +1 to strike first; a thrust that lands gets +2 AP | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Under-grip blade** | uncommon | bayonet | shotguns, stub pistols | a light blade under the hand: after a string he gets one swing with it, at -1, at somebody right in front of him | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Underslung chain-bayonet** | rare | bayonet | autoguns and stub rifles, las rifles | fights as a chainsword (-1 block/parry); -1 hip snap shots; Bayonet Charge | [kit.md](kit.md#underslung-chain-bayonet) |
| **Heavy buffer spring and new bolt** | common | bolt | SMGs | jams only from the 25th straight round | [attachments.md](attachments.md#stinger-tamsin) |
| **Hydraulic recoil buffer** | uncommon | bolt | bolt pistols, boltguns | the STR it needs is 10 less (a boltgun 20, a bolt pistol 10); Handling -1 | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Light reciprocating parts and plasteel spring** | common | bolt | heavy belt stubbers | strings up to 10, no hit bonuses in the string | [attachments.md](attachments.md#morcants-heavy-belt-stubber-schematic-3) |
| **Loose-fit bolt** | common | bolt | SMGs, autoguns and stub rifles, heavy belt stubbers, shotguns | it goes Dirty after ~60 shots, not ~30 | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Oversized bolt handle** | common | bolt | SMGs, autoguns and stub rifles | clearing a jam is half a beat, not a whole one (clear it and fire one shot the same beat) | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Bow sight** | common | bowsight | bows | +1 on aimed shots past ~20 m | [bows.md](bows.md#bow-parts-day-48) |
| **Anti-dud breech** | uncommon | breech | mortars | fewer duds: a dud happens only if a d6 after it shows 1-3; a dud in the tube is lifted out safely (a beat, no dive) | [scrap.md](scrap.md#flamer-and-mortar-parts-day-48) |
| **Butt spike** | common | butt | blades, blunt weapons, chain weapons, psyker staffs, spears (only: ^(?!.*\bork\b)(?!.*forge gate).*(spear or trident or glaive or bardiche or quarterstaff or \bstaff\b or \bstave\b or (danish or long or great or two-handed)[^,+]*\baxe or \baxe\b[^,+]*two-handed)) | the first time he switches target in a chain it costs nothing: no -1, and no minus Handling | [attachments.md](attachments.md#melee-and-shield-parts-day-60) |
| **Second capacitor** | rare | capacitor | blunt weapons (only: shock (maul or baton)) | once a fight, called before the swing: a hit stuns for 2 beats, not 1, whatever armour's in the way; hit or miss, it doesn't stun at all the next beat | [attachments.md](attachments.md#melee-and-shield-parts-day-60) |
| **Cheek rest** | common | cheek | autoguns and stub rifles, boltguns, las rifles, shotguns | +1 aimed with an optic on the gun; with iron sights -1 aimed | [kit.md](kit.md#optics-lasers-grips-and-sleeves-the-player-day-48) |
| **Leather cheek-weld** | common | cheek | autoguns and stub rifles, boltguns, las rifles, shotguns | +1 on aimed shots after the first in a string, at the same target; -1 on swap shots (his face is glued to the stock) | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Chain guard** | uncommon | chguard | chain weapons | +1 to parry; his chain can't be jammed by a lost Saw Lock | [kit.md](kit.md#melee-attachments-day-48) |
| **Spike guard** | uncommon | chguard | chain weapons | one more swing at the end of every chain: a guard punch; a hit does no damage, it staggers (-1 on their next roll); one end-of-chain strike a chain | [kit.md](kit.md#chain-weapon-parts-day-48) |
| **Shock-coil kit** | rare | coil | SMGs, autoguns and stub rifles, blades, blunt weapons, bolt pistols, boltguns, chain weapons, heavy belt stubbers, heavy weapons, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, power weapons, psyker staffs, shotguns, stub pistols | after a hit, +1 on his next roll against that target (6 charges a fight) | [kit.md](kit.md#shock-coil-kit) |
| **Lanyard ring** | common | cord | bolt pistols, las pistols, needle pistols, plasma pistols, stub pistols | knocked out of his hand, the pistol hangs on its cord: it's back in his hand for nothing | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **10-degree edge** | uncommon | edge | blades | against no armour a hit does 10 more HP; a hit on armour, d6: 5 the edge dulls (no bonus till re-sharpened), 6 the blade breaks | [kit.md](kit.md#melee-attachments-day-48) |
| **Mono-ground edge** | rare | edge | blades | a hit gets +2 AP; a natural 1-2 on a parry with it chips the edge: no bonus until a smith regrinds it (a day) | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Serrated edge** | uncommon | edge | blades | against no armour a hit does 10 more HP; anyone it downs is -2 on the survival d6 after the fight | [kit.md](kit.md#melee-attachments-day-48) |
| **Shield extender** | uncommon | extender | shields | bolt-on wings and a skirt: the shield gives one more level of cover (light to half, half to heavy, heavy to full from the front) | [kit.md](kit.md#melee-attachments-day-48) |
| **Breakaway plates** | rare | face | shields | 3 plates: each takes one whole hit that got past the shield from the front; gone, a smith bolts new ones on | [attachments.md](attachments.md#melee-and-shield-parts-day-57) |
| **Flash strip** | uncommon | face | shields | 3 flashes a fight, each the beat's short move: everyone in front looking, within ~8 m, is -2 on their next roll | [attachments.md](attachments.md#melee-and-shield-parts-day-57) |
| **Smoke rack** | uncommon | face | shields (only: ^(?!.*(power shield or praesidium)).*shield) | 2 smoke pots, each the short move: a cloud ~8 m wide in front of him for 2 beats, as a smoke grenade; a new pot's 50 Thrones | [attachments.md](attachments.md#melee-and-shield-parts-day-60) |
| **Feed chute and link guide** | uncommon | feeder | heavy belt stubbers | with a loader beside him, the loader links on the next belt: the gunner's reload costs him no beat (it's the loader's main thing) | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Field-trim governor** | uncommon | field | power weapons | only swings that land draw on the cell (misses, blocks and parries are free); the field never fully blooms: no Field Burst | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Power weapon tuning kit** | rare | field | power weapons | +1 to parry with it; its power cell lasts twice as long (60 power-mode swings) | [kit.md](kit.md#power-weapon-tuning-kit) |
| **Quiet field** | uncommon | field | power weapons | no glow or hum till it hits: +2 on the first swing at anyone who hasn't seen it lit | [attachments.md](attachments.md#melee-and-shield-parts-day-57) |
| **Finger lock** | rare | fingers | chain weapons, power weapons (only: ^(?!.*\bork\b).*(power fist or power claw or chain glove)) | a solid hit grabs them: they can't move away and they're -2 on everything till they beat him on STR (their main thing); his hand's full till he lets go | [attachments.md](attachments.md#melee-and-shield-parts-day-60) |
| **Dose groove** | rare | fuller | blades | holds 3 doses (toxin, sleep, any needle-dart load): a hit that gets through armour gives one, one a beat, with the dose's own save | [attachments.md](attachments.md#melee-and-shield-parts-day-57) |
| **Fullered blade** | uncommon | fuller | blades, power weapons (only: ^(?!.*(glove or fist or knuckle or shovel or cleaver)).*) | Handling +1; -1 to parry | [kit.md](kit.md#melee-handling-and-handling-parts-the-player-day-48) |
| **Howling slots** | uncommon | fuller | blades, power weapons (only: ^(?!.*\bork\b).*(sword or sabre or cutlass or falchion or scimitar or machete or axe)) | everybody he puts Down with it moves that group's next break check one closer to breaking, 2 at the most; it can't be swung quietly | [attachments.md](attachments.md#melee-and-shield-parts-day-60) |
| **Gas regulator** | uncommon | gas | autoguns and stub rifles, heavy belt stubbers | turned up for a fight, a Dirty gun fires as if it were Clean and a Neglected one as if it were Dirty; +1 recoil while it's up | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Overcharge capacitor** | rare | generator | las rifles (only: ^(?!.*(hellgun or hell shotgun or hot-shot or volley gun)).*) | called before he fires: one shot in the string goes one armour tier harder; it takes 2 pack and builds 1 heat | [attachments.md](attachments.md#regular-parts-priced-and-ruled-day-56) |
| **Angled handguard grip (fitted)** | common | grip | grenade launchers (needs Plasteel spring and gas-piston trigger) | no -1 on the second grenade | [attachments.md](attachments.md#holliss-six-bells-schematic-16) |
| **Brace-cuff grip** | uncommon | grip | SMGs, autoguns and stub rifles, boltguns, las rifles, shotguns | a cuff locks the gun to his forearm: a long gun fired one-handed (Handling +4, Spin-cock) takes 1 less on every shot; -1 quick-draw | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Dancer's grip** | uncommon | grip | SMGs, las pistols, stub pistols | +1 on quick-draws, and after a run his first shot is -1, not -2 | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Hollow pop-lock grip** | common | grip | SMGs, autoguns and stub rifles, bolt pistols, boltguns, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | one more stimm or bandage inside | [attachments.md](attachments.md#sallows-carbine-schematic-10) |
| **Knuckle-bow grip** | common | grip | bolt pistols, las pistols, needle pistols, plasma pistols, stub pistols | a punch with the gun hand hits as rivet knuckles, the pistol still in hand; -1 quick-draw (it snags) | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Skeleton grip** | common | grip | autoguns and stub rifles, boltguns, las rifles, needle rifles, plasma guns | Handling +1; -1 aimed past ~30 m | [attachments.md](attachments.md#kells-officer-schematic-8) |
| **Weighted grip** | common | grip | SMGs, autoguns and stub rifles, bolt pistols, boltguns, shotguns, stub pistols | recoil -1; -1 quick-draw | [kit.md](kit.md#more-attachments-player-picks-ash-on-ostrava-session-10) |
| **Basket hilt** | uncommon | guard | blades, blunt weapons, power weapons (only: sword or sabre or cutlass or rapier or jian) | +1 to parry | [kit.md](kit.md#melee-attachments-day-48) |
| **Catching quillons** | uncommon | guard | blades, power weapons (only: sword or sabre or cutlass or rapier or jian) | a parry with it by 5 or more traps their weapon and twists it away (it lands ~2 m off); Handling -1 | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Wide hilt** | common | guard | blades, blunt weapons, power weapons (only: sword or sabre or cutlass or rapier or jian) | +1 to parry; -1 on the first swing of a chain | [kit.md](kit.md#melee-attachments-day-48) |
| **Plasteel-sleeved haft** | uncommon | haft | blades, blunt weapons, power weapons (only: axe or hammer or mace or maul or pick\b or glaive) | a chain weapon can't Saw Lock it (the teeth skid off); Handling -1 | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Shortened haft** | common | haft | blades, blunt weapons, chain weapons, power weapons (only: two-handed or great or eviscerator or glaive or sledge or headsman or thunder hammer or crusher or war hammer) | Handling +2; Strength behind the blow needs STR 60+, not 50+ | [kit.md](kit.md#melee-handling-and-handling-parts-the-player-day-48) |
| **Skeletonized haft** | uncommon | haft | blades, blunt weapons, power weapons (only: axe or hammer or mace or maul or pick\b or morning star) | Handling +2; a natural 1 on a swing or parry cracks it (Handling 0, -1 on swings till fixed) | [kit.md](kit.md#melee-handling-and-handling-parts-the-player-day-48) |
| **Telescoping haft** | uncommon | haft | blades, blunt weapons, power weapons (only: axe or hammer or mace or maul or pick\b) | short: Handling +1, +2 to hide it; long: +1 on the first swing of a chain; free to switch, once a beat; a natural 1 folds it (a beat to lock it out again) | [attachments.md](attachments.md#melee-and-shield-parts-day-57) |
| **Rail-clad handguard** | uncommon | handguard | SMGs, autoguns and stub rifles, boltguns, las rifles, shotguns | a second laser-slot part fits on its side rail (a laser and a lumen, say); their bonuses stack (the player, day 52); Handling -1 | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Skeleton handguard** | common | handguard | SMGs, autoguns and stub rifles, boltguns, las rifles, shotguns | Handling +2; +1 recoil | [kit.md](kit.md#optics-lasers-grips-and-sleeves-the-player-day-48) |
| **Ceramite-capped head** | rare | head | blunt weapons | a hit the armour shrugs still counts 2 toward wear-down | [kit.md](kit.md#melee-attachments-day-48) |
| **Dead-blow head** | uncommon | head | blunt weapons (only: ^(?!.*\bork\b)(?!.*(shock or thunder or pernach or power)).*(hammer or mace or maul or sledge)) | a block doesn't save them from the weight: they're -1 on their next roll | [attachments.md](attachments.md#melee-and-shield-parts-day-60) |
| **Flanged head** | uncommon | head | blunt weapons | on a solid hit, +2 AP | [kit.md](kit.md#melee-attachments-day-48) |
| **Hooked beak** | uncommon | head | blunt weapons (only: hammer or mace or pick\b or morning star) | the swing after any block (his or theirs) ignores the defender's shield bonus; Handling -1 | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Piston head** | rare | head | blunt weapons, power weapons (only: sledge or thunder hammer or great ?(hammer or maul) or two-handed.*(hammer or maul) or (hammer or maul).*two-handed) | a solid hit throws them ~3 m onto their back (nothing Ogryn-sized); 3 gas charges | [attachments.md](attachments.md#melee-and-shield-parts-day-57) |
| **Scrap spikes** | common | head | blunt weapons | dents and bites: a solid hit when he beats the number by 2+, not 3+ | [kit.md](kit.md#melee-attachments-day-48) |
| **Weighted head** | uncommon | head | blunt weapons | Handling -2; Strength behind the blow at STR 40+, not 50+ | [kit.md](kit.md#melee-handling-and-handling-parts-the-player-day-48) |
| **Shell hilt** | rare | hiltgun | blades, power weapons (only: sword or sabre or cutlass or falchion or machete or odachi or katana or kukri or bowie) | after a hit lands he pulls the trigger: +10 HP; one shotgun shell, and reloading it is the beat's main thing; loud; Handling -1 | [attachments.md](attachments.md#melee-and-shield-parts-day-57) |
| **One-piece crossdraw rig** | common | holster | bolt pistols, las pistols, needle pistols, plasma pistols, stub pistols | +1 quick-draw | [attachments.md](attachments.md#teys-hellpistol-schematic-4) |
| **Diamantine whetstone** | uncommon | hone | blades | honed before the fight: +1 pierce on its next 2 hits (~10 uses) | [kit.md](kit.md#diamantine-whetstone) |
| **Motor housing, high-tolerance** | rare | housing | chain weapons | a natural 1 never throws the chain or burns out the motor | [attachments.md](attachments.md#regular-parts-priced-and-ruled-day-56) |
| **Jet-needle igniter** | uncommon | igniter | flamers, hand flamers | a tight jet: reaches half as far again, but catches only the first body in the line | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Blue laser** | uncommon | laser | SMGs, autoguns and stub rifles, bolt pistols, boltguns, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | +1 hip inside ~20 m; in the dark or smoke +2 out to ~30 m; nothing in bright daylight; the beam shows like a normal laser | [kit.md](kit.md#optics-lasers-grips-and-sleeves-the-player-day-48) |
| **Floodbeam lumen** | uncommon | laser | SMGs, autoguns and stub rifles, bolt pistols, boltguns, flamers, heavy belt stubbers, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | no darkness penalty to ~50 m; in a face inside ~15 m: -3 on their next roll; strobe: -1 on shots in the beam inside ~10 m; seen from ~200 m | [kit.md](kit.md#floodbeam-lumen) |
| **Green laser** | uncommon | laser | SMGs, autoguns and stub rifles, bolt pistols, boltguns, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | +2 hip inside ~30 m, day or night; spotted easily: anyone looking for him +2 | [kit.md](kit.md#optics-lasers-grips-and-sleeves-the-player-day-48) |
| **IR laser** | rare | laser | SMGs, autoguns and stub rifles, bolt pistols, boltguns, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | +1 hip inside ~20 m, only with a low-light optic or night goggles; only that kind of gear sees the beam | [kit.md](kit.md#optics-lasers-grips-and-sleeves-the-player-day-48) |
| **Laser and lumen combo** | uncommon | laser | SMGs, autoguns and stub rifles, bolt pistols, boltguns, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | both, switched on alone or together; the lumen can blind (in a face inside ~5 m in the dark: -2 on their next roll) | [kit.md](kit.md#laser-sight-under-mount-lumen-or-both) |
| **Laser sight** | uncommon | laser | SMGs, autoguns and stub rifles, bolt pistols, boltguns, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | +1 hip inside ~20 m, or +1 after a swap inside ~30 m (not both); the beam shows | [kit.md](kit.md#laser-sight-under-mount-lumen-or-both) |
| **Pencil-beam lumen** | common | laser | SMGs, autoguns and stub rifles, bolt pistols, boltguns, flamers, heavy belt stubbers, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | no darkness penalty on the one target in the beam, out to ~30 m; he isn't lit up (only someone in the beam's line sees it); can't blind; no help on swap shots | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Under-mount lumen** | common | laser | SMGs, autoguns and stub rifles, bolt pistols, boltguns, flamers, heavy belt stubbers, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | no darkness penalty in the beam; he's lit up too; in a face inside ~5 m in the dark: -2 on their next roll | [kit.md](kit.md#laser-sight-under-mount-lumen-or-both) |
| **Longer grip or blade** | uncommon | length | blades, blunt weapons, chain weapons, power weapons (only: ^(?!.*(glove or fist or knuckle or claws or power claw)).*) | longer reach: moving mid-chain, up to 7 m a beat between swings, not 5 | [kit.md](kit.md#melee-attachments-day-48) |
| **Burst limiter** | common | limiter | SMGs, autoguns and stub rifles, boltguns, heavy belt stubbers | recoil -1; strings capped at 3 | [kit.md](kit.md#more-attachments-player-picks-ash-on-ostrava-session-10) |
| **Heat governor** | uncommon | limiter | plasma guns, plasma pistols | strings capped at 2; heat builds 1 per 3 shots, not 1 per 2 | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Coupling hilts** | rare | link | blades, power weapons (only: ^(?!.*\bork\b).*(\bpair\b or \bpaired\b)) | locked end to end he can answer 3 attackers a beat, not 2, and he's +1 to parry, but he loses the pair's extra swing; locking or splitting them is free, once a beat; the two blades have to match | [attachments.md](attachments.md#melee-and-shield-parts-day-60) |
| **AP rounds (armour-piercing)** | rare | load | SMGs, autoguns and stub rifles, stub pistols | flak and reinforced flak don't shrug it; through carapace on a solid hit inside ~15 m; against no armour a crit does 10 HP | [stub.md](stub.md#stub-and-autogun-rounds-special-loads) |
| **Airburst rounds (mortar)** | uncommon | load | mortars (only: ^(?!.*(pipe or lobber or scrap)).*mortar) | bursts overhead over ~8 m: 10 HP; only a solid roof helps; duds on a d6 of 1 | [scrap.md](scrap.md#mortar-rounds-day-48) |
| **Astartes melta canister** | rare | load | meltaguns | a hit on a vehicle takes 2 hull points, not 1; the kick: -1 on his next melta shot | [plasma.md](plasma.md#melta-canisters-special-loads) |
| **Black-tip darts** | uncommon | load | needle pistols, needle rifles | the toxin's save is vs 17; a pass is still -1 on their next roll | [stub.md](stub.md#needle-darts-special-loads) |
| **CAP rounds (ceramite-tipped AP)** | rare | load | SMGs, autoguns and stub rifles, stub pistols (only: autogun or autopistol or autorifle or auto-revolver or hammerfall or submachine or rattler or machine pistol or chain-fed or solid stag or burst pistol) | flak and reinforced flak don't shrug it; through carapace on a solid hit at any range; against no armour a crit does 10 HP | [stub.md](stub.md#stub-and-autogun-rounds-special-loads) |
| **Choke gas rounds (mortar)** | uncommon | load | mortars (only: ^(?!.*(pipe or lobber or scrap)).*mortar) | an ~8 m cloud for 3 beats: -2 without a mask or rebreather | [scrap.md](scrap.md#mortar-rounds-day-48) |
| **Cluster rounds (mortar)** | rare | load | mortars (only: ^(?!.*(pipe or lobber or scrap)).*mortar) | bomblets over ~15 m: everyone in it rolls a d6, 4-6 loses 10 HP; duds on a d6 of 1 | [scrap.md](scrap.md#mortar-rounds-day-48) |
| **Cracker-bundle loads (scrap mortar)** | common | load | mortars (only: pipe-bomb mortar or tube lobber or lobber or scrap mortar) | a flashbang: -2 within ~4 m; duds on a d6 of 1-2 | [scrap.md](scrap.md#mortar-rounds-day-48) |
| **Cut phosphex** | rare | load | flamers, hand flamers | can't be beaten out: burns 2 beats, 10 HP each, unless smothered; the ground burns 2 beats; a natural 1 splashes the flamer | [scrap.md](scrap.md#flamer-tanks-and-fuels-special-loads) |
| **Dragon's breath shells** | uncommon | load | shotguns | shot at, the target is flashed: -1 on his next shot; hit, -2 instead; a hit on a raw 17+ sets him alight | [stub.md](stub.md#shotgun-shells-special-loads) |
| **Fire-bottle loads (scrap mortar)** | common | load | mortars (only: pipe-bomb mortar or tube lobber or lobber or scrap mortar) | a ~2 m pool of fire where it lands; duds on a d6 of 1 | [scrap.md](scrap.md#mortar-rounds-day-48) |
| **Flak shells (autocannon)** | uncommon | load | heavy weapons (only: autocannon) | airborne targets: ignore the -3, a miss by 1-3 still clips him for 5 HP; on the ground no extra damage | [heavy.md](heavy.md#autocannon-shells-special-loads) |
| **Flare rounds (mortar)** | common | load | mortars (only: ^(?!.*(pipe or lobber or scrap)).*mortar) | lights ~50 m for 3 beats: no darkness penalty for anyone in it | [scrap.md](scrap.md#mortar-rounds-day-48) |
| **Flat-tip rounds** | uncommon | load | autoguns and stub rifles, stub pistols (only: (?<!auto-)revolver or stub pistol or stub automatic or hand cannon or lever or hunting stub or stub rifle or boarding pistol) | a shrugged hit counts as 2 toward wear-down | [stub.md](stub.md#stub-and-autogun-rounds-special-loads) |
| **HP rounds (hollow point)** | uncommon | load | SMGs, autoguns and stub rifles, stub pistols | flak doesn't shrug it even at range; against no armour or flak a solid hit does 10 more HP; reinforced flak and heavier shrug it | [stub.md](stub.md#stub-and-autogun-rounds-special-loads) |
| **HV rounds (high velocity)** | uncommon | load | SMGs, autoguns and stub rifles, stub pistols | +1 aimed past ~30 m; flak doesn't shrug it at range; each shot counts 2 toward Dirty | [stub.md](stub.md#stub-and-autogun-rounds-special-loads) |
| **Hellfire belt** | rare | load | heavy belt stubbers | a hit that gets through: CON save vs 10 or 10 more HP | [heavy.md](heavy.md#heavy-belt-stubber-belts-special) |
| **Hellfire shells** | rare | load | shotguns | a hit that gets through: CON save vs 10 or 10 more HP | [stub.md](stub.md#shotgun-shells-special-loads) |
| **Hollow point stubber belt** | uncommon | load | heavy belt stubbers | against flak or less a solid hit does 10 more HP; carapace and heavier shrug it | [heavy.md](heavy.md#heavy-belt-stubber-belts-special) |
| **Hot-shot conversion and hot-shot packs** | rare | load | las pistols, las rifles (only: ^(?!.*(hellgun or hellpistol or hell revolver or hell shotgun or hot-shot or volley gun)).*) | it becomes a hellgun-type gun: for 10 more HP; hot-shot packs only, at the normal rate | [las.md](las.md#hot-shot-conversion-kit) |
| **Incendiary HE shells (autocannon)** | uncommon | load | heavy weapons (only: autocannon) | splash: within ~2 m of a hit, DEX dodge or lose 10 HP; a raw 17+ sets alight; no extra HP on the target; APCs shrug it | [heavy.md](heavy.md#autocannon-shells-special-loads) |
| **Incendiary rounds (mortar)** | uncommon | load | mortars (only: ^(?!.*(pipe or lobber or scrap)).*mortar) | everyone within ~5 m catches fire; the ground burns 2 beats | [scrap.md](scrap.md#mortar-rounds-day-48) |
| **Incinerator canister** | rare | load | meltaguns | inside ~8 m a hit does 20 more HP; vehicles 2 hull points; sets alight, melts light cover; a crit puts anyone straight to Down (enemies -1 on survival); the kick -2; 3 shots | [plasma.md](plasma.md#melta-canisters-special-loads) |
| **Inferno belt** | uncommon | load | heavy belt stubbers | a hit on a raw 17+ sets the target alight | [heavy.md](heavy.md#heavy-belt-stubber-belts-special) |
| **Krak rounds (mortar)** | rare | load | mortars (only: ^(?!.*(pipe or lobber or scrap)).*mortar) | one target or vehicle, hits like a krak; -2 to land it | [scrap.md](scrap.md#mortar-rounds-day-48) |
| **Kraken bolt rounds** | rare | load | bolt pistols, boltguns, heavy weapons (only: bolt) | through an APC's armour; +1 aimed past ~30 m | [bolt.md](bolt.md#bolt-rounds-special-loads) |
| **Las eco pack** | common | load | las pistols, las rifles (only: ^(?!.*(hellgun or hellpistol or hell revolver or hell shotgun or hot-shot or volley gun)).*) | 120 shots; flak shrugs it past ~15 m, reinforced flak always | [las.md](las.md#las-eco-pack) |
| **Man-stopper shells (armour-piercing slug)** | rare | load | shotguns | one slug, one target, no spread; flak and reinforced flak don't shrug it; through carapace on a solid hit inside ~15 m | [stub.md](stub.md#shotgun-shells-special-loads) |
| **Mechanicus lascannon pack** | rare | load | heavy weapons (only: lascannon or las-cannon) | a hit on a vehicle takes 2 hull points; +1 heat a shot, vent at 3 | [heavy.md](heavy.md#lascannon-packs-special-loads) |
| **Mechanicus melta canister** | rare | load | meltaguns | inside ~8 m a hit does 20 more HP; the kick: -1 on his next melta shot; 4 shots | [plasma.md](plasma.md#melta-canisters-special-loads) |
| **Mechanicus pattern hot-shot pack** | rare | load | las pistols, las rifles (only: ^(?!.*(hell daybreak or hell warbrand)).*(hellgun or hellpistol or hell revolver or hell shotgun or hot-shot or volley gun)) | one armour tier harder (heavy carapace at any range, ceramite-forged inside ~15 m); 20 shots a pack | [las.md](las.md#hot-shot-pack-mechanicus-pattern) |
| **Meltacore bolt rounds** | rare | load | bolt pistols, boltguns, heavy weapons (only: bolt) | through a tank's armour from any side; +1 heat a string, vent at 3; +1 recoil | [bolt.md](bolt.md#bolt-rounds-special-loads) |
| **Metal arrows** | common | load | bows | through no armour; dent flak and reinforced flak; can break on carapace and up | [bows.md](bows.md#arrows) |
| **Off-brand bolt rounds** | common | load | bolt pistols, boltguns, heavy weapons (only: bolt) | heavy carapace and ceramite only on a solid hit; power armour shrugs them; a crit does 10 HP | [bolt.md](bolt.md#bolt-rounds-special-loads) |
| **Overcharged multi-laser pack** | rare | load | heavy weapons (only: multi-laser or multilaser) | one armour tier harder (heavy carapace at any range, ceramite-forged inside ~15 m); 6 shots a pack, not 12 | [heavy.md](heavy.md#multi-laser-packs-special-loads) |
| **Panic darts** | uncommon | load | needle pistols, needle rifles | CON vs 15 or drops what's in hand and runs or hides 2 beats | [stub.md](stub.md#needle-darts-special-loads) |
| **Penetrator shells (autocannon)** | rare | load | heavy weapons (only: autocannon) | through a tank's side or rear; keeps its 10 more HP on people; +1 recoil | [heavy.md](heavy.md#autocannon-shells-special-loads) |
| **Scrap arrows** | common | load | bows | through no armour; flak and up shrug them (no wear-down) and they break | [bows.md](bows.md#arrows) |
| **Scrap explosive arrows** | common | load | bows | a tin-can bomb on a shaft: -2 and half the reach; goes off as a tin-can bomb with its d6 timing | [bows.md](bows.md#explosive-arrows-day-48) |
| **Seeker arrows, Mechanicus pattern** | rare | load | bows | lock onto heat: +3 on warm targets; light and half cover do not count; burst: through carapace, the target 20 HP, ~2 m dive or 0.5 | [bows.md](bows.md#explosive-arrows-day-48) |
| **Shard darts** | rare | load | needle pistols, needle rifles | through carapace on any hit, heavy carapace on a solid hit | [stub.md](stub.md#needle-darts-special-loads) |
| **Smoke rounds (mortar)** | common | load | mortars (only: ^(?!.*(pipe or lobber or scrap)).*mortar) | as a smoke grenade where it lands | [scrap.md](scrap.md#mortar-rounds-day-48) |
| **Steel arrows** | uncommon | load | bows | through flak; dent reinforced flak and carapace; can break on reinforced flak and up | [bows.md](bows.md#arrows) |
| **Storm bolt rounds** | uncommon | load | bolt pistols, boltguns, heavy weapons (only: bolt) | a miss by 1-3 still hits; every hit lands like a frag (flak; carapace on a solid hit; heavier shrugs) | [bolt.md](bolt.md#bolt-rounds-special-loads) |
| **Sulphur fuel** | uncommon | load | flamers, hand flamers | everyone hit loses 10 more HP; fumes: -1 on the next roll in the burned area without a mask | [scrap.md](scrap.md#flamer-tanks-and-fuels-special-loads) |
| **Thermite fuel** | rare | load | flamers, hand flamers | 10 more HP on a hit; through carapace to ceramite-forged on any hit, power armour on a solid hit; burns through light cover; half the reach | [scrap.md](scrap.md#flamer-tanks-and-fuels-special-loads) |
| **Tin-can loads (scrap mortar)** | common | load | mortars (only: pipe-bomb mortar or tube lobber or lobber or scrap mortar) | as a tin-can bomb (~3 m; 5 HP; flak and heavier shrug it); duds on a d6 of 1 | [scrap.md](scrap.md#mortar-rounds-day-48) |
| **Tracker darts** | uncommon | load | needle pistols, needle rifles | a pinger, not a toxin: followed on an auspex ~1 km for a day | [stub.md](stub.md#needle-darts-special-loads) |
| **Truth darts** | rare | load | needle pistols, needle rifles | CON vs 15 or ~10 minutes of loose tongue | [stub.md](stub.md#needle-darts-special-loads) |
| **Tungsten-core belt** | rare | load | heavy belt stubbers | through heavy carapace at any range | [heavy.md](heavy.md#heavy-belt-stubber-belts-special) |
| **Vengeance bolt rounds** | rare | load | bolt pistols, boltguns, heavy weapons (only: bolt) | against power armour a hit does 10 more HP; through an APC's armour; a natural 1 cooks off: he loses 10 HP, the gun is out | [bolt.md](bolt.md#bolt-rounds-special-loads) |
| **Widow darts** | rare | load | needle pistols, needle rifles | a failed save is dead, no survival roll | [stub.md](stub.md#needle-darts-special-loads) |
| **Push-loaders** | common | loader | autoguns and stub rifles, shotguns (only: lever or pump or ironclad or harrow) | refill a tube in the beat's move | [attachments.md](attachments.md#tamsins-ironside-frontier-schematic-17) |
| **Lunge plate** | common | lug | autoguns and stub rifles, las rifles (needs Bayonet (fixed)) | stiffens a fixed bayonet: +1 on his first thrust at somebody he's already hit with the gun | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Stop bar** | uncommon | lugs | blades, spears (only: ^(?!.*\bork\b).*(spear or trident or glaive)) | a hit that gets through armour holds them on the end of it: no short move and no sprint next beat | [attachments.md](attachments.md#melee-and-shield-parts-day-60) |
| **100-round box mags** | uncommon | mag | autoguns and stub rifles (only: autogun or columnus) | 100 rounds; a loaded box: Handling -1 and -1 quick-draw | [attachments.md](attachments.md#tamsins-columnus-schematic-18) |
| **Ancient plasma cell** | rare | mag | plasma guns, plasma pistols | through power armour on any hit; a hit does 10 more HP; 1 heat a shot; 8 shots, can't be refilled | [plasma.md](plasma.md#ancient-plasma-cell) |
| **Big flamer tank** | uncommon | mag | flamers, hand flamers | twice the bursts; -1 on dodges; the tank is a target (a 1-4 burst also catches anyone within ~3 m) | [scrap.md](scrap.md#flamer-tanks-and-fuels-special-loads) |
| **Big melta canister** | uncommon | mag | meltaguns | 14 shots, not 6; -1 on quick-draws; Handling -1 | [plasma.md](plasma.md#melta-canisters-special-loads) |
| **Cell cradle** | uncommon | mag | las pistols, las rifles (only: ^(?!.*(las-lmg or las-box)).*) | it takes a round cell, not a pack: a las cell (36 charges), or a hell cell (24) if it's a hell gun or it's been converted to hot-shot; a reload that keeps the old cell is only the short move (on a bullpup it's still the main thing) | [attachments.md](attachments.md#regular-parts-priced-and-ruled-day-56) |
| **Clamped twin magazines** | common | mag | SMGs, autoguns and stub rifles, stub pistols (only: ^(?!.*(revolver or hammerfall or hand cannon or lever or break-action or pipe or chain-fed or boarding pistol)).*) | two loaded magazines clamped together: every second reload (flipping to the other) is only the short move, and he keeps the old magazine and its rounds; Handling -1 | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Crank-dynamo las pack** | uncommon | mag | las pistols, las rifles (only: ^(?!.*(hellgun or hellpistol or hell revolver or hell shotgun or hot-shot or volley gun)).*) | 40 shots, not 45; cranked by hand, a dead pack is back to 10 shots in ~10 minutes, anywhere, no charging station | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Extended hot-shot pack** | uncommon | mag | las pistols, las rifles (only: hellgun or hellpistol or hell revolver or hell shotgun or hot-shot or volley gun) | 40 shots, not 30 | [las.md](las.md#extended-hot-shot-pack) |
| **Extended las pack** | uncommon | mag | las pistols, las rifles (only: ^(?!.*(hellgun or hellpistol or hell revolver or hell shotgun or hot-shot or volley gun)).*) | 60 shots, not 45 | [las.md](las.md#extended-las-pack) |
| **Extended lascannon pack** | uncommon | mag | heavy weapons (only: lascannon or las-cannon) | 10 shots, not 6; Handling -1 | [heavy.md](heavy.md#lascannon-packs-special-loads) |
| **Extended magazine** | uncommon | mag | SMGs, autoguns and stub rifles, stub pistols | +50% rounds (autogun and stub only; audit A5) | [kit.md](kit.md#extended-magazine-kits) |
| **Extended multi-laser pack** | uncommon | mag | heavy weapons (only: multi-laser or multilaser) | 36 shots, not 12; Handling -1 | [heavy.md](heavy.md#multi-laser-packs-special-loads) |
| **Lascannon battery pack** | uncommon | mag | heavy weapons (only: lascannon or las-cannon) | 40 shots; set down and cabled (the beat's move), the gunner stays within ~3 m; a solid hit on it kills it | [heavy.md](heavy.md#lascannon-packs-special-loads) |
| **Pistol drum** | uncommon | mag | SMGs, las pistols, stub pistols | twice the shots; no quick-draw holster, -1 quick-draw | [kit.md](kit.md#pistol-drums) |
| **Tuned plasma cell** | rare | mag | plasma guns, plasma pistols | 12 shots, not 8 | [plasma.md](plasma.md#tuned-plasma-cell) |
| **Adamantium teeth** | rare | material | chain weapons | through ceramite-forged on any hit; power armour on a solid hit | [kit.md](kit.md#chain-weapon-parts-day-48) |
| **Ceramite teeth** | rare | material | chain weapons | through ceramite-forged on any hit; power armour on a raw 18+ | [kit.md](kit.md#chain-weapon-parts-day-48) |
| **Plasteel teeth** | uncommon | material | chain weapons | through heavy carapace on any hit, ceramite-forged on a solid hit | [attachments.md](attachments.md#kells-chain-axe-schematic-5) |
| **Curved hardwood grip** | common | mgrip | blades, blunt weapons, chain weapons, power weapons, psyker staffs (only: ^(?!.*(glove or fist or knuckle or claws or power claw)).*) | can't be knocked from his hand by a solid hit | [attachments.md](attachments.md#kells-chain-axe-schematic-5) |
| **Leather-wrap grip** | common | mgrip | blades, blunt weapons, chain weapons, power weapons, psyker staffs (only: ^(?!.*(glove or fist or knuckle or claws or power claw)).*) | never slips in wet or bloody hands; disarms against him -2 | [kit.md](kit.md#melee-attachments-day-48) |
| **Skeleton grip (melee)** | uncommon | mgrip | blades, blunt weapons, chain weapons, power weapons, psyker staffs (only: ^(?!.*(glove or fist or knuckle or claws or power claw)).*) | lighter and quicker: Handling +2 and +1 on parries; disarms against him +2 | [kit.md](kit.md#melee-attachments-day-48) |
| **Tsuka grip** | rare | mgrip | blades, blunt weapons, power weapons (only: sword or sabre or cutlass or odachi or katana or jian) | leverage, blade control, some shock absorption: +1 on swings, +1 to parry, +1 on his disarm attempts | [kit.md](kit.md#melee-attachments-day-48) |
| **Overbored motor** | uncommon | motor | chain weapons | +2 on Saw Lock's STR contest; the scream carries: everyone within ~100 m knows where he is; Handling -1 | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Corner-glass periscope** | uncommon | mount | autoguns and stub rifles, boltguns, las rifles, needle rifles, plasma guns | from full cover (a corner, a parapet) he shoots without peeking out, so there's no window for their 2 shots; but every shot -3 and no hit bonuses in the string; folding the mirror out is the short move | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Downhill sight** | uncommon | mount | autoguns and stub rifles, boltguns, las rifles | +1 on shots from above | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Dual riser mount with a canted reflex** | uncommon | mount | autoguns and stub rifles, boltguns, las rifles, needle rifles, plasma guns (needs a scope) | the scope's close penalty never applies (the reflex: +2 aimed inside ~30 m); one optic at a time; -1 quick-draw | [attachments.md](attachments.md#vargas-mercy-schematic-6) |
| **Offset backup sight** | uncommon | mount | autoguns and stub rifles, boltguns, las rifles, needle rifles, plasma guns (needs a scope) | cancels the scope's close penalty; -1 quick-draw | [kit.md](kit.md#more-attachments-player-picks-ash-on-ostrava-session-10) |
| **Range-finder sight** | rare | mount | autoguns and stub rifles, boltguns, las rifles, needle rifles, plasma guns | +1 past ~30 m; a box on the side rail: stacks with the optic on top | [kit.md](kit.md#range-finder-sight) |
| **Muffler box** | uncommon | muffler | chain weapons | heard at ~15 m, not across the field; -2 on Saw Lock's STR contest | [attachments.md](attachments.md#melee-and-shield-parts-day-57) |
| **Compensator** | uncommon | muzzle | SMGs, autoguns and stub rifles, bolt pistols, boltguns, heavy belt stubbers, shotguns, stub pistols | recoil -2; +1 more after each hit; -1 aimed | [kit.md](kit.md#muzzles) |
| **Duckbill spreader** | uncommon | muzzle | shotguns (only: ^(?!.*(sawn-off or duckbill)).*) | inside ~10 m a hit also clips one man within ~1 m of the target for 5 HP, where his armour doesn't shrug it; range halved | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Flash hider** | common | muzzle | SMGs, autoguns and stub rifles, bolt pistols, boltguns, heavy belt stubbers, shotguns, stub pistols | his shots don't give him away in the dark | [kit.md](kit.md#more-attachments-player-picks-ash-on-ostrava-session-10) |
| **Heavy suppressor** | uncommon | muzzle | SMGs, autoguns and stub rifles, stub pistols | near-silent; recoil -2; -1 quick-draw; Handling -1; Dirty after ~20 shots | [kit.md](kit.md#muzzles) |
| **Muzzle brake** | uncommon | muzzle | SMGs, autoguns and stub rifles, bolt pistols, boltguns, heavy belt stubbers, shotguns, stub pistols | a chain miss costs no -1; the flash places him after his first string | [kit.md](kit.md#muzzles) |
| **Shot-through dust cap** | common | muzzle | SMGs, autoguns and stub rifles, bolt pistols, boltguns, heavy belt stubbers, las pistols, las rifles, needle pistols, needle rifles, shotguns, stub pistols | capped, the gun can't go Neglected from mud, grit, sand, vacuum or a gale; the first shot blows it off (no penalty); one cap a fight | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Standard silencer** | uncommon | muzzle | SMGs, autoguns and stub rifles, stub pistols | quieter; recoil -1; -1 quick-draw; Dirty after ~20 shots | [kit.md](kit.md#muzzles) |
| **Sweep emitter** | uncommon | muzzle | heavy weapons, las rifles (only: multi-laser or multilaser or las-box or las-lmg or kasr rain) | one string across up to 3 standing abreast; the swap's -1 once per extra target | [kit.md](kit.md#sweep-emitter) |
| **10x scope** | uncommon | optic | autoguns and stub rifles, boltguns, heavy belt stubbers, las rifles, needle rifles, plasma guns | +2 long shots, +1 more past ~150 m; -1 hip/snap and inside ~15 m | [kit.md](kit.md#more-attachments-player-picks-ash-on-ostrava-session-10) |
| **Auto-targeter** | rare | optic | SMGs, autoguns and stub rifles, boltguns, heavy belt stubbers, las rifles, needle rifles, plasma guns, shotguns | +1 on every shot, aimed or hip; it goes blind in heavy smoke or a jamming field | [attachments.md](attachments.md#regular-parts-priced-and-ruled-day-56) |
| **CQC scope (1.5x)** | uncommon | optic | SMGs, autoguns and stub rifles, boltguns, las rifles, needle rifles, plasma guns, shotguns | +1 aimed inside ~30 m and +1 on the first shot after a swap; -1 aimed past ~60 m | [kit.md](kit.md#optics-lasers-grips-and-sleeves-the-player-day-48) |
| **Combat scope (3.5x)** | uncommon | optic | SMGs, autoguns and stub rifles, boltguns, heavy belt stubbers, las rifles, needle rifles, plasma guns, shotguns | +1 aimed past ~15 m; -1 hip inside ~10 m | [kit.md](kit.md#optics-lasers-grips-and-sleeves-the-player-day-48) |
| **Deflection-ring sight** | uncommon | optic | SMGs, autoguns and stub rifles, boltguns, heavy belt stubbers, las rifles, needle rifles, plasma guns, shotguns | aimed shots count a moving target one band slower (running +2 as +1, walking +1 as nothing, abnormally fast +3 as +2); -1 aimed past ~60 m | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Ember-glass sight** | rare | optic | SMGs, autoguns and stub rifles, bolt pistols, boltguns, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | sees heat: no darkness or smoke penalty on warm targets; blind to cold ones (servitors, the walking dead, machines); any fire in view (a flamer's gout, a burning body, a melta shot) whites it out: -1 through it that beat | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Glow-bead sights** | common | optic | bolt pistols, las pistols, needle pistols, plasma pistols, stub pistols | +1 aimed inside ~15 m in the dark or in smoke (he sees his sights; the darkness penalty on the target still applies); nothing in daylight | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Holo sight** | uncommon | optic | SMGs, autoguns and stub rifles, bolt pistols, boltguns, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | +1 aimed inside ~50 m; -1 hip shots | [kit.md](kit.md#holo-sight) |
| **Low-light optic** | uncommon | optic | SMGs, autoguns and stub rifles, bolt pistols, boltguns, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | no darkness penalty through it; a flash blinds him a beat | [kit.md](kit.md#more-attachments-player-picks-ash-on-ostrava-session-10) |
| **Reflex sight** | uncommon | optic | SMGs, autoguns and stub rifles, bolt pistols, boltguns, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | +2 aimed inside ~30 m; -1 past ~30 m | [kit.md](kit.md#pistol-reflex-sight) |
| **Scrap scope** | common | optic | autoguns and stub rifles, boltguns, heavy belt stubbers, las rifles, needle rifles, plasma guns, shotguns | +1 long shots; -1 hip and inside ~15 m; slips on a natural 1: no bonus until half a beat re-seating it | [kit.md](kit.md#optics-lasers-grips-and-sleeves-the-player-day-48) |
| **Servo-lens sight** | rare | optic | autoguns and stub rifles, boltguns, heavy belt stubbers, las rifles, needle rifles, plasma guns | +1 aimed at any range, +1 more past ~60 m; no close-range penalty; -1 quick-draw; on a natural 1 it sulks: no bonus until someone spends a beat on the litany of focus | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Variable scope (1-6x)** | common | optic | SMGs, autoguns and stub rifles, boltguns, heavy belt stubbers, las rifles, needle rifles, plasma guns, shotguns | 1x: +1 aimed inside ~30 m; 6x: +1 aimed past ~30 m, -1 hip and inside ~15 m; switching uses the short move; -1 quick-draw | [kit.md](kit.md#optics-lasers-grips-and-sleeves-the-player-day-48) |
| **Variable scope (1-7x)** | uncommon | optic | SMGs, autoguns and stub rifles, boltguns, heavy belt stubbers, las rifles, needle rifles, plasma guns, shotguns | 1x: +1 aimed inside ~30 m; 7x: +2 aimed past ~30 m, -1 hip and inside ~15 m; switching uses the short move; -1 quick-draw | [kit.md](kit.md#optics-lasers-grips-and-sleeves-the-player-day-48) |
| **Variable scope (1-9x)** | rare | optic | SMGs, autoguns and stub rifles, boltguns, heavy belt stubbers, las rifles, needle rifles, plasma guns, shotguns | 1x: +2 aimed inside ~30 m; 9x: +2 aimed past ~30 m, +1 more past ~150 m, -1 hip inside ~15 m; switching is free; -1 quick-draw | [kit.md](kit.md#optics-lasers-grips-and-sleeves-the-player-day-48) |
| **Grip-safety lever** | uncommon | pin | SMGs, autoguns and stub rifles, bolt pistols, boltguns, las pistols, las rifles, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | a lever in the back of the grip: the gun fires only while it's squeezed, so it's never drop-prone (hair trigger or not); -1 on the first shot after a quick-draw | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Pressure-pin safety** | uncommon | pin | SMGs, autoguns and stub rifles, bolt pistols, boltguns, las pistols, las rifles, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols (needs Hair trigger) | the hair trigger isn't drop-prone while pinned | [kit.md](kit.md#pressure-pin-safety-hair-triggers) |
| **Quick pins** | uncommon | pins | SMGs, autoguns and stub rifles, bolt pistols, boltguns, heavy belt stubbers, las pistols, las rifles, shotguns, stub pistols | any part on the gun goes on or comes off in ten minutes, anywhere, with no bench | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Snap tip** | uncommon | point | blades (only: ^(?!.*\bork\b)(?!.*(throwing or mono- or needle or syringe or knuckle)).*(knife or dagger or dirk or stiletto or tanto)) | when a hit gets through he can break the tip off in the wound: 5 HP at the end of every beat till they pull it out (their short move); the knife's AP is 2 less till a new tip's on (a minute, out of a fight); comes with 3 tips | [attachments.md](attachments.md#melee-and-shield-parts-day-60) |
| **Chain-linked cord** | uncommon | pommel | blades, blunt weapons, chain weapons, power weapons (only: ^(?!.*(two-handed or great or eviscerator or shovel or glaive or sledge or headsman or glove or fist or knuckle)).*) | +1 on the first swing; thrown on its chain ~5 m, back in his hand next beat; the chain caps every throw at 5 m (a throwing balance too) | [kit.md](kit.md#melee-attachments-day-48) |
| **Counterweight pommel** | common | pommel | blades, chain weapons, power weapons (only: ^(?!.*(glove or fist or knuckle or axe or shovel)).*(sword or sabre or cutlass or rapier or jian or knife or dagger or blade or machete or stiletto or odachi or katana or wakizashi)) | Handling +1 | [kit.md](kit.md#melee-handling-and-handling-parts-the-player-day-48) |
| **Hollow pommel** | common | pommel | blades, blunt weapons, power weapons (only: ^(?!.*(two-handed or great or eviscerator or shovel or glaive or sledge or headsman or glove or fist or knuckle or claws or power claw)).*) | a screw-cap cache for a stimm, one dose or anything that size: +2 to keep it hidden in a search; a stimm from it needs no bag | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Spiked pommel** | uncommon | pommel | blades, blunt weapons, chain weapons, power weapons (only: ^(?!.*(two-handed or great or eviscerator or shovel or glaive or sledge or headsman or glove or fist or knuckle)).*) | one more swing at the end of every chain: a pommel strike; a hit does no damage, it only staggers (-1 on their next roll) and counts 2 toward wear-down | [kit.md](kit.md#melee-attachments-day-48) |
| **Magazine clamp** | uncommon | rack | shields (only: ^(?!.*(power shield or praesidium)).*shield) | reloading a magazine-fed pistol behind it is only the short move, and he keeps the old magazine and its rounds | [attachments.md](attachments.md#melee-and-shield-parts-day-60) |
| **Hexagrammic wire-wrap** | rare | regulator | psyker staffs | the staff's Perils trigger is one smaller (1-3 becomes 1-2); every quick power -1 (the wire chokes those too) | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Staff regulator** | rare | regulator | psyker staffs | every charged power takes 1 more beat to charge, but no Perils roll while it's fitted | [kit.md](kit.md#melee-attachments-day-48) |
| **Half-sword grip** | uncommon | ricasso | blades, power weapons (only: ^(?!.*(axe or glaive or bardiche or staff or sledge or hammer or maul)).*(two-handed or greatsword or greatblade or claymore or zweihander or odachi)) | choked up (free to switch): 3 swings a beat, not 2, each 3 HP less | [attachments.md](attachments.md#melee-and-shield-parts-day-57) |
| **Leather wrist-sheath (hidden blade)** | uncommon | rig | blades (only: knife or dagger or stiletto or shank) | can't be disarmed; +5 to keep it hidden; +3 on the first swing against each target (the surprise), even mid-melee | [kit.md](kit.md#melee-attachments-day-48) |
| **Catching rim** | uncommon | rim | shields (only: ^(?!.*(power shield or praesidium)).*shield) | after he blocks with it, their next swing is -2 | [attachments.md](attachments.md#melee-and-shield-parts-day-60) |
| **Sharpened rim** | uncommon | rim | shields | a shield bash counts as a blade hit | [kit.md](kit.md#melee-attachments-day-48) |
| **Dart-quiver saddle** | uncommon | saddle | needle rifles | holds 6 darts of a second load: switching the gun to them (or back) is the short move | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Rifle round sleeve** | common | saddle | autoguns and stub rifles (only: lever or hunting or pipe rifle or bolt-action or break-action) | holds 10 rounds; every top-up from it loads 2 more | [kit.md](kit.md#optics-lasers-grips-and-sleeves-the-player-day-48) |
| **Shotgun shell sleeve** | common | saddle | shotguns (only: ^(?!.*(sawn-off or pistol)).*) | holds 7 shells; every top-up from it loads 2 more (4 a half beat becomes 6) | [kit.md](kit.md#optics-lasers-grips-and-sleeves-the-player-day-48) |
| **Flat teeth** | uncommon | shape | chain weapons | it gets +2 AP; against no armour or flak only a solid hit does its damage | [kit.md](kit.md#chain-weapon-parts-day-48) |
| **Long spike teeth** | uncommon | shape | chain weapons | against no armour or flak a hit does 10 more HP; it gets -2 AP | [kit.md](kit.md#chain-weapon-parts-day-48) |
| **Brass catcher** | common | siderail | SMGs, autoguns and stub rifles | no empties left on the floor: anyone tracking him or reading the spot afterwards is -2 | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Ash-weave grip wrap** | uncommon | sleeve | plasma guns, plasma pistols | an overheat burns him for 5 HP, not a full one (the gun's still out of the fight) | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Ergo grip sleeve** | common | sleeve | SMGs, autoguns and stub rifles, bolt pistols, boltguns, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | never slips from his hand; disarms against him -2 | [kit.md](kit.md#ergo-grip-sleeve) |
| **Lightened slide and tower grip** | common | slide | stub pistols (only: autopistol) | strings up to 5; recoil stays 0 | [attachments.md](attachments.md#daces-autopistol-schematic-1) |
| **Open-topped slide** | uncommon | slide | stub pistols (only: ^(?!.*revolver).*) | a Dirty gun still doesn't jam; a Neglected one does, as normal | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Racking hook** | common | slide | bolt pistols, stub pistols (only: ^(?!.*revolver).*(autopistol or stub automatic or bolt pistol)) | clearing a jam is half a beat, one-handed (clear and fire one shot the same beat), not the whole beat | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Carbine notch** | uncommon | slot | shields | an SMG or a short carbine one-handed over the shield, at -2 | [attachments.md](attachments.md#melee-and-shield-parts-day-57) |
| **Shield viewing slot** | uncommon | slot | shields | sees and shoots a pistol through it without leaving cover; planted, slot fire -2 | [kit.md](kit.md#shield-viewing-slot-mod) |
| **Shock boss** | uncommon | spikes | shields | a shield bash that lands stuns: -2 on their next roll; 6 charges a fight | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Spiked shield** | uncommon | spikes | shields | +3 on a shield-first charge, then +1 attacking with the shield | [kit.md](kit.md#spiked-shield-mod) |
| **Sawback spine** | uncommon | spine | blades (only: ^(?!.*(axe or hatchet or spear or dagger or stiletto or rapier or claws or shovel)).*(sword or sabre or cutlass or falchion or machete or knife or kukri or tanto or katana or cleaver)) | after he blocks with it, their next swing is -1 (the teeth snag their edge); it saws through rope, wire or wood in a beat | [attachments.md](attachments.md#melee-and-shield-parts-day-57) |
| **Ground spikes** | common | stand | shields (only: ^(?!.*(power shield or praesidium)).*shield) | while it's planted nothing knocks him down or shoves him back: charges, blasts, thunder hammers, Ogryns | [attachments.md](attachments.md#melee-and-shield-parts-day-60) |
| **Tri-stand** | uncommon | stand | shields | planting or lifting the shield is the beat's short move (plant and shoot, or lift and shoot; no other move); planted: full cover from the front, hands free: he shoots from it by peek and duck | [kit.md](kit.md#melee-attachments-day-48) |
| **Carbine frame** | uncommon | stock | las pistols, stub pistols | a pistol clips into it or out of it as the short move: in it, +1 on aimed shots, it takes a rifle's optic and a foregrip, and Handling -1; out of it, it's a plain sidearm again | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Drop-trooper's stock** | uncommon | stock | SMGs, autoguns and stub rifles, boltguns, las rifles | the penalty for firing in the air is 1 less; -1 on quick-draws | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Ergonomic grip cover (stock removed)** | common | stock | SMGs, shotguns | +1 quick-draw; fits a holster | [attachments.md](attachments.md#corvanes-shotlas-schematic-11) |
| **Folding stock** | common | stock | SMGs, autoguns and stub rifles, las rifles, shotguns | +1 quick-draw; -1 aimed | [kit.md](kit.md#more-attachments-player-picks-ash-on-ostrava-session-10) |
| **Heavy grip and recoil stock** | common | stock | heavy belt stubbers | recoil 0 braced | [attachments.md](attachments.md#morcants-heavy-belt-stubber-schematic-3) |
| **Heavy shotgun stock with grenade loops** | common | stock | autoguns and stub rifles, las rifles, shotguns | +1 aimed; Handling -1; 3 grenade loops | [attachments.md](attachments.md#tavis-tiny-schematic-9) |
| **Hollow medicine-cabinet stock** | common | stock | autoguns and stub rifles, las rifles | a stimm, a bandage and a tourniquet inside: he patches from the gun; -1 aimed past ~30 m | [attachments.md](attachments.md#sallows-carbine-schematic-10) |
| **Light rifle stock** | common | stock | autoguns and stub rifles, boltguns, las rifles, shotguns | Handling +2; -1 aimed | [kit.md](kit.md#rifle-stocks-autogun-lasgun-stub-rifle) |
| **Pistol shoulder-stock** | uncommon | stock | bolt pistols, las pistols, needle pistols, plasma pistols, stub pistols | +1 aimed past ~15 m; Handling -1; clipping it on or off is the short move | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Scrap cushioned stock** | common | stock | SMGs, autoguns and stub rifles, boltguns, las rifles, shotguns | recoil -1; -1 aimed past ~30 m | [kit.md](kit.md#optics-lasers-grips-and-sleeves-the-player-day-48) |
| **Spade stock** | uncommon | stock | autoguns and stub rifles, boltguns, las rifles, shotguns | the butt unfolds into a spade: in loose ground (earth, rubble, ash) a beat of digging makes light cover where he lies, half cover after 3 beats; -1 aimed | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Tac rifle stock** | uncommon | stock | autoguns and stub rifles, boltguns, las rifles, shotguns | +1 first shot, +1 aimed; Handling -2 | [kit.md](kit.md#rifle-stocks-autogun-lasgun-stub-rifle) |
| **Tube stock** | common | stock | SMGs, autoguns and stub rifles, boltguns, las rifles, shotguns | Handling +2; +1 on shots inside ~10 m; +1 recoil | [kit.md](kit.md#gun-parts-day-48) |
| **Walking cup** | uncommon | stock | autoguns and stub rifles, boltguns, heavy belt stubbers | he can walk 10 m, not 5, and still fire his whole string, but from the hip: no aimed shots that beat | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Stock magazine slot** | common | stockmag | las rifles | the first reload each fight costs no beat | [attachments.md](attachments.md#kells-officer-schematic-8) |
| **Wrist pommel strap** | common | strap | blades, blunt weapons, power weapons (only: ^(?!.*(glove or fist or knuckle or claws or power claw)).*) | knocked from his hand, it's back in it next beat, free | [kit.md](kit.md#melee-attachments-day-48) |
| **Heavy bowstring** | uncommon | string | bows | range +20 m; a bow needs 5 more STR to draw (a crossbow none) | [bows.md](bows.md#bow-parts-day-48) |
| **Hive-silk bowstring** | uncommon | string | bows (only: ^(?!.*(crossbow or condemnor))) | +1 arrow to every string; range -10 m | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Taped flashlight** | common | tape | SMGs, autoguns and stub rifles, bolt pistols, boltguns, flamers, hand flamers, heavy belt stubbers, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | a lumen on any gun, slot or not; the beat's move to flick on or off; can't blind | [kit.md](kit.md#taped-flashlight) |
| **Taped knife** | common | tape | SMGs, autoguns and stub rifles, boltguns, las rifles, shotguns | a thrust in melee: chains 1, at -1; no Bayonet Charge; works loose on a natural 1 (half a beat to re-tape) | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Horsehair tassel** | common | tassel | blades, power weapons, spears (only: ^(?!.*\bork\b).*(spear or trident or glaive or sword or sabre or cutlass or falchion or scimitar or katana)) | +1 on his first swing at anybody who hasn't fought it yet that fight | [attachments.md](attachments.md#melee-and-shield-parts-day-60) |
| **Throwing balance** | uncommon | throwbal | blades (only: ^(?!.*(two-handed or heavy or great or headsman or huge)).*(knife or machete or hatchet or cleaver or axe)) | can be thrown once like a throwing knife (~10 m) | [kit.md](kit.md#melee-attachments-day-48) |
| **Hair trigger** | uncommon | trigger | SMGs, autoguns and stub rifles, bolt pistols, boltguns, las pistols, las rifles, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | +1 on the first shot of every string; drop-prone | [kit.md](kit.md#more-attachments-player-picks-ash-on-ostrava-session-10) |
| **Match trigger** | uncommon | trigger | SMGs, autoguns and stub rifles, bolt pistols, boltguns, las pistols, las rifles, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | +1 aimed; -1 hip/snap | [kit.md](kit.md#more-attachments-player-picks-ash-on-ostrava-session-10) |
| **Pull-and-release sear** | rare | trigger | autoguns and stub rifles, las pistols, las rifles, needle pistols, needle rifles, stub pistols (only: ^(?!.*(revolver or hammerfall or pump or lever or bolt-action or break-action or light machine gun or las-lmg or las-box or auto laspistol)).*) | fires on the pull and again on the release: +1 shot on every string; +1 recoil; Dirty after ~20 shots, not ~30; doesn't stack with Trigger Finger's extra shots | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Bipod** | common | under | autoguns and stub rifles, boltguns, heavy belt stubbers, las rifles, needle rifles, plasma guns | +2 aimed braced or prone; a beat to set up | [kit.md](kit.md#more-attachments-player-picks-ash-on-ostrava-session-10) |
| **Ergo foregrip** | common | under | SMGs, autoguns and stub rifles, boltguns, las rifles, needle rifles, plasma guns, shotguns | +1 on the first shot | [kit.md](kit.md#foregrips-under-barrel-slot) |
| **Grip monopod** | uncommon | under | SMGs, autoguns and stub rifles, boltguns, las rifles, needle rifles, plasma guns, shotguns | +1 aimed braced; the leg drops in the beat's move, no set-up beat; Handling -1 while it's down | [kit.md](kit.md#optics-lasers-grips-and-sleeves-the-player-day-48) |
| **Handstop foregrip** | uncommon | under | SMGs, autoguns and stub rifles, boltguns, las rifles, needle rifles, plasma guns, shotguns | +2 on the first shot; Handling +1; -1 aimed | [kit.md](kit.md#foregrips-under-barrel-slot) |
| **Hatch-claw foregrip** | common | under | SMGs, autoguns and stub rifles, boltguns, las rifles, needle rifles, plasma guns, shotguns | +2 on STR to force a hatch, door, crate or grate (the claw); no bonus to shots | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Heavy foregrip** | uncommon | under | SMGs, autoguns and stub rifles, boltguns, las rifles, needle rifles, plasma guns, shotguns | +2 aimed; a chain miss costs -2; Handling -1 | [kit.md](kit.md#foregrips-under-barrel-slot) |
| **Lumen foregrip** | uncommon | under | SMGs, autoguns and stub rifles, boltguns, las rifles, needle rifles, plasma guns, shotguns | +1 on the first shot; a lumen (no darkness penalty in the beam, can blind); the switch is free | [kit.md](kit.md#foregrips-under-barrel-slot) |
| **Raked foregrip** | uncommon | under | SMGs, autoguns and stub rifles, boltguns, las rifles, needle rifles, plasma guns, shotguns | recoil -1; -1 on quick-draws | [attachments.md](attachments.md#regular-parts-priced-and-ruled-day-56) |
| **Scrap V grip** | common | under | SMGs, autoguns and stub rifles, boltguns, las rifles, needle rifles, plasma guns, shotguns | +1 hip; snaps off for good on a natural 1 | [kit.md](kit.md#optics-lasers-grips-and-sleeves-the-player-day-48) |
| **Scrap vertical grip** | common | under | SMGs, autoguns and stub rifles, boltguns, las rifles, needle rifles, plasma guns, shotguns | +1 on the first shot; works loose on a natural 1: -1 on shots until half a beat tightening it | [kit.md](kit.md#optics-lasers-grips-and-sleeves-the-player-day-48) |
| **Underslung grapnel** | uncommon | under | autoguns and stub rifles, boltguns, las rifles | a hook and 20 m of line: he fires it into a wall or a ledge (DEX against the spot; the beat's main thing) and climbs ~5 m a beat; on the rope he's in the open and -2 on his shots, as on any rope; -1 aimed | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Underslung grenade launcher** | rare | under | autoguns and stub rifles, boltguns, las rifles | one grenade shot without swapping; -1 aimed; a beat to reload | [kit.md](kit.md#more-attachments-player-picks-ash-on-ostrava-session-10) |
| **Underslung igniter spout** | rare | under | autoguns and stub rifles, boltguns, las rifles | a hand flamer's gout (~6 m line, targets catch fire) as the beat's main thing, no swap; 2 gouts a canister, a beat to change it; -1 aimed | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Underslung shotgun (masterkey)** | uncommon | under | autoguns and stub rifles, boltguns, las rifles | one or two shotgun blasts; -1 aimed | [kit.md](kit.md#more-attachments-player-picks-ash-on-ostrava-session-10) |
| **Coolant bulb** | uncommon | vent | plasma guns, plasma pistols | once a fight, a squeeze drops heat to 0 (the short move); refilled between fights | [attachments.md](attachments.md#new-parts-the-player-day-52) |
| **Heat-sink shroud** | rare | vent | las pistols, las rifles | it sheds 1 heat at the end of every beat he doesn't fire | [attachments.md](attachments.md#regular-parts-priced-and-ruled-day-56) |
| **Open heat sink** | rare | vent | las pistols, las rifles | the gun holds 6 heat before it has to vent, not 3; he can thumb it open any time and dump all of it: the short move, not a whole beat, and anybody right in front of him gets it in the face for 5 HP; at 6 it opens by itself, and he can't shoot next beat; no use on a gun fed by a backpack: the heat's in the pack | [attachments.md](attachments.md#regular-parts-priced-and-ruled-day-56) |
| **Front ejector** *(Custom)* | uncommon | action | SMGs, autoguns and stub rifles | no -1 on the first shot when he peeks out of full cover | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **New lever linkage** *(Custom)* | uncommon | action | autoguns and stub rifles (only: lever) | single lever chains up to 7, double up to 4; above 6, no hit bonuses | [attachments.md](attachments.md#tamsins-ironside-frontier-schematic-17) |
| **Plasteel spring and gas-piston trigger** *(Custom)* | rare | action | grenade launchers | 2 grenades a string; the second -1 for the kick | [attachments.md](attachments.md#holliss-six-bells-schematic-16) |
| **The Super V** *(Custom)* | rare | action | autoguns and stub rifles (only: autogun or columnus) | auto strings up to 12, recoil 0; auto still no hit bonuses | [attachments.md](attachments.md#tamsins-columnus-schematic-18) |
| **Tuned charger** *(Custom)* | uncommon | action | las pistols, las rifles | strings up to 7; no hit bonuses in the string, misses still -1 | [attachments.md](attachments.md#sallows-carbine-schematic-10) |
| **Twin receiver** *(Custom)* | rare | action | autoguns and stub rifles (only: autogun) | TWIN (a switch, free): both barrels fire on every pull: one roll, and a solid hit rolls its damage twice; 2 rounds a pull, 2 more recoil, strings of 3 at the most | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Twin-shell lifter** *(Custom)* | uncommon | action | shotguns (only: pump) | two shells every pull: one roll, + 5 damage, 2 more recoil | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Two-shot hammer** *(Custom)* | rare | action | SMGs, autoguns and stub rifles | the second shot of every string has no recoil and no chain penalty; Dirty after ~20 shots | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Whispering bolt** *(Custom)* | rare | action | autoguns and stub rifles (only: marksman or sniper or anti-materiel or battle rifle) | HERETICAL (Tzeentch). every hit puts its round back in the magazine; a miss uses it up; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps) | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Wind-up drive** *(Custom)* | rare | action | autoguns and stub rifles, heavy belt stubbers, las rifles (only: stubber or machine gun or lmg or hellgun or volley or las-box) | the string starts 2 shorter, then grows by 3 every beat he keeps firing, up to 6 longer than normal; stop for a beat and it starts over (a gun that comes with one uses its own numbers) | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Arc calculator** *(Custom)* | rare | arc | grenade launchers, mortars | +3 on launcher shots past ~30 m, the first shot or a repeat on the same spot; the beams show in smoke | [attachments.md](attachments.md#holliss-six-bells-schematic-16) |
| **Overhead fuse-setter** *(Custom)* | rare | arc | grenade launchers | the round bursts over the spot, not on it: cover with no roof doesn't count; no use under a ceiling | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Smith-balanced blade** *(Custom)* | uncommon | balance | blades | +1 on every swing | [kit.md](kit.md#melee-attachments-day-48) |
| **Dead-true barrel** *(Custom)* | uncommon | barrel | shotguns, stub pistols | range doubled; -1 on quick-draws; a shotgun with one fires slugs only | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Fire crystal** *(Custom)* | rare | barrel | las rifles (only: lasgun) | the gun fires one long beam, not shots: he holds the trigger, one roll a beat, 10 shots off the pack; it gets hotter every beat he keeps it lit, even if he misses: the first beat an ordinary lasgun hit (AP 3); the second a hit rolls its damage twice, at AP 5; the third three times, at AP 7, and it sets them alight; then the crystal needs a beat to cool; if he lets go early it starts cold; keeping the beam on the same person as last beat is +2 to hit, and swinging it onto somebody else is -3, not the usual -1 | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Flat-shot tube** *(Custom)* | rare | barrel | grenade launchers | the grenade flies flat and fast, like a bullet: roll it like a shot, and the dive is 17, not 15; it digs in before it goes off, so the burst is ~2 m wide, not ~5 | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Full-barrel suppressor** *(Custom)* | rare | barrel | SMGs, autoguns and stub rifles, stub pistols | blocks the muzzle slot; silent; recoil -1; jams on a natural 1; heat 1 at 10 shots, 2 at 20, -1 each beat not firing; fired past heat 2 it jams on 1-5; then after the fight a d6: 1-2 broken (a day at a bench), 3 minor adjustments (30 min at a bench, or -1 next fight), 4-6 fine | [kit.md](kit.md#optics-lasers-grips-and-sleeves-the-player-day-48) |
| **Furnace barrel** *(Custom)* | uncommon | barrel | SMGs, autoguns and stub rifles, stub pistols | bullets come out glowing: a solid hit burns on, 3 more damage at the start of their next beat unless somebody digs it out; Dirty after ~20 shots | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Rat-tooth rifling** *(Custom)* | rare | barrel | SMGs, autoguns and stub rifles, stub pistols | each hit in a row on the same person, in one string, gets through one armour level more than the last; a miss or a new target starts it over | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Rot barrel** *(Custom)* | rare | barrel | SMGs, autoguns and stub rifles, stub pistols | HERETICAL (Nurgle). -4 on every shot; AP +1; the rot burns into armour like acid: every 3rd hit on the same person takes 1 off his armour level, even if the armour stopped the bullet, and it stays off for everybody till it's mended; at 0 there's a hole in it; it only burns worn armour up to carapace, nothing heavier, and not hide, force fields or vehicles; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps) | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Short finned barrel** *(Custom)* | uncommon | barrel | autoguns and stub rifles (only: autogun or columnus) | +1 inside ~10 m, range halved; strings of 8+ build 1 heat, the fins shed 1 when it doesn't fire; Handling -1 | [attachments.md](attachments.md#tamsins-columnus-schematic-18) |
| **Shot accelerator** *(Custom)* | rare | barrel | SMGs, autoguns and stub rifles, heavy belt stubbers, shotguns, stub pistols | +2 AP (gets through and dents); range half as far again; inside ~15 m a shrugged hit counts 2 toward wear-down and a hit that gets through does 10 more HP; +1 heat every 6 shots, vent at 3 | [kit.md](kit.md#gun-parts-day-48) |
| **Silver-lined barrel** *(Custom)* | rare | barrel | SMGs, autoguns and stub rifles, heavy belt stubbers, shotguns, stub pistols | ordinary bullets come out of it blessed: a blessed weapon against daemons (their flesh can't shrug it); a priest blesses the lining again after each mission | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Bio-scanner firing pin** *(Custom)* | rare | biolock | SMGs, autoguns and stub rifles, bolt pistols, boltguns, heavy belt stubbers, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | bonded to one owner's hands: nobody else can fire it until it's hacked (INT tech vs 15, a bench, an hour; fail by 5+ fries the pin); bloody or gloved hands: a natural 1 doesn't read, half a beat to wipe and regrip; picked up mid-fight it's hidden (half a beat and Perception vs 13 to spot), fired blind the shooting that beat is gone | [kit.md](kit.md#optics-lasers-grips-and-sleeves-the-player-day-48) |
| **Floating bolt** *(Custom)* | uncommon | bolt | SMGs, autoguns and stub rifles | no recoil on the first 5 shots of a string; Dirty after ~20 shots | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Slick bolt** *(Custom)* | uncommon | bolt | autoguns and stub rifles (only: bolt-action or hunting rifle or sniper rifle) | a bolt-action fires 1 more shot every string, and a clip goes in with the short move | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Extra shot chamber** *(Custom)* | uncommon | chamber | mortars | a fold-out chamber holding one round: swung in, it fires a second round the same beat (same spot or one within ~10 m); refilling it is the loader's beat | [scrap.md](scrap.md#flamer-and-mortar-parts-day-48) |
| **Arc coil** *(Custom)* | rare | coil | SMGs, autoguns and stub rifles, heavy belt stubbers | when a shot puts somebody Down, a shock jumps to one more person within ~5 m: 2d6 + 3; once a beat; 6 jumps a las pack | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Charge coil** *(Custom)* | rare | coil | autoguns and stub rifles (only: battle rifle or marksman or sniper or anti-materiel or hunting rifle) | a beat to charge it (the main thing), then the next shot does + 10 damage, and + 10 more on a headshot; 5 charges a las pack | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Promethium can and blade line** *(Custom)* | rare | coil | blades, chain weapons | heavy: -2 to parry with it, Handling -1; lit (on/off free): -1 on swings, a hit sets the target alight on a d6 5-6; 1 charge a lit beat, 6 to a can (a fire bottle or a flamer canister refills it) | [kit.md](kit.md#melee-attachments-day-48) |
| **Stacking coil** *(Custom)* | rare | coil | SMGs, stub pistols | charge it for the short move, and the next pull lets go three rounds at once: one roll, and a hit rolls its damage twice; once a beat | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Chapel bell** *(Custom)* | uncommon | counter | SMGs, autoguns and stub rifles, shotguns, stub pistols | rings when the gun runs dry: every friend within ~20 m gets +1 on his next roll (+2 on a break check); everybody else hears he's empty too | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Helm-linked ammo counter** *(Custom)* | uncommon | counter | SMGs, autoguns and stub rifles, bolt pistols, boltguns, flamers, hand flamers, heavy belt stubbers, heavy weapons, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | he always knows his count: never caught dry | [attachments.md](attachments.md#sorels-hellgun-schematic-14) |
| **Pack link** *(Custom)* | uncommon | counter | SMGs, autoguns and stub rifles, shotguns, stub pistols | +1 while a friend within ~10 m has a pack link on his gun too (+1 at the most) | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Stacking breech** *(Custom)* | rare | counter | autoguns and stub rifles (only: sniper or anti-materiel or marksman) | for the beat's main thing he loads the rest of the magazine nose to tail and fires it all at once: + 5 damage for each round past the first (+ 15 at the most); four charges push it faster, so there's no penalty for distance; and the kick costs him his next short move | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Blaze force enhancer** *(Custom)* | rare | enhancer | blades, psyker staffs (only: force (sword or greatsword or staff or stave or blade) or blaze force or scrap force or witch-knife or \bstaff\b or \bstave\b) | imbued (a psyker's hands): a hit does 10 more HP (1.0); a raw 1-3 on an imbued swing and the warp flings it out of his hands (~d6 m; a beat to fetch) | [kit.md](kit.md#melee-attachments-day-48) |
| **Blight cradle** *(Custom)* | rare | feeder | grenade launchers | HERETICAL (Nurgle). where the grenade bursts it leaves a pool of rot ~3 m wide for 3 beats: anybody in it takes 5 HP a beat, whatever he's wearing (a CON save against 13 stops it for that beat), and somebody who goes Down in it leaves another; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps) | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **False-light cradle** *(Custom)* | rare | feeder | grenade launchers | HERETICAL (Tzeentch). everybody near sees the grenade land where it isn't: a CON save against 13 (a purity seal helps), or he dives right onto it and takes the whole blast; pass it and he can dive clear as normal; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps) | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Open-bolt feeder** *(Custom)* | uncommon | feeder | heavy belt stubbers | Dirty after ~60 shots; a Dirty stubber doesn't jam | [attachments.md](attachments.md#morcants-heavy-belt-stubber-schematic-3) |
| **Tuned field** *(Custom)* | uncommon | field | power weapons | its cell holds +5 power-mode swings | [kit.md](kit.md#melee-attachments-day-48) |
| **Caged spirit** *(Custom)* | rare | generator | SMGs | an old, bad-tempered machine spirit: noise and pain wake it up. After 6 hits, his or theirs, it's awake: for 2 beats it works the bolt itself, and his strings are 4 longer with no recoil; then it sleeps again; putting the gun away sends it to sleep too | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Hot-shot supercharger** *(Custom)* | rare | generator | las pistols, las rifles (only: hellgun or hellpistol or hell revolver or hell shotgun or hot-shot or volley gun) | two armour tiers harder (through ceramite plate at any range; through power armour / ceramite-forged inside ~15 m on a solid hit); every shot burns 2 charges (a 30-shot pack gives 15); its cooling loop: no extra heat (heat as normal); not with the Mechanicus pattern hot-shot pack (one or the other) | [attachments.md](attachments.md#the-players-designs-day-52) |
| **Intensified laser generator** *(Custom)* | rare | generator | las rifles | 3 pack a shot: +1 aimed, through ceramite-forged; a string of 3 adds 1 heat | [attachments.md](attachments.md#isks-patience-schematic-7) |
| **Trickle charger** *(Custom)* | rare | generator | las pistols, las rifles | the pack fills itself, 5 shots for every beat he doesn't fire; left alone overnight it fills 3 dead packs as well; changing its pack takes the whole beat | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Angled side grip** *(Custom)* | common | grip | heavy belt stubbers | recoil 1 on the move | [attachments.md](attachments.md#morcants-heavy-belt-stubber-schematic-3) |
| **Blood cup** *(Custom)* | rare | grip | SMGs, autoguns and stub rifles, bolt pistols, boltguns, stub pistols | HERETICAL (Khorne). when it puts somebody Down he gets 5 HP back, once a beat, never above his full HP; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps) | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Rapture grip** *(Custom)* | rare | grip | SMGs, autoguns and stub rifles, bolt pistols, boltguns, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | HERETICAL (Slaanesh). when anybody grabs it, spikes come out of the guard and go right through his hand, glove and all: 5 HP, every time; while he's holding it he feels no pain (being Hurt or Badly hurt takes nothing off his rolls, and he can still sprint) and every shot's +1; once he's held it for 3 whole beats of a fight, all of it feels wonderful, the noise, the blood, the dying, even his own wounds: +2 on every roll he makes, on top of the +1; he lets go and it all stops; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps) | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Tithe needle** *(Custom)* | rare | grip | stub pistols | a needle goes into his palm: it takes some of his blood (5 HP) and gives him a combat drug back, so his hands go dead steady and every shot in that string is +2; it works on him, not on the bullet; not when he's Badly hurt or worse | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Cautery guard** *(Custom)* | uncommon | heatguard | chain weapons | once a fight, for the short move, he presses the hot guard to a wound: 10 HP back, never above 40, and it stops bleeding; -1 on his next roll | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Partner's clip** *(Custom)* | uncommon | holster | las pistols, stub pistols | it holds a loaded magazine for his other pistol, point up: he pushes the empty pistol down onto it and it's loaded; as long as he has a loaded spare for it, that reload is free | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Tuned igniter** *(Custom)* | uncommon | igniter | flamers, hand flamers | the gout opens ~2 m wide at the far end and catches anyone close together | [attachments.md](attachments.md#holliss-hand-flamer-schematic-2) |
| **Walk-up cam** *(Custom)* | rare | limiter | autoguns and stub rifles | after two body hits in a row on the same person, the next shot at his head costs +3, not +5 | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Bridged double-cell belt pack** *(Custom)* | uncommon | mag | las pistols (only: hellpistol) | 60 shots on the cable | [attachments.md](attachments.md#teys-hellpistol-schematic-4) |
| **Dual canister cradle** *(Custom)* | uncommon | mag | hand flamers | 8 bursts before a reload | [attachments.md](attachments.md#holliss-hand-flamer-schematic-2) |
| **Mine cassette** *(Custom)* | rare | mag | shotguns (only: auto-shotgun or box-fed or combat shotgun) | sealed magazines: a spare full one can be set on the floor as a shrapnel mine (a beat) | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Return line** *(Custom)* | rare | mag | las pistols, las rifles (only: hellgun or hellpistol or hot-shot) | changes the gun from mags to a backpack: 120 shots off a las backpack cell, whose own rules still count (a string of 5 builds 1 heat; vent at 3; hit with 2 or more in it, it can burst); a second pipe in the cable brings that heat back to a second, lower barrel: whenever he likes, he can send all of it out with the first shot of his string, +5 damage for each heat in the pack, +15 at the most; hit or miss, the pack's empty again, and he hasn't lost a beat to venting | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Rot gland** *(Custom)* | rare | mag | SMGs, autoguns and stub rifles, stub pistols | HERETICAL (Nurgle). it wets every bullet: each hit that gets through is 1 infection, and at the start of every beat they lose 1 HP for each one they've got, till they get antitoxin or a medic patches them; the wound glows green: in the dark, everybody's +1 to spot them and to hit them; no good on the dead, daemons or machines; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps) | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Second mouth** *(Custom)* | rare | mag | autoguns and stub rifles (only: autogun) | the gun has two breeches, and a magazine for each: the first one fires; the side one only feeds: in any beat he doesn't fire, up to 12 rounds go out of the side magazine and into the main one, on top, so they come out first and stay what they were (AP is AP); any auto magazine fits the side, his or a dead man's, and putting one in is the short move; while a side magazine's feeding it, a Dirty gun jams on 1-3, not just on a 1 | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Smoke-capsule well** *(Custom)* | rare | mag | SMGs, stub pistols (only: ^(?!.*(revolver or hammerfall or hand cannon)).*) | put somebody Down and the next reload is free, once a beat: a capsule cracks and black smoke rolls off him (~3 m, till the end of his next beat); he gets a free short move in it, nobody can aim at him, and if he's behind cover when it clears they have to find him again (d20 + WIS against his d20 + DEX and Stealth); needs a loaded spare | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Sweet-thorn cylinder** *(Custom)* | rare | mag | stub pistols (only: revolver) | HERETICAL (Slaanesh). every hit leaves a thorn in them; the third in the same person sets them all off: + 10 damage, and he loses his next short move; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps) | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Twin feed tray** *(Custom)* | uncommon | mag | heavy belt stubbers | twice the rounds; two belt types, switched with a lever | [attachments.md](attachments.md#morcants-heavy-belt-stubber-schematic-3) |
| **Twin side-by-side tubes** *(Custom)* | uncommon | mag | autoguns and stub rifles (only: lever) | 36 rounds; Handling -1 | [attachments.md](attachments.md#tamsins-ironside-frontier-schematic-17) |
| **Two-size magazine well** *(Custom)* | uncommon | mag | SMGs (only: ^(?!.*(gyre or hive spinner)).*(ironside or stub pdw or submachine gun)) | takes stub or heavy stub magazines, whichever he puts in; the round decides what it does | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Better motor** *(Custom)* | uncommon | motor | chain weapons | crits on 19-20; a natural 1 on a swing throws the chain (a beat to reseat) | [attachments.md](attachments.md#kells-chain-axe-schematic-5) |
| **Custom range-finder** *(Custom)* | uncommon | mount | autoguns and stub rifles, boltguns, las rifles, needle rifles, plasma guns (needs a scope) | +2 aimed past ~30 m (rides the scope) | [attachments.md](attachments.md#isks-patience-schematic-7) |
| **Bite switch** *(Custom)* | rare | mselector | chain weapons | BITE: one swing a beat, a hit does 10 more HP; flipped before the swing | [attachments.md](attachments.md#kells-chain-axe-schematic-5) |
| **Rev trigger** *(Custom)* | rare | mselector | chain weapons | he holds it down and the motor climbs while the teeth are biting: every swing that lands winds it up, to 3 at the most; he can spend them all on one swing: +1 to hit for each, and the teeth climb over a shield's rim, so it gives no bonus; a beat without a hit and it winds down | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Gravebone muzzle** *(Custom)* | rare | muzzle | SMGs, autoguns and stub rifles, shotguns, stub pistols | HERETICAL (Nurgle). if he hasn't moved this beat, a solid hit and dead hands hold the target till the end of their next beat (STR 15 tears loose, and takes the beat); every fifth person it puts Down costs him 10 HP; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps) | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Shatter crown** *(Custom)* | rare | muzzle | heavy belt stubbers | scores each round so it breaks up when it hits: anyone within ~2 m of the target takes half; AP 1 less | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Snare spool** *(Custom)* | rare | muzzle | SMGs, autoguns and stub rifles, stub pistols | every shot drags a loop of wire, and a hit leaves it on them, even if armour stops the bullet; 3 loops on one person tie his legs: no short move, no sprint and no diving clear till he cuts loose (his short move with a blade in hand, his main thing without one); hit two people in one string and they're tied to each other, and neither gets more than ~3 m from the other till one of them cuts it; STR 40 or more just snaps it; a spool lasts one magazine | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Walking plate** *(Custom)* | rare | muzzle | heavy belt stubbers | one string across up to 3 standing abreast; the swap's -1 once per extra target | [attachments.md](attachments.md#morcants-heavy-belt-stubber-schematic-3) |
| **Ballistic cogitator** *(Custom)* | rare | optic | autoguns and stub rifles, las rifles, needle rifles (only: marksman or sniper or anti-materiel or battle rifle or long-las or hunting or needle) | range doubled, and wind, rain and haze cost him nothing; Handling -1, and -1 on quick-draws | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Custom long-range scope** *(Custom)* | uncommon | optic | autoguns and stub rifles, boltguns, las rifles, needle rifles, plasma guns | +2 aimed past ~30 m (as the 10x scope: -1 hip/snap and inside ~15 m) | [attachments.md](attachments.md#vargas-mercy-schematic-6) |
| **Mite hive** *(Custom)* | epic, never rolled | optic | las rifles (only: kasr mandate) | a second barrel, and a tank of mites: tiny machines that eat metal and make more of themselves; it holds 5 loads; a body he puts Down with the gun is 1 load by the next beat (they follow the light to it, eat the metal and come back; the armour and guns are scrap), and so is a gun, blade or plate he feeds it by hand, as his main thing; 1 LOAD, his short move: they go after somebody alive that he's hit this beat and eat 1 off their armour level every beat, up to carapace, nothing heavier; they come home when it's all gone or that person's Down, and they're lost if that person spends the main thing getting them off; 3 LOADS, his short move: one shot out of the top barrel, which goes off where it hits like an impact frag (2d6 + 3, AP 4, ~5 m, nobody can dive clear) and takes 1 off everybody's armour level | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Ricochet analysis** *(Custom)* | rare | optic | autoguns and stub rifles, las rifles | it shows him where a shot goes after it bounces: if he knows where somebody is and there's a hard wall or floor to use, he can bank one round their cover at -3, and the cover doesn't count; -1 on quick-draws | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Scan-lock targeter** *(Custom)* | rare | optic | SMGs, autoguns and stub rifles, bolt pistols, boltguns, heavy belt stubbers, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | takes the optic and the laser slot both; +2 on every shot, aimed or hip; in heavy smoke, a jamming field or a warp-tainted field it goes blind and gives nothing | [attachments.md](attachments.md#the-players-designs-day-52) |
| **Self-zeroing sight** *(Custom)* | rare | optic | autoguns and stub rifles (only: marksman or battle rifle or hunting or stub rifle) | it watches where each headshot lands and corrects itself: each one that hits makes the next cost 1 less, down to +2, not +5; a miss and it has to start over; Handling -1 | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Spirit analyzer** *(Custom)* | rare | optic | SMGs, stub pistols | MARK, the short move: up to four people he can see; for 3 beats his shots at them take no -1 for switching between them. SCAN: it reads an item or a face and sends it to a slate; once it has a name for a face it never forgets it, whatever they're wearing. LINK: it can talk to nearly any machine (a lock, a cogitator, a vox, a turret), and the spirit hacks it by itself: d20 + 4 against 15, the beat's main thing, one try a day on each; miss by 5 or more and the machine knows it was touched. Blind in a jamming field | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Overdrive** *(Custom)* | rare | overdrive | chain weapons | once a mission, ~30 s: armor counts 2 lower against it, advantage in mob pushes; then done for the fight; a natural 1 while running burns the motor | [attachments.md](attachments.md#shameholders-overdrive-tamsin) |
| **Palm lock** *(Custom)* | rare | palmlock | blades, blunt weapons, chain weapons, power weapons (only: ^(?!.*(glove or fist or knuckle or claws or power claw)).*) | anybody else who grips it: CON 13, or he drops it and loses his next beat | [attachments.md](attachments.md#melee-and-shield-parts-day-57) |
| **Safe-action trigger** *(Custom)* | uncommon | pin | SMGs, autoguns and stub rifles, bolt pistols, boltguns, las pistols, las rifles, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols (needs Hair trigger) | a small trigger inside the big one: the hair trigger is never drop-prone, with nothing to pull; it doesn't stop a finger that's on it too early | [attachments.md](attachments.md#teys-hellpistol-schematic-4) |
| **Triangle-tipped point** *(Custom)* | uncommon | point | blades, power weapons (only: knife or dagger or stiletto or sword or sabre or cutlass or shank or blade or spear) | a hit that lands: -1 on their next swing; downed by it: -3 on the survival d6 | [kit.md](kit.md#melee-attachments-day-48) |
| **Arc prongs** *(Custom)* | rare | prongs | power weapons | a hit that lands also does half its damage to one more enemy within ~2 m; each time costs 3 swings of the cell | [attachments.md](attachments.md#melee-and-shield-parts-day-57) |
| **Burst cam** *(Custom)* | rare | selector | SMGs, stub pistols | every pull is a burst on one roll; a solid hit rolls its damage twice; 2 pulls a beat at most | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Charge trigger and capacitor** *(Custom)* | rare | selector | las pistols, las rifles | a charge beat draws up to 30 pack, next beat one bolt: 25-30 plasma punch, 20-24 hellgun + heavy carapace, 10-19 hellgun; fire it next beat or lose it; 20+: a vent beat | [attachments.md](attachments.md#corvanes-shotlas-schematic-11) |
| **Charge-hold trigger** *(Custom)* | uncommon | selector | las pistols | hold the trigger through one shot of a string (it doesn't fire): the next shot gets +2 AP, up to carapace, for 10 HP; once a string | [las.md](las.md#charge-hold-trigger-custom) |
| **Energy selector (LIGHT / MED / HEAVY)** *(Custom)* | rare | selector | las rifles (only: hellgun or hot-shot) | MED: 2 pack a shot, heavy carapace at any range, +1 heat a string; HEAVY: 3 pack a shot, through ceramite-forged, +2 heat a shot; vent at 3 | [attachments.md](attachments.md#vargas-mercy-schematic-6) |
| **Heavy-burst switch** *(Custom)* | rare | selector | flamers, hand flamers | one pull spends 2 bursts: everyone hit loses 10 more HP; no flame the next beat | [attachments.md](attachments.md#holliss-hand-flamer-schematic-2) |
| **Plasma charge (hold the trigger)** *(Custom)* | rare | selector | plasma guns, plasma pistols | quick: one shot, +10 HP, +2 heat, 2 cell; full: hold a beat, +20 HP, +3 heat, 3 cell | [attachments.md](attachments.md#ferros-ryza-plasma-pistol-schematic-15) |
| **Rate selector (HIGH)** *(Custom)* | rare | selector | heavy belt stubbers | HIGH: strings up to 12; Dirty at ~30 and jams on a natural 1; recoil 1 braced, 2 moving | [attachments.md](attachments.md#morcants-heavy-belt-stubber-schematic-3) |
| **Three-round burst with its tower grip** *(Custom)* | rare | selector | las rifles | a string is 2 bursts, each one roll of 3 bolts: a hit does its damage, one armour tier harder, 3 hits toward wear-down; 3 pack a burst | [attachments.md](attachments.md#sorels-hellgun-schematic-14) |
| **Three-way selector with a rapid feeder** *(Custom)* | rare | selector | stub pistols (only: autopistol) | SAFE / BURST (strings up to 5) / AUTO (strings up to 8, no hit bonuses; from the 13th straight round a shot die of 1-3 jams); not drop-prone | [attachments.md](attachments.md#daces-autopistol-schematic-1) |
| **Twin-shot switch** *(Custom)* | rare | selector | las rifles | TWIN: a hit does its damage, one armour tier harder, 2 hits toward wear-down; 2 pack a shot | [attachments.md](attachments.md#kells-officer-schematic-8) |
| **Auto-sensor** *(Custom)* | rare | siderail | SMGs, autoguns and stub rifles, boltguns, las rifles, needle rifles, plasma guns | an invisible scanner beam that beeps on a body (a friendly in a different tone); in use: no darkness or smoke penalty on its target; he shoots people he can't see behind smoke, darkness or light concealment (foliage, cloth, a thin plank wall) at normal odds, not through solid walls (brick, steel); never hits a friendly by mistake; one less shot in every string while he uses it | [attachments.md](attachments.md#the-players-designs-day-52) |
| **Heartbeat scanner** *(Custom)* | rare | siderail | SMGs, autoguns and stub rifles, boltguns, las rifles, needle rifles, plasma guns | heartbeats through walls to ~30 m; while he watches it, nobody with a heartbeat surprises him | [attachments.md](attachments.md#brenners-accatran-schematic-12) |
| **Kinetic concentrator** *(Custom)* | rare | siderail | SMGs, autoguns and stub rifles, las rifles | every 3rd shot in a string carries a shock (every 2nd on a las gun); when that one hits, roll a d5, even if armour stops the bullet: 1, they're shocked, -2 on everything next beat, then it's gone; 2, their gun malfunctions, and the DM says how; 3, it zaps them for 2 damage that no armour stops, on top of whatever the bullet did; 4, nothing; 5, it locks them up, and they lose their short move next beat, the DM says how; sealed power armour (Sisters, Space Marines) stops all of it but the 2 damage | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Tracking gyro** *(Custom)* | rare | siderail | autoguns and stub rifles, heavy belt stubbers | +1 once he's kept it on the same person for a full beat, +2 after two; a new target starts it over; Handling -1 | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Pox bells** *(Custom)* | rare | sleeve | SMGs, autoguns and stub rifles, bolt pistols, boltguns, las pistols, las rifles, meltaguns, needle pistols, needle rifles, plasma guns, plasma pistols, shotguns, stub pistols | HERETICAL (Nurgle). he shakes it (his short move), and every poxwalker that can hear the bells does what he wants till he rings again (~50 m, or ~25 m in a loud fight); if he goes Down, or they can't hear him any more, they turn on whatever's alive and nearest, him too; if a herder's ringing against him, they follow the nearer bell; it jingles when he moves: -2 to sneak; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps) | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Red leash** *(Custom)* | rare | sleeve | SMGs, autoguns and stub rifles, boltguns, las rifles, stub pistols | HERETICAL (Khorne). being hurt makes him better with it, not worse: Hurt is +1 on his shots, not -1, and Badly hurt is +2, not -2; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps) | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Shroud coil** *(Custom)* | rare | sleeve | SMGs, autoguns and stub rifles, las rifles, stub pistols | a small field in the grip that his running winds up: when he spends the beat sprinting with it in his hands, shots at him need 3 more to hit; it stops when he does | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Thruster** *(Custom)* | rare | thruster | blades, blunt weapons, power weapons (only: sledge or thunder hammer or great ?(hammer or maul) or two-handed.*(hammer or maul) or (hammer or maul).*two-handed or great ?axe or two-handed.*axe or axe.*two-handed) | lit: one swing that beat, and a block doesn't stop it, only a parry; then -2 on his next defence; 3 burns a can | [attachments.md](attachments.md#melee-and-shield-parts-day-57) |
| **Arc tracker (bow)** *(Custom)* | uncommon | tracker | bows (only: ^(?!.*condemnor)) | range doubled; arcs over cover: one level lighter; no beams | [bows.md](bows.md#bow-parts-day-48) |
| **Traverse tripod (ARC fire)** *(Custom)* | rare | tripod | heavy belt stubbers | set up as a main thing, no recoil; ARC: everyone in the arc -2 on their shots next beat, breaking cover draws a free shot | [attachments.md](attachments.md#morcants-heavy-belt-stubber-schematic-3) |
| **Tube selector** *(Custom)* | uncommon | tubesel | autoguns and stub rifles (only: lever) (needs Twin side-by-side tubes) | each tube its own load; flicking it is free | [attachments.md](attachments.md#tamsins-ironside-frontier-schematic-17) |
| **Arc-stake rack** *(Custom)* | rare | under | grenade launchers | 6 steel stakes, fired off the muzzle in place of a grenade: two that land within ~5 m of each other make a shock fence for 4 beats (crossing it: 2d6 + 3 and no short move); picked up after the fight and charged off a las pack | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Bending wedge** *(Custom)* | epic, never rolled | under | stub pistols (only: magnum wedge) | XENOS. 6 bent shots a day: a bent shot ignores light, half and heavy cover, shields and anybody in the way, as long as there's a gap to come round; somebody right round a corner is hit at -3, if he knows where they are; no bending inside ~5 m | [attachments.md](attachments.md#the-odd-guns-parts-day-56) |
| **Custom bipod** *(Custom)* | common | under | autoguns and stub rifles, boltguns, heavy belt stubbers, las rifles, needle rifles, plasma guns | braced or prone, a chain miss costs no -1; a beat to set up | [attachments.md](attachments.md#isks-patience-schematic-7) |
| **Underslung krak launcher** *(Custom)* | rare | under | autoguns and stub rifles, las rifles | one krak a beat out to ~60 m, rolled like a throw; a beat to reload | [attachments.md](attachments.md#tavis-tiny-schematic-9) |
| **Bottle radiator (scrap)** *(Custom)* | common | vent | las pistols, las rifles (only: hellgun or hellpistol or hell revolver or hell shotgun or hot-shot or volley gun) | running it hot builds heat only every second string; the bottle's refilled after every fight; a natural 1 bursts it: no use till it's mended | [attachments.md](attachments.md#teys-hellpistol-schematic-4) |
| **Sealed cooling loop** *(Custom)* | rare | vent | las pistols, las rifles (only: hellgun or hellpistol or hell revolver or hell shotgun or hot-shot or volley gun) | running it hot builds heat only every second string; sealed, nothing to refill; Handling -1 | [attachments.md](attachments.md#teys-hellpistol-schematic-4) |
| **Third vent channel** *(Custom)* | uncommon | vent | plasma guns, plasma pistols | sheds 1 heat at the end of every beat | [attachments.md](attachments.md#ferros-ryza-plasma-pistol-schematic-15) |

**Custom parts not in the roll:**
- **Stinger's frame rails; Dace's top and bottom rails:** no rule of their own.
- **Sorel's and Six Bells' adjustable tube stocks:** they rule as the light rifle stock, which is on the list.
- **Ferro's matched fill:** it's matched to Ferro's own reclamator.
- **The Columnus magwell cut:** it takes Stinger's sticks: Tamsin's guns only.
- **The Frontier's plasteel tube springs:** no rule of their own.
- **Sorel's blacklight visor:** helm gear, not a gun part: the DM gives it to a tracker.
- **Varga's drop rig and harness lanyard:** jumper gear, not gun parts: the DM gives them to a jumper.

### New parts (the player, day 52)

**Added by the player's approval, day 52: all 43 approved** (from [the draft](attachments-draft.md), kept for the record;
one change: #23, the rail-clad handguard's two laser-slot bonuses stack). **Regular parts:** sold, and rolled on enemies by
rarity like the rest of the list (13 common, 24 uncommon, 6 rare). Priced day 56 ([the prices](#regular-parts-priced-and-ruled-day-56)).
Same slots as the sheet, **one part a slot**, with two notes the roller knows: **the rail-clad handguard's side rail
takes a second laser-slot part**, and **the taped knife never goes on a gun with a bayonet fixed** (it needs no slot, like
the taped flashlight, and a gun takes one taped thing). Their rows in the rollable list above link here.

**Fits, short:** *pistols* = bolt, las, needle, plasma and stub pistols; *rifles* = autoguns and stub rifles, boltguns,
las rifles, needle rifles, plasma guns; *sight guns* = pistols, rifles, SMGs, shotguns and meltaguns (what the holo sight
fits). **Sidearm** marks a part for pistols (the coolant bulb fits plasma pistols too).

**Guns** (34):

| Attachment | Rarity | Slot | Fits | What it does | Flavour |
| --- | --- | --- | --- | --- | --- |
| **Ember-glass sight** | rare | optic | sight guns | sees heat: no darkness or smoke penalty on warm targets; blind to cold ones (servitors, the walking dead, machines); any fire in view (a flamer's gout, a burning body, a melta shot) whites it out: -1 through it that beat | A Mechanicus heat-lens: men glow like coals through the smoke, and a burning drum blots out half the world. |
| **Deflection-ring sight** | uncommon | optic | rifles, SMGs, shotguns, heavy belt stubbers | aimed shots count a moving target one band slower (running +2 as +1, walking +1 as nothing, abnormally fast +3 as +2); -1 aimed past ~60 m | Munitorum anti-air pattern: wire rings on a post, made for shooting at things that won't stand still. |
| **Servo-lens sight** | rare | optic | rifles, heavy belt stubbers | +1 aimed at any range, +1 more past ~60 m; no close-range penalty; -1 quick-draw; on a natural 1 it sulks: no bonus until someone spends a beat on the litany of focus | A brass lens-barrel with a whirring focus servo and a small, touchy machine spirit that hates being knocked. |
| **Glow-bead sights** | common | optic | **Sidearm:** pistols | +1 aimed inside ~15 m in the dark or in smoke (he sees his sights; the darkness penalty on the target still applies); nothing in daylight | Underhive iron sights with a dab of lumin-paint on each post: the poor man's night sight. |
| **Corner-glass periscope** | uncommon | mount | rifles | from full cover (a corner, a parapet) he shoots without peeking out, so there's no window for their 2 shots; but every shot -3 and no hit bonuses in the string; folding the mirror out is the short move | Siege-trench issue: an angled mirror box on the side rail, so a man can shoot over the parapet and keep his head below it. |
| **Leather cheek-weld** | common | cheek | autoguns and stub rifles, boltguns, las rifles, shotguns | +1 on aimed shots after the first in a string, at the same target; -1 on swap shots (his face is glued to the stock) | A sweat-dark leather pad laced round the stock; old marksmen swear by it, young ones call it a pillow. |
| **Pencil-beam lumen** | common | laser | sight guns, flamers, heavy belt stubbers | no darkness penalty on the one target in the beam, out to ~30 m; he isn't lit up (only someone in the beam's line sees it); can't blind; no help on swap shots | A hive-enforcer's spotlamp ground down to a finger of light: it finds one man and shows nobody where it came from. |
| **Pull-and-release sear** | rare | trigger | semi-automatics only: las pistols, las rifles, stub pistols, autoguns and stub rifles, needle pistols, needle rifles (not revolvers, pumps, levers, bolt-actions or anything on auto) | fires on the pull and again on the release: +1 shot on every string; +1 recoil; Dirty after ~20 shots, not ~30; doesn't stack with Trigger Finger's extra shots | A heretek's sear, half outlawed on most forge worlds: the gun barks on the squeeze and again on the let-go. |
| **Grip-safety lever** | uncommon | pin | pistols, rifles, SMGs, shotguns (where a hair trigger fits) | a lever in the back of the grip: the gun fires only while it's squeezed, so it's never drop-prone (hair trigger or not); -1 on the first shot after a quick-draw | Arbites issue: the gun is dead iron until a hand closes round it. |
| **Heat governor** | uncommon | limiter | plasma guns, plasma pistols | strings capped at 2; heat builds 1 per 3 shots, not 1 per 2 | A Mechanicus throttle-cam that won't let the trigger outrun the coils; the tech-priests call it patience, the gunners call it the nanny. |
| **Underslung igniter spout** | rare | under | autoguns and stub rifles, boltguns, las rifles | a hand flamer's gout (~6 m line, targets catch fire) as the beat's main thing, no swap; 2 gouts a canister, a beat to change it; -1 aimed | Hive-militia work: a hand flamer's guts strapped under the barrel, its pilot light hissing by the shooter's knuckles. |
| **Hatch-claw foregrip** | common | under | rifles, SMGs, shotguns | +2 on STR to force a hatch, door, crate or grate (the claw); no bonus to shots | Voidship boarding issue: a pry bar with a gun bolted on top, or a gun with a pry bar under it, depending who you ask. |
| **Trench spike** | common | bayonet | autoguns and stub rifles, las rifles | a spear thrust in melee as the bayonet (chains 2; Bayonet Charge), but no +1 to strike first; a thrust that lands gets +2 AP | A triangular Krieg-pattern spike with no edge at all, made to go through a greatcoat and the man in it. |
| **Spade stock** | uncommon | stock | autoguns and stub rifles, boltguns, las rifles, shotguns | the butt unfolds into a spade: in loose ground (earth, rubble, ash) a beat of digging makes light cover where he lies, half cover after 3 beats; -1 aimed | Siege-regiment engineers' pattern: the butt is a shovel, because the regiment never stops digging. |
| **Pistol shoulder-stock** | uncommon | stock | **Sidearm:** pistols | +1 aimed past ~15 m; Handling -1; clipping it on or off is the short move | A folding wire stock that clips to the grip; frontier officers carry one for the shots a pistol was never meant to make. |
| **Duckbill spreader** | uncommon | muzzle | shotguns (not sawn-offs) | inside ~10 m a hit also clips one man within ~1 m of the target for 5 HP, where his armour doesn't shrug it; range halved | A flattened steel beak on a riot gun's muzzle, for narrow hab corridors and the crowds packed into them. |
| **Shot-through dust cap** | common | muzzle | sight guns but plasma and meltaguns; heavy belt stubbers | capped, the gun can't go Neglected from mud, grit, sand, vacuum or a gale; the first shot blows it off (no penalty); one cap a fight | Munitorum waxed-paper caps in a tin of twenty: the first round blows one off, and the barrel stays clean until it does. |
| **Clamped twin magazines** | common | mag | SMGs, autoguns and stub rifles, stub pistols (magazine-fed only) | two loaded magazines clamped together: every second reload (flipping to the other) is only the short move, and he keeps the old magazine and its rounds; Handling -1 | Catachan habit made into a Munitorum part: two mags clamped side by side, so the next one is always under the thumb. |
| **Crank-dynamo las pack** | uncommon | mag | las pistols, las rifles (not hot-shot guns) | 40 shots, not 45; cranked by hand, a dead pack is back to 10 shots in ~10 minutes, anywhere, no charging station | Guardsmen swear a las pack charges in a campfire; this one has a crank handle instead, and blisters to prove it. |
| **Brace-cuff grip** | uncommon | grip | SMGs, autoguns and stub rifles, boltguns, las rifles, shotguns | a cuff locks the gun to his forearm: a long gun fired one-handed (Handling +4, Spin-cock) takes 1 less on every shot; -1 quick-draw | An enforcer's trick from the hive-spires: a leather cuff and a hinge, so the off hand can hold a rope, a door or a wounded man. |
| **Knuckle-bow grip** | common | grip | **Sidearm:** pistols | a punch with the gun hand hits as rivet knuckles, the pistol still in hand; -1 quick-draw (it snags) | Underhive gang fashion: a brass bow round the grip, for when the slugs run out and the argument doesn't. |
| **Ash-weave grip wrap** | uncommon | sleeve | plasma guns, plasma pistols | an overheat burns him for 5 HP, not a full one (the gun's still out of the fight) | Mechanicus heat-cloth wound round a plasma grip; it smells of scorched wool after every fight. |
| **Rail-clad handguard** | uncommon | handguard | SMGs, autoguns and stub rifles, boltguns, las rifles, shotguns | a second laser-slot part fits on its side rail (a laser and a lumen, say); their bonuses stack (the player, day 52); Handling -1 | A Munitorum handguard bristling with rails: the quartermaster's answer to "where does the lumen go?" |
| **Dart-quiver saddle** | uncommon | saddle | needle rifles | holds 6 darts of a second load: switching the gun to them (or back) is the short move | A tight row of glass darts along the stock, so the hunter can change poison without changing guns. |
| **Quick-change barrel and spare** | uncommon | barrel | heavy belt stubbers; autoguns and stub rifles (light machine guns only) | once a fight, swapping in the cool spare (the beat's main thing) clears Dirty and any heat | Munitorum heavy-weapons pattern: a latch, a spare barrel in a canvas tube and a pair of heat-mitts for the loader. |
| **Polished pump action** | common | action | shotguns (pumps only) | Slam jams only on a natural 3 or below, not 5 or below | The forend rails stoned glass-smooth and greased, so the pump runs like a well-kept lift piston. |
| **Hydraulic recoil buffer** | uncommon | bolt | bolt pistols, boltguns | the STR it needs is 10 less (a boltgun 20, a bolt pistol 10); Handling -1 | An oil-filled piston from a Munitorum workshop, for bolters handed to men who were never meant to carry them. |
| **Racking hook** | common | slide | **Sidearm:** stub pistols (autopistols and stub automatics, not revolvers), bolt pistols | clearing a jam is half a beat, one-handed (clear and fire one shot the same beat), not the whole beat | A square-backed rear sight filed by a hive-ganger, so the pistol can be racked off a boot heel with one bleeding hand. |
| **Jet-needle igniter** | uncommon | igniter | flamers, hand flamers | a tight jet: reaches half as far again, but catches only the first body in the line | A narrow-throat refinery nozzle made to reach down pipes and vents, and the men hiding in them. |
| **Feed chute and link guide** | uncommon | feeder | heavy belt stubbers (belt-fed) | with a loader beside him, the loader links on the next belt: the gunner's reload costs him no beat (it's the loader's main thing) | A flexible steel chute and a link clip: the gun team's second man joins the belts while the first keeps firing. |
| **Coolant bulb** | uncommon | vent | plasma guns, plasma pistols | once a fight, a squeeze drops heat to 0 (the short move); refilled between fights | A rubbered bulb of Mechanicus coolant on a screw cap: one hiss, one cold coil, one prayer of thanks. |
| **Aiming stakes and bubble level** | common | arc | mortars | the first round at a new spot is -1, not -2; resetting the stakes is a beat each time the mortar moves | Two painted stakes, a spirit level and a dog-eared range card: how the Munitorum trained mortar crews before cogitators. |
| **Hive-silk bowstring** | uncommon | string | bows (not crossbows or the Condemnor) | +1 arrow to every string; range -10 m | Spun from hive-spider silk in the underhive mills: it snaps back faster than gut and carries less far. |
| **Taped knife** | common | tape | any long gun, slots or not: autoguns and stub rifles, boltguns, las rifles, shotguns, SMGs (not with a bayonet fixed) | a thrust in melee: chains 1, at -1; no Bayonet Charge; works loose on a natural 1 (half a beat to re-tape) | A combat knife and half a roll of tape: a bayonet for guns that never had a lug, and won't have one tomorrow either. |

**Melee** (9):

| Attachment | Rarity | Slot | Fits | What it does | Flavour |
| --- | --- | --- | --- | --- | --- |
| **Field-trim governor** | uncommon | field | power weapons | only swings that land draw on the cell (misses, blocks and parries are free); the field never fully blooms: no Field Burst | A Mechanicus trimmer that lets the field bloom only at the instant of impact; the tech-priests call it thrift. |
| **Shock boss** | uncommon | spikes | shields | a shield bash that lands stuns: -2 on their next roll; 6 charges a fight | Arbites riot pattern: a capacitor plate in the shield's boss that kicks like a shock maul. |
| **Plasteel-sleeved haft** | uncommon | haft | blades, blunt weapons, power weapons (hafted only: axes, hammers, maces, mauls, picks, glaives) | a chain weapon can't Saw Lock it (the teeth skid off); Handling -1 | A plasteel tube shrunk onto the haft: the Munitorum's answer to chainswords biting through good wood. |
| **Overbored motor** | uncommon | motor | chain weapons | +2 on Saw Lock's STR contest; the scream carries: everyone within ~100 m knows where he is; Handling -1 | A ganger's chain motor bored out and fed racing promethium: it screams like a gutted grox, and it pulls. |
| **Catching quillons** | uncommon | guard | blades, power weapons (swords, sabres, cutlasses, rapiers, jians) | a parry with it by 5 or more traps their weapon and twists it away (it lands ~2 m off); Handling -1 | Forward-swept prongs that trap a blade in the parry; spire duellists call it rude, and use it anyway. |
| **Mono-ground edge** | rare | edge | blades | a hit gets +2 AP; a natural 1-2 on a parry with it chips the edge: no bonus until a smith regrinds it (a day) | Ground on a Mechanicus wheel to an edge a molecule thin; it slides through flak as if it isn't there, until it meets something harder. |
| **Hooked beak** | uncommon | head | blunt weapons (hammers, maces, picks, morning stars; not clubs or batons) | the swing after any block (his or theirs) ignores the defender's shield bonus; Handling -1 | A curved spike on the back of the head, for hooking a shield rim and pulling the man behind it onto the next blow. |
| **Hollow pommel** | common | pommel | blades, blunt weapons, power weapons (one-handed, with a pommel; not gloves, fists or knuckles) | a screw-cap cache for a stimm, one dose or anything that size: +2 to keep it hidden in a search; a stimm from it needs no bag | A smuggler's trick from the hive docks: the pommel unscrews, and what's inside never turns up in a pat-down. |
| **Hexagrammic wire-wrap** | rare | regulator | psyker staffs | the staff's Perils trigger is one smaller (1-3 becomes 1-2); every quick power -1 (the wire chokes those too) | Silver wire wound in warding hexagrams down the staff; it chokes the warp a little, both ways. |

### What makes no sense on what (the player, day 60)

His words: 'make sure some things make sense.' The roller, the workbench and the audit all read this off `attachments.py` (`HOW`, `NEVER`, `EXCLUDES`); this table is a copy. A part that's built into a gun for good is there because it was put there, so this never takes one off.

| These | Never on | Why |
|---|---|---|
| 100-round box mags, Clamped twin magazines, Extended magazine, Partner's clip, Pistol drum, Smoke-capsule well | revolvers and anything with a cylinder, lever-actions, break-actions and one-shot guns, pumps, clip-fed guns, belt-fed machine guns | it has no magazine to swap |
| Burst cam, Burst limiter, Floating bolt, Front ejector, Gas regulator, Lightened slide and tower grip, Open-topped slide, Pull-and-release sear, Stacking coil, Two-shot hammer, Wind-up drive | revolvers and anything with a cylinder, lever-actions, bolt-actions, break-actions and one-shot guns, pumps | his hand works the action, so there's nothing in there to speed up or slow down |
| Brass catcher, Loose-fit bolt, Oversized bolt handle | revolvers and anything with a cylinder, break-actions and one-shot guns | no bolt, and nothing thrown on the floor |
| Full-barrel suppressor, Heavy suppressor, Standard silencer | revolvers and anything with a cylinder | the noise gets out round the cylinder |
| Duckbill spreader, Full-barrel suppressor, Heavy suppressor, Standard silencer | guns with more than one barrel | it goes on one barrel, and there's more than one |
| Duckbill spreader, Long shotgun barrel | slug shotguns | a slug doesn't spread |
| Shotgun shell sleeve | box- and drum-fed shotguns | loose shells don't go in a box or a drum |
| Cheek rest, Leather cheek-weld, Shotgun shell sleeve | sawn-offs and shotgun pistols | there's no stock to put it on |
| Stock magazine slot | bullpups | the works are in the stock |
| Cell cradle | bullpups (the Hell Warbrand has one built in) | the cell sits behind his hand, so it's fewer shots and no quicker |
| Burst cam, Burst limiter | burst guns | it fires bursts as it is |
| AP rounds (armour-piercing), CAP rounds (ceramite-tipped AP), Flat-tip rounds, HP rounds (hollow point), HV rounds (high velocity), Rot gland | pistols that fire shells | it fires shells, not bullets |
| Dragon's breath shells, Hellfire shells, Man-stopper shells (armour-piercing slug) | the nailer | it fires nails |
| Feed chute and link guide, Open-bolt feeder, Twin feed tray | stubbers with the belt in a box or a drum | the belt's shut up in a box |
| Cell cradle, Hot-shot conversion and hot-shot packs, Las eco pack, Mechanicus pattern hot-shot pack, Stock magazine slot | las guns on a cord or a backpack | it runs off a cord, not a pack |

- **Las SMGs** (Wasp, Volt, Crowbar, Current, Sterl) take SMG furniture and las parts, never anything for bullets: no silencers, no brakes, no AP rounds.
- **A las gun with the hot-shot conversion** is a hellgun for every part after that. **A Hell gun never rolls the conversion:** it's rolled again.
- **Built in for good** closes its own slot and nothing else. A gun's own shape (the Daybreak's open jaws) is never rolled for anybody.

**Never on the same gun:**

- **Hot-shot supercharger** never with: Mechanicus pattern hot-shot pack
- **Cell cradle** never with: Las eco pack, Mechanicus pattern hot-shot pack
- **Fire crystal** never with: Charge trigger and capacitor, Las auto-fire crystal, Pull-and-release sear, Repeater crystal, Three-round burst with its tower grip, Tuned charger, Twin-shot switch, Wind-up drive
- **Three-round burst with its tower grip** never with: Las auto-fire crystal, Pull-and-release sear, Repeater crystal, Tuned charger, Wind-up drive
- **Burst limiter** never with: Pull-and-release sear, The Super V, Wind-up drive
- **Burst cam** never with: Floating bolt, Lightened slide and tower grip, Pull-and-release sear, Stacking coil, Three-way selector with a rapid feeder, Two-shot hammer
- **Return line** never with: Mechanicus pattern hot-shot pack, Stock magazine slot

## Custom builds

**Custom, not traditional: no trader carries these.** Designed by Tamsin (or the Light) and built by the Light's own
smiths (Dace, Ferro-Ashe, Ottrick before them) from a schematic. They're never sold or found in a shop:
**no trader carries them.** Enemies roll their own smiths' versions by rarity ([Enemy attachments](#enemy-attachments)). **The rulings are the schematics' own** (with the day-36 cleanup); the full sheet, costs and
Tamsin's notes stay on [`schematics.md`](../../campaigns/ash-on-ostrava/schematics.md). Each gun says whether it's built yet; parts on paper aren't
on the gun until the build is done. **Traditional parts** on the same gun (bought, with catalogue entries) are named
under each gun, not repeated here.


### Melee and shield parts (day 57)

**The player asked for more, and approved the draft (day 57):** 11 regular parts (sold, and rolled on enemies by rarity) and 3 custom (a smith's work: no trader carries them). One part a slot. Numbers and prices the DM's.

| Attachment | Rarity | Slot | TV | What it does | Flavour |
| --- | --- | --- | --- | --- | --- |
| **Shell hilt** | rare | hiltgun | 9 | after a hit lands he pulls the trigger: +10 HP; one shotgun shell, and reloading it is the beat's main thing; loud; Handling -1 | A short shotgun barrel under the blade, with its trigger in the grip. |
| **Dose groove** | rare | fuller | 8 | holds 3 doses (toxin, sleep, any needle-dart load): a hit that gets through armour gives one, one a beat, with the dose's own save | A tube down the blade and a bulb in the grip to squeeze. |
| **Sawback spine** | uncommon | spine | 1.5 | after he blocks with it, their next swing is -1 (the teeth snag their edge); it saws through rope, wire or wood in a beat | Teeth cut down the back of the blade. |
| **Half-sword grip** | uncommon | ricasso | 1.5 | choked up (free to switch): 3 swings a beat, not 2, each 3 HP less | A blunt stretch above the guard for his front hand. |
| **Piston head** | rare | head | 9 | a solid hit throws them ~3 m onto their back (nothing Ogryn-sized); 3 gas charges | A gas piston in the head that drives the face forward when it lands. |
| **Telescoping haft** | uncommon | haft | 2 | short: Handling +1, +2 to hide it; long: +1 on the first swing of a chain; free to switch, once a beat; a natural 1 folds it (a beat to lock it out again) | Sections that slide and lock. |
| **Quiet field** | uncommon | field | 3 | no glow or hum till it hits: +2 on the first swing at anyone who hasn't seen it lit | A damper that holds the field under the metal till something touches it. |
| **Muffler box** | uncommon | muffler | 2 | heard at ~15 m, not across the field; -2 on Saw Lock's STR contest | Baffles on the exhaust. They choke the motor a bit too. |
| **Flash strip** | uncommon | face | 3 | 3 flashes a fight, each the beat's short move: everyone in front looking, within ~8 m, is -2 on their next roll | A row of lamps bolted across the face. |
| **Breakaway plates** | rare | face | 7 | 3 plates: each takes one whole hit that got past the shield from the front; gone, a smith bolts new ones on | A charge behind each plate blows it out to meet the hit. |
| **Carbine notch** | uncommon | slot | 2 | an SMG or a short carbine one-handed over the shield, at -2 | A cut in the top edge that carries the barrel. |
| **Thruster** *(Custom)* | rare | thruster | - | lit: one swing that beat, and a block doesn't stop it, only a parry; then -2 on his next defence; 3 burns a can | A little rocket behind the head. It drags him round after it. |
| **Arc prongs** *(Custom)* | rare | prongs | - | a hit that lands also does half its damage to one more enemy within ~2 m; each time costs 3 swings of the cell | Two prongs by the guard that let the field jump. |
| **Palm lock** *(Custom)* | rare | palmlock | - | anybody else who grips it: CON 13, or he drops it and loses his next beat | A hand reader in the grip, wired to a small cell. |

### Melee and shield parts (day 60)

**The player asked for more, mostly melee, and went through the draft one by one (day 60):** 13 parts, all sold, all rolled on enemies by rarity. Shock weapons, fists, spears and matched pairs had none before. The two scabbards of the draft are carry gear, not parts, at his word (kit.md, Trigger scabbard; Charging scabbard). A 14th, a reverse switch for chain weapons, was dropped: the 'Forge Gate' war axe already comes back at +1 after a block. Numbers and prices the DM's.

| Attachment | Rarity | Slot | TV | What it does | Flavour |
| --- | --- | --- | --- | --- | --- |
| **Howling slots** | uncommon | fuller | 1.5 | everybody he puts Down with it moves that group's next break check one closer to breaking, 2 at the most; it can't be swung quietly | Slots cut right through the blade. The air screams through them, and they soon learn what the sound means. |
| **Horsehair tassel** | common | tassel | 0.25 | +1 on his first swing at anybody who hasn't fought it yet that fight | A thick red tassel behind the blade. It hides where the point is, and keeps the blood off the grip. |
| **Snap tip** | uncommon | point | 1.5 | when a hit gets through he can break the tip off in the wound: 5 HP at the end of every beat till they pull it out (their short move); the knife's AP is 2 less till a new tip's on (a minute, out of a fight); comes with 3 tips | A line scored across the blade near the point, so it breaks where he wants it to. |
| **Coupling hilts** | rare | link | 6 | locked end to end he can answer 3 attackers a beat, not 2, and he's +1 to parry, but he loses the pair's extra swing; locking or splitting them is free, once a beat; the two blades have to match | The pommels twist together, and there's a blade on each side of him. |
| **Butt spike** | common | butt | 0.5 | the first time he switches target in a chain it costs nothing: no -1, and no minus Handling | A spike on the other end. He drives it back at the second one while the first is still falling. |
| **Stop bar** | uncommon | lugs | 1 | a hit that gets through armour holds them on the end of it: no short move and no sprint next beat | Two short wings behind the head, off a boar spear. Nothing slides down the shaft, and nothing slides off. |
| **Dead-blow head** | uncommon | head | 2.5 | a block doesn't save them from the weight: they're -1 on their next roll | A hollow head half full of loose steel shot. It slides forward and lands a moment after the hammer does. |
| **Second capacitor** | rare | capacitor | 7 | once a fight, called before the swing: a hit stuns for 2 beats, not 1, whatever armour's in the way; hit or miss, it doesn't stun at all the next beat | A second charge in the head. Both let go in one hit, and it needs a moment to build again. |
| **Finger lock** | rare | fingers | 8 | a solid hit grabs them: they can't move away and they're -2 on everything till they beat him on STR (their main thing); his hand's full till he lets go | Ratchets in the knuckles. Once it shuts, it stays shut. |
| **Catching rim** | uncommon | rim | 1.5 | after he blocks with it, their next swing is -2 | A soft lip round the edge. A blade bites into it and sticks. |
| **Ground spikes** | common | stand | 0.5 | while it's planted nothing knocks him down or shoves him back: charges, blasts, thunder hammers, Ogryns | Two spikes on the bottom edge that dig in when he sets it down. |
| **Magazine clamp** | uncommon | rack | 1.5 | reloading a magazine-fed pistol behind it is only the short move, and he keeps the old magazine and its rounds | A spare magazine clamped inside with the open end up. He slaps the pistol down on it. |
| **Smoke rack** | uncommon | face | 3 | 2 smoke pots, each the short move: a cloud ~8 m wide in front of him for 2 beats, as a smoke grenade; a new pot's 50 Thrones | Two short tubes along the top edge. |

- **Howling slots:** his rule (the DM's was 'the group reads its check as if they were all Jumpy'). The break check's middle band (11-16, they fight on) loses one at each end for each person put Down with it: one, 12-15; two, 13-14.
- **Coupling hilts:** only on two blades that match: a pair sold as a pair (kama, transonic blades, paired mono-knives), or two of the same bought by hand. An enemy only has it if he turned up with both; a Blademaster with two blades has the same one twice on a d6 of 6.

### Stinger (Tamsin)

**Built** (Dace, done day 27). Source: [inventory.md, Tamsin's weapons](../../campaigns/ash-on-ostrava/inventory.md#tamsins-weapons-in-detail-history-blessings-spirits).

- **New bolt and heavy buffer spring** (action; **common**) *(Regular since day 56: shops carry a plain one.)*: the Hornet **jams only from the 25th straight round** (a stock Hornet jams from the 13th).
- **New frame with top and under rails** (frame; **common**) *(Custom, not traditional: no trader carries this.)*: 1/2 plasteel; gives the Hornet **an optic slot on top and an under-barrel slot below**. No rule of its own.
- *Traditional parts on it:* custom barrel, hair trigger, pressure-pin safety (kit.md).

### Shameholder's overdrive (Tamsin)

**Built** (Ottrick, season one). Source: [inventory.md, Tamsin's weapons](../../campaigns/ash-on-ostrava/inventory.md#tamsins-weapons-in-detail-history-blessings-spirits).

- **Overdrive** (melee motor; **rare**) *(Custom, not traditional: no trader carries this.)*: **once a mission, ~30 s:** armour counts **2 lower** against it and **advantage in mob pushes**; then it can't be used again that fight; **a natural 1 while it's running burns out the motor.**

### Dace's autopistol (schematic 1)

On paper (8th in the build order). Source: [schematic 1](../../campaigns/ash-on-ostrava/schematics.md#schematic-1-daces-autopistol-rebuilt).

- **Heavy ergonomic tower grip** (grip; **common**) *(Regular since day 56: shops carry a plain one.)*: soaks the faster slide's kick: **recoil stays 0.**
- **Lightened slide** (action; **common**) *(Regular since day 56: shops carry a plain one.)*: faster cycling: **strings up to 5.**
- **Three-way selector with the rapid feeder** (action; **rare**) *(Custom, not traditional: no trader carries this.)*: **not drop-prone. SAFE / BURST** (strings up to 5, normal chain bonuses) **/ AUTO** (strings **up to 8**, the fast-gun rule: **no hit bonuses in the chain, misses still -1**; **from the 13th straight round of continuous fire, a shot die of 1-3 jams**).
- **Top and bottom rails** (frame; **common**) *(Custom, not traditional: no trader carries this.)*: an optic slot on top, an under-barrel slot below. No rule of its own.
- *Traditional parts on it:* pistol drum (kit.md).

### Hollis's hand flamer (schematic 2)

On paper (15th). Source: [schematic 2](../../campaigns/ash-on-ostrava/schematics.md#schematic-2-holliss-hand-flamer-rebuilt).

- **Long flamer barrel** (barrel; **common**) *(Regular since day 56: shops carry a plain one.)*: reach **~10 m** (not ~6); rides a chest or thigh rig: **-1 on quick-draws.**
- **Tuned igniter** (action; **uncommon**) *(Custom, not traditional: no trader carries this.)*: a **wider spread:** the gout opens to **~2 m across** at the far end and catches anyone standing close together.
- **Heavy-burst switch** (action; **rare**) *(Custom, not traditional: no trader carries this.)*: **one pull spends 2 bursts:** everyone it hits **loses 10 more HP;** the igniter needs **a beat to clear** (no flame the next beat).
- **Dual angled canister cradle** (magazine; **uncommon**) *(Custom, not traditional: no trader carries this.)*: two canisters: **8 bursts before a reload.**

### Morcant's heavy belt stubber (schematic 3)

On paper (14th). Source: [schematic 3](../../campaigns/ash-on-ostrava/schematics.md#schematic-3-morcants-heavy-belt-stubber-rebuilt).

- **Heavy grip and recoil stock** (stock and grip; **common**) *(Regular since day 56: shops carry a plain one.)*: **recoil 0 braced.**
- **Angled side grip** (grip; **common**) *(Custom, not traditional: no trader carries this.)*: **recoil 1 on the move.**
- **Open-bolt feeder** (action; **uncommon**) *(Custom, not traditional: no trader carries this.)*: goes **Dirty after ~60 shots,** not ~30, and **a Dirty stubber doesn't jam** (Neglected still does).
- **Light reciprocating parts and plasteel spring** (action; **common**) *(Regular since day 56: shops carry a plain one.)*: **NORMAL: strings up to 10,** no hit bonuses in the string.
- **Rate selector (HIGH)** (action; **rare**) *(Custom, not traditional: no trader carries this.)*: his choice each beat: **HIGH: strings up to 12;** on HIGH it goes **Dirty at ~30,** a **Dirty gun jams on a natural 1,** and **recoil is 1 braced, 2 on the move** (0 on the tripod).
- **Traverse tripod with spade grips** (mount; **rare**) *(Custom, not traditional: no trader carries this.)*: setting it up or folding it is **a main thing;** on it he **can't move** and fires with **no recoil.** **ARC fire** (tripod only): spend the string spraying an arc (a doorway, a corridor, a group): everyone in it not behind hard cover takes **-2 on their shots next beat,** and anyone who breaks cover in the arc **draws a free shot.**
- **Twin feed tray** (magazine; **uncommon**) *(Custom, not traditional: no trader carries this.)*: **twice the rounds before a reload;** **two belt types loaded,** switched with a lever; doesn't raise the string.
- **Walking plate** (muzzle; **rare**) *(Custom, not traditional: no trader carries this.)*: **one string spread across up to 3 enemies standing abreast;** the swap's -1 is paid once per extra target; each shot still checks one target; enemies stacked one behind another: only the front one.

### Tey's hellpistol (schematic 4)

On paper (7th). Source: [schematic 4](../../campaigns/ash-on-ostrava/schematics.md#schematic-4-teys-hellpistol-tuned).

- **One-piece crossdraw rig** (holster; **common**) *(Regular since day 56: shops carry a plain one.)*: cut down and fitted to his pistols, with a slicked slide: **+1 on quick-draws, both guns;** both pistols and both chain knives out in one motion.
- **Bridged double-cell belt pack** (power pack; **uncommon**) *(Custom, not traditional: no trader carries this.)*: **60 shots** on the same short cable; nothing added to the gun, **no quick-draw penalty.** **On Tey's own, off a good roll (day 58; not part of the plain part): a knob: EVEN,** as above; **HOT,** both packs at once: 2 shots of pack a shot, **one armour tier harder (through heavy carapace at any range),** +1 heat a string, vent a beat at 3.
- **Safe-action trigger** (trigger pin; **uncommon**) *(Custom, not traditional: no trader carries this.)*: Tamsin's, day 58, in place of the pressure pin: a small trigger set inside the big one. **The hair trigger is never drop-prone, live or not, and there's nothing to pull first;** a strap or a holster's edge can't fire it. It doesn't stop a finger that's on it too early. (On Tey's, with two light springs: **strings of 4, not 3**; that part's his gun's own.)
- **Sealed cooling loop** (vent; **rare**) *(Custom, not traditional: no trader carries this.)*: Tamsin's design, day 58: fins on the back of the slide, coolant going round the hot parts, pushed along by the slide itself. **Running the gun hot (a HOT knob, a power selector, an intensified generator) builds its heat only every second string.** Not a blessing's heat (Vigil's crits). Sealed: nothing to refill. **Handling -1.**
- **Bottle radiator (scrap)** (vent; **common**) *(Built, never bought: the player, day 58. Junk and two hours at a bench.)*: the first drawing: a pipe round the wire and a bottle on the belt. **The same half heat as the sealed loop,** but the bottle's **refilled after every fight,** and **a natural 1 bursts it:** no use till it's mended.
- *Traditional parts on it:* hair trigger, pressure-pin safety, laser sight (kit.md).

### Kell's chain axe (schematic 5)

On paper (10th). Source: [schematic 5](../../campaigns/ash-on-ostrava/schematics.md#schematic-5-kells-chain-axe-rebuilt).

- **Better motor** (melee motor; **uncommon**) *(Custom, not traditional: no trader carries this.)*: **crits on 19-20;** **a natural 1 on a swing throws the chain** (a beat to reseat it).
- **Plasteel teeth** (melee material slot, was 'teeth'; **uncommon**) *(Regular since day 56: shops carry a plain one.)*: **through heavy carapace on any hit, ceramite-forged on a solid hit;** power armour still shrugs it; wear-down applies.
- **Curved hardwood grip** (melee grip; **common**) *(Regular since day 56: shops carry a plain one.)*: **can't be knocked from his hand by a solid hit** (still drops if he goes Down).
- **Bite switch** (melee motor; **rare**) *(Custom, not traditional: no trader carries this.)*: **BITE: one swing a beat instead of two, but a hit that lands does 10 more HP** (a crit in bite: 20 more); flipping it is free (before the swing, never during).

### Varga's Mercy (schematic 6)

On paper (5th). Source: [schematic 6](../../campaigns/ash-on-ostrava/schematics.md#schematic-6-vargas-mercy-rebuilt).

- **Long barrel (Mercy)** (barrel; **common**) *(Regular since day 56: shops carry a plain one.)*: **+1 on aimed shots past ~30 m;** **range half as far again;** **-1 inside ~5 m.**
- **Custom long-range scope** (optic; **uncommon**) *(Custom, not traditional: no trader carries this.)*: as the 10x scope: **+2 on aimed shots past ~30 m;** stacks with her eye's rangefinder.
- **Dual riser mount, 45° offset** (optic mount; **uncommon**) *(Regular since day 56: shops carry a plain one.)*: the long scope on top, the reflex **canted at 45°** beside it: roll the rifle a quarter-turn to switch; **the scope's close-range penalty never applies;** one optic at a time; **-1 on quick-draws.**
- **Energy selector, LIGHT / MED / HEAVY** (action; **rare**) *(Custom, not traditional: no trader carries this.)*: **LIGHT:** a normal hellgun. **MED:** 2 shots of pack per shot, **through heavy carapace at any range,** **+1 heat per string.** **HEAVY:** 3 shots of pack per shot, **through ceramite-forged,** **+2 heat per shot.** Heat on Vigil's scale: vent a beat at 3; firing anyway at 3: d20, 1-5 cracks the emitter. Power armour still shrugs it.
- **The vents on the dial (Mercy's own; not a part of its own, the player, day 58):** Tamsin's idea, day 57: a contact on the power dial opens slots down the barrel. **1 heat off at the end of any beat she doesn't fire on MED or HEAVY,** LIGHT included.
- *Traditional parts on it:* reflex sight (kit.md).

### Isk's Patience (schematic 7)

On paper (12th). Source: [schematic 7](../../campaigns/ash-on-ostrava/schematics.md#schematic-7-isks-patience-rebuilt).

- **Custom range-finder** (optic, rides the scope; **uncommon**) *(Custom, not traditional: no trader carries this.)*: **+2 on aimed shots past ~30 m** (the traditional range-finder sight is +1).
- **Heavy long barrel** (barrel; **common**) *(Regular since day 56: shops carry a plain one.)*: **+2 on aimed shots;** **range half as far again;** **-1 on hip and snap shots and when firing on the move.**
- **Custom bipod** (under-barrel; **common**) *(Custom, not traditional: no trader carries this.)*: **braced or prone, a miss doesn't cost the chain's -1;** a beat to set up; useless on the move (not the traditional bipod's +2).
- **Intensified laser generator** (action, permanent; **rare**) *(Custom, not traditional: no trader carries this.)*: **every shot draws 3 shots of pack:** **+1 on aimed shots** and **through ceramite-forged at any distance;** **a string of 3 adds 1 heat** (vent at 3); a 30-shot pack gives 10 shots. Power armour still shrugs it.
- *Traditional parts on it:* low-light scope, finer focusing lens (his kit).

### Kell's Officer (schematic 8)

On paper (13th). Source: [schematic 8](../../campaigns/ash-on-ostrava/schematics.md#schematic-8-kells-officer-rebuilt-as-a-close-quarters-carbine).

- **Short barrel (cut down)** (barrel; **common**) *(Regular since day 56: shops carry a plain one.)*: **+1 inside ~15 m, -1 past ~30 m.**
- **Skeleton grip** (grip; **common**) *(Regular since day 56: shops carry a plain one.)*: **no swap penalty;** **-1 on aimed shots past ~30 m.**
- **Stock magazine slot** (stock; **common**) *(Regular since day 56: shops carry a plain one.)*: a spare pack rides in the tube stock: **the first reload each fight costs no beat.**
- **Twin-shot switch, SINGLE / TWIN** (action; **rare**) *(Custom, not traditional: no trader carries this.)*: **TWIN:** two bolts on one target from one roll: **a hit does its damage, one armour tier harder** (heavy carapace at any range) **and counts as 2 hits toward wear-down;** **2 shots of pack per shot.**
- *Traditional parts on it:* reflex sight, hair trigger, pressure-pin safety (kit.md). Also on it: **the Steady blessing** (a rite, not a part: once a mission, reroll one attack with Officer).

### Tavi's Tiny (schematic 9)

On paper (16th). Source: [schematic 9](../../campaigns/ash-on-ostrava/schematics.md#schematic-9-tavis-tiny-rebuilt).

- **Underslung krak launcher** (under-barrel; **rare**) *(Custom, not traditional: no trader carries this.)*: **kraks only:** **one krak a beat (the main thing) out to ~60 m,** rolled like a throw (**d20 + DEX, +2 demolitions** against a door, wall or vehicle); **a beat to reload** from the stock loops; its cover doubles as a foregrip: **no -1 on aimed shots.**
- **Stub barrel** (barrel; **common**) *(Custom, not traditional: no trader carries this.)*: **+1 inside ~15 m, -1 past ~30 m.**
- **Heavy shotgun stock with krak loops** (stock; **common**) *(Regular since day 56: shops carry a plain one.)*: **+1 on aimed shots, -1 on swapping;** **3 krak loops** strapped flush (a drop spills them, it doesn't set them off).
- *Traditional parts on it:* reflex sight, laser sight (kit.md).

### Sallow's carbine (schematic 10)

**On the bench** (2nd; just started, day 45). Source: [schematic 10](../../campaigns/ash-on-ostrava/schematics.md#schematic-10-sallows-lascarbine-rebuilt-as-a-medics-carbine).

- **Quick-release sling:** *no longer a gun part* (the player, Ash on Ostrava day 52: **slings are carry gear now**, not attachments). It's **her carry sling** for the carbine, perk kept: dropping it to hang on her chest, or bringing it back up, **costs nothing** (DND_CODEX Part 8, Gear rules, Carry; the campaign sheet).
- **Hollow skeleton stock (medicine cabinet)** (stock; **common**) *(Regular since day 56: shops carry a plain one.)*: **3 compartments: a stimm, a bandage, a tourniquet;** **-1 on aimed shots past ~30 m.**
- **Hollow pop-lock grip** (grip; **common**) *(Regular since day 56: shops carry a plain one.)*: one more stimm, bandage or anything that size. With the stock: **she can patch from the gun without the Bag** (a stimm: Down to Hurt; a bandage or tourniquet: +10 HP on someone Hurt or Grazed).
- **Tuned charger** (action; **uncommon**) *(Custom, not traditional: no trader carries this.)*: **strings up to 7,** no extra pack cost; the fast-gun rule: **no hit bonuses in the string,** misses still -1.
- *Traditional parts on it:* holo sight, laser sight (kit.md).

### Corvane's shotlas (schematic 11)

On paper (6th). Source: [schematic 11](../../campaigns/ash-on-ostrava/schematics.md#schematic-11-corvanes-shotlas-rebuilt-as-a-duelling-hand-gun).

- **Ergonomic grip cover (stock removed)** (grip; **common**) *(Regular since day 56: shops carry a plain one.)*: a true one-hand gun: **+1 on quick-draws,** fits a holster.
- **Charge trigger and capacitor** (trigger and action; **rare**) *(Custom, not traditional: no trader carries this.)*: a second trigger offset to the side. **Pressing it is his shot for the beat:** it draws **up to 30 shots** from the pack; **next beat he fires one charged bolt** (one roll; -2 past ~15 m still applies). **25-30:** plasma punch (through ceramite; power armour on a solid hit). **20-24:** hellgun punch, through heavy carapace at any range. **10-19:** hellgun punch. **9 or less:** a normal shot. **He must fire it the next beat or the charge bleeds off** (the pack spent anyway). **After any 20+ charge: a vent beat** (no shot; the sword still swings).
- *Traditional parts on it:* laser sight, extended las packs (kit.md, las.md).

### Brenner's Accatran (schematic 12)

On paper (4th). Source: [schematic 12](../../campaigns/ash-on-ostrava/schematics.md#schematic-12-brenners-accatran-rebuilt-as-a-scanner-carbine).

- **Heartbeat scanner on a 90° hinge side rail** (side rail; **rare**) *(Custom, not traditional: no trader carries this.)*: in full at [kit.md, Heartbeat scanner](kit.md#heartbeat-scanner-side-rail-screen): heartbeats only, through walls, **~30 m, sharper the closer;** while it's out and he's watching, **nobody with a heartbeat inside ~30 m can surprise him or his team.**
- **FOCUS (Brenner's own; not a part of its own, the player, day 58):** Tamsin's idea, day 57, tuned on his own heartbeat. A second setting: the scanner **listens one way only, the way the gun points: out to ~45 m, exact inside ~20 m; deaf to the sides and behind while it's on; a thumb switch, free.** The wide setting stays as it is.
- *Traditional parts on it:* holo sight, tac stock, ergo foregrip, extended hot-shot packs (kit.md, las.md); **a repeater crystal** (bought, ~8 TV; no catalogue entry yet: **strings up to 7,** the fast-gun rule; goes on the rollable list in step 3).

### Nessa's needle pistol (schematic 13)

On paper (9th). Source: [schematic 13](../../campaigns/ash-on-ostrava/schematics.md#schematic-13-nessas-needle-pistol-tuned).

- **Long needle barrel** (barrel; **common**) *(Regular since day 56: shops carry a plain one.)*: **range 35 m;** **+1 on aimed shots;** **-1 on quick-draws.**
- *Traditional parts on it:* ergo grip sleeve, pistol reflex sight (kit.md); better darts (stub.md).

### Sorel's hellgun (schematic 14)

**Finished day 56** (Dace the grip and stock; Tamsin and Brenner the burst, the counter and the visor, at Ferro's bench). **Better than drawn, on this gun only:** the burst takes 2 shots of pack, not 3; the counter reads the pack itself (any pack, and it buzzes at a bad one). Source: [schematic 14](../../campaigns/ash-on-ostrava/schematics.md#schematic-14-sorels-hellgun-rebuilt-as-a-burst-rifle-plus-a-trackers-helm).

- **Adjustable tube skeleton stock** (stock; **common**) *(Custom, not traditional: no trader carries this.)*: Six Bells' design, bent to his length, **with the notched strip from his old lasgun set in;** rules as the light rifle stock (**+2 on swapping, -1 on aimed shots**).
- **Three-round burst, the only setting** (action; **rare**) *(Custom, not traditional: no trader carries this.)*: **his string is 2 bursts;** each burst is one roll, three bolts on one target, 3 shots of pack: **a hit does its damage, one armour tier harder** (heavy carapace at any range) **and counts as 3 hits toward wear-down;** normal chain rules across the 2 bursts.
- **Tower grip (burst)** (grip; **common**) *(Custom, not traditional: no trader carries this.)*: holds the burst flat: **the burst takes no penalty.**
- **Helm-linked ammo counter** (helm link; **uncommon**) *(Custom, not traditional: no trader carries this.)*: silent: a tap behind the ear and a glow at the visor's edge: **he always knows his count, never caught dry by surprise.**
- **Blacklight tracking visor** (helm; **rare**) *(Custom, not traditional: no trader carries this.)*: in full at [kit.md, Blacklight tracking visor](kit.md#blacklight-tracking-visor): **+2 on tracking and finding traces** in a ~10 m cone; the emitter glows violet in the dark.
- *Traditional parts on it:* holo sight (kit.md).

### Ferro's Ryza plasma pistol (schematic 15)

**On the bench** (1st; about a third done, day 45). Source: [schematic 15](../../campaigns/ash-on-ostrava/schematics.md#schematic-15-ferros-ryza-plasma-pistol-rebuilt).

- **Third vent channel** (action; **uncommon**) *(Custom, not traditional: no trader carries this.)*: **sheds 1 heat at the end of every beat,** fired or not.
- **Matched fill** (cell; **uncommon**) *(Custom, not traditional: no trader carries this.)*: a tuned plasma cell ([plasma.md](plasma.md#tuned-plasma-cell): 12 shots) matched to Ferro's reclamator: **no misfire,** but **a refill takes 3 days, not 2.**
- **Charge (hold the trigger)** (trigger; **rare**) *(Custom, not traditional: no trader carries this.)*: **quick charge:** the beat's string becomes one charged shot: **a hit does 10 more HP, +2 heat, 2 shots of cell.** **Full charge:** hold through a whole beat (no firing), fire the next: **a hit does 20 more HP, +3 heat, 3 shots of cell.** (The extra HP: the player, day 47.) Plasma punch on both; a crit adds 10 HP.
- *Traditional parts on it:* holo sight, laser sight wired in (kit.md); tuned plasma cells (plasma.md).

### Hollis's Six Bells (schematic 16)

On paper (11th). Source: [schematic 16](../../campaigns/ash-on-ostrava/schematics.md#schematic-16-holliss-six-bells-rebuilt).

- **Plasteel spring and gas-piston trigger** (action; **rare**) *(Custom, not traditional: no trader carries this.)*: **2 grenades a string;** the second shot takes **-1 for the kick.**
- **Angled handguard grip (fitted)** (grip; **common**) *(Regular since day 56: shops carry a plain one.)*: **cancels the kick: no -1 on the second shot.** (The grip itself is bought; the fitting and the rule are the schematic's.)
- **Adjustable tube skeleton stock** (stock; **common**) *(Custom, not traditional: no trader carries this.)*: light and set to his length; rules as the light rifle stock (**+2 on swapping, -1 on aimed shots**).
- **Arc calculator** (optic; **rare**) *(Custom, not traditional: no trader carries this.)*: in full at [kit.md, Arc calculator](kit.md#arc-calculator-launcher-sight): **+3 on launcher shots past ~30 m** on the first shot, and on a second at the same spot; in smoke or dust the two beams show.
- *Traditional parts on it:* holo sight (kit.md); grenade bandolier and belt pouches (kit.md).

### Tamsin's Ironside Frontier (schematic 17)

On paper (17th). Source: [schematic 17](../../campaigns/ash-on-ostrava/schematics.md#schematic-17-tamsins-ironside-frontier-rebuilt).

- **New lever linkage** (action; **uncommon**) *(Custom, not traditional: no trader carries this.)*: **single lever chains up to 7 (Tamsin 8), double lever up to 4 (Tamsin 5);** a lever string above 6 runs with **no hit bonuses.**
- **Twin side-by-side tubes** (magazine; **uncommon**) *(Custom, not traditional: no trader carries this.)*: two extended tubes: **2 x 18 = 36 rounds;** the weight up front: **-1 on swapping.**
- **Tube selector** (action; **uncommon**) *(Custom, not traditional: no trader carries this.)*: by the thumb, **flicking it costs nothing:** **each tube holds its own load** (HP in one, HV in the other).
- **Plasteel tube springs** (magazine; **common**) *(Custom, not traditional: no trader carries this.)*: the long tubes **feed clean to the last round.**
- **Push-loaders (2)** (kit; **common**) *(Regular since day 56: shops carry a plain one.)*: brass tubes pushed onto a tube's mouth: **refill a tube in the beat's move** (by hand it's the main thing).
- *Traditional parts on it:* extended tube kits, muzzle brake, 10x scope, padded sling, light rifle stock, ergo grip sleeve, ergo foregrip (kit.md).

### Tamsin's Columnus (schematic 18)

On paper (18th). Source: [schematic 18](../../campaigns/ash-on-ostrava/schematics.md#schematic-18-tamsins-columnus-rebuilt-as-a-different-gun).

- **Magwell cut for Stinger's sticks** (magazine well; **common**) *(Custom, not traditional: no trader carries this.)*: takes **Stinger's straight 40-round sticks:** one mag fits both guns.
- **100-round box mags** (magazine; **uncommon**) *(Regular since day 56: shops carry a plain one.)*: a squat canvas-covered box with a Stinger-stick neck and a plasteel spring; swapped like any mag (the beat's main thing); **a loaded box: -1 on swapping and -1 on quick-draw.**
- **The Super V** (action; **rare**) *(Custom, not traditional: no trader carries this.)*: an off-axis weighted slider and delayed blowback: **auto strings up to 12 (Tamsin 13), recoil 0;** auto still has no hit bonuses, misses still -1. **Gas tube removed:** cleans in ~20 min.
- **Short finned barrel** (barrel; **uncommon**) *(Custom, not traditional: no trader carries this.)*: a bought heavy short barrel with fins machined by Dace: **+1 within ~10 m, range halved** (single loses its +1 past 30 m); **strings of 8+ build 1 heat,** vent a beat at 3; **the fins shed 1 heat after any beat it doesn't fire;** **-1 more on swapping.**
- *Traditional parts on it:* standard silencer, hair trigger, laser sight, reflex sight, skeleton pistol grip (kit.md).

### Varga's drop rig and lanyard autopistol (schematic 19)

On paper (19th). Source: [schematic 19](../../campaigns/ash-on-ostrava/schematics.md#schematic-19-vargas-drop-rig-and-lanyard-autopistol).

- **Drop rig** (chest rig; **rare**) *(Custom, not traditional: no trader carries this.)*: **six impact frags on short ripcords;** on a jump pass she drops **one to six:** each is a **drop,** d20 + DEX against the spot, **+2 when directly above it;** impact frags burst on landing (no dive, no throwing back); pulled from under ~10 m she's inside her own blast.
- **Jump-harness lanyard** (sling; **common**) *(Custom, not traditional: no trader carries this.)*: the drum autopistol on a lanyard clipped to the harness: **fire one-handed on the way down (-2 in the air),** and it **suppresses** (whoever she fires at takes -1 on their shots that beat); **let go to work the controls; picking it back up costs no beat.**
- *Traditional parts on it:* pistol drum (kit.md); impact frags (Ottrick's method).

### The player's designs (day 52)

The player's design, day 52 (approved day 52). Not on any of the Light's guns yet: no schematic, nothing built. Enemies roll
their own smiths' versions, rare ([Enemy attachments](#enemy-attachments)).

- **Hot-shot supercharger** (generator: an internal part; **rare**) *(Custom, not traditional: no trader carries this.)*: a charge coil and a cooling loop built inside the gun. Fits **hellguns and other hot-shot las guns** (hellgun, hellpistol, hell revolver, hell shotgun, hot-shot, volley gun). **Two armour tiers harder** (through **ceramite plate at any range**; through **power armour / ceramite-forged inside ~15 m on a solid hit**). **Every shot burns 2 charges** (a 30-shot pack gives 15). The cooling loop: **supercharging adds no extra heat** (heat works as normal). **Doesn't stack with the Mechanicus pattern hot-shot pack:** one or the other.
- **Scan-lock targeter** (optic and laser; **rare**) *(Custom, not traditional: no trader carries this.)*: a pencil-thin scanner clamped onto the optic. Fits **any gun with both an optic slot and a laser slot**, and **takes both slots.** **+2 on every shot, aimed or hip.** **Its weakness:** in heavy smoke, a jamming field or a warp-tainted field it goes blind and gives nothing.
- **Auto-sensor** (side rail; **rare**) *(Custom, not traditional: no trader carries this.)*: a pencil-thin rail box with a bone-conduction beeper: an **invisible scanner beam** (infrared, heat and the rest; nobody can see it) that **beeps when it's on a body, faster as it centres**, and **tells friend from foe** (a friendly gets a different tone). Fits **any gun with a rail slot** (the side rail the heartbeat scanner rides: rifles and SMGs). **While he uses it:** **no darkness or smoke penalty** on the target it's tracking; he can **shoot at people he can't see** behind smoke, darkness or light concealment (foliage, cloth, a thin plank wall) **at normal odds**, **not through solid walls** (brick, steel); **it never lets him hit a friendly by mistake.** **The cost:** **one less shot in every string** while he's using it (he's finding and holding the target).

### The odd guns' parts (day 56)

**No gun gets a bullet of its own (the player, Ash on Ostrava day 56): 'that would mean a whole new line of guns for that bullet'.** When a gun does
something special, a part in one of its slots does it, and the part is on the list for anybody's gun. Before writing a new one, **check the list: if
a part already does it, the gun gets that part** (the player, day 56; 15 doubles taken out). Numbers the DM's.

**What a gun comes with is on it for good (the player, day 56: 'permanent on the gun').** It fills its slot and can't be taken off or swapped. The list of
what's built into which gun is below; the roller prints it as `++ BUILT IN`.

**Custom or regular (the player, day 56):** a simple part a shop would carry (a trigger, a stock, a grip, a barrel) is **regular**: sold, and rolled like any other. **Custom** is a new
mechanism, a new way of firing or something heretical: found or built, never sold.

**The heretical ones are rare custom builds (the player, day 56), and each belongs to a god.** Only cultists and traitors roll them, and a cult only its own god's. **One god a gun (the player, day 60):** built in or rolled, a gun only ever has one god's things on it; an undivided cult can have any god's, but never two on the same gun. **They all whisper:** a WIS
save against 12 each night in the god's voice, or -1 the next day (a purity seal helps).

**Heretical** (8):

- **Gravebone muzzle** (muzzle; **rare**) *(Custom, not traditional: no trader carries this.)*: a muzzle carved out of finger bones, wired together. Ordinary bullets go out through it, and something goes with them. Only cultists and traitors have one. The Inquisition burns the part, the gun and whoever's holding it. **HERETICAL (Nurgle). if he hasn't moved this beat, a solid hit and dead hands hold the target till the end of their next beat (STR 15 tears loose, and takes the beat); every fifth person it puts Down costs him 10 HP; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps).** Comes on the **Rampart Gravedigger**.
- **Rot gland** (magazine; **rare**) *(Custom, not traditional: no trader carries this.)*: redone day 60, the player's design: something soft and alive, grown round the magazine. It has to be fed, and what it leaves in a wound keeps growing. **HERETICAL (Nurgle). it wets every bullet: each hit that gets through is 1 infection, and at the start of every beat they lose 1 HP for each one they've got, till they get antitoxin or a medic patches them; the wound glows green: in the dark, everybody's +1 to spot them and to hit them; no good on the dead, daemons or machines; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps).** Comes on the **Magnum Nettle**.
- **Blood cup** (grip; **rare**) *(Custom, not traditional: no trader carries this.)*: a little bowl of hammered brass under the hand, always wet. The Inquisition burns people for less. **HERETICAL (Khorne). when it puts somebody Down he gets 5 HP back, once a beat, never above his full HP; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps).** Comes on the **Magnum Leech**, the **Rampart Redhand**.
- **Whispering bolt** (action; **rare**) *(Custom, not traditional: no trader carries this.)*: a bolt with something written inside it in blue. Nobody's read it and slept well. **HERETICAL (Tzeentch). every hit puts its round back in the magazine; a miss uses it up; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps).** Comes on the **Siege Murmur**.
- **False-light cradle** (feed; **rare**) *(Custom, not traditional: no trader carries this.)*: a cradle of blue glass that hums as the grenade goes in. Everybody watching sees it land, and nobody sees it land in the same place. **HERETICAL (Tzeentch). everybody near sees the grenade land where it isn't: a CON save against 13 (a purity seal helps), or he dives right onto it and takes the whole blast; pass it and he can dive clear as normal; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps).** Comes on the **Bastion Ninefold**.
- **Red leash** (grip wrap; **rare**) *(Custom, not traditional: no trader carries this.)*: a strip of red hide wound round the grip. It tightens when he bleeds, and he likes it. **HERETICAL (Khorne). being hurt makes him better with it, not worse: Hurt is +1 on his shots, not -1, and Badly hurt is +2, not -2; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps).** Comes on the **Rampart Redhand**.
- **Sweet-thorn cylinder** (magazine; **rare**) *(Custom, not traditional: no trader carries this.)*: a cylinder of something like coral, with a thorn growing in every chamber. It hurts, and then it doesn't, and then it really does. **HERETICAL (Slaanesh). every hit leaves a thorn in them; the third in the same person sets them all off: + 10 damage, and he loses his next short move; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps).** Comes on the **Magnum Bramble**.
- **Blight cradle** (feed; **rare**) *(Custom, not traditional: no trader carries this.)*: a cradle grown shut with black mould. The grenades come out of it wet. **HERETICAL (Nurgle). where the grenade bursts it leaves a pool of rot ~3 m wide for 3 beats: anybody in it takes 5 HP a beat, whatever he's wearing (a CON save against 13 stops it for that beat), and somebody who goes Down in it leaves another; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps).** Comes on the **Bastion Blightmother**.

**Custom** (41):

- **Charge coil** (coil; **rare**) *(Custom, not traditional: no trader carries this.)*: copper rings down the barrel, wired to a las pack on the stock. It hums up, then drags the bullet out of the barrel far faster than powder can. The same bullet gets through the same armour; it just hits like a truck. **A beat to charge it (the main thing), then the next shot does + 10 damage, and + 10 more on a headshot; 5 charges a las pack.** Comes on the **Siege Judgement**.
- **Silver-lined barrel** (barrel; **rare**) *(Custom, not traditional: no trader carries this.)*: a sleeve of holy silver, prayed over and pressed into the bore. Every bullet picks up a skin of it on the way out. **Ordinary bullets come out of it blessed: a blessed weapon against daemons (their flesh can't shrug it); a priest blesses the lining again after each mission.** Comes on the **Rampart Relic**.
- **Chapel bell** (breech; **uncommon**) *(Custom, not traditional: no trader carries this.)*: a silver bell the size of a fingernail, hung inside the breech. The last round out rings it. **Rings when the gun runs dry: every friend within ~20 m gets +1 on his next roll (+2 on a break check); everybody else hears he's empty too.** Comes on the **Rampart Relic**.
- **Furnace barrel** (barrel; **uncommon**) *(Custom, not traditional: no trader carries this.)*: heater coils wound round the barrel. Ordinary bullets come out red-hot. **Bullets come out glowing: a solid hit burns on, 3 more damage at the start of their next beat unless somebody digs it out; Dirty after ~20 shots.** Comes on the **Solid Barb**.
- **Snare spool** (muzzle; **rare**) *(Custom, not traditional: no trader carries this.)*: redone day 60, on the player's word: a drum of hair-thin steel wire behind the muzzle; every bullet pulls a loop of it out, and the loop goes round whatever it hits. **Every shot drags a loop of wire, and a hit leaves it on them, even if armour stops the bullet; 3 loops on one person tie his legs: no short move, no sprint and no diving clear till he cuts loose (his short move with a blade in hand, his main thing without one); hit two people in one string and they're tied to each other, and neither gets more than ~3 m from the other till one of them cuts it; STR 40 or more just snaps it; a spool lasts one magazine.** Comes on the **Solid Gilder**.
- **Overhead fuse-setter** (sight dial; **rare**) *(Custom, not traditional: no trader carries this.)*: a dial on the sight that sets the fuse for the distance, so an ordinary round goes off above their heads. **The round bursts over the spot, not on it: cover with no roof doesn't count; no use under a ceiling.** Comes on the **Bastion Dirge**.
- **Shatter crown** (muzzle; **rare**) *(Custom, not traditional: no trader carries this.)*: a crown of hard teeth on the muzzle. It cuts grooves in every round on the way out, and the round comes apart in whatever it hits. **Scores each round so it breaks up when it hits: anyone within ~2 m of the target takes half; AP 1 less.** Comes on the **Siege Firefly**.
- **Arc-stake rack** (under-barrel; **rare**) *(Custom, not traditional: no trader carries this.)*: a rack under the launcher with six stakes in it. They aren't ammunition: he collects them and uses them again. **6 steel stakes, fired off the muzzle in place of a grenade: two that land within ~5 m of each other make a shock fence for 4 beats (crossing it: 2d6 + 3 and no short move); picked up after the fight and charged off a las pack.** Comes on the **Bastion Voltaic Snare**.
- **Arc coil** (coil; **rare**) *(Custom, not traditional: no trader carries this.)*: a coil in the frame that charges every bullet. When one stops a man, the charge goes looking for somebody else. **When a shot puts somebody Down, a shock jumps to one more person within ~5 m: 2d6 + 3; once a beat; 6 jumps a las pack.** Comes on the **Siege Thunderhead**, the **Rampart Orphan**.
- **Smoke-capsule well** (magazine; **rare**) *(Custom, not traditional: no trader carries this.)*: a magazine well that presses a smoke capsule into the base of every magazine. **Put somebody Down and the next reload is free, once a beat: a capsule cracks and black smoke rolls off him (~3 m, till the end of his next beat); he gets a free short move in it, nobody can aim at him, and if he's behind cover when it clears they have to find him again (d20 + WIS against his d20 + DEX and Stealth); needs a loaded spare.** Comes on the **Ironside Ratcatcher**.
- **Rat-tooth rifling** (barrel; **rare**) *(Custom, not traditional: no trader carries this.)*: rifling cut so that every bullet follows the last one into the same hole. **Each hit in a row on the same person, in one string, gets through one armour level more than the last; a miss or a new target starts it over.** Comes on the **Ironside Ratcatcher**.
- **Pack link** (breech; **uncommon**) *(Custom, not traditional: no trader carries this.)*: a thumbnail vox in the grip that clicks when another one's close, so the whole pack shoots together. **+1 while a friend within ~10 m has a pack link on his gun too (+1 at the most).** Comes on the **Ironside Ratcatcher**.
- **Dead-true barrel** (barrel; **uncommon**) *(Custom, not traditional: no trader carries this.)*: bored by hand by somebody who took a month over it. **Range doubled; -1 on quick-draws; a shotgun with one fires slugs only.** Comes on the **Breach Governess**, the **Magnum Legend**, the **Breach Gavel**.
- **Floating bolt** (bolt; **uncommon**) *(Custom, not traditional: no trader carries this.)*: a bolt that never quite touches the back of the gun until the sixth round. **No recoil on the first 5 shots of a string; Dirty after ~20 shots.** Comes on the **Ironside Shrike**.
- **Two-shot hammer** (action; **rare**) *(Custom, not traditional: no trader carries this.)*: two rounds are gone before the kick arrives. **The second shot of every string has no recoil and no chain penalty; Dirty after ~20 shots.** Comes on the **Solid Echo**.
- **Tracking gyro** (side rail; **rare**) *(Custom, not traditional: no trader carries this.)*: a spinning weight in a box on the rail. It learns how the target moves. **+1 once he's kept it on the same person for a full beat, +2 after two; a new target starts it over; Handling -1.** Comes on the **Solid Kettle**.
- **Wind-up drive** (action; **rare**) *(Custom, not traditional: no trader carries this.)*: a drive that spins up as long as the trigger's held. **The string starts 2 shorter, then grows by 3 every beat he keeps firing, up to 6 longer than normal; stop for a beat and it starts over (a gun that comes with one uses its own numbers).** Comes on the **Siege Thunderhead**, the **Kasr Crescendo**, the **Hell Warbrand**, the **Ironside Stampede**.
- **Burst cam** (switch; **rare**) *(Custom, not traditional: no trader carries this.)*: the whole burst is away before the gun has moved. **Every pull is a burst on one roll; a solid hit rolls its damage twice; 2 pulls a beat at most.** Comes on the **Ironside Lynx**, the **Ironside Stutter**, the **Solid Quickstep**, the **Solid Poacher**.
- **Walk-up cam** (trigger group; **rare**) *(Custom, not traditional: no trader carries this.)*: it lifts the muzzle a hair with every round, so three shots walk up a man. **After two body hits in a row on the same person, the next shot at his head costs +3, not +5.** Comes on the **Rampart Moonhare**, the **Rampart Triad**.
- **Shroud coil** (grip; **rare**) *(Custom, not traditional: no trader carries this.)*: (it was the 'Blur strip', a bit of camo cloth, till day 58: the player: how does a sleeve make +3?) a small shroud field in the grip that bends the light round whoever's holding it. No battery: his running winds it, like a watch that charges off an arm. **When he spends the beat sprinting with it in his hands, shots at him need 3 more to hit.** It stops when he stops. Comes on the **Ironside Mirage**.
- **Bending wedge** (under-barrel; **epic, never rolled**) *(Custom, not traditional: no trader carries this.)*: a wedge of grey alien metal that hums, and a small lens that watches whoever he looks at. It drags the bullet sideways as it leaves. Nobody knows how to make another. **XENOS. 6 bent shots a day: a bent shot ignores light, half and heavy cover, shields and anybody in the way, as long as there's a gap to come round; somebody right round a corner is hit at -3, if he knows where they are; no bending inside ~5 m.** Comes on the **Magnum Wedge**.
- **Twin-shell lifter** (action; **uncommon**) *(Custom, not traditional: no trader carries this.)*: a lifter wide enough for two shells side by side. **Two shells every pull: one roll, + 5 damage, 2 more recoil.** Comes on the **Breach Thunderclap**.
- **Front ejector** (action; **uncommon**) *(Custom, not traditional: no trader carries this.)*: it throws the brass out of the front, so the gun works from either shoulder. **No -1 on the first shot when he peeks out of full cover.** Comes on the **Solid Tadpole**.
- **Slick bolt** (bolt; **uncommon**) *(Custom, not traditional: no trader carries this.)*: polished until it runs on its own weight. **A bolt-action fires 1 more shot every string, and a clip goes in with the short move.** Comes on the **Rampart Minute**.
- **Ballistic cogitator** (optic; **rare**) *(Custom, not traditional: no trader carries this.)*: a thinking scope that does the sums. **Range doubled, and wind, rain and haze cost him nothing; Handling -1, and -1 on quick-draws.** Comes on the **Rampart Farsight**.
- **Mine cassette** (magazine; **rare**) *(Custom, not traditional: no trader carries this.)*: ten shells welded into a steel can with a wire loop on it. **Sealed magazines: a spare full one can be set on the floor as a shrapnel mine (a beat).** Comes on the **Breach Cassette**.
- **Two-size magazine well** (magazine; **uncommon**) *(Custom, not traditional: no trader carries this.)*: a well with a sliding wall in it, so either size of magazine clicks home. **Takes stub or heavy stub magazines, whichever he puts in; the round decides what it does.** Comes on the **Ironside Magpie**.
- **Flat-shot tube** (barrel; **rare**) *(Custom, not traditional: no trader carries this.)*: a long rifled tube with a rocket cup in it. The grenade's gone before the bang gets to you. **The grenade flies flat and fast, like a bullet: roll it like a shot, and the dive is 17, not 15; it digs in before it goes off, so the burst is ~2 m wide, not ~5.** Comes on the **Bastion Highcrag**.
- **Stacking breech** (breech; **rare**) *(Custom, not traditional: no trader carries this.)*: a breech deep enough for four rounds in a row. Somebody very patient worked out the timing. **For the beat's main thing he loads the rest of the magazine nose to tail and fires it all at once: + 5 damage for each round past the first (+ 15 at the most); four charges push it faster, so there's no penalty for distance; and the kick costs him his next short move.** Comes on the **Siege Burden**.
- **Partner's clip** (holster; **uncommon**) *(Custom, not traditional: no trader carries this.)*: a spring clip on the outside of the holster, set at the angle of a pistol's grip. **It holds a loaded magazine for his other pistol, point up: he pushes the empty pistol down onto it and it's loaded; as long as he has a loaded spare for it, that reload is free.** Comes on the **Magnum Squall**.
- **Rev trigger** (second trigger; **rare**) *(Custom, not traditional: no trader carries this.)*: a second trigger behind the first. The scream goes up a note every time it bites. **He holds it down and the motor climbs while the teeth are biting: every swing that lands winds it up, to 3 at the most; he can spend them all on one swing: +1 to hit for each, and the teeth climb over a shield's rim, so it gives no bonus; a beat without a hit and it winds down.** Comes on the **Requiem**.
- **Cautery guard** (motor guard; **uncommon**) *(Custom, not traditional: no trader carries this.)*: the plate over the motor, left bare on purpose. It glows after the third swing. **Once a fight, for the short move, he presses the hot guard to a wound: 10 HP back, never above 40, and it stops bleeding; -1 on his next roll.** Comes on the **Requiem**.
- **Kinetic concentrator** (side rail; **rare**) *(Custom, not traditional: no trader carries this.)*: the player's design, day 60 (it was the Storm rod): a copper rod in a glass sleeve that fills with blue light as he shoots: the kick of every shot pushes a magnet through a coil and makes current, and a las gun's pack feeds the coil too, so it fills up faster. **Every 3rd shot in a string carries a shock (every 2nd on a las gun); when that one hits, roll a d5, even if armour stops the bullet: 1, they're shocked, -2 on everything next beat, then it's gone; 2, their gun malfunctions, and the DM says how; 3, it zaps them for 2 damage that no armour stops, on top of whatever the bullet did; 4, nothing; 5, it locks them up, and they lose their short move next beat, the DM says how; sealed power armour (Sisters, Space Marines) stops all of it but the 2 damage.** Comes on the **Ironside Galvan** and the **Kasr Volt**.
- **Caged spirit** (inside the gun; **rare**) *(Custom, not traditional: no trader carries this.)*: a sealed brass box in the receiver with something growling in it. The tech-priests won't open it. **An old, bad-tempered machine spirit: noise and pain wake it up. After 6 hits, his or theirs, it's awake: for 2 beats it works the bolt itself, and his strings are 4 longer with no recoil; then it sleeps again; putting the gun away sends it to sleep too.** Comes on the **Ironside Glutton**.
- **Self-zeroing sight** (optic; **rare**) *(Custom, not traditional: no trader carries this.)*: a cogitator sight that mutters numbers to itself. It gets better the longer he keeps it honest. **It watches where each headshot lands and corrects itself: each one that hits makes the next cost 1 less, down to +2, not +5; a miss and it has to start over; Handling -1.** Comes on the **Rampart Wake**.
- **Ricochet analysis** (optic; **rare**) *(Custom, not traditional: no trader carries this.)*: a lens that draws thin green lines off every hard surface in the room. **It shows him where a shot goes after it bounces: if he knows where somebody is and there's a hard wall or floor to use, he can bank one round their cover at -3, and the cover doesn't count; -1 on quick-draws.** Comes on the **Rampart Carom**.
- **Tithe needle** (grip; **rare**) *(Custom, not traditional: no trader carries this.)*: a brass needle in the grip, with a tube for his blood on one side and a tube of combat drug on the other. **A needle goes into his palm: it takes some of his blood (5 HP) and gives him a combat drug back, so his hands go dead steady and every shot in that string is +2; it works on him, not on the bullet; not when he's Badly hurt or worse.** Comes on the **Magnum Tithe**.
- **Stacking coil** (coil; **rare**) *(Custom, not traditional: no trader carries this.)*: coils down the slide that hold the rounds in the barrel until there's a queue. **Charge it for the short move, and the next pull lets go three rounds at once: one roll, and a hit rolls its damage twice; once a beat.** Comes on the **Magnum Velvet**.
- **Spirit analyzer** (optic; **rare**) *(Custom, not traditional: no trader carries this.)*: four small lenses with a nosy little machine spirit behind them. It likes names, and it likes locks. **MARK, the short move: up to four people he can see; for 3 beats his shots at them take no -1 for switching between them. SCAN: it reads an item or a face and sends it to a slate; once it has a name for a face it never forgets it, whatever they're wearing. LINK: it can talk to nearly any machine (a lock, a cogitator, a vox, a turret), and the spirit hacks it by itself: d20 + 4 against 15, the beat's main thing, one try a day on each; miss by 5 or more and the machine knows it was touched. Blind in a jamming field.** Comes on the **Ironside Argus**.
- **Twin receiver** (action; **rare**) *(Custom, not traditional: no trader carries this.)*: two barrels, one over the other, and a switch that wakes the second one up. **TWIN (a switch, free): both barrels fire on every pull: one roll, and a solid hit rolls its damage twice; 2 rounds a pull, 2 more recoil, strings of 3 at the most.** Off no gun any more (day 60): it bolts onto an autogun.
- **Trickle charger** (inside the gun; **rare**) *(Custom, not traditional: no trader carries this.)*: a humming brick under the pack that drinks heat out of the air. **The pack fills itself, 5 shots for every beat he doesn't fire; left alone overnight it fills 3 dead packs as well; changing its pack takes the whole beat.** Comes on the **Kasr Wellspring**.

**Regular** (15):

- **Dancer's grip** (grip; **uncommon**) *(Regular: shops carry it.)*: light, close and wrapped in beads. The gun moves when he does. **+1 on quick-draws, and after a run his first shot is -1, not -2.** Comes on the **Magnum Rosary**, the **Solid Overture**.
- **Brass catcher** (side rail; **common**) *(Regular: shops carry it.)*: a mesh bag on the ejection port. **No empties left on the floor: anyone tracking him or reading the spot afterwards is -2.** Comes on the **Ironside Flank**.
- **Under-grip blade** (bayonet; **uncommon**) *(Regular: shops carry it.)*: a curved blade bolted under the hand. **A light blade under the hand: after a string he gets one swing with it, at -1, at somebody right in front of him.** Comes on the **Breach Bruiser** and the **Magnum Leech**.
- **Loose-fit bolt** (bolt; **common**) *(Regular: shops carry it.)*: filed loose on purpose, so mud and sand fall through it. **It goes Dirty after ~60 shots, not ~30.** Comes on the **Solid Serf**, the **Rampart Tractor**, the **Breach Sickle**.
- **Open-topped slide** (slide; **uncommon**) *(Regular: shops carry it.)*: a slide with no roof, so there's nowhere for a round to stick. **A Dirty gun still doesn't jam; a Neglected one does, as normal.** Comes on the **Ironside Duty**.
- **Underslung grapnel** (under-barrel; **uncommon**) *(Regular: shops carry it.)*: mountain regiment kit: a hook on a spring gun, with the line coiled round the tube. **A hook and 20 m of line: he fires it into a wall or a ledge (DEX against the spot; the beat's main thing) and climbs ~5 m a beat; on the rope he's in the open and -2 on his shots, as on any rope; -1 aimed.** Comes on the **Solid Alpinist**.
- **Downhill sight** (second sight; **uncommon**) *(Regular: shops carry it.)*: a second sight set for shooting down. **+1 on shots from above.** Comes on the **Solid Alpinist**.
- **Drop-trooper's stock** (stock; **uncommon**) *(Regular: shops carry it.)*: padded, braced and strapped for somebody falling out of the sky. **The penalty for firing in the air is 1 less; -1 on quick-draws.** Comes on the **Rampart Angel**.
- **Walking cup** (stock; **uncommon**) *(Regular: shops carry it.)*: a steel cup on his belt that takes the butt of the gun. **He can walk 10 m, not 5, and still fire his whole string, but from the hip: no aimed shots that beat.** Comes on the **Rampart Walker**.
- **Oversized bolt handle** (bolt; **common**) *(Regular: shops carry it.)*: a knob the size of a plum, so a stuck bolt gives up when he hits it. **Clearing a jam is half a beat, not a whole one (clear it and fire one shot the same beat).** Comes on the **Solid Cousin**.
- **Lanyard ring** (lanyard; **common**) *(Regular: shops carry it.)*: a steel ring in the butt and a cord to his belt. **Knocked out of his hand, the pistol hangs on its cord: it's back in his hand for nothing.** Comes on the **Ironside Broomhandle**.
- **Lunge plate** (bayonet lug; **common**) *(Regular: shops carry it.)*: a steel plate behind the lug, so the blade doesn't fold when he throws his weight behind it. **Stiffens a fixed bayonet: +1 on his first thrust at somebody he's already hit with the gun.** Comes on the **Solid Gambler**.
- **Quick pins** (takedown pins; **uncommon**) *(Regular: shops carry it.)*: push-pins with ring pulls, where the screws used to be. **Any part on the gun goes on or comes off in ten minutes, anywhere, with no bench.** Comes on the **Solid Firstborn**, the **Rampart Leftarm**.
- **Mite hive** (optic; **epic**) *(Custom, not traditional: no trader carries this.)*: old machines nobody can make any more: the tank's where they live, and armour's what they eat. **A second barrel, and a tank of mites: tiny machines that eat metal and make more of themselves; it holds 5 loads; a body he puts Down with the gun is 1 load by the next beat (they follow the light to it, eat the metal and come back; the armour and guns are scrap), and so is a gun, blade or plate he feeds it by hand, as his main thing; 1 LOAD, his short move: they go after somebody alive that he's hit this beat and eat 1 off their armour level every beat, up to carapace, nothing heavier; they come home when it's all gone or that person's Down, and they're lost if that person spends the main thing getting them off; 3 LOADS, his short move: one shot out of the top barrel, which goes off where it hits like an impact frag (2d6 + 3, AP 4, ~5 m, nobody can dive clear) and takes 1 off everybody's armour level.** Comes on the **Kasr Mandate**.
- **Rapture grip** (grip; **rare**) *(Custom, not traditional: no trader carries this.)*: the player's design, day 60: a smooth, pretty grip, warm like skin, with a row of little holes round the inside of the trigger guard where the spikes come out. The spikes pin his hand to the gun, so it can't move about, and whatever's on them turns pain into something he likes. **HERETICAL (Slaanesh). when anybody grabs it, spikes come out of the guard and go right through his hand, glove and all: 5 HP, every time; while he's holding it he feels no pain (being Hurt or Badly hurt takes nothing off his rolls, and he can still sprint) and every shot's +1; once he's held it for 3 whole beats of a fight, all of it feels wonderful, the noise, the blood, the dying, even his own wounds: +2 on every roll he makes, on top of the +1; he lets go and it all stops; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps).**
- **Rot barrel** (barrel; **rare**) *(Custom, not traditional: no trader carries this.)*: the player's design, day 60: a barrel with no rifling, rotten all the way down the inside, with zigzags and scripture that glow green when you look in the end of it. The bullet comes out coated in rot, and the rot goes on eating after it hits; with nothing to spin it, it goes all over the place. **HERETICAL (Nurgle). -4 on every shot; AP +1; the rot burns into armour like acid: every 3rd hit on the same person takes 1 off his armour level, even if the armour stopped the bullet, and it stays off for everybody till it's mended; at 0 there's a hole in it; it only burns worn armour up to carapace, nothing heavier, and not hide, force fields or vehicles; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps).**
- **Pox bells** (grip wrap; **rare**) *(Custom, not traditional: no trader carries this.)*: the player's design, day 60: dirty rope wound round and round the grip, with three or four little cracked brass bells hanging off the end of it, the kind you'd find round a poxwalker's neck. The dead follow a bell; that's how the herders drive them, and this puts one in his gun hand. **HERETICAL (Nurgle). he shakes it (his short move), and every poxwalker that can hear the bells does what he wants till he rings again (~50 m, or ~25 m in a loud fight); if he goes Down, or they can't hear him any more, they turn on whatever's alive and nearest, him too; if a herder's ringing against him, they follow the nearer bell; it jingles when he moves: -2 to sneak; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps).**
- **Second mouth** (magazine; **rare**) *(Custom, not traditional: no trader carries this.)*: a second breech in the side of the gun, with a steel claw in it that never fires a shot (the player's design, day 60). **The gun has two breeches, and a magazine for each: the first one fires; the side one only feeds: in any beat he doesn't fire, up to 12 rounds go out of the side magazine and into the main one, on top, so they come out first and stay what they were (AP is AP); any auto magazine fits the side, his or a dead man's, and putting one in is the short move; while a side magazine's feeding it, a Dirty gun jams on 1-3, not just on a 1.** Comes on the **Solid Stray**.
- **Fire crystal** (barrel; **rare**) *(Custom, not traditional: no trader carries this.)*: a crystal set in the barrel that soaks up the heat of the light going through it. **The gun fires one long beam, not shots: he holds the trigger, one roll a beat, 10 shots off the pack; it gets hotter every beat he keeps it lit, even if he misses: the first beat an ordinary lasgun hit (AP 3); the second a hit rolls its damage twice, at AP 5; the third three times, at AP 7, and it sets them alight; then the crystal needs a beat to cool; if he lets go early it starts cold; keeping the beam on the same person as last beat is +2 to hit, and swinging it onto somebody else is -3, not the usual -1.** Comes on the **Kasr Kindler**.
- **Return line** (magazine; **rare**) *(Custom, not traditional: no trader carries this.)*: a cable with two pipes in it, one going out and one coming back. **Changes the gun from mags to a backpack: 120 shots off a las backpack cell, whose own rules still count (a string of 5 builds 1 heat; vent at 3; hit with 2 or more in it, it can burst); a second pipe in the cable brings that heat back to a second, lower barrel: whenever he likes, he can send all of it out with the first shot of his string, +5 damage for each heat in the pack, +15 at the most; hit or miss, the pack's empty again, and he hasn't lost a beat to venting.** Comes on the **Hell Tinker**.
- **Gas regulator** (gas system; **uncommon**) *(Regular: shops carry it.)*: a ring behind the front sight with numbers on it. More gas, more shove, fewer excuses. **Turned up for a fight, a Dirty gun fires as if it were Clean and a Neglected one as if it were Dirty; +1 recoil while it's up.** Comes on the **Rampart Leftarm**.
- **Carbine frame** (stock; **uncommon**) *(Regular: shops carry it.)*: a plastek shell with a stock and rails. The pistol crawls inside and pretends to be a rifle. **A pistol clips into it or out of it as the short move: in it, +1 on aimed shots, it takes a rifle's optic and a foregrip, and Handling -1; out of it, it's a plain sidearm again.** Comes on the **Ironside Hermit**.

### Regular parts priced and ruled (day 56)

**Five shop parts had a price and no rule.** Ruled day 56; numbers the DM's.

- **Overcharge capacitor** (generator; **rare**, 8 TV): called before he fires: one shot in the string goes one armour tier harder; it takes 2 pack and builds 1 heat.
- **Mechanicus focusing lens** (barrel; **rare**, 10 TV): +1 aimed; range half as far again.
- **Auto-targeter** (optic; **rare**, 12 TV): +1 on every shot, aimed or hip; it goes blind in heavy smoke or a jamming field.
- **Heat-sink shroud** (vent; **rare**, 4 TV): it sheds 1 heat at the end of every beat he doesn't fire.
- **Cell cradle** (magazine; **uncommon**, 1.5 TV; day 60): the player's design, day 60: a round steel socket where the pack used to go, open on both sides like the window for a revolver's cylinder. A cell's a ball, right out where his hand can get at it: a twist and it drops into his palm, and the new one snaps in. **It takes a round cell, not a pack: a las cell (36 charges), or a hell cell (24) if it's a hell gun or it's been converted to hot-shot; a reload that keeps the old cell is only the short move (on a bullpup it's still the main thing).**
- **Open heat sink** (vent; **rare**, 5 TV; the player's word, day 60): the gun holds 6 heat before it has to vent, not 3; he can thumb it open any time and dump all of it: the short move, not a whole beat, and anybody right in front of him gets it in the face for 5 HP; at 6 it opens by itself, and he can't shoot next beat; no use on a gun fed by a backpack: the heat's in the pack.
- **Raked foregrip** (under-barrel; **uncommon**, 1.5 TV; day 60): it leans back toward him, so his front hand pulls the gun down while the kick's pushing it up; it sticks out underneath. **Recoil -1; -1 on quick-draws.** Comes on the **Ironside Bellona Mk I** and the **Magnum Bellona Mk II**.
- **Motor housing, high-tolerance** (motor; **rare**, 9 TV): a natural 1 never throws the chain or burns out the motor.

**Prices, in TV (day 56; they were never set, so no shop carried them).** The day-52 parts: ember-glass sight 8, deflection-ring sight 1.5, servo-lens sight 9, glow-bead sights 0.5, corner-glass periscope 2, leather cheek-weld 0.5, pencil-beam lumen 0.5, pull-and-release sear 6, grip-safety lever 1, heat governor 1.5, underslung igniter spout 6, hatch-claw foregrip 0.75, trench spike 0.5, spade stock 1.5, pistol shoulder-stock 1.5, duckbill spreader 1.5, shot-through dust cap 0.25, clamped twin magazines 0.5, crank-dynamo las pack 2, brace-cuff grip 1.5, knuckle-bow grip 0.5, ash-weave grip wrap 1, rail-clad handguard 1.5, dart-quiver saddle 1, quick-change barrel and spare 3, polished pump action 0.75, hydraulic recoil buffer 3, racking hook 0.25, jet-needle igniter 1.5, feed chute and link guide 2, coolant bulb 2, aiming stakes and bubble level 0.5, hive-silk bowstring 1.5, taped knife 0.25, field-trim governor 2, shock boss 3, plasteel-sleeved haft 1, overbored motor 2, catching quillons 1.5, mono-ground edge 8, hooked beak 1.5, hollow pommel 0.5, hexagrammic wire-wrap 8. The builds that are regular now: long barrel 1, heavy long barrel 1.5, cut-down short barrel 1, long flamer barrel 1, long needle barrel 1.5, heavy buffer spring and new bolt 1, lightened slide and tower grip 1, light reciprocating parts and plasteel spring 1.5, heavy grip and recoil stock 1, one-piece crossdraw rig 0.75, skeleton grip 0.75, stock magazine slot 0.75, heavy shotgun stock with grenade loops 1.25, hollow medicine-cabinet stock 1, hollow pop-lock grip 0.5, ergonomic grip cover (stock removed) 0.75, angled handguard grip (fitted) 0.75, push-loaders 0.5, 100-round box mags 2, dual riser mount with a canted reflex 2.5, curved hardwood grip 0.5, leather wrist-sheath (hidden blade) 1.5, chain guard 1.5, chain-linked cord 1, plasteel teeth 4. The odd guns' regular parts: underslung grapnel 4, downhill sight 1, drop-trooper's stock 2, walking cup 1.5, brass catcher 0.5, open-topped slide 2, loose-fit bolt 1, dancer's grip 1.5, under-grip blade 1.5, oversized bolt handle 0.5, lanyard ring 0.25, lunge plate 0.5, quick pins 1.5, gas regulator 1.5, carbine frame 2.

### Built into the guns (day 56)

Printed from `wh40k_gear/attachments.py` (PERMANENT; `python3 attachments.py builtin`), so the two match. Permanent: never off, never swapped.

- **Solid Serf:** **Loose-fit bolt** (bolt)
- **Solid Runt:** **Folding stock** (stock)
- **Solid Echo:** **Two-shot hammer** (action)
- **Solid Alpinist:** **Underslung grapnel** (under-barrel) · **Downhill sight** (second sight) · **Clamped twin magazines** (magazine)
- **Solid Tadpole:** **Bullpup body** (stock) · **Front ejector** (action)
- **Solid Regent:** **Bullpup body** (stock) · **Combat scope (3.5x)** (optic)
- **Solid Grunt:** **Burst limiter** (trigger group) · **Long barrel** (barrel)
- **Solid Cousin:** **Clamped twin magazines** (magazine) · **Oversized bolt handle** (bolt)
- **Solid Harvester:** **Bipod** (under-barrel) · **75-round drum** (magazine): 75 rounds; changing it takes the whole beat
- **Rampart Conscript:** **Bayonet (fixed)** (bayonet)
- **Rampart Minute:** **Slick bolt** (bolt)
- **Rampart Relic:** **Silver-lined barrel** (barrel) · **Chapel bell** (breech)
- **Rampart Angel:** **Drop-trooper's stock** (stock)
- **Rampart Scout:** **Combat scope (3.5x)** (optic) · **Hair trigger** (trigger)
- **Rampart Huntsman:** **Match trigger** (trigger) · **Rifle round sleeve** (side of the stock)
- **Rampart Farsight:** **Ballistic cogitator** (optic)
- **Rampart Tractor:** **Loose-fit bolt** (bolt)
- **Rampart Walker:** **Walking cup** (stock)
- **Ironside Gnat:** **Pistol shoulder-stock** (stock)
- **Ironside Steady:** **Folding stock** (stock)
- **Ironside Broomhandle:** **Pistol shoulder-stock** (stock) · **Lanyard ring** (lanyard)
- **Ironside Vesper:** **Integral barrel** (barrel): the barrel and the silencer are one piece: nobody past ~3 m hears it · **Silenced to the end** (muzzle)
- **Ironside Duty:** **Open-topped slide** (slide)
- **Magnum Constrictor:** **Match trigger** (trigger)
- **Magnum Sandhawk:** **Shot accelerator** (barrel)
- **Breach Sickle:** **Loose-fit bolt** (bolt)
- **Breach Duckboard:** **Polished pump action** (action)
- **Breach Cassette:** **Bullpup body** (stock) · **Mine cassette** (magazine)
- **Kasr Prophet:** **Three-round burst with its tower grip** (switch)
- **Magnum Nettle:** **Rot gland** (magazine)
- **Rampart Courier:** **Bullpup body** (stock) · **Skeleton grip** (grip)
- **Magnum Leech:** **Blood cup** (grip) · **Under-grip blade** (bayonet)
- **Breach Governess:** **Dead-true barrel** (barrel)
- **Rampart Moonhare:** **Bullpup body** (stock) · **Walk-up cam** (trigger group)
- **Ironside Ratcatcher:** **Smoke-capsule well** (magazine) · **Rat-tooth rifling** (barrel) · **Pack link** (breech)
- **Solid Gambler:** **Bayonet (fixed)** (bayonet) · **Lunge plate** (bayonet lug)
- **Rampart Gravedigger:** **Bullpup body** (stock) · **Gravebone muzzle** (muzzle)
- **Bastion Ninefold:** **False-light cradle** (feed) · **Ergo foregrip** (under-barrel) · **One-piece stock** (grip)
- **Siege Murmur:** **Whispering bolt** (action)
- **Bastion Dirge:** **Overhead fuse-setter** (sight dial)
- **Siege Firefly:** **Shatter crown** (muzzle) · **Heavy long barrel** (barrel)
- **Bastion Voltaic Snare:** **Arc-stake rack** (under-barrel)
- **Siege Thunderhead:** **60-round drum** (magazine) · **Wind-up drive** (action) · **Arc coil** (coil)
- **Rampart Rapier:** **Bullpup body** (stock) · **Hair trigger** (trigger)
- **Magnum Rosary:** **Dancer's grip** (grip)
- **Solid Gilder:** **Handstop foregrip** (under-barrel) · **Snare spool** (muzzle)
- **Ironside Shrike:** **Floating bolt** (bolt) · **Collapsible stock** (stock)
- **Breach Hound:** **Duckbill spreader** (muzzle) · **Shotgun shell sleeve** (side of the stock) · **One-piece stock** (stock) · **One-piece grip** (grip)
- **Siege Judgement:** **Charge coil** (coil) · **One-piece stock** (stock) · **One-piece grip** (grip)
- **Solid Kettle:** **Tracking gyro** (side rail)
- **Rampart Hemstitch:** **Burst limiter** (trigger group) · **Ergo foregrip** (under-barrel)
- **Kasr Current:** **Mechanicus focusing lens** (barrel) · **Tac rifle stock** (stock)
- **Kasr Crescendo:** **Wind-up drive** (action) · **Bipod** (under-barrel) · **Tac rifle stock** (stock)
- **Ironside Lynx:** **Burst cam** (switch) · **Bullpup body** (stock) · **One-piece grip** (grip)
- **Hell Warbrand:** **Wind-up drive** (action) · **Cell cradle** (magazine) · **Bullpup body** (stock): short and tight: Handling +1; a fresh magazine always takes the main thing · **One-piece grip** (grip): cut from the same piece as the body: nothing else fits there
- **Ironside Flank:** **Folding foregrip** (under-barrel) · **Brass catcher** (side rail)
- **Rampart Picket:** **Bullpup body** (stock) · **Leather cheek-weld** (cheek rest) · **Combat scope (3.5x)** (optic)
- **Magnum Hushpuppy:** **Heavy suppressor** (muzzle) · **Holo sight** (optic)
- **Breach Bruiser:** **Under-grip blade** (bayonet) · **5-shell drum** (magazine): 5 shells, and nothing else fits there
- **Solid Barb:** **Furnace barrel** (barrel) · **Twin blades** (bayonet): two blades under the barrel: a medium blade in melee
- **Magnum Adjutant:** **Knuckle-bow grip** (grip)
- **Magnum Legend:** **Dead-true barrel** (barrel) · **Holo sight** (optic)
- **Rampart Triad:** **Bullpup body** (stock) · **Walk-up cam** (trigger group) · **Combat scope (3.5x)** (optic)
- **Ironside Mirage:** **Shroud coil** (grip wrap) · **Collapsible stock** (stock)
- **Magnum Wedge:** **Bending wedge** (under-barrel)
- **Breach Thunderclap:** **Twin-shell lifter** (action) · **Twin barrels** (barrel) · **Tac rifle stock** (stock)
- **Solid Drumfire:** **72-round drum** (magazine) · **One-piece stock** (stock) · **One-piece grip** (grip)
- **Ironside Whisper:** **Integral barrel** (barrel) · **Silenced to the end** (muzzle)
- **Silenced stub pistol:** **Standard silencer** (muzzle)
- **Magnum Macragge:** **Laser and lumen** (laser): +1 from the hip inside ~20 m, or +1 after a swap inside ~30 m; a light too · **Compensator** (muzzle): a miss in a string gives no -1
- **Breach Sweeper:** **Duckbill** (muzzle): the pellets spread flat: up to 3 people standing side by side · **One-piece stock** (stock): part of the body: nothing else fits there
- **Breach Switchback:** **Skeleton stock** (stock): +1 on quick-draws
- **Breach Thresher:** **30-round drum** (magazine): 30 shells; a reload takes the whole beat
- **Breach Longshot:** **Long barrel** (barrel): the close blast reaches ~20 m; range half as far again
- **Breach Carousel:** **Bullpup body** (stock)
- **Breach Breakwater:** **Bayonet** (under-barrel): always fixed: a spear thrust in melee; Bayonet Charge · **Under-mount lumen** (laser)
- **Magnum Universal:** **Ghost-ring sights** (iron sights): +1 on shots inside ~15 m; an optic still fits above them · **Ergo grip sleeve** (grip wrap)
- **Magnum Centurion:** **Hair trigger** (trigger)
- **Magnum Shade:** **Integral barrel** (barrel): the barrel and the silencer are one piece: not heard past ~10 m; 1 less recoil · **Silenced to the end** (muzzle)
- **Solid Stripper:** **Bayonet (fixed)** (bayonet)
- **Solid Frost:** **Folding stock** (stock): folded, +1 on quick-draws · **Cheek rest** (cheek rest): +1 on aimed shots with an optic
- **Rampart Longwatch:** **Scope** (optic): +2 on aimed shots past ~60 m
- **Rampart Halberd:** **Fire-control scope** (optic): 1x: +1 on aimed shots inside ~30 m; 7x: +2 past it · **Range-finder** (second sight): it's in the scope: +1 more past ~30 m
- **Rampart Dragoon:** **4x scope** (optic): +1 on aimed shots past ~30 m, no close penalty
- **Rampart Overwatch:** **10x scope** (optic)
- **Breach Hush:** **Full suppressor** (muzzle): not heard past ~10 m
- **Breach Cyclone:** **Collapsible stock** (stock): folded, Handling +1; extended, +1 on aimed shots; switching is free
- **Breach Latchkey:** **Standoff** (muzzle): pressed to a lock or a hinge, one shot opens it, no roll
- **Siege Longreach:** **Scope** (optic): +2 on aimed shots past ~60 m
- **Kasr Lance:** **Scope** (optic): +2 on aimed shots past ~30 m
- **Lasgun, Krieg pattern:** **Fixed bayonet** (bayonet): always fixed: a spear thrust in melee, and +1 on a charge · **Stock pack slot** (stock): the first reload each fight costs nothing
- **Kasr Sentinel:** **Scope** (optic): +1 on aimed shots
- **Kasr Augur:** **Bullpup body** (stock) · **Optic** (optic): +1 on aimed shots · **Folding foregrip** (under-barrel): +1 on the first shot of every string
- **Hell Complete:** **Sight** (optic): +1 on aimed shots · **Grip** (grip): +1 on the first shot of every string
- **Kasr Hailstorm:** **Bullpup body** (stock): short and tight: Handling +1; a fresh magazine always takes the main thing · **Spare-pack holder** (stock): a spare pack clips on, and swapping to it is only the short move
- **Kasr Tether:** **Laser sight** (laser) · **Belt cord** (magazine): no pack slot: a short cord runs to one las pack on his belt
- **Kasr Luger:** **Hair trigger** (trigger): +1 on the first shot of every string · **Belt cord** (magazine): no magazine well: a short cord runs to a las pack on his belt
- **Hell Cognis:** **Verifying laser** (laser): it checks what the locator sees · **Auto-locator and laser** (optic): +5 on every shot; a raw 1-3 on the first shot of a string shorts it
- **Kasr Sprinter:** **3x sight** (optic): +1 on aimed shots, 20 to 60 m
- **Kasr Exemplar:** **Round counter** (breech): he always knows his shots: never caught empty · **3x scope** (optic): +2 on aimed shots past ~15 m; -1 on hip shots inside ~10 m · **Better crystal** (crystal): gets through reinforced flak
- **Solid Thunder:** **Bullpup body** (stock) · **Scrap launcher** (under-barrel): one pipe-bomb to ~40 m; refilling it is the beat's main thing
- **Ironside Magpie:** **Two-size magazine well** (magazine)
- **Ironside Seesaw:** **Twin barrels** (barrel) · **One-piece stock** (stock) · **One-piece grip** (grip)
- **Ironside Samovar:** **Sealed cylinder** (action): a silencer works on it, and on no other revolver
- **Magnum Colonel:** **Top-break ejector** (action): it breaks open and throws its empties over his shoulder: with a speedloader, all six go in with the short move
- **Solid Chameleon:** **Swap-out receiver** (action): out of a fight, ten minutes and the parts in its case make it a carbine (Handling +2, strings of 6), a rifle (+1 aimed, strings of 5) or a belt gun (100-round belt, strings of 9, Handling -2, Pinned Fire)
- **Solid Kennel:** **Four barrels** (barrel): inside ~10 m a hit rolls its damage twice
- **Breach Trefoil:** **Three barrels** (barrel): he loads each one with whatever he likes and picks which he fires
- **Breach Coachman:** **Both-barrel trigger** (trigger): one pull fires both: one roll, + 10 damage inside ~10 m; under STR 30 the kick stumbles him: -1 on everything next beat
- **Siege Elephant:** **Two barrels, two triggers** (barrel): the second shot has no recoil
- **Ironside Helix:** **64-round coil** (under-barrel): 64 rounds in a tube under the barrel; it's the magazine too
- **Ironside Burper:** **71-round drum** (magazine): 71 rounds before a reload; changing it takes the whole beat, standing still
- **Ironside Hopper:** **100-round screw magazine** (magazine): 100 rounds in a screw along the top; changing it takes 2 whole beats
- **Magnum Typewriter:** **50-round drum** (magazine): 50 rounds; changing it takes the whole beat
- **Rampart Platter:** **47-round pan** (magazine): it sits on top like a dinner plate; changing it takes the whole beat
- **Sol Furnace:** **One-piece stock** (stock): part of the body: nothing else fits there
- **Throne Inquest:** **Stake crossbow** (second sight): one stake on top: firing it is the beat's main thing, loading the next is the short move; a hit on a psyker does 10 more HP and stops his powers next beat
- **Solid Trident:** **Bolt barrel** (under-barrel): one bolt round, loaded by hand: it hits like a boltgun, at -1, and ends his shots for that beat
- **Combi-flamer:** **Flamer** (under-barrel): one flamer gout, then it's empty
- **Combi-melta:** **Meltagun** (under-barrel): one meltagun shot, then it's empty
- **Combi-plasma:** **Plasma gun** (under-barrel): two plasma shots, then it's empty
- **Graia:** **Folding bipod** (under-barrel): set down, it suppresses: the target takes -2 on its shots
- **Siege Rattler:** **Bipod** (under-barrel): set down, it hardly kicks
- **Siege Breaker:** **Bipod** (under-barrel): set down there's no penalty; without it, -3
- **Bastion Highcrag:** **Ergo foregrip** (under-barrel) · **Flat-shot tube** (barrel)
- **Siege Burden:** **Stacking breech** (breech)
- **Rampart Orphan:** **Arc coil** (coil)
- **Rampart Redhand:** **Bayonet (fixed)** (bayonet) · **Red leash** (grip wrap) · **Blood cup** (grip)
- **Magnum Bramble:** **Sweet-thorn cylinder** (magazine)
- **Ironside Stampede:** **Wind-up drive** (action)
- **Magnum Squall:** **Partner's clip** (holster)
- **Requiem:** **Rev trigger** (second trigger) · **Cautery guard** (motor guard)
- **Ironside Galvan:** **Kinetic concentrator** (side rail)
- **Ironside Glutton:** **Ergo foregrip** (under-barrel) · **Caged spirit** (inside the gun)
- **Rampart Wake:** **Self-zeroing sight** (optic)
- **Solid Firstborn:** **Quick pins** (takedown pins)
- **Bastion Blightmother:** **Ergo foregrip** (under-barrel) · **Blight cradle** (feed)
- **Solid Garrison:** **Folding stock** (stock)
- **Breach Gavel:** **Dead-true barrel** (barrel)
- **Solid Valhalla:** **Heavy long barrel** (barrel) · **Tac rifle stock** (stock)
- **Solid Overture:** **Cut-down short barrel** (barrel) · **Collapsible stock** (stock)
- **Rampart Leftarm:** **Folding stock** (stock) · **Quick pins** (takedown pins) · **Gas regulator** (gas system)
- **Rampart Plunge:** **The Super V** (action) · **50-round drum** (magazine)
- **Ironside Hermit:** **Carbine frame** (stock) · **Folding foregrip** (under-barrel)
- **Bastion Handful:** **Arming pin** (feed) · **Wire stock** (stock)
- **Ironside Tiptoe:** **Grip-safety lever** (pin) · **Ergo foregrip** (under-barrel) · **Folding stock** (stock)
- **Ironside Bronco:** **Ergo foregrip** (under-barrel)
- **Rampart Carom:** **Ricochet analysis** (optic) · **Collapsible stock** (stock)
- **Magnum Tithe:** **Tithe needle** (grip)
- **Magnum Velvet:** **Stacking coil** (coil)
- **Ironside Argus:** **Spirit analyzer** (optic) · **Shock-coil kit** (coil)
- **Breach Foreman:** **Rifle lower** (action)
- **Ironside Lunchbox:** **Flick-open frame** (stock)
- **Solid Hipshot:** **Variable scope (1-6x)** (optic) · **Bullpup body** (stock) · **One-piece grip** (grip)
- **Solid Stray:** **Second mouth** (magazine)
- **Hell Daybreak:** **Intensified laser generator** (inside the gun) · **Cell cradle** (magazine) · **Open barrel** (barrel): it sits bare between two slabs of steel: nothing else fits there · **Open jaws** (muzzle): the slabs stick out past the barrel: nothing fits on the end
- **Lasgun, Ryza Mechanicus cable pattern:** **Cable socket** (magazine): no pack slot: it only runs off a las backpack cell · **Muzzle brake** (muzzle): one piece with the barrel: a miss in a string costs no -1
- **Magnum Warrant:** **50-round drum** (magazine): 50 rounds, in a flared well: a reload is only the short move
- **Hell Sixfold:** **Belt cord** (magazine): no pack slot: a cord runs to a belt pack or a backpack
- **Rampart Yeoman:** **Bipod** (under-barrel)
- **Rampart Flatiron:** **Bullpup body** (stock) · **One-piece grip** (grip)
- **Breach Metronome:** **Collapsible stock** (stock)
- **Rampart Apprentice:** **Bullpup body** (stock) · **One-piece grip** (grip)
- **Kasr Mandate:** **Mite hive** (optic) · **Extended las pack** (magazine) · **One-piece stock** (stock) · **One-piece grip** (grip)
- **Siege Ursa:** **Bullpup body** (stock)
- **Breach Squire:** **Bullpup body** (stock)
- **Kasr Clarion:** **Bullpup body** (stock)
- **Kasr Volt:** **Bullpup body** (stock) · **Kinetic concentrator** (side rail)
- **Lasgun, Accatran Mk XIV:** **Bullpup body** (stock)
- **Solid Dynasty:** **Bullpup body** (stock)
- **Solid Viper:** **Bullpup body** (stock)
- **Solid Hive:** **Bullpup body** (stock)
- **Kasr Plotter:** **Bullpup body** (stock) · **One-piece stock** (grip)
- **Kasr Kindler:** **Fire crystal** (barrel)
- **Hell Tinker:** **Return line** (magazine)
- **Ironside Bellona Mk I**, **Magnum Bellona Mk II:** **Raked foregrip** (under-barrel)
- **Kasr Crowbar:** **Underslung shotgun (masterkey)** (under-barrel) · **Bullpup body** (stock) · **One-piece grip** (grip)
- **Kasr Wellspring:** **Trickle charger** (inside the gun)
- **Ironside Stutter:** **Burst cam** (switch) · **Collapsible stock** (stock)
- **Magnum Ruckus:** **Collapsible stock** (stock) · **Knuckle-bow grip** (grip)
- **Solid Quickstep:** **Burst cam** (switch)
- **Ironside Encore:** **The Super V** (action)
- **Ironside Hatpin:** **Integral barrel** (barrel) · **Silenced to the end** (muzzle)
- **Solid Poacher:** **Burst cam** (switch)
- **Solid Ditty:** **Burst limiter** (trigger group)
