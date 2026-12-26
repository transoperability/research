r"""EXACT LOCUS model (A = C[Y=0], B_i = C[Y_i=1], A \cap B_i = empty).
Colour function f_e : 4 patterns -> 4 sides; triple r is realisable in B_i iff
all three pair-colours of r differ from i (r is *not* missed by i).
Condition: for every i and every pair e, the projection of T_i = {r != 000 : all c_e(r) != i}
onto pair e equals {patterns of pair e} minus {the pattern coloured i}.
No assumption that witnesses lie inside A.
Distinguishes two monochromaticity conditions:
  - all_equal_every_nonzero: EVERY nonzero triple has all 3 pair-colours equal (impossible -> 0).
  - all_equal_subset (MODEL-R): the monochromatic subset R = {r : all 3 pair-colours equal}
    avoids 000 and covers all 4 patterns on every pair (valid=24, identical to exact_ok).
"""
import itertools

pairs = [(0, 1), (0, 2), (1, 2)]
pat = [(0, 0), (0, 1), (1, 0), (1, 1)]
idx = {p: k for k, p in enumerate(pat)}
allr = list(itertools.product((0, 1), repeat=3))


def proj(r, e):
    return (r[pairs[e][0]], r[pairs[e][1]])


def build(perm):
    return [list(perm[k]) for k in range(3)]


def triple_cols(f, r):
    return [f[e][idx[proj(r, e)]] for e in range(3)]


def T(f, i):
    return [r for r in allr if r != (0, 0, 0) and all(c != i for c in triple_cols(f, r))]


def exact_ok(f):
    for i in range(4):
        Ti = T(f, i)
        for e in range(3):
            need = {pat[t] for t in range(4) if f[e][t] != i}
            got = {proj(r, e) for r in Ti}
            if got != need:
                return False
    return True


tot = valid = 0
survivors = []
for perm in itertools.product(itertools.permutations(range(4)), repeat=3):
    tot += 1
    f = build(perm)
    if not exact_ok(f):
        continue
    valid += 1
    survivors.append(tuple(tuple(x) for x in f))

print(f"EXACT-LOCUS: total={tot} valid={valid}")


def all_equal_every_nonzero(f):
    for r in allr:
        if r == (0, 0, 0):
            continue
        if len(set(triple_cols(f, r))) > 1:
            return False
    return True


def all_equal_subset_ok(f):
    R = {r for r in allr if len(set(triple_cols(f, r))) == 1}
    if (0, 0, 0) in R:
        return False
    return all(len({proj(r, e) for r in R}) == 4 for e in range(3))


ae_all = [
    f for perm in itertools.product(itertools.permutations(range(4)), repeat=3)
    for f in [build(perm)] if all_equal_every_nonzero(f)
]
ae_sub = [
    f for perm in itertools.product(itertools.permutations(range(4)), repeat=3)
    for f in [build(perm)] if all_equal_subset_ok(f)
]

print(f"ALL-EQUAL (every nonzero triple monochromatic): valid={len(ae_all)}")
print(f"ALL-EQUAL-SUBSET (monochromatic subset R covers all 4 patterns/pair): valid={len(ae_sub)}")

se = set(survivors)
sa_sub = set(tuple(tuple(x) for x in f) for f in ae_sub)
print(f"set identity: exact==all-equal-subset ? {se == sa_sub}  |exact|={len(se)} |all-equal-subset|={len(sa_sub)}")
print(f"exact-only={len(se - sa_sub)} all-equal-subset-only={len(sa_sub - se)}")
