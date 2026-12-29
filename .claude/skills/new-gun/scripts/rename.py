#!/usr/bin/env python3
"""Rename guns everywhere they're current: rename.py map.json   {"Old": "New", ...}   (the names inside the quotes)
Touches the catalogue (headings, links, bullets), the parts list, the roller's own rules, enemies, shops, jobs, bestiary, codex, sheet, inventory and the
workbench. Leaves the book, the day log, the archive, dm-notes and dm-calls alone: they're history, and a search for the old word still finds them.
"loose" words ({"loose": [...]}) are also changed where they stand with no quotes round them; keep ordinary words (Handful, Needle) out of it."""
import glob, json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), *[os.pardir] * 4)) + '/'; C = 'campaigns/ash-on-ostrava/'
j = json.load(open(sys.argv[1], encoding='utf-8')); M, loose = j['names'], set(j.get('loose', [])); text = j.get('text', {})
F = [f for f in glob.glob(R + 'wh40k_gear/**/*', recursive=True) if f.endswith(('.md', '.py', '.json')) and not re.search(r'build_pools|audit|-draft', f)] + [R + x for x in (C + 'README.md', C + 'ash-on-ostrava-campaign-sheet.md', C + 'inventory.md', C + 'fight-card.md', C + 'schematics.md', C + 'world.md', C + 'team-manual/weapons.json', 'DND_CODEX.md')]      # gunstats.json is in wh40k_gear: its keys are handled below
slug = lambda h: re.sub(r'[^\w\- ]', '', h.lower()).strip().replace(' ', '-'); T = {f: open(f, encoding='utf-8').read() for f in F}; O = dict(T)
def sub(s, f):
    for a, b in text.items(): s = s.replace(a, b)
    for a, b in M.items():
        s = re.sub(r"'" + re.escape(a) + r"'", lambda m: f"'{b}'", s)
        s = re.sub(r'\*\*' + re.escape(a) + r'(:?)\*\*', lambda m: f'**{b}{m[1]}**', s)
        if f.endswith('.py'): s = re.sub(r"'" + re.escape(a.lower()) + r"'", lambda m: f"'{b.lower()}'", s); s = re.sub(r'^ "' + re.escape(a) + r'": \[', lambda m: f' "{b}": [', s, flags=re.M)
        if f.endswith('weapons.json'): s = s.replace('"n":' + json.dumps(a, ensure_ascii=False) + ',', '"n":' + json.dumps(b, ensure_ascii=False) + ',')
        if f.endswith('gunstats.json'): s = re.sub(r'^"' + re.escape(a) + r'(?=["|])', lambda m: '"' + b, s, flags=re.M)
        if a in loose: s = re.sub(r"(?<![\w'/#-])(?<!" + re.escape(b[:-len(a)] if b.endswith(a) else '\0') + r")" + re.escape(a) + r"(?![\w-])", lambda m: b, s)
    return s
heads = {}
for f in F:
    n = sub(T[f], f)
    if f.endswith('.md'):
        for x, y in zip(re.findall(r'^#+ (.*)$', T[f], re.M), re.findall(r'^#+ (.*)$', n, re.M)):
            if x != y: heads[slug(x)] = slug(y)
    T[f] = n
for f in F:
    if f.endswith('.md'): T[f] = re.sub(r'(\.md)?#([\w\-]+)\)', lambda m: (m[1] or '') + '#' + heads.get(m[2], m[2]) + ')', T[f])
for f in F:
    if T[f] != O[f]:
        if f.endswith('.json'): json.loads(T[f])
        open(f, 'w', encoding='utf-8').write(T[f]); print(os.path.relpath(f, R), sum(1 for a, b in zip(O[f].split('\n'), T[f].split('\n')) if a != b), 'lines')
print(len(heads), 'headings and their links')
