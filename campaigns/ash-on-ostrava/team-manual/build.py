"""Builds the team manual's two data files. Run after every tally or kit change:  python3 -B build.py
crew.json  = crew.py + stats, health (campaign sheet) + last growth (archive.md)
story.py = seals and blessings (SEALS), their life right now and what they want (LIFE), the Light-bringer bar (BAR, CLOSE), the 'go check out' names (NEW)
bench.json = every weapon in weapons.json, its slots, and every part that fits (wh40k_gear/attachments.py)"""
import json, re, sys, os
H = os.path.dirname(os.path.abspath(__file__)); C = os.path.dirname(H); R = os.path.dirname(os.path.dirname(C))
sys.path[:0] = [H, R + '/wh40k_gear']
import attachments as AT, crew, story, moves
norm = lambda s: re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()
STATS = ['STR', 'DEX', 'CON', 'INT', 'WIS', 'CHA']
# ---------- crew
sheet = open(C + '/ash-on-ostrava-campaign-sheet.md', encoding='utf-8').read(); arch = open(C + '/archive.md', encoding='utf-8').read()
rows = {}
for l in sheet[sheet.index('| | STR | DEX |'):].split('\n')[2:]:
    if not l.startswith('|'): break
    c = [x.strip() for x in l.strip('|').split('|')]; rows[re.search(r'\*\*(.+?)\*\*', c[0]).group(1).split(' ')[0]] = ([float(x) for x in c[1:7]], c[7])
tr = re.search(r'\| Stats \(levels 1-100\) \| (.+)', sheet).group(1)
rows['Tamsin'] = ([float(re.search(s + r' \*\*([\d.]+)\*\*', tr).group(1)) for s in STATS], re.search(r'\| Health \| (.+)', sheet).group(1))
for n in ('Joren', 'Dannel'):
    m = re.search(n + r' STR ([\d.]+) / DEX ([\d.]+)', sheet); rows[n] = ([float(m.group(1)), float(m.group(2)), None, None, None, None], '55/55 HP (Fine)')      # CON not tested: taken as 10 to 19
day, tal = max(((int(m.group(1)), m.group(0)) for m in re.finditer(r'\*\*Day (\d+) tally.+', arch)), key=lambda x: x[0])
def grew(name):
    if name == 'Tamsin': s = tal[tal.index('**Tamsin:**'):tal.index('**Crossings')]; s = re.sub(r'\([^()]*\)', '', s)
    else:
        m = re.search(r'(?:^|; |\*\* )' + re.escape(name) + r' ([^;]+?)(?:;|\.\s|\.$|$)', tal[tal.index('**The Light:**'):]); s = m.group(1) if m else ''
    return [[a, float(b)] for a, b in re.findall(r'\b(STR|DEX|CON|INT|WIS|CHA) \+([\d.]*\d)', s)]
# ---------- bench
WE = json.load(open(H + '/weapons.json', encoding='utf-8')); price = WE['prices']
MEL = {'material': 'Teeth or edge', 'band': 'Chain', 'bar': 'Bar', 'length': 'Blade length', 'motor': 'Motor', 'housing': 'Motor housing', 'chguard': 'Chain guard', 'mgrip': 'Grip', 'pommel': 'Pommel', 'coil': 'Coil', 'overdrive': 'Overdrive'}
ORDER = ['optic', 'bowsight', 'mount', 'laser', 'laser2', 'barrel', 'muzzle', 'handguard', 'under', 'bayonet', 'grip', 'stock', 'mag', 'trigger', 'string', 'tracker', 'load'] + ['material', 'band', 'bar', 'length', 'mgrip', 'pommel', 'motor', 'coil', 'overdrive']
NAMES = dict(AT.SLOTNAME); NAMES.update(MEL); NAMES.update(laser='Laser or light', laser2='Second laser', mag='Magazine', load='Special ammo', under='Under-barrel', mount='Second sight', limiter='Trigger group', stockmag='Pack in the stock', siderail='Side rail', throwbal='Throwing balance', tubesel='Tube selector', counter='Counter or breech', palmlock='Palm lock', hiltgun='Hilt gun', biolock='Bio-lock', generator='Las generator', selector='Fire selector')
AR = re.compile(r'HERETICAL \((\w+)\)\. ')
def words(t):
    for a, b in ((r"([+-]\d) aimed\b(?! shots)", r"\1 on aimed shots"), (r"([+-]\d) hip/snap(?: shots)?(?= |;|\.|$)", r"\1 on hip and snap shots"), (r"([+-]\d) hip(?: snap)?(?: shots)?\b(?!,)", r"\1 on hip shots"), (r"([+-]\d) quick-draws?\b", r"\1 on quick-draws"), (r"([+-]\d) first shot\b", r"\1 on the first shot"), (r"\b[aA] chain miss costs\b", "a miss in a string costs")): t = re.sub(a, b, t)
    return t
def rule(ru):
    m = AR.match(ru); t = words(AR.sub('', ru).replace('XENOS. ', '')); t = re.sub(r'\s*\((?:day|the player|DM)[^)]*\)', '', t).replace('armour', 'armor').rstrip('.') + '.'
    return t[0].upper() + t[1:], (m.group(1).title() if m else '')
parts = []
for a in AT.A:
    e, g = rule(a[8]); parts.append(dict(k=a[0], n=a[1], s=a[3], r=a[2], p=price.get(norm(a[1]), 0), e=e, **({'g': g} if g else {}), **({'x': 1} if 'XENOS' in a[8] else {}), **({'c': 1} if a[7] else {}), **({'nd': a[6]} if a[6] else {})))
fits, guns, hots = [], [], []
def weapon(text, item=None):
    ws = AT.guns_in(text)
    if not ws: return None
    t, _, _, taken, src = ws[0]; taken = set(taken); perm = [(n, sl, ru) for g, ps in AT.permanent(text) for n, sl, ru in ps]
    gods = AT.gods_on(text, set())                                                     # a gun belongs to one god at the most (day 60)
    both = lambda a: a[0] not in AT.NEEDS_BOTH or not (AT.BLOCKS.get(a[0], set()) & taken)
    f = [i for i, a in enumerate(AT.A) if AT.fits(a, t, src) and a[3] not in taken and both(a) and (a[0] not in AT.GODS or not gods or gods == {AT.GODS[a[0]]}) and all(AT.slots_needed(a) <= ok for rx, ok in AT.SLOTLIMIT if rx.search(src))]
    if not f: return None
    if f not in fits: fits.append(f)
    hot = [i for i, a in enumerate(AT.A) if i not in f and AT.fits(a, t, AT.now(src, {'a_hotshot'})) and a[0] != 'a_hotshot' and a[3] not in taken] if any(AT.A[i][0] == 'a_hotshot' for i in f) else []   # what a converted las gun can take on top (day 60)
    if hot not in hots: hots.append(hot)
    las = t in ('lp', 'lr') or 'las_smg' in AT.how(src); eat = {'las pack': 'las', 'las cell': 'las', None: 'back'}.get(AT.pack_for(src), 'hot') if las else ''
    key = {n: k for k in AT.perm_keys(src) for n in (AT.ROW[k][1],)}                   # a real part it comes with has a key; its own shape has none
    b = [[sl, n, rule(ru)[0]] + ([key[n]] if n in key else []) for n, sl, ru in perm]
    for sl in sorted(taken - {x[0] for x in b}): b.append([sl, 'Built in', 'Part of the gun.'])
    return dict(f=fits.index(f), h=hots.index(hot), **({'e': eat} if eat else {}), b=b, sc=int('optic' in taken and bool(re.search(r'scope|sprinter|kasr lance', src))))
for it in WE['items']:
    full = AT.named(it['n'], it.get('k', ''))
    w = weapon(full + (' (' + it['sx'] + ')' if it.get('sx') else ''))
    if w: guns.append(dict(n=it['n'], k=it.get('k', ''), c=it['c'], r=it['r'], p=it['p'], s=it['s'], d=it['d'], **w))
by = {g['n']: i for i, g in enumerate(guns)}
own = []
KIT = {p['id']: [g[1] + ' ' + (g[5]['Kind'] if len(g) > 5 and g[5].get('Kind') else guns[by[g[1]]]['k'] if g[1] in by else '') for g in p['guns']] + [g[1] + ' ' + (guns[by[g[1]]]['k'] if g[1] in by else '') for g in p['melee']] + [str(x) for x in p['armor'] + p['carry']] for p in crew.P}     # for their moves
for p in crew.P:
    for L in (p['guns'], p['melee']):
        for g in L:
            base = g[1]; gun = L is p['guns']; fit = g[2] if gun else (g[3] if len(g) > 3 else []); over = g[5] if gun and len(g) > 5 else {}
            src = guns[by[base]] if base in by else None
            stats = [[k, over.get(k, v)] for k, v in (next((i['s'] for i in WE['items'] if i['n'] == base), []))] or [[k, v] for k, v in over.items() if k != 'Kind']
            g[:] = [dict(n=g[0], fit=fit, ammo=g[3] if gun else '', note=g[4] if gun else g[2], s=stats)]
            if base and not src:
                w = weapon(base)
                if w: guns.append(dict(n=base[0].upper() + base[1:], k='', c='', r='', p=0, s=[], d='', hide=1, **w)); by[base] = len(guns) - 1; src = guns[-1]
            z = story.SEALS.pop((p['id'], g[0]['n']), None)
            if z: g[0]['z'] = z
            if src: g[0]['w'] = len(own); own.append(dict(**({'z': z} if z else {}), n=g[0]['n'], o=p['id'], b=by[base], f=[x for x in fit], s=stats, k=over.get('Kind') or guns[by[base]]['k'] or guns[by[base]]['n'].split(',')[0].split(" '")[0]))
        L[:] = [g[0] for g in L]
sl_used = {p['s'] for p in parts} | {'laser2'} | {b[0] for g in guns for b in g['b']}
order = [s for s in ORDER if s in sl_used] + sorted(sl_used - set(ORDER)); main = [s for s in ORDER if s in sl_used]
LASONLY = sorted(a[0] for a in AT.A if a[4] and a[4] & {'lp', 'lr'} and a[5] and re.search(a[5], 'lasgun lascarbine laspistol') and not re.search(a[5], 'lasgun lascarbine laspistol (hot-shot)') and a[0] != 'a_hotshot')
json.dump(dict(parts=parts, fits=fits, hot=hots, guns=guns, own=own, order=order, main=main, names={s: (lambda x: x[0].upper() + x[1:])(NAMES.get(s, s)) for s in order}, ch=WE['ch'],
     blocks={k: sorted(v) for k, v in AT.BLOCKS.items()}, excl={k: sorted(set(AT.EXCLUDES.get(k, ())) | (set(LASONLY) if k == 'a_hotshot' else set()) | ({x for x in AT.GODS if AT.GODS[k] != AT.GODS[x]} if k in AT.GODS else set())) for k in {**AT.EXCLUDES, **AT.GODS, 'a_hotshot': 0}}, opens={k: list(v) for k, v in AT.OPENS.items()}, scopes=['tele', 'c_lrscope']), open(H + '/bench.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for p in crew.P:
    st, hp = rows[p['name'].split('-')[0] if p['name'] != 'Ferro-Ashe' else 'Ferro-Ashe']; m = re.search(r'(\d+)(?:/(\d+))? HP \((\w[\w ]*)', hp); p['mx'] = int(m.group(2) or 50)
    p['life'], p['want'] = story.LIFE[p['id']]; p['st'] = st; p['hp'] = int(m.group(1)); p['hs'] = m.group(3); p['grew'] = grew(p['name']); p['traits'] = [[t, crew.TRAITS[t], int(t in crew.BAD)] for t in p['traits']]
for p in crew.P: p['moves'] = [[n, d[0].upper() + d[1:] + '.', w[0].upper() + w[1:] + '.'] for n, d, w in moves.have(' | '.join(KIT[p['id']]), p['st'][1] or 0, p['st'][0] or 0)]      # the player, day 60
import feel
for p in crew.P: p['feel'] = feel.feel(p['id'], [q['id'] for q in crew.P])      # how they feel about the team
json.dump(dict(asof=crew.AS_OF, where=crew.WHERE, day=day, new=story.NEW, bar=story.BAR, close=story.CLOSE, crew=crew.P), open(H + '/crew.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
assert not story.SEALS, ('no such gun for these seals', list(story.SEALS))
print(len(crew.P), 'people;', len(guns), 'weapons;', len(own), "of the Light's own;", len(parts), 'parts;', len(fits), 'fit lists; bench', os.path.getsize(H + '/bench.json') // 1024, 'KB; crew', os.path.getsize(H + '/crew.json') // 1024, 'KB')
print('no bench:', [(p['name'], g['n']) for p in crew.P for g in p['guns'] + p['melee'] if 'w' not in g]); print('needs:', {p['nd'] for p in parts if 'nd' in p}); print('unnamed slots:', [s for s in order if s not in NAMES])
for p in crew.P: print(p['name'], p['st'], p['hp'], p['hs'], p['grew'])
