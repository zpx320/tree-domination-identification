"""Read-only proof checker. Reconstruct local operations on actual small marked trees."""
import json,sys,itertools
from functools import lru_cache
from pathlib import Path
S=('0000','0100','0101','1000','1011','1100','1101','1110','1111')
inf=10**6
def state(C,g,m):
    tags=[m&v for v in g];others=tags[1:]
    if not all(others):return None
    a=int(bool(m&1));e=int(bool(m&g[0]&~1))
    if not C:return 0 if a else 1 if e else 2
    if len(set(others))!=len(others):return None
    return S.index(f'{a}{e}{int(1 in others)}{int(tags[0] in others)}')
def examples(C):
    # Closed neighborhoods, root vertex 0. Parents chosen in increasing depth order.
    out={}
    for n in range(1,8):
        for parents in itertools.product(*(range(j) for j in range(1,n))):
            g=[1<<i for i in range(n)]
            for j,i in enumerate(parents,1):g[i]|=1<<j;g[j]|=1<<i
            for mask in range(1<<n):
                i=state(C,g,mask)
                if i is not None:out.setdefault(i,(g,mask))
        if len(out)==(9 if C else 3):return out
    raise AssertionError
def setup(C):
    ex=examples(C);L={};J={}
    for i,(g,m) in ex.items():
        for b in (0,1):
            h=[3]+[x<<1 for x in g];h[1]|=1
            L[i,b]=state(C,h,2*m+b)
        for j,(h,n) in ex.items():
            if (m^n)&1:J[i,j]=None;continue
            def shift(x):return (x&1)|((x&~1)<<(len(g)-1))
            merged=[g[0]|shift(h[0])]+g[1:]+[shift(x) for x in h[1:]]
            J[i,j]=state(C,merged,m|shift(n))
    return ex,L,J
data=[setup(C) for C in (0,1)]
def complete(C,i):
    if i is None:return False
    g,m=data[C][0][i]
    tags=[m&v for v in g]
    return all(tags) and (not C or len(set(tags))==len(tags))
def norm(C,rows):
    ex,_,J=data[C];base=min(v for i,v in rows if i is not None)
    cost={}
    for i,v in rows:
        if i is not None and v<=base+1+(ex[i][1]&1 if C else 0):
            cost[i]=min(v,cost.get(i,inf))
    keep=set()
    for j in ex:
        ok=[(v,i) for i,v in cost.items() if complete(C,J[i,j])]
        if ok:keep.add(min(ok)[1])
    b=min(cost[i] for i in keep)
    return tuple(cost[i]-b if i in keep else 9 for i in range(len(ex))),b
@lru_cache(None)
def step(C,p,q=None):
    ex,L,J=data[C]
    if q is None:return norm(C,[(L[i,b],v+b) for i,v in enumerate(p) if v!=9 for b in (0,1)])
    return norm(C,[(J[i,j],v+w-(ex[i][1]&1)) for i,v in enumerate(p) if v!=9 for j,w in enumerate(q) if w!=9])
def check(path):
    obj=json.loads(Path(path).read_text());L=[(n,tuple(c),tuple(d)) for n,c,d in obj['labels']]
    P=obj['potential'];idx={x:i for i,x in enumerate(L)}
    assert len(idx)==len(P)==len(L)==len(obj['witnesses'])
    seed=(1,*(norm(C,[(state(C,[1],b),b) for b in (0,1)])[0] for C in (1,0)))
    assert L[0]==seed and P[0]==1
    def tr(ix):
        n,c,d=L[ix[0]]
        if len(ix)==1:
            p,i=step(1,c);q,j=step(0,d)
            return idx[min(5,n+1),p,q],1-i-j
        m,a,b=L[ix[1]];p,i=step(1,c,a);q,j=step(0,d,b)
        return idx[min(5,n+m-1),p,q],-1-i-j
    def replay(t):
        if t==['leaf']:return 0,1
        ix,kids=t;vs=[replay(s) for s in kids]
        assert ix==[i for i,b in vs]
        k,w=tr(ix);return k,w+sum(b for i,b in vs)
    for i,w in enumerate(obj['witnesses']):assert replay(w)==(i,P[i])
    tight=[];roots=set()
    for i,(n,c,d) in enumerate(L):
        for ix in [(i,)]+[(i,j) for j in range(i+1)]:
            k,w=tr(ix);s=w+sum(P[j] for j in ix)-P[k];assert s>=0
            if s==0:tight.append((k,ix))
        if n==5:
            final=P[i]-sum(min(v for j,v in enumerate(p) if v!=9 and complete(C,j)) for C,p in [(1,c),(0,d)])
            assert final>=0
            if final==0:roots.add(i)
    live=set(roots)
    while True:
        new={i for k,ix in tight if k in live for i in ix}-live
        if not new:break
        live.update(new)
    assert roots==set(obj['roots']) and live==set(obj['live'])
    assert {(k,ix) for k,ix in tight if k in live}=={(k,tuple(ix)) for k,ix in obj['rules']}
    print('checked',len(P),'witnesses;',len(live),'live labels;',len(obj['rules']),'active productions')
if __name__=='__main__':check(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('grammar.json'))
