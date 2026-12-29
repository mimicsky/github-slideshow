# Orks

**Their guns' accuracy, Handling and range:** [guns.md](../catalogue/guns.md), Relic and alien guns (day 60).

(The player, Ash on Ostrava day 55: 'I wanna add orks'; the numbers are the DM's.) The seventh **league**: greenskins, big,
loud and happy to be here. They fight because they love it. Rolled with `../roll_enemy.py ork COUNT [WEALTH]`; wealth with
`../roll_enemy.py wealth ork` (the same bands as cultists). **Poor column** (x4-5: codex Part 8, Enemy numbers and tactics), **but one in four of the count is a
gretchin** (below), so an ork force has about the same HP as a cult's.
Their guns and blades: [catalogue, Ork gear](../catalogue/ork.md).

## How the league works

- **Big and hard to put down: 60 HP** (Fine 41-60, then the usual states). A **Nob** (their leaders, commanders, icon
  bearers) and a **brute: 70**. A **gretchin: 20.**
- **Strong: STR 35-55, DEX 10-25.** From STR 50 they have Strength behind the blow (codex Part 8, Armour).
- **Can't shoot straight: -2 on every shot past ~20 m** (a few guns are spared: catalogue ork.md). They make up for it in noise. Guns are **Dirty**.
- **They never reload (the player, day 55): the Waaagh! does it.** Nothing runs dry, so there's no gap to rush them in (catalogue ork.md).
- **Waaagh! Once a fight,** when a Nob bellows for it: **that beat every ork who can hear moves twice, straight at the
  enemy, and has +2 in melee.** Put the Nobs Down first and it never comes.
- **Brave in a crowd: no break check while 10 or more orks (gretchin don't count) are still up.** Under 10, the ordinary check, but **orks don't
  surrender: 1-10 they run, 11-20 they fight on.**
- **The boss is Down: a d6. 1-3** the rest **brawl over who's boss now** and lose the next beat; **4-6** the next biggest
  already has the job.
- **You can't talk them down. You can challenge them.** Persuasion does nothing. **A loud enough challenge to a Nob: a d6,
  1-4 he takes it,** and the mob stops to watch: nobody joins in until one of the two is Down (or someone cheats).
- **No vox and no vox man.** Nothing to jam, nothing to listen to. Help comes only if the fight's complication says so.
- **Loot:** they pay in teef, no use in a human market; what they took off the dead is real (**coin d20 Thrones**, the poor
  row). **Ork guns only work for orks:** in anyone else's hands they're dead metal (the catalogue page).
- **Tactics:** forward. The shooty ones make noise, the choppy ones run in under it, the Nobs shove from behind. The clever
  ones (Kommandos, a Kunnin' Nob) are the dangerous ones, because nobody expects them.
- **Looks:** green hide like old leather, tusks, red eyes, a jaw like a bucket. Iron plates, checks, glyphs, trophies wired on.
  They laugh when they're hit.

## How they got here

(The player, day 55: orks can be on a world every way there is, and **unlike the bugs, you might not know.** The numbers are the DM's.) The sector roll picks with a d6; the story beats the die.

| d6 | How | What's there | What people know |
| --- | --- | --- | --- |
| **1-2** | **Wild** | **Caveman orks.** An old war was fought here, or a ship left some behind, and the spores grew. Years later they walk out of the woods: a tribe in the caves, no ships, no Meks | **Nobody knows** (hidden: the DM notes). Missing herders, a farm pulled apart, drums at night |
| **3-5** | **Invasion** | A Waaagh! come down from orbit, with a clan, vehicles and Roks | **Everyone.** It's in the briefing |
| **6** | **Ork home** | They live here and have for a long time. Scrap towns, slaves, a boss, and a landed Rok in the middle of it | **Everyone.** It's on the charts, and ships go round it |

- **Wild orks:** `../roll_enemy.py ork COUNT wild`. The same orks (60 HP, STR 35-55) with **spears, cleavers and hides,** a Slugga here and there, squigs and a Weirdboy. No clan, no Mek, no vehicles: light = two Squig riders, APC = four, tank = **a Squiggoth** (bosses.md).
  They're not a special team: the ordinary ork rules on breaking.
- **A wild tribe is smaller: x3, not x4-5** (small 6, kill-team 21, regular 45, whole-Light 57), one in four still a gretchin (`size_force.py MISSION wildork`).
- **They know the ground, so they ambush. They start hidden,** and the Light lose their first beat if nobody spots them (Perception vs 13; drums, smoke and the smell all give them away). **But an ork can't help bellowing first: it's sprung at ~40 m, never closer.**
- **The clue is an old war.** Someone who looks in a world's records for one finds it. No roll, they only have to look.
- **Left alone, they grow:** first a farm, then a village, then a boss gets the tribes together and it isn't a secret any more.
- **Burn the dead.** After any ork fight, bodies left lying seed the ground, and in a few years there are wild orks. Fire settles it.
- **An ally on the card who's here for the orks means people know,** so it isn't the wild kind.

**The test (NOT CANON, day 55; the ork test's seven of the Light, 400 fights a line, the DM's script):**

| Wild orks | The Light wins | Of our 7 put Down |
| --- | --- | --- |
| 28, seen coming, 40 m | 100% | 0.1 |
| **21, they ambush at 40 m** | **92%** | **2.3** |
| 24, they ambush at 40 m | 80% | 3.2 |
| 28, they ambush at 40 m | 46% | 5.4 |
| 28, they ambush at 20 m | 1% | 7.0 |

The first draft was the last line: hidden, full size and any distance. That's why they're x3 and why they bellow first. Roks, squig riders and the Squiggoth weren't in it.

### Roks

**An asteroid, hollowed out, with engines and guns bolted on. Some are kilometres across.** It can't cross the warp by itself; something bigger brings it. **They crash it on purpose,** and where it lands it's a fort.

- **One comes down near you:** a light in the sky that gets bigger. **d6 + 2 beats of warning,** then a d6 for how close: **1-2 near (~300 m):** DEX vs 13, or knocked flat, 2d6 + 5 and a beat lost. **3-6 far (~1 km):** the ground jumps, and everyone is -2 for a beat.
- **Then it opens, d6 minutes later.** The first wave is a kill-team fight's worth, with a regular battle's worth behind it. Its own guns and walls are nothing to fight from outside: **get in and set charges, or be gone before the door drops.**
- **One goes for a ship** (their favourite trick): the auspex sees it **d6 x 10 minutes** out. The pilot rolls **d20 + his DEX against 13** to get clear. **Missed by 1-4: clipped and hooked,** and a kill-team fight's worth of orks comes aboard. **Missed by 5 or more: rammed.** The hull's open and there are **d6 x 5 minutes** to get everyone off.
  A warship can take the hit. **A docked ship with nobody at the helm can't dodge.**

## Pockets

(The player asked for them, day 55; the table is the DM's.) **One d12 an ork, after his gear, as anyone's random item** (the codex, Random item): **the die gives the type, the DM picks the thing.** The examples are only examples.

| d12 | Type | For example |
| --- | --- | --- |
| 1 | Shiny junk | a door handle, a cracked lens, a spoon he thinks is a weapon |
| 2 | Trophy | a trooper's tags, a helmet badge, a finger with the ring still on |
| 3 | Bitz | cogs, wire, half a machine. Real salvage |
| 4 | Someone else's rounds | a las pack, a box of autogun rounds. **They work in our guns** |
| 5 | Teef | a bag of them, and a few looted Thrones |
| 6 | Loot | a watch, a gold tooth, an officer's ring |
| 7 | Heirloom | a dead sergeant's knife, a famous warboss's tooth |
| 8 | Consumable | fungus beer, a dok's needle. **A human who tries it: CON vs 13, or he's sick, -1 till he's slept** |
| 9 | Trinket or tool | a hammer, dice made of knuckles, a whistle nobody can stand |
| 10 | Story info | a map or a letter off a body. He can't read it. Threads already in play only |
| 11 | Food: one portion | a squig (alive), a lump of fungus. **Cook it and it's only meat** |
| 12 | Food: two portions | two squigs, now fighting each other |

## Squads

**(The player, day 55.) One specialist at most for every full 5 orks, and he runs that 5 as his squad:** him and four Boyz. 20 orks, 4 squads,
up to 4 specialists. **Not guaranteed:** each ork in the five rolls the usual d20, the first 16+ is the specialist, any more are Boyz.
Orks left over (under 5) have none. Gretchin don't count. A clan's class units take the squad's one place too.

- **The squad does his job with him:** a Tankbusta's Boyz go for the vehicle, a Kommando's Boyz creep (badly), a Nob's Boyz charge.
- **He's Down: that squad rolls the boss's d6** (above): 1-3 they lose the next beat arguing, 4-6 the biggest Boy takes over.
- **No specialist:** five Boyz going where the noise is.

## The classes

(The player's list, day 55; the numbers are the DM's.) **Each class has its own armour and always wears it.** An ork specialist always has
his class's kit. "Role" is what the roller calls him and the page he plays by ([roles.md](roles.md)). Armour: [catalogue](../catalogue/ork.md#ork-armour-drafted-for-the-player-day-55).

| Class | Role | HP | Armour (AL) | Carries | What he does |
| --- | --- | --- | --- | --- | --- |
| **Boy** | grunt | 60 | rolls it | rolls it | **Nothing special (the player)** |
| **Warboss** | boss | 90 | **Mega Armour (7)** | Power Klaw or 'Uge Choppa, Heavy Shoota | [bosses.md, Orks](bosses.md#orks). Waaagh! twice, always takes a challenge |
| **Nob** | leader | 70 | **'Eavy Armour (6)** | Big Choppa, Kustom Shoota, now and then a Power Klaw | +1 to his Boyz. Calls the Waaagh! |
| **Meganob** | leader (rare) | 70 | **Mega Armour (7)** | Power Klaw and Kustom Shoota, or a Killsaw | A Nob who walks through fire. **~10 m a beat, never runs** |
| **Mekboy** | tech-adept | 60 | **'Eavy Plates (4)** | a dakka turret, a Mega-blasta or a force field | **The field:** as a refractor, everyone within ~5 m of him. Fixes a vehicle 1 hull point a beat |
| **Painboy** | medic | 60 | **Studded 'Ide (2)** | 'Urty Syringe, saw-cleaver, rarely a Power Klaw | A patch gives 10 HP, **and a d6 1 takes 10.** The syringe: a hit and CON 13 or sickened |
| **Weirdboy** | psyker | 60 | **'Ide an' Rags (0)** | copper staff | **+1 to his powers for every 10 orks up; Perils on 1-5.** Going Down with 20+ up, his head bursts: ~5 m, 2d6 + 3 |
| **Runtherd** | beast handler | 60 | **Flak 'Ide (3)** | Grabba Stikk or Grot-Prod | **4 squig hounds or 10 gretchin,** and always **one swarm of snotlings.** Down, they all scatter |
| **Kommando** | infiltrator | 60 | **Studded 'Ide (2)**, painted | silenced Slugga and Stabba, Big Choppa and Stun Bomb, or a Scoped Big Shoota | **The only quiet orks.** No -2 past ~20 m |
| **Stormboy** | jumper | 60 | **Studded 'Ide (2)**, a uniform | rokkit pack, Choppa, Slugga | Jumps into melee. **A natural 1 and the pack goes off:** 10 HP, he lands anywhere |
| **Burna Boy** | flamer | 60 | **Flak 'Ide (3)** and a mask | Burna | Never runs out. **Fire can't set him alight** |
| **Tankbusta** | demolitions | 60 | **'Eavy Plates (4)** | Rokkit Launcha, a Tankhammer or 2 bomb squigs | Goes for the biggest vehicle, whatever else is happening |
| **Flash Git** | plasma gunner | 70 | **'Eavy Armour (6)**, gold on it | Snazzgun with a gitfinda | **No -2 past ~20 m.** Shoots whoever looks most important |
| **Beast Snagga Boy** | beast snagga | 60 | **Flak 'Ide (3)**, monster hide | Choppa and Slugga, a harpoon (Stikka) or a Thump Gun | **No Hurt or Badly hurt penalty. +2 against anything bigger than a man** (vehicles, Ogryns, monsters, a mount) |

**The rest of the mob** (not on the player's list; kept so every role has someone in it):

- **'Eavy Armour (6):** the **Kunnin' Nob** (commander, 70 HP: **one order a beat, and a d6 1-2 the ork does what he likes**), the **Banner Nob**
  (icon bearer, 70 HP), the **'Ard Boy** (bodyguard: a door for a shield, takes hits for the Nob, and grins).
- **'Eavy Plates (4):** the **Skarboy** (brute, 70 HP, skin: flak).
- **Studded 'Ide (2):** the **Deffkopta pilot** (a light vehicle if the ground suits it: vehicles.md).
- **Boyz with a special gun, who roll armour like any Boy:** the **Stikkbomma** (grenadier: throws two a beat, the second -2), the **Heavy
  Shoota Boy** and the **Loota** (heavy gunners: won't take cover while firing), the **Mega-blasta Boy,** the **Two-gun Boy,** the **Lobba krew** (three
  gretchin and a tube, counts as one ork; first round at a new spot is -4).

**Orks have no** snipers, vox men, assassins, blademasters, chem-doctors, veterans or bomb zealots.

### Gretchin

Waist-high, sneaky, cowardly, and cleverer than the orks who kick them. **One in four of any ork force.** They do the work, crew the
big guns and go in first when somebody has to find the mines.

- **20 HP, no state penalties, DEX +2, no armour (AL 0).** STR 10.
- **Grot Blasta:** a pistol that's mostly rust: AP 1, 2d6 + 2, 2 shots, no -2 past ~20 m (they aim). Or a knife (AP 4, 2d6 + 1).
- **They hide first.** In cover they're -2 to hit.
- **They steal:** anything dropped near one is gone next beat.
- **They run when their Runtherd is Down,** or when half of them are. They'll surrender, and they talk.

### Snotlings

Knee-high, not very bright, delighted by everything. **Not soldiers: they come with a Runtherd, one swarm each, on top of the count.**

- **A swarm is about ten of them: 20 HP for the lot, AL 0.** ~10 m a beat.
- **They pile on.** No damage through any armour (AP 0, 2d6 on bare skin). **Anyone they reach is -2 on everything and can't sprint** till they're
  off: they're in his boots, up his back, pulling his pins.
- **A shot or a cut only gets one or two (5 HP). A blast, a flame or a kick (your move, STR) clears them.**
- **On a d6 of 1 each beat, they find something shinier** and leave.

**Squigs:** a mouth on legs. A **hound** is 20 HP, ~30 m a beat, bites as a light melee weapon and hangs on (the pinned rule:
roles.md, Beast handler). A **bomb squig** is 10 HP, runs ~30 m a beat at the nearest vehicle or crowd and goes off as a krak.
An **angry squig in a sack** lands on someone and costs them their next beat unless they make a DEX dodge vs 13.

## The clans (special teams)

2d20 of 31+, or `team=NAME`. Every clan has the usual special-team bonuses and **never breaks.**

### The Goffs
`team=goffs`. The biggest and the meanest. **75 in 100 roll melee.**
- **Look:** black and white checks, bull horns, no colours ("colours is for gits").
- **Units:** Skarboy, 'Ard Boy. **Tactics:** a wall of black iron walking at you. They don't stop to shoot.

### The Evil Sunz
`team="evil sunz"`. Speed freeks. Red ones go faster.
- **Look:** red everything, goggles, a grinning sun.
- **Units:** Warbiker (**light vehicle, hull 2, ~60 m a beat; the rider can be shot off it**), speed freek. **Tactics:** never still.
  They circle, throw fire, and run people over. **Any fight in the open has at least one light vehicle on top of the d6.**

### The Bad Moons
`team="bad moons"`. The rich ones: their teef grow fast. **Gear rolls one wealth level richer.**
- **Look:** yellow and black, gold teef, the shiniest guns on the field.
- **Units:** Flash Git, ammo runt (a gretchin; **while it's up its Flash Git has +1 on his shots**). **Tactics:** the only orks who'd rather
  shoot. Expect heavy fire at bad angles.

### The Deathskulls
`team=deathskulls`. Thieves and looters. Blue is lucky.
- **Look:** blue face paint, other people's gear.
- **Units:** Loota (deffgun), scrap-picker. **Tactics:** they want your stuff more than your life. **They stop to strip the Down**,
  and they go for whatever is worth the most: a vehicle, a heavy gun, the Light's packs.

### The Snakebites
`team=snakebites`. The old ways: no tanks, no gubbinz, big animals. **75 in 100 roll melee.**
- **Look:** hides, bones, snake tattoos, war paint.
- **Units:** Squig rider (**the squig: 40 HP, ~40 m a beat, bites as a heavy melee weapon; the rider fights too**), Beast Snagga.
  **Tactics:** hunters. They go for the biggest thing on the field and tell stories about it after. **No vehicles: a second
  Runtherd pack instead.**

### The Blood Axes
`team="blood axes"`. They copy the Guard: ranks, camouflage, even a plan. The other clans don't trust them.
- **Look:** badly painted camouflage, stolen Guard helmets, medals they gave themselves.
- **Units:** Kommando, Kaptin's Boy. **Tactics:** cover, flanks, retreats ("it's not runnin', it's kunnin'"). **They use cover and
  their Kunnin' Nob's orders always work.** They'll even make a deal, and then break it.

### The Freebooterz
`team=freebooterz`. Pirate orks from every clan. **The Maelstrom's orks are mostly these.**
- **Look:** tricorns, eyepatches, coats too small, skulls on everything.
- **Units:** boarding Boy, hired Flash Git. **Tactics:** they come for loot, off a ship. **The one ork band that can be paid:** a big
  enough bribe buys one fight (Tamsin's Intimidation or Deception, never Persuasion), till they spend it.

## Vehicles and bosses

- **Vehicles** (vehicles.md; the d6 by mission type): light = warbikes, a buggy, a deffkopta, a deff dread (a Sentinel on
  foot, ~20 m a beat, two klaws: power weapons); APC = a trukk (hull 4, open top, carries 10); tank = a battlewagon.
- **Bosses:** the Warboss, the Squiggoth (bosses.md, Orks).
