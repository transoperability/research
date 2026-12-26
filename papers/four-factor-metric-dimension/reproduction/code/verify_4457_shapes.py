# (4,4,5,7), m=7: does the (3,3,4,5) frame transfer?  Step 1: shapes of K5 x K7 size-7 resolving sets.
# Step 2: colourings (4 colours) of one representative per shape that resolve K4 x K5 x K7.
import itertools, collections, sys
R, C, M, K = 5, 7, 7, 4
cells = [(r, c) for r in range(R) for c in range(C)]
def resolves2(P):
    seen = set()
    for (r, c) in cells:
        v = tuple((p[0] == r) + (p[1] == c) for p in P)
        if v in seen: return False
        seen.add(v)
    return True
def lemma62(P):
    rows = collections.Counter(p[0] for p in P); cols = collections.Counter(p[1] for p in P)
    ur, uc = R - len(rows), C - len(cols)
    lone = sum(1 for p in P if rows[p[0]] == 1 and cols[p[1]] == 1)
    return ur <= 1 and uc <= 1 and lone <= 1 and not (ur and uc and lone)
def shape(P):
    rows = collections.Counter(p[0] for p in P); cols = collections.Counter(p[1] for p in P)
    # components of the bipartite graph
    par = {}
    def f(x):
        while par.setdefault(x, x) != x: x = par[x]
        return x
    for (r, c) in P: par[f(('r', r))] = f(('c', c))
    comp = collections.defaultdict(list)
    for (r, c) in P: comp[f(('r', r))].append((r, c))
    desc = []
    for pts in comp.values():
        rs = sorted(collections.Counter(p[0] for p in pts).values(), reverse=True)
        cs = sorted(collections.Counter(p[1] for p in pts).values(), reverse=True)
        desc.append((len(pts), tuple(rs), tuple(cs)))
    return (R - len(rows), C - len(cols), tuple(sorted(desc)))
classes = collections.Counter(); rep = {}; mism = 0; n = 0
for P in itertools.combinations(cells, M):
    a = lemma62(P)
    if a:
        s = shape(P); classes[s] += 1; rep.setdefault(s, P)
    n += 1
    if n % 97 == 0:                      # sampled cross-check of the lemma criterion against the definition
        if resolves2(P) != a: mism += 1
print('7-subsets', n, 'lemma-vs-definition mismatches on 1/97 sample', mism)
for s in sorted(classes): print(classes[s], s, rep[s], 'rep resolves:', resolves2(rep[s]))
print('total resolving (by lemma)', sum(classes.values()))
if mism or sorted(classes.values()) != [12600, 25200, 37800, 75600]:
    raise ValueError("Unexpected K5 x K7 resolving-set census")
sec3 = [(k, r, c) for k in range(K) for (r, c) in cells]
import json
out = {}
for s in sorted(classes):
    P = rep[s]; surv = []
    base = [tuple((p[0] == r) + (p[1] == c) for p in P) for (r, c) in cells]
    for col in itertools.product(range(K), repeat=M):
        seen = set(); ok = True
        for k in range(K):
            add = tuple(int(x == k) for x in col)
            for b in base:
                v = tuple(i + j for i, j in zip(b, add))
                if v in seen: ok = False; break
                seen.add(v)
            if not ok: break
        if ok: surv.append(col)
    parts = collections.Counter()
    for col in surv:
        d = collections.defaultdict(list)
        for i, x in enumerate(col): d[x].append(i)
        parts[tuple(sorted(tuple(b) for b in d.values()))] += 1
    print('shape', s, 'rep', P, 'surviving colourings', len(surv), 'partitions', len(parts), 'colours used', sorted(set(len(p) for p in parts)))
    out[str(s)] = {'rep': P, 'surv': surv}
if sorted(len(row['surv']) for row in out.values()) != [0, 0, 240, 240]:
    raise ValueError("Unexpected K4 x K5 x K7 colouring census")
json.dump(out, open('frame457_step2.json', 'w'))
