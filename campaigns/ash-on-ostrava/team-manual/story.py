"""What build.py adds to the profiles: seals and blessings on the gear, everybody's life right now and what they want,
the bar for Light-bringer, and the 'go check out' names. All by hand. NO HIDDEN FACTS. American spelling. Tamsin is "you".
LIFE is one short update a person, REWRITTEN when something changes them (not a list of days: the player, day 60).
NEW = whose page has changed since the last time: set it at every update."""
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
BAR = {"STR": 30, "DEX": 30}
CLOSE = ["arlo", "wick", "lew", "v", "dannel", "pim", "orrel", "dag"]
NEW = ["tey", "brenner", "nessa", "morcant", "sallow", "ferro", "v", "wick", "lew", "dag", "orrel"]
# id: (their life right now, what they want)
LIFE = {
 "tamsin": ("You came to Gallowmere to root out a garden, and you did it. Now you're putting people back together: a river police on the quay, two new penitents on their knees, a pier master with Brannoch's pistol. You carry Cadia, and you don't talk about it much. The nights before you leave have gone on benches, mats and hulls.",
   "To be something, the way that officer said. To stand for what's right, and to build a Light that people can make themselves new in. And to answer to Kesh's face for the noon test."),
 "kell": ("He's your lieutenant now, and three lines sit heavier than two did. He runs the watches, the training and the morning rundown, and he shares his cabin floor with Varga and Hollis. He's got reading glasses, and he'd like that kept quiet. He sat outside your door the night you shot Seth Harker, so you wouldn't be on your own.",
   "To get everybody home. He thinks you should have ranks before you have ships. He worries about you more than he says, and he doesn't want you carrying it by yourself."),
 "varga": ("Healed up, and a sergeant. She gave her cabin to the astropaths and never mentioned it. She's got Arlo on the mat every morning, and she's fonder of him than she lets on. She's dead level with Isk at two hundred meters, and they've agreed not to talk about it.",
   "To be a rifle and nothing less. For a while she was scared the eye had taken that from her. And for you to come and find her when it gets bad, instead of picking a fight first."),
 "dace": ("Both arms back, and the galley stove's had him beaten for two days. He's the smith, the shield, and the one V follows about. He forgave Wick for shooting him, and told him to eat his breakfast. The two new collars are his work, and he filed the insides smooth because his own used to cut him.",
   "To melt those collars down one day, and make them into something good. He held a door for a man who broke his promise. Now he holds them for people who keep theirs: you, and the family."),
 "sallow": ("For the first time in weeks her beds were empty, and she didn't know what to do with herself. So she stripped them, scrubbed them, and made them up again. She's got Nessa, Morcant and Dray in there now. She never takes cover when she's working on somebody, and Ollin's noticed.",
   "Somebody to look after. For the people she's patched to stay patched. She'd never ask for it, but she likes being needed."),
 "corvane": ("He sleeps on your cabin floor with his sword beside him, and rolls his mat up with string. He told Lew Stroud the truth about why he'd spared him: there wasn't a why. He's teaching Brenner to fight close.",
   "To make things right, once. He knows what the first door feels like, so he goes looking for the ones who are standing at theirs."),
 "hollis": ("The steady one. He held Morcant back from the fire with both arms, and got kicked for it, and then he shouted him through his bout. He's on Kell's floor now, and very glad of it. He's watching the trainees, and working out who he'd pick.",
   "His own strike team. You've promised him one, and he won't rush it: he wants to watch a few of them first."),
 "brenner": ("His gun's got a name, First Entry, and his log's got a second line on a page that only ever had one. He's writing up the whole of Gallowmere so you can take it to Kesh. Corvane's started teaching him to fight close, and he's got the bruise to show for it.",
   "To be some use at the front, beside Corvane. For you to stay proud of him. And a servo-skull, one day."),
 "isk": ("Quiet, devout, and level with Varga at last. He watches faces the way he watches windows, and he saw it before anybody when your punches stopped being friendly.",
   "To beat Varga, just the once. To have Patience's spirit read. And when you told Hollis he'd have a ship someday, he took his eye off the scope: he's got a dream in there that he hasn't said yet."),
 "tavi": ("Still the kid brother, and still the loudest. He says the right thing now and then, very quietly, and then he covers it up with a joke. He helped you cut the charges for the collars, and he didn't chatter once.",
   "A seal for Tiny, the same as the big guns get. Something big to blow up. And never to be the one who lets the others down."),
 "morcant": ("The fire nearly broke him. He'd left Ilse in the larder, and he could still hear her knocking. He said it out loud on the mat, and he gave his word: when somebody grabs hold of him, he stops. He's got a straight nose, he can smell his own boots, and he's singing again.",
   "To keep everybody safe without running straight into it. A long seal for Doorknocker. And seconds."),
 "nessa": ("She's got Black Widow, and a strap round her ribs. She told you the truth: she's never been good in a fight, only good at not being seen. She let you say \"family\" in front of everybody, and she got mad because it was true.",
   "To be able to fight when they turn round. She's asked you to show her: \"Again.\" She wants to keep this family, and she'd sooner be stabbed than say so."),
 "sorel": ("He named his rifle Thaw, for the ones the ice keeps till spring. He goes quietly along, tracking, mending roofs, and carrying the sick. He'd taken a station posting to see out his time, and he ended up here.",
   "For everybody to get found. A back to the wall, a door in view, and Tey in one piece."),
 "tey": ("He sleeps on your floor. He lost a pistol, turned the ship out for it, and got it back rebuilt, by you. She's called Last Wish, because the last thing he ever wished for was for you to say yes. He took Ilse Sallis the last slice of pie, and sat down on the floor with her.",
   "He says he hasn't wished for anything since. He wants to be the man who goes toward trouble, not the one who signs a pass and goes back to his chair."),
 "mira": ("She's flown every hour of this, and the Valk's got dents to show for it. She took Hal Wellan home and walked him right to his gate. She'll say family now, if you push her.",
   "Rockets. A new Valkyrie with real ground-attack guns. To be a proper fighter pilot at last, and to have Dace beat the dents out."),
 "teo": ("Bored with a grounded ship, starved without a stove, and still cracking jokes. The turret was his, and he's been waiting for it.",
   "Guns on the Bright Light, big ones. You've promised him enough to be the angel of death from above. And a hot breakfast."),
 "ferro": ("Two days alone on the hull, till you turned up. He'd told Kell he'd manage it, and he's made a note that he ought to have asked. Then he did ask. Sculley took him for a priest and wanted a blessing, so he blessed his hat.",
   "To be asked how, not told why. To fight beside you on the ground, as you promised. And, quietly, to understand people as well as he does machines."),
 "ollin": ("He knows where everything is, and he's up longest. He keeps a box marked BEFORE on the top shelf, with a drawing of a dog in it. The galley's his kitchen now, and Morcant's said sorry for it.",
   "For it all to come out even. To make his da proud. A void shield for the ship, and a stove that works."),
 "joren": ("He's on the vault doors by night, with Dannel. His mam gets his pay, and Kesh has said yes to a place for her at the Rest. He'll slap his own thigh and tell anybody that you put a hole in it the night you met.",
   "To see his mam. He says he's no soldier, and he means it: he wants a job, a bunk, and to do them right."),
 "dannel": ("He holds the vault doors at night, and he gave his blanket to Wick. He sleeps now, mostly, and people say good morning to him. Kesh has said yes to Pell: a place at the Rest, and a job.",
   "To be a Light-bringer, and to stand with them, like he did at the mast. He told you himself, shaking, and he doesn't want it handed to him."),
 "pim": ("Seventeen, home from the Row with everything he owns, which is mostly a spoon. He's writing Dag's letter for him, in big careful letters, though Dag once broke his uncle's fingers.",
   "To hold a gun and be trusted with it. To be more than Kettle Ford made him. And to get his full line."),
 "v": ("He dreams about the flash off Wick's rifle. He told Wick to his face that he won't stand next to him yet, and he told him kindly. He's turned into somebody who says it, even when he's shaking. He's at the forge with Dace whenever he can be.",
   "To make a difference, the way he asked you at the fire. A kit of his own, if he makes Light-bringer. And to stop seeing that flash."),
 "arlo": ("On Varga's mat every morning. He went down thirty-one times, and got up thirty-one times. He gave up slaught for good. He's quiet, he's polite, and the dead don't bother him.",
   "To learn how things are done, and to have it be him that did it, and not something he took."),
 "orrel": ("He was gone two minutes for water, and Dray broke his wrist. He wrote MY FAULT on his slate. You took the slate off him and told him to worry about what's in front of him, and he heard somebody breathing. He's on guard at the medicae.",
   "To do something, for once, and not only write it down. He'd also quite like his slate back."),
 "dag": ("He went back to his brother's door after nine years and said all the names. Mattias said he'd have to think, and noticed his neck was bare. When he wants to hit somebody now, he puts his hand on the collar, and it stops him. He's looking after Lew and Wick, and he makes them do their beds again.",
   "To be free of the fist. To hear from Mattias. And to have the Tollys paid."),
 "lew": ("He buried his brother and nine more, and then he knelt. He asks where the mops are. He's got a chainsword that he hates the sound of, a set of plate that nobody's ever died in, and he's promised to clean it every night.",
   "To go in first, so that if it goes wrong, it's only him. And to earn a name for that sword."),
 "wick": ("Nobody hits him here, and he keeps waiting for it. He told Dace and V himself that it was him with the rifle. Strake turned out to have been looking after him all along. His helmet's nearly always crooked.",
   "To be on the same side of the ramp as whoever he came with. For V to stand next to him, one day."),
}
