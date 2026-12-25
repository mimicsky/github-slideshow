import json
F="font-family: 'Barlow', 'Helvetica Neue', Arial, sans-serif"
H="font-family: 'Barlow Condensed', 'Arial Narrow', Arial, sans-serif"
def chip(n,note=''):
    s=f' <span style="color: #a9adb2; font-weight: 400">{note}</span>' if note else ''
    return f'<span style="display: inline-block; padding: 4px 9px; border-radius: 4px; background: #2b2f34; color: #f0ece2; font-size: 15px; line-height: 1.3">{n}{s}</span>'
def free(n,label='free'):
    return ''.join(f'<span style="display: inline-block; padding: 3px 9px; border-radius: 4px; border: 1px dashed #7fd6a4; color: #9be8bb; font-size: 15px; line-height: 1.3; font-weight: 600">{label}</span>' for _ in range(n))
def room(name,sub,body='',kind='',span=False):
    bg={'free':'#13231b','full':'#2a1d17','dim':'#121416'}.get(kind,'#1a1d21'); bd={'free':'#3f7d5a','full':'#a5683f','dim':'#26292d'}.get(kind,'#3a3f45')
    sc={'free':'#9be8bb','full':'#f0b184'}.get(kind,'#b4b8bd'); g='grid-column: 1 / -1; ' if span else ''
    b=f'\n<div style="display: flex; flex-wrap: wrap; gap: 6px">{body}</div>' if body else ''
    return f'''<div style="{g}box-sizing: border-box; min-width: 0; padding: 12px; border: 1px solid {bd}; border-radius: 6px; background: {bg}; display: flex; flex-direction: column; gap: 8px">
<div><h3 style="margin: 0; {H}; font-size: 21px; line-height: 1.15; font-weight: 600; color: #f0ece2">{name}</h3>
<p style="margin: 2px 0 0; font-size: 14px; line-height: 1.35; color: {sc}">{sub}</p></div>{b}
</div>'''
def row(*r): return '\n'.join(r)
C=chip
bunk=['Dace','Brenner','Isk','Tavi','Morcant','Sallow','Nessa','Joren','Dannel','Pim','V','Arlo','Orrel','Dag','Lew Stroud','Wick']
assert len(bunk)==16
upper=row(
 '<div style="grid-column: 1 / -1; padding: 0 18%">'+room('Bridge','No beds',kind='dim')+'</div>',
 room('Briefing room','No beds',kind='dim'),
 room('Your cabin','1 bed and 2 mats, all taken',C('Tamsin')+C('Tey')+C('Corvane')),
 '<div style="min-width: 0; display: flex; flex-direction: column; gap: 10px">'+row(
  room("Kell's cabin",'1 bed and 2 mats, all taken',C('Kell')+C('Varga')+C('Hollis')),
  room("Varga's cabin",'5 cots, all taken. Varga gave it up on day 47',C('Seraphine')+C('4 astropaths')),
  room('Spare cabin','1 bed, Ilse\'s. Empty tonight',C('Ilse Sallis','in the medicae tonight')))+'</div>',
 room('Bunk room','16 bunks, all taken',''.join(C(n) for n in bunk),'full'),
 room('Galley','No beds. Stove still broken',kind='dim',span=True),
 room('Armory','No beds',kind='dim'),
 room('Medicae','6 cots: 4 free tonight, 6 free after first light',C('Hal Wellan','goes home')+C('Ilse Sallis','tonight only')+free(4),'free'),
 room('Shrine','No beds',kind='dim'),
 room('Mat','No beds',kind='dim'),
 room("Ollin's cabin",'2 bunks: 1 free from tomorrow',C('Ollin')+C('Sculley','tonight only'),'free'),
 room('Stair down','To the lower deck',kind='dim'),
 room('Hold','No beds. Room on the deck for cots, between the containers and the range',kind='dim',span=True),
 room('Hangar','3 beds next to the Valk, all taken. Room for about 40 with the Valk out',C('Mira')+C('Teo')+C('Sorel'),span=True),
 room('Engines','No beds',kind='dim',span=True))
lower=row(
 room("Dace's forge",'No beds. He falls asleep there anyway',kind='dim'),
 room("Ferro's workshop",'1 cot, taken',C('Ferro')),
 room('Cell 1','Holds 5: 3 free',C('Brix')+C('Clem Sedge')+free(3),'free'),
 room('Cell 2','Holds 4: 3 free',C('Dray')+free(3),'free'))
def openrow(n,where,note):
    return f'''<li style="display: flex; gap: 14px; align-items: flex-start; padding: 12px 0; border-top: 1px solid #2f3338">
<span style="flex: 0 0 34px; {H}; font-size: 34px; line-height: 1; font-weight: 700; color: #9be8bb">{n}</span>
<span style="min-width: 0; font-size: 17px; line-height: 1.4"><strong style="font-weight: 600; color: #f0ece2">{where}</strong><br><span style="color: #b9bdc2">{note}</span></span></li>'''
opens=row(
 openrow(3,'Cell 1','With Brix and Clem.'),
 openrow(4,'Medicae cots','Next to Hal and Ilse tonight. All 6 are free after first light.'),
 openrow(1,"Ollin's spare bunk",'From tomorrow, once Sculley goes home.'),
 openrow(3,'Cell 2','With Dray.'),
 openrow(40,'Hangar floor','Only with the Valk out, and you\'d need the beds.'),
 openrow(0,'Bunk room','Full, but everybody has a bed now. Lew and Wick are in here.'))
hull='box-sizing: border-box; padding: 12px; border: 3px solid #878d94; background: #0f1113; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; align-items: stretch'
html=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Who sleeps where on the Bright Light</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;600&amp;family=Barlow+Condensed:wght@600;700&amp;display=swap">
<style>
body{{margin:0}}
a{{color:#c9b98f}}a:hover{{color:#f1e8d2}}
</style>
</helmet>
<div style="min-height: 100%; box-sizing: border-box; background: #0b0c0d; color: #f0ece2; {F}">
<div style="max-width: 1180px; margin: 0 auto; box-sizing: border-box; padding: 28px 16px 40px; display: flex; flex-direction: column; gap: 28px">
<header>
<h1 style="margin: 0; {H}; font-size: 44px; line-height: 1.05; font-weight: 700; color: #f0ece2">The Bright Light: who sleeps where</h1>
<p style="margin: 8px 0 0; font-size: 17px; line-height: 1.45; color: #b9bdc2">Day 59, about 0250. 38 people aboard. She's comfortable with 22, and packed at 34.</p>
</header>
<div style="display: flex; flex-wrap: wrap; gap: 28px; align-items: flex-start">
<section style="flex: 1 1 320px; min-width: 0">
<h2 style="margin: 0 0 8px; {H}; font-size: 28px; line-height: 1.1; font-weight: 700; color: #c9b98f">Open beds</h2>
<ul style="list-style: none; margin: 0; padding: 0; border-bottom: 1px solid #2f3338">
{opens}
</ul>
<h2 style="margin: 24px 0 8px; {H}; font-size: 28px; line-height: 1.1; font-weight: 700; color: #c9b98f">Off the ship, in the vaults</h2>
<div style="display: flex; flex-wrap: wrap; gap: 6px">{C('The hellgun man')}{C('4 raiders')}{C('The believer')}</div>
<p style="margin: 10px 0 0; font-size: 16px; line-height: 1.45; color: #b9bdc2">That's 6 more to fit in if they lift with us on day 60. There are 6 places left in the cells.</p>
</section>
<section style="flex: 2 1 480px; min-width: 0; display: flex; flex-direction: column; gap: 24px">
<div>
<h2 style="margin: 0 0 8px; {H}; font-size: 28px; line-height: 1.1; font-weight: 700; color: #c9b98f">Upper deck, nose at the top</h2>
<div style="{hull}; padding-top: 28px; border-radius: 50% 50% 20px 20px / 96px 96px 20px 20px">
{upper}
</div>
</div>
<div>
<h2 style="margin: 0 0 8px; {H}; font-size: 28px; line-height: 1.1; font-weight: 700; color: #c9b98f">Lower deck, under the hold</h2>
<div style="{hull}; border-radius: 20px">
{lower}
</div>
</div>
</section>
</div>
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1280,"height":HEIGHT}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
open('Main.dc.html','w').write(html.replace('HEIGHT','1860')); open('/tmp/claude-0/s/728143830395/scratchpad/shipmap/test.html','w').write(html.replace('<x-dc>','').replace('</x-dc>','').replace('<script src="./support.js"></script>','<meta name="viewport" content="width=device-width, initial-scale=1">'))
