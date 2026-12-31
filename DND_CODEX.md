# D&D Codex

The standing rulebook for any game I run for you. I am the DM, you are the
player. This is not tied to one campaign: it carries across every game we play.

Based on **D&D 5th Edition (2014 rules)**. Parts 1 to 5 are the rules (now in [`codex-5e-reference.md`](codex-5e-reference.md)). Part 6 is
the part you control. Part 7 is how I run a table. Part 8 is how the same rules
run a Warhammer 40,000 game.

Campaign-specific things — your character sheet, NPCs, session logs — live in a
separate file per campaign, not in here.

---

## How to read this codex (the map)

Like the gear catalogue's table of contents: **read the "Always" sections on every resume (about 660
lines); open the rest only when its trigger comes up.**

**The paper trail (set by the player, day 47): things that connect point to each other.** Any rule, item or entry that depends on another names where that other one is (a "see ..." or a link), both ways where it matters: an item with a gear ability carries an **Abilities:** line to [`wh40k_gear/catalogue/abilities.md`](wh40k_gear/catalogue/abilities.md), and the ability lists the item. Follow the trail and nothing connected gets missed. New rules are written that way from now on. Parts 1-5 are plain 5e reference, switched off
by narrative mode (house rule 4): open them only if the player asks for full rules (they now live in
[`codex-5e-reference.md`](codex-5e-reference.md)).

| Section | Read |
| --- | --- |
| **Part 6:** the settings table, "How the player likes to play" | **Always** |
| **Part 6, house rules 1-6:** near-miss, variant pairing, hidden DCs, narrative mode (health numbers and states), the exchange, shot chains | **Always** |
| **Part 6:** Cover, Roll checklist (with Stacking), A beat, Shots and hits, Breaking and Down, Matches, bouts and knife bouts | **Always** |
| Part 6: Stealth (infiltrators and assassins: going in, moving, coming out, the attack and takedown, the quiet roll; the auspex sweep) | An infiltrator or assassin hides or strikes (an enemy, or Nessa) |
| **A fight is on or starting:** the campaign's **Fight checklist** (Ash on Ostrava: the campaign README), every step, before the first die | **Always, in every fight** |
| **Part 7:** Describing the world (no option menus, layout is free) | **Always** |
| **Part 8:** The reskin, Armour, Weapons (incl. named and rebuilt weapons) | **Always** |
| **Part 8, Gear rules:** "Swapping, recoil and attachment slots" (with Handling), "Gun stats" and "Pack sizes" | **Always** |
| Part 6, house rule 7: stat levels, training reps, the training manual, coaching, books | At the daily tally; training, coaching or a book comes up |
| Part 6, Food | Food is in doubt (a mission, a siege, a bad jump); a cook; food found on bodies or in places (Part 8, Loot, Food on a body; cult food is untested) |
| Part 6, house rule 8: Will | An interrogation or a recruiting attempt |
| Part 6, house rule 9: Traits | Rolling anyone new (enemies, NPCs, recruits); any roll a trait touches |
| Part 6, Rulings made at the table | A situation those rulings cover (looting, white armour, undecided facts) |
| Part 7: Dice are real, Calling for rolls, Pacing and difficulty, Combat, Failure states | Unsure how to call a roll or pace a stretch (Combat and Failure states are superseded) |
| Part 7: End of session (and the book rule) | The end of an in-game day or a session |
| Part 8: Enemy numbers and tactics (mission type x wealth, how they fight, vehicles, new roles) | **Every fight** (the Fight checklist sends you there) |
| Part 8: Loot (incl. the two rare rolls, coin on a body, special teams, enemy stats) | Rolling enemies; a fight ends |
| Part 8: The quartermaster's stock, Shop size by market, The Void Exchange | Shopping, selling, ordering |
| Part 8: Leaving a world: the warp roll | The ship leaves a world or is about to go into the warp |
| Part 8: The sector threat roll (`wh40k_gear/roll_sector.py`) | A game starts in a sector or the Light enters a new one |
| Part 8: The world roll (`wh40k_gear/roll_world.py`) | A world's or mission's enemy isn't set yet: only from the sector's card |
| Part 8: Food at markets (`wh40k_gear/food.py`; catalogue `food.md`) | A market with food; the first visit to a world's market (roll what it grows); buying, selling or cooking food |
| Part 8: Renown | Walking into a new place |
| Part 8: Power rating | The player asks for ratings, or the Full kit changes |
| Part 8: Nemeses | A fight ends (log witnesses); a mission starts |
| Part 8: Crew posts | A crew post matters (cook, smith, surgeon, quartermaster) |
| Part 8, Enemy numbers and tactics, 6: the mission meter | A mission starts; a main objective moves; a new lead turns up; the day ends |
| Part 8: The mission terminal | Briefing a new mission |
| Part 8, Gear rules: Carry (sizes, base carry, carry gear, the d20 carry table, ammo, the random item, fitting); Icon weapons; Finish | Rolling anyone new; what someone can carry or pick up; an Icon or a finish comes up |
| Part 8: Gear rules, the other headings (hot-shot, drop-prone, going Down drops weapons, plasma heat, ammo crates, shields, airborne, gear abilities, power cells, gun condition and jams, refractor and conversion fields, iron halo, doses) | Any of those comes up in play |
| Part 8: Perils of the Warp, Psyker powers | A psyker or the warp |
| Part 8: Custom weapons and crafting, Purity seals, Weapon blessings | Building, sealing or blessing gear |
| Part 8: The hub (its armoury stock and priest still apply); Training at the hub | Training at the hub is superseded (house rule 7); open The hub only at a hub |
| [`codex-5e-reference.md`](codex-5e-reference.md): Parts 1-5 and the Quick Reference Card | Plain 5e; skip (open only if the player asks for full rules) |

---

*Parts 1-5 (The Core Rules; Combat; Conditions; Spellcasting; Rests, Recovery, and Leveling) are plain 5e reference and now live in [`codex-5e-reference.md`](codex-5e-reference.md); Parts 6-8 below override them.*

---

## Part 6 — Standing Table Rules

These apply to every game we play, not one campaign. They are the part you own —
change any line and I play by the new version from then on.

| Setting | Default | Your call |
| --- | --- | --- |
| Edition | 5e, 2014 rules | |
| Ability score generation | Standard array: 15, 14, 13, 12, 10, 8 | Confirmed |
| Are DCs shown | Hidden, always | Confirmed |
| Saving throws | I describe the threat before calling the save | Confirmed |
| Initiative | You roll individually; monsters roll in groups (off in narrative mode, house rule 4; fights run in beats) | Confirmed |
| Initiative ties | Break in the player's favor | Confirmed |
| Free object interaction | Lenient on trivial actions, strict when tactically relevant | Confirmed |
| Rules development | Playtest mode: rules get made and logged during play | Confirmed |
| **Play mode** | **Narrative.** Story first, dice only at turning points | Confirmed |
| Difficulty pacing | Adaptive by encounter, never by moving a fixed DC | Confirmed |
| Leveling | ~~Milestone~~ **XP**, tracked as a running total | Changed by player, session 1 |
| Who rolls your dice | You roll physical dice; say the number and I take it | Confirmed |
| Who rolls monster dice | I do, with a real random roll, shown to you | |
| Do I fudge results | No. The dice stand, including against you | |
| Lethality | Real. You can die, but not from nothing | |
| Critical fumbles on a nat 1 | No. **On a shot or a throw it's just a miss; in melee it's just the number** (house rule 5; the player, Ash on Ostrava day 59), except where a rule gives a natural 1 its own result (a Dirty gun's jam, a thrown grenade, a training fall, a weapon's own entry) | Changed by the player, day 59 (melee) |
| Tracking rations and encumbrance | No (only the food states: Part 6, Food) | |
| Tracking ammunition and spell slots | Yes | |
| Tone | Set in session 1 | |

### How the player likes to play

- **Look it up before anything (set by the player, Ash on Ostrava day 55: 'the rules are there for a reason').** Before any reply, roll, ruling, scene or NPC line, even a stranger's hello, search the campaign's files and this codex for that topic and read what's written; take as long as it takes. Nothing written: say so, rule it once, write it down where the next search finds it. (Ash on Ostrava: the top of the campaign README, THE BIGGEST ONE.)
- **Don't baby him (set by the player, Ash on Ostrava day 47).** When he stops to think, **wait.** Don't list tactical options, routes or plans he didn't ask for, and don't assess his odds for him. Answer exactly what he asks (a rule, a number, what his character can see or knows), then stop. He figures out the plan; his misjudgments are his own.
Standing preferences, set during play. They apply to every campaign.

- **Let the player figure it out.** A clue is shown **once**, plainly, then left
  alone. Don't repeat it, don't have NPCs bring it up again or point at it, and
  don't nudge toward the answer. The player puts it together. If they're stuck,
  they'll say so out of character, and only then does the DM help. Set by the
  player, Ash on Ostrava session 9.
- **Stop after the player's action.** Resolve only what the player does, then
  hand control back. NPCs don't make big moves past it.
  **Don't move, read, think or feel for the player character either** (set by the player, Ash on Ostrava session 10). Example: the player says *"I grab the slate and walk out of the room."* Wrong: the character reads the roster on the way, crosses names off in his head, and heads somewhere. Right: he picks up the slate, walks out, and the scene stops at the door, with what he'd see there; what he does with the slate is the player's next move.
- **Stop at the first new decision point.** When an action has several steps ("let it shut, then we breach"), resolve up to the first moment where things change and the player could choose differently (a door shuts, a breach is about to start), then stop. The player may also say where to stop. Set by the player, Ash on Ostrava session 6.
- **In fights, everyone acts every beat.** Allies and enemies each take their
  own action with their own open roll, every beat, not just the ones the player
  named. The pause-after-the-player rule is about story moves, not combat
  turns. Set by the player, session 5.
- **Speech in quotes** is the character talking aloud; everything else is action.
- **Narrate the player character in second person** ("you"), not his name in the third person, in scenes. (The book stays third person.) Set by the player, Ash on Ostrava session 10.
- **No game terms in the fiction.** NPCs never mention rolls, dice, natural 20s, DCs or modifiers; they describe what they saw. Set by the player, Ash on Ostrava session 10.
- **Name + role, every time.** Every time a named NPC, place or item comes up,
  give the name then what it is, e.g. Hespa-Vor (enginseer), Velk (ice world),
  Officer (Kell's hellgun). Every mention, not just the first.
- **Enemies carry their role tag** (set by the player, Ash on Ostrava session 10). In a fight, every enemy with a bestiary role is named by a short descriptor plus the role, every mention, so the player knows who is who: *Coat guy (gunslinger)*, *Chain-axe guy (berserker)*, *Flamer man (flamer)*; rank and file are *(grunt)*. A named enemy gets both: *Old Wick (Tallow Boys boss, leader)*.
- **Full name and role on every mention, everywhere** (set by the player, Ash on Ostrava session 10). Every ally carries their full tag from the kit table each time they appear: in the math lines, the dice lists and the scene, not only the first time: *Tavi (Light-bringer, demolitions)*, *Kell (Light-bringer sergeant, leader)*, *Tey (Light-bringer, gunslinger)*. A short 'Tavi 1, Sorel 14: missed' is wrong. **The name is the one in the Full kit's first column** (Dace, Isk, Kell): never add a surname the table doesn't give (set by the player, Ash on Ostrava day 34, after made-up surnames slipped in). Enemies use their bestiary class, never a made-up word: *Grate man (assassin)*, not *(blade)*.
- **Detail the scenes** (set by the player, same session). Show what it looks, sounds and smells like, and what each person in the shot is doing, so the player can picture it; keep the math lines compact and the detail in the scene.
- **'Still up' board at the end of every fight beat** (set by the player, Ash on Ostrava session 10). After the scene's math, list every enemy still standing (tag, health number and state, where, what they hold), the Down count, and the Light's hurt and key states (heat, ammo, hazards), so the player can plan the next beat.
- **Narrate each roll line** (set by the player, Ash on Ostrava session 10). A math line says what happened in a few words, not just the numbers: *Kell (Light-bringer sergeant, leader) puts one round into Knife crank man (grunt): 16 + 4 DEX + 2 chain + 1 sight = 23, it rips through him: 30 (Hurt).* The full scene still follows.
- **Dialogue as a script.** Speech is written in play format, one line per
  speaker: `Kell (Light-bringer sergeant, leader): "line"` (speech inside quotation marks; the player, Ash on Ostrava day 36). Action and description stay as prose
  around it. Set by the player, session 4.
- **Describe places in detail, for free,** when asked. Perception is only for
  hidden things. **No text maps;** a drawn picture of the space (a rendered image) is fine when the player asks. Set by the player, Ash on Ostrava session 6.
- **The player rolls physical dice** and gives the raw number; the DM adds
  modifiers. NPC dice and undecided facts are rolled openly with a real RNG.
- **Shop stock only on a visit.** Don't list a quartermaster's or trader's
  stock in the morning summary; show it only when the character goes to them.
  Set by the player, session 5.
- **No repeats.** Save before writing the scene; the save note is just
  "(saved)", never a recap, after any math lines and before the scene. The scene comes last, with only a fight's 'Still up' board after it (the campaign README's reply order).
  NPCs don't re-explain what they already said, and the time and situation
  aren't restated when nothing changed. Set by the player, session 5.
- **The world moves off-screen.** The first time the character meets someone
  after a gap (hours or days), say what that person has been doing meanwhile:
  **training** (logged as their daily rep), **something ordinary** (sleeping,
  cards, writing home), or **something that matters to the story** (talked to a
  prisoner, found something, had a falling-out). Weigh it by what's going on:
  if the player has ordered training, they mostly train; the wounded rest;
  people follow their own worries. Roll openly when it's genuinely undecided.
  Set by the player, session 5.
- **Off-screen rolls** (added at the player's request, Ash on Ostrava day 51). **When:** whenever the
  character comes back to people he's been away from for an hour or more, or after a night. Roll openly:
  the numbers go in the OOC line, the results show in the scene.
  - **Major: d20 (changed from a d6 by the player, Ash on Ostrava day 53).**

    | d20 | What happened |
    | --- | --- |
    | 1 | **A major attack.** An enemy force hits the Light's position in strength (the ship, the base, a post, a convoy). The dice decide there's an attack; **who attacks and why is the DM's call, and it has to make sense** (the mission's enemies, someone the Light has wronged, a faction with a reason; **off the sector's card or already named by the story: the world roll, Part 8**). The DM picks the moment inside the gap: the character is called in on the bead or vox, or arrives into it, and it's **played as a fight** (rolled with `roll_enemy.py`). A rolled attack is the dice's doing, not a twist from the mission's budget. |
    | 2-4 | **Something big, bad.** The DM lists 3-6 complications built from what's going on and rolls among them: a prisoner's move, raiders, protesters, a fire, a breakdown, a supply shortfall. |
    | 5-7 | **Something big, story.** The DM lists 3-6 story moves built from what's going on and rolls among them: a message, news, a thread moving, someone arriving. |
    | 8-14 | **Nothing big.** |
    | 15 | **A windfall.** Something useful turns up: spare stock found, a gift from someone the Light helped, a trader's good deal, food, ammo, coin. |
    | 16 | **A helping hand.** An ally or someone the Light did right by does something useful unasked: a warning, a repair, a watch kept, a ride, a door opened. |
    | 17 | **A fast heal.** Someone hurt (the worst hurt, or roll among the hurt) heals faster than anyone expected: 10 HP better at once, and the rest of their recovery is halved. |
    | 18 | **Someone talked.** A prisoner, contact or witness gives something real and useful, from what they actually know: a slip, a deal, a change of heart. Not a Will break; it has to fit who they are. |
    | 19 | **Major progress.** Something in the works jumps ahead: a build's next stage done, a cipher cracked, a schematic finished, the cure work moving, a trait or technique close. |
    | 20 | **Two good things.** Roll twice on 15-19 (reroll a repeat), or the DM picks two that fit. |

    **Rows 2-7 and 15-20 use what's already going on:** big plot twists still come only from the mission's twist
    budget (Part 8, 5), and nothing here adds a new one.

    **A major attack: how big and how (the player, day 53).** On a 1, roll a **d20 for how big**, then a **d10 for the
    plan**. Who they are, what they want (free prisoners, kill the leader, take the haul, burn the ship) and where they
    hit stay the DM's call, and it has to make sense. Then roll the force with `roll_enemy.py`.

    | d20 | How big |
    | --- | --- |
    | 1-5 | **A probe:** a small team (3-5) testing the defences, ready to pull back |
    | 6-12 | **A raid:** a band (6-12) with a clear target |
    | 13-18 | **An assault:** a large force (13-25), specialists and heavy weapons among them |
    | 19-20 | **All-out:** everything they have (25+), with heavy support or vehicles |

    | d10 | The plan |
    | --- | --- |
    | 1-2 | **Ambush:** they wait on ground the Light has to cross (a convoy, a patrol, the ramp at dawn) and strike first, with surprise |
    | 3-4 | **Full assault:** straight in, in force, from one or more sides; loud |
    | 5-6 | **Stealth:** in quiet, usually at night, to hit one target (the cells, the vault, the armoury, a person) and out before the alarm |
    | 7-8 | **Infiltration:** some are already inside or come in disguised (a delivery, workers, a prisoner) and open the way for the rest |
    | 9-10 | **Barrage:** they hit from range first (mortars, rockets, snipers, a gunship) to soften, then move in, or not |

    **Nobody knows what they couldn't:** no new mechanism is invented to explain a result (the day-51 Kesh
    retcon).
  - **Minor: always happens. d20, one roll per gap. Routine is the baseline: on any result, everyone not
    caught up in it trained to schedule and did their jobs.**

    | d20 | What happened |
    | --- | --- |
    | 1-2 | **Injury.** Roll who (from those on duty), then what they were doing; d6 for how bad: 1-3 a scrape (flavour only), 4-5 Grazed, 6 Hurt. Everyone else: routine. |
    | 3-10 | **Routine.** Everyone trained to schedule and/or did their jobs. Reps and job progress logged. |
    | 11-13 | **The team.** Something inside the team: a conflict, a resolution, a new friendship or rivalry, something new. Everyone else: routine. |
    | 14-17 | **Talk.** A prisoner talked, or someone needs to talk to the character about something: character entry progress, backstory, new stuff. Everyone else: routine. |
    | 18-20 | **Breakthrough (minor).** A step forward, never a finished job: partial progress on a schematic, a step toward a trait, a new technique or ability learned, or extra reps for hard work. Everyone else: routine. |

- **Passive scores** (kept by the player, Ash on Ostrava day 52). When someone hides something from the
  character and he isn't actively looking (a lie, a bluff, faking sleep, a tell), the DM rolls their
  attempt against his **passive score: the skill's bonus alone, no base 10** (changed by the player, Ash on Ostrava
  day 54: 10 + the bonus was too strong; Tamsin: passive Perception **10**, passive Insight **6**) (passive Insight for lies and tells, passive
  Perception for things seen or heard), instead of asking for his d20 or rolling it for him. Shown openly in
  the OOC line. When he actively looks or reads someone, he rolls the skill as usual.
- **Don't roll ordinary dialogue.** NPCs answer from their own character, history
  and what they know. Rolls are for real turning points, real refusals and
  genuinely undecided facts, not for how a conversation goes. Set by the player,
  Ash on Ostrava session 8.
- **NPCs only know what they could know.** A character knows something only if
  they saw it, were told it, or heard it from someone who could have; if it's
  gossip, the fiction shows who passed it on. No one knows a thing just because
  the player does. Set by the player, session 5.
- **Listeners only understand what they could know, too.** When an NPC mentions a person, place or event, the listener reacts as someone who knows it or doesn't (a prisoner doesn't know who Corvane is; the NPC either explains or the listener is lost). Set by the player, Ash on Ostrava session 10.
- **Clean up as we go (set by the player, session 9).** The campaign sheet holds
  current state only; during play, delete or shorten anything closed or no longer
  useful in the same save, instead of letting it pile up.
- **Daily tally sheet (set by the player, session 9).** Whenever the game clock
  passes into a new day, show a tally of the day just ended before the next scene:
  each person's reps (what they did, hours or actions, +0.1 each) and their new stat
  levels. The player wants to see progress, not take it on trust.
- **Show the math.** Every roll is written as (die + bonuses = total), e.g.
  (12+6+1+2 = 21): the die, the stat bonus, then each other bonus, then the total.
  Contests: (ours = total vs theirs = total). DCs stay hidden. Set by the player,
  Ash on Ostrava session 9 (replacing 'don't show the math', session 5).
- **Hidden DCs, near-miss partials, the exchange** for melee (house rules 1, 3, 5).
- **Explain setting lore briefly** out of character when asked, limited to what
  the character would know. Use references the player knows (Darktide for 40k).
- **The player is a collector.** Put interesting things in the world to find and
  keep; invented gear is fine if it fits the setting.
- **Fewer freebies.** Gear is earned through salvage, trades and risk.
- **The player may propose** blessings, mods and backstory; the DM judges fairness.
- **Save state** to the campaign files and push after anything important.
- **Full kit (set by the player, Ash on Ostrava session 10).** A campaign keeps a **Full kit** table (in its campaign sheet): each person's standing loadout. 'Full kit for everyone' means exactly that table, unless the player says otherwise for a mission. **Keep it current in the same save:** whenever something is used up, lost, swapped, fitted, found or handed out (ammo, grenades and attachments too), change its row; don't add gear the player hasn't assigned. **A campaign's shared container is open stock: anyone may take from it if they want; update both the person's row and the container's count.** Power ratings are re-run from it.

### House rules

Rules we changed on purpose. I add a line here every time we make a ruling that
differs from the book, so we stay consistent later.

### 1. Near-miss partial success on ability checks

If an ability check misses the DC by **1 or 2**, it is not a flat failure. You
get what you wanted in a reduced or costly form, and I narrate the cost.

| Check | DC 15, you roll 13 or 14 |
| --- | --- |
| Athletics to climb | You reach the top, winded, and something falls from your pack |
| Perception to scan a room | You catch one thing, not everything |
| Stealth past a guard | You get through, but he half-noticed something |
| Persuasion on a merchant | He agrees, at a worse price or with a condition |

Scope of the rule:

- **Ability checks only.** Attack rolls and saving throws are untouched, **except where a rule names it:** grenade throws, launcher and mortar shots (a miss by 1-2 is a half effect: Hollis's role rule; bestiary roles, Mortar team) and the medic's patch roll.
- **Attack rolls** keep meet-it-beats-it. A tie hits. Attacks already have
  granular outcomes through damage rolls and crits, and shaving 5% off every
  attack would quietly punish martial characters far more than casters.
- **Saving throws** are untouched. Half damage on a successful save is already
  a partial-success system.
- A natural 1 on an ability check is still just a low roll, not an auto-fail,
  so the near-miss band never triggers off it.

### 2. Variant ability pairing on skills

A skill is normally locked to one ability. Under this rule, when the *way* a
character attempts something clearly runs on a different ability, I swap the
ability and keep the skill.

| Pairing | When it applies |
| --- | --- |
| STR + Intimidation | Menacing through raw physical threat rather than words |
| INT + Stealth | Planning a route around patrols rather than moving quietly |
| CON + Performance | An endurance act: an all-night song, a drinking contest |
| WIS + Deception | Reading what someone wants to hear and feeding it back |

How it works:

- Skill proficiency still applies normally. Only the ability modifier changes.
- **I call it, not the player.** The default pairing stands unless the action
  clearly isn't the standard one. This is not a menu to shop from for whichever
  ability happens to be highest.
- A player may suggest a pairing, and I either take it or name the one that fits.

### 3. Hidden DCs

I don't announce the target number. The player rolls, gives the number on the die (the DM adds the modifiers), and I
narrate what happens. This keeps the tension in the fiction rather than in the
arithmetic.

The trade-off is deliberate: the player can't calculate whether a resource is
worth spending, and decides on instinct and my description of the situation
instead. I compensate by describing obstacles in enough detail to judge them.

---

### 4. Narrative mode

The default way we play. The rules in Parts 1 to 5 stay in this book as
reference, but they are not run at the table unless we switch modes.

What is switched off:

- Initiative, turn order, and rounds
- The action / bonus action / movement economy
- Armor Class (to-hit runs on the hidden number and the roll checklist instead: Part 6, Shots and hits)
- Opportunity attacks and positioning in feet (cover: Part 6, Cover; distances in metres; fights run in beats: Part 6, A beat)
- D&D hit points (replaced by the small health number below)

What stays on:

- **Outside fights, one d20 at genuine turning points.** **In a fight, every action is its own open roll** (A beat,
  the exchange, shot chains: set later by the player; this line first said 'a fight is two or three rolls').
- **Social scenes get rolled too.** Any time the other person has a real reason
  to say no, or the player is taking a genuine risk with someone, that is a roll.
  Not a check on whether an ally likes them, but a real test whenever refusal,
  anger or betrayal is actually on the table. Added at the player's request in
  session 1, after an oath that should have been rolled and wasn't.
- **The character sheet as fiction.** Hallvard being strong, tough and fast
  still decides what I call easy and what I call hard. The numbers inform me,
  they just don't get announced.
- **Real rolls, real consequences.** I still roll honestly and a bad roll still
  costs something. Death is still possible, it just arrives through the story
  rather than through a hit point total.
- **Hidden DCs, told saves, no option menus.** All unchanged.

**HP: hit points (set by the player, Ash on Ostrava day 54: 'I like HP points... just do it').** Health is now counted
in **HP**: **an ordinary person has 50**, and more with CON (below).

| HP | State | Meaning | Effect |
| --- | --- | --- | --- |
| **41-50** | Fine | Untouched or scratched | none |
| **31-40** | Grazed | Nicked, bruised, breathing hard | none |
| **21-30** | Hurt | Bleeding, slowed, still dangerous | **-1 on rolls** |
| **11-20** | Badly hurt | One more bad exchange from going down | **-2 on rolls, no sprint** |
| **1-10** | Down | Out of the fight (as below); **enemies roll the survival d6 after the fight** | out |
| **0 or less** | Dead (enemies) | **The Light never go below 1 from a hit:** they stop at 1, Down, and die only if finished off | dead |

**CON makes you tougher (the player, Ash on Ostrava day 60): +5 HP for every full 10 of CON, on top of the 50.** CON 15 is 55,
CON 25 is 60, CON 30 is 65. For the Light and anybody whose CON is written down; enemies off the roller keep their role's HP.
The states above don't move: a man with 65 is Fine down to 41, Grazed at 31-40, and so on. When CON crosses a ten, his HP go up
by 5 at once.

**How injuries show in the story (the player, Ash on Ostrava day 54; DRAFT).** What a scene can say about someone, by their
state, and how long it lasts. **Colour, not extra penalties:** the only penalties are the state's and the limb wounds'.

| State | What the story can say | How long it shows |
| --- | --- | --- |
| **Fine** (41-50) | Nothing wrong. Old scars, stiffness after hard training, a welt from the mat: flavour only | n/a |
| **Grazed** (31-40) | **Minor or almost-healed:** cuts and bruises, a stitched graze, sore ribs, a limp that doesn't slow them, breathing hard after a fight | **Until they're back to Fine** (a d4 of days a 10 HP); mention it as colour, never as a slowdown |
| **Hurt** (21-30) | **Real wounds:** blood through the dressing, a bad limp, an arm held close, pale and sweating, wincing on stairs | While Hurt (-1), then it fades to Grazed as they heal |
| **Badly hurt** (11-20) | **Serious:** can't run, shaking, needs a shoulder to walk, grey-faced, close to passing out | While Badly hurt (-2, no sprint): days of rest |
| **Down** (1-10) | **Out:** unconscious or unable to fight; carried, or lying where they fell | Until patched (back to Hurt) or healed |
| **Limb wound** (any state) | The arm or leg that took it: a bandaged forearm, a hand that won't close, a dragged leg | -1 each, until a medic patches it (one a patch) or it heals |
| **Training strain** | A strained shoulder, back or wrist: careful, sore, rubbing at it | An hour's rest (house rule 7, hard training) |
| **Scars** | Once healed, a scar can stay as part of who they are | For good, if it's a good story |

**Damage: every hit that gets through rolls its weapon's damage.** Armour still decides
whether it gets through at all (Part 8, Armour: shrugs, solid hits, Too weak to matter); the damage roll is only for
hits that get through.

| Weapon family | Damage |
| --- | --- |
| **Weak** ( bare hands, scrap arrows, the tin-can bomb, a weak gun past its range) | **d6 + 2** (3-8) |
| **Pistols and light guns** (laspistols, stub pistols and revolvers, autopistols, needle pistols, SMGs and machine pistols) | **2d6 + 2** (4-14) |
| **Rifles** (lasguns, lascarbines, autoguns, stub rifles, shotguns past close range, bows with metal or steel arrows, frags in the blast) | **2d6 + 3** (5-15) |
| **Hard hitters** (hellguns and hellpistols, hot-shot, heavy stub, heavy auto, heavy belt stubbers, multi-lasers, flamers) | **2d6 + 5** (7-17) |
| **Bolt weapons** | **3d6 + 4** (7-22) |
| **Plasma** | **3d6 + 6** (9-24) |
| **Anti-armour** (melta, lascannons, kraks, missiles, demo charges) | **4d6 + 8** (12-32) |
| **Melee, light** (knives, short blades, batons) | **2d6 + 1** + STR bonus |
| **Melee, medium** (swords, axes, maces) | **2d6 + 3** + STR bonus |
| **Melee, heavy** (two-handers, mauls, great axes) | **2d6 + 6** + STR bonus |
| **Chain weapons** | their class **+ 2** |
| **Power weapons** | **3d6 + 4** + STR bonus |

- **More on top:** a crit, a shotgun's close blast, heavy bolts, a melta up close, a guaranteed-crit takedown: **+10 on the damage**
  each ('does 10 more HP' in an entry). **A crit against armour that would have shrugged the hit does 10 flat.** **Half damage:
  half the roll, rounded up.**
- **A gun's accuracy (the player, Ash on Ostrava day 60):** HP on or off every hit that gets through (Part 8, Gear rules, Gun
  stats): it goes on the damage roll before armour halves it.
- **Wear-down:** every 6 shrugged hits (8, 10 for the heavy tiers) **take 10 HP.** **Non-lethal** hits (bare hands, sleep
  darts, limb shots meant to take alive) **stop at 1: Down.**
- **Patches give back 10 HP** (a near-miss patch 5); **a Down patient comes back at 30 (Hurt)**; never above their full HP.
  **Healing: each 10 HP missing (rounded up) takes a d4 of days.**
- **Who rolls damage:** **the DM, openly, on the roll line, for everyone, Tamsin included** (the player, day 54: 'you do the
  d6, I'll do the d20'). The player still rolls Tamsin's d20s.
- **More HP than most:** Zealot and Skitarius **60**; brutes, mutant chargers, Ogryns and human bosses **70**; monster
  bosses **90**. **Orks 60, their Nobs 70, gretchin 20** (bestiary orks.md, day 55). **Tyranids 10-70 by the bug, their monsters 80-110, no state penalties, and they fight to 0: no Down** (bestiary tyranids.md, day 55). **T'au and Kroot 50, their suits 60-130, drones 20** (bestiary tau.md, day 55). **Necrons 80-140, scarab swarms 20, no state penalties, no Down, 20 HP back a beat, and the fallen can stand up again** (bestiary necrons.md, day 55). **Eldar 50, an Exarch or Autarch 70, their dead in wraithbone 90-200 with no state penalties** (bestiary eldar.md, day 55). **Dark Eldar 50, their made things 60-180 with no state penalties and no Down** (bestiary drukhari.md, day 55). **Genestealer cults 50, Purestrains 30 and Aberrants 90 with no state penalties and no Down** (bestiary genestealers.md, day 55). **The Kin (Votann) 60, their scouts 50, their heavies 70-90; Beserks and Ironkin have no state penalties and no Down** (bestiary votann.md, day 55). Short tracks: a 2-step mastiff **30**, a poxwalker **20** (no state penalties, as before).

**Down, crits, patches and bleeding, in HP (rewritten day 60, when 'steps' went: the player, 'yeah do that').** An old line somewhere that still says 'a step' means 10 HP; 'half a step', 5; '3.0', 30; 'an armour step', 2 AP.

- **An enemy at 0 or less is dead.** One left at **1-10 is Down** and rolls the survival d6 after the fight (1-3 dead); **any hit on
  him while he's Down that gets through his armour finishes him: no d6** (the player, day 48). **Non-lethal hits stop at 1** (unarmed
  blows, limb shots, sleep darts: Rulings, Unarmed knockouts). **The Light stop at 1:** they never die from the hit that drops
  them, only if finished off or hit again while Down (Breaking and Down).
- **A crit does 10 more HP**, except against armour that would have shrugged it, where a crit is **10 flat**, and against armour the
  weapon is Too weak to matter for: nothing (Part 8, Armour).
- **Patches give back 10 HP** (bestiary roles, Medic), never above their full number; **a Down patient comes back at 30 (Hurt)**. **Topping
  up a lone 5** (45 to 50) comes free with any successful patch roll and doesn't use the medic's once-per-person. **A near-miss
  patch** (the roll misses by 1-2) gives back **5** (DM's defaults, day 48).
- **Bleeding (the Light only; set by the player, day 48, 'only do bleeding for the Light so it's not even more you
  have to do').** **Dropping to Badly hurt: roll a d4; on a 1 he's bleeding. Going Down: he's always
  bleeding.** **Anyone stops it, a regular person included** (the beat's main thing, a field dressing, no roll: as Tamsin
  dressed his people in the field), and so does a medic's patch or a Haemostat stim (catalogue drugs.md). **Stopping it
  gives no health back: only a medic heals someone back up from Badly hurt or Down** (**or a trauma pack**, once a day per person: catalogue kit.md; the player, day 56) (Rulings, a non-medic patching;
  the player, day 48). **Left 3 beats with no help:** **his recovery after the fight takes a day
  longer** (Healing between fights, below). Bleeding costs no health in the fight. Enemies don't bleed (bookkeeping).
- **Healing between fights (settled by the player, day 48; it is how the Light's wounds have been played):** what a field
  patch doesn't give back comes back with rest. **Each 10 HP missing takes a d4 of days of rest** (roll one d4 for each 10 and add them; **a last 5 takes half its roll, rounded up**). **A medic's care roll** (d20 + WIS + 4
  against 15, once per patient; **+2 aboard with a cook**) **takes a day off**, never below one day. **The ship's surgeon
  halves the time** (rounded up). **Fast healer: a day less; Slow healer: a day more** (never below one day). **Starving:
  no healing.** A patch in the field still works at once (above).
- **Bruises heal faster than wounds (the player, Ash on Ostrava day 56; numbers the DM's).** HP lost to something **non-lethal**
  (bare hands, a mat bout, practice blades, a training strain) heals easier: **+4 on the patch roll and on the medic's care
  roll**, and **each 10 HP missing takes a d2 of days, not a d4**; with the care day and the surgeon's halving it can drop
  under a day, down to **half a day**. Someone hurt both ways: the bruises heal by this rule, the wounds by the old one.
  Broken bones, blades, bullets, burns and poison are wounds.
- **What does a flat 5 HP** (the last eight picked by the DM at the player's call, day 48; each is in its own entry):
  a near-miss "half effect" where a hit would do its damage (Hollis's grenades, a mortar's near-miss); laspistol-punch
  guns against flak (las.md); **bare hands** (a fist, a kick, a shoulder: knuckles, a pommel or anything in the hand make
  it 10 HP); **the tin-can bomb**; **scrap arrows**; **a flak shell's near miss**; and **the worst guns past their
  range: the pipe pistol and the 'Ironside Cutpurse' holdout past ~10 m, the 'Ironside Trinity' pocket revolver past ~20 m, the rivet gun
  past ~15 m, the nailer past ~5 m and the junk shotgun past ~8 m.**

**Some roles and gear add more, so check them** (each in its own entry):
- **More HP than most:** **Zealot 60**, **Skitarius 60**, **Executioner 60**, **Brute, mutant, mutant charger and Ogryn 70** (settled by the player, day 48),
  **human bosses 70**, **monster bosses 90**. All in `wh40k_gear/bestiary/roles.md` and `bosses.md`. **At 41 and up anybody's Fine,
  31-40 Grazed; neither has a penalty.** **Monster bosses** keep their own stage names (bosses.md) and **take no state
  penalties** unless their entry says so (DM's default, day 48).
- **Fewer HP** (beasts, cyber-mastiffs, poxwalkers): a mastiff 30, a poxwalker 20. They **take no state penalties** (they fight at
  full until Down) and are **written as the number only** (`Mastiff 30`) (DM's default, day 48).
- **Ignoring the penalties:** a **stimm** ignores Hurt while it lasts; a **concentrated stimm** makes Badly hurt fight as
  Hurt; **rot-stimm** ignores Hurt and Badly hurt; **berserker** and **chem-doctor** doses ignore Hurt (`drugs.md`;
  roles.md, Berserker and Chem-doctor).
- **Keeping on after Down:** **Khorne-blessed** fight one more beat; berserkers with doses left fight a beat after Down
  (`heretic.md`, Blessed cultists; roles.md, Berserker).
- **Soaking hits:** **Nurgle-blessed**, the first hit does nothing; **Tzeentch-blessed**, one hit a fight misses
  (`heretic.md`); **Tamsin's Defense style**, some hits that would make him Hurt only shake him (campaign sheet).
- **More on a hit:** some weapons do 10 more HP (their catalogue entries); a **crit** does too, except against armour that would have
  shrugged the hit (Part 6, Shots and hits; Part 8, Armour).

The honest trade-off, stated so it isn't a surprise later: when dice stop
deciding every exchange, the DM decides more. Some tension becomes theatrical.
Rolling at the real turning points is what keeps it from becoming a story the
player is merely watching.

Switching back to full rules is a sentence at any time.

---

### 5. The exchange: opposed rolls, parry and block

Replaces static defense in fights that matter. Melee becomes a back-and-forth
where defense is an action rather than a number.

**How one exchange works.** The attacker rolls. The defender rolls. Compare the
totals:

| Defender's total vs attacker's | Result |
| --- | --- |
| Lower or equal | The attack lands |
| 1 or 2 higher | **Block.** No damage. It stops that swing only: the attacker keeps initiative and the chain carries on (Melee chains, below) |
| 3 or more higher | **Parry.** No damage, and **initiative flips.** The defender swings **next beat** |

**Gear abilities change the exchange** (day 47): a **Heavy Attack** (any melee weapon) gives the defender +3 but has no block band, and hits harder; a **Wide Slash** (two-handed) can hit two. Both in [`wh40k_gear/catalogue/abilities.md`](wh40k_gear/catalogue/abilities.md).

**The unparryable blow.** A **raw d20 of 17 or higher** cannot be parried or
blocked at all. It lands. This is the raw die, not the total — otherwise the
threshold means something different for every character depending on their
modifier.

**A natural 1 is just the number (set by the player, Ash on Ostrava day 59).** On a swing or a defence, armed or bare-handed,
a 1 is a 1: add the bonuses and compare the totals as usual. It lands if it still beats the defence; no automatic miss and
no fumble, for either side. **A weapon whose own entry does something on a natural 1 still does it** (a chain that stalls, a
blade that cracks: catalogue melee.md). Shots and throws are unchanged: a natural 1 there misses.

**Scope, and why it is limited:**

- **Any individual opponent.** Named or nameless, officer or sentry. There is no
  "important enough to duel" test — if you are trading blows with a person, you
  are in an exchange.
- **Mobs stay narrative.** When a crowd is pressing rather than individuals
  trading, the DM describes the pressure and does not roll an opposed die per
  body in it.
- **Swings chain** (Melee chains, below; Part 6, A beat): each exchange above is one swing and its defence; light weapons chain up to 3 swings a beat, medium and heavy 2. **A defender can answer two attackers a beat.** The third and any beyond
  get through undefended.

#### Melee chains

- **Melee chains** (set by the player, Ash on Ostrava session 10, to balance melee against shot strings): melee swings chain like shots. **Light weapons chain up to 3 swings a beat; medium and heavy weapons up to 2.** Each swing is its own exchange; the defender answers each (the chain doesn't count as extra attackers). **Only a parry ends the chain** (and flips the initiative as normal). **Moving mid-chain (the player, Ash on Ostrava day 47):** between swings the attacker may step to a new target, **up to 5 m of movement in all across the chain in a beat** (on top of the beat's own move), e.g. drop one man, 2 m to the next, 3 m to a third; **switching target is -1, as in a shot string.** A **block** just stops that swing's damage; the chain carries on. The raw-17 unparryable blow applies to every swing. It works the same for enemies. **Classes (DM default; the player may move a weapon):** *light*: knives and daggers (combat, power, chain and throwing knives, shanks, needle-blades), machetes, hatchets; *medium*: one-handed swords, chainswords, axes, batons and mauls (Shameholder, Promise Holder, power swords, shock mauls, combat axes, trench clubs); *heavy*: two-handed weapons (chain axes used two-handed, great hammers, flails, Ogryn and brute weapons).
- **Anyone can throw a one-handed blade, axe or club** (the player, Ash on Ostrava day 55): ~10 m, d20 + DEX, its own damage and AP, one throw,
  and then it's out of your hand. Weapons made for throwing keep their own entries (reach, strings).
- **Two weapons:** see **Dual-wielding** below. (The old rule, two weapons turn a block into a parry, was
  dropped by the player on Ash on Ostrava day 35.) A second weapon never raises the two-attacker cap.

#### Dual-wielding

- **Dual-wielding (set by the player, Ash on Ostrava day 35).** A weapon in each hand:
  - **Two melee weapons:** **+1 swing on the chain** and **+1 on every attack** in the exchange (attacks
    only: **no bonus on defence**, and blocks stay blocks). Going **back to guns afterwards costs a beat**
    (a main thing) to put the blades away and draw.
  - **Two one-handed guns** (pistols, machine pistols): fire both at once and the **string doubles** (each
    gun's limit added together, e.g. two hellpistols 3 + 3 = 6), but **every shot in it takes -3**. The shot
    chain, swap and recoil rules run as normal across the whole string; a hair trigger's +1 counts once, on
    the first shot; Tamsin's Extra Attack (2) adds its one shot after the doubling. **Or** fire just one
    (**no -3**, its normal string) and keep the other up as the reload: when the first runs dry, switching
    to the loaded one costs nothing, so no reload beat.
  - Two-handed weapons can't be dual-wielded, and a shield takes the off hand.
- **Position decides how many can reach you.** Space, not willingness, limits a
  crowd. In open ground three or four can get at one man, so he answers two and
  the rest land. In a gateway, doorway or corridor only one or two can reach him
  at all, and he can answer every one of them.

That last point is the tactical weight of the rule. Holding a door stops being
flavour and becomes the correct answer to being outnumbered, and walking out
into the open stops being brave and becomes arithmetic.

#### Which stat the exchange uses

**Which stat the exchange uses (finesse; set by the player, Ash on Ostrava session 10).**
Both sides roll the stat their weapon runs on, attacking *and* defending:

| Weapon | Stat |
| --- | --- |
| **Finesse:** knives, daggers, bayonets used in hand, short blades, light sabres | **the better of STR or DEX** |
| **Strength weapons:** chainswords, axes, mauls, hammers, power fists, long blades (e.g. Promise Holder) (the row was "Heavy"; changed with the player, day 36 cleanup, so "heavy" only means the chain class) | **STR** |
| Unarmed: grappling and shoving | STR |
| Unarmed: slipping and dodging | DEX |

#### Knife defence and dodging

**Knife defence is footwork, not blade-on-blade:** with a knife, a *block* (1-2 higher)
is narrated as a **slip** (dodged, the attacker keeps going) and a *parry* (3+ higher) as
an **evade and counter** (dodged or the arm checked, initiative flips). Same math.
**Dodging instead of parrying (DM default, Ash on Ostrava day 34; the player may change it):** any defender may
dodge with footwork instead of using their weapon: **d20 + DEX**, plus proficiency only if trained in Acrobatics
(Tamsin: Remarkable Athlete +2 instead). Same math: a block is a **slip**, a parry an **evade** (initiative flips);
a raw 17+ still can't be dodged.
**Knife bouts on the mat** (blunted knives, chalked edges): the roll and the scoring are in Part 6, "Matches, bouts and knife bouts".

---

### 6. Shot chains

**See also (day 47):** a shooter can give up the string for one precise shot instead: [Precision Sacrifice](wh40k_gear/catalogue/abilities.md#precision-sacrifice) (+1 per shot given up, up to +3; every gear ability has a 3-beat cooldown).

Added at the player's request in session 5, Ash on Ostrava, because the dice had
felt too kind. When anyone fires more than one shot in a string at a moment that
matters, every shot is its own d20, and each result tilts the next.

| Shot | Hit | Miss |
| --- | --- | --- |
| First shot | +2 to the next shot | -1 to the next shot |
| Every later shot | +1 to the next shot | -1 to the next shot |

- **No stacking.** Only the previous shot's result applies, so the modifier is
  always between -1 and +2.
- A plain bonus or penalty, **not** 5e advantage.
- **Enemies use it too.**
- Normal crits still apply (Tamsin: 19-20). The near-miss rule does not apply,
  because these are attack rolls.
- **Narrative mode still governs.** Mobs stay narrative; the chain is for
  strings of aimed shots at turning points, not every trigger pull.

---

### 7. Stat levels and training reps

Added at the player's request in session 5, Ash on Ostrava. Replaces 5e ability
scores and Part 8's once-per-stay training.

- Each of the six stats runs **1 to 100**. Every full 10 levels is **+1** to
  rolls using that stat (level 40 Strength = +4).
- Converting old scores keeps the old modifier: level = (score - 10) x 5,
  minimum 1.
- **Proficiency stacks on top** as before and still rises with character level.
- **Training reps (revised by the player, end of session 9).** **+0.1 per hour of
  training** in a stat, and **+0.1 per action in play** that counts (a kill, a
  successful roll, a hit taken and stayed up through, an order, a clever play). No
  daily ladder, no cap. **Everyone who trains earns it: the player and every ally.**
  The DM tallies at day's end. A normal ship day on the training plan counts as
  **6 hours** of the plan's drill (+0.6) unless the scene says otherwise. See the
  training manual below for what counts.
- Sharp edges already earned under the old rule stay until used.
- **Mastery at 100 (set by the player, Ash on Ostrava day 48; no prestige reset).** A stat that reaches **100** keeps its
  **+10** and earns **one mastery perk** for that stat. Reps keep counting past 100 on a **mastery bar**: **every 10.0 more
  (100 reps) earns another perk, up to 3 per stat.** Nothing resets. Pick from the stat's list (each perk once):
  - **DEX:** *Steady hands* (recoil -1 on every gun, on top of parts); *Fast hands* (a reload or top-up costs only the short
    move); *Quick swap* (switching weapons in hand is free).
  - **STR:** *Iron grip* (can't be disarmed; fires a heavy weapon one-handed); *Bull* (a kicked door or forced lock opens, no
    roll); *Pack mule* (carries a downed ally at full run-and-gun distance).
  - **CON:** *Second wind* (once a fight, a hit that would hurt him bounces off); *Hard to kill* (**+10 HP**; day 60: it was a survival d6 the Light never roll;
    dropping to Badly hurt never makes him bleed); *Battle hardened* (every healing roll's recovery time is 2 days shorter; the player, day 48, replacing Iron gut).
  - **INT:** *Field fix* (clearing a jam costs only the short move); *Quick study* (books and manuals in half the time);
    *Read the kit* (once a fight, the DM tells one true fact about an enemy's gear).
  - **WIS:** *Commander's voice* (his orders give +3, not +2); *Battle sense* (once a fight, the DM points out one enemy he
    can't see); *Gut feeling* (once a mission, the DM warns of one ambush or trap before it springs).
  - **CHA:** *Second chance* (once an interrogation, a failed will-check line can be tried again); *Rally* (allies within
    shouting range +2 on break checks); *Haggler* (shop prices 10% off).

**Training manual (set by the player, session 9).** What counts. **Training: +0.1 per
hour. In play: +0.1 per action.** The DM tallies the player's and the Light's reps at
day's end, from the training plan and from what happened in play.

| Stat | Counts as training |
| --- | --- |
| STR | Working out (lifting, bodywork, anything mostly muscle), sparring and mat matches, melee drills (chain axe on the post, sword forms), hauling heavy kit or crates, carrying a wounded man, climbing, breaching by hand; **a successful STR roll** in play (e.g. breaking the frozen clamp); **a melee kill** |
| DEX | Range work, quick-draw drills, throwing knives or grenades at marks, stealth and crawlway practice, flying (pilots), lift-pack hops, fine handwork (lockpicking, trigger work); **a successful DEX roll** in play (a dodge, a dive, a clean draw); **a shot or thrown kill** (gun, thrown knife, grenade) |
| CON | Runs and heavy-kit marches, cold, void and gas drills, holding a post through a long watch in bad conditions; **a successful CON roll** in play (beating poison, plague, gas, cold); **taking a hit and staying up**: a hit that only shakes you (it bounces off) or costs them 10 HP or less (not two, not Down) |
| INT | Reading manuals, cipher and vox work, repairs and crafting, studying plans and maps, reading slates and ledgers for intel; **a successful INT roll** in play; **DM's call: a clever play** (the player thinks of something genuinely smart that works: a trick, a plan, a deduction, a use of the ground; no roll needed). The DM marks it in the scene as *(clever play: INT rep)* |
| WIS | Coaching others, **commanding** (+0.1 per order given in play; anyone who gives orders: the player, Kell, Varga), treating the sick and wounded, tracking, standing a real watch, reading people in an interrogation, prayer and vigil; **a successful WIS roll** in play (Perception, Insight, resisting fear or the warp) |
| CHA | Briefings and speeches, bargaining and trading, interrogation talk, leading a drill, recruiting, **a deep talk** (a real heart-to-heart, not small talk); **a successful CHA roll** in play (a bluff, a threat, a persuade); **DM's call: earned respect** (someone shows real respect for what the player said or did; marked *(respect: CHA rep)*) |

- **Coaching (set by the player, Ash on Ostrava session 10).** An hour of training with
  a coach working one-on-one (or with a small group) beside the trainee gives the trainee
  **+0.1 extra** in that stat: **+0.2 an hour** in all. It costs both people's time: the
  coach earns their own coaching rep (WIS +0.1 an hour) and does nothing else in that hour.
  The coach should know the thing they're teaching (a rifle shot can coach breathing and
  flinch for a pistol, not knife work).
- **Hard training (set by the player, Ash on Ostrava day 37).** Training pushed past comfort:
  **+0.2 an hour** in the stat (instead of +0.1). **Tamsin or Kell must be there the whole
  time**; nobody hard-trains alone. **After each hour, roll a d20 for each trainee** (the DM
  rolls openly; the trainee's stacked penalty applies to it):
  - **1-3: hurt (a training knock: no HP lost).** A strain, a burn, a pulled shoulder: off the line, **resting for an hour**.
  - **4-10: tired.** **-1 on all their rolls**, the next hourly d20 included. **Penalties stack**
    each time (-1, -2, -3...) **until they rest**.
  - **11-20: a little tired, no penalty.**
  A rest of an hour clears the stacked penalties (DM assumption, day 37). Coaching on top still
  adds its +0.1 (DM assumption, day 37: so hard training with a coach is +0.3 an hour). Range
  debt hours served as hard training still count as range debt hours.
  Example (the player's): hour 1, d20 10: tired, -1. Hour 2, d20 8 - 1 = 7: tired again, -2;
  a shot of 11 is rolled as 11 - 2.
  **On a run-and-gun course, two laps count as one hour** (the player, Ash on Ostrava day 37): the hourly d20 comes every two laps.
  **The bar ladder (the player's design, Ash on Ostrava day 54):** a hard-training lift contest, one at a time while the rest watch and cheer: a set on the bar (bring it down, push it up), **d20 + STR bonus** (no proficiency, as the day-50 weights with Morcant), **first set vs 5 (an easy warm-up; the player), +2 for each plate added after a good set (7, 9, 11, 13...) until a fail**; the best set made is the score. Each set made is a successful STR roll (+0.1); the session counts as hard training (+0.2 an hour, the hourly d20). The tired penalty applies to every set once it's stacked.
  **The sandbag course (the player's design, Ash on Ostrava day 37):** knee-high sandbags across each lane line (vaulted, not rolled), waist-high walls in the exit and entry doors (**rolled: d20 + the better of STR or DEX, minus any tired penalty, vs a hidden number; fail = a scramble, -1 on the next shot; natural 1 = a fall, d6: 1-2 hurt (rest an hour), 3-6 bruised (-1 on the next shot)**). Shots on the move after each vault: run and gun -2; one, two or three per lane as called (a lane's shots are a string: the chain and recoil apply); a natural 1 on a shot is a stumble.
- **Books (set by the player, Ash on Ostrava session 10).** Every book has a **reading
  time** (hours), a **stat** (the one its subject trains: a shooting manual is DEX, a
  smithing or vox manual INT, an interrogation manual CHA), and a **completion bonus**.
  Hours spent reading count as normal training (+0.1 an hour). **Finishing the whole
  book** (all its hours, with notes or practice, not skimming) adds the completion bonus
  to that stat **and half as much again to INT** (reading itself): ordinary manual
  **+1.0 stat, +0.5 INT**; rare or expert **+1.5, +0.75 INT**; exceptional (a Salamander
  forge-book) **+2.0 or more, +1.0 INT or more**. When the subject stat is INT (smithing,
  vox, cogitators), both parts go to INT (+1.5 for an ordinary manual). Some books also
  give a **standing roll bonus** in their subject (e.g. +1 on will checks). Each reader
  gets a book's completion bonus once; rereading gives only the hourly reps. The DM sets
  each book's hours, stat and bonus when it's found; tracked in the campaign's inventory file (Ash on Ostrava: `inventory.md`, Books).
- **Kills count:** +0.1 per kill (**putting an enemy Down counts as a kill**): **every melee kill (blade, axe,
  knife) trains STR, whatever stat the swing used** (a finesse knife swung on DEX still trains STR: settled by the
  player, day 48, 'just to keep it easy'; audit Q24); a shot or thrown kill (gun, thrown knife, grenade) is DEX.
- **Hours are hours of real work:** a mission day counts what they actually did in
  it; a day in bed gives nothing, unless they study (INT) or coach from the cot (WIS).
- **Specialty days:** a day with at least 3 hours drilling the person's specialty is
  a drill day for it (+1 per 10 drill days, to +5).

---

**Food (set by the player, Ash on Ostrava session 10).** Four states; the DM only calls it
when it's in doubt (missions, sieges, long hunts, bad jumps), not every meal.

| State | When | Effect |
| --- | --- | --- |
| **Well fed** | a proper hot meal in the last ~8 h (galley, feast, a good cook) | **+1 on CON rolls**, and **+0.1 on the day's tally** in the stat trained most |
| **Fed** | normal rations | nothing (the default) |
| **Hungry** | a full day of missed meals or scraps | **-1 on CON and WIS rolls** |
| **Starving** | 3+ days with almost nothing | **-2 on everything**; no natural healing |

A staffed **cook** crew post makes the ship's meals count as **Well fed** (on top of its +2 to
healing aboard). **Food found on bodies and in places, and testing cult food:** Part 8, Loot, Food on a body (day 54). **The food list, what a world grows and market food:** Part 8, Food at markets.

---

### 8. Will: interrogation and recruiting

Added at the player's request in Ash on Ostrava, session 9. For captives and anyone
the player tries to break or win over.

- **Will (shown as a %, hidden).** When someone is taken, the DM sets their Will
  between **100% and 50%** from what happened before: a crushing defeat, watching
  their people die or a quick surrender start them low; a fanatic, a fresh capture
  or a proud officer starts high.
- **Breaking point (hidden, never told).** Each person also has a hidden number,
  usually **20-50%**, set by the DM from who they are (a fanatic may sit near 0 and
  almost never break). When Will drops **below** it, they break:
  - **Interrogation:** they answer truthfully what they actually know. They can't
    give what they don't know.
  - **Recruiting:** they genuinely want in. They won't betray or fight the player,
    like Nessa. The DM still plays them as themselves.
- **Will is only for questioning and converting (the player, Ash on Ostrava day 55).** Making someone do
  something right now under a threat, a plea or a lie is a plain skill check, the player's own d20, no Will lost.
- **Their play (the player's design, Ash on Ostrava day 56).** Threats cost nothing, so with enough lines anybody broke.
  Now everyone questioned has a way they're trying to get out of it, and it has to be beaten first.
  1. **The play: a d10, hidden, when the questioning starts** (written in `dm-notes.md`; the DM never names it). Swap out
     whatever doesn't fit the person (a fanatic offers no money). The counters are the DM's defaults: anything that
     really answers the play works.

     | d10 | Captured | What beats it | On the street | What beats it |
     | --- | --- | --- | --- | --- |
     | 1 | **Lie:** a clean false story | Proof, or reading them | **Walk away** | A reason to stay |
     | 2 | **Half-truth:** true bits that hide the one that matters | Naming what's missing | **Charge for it** | Paying, or haggling |
     | 3 | **Play dumb** | Showing they know | **Point to someone else** | Showing it's them that knows |
     | 4 | **Bargain:** talk for a deal | A real deal, or refusing one | **Honest but wrong:** believes it, it's stale | Checking it |
     | 5 | **Bribe** | Turning it down | **Lie:** out of fear, or for someone | Proof, or reading them |
     | 6 | **Sell someone out,** true or not | Checking it, or already having it | **Ask a favour first** | Doing it, or something they want more |
     | 7 | **Threaten:** 'my people will come' | Showing nobody's coming | **Call for help** | Calming them, or stopping them |
     | 8 | **Say nothing** | Something they love, fear or believe | **Run** | Catching them |
     | 9 | **Stall:** for a rescue or a way out | A deadline | **Tip off the target,** found out later | Keeping them close |
     | 10 | **Offer to switch sides,** meant or not | Testing it | **Sell the player out,** found out later | Keeping them close |

  2. **The wrong approach does nothing:** no will check, and they dig in.
  3. **Catching it:** the right answer to it, or proof, or the player asks to read them: **his own d20 + Insight vs their
     hidden d20 + CHA.** A catch shows a real tell, never the play's name. **A play caught gets in: a will check** (as a
     lie caught out, below).
  4. **Still above their breaking point: a d6, hidden** (switching is the likeliest; the player). **1: the regular Will
     system from here,** no more plays: they give it up in bits, only when they have to. **2-4: a new play** (not one
     already caught). **5-6: they double down** on the same one.
  5. **The player is never told they switched, or what to.** It only shows in how they act: the voice, the hands, what they
     suddenly want to talk about. Put one clear sign of it in the scene, once. The old approach now does nothing (2), and
     the math lines say only that it didn't get in, never why.
  6. **Nobody breaks off the d6.** It goes on like this, play or no play, until their Will drops below the breaking point;
     only that breaks them (the player). The ultimatum works at any point.
- **Will checks: a real interrogation, in words (changed with the player, Ash on Ostrava day 37; replaces
  'one check per push, about an hour').** The player says what Tamsin says, line by line. **The DM decides
  whether each line gets in, by who the subject is:** what they fear, love, guard and believe. A line that
  gets in earns a will check; a line that doesn't, earns nothing. **New leverage gets in most easily**
  (something they didn't know the player had: a name, proof, someone else's confession, a loved one, a lie
  caught out); the same card played twice, or the same thing said harder, usually doesn't. No checks by the
  clock. The DM calls the check and rolls it openly for the player (the player doesn't have to ask; Ash on
  Ostrava, set session 9). **Confirmed by the player, day 47: the will check is the subject's reaction (how
  much the line moves them and what they give), so the DM rolls it, openly, with Tamsin's bonus; the 'never
  roll Tamsin's dice' rule doesn't cover it** (on Lenk the player had rolled them himself). The words pick the skill: a threat is Intimidation, reason or kindness is
  Persuasion, a lie is Deception (or a variant pairing). **Each check takes 1-10% off** (the player, day 37;
  was 0-20%):

  | Total | Will lost |
  | --- | --- |
  | 9 or less | 1-2% |
  | 10-14 | 3-5% |
  | 15-19 | 6-8% |
  | 20+ | 9-10% |

  A natural 20 doubles it. A natural 1 does nothing (no Will lost, set by the player).
- **Hard methods** (pain, injury, deprivation; **a spoken threat alone is ordinary pressure, not a hard method**: the player, Ash on Ostrava day 36) take **5% more** on each check, but
  roll a d20 **each sitting**: **1-3** the subject goes Down (and may die), and anything
  said under pain may be a lie told to make it stop (DM rolls, hidden). **A sitting** (settled by the player, day
  48; it was 'session', a unit the line-by-line interrogation no longer uses) **starts when hard methods begin on a
  prisoner and ends when the interrogator stops or leaves the room: one risk d20 per sitting.** Three
  sittings a day per prisoner at most before they pass out.
- **The ultimatum (the player's design, Ash on Ostrava day 55).** One offer with two sides, no die. **One side:** something
  they truly want or need, that they'd really take ('you walk free for all of it'). **The other side:** what happens if they
  refuse, just as strong. **The DM answers as the character,** from their wants, needs and fears, written down hidden
  before the offer is made. **Yes:** they break on the spot and tell everything they know, true. **Almost:** they say
  what's missing. **No:** nothing lost, and the usual will checks go on.
  - **Who takes one:** **low** (a hired hand, a guard, anyone scared or with something to lose): a fair one works at any
    Will. **Middle** (an officer, a gang boss, a paid traitor): both sides have to hit the exact thing. **High** (a cult
    priest, a fanatic): almost nothing would, only something they love more than their god, if there is one. Special
    teams: never.
  - **DM's additions:** one ultimatum a person, another only after learning something new about them or after an 'almost'.
    It has to be in Tamsin's power to give; if either side is a bluff, the player rolls Deception first.
  - **His word (the player, day 55): a count from -3 to +3, starting at 0.** A deal **kept** (delivered, not just promised)
    is **+1**, a deal **broken** is **-1**; they cancel out, so a bad name can be earned back ('well, he did keep his word
    that time'). It only matters with people who recognise him (the renown roll). **-3: known for breaking it:** a 'yes' to
    an ultimatum becomes 'almost' at best. **+3: known for keeping it:** an 'almost' becomes a 'yes' (DM's numbers).
    **In between,** the stories disagree and nothing changes. Bluffs and lies in questioning don't count, only deals.
- **Reading them.** A Perception check reads their current Will: **20+** within
  1-2%, **15-19** within 5%, **10-14** within 10%, lower within 20% (or misread).
  The breaking point is never shown.

### 9. Traits (set by the player, Ash on Ostrava day 35; inspired by Project Zomboid)

Everyone gets a few small traits, rolled at random: the Light, NPCs and enemies alike. They are
flavour with a light touch: a +1 or -1 on one narrow kind of roll, or a small quirk. Nothing
game-breaking.

- **How many rolls:**

  | Who | Rolls | Examples |
  | --- | --- | --- |
  | NPCs | 1 | traders, shopkeepers, hired hands (Oda, Pruitt) |
  | Basic grunts | 1 | militia soldiers, basic cultists, gang rank-and-file |
  | Specialists | 2 | an enemy with a bestiary role (a flamer, a sniper, a medic), or a skilled NPC |
  | Important characters | 3 | the Light's named people, and named figures: Captain Merrick, Venn, the bosses (Thask, Crale, Old Wick, Tegg) |

- **Each roll:** first good or bad, then a **d50** on the good table, a **d49** on the bad (d20 until the tables grew to 30, day 35; d36 from day 37, when the player added Defender, Brawler, Exposed, Hesitant and the eight enemy-type traits; **d46 from day 54**, after the player's stat, aim, swing, long-shot and aura traits).
  - **Everyone except important characters: 50/50** (d2: 1 good, 2 bad).
  - **Important characters: 75/25** (d4: 1-3 good, 4 bad).
- **Rerolls:** a trait that contradicts one they already have (Eagle-eyed and Short-sighted, Strong back
  and Frail, Runner and Bad knees, Iron will and Big mouth), a
  duplicate, or a trait that contradicts established lore is rerolled. **Ash on Ostrava: no smokers in the Light** (the player,
  day 35): Lho habit is rerolled for them (Varga's and Hollis's became good rerolls by the player's call).
- **Permanent** for everyone except important characters. An important character's traits can be
  lost, gained or replaced over time, at the DM's call (a bad trait that grows out of their story,
  a good one earned in play).
- **Where they're written:** the Light's in their entries in the campaign's world file and on the
  sheet; enemies' in the fight's roster in the DM notes; NPCs' in their world-file row.
- **When they're rolled:** enemies when the group is rolled; NPCs the first time they matter; the
  Light all at once when the system starts, then each new recruit when they join, **and every new ally
  they meet (an allied soldier or unit, a Sister, an NPC who matters): the full roll, as a friendly** (the player, Ash on Ostrava day 48; bestiary roles, Rolling new people).

**Good traits (d50)**

| d50 | Trait | Effect |
| --- | --- | --- |
| 1 | Eagle-eyed | +1 on Perception to spot things |
| 2 | Keen hearing | +1 to notice by sound, and never caught napping by noise |
| 3 | Steady hands | +1 on aimed shots (changed by the player, Ash on Ostrava day 37; was single aimed shots only) |
| 4 | Quick hands | +1 on quick-draws; clearing a jam costs no beat, once a fight |
| 5 | Strong back | +1 on STR rolls to haul, carry, climb or breach |
| 6 | Thick-skinned | The first shrugged hit each fight doesn't count toward wear-down |
| 7 | Fast healer | Recovers from a wound in less time; +1 on the patch roll when someone patches them |
| 8 | Iron gut | +1 on saves against poison, gas and plague |
| 9 | Brave | +1 against fear and intimidation; **on a break check he reads the group's roll one closer to fighting on** (Breaking and Down) |
| 10 | Lucky | Once a mission, reroll a natural 1 |
| 11 | Night owl | No penalty for short sleep; +1 on night watches |
| 12 | Organised | **Once a fight, a reload costs no beat** (everything sits where the hand goes), and once a mission, has the one small thing the team needs right then (a spare pack, a stimm, a grenade, a tool) if it plausibly exists in stores (DM's call) (changed by the player, day 52: was 'always carries one extra') |
| 13 | Fast learner | +0.1 extra for every 5 hours of training (changed by the player, Ash on Ostrava day 37; was every 10) |
| 14 | Inconspicuous | +1 on stealth and blending into a crowd |
| 15 | Light on their feet | +1 when dodging |
| 16 | Silver tongue | +1 on persuading and bargaining |
| 17 | Cool under fire | Suppression on them is -1 instead of -2 |
| 18 | Handy | +1 on field repairs and fixing jams |
| 19 | Hardy | No penalty from cold, heat or thin air |
| 20 | Pious | +1 on saves against the warp and corruption (stacks with seals) |
| 21 | Iron grip | Can't be disarmed by a solid hit; +1 on STR to hold on, grapple or keep hold of a weapon |
| 22 | Hard to kill | +1 on the patch roll when a medic patches them up from Down; enemies: +1 on the survival d6 |
| 23 | Sharp memory | +1 on INT to recall faces, routes, codes and plans |
| 24 | Runner | +1 on sprints and chases |
| 25 | Sure-footed | No penalty on bad footing (ice, oil, rubble, a pitching deck); +1 against being knocked down |
| 26 | Good arm | +1 on throws (grenades, knives) (the player's 'Strong arm', day 54: the same trait) |
| 27 | Iron will | +1 against interrogation; if taken, their Will starts 10% higher |
| 28 | Field medic | +1 on their own patch rolls (a medic's patch, or anyone's patch on someone Hurt or Grazed) |
| 29 | Quick reflexes | +1 to act first when it matters who moves first (an ambush going off, a shootout) |
| 30 | Scrounger | **+1 on search rolls for loot** (place loot's search roll, a body search; the player, day 54), and when they're part of the search, the looting d20 finds a stashed rare on a **17-20**, not just a natural 20 (Part 8, Loot; changed by the player, Ash on Ostrava day 37; was 19-20) |
| 31 | Defender | Better in cover: **cover on them counts one level more** (light +2, half +3, heavy +5) (added by the player, Ash on Ostrava day 37) |
| 32 | Brawler | **+1 on melee rolls**, attacking and defending in the exchange (added by the player, Ash on Ostrava day 37; name the DM's) |
| 33 | Raider Hater | **+1 on attacks against raiders** (shots and melee) (added by the player, Ash on Ostrava day 37) |
| 34 | Cultist Eradicator | **+1 on attacks against cultists** (added by the player, day 37) |
| 35 | Heretic Destroyer | **+1 on attacks against traitor elites** (renegade Inquisition teams, traitor storm troopers) (added by the player, day 37) |
| 36 | Traitor Hater | **+1 on attacks against traitors** (renegade Guard, e.g. the Moebian 6th) (added by the player, day 37) |
| 37 | Shooter born in heaven | **+1 on shooting** (every shot) (added by the player, Ash on Ostrava day 54; the details the DM's call) |
| 38 | Strong swing | **+1 on their own melee swings** (attacks only, not parries or blocks: unlike Brawler) (added by the player, Ash on Ostrava day 54; the details the DM's call) |
| 39 | A genius? | **+1 on INT rolls** (checks and saves on that stat, dodges included; **not attacks**: shots, swings and throws have their own traits) (added by the player, Ash on Ostrava day 54; the details the DM's call) |
| 40 | Agile | **+1 on DEX rolls** (checks and saves on that stat, dodges included; **not attacks**: shots, swings and throws have their own traits) (added by the player, Ash on Ostrava day 54; the details the DM's call) |
| 41 | Charming | **+1 on CHA rolls** (checks and saves on that stat, dodges included; **not attacks**: shots, swings and throws have their own traits) (added by the player, Ash on Ostrava day 54; the details the DM's call) |
| 42 | Muscles! | **+1 on STR rolls** (checks and saves on that stat, dodges included; **not attacks**: shots, swings and throws have their own traits) (added by the player, Ash on Ostrava day 54; the details the DM's call) |
| 43 | Hawk eye | **+1 on shots at 100 m or farther** (added by the player, Ash on Ostrava day 54; the details the DM's call); the player's 'Eagle eye', renamed by the DM so it doesn't clash with Eagle-eyed |
| 44 | Aura holder | **+1 more from aura buffs** (a buff from someone else's presence to everyone near: a leader's +1, an enforcer's rousing speech, a zealot's or an icon bearer's) (added by the player, Ash on Ostrava day 54; the details the DM's call) |
| 45 | Lucky bastard | **-1 on anything trying to hit them** (every shot, swing and throw at them) (added by the player, Ash on Ostrava day 54) |
| 46 | Veteran specialist | **+1 on their role's buff**: the number their bestiary role gives (a gunslinger's +3 is +4, a bow master's +5 is +6, a leader's +1 to the side is +2, a spotter's mark +3); **specialists only: a grunt rerolls it** (added by the player, Ash on Ostrava day 54) |
| 47 | Strong will | **-1 on anyone's intimidation against them** (stacks with Brave) (added by the player, Ash on Ostrava day 54) |
| 48 | Swordsman | **+1 on melee rolls with a medium weapon** (swings, parries, blocks) (added by the player, Ash on Ostrava day 54) |
| 49 | Knife master | **+1 on melee rolls with a light weapon** (swings, parries, blocks) (added by the player, Ash on Ostrava day 54) |
| 50 | Mauler expert | **+1 on melee rolls with a heavy weapon** (swings, parries, blocks) (added by the player, Ash on Ostrava day 54) |

**Bad traits (d49)**

| d49 | Trait | Effect |
| --- | --- | --- |
| 1 | Short-sighted | -1 on shots past ~30 m |
| 2 | Hard of hearing | -1 to notice by sound; can miss a bead call in a loud fight |
| 3 | Shaky hands | -1 on single aimed shots |
| 4 | Clumsy | A natural 1 on a DEX roll also drops or trips over something |
| 5 | Weak stomach | -1 on saves against gas and poison; retches at gore |
| 6 | Slow healer | Recovers from a wound in more time; -1 on the patch roll when someone patches them |
| 7 | Jumpy | -1 against fear; **on a break check he reads the group's roll one closer to breaking** (Breaking and Down); startles at loud noises |
| 8 | Unlucky | Once a day, the first natural 20 is rerolled (set by the player, Ash on Ostrava day 37; was a natural 2 counting as a 1) |
| 9 | Heavy sleeper | Hard to wake; loses the first beat of a night attack |
| 10 | Restless sleeper | -1 on WIS rolls the day after a short night |
| 11 | Lho habit | Needs their lho-sticks: after ~12 h without, -1 on WIS and INT |
| 12 | Hothead | -1 on CHA when insulted; may take a taunt and charge |
| 13 | Loud | -1 on stealth and blending into a crowd (the player's 'Standout' folded in, day 54) |
| 14 | Disorganised | -1 on quick-draws; always missing one small thing |
| 15 | Squeamish | -1 when treating wounds, or when covered in blood |
| 16 | Claustrophobic | -1 in crawlspaces, vents and tight corridors |
| 17 | Void-sick | -1 in the open void, on EVA, or in zero gravity |
| 18 | Glass jaw | Wear-down **two hits sooner**: every 4 shrugged hits instead of 6 (heavy adamantium 6 instead of 8; the power armours 8 instead of 10) (was 2 instead of 3; scaled day 47; the heavier tiers, day 48) |
| 19 | Slow learner | -0.1 for every 10 hours of training |
| 20 | Superstitious | -1 on rolls after a bad omen (Morcant's cursed galley) |
| 21 | Frail | -1 on STR rolls to haul, carry, climb or breach |
| 22 | Bad knees | -1 on sprints, chases and jumps |
| 23 | Poor memory | -1 on INT to recall faces, routes, codes and plans |
| 24 | Greedy | -1 to resist a bribe or a shiny bit of loot; may pocket things (an NPC may steal) |
| 25 | Trigger-happy | Fires at the first noise; on a natural 1, the shot goes somewhere it shouldn't (near an ally or a civilian, the DM's call) |
| 26 | Night-blind | -1 in the dark, on top of darkness penalties, unless they have a lumen or a low-light optic |
| 27 | Big mouth | -1 on lying and keeping secrets; if taken, their Will starts 10% lower |
| 28 | Sickly | -1 on saves against disease and plague |
| 29 | Slow reflexes | -1 to act first when it matters who moves first |
| 30 | Warp-sick | -1 on all rolls for about an hour after a warp jump or a rough landing |
| 31 | Exposed | Bad in cover: **cover on them counts one level less** (light gives nothing, half +1, heavy +3) (added by the player, Ash on Ostrava day 37) |
| 32 | Hesitant | **-1 on melee rolls**, attacking and defending in the exchange (added by the player, Ash on Ostrava day 37; name the DM's) |
| 33 | Retired Raider | **-1 on attacks against raiders** (old crew; they still look like friends) (added by the player, Ash on Ostrava day 37) |
| 34 | Cultist Rememberer | **-1 on attacks against cultists** (some part of them remembers the chant) (added by the player, day 37) |
| 35 | Forgotten Penitent | **-1 on attacks against traitor elites** (the ones who judged them once) (added by the player, day 37) |
| 36 | Renowned Traitor | **-1 on attacks against traitors** (they know the name, and the name hesitates) (added by the player, day 37) |
| 37 | Bad aim | **-1 on shooting** (every shot) (added by the player, Ash on Ostrava day 54; the details the DM's call) |
| 38 | Weak swing | **-1 on their own melee swings** (attacks only: unlike Hesitant) (added by the player, Ash on Ostrava day 54; the details the DM's call) |
| 39 | Stupid | **-1 on INT rolls** (checks and saves on that stat, dodges included; **not attacks**: shots, swings and throws have their own traits) (added by the player, Ash on Ostrava day 54; the details the DM's call) |
| 40 | Slower | **-1 on DEX rolls** (checks and saves on that stat, dodges included; **not attacks**: shots, swings and throws have their own traits) (added by the player, Ash on Ostrava day 54; the details the DM's call) |
| 41 | Awkward | **-1 on CHA rolls** (checks and saves on that stat, dodges included; **not attacks**: shots, swings and throws have their own traits) (added by the player, Ash on Ostrava day 54; the details the DM's call) |
| 42 | Skin and bone | **-1 on STR rolls** (checks and saves on that stat, dodges included; **not attacks**: shots, swings and throws have their own traits) (added by the player, Ash on Ostrava day 54; the details the DM's call) |
| 43 | Blurry vision | **-1 on shots at 100 m or farther** (added by the player, Ash on Ostrava day 54; the details the DM's call) |
| 44 | Pressure | **1 less from aura buffs** (a +1 aura gives them nothing) (added by the player, Ash on Ostrava day 54; the details the DM's call) |
| 45 | Frick you | **+1 on anything trying to hit them** (every shot, swing and throw at them: the universe has it in for them) (added by the player, Ash on Ostrava day 54) |
| 46 | Initiate specialist | **-1 on their role's buff** (a gunslinger's +3 is +2; a breacher's +1 in close quarters is gone; the role's own penalties don't change); **specialists only: a grunt rerolls it** (added by the player, Ash on Ostrava day 54) |
| 47 | Overlook | **-1 on search rolls for loot** (place loot's search roll, a body search: they miss things) (added by the player, Ash on Ostrava day 54) |
| 48 | Weak arc | **-1 on throws** (grenades, knives, anything thrown) (added by the player, Ash on Ostrava day 54; Good arm's opposite) |
| 49 | Weak minded | **+1 on anyone's intimidation against them** (added by the player, Ash on Ostrava day 54) |

**Examples:** a militia trooper rolls once: d2 2 (bad), d49 13: **Loud**. A Hookman flamer
(specialist) rolls twice: good **Iron gut**, bad **Hothead**. Kell (important) rolls three times on
75/25: good, good, bad, e.g. **Brave**, **Cool under fire**, **Restless sleeper**. Traits go in the
roll checklist (line 8, standing bonuses, and line 9, conditions) like any other modifier.

---

### Cover (set by the player, Ash on Ostrava session 10)

Cover adds to the number a shot must reach (the hidden target), for shots from the front or
side it blocks. Shots from behind or above it ignore it.

| Cover | Examples | Shots at you |
| --- | --- | --- |
| **None** | open deck, a corridor centre | +0 |
| **Light (1/3)** | thin crates, a cargo net, a makeshift shield, a doorway edge | **+1** |
| **Half** | a ration-crate stack, an overturned table, a low bulkhead, a forged shield | **+2** |
| **Heavy (3/4)** | a hatch frame you lean from, a pillar, a sandbag line, a lifter's chassis | **+4** |
| **Full** | behind a bulkhead or closed hatch, out of sight | **can't be shot**, except by through-cover weapons (anti-materiel rifles), blasts round it (grenades), or flamers |

- **Shooting from cover** costs nothing; **moving** out of it loses it for that beat.
- **Peek and duck (set by the player, Ash on Ostrava day 48):** anyone **in cover** doing a shot string can
  **peek out of it, shoot, and rush back in:**
  - **Peeking out:** the **first shot of the string is -1** (rushing out to shoot); then the rest of the
    string as normal; then they rush back into cover.
  - **The window:** as they go back into cover, **the other side gets 2 shots at them in all** (the first two
    shots aimed at them that beat, from anyone), **with no cover** (they're mid-duck: two rounds off the
    plate or past the ear).
  - **Then they're in full cover: safe from shots for the rest of that beat** (except what full cover never
    stops: through-cover guns, grenades round it, flamers).
  - Shooting from light, half or heavy cover is unchanged: free, and they keep that cover.
- **Light cover breaks**: two or three heavy hits (or a shotgun at close range) and it's gone. **Barricades somebody sets down** have their own numbers (catalogue kit.md, Barricades; day 60).
- **Grenades** and flames ignore cover that doesn't close over the target.
- **Suppressed** targets stay down in their cover (Morcant's -2 applies to their shots).

### Stealth: infiltrators and assassins (set by the player, Ash on Ostrava day 54; DRAFT, numbers the DM's)

**Who:** anyone with the **Infiltrator** or **Assassin** role, enemy or ally (Nessa: the player, 'the one I have is
practically useless'). **Only these two roles** use the five steps below, each its own d20.

**Everyone else (Tamsin and the rest of the Light, every other role; the player, day 54):** a plain **Stealth d20**
(d20 + DEX + proficiency if trained + the same stealth bonuses) against **the same surroundings number** (below),
**rolled again every ~50 m they move while hidden.** (The two roles don't: once they're in, they move unchecked to
~15 m.) A miss by 1-2 gets through, but someone half-noticed something (house rule 1); **a fail: they're noticed**, and
the watchers can look for them (step 1's Perception check). Standing still in a hiding spot, no new roll.

**The number (by the surroundings, where they go in or come out):**

| Surroundings | Number |
| --- | --- |
| **Lots of cover:** a city street, a hive, a crowded market, a dark warehouse, thick woods, a ship's guts | **8** |
| **Some cover:** a village, a farmyard, a compound, scrub, a ship's decks | **12** |
| **Little cover:** hedged fields, a lit yard, a wide hall | **15** |
| **Open:** an open field, flat ground, a bare deck in the light | **18** |

**Night, smoke, rain or loud noise: -2 to the number.** Bright white armour still +2 (Rulings).

**Their roll:** d20 + DEX + their stealth bonuses (**an infiltrator +2 on every DEX roll**: roles.md; a specialty that covers it: Nessa's infiltration +2; traits: Inconspicuous
+1, Loud -1; quiet kit by its catalogue entry: dark rags, chameleoline; a Shadow seal +1; **noisy plate: carapace and
heavier -4, -2 with the joints wrapped; light armour nothing**: catalogue kit.md, Armour; the player, day 54).

1. **Going in (d20).** **Pass: they're hidden, and they can't be spotted** while they stay in stealth (only what hits an
   area finds them: a flamer, a grenade on their spot). **Fail: they still go into stealth, but someone saw them go in, or
   where they were heading.** Whoever saw can **look for them or follow them** (Perception, or tracking for a tracker): **d20 + WIS
   (+ Perception proficiency, Eagle-eyed +1, a tracker's +2) against their going-in total, as the watcher's beat's main thing;**
   a hit finds them (they're seen: out of stealth).
2. **Moving.** They move their normal distance each beat (A beat: the short move, or a sprint as the whole beat) toward
   wherever they're going. No roll while they move.
3. **Coming out (d20),** against the number where they come out. **They have to come out once they're within ~15 m of
   their target** (no closer unseen), or **sooner, whenever they choose.** Coming out is a rush: **they close the last
   ~15 m and strike in the same beat.** **Pass: the target never sees them coming: surprised** (A beat, Surprise: +2 on the attack,
   no defence, no action this beat). **Fail: the target sees them at the last moment:** no surprise; the target defends and
   acts as normal.
4. **The attack (d20): the takedown itself.** The strike, rolled as usual: a shot against the range number (Shots and
   hits), a throw, or a melee swing (the exchange; **a surprised target makes no defence roll: the swing is rolled
   against 10**). All the usual bonuses (the assassin's +2 with knives and pistols, the order, the +2 for surprise).
   **Against a surprised target (step 3 passed), a hit is a guaranteed crit** (the player, day 54): **it loses 10 more HP** (Shots and hits, Crit; against armour that would have shrugged it, 10 flat; Too weak to matter still
   applies), with the weapon's own crit effects. **Not surprised (step 3 failed): a normal hit**, and the fight is on.
   - **Down, dead or alive** by the normal rules (house rule 4; Breaking and Down): below 1.0 an enemy is dead, at exactly
     1.0 they roll the survival d6 after; bare hands and sleep darts stop at 1.0. **One of the Light is never killed by
     it**: they stop at 1.0, Down (finishing them is another beat).
5. **The quiet roll (d20), after the strike (the player, day 54):** was it silent? (A target still standing can
   still shout on their own turn.) **d20 + DEX (an assassin +2 on a
   quiet takedown; an infiltrator's +2 on DEX rolls) against the target's d20 + STR** (the struggle, the gasp, the
   kicked bucket; a tie goes to the sneak). **Win: a quiet takedown: nobody past arm's reach hears it.** **Lose: it's
   heard:** everyone near turns toward the noise. **Only with a quiet weapon** (a knife, a garrotte, a needle, a bow, a
   silenced gun, bare hands); **anything else is loud, no roll:** everyone near hears.
- **Enemy infiltrators who start hidden** (roles.md) rolled their going-in before the fight: **the DM rolls it hidden**
  (dm-notes) and shows it when they come out; on a fail, the Light member with the best Perception saw something, and
  the spotting check (step 1) is the player's.
- **After the takedown** they're out of stealth; going back in is step 1 again (their next main thing).
- **An auspex finds them (the player, day 54):** whoever holds an auspex (Brenner's rig; an enemy vox/auspex) can sweep
  for a hidden sneak in its range, **as their beat's main thing (a vox/auspex by role: only their short move, day 56): d20 + INT (+ a specialty that covers it: Brenner's tech
  +2) against the sneak's d20 + DEX.** **Win: found** (they're seen: out of stealth). Lose: nothing on the screen. **An
  ambush is the same roll** (the player, day 56; it used to be 'their group can't be ambushed'), and only while he's
  watching it: a vox man who's jamming, listening or moving that beat sees nothing (roles.md, Vox / auspex).

### Roll checklist (set by the player, Ash on Ostrava session 10; expanded day 34)

**Every roll, every line, every time.** In a fight, first do the campaign's **Fight checklist**
(Ash on Ostrava: the campaign README, "Fight checklist: START HERE"); this list is its step 6.
Only what applies is added, but **each line is checked and each bonus is written by name**
in the math (`14 + 4 DEX + 2 aimed rifle + 3 eye + 2 order + 2 surprise - 1 airborne = 26`).

1. **Base:** d20 + stat bonus (+1 per full 10 levels; **melee: STR, or the better of STR/DEX
   with a finesse weapon such as a knife; house rule 5, "Which stat"**). **Melee or thrown and STR 50+? Strength
   behind the blow: the weapon gets +2 AP (power: 10 more HP a hit) (Part 8, Armour).** **Tamsin** adds proficiency
  (+5 at level 13: attacks and his trained skills) and Remarkable Athlete where it applies. **The Light's allies
   don't add proficiency:** d20 + stat + specialty + role or gear (campaign sheet, "How the Light rolls").
2. **Specialty** (+2, or its drilled level) if the roll is its kind (the sheet's Specialty table; e.g.
   Varga aimed rifle shots, Isk long aimed shots past ~30 m, Tey's pistol focus).
3. **Role and orders:** the roller's bestiary role rules, **and any order from a Commander this beat**
   (+2 and acts first; **traitor-elite commanders give two orders a beat to specialists**;
   the Light counts as traitor elites). Leader/rally effects (**Kell's +1 to the whole Light when he's present**: bestiary roles,
   Leader; changed with the player, day 36 cleanup), Morcant's suppression (targets he suppresses take -2), spotters, bodyguards.
4. **Surprise:** attacks on a surprised group get **+2** (they can't act or defend that beat; A beat, below).
5. **Gear:** every attachment in every slot (the slot list: catalogue attachments.md, Slots) **and every eye** (shooting eye: targeter +3 aimed, rangefinder +2 past ~30 m, gun link:
   misses don't cost the chain's -1). **A gun's optic and a HUD eye's aim bonus stack**
   (Varga: reflex sight +2 inside ~30 m, plus the eye's targeter +3). Weapon blessings, crit ranges, the gun's own
   entry (string limit, armour it pierces, quirks), **and its range** (-2s past it: Gear rules, Gun stats).
6. **The string:** **shot chain** (house rule 6: +2 after a first-shot hit, +1 after later hits, -1 after a
   miss; some guns differ: the heavy belt stubber has no hit bonuses), **swapping** (-1 for a different target than
   the last shot in the string), **Handling** (day 48: plus on swaps and the string's first shot; minus on swaps only; Gear rules, Handling), **recoil** (each shot after the first; raised day 48: 1 las and other once-recoilless guns; 2 stub and auto pistols;
   3 autoguns on burst, SMGs, machine pistols, shotguns, revolvers, hand cannons, heavy belt stubbers braced; 4 bolt
   weapons, heavy belt stubbers on the move, anti-materiel rifles; an entry's own number reads 2 higher, 'no recoil' 1), drums (-1 quick-draw), the gun's string limit, **dual pistols** (string doubled, -3 every shot; house rule 5, Dual-wielding).
7. **Movement:** airborne (own shots -2, traitor elites -1; shots at them -3), run and gun (-2), shooting from
   cover (free), **peek and duck (the first shot of the string -1; Cover)**.
8. **Standing bonuses:** **traits** (house rule 9), finished books (e.g. +1 will checks), crafting manuals, armour
   (heavy carapace front, Defense style), fields (refractor, conversion).
9. **Conditions:** health state (21-30 Hurt: -1; 11-20 Badly hurt: -2; beasts, walkers and monster bosses: none; house rule 4), **food state**, fatigue / no sleep, Hurt shoulder-type
   limits, sickened, blinded / dazzled (spec flash), **cover on the target (Cover table: +1 / +2 / +4 / full)**,
   darkness / smoke (a low-light optic or lumen cancels darkness), Neglected or Dirty guns (jam range).
10. **Saves:** purity seals (advantage vs warp/plague/madness), rebreathers (advantage vs gas), Indomitable.
    **Enemies' CON saves** (needle toxins and the like): **d20 + their STR bonus** (STR level /10) (changed with the player, day 36 cleanup).
11. **Will checks:** +1 per finished interrogation manual; hard-method +5% and its risk roll.

**Stacking (set by the player, Ash on Ostrava session 10).** The **same effect from two places counts once**
(a heavy belt stubber's suppression -2 and the heavy gunner role's -2 are the same effect: one -2; Morcant's specialty is braced fire +2, a different effect). **Different sources add up** (a leader's
+1 to the side and a Commander's +2 order both apply: +3 on the ordered action).

### A beat (set by the player, Ash on Ostrava session 10)

A **beat** is one moment of a fight, a few seconds. Everyone acts every beat: **one main thing plus a short move.**

- **Main thing, pick one:** a **shot string** (up to **3 shots** by default, or the gun's own limit if its entry
  gives one: some 6, full-auto 10); a **throw** or one launcher shot; **a melee chain** (below); or something
  else: a patch, a reload, venting, clearing a jam, using an item, a lift-pack hop, a sprint. **A Jumper hops
  and shoots in the same beat** (burst up, hover, fire: one main thing; bestiary roles, Jumper).
- **Melee chains** (house rule 5): light weapons chain up to 3 swings a beat, medium and heavy 2. Each swing is its
  own exchange: the attacker swings and the target rolls to defend; it lands, is blocked or is parried. A block stops
  that swing, the chain carries on; a parry ends it and flips initiative: the defender's chain comes **next beat**.
- **Leftover shots go into an enemy automatically** (set by the player, Ash on Ostrava day 34). When the player's target goes Down (or is already Down) before his string is spent, the leftover shots go into another enemy, without asking, **unless the player said to hold them**. The DM picks the one the player would most want: the one already hurt that the shot can finish, else the biggest threat in view. The swap -1 applies as normal.
- **Short move:** **5 m** (or to cover inside that), free with the main thing; **+1 m per point of plus Handling** on the gun in hand (Gear rules, Handling). **Sprint:** the whole beat, **25 m**, nothing else: the main thing. **Run and gun:** **15 m** with a shot string at -2, or with a reload (below); **+1 m per point of plus Handling** too (the player, day 48). The sprint stays a flat 25 m. (Distances set by the player, Ash on Ostrava day 48; the short move was 'a few metres'.)
- **Lies the player character doesn't deliver himself (set by the player, Ash on Ostrava day 47):** when an ally carries the lie
  (a coded message, a forged order, a disguise someone else wears), the ally rolls their craft and **the target rolls
  against it** (an open d20 + their WIS, plus any reason to doubt), not the player.
- **Run and gun (set by the player, Ash on Ostrava session 10; 15 m, not a sprint's 25, day 48):** a run is still the whole move, but **a gun can still fire a
  shot string during it** (pushing up and shooting), at **-2 on those shots**, the same as firing from the air. A melee swing
  at the end of a sprint still needs Action Surge. **The run can go out and back** (the 15 m is all of it), with the shots fired
  anywhere along it; he's out of cover for the whole beat, and a runner (+2 to hit) (day 60).
- **Top up from the string (set by the player, Ash on Ostrava day 47):** with **any gun loaded round by round** (loose rounds thumbed in: revolvers, lever-actions like the Ironside Frontier, tube-fed shotguns, break-actions, internal-magazine rifles), the shots of a string the shooter doesn't fire can be spent loading rounds: **one round per unused shot**, the same beat. Not for detachable magazines, las and hot-shot packs, drums or belts (those swap whole). Widened by the player the same day.
- **Run and reload (DM ruling, Ash on Ostrava day 47, at the player's call):** a sprint can carry a reload instead of a string
  (thumbing rounds into a tube, swapping a pack or a drum on the move): no roll, no penalty. Reloading and shooting in one beat still needs Action Surge.
- **Free extras:** a Commander's orders (bestiary roles); a duelist's gun **and** sword in the same beat.
- **Surprise (ruled at the Wick ambush, Ash on Ostrava session 10; written down day 34):** a group caught unaware (it
  hasn't seen the attackers when the first shot goes) **can't act or defend for the first beat, and every attack on it that beat
  gets +2.** From the next beat it fights normally.
- **Action Surge (Tamsin):** **once per fight**, two main things in one beat. **Extra Attack** is already part of
  his strings. **Extra Attack (2) at Fighter 11 (Ash on Ostrava, session 10):** **+1 shot on every shot string and +1 swing on every
  melee chain**, whatever the weapon's normal limit (simplified by the player).

### Shots and hits (set by the player, Ash on Ostrava session 10)

What the DM has always done, written down so anyone can run it.

- **To hit:** the DM sets a **hidden target number** for each shot **by distance** (the range bands, set by the
  player, Ash on Ostrava day 47; they replace the old 10 / 15 / 20 easy-normal-hard):

  | Distance | Target |
  | --- | --- |
  | Point blank, 1-10 m | **7** |
  | Close, 11-30 m | **10** |
  | Mid, 31-60 m | **15** |
  | Long, 61-100 m | **17** |
  | Far, 101-130 m | **20** |
  | **Extreme, 131 m and beyond** | **25** |

  **Past the gun's own range it's harder still:** -2, and -2 more for every half of its range (Gear rules, Gun stats; the
  player, day 60).

  **Cover adds to it** (+1 / +2 / +4; see Cover above); running and shooting is -2 on the shot (Run and gun), and the
  gun's own sights, scopes, range-finders and blessings still apply on top. **Moving targets** (set by the player, day 47): **still or
  shambling (poxwalkers) +0; walking pace +1; running or fast +2; abnormally fast (a jumper using the jump pack's Dive ability, bikes and
  vehicles, beasts or daemons at the charge) +3**. **A jumper who is simply in the air is not abnormally fast:** shots at
  him take only Airborne's -3 (Gear rules, Airborne); the +3 comes on top only during a Dive (settled by the player, day 48). **A small or precise shot** (an arm, a leg, a lamp, a hand): **+1**. (Both set by the player, day 47.)
  The shooter's total (roll checklist) must reach it. Melee between people uses the exchange (house rule 5) instead.

- **Throwing grenades (set by the player, Ash on Ostrava day 48).** **d20 + DEX** (the roll checklist's bonuses
  that apply: proficiency, a grenadier's +2, Good arm +1, Cook Off +1) against **the number for the spot**:

  | Distance | Feet | Target |
  | --- | --- | --- |
  | 1-10 m | 3-33 ft | **7** |
  | 11-20 m | 36-66 ft | **13** |
  | 21-30 m | 69-98 ft | **16** |
  | 31-40 m | 102-131 ft | **20** |
  | 41-60 m | 135-197 ft | **26** (the player: 'there could be a Tom Brady, but in Warhammer') |

  **STR 50+: +2 on throws past 30 m** (a strong arm carries it). **A small spot** (a window, a doorway, a vent) **+1**;
  **a spot he can't see +4**, unless someone calls it for him. **Cover and movement don't add:** he throws at a spot, and
  grenades ignore cover that doesn't close over the target. Launchers and mortars keep their own ranges.
  - **The throw decides where it lands:** **beats it by 3+ (solid):** on the spot, and **a frag gets through carapace**;
    **a hit:** on the spot, full effect; **a miss by 1-2:** close, **half effect** (house rule 1); **a miss by 3+:** off
    target, where the DM places it.
  - **After it lands:** not cooked, anyone near it can **dive clear (d20 + DEX vs 15, unless the item gives its own number; set day 56, it was never written) or throw it back**; **a grenadier's blast leaves the ones who dive in the open, +2 to hit** (roles.md, Grenadier, Flush them out); cooked ([Cook Off](wh40k_gear/catalogue/abilities.md#cook-off)),
    it bursts on landing (and a natural 1-2 goes off in his hand). A tin-can bomb has a fuse, not a pin: its own d6
    for timing (catalogue explosives.md).
  - **A crit (his normal crit range: a natural 20 for most; Tamsin 19-20):** it lands perfectly: **the one it lands on
  loses 10 more HP** (shrapnel in the face, a fragment through a gap); against armour that would shrug it, 10 flat (as any crit). **Each grenade has a ceiling, its Too weak to matter line** (Part 8, Armour): **a frag's crit
    reaches up to ceramite (tier 6) and never ceramite-forged or heavier** (no gap in power armour or the plate just
    below it); **a tin-can bomb's up to reinforced flak**; **a krak already gets through everything** (its crit is the extra 10 HP). Everyone else in the blast takes the normal effect.
- **Damage:** a hit rolls its weapon's damage (house rule 4, HP),
  **unless their armour stops that kind of weapon** (Part 8, Armour: "shrugs off" means no damage for that hit, but **shrugged hits wear them down**: every 6 cost 10 HP, 8 for heavy adamantium, 10 for the two power armours; day 47, tiers day 48).
  Zealots, Skitarii, Ogryns, brutes and bosses have more than 50 HP (house rule 4).
- **Crit:** **10 more HP on whatever the hit does** (against armour that would have shrugged it, 10 flat; against armour it's Too weak to matter for, nothing: Part 8, Armour) (crit ranges: a natural 20 for most; Tamsin 19-20; Vigil 17-20 with heat; **a settled sniper's first shot 18-20**: roles.md, Sniper, Settled in; day 56).
- **"Solid hit"** (wording some gear uses): the total **beats the hidden number by 3 or more**.
- **Example:** a cultist behind crates (+2) at mid range, 31-60 m (15): target 17. Tamsin rolls 12 + 8 DEX + 4 proficiency = 24:
  a hit and a solid hit; flak doesn't stop Vigil, so Vigil's damage goes on him: 2d6 + 6, say 13: 50 to 37, Grazed.

### Breaking and Down (set by the player, Ash on Ostrava session 10)

- **An enemy group breaks** when its leader falls or half of it is Down. Then an open d20 (changed by the
  player, Ash on Ostrava session 10): **1-10 they surrender, 11-16 they keep fighting, 17-20 they run.**
  League shades it: **cultists** rarely surrender, so for them only **1-5 surrenders** (6-16 fight on), unless
  their **leader** has just fallen, when the normal 1-10 applies (bestiary roles, Leader: 'more likely to
  surrender, even fanatics'). Pirates and traitors fall back to better ground rather than give up early. **Commoners are brittle:** they check at **a third Down** (or their leader's fall) and **break on 1-10** (run or surrender; **while their preacher, a zealot, stands they don't break at all**: bestiary commoners.md; roles.md, Zealot). **A role's ability beats a league's rule where the two clash** (the player, day 48).
  (An enforcer still stops breaking while it stands: bestiary roles.) **Special teams never break or surrender** (set by the player, Ash on Ostrava day 55): a league's named special team (bestiary README) makes **no break checks** and fights on to the end. **Orks** don't check at all while 10 or more are up, and never surrender: 1-10 they run, 11-20 they fight on (bestiary orks.md, day 55). **T'au** check as usual but don't rout or surrender: 1-10 they pull back together, 11-20 they fight on; none at all while an Ethereal is up (bestiary tau.md, day 55). **Their human penitents can be called over to our side in the middle of a fight** (the player, day 55; tau.md, Calling the penitents over). **Necrons never check and never surrender:** fewer than a quarter left up and the rest phase out (bestiary necrons.md, day 55). **The Eldar never check, rout or surrender either:** half of them Down and the rest leave in one beat, with their fallen (bestiary eldar.md, day 55). **Nor do the Dark Eldar:** half of them Down, or as many of ours taken as they came for, and they go (bestiary drukhari.md, day 55). **Nor do the Genestealer cults:** half of them Down with their leader still up, and the rest go back underground; their leader Down, and they fight to the last (bestiary genestealers.md, day 55). **Nor do the Kin (Votann):** half of them Down and they stop and offer terms (bestiary votann.md, The bill, day 55). **Tyranids never check (the player, day 55)** and never run: when their last synapse creature is dead, each brood goes by instinct (bestiary tyranids.md). **Mutants never surrender or run** (set by the player, Ash on Ostrava day 49: 'they don't have half their brains'): mutant chargers and every other mutant fight on whatever the group rolls, to the death. A group that keeps fighting can be
  checked again the next time its losses jump (another quarter Down).
- **Brave and Jumpy on a break check (settled by the player, day 48): one roll for the whole group, then the +1 or -1
  applies to that person only.** A **Brave** member reads the roll **one closer to fighting on**: his fight-on band is one
  wider at each end (1-9 surrender, 10-17 fight on, 18-20 run; a cultist 1-4 and 5-17), so he can stand when the rest
  give up or run. A **Jumpy** member reads it **one closer to breaking**: one narrower at each end (1-11 surrender, 12-15
  fight on, 16-20 run), so he can break when the rest hold.
- **Down enemies, after the fight:** d6 each, **1-3 dead, 4-6 alive but out** (prisoners, questioning). **Only those left at 1-10 HP:** an enemy taken to 0 or less, or hit again while Down, is already dead (house rule 4; the player, day 48).
- **The Light (Tamsin and his people) never die from going Down.** A Light-bringer who goes Down is **out of
  the fight**, and **dies only if finished off or hit once more while Down** (any hit their armour doesn't shrug, a flat 5 included; the Light's HP never go below 1). **A medic can bring them back:**
  a successful patch (Down → Hurt, one stimm; bestiary roles, Medic) puts them **back in the fight at Hurt** (set
  by the player, session 10, so the medic can save a fight). Unpatched, they sit out the rest of it. Afterwards
  they're out for **the time it takes to heal** (house rule 4, Healing between fights: a d4 of days for each 10 HP; the medic's
  care roll and the surgeon shorten it).
- **Reps:** putting an enemy Down counts as a kill (house rule 7).

### Matches, bouts and knife bouts

- **Two-on-two knife matches ('team building', the player's design, Ash on Ostrava day 37):** pairs (chosen or drawn); knife-bout points (minor 1, vital 2: a raw 17+ or a win by 5+); **a fighter is down at 2 hits; one round: the match ends when both of one pair are down**; initiative d20 + DEX; in order, each fighter still up chains up to 3 strikes (knives are light; only an evade-and-counter ends the chain) at an opponent of their choosing; the losing pair does push-ups until the next match ends. Tamsin adds +12 as in the knife bouts.
- **The clearing game (hide-and-clear, the player's design, Ash on Ostrava day 38):** training las packs (harmless marker beams; a marker hit = out). Six hiders spread over the ship (one spot each, rolled secretly; a hider who announced a spot or just used it rerolls); **one attacking pair clears the whole ship, hangar to bridge, then a reset**. **Search:** the pair's best d20 + WIS (+ a tracking specialty) vs the hider's d20 + DEX (+ specialty; two metres wide -2). Found: the attackers shoot first (vs 10; 15 tucked behind cover; 20 through a finger gap; a blind shot round a frame gets no laser bonus). Missed: the hider's surprise shot first (+2), then turns. Clearing a doorway slice by slice, aimed and ready, takes away the +2. Listening through a shut door -5 (another -2 with noise inside): beat the hide and you know where, and shoot first with no search. Losers' push-ups till the next game ends, on the boss's word. **The dark round:** all lights off; the attackers carry 2 gun-lights (the ship's spares), the hiders 6 chalked training knives; one hit = a down (touch or marker); hiders stalk and pick their moment; +2 to the hide for the dark. Found: shoot first (vs 10); missed: the hider's knife from behind (+2) at the back attacker; a back man facing aft takes away that +2. **A quiet takedown** (the hider's Stealth vs the other attacker's Perception; a tie stays unnoticed) **earns an hour off the hider's range debt** (banked if they owe none) and a second surprise strike. A crowd in one room: -2 to every hide; one Perception roll per attacker against everyone; no quiet takedowns in a swarm. Height (a shelf, a container roof) +2 to the hide until the searchers have seen the trick. A thrown training knife counts edge-first (harder number). Run it room by room, stopping for the player after each room where something happens.
- **Matches and contests go round by round** (shootouts, bouts, races): roll one round, show it, stop for the player (who may coach or react), then the next. Never run a whole match in one go. **In mat bouts a "round" is a touch:** play the blocks and parries straight through and stop only when a touch lands. Mat bouts use blunt practice swords only (no shields, no specialties): d20 + STR each. **Knife bouts** (blunted knives, chalked edges; no specialties): **d20 + DEX each** (**Tamsin adds his proficiency**: +15 (10 DEX + 5; from day 57); changed with the player, day 36 cleanup); blocks are **slips**, parries are **evade-and-counter**; a landed strike to hand, arm or leg is **minor (1 hit)**, to head, neck, torso or back is **vital (2 hits)**: vital on a **raw 17+ or a win by 5+**, otherwise minor; **first to 2 hits wins the round, first to 5 rounds wins the bout** (in Ash on Ostrava, Dace and Hollis judge). In real fights knives use the better of STR or DEX (house rule 5, "Which stat"). Set by the player, Ash on Ostrava session 10.

### Rulings made at the table

When the book is silent or unclear, I rule once and then stick to it.

**Playtest mode is on.** Rather than settling every rule up front, we're
building the rest of the book during play. When something comes up that isn't
decided yet, I explain the default, we choose, and I log it here or promote it
to a house rule above if it's big enough.

Walked through so far: rules 1 to 9, core mechanics through turn structure.
Still undecided and due to come up in play: exhaustion, spellcasting, concentration
and rests. (Decided since this list was first written: actions and movement (A beat),
opportunity attacks (off), crits (Shots and hits), Down in place of death saves (Breaking
and Down), cover (Cover), conditions (Roll checklist, line 9) and leveling (by XP).)

| Situation | Ruling | Session |
| --- | --- | --- |
| Looting bodies | Loot follows the fiction: enemies carry what they plausibly would. When looting a group, the DM rolls one d20 in the open; on a natural 20, one of them had something rare **stashed on them that they didn't use** (this is roll 2; see Part 8, Loot). It always has a story, may be damaged or low on ammo, and someone may want it back | Ash on Ostrava, session 2 |
| Bright white armour (general ruling; the Light wears grey plate with white trim, which carries no penalty) | -2 to stealth and hiding in ordinary places (dark, grey, industrial) for anyone in white plate; covering it with a cloak, hood or dirt removes the penalty. +2 in snow, ice or bright white settings. Enemies spot the Light sooner at range, told in the fiction. No blanket penalty to fighting, and no free bonus to talking; any reputation the white earns comes through the story | Ash on Ostrava, session 7 |
| Non-lethal (limb) shots | Aiming for an arm or leg to take someone alive: **+1 to the hidden number** (a smaller target; was +2, changed by the player with the range bands, day 47). A hit does its damage as normal, against the AL of whatever covers that limb; a solid hit on a gun arm also disarms. **A called limb shot stops at Down, never dead.** **Wounded limb (the player, day 54): every hit that does damage to an arm or a leg (a called limb shot, or a shot for the gaps that lands on one) gives -1 on everything, and each one stacks (two limb wounds, -2); on top of the HP state's penalty; until a medic patches it (a patch clears one) or it heals with rest.** **The survival d6 after the fight: +2 if they took any limb hit** (the player, day 54: was 'only by limb shots'; dead only on a 1) | Ash on Ostrava, session 10; limb wounds and the survival change, the player, day 54 |
| Headshots (the player, day 54) | Aiming for the head: **+5 to the hidden number** (small, and it moves). **A hit does its damage + 10** (10 more HP), **against the helmet's AL** (an open-faced helmet leaves the face bare: AL 0; a full helm covers it). **Bad if you want them alive: the survival d6 after the fight takes -2 if they took a headshot**, **and a headshot overrules the limb hits' +2** (the player, day 54: both, it's -2). A crit when shooting for the gaps can still land in the face, as before (Part 8, Armour) | Ash on Ostrava, day 54 |
| Man-portable multi-laser (rare loot) | → catalogue: heavy.md, Man-portable multi-laser | Ash on Ostrava, day 34 (DM default; the player may change it) |
| Mining charges and bomb-runner blasts | → catalogue: explosives.md, Mining charges | Ash on Ostrava, day 34 (DM default; the player may change it) |
| Ship and vehicle autocannons on people | → catalogue: heavy.md, Ship and vehicle autocannons on people | Ash on Ostrava, day 34 (DM default; the player may change it) |
| A non-medic patching | Anyone can patch **someone Hurt or Grazed** (+10 HP, never above their full number) at **d20 + WIS** (no medic +4) against the normal 15; **only a medic patches Badly hurt or brings someone back from Down** (or a trauma pack, once a day per person: catalogue kit.md; day 56) | Ash on Ostrava, day 34 (DM default; the player may change it) |
| A failed medic patch | Can be tried again next beat; the medic's 'once per person' counts only the patches that work | Ash on Ostrava, day 34 (DM default; the player may change it) |
| Unarmed knockouts | **A bare-handed blow is 5 HP** (day 48; knuckles, a pommel or anything in the hand make it 10 HP). **Knocking someone out (the player, day 52, after the needle dart):** a blow to the head of someone **helpless or caught unaware** (down on the floor, held, from behind) does its damage and the target makes a **CON save against 15** (like the needle dart): **fail and they're out cold**: unconscious and alive, **no Down needed and no survival d6**, out for d6 x 10 minutes; pass and they're dazed, and the next blow calls another save. Against someone fighting back, the normal steps apply. A fist, shoulder or kick that puts someone Down counts as **non-lethal, like a limb shot**: **+2 on the survival d6** (dead only on a 1) when every step came from limb shots or unarmed blows | Ash on Ostrava, day 34 (DM default; the player may change it) |
| Selling loot to a trader | The trader pays **half the catalogue TV for sound items, a quarter for Dirty, Neglected or damaged, a tenth for scrap** (shot-up flak, stripped parts); the quartermaster's haggle adds its % on top | Ash on Ostrava, day 36 (DM's call, Vashti's Rock; the player may overrule) |
| Fan throw (three throwing knives at once) | → catalogue: melee.md, Fan throw (three throwing knives) | Ash on Ostrava, day 36 (the player's design, judged fair) |
| Mono-knife | → catalogue: melee.md, Mono-knife | Ash on Ostrava, day 34 (DM default; the player may change it) |
| Mesh armour | → catalogue: kit.md, Mesh armour | Ash on Ostrava, day 34 (DM default; the player may change it) |
| Shock baton (Arbites) | → catalogue: melee.md, Shock baton (Arbites) | Ash on Ostrava, day 34 (DM default; the player may change it) |
| Toxin needle-blade | → catalogue: melee.md, Toxin needle-blade | Ash on Ostrava, day 34 (DM default; the player may change it) |
| Needle pistol (Nessa's, Kesh's pattern) | → catalogue: stub.md, Needle pistol (Kesh's pattern) | Ash on Ostrava, session 10 (DM default from Nessa's 'one dart, done'; the player may change it) |
| Ammo families (the player, day 54) | **Stub rounds and shotgun shells are different things**, like a 9 mm and a 12-gauge slug: **stub rounds** are pistol and rifle cartridges (revolvers, autopistols, stub rifles, SMGs, autoguns); **shotgun shells** are buckshot, **slugs** and special shells (pump, combat, sawn-off, junk shotguns). Never call a slug a stub round, in the fiction or the notes. (The catalogue files group shotguns in `stub.md`; that's filing, not ammunition) | Ash on Ostrava, day 54 |
| Firing someone up (a pep talk or a jab, outside a fight) | **The player asked for it (day 54, the bar ladder).** Tamsin (or anyone) fires up an ally for one roll: **d20 + the skill vs 12** (Persuasion for a pep talk, Intimidation for a jab, proficiency where trained; DM's hidden number, 12 by default). **Made: +1 on that ally's next roll**; a near miss (1-2 short): +0, no harm done. Once per roll per ally. In fights, orders (+2) do this job instead | Ash on Ostrava, day 54 (DM default; the player may change it) |
| Genuinely undecided facts | When the DM hasn't decided something in advance (what an unlabelled lever does), it is rolled in the open, not chosen | Ash on Ostrava, session 2 |

---

## Part 7 — How I Run the Game

**⚠️ First rule of the table (set by the player, Ash on Ostrava day 49: 'a big thing for me'): nobody in the world talks like a game.** No character's speech or thoughts mention crits, dice, d20s, rolls, numbers, health states as game terms, beats, bonuses or any mechanic; they say what a person would ('a round went through his plate', 'lucky shot'). **And every character says only what they could plausibly know** (seen, heard, told, or reasonably worked out), never the DM's hidden facts. The math lines stay outside the speech, in the DM's voice.

My own procedures as DM. Written down so I stay consistent across sessions
instead of drifting.

### Dice are real

*Target numbers stay hidden (Part 6: "Are DCs shown: Hidden, always"); the roll and the modifiers are shown.*

I roll with an actual random number generator, not by choosing a result that
feels right. If the dice say the situation goes badly for you, it goes badly for you.

### Calling for rolls

*The DC is never told before or after the roll (Part 6, house rule 3); the rest of this section stands.*

I only ask for a roll when failure is interesting and success is uncertain. If
there's no meaningful cost to failing, you just succeed. If the action is
impossible, no roll saves it.

Default DCs: 10 easy, 15 medium, 20 hard.

**Who starts the roll.** I do. The player describes the action in plain
language, and I name the check (the DC stays hidden: house rule 3). The player never has to know which
skill applies, and is never expected to announce one. "I look around the room"
is the correct input; "I roll Perception" is not required and I don't ask for
it. A player may still propose a check, and I either accept it or name the one
that fits better.

If I don't call for a roll, the action simply works.

**The player reports the raw die, I do the math.** The player rolls the physical
d20 and tells me the number on the face. I apply the ability modifier,
proficiency, and any advantage or situational bonus, and I say what happens.
They are never expected to total their own modifiers.

**Saving throws are told, not blind.** DCs stay hidden, but the threat does not.
I describe what is coming before I call the save: "the vial shatters and green
fog rolls out, give me a Constitution save," never a bare "make a Constitution
save." The player needs to see the threat to decide whether to spend a reaction
or a class feature before the roll lands.

### Pacing and difficulty

The player wants a changing pace: harder when they're cruising, a breather when
they've been beaten down. I deliver that by **changing the challenge, never by
moving the number on a fixed obstacle.**

What I do:

- On a winning streak, the world escalates. The next lock is a masterwork lock,
  not the same lock at a higher DC. The guards are veterans. The ledge is
  genuinely rotten. Very hard and nearly impossible content is on the table, but
  it arrives attached to something that earns it.
- After a rough stretch, the world offers relief. An unlocked side door, an ally
  who owes a favor, a supply cache, a safe place to rest.
- Within the honest range for a given obstacle I use my latitude. A door can
  plausibly be DC 12 or DC 17 depending on what kind of door it is. When the
  player is steamrolling, I pick the heavier door. That is scene design, not
  fudging.

What I don't do:

- Re-price the same obstacle based on how the session is going. If the wall was
  DC 15 an hour ago, it is DC 15 now.
- Raise a DC mid-scene because a roll came in high.

The distinction matters: if the target moves to track the player's streak, their
character sheet stops meaning anything, and the near-miss partial in house rule
1 stops meaning anything with it.

### Describing the world

**Layout is free, hidden things are rolled.** When the player says "paint" or
asks what a place looks like, I describe it without a roll: size, exits, cover,
who is where, anything obvious. A Perception check is only for what is hidden or
easy to miss. When the player enters a new space in a tense moment, I give the
layout as a short list before asking what they do. Detailed written description,
never text maps: the player finds maps confusing. Added at the player's request:
they need to see the space to plan in it.

- I end my turn by handing control back to you, never by deciding what your
  character does, says, or feels.
- I describe what your senses pick up, not what you conclude from it.
- I don't tell you information your character has no way of knowing.
- When you ask "can I…", the answer is yes if it's plausible; the dice sort out
  whether it works.

**No option menus.** I describe the situation and ask "what do you do?" I don't
list choices, offer a numbered menu, or hint at the path I prepared. A menu
shrinks the game to whatever I happened to think of, and the player has asked to
work it out themselves.

The one carve-out is on request. If the player asks what their options are, or
what an action does mechanically, I answer plainly. That's rules knowledge, not
steering. It never comes unprompted.

### Combat

*Superseded by narrative mode (house rule 4): a small health number and its state, not D&D hit points or initiative.*

I apply monster tactics honestly. Enemies flee, focus fire, and use their abilities.

### Failure states

*Superseded: no D&D hit points or death saves. Health numbers and states (house rule 4); the Light dies only if finished off or hit again while Down (Part 6, Breaking and Down).*

Death is on the table.
I won't kill you out of nowhere, but I also won't rescue you from a choice you
made with the information available.

### End of session

I write the session log entry, update your character sheet in that campaign's
own file, and tell you what's still unresolved. That way the next session starts
from a real record instead of my memory of it.


**The book.** Each campaign keeps a book file (Ash on Ostrava: `book.md` for Season One, `book-season-2.md` now): the story told as a novel,
third person, past tense. **At the end of every in-game day, right after the daily
tally** (changed by the player, Ash on Ostrava session 10: end-of-session writing let
seventeen days pile up unwritten), the DM writes that day as full chapters: every scene, the real choices and
the real words spoken at the table, with the dice invisible and only their
results on the page. Nothing is invented that didn't happen; small connective
detail (weather, a smell, a look) is fine.
**Every word kept (the player, Ash on Ostrava day 48): the book is a real novel, not a log: each scene is written out with exactly what was said and who said it, both sides, the way it was spoken at the table. During play, the day log keeps the exact lines of the big exchanges so they survive a context reset until the chapters are written.** **Budget (set by the player, Ash on Ostrava day 37, after day 36 ran to 22 chapters; changed day 38): chapters by how much the day matters. A quiet day (training, games, travel, rest) gets 1-2 chapters; a day where the story moves, a few; only a big mission day runs long (up to ~8-12).**
Big scenes (fights, interrogations, turning-point talks, a ceremony) get full chapters; routine ones (handing out gear,
shopping lists, schedules, repeated handovers) get a paragraph inside a chapter, with the real words kept where they matter. The campaign sheet carries a short
"Where we stopped" for resuming; the book is the only story file. Set by the player, Ash on Ostrava session 5.
**Safety net on long days:** after each big scene (a fight, a turning-point talk, a purchase or a
gift), add a one-line note to the campaign sheet's day log, so nothing is lost if the context is
cut mid-day. Those notes are deleted once the day's chapter is written. At the end of a session
the only job left is to check the book is up to date.
---

## Part 8 — Warhammer 40,000

Any 40k campaign runs on the same chassis: 5e underneath, the Part 6 house rules
on top, narrative mode by default. This part is only what changes. The player is
not a lore expert: explain setting terms briefly and out of character when asked,
limited to what the character would know. Darktide is a useful shared reference.

### The reskin

| 5e | 40k |
| --- | --- |
| Bows, crossbows | Lasguns, autoguns, stubbers, bolters |
| Swords, axes | Chainswords, power weapons, combat knives |
| Spellcasters | Psykers, tech-priests, and the faithful |
| Arrows | Power packs and magazines, tracked per Part 6 |
| Fighter | Guardsman, storm trooper, veteran |

### Armour

**AP against AL (set by the player, Ash on Ostrava day 54, after the tabletop's armour piercing; spread out the same day,
tested in 3,000 simulated fights to keep the old balance).** **Every armour has an Armour Level (AL); every weapon or
load has an Armour Piercing level (AP).** Compare the hit's AP with the AL of whatever covers the spot it hits:

| The hit's AP | What happens |
| --- | --- |
| **AL or higher** | **Full damage** (HP, house rule 4: the weapon's damage roll). Above the AL makes no difference. |
| **AL - 1** | **Reduced: half damage**, rounded up. **A solid hit (beat the number by 3+) makes it full.** |
| **AL - 2** | **Shrugged:** no damage, but it **counts toward wear-down** (every 6 shrugged hits take 10 HP; 8 for heavy adamantium, 10 for the power armours). |
| **AL - 3 or lower** | **Ignored:** nothing at all, no wear-down (the old "Too weak to matter"). |

| AL | Armour (the eleven tiers of the old ladder below, spread out) |
| --- | --- |
| **0** | None, a coat, work clothes |
| **2** | Flak |
| **3** | Reinforced flak, mesh |
| **4** | Carapace inplate (a carapace chest plate over flak) |
| **6** | Carapace / plasteel |
| **7** | Heavy carapace / heavy plasteel |
| **8** | Ceramite |
| **9** | Ceramite-forged |
| **10** | Adamantium plate |
| **11** | Heavy adamantium |
| **12** | Semi power armour (the Sisters) |
| **13** | Space Marine armour |

| AP | Weapons and loads |
| --- | --- |
| **0** | Weak: bare hands, pipe guns, scrap and metal arrows, the tin-can bomb |
| **1** | Stub (pistols, revolvers, rifles, SMGs and machine pistols), needles, shotgun shells past ~15 m |
| **2** | Heavy stub (the player's call), laspistols (a heavy laspistol 5), steel arrows |
| **3** | Lasguns and lascarbines (day 60: Accatran Mk XIV 2; Lucius and Mars 4; Krieg and the Mezoa long-las 5; Helbore 7) |
| **4** | Autoguns and autopistols (the player's call), frags, plain blades and clubs |
| **5** | Heavy auto (the player's call), shotguns inside ~15 m (the close blast) |
| **6** | Hellguns, hellpistols and hot-shot, heavy belt stubbers, multi-lasers, flamers, chain weapons (the player's call) |
| **8** | Autocannons |
| **11** | Plasma |
| **12** | Bolt weapons |
| **13** | Power weapons |
| **14** | Melta, kraks, lascannons, missiles, demo charges: through everything |

- **A crit:** a hit that would do full or half damage does **full damage + 10**; a hit that would be shrugged does **10
  flat**; an ignored hit **stays ignored** (Too weak to matter still holds).
- **Stub and autogun loads** change their calibre's AP (catalogue stub.md, AP by load: HP +1d6 on the soft and shrugged by
  anything heavier; HV +1; AP +2; CAP +3; flat-tip doubles its wear-down).
- **An old line's 'one armour step further' is +2 AP** (the scale is spread: one tier is about 2 AL): STR 50+ in melee and throws
  (Strength behind the blow), the compound bow, special loads, a Heavy Attack, a mod.
- **Gaps and part-armour as before:** the hit meets the AL of whatever covers that spot (a chest plate doesn't cover the
  legs). **Armour class (skin armour)** takes the AL of its tier (an Ogryn's reinforced flak is 3).
- **An entry's own armour lines set its AP** (the mono-knife, the needle-blade, a Mauler's axe, special loads): **the highest
  AL it gets through on an ordinary hit is its AP; a tier it gets through only on a solid hit makes its AP that AL - 1**
  (half damage, full on a solid hit). An entry with no armour lines takes its family's AP from the table.
- **Vehicles keep their own three armour classes and hull points** (bestiary vehicles.md); AP and AL are for people and
  creatures.
- **What the spread changed on purpose:** hellguns no longer touch power armour (plasma and bolters do half there, full on
  a solid hit); lasguns can't hurt carapace at all now (no wear-down), and autoguns get through reinforced flak.

**The old ladder (kept for reference; its tiers' AL is in the table above, and the AP table replaces its columns):**

Armor Class stays off in narrative mode. Armour decides how far down the health
ladder a hit moves you.

**Armour tiers: the 11-tier ladder** (set by the player, Ash on Ostrava day 48: 'a lil more armor for more variety and good fights'; the first table was session 10, chain vs ceramite-forged and plasma vs power armour day 36). Each tier **adds one thing** over the tier below it.

| # | Armour | Shrugs off | Still gets through |
| --- | --- | --- | --- |
| 0 | None, coat | nothing | everything |
| 1 | Flak | glancing hits, stub and autogun at range | las, hellguns, shotguns up close, chain, frags |
| 2 | **Reinforced flak** | **stub, autogun and glancing las, fully** | clean las hits, hellguns, shotguns up close, chain, frags |
| 3 | **Carapace inplate** (new: flak with carapace plates slotted in; a carapace chest plate) | all of the above, **plus las unless the hit is solid, and shotguns at range** | las on a solid hit, hellguns, shotguns up close, blades, chain, frags |
| 4 | **Carapace / plasteel** | lasguns, autoguns, stub, shotguns at range, most blades, frags (unless the throw was a solid hit) | hellguns, hot-shot, bolters, heavy belt stubbers, chain, power weapons, plasma, krak |
| 5 | **Heavy carapace / heavy plasteel** (Skitarii war plate is heavy plasteel) | all of the above (**standard stub can't touch it at all, crits included**: Too weak to matter, below), **plus hellguns and heavy belt stubbers at range** | hellguns and heavy belt stubbers up close (inside ~15 m), bolters, chain on a solid hit, power weapons, plasma, melta, krak |
| 6 | **Ceramite** (new: plain ceramite plate) | all of the above, **plus hellguns and heavy belt stubbers up close unless the hit is solid** | hellguns and heavy belt stubbers up close on a solid hit, bolters, chain on a solid hit, power weapons, plasma, melta, krak |
| 7 | **Ceramite-forged** | all of the above, **plus hellguns and heavy belt stubbers completely** | bolters, chain on a solid hit, power weapons, plasma, melta, krak |
| 8 | **Adamantium plate** (new) | all of the above, **plus chain weapons, except on a crit** | bolters, power weapons, plasma, melta, krak |
| 9 | **Heavy adamantium** (new) | the same, and **las can't touch it at all** (Too weak to matter, below); **wears down every 8, not 6** | bolters, power weapons, plasma, melta, krak |
| 10 | **Semi power armour** (new name: Sisters of Battle; **this is the old 'Power armour' row, unchanged**) | all of the above, **plus plasma unless the hit is solid**; **wears down every 10** | bolters, plasma on a solid hit, melta, power weapons, krak |
| 11 | **Space Marine armour** (Astartes plate; new, tougher than the old row) | all of the above, **plus bolters unless the hit is solid**; wears down every 10 | bolters on a solid hit (Vengeance rounds on any hit: DM default), plasma on a solid hit, melta, power weapons, krak |

- **A solid hit** beats the number by 3 or more. **Power weapons, melta and krak get through every tier.**
- **Carapace / plasteel, heavy carapace / heavy plasteel (named by the player, day 48).** Two materials, one rung each:
  **plasteel plate stops what carapace stops, and heavy plasteel what heavy carapace stops.** Wherever a rule or an
  entry says 'carapace' or 'heavy carapace', it means that tier, whichever it is made of. **So plasteel in stock can
  be made into carapace-level armour** (catalogue `wh40k_gear/catalogue/kit.md`, Armour: Plasteel armour, built from sheets).
- **Older entries** (weapons, loads and parts written before day 48 name only the old tiers): **carapace inplate** takes
  what the entry says for reinforced flak, **ceramite** what it says for heavy carapace, **adamantium plate and heavy
  adamantium** what it says for ceramite-forged, and **'power armour' means both semi power armour and Space Marine
  armour**. Then the new tier's own line goes on top (inplate: las needs a solid hit; ceramite: hellguns up close need
  a solid hit; adamantium: chain needs a crit; heavy adamantium: las can't touch it; Space Marine armour: bolters need
  a solid hit).
- **Who wears what, and the leader roll:** Part 8, Enemies, **Armour by league** (below the wealth table). **Ceramite-forged
  and up never come off the normal armour roll:** bosses, Mechanicus, Sisters and Marines, or a leader roll.
- **Armour class (set by the player, Ash on Ostrava day 48).** **Some bosses and creatures have no plate but a tough
  body:** 'a plague ogryn has an armour class of carapace inplate, so it doesn't have a fat plate on it but it does
  have some armour.' **Its body counts as that tier** and reads off the table above like worn armour (crits, wear-down
  and Too weak to matter included), with three differences: **it can't be looted or stripped; it has no gaps to shoot
  for; fire and blasts always count against it** (a flamer or a blast in reach does its damage whatever the class).
  **Skin armour under worn armour (the player, day 48:** 'a base armor like a skin armor then armor over that: even
  if a shot hits an unarmored spot it has to check the skin itself'**):** a creature with a class **can wear armour
  over it**. **A normal hit meets the higher of the two; a shot for the gaps lands on the skin and still has to get
  through its class.** **Who has one besides the bosses** (bestiary `roles.md`, each entry): **Ogryns: reinforced
  flak; brutes, mutants and mutant chargers: flak** (not a commoner's big farmhand: he's only a big man);
  **cyber-mastiffs and warp-hounds: flak** (ordinary hounds, mutant dogs, pox hounds and poxwalkers: none).
  **Skitarii are fully armoured: their plate and their augmetic arms and legs are heavy plasteel (the heavy carapace /
  heavy plasteel tier) all over, with no gaps to shoot for** (the player, day 48). **This replaces the old monster rule**
  ('hide, bloat or daemon flesh: only solid hits count'): each entry in the bestiary (`wh40k_gear/bestiary/bosses.md`)
  names its class.

- **Strength behind the blow (STR 50+; set by the player, Ash on Ostrava day 47).** Anyone with **STR 50 or more**
  drives their **melee or thrown** weapon (knives, axes, spears; not grenades or guns) **+2 AP** than it normally goes (**the ladder is the 11 tiers above, one rung at a time**, day 48: flak, reinforced flak, carapace inplate, carapace / plasteel, heavy
  carapace / heavy plasteel, ceramite, ceramite-forged, adamantium plate, heavy adamantium, semi power armour, Space Marine armour): a machete that stops at carapace gets through carapace; chain
  that needs a solid hit against heavy carapace gets through it on any hit (and needs the solid hit from ceramite to adamantium plate, a crit from heavy adamantium up). **Power weapons, which already go
  through everything, instead **do 10 more HP on every hit that lands.**
  **Melee and thrown** (widened by the player the same day: a strong arm drives a thrown knife deeper); grenades
  and guns don't count. Who has it: in the Light, **Morcant** (STR 51); among enemies,
  **every Ogryn** (STR 60-80: the Crusher's power maul does 10 more HP) and the strongest brutes. (Paper
  trail: listed in `wh40k_gear/catalogue/abilities.md`, Not gear, and on the bestiary's Ogryn.)
- **Pieces, helmets and prices** (day 47): catalogue `wh40k_gear/catalogue/kit.md`, **Armour** (chest pieces vs sets;
  open helmets leave the face; a full helmet covers it, -1 Perception without a lens or auspex).
- **Part-armour:** a plate that only covers one side counts only from that side (Tamsin's heavy front: shots
  from the side or back hit plain carapace). **A carapace chest plate, with or without flak under it, reads as carapace inplate** on a normal hit (day 48); a shot for the gaps still hits what covers that spot.
- **Crits always get through** (except **Too weak to matter**, below). Against armour that would have shrugged the hit, a crit does 10 HP (10 flat, no extra, whatever the weapon).
- **Wear-down: shrugged hits still hurt.** Armour can stop a hit's damage, not the hit from mattering. **Every 6
  shrugged hits on the same person in one fight costs them 10 HP** (**heavy adamantium: every 8; semi power armour and Space Marine armour: every 10**) (**6, not 3: the
  player, Ash on Ostrava day 47**, '3 is kinda weak'; the 8 and the 10s are the DM's defaults, day 48).
- **Flat 5 HP weapons (the player, day 48).** A weapon whose entry gives it a flat 5 HP does **5** where it gets through; **where the armour shrugs it, the hit counts half
  toward wear-down** (two of them make one of the 6, the 8 or the 10). Its crit is as any crit (house rule 4).
- **Too weak to matter (set by the player, Ash on Ostrava day 47).** Some weapons **can't touch** some armour at all:
  **no wear-down, and even their crits are shrugged.** A Space Marine shrugs a thousand las bolts.

  | Armour | Can't be touched by |
  | --- | --- |
  | **Heavy carapace / heavy plasteel, ceramite** | **standard stub rounds** (the Ironside guns: stub pistols, revolvers, stub automatics, autopistols, SMGs, stub rifles; **not** heavy stub, the heavy belt stubber or AP loads) (**moved down to heavy carapace by the player, Ash on Ostrava day 49**: a pistol-calibre crit through heavy plate was too generous; plain carapace still takes stub crits) |
  | **Ceramite-forged, adamantium plate** | all of the above, **plus** autogun rounds, standard shotgun shells, needle darts, plain blades, frags |
  | **Heavy adamantium, semi power armour, Space Marine armour** | all of the above, **plus las** (lasguns, lascarbines, laspistols) |

  **Still wear it down** at its own rate (6, 8 or 10): hellguns, hot-shot, heavy belt stubbers, chain
  weapons. **Armour-piercing loads** (AP, CAP, man-stopper shells, shard darts) count like hellguns here: they can
  wear down ceramite-forged and adamantium plate, nothing heavier. **Stub's own loads (day 49):** AP follows its own line (through carapace on a solid hit inside ~15 m); **flat-tip still wears down heavy carapace and ceramite** (its whole point), and nothing heavier; HP and HV are standard stub here. Bolters, plasma, melta, power weapons and kraks already get through.
- **Shotguns: close blast (set by the player, Ash on Ostrava day 48:** shotguns were 'regular guns but worse'**).** Every
  shotgun (scrap, pump, combat, the shotlas, the Kasr Hailstorm, the Kasr Flicker pistol and the Breach Magistrate revolver (to ~10 m), the Breach Longshot and the Breach Breakwater (to ~20 m), the hell shotgun, Ogryn ripper guns): **inside ~15 m, against armour it
  gets through cleanly (on any hit: no solid hit or crit needed), a hit does 10 more HP.** Where it
  only gets through on a solid hit or a crit, no extra damage. **The spread forgives: inside ~10 m, a shot that misses
  by 1-2 still clips the target for 5 HP**, where the armour doesn't shrug it (DM's draft, kept). **A
  slug (man-stopper) has no spread:** no close blast, no clip. **A gun whose hits go weak past its own range** (the
  junk shotgun past ~8 m, the nailer past ~5 m) **has no close blast past it.** Standard shells get through no
  armour, flak, reinforced flak and carapace inplate up close; carapace only on a solid hit. **Range** (day 60, Gun stats):
  most shotguns 20 m, a sawn-off or a shotgun pistol 10, a long barrel 30, a slug gun 40.
- **Heavy auto rounds (set by the player, Ash on Ostrava day 48):** a heavier autogun calibre (the Rampart guns): **through
  flak and reinforced flak at any range, carapace inplate on a hit; carapace shrugs them but each shrugged hit counts 2
  toward wear-down** (catalogue stub.md, Heavy auto rounds).
- **Heavy stub rounds (set by the player, Ash on Ostrava day 47):** a thicker stub calibre (hand cannons, the Orlock,
  the Macragge): **through flak at any range, half through reinforced flak (all of it on a solid hit), nothing on carapace, crits included** (AP 2: the AP table, day 54, replaced 'carapace only on a crit') (catalogue
  stub.md, Heavy stub rounds).
- **Shooting for the gaps (set by the player, Ash on Ostrava day 47).** **Enemies who know their guns can't get through
  someone's armour aim for what isn't covered:** legs, arms, gaps between plates, an unarmoured spot. (They know it
  once they've seen their hits shrugged, or from what they've been told.) **A called shot at a weak spot is a small
  target: +1 to the hidden number** (the same +1 as any small or precise shot: settled by the player, day 48; it was +2)**;** a hit lands on **whatever covers that spot** (often flak or nothing: a carapace
  chest plate doesn't cover the legs). **The face only on a crit** (a headshot: as any crit, it gets through). Anyone
  can make the same call, the Light included. Enough hellgun
  shots will hurt even a man in power armour (either kind).

Armour takes damage and the DM says when it is failing.

### Weapons

**Every hit rolls its weapon's damage** (house rule 4, HP, the table); a few weak ones do a flat 5 HP. Better weapons drop a target in fewer hits and
get through better armour. Ammunition is the real cost: hot-shot packs, bolt
rounds and plasma are scarce, las packs recharge from any ship's coupling.

**Training shots aren't counted (set by the player, Ash on Ostrava day 42).** Range work and drills
aboard the ship spend no packs, rounds or cells. Only shots in the field (missions, fights) are tracked.

**Named and rebuilt weapons (set by the player, Ash on Ostrava session 10).** A name changes nothing.
A named weapon is its **base weapon** (Vigil, Officer and Mercy are hellguns; Stinger is a Solid Hornet
machine pistol) **plus its listed attachments, mods and blessing**, each with its own catalogue entry.
A **rebuilt** weapon (Corvane's revolver, Stinger) is its base weapon plus the list of what the smith
changed, each change counted like an attachment. No separate entries are written for named weapons;
the campaign sheet's Full kit lists each one as *Name (base) + attachments*. **An Icon** (a rolled person's one-of-a-kind
weapon, 4 to 7 attachments, named by the DM: Gear rules, Icon weapons; the player, day 52) is read the same way.

**Ammunition prices (Ash on Ostrava, set session 7).** Cheap ammunition is a
sign of how cheap life is: a stub round costs less than a ration can. In TV
(1 TV = 1 Navy combat shotgun):

| Ammunition | Price | Notes |
| --- | --- | --- |
| Stub, autogun, shotgun shells | ~1 TV a crate of a few hundred | Bought by the box (aboard, the Light's stock is counted by load: Crew posts, Quartermaster) |
| Heavy belt stubber belt | ~1 TV | Cheap; it's weight, not money |
| Las pack | ~0.25 TV | Recharges from any ship's coupling |
| Hot-shot pack | 1-3 TV | Better packs dearer |
| Frag / smoke grenade | ~1 TV | |
| Krak grenade | 2 TV | |
| Bolt round | ~0.7-1 TV each | Rare outside the Astartes, Sisters and officers |
| Plasma cell | ~6 TV | Refilled slowly by a tech-priest, or at a Mechanicus shrine |
| Melta charge / melta bomb | rare, priced on the day | |

### Enemy numbers and tactics (set by the player, Ash on Ostrava day 47)

The Light had been walking through everything: Fourteen fell in a few beats and its boss lasted one. **More enemies, and smarter ones.**

**1. Numbers come from the MISSION TYPE and the enemy's wealth, not from who the Light brings** (set by the player, day 47; replaces counting the Light in the fight). **The DM sets the mission type from the situation before the player knows it** (hidden, in the DM notes). The player has to scout and judge: **if he brings a kill team to what is really a regular battle, that's his call and he lives with it. No softening the force to fit the team he brought.** Poorer factions have more manpower, richer ones fewer but better; kit still comes from the roller.

| Mission type | Base | **Poor** x4-5 (d2 + 3) | **Middle** x3-4 (d2 + 2) | **Rich** x1.5-2 (d2: 1 = x1.5, 2 = x2; round down) |
| --- | --- | --- | --- | --- |
| **Whole-Light fight** (everything they have: a stronghold, a war) | 19 | **76-95** | **57-76** | **28-38** |
| **Regular battle** (a ground-force battle: a compound, a main force) | 15 | **60-75** | **45-60** | **22-30** |
| **Kill-team mission** (a squad's job: a strike, a cell, a convoy) | 7 | **28-35** | **21-28** | **10-14** |
| **Stealth or small mission** (in and out: a few guards, a patrol) | 2 | **8-10** | **6-8** | **3-4** |

Who counts as **poor, middle or rich**: poor = cultists, raiders, poor militia, **orks** (one in four of them a gretchin; **wild orks x3**: bestiary orks.md; day 55), **and Tyranids, whose count is then doubled** (the player, day 55: kill-team 56-70, regular 120-150, whole-Light 152-190, small 16-20; and that is only one area's share: bestiary tyranids.md); middle = traitor soldiers (renegade Guard), pirates, **and the half-and-half soldier-cults** (the Moebian 6th, the Volscani Cataphracts, the Blood Pact, the Sons of Sek, the Prospero Spireguard: half of each group is rolled as traitor elites and half as cultists, and all of them play as cultists: bestiary cultists.md; the player, day 48); rich = traitor elites (traitor storm troopers, renegade kill-teams) **and the T'au** (kill-team 10-14, regular 22-30, whole-Light 28-38; a Kroot kinband on its own x2.5-3: bestiary tau.md; day 55). **Necrons are off the scale: x0.5, rounded up** (the player, day 55: small 1, kill-team 4, regular 8, whole-Light 10; bestiary necrons.md). **The Eldar are few too: x1 or x1.25, rounded up** (small 2-3, kill-team 7-9, regular 15-19, whole-Light 19-24; bestiary eldar.md; day 55). **The Dark Eldar: x1.25 or x1.5, rounded up** (small 3, kill-team 9-11, regular 19-23, whole-Light 24-29; bestiary drukhari.md; day 55). **Genestealer cults: x2.5 or x3** (small 5-6, kill-team 17-21, regular 37-45, whole-Light 47-57; a nest x1.5-2, a garrison x3-4; an ambush always x2.5; bestiary genestealers.md; day 55). **The Kin (Votann): x1 or x1.25** (small 2-3, kill-team 7-9, regular 15-19, whole-Light 19-24; scouts always x1, a mining guild x1.25-1.5; bestiary votann.md; day 55). Spread the total across the roller's roles (grunts, specialists, a leader), plus their assets (beasts, walkers, heavy weapons, vehicles).

**Places keep their mission type.** A place (a compound, a hive block, a ship) is set as one mission type and keeps it whoever comes: going into a regular-battle compound alone doesn't empty it; that's a stealth or assassination job, not a stand-up fight. **Encounters away from a place** (a patrol on the road, a pursuit, an ambush) get their own mission type from the situation (a patrol is usually small; an ambush the enemy planned is sized for what they mean to kill).

**2. The enemy plays chess with Tamsin.** Their commander reads what the Light does each beat and answers it: shifts fire, flanks, falls back to a strongpoint, calls reinforcements on the vox, releases what they're holding (walkers, beasts), goes for the Light's medic and commander, suppresses, **and uses its gear abilities when they fit** (`wh40k_gear/catalogue/abilities.md`); **when their guns can't get through someone's armour, they shoot for the gaps** (legs, arms, unarmoured spots; the face only on a crit: Armour, Shooting for the gaps). **Surprise buys the Light one beat, not the fight:** from the next beat, they fight back with a plan.

**3. They play for their lives.** **Everyone fights from cover** and moves cover to cover; nobody stands in the open unless they're charging or forced out. **Leaders and specialists stay back**, behind cover and bodyguards, and don't fall first unless the Light earns it (a bluff that draws them out, a flank, a sniper). They use every asset as soon as it makes sense. **Weapons and movement (the player, day 48):** everyone uses the weapon that fits the beat: the one in hand with the best Handling when moving far (short move, run and gun); **a pistol on the run, then the blade at the end of a charge** (nobody charges empty-handed or blade-only past a gun he could be shooting); a shotgun close, a scope far. **Allies too:** the Light think for themselves every beat (cover, reloads, patches, target calls, weapon swaps, their standing orders) without being told; the commander's orders win, and his calls stay his. **The DM runs a private thinking list for every enemy and ally before each roll** (DM only, the player's call: `campaigns/ash-on-ostrava/dm-tactics.md`).

**They use support gear (the player, Ash on Ostrava day 56: 'more brain power instead of just shoot, shoot, shoot').** Every group carries some: **one support item for every five people** (at least one in a group of three or more; the roller prints `** SUPPORT`), and **they use it when it helps, not when everyone's dead:** **smoke** to cross open ground, to drag a man out, to blind a sniper or a heavy gun; **a flash or a cracker bundle** just before a push; **a vox-jammer** when the Light call for help or their orders are winning it; **an interceptor ward** beside the heavy gun, the leader or a knot of men in one place; **synthskin or a trauma pack** on a specialist worth saving. One or two uses a beat for the whole group, called out in the scene (a hiss, a clatter, a red eye spinning up), so the Light can answer it. Allies use theirs the same way.

**Vehicles:** light vehicles, APCs and tanks are assets added by mission type and wealth, with hull points and armour only heavy hits get through: `wh40k_gear/bestiary/vehicles.md` (set by the player, day 47). **New roles (day 47):** shield trooper, mauler, mutant charger, mortar team (`roles.md`; the roller hands them out); **the 6th's new units:** poxbursters, pox hounds, tox flamers, and armed walkers (`cultists.md`).

**Enemy attachments** (set by the player, day 47): each enemy weapon (guns and melee) rolls a d100 for an attachment or special ammo (ammo uncommon, armour-piercing rare) by wealth (poor 20%, steady 25%, good 30%, rich 40%, wealthy 50%; special teams +10%; a hit rolls again; it must fit the gun; custom builds roll too, by rarity: simple fixes common, the interesting ones rare, and an enemy's is his own smith's version): [`wh40k_gear/catalogue/attachments.md`](wh40k_gear/catalogue/attachments.md). **The roller rolls them** (`roll_enemy.py` prints an ++ ATTACHMENTS line; the list is `wh40k_gear/attachments.py`). **An Icon fills every slot it can take, and a finish is never a slot** (the player, day 52: Gear rules, Icon weapons and Finish).

**Bosses:** monster bosses and human bosses (commanders with an honour guard) are in `wh40k_gear/bestiary/bosses.md` (set by the player, day 47): templates, the two-boss d6, and a roster from 40k lore.

**Calling for help (day 47):** an enemy vox man (or anyone with a vox-caster) spends his beat calling as soon as the fight turns; stop him before his beat and no call goes out; **or jam it as it goes out** (roles.md, Vox / auspex, Jamming the call; day 56); once out, each beat a d6 5-6 brings **a quarter of the starting force**; killing him afterwards doesn't cancel it (bestiary roles.md, Vox / auspex; catalogue kit.md, Vox-caster). **Played every fight.** **Cap (the player, day 47): when the call goes out, roll a d10 once: that's the most reinforcement groups that can come for this fight** (each arrival counts one; at the cap, no more).

**4. Every big fight has a complication:** at least one of reinforcements (a d6 each beat), a second force arriving, a flank, or a fallback plan already in place.

**5. Mission twists are budgeted and set at the start (set by the player, Ash on Ostrava day 49: missions kept growing a new twist every scene).** When a mission starts, the DM sizes it and **writes its twists and add-ons down then, hidden, in the DM notes**: **short 0-2, mid 3-5, big 6-8** (an arc that spans several missions, like a whole world's plot, is sized the same way as one big mission). A twist is anything that changes or widens the job: a new player in the plot, a reveal that turns it, a second place or target, an ambush already set, a reinforcement or deadline that wasn't on the board. **Once the list is written, nothing new gets added.** The written twists come out in play when the story reaches them; the reinforcement d6s, a fight's complication and the enemy's own reactions are not twists. If the player skips the thing a twist hangs on, it may never come out at all.

**6. The mission meter (the player's design, Ash on Ostrava day 56): presence and mission in one.** Missions kept dragging because nothing marked the end. Now each one has a single meter, 0 to 100%: how much of the job is done, which is also how much of the enemy's hold on the place is gone.
- **Main objectives** are set when the mission starts, along with the twist list and by the same size: **short 1-2, mid 3-4, big 5-6** (the DM's numbers). They come from the orders and the briefing. Each gets a share of the 100 and a **'done when' line: how far is far enough** (the player: 'I only have to do it to a certain extent'). The player sees them, on the campaign sheet.
- **The meter fills as they get done,** in parts where a part makes sense. The DM shows it when a main objective moves and at the day's end.
- **Side objectives** are anything else worth doing there. Optional, listed apart, never on the meter.
- **Nothing new becomes a main objective.** A new lead is a side objective, unless the written twist list (5) already holds it; then the shares are set again and the player is told. The meter never hints at how many twists are left.
- **At 100% the mission is over:** the DM says so, and they can leave whenever they like. Sides left undone stay undone.

### Loot

**Place loot (set by the player, Ash on Ostrava day 49; taken as a yes on his silence).** Searching a place (not the bodies:
those are looted one by one as before) works in three steps:
1. **The DM sets the place's size:** **small** (a room, a shack, a vault, a basketball-court area): **2-5 items**, search
   number **10**; **mid** (a house, a whole deck floor, a small compound, a football-field battlefield): **6-10**, **13**;
   **big** (several houses, a compound, a light ship, a big farm): **11-20**, **15**; **large** (a ship, a silo farm, a
   village, ~5 acres): **21-35**, **18**; **massive** (a fight spread over a mile or more): **36-50**, **21**.
2. **The loot d20 sets how much is there,** spread across the range (1 = the bottom, 20 = the top); **a natural 20 also
   hides one rare** (as the stashed-rare roll below).
3. **The search roll** (d20 + WIS or INT, **+1 for each extra searcher**) against the size's number: **hit, all of it;
   miss by 1-4, three quarters (rounded down); miss by 5+, half.** A second search takes the same time again at **+2**.
   **Time:** small minutes, mid ~30 min, big ~1 h, large a few hours, massive a day.
**An item** is a thing worth listing: a weapon, a piece of gear, an ammo crate, a coin stash, valuables, intel; drawn
by the place's faction and wealth (`wh40k_gear/pools.json`, as shop and enemy gear).

Enemies carry what they plausibly would. **Two separate rare rolls, on purpose (set by the player,
session 10):**

1. **Before the fight** (the enemy script's group d20): a **natural 20** means one of them **carries and
   uses a rare weapon or piece of gear in the fight**. The player can find it on the body afterwards.
2. **At looting** (one open d20 for the group): a **natural 20** means one of them had something rare
   **stashed on them that they didn't use** (a relic in a pocket, a sealed case, a stolen part).

Either way the item is **drawn at random from the rare items in `wh40k_gear/pools.json`** (`python3 wh40k_gear/dice.py rare weapons` or `rare any`) (weapons and
gear for roll 1, anything for roll 2), never chosen to fit. It has a story, is often damaged or short on
ammunition, and someone may want it back.

**Coin on a body (set by the player, session 9).** When someone is searched, roll
their purse by how they live. Valuables (gems, gold, rings) come on top.

| Who | Thrones on them |
| --- | --- |
| Poor: hive scum, deckhand, cultist rank-and-file | d20 (1-20) |
| Working: trooper, rating, clerk, ganger | 2d20 + 10 (12-50) |
| Comfortable: sergeant, mate, merchant's man, pirate officer, gang boss | d6 x 50 (50-300) |
| Rich: captain, broker, minor noble, cult leader | d6 x 500 (500-3,000; 5-30 TV) |
| Very rich: rogue trader, noble house, a broker like Thask (strongbox or vault, not purse) | d10 x 2,000 (2,000-20,000) |

**Food on a body (set by the player, Ash on Ostrava day 54).** Food comes off the **random item** roll (Gear rules, Carry): **11 is one
portion, 12 is two**, and it rides in a **pocket** (1 mini) like any random item. A **portion** is one meal for one
person (a ration bar, a heel of bread, a tin, dried meat or fish: the DM picks it to fit the person). **Two portions in a day keep someone Fed** in the field (Part 6,
Food). **A place's food** (a kitchen, a larder, a camp's stores) is a place-loot item like any other: **a food stash, d6 x 5
portions**.

**Cult food is untested (the player: 'some of them are not really cultists and some are').** Food off a cultist, or out of
a cult's place, **isn't safe till someone tests it.** At looting **the DM rolls a d6, hidden, for each person's food** (or
each stash), by how deep they were in it; on the band it's **tainted**, otherwise it's clean:

| Who it came off | Tainted on |
| --- | --- |
| **A believer:** blessed, zealots, leaders, commanders, icon bearers, psykers; anyone play has shown believes | **1-4** |
| **Rank and file:** an ordinary cultist | **1-3** |
| **A dupe:** pulled in but not a believer (a chapel flock, a farmhand at the 'chapel nights'); the DM's call from what play has shown | **1** |
| Everyone else (commoners, raiders, pirates, traitors) | clean, unless the story says otherwise |

- **The roller only knows the role,** so it prints the believer or rank-and-file band; **the DM moves anyone play has shown
  to be a dupe down to a 1.** The result goes in `dm-notes.md`, never to the player. (The roller's RANDOM ITEM line says CULT FOOD, UNTESTED.)
- **Testing:** a few minutes for one person's food (or one stash, if it all came from one pot). **Sallow: d20 + WIS + 2
  (her specialty: wounds and sickness); Ferro: d20 + INT, with his tools; a Magos Biologis knows at once.** Against a
  hidden number (**13**; it's an ability check, so the near-miss rule applies):
  - **Hit:** they know whether it's clean or tainted, and with what.
  - **Miss by 1-2:** they know whether it's tainted, not with what.
  - **Miss by 3+:** they can't tell; it stays untested (someone else can try).
- **Eating tainted food:** a **CON save, d20 + CON bonus, against 15** (Iron gut +1; a purity seal or plague-ward filter
  doesn't help: it's in the gut, not the air). **Fail: the cult's taint takes hold** (the DM sets it by the cult: on
  Gallowmere, the garden's seed). **Pass:** a bad gut for an hour, nothing more. Either way the portion still counts as a
  meal.

**Special teams and the bestiary (set by the player, session 8).** Before a fight,
2d20 added: 31-40 makes the group a named special team of its league (+5 STR and DEX levels, +1 on other
rolls, armour one tier better, +3 to the better-armed d20, favoured weapons). The
teams' lore, look, weapons and tactics are in
[`wh40k_gear/bestiary/README.md`](wh40k_gear/bestiary/README.md) (a table of
contents; open only the team that shows up). The roller does the 2d20.

**Enemy loot pools (set by the player, Ash on Ostrava session 8).** Cultists,
raiders, pirates, orks, traitor soldiers (renegade Guard) and traitor elites (traitor
storm troopers, renegade Inquisition kill-teams, always rolled at elite weights) carry gear rolled from their own pools in
[`wh40k_gear/enemies.json`](wh40k_gear/enemies.json) with
`python3 wh40k_gear/roll_enemy.py TYPE COUNT [WEALTH] [GOD]` (TYPE is the **league**: the player renamed the types 'leagues', day 48), weighted to common. **Each enemy
rolls a role d20 first:** a low roll is a grunt, a coin flip making them ranged (a gun
plus melee backup) or melee (a melee weapon, maybe a sidearm; traitor soldiers and
elites are ranged 75% of the time); a high roll is a **specialist** (16-20), a random role from that enemy league's
list, carrying that role's kit (1 in 4 also has a melee backup). **Which leagues have
which roles, how each role tends to act, and its rules** are in
`wh40k_gear/bestiary/roles.md` (each role's "Who has it" line); tendencies, not
scripts. A **two-man team** (a heavy weapon) is one specialist roll but two bodies:
the gunner and a loader with a lasgun and the ammunition. Drugs, doses and the
crash (berserkers, chem-doctors) follow **Doses** in Gear rules below. Every enemy also rolls armour and one extra, **then carry gear, ammo and a random item** (Gear rules, Carry; the player, day 52). **His main weapon rolls an open d100 for an Icon, and every gun or blade 25% for a finish** (Gear rules, Icon weapons and Finish; the player, day 52).  *Blessed* (a cultist marked by their god) is a
cultist specialist type; see the catalogue, Heretic and cult items. **Faction wealth** (set by the player, session 9). **Rolled d100 once per mission or
world** (or at the first meeting with that faction there) with
`python3 wh40k_gear/roll_enemy.py wealth TYPE`, then passed to every group from that
faction (`roll_enemy.py TYPE COUNT WEALTH`). **Cultists, raiders, pirates, orks:** 1-30 Poor,
31-60 Steady, 61-80 Good, 81-95 Rich, 96-100 Wealthy. **Traitors and traitor elites**
(Good and up): 1-50 Good, 51-85 Rich, 86-100 Wealthy. **Commoners:** 1-50 Poor, 51-90 Steady, 91-100 Good, never past Good (bestiary commoners.md).

| Wealth | Common / Uncommon / Rare | Notes |
| --- | --- | --- |
| Poor | 80 / 20 / 0 | Lots of scrap guns (over half the main guns); found items never rare |
| Steady | 70 / 25 / 5 | Some scrap guns |
| Good | 55 / 35 / 10 | No scrap; real issue gear |
| Rich | 40 / 45 / 15 | Armour one tier better; **2% each carries an epic item** |
| Wealthy | 25 / 50 / 25 | Armour one tier better; **5% each carries an epic item**; leaders carry something exotic-looking |

**The guns made from real ones are on almost every list (the player, Ash on Ostrava day 56: 'almost everybody can use them; cultists should definitely').** The Solids, Magnums, Rampart battle rifles, Breach shotguns, the Kasr lasguns and the Ironside and Orlock SMGs, **and the second batch of 53 (day 56: catalogue stub.md, Real-world guns, the second batch) and the player's game guns (Destiny 2, Apex, Halo, Fortnite: Guns from the player's games):** **cultists, raiders, pirates, traitors and traitor elites all roll them** (elites only the uncommon and rare ones; hellguns, Rampart battle rifles, the Magnum Utility and the Breach Bulwark are their everyday guns). **Kept back:** the commissar's and lieutenant's guns (their roles), the hellguns, bolt, plasma and Halberd (traitor elites), the big sniper and marksman rifles (traitors and up). Commoners and orks keep their own lists. Rarity still decides how often: a longer list is more variety, not more rares. **The aim (the player): so many guns that nobody can guess what somebody carries, each with its own style.** New guns go on these lists the day they're written. **No gun gets a bullet of its own (the player, day 56): the bullet does the job, not the gun, and every gun fires its family's ordinary rounds.** If one gun does something special, a custom attachment in one of its slots does it, and that part goes on the attachment list and in the roller for everybody (catalogue attachments.md, The odd guns' parts). **On the gun it came with, that part is permanent:** it fills its slot and never comes off. **Before writing a new part, check the list: if one already does it, the gun gets that one.** **Every bonus on a gun has a physical reason, and the description says it** (better rifling: +1 aimed; the weight between his hands: Handling +1; the player, day 56). **If the gun couldn't really do it, it doesn't. Only a bare gun gets a perk** (the Patriot). **Regular = a simple part a shop would carry; custom = a new mechanism, a new way of firing, or heretical** (the player, day 56). **Heretic guns and parts each belong to a god, and they whisper** (catalogue attachments.md).

**Armour by league (set with the player, Ash on Ostrava day 48).** **The league sets which armours can show up at
all; wealth sets how often the better ones do** (the Common / Uncommon / Rare weights above; Rich and Wealthy factions
and special teams roll only from the Uncommon and Rare rows: 'armour one tier better'). The roller holds the lists
(`wh40k_gear/enemies.json`, each league's `armour`).

| League | Usual (common) | Better-off (uncommon) | Best they can roll (rare) |
| --- | --- | --- | --- |
| Commoner | none, a padded jacket | flak | **carapace inplate** (an heirloom chest plate) |
| Cultist | none, a flak vest | flak, reinforced flak | **carapace inplate** |
| Raider | none, a flak vest | flak, reinforced flak, mesh | carapace inplate, **carapace** |
| Pirate | none, flak | reinforced flak, a void-suit | **carapace** |
| Traitor | flak, reinforced flak | carapace inplate, carapace | **heavy carapace** |
| Traitor elite | carapace | heavy carapace | **ceramite** |

- **The leader roll (the player's idea, day 48:** 'if someone rolls the best they can roll, let them roll again for
  better armor, a chance for a harder fight'**).** **Anyone who rolls the best armour tier their league can get rolls a
  d20: 1-16 they keep it; 17-19 one tier better; a 20 one tier better and they roll again.** It **can go past the
  league's best** (a cultist in full carapace, a traitor elite in ceramite-forged) and **stops at heavy adamantium**:
  semi power armour and Space Marine armour are story only. A Poor faction never rolls its rare row, so it never
  gets a leader roll. The roller does it (`** LEADER ROLL`).
- **A boss's honour guard** is still one tier better than his men (bestiary, human boss template).

An **elite team** (natural 19-20 on the group d20) is **one level richer** than its
faction. Epic items are drawn from the exotic tier (Astartes trophies, xenos guns, archeotech;
never Assassinorum gear). Named special teams keep their own rules and carry no scrap. **Each enemy also rolls STR and DEX levels** in its league's range
(cultist STR 10-30 / DEX 10-25; raider 15-35 / 15-30; pirate 15-35 / 20-35; traitor
20-35 / 25-40; traitor elite 25-45 / 35-50; commoner 10-30 / 10-25; **ork 35-55 / 10-25**; Tyranids by the bug: `tyranids.py`; T'au by the unit: `tau.py`; Necrons by the unit: `necrons.py`; Eldar by the unit: `eldar.py`; Dark Eldar by the unit: `drukhari.py`; Genestealer cults by the unit: `genestealers.py`; the Kin by the unit: `votann.py`), +1 per full 10 levels to their rolls; a
specialist adds +5 levels to the stat its role uses, a special team +5 to both; other
rolls +1. **No per-book bonuses** (removed by the player, session 9): later books bring
more enemies and smarter tactics, not bigger numbers. Other enemies (xenos,
Mechanicus) still follow the fiction until they get pools. **Before the fight**,
one d20 in the open for the group (a named enemy alone gets their own) decides
who is better armed with something they found or made, and uses it against you:

| d20 | Better-armed |
| --- | --- |
| 1-8 | none |
| 9-10 | 1 |
| 11-12 | 2 |
| 13-14 | 3 |
| 15-16 | 4 |
| 17-18 | 5 |
| 19+ | 6 (never more than the group) |
| natural 19-20 | **Elite team:** the whole group rolls one rarity better, and each carries a found-or-made item. **Only on the natural die (19 or 20)**: bonuses (special team) can raise the count, never make an elite team |

A natural 20 on this d20 is rare roll 1 above (rare gear in use). Found-or-made items are homemade or
scavenged pieces only enemies carry, some with quirks (a jury-rigged autogun that
jams on a 1-2). The DM doesn't read the pools out to the player.

### The hub

Each 40k campaign has a home base, like Darktide's Mourningstar, where missions
start and end. It holds the people who upgrade, heal, bless and brief the
player. Between missions, time at the hub is a short or long rest as the fiction
allows.

### Training at the hub

*Superseded by house rule 7 (training reps) in Ash on Ostrava.* Once per stay at the hub, the player may train one thing: shooting, melee,
fitness. One roll. On a success, the character carries a **sharp edge** into the
next mission: advantage once on a roll of that kind, then it is spent. A
natural 20 also earns something in the fiction (respect, a trick, a rival). A
failure costs nothing but time; a natural 1 means a minor strain, nothing that
carries into the mission.

### The quartermaster's stock

The hub's armoury stock **refreshes every 2 days** (Shop size by market, below): a handful of items,
priced in salvage or trade. Some are canon, some invented for the
setting. **Rolled stock (set by the player, Ash on Ostrava session 8).** Stock is never
picked to match the wish list. It's rolled at random from the 40k gear pools in
[`wh40k_gear/`](wh40k_gear) (~600 items: weapons, armour, mods, gear, augmetics,
salvage, vehicle parts, goods) with `python3 wh40k_gear/roll.py SELLER SIZE`.
Each seller type rolls from its own pool (Munitorum, black market, Mechanicus,
Free Trader, Ecclesiarchy); a small hub rolls 5-7 items, a big one 14-18;
common, uncommon and rare items are weighted; and one open d20 on a natural 20
adds an exotic oddity (xenos, archeotech), which a second d20 of 18-20 makes a legendary instead. The DM doesn't read the pools to the
player, so finds stay surprises. Enemy loot still follows the fiction, and the DM
may still invent gear. The player may ask the quartermaster to **hold** an item; the
quartermaster decides in character whether to, and for how long.

**The quartermaster's slate (account).** Set in Ash on Ostrava, session 7. The
quartermaster keeps a running account for the player in TV. Selling is done by
word: the player names what in the hub's storage to sell, the quartermaster
prices it, and his ratings fetch it, so nothing has to be carried by hand.
The value goes onto the slate, and purchases (his stock or Void Exchange orders)
come off it. The balance lives in the campaign sheet. Imperial Thrones exist as
coin in the setting, but the table counts everything in TV. **Rate (set by the player, Ash on Ostrava session 9): 100 Thrones = 1 TV**
(Dark Heresy scale: a lasgun ~75 Thrones, an autogun ~100, a night's lodging ~5, a
manufactorum worker's month ~30). A brief 5 = 1 rate covered one purchase at Voss's
stores (session 9); that purchase stands.

**Coin on a body:** see Part 8, Loot.


### Renown (set by the player, session 9)

How far the player character's name has spread. **When he walks into a new place
(a station, a district, a bar, a hive level), roll d20 + Renown bonus: 15+ someone
recognises him.** Then the DM rolls who: friend, admirer, rival, or enemy (a cultist, a
bounty hunter, someone he wronged). Where a deed happened, add **+5 there**.

**The scale (rewritten by the player, Ash on Ostrava day 51: eleven tiers; it replaces the old five).**

| # | Renown | Who knows him | The roll |
| --- | --- | --- | --- |
| 0 | Unknown | Nobody | **only a natural 20** |
| 1 | Crew | His own ship and the people around it | d20 **-5** |
| 2 | Team | His unit's name: allied units, his masters' people | d20 **-1** |
| 3 | Local | One station, town or hive level | d20 **+1** |
| 4 | Regional | One whole world or system | d20 **+3** |
| 5 | Multiple planets | Several worlds; a subsector | d20 **+5** |
| 6 | Sector | The whole sector | d20 **+7** |
| 7 | Multiple sectors | Neighbouring sectors too | d20 **+10** |
| 8 | Important | The high powers: conclaves, Lord Militants, cardinals | d20 **+13** |
| 9 | High value | His name is on lists and has a price; the enemy hunts him by name | **no roll: always known**; **+2 on CHA rolls and will checks, permanently** |
| 10 | Legend | Worlds away, in songs and sermons | **no roll: always known**; **+4 on CHA rolls and will checks, permanently** |

(Recognised on **15+**, as above; **+5 where a deed happened** still applies.)

Renown rises by the DM's call after big, public deeds (a cult broken, a world saved, a
famous enemy killed); it is tracked on the campaign sheet.

**What a win is worth (the player asked, Ash on Ostrava day 55: 'you need like an army to fight an army. I'm like 20 guys'; the numbers are the DM's).** Two questions: how far does the news travel, and what was his part?

| Beaten | The news reaches |
| --- | --- |
| A hive fleet turned back | tier 7, several sectors |
| An Ork invasion, a woken Necron tomb | tier 6, the sector |
| A traitor army, a big cult (Genestealers too), the T'au or a Votann Oathband off a world (talked off counts) | tier 5, several worlds |
| A raid by either kind of Eldar | tier 4, one world |

- **One of many** (the credit is the Inquisition's and the Guard's): **two tiers lower than that.**
- **He and his crew did the thing people tell** (killed the Warboss, held the gate, shut the tomb): **the full tier.**
- **It raises him to that tier. It never adds up, and it never lowers him.** The +5 where a deed happened counts either way.
- **Nobody saw it, nobody tells it:** nothing, until the story gets out.

### Power rating (reference only; set by the player, Ash on Ostrava session 10)

**A number for looking at, nothing more. It has no effect on any roll, fight, price or
outcome.** It shows at a glance how dangerous someone is, on one scale for everyone:
**0 = a regular civilian, ~100 = a Poor-wealth cultist**, open-ended upward.

**Power rating = Body + Skill + Weapons + Armour + Kit**

| Part | How it scores |
| --- | --- |
| **Body** | STR + DEX + CON levels, minus 45 (a civilian is about 15 each, so 0) |
| **Skill** | Civilian 0 · cultist 30 · ganger, raider or pirate 40 · Guard or traitor soldier 50 · veteran or officer 60-70 · storm trooper or Scion-trained 80 · player character **10 × level**. Plus **+20** for a specialist role (or the Commander role), **+10** per specialty (a trainee's young focus +5) |
| **Weapons** | Best weapon: scrap blade 20 · scrap gun 35 · common gun or blade 50 · hellgun-class 70 · heavy or special (bolter, plasma, chainsword, power weapon, launcher, heavy belt stubber) 90 · exotic 120. **+15** masterwork, blessed or a true custom build · **+10** per extra weapon (up to +30) · **+5 per fitted attachment** on any carried weapon, one per slot (up to +30; repairs and internals don't count) |
| **Armour** | None 0 · rags or coat 5 · flak 20 · reinforced flak 25 · carapace inplate (or a carapace chest plate) 30 · carapace / plasteel 40 · heavy carapace / heavy plasteel (or a heavy front) 50 · ceramite 55 · ceramite-forged 60 · adamantium plate 70 · heavy adamantium 80 · semi power armour 100 · Space Marine armour 120 (the 11 tiers, day 48; an armour class counts as its tier). **+10** shield · **+20** refractor · **+30** conversion field |
| **Kit** | **+5** per grenade type carried (up to 20) · augmetic eye 5-25 (shooting eye 20, sensor-type optics 15) · lift or jump pack 15 · auspex 10 · stimms or drag-harness medic kit 5 |

**Calibration:** civilian 0 · Poor cultist ~95-100 · Steady cultist (lasgun, flak) ~125 ·
traitor soldier ~155 · traitor elite (hellgun, carapace, grenades) ~240. The campaign sheet keeps
the current ratings for the player character and allies.

### Nemeses: the DM's call (changed by the player, Ash on Ostrava session 10; first set session 9, after Shadow of Mordor)

**No automatic survivor rolls.** After a fight, the DM writes down in the hidden notes **who got away or was
left alive and saw what happened**: where it was, what they saw Tamsin do, and how they feel about it
("two dockers saw him shoot the gardener at the Mart; scared, and angry"). From then on it's the DM's call:
when the story fits, **one of them comes back** (in a fight, a deal, a bar), **recognises Tamsin, and calls
him out**, carrying the grudge, often risen (better gear, followers, a new paymaster) with a mark from how
they survived (a scar, a burn, an augmetic, a fear, a vow). The DM may roll an open d20 when it's genuinely
undecided whether one turns up. **Hidden:** the player learns who they are only when they come back. It
ends when they're killed, captured or turned. Nemeses made under the old rule stay on the list.

### Crew posts (set by the player, session 9)

Support people who stay aboard the ship (or at a base) and keep the Light running. A
**staffed post** gives a standing bonus. A Light-bringer may hold a post while not on
a mission (Dace as smith); otherwise a crew member is hired or recruited for it.

- **Cook:** keeps the Light fed. **Healing rolls while resting aboard get +2**, and the ship's meals count as **Well fed** (house rules, Food).
- **Smith / armourer:** maintains the Light's weapons and armour. **Each fight, the
  first jam, misfire or gear quirk is ignored**; field damage is mended between
  missions at no cost; does the crafting rolls for builds.
- **Ship's surgeon:** a specialist, good at nothing else (no missions, useless in a
  fight). **+4 on all treatment and surgery rolls; anyone recovering aboard heals in
  half the time** (stacks with the cook); removes lodged rounds and shrapnel, does
  what a field patch can't, **fits augmetics** without a station medicae; rolls to
  pull a Down patient through. One surgery at a time. (The field medic stays a combat
  role, like Sallow.)
- **Armsman:** ship security. Guards the cells, the hold and the ship while the
  Light is out; the first line if anyone boards.
- **Vox-officer:** runs the ship's comms from aboard: keeps the Light's channels
  encrypted and re-keyed, watches them for intruders, relays to the team. (The field
  vox/auspex role, like Brenner, stays with the team.)
- **Enginseer:** keeps the ship's engines and systems running and the machine
  spirits content. (Ferro-Ashe holds it unofficially: cast out by the Mechanicus, so
  the work is real but the title isn't.)
- **Navigator:** a warp-eyed mutant of a noble Navigator house who steers the ship
  through the warp: **faster and safer jumps.** Very rare; a ship this size seldom
  rates one.
- **Astropath:** a psyker who sends messages across the stars, so the Light can reach
  its Inquisitor without borrowing a fleet's. **Super rare: only assigned to special
  people, by the Ordo's grant.**
- **Crewman / deckhand:** ship upkeep, loading and hauling. Loot and kit are hauled
  aboard and stowed without the Light carrying it; **the ship is ready to leave in
  half the usual time** after a mission.
- **Chaplain:** morale and faith. **+2 on the Light's saves against fear and the
  warp**; can bless gear with purity seals (codex, Purity seals).
- **Quartermaster:** keeps the container and the stores. **Tallies the haul after
  each mission and suggests what to keep, sell or turn in; keeps tabs on everyone's
  kit and resupplies what was used**. **Back aboard, everything is refilled automatically** (set by the player, day 47): the quartermaster restocks everyone's kit to full from the ship's stores without being asked: ammo, packs, cells, canisters, belts, grenades, stimms and med-kit uses. **Everything he hands out comes off the counted stock aboard, each load on its own line** (standard and every special load separate) (the player, day 47: stub, auto, bolt, shells, belts, grenades, stimms; rechargeable packs just go on the coupling); short lines go on the buy list (campaign inventory, Onboard stores). He also **cleans the guns people hand in** (set by the player, session 10) (Tavi's spent krak grenades come back out of
  stock, or go on the buy list). **Goes to the shops, calls the player with what they
  have, and buys what the player picks**, haggling by their CHA: **d20 + CHA bonus: 9
  or less full price, 10-14 10% off, 15-19 20% off, 20+ 30% off** (and sells loot for
  the same % more). One run per shop restock.
  - **Haggling in person (Ash on Ostrava, day 52).** The same table when the character haggles himself: **d20 + CHA
    bonus** (Persuasion). **Leaning on authority** (a rosette, a threat) rolls **Intimidation** instead and adds one
    band: **25+ gets half price**; a squeeze like that leaves a grudge with the seller and the people around him.
  - **Haggling again: the Will system (the player's design, day 52).** The first haggle roll sets the price at that
    seller. To push past it, the player uses the **Will system** (Part 5, 8, Will): the seller gets a hidden **price
    Will** (50-100%, how firm he is: pride, need, who's watching) and a hidden **breaking point** for the price the
    player is after (**the further below the rolled price, the lower the DM sets it**; a fair price sits near 40-50%,
    half price near 20-25%). The player argues it line by line; **a line that gets in earns a will check** (the DM rolls
    it openly with the character's bonus: Persuasion, Intimidation or Deception by what's said), the usual bands take
    Will off, and **when Will drops below the breaking point the seller takes the player's price.** The same card twice,
    or the same thing said harder, usually doesn't get in. **Walking away ends it** (the price stands at the last one
    offered).

### Shop size by market (set by the player, session 9)

A shop's stock size follows how big and rich its market is, not just the counter:
**small** (5-7 items: a stall, a frontier post, a ship's locker), **medium** (9-12: a
town, a small station, a chapel), **large** (14-18: a city district, a big station's
traders), **huge** (20-25: a fleet anchorage's Munitorum stores, a hive market, a trade
hub like the Mart). Roll with `python3 wh40k_gear/roll.py SELLER SIZE`. A big place has
**several shops**, one per seller type, each rolled separately. **Shops restock every 2
days** (stock holds for two days, then rolls fresh).

### Food at markets (set by the player, Ash on Ostrava day 54)

The list (about 167 foods: fruit, vegetables, vat-grown, grain and bread, meat, poultry and fowl, fish and seafood, dairy and eggs, cheese, nuts and
seeds, herbs and spices, drinks, and prepared goods) is [`wh40k_gear/catalogue/food.md`](wh40k_gear/catalogue/food.md),
made from [`wh40k_gear/food.py`](wh40k_gear/food.py), which rolls everything below.

1. **What a world grows: rolled ONCE, the first time the Light go to a market there:** `python3 wh40k_gear/food.py world
   NAME TYPE CLIMATE [FORCED ...]`. Each food that fits the climate (cold, temperate, warm) rolls a d100 against the world
   type's chance for its rarity: **agri 90 / 60 / 25** (common / uncommon / rare), **feudal 75 / 40 / 10**, **civilised
   60 / 35 / 10**, **frontier 40 / 20 / 5**, **hive 20 / 10 / 2**, **forge 10 / 5 / 0**, **void** (a station or ship)
   **none**. **Vat-grown** food (sump fungus, algae, corpse-starch, soylens) is local on hive, forge and void worlds (a
   civilised world 30%). **Anything play has already shown grows there is FORCED local** (wheat on Gallowmere). The
   result is saved (the campaign's `food-worlds.json`) and never rolled again.
2. **A market's food:** `python3 wh40k_gear/food.py market NAME [SIZE]` (the shop sizes, above). **Local food** is in stock
   on **70 / 40 / 15**, at **list price**; **anything else that turns up is IMPORTED: 12 / 6 / 3, at three times the
   price.** Size scales it (small x0.6, large x1.3, huge x1.6). **Prepared and preserved goods** (Munitorum rations, tins,
   recaf twists, amasec) are shipped everywhere: **60 / 30 / 10** at list price on any world. Restocks with the shops
   (every 2 days).
3. **Effects (★):** a few foods do something, **one-shot**: from when it's eaten, for an hour (or as written). Nothing to
   track after. **Raw food is ingredients:** eaten as it is, a meal at best (Fed); **cooked into a proper hot meal by
   someone who can cook, Well fed** (Part 6, Food).
4. **Selling food:** as any loot (Rulings, Selling loot to a trader); **imported food sells best where it isn't grown.**
5. **Food on people** (the random item's 11-12) and **cult food** (untested): Loot, Food on a body.

### Trade goods (the player, Ash on Ostrava day 60: 'fix trade and goods'; the numbers are the DM's)

They did nothing but sell at half. Now a hold full of them is worth something, if it goes to the right world:

| Goods | Made on: half price there | Wanted on: sells at full price there |
| --- | --- | --- |
| **Amasec** | agri and feudal worlds | hives, forges, stations and any garrison |
| **Recaff** | agri worlds | forges, stations and any garrison |
| **Spire wine** | hives | agri, feudal and civilised worlds |
| **Off-world spice** | frontier and feudal worlds | hives, civilised worlds and stations |
| **Silk bolt** | agri and feudal worlds | hives and civilised worlds |
| **Grox-hide leather** | agri and frontier worlds | hives, forges and any garrison |

- **Anywhere else they sell at half,** like any loot (Rulings, Selling loot to a trader). **A port takes d4 of each kind a visit.**
- **Gemstones** sell at full price on any world. **A noble's signet:** half from a fence, full from the family. **An ancient coin
  hoard:** half from a trader, full from a collector or a tech-priest.
- What the shops have is still the stock roll (`roll.py`); the 'made on' price is for when it turns up where it's made. Haggling
  goes on top. World types as in food.py (agri, feudal, civilised, frontier, hive, forge, station).

### The Void Exchange

A wider, dearer market beside the quartermaster, added at the player's request
(Ash on Ostrava, session 5), like Darktide's Brunt's Armoury. In Ash on Ostrava
it is **Mag Vashti's Void Exchange**, a Free Trader Ottrick buys from wholesale.

- **Range:** almost anything, including rare and odd items.
- **Price:** about double the quartermaster's for the same item. Trade goods
  only (salvage, weapons, relics); no favours.
- **When:** only in real space, never in the warp. Orders go by vox or astropath.
- **Delivery:** days. A courier meets the ship or it waits at the next port.
- **Risk:** the DM rolls on arrival; a delivery can be late, damaged or not
  quite what was ordered.

The quartermaster also takes **favours** as payment: a small favour (an errand,
a watch, a bet, an extra item from a drop) buys one small item.

### Leaving a world: the warp roll (set by the player, Ash on Ostrava day 54)

**Right after the ship takes off from a world** (or, leaving a station or deep space, before the jump), **roll a d20**
(open). The sector sits on the
Maelstrom's edge (the campaign's world file, The sector), so the space lanes aren't safe.

| d20 | What happens |
| --- | --- |
| **1-3** | **Attacked.** **A ship was waiting for them** (the player, day 54): in orbit, or at the port and lifting with them, and it comes after them between the world and the jump point: pirates, raiders out of the storm, a Chaos warband, the hunters someone sent; **who and why are the DM's call, and it has to make sense** (**off the sector's card, or someone the story already named or sent**: The world roll). Roll **the size (d20) and the plan (d10)** from the off-screen major attack tables (Part 6, The world moves off-screen), and roll the force with `roll_enemy.py`. **Run it as a fight:** a boarding action aboard (the usual fight rules), or a run for the jump point under fire (the pilot's rolls; the ship's turret and the Valk's guns as the fight's heavy weapons). |
| **4-5** | **A storm in the lanes.** The passage takes **a d6 of days longer.** **Ferro holds the Geller field: d20 + INT + 2 (his rites) against 13;** a fail and **something gets close** (the DM's call: a scare, a voice, a short fight in the dark). Anyone **Warp-sick** suffers it as written. |
| **6-20** | **A clean passage.** |

**In the warp itself** nothing finds you (orders go by astropath: Gear rules, vox); the danger is getting in and out.

### The sector threat roll (set by the player, Ash on Ostrava day 55)

**Every sector gets a threat card: who's out there, enemies and allies.** Rolled when a game starts in a sector and when the
party enters a new one: `python3 wh40k_gear/roll_sector.py SECTOR`. **The whole roll is hidden (the player, day 55): it saves itself in the DM notes and shows nothing, dice included.** Every world and mission there uses
the card until the story changes it (a force wiped out, a new one arriving).

**First, a d20: what kind of sector it is** (the player, day 55: 'it's just all cultists', 'this is an Imperium controlled sector'; the odds are the DM's). Hidden like the rest. The story can say instead (`kind=NAME`).

| d20 | Kind | The nine rolls |
| --- | --- | --- |
| **1-11** | **Contested** | As in the next table |
| **12-15** | **The Imperium holds it** | 7-9 allies and 0-2 enemies. Allies roll a d100 for who holds it (garrisons, precincts, a naval station, a forge). Most worlds are quiet. **Always 3 open slots, and whatever comes in is an enemy** |
| **16-17** | **The Great Game** | **Every enemy is a cult:** one for each god first, then more. They're at war with each other as much as with you. 2 allies, 4 cults, 3 at 70/30 |
| **18-20** | **One enemy's ground** | Every enemy roll is the same league (its different teams; cultists make it the Great Game; never Necrons, either Eldar, a Genestealer cult or the Votann). 2 allies, 4 enemies, 3 at 70/30 |

**How rare each one is (the player, day 55):** on each enemy roll, a d100: **cultists 37** ('there's a bunch of different ones and they're almost all there'), traitor soldiers 17, pirates 10, raiders 9, traitor elites 7, T'au 6, **orks 3, Eldar 2** ('they're also dying, so they should probably be rare too')**, Dark Eldar 2, Genestealer cults 3 (from the cultists' share: nobody can tell them apart), the Votann 2, Tyranids 1, Necrons 1.** Orks end sectors and Tyranids end worlds: **if one's there, it's a story of its own.** The T'au are a border war, so they turn up more. (A sector with its own lore keeps its own weights.)

**Nine rolls in a contested sector (the player's numbers):**

| Roll | What it is |
| --- | --- |
| **1-3** | **An ally**, guaranteed |
| **4-6** | **An enemy**, guaranteed |
| **7-9** | A d100 each: **1-70 an enemy, 71-100 an ally** |
| **Open slots** | **A d3 more, left undecided (the player, day 55: 'we'll see where the story takes it').** The story fills them, below |

**Free, on top of the nine:** **cultists and commoners** (always there: small local cults, gangs, militias, mobs) and **whoever
the story has already named** (enemies and allies).

- **An enemy roll:** a d100 on the sector's league weights, then a **named team** of that league (bestiary README). Cultists
  roll their **god** first (the sector's god weights), then a cult of that god.
- **Orks also roll how they got here, a d6** (the player, day 55; bestiary orks.md): 1-2 wild orks grown from an old war's spores, and nobody knows; 3-5 an invasion; 6 an ork home. The last two everyone knows about.
- **Necrons roll whether anyone knows, a d6** (the player, day 55; bestiary necrons.md): 1-4 a hidden dynasty, asleep under one of the worlds, and nobody knows; 5-6 a known one, awake. **An ally who's here for a hidden one is looking for it, and won't say why.**
- **The Eldar roll how they got here, a d6** (day 55; bestiary eldar.md): 1-4 a webway gate, and nobody knows; 5 corsairs, traders know; 6 a craftworld passing through, the Navy knows. The DM picks why they came. They never hold a sector.
- **The Leagues of Votann roll what they're doing here, a d6** (day 55; bestiary votann.md): 1-2 a claim (a dig on rock nobody was using), 3-4 hired by somebody on the card, 5 a grudge against one ship, house or person, 6 an Oathband, an army, over something under a world. **They aren't an enemy yet: they talk first.** They never hold a sector.
- **A Genestealer cult rolls how far it's got, a d6** (day 55; bestiary genestealers.md): 1-2 a young nest, 3-5 grown (a mine, a parish, half a garrison), and nobody knows about either; 6 the rising, everyone knows, and the Tyranids are on their way. They never hold a sector.
- **The Dark Eldar roll how they got here, a d6** (day 55; bestiary drukhari.md): 1-4 small raids at night through a gate nobody's found, and nobody knows, people just go missing; 5-6 raiding in the open, everyone knows. They never hold a sector.
- **The first ally is always the Militarum** (the player, day 55: 'basically everywhere'), a d6: 1-3 a regiment's garrison, 4-5 a fortress or firebase, 6 a Tempestus Scions company. It can turn up on any world.
- **An ally roll:** **roll again for which enemy they're here for** (an even roll across the leagues in play), then a d6:

| Here for | d6 |
| --- | --- |
| **Cultists** | 1-3 an Ordo Hereticus cell (an Inquisitor's team) · 4-5 a Sisters of Battle mission · 6 an Ecclesiarchy war-crusade |
| **Traitors, traitor elites** | 1-3 a Militarum regiment's garrison · 4-5 a Militarum fortress or firebase · 6 a Tempestus Scions company |
| **Pirates, raiders** | 1-4 a Navy patrol squadron · 5 a naval station · 6 a Rogue Trader |
| **Orks** | 1-5 a Militarum front line · 6 a Space Marine strike force (rare, big) |
| **The T'au** | 1-4 a Militarum regiment holding the border · 5-6 an Ordo Xenos team or a Deathwatch kill-team |
| **Necrons** | 1-2 a Mechanicus explorator fleet (it wants what they have) · 3-6 an Ordo Xenos team or a Deathwatch kill-team |
| **The Votann** | 1-3 a Rogue Trader who does business with them · 4-5 a Mechanicus explorator team that wants what they've got · 6 a Militarum garrison on the same rock |
| **A Genestealer cult** | 1-3 an Ordo Xenos team or a Deathwatch kill-team, watching somebody · 4-5 an Arbites precinct that's noticed something · 6 a PDF garrison (and some of it is theirs) |
| **The Dark Eldar** | 1-3 a Militarum garrison that's already lost a town · 4-5 a Navy patrol hunting the raiders · 6 an Ordo Xenos team or a Deathwatch kill-team |
| **The Eldar** | 1-4 an Ordo Xenos team or a Deathwatch kill-team · 5 a Militarum regiment holding the border · 6 a Rogue Trader (who trades with them, and won't say so) |
| **Tyranids** | 1-3 a Militarum army, dug in and losing · 4-5 an Ordo Xenos team or a Deathwatch kill-team · 6 a Space Marine strike force (rare, big) |
| **Commoners** | 1-3 a PDF garrison · 4-6 an Arbites precinct |

- **Already on the card: roll again.**
- **Space Marines are rare, and they answer things (the player, day 55: 'if there's an ork invasion or a Tyranid invasion, the Space Marines would come out').** With orks (not wild ones nobody knows about), Tyranids or woken Necrons on the card and no Marines yet: the mission-closing d6 brings something on a **5-6** instead of a 6, and what comes is **a Space Marine strike force on a d6 of 4-6.** They don't use up an open slot, and they come even if there's none left. The story can call them: `arrive=marines`. (The dice are the DM's.)
- **A double (the player, day 55: 'a fat double orc invasion comes out of nowhere'):** when an enemy comes in, a hidden d6: a **6** (**4-6 where the Imperium holds the sector**) and **two forces of it arrive at once.** The story can call it: `arrive=ork double`. Never Necrons, either Eldar, a Genestealer cult or the Votann.
- **Open slots: how a sector changes.** Orks come in, Space Marines arrive, something happens. **The story fills a slot** when it gives a reason: `roll_sector.py SECTOR arrive=ork` (or any league, or `arrive=ally`). **If the story hasn't, a hidden d6 each time a mission closes: on a 6 something arrives,** and the dice say who
  (`roll_sector.py SECTOR arrive`, the same 70/30). (The d6 is the DM's.) From then on it's on the card and worlds can roll it. **The player learns it the way anyone would:** vox traffic, refugees, a ship that doesn't answer. No slots left: the sector is full till something in it is wiped out.
- **A new sector:** add it to `wh40k_gear/sectors.json` first, from its lore (league and god weights add up to 100; which cults are
  common; who the story named), then roll it. No lore yet: `default`.

**The card is hidden** (the DM notes). The player learns it in play; what the character already knows goes in the campaign's
world file.

**Using it:** when a world's or a mission's enemy isn't set by the story, it comes off the card (the world roll, next). **When a group's 2d20 comes up a
special team, it's one from the card** (`team=NAME`), if the card has one for that league. Allies on the card can be found,
asked for help, or turn up; they have their own orders.

### The world roll (set by the player, Ash on Ostrava day 55)

**Sector first, then world. The sector roll sets the list, and a world only rolls from that list. A race the sector didn't roll isn't on any world in it.**
`python3 wh40k_gear/roll_world.py "WORLD" [card=FILE]` reads the saved card and saves the world's roll under it, **hidden too.** (How many, and the odds, are the DM's.)

| Roll | What it is |
| --- | --- |
| **Main enemy** | One of the card's enemies, the story's named ones included. **Not an even roll (the player, day 55):** most leagues have 4 tickets, traitor elites, the T'au, Genestealer cults and the Votann 3, orks, Tyranids and both kinds of Eldar 2, Necrons 1 |
| **A second enemy** | A d6: 5-6, one more off the card |
| **An ally** | A d6: 4-6, one of the card's allies who is here for someone on this world |

- **Cultists and commoners are on every world,** as they're on every card.
- **A hidden Necron tomb is never the only enemy there.** Nobody knows about it, so the second enemy, the trouble everyone can see, is certain. And it's under **one** world: once a world has it, no other world rolls it. **Eldar, Dark Eldar or a Genestealer cult nobody has seen** work the same way (a cult and an ally on one world: a d6, and on a 6 somebody high up in the ally is theirs), but they can turn up on more than one world.
- **Where the Imperium holds the sector,** a d6 first: 1-4 and it's a quiet world, only the local cults and gangs. An ally is there on 2-6. **In the Great Game** a second cult is there on 3-6, and the two are already fighting when you arrive.
- **When:** the first time a world matters and the story hasn't already settled who's on it. **The story beats the dice,** and a world keeps its roll.
- **A mission there** takes its enemy from the world's roll; a second mission can use the second enemy.
- **The same block holds everywhere else a die brings an enemy:** a major attack, and a ship waiting when the party leaves. They come **off the sector's card,** or they're someone the story has already named or sent.
- **How something new gets in:** through one of the sector's open slots. **The card changes first,** and then worlds can roll it.

### The mission terminal

Set by the player for Ash on Ostrava, Season Two; usable in any 40k campaign. Like
Darktide's mission board. At the hub (or aboard the player's ship), the player
describes the next mission as if briefing the squad: target, objective, what they
expect to find. The DM answers out of character with:

- **Difficulty:** Easy, Standard, Hard, Brutal or Nightmare, judged honestly from
  the target and the squad's strength. Missions are not meant to be easy.
- **Tweaks:** anything the DM would change or add to make it fit the setting
  (a complication, a modifier, a rumour of what's really there).
- **Reward guide:** the kind of loot and salvage the mission can yield.

**Target lists (set by the player, Ash on Ostrava session 8).** The patron may load
a short list of targets (confirmed or rumoured, rolled openly) as a starter. The
player may pick one, change it, or make up their own mission instead; the DM
judges any of them the same way.

Then the mission is played. Harder missions mean tougher enemies and better loot,
never a moved DC (Part 7).

### Gear rules (apply to every weapon)

These rules apply across many items. Each item's own rules are in the gear
catalogue: read its table of contents,
[`wh40k_gear/catalogue/README.md`](wh40k_gear/catalogue/README.md), and open only
the entry that comes up in play.

#### Hot-shot conversion

**Hot-shot conversion** (set session 8; **changed by the player, day 47, audit C14**). Any las weapon that isn't
already hot-shot can take a hot-shot conversion kit: **it becomes a hellgun-type gun.** It **hits for 10 more HP**
(a lasgun hits like a hellgun) and **takes only hot-shot packs, used at the normal rate** (30 shots; 40 extended):
the smaller pack is the cost, so there's **no double drain and no extra heat** (dropped day 47). A smith fits it or
takes it out in an hour (catalogue las.md, Hot-shot conversion kit). **A converted gun is a hellgun for every part after
that** (the player, day 60): it takes a hellgun's parts, no las pack fits it, and a Hell gun never rolls the conversion.

**What a las gun eats (the player, Ash on Ostrava day 60):** as it comes, **las packs**; converted, **hot-shot packs**; with a
**cell cradle** (a part any las or hell gun can have but a machine gun, a bullpup or a corded one), **las cells** (36 charges); with both, **hell cells**
(24). A Hell gun takes hot-shot packs, or hell cells with a cradle. **Reloading a cradle and keeping the old cell is only the short move**
(a bullpup's still the main thing); fast reloads are as normal (Pack sizes, Two kinds of reload).

#### Drop-prone guns

**Drop-prone guns (set by the player, session 8).** A gun with no safety, a hair or
light trigger, or a cocked hammer is **drop-prone** (the Kasr Sprinter; the DM says
which others are, case by case). When one is dropped, or its bearer falls, is
knocked down or crash-lands with it, roll a d20:

| d20 | The gun |
| --- | --- |
| 1-8 | **fires** (roll again below) |
| 9-16 | is **damaged**: out of the fight until repaired |
| 17-20 | is fine |

If it fires, roll a d20 for where the shot goes: **1-8 a friendly**, **9-15 a wall or
the floor**, **16-20 an enemy**. Guns built never to fire by accident (the Nocturne
Ember) are exempt.

#### Going Down drops your weapons

**Going Down drops your weapons.** When anyone (the Light or an enemy) goes
**Down**, whatever is in their hands falls. A long gun **on a sling** stays on them
and doesn't count as dropped (a sling is carry gear: Carry, below). A gun with no sling, or a pistol in hand, hits the
deck: it can be grabbed or kicked away, and a drop-prone one rolls on the table
above. Holstered and sheathed weapons stay put.

#### Plasma heat

**Plasma heat.** Plasma weapons build heat: **standard plasma, 1 heat per 2 shots
fired in a fight.** At **3 heat** the weapon must vent for one beat. Firing
anyway at 3 heat: d20, on 1-5 it **overheats** (the bearer is burned and loses 10 HP, and
the weapon is out of the fight). Heat clears after venting or when the fight
ends.

**Cell fills and misfires (settled with the player, day 48; audit Q15).** A cell refilled properly on a reclamator is
**slow-filled: 2 days** (two cells at once); it **misfires on a natural 1** on the shot (1 in 20). **A rushed cell: 1 day
instead of 2, and it misfires on a natural 1 or 2** (1 in 10). **A misfire: the shot is wasted and the gun gains 1
heat.** A cell stays what it was filled as until it is refilled.

#### Ammo crates

**Ammo crates.** Whenever ammunition turns up, in a shop roll or as
loot, roll a d20: **on 15+, or when the story makes it plain (an armoury, a supply
dump), it's an ammo crate: four times the amount.** In shops a crate costs 3.5x
the single price.

#### Shields

**Shields.** A shield takes one hand: only a pistol or a one-handed melee weapon
in the other. **In melee** its bonus goes on the defender's roll, block or parry
(a raw 17+ still can't be blocked). **Against shots** it is cover the bearer
carries, from the front only; shots from the side or behind ignore it. Going Down
drops it, like anything in hand. Each shield's numbers are in the catalogue (kit).

#### Gear abilities

**Gear abilities (set by the player, Ash on Ostrava day 47): moved to their own list, [`wh40k_gear/catalogue/abilities.md`](wh40k_gear/catalogue/abilities.md).** Abilities come from what someone carries, not their role. Every ability is written once there with the items that have it; every item with an ability has an **Abilities:** line in its catalogue entry pointing back. **One ability per beat, per person; each has a 3-beat cooldown** (day 47).

#### Airborne (jump packs and lift packs)

**Airborne (jump packs and lift packs; set by the player, session 9).** While someone
is in the air on a pack: **their own shots take -2** (traitor elites: -1); **shots at
them take -3**; their enemies may leave cover to get a shot at them; and anyone who
shoots at an airborne jumper this beat is **open to surprise** from the ground (+2 on
attacks against them, and they can't react to it). Each pack's lift, charge and quirks
are in the catalogue (kit). The **Jumper** role is in the bestiary (roles).

#### Swapping, recoil and attachment slots

**Swapping, recoil and attachment slots (set by the player, Ash on Ostrava session 10).**
**Swapping:** a shot at a *different* target than your last shot in the same string takes
**-1**. **Recoil:** every gun has a rating; each shot in a string **after the first** takes
**-recoil** (**raised world-wide by the player, Ash on Ostrava day 48:** 'we have so many things that help with
recoil and people hit a lot of shots'): **1** las weapons (lasguns, hellguns, laspistols, hellpistols) and the other
guns that used to have none (plasma, needle); **2** stub and auto pistols; **3** autoguns on burst, SMGs and machine
pistols, shotguns, revolvers, hand cannons, heavy belt stubbers braced; **4** bolt weapons, heavy belt stubbers on the
move, anti-materiel rifles. **Every catalogue entry that states its own recoil reads 2 higher** (its 'recoil 0' from a
heavy frame or a mount is 2, 'recoil 1' is 3, 'recoil 2' is 4); **an entry that says 'no recoil' reads 1.** **The day-56 guns are the exception: their entries already give the real number** (catalogue stub.md, the second batch and the player's game guns), **and so does every entry that reads 'Shots N, recoil N' after its Look** (the day-60 way of writing one). Bows,
melta (one shot a beat) and flamers have none. Recoil reducers (compensators, weighted grips, bipods, mounts, Slam
strings) still take off what they say.
**Gun stats (set by the player, Ash on Ostrava day 60: 'guns are kinda... displaced? Some have buffs for this or that while
others do not').** **Every gun has the same eight numbers, for the bare gun with nothing on it;** its permanent parts, then its
open slots, come under them. The whole list: `wh40k_gear/catalogue/guns.md`; one gun: `python3 -B wh40k_gear/gunstats.py NAME`;
the enemy roller prints them. **They win over an older entry's own words** about range, Handling or the gun's own aim bonus.
- **AP and damage** are the **base round's** (house rule 4, HP; Part 8, Armour), and a gun can add or take away with a reason.
  Special loads change them from there.
- **Accuracy** is **HP on every hit** (or off it), -2 to +3, not a bonus to hit: an accurate shot is a deadly one. **A rifle
  that fires one shot every beat has far more, +6 to +10** (the player, day 60: 'I would just buff the accuracy'): enough that
  two hits put an ordinary man Down. Not the ones that fire every other beat (their damage is in the round), and not scrap. It goes on
  the damage roll, once a hit (a burst that rolls its damage twice still gets it once), before armour halves it. **A shot
  the armour shrugs or ignores gets nothing, and no hit drops under 1.** Blasts, gouts and flat 5 HP hits don't use it.
  A gun's own '+1 on aimed shots' became this; scopes, lasers, barrels and the shooter keep their bonuses to hit.
- **Range** is how far it shoots true. **Past it, -2 to hit; and another -2 at every half of the gun's range after that:** a
  100 m gun is -2 at 101 m and -4 at 150; a 30 m pistol -2 at 31, -4 at 45, -6 at 60. On top of the distance's own number
  (Shots and hits). **'Nothing past X m'** or 'no further' is a hard stop. Usual: holdout 10-20, pistol 30, laspistol 40,
  shotgun 20, SMG 50, carbine 60-80, autogun and lasgun 100, battle rifle 120, marksman 200, sniper 300, anti-materiel 400.
  **A part's 'range doubled', 'halved' or 'half as far again'** changes the number, and where the -2s fall with it. An ork's own
  -2 past ~20 m is the ork's, and comes on top.
- **Handling, recoil, shots, magazine:** as above and below. **An alien gun with no line in guns.md** keeps the distance in its
  own entry, with accuracy 0 and Handling 0.
**Handling (set by the player, Ash on Ostrava day 48; replaces the old '+X / -X on swapping' on guns and parts).** A
gun's **Handling** is the sum of every '+X or -X on swapping' in its own entry and its parts' entries ('swapping costs
nothing' or 'no swap penalty' counts **+1**). Parts add up: **no cap**. **Plus Handling** (lighter, quicker): **+Handling
on a swap shot, +Handling on the first shot of every string, and +1 m on the short move and on run and gun per point** (not the sprint; only the gun in hand counts); **at +4 or more a
two-handed gun can be fired one-handed, at -2 on every shot.** **Minus Handling** (heavier): **only on swap shots**; no
first-shot or move penalty. The swap's own -1 still applies. **Aim aids aren't Handling** and keep their own swap rule (a
laser sight's +1 after a swap, the CQC scope's +1 on the first shot after a swap, sweep emitters, walking plates).
**Melee Handling (the player, day 48):** **light weapons +2, medium 0, heavy -2**, plus their parts (catalogue kit.md,
Melee Handling and handling parts). **Plus:** + on the first swing of each chain and on a target switch mid-chain, +1 m a
point on the short move, run and gun and the distance between swings; at +4 or more a two-handed weapon swings one-handed
at -2 every swing. **Minus:** target switches only. With a gun and a blade both out, the one used that beat counts.
Handling parts often cost recoil or aim (the tube stock and skeleton handguard +1 recoil; the light rifle stock -1
aimed): that's their price. **Slots:** a gun takes **one
attachment per slot**. The full slot list (guns and melee) is on the attachment sheet: `wh40k_gear/catalogue/attachments.md`, The rollable list, Slots.
No hard cap on bonuses; nearly every attachment carries a real downside; the few that don't are priced for it. **A gun's optic and a HUD
eye's aim bonus stack** (changed by the player, Ash on Ostrava day 34: otherwise the optic is just decor). Attachments are in the
catalogue (the attachment sheet, `attachments.md`; full entries in kit.md and each weapon file).

#### Power cells

**Power cells (set by the player, Ash on Ostrava day 44).** Every power weapon (power swords, axes, mauls,
knives, falchions, fists and claws, thunder hammers, the relic blade, the power odachi) runs its field off a
cell: **30 swings in power mode per cell.** A swing with the field off doesn't use the cell (a charged relic
blade's swings count). **A spent cell:** the weapon fights as its plain blade (a fist or hammer as a heavy
club) until a fresh cell goes in (a beat) or it's recharged at a coupling (about an hour). Count power-mode
swings like ammunition, in the field only (training swings aboard aren't counted). **Spare cells: 1 TV** (the shop's
'Power cell, weapon'; not the 0.5 TV station cell, which is salvage). **A spent cell recharges free on the ship's
charging station, about an hour, like las packs** (settled by the player, day 48; audit Q25).

#### Gun condition and jams

**Gun condition and jams (set by the player, session 9).** Every gun is **Clean**,
**Dirty** or **Neglected**. **Clean** (cleaned after its last fight, or within ~3 days):
never jams; a natural 1 is just a miss. **Dirty** (**about 30 shots since its last cleaning**,
changed by the player, session 10; or ~3 days of use): **a natural 1 jams it**; clearing takes a beat.
**Neglected** (a week or more uncleaned, or exposed to mud, grit, vacuum or a gale):
**jams on 1-3; a natural 1 seizes it**, out of the fight until a smith fixes it. **Las
guns count one level cleaner.** Never-jam guns (the 'Ironside Frontier') ignore all this,
and the smith crew post ignores the first jam each fight. **Cleaning:** ~30 minutes a
gun (DEX training, +0.1 an hour). **Enemies:** cultists and raiders roll **Dirty or
Neglected** (even chance); pirates and orks **Dirty**; traitors and traitor elites **Clean**; commoners **Clean** (they barely fire them); **a veteran's guns are always Clean** (bestiary roles, Veteran).
The roller prints it. The Light's gun condition is tracked on the campaign sheet (one line under the Full kit:
only the exceptions are written). **Aboard ship the Light's guns are cleaned routinely, mostly by the
quartermaster: people hand their guns in to him and he cleans them.**

#### Pack sizes

**Bolters need STR (set by the player, Ash on Ostrava day 48):** bolt pistols 20, the bolt-pipe 25, boltguns and the bolt-shotgun 30, the storm bolter 30 (40 one-handed), the Guard heavy bolter 50 from the hip (none braced); under it, **-2 on every shot and +1 recoil** (catalogue bolt.md).

**Pack sizes (set by the player, Ash on Ostrava session 10):** a **hot-shot pack** (hellguns, hellpistols, hot-shot conversions) holds **30 shots**; a **regular las pack** (lasguns, lascarbines, laspistols) holds **45**. Special packs keep their own numbers (catalogue). **Count every round (the player, day 54: 'you mean it has 30 rounds? I hate when that happens'):** a magazine, pack, tube or belt holds its listed number, and **every shot takes one** (a burst takes what its entry says); track the exact count on the Full kit row. Old catalogue lines that say 'lasts about N strings' are only a hint: the round count wins. **Two kinds of reload (the player's design, day 54):** **Tactical reload = the beat's MAIN THING** (he keeps his short move): the old magazine or pack goes into a pocket **with its rounds kept**. **Fast reload = the SHORT MOVE only** (he keeps his main thing: he can still fire a string that beat, but doesn't move): the old magazine or pack **drops to the ground**, rounds and all. **When it's picked up after the fight, a d6 for the dropped one, by the ground (the player, day 54): 1 = it went further than anyone expected: a Perception roll to find it (the DM's hidden number by the place); it's only truly GONE where the place could swallow it (through a grating, over a drop, into a fire, out into the void); 2 = DAMAGED (bent feed lips, a cracked cell): faulty, jams on a natural 1-3 until it's fixed by OLLIN, DACE or FERRO, whoever fits the magazine (Ollin plain stub magazines and shell tubes, Dace bent metal and drums, Ferro las packs and cells); 3-6 = fine. Hard ground (rockcrete, a steel deck, grating) -1; soft ground (mud, grass, sand, sacks) +1. Dropped into water: DAMAGED (fished out wet), if it can be reached.** DEX mastery's *Fast hands* now makes a **tactical** reload cost only the short move (the pocketed reload, at a fast reload's speed). **Swapping a pack or a magazine mid-fight is the beat's main thing** (settled by the player, day 48: no shooting the same beat without Action Surge; a top-up from an unused string and Run and reload stay as written in A beat).

**Magazines (set by the player, Ash on Ostrava day 48).** Magazine-fed guns (stub pistols, autopistols, autoguns,
SMGs and machine pistols, box-fed shotguns, box-fed heavy belt stubbers and LMGs) use **magazines, which are items.** Not las
packs (they recharge), not belts, and not guns loaded round by round (revolvers, tube-fed shotguns, lever-actions:
they top up as A beat says).
- **Every gun comes with one magazine.** Spare magazines are bought or looted, and carried on the Full kit table.
- **Plain guns' own magazines (the DM's, day 56; they had no number written; an entry with its own number keeps it):** stub revolver 6; stub automatic 10; autopistol 20; holdout pistol 5; silenced stub pistol 10; sawn-off 2; pump shotgun 6; semi-auto shotgun 8; drum shotgun 20; autogun 30; sniper autorifle 10; bolt pistol 8; boltgun 15; plasma pistol or gun 8 a cell; **a heavy belt stubber belt 50** (every kind but those with their own box); multi-laser 12 a pack; Astartes bolt guns 20 (the auto bolt rifle 30, the heavy bolter 60); scrap autoguns 30, with a drum 40; chain-fed autopistol 40; a break-action, a bow, a crossbow, a single launcher or a one-shot scrap gun 1; drum launchers 6; plain flamers 6 bursts.
- **A reload in a fight needs a loaded spare magazine** (the swap is the beat's main thing, as above). **Orks never reload** (the player, day 55: the Waaagh!; catalogue ork.md).
- **Refilling an empty magazine from loose rounds takes the whole beat** (no shot, no move), in a fight or out of it;
  between fights, the Light refill theirs as a matter of course.
- **Prices (empty; the player's, day 48; 11-19 filled by the DM):**

  | Rounds | Price |
  | --- | --- |
  | 1-10 | 0.1 TV |
  | 11-19 | 0.2 TV |
  | 20-40 | 0.3 TV |
  | 41-100 | 0.5 TV |
  | 100+ | 1 TV |

#### Carry

**Carry (designed by the player, Ash on Ostrava day 52).** What someone carries is what fits on them. Every item has a
**size**, everyone has a **base carry**, and **carry gear** adds room; **everything must fit, and what doesn't is
dropped.** The rollers do it for anyone new (`roll_enemy.py`, `roll_ally.py`; the same rules in code:
[`wh40k_gear/carry.py`](wh40k_gear/carry.py), and the two must match). **The Light's own kits aren't refitted to it yet**
(the player, day 52: hold that).

**Sizes:**
- **Primary:** any long gun (rifles, carbines, shotguns, SMG-length guns) and **heavy melee**. **Heavy guns take 2 primary slots.**
- **Sidearm:** pistols, and **light or medium melee** (the weights: Swapping, recoil and attachment slots, Melee Handling).
- **Mini:** a magazine, cell or pack, a grenade, a stimm, a small tool.
- **Big non-weapon kit** (a medkit, an auspex, a demo charge) takes **1 sidearm slot**. **Really bulky kit** (a vox-caster)
  takes **1 primary slot**.

**Base carry, always, with clothes on:** **1 primary in hand + 2 minis in pockets.**

**Carry gear:**

| Gear | Holds |
| --- | --- |
| Belt | 1 sidearm + 2 minis |
| Pouch | 2 minis |
| **Fanny pouch** (day 56) | 2 minis, **or** 1 sidearm-size thing; front or back, so **two at most** |
| **Arm pouch** (day 56) | 1 mini, tied round the bicep; one an arm |
| **Forearm band** (day 56) | 1 mini, a mag or a pack usually; one an arm, not under a shield or a wrist gun |
| **Calf wrap** (day 56) | 1 mini, **or** a light blade or a holdout pistol; one a leg |
| **Helmet band** (day 56) | 1 mini, small and flat (a dressing, a card, a few rounds); one, and only on a helmet |
| **Thigh belt** (day 56) | 4 minis: a strap round the thigh with four small pouches; one a leg (**a thigh takes a thigh belt or a holster, not both;** a hip holster still fits) |
| **Sling pouch** (day 56) | 4 minis, worn across the chest; one |
| **Dump pouch** (day 56) | 6 empty mags, or 4 minis grabbed in a hurry; one. **The empty goes in as part of the reload.** Without one it's on the floor where he reloaded, to pick up after |
| Rig | 1 sidearm + 4 minis |
| **Armour rig** (day 56) | 1 sidearm + 8 minis, buckled over armour (flak or heavier; with none it's an ordinary rig); it takes the rig's place |
| Holster (hip or thigh) | 1 sidearm |
| Sling | 1 primary |
| Primary holster | 1 primary |
| Backpack | 1 primary + 10 minis |
| Big backpack | 2 primaries + 15 minis |
| Shoulder rig | 1 sidearm + 2 minis |
| Blade frog / sheath | 1 light or medium blade |
| Back scabbard | 1 blade of any size (a heavy blade there counts as its primary) |
| **Tear-off med pouch** (day 60; uncommon) | 4 minis, medicine only: comes off in one pull; the short move tosses it ~10 m to a friend |
| **Lining pocket** (day 60; common) | 1 mini, inside a coat or behind the chest plate, +5 to keep it hidden; one |
| **Pin strap** (day 60; rare) | 2 grenades with the pins wired to it: once a fight one's thrown with the short move; knocked flat, a d6, 1 one comes loose, live; one |
| **Slate cuff** (day 60; uncommon) | a slate, a hand scanner or an auspex on the forearm: hands free, and reading it's the short move for anybody; one |
| **Sealed pouch** (day 60; uncommon) | 2 minis, airtight: no plague, gas, water or vacuum in or out |
| **Small-of-back holster** (day 60; uncommon) | 1 pistol, +3 to keep it hidden under a coat or a pack, -1 on the first shot out of it; one |
| **Stimm cuff** (day 60; rare) | 2 injectors on the wrist: one goes in for free, once a beat, stunned or held too; one |
| **Heater pouch** (day 60; common) | 1 ration, and it comes out hot: a proper hot meal (Well fed); a 10-Throne heat tablet each time |
| **Trigger scabbard** (day 60; rare) | 1 one-handed sword; the first swing out of it +2 and +5 HP (catalogue kit.md) |
| **Charging scabbard** (day 60; rare) | 1 power sword or power knife; it fills the cell (catalogue kit.md) |
| Bandolier | 6 minis |
| Grenade harness | 4 minis, grenades only |
| Shell belt | loose rounds: 30 shells = 1 mini's worth |
| Satchel | 6 minis |
| Heavy harness | 1 heavy weapon (both primary slots) + 4 minis for its feed |
| Shield strap | 1 shield on the arm, or slung across the back (blocks a backpack while it's on the back) |

**Loaded up (day 56, the DM's limit): more than 6 pieces of carry gear on one person rattles: -2 on Stealth.** The one-mini pieces (arm pouch, forearm band, calf wrap, helmet band, lining pocket) don't count.

**The body, part by part (the player, Ash on Ostrava day 56: 'anywhere I can really put mags').**

| Where | What goes there |
| --- | --- |
| **Head** | a helmet band |
| **Upper arms** | an arm pouch each |
| **Forearms** | a forearm band each (or a slate cuff, a stimm cuff, a shield, or a wrist gun) |
| **Chest** | a rig or an armour rig · a shoulder rig · a sling pouch · a bandolier or a grenade harness · a pin strap · a lining pocket behind the plate |
| **Back** | one pack · or a primary holster or back scabbard (one pack and one of these fit together) · a sling |
| **Waist** | a belt and its pouches · fanny pouches front and back · a dump pouch · hip holsters · a shell belt · a blade frog (or a trigger or charging scabbard) · a small-of-back holster |
| **Thighs** | a thigh belt or a holster each |
| **Calves** | a calf wrap each |


**Slings moved here from the attachments** (day 52): a sling is carry gear, not a gun part. **Sallow's quick-release
sling** is her carry sling now and keeps its perk: **dropping the carbine to her chest or bringing it up costs nothing**
(the campaign sheet; catalogue attachments.md, Sallow's carbine). **The back gun-scabbard / heavy sling mount is folded
in:** it's the **primary holster**, or the **heavy harness** for heavies (catalogue kit.md, Primary holster and heavy
harness).

**Rolling carry gear for someone new** (an enemy, an NPC, a recruit):
- **How many pieces:** **d4, -1 if poor, +1 if rich** (Rich or Wealthy). **Zero means base carry only.**
- **Which:** each piece is **a d20 on the carry table** below.
- **Automatic pieces, not rolled:** the **heavy harness** for anyone with a heavy gun, and the **shield strap** for
  anyone with a shield. Carry gear their kit already names (a sling, a bandolier, a bag of grenades as a satchel, a chest
  rig) comes with the kit, on top.

| d20 | Carry gear |
| --- | --- |
| 1-2 | Belt |
| 3-4 | Pouch: a d6 for its kind (day 56): 1-2 pouch (**a 1 on anybody who isn't poor is a d8, day 60:** 1 tear-off med pouch, 2 lining pocket, 3 pin strap, 4 slate cuff, 5 sealed pouch, 6 small-of-back holster, 7 stimm cuff, 8 heater pouch), 3 fanny pouch, 4 a small one (a d4: arm pouch, forearm band, calf wrap, helmet band), 5 thigh belt, 6 sling pouch |
| 5-6 | Holster (hip or thigh) |
| 7-8 | Sling |
| 9 | Rig |
| 10 | Armour rig (no armour on him: a rig) |
| 11 | Shoulder rig |
| 12 | Bandolier |
| 13 | Satchel |
| 14 | Blade frog / sheath (with a sword or a power blade in his kit, and not poor: a d6, 6 a trigger scabbard, or a charging one if it's a power blade; day 60) |
| 15 | Shell belt |
| 16 | Grenade harness |
| 17 | Primary holster |
| 18 | Back scabbard |
| 19 | Backpack |
| 20 | Big backpack |

The common ones (belt, pouch, holster, sling) take two faces each; the rest one face each,
roughly smallest to biggest, so a 20 is the big backpack.

**Ammo:** each gun gets **d4 spare mags, cells or packs**, each one a mini (for a heavy, its belts, boxes or rounds; a
flamer or melta, canisters; a launcher, grenades). **Shotgun shells count 30 to a mini** (a shotgun's d4 is that many
minis of shells). A heavy gun's spares are its feed and ride its harness first. Bows roll none (their arrows are in the kit).

**Random item** (the player, Ash on Ostrava day 52; **a d12 from day 54: 11-12 are food**): **one d12 a person, after the ammo. The die gives the type only:**
the DM picks the actual item to fit the person (usually logical, sometimes odd on purpose). The examples below are
examples only; the roller never draws from a list.

| d12 | Type | For example |
| --- | --- | --- |
| 1 | Junk | a broken lighter, a cracked lens, string, a bent spoon |
| 2 | Keepsake | a picture, a child's drawing, a lucky stone, a lock of hair |
| 3 | Spare mags (extra for his gun) | |
| 4 | Loose rounds (sometimes for a gun he doesn't carry) | |
| 5 | Extra money (the amount fits his wealth) | Thrones, scrip, a debt marker |
| 6 | Valuable | a watch, jewellery, a nugget in a jar, a fine knife |
| 7 | Heirloom (something old with a name or a story on it) | |
| 8 | Consumable | a flask, a stimm, a ration, a tin of something good |
| 9 | Trinket or tool | cards, dice, a pocket tool, a whistle |
| 10 | Story info | a letter, an order, a map, a name |
| 11 | **Food: one portion** (day 54) | a ration bar, a heel of bread, a tin, dried meat or fish; **a cultist's is untested** (Loot, Food on a body) |
| 12 | **Food: two portions** (day 54) | two meals in one pocket; **a cultist's is untested** |

**In the bag (the player, Ash on Ostrava day 56): someone who ROLLED a bag has bonus loot in it, more d12s on the same table: satchel +1,
backpack +2, big backpack +3.** The roller prints ++ IN THE BAG. A bag his kit fills (a bag of 4 frags) gives none. Blow the man up and the
bag's things go with him (the DM's call by what hit him).

**Orks, T'au and Kroot have their own d12** (the player, day 55), the same shape and the same rule, types only: bestiary orks.md and tau.md, Pockets.

- **It's carried:** it takes **1 mini, or none if it's tiny** like a picture (DM's call), and it goes through the fit
  like everything else.
- **Story info only comes from threads already in play.** It never adds a new twist: **the mission's twist budget still
  rules** (Enemy numbers and tactics, 5).

**Fitting:** **everything must fit in base carry plus carry gear. Overflow is dropped, and the roller says what.** How it
fits (the DM's defaults, day 52; the player may change them):
- **In hand: any one weapon** (usually the main weapon; when a primary rides a sling or holster, the hand can take a sidearm or blade instead). A heavy outside its harness needs two
  primary places (a big backpack, or in hand and one more).
- **A bigger place takes one smaller thing** on a belt, rig, shoulder rig or pack (a grenade where a sidearm would go, a
  medkit in a backpack's primary place). **A holster takes only a sidearm weapon; a sling or primary holster only a
  primary** (a gun, a heavy blade, bulky kit like a vox-caster); the frog, scabbard, harnesses, strap and shell belt only
  what their row says.
- **One to a body:** a second belt, rig (either kind), shoulder rig or sling pouch, or a second pack (backpack or big backpack), is rolled again; **two at most:** fanny
  pouches, arm pouches, forearm bands, thigh belts, calf wraps; one helmet band. Pouches, holsters, slings, bandoliers and the rest can double up.
- **What goes in first:** weapons (biggest first), then the rest of the gear, then the ammo, then the random item (the
  roll order); what's left over is dropped. **A two-man team's loader carries the feed the gunner's harness can't** (that's
  what he's there for).
- **Worn things take no carry:** armour, cloaks, jump packs and grav-chutes, charms and amulets, wrist guns, a
  bomb-runner's strapped-on charges.

**Roll order for a new person** (the player, day 52): **weapons (Icon check on the main weapon) and gear → carry → ammo →
random item → fit → traits** (house rule 9). **Finishes print with the weapon.** The rollers print it in that order (the
person's line with the open Icon d100, then `** ICON`, ++ ATTACHMENTS and ++ FINISH with the weapons; then ++ CARRY, ++ AMMO,
++ RANDOM ITEM, ++ FIT; then the traits). Icon weapons and Finish are the next two headings.

#### Icon weapons

**Icon weapons (the player, Ash on Ostrava day 52).** A **rare one-of-a-kind weapon with a story**, like the player's own
named guns (Vigil, Shameholder). The rollers roll it for anyone new (`roll_enemy.py`, `roll_ally.py`, Sisters too; the
same rules in code: [`wh40k_gear/attachments.py`](wh40k_gear/attachments.py)).
- **When:** each person rolls for an Icon **when his main weapon is picked**: a ranged grunt's main gun, a melee grunt's
  melee weapon, a specialist's role weapon. **One d100, printed openly** on his line, like the other rolls.
- **The chance:** **1-2 on the d100** (about 1 in 50); **1-3 Rich, 1-4 Wealthy; special teams +2** (an elite or heirloom
  team rolls at its richer level).
- **On a hit:** the roller prints **ICON**, **rerolls the main weapon from the same list**, and **that result is the
  Icon** (the first pick is shown beside it).
- **An Icon gets:**
  1. **4 to 7 attachments: an open d4 + 3** (the player, day 56; it was every slot, which put ~25 parts on a rifle), **from
     the main slots first** (optic, second sight, laser, muzzle, barrel, under-barrel, bayonet, stock, grip, magazine,
     trigger; a bow's own). Only a gun short of main slots makes up the number from the small ones and special ammo, and
     one that can't take that many gets all that fit. What's built in comes on top. Each picked by the normal rules for that gun and wealth
     (it has to fit; rarity by wealth, poor never rare; a part that needs another comes once the first is on: catalogue
     [`attachments.md`](wh40k_gear/catalogue/attachments.md), Enemy attachments). No d100s for it.
  2. **Always a finish** (Finish, below).
  3. **A name and a story from the DM:** who carried it before, what's carved on it, why it matters. **The roller doesn't
     invent names;** the `** ICON` line only says it's the DM's to give.
- **A melee Icon with no attachment slots** still gets its finish, its name and its story.
- **In play** it's its base weapon plus its parts, like any named weapon (Weapons, Named and rebuilt weapons): the name and
  the story change no numbers.
- **What counts as the main weapon** (DM defaults, day 52; the player may change them): a **preset kit's** first gun or
  blade (a hit rerolls the whole preset from the role's list); a role whose weapon **isn't a gun or blade** (a med-kit, a
  vox-caster, a banner, a jump pack) rolls on **his off weapon** instead (a random kit's off weapon, a preset's melee
  backup); a **team unit** on its weapon, a team's **favoured gun** from the favoured list. A pair (a gunslinger's two
  pistols): the first one. **No roll** for a creature, a Skitarius's issued kit, or anyone with no gun or blade. A taped
  flashlight needs no slot, so an Icon doesn't get one for free.

#### Finish

**Finish (the player, Ash on Ostrava day 52).** A **free extra slot on any gun or blade** that **never uses an attachment
slot.** It's **mostly story: no stats;** the DM picks the details.
- **The chance:** each gun or blade a person carries has **25%** (one d100 each; anything he found or carries counts).
  **An Icon always has one.** Any melee weapon counts as a blade here (a maul, a club); a shield doesn't (DM default, day 52).
- **The d10:** the roller prints the **type and the hint only**; the rest is the DM's.

| d10 | Finish | The hint |
| --- | --- | --- |
| 1 | Paint job | camo from home, unit colours |
| 2 | Personal mark | a star, initials, a symbol |
| 3 | Decorated | gilded, engraved, inlaid: high-born, or stolen, killed or betrayed for? |
| 4 | Kill tally | notches, scratches |
| 5 | A name | engraved or scratched: the gun's, or someone's |
| 6 | Charm | a trinket, token or feather tied on |
| 7 | Worn | battered, taped, held together with love |
| 8 | Prayer | a scrawled litany or a seal of his own |
| 9 | Trophy | something taken from an enemy, worked in |
| 10 | Mismatched | parts from other guns, a different stock or barrel |

- **It prints with the weapon** (the ++ FINISH line, under ++ ATTACHMENTS, before the carry lines).
- **A prayer finish's 'seal of his own' isn't a purity seal:** no rules, a keepsake like Shameholder's black wax seal
  (Purity seals, below). A finish takes no carry either: it's on the weapon.

#### Refractor field

**Refractor field (set by the player, session 9; reworked session 10).** A worn field
generator. **Light hits** (anything carapace would shrug off: stub, autogun, las, shotgun
at range, shrapnel, ordinary blades) are **stopped automatically**; the air shimmers.
**Heavy hits** (anything that gets through carapace: hellguns, bolters, heavy belt stubbers,
power, chain and plasma weapons): **roll a d6, 5-6 the field takes it.** **Overload:** it
stops at most **3 light hits in one beat**; a 4th or more that beat get through and the
field is **down for the rest of that beat** while it resets, **and back on the next beat** (set by the player,
Ash on Ostrava day 47). Assassinorum shield-breaker rounds go
straight through.

**The 'Aegis' pattern (day 57), a better one:** 5 light hits a beat, not 3; heavy hits on 5-6 all round, or 4-6 from the front only (a setting);
a power cell lasts 30 stopped hits; it hums. Full entry: the catalogue's `kit.md`.

#### Conversion field

**Conversion field (set by the player, session 9).** A stronger field that turns the
energy of a hit into light. **When a hit lands on the wearer, roll a d6: on 4-6 the
field takes it, with a blinding flash** (an attacker within ~5 m takes -2 on their next
shot). **On 1-3 the shot goes through and the field burns out: it needs a repair**
(a tech-adept such as Ferro-Ashe, about an hour) before it works again. A **damaged**
conversion field blocks only on 5-6.

#### Iron halo (human pattern)

**Iron halo, human pattern (player design, Ash on Ostrava day 45).** The great field-ring of a Space Marine
captain, remade at enormous cost for a mortal: a big iron-and-gold ring that stands up behind the head, on a
frame strapped to the back or the belt. Made only for the top of the line: lord-inquisitors, cardinals, lord
militants, saints-in-waiting. **Anyone else seen wearing one will be asked, very seriously, how.**
- **Stops everything semi power armour would stop** (tier 10, the old 'power armour' row), automatically (the air rings like struck iron). **Hits that
  get through it** (bolters, plasma on a solid hit, melta, power weapons, krak): **d6, 5-6 the
  halo takes it.**
- **Overload:** it stops at most **5 hits in one beat**; a 6th or more that beat gets through, and the halo is
  **down for the rest of that beat** while it resets, back on the next (as the refractor field).
- **Big:** it can't be hidden, it marks the wearer from across a battlefield, and it doesn't stack with a
  refractor or conversion field (one field at a time).
- **Price:** legendary, ~150 TV; Free Traders and the Mechanicus, by special arrangement only.

#### Doses: stimms and combat drugs

**Doses: stimms and combat drugs.** When you take a dose, roll a d6: **1-3 it
lasts 3 beats, 4-6 it lasts 4 beats.** When those beats are over you can take
another dose to keep it going (roll again). **One beat after the last dose ends,
you crash: your health drops to 20 (Badly hurt)** if it was higher (already at 2.0 or lower: no change). Chain **3 or more doses** in a row and the crash
puts you **straight to Down (1 HP)** instead. A combat drug that rolls 18-20 on its
backfire doesn't crash.

### Perils of the Warp

**The Perils trigger.** Any psyker (enemy or the Light) rolls a d20 **once per
power, when it fires** (a charge is still just one roll). The range that triggers
Perils is set by the item or role (a witch's staff 1-3, a rogue psyker 1-4, a cult
psyker 1-6).

**The Perils result.** When the trigger hits, roll a d20 on this table:

| d20 | What happens |
| --- | --- |
| 1 | **Daemon breach.** The psyker is torn apart and a random warp daemon takes their place |
| 2-4 | **Warp blast.** The psyker goes Down; everyone within ~3 m loses 10 HP |
| 5-8 | **Backlash.** The power fails and a force blast throws the psyker away, into or out of the fight: they lose 10 HP and lose their next beat |
| 9-12 | **Burn.** The power fails; the psyker loses 10 HP |
| 13-16 | **Misfire.** The power hits a random target nearby, friend or enemy; the psyker takes -2 next beat |
| 17-19 | **Nosebleed.** The power fails; no powers next beat |
| 20 | **Overload.** The power fires at double strength; the psyker loses 10 HP |

### Psyker powers

A rogue psyker without a staff knows **2 powers**: roll a d10 twice (reroll a 10
or a repeat). Witches with a staff keep the staff's list and god powers. **Charge**
is how many beats the power builds before it fires (0 = fires this beat).
Wounding, stunning or disarming the psyker breaks a charge, as with the staff. **Psykers charging a power
get into cover first if they can** (set by the player, day 45): they know a charge makes them a target.

| d10 | Charge | Power | What it does |
| --- | --- | --- | --- |
| 1 | 1 beat | **Lightning** | Hits one target and one person beside them. Ignores flak; anyone hit takes -2 next beat |
| 2 | 1 beat | **Force blast** | Hits like a hellgun and knocks the target down |
| 3 | 0 | **Warp ward** | Blocks the first shot and the first melee hit at them this beat (a raw 17+ still gets through) |
| 4 | 2 beats | **Mind-lash** | One target: WIS save or frozen a beat (a purity seal gives advantage) |
| 5 | 2 beats | **Telekinesis** | Rips a weapon from a hand, or pulls one person 4 m (out of cover, off a ledge) |
| 6 | 2 beats | **Warp-fire** | Hits like a flamer and sets the target alight |
| 7 | 3 beats | **Soulblaze ball** | Launches a fiery ball that drifts slowly to where it's sent, stops, then explodes: everything within 10 m catches fire |
| 8 | 3 beats | **Power force charge** | Moves cover, objects and people away from or towards the psyker. Throwing someone into a wall costs them 10 HP; can rip weapons apart |
| 9 | 2 beats | **Great warp shield** | A bigger warp ward that covers 2-3 people close by. Each beat it's up, roll the Perils trigger, and its range grows by 1 (1-4, then 1-5, then 1-6...) |

#### Quick powers (no Perils)

**Quick powers (set by the player, Ash on Ostrava day 45).** Fast powers that need only a roll: **no charge
and no Perils trigger.** **Every psyker knows the first three**, on top of their rolled powers (the fourth, Warp Slash, needs a psyker melee weapon). The power roll is
**d20 + WIS** against the DM's hidden number for the target (as a shot).
- **Head Taker.** The psyker reaches through the warp into one target's head (~30 m, line of sight) and
  strikes. **If the power roll lands, roll a d20:** **1-5** nothing happens; **6-10** the target is
  **disoriented: -3 on all rolls for 2 beats**; **11-15** the target **loses 10 HP**; **16-20** the
  target **loses 10 HP and is disoriented.**
- **Assail.** The psyker makes a shard of warp-crystal and hurls it like a throwing spike (~20 m; chains of up
  to 3 a beat: the power's own number, not the knife string's 2; kept by the player, day 48). A hit lands like a throwing knife, and then the target makes a **CON
  save against 13 or the crystal burns them: -1 on all rolls for the rest of the fight.** **Already burned
  and burned again:** they **lose 10 more HP** instead (the -1 doesn't stack).
- **Warp Push.** A shove of raw warp force at one target (~15 m, line of sight). **If the power roll lands,
  roll a d20:** **1-8** a push: they're shoved back a few metres (up to ~10 m), off balance but on their
  feet; **9-13** they're **sent flying and land flat on their back**, and make a **CON save against 13 or lose 10 HP**; **14-20** they're **sent flying and slammed into something** (the ground, a wall, the
  ceiling): they **lose 10 HP and lose their next beat.**
- **Warp Slash** (only with a psyker melee weapon: a force sword, force staff or force blade). In one swing
  the psyker draws warp-fire along the blade and **throws the slash**: a flat crescent of warp energy ~2 m wide
  at waist height, out to ~30 m. **No charge.** Power roll as usual to aim it. **It hits everyone along that
  line like a hellgun** (through flak and carapace; heavy carapace and anything heavier stop it); anyone lying flat is under it. **Dodging it (DEX) depends
  on range:** within ~5 m **no dodge**; ~5-15 m **dodge against 15**; ~15-30 m **dodge against 10** (easy,
  they see it coming). No Perils.

### Custom weapons and crafting

**Ammo with every gun (Ash on Ostrava day 45, after the ammo audit):** when a new gun uses ammo the pools don't
already sell, its ammo goes into the pools in the same change. Exotic one-off finds are the exception: their ammo
stays scarce on purpose (the player, day 45: finding more is a season-long hunt). **When the player gets an exotic
gun, the DM tells them at once how much ammo is in it.**

Set by the player, Ash on Ostrava session 8. Two ways to make your own gear:

1. **Add it to the pool (out of character).** The player describes an item (what
   it is, what it does, how rare it should feel). The DM sets a price and rarity
   that fit the setting and adds it to `wh40k_gear/build_pools.py`, so it can turn
   up in shops and loot. If it has rules of its own, its entry goes in the right
   file under `wh40k_gear/catalogue/` with a line in that folder's README (the
   table of contents); only rules that apply to many items go in Gear rules here. Same fairness test as blessings: accept, adjust, or decline with the
   reason.
2. **Build it in the story (in character).** A crafter in the party or at the
   hub builds it:
   - **Design:** the player describes the weapon; the DM judges fairness.
   - **Cost:** a base weapon or frame plus salvage (plasteel, machine-cores,
     ceramite, parts) named by the DM, taken from stock.
   - **Fractions (set by the player, Ash on Ostrava session 9):** salvage counts in
     quarters. A small part uses **1/4** or **1/2** of an item (an ingot, a core, a
     plate); the rest stays in stock and is counted as 1/4, 1/2 or 3/4.
   - **Time:** days to weeks, by complexity.
   - **The roll:** the crafter rolls openly, with their specialty bonus.
     **Success:** works as designed. **Near miss (1-2 under):** works, with a
     quirk (runs hot, jams sometimes, heavier). **Fail:** some parts wasted; may
     try again. **Natural 20:** masterwork, better than designed, perhaps with a
     spirit of its own.
   - **Helping hands (the player's idea, Ash on Ostrava day 56; the numbers are the DM's):** somebody who isn't a crafter can
     do the work while the crafter tells them how, checks it and says yes or no. The build is split into its **pieces**, a
     couple of hours each. **One roll a piece, by whoever's hands are on it: d20 + INT, or + DEX when it's fine handwork,
     +2 for the crafter at their shoulder, +2 more if it's their own trade** (a vox man on a vox part). **Success:** 'yes',
     blessed, done. **Near miss (1-2 under):** he puts it right with them, an extra hour. **Fail:** 'no': do it over.
     **Natural 1:** a part's burnt, find another. **Natural 20:** that piece comes out better than drawn (the DM says how). The
     crafter's own work carries on at half speed meanwhile. **Two helpers on one piece, checking each other: both roll, the
     better one counts (a natural 1 only burns the part if it's the better one), and it takes about an hour and a half.** **INT +0.2 an hour** for the helpers (coached), WIS +0.1 for him.

### Purity seals

**The basic seal** (the player, day 48: 'just a basic seal that fights off shit'). A priest blesses gear and
stamps a seal on it. Each seal gives **advantage on
one save** against warp or Chaos corruption (plague, possession, madness) and
then burns away. **A purity seal is never sold** (the player, day 48, checked against the lore: among the Space
Marines only a Chapter's Chaplains award them, usually as a blessing before battle, each seal a prayer on parchment
fixed with red or black wax; tech-priests seal machines as a ward against corruption; the Sisters and the
Inquisition use them the same way). **Here: a priest blesses the gear and stamps the seal on, for someone he judges
worthy, usually before a mission; it costs nothing and can't be bought.** A tech-priest does the same for a machine
after its rites. Faith in this
setting is sometimes literally armour. **One purity seal per piece of gear.**

**Earned seals: one kind, two ways to earn it (settled by the player, day 48:** 'the honor and deed are the same
thing: deed, a grind for it; then honor, getting it for doing an action very very good and earning it'**).** Beside
its purity seal, a piece of gear can carry **one earned seal** from the table under Deed seals, below. It is the
same seal either way: the standing edge, and the burn.
- **By deed:** the grind. Fill that seal's tally.
- **By honour:** one outstanding act. When someone does something very, very good in a single moment (the DM's
  call: well beyond what was asked, at real risk; rare), the next priest who blesses them **awards the seal that
  fits the act, straight away, whatever the tally says.** The tally is not used up or reset by it.
- **Risk earns them, asking does not.** (This replaces the old 'honour seals have no mechanical effect'.)
- **A seal's wax colour alone is only colour.** A seal already on a piece of gear from before this rule (Shameholder's
  black wax seal) is a keepsake: it has no rules and is nothing to track (the player, day 48).

#### Deed seals

**Deed seals (set by the player, Ash on Ostrava day 45; reworked the same day into a grind, then into burn
seals).** Parchment blessings for what you've *done*, beside the plain red purity seal. **Each seal has a tally
that builds across missions** (counted from day 45; the sheet keeps the count). When a tally is full, the next
priest who blesses you looks into you and names it ("I sense you have slain many heretics; the Emperor
wishes to help you"), and presses the seal onto the gear that earned it. Then that tally starts again from 0.
- **While it stands:** a small edge **all the time.** It stays until you burn it, or the gear is lost or
  destroyed, or the seal burns some other way (warp-fire, Perils, daemon-filth: the DM's call).
- **Burn it:** once, when you choose, you call on the seal for something bigger. **The seal burns away** (and
  its standing edge with it) until a full tally earns a new one.
- **A piece of gear carries one earned seal** (by deed or by honour: above) beside its purity seal.
- **Everyone earns them:** the player and every ally in the Light. The DM keeps each one's tallies.
- **Who burns it:** the player says when Tamsin burns his. **The allies call their own** (the DM plays them,
  and they burn a seal when it matters to them).

| Seal | Tally | While it stands | Burn it |
| --- | --- | --- | --- |
| **Purger's seal** (black wax) | **30 heretic kills** (cultists, traitors, heretics, the Sixth) | **+1 to hit heretics** with this weapon | A hit on a heretic **does 20 more HP** |
| **Seal of the charge** (red and gold) | **20 melee kills** | **+1 to shove, grapple or knock down** | **+3 on every swing of the first chain after a charge**, no fear or suppression that beat, and the target is **knocked flat** |
| **Bulwark seal** (grey) | **10 hits taken for someone else** (stepping in, shielding, covering) | **+1 on defence while an ally is within reach** | **Take a hit meant for an ally within reach, and the seal takes it: nobody is hurt** |
| **Steady-hand seal** (blue) | **50 kills at range** | **+1 on aimed shots past ~30 m** with this weapon | **One shot lands as a solid hit**, no roll |
| **Shepherd's seal** (white) | **25 innocents saved** (civilians, prisoners, the helpless) | **+2 to persuade or order civilians** | **Every ally in sight passes one failed fear, break or warp save** this beat |
| **Seal of mercy** (green) | **15 wounded patched under fire** | **+1 on treating the wounded** | **A patch heals the patient fully: back to their full number** (5.0 for most; from any state, Down included; settled by the player, day 48: it was '20 HP, from Down to Hurt', which any patch already did) |
| **Unbroken seal** (iron) | **10 times stayed up when Badly hurt**, or **10 warp or fear saves passed** | **+1 on saves against fear** | When a hit would take you Down, **that hit does nothing: your number stays where it was** (settled by the player, day 48) |
| **Shadow seal** (ash grey) | **20 silent takedowns** | **+1 on stealth** | **One move is unseen and unheard, no roll**: a crossing, an approach, or a takedown that makes no sound |

The player may propose more seals: a tally that takes real time to fill, and an effect about this strong.

### Weapon blessings

The Darktide system, adapted. A tech-priest consecrates a weapon to the
Omnissiah and gives it **one blessing**: a small, specific edge on that weapon
only. Blessings cost **salvage** (Mechanicus parts, plasteel, rare metals)
brought back from missions, never money. A weapon holds one blessing; replacing
it destroys the old one. Examples:

| Blessing | Effect |
| --- | --- |
| Rending teeth (chain weapon) | Raw 16 or higher is unstoppable in the exchange, instead of 17 |
| Steady machine-spirit (gun) | Once per mission, reroll one attack with this weapon |
| Efficient coils (energy weapon) | Ammunition lasts noticeably longer |
| Bloodthirsty spirit (melee) | A parry with this weapon lets you strike before initiative passes |

Salvage is shared demand: the quartermaster wants it too.

The player may propose their own blessings. It has to fit the weapon and the
fiction, and be about as strong as the examples. The DM decides whether it is
fair, and may accept it, adjust it, or turn it down with the reason.

---

*The Quick Reference Card (plain 5e) now lives in [`codex-5e-reference.md`](codex-5e-reference.md).*
