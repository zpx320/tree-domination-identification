from refine import *
def compact(with_phi=True):
    rounds,c=partitions(with_phi)
    def read(x):
        if x is None or x==-1:return ('dead',)
        return (x in roots,ph[x]) if with_phi else (x in roots,)
    ids=live+[-1]
    def test(i,t):
        return read(i) if t=='base' else read(op(i) if t=='U' else op(i,t))
    pairs=[(i,j) for i,j in itertools.combinations(ids,2) if c[i]!=c[j] and read(i)==read(j)]
    tests=['U']+live
    chosen=[]
    while pairs:
        t=max(tests,key=lambda t:sum(test(i,t)!=test(j,t) for i,j in pairs))
        rest=[(i,j) for i,j in pairs if test(i,t)==test(j,t)]
        assert len(rest)<len(pairs)
        pairs=rest;chosen.append(t);tests.remove(t)
    signatures={i:(read(i),tuple(test(i,t) for t in chosen)) for i in ids}
    assert len(set(signatures.values()))==len(set(c.values()))
    out={}
    for ix,k in rules.items():
        key=tuple(sorted(c[i] for i in ix))
        assert out.setdefault(key,c[k])==c[k]
    for i in live:
        for j in live:
            assert (op(i,j)!=None)==(tuple(sorted((c[i],c[j]))) in out)
        assert (op(i)!=None)==((c[i],) in out)
    return chosen,c,out
if __name__=='__main__':
 for b in (False,True):
    seq,c,out=compact(b)
    print(b,seq,len(set(c.values()))-1,len(set(c[i] for i in roots)),Counter(map(len,out)))
