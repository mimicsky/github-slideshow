#!/usr/bin/env python3
"""Every gun in the game as the roller sees it, so a rename or a rule change can be compared.
  snap.py save before.json      before you touch anything
  snap.py diff before.json      after: lists every gun that behaves differently (slots, built-in parts, what fits). Only what you meant should be there."""
import sys,json,re,importlib
how,out=sys.argv[1:3]; root=__import__('os').path.abspath(__file__).split('/.claude/')[0]; sys.dont_write_bytecode=True; sys.path.insert(0,root+'/wh40k_gear'); import attachments as A, role_weapons as R
e=json.load(open(root+'/wh40k_gear/enemies.json')); p=json.load(open(root+'/wh40k_gear/pools.json')); L=[]
def walk(v,path):
    if isinstance(v,dict):
        for k,x in v.items(): walk(x,path+'/'+str(k))
    elif isinstance(v,list):
        for i,x in enumerate(v): walk(x,path+f'[{i}]')
    elif isinstance(v,str) and len(v)>3: L.append((path,v))
walk(e,'e'); walk(p,'p'); walk(R.ROLE_WEAPONS,'r')
memo={}                                                      # the same gun is on many lists: work it out once
def look(s):
    if s not in memo:
        gs=A.guns_in(s); memo[s]=[[(t,sorted(k),n) for t,l,n,k,src in gs],A.open_slots(s),[[q[1:] and [list(z) for z in q[1]]] for q in A.permanent(s)],sorted({a[0] for a in A.A for g in gs if g[0] and a[4] and g[0] in a[4] and (a[5] is None or re.search(a[5],g[4]))})]
    return memo[s]
r=[(pa,s,*look(s)) for pa,s in L]
r=json.loads(json.dumps(r))
if how=='save': json.dump(r,open(out,'w')); print(len(r),'saved')
else:
    b=json.load(open(out))
    if len(b)!=len(r):                                       # something new went in, so line the lists up by name, not by place
        o={x[1]:x for x in b}; print('new:',sorted({y[1][:70] for y in r if y[1] not in o})); r=[y for y in r if y[1] in o]; b=[o[y[1]] for y in r]
    d=[(x[1],y[1],[w for w,i in (('built in',2),('open slots',3),('comes with',4),('what fits',5)) if x[i]!=y[i]]) for x,y in zip(b,r) if x[2:]!=y[2:]]
    print(len(b),len(r),'entries;',len(d),'behave differently'); [print(' -',a[:70],'->' if a!=c else '',c[:70] if a!=c else '',w) for a,c,w in d]
