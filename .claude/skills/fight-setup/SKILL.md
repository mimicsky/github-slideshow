---
name: fight-setup
description: Set up an Ash on Ostrava fight before the first die. It asks the DM's story questions first (what has to happen, who is named, what must be on a body, who knows Tamsin), then sizes the enemy force by the codex table with a script (mission type x league, vehicles, complication, boss meter), rolls the roster, dresses the leaders, sets surprise and positions, lines up the Light's roll call, and saves it all hidden in dm-notes.md. Use it EVERY time a fight is about to start or a shot is about to be fired in the Ash on Ostrava campaign, including an ambush, a boarding, a raid, a patrol met on the road, a snatch that may go loud, or a fight picked up after a context reset with no setup block written. Use it even when the fight looks small or obvious; small fights are where homemade counts slip in.
---

# Fight setup (Ash on Ostrava)

This is the README's **Fight checklist, steps 1-5**, done once per fight. It exists because fights kept starting with a homemade enemy count (the *Hesk Tender*, day 55), allies left out of beats (Varga) and setup facts made up on the spot. Everything here goes **hidden** into `campaigns/ash-on-ostrava/dm-notes.md`. Nothing about the mission type, the count or the boss meter is said to the player (THE BIG TWO: only what Tamsin would know).

The beat-by-beat play is not here: after setup, run the fight with `campaigns/ash-on-ostrava/fight-card.md` and README Fight checklist steps 6-10.

## Step 0: look it up

```
grep -rn -i "PLACE\|ENEMY\|fight\|ambush" campaigns/ash-on-ostrava/dm-calls.md
grep -n -i "PLACE\|ENEMY NAME" campaigns/ash-on-ostrava/dm-notes.md | tail -20
```

Read the "Live now" entry and any earlier setup for this place. **A place keeps its mission type** (codex Part 8, Enemy numbers and tactics): if this place was already sized, use that and skip the sizing below.

## Step 1: the story questions (answer them yourself, in writing)

Answer these from the notes, before any die. They're the DM's questions, not the player's. Ask the player only what is his to decide (who goes, what they carry, how they go in), never anything that hints at the hidden setup.

1. **Why is this fight happening, and what does the enemy want from it?** Defend, ambush, escape, hold a prisoner, buy time. This drives their plan and when they'd pull out.
2. **Does the story need something to happen here?** Only from threads already in play (codex Part 8, rule 5, the twist budget). Check the mission's written twist list in dm-notes. A twist that hangs on this fight comes out here only if the list already has it. If there is no list yet, size the mission (short 0-2, mid 3-5, big 6-8) and write it now. **Never soften or bend the fight to make a beat happen.** If the player's choices skip it, it may never come out.
3. **Who here is named or already known?** Leaders, NPCs met before, nemeses, survivors of earlier fights (dm-notes "Nemeses and witnesses"). Place them by hand with the kit the notes give them. They **count inside** the total, not on top.
4. **Does anyone have to be a certain role?** For example a known sniper, the ship's pilot, a vox man the story put there. Use `role=NAME` on the roller for a whole group of one role, or place one person by hand. Anyone placed by hand still gets traits (codex house rule 9) and the league-best-armour d20 by hand, logged the same way.
5. **Must an item be on someone?** A key, a slate, a ledger, a jar, a code-book: only a thing the story already holds. Write down who carries it and where (pocket, satchel). The rest of the loot comes from the roller, not from me.
6. **Who knows Tamsin or the Light?** For each named or important enemy: d6 1-2 knows him by sight (the day-55 Ilsabet check), unless the notes already say.
7. **Is a story boss here?** A boss the story placed (a Major in his hall) is there whatever the meter says (bestiary bosses.md).
8. **Civilians, hostages, prisoners or bystanders in the fight area?** Who and where.
9. **The ground:** cover, light or darkness, weather, heights, doors, exits. Set distances now, so they don't drift between beats.
10. **Does the enemy expect them?** Alert, wary or unaware. This is the start of surprise in step 5.
11. **Can they call for help?** Is there a vox man or vox-caster (bestiary roles, Vox)? Where would help come from?

Write the answers as one line each in the setup block (template below). "None" is a fine answer. A blank isn't.

## Step 2: size the force (by the table, never by hand)

Set the **mission type first**, from the situation (codex Part 8, Enemy numbers and tactics, rule 1):
- **whole**: whole-Light fight (a stronghold, a war)
- **regular**: regular battle (a compound, a main force)
- **kill**: kill-team mission (a squad's job: a strike, a cell, a convoy)
- **small**: stealth or small (a few guards, a patrol)

Size it for what the place or the enemy is, **not for who the player brought**. An ambush the enemy planned is sized for what they mean to kill.

League and wealth:
- League: the story. If it's open, it's what this world rolled: `python3 wh40k_gear/roll_world.py "WORLD"` (only off the **sector's threat card**, dm-notes; codex Part 8, The world roll). **Never a league that isn't on the card,** unless the story named it. No card for this sector yet: roll one first (`python3 wh40k_gear/roll_sector.py SECTOR`).
- Wealth: `python3 wh40k_gear/roll_enemy.py wealth TYPE`.
- The boss meter's current %: `grep -n -i "boss meter" campaigns/ash-on-ostrava/dm-notes.md | tail -2`.

Then run:

```
python3 .claude/skills/fight-setup/scripts/size_force.py MISSION LEAGUE METER
```

Leagues: cultist, raider, commoner, ork, tyranid (doubled; no wealth roll; monsters in place of vehicles; tell the player it's Tyranids from stage 2 on), tau (rich column; no wealth roll), kroot (a kinband alone), necron (HALF the count; no wealth roll; set the tomb's stage, and only asleep is secret; leave them a way out), eldar (x1-1.25; no wealth roll; they act first unless surprised; pick why they came and where the gate is), drukhari (the Dark Eldar, x1.25-1.5; no wealth roll; they land close and act first if they came to us; they want captives), genestealer (x2.5-3; no wealth roll; half of them come up through the floor; nest = a young cult, garrison = inside the barracks; hidden: never name it to the player before he works it out), votann (the Kin, x1-1.25; no wealth roll; they name a price before beat 1, so it may not be a fight; prospect = scouts, guild = a mine), wildork (caveman orks, x3; orks.md, How they got here), pirate, traitor, halfcult (the half-and-half soldier-cults), traitor_elite. The script rolls the multiplier, vehicles (d6 by mission type), the complication (required for regular and whole fights; a story reason beats its die) and the boss d100. Copy its output into the setup block word for word. If a boss spawns, pick it from `wh40k_gear/bestiary/bosses.md` and set the meter back to 1%.

## Step 3: roll the roster

```
python3 wh40k_gear/roll_enemy.py TYPE COUNT WEALTH [GOD] [team=NAME] [role=NAME]
```

- COUNT is the script's number **minus** the people placed by hand (and an APC's squad if one rolled).
- `team=NAME` when the story says who they are. **A 2d20 that comes up a special team is one from the threat card** if the card has one for that league (reroll with `team=NAME`). A random special team that doesn't fit: a d6, 1-3 reroll, 4-6 a story (bestiary README).
- For a large count, roll in groups (squads of ~5-10). Spread the total across grunts, specialists and a leader.

For each enemy, write in the roster:
- weapon
- armour after any special-team step-up
- the leader d20 from the roller's line
- role
- gun condition
- traits: the roller prints them (TRAITS); somebody placed by hand: `python3 -c "import sys; sys.path.insert(0,'wh40k_gear'); from roll_ally import show_traits; show_traits(N, False, False)"`, with N = 1 for a grunt, 2 for a specialist, 3 for a named enemy

Check the bestiary README for special-team bonuses. **A special team never breaks or surrenders.**

## Step 4: dress them

Open `wh40k_gear/bestiary/roles.md` for every role in the fight.
- **Full build** for leaders, specialists, the named, and anyone Tamsin talks to or who gets away: the roller's LOOK line (a coin for each detail: KEEP it or FLIP it; by hand `python3 -B wh40k_gear/looks.py "ROLE" 3`), then your own on top off the traits, gear, league, wealth, a line of story, and whether they know Tamsin. **Each specialist gets their own, written in the block: 'the rest: greatcoats and mismatched flak' is the slip this line is here for** (the raid on Fourteen; the player asked, day 60).
- **One detail** for each grunt (the roller's LOOK line has it).
- Read the team's own entry for its tactics, and play them that way.

## Step 5: surprise, positions, the Light

- **Surprise:** did they see us first? Re-rule it if the situation changes before the first shot (dm-calls, SLIP: surprise).
- **Trip beams and traps:** if the roster has any (`** SUPPORT`: a trip beam, a bear trap, a wire kit, a mine, a melta trap), roll where each one is now, hidden (a d6: catalogue kit.md, Trip beam; explosives.md, Traps), and write it in the block.
- **Positions:** every group and every Light member, with distances. Saved now.
- **Who is present from the Light.** Read the team list or positions line, not memory. For each of them:
  - health
  - their **Full kit row** on the sheet, read whole, ammo by load
  - specialty and role
  - traits

  **Kell present: +1 to the Light.** New allies in the fight: `roll_ally.py` before their first beat.
- **The roll call order:** list every Light member present. Every one of them gets a line in every beat, even "holds". **And everybody's moves** (the roller's MOVES line for the enemy, the sheet's moves table for the Light): write the one each leader, specialist and Light member means to use first. The player's asked three times for both sides to use them.

## Step 6: save it

Write this block under the "Live now" entry in `dm-notes.md`. Then add the boss meter's new value after the fight (+1 to +5; bosses.md). Commit and push.

```
- **FIGHT SETUP: PLACE (~HHMM day N; hidden; fight-setup skill).**
  - Story: why/what they want: … | must happen: … (twist list: …) | named: … | set roles: … | must-carry: … | know Tamsin: … | story boss: … | bystanders: … | ground: … | expecting us: … | vox: …
  - Force: MISSION TYPE … (why) | league … | wealth d100 … | <size_force.py output>
  - Roster: <roller lines, by group> + hand-placed people (traits, armour d20)
  - Looks: <full builds; one detail per grunt>
  - Never surrenders: … | Complication: … | Vox cap: d10 when the call goes out
  - Surprise: … | Positions: …
  - Light present (roll call): … | Kell +1: y/n | new allies: …
```

## Then

- Open the reply with `Fight checklist ✓ 1-5 (fight-setup)`.
- Go to fight-card.md and README steps 6-10: bonus lines, beat order, every roll.
- Fill the Checked line: `Checked: fight-setup, … · Logged: …`.
- Something came up that no file covers? Rule it once, write it into the roster, and add a CALL line to `dm-calls.md`.
