"""Exact pendant-path reduction experiment; standard library only."""
from itertools import combinations


def rooted(t, v, p):
    return '(' + ''.join(sorted(rooted(t, w, v) for w in t[v] if w != p)) + ')'


def key(t):
    return min(rooted(t, v, -1) for v in t)


def values(t):
    vs = list(t)
    n = len(vs)
    masks = [sum(1 << vs.index(w) for w in [v, *t[v]]) for v in vs]
    dom = None
    for k in range(1, n + 1):
        for choice in combinations(range(n), k):
            s = sum(1 << i for i in choice)
            hits = [m & s for m in masks]
            if 0 not in hits:
                if dom is None:
                    dom = k
                if len(set(hits)) == n:
                    return dom, k


def reductions(t):
    for v in t:
        if len(t[v]) != 1:
            continue
        removed = set()
        while len(removed) < 3 and len(t) - len(removed) > 3:
            removed.add(v)
            yield {u: t[u] - removed for u in t if u not in removed}
            w, = t[v] - (removed - {v})
            if len(t[w]) != 2:
                break
            v = w


def main(limit=11):
    current = {0: set()}
    layer = [current]
    eq = set()
    for n in range(2, limit + 1):
        nxt = {}
        for t in layer:
            for v in t:
                s = {u: set(adj) for u, adj in t.items()}
                s[n-1] = {v}
                s[v].add(n-1)
                nxt.setdefault(key(s), s)
        layer = list(nxt.values())
        if n < 3:
            continue
        stuck = count = 0
        first = None
        for h, t in nxt.items():
            if sum(values(t)) != n:
                continue
            count += 1
            if not any(key(s) in eq for s in reductions(t)):
                stuck += 1
                if first is None:
                    first = [(u, v) for u in t for v in sorted(t[u]) if u < v]
            eq.add(h)
        print(n, len(layer), count, stuck, first, flush=True)


if __name__ == '__main__':
    main()
