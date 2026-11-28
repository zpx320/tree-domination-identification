from propagation import *
from itertools import combinations
def run():
    cases=0
    for parents in [(0,),(0,1),(0,1,2),(0,0,0),(0,1,2,3),(0,1,1,2)]:
        r=len(parents)+1;E=[(i,p) for i,p in enumerate(parents,1)]
        degree=[sum(x in e for e in E) for x in range(r)]
        for mask in range(1<<len(E)):
            f=[e for i,e in enumerate(E) if mask>>i&1];ends=[x for e in f for x in e]
            cover=min(z.bit_count() for z in range(1<<r) if all(z>>x&1 or z>>y&1 for x,y in f))
            for a in range(1<<r):
                g=[[] for _ in range(r)]
                def edge(i,j):g[i].append(j);g[j].append(i)
                def leaf(i):
                    j=len(g);g.append([]);edge(i,j);return j
                for x,y in E:
                    if (x,y) in f:edge(leaf(x),y)
                    else:edge(x,y)
                for x in range(r):
                    y=leaf(x);leaf(y)
                    if a>>x&1:leaf(leaf(y))
                def rt(i,p):return tuple(sorted(rt(j,i) for j in g[i] if j!=p))
                h=rt(0,-1);l=a.bit_count()
                assert min(domrows(h)[:2])==r+l+cover and full(h)==2*r+l
                want='-' if len(f)!=cover else 'K' if all(degree[x]>=2 for x in ends) else 'Z'
                assert category(shape(h))==want
                cases+=1
    print('decorated subdivision cases',cases)
if __name__=='__main__':run()
