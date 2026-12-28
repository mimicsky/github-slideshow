---
name: new-gun
description: The checklist for making or fixing a gun (or a blade, or an attachment) in the Ash on Ostrava armory. It looks at the real one's picture, checks what we already have, picks parts off our own list before making new ones, drafts it on the armory book's own card, waits for the player's yes, then puts it everywhere it has to go (catalogue, parts list, roller, enemies, shops, workbench, armory page) with a script that tests it. Use it EVERY time the player names a gun from a game ("now do the Sturm", "B-7 pistol", a screenshot of a gun with nothing else said), asks for a new weapon, attachment or schematic for the lists, says one of ours looks or works wrong ("Crimson needs a knife"), or says "good" to a draft. Use it for a small fix too: a one-word change still has to reach every list.
---

# New gun (Ash on Ostrava)

Day 60 is why this exists. In one evening the DM drafted in the wrong format, invented parts we already had, sawed up a hellgun to make a hellpistol, put a heat sink on a gun whose heat's in the backpack, and built five bullpups with the magazine in front. Every one of those was a look-up that didn't happen. The player catches them by asking *does that make sense as a machine?* and *don't we already have that?* So ask both first.

Do one gun at a time, in this order. Scripts are in `scripts/`; a filled-in spec is `assets/example.json`.

## 1. Have we got it already?
- `parts.py gun NAME`, once by the game's name and once by ours. It's in: show him the card it has and ask what he wants changed. Don't draft a second one.
- Somebody in the Light carries it (grep the campaign sheet)? Say so; a change is a change to their gun.

## 2. Look at the real one
- **His picture first.** No picture: Destinypedia and Halopedia open from here (their pictures are on destiny.wiki.gallery and halo.wiki.gallery). For any other game, ask him for one; don't describe a gun you haven't seen.
- Write down, off the picture: **how it's fed** (magazine, drum, belt box, loose), **where the magazine is** (behind the grip = a bullpup), **front grip? blade? long or short barrel? stock and grip in one piece?**, then the colors and the odd bits.
- Search the web for what it *does*. Say which facts are sourced; anything you made up, say that too.
- Lights, lasers and sights in a picture are add-ons. Leave their slots open unless he says otherwise.

## 3. Does it make sense as a machine?
- What did somebody start from? "A hellpistol platform turned into...", and it has to be the nearest thing: nobody saws up a rifle to get a pistol they could have modded.
- **The bullet does the damage and the punch;** the gun does everything else, and every bonus needs a reason you could point at (heavy barrel: less kick; short barrel: worse past ~35 m).
- The ammo names the family: **Ironside** stub, **Magnum** heavy stub, **Solid** auto, **Rampart** heavy auto, **Kasr** las, **Hell** hot-shot. `gun.py check` knows the numbers.
- Where's the heat? A backpack-fed gun's heat is in the pack, not the gun.
- A kill can't load a gun. A hand can.

## 4. Parts: ours first
For every feature on it: `parts.py slot SLOT`, then `parts.py find WORDS`.
- **We've got it, or near enough: use ours,** by our name and our rule, even if you'd have worded it better.
- **It's just the gun's shape** (a bullpup body, a one-piece stock): a `"shape"` in the spec. Nobody can bolt that on, so it isn't in the roller.
- **We really haven't:** a new part, and it goes in the roller, the parts list and the shops (or it's custom). It has to be *better* on any gun it goes on, read right on any gun (never "counted in already"; the gun's Kick box says "3, 2 with the grip"), and have its own reason.
- One thing that makes the gun itself is enough. Most guns need no new part.

## 5. Write the spec, check it, draw it
- Look first ("A ... platform turned into ..."), then how it shoots. Plain words, short. **No lore.**
- Who carries it: `"who"` is the leagues, `"roles"` is the jobs. Heavy guns, launchers, sniper rifles and flamers go by job (heavy gunner, grenadier, sniper ...), or no enemy ever turns up with one.
- Keep the spec in `drafts/` and commit it, so it's still there if the session dies while he's thinking. Delete it once the gun's in.
- `gun.py check spec.json`, and read the list of near parts it prints.
- `node card.js spec.json out.png`, then look at the picture yourself: anything cut off, wrong or said twice?

## 6. Show him
- Send the card picture, and in the chat write the card out the same way: name, what it's after, the numbers, the open slots, the description, each attachment, best use, who carries it. **Never the rules file's paragraph.**
- Under it, short: what came off the real one, what you picked, and one question.
- He changes something: change that, redraw, show it. Don't "improve" the rest.

## 7. His yes, and only then
1. `gun.py add spec.json`. Read its last lines: it has to turn up *with* its parts, with the slots the card says, on the right people.
2. `gun.py page spec.json index.html` on a fresh copy of the armory book (artifact slug `06388234-729b-4dff-910a-9507bb0e5dde`; read the live one first), check it on a phone screen, and update the artifact.
3. **The new guns page** (slug `540b2b0d-d735-4db1-b1c3-b9296b9af749`) is where he reads a batch: the same card, with a "What changed" box on top of any gun that was fixed. Take the old batch off once he's read it.
4. `python3 -B campaigns/ash-on-ostrava/team-manual/build.py`, then update the team manual's `bench.json` and `crew.json` (slug `d3c370dc-80d2-4fde-a3e4-42bc7e890322`; read its comments first), so it's on the workbench.
5. The part's own line in catalogue `attachments.md` ("Comes on the ...") names the new gun too.
6. A ruling came out of it? One CALL line in `dm-calls.md`.
7. Commit the files by name and push. Tell him it's in, who gets it, and what it costs. Then ask what's next.
