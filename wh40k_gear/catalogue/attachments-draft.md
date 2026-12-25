**MERGED into attachments.md/attachments.py, day 52; kept for the record**

# DRAFT for the player's review (day 52); nothing here is in the game until approved.

**REVIEW DONE (the player, day 52): ALL 43 APPROVED** (23 changed: two laser-slot bonuses stack). Being wired into attachments.md and attachments.py.

New parts for the [attachment sheet](attachments.md). **43 parts, numbered 1-43 across the tables:** say "cut 7, change 12".

- **Same slots, fit names and wording as the sheet** ([The rollable list](attachments.md#the-rollable-list)). All are regular parts (sold, and rolled on enemies by rarity once approved). No prices yet: the DM prices what the player keeps.
- **Rarity:** 13 common, 24 uncommon, 6 rare (the sheet's own regular parts run about a quarter common, three fifths uncommon, a sixth rare).
- **Sidearms:** #4, #15, #21, #28 (and #31 for plasma pistols). **Melee:** #35-43.
- **Fits, short:** *pistols* = bolt, las, needle, plasma and stub pistols; *rifles* = autoguns and stub rifles, boltguns, las rifles, needle rifles, plasma guns; *sight guns* = pistols, rifles, SMGs, shotguns and meltaguns (what the holo sight fits).
- **One part a slot** (the sheet's rule): the line under each heading says what already sits in that slot.
- **Nothing for looks:** the free Finish slot takes paint, gilding and charms.
- **No new part this round for:** holster (carry gear since day 52), load (special ammo stays in its own files), the one-gun custom slots (selector, generator, stockmag, tubesel, loader, chamber, biolock, tripod, overdrive, mselector, enhancer), and coil, siderail, counter, breech, bowsight, tracker; melee hone, slot, fuller, bar, material, shape, band, mgrip, strap, rim, balance, throwbal, rig, chguard, point, stand, length, extender. **Shop names that have no rules yet** (laser designator, Mechanicus focusing lens, auto-targeter, heat-sink shroud, overcharge capacitor, high-tolerance motor housing: `pools.json`) were left alone so nothing collides.

## Guns

### Optic

*Already in the slot: reflex, holo, 10x, low-light, combat 3.5x, CQC 1.5x, variable 1-6x / 1-7x / 1-9x, scrap scope, custom long-range scope.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 1 | **Ember-glass sight** | rare | sight guns | sees heat: no darkness or smoke penalty on warm targets; blind to cold ones (servitors, the walking dead, machines); any fire in view (a flamer's gout, a burning body, a melta shot) whites it out: -1 through it that beat | A Mechanicus heat-lens: men glow like coals through the smoke, and a burning drum blots out half the world. |
| 2 | **Deflection-ring sight** | uncommon | rifles, SMGs, shotguns, heavy belt stubbers | aimed shots count a moving target one band slower (running +2 as +1, walking +1 as nothing, abnormally fast +3 as +2); -1 aimed past ~60 m | Munitorum anti-air pattern: wire rings on a post, made for shooting at things that won't stand still. |
| 3 | **Servo-lens sight** | rare | rifles, heavy belt stubbers | +1 aimed at any range, +1 more past ~60 m; no close-range penalty; -1 quick-draw; on a natural 1 it sulks: no bonus until someone spends a beat on the litany of focus | A brass lens-barrel with a whirring focus servo and a small, touchy machine spirit that hates being knocked. |
| 4 | **Glow-bead sights** | common | **Sidearm:** pistols | +1 aimed inside ~15 m in the dark or in smoke (he sees his sights; the darkness penalty on the target still applies); nothing in daylight | Underhive iron sights with a dab of lumin-paint on each post: the poor man's night sight. |

### Mount

*Already in the slot: range-finder sight, offset backup sight, custom range-finder, dual riser mount.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 5 | **Corner-glass periscope** | uncommon | rifles | from full cover (a corner, a parapet) he shoots without peeking out, so there's no window for their 2 shots; but every shot -3 and no hit bonuses in the string; folding the mirror out is the short move | Siege-trench issue: an angled mirror box on the side rail, so a man can shoot over the parapet and keep his head below it. |

### Cheek

*Already in the slot: cheek rest.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 6 | **Leather cheek-weld** | common | autoguns and stub rifles, boltguns, las rifles, shotguns | +1 on aimed shots after the first in a string, at the same target; -1 on swap shots (his face is glued to the stock) | A sweat-dark leather pad laced round the stock; old marksmen swear by it, young ones call it a pillow. |

### Laser

*Already in the slot: laser sight, under-mount lumen, laser and lumen combo, floodbeam lumen, IR, green and blue lasers.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 7 | **Pencil-beam lumen** | common | sight guns, flamers, heavy belt stubbers | no darkness penalty on the one target in the beam, out to ~30 m; he isn't lit up (only someone in the beam's line sees it); can't blind; no help on swap shots | A hive-enforcer's spotlamp ground down to a finger of light: it finds one man and shows nobody where it came from. |

### Trigger

*Already in the slot: match trigger, hair trigger.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 8 | **Pull-and-release sear** | rare | semi-automatics only: las pistols, las rifles, stub pistols, autoguns and stub rifles, needle pistols, needle rifles (not revolvers, pumps, levers, bolt-actions or anything on auto) | fires on the pull and again on the release: +1 shot on every string; +1 recoil; Dirty after ~20 shots, not ~30; doesn't stack with Trigger Finger's extra shots | A heretek's sear, half outlawed on most forge worlds: the gun barks on the squeeze and again on the let-go. |

### Pin

*Already in the slot: pressure-pin safety.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 9 | **Grip-safety lever** | uncommon | pistols, rifles, SMGs, shotguns (where a hair trigger fits) | a lever in the back of the grip: the gun fires only while it's squeezed, so it's never drop-prone (hair trigger or not); -1 on the first shot after a quick-draw | Arbites issue: the gun is dead iron until a hand closes round it. |

### Limiter

*Already in the slot: burst limiter.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 10 | **Heat governor** | uncommon | plasma guns, plasma pistols | strings capped at 2; heat builds 1 per 3 shots, not 1 per 2 | A Mechanicus throttle-cam that won't let the trigger outrun the coils; the tech-priests call it patience, the gunners call it the nanny. |

### Under (under-barrel)

*Already in the slot: ergo, heavy, handstop and lumen foregrips, grip monopod, scrap vertical and V grips, bipod, custom bipod, underslung grenade launcher, masterkey, krak launcher.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 11 | **Underslung igniter spout** | rare | autoguns and stub rifles, boltguns, las rifles | a hand flamer's gout (~6 m line, targets catch fire) as the beat's main thing, no swap; 2 gouts a canister, a beat to change it; -1 aimed | Hive-militia work: a hand flamer's guts strapped under the barrel, its pilot light hissing by the shooter's knuckles. |
| 12 | **Hatch-claw foregrip** | common | rifles, SMGs, shotguns | +2 on STR to force a hatch, door, crate or grate (the claw); no bonus to shots | Voidship boarding issue: a pry bar with a gun bolted on top, or a gun with a pry bar under it, depending who you ask. |

### Bayonet

*Already in the slot: bayonet (fixed), underslung chain-bayonet.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 13 | **Trench spike** | common | autoguns and stub rifles, las rifles | a spear thrust in melee as the bayonet (chains 2; Bayonet Charge), but no +1 to strike first; a thrust that lands gets one armour step further | A triangular Krieg-pattern spike with no edge at all, made to go through a greatcoat and the man in it. |

### Stock

*Already in the slot: tac, light, folding, tube and scrap cushioned stocks, and the custom stocks.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 14 | **Spade stock** | uncommon | autoguns and stub rifles, boltguns, las rifles, shotguns | the butt unfolds into a spade: in loose ground (earth, rubble, ash) a beat of digging makes light cover where he lies, half cover after 3 beats; -1 aimed | Siege-regiment engineers' pattern: the butt is a shovel, because the regiment never stops digging. |
| 15 | **Pistol shoulder-stock** | uncommon | **Sidearm:** pistols | +1 aimed past ~15 m; Handling -1; clipping it on or off is the short move | A folding wire stock that clips to the grip; frontier officers carry one for the shots a pistol was never meant to make. |

### Muzzle

*Already in the slot: standard silencer, heavy suppressor, compensator, muzzle brake, flash hider, sweep emitter, walking plate.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 16 | **Duckbill spreader** | uncommon | shotguns (not sawn-offs) | inside ~10 m a hit also clips one man within ~1 m of the target for half a step (0.5), where his armour doesn't shrug it; -1 more past ~15 m | A flattened steel beak on a riot gun's muzzle, for narrow hab corridors and the crowds packed into them. |
| 17 | **Shot-through dust cap** | common | sight guns but plasma and meltaguns; heavy belt stubbers | capped, the gun can't go Neglected from mud, grit, sand, vacuum or a gale; the first shot blows it off (no penalty); one cap a fight | Munitorum waxed-paper caps in a tin of twenty: the first round blows one off, and the barrel stays clean until it does. |

### Mag

*Already in the slot: extended magazine and packs, pistol drum, tuned and ancient cells, big tanks and canisters, heavy-weapon packs, and the custom mags.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 18 | **Clamped twin magazines** | common | SMGs, autoguns and stub rifles, stub pistols (magazine-fed only) | two loaded magazines clamped together: every second reload (flipping to the other) is half a beat (reload and fire one shot the same beat); Handling -1 | Catachan habit made into a Munitorum part: two mags clamped side by side, so the next one is always under the thumb. |
| 19 | **Crank-dynamo las pack** | uncommon | las pistols, las rifles (not hot-shot guns) | 40 shots, not 45; cranked by hand, a dead pack is back to 10 shots in ~10 minutes, anywhere, no charging station | Guardsmen swear a las pack charges in a campfire; this one has a crank handle instead, and blisters to prove it. |

### Grip

*Already in the slot: weighted grip, and the custom grips (side, pop-lock, skeleton, angled handguard).*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 20 | **Brace-cuff grip** | uncommon | SMGs, autoguns and stub rifles, boltguns, las rifles, shotguns | a cuff locks the gun to his forearm: a long gun fired one-handed (Handling +4, Spin-cock) takes 1 less on every shot; -1 quick-draw | An enforcer's trick from the hive-spires: a leather cuff and a hinge, so the off hand can hold a rope, a door or a wounded man. |
| 21 | **Knuckle-bow grip** | common | **Sidearm:** pistols | a punch with the gun hand hits as rivet knuckles, the pistol still in hand; -1 quick-draw (it snags) | Underhive gang fashion: a brass bow round the grip, for when the slugs run out and the argument doesn't. |

### Sleeve

*Already in the slot: ergo grip sleeve.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 22 | **Ash-weave grip wrap** | uncommon | plasma guns, plasma pistols | an overheat burns him for half a step (0.5), not a full one (the gun's still out of the fight) | Mechanicus heat-cloth wound round a plasma grip; it smells of scorched wool after every fight. |

### Handguard

*Already in the slot: skeleton handguard.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 23 | **Rail-clad handguard** | uncommon | SMGs, autoguns and stub rifles, boltguns, las rifles, shotguns | a second laser-slot part fits on its side rail (a laser and a lumen, say); their bonuses stack (the player, day 52); Handling -1 | A Munitorum handguard bristling with rails: the quartermaster's answer to "where does the lumen go?" |

### Saddle

*Already in the slot: rifle round sleeve, shotgun shell sleeve.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 24 | **Dart-quiver saddle** | uncommon | needle rifles | holds 6 darts of a second load: switching the gun to them (or back) is the short move | A tight row of glass darts along the stock, so the hunter can change poison without changing guns. |

### Barrel

*Already in the slot: custom barrel, long shotgun barrel, reinforced mortar barrel, sprayer barrel, and the custom barrels (shot accelerator, full-barrel suppressor and the rest).*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 25 | **Quick-change barrel and spare** | uncommon | heavy belt stubbers; autoguns and stub rifles (light machine guns only) | once a fight, swapping in the cool spare (the beat's main thing) clears Dirty and any heat | Munitorum heavy-weapons pattern: a latch, a spare barrel in a canvas tube and a pair of heat-mitts for the loader. |

### Action

*Already in the slot: repeater crystal, las auto-fire crystal, and the custom actions.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 26 | **Polished pump action** | common | shotguns (pumps only) | Slam jams only on a natural 3 or below, not 5 or below | The forend rails stoned glass-smooth and greased, so the pump runs like a well-kept lift piston. |

### Bolt

*Already in the slot: the custom buffer spring and new bolt (SMG), light reciprocating parts (heavy belt stubber).*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 27 | **Hydraulic recoil buffer** | uncommon | bolt pistols, boltguns | the STR it needs is 10 less (a boltgun 20, a bolt pistol 10); Handling -1 | An oil-filled piston from a Munitorum workshop, for bolters handed to men who were never meant to carry them. |

### Slide

*Already in the slot: the custom lightened slide (autopistols).*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 28 | **Racking hook** | common | **Sidearm:** stub pistols (autopistols and stub automatics, not revolvers), bolt pistols | clearing a jam is half a beat, one-handed (clear and fire one shot the same beat), not the whole beat | A square-backed rear sight filed by a hive-ganger, so the pistol can be racked off a boot heel with one bleeding hand. |

### Igniter

*Already in the slot: the custom tuned igniter.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 29 | **Jet-needle igniter** | uncommon | flamers, hand flamers | a tight jet: reaches half as far again, but catches only the first body in the line | A narrow-throat refinery nozzle made to reach down pipes and vents, and the men hiding in them. |

### Feeder

*Already in the slot: the custom open-bolt feeder.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 30 | **Feed chute and link guide** | uncommon | heavy belt stubbers (belt-fed) | with a loader beside him, the loader links on the next belt: the gunner's reload costs him no beat (it's the loader's main thing) | A flexible steel chute and a link clip: the gun team's second man joins the belts while the first keeps firing. |

### Vent

*Already in the slot: the custom third vent channel.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 31 | **Coolant bulb** | uncommon | plasma guns, plasma pistols | once a fight, a squeeze drops heat to 0 (the short move); refilled between fights | A rubbered bulb of Mechanicus coolant on a screw cap: one hiss, one cold coil, one prayer of thanks. |

### Arc

*Already in the slot: the custom arc calculator.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 32 | **Aiming stakes and bubble level** | common | mortars | the first round at a new spot is -1, not -2; resetting the stakes is a beat each time the mortar moves | Two painted stakes, a spirit level and a dog-eared range card: how the Munitorum trained mortar crews before cogitators. |

### String (bows)

*Already in the slot: heavy bowstring.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 33 | **Hive-silk bowstring** | uncommon | bows (not crossbows or the Condemnor) | +1 arrow to every string; the -2 starts 10 m sooner | Spun from hive-spider silk in the underhive mills: it snaps back faster than gut and carries less far. |

### Tape (needs no slot)

*Already here: taped flashlight. Tape goes on anything, even a gun with no slots; one taped thing a gun.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 34 | **Taped knife** | common | any long gun, slots or not: autoguns and stub rifles, boltguns, las rifles, shotguns, SMGs (not with a bayonet fixed) | a thrust in melee: chains 1, at -1; no Bayonet Charge; works loose on a natural 1 (half a beat to re-tape) | A combat knife and half a roll of tape: a bayonet for guns that never had a lug, and won't have one tomorrow either. |

## Melee

### Field (power weapons)

*Already in the slot: power weapon tuning kit, tuned field.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 35 | **Field-trim governor** | uncommon | power weapons | only swings that land draw on the cell (misses, blocks and parries are free); the field never fully blooms: no Field Burst | A Mechanicus trimmer that lets the field bloom only at the instant of impact; the tech-priests call it thrift. |

### Spikes (shields)

*Already in the slot: spiked shield.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 36 | **Shock boss** | uncommon | shields | a shield bash that lands stuns: -2 on their next roll; 6 charges a fight | Arbites riot pattern: a capacitor plate in the shield's boss that kicks like a shock maul. |

### Haft

*Already in the slot: skeletonized haft, shortened haft.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 37 | **Plasteel-sleeved haft** | uncommon | blades, blunt weapons, power weapons (hafted only: axes, hammers, maces, mauls, picks, glaives) | a chain weapon can't Saw Lock it (the teeth skid off); Handling -1 | A plasteel tube shrunk onto the haft: the Munitorum's answer to chainswords biting through good wood. |

### Motor (chain weapons)

*Already in the slot: the custom better motor.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 38 | **Overbored motor** | uncommon | chain weapons | +2 on Saw Lock's STR contest; the scream carries: everyone within ~100 m knows where he is; Handling -1 | A ganger's chain motor bored out and fed racing promethium: it screams like a gutted grox, and it pulls. |

### Guard (hilt)

*Already in the slot: basket hilt, wide hilt.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 39 | **Catching quillons** | uncommon | blades, power weapons (swords, sabres, cutlasses, rapiers, jians) | a parry with it by 5 or more traps their weapon and twists it away (it lands ~2 m off); Handling -1 | Forward-swept prongs that trap a blade in the parry; spire duellists call it rude, and use it anyway. |

### Edge

*Already in the slot: serrated edge, 10-degree edge.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 40 | **Mono-ground edge** | rare | blades | a hit gets through one armour step further; a natural 1-2 on a parry with it chips the edge: no bonus until a smith regrinds it (a day) | Ground on a Mechanicus wheel to an edge a molecule thin; it slides through flak as if it isn't there, until it meets something harder. |

### Head (blunt weapons)

*Already in the slot: flanged head, scrap spikes, ceramite-capped head, weighted head.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 41 | **Hooked beak** | uncommon | blunt weapons (hammers, maces, picks, morning stars; not clubs or batons) | the swing after any block (his or theirs) ignores the defender's shield bonus; Handling -1 | A curved spike on the back of the head, for hooking a shield rim and pulling the man behind it onto the next blow. |

### Pommel

*Already in the slot: counterweight pommel, spiked pommel, chain-linked cord.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 42 | **Hollow pommel** | common | blades, blunt weapons, power weapons (one-handed, with a pommel; not gloves, fists or knuckles) | a screw-cap cache for a stimm, one dose or anything that size: +2 to keep it hidden in a search; a stimm from it needs no bag | A smuggler's trick from the hive docks: the pommel unscrews, and what's inside never turns up in a pat-down. |

### Regulator (psyker staffs)

*Already in the slot: staff regulator.*

| # | Name | Rarity | Fits | Effect | Flavour |
| --- | --- | --- | --- | --- | --- |
| 43 | **Hexagrammic wire-wrap** | rare | psyker staffs | the staff's Perils trigger is one smaller (1-3 becomes 1-2); every quick power -1 (the wire chokes those too) | Silver wire wound in warding hexagrams down the staff; it chokes the warp a little, both ways. |
