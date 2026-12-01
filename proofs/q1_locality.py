"""Finite radius certificate, plus checks independent of the quotient table."""
import argparse
import io
import json
import zipfile
from functools import lru_cache
from itertools import product
from pathlib import Path

from q1_guards import arm
from q3_witness import costs


RADII = (15, 12, 17)
CASES = (
    (1, (0, 4, 8, 12), ((14, (8, 11), (8, 12)), (17, (9, 13), (9, 13)))),
    (2, (0, 1, 5, 9), ((11, (7, 9), (8, 10)), (12, (7, 10), (8, 10)))),
    (3, (2, 6, 10, 14), ((16, (9, 12), (10, 14)), (19, (10, 14), (11, 15)))),
)


def plain_ball(t, root, radius, parent=None):
    """Canonical unlabelled ball; never request the boundary's adjacency."""
    if radius == 0:
        return ()
    return tuple(sorted(plain_ball(t, v, radius - 1, root)
                        for v in t[root] if v != parent))


@lru_cache(None)
def small_trees():
    # A rooted tree is a multiset of smaller rooted children.
    pool = [(1, ())]

    def forests(left, start):
        if not left:
            yield ()
            return
        for i in range(start, len(pool)):
            n, tree = pool[i]
            if n > left:
                break
            for rest in forests(left - n, i):
                yield (tree,) + rest

    for n in range(2, 12):
        pool.extend([(n, forest) for forest in forests(n - 1, 0)])
    return tuple(pool)


def plain_guard(ball, k):
    """Table-free predicate; ball is the (15,12,17)[k-1]-ball of an equality tree."""
    if k not in (1, 2, 3):
        raise ValueError('the arm length must be 1, 2 or 3')
    radius = RADII[k - 1]
    level = [ball]
    for _ in range(radius):
        level = [child for node in level for child in node]
    catalogue = tuple(t for _, t in small_trees()) if level else ()
    for twigs in product(catalogue, repeat=len(level)):
        roots = iter(twigs)
        graph = {}

        def install(tree, depth):
            v = len(graph)
            graph[v] = set()
            if depth == radius:
                tree = next(roots)
            for child in tree:
                w = install(child, depth + 1)
                graph[v].add(w)
                graph[w].add(v)
            return v

        install(ball, 0)
        if sum(costs(graph)) == len(graph):
            new, _ = arm(graph, 0, k)
            return sum(costs(new)) == len(new)
    raise ValueError('no equality completion for this ball')


def load_algebra():
    q = json.loads(Path(__file__).with_name('quotient.json').read_text())['quotients']['acceptance']
    o, dead = q['atom'], q['dead']
    unary = [dead] * (dead + 1)
    join = [[dead] * (dead + 1) for _ in unary]
    for args, result in q['rules']:
        if len(args) == 1:
            unary[args[0]] = result
        else:
            a, b = args
            join[a][b] = join[b][a] = result
    assert unary[dead] == dead and all(q == dead for q in join[dead])
    assert all(join[o][x] == x for x in range(dead + 1))
    return o, dead, set(q['roots']), unary, join


def pairs_at_next_radius(pairs, o, dead, unary, join):
    # At a common root, add any multiset of matched child pairs.
    seeds = {(unary[x], unary[y]) for x, y in pairs
             if unary[x] != dead and unary[y] != dead}
    new = {(o, o)}
    todo = [(o, o)]
    while todo:
        x, y = todo.pop()
        for a, b in seeds:
            p = join[x][a], join[y][b]
            if dead not in p and p not in new:
                new.add(p)
                todo.append(p)
    return new


def check_upper_bounds():
    o, dead, accepted, unary, join = load_algebra()

    @lru_cache(None)
    def state(tree):
        x = o
        for child in tree:
            x = join[x][unary[state(child)]]
        return x

    representatives = {}
    for n, tree in small_trees():
        representatives.setdefault(state(tree), n)
    live = set(range(dead))
    assert len(small_trees()) == 3047 and len(live) == 48
    assert live <= representatives.keys()
    limit = max(representatives[x] for x in live)
    assert limit == 11
    print('small rooted trees:', len(small_trees()), 'live classes:', len(live),
          'largest minimum representative:', limit)

    a = o
    arms = []
    for _ in RADII:
        a = unary[a]
        arms.append(a)
    first = [None] * len(arms)
    pairs = set(product(live, repeat=2))
    print('radius ordered-pairs conflicts(k=1,2,3; unordered)')
    for radius in range(max(RADII) + 1):
        conflicts = [sum(1 for x, y in pairs if x < y and x in accepted and y in accepted
                         and ((join[x][a] in accepted) != (join[y][a] in accepted)))
                     for a in arms]
        print(radius, len(pairs), *conflicts)
        for i, count in enumerate(conflicts):
            if count == 0 and first[i] is None:
                first[i] = radius
        if radius < max(RADII):
            new = pairs_at_next_radius(pairs, o, dead, unary, join)
            assert new <= pairs
            pairs = new
    assert pairs == {(x, x) for x in live}
    assert tuple(first) == RADII
    print('first conflict-free radii:', *first)


def check_examples():
    for k, leaves, pair in CASES:
        balls, decisions = [], []
        for length, expected_old, expected_new in pair:
            t, _ = arm({0: set()}, 0, length)
            for v in leaves:
                t, _ = arm(t, v, 1)
            new, _ = arm(t, 0, k)
            old_cost, new_cost = costs(t), costs(new)
            assert (old_cost, new_cost) == (expected_old, expected_new)
            assert sum(old_cost) == len(t)
            legal = sum(new_cost) == len(new)
            r = RADII[k - 1]
            balls.append(plain_ball(t, 0, r - 1))
            decisions.append(legal)
            assert plain_guard(plain_ball(t, 0, r), k) == legal
            print('arm', k, 'spine', length, 'costs', old_cost, new_cost, 'legal', legal)
        assert balls[0] == balls[1] and decisions[0] != decisions[1]

    for h, expected in enumerate(((5, 8), (5, 8), (5, 9), (6, 10))):
        t, right = arm({0: set()}, 0, 3)
        for start, length in ((0, 3), (0, 3), (right, 3), (right, h)):
            t, _ = arm(t, start, length)
        assert costs(t) == expected
        print('double fork: fourth arm', h, 'order', len(t), 'costs', expected)

    path, _ = arm({0: set()}, 0, 2)
    assert plain_guard(plain_ball(path, 0, RADII[0]), 1) is False
    assert plain_guard(plain_ball(path, 1, RADII[0]), 1) is True


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part', choices=('all', 'closure', 'examples'), nargs='?', default='all')
    part = parser.parse_args().part
    if part in ('all', 'closure'):
        check_upper_bounds()
    if part in ('all', 'examples'):
        check_examples()
