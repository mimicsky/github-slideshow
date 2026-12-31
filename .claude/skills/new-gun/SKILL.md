---
name: new-gun
description: The checklist for making or fixing a gun (or a blade, or an attachment) in the Ash on Ostrava armory. It looks at the real one's picture, checks what we already have, picks parts off our own list before making new ones, drafts it on the armory book's own card, waits for the player's yes, then puts it everywhere it has to go (catalogue, parts list, roller, enemies, shops, workbench, armory page) with a script that tests it. Use it EVERY time the player names a gun from a game ("now do the Sturm", "B-7 pistol", a screenshot of a gun with nothing else said), asks for a new weapon, attachment or schematic for the lists, says one of ours looks or works wrong ("Crimson needs a knife"), or says "good" to a draft. Use it for a small fix too: a one-word change still has to reach every list.
---

# New gun (Ash on Ostrava)

Day 60 is why this exists. In one evening the DM drafted in the wrong format, invented parts we already had, sawed up a hellgun to make a hellpistol, put a heat sink on a gun whose heat's in the backpack, and built five bullpups with the magazine in front. Every one of those was a look-up that didn't happen. The player catches them by asking *does that make sense as a machine?* and *don't we already have that?* So ask both first.

Do one gun at a time, in this order. Scripts are in `scripts/`; a filled-in spec is `assets/example.json`.

**The armory's too big to keep in your head** (1,300 things, 370 parts, 290 of them for guns), so one small change breaks something three lists away. `audit.py` builds every gun in the game over and over and checks every card against the game. **Run it before you start and again when you're done. It has to say CLEAN,** or name only what you've already told him about.

**`references/where-it-goes.md` says what goes in every box and every file, and how it looks there; `assets/how-it-looks.png` shows one finished gun in each place.** Read it at step 5 and again at step 7, even if you think you know the format: the first draft on day 60 was the rules file's paragraph, and he had to send it back.

## 1. Have we got it already?
- `parts.py gun NAME`, once by the game's name and once by ours. It's in: show him the card it has and ask what he wants changed. Don't draft a second one.
- **He says one's wrong? Look for the rest of that kind before you answer.** Fixing five bullpups left sixteen older ones without the rule, and the DM had just told him they were all the same. Search every gun for it (the armory's data, `parts.py find`, the catalogue), and give him the list.
- Somebody in the Light carries it (grep the campaign sheet)? Say so; a change is a change to their gun.

## 2. Look at the real one
- **His picture first.** No picture: Destinypedia and Halopedia open from here (their pictures are on destiny.wiki.gallery and halo.wiki.gallery). For any other game, ask him for one; don't describe a gun you haven't seen.
- Write down, off the picture: **how it's fed** (magazine, drum, belt box, loose), **where the magazine is** (behind the grip = a bullpup), **front grip? blade? long or short barrel? stock and grip in one piece?**, then the odd bits of its *shape*.
- **Write the factory gun, not the owner's** (the player, day 60: 'that stuff is flavor that people put on there themselves; look at it as if it was all black or all factory gray'). No paint, skins, stripes, crests, tape, cloth, stickers, engraving, numbers, scratches or rust, whatever the picture shows: plain black or plain gray steel, and wood if the stock's wood. What stays is what the gun's made of or what it does (the Nettle's green light, thorns that grow, a window with mites in it). Somebody's own gun gets its paint from the FINISH roll, or from the DM when it's theirs.
- Search the web for what it *does*. Say which facts are sourced; anything you made up, say that too.
- **Its numbers in the game too** (the player asked, day 60): fire rate goes to Shots, magazine size to Magazine, how it handles to Recoil and Handling, how far to Range, how true to Accuracy. Damage and AP still come from the bullet. Apex, Halo, Fortnite and about half of the Destiny guns were written on day 56 without looking theirs up one by one: when a picture of one comes in, check its numbers with it.
- **Lights, lasers, sights, and anything screwed onto the muzzle** (a flash hider, a brake, a compensator) in a picture are add-ons (the player, day 60: 'that's an attachment, not a permanent'). Leave their slots open unless he says otherwise. **An integral silencer is the barrel:** one piece, so it closes the barrel slot and the muzzle slot both.

## 3. Does it make sense as a machine?
- **The eight numbers** (the player, day 60; codex Part 8, Gear rules, Gun stats): **AP, Damage, Accuracy, Handling, Range, Recoil, Shots, Magazine**, every one on every gun, for the bare gun with nothing on it. Start from the plain gun of its kind in `catalogue/guns.md` and move off it only for a reason you can point at.
  - **Accuracy** is HP a hit, -2 to +3: fast guns -1 or -2 (it counts on every hit), pistols and autoguns 0, lasguns and battle rifles +1, marksman rifles +1 or +2, snipers +2 or +3; **a rifle that fires one shot every beat, +10** (2d6 + 5; +8 on 3d6 + 4), so two hits put a man Down. It's the gun's own; a scope or a laser is still a bonus to hit.
  - **Range**, usual: holdout 10-20, pistol 30, laspistol 40, shotgun 20, SMG 50, carbine 60-80, autogun and lasgun 100, battle rifle 120, marksman 200, sniper 300, anti-materiel 400. A short barrel takes some off, a long one adds. -2 past it, and -2 more every half of it.
  - `gun.py add` puts them in `wh40k_gear/gunstats.json`, and writes `guns.md` again.
- What did somebody start from? "A hellpistol platform turned into...", and it has to be the nearest thing: nobody saws up a rifle to get a pistol they could have modded.
- **The bullet does the damage and the punch;** the gun does everything else, and every bonus needs a reason you could point at (heavy barrel: less kick; short barrel: worse past ~35 m).
- **Every bullet has its own name, and it goes on the front of every gun that fires it:** Ironside stub · Magnum heavy stub · Solid auto · Rampart heavy auto · Siege heavy belt · Breach shells · Kasr las · Hell hot-shot · Throne bolts · Sol plasma · Bastion grenades and missiles · Cinder flame · Hunter bows · Asp needles · Bone'ead Ogryn guns. Plain 40k guns (a Kantrael laspistol) and homemade junk (a pipe pistol) keep their own names. `gun.py check` knows them.
- **Every gun says where it's from:** the real gun, the game, `Warhammer 40k`, or `Player made` for his own (`"after": "Player made", "game": ""`). Not sure? The catalogue entry's brackets usually say "player design" or "after the ..."; then dm-notes. Still nothing: ask him, don't guess.
- **A bullpup is a bullpup:** Handling +1, a fresh magazine always takes the main thing, and the body's the stock. The Adder is his own design and keeps its own rule. A gun with a Handling number already keeps its total.
- Where's the heat? A backpack-fed gun's heat is in the pack, not the gun.
- A kill can't load a gun. A hand can.

## 4. Parts: ours first
For every feature on it: `parts.py slot SLOT`, then `parts.py find WORDS`.
- **We've got it, or near enough: use ours,** by our name and our rule, even if you'd have worded it better.
- **It's just the gun's shape** (a bullpup body, a one-piece stock, the Daybreak's open jaws): a `"shape"` in the spec. Nobody can bolt that on and no gun ever rolls it. The card calls it **Part of the gun**, never an attachment.
- **Could another gun have it?** Then it's a real part, not a shape (the player, day 60, on the cell cradle: 'what if a gun rolls it?'). A real part goes in the roller, so other guns can roll it.
- **Built in for good closes that one slot.** Every other open slot still rolls and takes parts as normal.
- **We really haven't:** a new part, and it goes in the roller, the parts list and the shops (or it's custom). It has to be *better* on any gun it goes on, read right on any gun (never "counted in already"; the card adds the gun's own parts up by itself: "With it on: recoil 2"), and have its own reason.
- **One god a gun.** A heretical part belongs to a god, and a gun belongs to one god at the most, built in or rolled. A plague cultist only has Nurgle's; an undivided one can have any god's, but never two on the same gun. The roller and the workbench hold to it.
- One thing that makes the gun itself is enough. Most guns need no new part.

### What makes sense on what
One rule answers "can this part go on this gun": `fits()` in `attachments.py`. The roller, the open slots, the workbench and the audit all ask it, so **never write a second copy.** It works off two lists there:
- **`HOW`**: how each gun's loaded and fired (a cylinder, a lever, a bolt, a pump, a clip, a belt, bursts, slugs, a cord ...). **A new gun that isn't plain magazine-fed: check that its name lands in the right ones.**
- **`NEVER`**: which parts are nonsense on which of those, and why (no silencer on a revolver: the noise gets out round the cylinder). **A new part: ask it of every kind in `HOW`,** and add a line if one's nonsense.
- **`EXCLUDES`**: two parts that can't share a gun (a burst limiter and something that makes the string longer).

**What a las gun eats** (the player, day 60; `pack_for()`, written once):

| The gun | It takes |
|---|---|
| A las gun as it comes | las packs |
| with the hot-shot conversion | hot-shot packs, never las: it's a hellgun now, and takes a hellgun's parts |
| with a cell cradle | las cells (36) |
| with both | hell cells (24) |
| A Hell gun | hot-shot packs; hell cells with a cradle. **Never rolls the conversion** |

## 5. Write the spec, check it, draw it
- Fill the card box by box off `references/where-it-goes.md`. Look first ("A ... platform turned into ..."), then how it shoots. Plain words, short. **No lore.**
- Who carries it: `"who"` is the leagues, `"roles"` is the jobs. Heavy guns, launchers and flamers go by job (heavy gunner, grenadier, flamer ...), or no enemy ever turns up with one. Sniper rifles go by league: there's no sniper job.
- **An Epic** (ancient tech, xenos, one of a kind) goes on no enemy list: no `"who"`, `"who_text": "Almost nobody. A rich enemy, once in a long while"`, `"sellers": "BFAEM"`, 45 to 70 TV, and its own part is Epic too with `"only"` set to the gun's name. The roller hands it out by itself (a rich enemy, or a natural 20 at a market).
- Keep the spec in `drafts/` and commit it, so it's still there if the session dies while he's thinking. Delete it once the gun's in.
- `gun.py check spec.json`, and read the list of near parts it prints.
- `node card.js spec.json out.png`, then look at the picture yourself: anything cut off, wrong or said twice?
- **A new rule with dice in it gets test-fired** before he plays with it: a few strings rolled in the open, then thousands by script, against no armor, flak, carapace and a Space Marine, with and without the part. It shows what's too strong, and he likes seeing it.

## 6. Show him
- Send the card picture, and in the chat write the card out the same way: name, what it's after, the numbers, the open slots, the description, each attachment, best use, who carries it. **Never the rules file's paragraph.**
- Under it, short: what came off the real one, what you picked, and one question.
- He changes something: change that, redraw, show it. Don't "improve" the rest.

## 7. His yes, and only then
1. `gun.py add spec.json`. Read its last lines: it has to turn up *with* its parts, with the slots the card says, on the right people.
2. `gun.py page spec.json index.html` on a fresh copy of the armory book (artifact slug `06388234-729b-4dff-910a-9507bb0e5dde`; read the live one first), check it on a phone screen, and update the artifact.
3. **The new guns page** (slug `540b2b0d-d735-4db1-b1c3-b9296b9af749`) is where he reads a batch: the same card, with a "What changed" box on top of any gun that was fixed. Take the old batch off once he's read it.
4. `python3 -B campaigns/ash-on-ostrava/team-manual/build.py`, then update the team manual's `bench.json` and `crew.json` (slug `d3c370dc-80d2-4fde-a3e4-42bc7e890322`; read its comments first), so it's on the workbench.
5. **`audit.py index.html`** on the copy you're about to put up. Fix what it finds before it goes live; if it's right and the audit's wrong, fix the audit.
6. Go down the table in `references/where-it-goes.md` (Every place it goes) and see it in each one, then do the **Last look** at the bottom on a phone screen.
7. A ruling came out of it? One CALL line in `dm-calls.md`.
8. Commit the files by name and push. Tell him it's in, who gets it, and what it costs. Then ask what's next.

## Changing a rule or a part that's in already
`snap.py save`, change it, `snap.py diff` (only what you meant?), `build.py`, then `audit.py index.html`. Before you cut or swap a block of text, print the whole block: check that every heading that was in the file is still there after.

## Renaming one
`snap.py save before.json`, then `rename.py map.json` (it leaves the book and the old notes alone), then `snap.py diff before.json`. The roller knows some guns by the exact words in their name, so a new name can quietly give one slots it never had. Then the armory page, the workbench and the new guns page.

## Slips so far
He's said to keep this list going: when something goes wrong with a gun, add a line here (what happened, then what to do), and put it in `gun.py check` if a script could've caught it.
- **Made up parts we had** (a front grip, a barrel, a knife): `parts.py` first.
- **Wrote a bonus as "3 throws, not 2"** (the player: what if he can already throw 3?): say what it ADDS, "+1 throw a string", so it still works on top of something else. For parts, guns and classes alike.
- **The book's search was dead for days** ("knife", "belt": nothing came up), because only the chapters got tested after the cards changed shape. After any change to the page, search it too: a common word, a name, a word that's only in a rule. `x.h` is a list; search `x.t` and `x.f`.
- **Pitched a part one of our weapons already had as its own rule** (the reverse switch: the Forge Gate war axe comes back at +1 after a block): `parts.py` only knows parts. Read the weapons' own entries in the catalogue for the same thing too.
- **Said a rule was "the same on all of them" without checking all of them:** look, then say it.
- **Said Brenner's gun would change off the word "Accatran":** there are three of them. Read the person's row before naming their gun.
- **Described a gun off an unpainted model** (Monte Carlo): find the finished picture.
- **The page and the files disagreed** (the Skeleton grip had the melee grip's rule): the files win; fix the page.
- **Half a rule didn't fit** (a tube-fed shotgun has no magazine to change): read the gun's own entry before giving it a rule.
- **A button that opened onto nothing** (55 cards had an empty "Read the rest"), **and a box squashed into eight lines:** the page was tested for errors, not looked at. Open the live card on a phone and tap everything on it.
- **Punch on a card:** it's **AP** everywhere since the gun stats went in (the player's own word, day 60). The script changes it; read the words it couldn't.
- **Asked him whose the Sleeve was when his own words for it were in dm-notes:** search for what the thing *is* ("wrist gun"), not just its name.
- **A slow script stalled him, and a cancel looked like a crash** (the before-and-after snapshot): keep every step under a few seconds, and never sit waiting on one.
- **A test that left out a rule** (wear-down: every 6 shrugged hits cost 10 HP, 10 for power armor), so the plain gun looked worse than it is: list the rules a shot goes through (to hit, chain, recoil, AP against AL, half and shrug, crit, wear-down, reload) and tick them off before showing a number.
- **A beam done as one roll a beat** lost to a plain lasgun: one big hit wastes most of itself. A gun that fires 1,000 rounds a minute is a fast string (Shots 8, no kick) that *looks* like a beam. Test a new gun against the plain one of its kind before he sees it.
- **Parts nobody could see:** guns written without a picture had a scope, a holo sight and a bipod the real ones haven't got, and three folding stocks and grips were missing. Built in means it's in the picture and it doesn't come off.
- **Copied the skin, not the gun:** 51 looks had somebody's paint, tape, cloth or stickers in them. The picture shows one person's gun; the list is every gun of that kind.
- **A picture only shows one side.** The DM took a shell sleeve and a duckbill off a gun because he couldn't see them; they were on the other side. Take something off only if the picture shows it isn't there; otherwise ask.
- **Magazine sizes with the best upgrade on** (a gold mag): use the plain one.
- **Built an unlock into the gun** (the Cronen Osprey's double barrel is something you earn and put on): a game's special attachments and epic versions aren't the gun. Make the plain one, and give the special thing its own part.
- **Offered a hell gun a las cell:** the name says what it eats. A Hell gun takes hot-shot and nothing else, a Kasr gun takes las, all down the list.
- **A real part written as a shape** (the cell cradle, on two guns): the first question for anything new on a gun is whether another gun could have it.
- **Three copies of one rule** (the roller, the open slots and the workbench each had their own "does it fit"): they drifted. One function, and everybody asks it.
- **Las SMGs were filed as bullet guns,** so a Volt could roll AP rounds and a silencer and could never be converted: a gun's kind says its shape, `HOW` says how it works.
- **The spares didn't match the gun** (a converted lasgun carried las packs): anything that changes what a gun eats goes through `pack_for()`.
- **A gun's name read as two guns** ("Hellpistol, built like a revolver, 'Hell Daybreak'"), so the workbench had the wrong slots: build a gun's name with `named()`.
- **Cut a gun's entry out by accident** while rewriting the text above it: check the headings before and after.
- **Guns with numbers and guns without** (258 of ~400 had no Handling, range or aim at all, so the ones that did looked special): every gun gets all eight boxes, a plain 0 included, and `audit.py` checks them against `gunstats.json`.
- **Counted a part twice** (a bullpup's Handling in its box and again in its body; a recoil box with the limiter already in): the boxes are the bare gun. Take everything off it in your head first.
- **Clones** (nine las guns with the same five boxes and only a different name, and descriptions that promised a difference the numbers didn't have): a gun needs one thing it does that the plain one of its kind doesn't, and the box has to say it. Read the words against the boxes: 'through carapace on a solid hit' is Punch 5, whatever the box says.
- **Three layouts in one book:** hidden rules on some cards, rules in the description on others, highlighted blocks on the newest. One format, checked by the audit.
- **Nearly changed half the team's guns by accident:** the manual had every Light hellgun down as an Accatran, so a change to the Accatran would've hit all of them; and Tamsin's Last Word turned out to be the duelling laspistol. Before changing a gun that's in, list whose gun is built on it (`own` in `bench.json`, then the sheet), fix the ones that are down wrong, and tell him about the rest.
