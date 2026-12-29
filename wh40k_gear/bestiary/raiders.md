# Raider special teams

Named raider gangs, rolled as a raider special team (2d20 31+).

## Renegade Void-Raiders

Hit-and-run crews who strike stations and outposts, strip them and leave.
- **Look:** void-suits, mag boots, light flak, tinted visors.
- **Weapons:** lascarbines, semi-auto shotguns, heavy laspistols.
- **Tactics:** speed: in, grab, out. They cut power and air first, fight in the dark,
  and won't hold ground they don't need.

## Crangor's Buccaneers

The band of a famous raider-chief, Crangor, who pays well and hangs cowards.
- **Look:** gaudy stolen finery over armour, gold teeth, Crangor's crossed-axes
  badge.
- **Weapons:** Solid Hammerfall stub revolvers, ripper guns, hand cannons, axes.
- **Tactics:** loud and greedy: they push hard at the start, and they fight harder
  near loot. A dead lieutenant often breaks the rest.

## The Fallen Maelstrom Wardens

Once guards of the Maelstrom's edge, they went over to the pirates they were set to
watch. They know every hiding place in the region.
- **Look:** worn grey Warden armour with the old badge scratched off, long coats,
  auspex rigs.
- **Weapons:** hellguns, stolen boltguns, Solid Warden vigilante autoguns.
- **Tactics:** patient hunters: they track you, pick the ground and open with
  marksmen. Good at void and station fighting.

## The Bounty Hunters

**A raider special team, like the 6th (the player, Ash on Ostrava day 53-54; it was a raider role till day 54).** Hired
hunters who work for a price on one head. **Usually alone, or a crew of two or three (d3).** Roll them with `python3
wh40k_gear/roll_enemy.py raider N WEALTH team=bounty`; **when a raider band's 2d20 picks them, they come as a crew of d3**
(the roller sets it), riding with the band for the same mark or on their own (the DM's call).

- **The team's edge (instead of a team's usual +5): +10 STR and DEX levels**, +1 other rolls, armour one tier better, +3
  better-armed; **guns always Clean**; **no scrap**, and half their guns are the favoured ones. **Every hunter carries the
  bounty kit** (the roller prints it): manacles, a bounty slate (the mark's pict, the price, dead or alive), two smoke
  grenades for the exit, magnoculars.
- **Look:** weathered and travel-worn: a long coat, a wide hat or a hood, a scarf over the face; trophies of past marks
  (tags, teeth, badges) on a cord. Watches one person in the room: the mark. (An example: the DM dresses each one.)
- **Weapons:** Headhunter autoguns, semi-auto combat shotguns, scoped hunting rifles, heavy laspistols, lascarbines;
  needle pistols with paralytic darts for the alive ones. **Team units** (a grunt's d6 1-2): the four hunter kits in
  `factions.py`.

**The bounty (the player, day 53): if the dice spawn the hunters, the dice have decided there's a bounty on someone's
head.** Who posted it, on whom, dead or alive, and the price are **the DM's call, and it has to make sense** (the Light's
enemies, the mark's own past, who'd pay and why). A rolled bounty is the dice's doing, not a twist from a mission's budget.

**They come with a plan, never a charge.** Before a hunter shows themselves, the DM sets the bounty and uses the crew's
**plan d6** (the roller rolls it once):
1. **The snatch:** they watch and wait until the mark is alone or asleep (on watch, washing, off the ship), then take
   them quietly.
2. **The lure:** a false message, job or meeting that brings the mark to ground the hunters chose.
3. **The ambush:** prepared ground on a route the mark has to take (a chokepoint, a rooftop, a crowd).
4. **The disguise:** they walk in as someone who belongs there (a dock hand, a clerk, a pilgrim) to get close.
5. **The long shot:** for a dead bounty, a rifle from far off at the one moment the mark is clear.
6. **The trade:** they buy what they need first: the mark's movements from someone close, a guard's bribe, a door left open.

**Only the mark matters.** They ignore everyone else unless they're in the way, avoid killing bystanders (bodies bring
heat and cut the price), and don't stay to win a fight.

**They won't fight outnumbered or fair.** If they're spotted early, if the mark is guarded, or if the odds turn, **they
break off**: smoke, a prepared exit, gone. **Then they try again another day** with a new plan. The DM rolls a new plan
d6, and a plan that failed isn't used twice on the same mark. A hunter who gets away is tracked in `dm-notes.md` like a
nemesis until they're dead, caught or paid off.

**If they get the mark:** for an alive bounty, manacles or a paralytic dart (the needle pistol's CON save); for a dead
bounty, a body. Then straight to the exit.

*A crew splits the work: one watches, one takes the mark, one holds the exit.*

## Chaos Cultist Scavengers

Cult-raiders who strip wrecks and colonies for their masters, half pirate and half
cultist.
- **Look:** rags over scavenged armour, cult marks, chalk gates, scrap jewellery.
- **Weapons:** drum scrap autoguns, hive scatterguns, chain-fed autopistols, cult
  gas bottles.
- **Tactics:** swarm and loot: lots of them, poorly drilled, but they bring a witch or
  a grimoire more often than other raiders do.
