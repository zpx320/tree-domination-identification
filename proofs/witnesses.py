'Check the path-arm table and regenerate all critical-class separators.'
from pathlib import Path
import itertools
import json
import sys


def arm_table():
    """Direct definition, not a cost-table or grammar calculation."""
    result = []
    for j in range(1, 9):
        n = j + 4
        neighborhoods = [1 << v for v in range(n)]
        edges = [(0, i) for i in (1, 2, 3)] + [(0, 4)]
        edges += [(i, i+1) for i in range(4, n-1)]
        for u, v in edges:
            neighborhoods[u] |= 1 << v
            neighborhoods[v] |= 1 << u
        d = c = n + 1
        for mask in range(1 << n):
            k = mask.bit_count()
            if k >= max(d, c):
                continue
            labels = [mask & s for s in neighborhoods]
            if all(labels):
                d = min(d, k)
                if len(set(labels)) == n:
                    c = min(c, k)
        result.append((j, d, c, n - d - c))
    assert result == [(1,1,4,0),(2,2,4,0),(3,2,5,0),(4,2,5,1),
                      (5,3,6,0),(6,3,6,1),(7,3,7,1),(8,4,7,1)]
    return result


def context_witnesses(base):
    sys.path.insert(0, str(base))
    from critical import atom, up, glue, closure, category
    N, idx, E = closure()
    assert len(N) == 152
    # Record first-discovery expressions rather than reparsing a representative tree:
    # the auxiliary interface may depend on the expression, but its contextual row does not.
    expr = {idx[atom]: ['o']}
    for operands, out in E:
        if out not in expr:
            assert all(k in expr for k in operands)
            expr[out] = ['U', expr[operands[0]]] if len(operands)==1 else ['J', expr[operands[0]], expr[operands[1]]]
    def replay(e):
        if e[0]=='o':return atom
        if e[0]=='U':return up(replay(e[1]))
        return glue(replay(e[1]), replay(e[2]))
    assert all(replay(expr[i]) == N[i] for i in range(len(N)))
    rows = [tuple(category(glue(x, y)) == 'K' for y in N) for x in N]
    classes = {}
    for i, row in enumerate(rows):
        classes.setdefault(row, i)
    chosen = list(classes.values())
    assert len(chosen) == 65
    pairs = []
    for a,b in itertools.combinations(chosen,2):
        k = next(j for j in range(len(N)) if rows[a][j] != rows[b][j])
        assert (category(glue(replay(expr[a]), replay(expr[k]))) == 'K') != (category(glue(replay(expr[b]), replay(expr[k]))) == 'K')
        pairs.append({'class_representatives':[a,b],'context':k,'acceptance':[rows[a][k],rows[b][k]]})
    return {'interface_count':len(N), 'class_count':len(chosen),
            'expressions':{i:expr[i] for i in range(len(N))},
            'class_representative_indices':chosen, 'pair_separators':pairs}


if __name__ == '__main__':
    base = Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()
    print('Arm table (j, gamma, gamma_ID, delta):', arm_table())
    data = context_witnesses(base)
    out = base / 'context_witnesses65.json'
    out.write_text(json.dumps(data, separators=(',',':'))+ '\n', encoding='utf-8', newline='\n')
    print('Explicit critical class witnesses:', data['class_count'], 'classes;', len(data['pair_separators']), 'separating contexts; file:', out.name)
