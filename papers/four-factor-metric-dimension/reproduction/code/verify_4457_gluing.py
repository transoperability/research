# (4,4,5,7), m=7, step 3: glue every surviving peg-1 colouring to every surviving peg-2 colouring on the
# representative of each surviving shape and list the unresolved pairs of the full problem by support.
import json, collections, itertools
R, C, M, K = 5, 7, 7, 4
cells = [(r, c) for r in range(R) for c in range(C)]
data = json.load(open('frame457_step2.json'))
if sorted(len(row['surv']) for row in data.values()) != [0, 0, 240, 240]:
    raise ValueError("Unexpected K4 x K5 x K7 colouring inventory")
def part(col):
    d = collections.defaultdict(list)
    for i, x in enumerate(col): d[x].append(i)
    return tuple(sorted(tuple(b) for b in d.values()))
for s, v in data.items():
    P = [tuple(p) for p in v['rep']]; surv = [tuple(c) for c in v['surv']]
    if not surv: continue
    B = [sum(((p[0] == r) + (p[1] == c)) * 5 ** i for i, p in enumerate(P)) for (r, c) in cells]
    A = {col: [sum(int(x == k) * 5 ** i for i, x in enumerate(col)) for k in range(K)] for col in surv}
    agg = collections.Counter(); full_ok = 0; no124 = 0; ex = {}
    for c1 in surv:
        for c2 in surv:
            groups = collections.defaultdict(list)
            for x1 in range(K):
                for x2 in range(K):
                    t = A[c1][x1] + A[c2][x2]
                    for ci, b in enumerate(B): groups[t + b].append((x1, x2, ci))
            sup = collections.Counter()
            for g in groups.values():
                if len(g) > 1:
                    for u, w in itertools.combinations(g, 2):
                        (r1, k1), (r2, k2) = cells[u[2]], cells[w[2]]
                        name = ('1' if u[0] != w[0] else '') + ('2' if u[1] != w[1] else '') + ('3' if r1 != r2 else '') + ('4' if k1 != k2 else '')
                        sup[name] += 1
            le3 = {k: n for k, n in sup.items() if len(k) <= 3}
            if not le3: full_ok += 1
            in124 = {k: n for k, n in le3.items() if set(k) <= set('124')}
            if not in124: no124 += 1
            same = part(c1) == part(c2)
            key = ('same' if same else 'diff', tuple(sorted(le3.items())), sup.get('1234', 0))
            agg[key] += 1; ex.setdefault(key, (c1, c2))
    print('SHAPE', s); print(' rep', P, ' pairs glued', len(surv) ** 2)
    print(' sets separating all pairs of distance <=3:', full_ok, '| sets with no unresolved pair inside projection 124:', no124)
    if full_ok or no124:
        raise ValueError("A colouring pair survived the projection test")
    for key in sorted(agg, key=lambda k: (k[0], -agg[k])):
        print('  ', agg[key], key[0], 'le3 supports', dict(key[1]), 'dist-4 pairs', key[2], 'example', ex[key])
