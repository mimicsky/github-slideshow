#!/usr/bin/env python3
"""The whole armory, checked in under a minute. Run it after ANY change to a gun, a part, a cell or a rule.
  audit.py               the game: builds every gun hundreds of times and looks for things that can't be
  audit.py index.html    the same, and then every card on a downloaded copy of the armory book against the game
It prints what it checked and every problem it found; 'CLEAN' at the end means none. It changes nothing."""
import collections, json, multiprocessing, os, random, re, sys
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import gun as K, gunstats as GS                                              # the card's own words and slots (gun.py), and the roller (attachments.py)
A, W, TM = K.A, K.W, K.TM; sys.path.insert(0, W); import carry as C, role_weapons as RW
random.seed(60); bad = collections.OrderedDict()
def no(what, where): bad.setdefault(what, []).append(where)
S = set()
def walk(v):
    if isinstance(v, dict): [walk(x) for x in v.values()]
    elif isinstance(v, (list, tuple)): [walk(x) for x in v]
    elif isinstance(v, str) and len(v) > 3: S.add(v)
walk(json.load(open(W + 'enemies.json'))); walk(RW.ROLE_WEAPONS)
for it in json.load(open(TM + 'weapons.json'))['items']: S.add(A.named(it['n'], it.get('k', '')))
G = {}
for s in S:
    for t, label, n, taken, src in A.guns_in(s):
        if t and t != 'sh': G[(t, src)] = (label, frozenset(taken))
hell = lambda src: bool(re.search(r"\bhell\b|hellgun|hellpistol|hot-shot|volley", src))

# 1. what's built in: on no gun twice, never something the gun can't have
real = {a[1] for a in A.A}
for g, ps in A.PERMANENT.items():
    sl = [A.ROW[p][3] if isinstance(p, str) else p[1] for p in ps]
    if len(sl) != len(set(sl)): no('two built-in things in one slot', g)
    ks = {p for p in ps if isinstance(p, str)}
    for k in ks:
        if A.EXCLUDES.get(k, set()) & ks: no('built in with something it clashes with', f'{g}: {k}')
    if len({A.GODS[k] for k in ks if k in A.GODS}) > 1: no('two gods on one gun', g)

# 2. build every gun over and over, the richest way, and look at each one
A.LEAGUE, A.GODNOW = 'traitor_elite', None; TRIES = int(os.environ.get('TRIES', 25))
def build(job):
    """One share of the guns, built TRIES times each (las guns 3 times as often: there's more to get wrong)."""
    random.seed(job[0]); bad.clear(); n = 0; ate = collections.Counter(); seen = collections.Counter()
    for (t, src), (label, taken) in job[1]:
        perm = {sl for _, ps in A.permanent(src) for _, sl, _ in ps}; own = A.perm_keys(src); rides = {A.OPENS[k][1]: A.OPENS[k][0] for k in A.OPENS}
        las = t in ('lp', 'lr') or 'las_smg' in A.how(src)
        for _ in range(TRIES * (3 if las else 1)):
            if _ % 3 == 0: got = A.fill(t, src, set(taken), 'rich', {'C': 1, 'U': 1, 'R': 2})[1]      # an Icon: the main slots first
            else:                                                # anybody else, on his luckiest day: any slot, up to ten parts
                (tk, hv), got = A.fitted(taken, src), []
                while len(got) < 10 and (q := A.one_part(t, src, tk, hv, 'rich', {'C': 1, 'U': 1, 'R': 1})): got.append(q)
            n += 1
            keys = [a[0] for a in got]; have = set(keys) | own; at = src[:60]
            for a in got: seen[a[0]] += 1
            if len(keys) != len(set(keys)): no('the same part twice', at)
            slots = collections.Counter(a[3] for a in got)
            for s, k in slots.items():
                room = 1 + sum(1 for o in A.OPENS if o in have and A.OPENS[o][0] == s) - (1 if s in perm or s in taken else 0)
                if k > room: no('a part on a slot that was full (or built in for good)', f'{at}: {s}')
            for a in got:
                y = A.why_not(a, t, A.now(src, have - {a[0]}) if a[0] == 'a_hotshot' else A.now(src, have))
                if y and a[0] != 'a_hotshot': no(f'makes no sense: {y}', f'{at}: {a[1]}')
                if A.EXCLUDES.get(a[0], set()) & have: no('two parts that clash', f'{at}: {a[1]} + {A.EXCLUDES[a[0]] & have}')
                if a[6] and a[6] != 'scope' and a[6] not in have: no('a part with nothing to go on', f'{at}: {a[1]} needs {a[6]}')
            if len(A.gods_on(src, have)) > 1: no('two gods on one gun', at)
            if las:                                              # 3. what it eats: las, hot-shot, las cell, hell cell
                conv, crad = 'a_hotshot' in have, 'c_cellcradle' in have; e = A.pack_for(src, have)
                if conv and hell(src): no('a hot-shot conversion on a hot-shot gun', at)
                want = None if e is None else ('hell cell' if hell(src) or conv else 'las cell') if crad else ('hot-shot pack' if hell(src) or conv else 'las pack')
                if e != want: no('the wrong ammo', f'{at}: {e}, not {want}')
                if e and e.startswith(('hot', 'hell')) and have & {'extlas', 'crankpack', 'a_eco'}: no('a las pack on a hot-shot gun', at)
                if e and e.endswith('cell') and have & {'extlas', 'exths', 'crankpack', 'a_eco', 'a_mechpack'}: no('a pack on a gun that takes cells', at)
                ate[('Hell gun' if hell(src) else 'las gun') + (' + conversion' if conv else '') + (' + cradle' if crad else '') + ' = ' + (e or 'the cell on his back')] += 1
    return n, ate, seen, dict(bad)
n = 0; ate = collections.Counter(); seen = collections.Counter(); jobs = sorted(G.items()); cpu = min(4, os.cpu_count() or 1); early = dict(bad)
with multiprocessing.Pool(cpu) as pool:
    for m, e, s, b in pool.map(build, [(i, jobs[i::cpu]) for i in range(cpu)]):
        n += m; ate += e; seen += s
        for k, v in b.items(): early.setdefault(k, []).extend(v)
bad.clear(); bad.update(early)
def can(a):                                                  # a part no gun can ever have is a mistake too
    for (t, src), (label, taken) in G.items():
        own = A.perm_keys(src); need = a[6]
        if a[0] in own: return True
        if A.fits(a, t, src) and a[3] not in taken and all(A.slots_needed(a) <= ok for ok in A.limits(src)) and (need in (None, 'scope') or need in own or A.fits(A.ROW[need], t, src) and A.ROW[need][3] not in taken): return True
for a in A.A:
    if a[2] != 'X' and a[4] - {'sh'} and not can(a): no('a part that can never turn up on anything', a[1])
print(f'{len(G)} guns and blades, built {n:,} times'); [print('   ', k, f'({v:,})') for k, v in sorted(ate.items())]

# 4. the spares he carries match what's on the gun
for text, on, want in (("Lasgun, 'Kasr Clarion' bullpup pattern", (), 'las pack'), ('Lasgun', ('a_hotshot',), 'hot-shot pack'), ('Lasgun', ('c_cellcradle',), 'las cell'), ('Lasgun', ('a_hotshot', 'c_cellcradle'), 'hell cell'), ('Hellgun', ('c_cellcradle',), 'hell cell'), ("Hellpistol, 'Hell Daybreak' cell pattern", (), 'hell cell')):
    if A.pack_for(text.lower(), on) != want: no('the wrong spares', f'{text} + {on}')

# 5. the workbench offers exactly what the roller would
bn = json.load(open(TM + 'bench.json')); keys = [p['k'] for p in bn['parts']]
for g in bn['guns']:
    full = A.named(g['n'], g.get('k', '')); w = A.guns_in(full)
    if not w or g.get('hide'): continue
    t, _, _, taken, src = w[0]; miss = [keys[i] for i in bn['fits'][g['f']] if not A.fits(A.ROW[keys[i]], t, src)]
    if miss: no("the workbench offers a part that can't go on (run team-manual/build.py)", f"{g['n']}: {miss[:4]}")

# 6. every card on the page says what the game does
if len(sys.argv) > 1:
    t = open(sys.argv[1], encoding='utf-8').read(); D, _ = json.JSONDecoder().raw_decode(t[t.index('const D=') + 8:]); I = D['i']; cards = 0
    prices = {re.sub(r' \(.*', '', p['name']): p for p in json.load(open(W + 'pools.json'))}
    dup = [k for k, v in collections.Counter((x['n'], x['c'], x.get('k')) for x in I).items() if v > 1]
    for d in dup: no('the same card twice', d[0])
    for x in I:                                              # one format: look, what it does, what's on it, best use, who
        if set(x) & {'m', 'ab', 'pk', 'sq'}: no("a card in an old format ('Read the rest' and the like)", x['n'])
        if not x['d'] and not x.get('h') and not x.get('x'): no('a card that says nothing', x['n'])
        if x['c'] <= 10 and re.search(r'(?<!\w)[+-]\d', x['d']): no('a rule in the description, not in its own block', f"{x['n']}: {x['d'][:70]}")
        if x['c'] <= 10 and x.get('b') and re.search(r'built[- ]in (?:scope|sight|laser|suppressor|bayonet|stock)|fills? the \w+ slot', x['d'] + ' '.join(t for _, t in x.get('h', []))): no("a built-in part described twice", x['n'])
        if x['c'] == 16:
            a = next((a for a in A.A if a[1] == x['n']), None); p = prices.get(x['n'])
            if a and {'C': 'Common', 'U': 'Uncommon', 'R': 'Rare', 'X': 'Epic'}[a[2]] != x['r']: no('a part whose rarity differs from the roller', x['n'])
            if a and p and x['p'] and round(p['tv'] * 100) != x['p']: no('a part whose price differs from the shops', f"{x['n']}: {x['p']} on the page, {round(p['tv'] * 100)} in the shops")
        if x['c'] > 10 or not x.get('sl'): continue
        full = A.named(x['n'], x.get('k', '')); w = A.guns_in(full)
        if not w: continue
        cards += 1; sl = [A.SLOTNAME.get(s, s) for s in A.open_slots(full)]; on = [z.lower() for z in x['sl'][1].split(', ')] if x['sl'][0] else []
        if sorted(sl) != sorted(on): no("a card whose open slots aren't the roller's", f"{x['n']}: card has extra {sorted(set(on) - set(sl))}, is missing {sorted(set(sl) - set(on))}")
        b = {(n_, bool(o)) for n_, o in ((z[0], z[4] if len(z) > 4 else 0) for z in x.get('b', []))}; want = {(n_ if not isinstance(p, tuple) else p[0], isinstance(p, tuple)) for g, ps in A.PERMANENT.items() if (g.lower() if g.lower() in A.BARE else f"'{g.lower()}'") in full.lower() for p, n_ in ((p, A.ROW[p][1] if isinstance(p, str) else p[0]) for p in ps)}
        if b != want: no("a card whose built-in parts aren't the game's", f"{x['n']}: card {sorted(b - want)}, game {sorted(want - b)}")
        for z in x.get('b', []):
            k = next((a for a in A.A if a[1] == z[0]), None)
            if k and not (len(z) > 4 and z[4]):              # the card can say it better, but not with other numbers
                odd = set(re.findall(r'\d+', z[2])) - set(re.findall(r'\d+', k[8]))
                if odd: no("a built-in part with numbers the parts list hasn't got", f"{x['n']}: {z[0]}: {sorted(odd)}")
        why = {'mag': 'drum|box', 'barrel': 'barrel', 'stock': 'stock', 'muzzle': 'suppress|silenc|duckbill', 'tripod': 'tripod', 'bayonet': 'bayonet'}
        for s in set(w[0][3]) - {q[1] for _, ps in A.permanent(full) for q in ps}:
            if not A.limits(w[0][4]) and not re.search(why.get(s, '^$'), full.lower()): no('a closed slot that never says why', f"{x['n']}: {s}")
        want = GS.boxes(GS.key(x['n'], x.get('k', ''))) if GS.key(x['n'], x.get('k', '')) else None; have = dict((q[0], q[1]) for q in x['s'])
        if want is None: no('a gun with no line in gunstats.json', x['n'])
        elif any(have.get(q, '') != v for q, v in want.items() if q != 'Accuracy' or 'Bursts' not in have): no("a card whose accuracy, Handling or range isn't the list's", f"{x['n']}: card {[have.get(q) for q in want]}, list {list(want.values())}")
        if 'Bursts' not in have and [q[0] for q in x['s']][:5] != K.BOX[:5]: no('boxes missing or out of order', f"{x['n']}: {[q[0] for q in x['s']]}")
        if m := re.search(r'Handling [+-]\d(?! )|(?<!ork )-\d (?:on shots )?(?:only )?past ~|[Nn]o -2 until', ' '.join([x['d']] + [t for _, t in x.get('h', [])])): no('a number in the words that is a box now', f"{x['n']}: {m[0]}")
        if x.get('y', '') != GS.withon(x['s'], x.get('b', [])): no("a 'with it on' line that doesn't add up", x['n'])
        r = have; fam = K.ROUND.get(x['n'].split()[0])
        if fam and r.get('Magazine') and not any(q in r['Magazine'] for q in ((fam,) if isinstance(fam, str) else fam)) and ' or ' not in r['Magazine']: no('a name that says one bullet and a box that says another', f"{x['n']}: {r['Magazine']}")
    print(f'{len(I):,} cards on the page, {cards} guns checked against the game')
for k, v in bad.items(): print(f'\n{len(v)} x {k}'); [print('   -', z) for z in list(dict.fromkeys(map(str, v)))[:int(os.environ.get("SHOW", 12))]]
print('\n' + ('CLEAN' if not bad else f'{len(bad)} KINDS OF PROBLEM')); sys.exit(1 if bad else 0)
