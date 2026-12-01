"""Q3: two local obstructions and their sharp radius. Python standard library.

No file, archive, equality table or K table is read.  The partial-code costs
regenerate ordinary equality; the support marker and geometry run on top.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from sys import argv


def obstruction(h, root):
    """Return 0 (reversible), 1 or 2, given M(h,root) is in K."""
    def children(v, parent):
        return [w for w in h[v] if w != parent]

    a = children(root, None)
    if len(a) != 1:
        return 0
    a = a[0]
    b = children(a, root)
    if len(b) != 1:
        return 0
    b = b[0]
    ys = children(b, a)
    if len(ys) >= 2:
        for y in ys:
            zs = children(y, b)
            if len(zs) >= 2 and any(len(h[z]) == 1 for z in zs):
                return 1
    if len(ys) == 1:
        y = ys[0]
        zs = children(y, b)
        if len(zs) == 2:
            for x, z in (zs, zs[::-1]):
                ends = children(x, y)
                if (len(ends) == 1 and len(h[ends[0]]) == 1
                        and any(len(h[w]) == 2 for w in children(z, y))):
                    return 2
    return 0


# Partial marked-tree slots: (root selected, selected neighbor, some nonroot
# has root-singleton code, some nonroot has the same code as root).
SLOTS = tuple(tuple(map(int, s)) for s in
              ('0000', '0100', '0101', '1000', '1011',
               '1100', '1101', '1110', '1111'))
EMPTY = 9


class Channel:
    """Exact single-root marked-set updates for one of the two optima."""
    def __init__(self, identify):
        self.identify = identify
        self.states = range(9 if identify else 3)
        if identify:
            def lift(i, x):
                a, e, h, t = SLOTS[i]
                if not (a or e or x) or (t and not x):
                    return None
                return SLOTS.index((x, a, x and not (a or e),
                                    not e or (not x and h)))

            def merge(i, j):
                a, e, h, t = SLOTS[i]
                b, f, k, u = SLOTS[j]
                if a != b or (h and k):
                    return None
                return SLOTS.index((a, e or f, h or k,
                                    (t and not f) or (u and not e)))

            self.picked = [s[0] for s in SLOTS]
            self.final = {i for i, (a, e, h, t) in enumerate(SLOTS)
                          if (a or e) and not t}
            atom = [(0, 0), (3, 1)]
        else:
            # 0: root selected; 1: root covered but unselected; 2: uncovered.
            def lift(i, x):
                return 0 if x else (1, 2, None)[i]

            def merge(i, j):
                if (i == 0) != (j == 0):
                    return None
                return min(i, j)

            self.picked = [1, 0, 0]
            self.final = {0, 1}
            atom = [(2, 0), (0, 1)]
        self.u = [[lift(i, x) for x in (0, 1)] for i in self.states]
        self.j = [[merge(i, j) for j in self.states] for i in self.states]
        self.atom, base = self.normalize(atom)
        assert base == 0

    def normalize(self, rows):
        raw = [100] * len(self.states)
        for i, v in rows:
            if i is not None:
                raw[i] = min(raw[i], v)
        m = min(raw)
        assert m < 100
        kept = [i for i in self.states
                if raw[i] <= m + 1 + self.identify * self.picked[i]]
        nominated = set()
        for j in self.states:
            available = [i for i in kept if self.j[i][j] in self.final]
            if available:
                nominated.add(min(available, key=lambda i: (raw[i], i)))
        base = min(raw[i] for i in nominated)
        return tuple(raw[i]-base if i in nominated else EMPTY
                     for i in self.states), base

    @lru_cache(None)
    def up(self, p):
        return self.normalize((self.u[i][x], v+x)
                              for i, v in enumerate(p) if v != EMPTY
                              for x in (0, 1))

    @lru_cache(None)
    def join(self, p, q):
        return self.normalize((self.j[i][j], v+w-self.picked[i])
                              for i, v in enumerate(p) if v != EMPTY
                              for j, w in enumerate(q) if w != EMPTY)

    def finish(self, p):
        return min(v for i, v in enumerate(p) if v != EMPTY and i in self.final)


def equality_algebra():
    """Regenerate ordinary equality (order >=5) without precomputed data."""
    code, dom = Channel(True), Channel(False)
    seed = 1, code.atom, dom.atom
    labels, index, rules = [seed], {seed: 0}, []

    def add(label, change, x, y=-1):
        if label not in index:
            index[label] = len(labels)
            labels.append(label)
        rules.append((index[label], change, x, y))

    for x, (n, p, r) in enumerate(labels):
        c, i = code.up(p)
        d, j = dom.up(r)
        add((min(5, n+1), c, d), 1-i-j, x)
        for y in range(x+1):
            m, q, s = labels[y]
            c, i = code.join(p, q)
            d, j = dom.join(r, s)
            add((min(5, n+m-1), c, d), -1-i-j, x, y)

    # Finite values are attained, by induction through each update. The final
    # inequalities are the converse lower bound by expression induction.
    potentials = [None] * len(labels)
    potentials[0] = 1
    for _ in range(len(labels)+1):
        changed = False
        for z, w, x, y in rules:
            if potentials[x] is None or (y >= 0 and potentials[y] is None):
                continue
            val = w + potentials[x] + (potentials[y] if y >= 0 else 0)
            if potentials[z] is None or val < potentials[z]:
                potentials[z] = val
                changed = True
        if not changed:
            break
    assert not changed and None not in potentials and potentials[0] == 1
    tight = []
    for z, w, x, y in rules:
        slack = w + potentials[x] + (potentials[y] if y >= 0 else 0) - potentials[z]
        assert slack >= 0
        if not slack:
            tight.append((z, x, y))
    final = set()
    for x, (n, p, q) in enumerate(labels):
        if n == 5:
            z = potentials[x]-code.finish(p)-dom.finish(q)
            assert z >= 0
            if z == 0:
                final.add(x)
    live = set(final)
    while True:
        new = {v for z, x, y in tight if z in live for v in (x, y) if v >= 0}
        if new <= live:
            break
        live |= new

    ids = {x: i for i, x in enumerate(sorted(live))}
    dead = len(ids)
    all_ids = range(dead+1)
    U = [dead for _ in all_ids]
    J = [[dead for _ in all_ids] for _ in all_ids]
    for z, x, y in tight:
        if z not in live:
            continue
        if y == -1:
            U[ids[x]] = ids[z]
        else:
            J[ids[x]][ids[y]] = J[ids[y]][ids[x]] = ids[z]
    final = {ids[x] for x in final}
    part = [int(x in final) for x in all_ids]
    while True:
        registry = {}
        nxt = []
        for x in all_ids:
            obs = (part[x], part[U[x]], tuple(part[j] for j in J[x]))
            nxt.append(registry.setdefault(obs, len(registry)))
        if len(set(nxt)) == len(set(part)):
            part = nxt
            break
        part = nxt
    representatives = [part.index(i) for i in range(len(set(part)))]
    unary = [part[U[x]] for x in representatives]
    joint = [[part[J[x][y]] for y in representatives] for x in representatives]
    for x in all_ids:
        assert unary[part[x]] == part[U[x]]
        assert all(joint[part[x]][part[y]] == part[J[x][y]] for y in all_ids)
    assert (len(labels), len(rules), len(tight), len(live), len(representatives)) == (
        595, 177905, 13356, 122, 49)
    print('ordinary equality: 595 labels, 177905 rules, 122 live, 49 classes')
    return part[ids[0]], part[dead], {part[x] for x in final}, unary, joint


def geometry_bits(c, f):
    # Each bit in f records existence of a child with the given property.
    leaf, unary, stem, has_unary, fork_leaf, mixed, center, prefix = (
        bool(f & (1 << i)) for i in range(8))
    output = (c == 0, c == 1, c == 1 and leaf, unary,
              c >= 2 and leaf, c == 2 and stem and has_unary,
              (c >= 2 and fork_leaf) or (c == 1 and mixed),
              c == 1 and center)
    return sum(int(v) << i for i, v in enumerate(output))


def finite_certificate():
    o, dead, final, U, J = equality_algebra()
    two_leaves = J[U[o]][U[o]]
    atom = (o, (), 0, 0)

    def up(p):
        q, marks, c, flags = p
        z = U[q]
        if z == dead:
            return None
        moved = {U[k] for k in marks}
        if c == 0:
            moved.add(J[z][two_leaves])
        return z, tuple(sorted(moved-{dead})), 1, geometry_bits(c, flags)

    def join(p, r):
        if p is None or r is None:
            return None
        q, marks, c, flags = p
        s, others, d, bits = r
        z = J[q][s]
        if z == dead:
            return None
        moved = {J[k][s] for k in marks} | {J[q][k] for k in others}
        return z, tuple(sorted(moved-{dead})), min(3, c+d), flags | bits

    # Arbitrarily many children are covered: each new branch may be joined to
    # every current partial root, including ones added during the same round.
    pool, branches = {atom}, set()
    while True:
        new = {y for p in pool if (y := up(p)) is not None} - branches
        if not new:
            break
        branches |= new
        queue = list(pool)
        while queue:
            p = queue.pop()
            for r in branches:
                y = join(p, r)
                if y is not None and y not in pool:
                    pool.add(y)
                    queue.append(y)

    def all_critical(p):
        # Only called at the nonleaf final root u. Every actual support then
        # has a child that is a leaf, including u when applicable.
        return p is not None and p[0] in final and final.isdisjoint(p[1])

    leaf = up(atom)
    arm2 = up(leaf)
    counts = Counter()
    for p in pool:
        short = join(up(p), leaf)
        long = join(short, arm2)
        if all_critical(long):
            assert short is not None and short[0] in final
            bad = p[2] == 1 and bool(p[3] & 128)
            assert bad != all_critical(short)
            counts[bad] += 1
    assert (len(pool), len(branches), counts[False], counts[True]) == (1537, 281, 105, 2)
    print('exhaustive product: %d records, %d branches; long K: %d good, %d bad'
          % (len(pool), len(branches), counts[False], counts[True]))
    return len(pool), len(branches), counts[False], counts[True]


def tree_costs(t):
    """Exact optimum by branching on uncovered closed-neighborhood constraints."""
    masks = [sum(1 << w for w in (v, *t[v])) for v in t]

    def minimum(rows):
        minimal = []
        for row in sorted(set(rows), key=lambda r: (r.bit_count(), r)):
            if not any(x & row == x for x in minimal):
                minimal.append(row)

        @lru_cache(None)
        def solve(remaining):
            if not remaining:
                return 0
            options = remaining[0]
            result = float('inf')
            while options:
                v = options & -options
                options -= v
                result = min(result, 1+solve(tuple(i for i in remaining if not i & v)))
            return result
        return solve(tuple(minimal))

    return (minimum(masks),
            minimum(masks + [x ^ y for x, y in combinations(masks, 2)]))


def add_arm(t, root, length):
    for _ in range(length):
        w = len(t)
        t[w] = [root]
        t[root].append(w)
        root = w
    return root


def complete_tree(h, t, long):
    tree = {v: list(neighbors) for v, neighbors in h.items()}
    u = add_arm(tree, t, 1)
    add_arm(tree, u, 1)
    if long:
        add_arm(tree, u, 2)
    return tree


def cost_check(t):
    dom, code = tree_costs(t)
    if dom + code != len(t):
        return (dom, code), ()
    weights = []
    for s in {neighbors[0] for neighbors in t.values() if len(neighbors) == 1}:
        g = {v: list(neighbors) for v, neighbors in t.items()}
        add_arm(g, s, 1)
        add_arm(g, s, 1)
        a, b = tree_costs(g)
        weights.append(len(g)-a-b)
    return (dom, code), tuple(sorted(weights))


def ball(h, v, radius, parent=None):
    if radius == 0:
        return ()
    return tuple(sorted(ball(h, w, radius-1, v) for w in h[v] if w != parent))


def radius_examples():
    balls = []
    for arms, answer, expected in [
            ((2, 4), 2, [((5, 7), (0, 0, 1)), ((6, 8), (1,)*4)]),
            ((4, 5), 0, [((6, 9), (1,)*3), ((7, 10), (1,)*4)])]:
        h = {0: []}
        t = add_arm(h, 0, 3)
        for n in arms:
            add_arm(h, 0, n)
        balls.append([ball(h, t, n) for n in (5, 6)])
        assert obstruction(h, t) == answer
        values = [cost_check(complete_tree(h, t, long)) for long in (False, True)]
        assert values == expected
        print('radius example', (3, *arms), 'short/long:', values)
    assert balls[0][0] == balls[1][0] and balls[0][1] != balls[1][1]
    h = {0: []}
    b = add_arm(h, 0, 2)
    y = add_arm(h, b, 1)
    add_arm(h, y, 1)
    add_arm(h, y, 1)
    add_arm(h, b, 3)
    assert obstruction(h, 0) == 1
    values = [cost_check(complete_tree(h, 0, long)) for long in (False, True)]
    assert values == [((4, 7), (0, 1, 1)), ((5, 8), (1,)*4)]
    print('fork-leaf example short/long:', values)


def all_rooted(limit):
    trees = [(1, ())]
    yield ()
    for n in range(2, limit+1):
        def choices(left, start):
            if left == 0:
                yield ()
            for i in range(start, len(trees)):
                cost, t = trees[i]
                if cost > left:
                    break
                for rest in choices(left-cost, i):
                    yield (t, *rest)

        layer = list(choices(n-1, 0))
        for t in layer:
            yield t
        trees.extend((n, t) for t in layer)


def test_rooted(limit):
    total = Counter()
    for shape in all_rooted(limit):
        h = {0: []}

        def grow(item, v):
            for child in item:
                grow(child, add_arm(h, v, 1))
        grow(shape, 0)
        total['all'] += 1
        _, long_weights = cost_check(complete_tree(h, 0, True))
        if long_weights and all(x == 1 for x in long_weights):
            total['long K'] += 1
            _, short_weights = cost_check(complete_tree(h, 0, False))
            assert short_weights
            value = obstruction(h, 0)
            assert (value == 0) == all(x == 1 for x in short_weights)
            total['type %d' % value] += 1
    print('direct rooted trees up to order', limit, dict(total))


if __name__ == '__main__':
    finite_certificate()
    radius_examples()
    test_rooted(int(argv[1]) if len(argv) > 1 else 10)
