"""Every gun's own numbers (the player, Ash on Ostrava day 60): accuracy, Handling and range, for the BASE gun with nothing on it.
gunstats.json is the one list: name (or 'name|kind' where two share a name): [accuracy HP or null, Handling or null, range in m or null, note].
The rules: DND_CODEX.md Part 8, Gun stats. AP, damage, recoil, shots and magazine stay with the gun (weapons.json, the armory book); catalogue/guns.md shows it all.
  python3 -B gunstats.py "Magnum Bellona Mk II"      one gun, or any gun words ('laspistol + chain knife')
  python3 -B gunstats.py past 60 95                  what a 60 m gun takes off a shot at 95 m
  python3 -B gunstats.py table                       writes catalogue/guns.md again (after any change)"""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); ST = json.load(open(H + '/gunstats.json', encoding='utf-8'))
NAMES = sorted({k.split('|')[0] for k in ST}, key=len, reverse=True)
# a gun with no pattern said: which one it is (the player's rule, day 60, and the plain ones)
PLAIN = [(r'triple|hot-shot volley|volley gun', 'Hot-shot volley gun'), (r'hell ?pistol|hot-shot laspistol', 'Hellpistol, Kantrael'), (r'hell ?gun|hot-shot las', 'Hellgun, Cadian'), (r'heavy laspistol', 'Heavy laspistol'), (r'las ?pistol|flintlock-pattern', 'Laspistol, Kantrael'),
 (r'long-las', 'Long-las, Mezoa'), (r'shotlas|las-scattergun', "Las-scattergun 'shotlas'"), (r'las ?carbine', 'Lascarbine, Accatran Mk IV'), (r'battery las', 'Battery las (scrap)'), (r'multi-?laser', 'Multilaser'), (r'las-?cannon', 'Lascannon, man-portable'), (r'\blas-?gun', 'Lasgun, Kantrael M36'),
 (r'storm bolter', 'Throne Armageddon'), (r'heavy bolter', 'Heavy bolter, Guard pattern, 1 belt'), (r'bolt-pipe', 'Bolt-pipe (scrap)'), (r'bolt pistol', 'Bolt pistol, Godwyn-Deaz'), (r'bolt-?gun|bolter|bolt carbine|bolt rifle', 'Boltgun, Godwyn pattern'),
 (r'plasma pistol', 'Plasma pistol, Ryza pattern'), (r'plasma', 'Plasma gun, Mars pattern'), (r'inferno pistol', 'Inferno pistol'), (r'multi-melta', 'Multi-melta'), (r'pot-cooker|improvised melta', "Improvised melta, 'pot-cooker' (scrap)"), (r'melta-?gun', 'Meltagun'),
 (r'heavy flamer', 'Heavy flamer'), (r'hand flamer', 'Hand flamer'), (r'torch-thrower', 'Torch-thrower'), (r'flamer', 'Flamer, Ryza pattern'), (r'autocannon', 'Autocannon'), (r'(?:heavy )?(?:belt )?stubber.{0,12}tripod', 'Heavy belt stubber, tripod'), (r'heavy (?:belt )?stubber|belt stubber', 'Heavy belt stubber'),
 (r'missile launcher', 'Missile launcher'), (r'rocket|rpg', 'Rocket-propelled grenade tube'), (r'mortar', 'Mortar with 6 rounds'), (r'grenade launcher', 'Grenade launcher, stand-alone'), (r'ripper gun|drum-fed shotgun', 'Ripper gun / drum-fed shotgun'),
 (r'sawn-off', 'Sawn-off shotgun'), (r'scattergun', "Hive-gang 'scattergun'"), (r'junk shotgun', 'Junk shotgun'), (r'semi-auto shotgun|shotgun, semi', 'Combat shotgun, semi-auto'), (r'shotgun', 'Combat shotgun, pump'),
 (r'silenced (?:stub|pistol|autopistol)', 'Silenced stub pistol'), (r'holdout', 'Holdout stub pistol'), (r'hand cannon', 'Magnum Six'), (r'revolver', 'Stub revolver'), (r'pipe pistol', 'Pipe pistol'), (r'heavy pipe rifle', 'Heavy pipe rifle'), (r'pipe (?:rifle|gun)', 'Pipe rifle'), (r'nailer', 'Nailer'), (r'rivet gun', 'Rivet gun (scrap)'),
 (r'needle pistol', 'Needle pistol'), (r'needle rifle', 'Needle rifle'), (r'chain-fed autopistol', "Ganger's chain-fed autopistol"), (r'auto-?pistol|machine pistol', 'Autopistol'), (r'stub (?:pistol|automatic|gun)', 'Stub automatic'), (r'smg|submachine', 'Ironside Locust'),
 (r'drum autogun|autogun with drum', 'Scrap autogun with drum'), (r'braced autogun', 'Graia'), (r'autogun|auto-?rifle', 'Autogun, Agripinaa'), (r'battle rifle', 'Rampart Rightarm'), (r'sniper', 'Rampart Falcon'), (r'stub rifle', 'Hunting stub rifle'), (r'hunting rifle', 'Solid Stag')]
def find(text):
    """the gun's row name for any words about it, or None"""
    t = text.lower(); hit = [(t.find(n.lower()), n) for n in NAMES if re.search(r'(?<![\w-])' + re.escape(n.lower()) + r'(?![\w-])', t)]
    if not hit: hit = [(m.start(), n) for q, n in ((x.replace(' pattern', ''), n) for n in NAMES for x in [n]) if (m := re.search("'" + re.escape(q.lower()) + r"(?: pattern)?'", t))]
    own = [h for h in hit if re.match(r"(?:Ironside|Magnum|Solid|Rampart|Siege|Breach|Kasr|Hell|Throne|Sol|Bastion|Cinder|Hunter|Asp|Bone'ead) [A-Z]", h[1])]; hit = own or hit      # a pattern's name beats the plain words round it
    if hit:
        n = sorted(hit, key=lambda h: (h[0], -len(h[1])))[0][1]; ks = [k for k in ST if k.split('|')[0] == n]
        return ks[0] if len(ks) == 1 else next((k for k in ks if k.split('|')[1].split(', ')[-1].split('-')[-1].split(' ')[0].lower() in t), ks[0])
    hit = [(m.start(), i, n) for i, (rx, n) in enumerate(PLAIN) if (m := re.search(r'\b(?:' + rx + r')', t))]
    return min(hit)[2] if hit else None
sg = lambda v: '0' if v == 0 else f'{v:+d}'
def line(text):
    k = find(text)
    if not k: return ''
    a, h, r, n = ST[k]; o = ([f'accuracy {sg(a)} HP'] if a is not None else []) + ([f'Handling {sg(h)}'] if h is not None else []) + ([f'range {r} m' + (f', {n}' if n else '')] if r else ['any range'] if n == 'any' else [])
    return ', '.join(o)
def lines(text):
    """every gun in a kit string, for the rollers"""
    o = []
    for s in re.split(r' \| | \+ | and (?=an? )|: (?=[A-Z])', text):
        if re.search(r'\b(?:rounds|mags?|packs?|holster|cells?|sling|ammo|knife|shield)\b', re.sub(r'\(.*?\)', '', s), re.I) and not re.search(r'pistol|rifle|gun\b', s, re.I): continue
        k = find(re.sub(r'\[.*', '', s)); x = line(re.sub(r'\[.*', '', s))
        if x and (y := f"{k.replace('|', ', ')}: {x}") not in o: o.append(y)
    return '; '.join(o)
def key(n, k=''): return f'{n}|{k}' if f'{n}|{k}' in ST else n if n in ST else None
def past(rng, m):
    """what the range takes off a shot: -2 as soon as it's past, and -2 more at every half of the gun's range after that (a 100 m gun: -2 at 101, -4 at 150)"""
    return 0 if m <= rng else -2 * (1 + (m - rng) * 2 // rng)
def boxes(k):
    """the three boxes for a card"""
    a, h, r, n = ST[k]
    return {'Accuracy': 'none' if a is None and n else 'a blast' if a is None else sg(a) + (' HP' if a else ''), 'Handling': 'on a mount' if h is None else sg(h), 'Range': 'any' if n == 'any' else 'by the crew' if r is None else f'{r} m' + (', no further' if n in ('nothing past it', 'no further') or 'gout' in n else ', nothing past ' + n.split('past ~')[1] if 'nothing past' in n else '')}
def withon(s, b):
    """what the gun's own permanent parts make of its boxes: 'Handling -1, range 80 m' (b: the card's [name, slot, rule, ...])"""
    s = dict(map(tuple, s)); n = lambda k: int(m[0]) if (m := re.match(r'[+-]?\d+', str(s.get(k, '')))) else None; H, r, c = n('Handling'), n('Range'), n('Recoil'); o = (H, r, c)
    for p in b:
        for q in re.split(r'[;.] ?|, and ', p[2]):
            q = q.strip()
            if re.match(r'(?:folded|extended|while|if|when|with|a beat|out of)\b', q, re.I): continue
            if H is not None and (m := re.search(r'(?:^|, |: )Handling ([+-]\d)$', q)): H += int(m[1])
            if c is not None and (m := re.search(r'(?:^|: )recoil ([+-]\d)$', q, re.I)): c = max(0, c + int(m[1]))
            if r is not None and (m := re.match(r'range (doubled|halved|half as far again|([+-]\d+) m|(\d+) m)', q, re.I)): r = int(m[3]) if m[3] else {'doubled': r * 2, 'halved': r / 2, 'half as far again': r * 1.5}.get(m[1], r + int(m[2] or 0))
    return ', '.join(([f'Handling {sg(H)}'] if H != o[0] else []) + ([f'range {int(r)} m'] if r != o[1] else []) + ([f'recoil {c}'] if c != o[2] else []))
def put(k, s):
    """a gun's boxes into the list (the new-gun skill)"""
    s = dict(map(tuple, s)); n = lambda x: int(m[0]) if (m := re.match(r'[+-]?\d+', str(s.get(x, '')))) else None; r = s.get('Range', ''); w = {**ST, k: [n('Accuracy'), n('Handling'), n('Range'), 'nothing past ~' + r.split('nothing past ')[1] if 'nothing past' in r else 'nothing past it' if 'no further' in r else '']}
    open(H + '/gunstats.json', 'w', encoding='utf-8').write('{\n' + ',\n'.join(json.dumps(a, ensure_ascii=False) + ': ' + json.dumps(b, ensure_ascii=False) for a, b in w.items()) + '\n}\n')
def table():
    W = json.load(open(H + '/../campaigns/ash-on-ostrava/team-manual/weapons.json', encoding='utf-8')); it = {}
    for x in W['items']: it.setdefault(x['n'], []).append(x)
    ch = W['ch'][:11] + ['Grenade tubes', 'Relic and alien guns']; rows = {i: [] for i in range(13)}
    for k in ST:
        n, _, kd = k.partition('|'); x = next((y for y in it.get(n, []) if not kd or y['k'] == kd), None); s = dict(map(tuple, x['s'])) if x else {}; b = boxes(k); g = lambda *a: next((s[i] for i in a if i in s), '')
        rows[min(x['c'], 11) if x else 12].append(f"| {n}{' (' + kd + ')' if kd else ''} | {g('AP')} | {g('Damage')} | {b['Accuracy']} | {b['Handling']} | {b['Range']} | {g('Recoil')} | {g('Shots', 'Bursts')} | {g('Magazine')} |")
    o = ["# Every gun's numbers", "", "*Written by `python3 -B wh40k_gear/gunstats.py table` from `gunstats.json` and the armory: change those, not this page.*", "",
     "**The player's rule (Ash on Ostrava day 60):** every gun has the same set of numbers, for the base gun with nothing on it. What they do: `DND_CODEX.md` Part 8, Gun stats. **They win** over an older entry's own words about range ('-2 past ~X m', 'no -2 until'), Handling, or the gun's own bonus to hit on aimed shots. Its permanent parts and whatever's bolted on come on top.", "",
     "**A gun that isn't named here** (an alien's, from its own roller) keeps the distance line in its own entry, with accuracy 0 and Handling 0.", ""]
    for i, c in enumerate(ch):
        if rows[i]: o += [f'## {c}', '', '| Gun | AP | Damage | Accuracy | Handling | Range | Recoil | Shots | Magazine |', '|---|---|---|---|---|---|---|---|---|', *rows[i], '']
    open(H + '/catalogue/guns.md', 'w', encoding='utf-8').write('\n'.join(o)); print(sum(map(len, rows.values())), 'guns in catalogue/guns.md')
if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['table']: table()
    elif a and a[0] == 'past': print(past(int(a[1]), int(a[2])))
    elif a: t = ' '.join(a); print(find(t) or 'no such gun', '|', line(t))
    else: print(__doc__)
