#!/usr/bin/env python3
"""Do we already have this part, or this gun?
  parts.py slot under            every part that goes in a slot (under, barrel, muzzle, bayonet, stock, grip, mag, optic, vent, feeder ...)
  parts.py find knife blade      every part whose name or rule has any of these words
  parts.py gun Crimson           a gun by our name or by the game's, with its entry and what's built into it
"""
import os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), *[os.pardir] * 4)); sys.dont_write_bytecode = True
sys.path.insert(0, R + '/wh40k_gear'); import attachments as A
RAR = {'C': 'common', 'U': 'uncommon', 'R': 'rare', 'X': 'epic'}
def show(x): print(f"- {x[1]} [{x[0]}] {RAR.get(x[2], x[2])}, {x[3]}, {'custom' if x[7] else 'in shops'}; fits {'/'.join(sorted(x[4] or ()))}{' only ' + x[5] if x[5] else ''}\n    {x[8]}")
how, words = (sys.argv[1], sys.argv[2:]) if len(sys.argv) > 2 else (sys.exit(__doc__))
if how == 'slot':
    for x in A.A:
        if x[3] in words: show(x)
elif how == 'find':
    rx = re.compile('|'.join(map(re.escape, words)), re.I)
    for x in A.A:
        if rx.search(x[1] + ' ' + x[8]): show(x)
    for g, ps in A.PERMANENT.items():
        for q in ps:
            if not isinstance(q, str) and rx.search(' '.join(q)): print(f"- built into {g} only, not in the roller: {q[0]} ({q[1]}): {q[2]}")
elif how == 'gun':
    w = ' '.join(words).lower(); D = R + '/wh40k_gear/catalogue/'; n = 0
    for f in sorted(os.listdir(D)):
        for l in open(D + f, encoding='utf-8'):
            if l.startswith('**') and w in l.split(').')[0].lower(): print(f'{f}: {l.strip()[:900]}\n'); n += 1
    for g, ps in A.PERMANENT.items():
        if w in g.lower(): print('built in:', g, ps)
    print(n, 'found' if n else 'found: it is not in the game')
