# What goes where, and how it looks there

Read this before writing a spec and again before calling a gun done. `assets/how-it-looks.png` is one finished gun (the Magnum Leech) in each place he can see: open it and hold yours next to it. The scripts write most of this; you write the words.

1. [The card, box by box](#1-the-card-box-by-box)
2. [The description](#2-the-description)
3. [Attachments on the card](#3-attachments-on-the-card)
4. [A part's own card](#4-a-parts-own-card)
5. [Every place it goes](#5-every-place-it-goes)
6. [The new guns page](#6-the-new-guns-page)
7. [One gun, start to finish](#7-one-gun-start-to-finish)
8. [Last look](#8-last-look)

## 1. The card, box by box
Top to bottom, in this order. Nothing gets added, dropped or moved: he reads a lot of these, and he looks for the same thing in the same place.

| Box | What goes in | Like this | Not like this |
|---|---|---|---|
| **Name** | The bullet's word, then its own word | Magnum Leech | Leech · Heavy stub pistol, 'Magnum Leech' pattern |
| **Red line** | What it's based on, then the game | Crimson, Destiny 2 · Taurus Judge (player made) · Player made · Warhammer 40k | after the Crimson |
| **Gray, beside it** | What kind of gun, two to four words | Heavy stub pistol, burst · Marksman rifle, bullpup | A sidearm for cultists |
| **AP** | The base round's, bare. If it changes: each one in order | 2 · 5 close, 1 far · 3, 5, 7 | AP 2 |
| **Damage** | The base round's own dice | 2d6 + 5 | 2d6+5 (+2 up close) |
| **Accuracy** | HP on every hit, -2 to +3 | +1 HP · 0 · -2 HP · a blast | +1 on aimed shots |
| **Handling** | The bare gun's | -1 · 0 · +2 | -2, or -1 with the short body |
| **Range** | How far it shoots true | 60 m · 15 m, nothing past 25 m | -2 past ~60 m |
| **Recoil** | The bare gun's real number | 3 · none · 3 braced, 4 moving | 3, 2 with the grip |
| **Shots** | The most in one string | 3 · 2 bursts · 6, then 9, then 12 | Strings of 3 |
| **Magazine** | How many, then the ammo's name | 12 Heavy stub · 45 Las · 5 Grenades, in a magazine · 120 Hot-shot, backpack | 12 · 12 rounds |
| **Rarity and price** | Common, Uncommon or Rare, then Thrones | Uncommon, 500 Thrones | 5 TV |
| **Description** | What it looks like and what it is. No numbers | | |
| **How it shoots** | See below: its own highlighted block | | |
| **On it for good** | Its permanent parts, one block each (below). Then the script adds them up: 'With it on: recoil 2.' | | |
| **Open slots** | How many, then their names. The script works these out: never type them | Open slots, 7: Optic, laser, muzzle ... | |
| **Best use** | One line on when you'd want it. No period (the page adds it) | Rooms, stairs and doorways | Good at close range because of its high fire rate. |
| **Who carries it** | Leagues or a job, plain words | Pirates, traitors, elites · Heavy gunners | traitor_elite |

**The ammo names:** Stub, Heavy stub, Auto, Heavy auto, Heavy belt, Shells, Las, Hot-shot, Bolt, Plasma, Melta, Grenades, Missiles, Darts.

**What it should cost** (Thrones; the middle one's normal; 1 TV = 100):

| | Common | Uncommon | Rare |
|---|---|---|---|
| Pistols | 25, **75**, 300 | 100, **300**, 600 | 600, **1,200**, 2,000 |
| SMGs | 100, **150**, 200 | 200, **400**, 600 | 500, **900**, 1,200 |
| Shotguns | 75, **125**, 200 | 100, **300**, 500 | 400, **700**, 1,200 |
| Autoguns | 100, **150**, 250 | 200, **325**, 700 | 700, **1,000**, 2,000 |
| Battle and sniper rifles | 100, **125**, 150 | 300, **700**, 1,800 | 700, **1,600**, 4,500 |
| Las and hellguns | 100, **150**, 150 | 150, **400**, 600 | 400, **950**, 3,000 |
| Heavy weapons, launchers | 400, **450**, 500 | 200, **600**, 1,200 | 600, **2,000**, 4,500 |

## 2. The description, and How it shoots
**One format for the whole book** (the player, day 60: 'combine the two and clean it up'; the cards used to be done three ways): the look in plain text, then **everything it does in highlighted blocks,** then its attachments the same way, best use, who carries it. No 'Read the rest', nothing hidden, and nothing said in two places. Guns, blades, parts and gear all the same (`h` in the page's data: `[["How it shoots", "..."], ["Loud", "..."]]`). `audit.py` checks it.

1 to 3 go in the description, 4 goes in **How it shoots**; about 60 to 100 words in all. If it's longer, something's being said twice.

1. **What it looks like,** off the real gun's picture: "A heavy stub pistol platform in plain steel, with a long, curved knife built in under the barrel." What it started as, its shape, then the one odd thing you'd remember. Always the factory gun: plain black or plain gray, no paint, tape, crests, stickers or wear (`how-it-looks.png` is from before that rule).
2. **Its one line** (short, no numbers): "It drinks." · "Every hit comes apart."
3. **A god's gun says so:** "Khorne's gun. The Inquisition burns it, and whoever's holding it."
4. **How it shoots differently, and why:** "There's not much barrel in it." The reason goes here; the number's in its box. STR, how it loads, what's odd about it. Leave out anything a box or an attachment already says.

Words: *he* is whoever's holding it. Contractions. American spelling (armor, gray, color). `~35 m`, `+1 on aimed shots`, `Handling -1`, `AP 5`. **No lore,** no "tactical", no "perfect for". A normal person should be able to picture it and then use it.

## 3. Attachments on the card
Only what's built in for good, one block each, and the script writes the line round it:

> **Attachment: Under-grip blade** (bayonet). A light blade under the hand: after a string he gets one swing with it, at -1, at somebody right in front of him.

- What it does, then the numbers. A god's part also says *heretical* and whose.
- The rule reads right on **any** gun, so it never talks about this one.
- **The gun's own shape** (Bullpup body, One-piece stock, a drum) gets a block too, because it closes a slot, but it's not an attachment and the card doesn't call it one:

> **Part of the gun: Open jaws** (muzzle). The slabs stick out past the barrel: nothing fits on the end.

- **Every closed slot has a block that says why.** He should never have to guess where a slot went.

## 4. A part's own card
Same page, chapter "Gun parts".

| Box | Like this |
|---|---|
| Name | Raked foregrip |
| Gray line | *(shop part: nothing)* · Custom, never sold: found or built |
| Goes on | Under the barrel |
| Fits | SMGs, autoguns and stub rifles, shotguns |
| Rarity and price | Uncommon, 150 Thrones |
| Description | What it looks like and why it works, one or two sentences |
| **What it does** (highlighted) | Recoil -1; -1 on quick-draws. |
| Gray line | Comes on the Ironside Bellona Mk I, for good. |

## 5. Every place it goes
`gun.py add` writes 1 to 9 and tests them (`build.py` finishes 9). `gun.py page` does 10; 11 to 13 are yours. Check them all the same: a gun that's on the page but on no enemy never turns up.

| # | Place | What goes there | How it looks |
|---|---|---|---|
| 1 | `catalogue/stub.md` (or las, heavy, explosives, bolt, plasma, bows, scrap) | A heading and the whole entry: the DM's rules text | `### Submachine gun, 'Magnum Bellona Mk II' long pattern`, then `**name** (uncommon, 5 TV; after the Enyo-D in Destiny 2; ...). **Look:** ... **Built in, for good:** ...` |
| 2 | `catalogue/README.md` | One index line | `- [Submachine gun, 'Magnum Bellona Mk II' long pattern](stub.md#...) (Enyo-D, Destiny 2; day 60)` |
| 3 | `catalogue/origins.md` | One row: where it's from | `\| Magnum Bellona Mk II \| Enyo-D, Destiny 2 \|` |
| 4 | `attachments.py`, `PERMANENT` | The parts it comes with | `"Magnum Bellona Mk II": ["rakedfg"],` |
| 4b | `attachments.py`, `HOW` and `NEVER` | Only if it isn't a plain magazine-fed gun, or a new part is nonsense on some kind of gun | `"wheel": r"revolver..."` |
| 5 | `attachments.py`, list `A` | **New parts only:** the roller hands these out | `("rakedfg", "Raked foregrip", "U", "under", {...}, None, None, 0, "recoil -1; -1 on quick-draws", ...)` |
| 6 | `catalogue/attachments.md` | New part: a table row and a bullet with its reason. Every gun: its "built in" bullet, and its name on the part's "Comes on the ..." | `- **Magnum Bellona Mk II:** **Raked foregrip** (under-barrel)` |
| 7 | `enemies.json` (by league), or `role_weapons.py` and `bestiary/roles.md` (by job) | Name and rarity letter: who turns up with it | `["Submachine gun, 'Magnum Bellona Mk II' long pattern", "U"]` |
| 8 | `pools.json` | What the shops and loot rolls have: name with a one-line summary, price in TV, kind, rarity, who sells it. A custom part doesn't go here | `"... long pattern (heavy stub; a raked foregrip; strings of 6; Handling -1; good to ~60 m)", "tv": 5, "cat": "stub", "rarity": "U", "sellers": "MBF"` |
| 9 | `team-manual/weapons.json`, then `build.py` | The workbench: name, kind, boxes, description, and shop prices for new parts | the red card with the dots |
| 10 | **The armory book** (the page) | The card | section 1 |
| 11 | **The new guns page** | The card, with "What changed" if it was fixed | section 6 |
| 12 | `dm-calls.md` | Only if he ruled something | `- **CALL: ...** Keywords: ...` |
| 13 | The campaign sheet | Only if somebody in the Light carries it | their Full kit row |

- **By league** (`who`): cultist, raider, pirate, traitor, traitor_elite. Most pistols, SMGs, shotguns and rifles, sniper rifles too. Commoners and orks don't get new guns unless he says so. A god's gun: cultist and traitor.
- **By job** (`roles`): heavy gunner, grenadier, flamer, plasma gunner, gunslinger, breacher, demolitions and so on (`python3 -B -c "import role_weapons as R; print(list(R.ROLE_WEAPONS))"` from `wh40k_gear`). Heavy guns, launchers and flamers.
- **Sellers:** M Munitorum · B black market · F Free Traders · A Mechanicus · E Ecclesiarchy. Common and uncommon: MBF. Rare: BF. A god's gun: B.
- **Kinds** (`cat`): stub (every bullet gun and shotgun), las, heavy, launcher, bolt, plasma, flame, melta, bow, mod (parts).

## 6. The new guns page
His reading list. It opens on what he asked about, one tab for each sort of change, with a count on it. A new batch replaces the last one.

- **Rebuilt:** the full card, with a dark red **What changed** box right under the name. Say what's different *in play*, with before and after if a number moved, and which slot it cost him. The new attachment gets a red bar and "new on this gun".
  - Good: "It's a bullpup now, and the light stock's gone. Handling goes from +3 to +2. A fresh magazine always takes the main thing."
  - Bad: "Updated to match source material." · "Added c_gripblade."
- **Brand new:** the full card and nothing else, then the cards of any new parts.
- **New look, new names, based on:** one line at the top saying it shoots the same. Names are a plain list: new name on the left, "was ..." on the right.

## 7. One gun, start to finish
What he sees for a finished one:

> **Magnum Leech**
> **Crimson, Destiny 2** · Heavy stub pistol, burst
> AP 2 | Damage 2d6 + 5 | Accuracy 0
> Handling 0 | Range 30 m | Recoil 3
> Shots 2 bursts | Magazine 12 Heavy stub | Rare, 1,500 Thrones
>
> A heavy stub pistol platform turned into a showpiece: silver, with curling patterns cut into every inch of it, gold round the muzzle and the trigger, a pale bone grip, and a long, curved knife under the barrel. It drinks. Khorne's gun. The Inquisition burns it, and whoever's holding it. Every pull is a burst of 3, one roll; a solid hit rolls its damage twice.
>
> **On it for good**
> **Attachment: Blood cup** (grip, heretical, Khorne). When it puts somebody Down he gets 5 HP back, once a beat, never above his full HP; it whispers ...
> **Attachment: Under-grip blade** (bayonet). A light blade under the hand: after a string he gets one swing with it, at -1, at somebody right in front of him.
>
> **Open slots, 7:** Optic, laser, muzzle, barrel, stock, magazine, trigger
>
> **Best use: Staying alive by dropping people, close up most of all.**
> Who carries it: Cultists and traitors of its own god

## 8. Last look
Before you send a draft, and again on the live page:
1. Cover the name. Could he pick the real gun out of a lineup from its shape alone? Is there any paint, tape or wear left in the look? Take it out.
2. Is anything said twice (a box and the text, the text and an attachment)?
3. Does every plus and minus have a reason you could point at on the gun?
4. Do the slots and the attachments agree? A part that's built in isn't in the open list.
5. On a phone: nothing cut off, no box squashed into a tall column, no button that opens onto nothing.
6. Does it turn up? `gun.py add` says who carries it. Nobody means it isn't done.
