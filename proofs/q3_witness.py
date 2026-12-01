"""No automaton input. Exact transversals of closed-neighborhood families."""
from functools import lru_cache
from itertools import combinations
from q1_paths import values,key
from q1_guards import arm


def tau(edges):
    es = []
    for e in sorted(set(edges),key=int.bit_count):
        if not any(f&e==f for f in es):
            es.append(e)
    @lru_cache(None)
    def rec(rest):
        if not rest:
            return 0
        b = rest[0]
        best = float('inf')
        while b:
            v = b & -b
            b -= v
            best = min(best,1+rec(tuple(e for e in rest if not e&v)))
        return best
    return rec(tuple(es))


def masks(t):
    return {v:sum(1<<i for i in t[v]|{v}) for v in t}


def weak(ns):
    return [*ns,*(a^b for a,b in combinations(ns,2))]


def costs(t):
    ns = list(masks(t).values())
    return tau(ns),tau(weak(ns))


def certificate(t,s):
    ns = masks(t)
    bit = 1<<s
    other = [n for v,n in ns.items() if v!=s]
    edges = weak(other)
    b = tau(edges)
    h = tau(edges+[bit,ns[s]^bit]+[n&~bit for n in other])
    return b,h


def test():
    layer = [{0:set()}]
    count = 0
    for n in range(2,9):
        nxt = {}
        for t in layer:
            for r in t:
                s,_ = arm(t,r,1)
                nxt.setdefault(key(s),s)
        layer = list(nxt.values())
        if n<3:
            continue
        for t in layer:
            for s in {next(iter(adj)) for adj in t.values() if len(adj)==1}:
                b,h = certificate(t,s)
                plus = arm(arm(t,s,1)[0],s,1)[0]
                assert min(2+b,1+h)==values(plus)[1]
                count+=1
    print('Q3 direct support checks',count)
    t,s = {0:{1},1:{0}},0
    root=s
    for side in (1,0,3,2,-1,0,0):
        t,root = arm(t,root,1)
        if side>0:
            t,_ = arm(t,root,side)
        if side==-1:
            t,v = arm(t,root,1)
            t,_ = arm(arm(t,v,1)[0],v,1)
    short,u = arm(t,root,1)
    short,_ = arm(short,u,1)
    long,_ = arm(short,u,2)
    for tree,expected in [(short,False),(long,True)]:
        d,m = costs(tree)
        flags = {}
        for v in {next(iter(a)) for a in tree.values() if len(a)==1}:
            b,h = certificate(tree,v)
            flags[v] = min(b+2,h+1)<=m+1
        print('order,costs,noncritical supports',len(tree),d,m,[v for v in flags if not flags[v]])
        assert d+m==len(tree) and all(flags.values())==expected
    assert not (min(certificate(short,s)[0]+2,certificate(short,s)[1]+1)<=costs(short)[1]+1)


if __name__=='__main__':
    test()
