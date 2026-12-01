"""Check the mixed heavy/light leaf-cluster theorem without any automaton."""
from itertools import product

from q3_witness import costs


def build(edges, leaf_counts, lengths):
    g = {i:set() for i in range(len(leaf_counts))}
    def extend(v):
        i = len(g)
        g[i] = {v}
        g[v].add(i)
        return i
    for (a,b),m in zip(edges,lengths):
        for _ in range(m):
            a=extend(a)
        g[a].add(b)
        g[b].add(a)
    for i,n in enumerate(leaf_counts):
        for _ in range(n):
            extend(i)
    return g


def allowed(edges, leaf_counts, lengths):
    good = ({0}, {0,1,3}, {0,1,3,6})
    return all(m in good[(leaf_counts[a]==2)+(leaf_counts[b]==2)]
               for (a,b),m in zip(edges,lengths))


def main():
    for m in range(7):
        graph=build([(0,1)],[2,2],[m])
        print("two light ends",m,*costs(graph))
    count=eq=0
    # Exact optimal costs. All parameters below are labelled configurations.
    cases = [([(0,1)], 12),
             ([(0,1),(1,2)], 6),
             ([(0,1),(1,2),(2,3)], 3),
             ([(0,1),(0,2),(0,3)], 3)]
    for edges,bound in cases:
        r=len(edges)+1
        for leaves in product(*[(2,3,4) if sum(v in e for e in edges)==1 else (3,4)
                                 for v in range(r)]):
            for lengths in product(range(bound+1),repeat=len(edges)):
                if r>=4 and sum(lengths)>3:
                    continue
                t=build(edges,leaves,lengths)
                d,i=costs(t)
                assert d==r+sum(m//3 for m in lengths)
                assert (d+i==len(t))==allowed(edges,leaves,lengths), (edges,leaves,lengths,d,i)
                count+=1
                eq+=d+i==len(t)
    print("labelled skeleton configurations, equality:",count,eq)


if __name__ == "__main__":
    main()
