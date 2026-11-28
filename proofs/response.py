import json,itertools
from collections import defaultdict,Counter
from pathlib import Path
from functools import lru_cache
def load():
    return json.loads(Path(__file__).with_name('grammar.json').read_text())
g=load()
L=[(n,tuple(c),tuple(d)) for n,c,d in g['labels']]
live=g['live'];P=g['potential'];roots=set(g['roots']);rules={tuple(ix):k for k,ix in g['rules']}
# Ordered rooted tree: () is a vertex; children are rooted trees.
def size(h):return 1+sum(map(size,h))
def lift(h):return (h,)
def join(h,k):return tuple(sorted(h+k))
def pretty(h):return '('+''.join(map(pretty,h))+')'
trees={0:()}
while True:
    changed=False
    for ix,k in rules.items():
        if not all(i in trees for i in ix):continue
        h=lift(trees[ix[0]]) if len(ix)==1 else join(*(trees[i] for i in ix))
        if k not in trees or (size(h),h)<(size(trees[k]),trees[k]):
            trees[k]=h;changed=True
    if not changed:break
assert len(trees)==len(live)
# Compute full costs by cutting the raw four-bit problem without any pruning.
states=list(itertools.product(range(2),repeat=4))
@lru_cache(None)
def transition(i,j):
    a,e,h,t=i;A,E,H,T=j
    if a!=A or h and H:return None
    return a,e or E,h or H,(t and not E) or (T and not e)
@lru_cache(None)
def idrows(tree):
    p={(0,0,0,0):0,(1,0,0,0):1}
    for child in tree:
        nxt={}
        for (a,e,h,t),u in idrows(child).items():
            for x in (0,1):
                if not(a or e or x) or (t and not x):continue
                j=(x,a,x and not(a or e),not e or(not x and h))
                for i,v in p.items():
                    k=transition(i,j)
                    if k is not None:nxt[k]=min(nxt.get(k,10**6),v+u+x-i[0])
        p=nxt
    return p
@lru_cache(None)
def domrows(tree):
    p=[1,10**6,0]
    for child in tree:
        a,b,u=domrows(child)
        A,B,U=p
        p=[A+min(a,b,u),min(B+min(a,b),U+a),U+b]
    return p
def full(h):
    return min((v for (a,e,s,t),v in idrows(h).items() if (a or e) and not t),default=float('inf'))
def integral(h):
    A=((((),),),)
    def probe(n,block=False):
        return full(((),)*n+(h,)+((A,) if block else ()))
    alpha=probe(3)-3;w=size(h)-min(domrows(h))-alpha
    return (w,int(probe(2,True)==alpha+4),int(probe(1,True)==alpha+3),int(full(h)==alpha),int(probe(1)==alpha+1))
def rawflags(h):
    tab=idrows(h);d=min(domrows(h))
    alpha=min(v for (a,e,s,t),v in tab.items() if a or e)
    opts=[(a,e,t) for (a,e,s,t),v in tab.items() if (a or e) and v==alpha]
    R=any(a for a,e,t in opts);E=any(a and e for a,e,t in opts)
    F=any(not t for a,e,t in opts);FR=any(a and not t for a,e,t in opts)
    return (size(h)-d-alpha,int(R),int(E),int(F),int(E or FR))
ph={i:rawflags(trees[i]) for i in live}
for i,h in trees.items():
    assert integral(h)==ph[i]
groups=defaultdict(list)
for i in live:groups[ph[i]].append(i)
def op(i,j=None):
    return rules.get((i,) if j is None else tuple(sorted((i,j),reverse=True)))
def distinct_test():
    out={}
    for key,ids in groups.items():
        for i,j in itertools.combinations(ids,2):
            for name,k,a,b in [('accept',None,i in roots,j in roots)]+[('up',None,op(i),op(j))]+[('join',k,op(i,k),op(j,k)) for k in live]:
                kind= 'accept' if name=='accept' and a!=b else None
                if name!='accept':
                    if (a is None)!=(b is None):kind=name+'_domain'
                    elif a is not None and ph[a]!=ph[b]:kind=name+'_output'
                if kind:
                    cost=(size(trees[i])+size(trees[j])+(size(trees[k]) if k is not None else 0),i,j,-1 if k is None else k)
                    if kind not in out or cost<out[kind][0]:out[kind]=(cost,key,a,b)
    return out
if __name__=='__main__':
 for key,ids in sorted(groups.items()):
    rep=min(ids,key=lambda i:(size(trees[i]),i));print(''.join(map(str,key)),len(ids),rep,pretty(trees[rep]),','.join(map(str,ids)))
 print('splits',distinct_test())
 for sort,((_,i,j,k),key,a,b) in distinct_test().items():
    print(sort,[(x,pretty(trees[x]),size(trees[x]),ph[x]) for x in [i,j,k] if x>=0],a,b)
 print('order',max(map(size,trees.values())))
