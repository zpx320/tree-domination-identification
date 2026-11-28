from functools import lru_cache
from itertools import product
from pathlib import Path
import json
old=json.loads(Path(__file__).with_name('quotient.json').read_text())['quotients']['acceptance']
O=old['atom'];dead=old['dead'];A=set(old['roots'])
body={tuple(ix):k for ix,k in old['rules']}
Q=range(dead+1)
U=[body.get((i,),dead) for i in Q]
J=[[body.get(tuple(sorted((i,j))),dead) for j in Q] for i in Q]
D=[sum(1<<j for j in Q if J[i][j] in A) for i in Q]
assert all(J[O][i]==i for i in Q)
assert all(J[i][J[j][k]]==J[J[i][j]][k] for i,j,k in product(Q,repeat=3))
assert all((J[U[i]][j] in A)==(J[i][U[j]] in A) for i,j in product(Q,repeat=2))
fork=J[U[O]][U[O]]
@lru_cache(None)
def pull(mask,param):
    row=U if param<0 else J[param]
    return sum(1<<i for i,j in enumerate(row) if (mask>>j)&1)
def pack(q,z,m,c):
    return (q,z,m&D[q],bool(c and q in A)) if q!=dead else (dead,2,0,False)
atom=pack(O,0,0,False)
def up(x):
    q,z,m,c=x
    a=U[q];b=pull(m,-1)
    if z==0:b|=D[J[a][fork]]
    return pack(a,1,b,U[J[q][fork]] in A)
def glue(x,y):
    q,z,m,c=x;p,k,n,t=y
    return pack(J[q][p],min(2,z+k),pull(m,p)|pull(n,q),(c and k==0) or (t and z==0))
def category(x):
    q,z,m,c=x
    return ('Z' if c or m&(1<<O) else 'K') if q in A else '-'
def closure():
    nodes=[atom];idx={atom:0};edges=[]
    def add(x):
        if x not in idx:idx[x]=len(nodes);nodes.append(x)
        return idx[x]
    for i,x in enumerate(nodes):
        edges.append(((i,),add(up(x))))
        for j in range(i+1):
            edges.append(((i,j),add(glue(x,nodes[j]))))
    return nodes,idx,edges
if __name__=='__main__':
    from collections import Counter
    n,idx,e=closure();print(len(n),len(e),Counter(map(category,n)),flush=True)
