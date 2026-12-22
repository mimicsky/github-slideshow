#!/usr/bin/env python3
"""Size an enemy force by the book (codex Part 8, Enemy numbers and tactics, rules 1 and 4;
bestiary vehicles.md; bestiary bosses.md, The boss meter). Prints every die it rolls.

Usage: python3 size_force.py MISSION LEAGUE [BOSS_METER_%]
  MISSION: whole | regular | kill | small
  LEAGUE:  cultist | raider | commoner | ork | wildork (caveman orks, x3) | tyranid (the count is doubled) | tau | kroot (a kinband alone) | necron (HALF the count) | eldar (x1 or x1.25) | drukhari (the Dark Eldar, x1.25 or x1.5) | genestealer (x2.5 or x3; nest = a young cult, x1.5 or x2; garrison = inside the barracks, x3 or x4) | votann (the Kin, x1 or x1.25; prospect = scouts, x1; guild = a mine, x1.25 or x1.5) | pirate | traitor | halfcult | traitor_elite
           (halfcult = the half-and-half soldier-cults: Moebian 6th, Volscani, Blood Pact...)
  BOSS_METER_%: the meter's current value from dm-notes.md (omit to skip the boss roll)
"""
import random, sys

BASE = {"whole": 19, "regular": 15, "kill": 7, "small": 2}
NAME = {"whole": "Whole-Light fight", "regular": "Regular battle",
        "kill": "Kill-team mission", "small": "Stealth or small mission"}
COLUMN = {"cultist": "poor", "raider": "poor", "commoner": "poor", "ork": "poor", "tyranid": "poor",
          "pirate": "middle", "traitor": "middle", "halfcult": "middle",
          "traitor_elite": "rich", "tau": "rich", "kroot": "kinband", "wildork": "tribe", "necron": "tomb", "eldar": "few", "drukhari": "raid", "genestealer": "kinband", "nest": "rich", "garrison": "middle", "votann": "few", "prospect": "scouts", "guild": "raid"}
VEHICLE_KIND = {
    "poor": "technicals/buggies/scrap walkers; APC = armoured hauler; tank = scrap crawler",
    "middle": "Sentinels, Tauroxes, Chimeras, the odd Leman Russ",
    "rich": "Taurox Primes, Chimeras, Leman Russ; in a whole-Light fight, air (a gunship)",
}
VEHICLE_KIND["ork"] = "warbike, buggy, deffkopta or deff dread; APC = a trukk; tank = a battlewagon (orks.md)"
VEHICLE_KIND["tau"] = "a Piranha; APC = a Devilfish; tank = d6 1-4 a Hammerhead, 5-6 a Riptide: roll_enemy.py tau 1 role=riptide (tau.md)"
VEHICLE_KIND["kroot"] = "no vehicles: light = one Krootox, APC = two, tank = three: roll_enemy.py tau N role=krootox_rider or role=krootox_rampager"
VEHICLE_KIND["necron"] = "a pair of Tomb Blades (in from out of sight on beat 2); APC = a Ghost Ark; tank = d6 1-4 a Doomsday Ark, 5-6 a Canoptek Doomstalker (necrons.md)"
VEHICLE_KIND["votann"] = VEHICLE_KIND["prospect"] = VEHICLE_KIND["guild"] = "a Kapricus; APC = a Sagitaur; tank = a Hekaton Land Fortress. A Sagitaur or a Land Fortress takes the place of 5 of them, inside the count (votann.md)"
VEHICLE_KIND["genestealer"] = VEHICLE_KIND["nest"] = VEHICLE_KIND["garrison"] = "a Ridgerunner; APC = a Goliath truck; tank = d6 1-4 a Rockgrinder, 5-6 a Leman Russ out of the garrison. A truck or a tank takes the place of 10 of them, inside the count (genestealers.md)"
VEHICLE_KIND["drukhari"] = "a Venom; APC = a Raider; tank = d6 1-4 a Ravager (d6 1-4 dark lances, 5-6 disintegrators), 5-6 a Talos: roll_enemy.py drukhari 1 role=talos (drukhari.md)"
VEHICLE_KIND["eldar"] = "d6 1-3 a Vyper, 4-6 a War Walker; APC = a Wave Serpent; tank = d6 1-2 a Falcon, 3-4 a Fire Prism, 5-6 a Wraithlord: roll_enemy.py eldar 1 role=wraithlord (eldar.md)"
VEHICLE_KIND["wildork"] = "no vehicles: light = 2 Squig riders, APC = 4, tank = a Squiggoth (orks.md, How they got here)"
COMPLICATION = {1: "reinforcements (a d6 each beat)", 2: "a second force arriving",
                3: "a flank", 4: "a fallback plan already in place"}

def d(n): return random.randint(1, n)

if len(sys.argv) < 3 or sys.argv[1] not in BASE or sys.argv[2] not in COLUMN:
    sys.exit(__doc__)
mission, league = sys.argv[1], sys.argv[2]
col, base = COLUMN[league], BASE[mission]

r = d(2)
if col == "poor":   mult = r + 3
elif col == "middle": mult = r + 2
elif col == "tribe": mult = 3  # wild orks: smaller than an invasion (tested day 55)
elif col == "kinband": mult = 2.5 if r == 1 else 3  # Kroot on their own, and Genestealer cults (tested day 55)
elif col == "few": mult = 1 if r == 1 else 1.25  # Eldar, a dying race, and the Kin; rounded up (tested day 55)
elif col == "scouts": mult = 1  # Hernkyn: scouts don't come in an army (tested day 55)
elif col == "raid": mult = 1.25 if r == 1 else 1.5  # the Dark Eldar, and a Kin mining guild; rounded up (tested day 55)
elif col == "tomb": mult = 0.5  # Necrons: half numbers, rounded up (the player, day 55)
else:               mult = 1.5 if r == 1 else 2
count = int(base * mult + (0.5 if col in ("tomb", "few", "raid") else 0)) * (2 if league == "tyranid" else 1)  # Tyranids: twice the army (the player, day 55)
print(f"MISSION TYPE: {NAME[mission]} (base {base}) | LEAGUE: {league} ({col} column)")
print(f"COUNT: d2 {r} -> x{mult} -> {base} x {mult}{" x 2 (Tyranids: twice the army)" if league == "tyranid" else ""} = {count}")
if league == "halfcult":
    te = count // 2
    print(f"  half-and-half: roll_enemy.py traitor_elite {te} ...  +  roll_enemy.py cultist {count - te} ...  (all play as cultists)")
elif league == "tyranid":
    print(f"  then: python3 wh40k_gear/roll_enemy.py tyranid {count}   (no wealth, no team; add scouts for stage 1)")
    print("  ONLY THIS AREA'S SHARE: there are more on this world (tyranids.md, Never just a few). Set the stage: only 1, the scouts, is secret; from 2 on everyone knows, so tell the player.")
elif league in ("tau", "kroot"):
    print(f"  then: python3 wh40k_gear/roll_enemy.py tau {count}" + (" kroot" if league == "kroot" else "   (add farsight for the Enclaves; no wealth, no team)"))
    if league == "tau": print("  pick the plan now: Kauyon (the trap) or Mont'ka (the killing blow); and do they offer terms first? (tau.md)")
elif league == "necron":
    print(f"  then: python3 wh40k_gear/roll_enemy.py necron {count}   (add asleep if the tomb hasn't woken; no wealth, no team)")
    print("  gauss: a solid hit on a person is straight to Down. Set the stage: asleep, stirring or awake; asleep is secret (necrons.md, The tomb). Leave them a way out.")
elif league in ("votann", "prospect", "guild"):
    print(f"  then: python3 wh40k_gear/roll_enemy.py votann {count}" + ("" if league == "votann" else f" {league}") + "   (no wealth, no team)")
    print("  THEY TALK FIRST unless there's already blood: know what they want before beat 1. Keep the GRUDGE marks in the open, by name. Half Down and they stop; all of ours Down and it's the bill, not a grave (votann.md).")
elif league in ("genestealer", "nest", "garrison"):
    print(f"  then: python3 wh40k_gear/roll_enemy.py genestealer {count}" + ("" if league == "genestealer" else f" {league}") + "   (no wealth, no team)")
    if league == "genestealer": print(f"  THEIR AMBUSH is always x2.5: {int(base * 2.5)}, never x3")
    print("  Settle who ambushes whom, and who watches the grates. The kiss, and what losing means: genestealers.md. Hidden cult: it looks like any other cult, so say nothing that gives it away.")
elif league == "drukhari":
    print(f"  then: python3 wh40k_gear/roll_enemy.py drukhari {count}   (add cult for the gladiators, coven for the surgeons; no wealth, no team)")
    print("  if they come to us they land ~20-40 m off and act FIRST on beat 1 unless the watch caught them; if we go to them, the usual order. Settle that now. Keep the PAIN count; they came for captives, not kills. Hidden d6 now: where anyone they take goes (drukhari.md, If they take someone)")
elif league == "eldar":
    print(f"  then: python3 wh40k_gear/roll_enemy.py eldar {count}   (add corsair for the pirates; no wealth, no team)")
    print("  they act FIRST on beat 1 unless surprised, so settle surprise now. Pick why they're here, where the gate is, and what makes them leave: half Down (eldar.md)")
elif league == "wildork":
    grots = count // 4
    print(f"  one in four is a gretchin: {grots} gretchin  +  roll_enemy.py ork {count - grots} wild; they start hidden, and an ambush is sprung at ~40 m, never closer (orks.md)")
elif league == "ork":
    grots = count // 4
    print(f"  one in four is a gretchin (20 HP; orks.md): {grots} gretchin  +  roll_enemy.py ork {count - grots} WEALTH [team=NAME]")
    print("  wild (caveman) orks are their own league here: size_force.py MISSION wildork")
else:
    print(f"  then: python3 wh40k_gear/roll_enemy.py {league} {count} WEALTH [GOD] [team=NAME]")
print("  named people placed by hand and an APC's squad count INSIDE this number.")

v = d(6)
if mission == "small":   veh = "none, unless the story puts one there"
elif mission == "kill":  veh = "one light" if v == 6 else "none"
elif mission == "regular": veh = {6: "an APC"}.get(v, "one light" if v >= 4 else "none")
else: veh = "one light" if v <= 2 else ("an APC and one light" if v <= 4 else "an APC and a TANK")
if league == "tyranid":  # monsters in place of vehicles, on the same d6 (the player's bugs, day 55; never doubled)
    n = {"small": 0, "kill": int(v == 6), "regular": int(v >= 4), "whole": 2 if v >= 5 else 1}[mission]
    pod = {"regular": v == 6, "whole": v >= 3}.get(mission, False)
    veh = f"{n} monster{'s' if n > 1 else ''}: add monsters={n} to the roll" if n else "no monster"
    print(f"MONSTERS (bugs have no vehicles): d6 {v} -> {veh}" + ("; and a Tyrannocyte lands 10 of the count in the middle of it" if pod else ""))
else: print(f"VEHICLES: d6 {v} -> {veh}" + (f"  [{VEHICLE_KIND.get(league) or VEHICLE_KIND[col]}]" if not veh.startswith("none") else ""))

if mission in ("regular", "whole"):
    c = 1 if league == "tyranid" else d(4)  # there are always more of them
    print(f"COMPLICATION (required, big fight): d4 {c} -> {COMPLICATION[c]}  (a story reason beats the die)")
elif mission == "kill":
    c = d(4)
    print(f"COMPLICATION (DM's call for a kill-team job; if used): d4 {c} -> {COMPLICATION[c]}")
else:
    print("COMPLICATION: none needed (small job)")

if len(sys.argv) > 3:
    meter = float(sys.argv[3])
    b = d(100)
    print(f"BOSS METER (hidden): d100 {b} vs {meter:g}% -> " +
          ("BOSS SPAWNS (pick from bosses.md for this league; meter back to 1%)" if b <= meter else "no boss"))
else:
    print("BOSS METER: not rolled (pass the meter %)")
