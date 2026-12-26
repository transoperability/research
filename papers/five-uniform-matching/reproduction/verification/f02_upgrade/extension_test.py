from itertools import combinations

ALL = []
for s in combinations(range(23), 5):
    m = 0
    for v in s: m |= 1 << v
    ALL.append(m)

def mask_of(S):
    m = 0
    for v in S: m |= 1 << v
    return m

def H_family(S, b, X):
    Sm = mask_of(S); bm = 1 << b; Xm = mask_of(X)
    out = set()
    for m in ALL:
        if m == Xm:
            out.add(m); continue
        inter = m & Sm
        if inter == 0: continue
        if inter != bm or (m & Xm) != 0:
            out.add(m)
    return out

S0 = frozenset({0,1,2}); E0 = frozenset({3,4,5,6,7})
H0 = H_family(S0, 2, E0)
HS = H_family(S0, 1, E0)
Xp = frozenset({3,4,5,6,8})
HP = H_family(S0, 1, Xp)
assert len(H0 - HS) == 1365 and len(HS - H0) == 1365
assert len(H0 - HP) == 1366 and len(HP - H0) == 1366

def maskset_to_frozensets(masks):
    out = []
    for m in masks:
        out.append(frozenset(v for v in range(23) if (m >> v) & 1))
    return out

def has_4_matching_avoiding(F0, f, special_mask):
    # 3 pairwise disjoint members of F0, all disjoint from f (masks)
    Wf = [v for v in range(3, 23) if not (f >> v) & 1]
    cover_avail = [c for c in range(3) if not (f >> c) & 1]
    by_cover = {}
    specials = []
    if special_mask is not None and (special_mask & f) == 0:
        specials.append(special_mask)
    for c in cover_avail:
        lst = []
        for Y in combinations(Wf, 4):
            m = (1 << c)
            for v in Y: m |= 1 << v
            if m in F0:
                lst.append(m)
        by_cover[c] = lst
    covs = sorted(by_cover.keys())
    # pattern (c1,c2,c3)
    if len(covs) >= 3:
        for i, j, k in combinations(covs, 3):
            for a in by_cover[i]:
                for b in by_cover[j]:
                    if a & b: continue
                    for cc in by_cover[k]:
                        if not (a & cc) and not (b & cc):
                            return True
    # pattern (special, ci, cj)
    for sp in specials:
        for i, j in combinations(covs, 2):
            for a in by_cover[i]:
                if a & sp: continue
                for b in by_cover[j]:
                    if not (a & b) and not (b & sp):
                        return True
    return False

def test_extension(F0, special, base_minus, label):
    works = []
    for f in base_minus:
        if not has_4_matching_avoiding(F0, f, mask_of(special)):
            works.append(f)
    print("%s: |base\\F0| = %d, f with NO 4-matching: %d" % (label, len(base_minus), len(works)))
    return works

w_swap = test_extension(HS, E0, sorted(H0 - HS), "SWAP control (expect 0)")
w_hp = test_extension(HP, Xp, sorted(H0 - HP), "NON-E SWAP (expect ?)")
print("swap works:", len(w_swap), "non-E works:", len(w_hp))
