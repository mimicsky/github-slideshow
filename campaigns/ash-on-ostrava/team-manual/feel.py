"""How everybody on the team feels about everybody else (the player's comment on the manual, day 60: 'a relationship status with everybody on the team': loves, likes,
neutral, doesn't know, rival, dislikes). TAMSIN'S OWN LIST IS THE PLAYER'S WORD: never fill it in or move a name on it for him, and no reasons on it.
Everybody else's is the DM's, off scenes that happened. A name with words says why; 'rest' is where everyone not named goes. NO HIDDEN FACTS. Tamsin is "you".
Change it when something changes between two people, the same day. Rival is friendly unless it says so. Nobody dislikes anybody, as of day 60."""
ORDER = ["love", "like", "rival", "neutral", "dislike", "unknown"]
SQ = "The old squad."
FEEL = {
 "tamsin": {"love": dict.fromkeys("kell tey varga sallow nessa tavi dace corvane mira teo ferro ollin".split(), ""), "neutral": dict.fromkeys("dag lew wick".split(), ""), "rest": "like"},
 "kell": {"love": {"tamsin": "Calls you brother. He sat outside your door the night you shot Harker.", "varga": "Nine years in his squad. She sleeps on his floor now.", "sallow": "Seven years patching his people. He doesn't argue with her either.", "hollis": "Twenty years together.", "brenner": SQ, "isk": SQ, "tavi": "Joined his squad young, and he's still the kid.", "morcant": SQ},
   "like": {"corvane": "Called him Lieutenant once, and meant it.", "dannel": "\"You've already got one of those. He's on the door.\""},
   "neutral": {"dag": "Took him home to his brother, and put the collar back on after.", "lew": "Asked him where the mops were, his first night.", "wick": "Watching how he does.", "orrel": ""}, "rest": "like"},
 "varga": {"love": {"kell": "Nine years. The first real family she had.", "tamsin": "Wants you to come and find her when it gets bad.", "sallow": "Her mom, whatever she says about it.", "hollis": SQ, "brenner": SQ, "tavi": "He talks back. She mostly lets him.", "morcant": "Calls her Cyclops. He split her lip on the mat, too."},
   "rival": {"isk": "Dead level at two hundred meters. They've agreed not to talk about it."},
   "like": {"arlo": "Thirty-one times down on her mat, and thirty-one times up. She's fonder of him than she lets on.", "tey": "Calls him grox calf.", "dace": "Here since the start, the same as her."},
   "neutral": dict.fromkeys("orrel dag lew wick".split(), ""), "rest": "like"},
 "dace": {"love": {"tamsin": "Brother. You took his collar off.", "nessa": "She calls him her little brother, and he lets her.", "v": "Turned up at the forge at seven, because Dace was a hand short."},
   "like": {"wick": "Wick shot him. Dace forgave him, and told him to eat his breakfast.", "corvane": "Cutting a grip cover for his shotlas.", "brenner": "Woke up at the bench with Brenner's jersey round him.", "ferro": "Works the next bench.", "arlo": "Good hands. He's plating the Tender with him.", "dannel": "On the Tender with him too."},
   "neutral": {"dag": "", "lew": "Made his collar, and filed the inside smooth."}, "rest": "like"},
 "sallow": {"love": {"tamsin": "Mothers you worst of all.", "kell": "Seven years patching his squad.", "varga": "One of hers.", "tavi": "Off his cot six hours when he should've been on it.", "morcant": "Finally set that nose.", "hollis": SQ, "brenner": SQ, "isk": SQ},
   "like": {"joren": "Walked out of her medicae against orders. She was furious.", "nessa": "Strapped her ribs for her.", "ollin": "The only one who's noticed she never takes cover."},
   "neutral": dict.fromkeys("orrel dag lew wick".split(), ""), "rest": "like"},
 "corvane": {"love": {"tamsin": "You gave him his third chance. He sleeps on your floor with his sword beside him."},
   "like": {"tey": "Carried him to Sallow when he shot his own leg, and didn't laugh once. They've still got a bet on who draws faster.", "brenner": "Teaching him to fight up close.", "lew": "Spared him, and sat outside his cell with two mugs.", "nessa": "She's made him laugh out loud.", "kell": "Asked him how to give a speech.", "morcant": "Stands a good door."},
   "neutral": dict.fromkeys("orrel dag wick arlo".split(), ""), "rest": "like"},
 "hollis": {"love": {"kell": "Twenty years in his squad.", "morcant": "Held him back from the fire with both arms, and got kicked for it.", "varga": "On Kell's floor with her.", "sallow": SQ, "brenner": SQ, "isk": SQ, "tamsin": "You've promised him his own strike team."},
   "rival": {"tavi": "Best of five, and it's never over. He'd still carry him out of anything."},
   "like": {"v": "Put a hand on the back of his neck when he sat down shaking, and left it there.", "joren": "Has stood a passage with him till midnight."},
   "neutral": dict.fromkeys("dag lew wick orrel".split(), ""), "rest": "like"},
 "brenner": {"love": {"tamsin": "Nobody had ever made him anything before.", "kell": SQ, "varga": SQ, "sallow": SQ, "hollis": SQ, "isk": SQ, "tavi": SQ, "morcant": SQ},
   "like": {"corvane": "\"He told me to keep my hands up.\" He's got the bruise to prove it.", "nessa": "A bit scared of her. He got her needle barrel stuck on his thumb.", "dace": "Put his own jersey round him when he fell asleep at the bench.", "ferro": "Up all night at his bench, and happy to be."},
   "neutral": dict.fromkeys("dag arlo lew".split(), ""), "unknown": {"wick": ""}, "rest": "like"},
 "isk": {"love": {"kell": SQ, "sallow": SQ, "hollis": SQ, "brenner": SQ, "tavi": SQ, "morcant": "They fell out over what Tey should call his pistol. It'll pass."},
   "rival": {"varga": "Very jealous of her. It was a draw, and he wrote that down in very small letters."},
   "like": {"tamsin": "He watches your face. He got up off the bench when your punches stopped being friendly.", "sorel": "They watch the same ridge, even off duty."},
   "neutral": dict.fromkeys("arlo orrel dag lew pim".split(), ""), "unknown": {"wick": ""}, "rest": "like"},
 "tavi": {"love": {"tamsin": "You call him Mini. \"It's kind of good, though.\"", "kell": "Raised him, near enough.", "varga": "\"Who's laughing NOW, Varga?\"", "sallow": SQ, "brenner": SQ, "isk": SQ, "morcant": SQ},
   "rival": {"hollis": "Best of five. He's sure he's ahead."},
   "like": {"nessa": "Yelled \"ASSISTED!\" when somebody helped her with a rep.", "orrel": "Lost to him with his eyes shut, and patted his head from the floor.", "joren": "Beat him at splitting wood. He wants a rematch.", "ferro": "Threw spanners at him to test his shield."},
   "neutral": dict.fromkeys("dag lew".split(), ""), "unknown": {"wick": ""}, "rest": "like"},
 "morcant": {"love": {"tamsin": "He gave you his word on the mat.", "hollis": "Wouldn't let go of him at the fire, however loud he shouted.", "varga": "Cyclops.", "kell": SQ, "sallow": "He can smell his own boots now, thanks to her.", "brenner": SQ, "isk": SQ, "tavi": SQ},
   "like": {"ollin": "Burned his kitchen, and said sorry to him in front of everybody.", "v": "Made room for him at breakfast without a word.", "dag": "\"Didn't stop. Not once. Like him.\"", "arlo": "Rang the bell when the galley went up."},
   "neutral": dict.fromkeys("lew".split(), ""), "unknown": {"wick": ""}, "rest": "like"},
 "nessa": {"love": {"tamsin": "You said family in front of everybody. She got mad, because it's true.", "dace": "Her little brother. She'll say that one out loud."},
   "like": {"varga": "Threw a bread roll at her once, and hit Hollis.", "tey": "Teaching him to be quiet. It's slow going.", "ollin": "Threw his stylus. He's still sad about it.", "sorel": "Stood the vaults with him all night. He told her he likes the frogs.", "pim": "Put a dart in his neck the night they met.", "ferro": "Found a tray on his shelf with her name on it."},
   "neutral": dict.fromkeys("orrel arlo dag lew wick".split(), ""), "rest": "like"},
 "sorel": {"love": {"tey": "Signed on together. He just wants him in one piece."},
   "like": {"tamsin": "He'd come out here to see out his time. You gave him something to do.", "isk": "Another man who'd sooner watch than talk.", "corvane": "Peeled tubers with him when he lost the kitchen vote.", "nessa": "Quiet company on a long watch."},
   "neutral": dict.fromkeys("mira teo joren arlo orrel dag lew".split(), ""), "unknown": {"wick": ""}, "rest": "like"},
 "tey": {"love": {"tamsin": "He named her Last Wish, because the last thing he wished for was you saying yes.", "sorel": "Cried when he got his rifle. He says he didn't."},
   "like": {"corvane": "Carried him to Sallow, held up his plate so he could see his mark, and never laughed.", "v": "Taught him how to fight. Eight rules, and dead serious.", "varga": "Jumpy round her. \"Yes, Sergeant.\"", "kell": "Jumpy round him too. One nod off Kell and he can breathe again.", "arlo": "\"I shot myself in the leg practicing,\" he told him, to help.", "lew": "Let him stand where he'd asked to, by the ash.", "nessa": "She's teaching him to sneak."},
   "neutral": dict.fromkeys("orrel dag".split(), ""), "unknown": {"wick": ""}, "rest": "like"},
 "mira": {"love": {"tamsin": "The only one who's beaten her with a knife. She'll say family now, if you push her."},
   "rival": {"teo": "Argues with him about flying all day. She taught him that turn, she says."},
   "like": {"ollin": "At war with him over onions. You took her side.", "dannel": "Saved him a heel of bread.", "dace": "Wants him to beat the dents out of her bird.", "ferro": "Keeps her bird in the air."},
   "neutral": dict.fromkeys("isk sorel pim v arlo orrel".split(), ""), "unknown": dict.fromkeys("dag lew wick".split(), ""), "rest": "like"},
 "teo": {"love": {"tamsin": "You got down on your knees and scrubbed his deck with him."},
   "rival": {"mira": "Needles her about her turns. When she finally said family: \"Say it louder.\""},
   "like": {"ferro": "He's building him a turret.", "ollin": "Best man to know when there's no stove.", "sallow": "Calls ahead for her before anybody asks him to."},
   "neutral": dict.fromkeys("isk sorel pim v arlo orrel".split(), ""), "unknown": dict.fromkeys("dag lew wick".split(), ""), "rest": "like"},
 "ferro": {"love": {"tamsin": "You ask him how. He is still learning what the word for that is."},
   "like": {"brenner": "Reads the manual. There is not always one.", "dace": "Efficient hands.", "ollin": "Asked him what his ledger wants.", "tavi": "Threw spanners at his shield. It was useful data.", "teo": "Has waited patiently for his guns. Mostly.", "wick": "Spent three hours mending his shield, and did not wish to say that he was losing.", "nessa": "Kept a tray with her name on it."},
   "neutral": dict.fromkeys("joren dannel pim arlo dag lew".split(), ""), "rest": "like"},
 "ollin": {"love": {"tamsin": "You sat him down at the Light's table."},
   "like": {"morcant": "Handed him a brush, and told him to start with the ceiling.", "nessa": "\"That was my stylus.\"", "sallow": "He worries about her. She never takes cover.", "mira": "\"Onions are free flavor, Mira.\"", "v": "Handed over his pa's gun with both hands.", "dace": "Took his word on how to hold a gun."},
   "neutral": dict.fromkeys("arlo orrel dag lew wick".split(), ""), "rest": "like"},
 "joren": {"love": {"dannel": "Every vault door, side by side, since the cells."},
   "like": {"tamsin": "You put a hole in his leg the night you met. He tells everybody.", "wick": "\"I'll pass it on, son.\" And he did.", "sallow": "Walked out on her once. He won't do it twice.", "tavi": "Beat him at splitting wood."},
   "neutral": dict.fromkeys("isk mira teo ferro v arlo orrel dag lew".split(), ""), "rest": "like"},
 "dannel": {"love": {"joren": "Like a big brother, by now.", "tamsin": "You let him want something."},
   "like": {"wick": "Gave him his blanket. He was in one of those cells too.", "mira": "She saved him a heel of bread, and he noticed.", "arlo": "On the Tender with him this morning."},
   "neutral": dict.fromkeys("varga hollis isk morcant teo orrel dag lew".split(), ""), "rest": "like"},
 "pim": {"love": {"tamsin": "You painted him half a line. \"Half's more than I had this morning.\""},
   "rival": {"dag": "He broke his uncle's fingers, and Pim means to beat him at everything. He's also writing his letter for him."},
   "like": {"nessa": "She put a dart in his neck. He goes red about it.", "v": "The other one with half a line."},
   "neutral": dict.fromkeys("isk sorel mira teo ferro joren dannel orrel lew".split(), ""), "unknown": {"wick": ""}, "rest": "like"},
 "v": {"love": {"dace": "He took a round that V says was meant for him.", "tamsin": "His pa said the Imperium throws lives away. You don't."},
   "like": {"tey": "Eight rules. He says them under his breath.", "hollis": "Kept a hand on his neck till he'd stopped shaking.", "morcant": "Made room for him at the table.", "ollin": "Trusts him with his pa's gun.", "arlo": "Told him the boss does the other half of the line."},
   "neutral": {"wick": "\"Not yet.\" He said it kindly.", "lew": "Helped carry his brother.", "isk": "", "mira": "", "teo": "", "joren": "", "dannel": "", "orrel": "", "dag": ""}, "rest": "like"},
 "arlo": {"like": {"varga": "On her mat every morning. She counts, and he gets up.", "tamsin": "You showed him how things are done, and then let him do it.", "dannel": "Worked the Tender with him.", "dace": "Shows him, and then hands him the tool.", "v": "Told him about the half a line.", "dag": "Liked his shovel.", "tey": "Told him about his leg.", "morcant": ""},
   "unknown": dict.fromkeys("mira teo ferro lew wick isk".split(), ""), "rest": "neutral"},
 "orrel": {"like": {"tamsin": "You took his slate away, and he heard somebody breathing.", "tavi": "Put him on the floor with his eyes shut, and said sorry.", "ollin": "Somebody else who counts everything.", "ferro": "Asked him a hard question once, and got a straight answer."},
   "unknown": dict.fromkeys("mira teo lew wick isk sorel".split(), ""), "rest": "neutral"},
 "dag": {"like": {"pim": "He'd unbreak those fingers if he could. He stood the boy's watch, and never said so.", "tamsin": "Trusts what you do, not what you say. So far, that's worked.", "kell": "Took him home to his brother.", "lew": "Showed him how the collar goes on. Took the feet when Lew's arms gave out.", "wick": "Makes him do his bed again.", "arlo": "\"I had one of those. He can come.\"", "morcant": "Shoveled coal beside him.", "orrel": "Laughed out loud when he put Tavi on the floor."},
   "unknown": dict.fromkeys("mira teo isk ollin".split(), ""), "rest": "neutral"},
 "lew": {"like": {"corvane": "Spared him, and sat with him after.", "tamsin": "You killed his brother, and he remembers it. You let him bury him first, and then you let him kneel.", "wick": "Pulled him up off his knees.", "dag": "Took the feet, and didn't say a word.", "tey": "Let him stand by the ash.", "v": "Was careful with his brother.", "kell": "Showed him where the mops were."},
   "neutral": {"dace": "\"It doesn't cut.\"", "sallow": "", "varga": "", "hollis": ""}, "rest": "unknown"},
 "wick": {"like": {"dannel": "Gave him his blanket.", "joren": "Passed it on.", "dace": "Wick shot him, and Dace gave him bread anyway.", "v": "\"That's fair.\" He'd like V to stand next to him one day.", "lew": "Pulled him up.", "dag": "Knows how the beds go."},
   "neutral": {"tamsin": "Still waiting for you to hit him. You haven't.", "kell": "", "varga": "", "sallow": "", "corvane": "", "ferro": "Mended his shield."}, "rest": "unknown"},
}
FEEL["gavin"] = {"like": {"tamsin": "You asked him why. Nobody ever had. Then you made him something.", "ollin": "Wrote his name out, and spelled it right. They share a cabin.", "orrel": "Tried to give him his bunk."}, "neutral": {"kell": "Showed him round."}, "rest": "unknown"}
MET = {"tamsin": ("neutral", ""), "ollin": ("like", "Cried a bit about the tin whistle."), "orrel": ("like", "There were sixteen bunks. He's still trying to make it come out."), "kell": ("neutral", "Showed him round. Told him to mind his elbows."), "hollis": ("neutral", ""), "pim": ("neutral", "Nodded to him in the passage.")}     # who's met GAVIN (day 60); everyone else doesn't know him yet. Move a name when it changes
for _i in FEEL:
    if _i != "gavin": _b, _w = MET.get(_i, ("unknown", "")); FEEL[_i].setdefault(_b, {})["gavin"] = _w
def feel(i, ids):
    f = FEEL[i]; out = {k: dict(f.get(k, {})) for k in ORDER}; seen = [n for k in ORDER for n in out[k]]
    assert len(seen) == len(set(seen)) and i not in seen and set(seen) <= set(ids), (i, [n for n in seen if seen.count(n) > 1 or n not in ids or n == i])
    for n in ids:
        if n != i and n not in seen: out[f['rest']][n] = ""
    return [[k, [[n, out[k][n]] for n in ids if n in out[k]]] for k in ORDER if out[k]]
if __name__ == '__main__':
    import json; ids = [p['id'] for p in json.load(open(__file__.replace('feel.py', 'crew.json')))['crew']]
    for i in ids: r = feel(i, ids); print(i, sum(len(x[1]) for x in r), {k: len(v) for k, v in r})
    print('on file:', len(FEEL), 'missing', set(ids) - set(FEEL))
