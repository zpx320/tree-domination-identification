"""Maximum size of an accepted tree with no downward removable short path.

The input certificate recognizes equality at orders >=5 only. A removal
counts only when the remainder is accepted by that certificate.
"""
import io
import json
import sys
import zipfile
from pathlib import Path


def run(k):
    q = json.loads(Path(__file__).with_name('quotient.json').read_text())['quotients']['acceptance']
    u, j = {}, {}
    for args, v in q['rules']:
        if len(args) == 1:
            u[args[0]] = v
        else:
            x, y = args
            j[x,y] = j[y,x] = v
    roots = set(q['roots'])
    atom = q['atom']
    dead = q['dead']
    states = range(dead+1)
    def join(x,y):
        return j.get((x,y),dead)
    assert all(join(x,atom)==x for x in states)
    assert all(join(join(x,y),z)==join(x,join(y,z))
               for x in states for y in states for z in states)
    assert all((join(u.get(x,dead),y) in roots)==(join(x,u.get(y,dead)) in roots)
               for x in states for y in states)
    pairs = [(a,b) for a,b in j if j[a,b] in roots]
    # For each interior/exterior pair, store maximal order per shape:
    # 1..k = exact endpoint-rooted path; 0 = other (including longer).
    cap = 100
    tab = {p: ({1:1} if p[0] == atom else {}) for p in pairs}
    unary = [(a,b,(x,u[b])) for a,b in pairs for x in u
             if u[x] == a and b in u and (x,u[b]) in tab]
    joins = [(p,(x,j[y,b]),(y,j[x,b])) for p in pairs for a,b in [p]
             for x,y in j if x <= y and j[x,y] == a and
             (y,b) in j and (x,b) in j and (x,j[y,b]) in tab and (y,j[x,b]) in tab]
    for it in range(10000):
        new = {p:dict(d) for p,d in tab.items()}
        for a,b,s in unary:
            d = new[a,b]
            for l,n in tab[s].items():
                if l and b in roots:
                    continue
                h = l+1 if 0 < l < k else 0
                d[h] = max(d.get(h,0), min(cap,n+1))
        for p,s,t in joins:
            m = max(tab[s].values(),default=0)
            n = max(tab[t].values(),default=0)
            if min(m,n) >= 2:
                new[p][0] = max(new[p].get(0,0), min(cap,m+n-1))
        if new == tab:
            break
        tab = new
    else:
        raise AssertionError('no convergence')
    largest = max(n for (a,b),d in tab.items() if b == atom for n in d.values())
    print('K',k,'pairs',len(pairs),'iterations',it,'maximum (capped at 100)',largest)
    if k == 3:
        assert largest == 5


if __name__ == '__main__':
    for k in map(int,sys.argv[1:] or ['1','2','3','4','5','8']):
        run(k)
