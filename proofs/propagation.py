from critical import *
from collections import Counter
import sys
from response import trees,ph,live,rawflags,size,full,domrows,pretty
from check import step
from response import L
def jt(a,b):return tuple(sorted(a+b))
def arm(j):
    h=()
    for _ in range(j):h=(h,)
    return h
def attach(h,js):return tuple(sorted((h,)+tuple(arm(j-1) for j in js)))
short=lambda h:attach(h,(1,))
long=lambda h:attach(h,(1,2))
def dt(h):return size(h)-full(h)-min(domrows(h)[:2])
@lru_cache(None)
def shape(h):
    x=atom
    for child in h:x=glue(x,up(shape(child)))
    return x
def profile(h):
    def evaluate(t,C):
        p=L[0][1 if C else 2];base=0
        for child in t:
            q,w=evaluate(child,C);q,v=step(C,q);p,z=step(C,p,q)
            base+=w+v+z
        return p,base
    return tuple(evaluate(h,c) for c in (1,0))
def radius():
    leaf=U[O];f2=J[leaf][leaf];f3=J[f2][leaf];s4=J[leaf][U[leaf]]
    def success(a,b):
        return (J[U[a]][s4] in A and J[U[a]][f3] not in A
                and J[U[b]][leaf] in A and J[U[b]][s4] not in A)
    seed={(J[leaf][j],J[J[leaf][j]][f2]) for j in Q}
    seed={p for p in seed if dead not in p};nodes=list(sorted(seed));seen=set(nodes);edges={}
    for a,b in nodes:
        children={(J[U[a]][j],J[U[b]][j]) for j in Q}
        edges[a,b]={p for p in children if dead not in p}
        for p in sorted(edges[a,b]-seen):seen.add(p);nodes.append(p)
    end={p for p in nodes if success(*p)};good=set(end)
    while True:
        new={p for p,ys in edges.items() if ys&good}-good
        if not new:break
        good.update(new)
    a=seed&good;layers=[];hit=[]
    while a:
        if a&end:hit.append(len(layers))
        layers.append(len(a));a={v for p in a for v in edges[p] if v in good}
        assert len(layers)<10
    print('distance proof',len(nodes),len(end),len(good),layers,hit)
    assert hit==[3,4,6,7]
def mark(kids,sides):
    h=((),)*kids
    for side in sides:h=jt((h,),side)
    return h
def main():
    N,idx,edges=closure()
    count=Counter(map(category,N))
    assert (len(N),len(edges),count)==(152,11780,{'K':30,'Z':79,'-':43})
    # Distinguish equal old states with two different criticality statuses.
    witnesses={0:()}
    while True:
        changed=False
        for ix,k in edges:
            if all(i in witnesses for i in ix):
                h=(witnesses[ix[0]],) if len(ix)==1 else jt(*(witnesses[i] for i in ix))
                if k not in witnesses or (size(h),h)<(size(witnesses[k]),witnesses[k]):
                    witnesses[k]=h;changed=True
        if not changed:break
    # Check shapes against ALL supports, by explicit rooting and weak costs.
    def build(h):
        adj=[]
        def rec(v):
            r=len(adj);adj.append([])
            for ch in v:
                t=rec(ch);adj[t].append(r);adj[r].append(t)
            return r
        rec(h);return adj
    def root(g,i,par=-1):return tuple(sorted(root(g,j,i) for j in g[i] if j!=par))
    for k,h in witnesses.items():
        if size(h)<5:continue
        g=build(h);ws=[sum(rawflags(root(g,j,i))[0] for j in ns if len(g[j])>1) for i,ns in enumerate(g) if any(len(g[j])==1 for j in ns)]
        assert category(N[k])==('-' if dt(h) else 'Z' if 0 in ws else 'K')
    radius()
    for i in live:
        if ph[i][:2]!=(1,0):continue
        for extra in [(arm(1),),(((),((),)),)]:
            assert rawflags(jt(trees[i],extra))==(0,1,1,1,1)
    # Distance-seven witness. Side trees are rooted at their gluing point.
    sides=[arm(1),(),arm(3),arm(2),(((),()),),(),()]
    h=mark(1,sides);h2=mark(3,sides)
    assert rawflags(h)[:2]==(1,0) and size(h)==18
    assert (category(shape(short(h))),category(shape(long(h))),dt(short(h2)),dt(long(h2)))==('Z','K',0,1)
    # Arbitrarily remote changes when the entire end is excised.
    prefix=[(),jt(arm(2),arm(3))]
    def init(l):return mark(l,prefix)
    def repeat(h):return jt((h,),arm(2))
    def finish(h):return jt((h,),arm(5))
    h,z=init(1),init(3);h1,z1=repeat(h),repeat(z)
    assert shape(h)==shape(h1)
    for a,b in [(h,h1),(z,z1)]:
        for (p,m),(q,n),diff in zip(profile(a),profile(b),(2,1)):
            assert p==q and n-m==diff
    h,z=finish(h),finish(z)
    assert rawflags(h)==(1,0,0,1,0) and dt(h)==1
    assert category(shape(long(h)))=='K' and (dt(z),dt(long(z)))==(2,1)
    print('all proofs OK',count)
if __name__=='__main__':main()
