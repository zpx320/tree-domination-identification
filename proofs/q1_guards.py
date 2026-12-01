"""Direct tests for the three unlabeled pendant extensions."""
from itertools import combinations
from q1_paths import key, values


def arm(t, r, k):
    s = {v:set(ws) for v,ws in t.items()}
    for _ in range(k):
        w = max(s)+1
        s[r].add(w)
        s[w] = {r}
        r = w
    return s,r


def profile(t,r):
    # d, root-forced domination, alpha, alpha_R, alpha_E, alpha_FR,
    # weak-with-selected-neighbor, full-with-root-and-no-singleton-root.
    vals = [float('inf')]*8
    for k in range(len(t)+1):
        for c in combinations(t,k):
            x = set(c)
            ids = {v:frozenset((t[v]|{v}) & x) for v in t}
            others = [z for v,z in ids.items() if v != r]
            if not all(others):
                continue
            def put(i):
                vals[i] = min(vals[i],k)
            put(0)
            if r in x:
                put(1)
            if len(set(others)) != len(others):
                continue
            if x & t[r]:
                put(6)
            if not ids[r]:
                continue
            put(2)
            if r in x:
                put(3)
                if x & t[r]:
                    put(4)
                if ids[r] not in others:
                    put(5)
                    if {r} not in ids.values():
                        put(7)
    return vals


def predicted(t,r):
    d,h,a,ar,ae,afr,b,c = profile(t,r)
    def two(d,a,ae,afr):
        return (1+d, 2+a-int(min(ae,afr)==a))
    s,v = arm(t,r,1)
    e,_,z,_,ze,zfr,_,_ = profile(s,v)
    return [(min(h,1+d),min(c,1+b)),two(d,a,ae,afr),two(e,z,ze,zfr)]


if __name__ == '__main__':
    layer = [{0:set()}]
    tested = 0
    for n in range(2,9):
        nxt = {}
        for t in layer:
            for r in t:
                s,_ = arm(t,r,1)
                nxt.setdefault(key(s),s)
        layer = list(nxt.values())
        if n >= 3:
            for t in layer:
                for r in t:
                    for k,p in enumerate(predicted(t,r),1):
                        actual = values(arm(t,r,k)[0])
                        assert actual == p, (n,r,k,p,actual)
                        tested += 1
    print('direct cost comparisons:',tested)
