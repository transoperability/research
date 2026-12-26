"""Definition-based exact replay. Imports no prior producer or consumer."""
import copy
import hashlib
import itertools
import json
from collections import Counter
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent

def family(n, d, H):
    return sorted(s for c in itertools.combinations(range(n), d)
                  if all((s := sum(1 << i for i in c)) & h for h in H))

def replay_base(obj):
    if not ((obj['format'], obj['n'], obj['d'], obj['H'], obj['budget']) == (
        'QUERY_TREE_V1', 19, 6, [7], 16)): raise ValueError('assertion failed')
    ns = obj['nodes']
    if not (0 <= obj['root'] < len(ns)): raise ValueError('assertion failed')
    for i, node in enumerate(ns):
        if node[0] == -1:
            if not (len(node) == 2 and 0 <= node[1] < 1 << 19): raise ValueError('assertion failed')
            if not (node[1].bit_count() == 6 and node[1] & 7): raise ValueError('assertion failed')
        else:
            if not (len(node) == 3 and 0 < node[0] < 1 << 19): raise ValueError('assertion failed')
            if not (all(0 <= child < i for child in node[1:])): raise ValueError('assertion failed')
    visits, edges, hist = set(), set(), Counter()
    for s in family(19, 6, [7]):
        i, depth = obj['root'], 0
        while True:
            visits.add(i)
            node = ns[i]
            if node[0] == -1:
                if not (node[1] == s): raise ValueError('assertion failed')
                break
            side = int(bool(s & node[0]))
            edges.add((i, side))
            i = node[1 + side]
            depth += 1
            if not (depth <= obj['budget']): raise ValueError('assertion failed')
        hist[depth] += 1
    if not (len(visits) == len(ns)): raise ValueError('assertion failed')
    if not (len(edges) == 2 * sum(node[0] != -1 for node in ns)): raise ValueError('assertion failed')
    return dict(candidates=sum(hist.values()), nodes=len(ns), worst=max(hist),
                histogram=dict(sorted(hist.items())), all_nodes_and_edges_reached=True)

def lift_base(obj, bad):
    """Return queries in original 20 coordinates, then an explicit final answer."""
    labels = [i for i in range(20) if i != bad]
    def embed(mask):
        return sum(1 << i for j, i in enumerate(labels) if mask >> j & 1)
    i = obj['root']
    while obj['nodes'][i][0] != -1:
        q, no, yes = obj['nodes'][i]
        result = yield embed(q)
        i = yes if result else no
    return embed(obj['nodes'][i][1]) | (1 << bad)

def policy_g720(obj):
    if (yield 24):
        bad = 3 if (yield 8) else 4
        return (yield from lift_base(obj, bad))
    active = [i for i in range(20) if i not in (3, 4)]
    answer = 0
    for j, i in enumerate(active):
        missing = 7 - answer.bit_count()
        if missing == 0:
            break
        if missing == len(active) - j:
            answer |= sum(1 << x for x in active[j:])
            break
        if (yield 1 << i):
            answer |= 1 << i
    return answer

def replay_g720(obj):
    hist, branch, bad_branches = Counter(), Counter(), Counter()
    for s in family(20, 7, [7]):
        player = policy_g720(obj)
        turns = 0
        transcript = []
        try:
            q = next(player)
            while True:
                if not (0 < q < 1 << 20): raise ValueError('assertion failed')
                reply = bool(s & q)
                transcript.append((q, reply))
                turns += 1
                if not (turns <= 18): raise ValueError('assertion failed')
                q = player.send(reply)
        except StopIteration as done:
            if not (done.value == s): raise ValueError('assertion failed')
        hist[turns] += 1
        branch[int(bool(s & 24))] += 1
        if s & 24:
            bad_branches[3 if s & 8 else 4] += 1
        # The transcript contains only allowed queries and their actual OR replies.
        if not (all(reply == bool(q & s) for q, reply in transcript)): raise ValueError('assertion failed')
    if not (sum(hist.values()) == 58072 and max(hist) == 18): raise ValueError('assertion failed')
    return dict(candidates=sum(hist.values()), worst=max(hist),
                histogram=dict(sorted(hist.items())), first_answer=dict(branch),
                bad_item=dict(bad_branches))

def root_cover():
    S = family(23, 7, [7])
    U = [s for s in S if s & 56]
    V = [s for s in S if s & 25]
    if not (tuple(map(len, (S, U, V))) == (167637, 109565, 121941)): raise ValueError('assertion failed')
    rows, constants, classes, labelled = [], [], Counter(), 0
    for a in range(4):
        for b in range(21):
            q = (1 << a) - 1 | ((1 << b) - 1) << 3
            weight = comb(3, a) * comb(20, b)
            labelled += weight
            no = sum(not (s & q) for s in S)
            yes = len(S) - no
            formula = comb(23-a-b, 7) - comb(20-b, 7)
            if not (no == formula): raise ValueError('assertion failed')
            row = dict(a=a, b=b, q=q, no=no, yes=yes, multiplicity=weight)
            if no == 0 or yes == 0:
                constants.append(row)
                continue
            if a == 2:
                why = 'positive_pair'
                # Leu2.8: positive subfamily {two chosen A items} on 23.
                row.update(base_d=6, base_n=22, cost_lower=19)
            elif a == 1 and b <= 1:
                why = 'negative_pair'
                row.update(base_d=6, base_n=21-b, cost_lower=19)
            elif a == 0 and b <= 2:
                if not (b >= 1): raise ValueError('assertion failed')
                why = 'negative_triple'
                row.update(base_d=6, base_n=22-b, cost_lower=19)
            else:
                core = U if a == 0 else V
                why = 'U8' if a == 0 else 'V8'
                if not ((a == 0 and 3 <= b <= 16) or (a == 1 and 2 <= b <= 15)): raise ValueError('assertion failed')
                if not (all(s & q for s in core)): raise ValueError('assertion failed')
                row['included_core_size'] = len(core)
            row['reason'] = why
            rows.append(row)
            classes[why] += 1
    if not (labelled == 1 << 23): raise ValueError('assertion failed')
    if not (classes == dict(positive_pair=15, negative_pair=2, negative_triple=2, U8=14, V8=14)): raise ValueError('assertion failed')
    if not (len(rows) == 47 and sum(r['multiplicity'] for r in rows) == 7254992): raise ValueError('assertion failed')
    old = json.loads((HERE / 'al2100_root8.json').read_text())
    if not ([(r['a'], r['b'], r['q'], r['no'], r['yes'], r['multiplicity']) for r in rows] == [
        (r['a'], r['b'], r['q'], r['negative'], r['positive'], r['multiplicity']) for r in old['rows']]): raise ValueError('assertion failed')
    # Both concrete negative siblings and the normal-coordinate deletion.
    for q, n, H, count in [(56, 20, [7], 58072), (25, 20, [3], comb(20, 7)-comb(18, 7))]:
        labels = [i for i in range(23) if not (q >> i & 1)]
        def compress(s):
            return sum((s >> x & 1) << j for j, x in enumerate(labels))
        actual = {compress(s) for s in S if not (s & q)}
        expected = set(family(n, 7, H))
        if not (actual == expected and len(actual) == count): raise ValueError('assertion failed')
    return dict(S=len(S), U=len(U), V=len(V), rows=rows, constants=constants,
                classes=dict(classes), informative_labelled=7254992,
                all_labelled=labelled, equal_to_second_reader=True,
                premise='Leu2.7/2.8; M(6,20)=18 and n-monotonicity',
                base_values_recomputed=False)

def main():
    obj = json.loads((HERE / 'G619_upper_v01.json').read_text())
    base = replay_base(obj)
    lifted = replay_g720(obj)
    mutations = []
    for name in ['budget', 'leaf', 'root', 'query']:
        mutant = copy.deepcopy(obj)
        if name == 'budget':
            mutant['budget'] = 15
        elif name == 'leaf':
            i = next(i for i, x in enumerate(mutant['nodes']) if x[0] == -1)
            mutant['nodes'][i][1] ^= 1 << 18
        elif name == 'root':
            mutant['root'] = 0
        else:
            mutant['nodes'][mutant['root']][0] = 0
        try:
            replay_base(mutant)
        except ValueError:
            mutations.append(dict(name=name, rejected=True))
        else:
            raise RuntimeError('mutation accepted: ' + name)
    # Directly check a falsely claimed one-query saving in the original G720 family.
    if not (lifted['histogram'][18] == 14680): raise ValueError('assertion failed')
    result = dict(status='PASS', base=base, G720=lifted, mutations=mutations,
                  root=root_cover())
    print(json.dumps({k: v for k, v in result.items() if k != 'root'}, indent=2))
    print('ROOT PASS', result['root']['classes'], '47 informative classes; 84 all classes')

if __name__ == '__main__':
    main()
