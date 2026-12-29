#!/usr/bin/env python3
"""One gun, one spec file (assets/example.json), every place it has to go.
  gun.py check spec.json              what's wrong with the draft, before he sees it
  gun.py card  spec.json              the card's data (card.js draws it)
  gun.py add   spec.json              AFTER HIS YES: catalogue, parts list, roller, enemies, shops, workbench; then tests it
  gun.py page  spec.json index.html   puts the gun and its new parts into a downloaded copy of the armory book
A gun we've already got is fixed in place; a new one is added."""
import json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), *[os.pardir] * 4)) + '/'; sys.dont_write_bytecode = True
sys.path.insert(0, R + 'wh40k_gear'); import attachments as A, gunstats as GS
W = R + 'wh40k_gear/'; CAT = W + 'catalogue/'; TM = R + 'campaigns/ash-on-ostrava/team-manual/'
rd = lambda f: open(f, encoding='utf-8').read()
def wr(f, t): open(f, 'w', encoding='utf-8').write(t)
RAR = {'Common': 'C', 'Uncommon': 'U', 'Rare': 'R', 'Epic': 'X'}; WHO = {'cultist': 'cultists', 'raider': 'raiders', 'pirate': 'pirates', 'traitor': 'traitors', 'traitor_elite': 'elites'}
FAM = {'Ironside': ('2d6 + 2', '1', 'stub'), 'Magnum': ('2d6 + 5', '2', 'heavy stub'), 'Solid': ('2d6 + 3', '4', 'auto'), 'Rampart': ('2d6 + 5', '5', 'heavy auto'), 'Kasr': ('2d6 + 3', '3', 'las'), 'Hell': ('2d6 + 5', '6', 'hot-shot')}
FITS = {'smg': 'SMGs', 'sr': 'autoguns and stub rifles', 'sp': 'stub pistols', 'sg': 'shotguns', 'lr': 'las rifles', 'lp': 'las pistols', 'hs': 'heavy belt stubbers', 'gl': 'grenade launchers', 'bp': 'bolt pistols', 'br': 'boltguns', 'nr': 'needle rifles', 'np': 'needle pistols', 'pp': 'plasma pistols', 'pg': 'plasma guns', 'mg': 'meltaguns', 'fl': 'flamers', 'hf': 'hand flamers'}
ROUND = {'Ironside': 'Stub', 'Solid': 'Auto', 'Magnum': 'Heavy stub', 'Rampart': 'Heavy auto', 'Siege': 'Heavy belt', 'Breach': 'Shells', 'Kasr': 'Las', 'Hell': 'Hot-shot', 'Throne': 'Bolt', 'Sol': 'Plasma', 'Bastion': ('Grenade', 'Missile'), 'Cinder': '', 'Hunter': '', 'Asp': '', "Bone'ead": ''}
def load(p):
    g = json.load(open(p, encoding='utf-8')); g['new'] = []; g['perm'] = []
    for q in g['parts']:
        if isinstance(q, str): g['perm'].append(q); assert q in A.ROW, f'no part called {q}: parts.py find'
        elif q.get('shape'): g['perm'].append((q['name'], q['slot'], q['rule']))          # the gun's own shape (a bullpup body): not a part anybody can bolt on
        else:
            g['new'].append(q); g['perm'].append(q['key'])
            if q['key'] not in A.ROW:
                x = (q['key'], q['name'], RAR[q['rarity']], q['slot'], set(q['fits']), q.get('only'), None, 1 if q.get('custom') else 0, q['rule'], ''); A.A.append(x); A.ROW[q['key']] = x
    A.PERMANENT[g['name']] = g['perm']; return g
def words(t):
    for a, b in ((r'([+-]\d) aimed\b(?! shots)', r'\1 on aimed shots'), (r'([+-]\d) hip/snap(?: shots)?', r'\1 on hip and snap shots'), (r'([+-]\d) (hip|long) shots', r'\1 on \2 shots'), (r'([+-]\d) hip\b(?! snap| shots|,)', r'\1 on hip shots'), (r'([+-]\d) quick-draw\b', r'\1 on quick-draws'), (r'\bPunch ([+-]?\d)\b', r'AP \1')): t = re.sub(a, b, t)
    t = t.replace('armour', 'armor'); return t[0].upper() + t[1:].rstrip('.') + '.'
def built(g):
    o = []
    for k in g['perm']:
        n, sl, ru = (A.ROW[k][1], A.ROW[k][3], A.ROW[k][8]) if isinstance(k, str) else k; m = re.match(r'HERETICAL \((\w+)\)\. ', ru); o.append([n, A.SLOTNAME.get(sl, sl), words(ru[m.end():] if m else ru), m[1] if m else '', 0 if isinstance(k, str) else 1])   # the last one: 1 = the gun's own shape, not a part
    return o
BOX = ['AP', 'Damage', 'Accuracy', 'Handling', 'Range', 'Recoil', 'Shots', 'Magazine']     # the player, day 60: every gun has all eight, for the gun with nothing on it
def exists(g): return next((f for f in os.listdir(CAT) if f"**{g['pattern']}**" in rd(CAT + f)), None)
def card(g):
    sl = [A.SLOTNAME.get(s, s) for s in A.open_slots(g['pattern'])]; sl = [s[0].upper() + s[1:] if i == 0 else s for i, s in enumerate(sl)]
    who = g.get('who_text') or ', '.join(WHO[w] for w in g['who'])
    return dict(n=g['name'], c=g['chapter'], r=g['rarity'], p=round(g['tv'] * 100), s=g['s'], y=GS.withon(g['s'], built(g)), d=g['look'], h=[['How it shoots', g['how']]] if g.get('how') else [], a=g['after'] + (', ' + g['game'] if g['game'] else ''), u=g['use'].rstrip('.'), w=who[0].upper() + who[1:], sl=[len(sl), ', '.join(sl) or 'None'], b=built(g), k=g['kind'])
def check(g):
    bad = []; s = dict(g['s']); f = exists(g); allc = ''.join(rd(CAT + x) for x in os.listdir(CAT))
    print(('FIXING' if f else 'NEW:') + f" {g['pattern']}" + (f' in {f}' if f else ''))
    if not f and re.search(r'after (the )?' + re.escape(g['after']) + r' in', allc): bad.append(f"we already have a gun after the {g['after']}: parts.py gun")
    if ' platform' not in g['look']: bad.append("the look should start 'A ... platform turned into ...'")
    fam = FAM.get(g['name'].split()[0])
    if fam and not g.get('punch_ok') and not re.search('laspistol|autopistol|stub rifle', g['kind'].lower()) and ' or ' not in s['Damage'] and (s['Damage'], s['AP'].split(',')[0]) != fam[:2]: bad.append(f"{g['name'].split()[0]} guns are {fam[2]}: damage {fam[0]}, AP {fam[1]}; the card says {s['Damage']}, {s['AP']}")
    # the card's format (references/where-it-goes.md)
    if [x[0] for x in g['s']] != BOX: sys.exit(f"the boxes are {', '.join(BOX)}, in that order; this has {[x[0] for x in g['s']]}")
    if not re.match(r'0$|[+-]\d+ HP$|a blast|none', s['Accuracy']) or not re.match(r'0$|[+-]\d$|on a mount', s['Handling']) or not re.match(r'\d+ m', s['Range']): bad.append("Accuracy reads '+1 HP' or '0', Handling '-1' or '0', Range '60 m'")
    if (m := re.match(r'([+-]\d+)', s['Accuracy'])) and not -2 <= int(m[1]) <= (10 if s['Shots'] == '1' else 3): bad.append('Accuracy runs from -2 to +3 (up to +10 on a rifle that fires one shot a beat)')
    if m := re.search(r'Handling [+-]?\d|-\d (?:on shots )?(?:only )?past|no -2 until|[+-]\d on (?:single )?aimed shots(?! (?:with|braced|until))', g['look'] + ' ' + g['how']): bad.append(f"'{m[0]}' in the words: that's a box now. Say why it's like that, not the number")
    if ' with ' in s['Recoil']: bad.append('Recoil is the bare gun; the card works out what its parts make of it')
    if not re.match(r'\d+ [A-Z]', s.get('Magazine', '')): bad.append(f"Magazine says how many and of what ('12 Heavy stub'), not '{s.get('Magazine')}'")
    if re.search(r'string|AP', s.get('Shots', '') + s.get('AP', '')): bad.append('Shots and AP are bare numbers')
    d = g['look'] + ' ' + g['how']; m = re.search(r'\bPunch \d|\b(armour|grey|colour|centre|calibre|metre)\w*|\btactical\b|perfect for', d + ' ' + g['use'])
    if m: bad.append(f"'{m[0]}' on the card: it's AP, American spelling, plain words")
    m = re.search(r'\b(paint\w*|tape|taped|cloth|stickers?|crests?|stripe\w*|camou\w*|rust\w*|scratch\w*|scuff\w*|engrav\w*|white|red|blue|yellow|orange|purple|pink|gold\w*|bronze|silver|sand-colored|brown|cream\w*)\b', g['look'])
    if m and not g.get('look_ok'): bad.append(f"'{m[0]}' in the look: write the factory gun, plain black or gray (if the gun really does that, say why in \"look_ok\")")
    if m := re.search(r'\b(?:drops?|loses?|extra|half a|health|armou?r) steps?\b|\bdrops? (?:a|one|two) steps?\b', d + ' ' + ' '.join(x[2] for x in built(g))): bad.append(f"'{m[0]}': it's HP and AP now (a step was 10 HP, an armor step 2 AP)")
    if len(d.split()) > 130: bad.append(f'the description is {len(d.split())} words: 60 to 100, so something is said twice')
    if not g.get('use') or g['use'][0].islower(): bad.append('best use: one line, starting with a capital')
    if not (g.get('who') or g.get('who_text')): bad.append('nobody carries it: who (leagues), roles (jobs)')
    if not exists(g) and g['rarity'] != 'Epic' and not (g.get('who') or g.get('roles')): bad.append('a new gun needs who or roles, or no enemy ever turns up with it')
    for n, sl, ru, *_ in built(g):
        if len(ru) > 40 and ru[:40].lower() in d.lower(): bad.append(f'{n}: the description already says what it does')
    gods = {x[3] for x in built(g) if x[3]}
    if len(gods) > 1: bad.append(f"two gods on one gun ({', '.join(sorted(gods))}): it belongs to one at the most")
    w = g['name'].split()[0]; rr = ROUND.get(w)
    if rr is None: bad.append(f"no bullet name on the front: {', '.join(ROUND)}")
    elif rr and not any(x in s.get('Magazine', '') for x in ((rr,) if isinstance(rr, str) else rr)): bad.append(f"{w} means {rr}, and it's loaded with {s.get('Magazine')}")
    if 'bullpup' in (g['look'] + g['how'] + g['kind']).lower() and not any(x[0] == 'Bullpup body' for x in built(g)): bad.append('a bullpup with no Bullpup body: Handling +1; a fresh magazine always takes the main thing')
    for n, sl, ru, *_ in built(g):
        if re.search(r'counted|already|included', ru, re.I): bad.append(f"{n}: 'already' or 'counted in' reads wrong on another gun; the card adds the parts up by itself")
        if re.search(r'\b(kill|Down)\b', ru) and re.search(r'\breload|loads?\b', ru) and not any(q['name'] == n and q.get('kill_ok') for q in g['new']): bad.append(f"{n}: a kill can't load a gun")
    for q in g['new']:
        if any(x[1].lower() == q['name'].lower() and x[0] != q['key'] for x in A.A): bad.append(f"we already have a part called {q['name']}")
        print(f"\nNEW PART {q['name']} ({q['slot']}). Is it really none of these?"); [print('   ', x[1], '|', x[8][:130]) for x in A.A if x[3] == q['slot'] and x[0] != q['key'] and x[4] and set(q['fits']) & x[4]]
    print('\nPROBLEMS:' if bad else '\nNothing wrong that a script can see.'); [print(' -', b) for b in bad]; return bad
def put(t, before, new):
    assert t.count(before) == 1, (before[:60], t.count(before)); return t.replace(before, new + before)
def add(g):
    s = dict(g['s']); f = exists(g) or g['file']; new = not exists(g); day = g.get('day', '?')
    def ref(q): return next(p for p in g['new'] if p['key'] == q)
    parts = ' '.join(f"**{n}** ({sl}): {('heretical, ' + god + chr(39) + 's; ') if god else ''}{ru[0].lower() if not ru[0].isdigit() else ru[0]}{ru[1:]}" for n, sl, ru, god in built(g))
    e = f"**{g['pattern']}** ({g['rarity'].lower()}, {g['tv']} TV; {('after ' + ('' if g['after'].startswith('The ') else 'the ') + g['after'] + ' in ' + g['game']) if g['game'] else g['after'].lower()}; the player's list, Ash on Ostrava day {day}; numbers the DM's). **Look:** {g['look']} {g['how']} Shots {s['Shots']}, recoil {s['Recoil']}; {s['Magazine']}. **Its own numbers (guns.md):** AP {s['AP']}, {s['Damage']}, accuracy {s['Accuracy']}, Handling {s['Handling']}, range {s['Range']}." + (f" **Built in, for good:** {parts}" if parts else '') + (f" ({g['note']})" if g.get('note') else '')
    t = rd(CAT + f)
    if new: t = put(t, g['before'], f"### {g['pattern']}\n\n{e}\n\n")
    else: t = re.sub(r'^\*\*' + re.escape(g['pattern']) + r'\*\*[^\n]*(?:\n(?!\n|#|- )[^\n]*)*', lambda m: e, t, count=1, flags=re.M)
    wr(CAT + f, t)
    if new:
        a = "- [Autogun, 'Solid Stray' pattern]"; anchor = re.sub(r"[^a-z0-9 -]", '', g['pattern'].lower()).replace(' ', '-'); wr(CAT + 'README.md', put(rd(CAT + 'README.md'), a, f"- [{g['pattern']}]({f}#{anchor}) ({g['after']}, {g['game']}; day {day})\n"))
    py = rd(W + 'attachments.py'); md = rd(CAT + 'attachments.md').split('\n'); pools = rd(W + 'pools.json'); at = lambda p: next(i for i, x in enumerate(md) if x.startswith(p))
    for q in g['new']:
        if f'("{q["key"]}",' in py: continue
        c = 1 if q.get('custom') else 0; link = 'the-odd-guns-parts-day-56' if c else 'regular-parts-priced-and-ruled-day-56'; fits = '{' + ', '.join(f'"{x}"' for x in q['fits']) + '}'; ft = ', '.join(FITS.get(x, x) for x in q['fits'])
        py = put(py, ' ("c_twinrcv", "Twin receiver",', f' ("{q["key"]}", "{q["name"]}", "{RAR[q["rarity"]]}", "{q["slot"]}", {fits}, {("r" + chr(34) + q["only"] + chr(34)) if q.get("only") else None}, None, {c}, "{q["rule"]}", C + "{link}"),\n')
        md.insert(at('| **Trickle charger** *(Custom)*') if c else at('| **Heavy foregrip** | uncommon | under |') + 1, f"| **{q['name']}**{' *(Custom)*' if c else ''} | {q['rarity'].lower()} | {q['slot']} | {ft}{' (only: ' + q['only'].replace('|', ' or ') + ')' if q.get('only') else ''} | {q['rule']} | [attachments.md](attachments.md#{link}) |")
        ru = q['rule'][0].upper() + q['rule'][1:]
        md.insert(at('- **Quick pins** (takedown pins;' if c else '- **Heat-sink shroud** (vent;') + 1, f"- **{q['name']}** ({A.SLOTNAME.get(q['slot'], q['slot'])}; **{q['rarity'].lower()}**" + (") *(Custom, not traditional: no trader carries this.)*" if c else f", {q['tv']} TV; day {day})") + f": {q['why'].rstrip('.')}. **{ru}.** Comes on the **{g['name']}**.")
        if not c:
            k = '  "name": "Heavy foregrip (+2 aimed; misses -2; Handling -1)",'; i = pools.rindex(' {\n', 0, pools.index(k)); pools = pools[:i] + ' ' + json.dumps({'name': f"{q['name']} ({q['rule']})", 'tv': q['tv'], 'cat': 'mod', 'rarity': RAR[q['rarity']], 'sellers': q.get('sellers', 'MBF')}, indent=1, ensure_ascii=False).replace('\n', '\n ') + ',\n' + pools[i:]
    line = f' "{g["name"]}": [' + ', '.join(json.dumps(k, ensure_ascii=False) if isinstance(k, str) else '(' + ', '.join(json.dumps(x, ensure_ascii=False) for x in k) + ')' for k in g['perm']) + '],'
    if g['perm']: py = re.sub(r'^ "' + re.escape(g['name']) + r'": \[.*\],$', lambda m: line, py, count=1, flags=re.M) if f' "{g["name"]}": [' in py else put(py, ' "Solid Stray": [', line + '\n')
    wr(W + 'attachments.py', py); b = f"- **{g['name']}:** " + ' · '.join(f'**{n}** ({sl})' for n, sl, *_ in built(g)); i = next((i for i, x in enumerate(md) if x.startswith(f"- **{g['name']}:**")), None)
    if not g['perm']: pass
    elif i is None: md.insert(at('- **Solid Stray:**') + 1, b)
    else: md[i] = b
    for n, *_ in built(g):                                                      # a part's own line says which guns it comes on
        j = next((j for j, x in enumerate(md) if x.startswith(f'- **{n}** (') and 'Comes on ' in x and f"**{g['name']}**" not in x), None)
        if j is not None: md[j] = re.sub(r'(Comes on [^.]*)\.', lambda m: f"{m[1]}, the **{g['name']}**.", md[j], count=1)
    wr(CAT + 'attachments.md', '\n'.join(md))
    if new:
        n = json.dumps(g['pattern'], ensure_ascii=False); t = rd(W + 'enemies.json'); mk = "   [\n    \"Autogun, 'Solid Hipshot' light pattern\",\n    \"U\"\n   ],\n" if g['list'] == 'weapon' else "   [\n    \"Heavy stub pistol, 'Magnum Squall' pattern\",\n    \"U\"\n   ],\n"; ps = t.split(mk); assert len(ps) == 6; o = ps[0]
        for k, x in zip(('cultist', 'raider', 'pirate', 'traitor', 'traitor_elite'), ps[1:]): o += mk + (f'   [\n    {n},\n    "{RAR[g["rarity"]]}"\n   ],\n' if k in g['who'] else '') + x
        json.loads(o); wr(W + 'enemies.json', o)
        k = "  \"name\": \"Las-SMG, 'Kasr Crowbar' pattern (strings of 7, with a shotgun under the barrel)\","; i = pools.rindex(' {\n', 0, pools.index(k)); pools = pools[:i] + ' ' + json.dumps({'name': f"{g['pattern']} ({g['short']})", 'tv': g['tv'], 'cat': g['cat'], 'rarity': RAR[g['rarity']], 'sellers': g['sellers']}, indent=1, ensure_ascii=False).replace('\n', '\n ') + ',\n' + pools[i:]
    elif g.get('short'):                                          # a fix: the shop's one-line summary has to change too
        rx = re.compile(r'("name": ")' + re.escape(g['pattern']) + r' \([^\n]*\)"'); assert len(rx.findall(pools)) == 1, 'not in the shops list once'; pools = rx.sub(lambda m: m[1] + f"{g['pattern']} ({g['short']})\"", pools)
    if not new:                                                                 # a fix can change what it costs and how rare it is: every list has its own copy
        q = re.escape(g['pattern']); r = RAR[g['rarity']]; en = rd(W + 'enemies.json'); en = re.sub(r'("' + q + r'",\n\s*)"[CURX]"', lambda m: m[1] + f'"{r}"', en); json.loads(en); wr(W + 'enemies.json', en)
        pools = re.sub(r'("name": "' + q + r' \([^\n]*\n\s*"tv": )[\d.]+(,\n\s*"cat": "\w+",\n\s*"rarity": )"[CURX]"', lambda m: f'{m[1]}{g["tv"]}{m[2]}"{r}"', pools)
        rw = rd(W + 'role_weapons.py'); wr(W + 'role_weapons.py', re.sub(r'\("' + q + r'", "[CURX]"\)', lambda m: f'("{g["pattern"]}", "{r}")', rw))
    json.loads(pools); wr(W + 'pools.json', pools); GS.put(g['name'], g['s']); bench(g); GS.ST = json.load(open(W + 'gunstats.json', encoding='utf-8')); GS.table()
    rw = rd(W + 'role_weapons.py'); rm = rd(W + 'bestiary/roles.md')                        # guns that come with a job (heavy gunner, grenadier, sniper ...), not a league
    for x in g.get('roles', []):
        if g['pattern'] in rw: break
        a, b = f' "{x}": [', f'- **{x}:** '; assert rw.count(a) == 1 and rm.count(b) == 1, f'no job called {x}'
        rw = rw.replace(a, a + f'("{g["pattern"]}", "{RAR[g["rarity"]]}"), '); rm = rm.replace(b, b + f"{g['pattern']} ({g['rarity'].lower()}); ")
    wr(W + 'role_weapons.py', rw); wr(W + 'bestiary/roles.md', rm)
    t = rd(CAT + 'origins.md'); ch = ['Pistols', 'Submachine guns', 'Shotguns', 'Autoguns and stub rifles', 'Battle rifles and sniper rifles', 'Las guns and hellguns', 'Bolt weapons', 'Plasma, melta and fire', 'Machine guns and heavy weapons', 'Bows and crossbows', 'Scrap guns']; row = f"| {g['name']} | {card(g)['a']} |"      # where it comes from
    if f"| {g['name']} |" in t: t = re.sub(r'^\| ' + re.escape(g['name']) + r' \|.*$', lambda m: row, t, flags=re.M)
    elif g['chapter'] < 11: h = f"## {ch[g['chapter']]}\n\n| Gun | Based on |\n|---|---|\n"; assert t.count(h) == 1; t = t.replace(h, h + row + '\n')
    wr(CAT + 'origins.md', t)
    import subprocess
    t = "import sys,json;sys.dont_write_bytecode=True;sys.path.insert(0,%r);import attachments as A;p=%r;x=dict(A.permanent(p));assert x or %r,'IT TURNS UP WITH NOTHING ON IT';print('turns up with',[(n,s) for n,s,_ in list(x.values())[0]] if x else 'nothing built in');print(len(A.open_slots(p)),'slots open:',A.open_slots(p));e=json.load(open(%r));import role_weapons as R;c=[k for k in e if isinstance(e[k],dict) and any(y[0]==p for l in ('weapon','sidearm') for y in e[k].get(l,[]))]+[k for k in R.ROLE_WEAPONS if any(y[0]==p for y in R.ROLE_WEAPONS[k])];print('carried by',c);E=[y['name'] for y in json.load(open(A.__file__.replace('attachments.py','pools.json'))) if y['rarity']=='X' and y['name'].startswith(p)];print('epic: a rich enemy or a lucky find' if E else '');assert c or E,'NOBODY CARRIES IT'" % (W, g['pattern'], not g['perm'], W + 'enemies.json')
    o = subprocess.run([sys.executable, '-B', '-c', t], capture_output=True, text=True); print(o.stdout + o.stderr)
    if o.returncode: sys.exit('IT DID NOT GO IN RIGHT: git diff, and fix it before anything else')
def bench(g):
    c = card(g); w = json.load(open(TM + 'weapons.json', encoding='utf-8')); it = {k: c[k] for k in ('n', 'k', 'c', 'r', 'p', 's')}; it['d'] = ' '.join([g['look'], g['how']]).strip(); i = next((i for i, x in enumerate(w['items']) if x['n'] == c['n']), None)
    if i is None: w['items'].append(it)
    else: w['items'][i] = it
    for q in g['new']:
        if not q.get('custom'): w['prices'][q['name']] = round(q['tv'] * 100)
    json.dump(w, open(TM + 'weapons.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
def page(g, p):
    t = rd(p); i = t.index('const D=') + 8; D, n = json.JSONDecoder().raw_decode(t[i:]); old = len(D['i']); its = [card(g)]
    for q in g['new']: its.append(dict(n=q['name'], c=16, r=q['rarity'], p=0 if q.get('custom') else round(q['tv'] * 100), s=[['Goes on', A.SLOTNAME.get(q['slot'], q['slot']).capitalize()], ['Fits', (lambda f: f[0].upper() + f[1:])(', '.join(FITS.get(x, x) for x in q['fits']))]], d=words(q['why']), h=[['What it does', words(q['rule'])]], co=f"Comes on the {g['name']}, for good.", **({'k': 'One of a kind: nobody can make another' if q['rarity'] == 'Epic' else 'Custom, never sold: found or built'} if q.get('custom') else {})))
    for x in its:
        for z in ('h', 'b', 'y'):
            if not x.get(z): x.pop(z, None)
        k = next((k for k, y in enumerate(D['i']) if y['n'] == x['n'] and y['c'] == x['c']), None)
        if k is not None: D['i'][k] = x
        else: D['i'].insert(max(k for k, y in enumerate(D['i']) if y['c'] == x['c']) + 1, x)
    t = t[:i] + json.dumps(D, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + t[i + n:]; wr(p, t.replace(f'{old:,} guns', f"{len(D['i']):,} guns")); print(f"{g['name']}: page has {len(D['i']):,} things in it (was {old:,})")
# ---- an attachment with no gun of its own: a spec with "part": true (key, name, rarity, tv, slot, fits, custom, god, rule, look, why)
def pload(p):
    q = json.load(open(p, encoding='utf-8')); q['full'] = (f"HERETICAL ({q['god']}). " if q.get('god') else '') + q['rule'] + ("; it whispers in its god's voice: a WIS save against 12 each night, or -1 the next day (a purity seal helps)" if q.get('god') else ''); return q
def pfits(q): f = ', '.join(FITS.get(x, x) for x in q['fits']); return f[0].upper() + f[1:]
def pcard(q):
    c = dict(n=q['name'], c=16, r=q['rarity'], p=0 if q.get('custom') else round(q['tv'] * 100), s=[['Goes on', {'under': 'Under the barrel'}.get(q['slot'], A.SLOTNAME.get(q['slot'], q['slot']).capitalize())], ['Fits', pfits(q)]], d=' '.join(x[0].upper() + x[1:].rstrip('.') + '.' for x in (q['look'], q['why'])), h=[['What it does', words(re.sub(r'^HERETICAL \(\w+\)\. ', '', q['full']))]])
    if q.get('custom'): c['k'] = 'Heretical custom build: only on cultists and traitors' if q.get('god') else 'Custom, never sold: found or built'
    return c
def pcheck(q):
    bad = [f"we already have a part called {q['name']}"] if any(x[1].lower() == q['name'].lower() and x[0] != q['key'] for x in A.A) else []; print(f"NEW PART {q['name']} ({q['slot']}). Is it really none of these?")
    for x in A.A:
        if x[3] == q['slot'] and x[0] != q['key'] and set(q['fits']) & (x[4] or set()): print('   ', x[1], '|', x[8][:130])
    if re.search(r'counted|already|included', q['rule'], re.I): bad.append("'already' or 'counted in' reads wrong on another gun")
    if re.search(r'\b(kill|Down)\b', q['rule']) and re.search(r'\breload|loads?\b', q['rule']): bad.append("a kill can't load a gun")
    if not (q.get('look') and q.get('why')): bad.append('say what it looks like, and why it works')
    print('PROBLEMS:' if bad else 'Nothing wrong that a script can see.'); [print(' -', b) for b in bad]; return bad
def padd(q):
    py = rd(W + 'attachments.py'); md = rd(CAT + 'attachments.md').split('\n'); pools = rd(W + 'pools.json'); at = lambda p: next(i for i, x in enumerate(md) if x.startswith(p)); c = 1 if q.get('custom') else 0; assert f'("{q["key"]}",' not in py, 'it is in already'
    link = 'the-odd-guns-parts-day-56' if c else 'regular-parts-priced-and-ruled-day-56'; fits = '{' + ', '.join(f'"{x}"' for x in q['fits']) + '}'
    py = put(py, ' ("c_twinrcv", "Twin receiver",', f' ("{q["key"]}", "{q["name"]}", "{RAR[q["rarity"]]}", "{q["slot"]}", {fits}, {("r" + chr(34) + q["only"] + chr(34)) if q.get("only") else None}, None, {c}, "{q["full"]}", C + "{link}"),\n')
    if q.get('god'): py = py.replace('GODS = {', f'GODS = {{"{q["key"]}": "{q["god"].lower()}", ', 1)
    md.insert(at('| **Trickle charger** *(Custom)*') if c else at('| **Heavy foregrip** | uncommon | under |') + 1, f"| **{q['name']}**{' *(Custom)*' if c else ''} | {q['rarity'].lower()} | {q['slot']} | {pfits(q)} | {q['full']} | [attachments.md](attachments.md#{link}) |")
    md.insert(at('- **Quick pins** (takedown pins;' if c else '- **Heat-sink shroud** (vent;') + 1, f"- **{q['name']}** ({A.SLOTNAME.get(q['slot'], q['slot'])}; **{q['rarity'].lower()}**" + (") *(Custom, not traditional: no trader carries this.)*" if c else f", {q['tv']} TV; day {q.get('day', '?')})") + f": {q['by']}{q['look'].rstrip('.')}. {q['why'][0].upper() + q['why'][1:].rstrip('.')}. **{q['full'][0].upper() + q['full'][1:]}.**")
    if not c: k = '  "name": "Heavy foregrip (+2 aimed; misses -2; Handling -1)",'; i = pools.rindex(' {\n', 0, pools.index(k)); pools = pools[:i] + ' ' + json.dumps({'name': f"{q['name']} ({q['rule']})", 'tv': q['tv'], 'cat': 'mod', 'rarity': RAR[q['rarity']], 'sellers': q.get('sellers', 'MBF')}, indent=1, ensure_ascii=False).replace('\n', '\n ') + ',\n' + pools[i:]; json.loads(pools); wr(W + 'pools.json', pools); w = json.load(open(TM + 'weapons.json', encoding='utf-8')); w['prices'][q['name']] = round(q['tv'] * 100); json.dump(w, open(TM + 'weapons.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    wr(W + 'attachments.py', py); wr(CAT + 'attachments.md', '\n'.join(md)); import subprocess
    t = "import sys;sys.dont_write_bytecode=True;sys.path.insert(0,%r);import attachments as A;x=A.ROW[%r];print('in the roller:',x[1],'|',x[2],x[3],sorted(x[4]),'| god',A.GODS.get(x[0]),'| heretical',x[0] in A.HERETICAL)" % (W, q['key']); o = subprocess.run([sys.executable, '-B', '-c', t], capture_output=True, text=True); print(o.stdout + o.stderr)
def ppage(q, p):
    t = rd(p); i = t.index('const D=') + 8; D, n = json.JSONDecoder().raw_decode(t[i:]); old = len(D['i']); x = pcard(q); k = next((k for k, y in enumerate(D['i']) if y['n'] == x['n'] and y['c'] == 16), None)
    if k is None: D['i'].insert(max(k for k, y in enumerate(D['i']) if y['c'] == 16) + 1, x)
    else: D['i'][k] = x
    t = t[:i] + json.dumps(D, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + t[i + n:]; wr(p, t.replace(f'{old:,} guns', f"{len(D['i']):,} guns")); print(f"{q['name']}: page has {len(D['i']):,} things in it (was {old:,})")
if __name__ == '__main__':
    if len(sys.argv) < 3: sys.exit(__doc__)
    c = sys.argv[1]
    if json.load(open(sys.argv[2], encoding='utf-8')).get('part'):
        q = pload(sys.argv[2])
        if c == 'check': sys.exit(1 if pcheck(q) else 0)
        elif c == 'card': print(json.dumps(pcard(q), ensure_ascii=False))
        elif c == 'add': assert not pcheck(q), 'fix the problems first'; padd(q)
        elif c == 'page': ppage(q, sys.argv[3])
        sys.exit()
    g = load(sys.argv[2])
    if c == 'check': sys.exit(1 if check(g) else 0)
    elif c == 'card': print(json.dumps(card(g), ensure_ascii=False))
    elif c == 'add': assert not check(g), 'fix the problems first'; add(g)
    elif c == 'page': page(g, sys.argv[3])
