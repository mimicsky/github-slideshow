"""What build.py adds to the profiles: seals and blessings on the gear, and everybody's story by day.
Days 51 on come straight out of world.md's '**Day N:**' notes (the character pass writes those), so the page keeps up by itself.
EARLY = before that, by hand. LIVE = today, by hand as it happens; once world.md has a note for that day, LIVE's is dropped.
NO HIDDEN FACTS. American spelling."""
import re
PURITY = "One use. When the plague, the warp or madness gets at him, that save is rolled twice and the better one counts. Then the seal burns away."
# (person, gun or blade): [(kind, the words on it, who and when, what it does)]
SEALS = {
 ("tamsin", "Vigil"): [
   ("Blessing: Korren's breath", "", "Ferro's rite", "Crits on 17 to 20. Every crit adds 1 heat. At 3 heat he has to vent for a beat; fire anyway and a d20 of 1 to 5 cracks the coil. All he wanted was for Korren, who carried him last, to be remembered."),
   ("Purity seal", "Dread it. Run from it. Destiny arrives all the same.", "On the stock. It guarded the Geller node from day 43, and Ferro gave it back on day 51", PURITY)],
 ("tamsin", "Last Word"): [("Purity seal", "Click, click, click. Check yourself... you got seconds left.", "Under the trigger guard", PURITY)],
 ("tamsin", "Shameholder"): [
   ("Purity seal", "In order to forgive, you must scrape away. In order to forget, you must tear apart the shame within. For this weapon lays that part out to all.", "Brother Kade, Ustrennos. The one before it burned away on the Widow", PURITY),
   ("Honor seal, black wax", "Offered rest by the dark, and refused it.", "Thane, Season One", "A keepsake. It doesn't do anything on a roll.")],
 ("tamsin", "Kasr Holn knife"): [("Purity seal", "To save a life, sometimes you must take one.", "Brother Kade, day 16", PURITY)],
 ("hollis", "Six Bells"): [("Purity seal", "Six rounds. Each one rings for someone.", "On the frame, above the drum. Brother Kade, Ustrennos", PURITY)],
 ("tey", "Hellpistol"): [("Purity seal", "The next shot. Not the last one.", "Along the slide, under the rear sight. Brother Kade, Ustrennos", PURITY)],
 ("tey", "Last Wish"): [("Rite", "", "Ferro, day 59", "No bonus. The first thing she ever heard was Tey's name, and that he was sorry about the bilges.")],
 ("dace", "Promise Holder"): [
   ("Purity seal", "Being a protector is my promise.", "Red wax on the guard. Brother Kade, day 27", PURITY),
   ("Rite", "It is new. It has no memories. Its first impression is the smith's hands. It rings steady.", "Ferro, day 27", "No bonus. That's Ferro's reading of it.")],
 ("brenner", "First Entry"): [("Rite", "I'll look after you. I've read the manual. There isn't one. I'll write one.", "Ferro, day 58, with Brenner there", "No bonus. That's what Brenner said to it, after his name, the date and the time.")],
 ("nessa", "Black Widow"): [("Rite", "", "Ferro, day 58", "No bonus.")],
}
EARLY = {
 "tamsin": [
  (0, "Season One. You take Drachen in chains, and bring the evidence home. Lady Kesh makes you an Interrogator."),
  (13, "You take the collar off Nessa's neck."), (16, "Brother Kade puts his seal on your knife."), (22, "You shoot Joren in the thigh on the run, and take him."),
  (23, "Dannel renounces the garden in front of you. You make him and Joren penitents."), (26, "Dace shows you the sword he's made. You name it Promise Holder."),
  (29, "You say sorry to Varga for her eye, and give her the new one."), (32, "You beat Mira 5 to 2 with knives, and win the shooting too."),
  (33, "Torvane's Mart. The Light drop onto the Spire, hold the vox mast, and take Thask alive at berth 31."), (34, "Crane Yard 6, and the children freed from the cannery. You give the Light their honors in the galley."),
  (35, "You draw them their guns: the first of the schematics."), (42, "You make Dannel and Joren members of the Light."), (47, "Gallowmere: Complex IX, Fourteen, and Kettle Ford by night."),
  (48, "You tell Nessa about your ma and da, and Dag about Cadia."), (49, "The weigh-house on Silo Row. The Governor's taken, and the horns go quiet. Dag comes over to you."),
  (51, "Number Seven, the widow's house. The noon test, against Kesh's word. You cook for the Light."), (52, "You paint the first black lines on their shoulders: Kell, Dace, Varga, Sallow."),
  (53, "Seven farms paid for their grain. The chapels at Saddlehill and Mire Cross. V asks if he can make a difference too."), (54, "V's sworn in. Aldwyn comes for the prisoners."),
  (55, "The Hesk Tender's taken. You pull Dray and Sculley off the Lamps pier."), (56, "The bad flour's burned. Arlo and Orrel join. Raiders hit Fourteen, and lose. Gallowmere's won."),
  (57, "A night and a day at the benches earns you Handy. The pyre for the seventeen."), (58, "You go into the galley fire for Ilse Sallis. Varga pays you the mat. Sculley walks free."),
  (59, "Lew and Wick kneel. You found the Light Protectors, and put Brannoch's pistol in Sculley's hand. Nessa and Morcant pay you the mat. You and Ferro get the turret turning."),
 ],
 "kell": [(0, "He and his six ask to wear the Light's colors."), (19, "Loses to Sorel on the mat, 5 to 3."), (33, "Hurt at the vox mast on Torvane's Mart."), (34, "Honored as MVFW, Most Valuable Frontline Warrior.")],
 "varga": [(17, "Loses her eye."), (29, "Tamsin says sorry, and gives her the shooting eye. \"Family.\""), (34, "Honored as MVSH, Most Valuable Shooter.")],
 "dace": [(26, "Unveils the sword he's made. Tamsin names it Promise Holder. \"Sword brothers.\""), (34, "Named the Protector."), (36, "Given the only square medal: LP, the Light's Pride.")],
 "hollis": [(0, "One of the six who ask to wear the Light's colors."), (19, "Beats Sorel 5 to 4 in the trainee tests.")],
 "brenner": [(0, "One of the six who ask to wear the Light's colors."), (27, "Cracks Haddle's slate."), (34, "Honored as SMVS."), (36, "Tamsin gives him the sheet for his new gun, and tells him he's proud of him. He logs it on a page of its own.")],
 "isk": [(0, "One of the six who ask to wear the Light's colors."), (34, "Honored twice: SMVSH for shooting, MVR for recon.")],
 "tavi": [(0, "One of the six who ask to wear the Light's colors."), (34, "Patched up by Dace at Crane Yard 6.")],
 "morcant": [(0, "One of the six who ask to wear the Light's colors."), (34, "Honored as MVH, Most Valuable Heavy.")],
 "sallow": [(0, "One of the six who ask to wear the Light's colors. Teaches Tamsin field dressing."), (34, "Honored as MVS, Most Valuable Support.")],
 "corvane": [(0, "Kesh takes the penitent's collar off him."), (23, "Ties his own gray cord round Dannel's wrist. \"Now you wear it.\""), (34, "Honored as SMVFW. Kell calls him Lieutenant."), (47, "Badly hurt at Kettle Ford, by a slug under his chest plate.")],
 "nessa": [(13, "Tamsin takes the collar off her neck, and she's in for real."), (25, "Wakes up to a bottle of amasec by her pistol. Tamsin had got past her. \"That doesn't count.\""), (34, "Honored as MVA.")],
 "sorel": [(14, "Merrick gives him to the Light. \"If you took him, I'd miss him.\""), (19, "Beats Kell on the mat, 5 to 3."), (34, "Made a full Light-bringer.")],
 "tey": [(14, "Asks Tamsin for the worst job on his ship, and gets a yes."), (18, "Given his first hellpistol. Brother Kade seals it soon after."), (34, "Made a full Light-bringer.")],
 "mira": [(32, "Knife champion of the Light. Only Tamsin beats her."), (34, "Honored as MVF, Most Valuable Flyer.")],
 "teo": [(33, "His turret pass breaks the swarm at Torvane's Mart: nine down."), (34, "Honored as SMVF.")],
 "ferro": [(27, "Wakes Dace's new sword. \"It rings steady.\""), (34, "Commended. Tamsin promises him that he'll fight next time.")],
 "ollin": [(28, "Joins as Quartermaster, with his da's blessing."), (29, "His da Hollen's got back safe from Hob's people.")],
 "joren": [(22, "Shot in the thigh by Tamsin, and taken."), (23, "Comes up clean under Brother Kade's oil. A penitent."), (31, "His debt to Old Brannick is written off."), (33, "Takes a knife through the lung and a round in the collarbone at the vox mast."), (42, "Made a member of the Light.")],
 "dannel": [(23, "Renounces the garden. Comes up clean, and it stings. Corvane gives him his own cord."), (33, "Goes down at the vox mast, with Dace's shield over him."), (34, "His sister Pell's freed. Honored for the mast."), (42, "Made a member of the Light.")],
 "pim": [(47, "Comes down the reeds with a pitchfork, and takes Nessa's dart in the neck."), (48, "Asked in, and chooses it himself.")],
 "v": [(53, "Comes to the fire at Mire Cross with his pa's gun, ready to fight. \"Can I make a difference too?\""), (54, "Sworn in, just after midnight.")],
 "dag": [(47, "Shot through the thigh at the landing, and wouldn't beg."), (49, "Tamsin has him carried up and mended. That's what wins him over.")],
 "lew": [(55, "Put down on the Hesk Tender's ramp by Corvane. His brother Maddox dies behind him."), (57, "Carries Maddox to the fire himself, and then the other nine, by name.")],
 "wick": [(56, "On the ridge with a rifle, for the raiders. He hits Dace. Tamsin hits his shield twice from six hundred meters.")],
}
LIVE = {60: {
 "tamsin": "All night on the wire with Ferro. Dray tries to run, breaks his only wrist, and fails your test. You walk down the vault doors and have the axe man brought out. His name's Strake, and he breaks. You mean him for Merrick's docks.",
 "ferro": "Works the night through on the turret's wire with Tamsin, touching one end and listening at the other. Carries on alone when Tamsin's called away.",
 "orrel": "Goes for water for two minutes, and Dray breaks his wrist in the hatch. Writes MY FAULT in the box. Tamsin tells him it isn't, takes the slate off him, and puts him on guard: \"Worry about what's in front of you.\" Without the slate, he notices that he can hear somebody breathing.",
 "sallow": "Sets Dray's wrist in the small hours, and keeps him in her last cot. Cuts his bread up very small, and doesn't say who it's for.",
 "nessa": "Up by breakfast, with a strap round her ribs. Of Dray: \"I'd have run, too. I'd have made it, though.\"",
 "wick": "Fetched out in his new plate, to a man who thought he was dead. Strake had spat at him in the vault. \"It's all right. It mostly missed.\" He nearly gets Strake a job with Ollin, by accident.",
 "joren": "Told to bring Wick to be shown \"where I shot him\", and never cracks a smile. \"He might be a bit stiff, sir.\"",
 "dannel": "Holds the vault doors alone, on the new order: one guard there at all times. Tells Strake that Merrick shook his hand.",
 "kell": "The morning rundown, up on the hull, from memory. Takes the new standing order for the guards."}}
US = [('grey','gray'),('Grey','Gray'),('metre','meter'),('armour','armor'),('Armour','Armor'),('colour','color'),('honour','honor'),('Honour','Honor'),('favour','favor'),('labour','labor'),('neighbour','neighbor'),('programme','program'),('realis','realiz'),('recognis','recogniz'),('apologis','apologiz'),('organis','organiz'),('jewell','jewel'),('plough','plow'),('pyjama','pajama'),('centre','center'),('storey','story')]
DROP = re.compile(r"[^.;]*nobody was meant to know[^.;]*[.;]\s*")
def us(t):
    for a, b in US: t = t.replace(a, b)
    return t
def tidy(t):
    t = DROP.sub('', t); t = re.sub(r'\*\*(.+?)\*\*', r'\1', t); t = re.sub(r'\s*\((?:day \d+|the player|told|above|below)[^()]*\)', '', t); t = re.sub(r',? ?~\d{4}(?:-\d{4})?(?: (?:on )?day \d+)?', '', t); t = re.sub(r'\s+', ' ', t).strip(' ;')
    return us(t[:1].upper() + t[1:])
MARK = re.compile(r'\*\*Days? (\d+)(?:-(\d+))?([^*]{0,80}?):?\*\*:?')
def days(block):
    """{day: text} out of one person's lines in world.md"""
    out = {}
    for l in block:
        l = re.split(r'\*\*(?:Voice|Traits|How he talks|How she talks)', l)[0] if re.search(r'\*\*(?:Voice|Traits):', l) else l
        if re.match(r'\s*\*\*(?:How|Traits)', l): continue
        m = list(MARK.finditer(l))
        for i, x in enumerate(m):
            if not l[x.end() - 3:x.end() + 1].count(':'): continue
            tail = x.group(3).strip(' ,'); t = tidy(l[x.end():m[i + 1].start() if i + 1 < len(m) else len(l)])
            if len(t) < 12: continue
            d = int(x.group(2) or x.group(1)); out[d] = (out[d] + ' ' if d in out else '') + (us(tail[:1].upper() + tail[1:]) + ': ' if tail else '') + t
    return out
def story(ids, world):
    L = world.split('\n'); a = next(i for i, l in enumerate(L) if l.startswith('## The Light: who they are')); b = next(i for i in range(a + 1, len(L)) if L[i].startswith('## '))
    blocks, cur = {}, None
    for l in L[a:b]:
        m = re.match(r'- \*\*(?:Lieutenant |Sergeant )?([\w-]+)', l)
        if m: cur = m.group(1).lower().split('-')[0]
        if cur: blocks.setdefault(cur, []).append(l)
    out = {}
    for i in ids:
        d = {n: t for n, t in EARLY.get(i, [])}
        for n, t in days(blocks.get(i, [])).items(): d[n] = t if n not in d or i == 'tamsin' else d[n] + ' ' + t
        for n, who in LIVE.items():
            if i in who and n not in d: d[n] = who[i]
        out[i] = [[n, d[n]] for n in sorted(d, reverse=True)]
    return out
