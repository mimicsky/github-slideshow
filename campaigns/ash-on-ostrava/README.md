# Ash on Ostrava

Warhammer 40,000 on the 5e chassis. Season 1: *Seed of Nurgle* (done). Season 2: aboard *The Bright Light*.
Campaign branch: **`claude/ash-ostrava-campaign-closeout-ma000x`**; cleanup branch (day-36 cleanup): **`claude/ash-ostrava-cleanup`**. Rules: [`../../DND_CODEX.md`](../../DND_CODEX.md).

---

**⚠️ THE BIGGEST ONE (the player, day 55): LOOK IT UP BEFORE YOU DO ANYTHING. ANYTHING.** Before any reply, any roll, any ruling, any scene, any NPC line, even a stranger saying hello: **search the files for that topic first** (the rule, the person, the item, the place, the last time it came up) and read what's there. **Time doesn't matter; it can take as long as it takes.** The rules are written down for a reason, and we keep hitting the same wall: *it was there, it just wasn't read* (day 55: the Tender's numbers sized by a homemade roll when the codex table was right there). **How: `grep -rn -i "TOPIC" campaigns/ash-on-ostrava DND_CODEX.md wh40k_gear`** (it also hits `dm-calls.md`, the keyword-tagged slips and table calls). **Where to look:** this README (the checklists), **`dm-calls.md` (slips and calls),** the campaign sheet (people, kit, owed), `dm-notes.md` (the live entry and the index), the codex (the map at its top), `fight-card.md`, `world.md` (people, voices, places), the bestiary (`roles.md`, the teams), the gear catalogue (each item's entry), `inventory.md`, and the books for anything from before. **Search, read, then act.** If nothing is written, say so and rule it once, and write the ruling down where the next search will find it.

**⚠️ THE BIG ONE (the player, day 49: 'it's a big thing for me'): NOBODY IN THE WORLD TALKS LIKE A GAME.** No NPC or ally line, no narration of what a character thinks or says, ever mentions **crits, d20s, dice, rolls, rolling, numbers like 4.0 or 'Grazed', 'Badly hurt' as game states, wear, beats, bonuses or any other mechanic.** (Day 49 slips: Hollis's 'Emperor rolls the dice', Brenner's 'he crit Tey'.) In-world they say 'a round went through his plate', 'he's hurt bad', 'lucky shot'. **And everyone only says what they could plausibly know:** what they saw, heard, were told or would reasonably work out; never the DM's notes, hidden facts, other rooms they weren't in, or the player's own words they didn't hear. The math lines stay OUTSIDE the speech, in the DM's own voice.

**⚠️ THE BIG TWO (the player, day 53): ONLY WHAT A PERSON WOULD RELATIVELY KNOW.** Before any line of speech or any character's thought goes in, ask: **how did they get that info?** If there's a way that makes sense (they were there, were told, read it, overheard it, or the DM can come up with a plausible way), it's an easy fix: say how. **If not, redo the line.** Simple as that. (Day 52 slips: Sumner knowing about the Council meeting; Mother Hallam knowing where the grain went and how the others were paid.)

## Start checklist (every new chat, and after every context compaction)

**⚠️ NO EXCEPTIONS (the player, day 53: 'every time you context reset you mess up more and more'):** do this even when the resume note says 'continue without asking' or 'pick up where you left off'. **The summary is not the rules:** it carries the story, not the kit rows, the fight card or the bestiary. Day 53's night ran without it and slipped on all three (allies' guns from memory, Vigil's string, a missed break check, enemy guns invented instead of rolled).

Read these in order. Then open the first reply with one line ticking them off, e.g.
`Checklist: README ✓ sheet ✓ DM notes ✓ calls log ✓ codex Always ✓ voices ✓ last scene ✓`.
Don't say what's in the DM notes.

1. **This README**, all of it.
2. **The campaign sheet** ([`ash-on-ostrava-campaign-sheet.md`](ash-on-ostrava-campaign-sheet.md)): "Where we stopped", "Current state", "What the Light knows about Thask", "Full kit", Tamsin ("The character"), the Light (roster, roles, specialties, stats). It's all current state.
3. **The DM notes** ([`dm-notes.md`](dm-notes.md)), **down to the STOP line only**, read silently, never told to the player: how the campaign runs, the live mission's secrets, nemeses, pre-rolls. Below STOP, open an entry only when its trigger comes up.
4. **The codex** ([`../../DND_CODEX.md`](../../DND_CODEX.md)): **only the sections marked "Always" in the map at its top** (about 660 lines: the play preferences, house rules 1-6, cover, the roll checklist, shots and hits, breaking and Down, matches and knife bouts, describing the world, armour and weapons, and the Gear rules' swapping, recoil and pack sizes). Open the rest when the map's trigger comes up. Plain 5e (Parts 1-5, the Quick Reference Card) is in [`../../codex-5e-reference.md`](../../codex-5e-reference.md): skip it.
5. **The Light's voices** ([`world.md`](world.md), "The Light: who they are"): every personality and voice entry, **before writing anyone's speech.** This is a story game as much as an action game: each person talks and acts like themselves (set by the player, day 34).
6. **The end of the last chapter** in [`book-season-2.md`](book-season-2.md) (search for the last `## Chapter`; read its final scene), plus the day log (day-log.md, from the day-36 cleanup) for anything played since.
7. **A fight on?** Do the **Fight checklist** (below) before the first die, with [`fight-card.md`](fight-card.md) open (the fight rules on one screen; the codex wins where they differ).
8. **Nothing else up front.** The gear catalogue's index, the bestiary's index and its roles file are opened when an item or a fight comes up ("Where things are" below).

Then pick up exactly where we stopped.

**A fight is on (or starting)?** Before the first die, do the **Fight checklist** below, all of it, with [`fight-card.md`](fight-card.md) open.

## Fight checklist: START HERE

**RUN THE `fight-setup` SKILL FIRST (the player, day 55):** it is steps 1-5 below in one pass, plus the story questions (what has to happen, who is named, what must be on a body, who knows Tamsin), the force sized by its script (`.claude/skills/fight-setup/scripts/size_force.py`: mission type x league, vehicles, complication, boss meter), and the hidden setup block in `dm-notes.md`. If the skill isn't listed, read `.claude/skills/fight-setup/SKILL.md` and follow it. Then steps 6-10 here, beat by beat.

**Just cleared context? Resuming mid-fight? Reading this from a new entry? A fight starting?**
Start at step 1 and go through every step, in order, before rolling a single die. Don't skip a
step because it "probably doesn't apply": open it and check. (Set by the player day 34, after
two fights ran with bonuses missed.) On the first beat after a resume, open the reply with
`Fight checklist ✓ 1-10`.

**1. Where are we?** Open the campaign sheet ([`ash-on-ostrava-campaign-sheet.md`](ash-on-ostrava-campaign-sheet.md)):
"Where we stopped", then the last lines of the day log (day-log.md, from the day-36 cleanup). Then [`dm-notes.md`](dm-notes.md), "Live now":
the live fight's entry, down to its last **"After beat N"** line. Write down: who is up, where, at what
health, the distances, who is surprised, what the player declared. **Positions or distances not set yet? Set them
and save them before rolling**, so they don't drift between beats.

**2. How the player likes to play.** Codex Part 6, **"How the player likes to play"**: all of it, every fight.
In fights the ones that bite: everyone acts every beat with their own roll; stop at the first decision point;
don't act, think or feel for Tamsin; **leftover shots go into another enemy automatically unless he says hold**
(the one already hurt that it can finish, else the biggest threat; swap -1; the rule is in codex Part 6, A beat); full tags; narrate each roll line;
the still-up board.

**3. The enemy. FIRST, SIZE THE FORCE (the player, day 55, after the *Hesk Tender* was sized by a homemade roll):** **set the MISSION TYPE hidden in `dm-notes.md` before anything is rolled** (whole-Light fight / regular battle / kill-team / stealth or small; a place keeps its type), then **take the COUNT from codex Part 8, Enemy numbers and tactics, rule 1** (base x the league's column: poor x4-5, middle x3-4, rich x1.5-2; d2 for the multiplier), **roll vehicles by mission type** (bestiary vehicles.md) and **set the big fight's complication** (rule 4: reinforcements, a second force, a flank or a fallback). Only then `roll_enemy.py TYPE COUNT WEALTH`. **Never a homemade count.** Then, in the fight's entry in `dm-notes.md`: each enemy's weapon, armour (after any step-up),
role, gun condition (Dirty or Neglected guns jam), **traits** (codex house rule 9; roll them with the group if they aren't set). **Anything unclear (an armour step-up, a weapon's reach): rule it
once and write the ruling into the roster** before rolling. Then:
- [`../../wh40k_gear/bestiary/README.md`](../../wh40k_gear/bestiary/README.md), top paragraph: a special team's bonuses
  (+5 STR/DEX levels, +1 other rolls, armour one step better). Then the team's own entry (look, tactics: play them that way).
- [`../../wh40k_gear/bestiary/roles.md`](../../wh40k_gear/bestiary/roles.md): every enemy role in the fight (leader, duelist, jumper, herder...). **Dress them by the role's Look (roles.md, top: the DM's choice; the player, day 54): a full build (a few Look details kept or flipped, then the roll's gear, traits, league, wealth, story and whether they know Tamsin) for leaders, specialists, the named and anyone who gets away; one detail per grunt, until Tamsin talks to them, deals with them or watches them from stealth.**
- Codex house rule 4, Health (the number and its state; a step 1.0, a half step 0.5) and "Some roles and gear add more": bigger and short tracks, stimms, blessings.
- **Who never surrenders:** **every special team (the named teams of any league: Red Corsair reavers and the like; no break checks at all; the player, day 55)**, cultist duelists and cultist demolitions, the Moebian 6th, poxwalkers (mindless), Arbitrators, Sisters Novitiate, the Unburied and the Broken Badge (traitor-elite teams); enforcers stop breaks.
- **Who can call for help (day 47):** any vox man or vox-caster: he spends his beat calling when the fight turns; once the call is out, each beat a d6 5-6 brings a quarter of the starting force (codex Part 8, Enemy numbers and tactics; bestiary roles, Vox). **Track it every beat.** **Cap (the player, day 47): when the call goes out, roll a d10 once: that's the most reinforcement groups that can come for this fight** (each arrival counts one; at the cap, no more).

**4. The Light: each person in the fight.** In the campaign sheet:
- **"Full kit"**: their row. **Every** weapon, **every** attachment, eye, field, armour piece,
  grenade and ammo count, **by load** (standard, HP, AP, HV and the rest are separate counts: day 47). Read the whole row, not just the gun's name. Items marked † have their history in `inventory.md`, Ammo and condition log (day-36 cleanup); the row keeps the counts and the numbers that change a roll.
- **The stats table** (under "How the Light rolls"): stat bonus = +1 per full 10. **Allies add no
  proficiency** (d20 + stat + specialty + role or gear). **Tamsin** adds proficiency +5 ("The character"; level 13, day 56).
- **The Specialty table**: +2 to +5, only on its kind of roll (day 60: everybody's drill days counted; Tamsin has rifles).
- **The Roles table**, then each role in `roles.md` (Commander: Tamsin's orders, the Commander entry and its
  traitor-elite note; Jumper; Medic; Duelist; Bodyguard; Heavy gunner...).
- **"Tamsin's standing modifiers"** and **"The Light's standing modifiers"**, and **each person's traits** (codex house rule 9).
- Who is **present**: only the people in **this** team or fight act or take orders (check the team list in the fight's
  entry; e.g. Kell and Hollis at the cannery aren't at Crane Yard 6). **An order to someone not there is void:** say so in
  one line. **Kell's +1 to the whole Light when he's present** (`roles.md`, Leader; changed with the player, day 36 cleanup). Each person's health and conditions (Hurt, sickened, stimm beats).

**5. Each weapon's and attachment's own rules.** [The catalogue index](../../wh40k_gear/catalogue/README.md), then
the entry for each gun, melee weapon, attachment and eye in play (`las.md`, `heavy.md`, `stub.md`, `melee.md`;
`kit.md` for eyes and "Pistol and gun attachments"): string limits, recoil, what armour it gets through, quirks. **And its own numbers: accuracy (HP a hit), Handling and range** (the roller's GUN STATS line; the sheet's table for the Light; `catalogue/guns.md`; the player, day 60).
**A bonus not written anywhere** (a named gun's part with no catalogue entry): rule it once and **write the number into
that person's Full kit row**, so it's never worked out again.
Then codex Part 8, **Gear rules**: hot-shot, swapping, recoil, slots (**a gun's optic and an eye's aim bonus
stack**), airborne, gun condition and jams, pack sizes, refractor
field, doses, drop-prone guns, going Down drops weapons.

**6. Write each shooter's bonus line before rolling.** Open [`fight-card.md`](fight-card.md): its sections 3-9 are steps 6-9 here in short, each line anchored to the codex; when a card line is unclear, read the codex text it points at, never guess. For everyone acting this beat:
`Varga (Light-bringer, jumper), Mercy: +4 DEX +2 aimed rifle +3 eye +2 reflex sight (inside ~30 m) +2 order +2 surprise -1 airborne = +14`.
Then roll.

**7. Resolve the beat in this order** (codex Part 6, A beat; fight card §1, §3):
1. **Surprise** first (codex Part 6, A beat, Surprise).
2. **Orders first:** the ordered actions (+2) resolve before anyone else's.
3. **Tamsin** (the player's dice) and **everyone else in the Light**: everyone acts every beat, each with an open roll. **The Light think for themselves** (cover, reloads, patches, target calls, weapon swaps, standing orders) by the DM's thinking list (`dm-tactics.md`, DM only), sections 3-4.
4. **The enemies** (unless surprised), each with their own roll, played by their role and team tactics, **and by the DM's thinking list** (`dm-tactics.md`, DM only: the plan before the fight, the commander's look each beat, each one's nine questions, starting with what he is against them).
- **Allies new to the fight** (a squad that joins us, reinforcements on our side): **rolled with `roll_ally.py` before their first beat**, the same as enemies (Every reply, New allies).
- **Every roll:** codex Part 6, **Roll checklist**, all 11 lines, each bonus written by name (stat, specialty, order,
  surprise, gear and eyes, chain, swap, recoil, airborne, health, cover, darkness).

**8. Every hit and every swing** (fight card §2, §4-§7, §10).
- **Shots:** codex Part 6, **Shots and hits** (hidden number by range band: 7 / 10 / 15 / 17 / 20 / 25, + **Cover**, moving-target and small-shot modifiers), solid hit (beat it by 3+),
  crits (a natural 20; Tamsin 19-20; Vigil 17-20 with heat). **Write each hidden number in the beat's notes.**
- **Armour:** codex Part 8, **Armour** (shrugs or gets through; part-armour; crits always get through, but only one
  step against armour that would have shrugged it; wear-down). Refractor field rolls.
- **Melee:** codex house rule 5, **the exchange** (opposed rolls, block 1-2 higher, parry 3+, a raw 17+ can't be stopped), **melee chains** (resolve a chain swing by swing; **a parry ENDS the chain**, a block lets it carry on), which stat, two weapons, shields.
- **Knife bouts on the mat** (codex Part 6, Matches, bouts and knife bouts): **d20 + DEX each, no specialties** (Tamsin adds his proficiency: +15, 10 DEX + 5; from day 57); **vital (2 hits) only on a raw 17+ or a win by 5+, otherwise minor (1)**: no location rolls; first to 2 hits takes the round, first to 5 rounds the bout. (Added day 36 after Kell's bout was first run at +6 STR and specialty.)
- Health numbers and steps (5.0 Fine, 4.0 Grazed, 3.0 Hurt, 2.0 Badly hurt, 1.0 Down; halves), bigger tracks, Down (codex house rule 4; Part 6, Breaking and Down).

**9. After the beat, then the reply** (fight card §8-§9).
- **Count, for each person, in their Full kit row** (counts; the history goes to `inventory.md`, Ammo and condition log): ammo (packs: hot-shot 30, las 45), Vigil's heat (vent at 3), every
  grenade, charge, stimm and antitoxin used (Sallow's Bag too), shots since cleaning (~30 = Dirty; Stinger's bolt jams past
  25 straight rounds), wear-down (shrugged hits, every 6 = a step; day 47), stimm beats and crashes.
- **Break check** (codex Part 6, Breaking and Down): when half are Down or the leader falls. **The player wants the Mart's
  factions to keep fighting:** no easy folding; when they don't surrender they fall back to better ground and counterattack.
- **Save:** `dm-notes.md` (the beat's line with every roll, then "After beat N"), the sheet ("Where we stopped",
  Full kit counts, reps) and the day log (day-log.md), then commit and push.
- **ROLL CALL (the player, day 55):** every Light member present gets a line in the beat's math, **even 'holds', 'no shot' or 'moves'**. Nobody vanishes from a beat.
- **Reply:** the math lines (full ally tags, enemy role tags, every bonus by name, each roll narrated in a few words),
  then "(saved)", then the scene (second person, detailed, no game terms, nothing done or felt for Tamsin), then the
  **still-up board**. Stop at the first decision point. **A new enemy role, rule or term the player hasn't met:** one line
  out of character saying what it is. Day log lines go in **time order**.

**10. When the fight ends.**
- **Down enemies:** d6 each (1-3 dead, 4-6 alive; +2 for limb-shot-only Downs), **only for those who stopped at exactly 1.0**: an enemy taken below 1.0 or hit again while Down is already dead (day 48). Codex Part 6, Breaking and Down; house rule 4.
- **Loot every body, the full count:** every gun, blade, armour piece, grenade and charge, coin, and anything odd (codex
  Part 8, Loot: the two rare rolls). **Food too (the random item's 11-12, in a pocket): a cultist's is untested; roll its taint d6 hidden into `dm-notes.md` (codex Part 8, Loot, Food on a body; day 54).** The player wants the whole haul listed, not a short pick. Loot lines go on the sheet.
- **Reps** into the day log (kills, hits, orders, successful rolls). **Full kit and the crate** updated.
- **Witnesses** for nemeses (codex Part 8, Nemeses; `dm-notes.md`).
- **Prisoners taken:** for each one, at once, in `dm-notes.md` (hidden): **Will % and breaking point** (codex house rule 8) and their **traits** (house rule 9). Missed once (the 6th's three, day 36): don't skip it.
- **Who holds what changed** (a faction lost or took a place)? **Update the sector map** and say so.

## Where things are (open only when it comes up)

Like the gear catalogue: don't read these up front. When the trigger happens, open just that part.

| When this comes up | Open |
| --- | --- |
| A gun, a blade or a part gets made, fixed or drafted | **The `new-gun` skill first** (`.claude/skills/new-gun/SKILL.md`; the player, day 60): look at the real one, our own parts before new ones, the armory's own card, his yes, then its script puts it on every list and tests it |
| A fight starts or is on | **The `fight-setup` skill first** (`.claude/skills/fight-setup/SKILL.md`), then **the Fight checklist above, every step** (it lists every file and section), with [`fight-card.md`](fight-card.md) open |
| A fight beat: to hit, strings, the exchange, armour, heat, gun condition, roles | [`fight-card.md`](fight-card.md) first (one screen, every line anchored); then the codex section the line names when it's unclear |
| A match, a bout or a knife bout on the mat | Codex Part 6, Matches, bouts and knife bouts |
| Someone is hit, goes Down or gets healed | Codex Part 6: Shots and hits, Breaking and Down; Part 8: Armour, the refractor field (Gear rules); `roles.md`: Medic (the patch roll); the catalogue's `drugs.md` (stimm, SCIHU) |
| A fight ends | Codex Part 6, Breaking and Down (who surrenders, runs, lives); Part 8, Loot (the two rare rolls, coin on a body); house rule 7 (reps: a Down counts as a kill); log witnesses in `dm-notes.md`; update the Full kit (ammo, grenades, Dirty guns) |
| A new sector | The sector threat card (`dm-notes.md`, hidden; codex Part 8, The sector threat roll; `roll_sector.py`) |
| A world or a mission whose enemy the story hasn't set | **The world roll, only off the sector's card** (codex Part 8, The world roll; `roll_world.py "WORLD"`; hidden, saved under the card) |
| Rolling enemies | `roll_enemy.py` (commands below); [the bestiary index](../../wh40k_gear/bestiary/README.md) for special teams; codex Part 8, Loot, for enemy stats |
| A gear item's own rules | [The catalogue index](../../wh40k_gear/catalogue/README.md), then just that entry |
| Heat, hot-shot, drop-prone guns, jams, going Down | Codex Part 8, Gear rules (one `####` heading per rule; swapping, recoil and pack sizes are Always) |
| Shopping or selling | `roll.py`; codex Part 8 (shop size, the quartermaster, the Void Exchange); the sheet's coin |
| Training and the tally | Codex house rule 7; the sheet's Light table |
| Interrogation or recruiting | Codex house rule 8 (Will) |
| Rolling anyone new, or a roll a trait touches | Codex house rule 9 (Traits): the tables, the roll counts, the 50/50 and 75/25 odds |
| Food, a cook | Codex house rules, Food |
| Crafting, blessings, purity seals | Codex Part 8 (crafting, blessings, seals); `inventory.md` (blessings on offer, upgrade paths, builds) |
| Psykers or the warp | Codex Part 8, Perils and Psyker powers |
| Walking into a new place | Codex Part 8, Renown; Tamsin's renown on the sheet |
| A hidden trigger (a sniper, Kesh, Ustrennos, a nemesis) | The index in [`dm-notes.md`](dm-notes.md), then that entry |
| An NPC or a place, or a Light-bringer's backstory, **personality or how they talk** | [`world.md`](world.md): its contents list, or search the file for the name (the Light's personality and voice entries are under "The Light: who they are") |
| The live mission | The sheet's Current state (orders, plan, what the Mart knows) and the top of `dm-notes.md` |
| What was played today (the day log) | [`day-log.md`](day-log.md): one bullet per timestamp (`- ~HHMM …`) under `## Day N` |
| One of the 18 schematics | [`schematics.md`](schematics.md): one section per schematic |
| Later missions or Kesh's targets | [`world.md`](world.md): Kesh's target list and the later-mission briefs |
| The ship's layout | [`world.md`](world.md): "Season Two: how it plays"; [`maps/`](maps) |
| Who sleeps where aboard (the ship map) | https://claude.ai/artifact/F8aY5BcJzMf4U43CFCWVNb, slug `726ed093-cfd7-471d-b892-c56937f6608c` (a Design canvas: `project/Main.dc.html`, the bunks; `Day38.dc.html`, the old picture). Files and generator: [`maps/bright-light-bunks/`](maps/bright-light-bunks/). Update it when somebody moves in or out |
| The sector map (Torvane's Mart) | Published at https://claude.ai/artifact/MirKYHKs6SLL8LSvm63Zmt (v18, day 37 ~0530: the Light gone from the Mart). Generator: [`maps/torvanes-mart-sector-map.py`](maps/torvanes-mart-sector-map.py) (`python3 it out.html`, then the lore-art skill's `render.js out.html out.png 1600 1080`; upload the PNG as an asset and swap the `<img src>` in `project/Main.dc.html`) |
| An item's history, blessing or spirit; the container's stock; builds; books; the wishlist | [`inventory.md`](inventory.md): its contents list, then that part |
| A picture of an item, a battle map, a ship map | The lore-art skill |
| Something from long ago | Search the books; [`archive.md`](archive.md) |
| The player asks for the full 5e rules (initiative, HP, spells) | [`../../codex-5e-reference.md`](../../codex-5e-reference.md): Parts 1-5 and the Quick Reference Card; codex Parts 6-8 override it |

## Every reply (the things that keep slipping)

- **THE 'CHECKED:' LINE (the player, day 55):** on every reply with a roll, a ruling, a new person or a piece of kit, one short out-of-character line saying what was looked up first, e.g. `Checked: fight card §0, roles.md (bodyguard), Dag's kit row · Logged: none.` It goes before "(saved)". If a file you'd expect isn't on it, it wasn't read: go read it. **The `Logged:` part is required every time:** `Logged: none`, `Logged: slip → dm-calls.md` or `Logged: new call → dm-calls.md`. Writing it forces the question: did I just slip or make a call? If yes, the dm-calls.md line goes in before the reply ends. (A Stop hook in `.claude/` also flags new ruling/fix markers in dm-notes.md when dm-calls.md wasn't touched.)
- **THE SLIP AND CALL LOG** (`dm-calls.md`): keyword-tagged so a topic search finds it; **add a line for every new catch and every new table call**, with the words you'd search next time.

- **Ollin keeps the kit full (the player, day 50): between missions, back aboard, every pack is recharged, every magazine and shell belt topped up and every gun cleaned: that's the quartermaster's job, done without being asked.** Kit goes out FULL at the start of each mission unless stores have run out (then say what's short).
- **⚠️ THE BIG ONE (the player, day 49: 'it's a big thing for me'): NOBODY IN THE WORLD TALKS LIKE A GAME.** No NPC or ally line, no narration of what a character thinks or says, ever mentions **crits, d20s, dice, rolls, rolling, numbers like 4.0 or 'Grazed', 'Badly hurt' as game states, wear, beats, bonuses or any other mechanic.** (Day 49 slips: Hollis's 'Emperor rolls the dice', Brenner's 'he crit Tey'.) In-world they say 'a round went through his plate', 'he's hurt bad', 'lucky shot'. **And everyone only says what they could plausibly know:** what they saw, heard, were told or would reasonably work out; never the DM's notes, hidden facts, other rooms they weren't in, or the player's own words they didn't hear. The math lines stay OUTSIDE the speech, in the DM's own voice.
- **⚠️ THE BIG TWO: only what a person would relatively know** (top of this README): how did they get that info? A sensible way = an easy fix; none = redo the line.
- **Remind him (the player, day 53, after a whole night out without his carapace):** when the player forgets something that matters (his armour, a weapon, a promise, a deadline, a prisoner's care), **an ally who'd plausibly notice says so in the scene** (Dace would never let him go out unarmoured; Ollin knows the morning's times). If nobody's there to notice, **the DM flags it out of character in one line** before it matters.
- **Show the tone in the line (the player, day 53: 'I'm Gen Z'):** let the way someone says a thing show in the line itself, stretched words and all (Tey (Light-bringer, gunslinger): "Sorrryyyy, boss."), and keep the describing words plain. Skip fancy words like 'sheepish' when the line can carry it.
- **Fix his slips (the player, day 53: 'why would you not fix it'):** when the player's line gets wrong a fact Tamsin knows (a time, a name, a number, who said what), **fix it in Tamsin's line** to what he knows and say so in one short line. Don't flag it and leave the wrong version in the scene. (His choices and his words otherwise stay his.)
- **Fixes are clean rewrites (the player, day 54: 'don't say never mind, just rewrite the scene'):** when a fact gets corrected (the player's catch or the DM's), **rewrite the scene as if it was always right.** No in-world patch lines ('never mind', 'actually it's...'), no characters walking it back. Say the fix out of character in one line, then give the clean scene. The book only gets the clean version.
- **Look it up (the player, day 53):** whenever the player says something that might point at something ('is he referring to something?', 'is he talking about a particular moment?'), **search the book, the day log and the notes for it** before answering. It costs little and makes people feel real: everyone has their own memory and perspective of what happened.
- **Short vs detailed (set by the player, day 47, after a fight ran thin):** the player's 'short, plain, mobile-friendly' preference is for out-of-character talk, rules answers and math lines. **Scenes and fight beats always get full detail** (what it looks, sounds and smells like; what each person does; narrated roll lines; the still-up board), because the book is written from them. When the two pull against each other, cut the chatter, never the scene.
- **Voices (set by the player, day 34): it's a story game as much as an action game.** **More detail is always better** in scenes and in these entries. Before writing anyone's lines, check their personality and voice entry in [`world.md`](world.md) ("The Light: who they are") and write them that way. **Keep those entries current in the same save:** a new character gets an entry; a new trait, want, fear, relationship, title, or a piece of kit that matters to them goes into their entry. "Newer, still developing" characters: try new things; keep what gets a reaction or sticks.
- **New allies get rolled, every time (the player, day 48):** the moment anyone new joins us or fights on our side (a recruit, an allied soldier or squad, a Sister, an NPC who matters), **roll them right then, before they act or are described:** `python3 wh40k_gear/roll_ally.py TYPE COUNT [WEALTH] [join]` (commoner / traitor / traitor_elite) or `roll_ally.py sister [COUNT] [WEALTH] [join] [vows]`. Stats, role, kit, armour, extra and traits, read as loyal, **shown to the player** like an enemy roll, and written in `dm-notes.md` (and on the sheet if they join the Light). Rules: bestiary roles.md, Rolling new people.
- **Keep the clock honest (the player, day 54: 'two minutes for a 10 second chat?'):** time moves by what was actually said and done. A few lines of talk take **seconds**, not a minute each; don't add a minute per reply. Only change the stamp when real time has passed (a walk, a task, a long talk), and say roughly how long.
- **Any shot fired is a fight (the player, day 53):** one shot at one runner counts. Before the first die: the **Fight checklist**, the **boss meter d100**, **surprise** (did they see us first?), and a **still-up board** after every beat. After it: break checks, Down survival, **prisoners' Will, breaking point and traits**, loot, reps, witnesses (Fight checklist 10).
- **No gear without a source (the player, day 53):** before naming what anyone carries, read it. **An ally's gear comes from their Full kit row** (Nessa carries a needle pistol, not a lasgun; Tavi's gun is Tiny, a lascarbine). **Anyone else's gear is rolled** with `roll_enemy.py` (commoners too: farmers and fen men, `roll_enemy.py commoner N WEALTH`) or taken from the catalogue. If it isn't written or rolled, it doesn't exist: never make up a weapon ('duck guns' aren't in the catalogue).
- **A natural 1 on a shot or a throw is just a miss; in melee it's just the number** (add the bonuses, compare the totals; the player, day 59; codex Part 6, settings and house rule 5): no fumble effects unless a rule gives a natural 1 its own result (a Dirty gun's jam, a thrown grenade, a training fall).
- **Never roll Tamsin's d20s.** **His damage dice are the one exception: the DM rolls them openly** (the player, day 54: 'you do the d6, I'll do the d20'). Ask "Roll me a d20" and wait. **That includes every bout, drill and mat match: each of Tamsin's swings and defences is the player's d20, one at a time; never pre-roll a queue that holds his dice** (slipped day 37, the sword bout with Brenner). **The player always describes what Tamsin does with each roll** (the player, day 37): just ask for the d20, never "tell me how you swing"; narrate his move as he described it. NPC dice and undecided facts are rolled openly with a real RNG. The DM rolls will checks for the player.
- **Show the math** on every roll, DCs hidden (codex Part 6, How the player likes to play, "Show the math").
- **Name + role on every mention** (**the tag is rank + the role in the sheet's Roles table**, day 36), dialogue lines included: `Kell (Light-bringer sergeant, leader): "line"` (**speech always inside quotation marks**, the player, day 36).
- **Enemies get their role tag** in fights, every mention: `Coat guy (gunslinger)`, `Flamer man (flamer)`, `Knife man (grunt)`, `Old Wick (Tallow Boys boss, leader)`.
- **Full tag on every ally mention**, math lines included: `Tavi (Light-bringer, demolitions)`, never bare `Tavi`. Enemies by bestiary class (`assassin`, `grunt`, `psyker`, `leader`, `beast handler`). **Detail the scene** (sights, sounds, smells, what each person does).
- **In a fight: the Fight checklist (above) before the first die, the fight card open, and the codex Roll checklist on every roll,** with every bonus shown by name (stat, specialty, order, surprise, gear and eyes, chain, swap, recoil, airborne, health, cover).
- **'Still up' board at the end of every fight beat:** every enemy standing (tag, **HP and state, e.g. `25 HP (Hurt)`** (day 54: HP, codex house rule 4), where, weapon), the Down count, the Light's hurt (with their numbers) and key states.
- **Combat callouts (the player, day 54): in a fight, everyone in the Light who acts calls it out, in their own voice**, the way ordered allies already answer an order (Commander, roles.md): a kill or a Down, a miss and the covering fire, a reload, a grenade, a patch, a move. **Short and in character, never a game term.** Tamsin's own callouts are the player's. Examples: Kell 'Down.' / 'Moving.'; Varga 'Got him.' / 'Changing.'; Isk 'One down. Next.'; Morcant 'EAT THAT!' / 'Laying it on!'; Hollis 'Frag out.' / 'Somebody duck.'; Nessa 'Lovely.' / 'He's done.'; Tey 'GOT ONE!' / 'Reloading, reloading!'; Corvane 'He is down.' / 'Engaging.'; Sorel 'Got him.' (quiet); Brenner 'Contact, left!'; Dace 'Shield up!' / 'Behind me!'; Sallow 'Patching!' / 'Stay down, I've got you.'; Ferro 'Life form neutralised.' / 'Target eliminated. Probability of a second: low.'; Teo 'Woo! Splash one!'; Mira 'Run complete.'; Ollin 'I-I think I hit him!'; V 'T-target down! I think!'. **These are examples, not set lines (the player, day 54): vary them every time, built from each person's voice; never the same line twice in a row.** New characters get their own (their voice entry in world.md).
- **Narrate each roll line:** a few words of action with the math (`Kell (Light-bringer sergeant, leader) puts one round into Knife crank man: 16+7 = 23, it rips through him, badly hurt`).
- **Second person** for Tamsin. **Don't act, think or feel for him.** Stop at the first new decision point.
- **No game terms in the fiction.** NPCs never mention rolls, dice or numbers. **What the player says to the DM out of character never reaches the characters** (slipped day 37: 'they're soldiers' echoed back by the Light). **The *Bright Light* is one main deck, nose to tail** (bridge; briefing room and Tamsin's cabin; the main hatch, cabins and bunk room; the galley; armoury and medicae; shrine and the mat; cargo office and the stair head; the hold with both containers and the range; the hangar and the stores; the enginarium). **The only stair goes DOWN from beside the hold to the small lower deck** (Dace's forge, the two cells, Ferro's workshop, las charging). Nobody goes 'down to the hold' or 'up from the hold'. Check `maps/bright-light.png` (slipped days 37-38). **NPCs know only what they've seen or been told** (slipped day 37: Kell named the 2v2 'pairs' that Tamsin had told only Dace and Ollin).
- **Save before the scene**: the note is just "(saved)", and the scene is the last thing in the reply. Commit and push after anything important.
- **The player's silence on a draft is a yes** (the player, day 48: 'if I don't say anything it's usually a yes'): when he moves on without commenting, save the draft as written and say so in one line.
- **Full kit:** when gear is used, swapped, found or handed out, update the sheet's Full kit table and the crate count in the same save. **Spare magazines too** (day 48: magazines are items; a reload in a fight needs a loaded one).
- **Don't read pools, hidden notes or nemeses out to the player.**
- **Questioning a captive or trying to win someone over = the Will system (codex house rule 8), never a plain check against a hidden number.** Before the first question, look up (or set) their Will and breaking point in `dm-notes.md`. **Then roll their play, hidden (a d10; codex house rule 8, Their play; the player, day 56).** **No checks by the clock (the player, day 37): the player talks, line by line; the DM decides whether each line gets in, by who the subject is; a line that gets in = one will check (new leverage gets in most easily; the same card twice usually doesn't); each check takes 1-10% Will (9 or less 1-2, 10-14 3-5, 15-19 6-8, 20+ 9-10; a natural 20 doubles)**, rolled openly **by the DM for the player** (Intimidation, Persuasion or a pairing, by the approach), Will lost by the table; hard methods +5% and their risk roll. They answer truthfully only once broken, and only what they know. Say "(will check)" on the roll line, and save the new Will (hidden) to `dm-notes.md`. **Tamsin adds +1 on every will check (the provost's manual).** **THE ULTIMATUM (the player, day 55; codex house rule 8): one offer, two sides (what they truly want or need / a refusal that costs as much), no die: the DM answers as the character: yes (they break and tell all), almost (they say what's missing) or no. Write a captive's wants, needs and fears hidden BEFORE the first offer.** **Will is ONLY questioning and converting (the player, day 55). Making someone DO something right now ('make him go away', 'open the door', 'drop it') is a plain Intimidation, Persuasion or Deception check: the player's own d20 + his skill bonus (no manual +1) against theirs, and no Will lost.**

## People (the player, day 49)

- **New named people get built as they're met:** a row in `world.md` (who, look, voice in a line or two, what the Light knows of their background, status), and anyone who joins the Light gets a full bio with personality, how they talk and traits. **Existing people get added to** when play shows something new about them (a backstory told, a change of heart). Only what the Light knows goes in `world.md`; anything hidden stays in `dm-notes.md`.
- **Something arrives? (the player, day 55: the sector's open slots)** Each time a mission closes, unless the story already brought someone in: a hidden d6, on a 6 (a 5-6 if the card has orks, Tyranids or woken Necrons on it and no Space Marines: they answer things like that) `python3 wh40k_gear/roll_sector.py ostrava arrive` (codex Part 8, The sector threat roll). Never tell the player there was a roll.
- **Prune after a mission (the player, day 53):** when a mission closes (first: **after Gallow**), remove the minor people met on it from `world.md` (one-scene NPCs: farmers, clerks, yard men); keep the major and recurring ones. They stay in the book, so search it if one is needed again.
- **Name clashes** (the player, day 51): only fix a new name that clashes with a **major** NPC (the Light, recurring people). Minor NPCs sharing a near-name is fine; don't stop play to rename them.
- **Trait watch (DM, `dm-notes.md`):** for the Light and other important characters, note play that could earn, lose or turn a trait (codex house rule 9: important characters' traits can change over time, at the DM's call). When a pattern holds over a few scenes, make the change and tell the player in a line.

## Start of every in-game day

- **Kell's morning rundown (Tamsin's standing order, day 54 ~0032):** every morning (the sixth bell, or when Tamsin wakes), **Lieutenant Kell reports to Tamsin in person**, in the scene, in his own voice: **the Light one by one** (how each is doing in plain words: what they're strong at and what they're lacking, from the stats table and the last tally; who needs what: kit, rest, a word; where each is right now), then **round the ship:** the builds and schematics (the Build order line), **Sallow's medicae** (the sick and hurt, and how each is healing), and **everyone aboard** (the prisoners and where they're held, the vault, the cells, guests). Built from the sheet, the DM notes and the last tally, only what Kell would know (THE BIG TWO). **No game terms in his mouth (THE BIG ONE):** 'his shooting's coming on', not levels or numbers; the numbers stay in the DM's math lines if the player asks.

## End of every in-game day

1. **Count the day's DEED SEALS first** (codex, Deed seals; missed every day from 45 to 60): every kill (heretic, melee, at range), patch under fire, innocent saved, hit taken for somebody, silent takedown and warp or fear save, for Tamsin and everyone who was there, added to `deed-seals/events.json` and to the tallies on the sheet; say so when one fills. **Then the DRILL DAYS** (`drill-days.md`: 3 hours or more on their own specialty; +1 every 10, to +5; the sheet's Specialty table; say so when one grows). Then do the **tally** (Tamsin's stats before and after, then the Light's); from day 58 the full sheet is shown on the team manual page (step 6), and the chat gets the short version. **Anyone whose STR crosses 50: flag 'STR 50+: Strength behind the blow' on their sheet row** (codex Part 8, Armour; the paper trail).
2. **Write that day as book chapters** in `book-season-2.md` (codex Part 7, The book): **chapters by how much the day matters** (the player, day 38): **a quiet day (training, games, travel, rest) gets 1-2 chapters**; a day where the story moves gets a few; only a big mission day runs long (the old ceiling, ~8-12). Big scenes get the space, routine ones a paragraph. **Knowledge check (the player, day 52):** the agent writing the chapters goes back over every line of speech and every character's thought and **fixes anything a character couldn't plausibly know** (what they weren't there for, weren't told, or couldn't have seen; no dice, rolls or game states), rewriting the line to what they could know, and lists each fix in its report.
3. **Character pass, run by a subagent** (like the chapters, so the reading stays out of the DM's context; the player, day 51: 'so the characters can grow and be more in depth'): the agent goes back over the whole day's play (the day log, dm-notes and the chat) for every character moment: a backstory told, a change of heart, a fear or grudge aired, praise earned ('you've earned it'), a bond or a rivalry, a choice that shows who they are (Corvane at the range, day 51; Dag and Pim, day 51). Add each to that person's bio in `world.md` (and the sheet's row if it touches their kit or role). Check the trait watch in `dm-notes.md`: where a pattern now holds, the agent PROPOSES the trait change and the DM makes the call (codex house rule 9). Only what the Light knows goes in `world.md`. The agent reports back in a few lines; **the DM tells the player in a line or two who grew and how** (no hidden numbers).
4. **Build update** (the player, day 48: 'I haven't got an update till idk when'): for every day the crafters (Dace, Ferro) had at the bench, roll that day's progress on the builds in the sheet's Build order and **tell the player in a line or two what moved** (what's done, what's next). No bench time (a mission day): say so.
5. Delete that day's scene notes from the day log (day-log.md, from the day-36 cleanup; one bullet per timestamp), and update "Where we stopped".
6. **Update the TEAM MANUAL** (the player, day 58: 'track what everyone has and where everyone is at... you can just put it in there for the tally'; the page: https://claude.ai/artifact/T9fkyLpdHMgFMTxsgbXvVf, slug `d3c370dc-80d2-4fde-a3e4-42bc7e890322`; its files: `team-manual/`). Change each person's `now`, kit, traits and builds in `team-manual/crew.py` (and `AS_OF`, `WHERE`), run `python3 -B team-manual/build.py` (it reads the stats, health and last tally off the sheet and archive.md itself), check nothing hidden got in, then republish **`crew.json`** (and `bench.json` if a part or gun changed; get the live version with get_artifact first). The tally then goes in the chat as a line or two (who crossed a ten, who grew most) with the page's link; the full numbers are on the page. **Also update it the same way whenever kit is issued, a build is finished or somebody's hurt.** His own saved builds are in the page's database, collection `builds` (read with db_list; each has a plain `text`): read them when he says he's built something, and judge them like any schematic (codex Part 8, custom builds).
   **⚠️ THE TEAM MANUAL, EVERY TIME IT'S OPENED (the player, day 60, a comment on the page):**
   - **READ THE COMMENTS FIRST, every time:** whenever the page is opened, checked or republished, and whenever he asks for "a check" of anything: `read_comments` with the slug, then do what the new ones ask, without being told twice (small fixes just get made), reply in the thread, and republish. The page says so at the bottom of the team list, so he knows.
   - **How they feel about each other** (the player, day 60; `team-manual/feel.py`): loves, likes, neutral, doesn't know, rival, dislikes, with a short reason off a real scene. **TAMSIN'S OWN LIST IS THE PLAYER'S WORD: never move a name on it for him.** When something changes between two people, change it there the same day.
   - **Seals and blessings go on the gun they're on** (`team-manual/story.py`, SEALS: the words on it, who and when, what it does). A new one, a burnt one or a new rite: change it there the same day.
   - **Everybody's page gets ONE SHORT UPDATE, not a list of days (the player, day 60: 'like what their life is, who they are and what they want'):** `story.py`, LIFE: "Their life right now" (two to four plain sentences) and "What they want". **Rewrite a person's when something in play changes them**, the same day, and only with what the player's seen.
   - **'Go check out' (`story.py`, NEW):** the names, just the names, of everybody whose page got something new since he last looked. Set it at every update.
   - **The Light-bringer box (`story.py`, BAR and CLOSE):** STR 30 and DEX 30 (his numbers), who's close, worked out from the sheet by `build.py`. Take a name off when they make it; put new trainees and penitents on.
7. Commit and push.

On a long day, add a one-line note to the day log after each big scene, so nothing is lost if the context is cut.

## Seasons and books (the player, day 54)

- **Season Two (`book-season-2.md`) closes back at the Rest**, after Gallowmere and Kesh's debrief (end of that day's
  chapters; a closing chapter for the season). **Season Three opens at the Rest before the Light leave for the hive
  world** (Vhal Korrin): a new `book-season-3.md`, starting with the briefing; add it to the Files table then.

## End of a session

Award XP (the sheet's XP table), check the book is up to date with every day played, update "Where we stopped", commit and push.

## Leaving a world

- **The warp roll (the player, day 54): right after the ship takes off from a world (or before a jump from a station), a d20** (codex Part 8, Leaving a world: the warp roll): 1-3 attacked (a ship was waiting in orbit or lifts with them: a fight), 4-5 a storm (days lost; Ferro holds the Geller field), 6-20 clean.

## Start of a mission

- **Who's out there: the sector's threat card** (the player, day 55; codex Part 8, The sector threat roll). Ostrava's is in `dm-notes.md`, "Sector threat card" (hidden). If the story hasn't set who's on a world, **roll it off the card and nothing else: `python3 wh40k_gear/roll_world.py "WORLD"`** (the player, day 55: the sector blocks off what can be there). **A new sector: `python3 wh40k_gear/roll_sector.py SECTOR` before the first scene there** (add it to `wh40k_gear/sectors.json` first).
- Roll the faction's wealth: `python3 wh40k_gear/roll_enemy.py wealth TYPE` (once per mission or world).
- Check the DM notes' witnesses and nemeses: bring one back if the story fits (codex Part 8, Nemeses; the DM's call, no automatic rolls).
- Enemies: `python3 wh40k_gear/roll_enemy.py TYPE COUNT WEALTH [GOD]`, **COUNT from the mission-type table (codex Part 8, Enemy numbers and tactics, rule 1; the Fight checklist, step 3), never made up.** **Armour and the leader roll come off the roller's own line, every time** (the player, day 48: 'to make sure if it happens it happens'): the roller rolls the d20 itself for anyone who gets their league's best armour and prints it on that enemy's line (`leader roll d20 N: keeps it`, or `** LEADER ROLL`). Copy each enemy's armour and that result into the DM notes with the group. **An enemy placed by hand** (no roller) who wears his league's best armour gets the same d20 by hand, logged the same way. The leagues (the roller's TYPE; named by the player, day 48) are cultist, raider, pirate, traitor, traitor_elite, commoner (a militia of ordinary people) and ork (day 55; bestiary orks.md).
- Any other roll (saves, break checks, loot d20s, NPCs): `python3 wh40k_gear/dice.py d20` (or `3d20`, `d6`...). A rare item: `python3 wh40k_gear/dice.py rare weapons` (rare roll 1, gear in use) or `rare any` (rare roll 2, stashed).
- Shops: `python3 wh40k_gear/roll.py SELLER SIZE`. Sellers: **M** Munitorum or fleet stores, **B** black market or chandlers, **A** Mechanicus shrine, **F** Free Trader or Void Exchange, **E** Ecclesiarchy. Sizes: small, medium, large, huge (the counts and the restock: codex Part 8, Shop size by market).

---

## Files

| File | What it is |
| --- | --- |
| [`ash-on-ostrava-campaign-sheet.md`](ash-on-ostrava-campaign-sheet.md) | Current state: where we stopped, orders, health, coin, Tamsin, the Full kit, the Light, owed |
| [`world.md`](world.md) | People, places, the ship, Kesh's targets, mission briefs (on demand) |
| [`inventory.md`](inventory.md) | Gear detail, the container, builds, books, blessings, wishlist (on demand) |
| [`dm-notes.md`](dm-notes.md) | Hidden: how the campaign runs, live secrets, nemeses, pre-rolls (top part every resume; entries on demand) |
| [`day-log.md`](day-log.md) | The day log: one bullet per timestamp; written up as chapters and cleared at day end |
| [`schematics.md`](schematics.md) | The 18 schematics, one section each |
| [`dm-calls.md`](dm-calls.md) | Slips and table calls, keyword-tagged: a topic search finds them (day 55) |
| [`fight-card.md`](fight-card.md) | The fight rules on one screen, every line anchored to the codex, roles.md or the sheet; derived: the sources win |
| [`archive.md`](archive.md) | Closed history; never read on resume |
| [`book-season-2.md`](book-season-2.md) | Season Two as a novel (the only story file) |
| [`book.md`](book.md) | Season One as a novel |
| [`book-season-2-uncut.md`](book-season-2-uncut.md) | The full first-written text of days 33, 34, 36, 37 and 38, kept as the record when the book was tightened (days 33-36 at day 37; days 37 and 38 cut to 2 and 1 chapters at day 38) |
| [`maps/`](maps) | Pictures of *The Bright Light* |
| [`../../codex-5e-reference.md`](../../codex-5e-reference.md) | Plain 5e reference moved out of the codex (Parts 1-5, the Quick Reference Card); codex Parts 6-8 override it |
