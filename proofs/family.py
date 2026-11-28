from response import *
def graph(base,clusters):
    g=[list(row) for row in base];ys=[]
    def add(i):
        n=len(g);g.append([i]);g[i].append(n);return n
    for i,seq in enumerate(clusters):
        for l in seq:
            y=add(i);ys.append(y)
            for _ in range(l):add(y)
    return g,ys
def rooted(g,i,par=-1):
    return tuple(sorted(rooted(g,j,i) for j in g[i] if j!=par))
def exact(g):
    neighborhoods=[(1<<i)+sum(1<<j for j in row) for i,row in enumerate(g)]
    dom=code=len(g)
    for m in range(1<<len(g)):
        V=[m&z for z in neighborhoods]
        if all(V):
            dom=min(dom,m.bit_count())
            if len(set(V))==len(g):code=min(code,m.bit_count())
    return dom,code
def run():
    cases=direct=0;cc=Counter()
    for base in [[[1],[0]],[[1],[0,2],[1]],[[1],[0,2],[1,3],[2]],[[1,2,3],[0],[0],[0]]]:
        for seqs in itertools.product([(1,),(2,),(3,),(1,1),(1,2),(2,2),(2,3)],repeat=len(base)):
            ok=all(1 in s for s in seqs)
            special=len(base)==2 and any(a==(1,) and set(b)=={2} for a,b in (seqs,seqs[::-1]))
            pred='K' if special or all(s==(1,) for s in seqs) else 'Z' if ok else 'strict'
            g,ys=graph(base,seqs);h=rooted(g,0)
            d,c=min(domrows(h)[:2]),full(h)
            if len(g)<=13:
                assert (d,c)==exact(g);direct+=1
            assert d==len(ys)
            if d+c==len(g):
                ws=[rawflags(rooted(g,g[y][0],y))[0] for y in ys]
                result='K' if all(w==1 for w in ws) else 'Z'
            else:assert d+c<len(g);result='strict'
            assert result==pred,(seqs,result,pred)
            cases+=1;cc[result]+=1
    print('decorations',cases,direct,dict(cc))
if __name__=='__main__':run()
