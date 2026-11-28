from functools import lru_cache
from itertools import product, combinations
S=[tuple(map(int,s)) for s in ('0000','0100','0101','1000','1011','1100','1101','1110','1111')]
D=range(3)
def ctr(i,a):
    A,e,h,t=S[i]
    if not(A or e or a) or (t and not a):return None
    return S.index((a,A,a and not(A or e),not e or (not a and h)))
def cjoin(i,j):
    a,e,h,t=S[i];A,E,H,T=S[j]
    if a!=A or h and H:return None
    return S.index((a,e or E,h or H,(t and not E) or (T and not e)))
def dtr(i,a):
    if a:return 0
    return {0:1,1:2,2:None}[i]
def djoin(i,j):
    if i==j==0:return 0
    if i and j:return 2 if i==j==2 else 1
    return None
def norm(C,rows):
    size=9 if C else 3; a=[999]*size
    for i,v in rows:
        if i is not None:a[i]=min(a[i],v)
    m=min(a);assert m<999
    return tuple(v-m if v-m<=(1+S[i][0] if C else 1) else 9 for i,v in enumerate(a)),m
def tip(C):
    return norm(C,[(0,0),(3,1)] if C else [(0,1),(2,0)])[0]
@lru_cache(None)
def lift(C,p):
    return norm(C,((ctr(i,b) if C else dtr(i,b),v+b) for i,v in enumerate(p) if v!=9 for b in range(2)))
@lru_cache(None)
def join(C,p,q):
    return norm(C,((cjoin(i,j) if C else djoin(i,j),v+w-(S[i][0] if C else int(i==0))) for i,v in enumerate(p) if v!=9 for j,w in enumerate(q) if w!=9))
def end(C,p):
    return min(v for i,v in enumerate(p) if v!=9 and ((S[i][0] or S[i][1]) and not S[i][3] if C else i<2))


raw=norm
def compress(C,rows):
    p,b=raw(C,rows)
    keep=set()
    for q in range(len(p)):
        ok=[]
        for i,v in enumerate(p):
            if v==9:continue
            j=cjoin(i,q) if C else djoin(i,q)
            if j is not None and ((S[j][0] or S[j][1]) and not S[j][3] if C else j<2):
                ok.append((v,i))
        if ok:keep.add(min(ok)[1])
    m=min(p[i] for i in keep)
    return tuple(v-m if i in keep else 9 for i,v in enumerate(p)),b+m

norm=compress
def unary(x):
    n,c,d=x
    p,i=lift(1,c);q,j=lift(0,d)
    return (min(5,n+1),p,q),1-i-j
def binary(x,y):
    n,c,d=x;m,a,b=y
    p,i=join(1,c,a);q,j=join(0,d,b)
    return (min(5,n+m-1),p,q),-1-i-j
def verify():
    seed=(1,tip(1),tip(0))
    L=[seed];idx={seed:0};rules=[]
    def add(x):
        if x not in idx:idx[x]=len(L);L.append(x)
        return idx[x]
    for i,x in enumerate(L):
        y,w=unary(x);rules.append((add(y),w,(i,)))
        for j in range(i+1):
            y,w=binary(x,L[j]);rules.append((add(y),w,(i,j)))
    inf=10**9;P=[inf]*len(L);P[0]=1
    witnesses=[None]*len(L);witnesses[0]=('leaf',)
    for _ in range(len(L)+1):
        changed=False
        for k,w,children in rules:
            if any(P[i]==inf for i in children):continue
            val=w+sum(P[i] for i in children)
            if val<P[k]:
                P[k]=val;witnesses[k]=(children,tuple(witnesses[i] for i in children));changed=True
        if not changed:break
    assert not changed and max(P)<inf
    from functools import lru_cache
    @lru_cache(None)
    def replay(t):
        if t==('leaf',):return seed,1
        ix,kids=t
        items=[replay(kid) for kid in kids]
        assert all(L[i]==v for i,(v,m) in zip(ix,items))
        out,w=unary(items[0][0]) if len(ix)==1 else binary(items[0][0],items[1][0])
        return out,w+sum(m for v,m in items)
    assert all(replay(t)==(x,m) for t,x,m in zip(witnesses,L,P))
    tight=[]
    for k,w,ix in rules:
        slack=w+sum(P[i] for i in ix)-P[k]
        assert slack>=0
        if slack==0:tight.append((k,ix))
    def terminal(i):
        n,c,d=L[i]
        return P[i]-end(1,c)-end(0,d)
    good={i for i,(n,c,d) in enumerate(L) if n>=3 and terminal(i)==0}
    neg=[(i,terminal(i)) for i,(n,c,d) in enumerate(L) if n>=3 and terminal(i)<0]
    assert all(L[i][0]==4 for i,v in neg)
    # Only size >=5 uses general nonnegativity. Small trees are tested separately.
    roots={i for i in good if L[i][0]==5}
    live=set(roots)
    while True:
        new={i for k,ix in tight if k in live for i in ix}-live
        if not new:break
        live.update(new)
    active=[(k,x) for k,x in tight if k in live]
    print('q labels rules p_range tight roots live live_rules seed',len({(c,d) for n,c,d in L}),len(L),len(rules),(min(P),max(P)),len(tight),len(roots),len(live),len(active),P[0])
    assert P[0]==1
    assert (len({(c,d) for n,c,d in L}),len(L),len(rules),len(tight),len(roots),len(live),len(active))==(589,595,177905,13356,89,122,1906)
    assert len({L[i][1:] for i in live})==117
    assert sum(len(ix)==1 for _,ix in active)==98
    if '--export' in __import__('sys').argv:
        import json
        from pathlib import Path
        Path('grammar.json').write_text(json.dumps(dict(labels=L,potential=P,
            witnesses=witnesses,roots=sorted(roots),live=sorted(live),rules=active)))
    return L,P,active,roots,live


seed=(1,tip(1),tip(0))
def up(x,k):
    z,b=x
    for _ in range(k):
        z,w=unary(z);b+=w
    return z,b
def merge(x,y):
    z,w=binary(x[0],y[0]);return z,x[1]+y[1]+w
def arms(js):
    x=seed,1
    for j in js:x=merge(x,up((seed,1),j))
    return x
def value(x):
    z,b=x
    return b-end(1,z[1])-end(0,z[2])
def step(x,k,a):return merge(up(x,k),arms(a))

def straight(j):
    return up((seed,1),j-1)
def small(j):
    g=[[] for _ in range(4+j)]
    for u,v in [(0,1),(0,2),(0,3),(0,4)]+[(v-1,v) for v in range(5,4+j)]:
        g[u].append(v);g[v].append(u)
    N=[(1<<u)+sum(1<<v for v in row) for u,row in enumerate(g)]
    dom=code=len(g)
    for mask in range(1<<len(g)):
        tags=[mask & row for row in N]
        if all(tags):
            dom=min(dom,mask.bit_count())
            if len(set(tags))==len(N):code=min(code,mask.bit_count())
    return dom,code
verify()
assert [small(j) for j in range(1,9)]==[(1,4),(2,4),(2,5),(2,5),(3,6),(3,6),(3,7),(4,7)]
a,b=straight(8),straight(14)
assert a[0]==b[0] and b[1]-a[1]==1
assert arms((1,)*3)[0][1:]==arms((1,)*4)[0][1:]
s0=arms((1,1))
s1=step(s0,1,(1,))
s2=step(s1,1,(1,))
ss=[s0,s1,s2]
assert len(set(ss))==3
assert [[ss.index(step(s,1,arm)) for arm in [(1,),(1,5)]] for s in ss]==[[1,2],[2,2],[2,2]]
assert all(value(step(s,1,(1,1)))==0 for s in ss)
print('direct subsets and decorated spine: OK')
