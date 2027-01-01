"""Hill climb from Witness A toward longer relay chains; every light non-root relay met on the
way is tested for the Pillar II shortcut on the real H_0. Fixed seed; floats."""
import random
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import selector_mc as S
random.seed(2611)

def score(pr):
    ch = S.chain(pr); return len(ch) - 1, ch

seed_atoms = [(0, frozenset({0}), 3.0), (1, frozenset({1}), 23.0), (1, frozenset({0, 1}), 10.0), (2, frozenset({0, 2}), 27.0), (2, frozenset({1, 2}), 6.0)]
def extend(atoms, m):
    return list(atoms)

def mutate(atoms, m):
    a = list(atoms); r = random.random()
    if r < 0.5 and a:
        k = random.randrange(len(a)); j, L, w = a[k]; a[k] = (j, L, max(0.0, w * random.uniform(0.7, 1.4) + random.gauss(0, 0.3)))
    elif r < 0.8:
        j = random.randint(0, m); L = set(i for i in range(j + 1) if random.random() < 0.4) | ({j} if (j == m or random.random() < 0.6) else set())
        if not L: L = {j}
        a.append((j, frozenset(L), random.uniform(0, 5)))
    elif r < 0.92 and a:
        k = random.randrange(len(a)); j, L, w = a[k]; i = random.randint(0, j)
        L2 = set(L) ^ {i}
        if j == m: L2 |= {m}
        if L2: a[k] = (j, frozenset(L2), w)
    elif a:
        a.pop(random.randrange(len(a)))
    return [x for x in a if x[2] > 1e-9]

tested = 0; fails = 0; best_len = 0; heavy_max = 0; Vs = []
for run in range(14):
    m = random.randint(3, 8)
    # seed: witness A embedded in first stages, then extra stages
    atoms = [(j, L, w) for j, L, w in seed_atoms]
    if m > 2:
        atoms = [(j, L, w) for j, L, w in atoms if j < 2]
        for j in range(2, m + 1):
            atoms += [(j, frozenset({0} | set(range(2, j + 1))), 27.0 / (m - 1)), (j, frozenset({1} | set(range(2, j + 1))), 6.0 / (m - 1))]
    cur = None
    for step in range(2500):
        cand = mutate(atoms, m)
        if not any(0 in L for j, L, w in cand): continue
        try: pr = S.Prof(m, cand)
        except ZeroDivisionError: continue
        if not pr.canonical_strict(): continue
        ln, ch = score(pr)
        V = [pr.P(x) - 1 for x in ch]
        for a, s in zip(ch, ch[1:]):
            if a != 0 and pr.P(a) - 1 <= 0.1:
                tested += 1
                if S.edge_min0(pr, 0, a) < 0.75 - 1e-12 and S.edge_min0(pr, 0, s) < 0.75 - 1e-12:
                    fails += 1; print("FAIL", ch, V, cand)
        if ln >= 1:
            Lst = max(i for i in range(len(ch)) if V[i] <= 0.1)
            heavy_max = max(heavy_max, len(ch) - 1 - Lst)
        if cur is None or ln >= cur or random.random() < 0.02:
            atoms, cur = cand, ln
            if ln > best_len: best_len = ln; print("new best chain length", ln, ch, ["%.3f" % v for v in V])
print("light relays tested", tested, "shortcut fails", fails, "best chain length", best_len, "max heavy relays after last light", heavy_max)
