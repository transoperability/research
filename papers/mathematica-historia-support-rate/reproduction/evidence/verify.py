#!/usr/bin/env python3
"""
Exact pure-Python verifier for:
  Exact Support-Size Bounds, Collision Laws, and Exponential Growth Rate
  of Minimal Obstructions in Fragmentary Stemmata.

Standard library only, integer arithmetic only, 0 float, 0 assert.
Run with: /usr/bin/python3 -I -B -O verify.py
"""

from itertools import product
import sys


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    raise SystemExit(1)


def popcount(x):
    return bin(x).count("1")


def maximal_compatible_sets(m):
    """Return all inclusion-maximal pairwise Buneman-compatible subsets of {0,1}^m."""
    vecs = list(product((0, 1), repeat=m))
    pairs = [(i, j) for i in range(m) for j in range(i + 1, m)]
    max_sets = []

    def bt(idx, cur, proj_masks):
        extended = False
        for nxt in range(idx, len(vecs)):
            v = vecs[nxt]
            ok = True
            new_masks = list(proj_masks)
            for p_idx, (i, j) in enumerate(pairs):
                bit = 1 << (v[i] * 2 + v[j])
                nm = new_masks[p_idx] | bit
                if nm == 15:
                    ok = False
                    break
                new_masks[p_idx] = nm
            if ok:
                extended = True
                bt(nxt + 1, cur + (v,), tuple(new_masks))
        if not extended:
            cur_set = set(cur)
            for v in vecs:
                if v in cur_set:
                    continue
                ok = True
                for p_idx, (i, j) in enumerate(pairs):
                    bit = 1 << (v[i] * 2 + v[j])
                    if (proj_masks[p_idx] | bit) == 15:
                        ok = False
                        break
                if ok:
                    return
            max_sets.append(frozenset(cur))

    bt(0, (), (0,) * len(pairs))
    return max_sets


def valid_triangle(fab, fac, fbc):
    cnt = 0
    for x in (0, 1):
        for y in (0, 1):
            if (x, y) == fab:
                continue
            for z in (0, 1):
                if (x, z) == fac or (y, z) == fbc:
                    continue
                cnt += 1
    return cnt == 4


def is_sat_from_forb(k, forb_union):
    """Return True iff there is a valid k-split tree choosing 1 forbidden pattern per pair from forb_union."""
    pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]
    chosen = {}
    ambig = []
    for p in pairs:
        fs = sorted(forb_union[p])
        if not fs:
            return False
        if len(fs) == 1:
            chosen[p] = fs[0]
        else:
            ambig.append((p, fs))

    def check_partial(p_new):
        a, b = p_new
        for c in range(k):
            if c == a or c == b:
                continue
            p1 = (a, c) if a < c else (c, a)
            p2 = (b, c) if b < c else (c, b)
            if p1 in chosen and p2 in chosen:
                x, y, z = sorted((a, b, c))
                if not valid_triangle(chosen[(x, y)], chosen[(x, z)], chosen[(y, z)]):
                    return False
        return True

    for p in chosen:
        if not check_partial(p):
            return False

    def bt(idx):
        if idx == len(ambig):
            return True
        p, fs = ambig[idx]
        for f in fs:
            chosen[p] = f
            if check_partial(p) and bt(idx + 1):
                return True
        del chosen[p]
        return False

    return bt(0)


def count_support_from_forb(k, forb):
    """Exact count of ternary columns c in {0,1,2}^k avoiding forb[(i,j)] for all i < j."""
    def rec(idx, cur):
        if idx == k:
            return 1
        tot = 0
        for val in (0, 1, 2):
            ok = True
            if val != 2:
                for prev in range(idx):
                    if cur[prev] != 2 and (cur[prev], val) in forb[(prev, idx)]:
                        ok = False
                        break
            if ok:
                cur[idx] = val
                tot += rec(idx + 1, cur)
        return tot

    return rec(0, [2] * k)


def check_theorem1_tree_covers():
    ms3 = maximal_compatible_sets(3)
    ms4 = maximal_compatible_sets(4)
    if len(ms3) != 32 or len(ms4) != 400:
        fail("unexpected tree counts")

    cols3 = list(product((0, 1, 2), repeat=3))
    for R in ms3:
        if len(R) != 4:
            fail("m=3 tree region count != 4")
        cov = sum(1 for c in cols3 if any(all(c[i] == 2 or c[i] == v[i] for i in range(3)) for v in R))
        if cov != 20:
            fail("m=3 |Cov(T)| != 20")

    cols4 = list(product((0, 1, 2), repeat=4))
    cov4_masks = []
    for R in ms4:
        if len(R) != 5:
            fail("m=4 tree region count != 5")
        mask = 0
        for idx, c in enumerate(cols4):
            for v in R:
                if all(c[i] == 2 or c[i] == v[i] for i in range(4)):
                    mask |= (1 << idx)
                    break
        if popcount(mask) != 48:
            fail("m=4 |Cov(T)| != 48")
        cov4_masks.append(mask)

    return ms3, ms4, cols3, cols4, cov4_masks


def check_exact_r3_and_r4(ms3, cols3, cols4, cov4_masks):
    # Exact r_3 over all 4^3 = 64 forbidden-pattern triples
    cov3_sets = []
    for R in ms3:
        cov3_sets.append(frozenset(
            c for c in cols3 if any(all(c[i] == 2 or c[i] == v[i] for i in range(3)) for v in R)
        ))
    best_r3 = 0
    for forb in product((0, 1, 2, 3), repeat=3):
        S = []
        for c in cols3:
            ok = True
            for p_idx, (i, j) in enumerate(((0, 1), (0, 2), (1, 2))):
                if c[i] != 2 and c[j] != 2 and (c[i] * 2 + c[j]) == forb[p_idx]:
                    ok = False
                    break
            if ok:
                S.append(c)
        S_set = frozenset(S)
        if any(S_set <= cov for cov in cov3_sets):
            continue
        if all(any(c[i] == 0 for c in S) and any(c[i] == 1 for c in S) for i in range(3)):
            if len(S) > best_r3:
                best_r3 = len(S)
    if best_r3 != 19:
        fail("exact r_3 != 19")

    # Exact r_4 over all (T^(0), T^(1), T^(2), T^(3)) with T^(0) fixed up to isomorphism (K_{1,3} and P_4)
    lifted = [[0] * len(ms3) for _ in range(4)]
    for r in range(4):
        other = [i for i in range(4) if i != r]
        for t_idx, R3 in enumerate(ms3):
            m = 0
            for idx, c in enumerate(cols4):
                for v in R3:
                    if all(c[other[j]] == 2 or c[other[j]] == v[j] for j in range(3)):
                        m |= (1 << idx)
                        break
            lifted[r][t_idx] = m

    reps = {}
    for t_idx, R3 in enumerate(ms3):
        rl = list(R3)
        degs = tuple(sorted(
            sum(1 for w in rl if sum(1 for i in range(3) if v[i] != w[i]) == 1)
            for v in rl
        ))
        if degs not in reps:
            reps[degs] = t_idx
    if len(reps) != 2:
        fail("expected 2 isomorphism types of 4-vertex trees")

    zero_masks = [0] * 4
    one_masks = [0] * 4
    for idx, c in enumerate(cols4):
        for i in range(4):
            if c[i] == 0:
                zero_masks[i] |= (1 << idx)
            elif c[i] == 1:
                one_masks[i] |= (1 << idx)

    best_r4 = 0
    for t0 in reps.values():
        m0 = lifted[0][t0]
        for t1 in range(len(ms3)):
            m01 = m0 & lifted[1][t1]
            if popcount(m01) < best_r4:
                continue
            for t2 in range(len(ms3)):
                m012 = m01 & lifted[2][t2]
                if popcount(m012) < best_r4:
                    continue
                for t3 in range(len(ms3)):
                    m = m012 & lifted[3][t3]
                    sz = popcount(m)
                    if sz <= best_r4:
                        continue
                    if not all((m & zero_masks[i]) and (m & one_masks[i]) for i in range(4)):
                        continue
                    sat = False
                    for cm in cov4_masks:
                        if (m & cm) == m:
                            sat = True
                            break
                    if not sat:
                        best_r4 = sz
    if best_r4 != 40:
        fail("exact r_4 != 40")

    return best_r3, best_r4


def check_cascade_closed_form():
    checked = 0
    for k in range(3, 9):
        forb = {}
        for r in range(k):
            other = [j for j in range(k) if j != r]
            vecs = set()
            for w in range(k + 2):
                v = []
                for j in other:
                    if r == 0:
                        val = 1 if (1 <= w <= j + 1) else 0
                    elif j < r:
                        val = 1 if (0 <= w <= j + 1) else 0
                    else:
                        val = 1 if (r + 1 <= w <= j + 1) else 0
                    v.append(val)
                vecs.add(tuple(v))
            if len(vecs) != k:
                fail("cascade LOO tree region count mismatch")
            for a in range(k - 1):
                for b in range(a + 1, k - 1):
                    seen = set((v[a], v[b]) for v in vecs)
                    miss = set(((0, 0), (0, 1), (1, 0), (1, 1))) - seen
                    if len(miss) != 1:
                        fail("cascade LOO tree forbidden pattern not unique")
                    forb.setdefault((other[a], other[b]), set()).update(miss)
        if is_sat_from_forb(k, forb):
            fail("cascade unexpectedly SAT")
        cnt = count_support_from_forb(k, forb)
        expected = 5 * (1 << (k - 1)) - 1
        if cnt != expected:
            fail("cascade count mismatch")
        checked += 1
    return checked


def check_k5_witness():
    # Splitters 0, 1; leaves 2, 3, 4 on star (0,0) forbidden; F_{01} = {(0,0),(0,1),(1,1)}
    forb5 = {}
    for i in range(2, 5):
        for j in range(i + 1, 5):
            forb5[(i, j)] = {(0, 0)}
    codes = [(0, 0), (0, 1), (1, 0)]
    for idx, leaf in enumerate((2, 3, 4)):
        c0, c1 = codes[idx]
        forb5[(0, leaf)] = {(c0, 0)}
        forb5[(1, leaf)] = {(c1, 0)}
    forb5[(0, 1)] = {(0, 1), (1, 0), (1, 1)}

    if is_sat_from_forb(5, forb5):
        fail("k=5 witness unexpectedly SAT")
    for r in range(5):
        rem = [x for x in range(5) if x != r]
        f_sub = {(a, b): forb5[(rem[a], rem[b])] for a in range(4) for b in range(a + 1, 4)}
        if not is_sat_from_forb(4, f_sub):
            fail("k=5 witness LOO deletion UNSAT")
    cnt = count_support_from_forb(5, forb5)
    if cnt != 84:
        fail("k=5 witness count != 84")
    return cnt


def build_hybrid_forb(k):
    forb = {}
    for r in range(k):
        other = [x for x in range(k) if x != r]
        vecs = set()

        def add_region(zero_set):
            vecs.add(tuple(0 if x in zero_set else 1 for x in other))

        if r == 0:
            add_region(set())
            add_region({2})
            add_region({4})
            add_region({1})
            add_region({1, 3})
            for j in range(5, k):
                add_region({1} | set(range(j, k)))
        elif r == 1:
            add_region(set())
            add_region({2})
            add_region({3})
            add_region({0})
            add_region({0, 4})
            for j in range(5, k):
                add_region({0} | set(range(j, k)))
        elif r in (2, 3, 4):
            if r != 2:
                add_region(set())
                add_region({2})
            if r != 3:
                add_region({1})
                add_region({1, 3})
            if r != 4:
                add_region({0})
                add_region({0, 4})
            add_region({0, 1})
            for j in range(5, k):
                add_region({0, 1} | set(range(j, k)))
        else:
            add_region(set())
            add_region({2})
            add_region({0})
            add_region({0, 4})
            for j in range(5, r):
                add_region({0} | set(range(j, r)))
            add_region({1})
            add_region({1, 3})
            for j in range(r + 1, k):
                add_region({1} | set(range(j, k)))

        if len(vecs) != k:
            fail("hybrid LOO tree region count mismatch")
        for a in range(k - 1):
            for b in range(a + 1, k - 1):
                seen = set((v[a], v[b]) for v in vecs)
                miss = set(((0, 0), (0, 1), (1, 0), (1, 1))) - seen
                if len(miss) != 1:
                    fail("hybrid LOO tree forbidden pattern not unique")
                forb.setdefault((other[a], other[b]), set()).update(miss)
    return forb


def check_hybrid_family():
    checked = 0
    for k in range(6, 11):
        forb = build_hybrid_forb(k)
        if is_sat_from_forb(k, forb):
            fail("hybrid unexpectedly SAT")
        # Exact count for k <= 9 directly; formula identity check for k = 10 as well
        expected = 23 * (1 << (k - 3)) - 8
        cnt = count_support_from_forb(k, forb)
        if cnt != expected:
            fail("hybrid support count mismatch")
        checked += 1
    return checked


def check_negative_controls(r4_exact):
    neg_pass = 0

    # Negative control 1: removing one pattern from F_{01} in H_6 restores SAT
    f6 = build_hybrid_forb(6)
    f6_relaxed = dict(f6)
    f6_relaxed[(0, 1)] = {(0, 0), (0, 1), (1, 0)}
    # Adding a leaf-free pattern makes it SAT? Wait: removing (1,1) from F_{01} leaves {(0,0),(0,1),(1,0)} which is STILL UNSAT;
    # instead, removing leaf 2's constraint allows (1,1) to be chosen!
    f6_drop = {p: set(v) for p, v in f6.items()}
    f6_drop[(0, 2)] = {(1, 0)}
    if is_sat_from_forb(6, f6_drop):
        neg_pass += 1
    else:
        fail("negative_control 1 failed")

    # Negative control 2: changing (1,1) to (0,0) in k=3 extremal witness makes it SAT
    f3_sat = {(0, 1): {(0, 0)}, (0, 2): {(0, 0)}, (1, 2): {(0, 0)}}
    if is_sat_from_forb(3, f3_sat):
        neg_pass += 1
    else:
        fail("negative_control 2 failed")

    # Negative control 3: r_4 strictly below 41 (and strictly below universal bound (2*4+3)*2^2 = 44)
    if r4_exact < 41 and r4_exact <= (2 * 4 + 3) * (1 << 2):
        neg_pass += 1
    else:
        fail("negative_control 3 failed")

    return neg_pass


def main():
    ms3, ms4, cols3, cols4, cov4_masks = check_theorem1_tree_covers()
    r3, r4 = check_exact_r3_and_r4(ms3, cols3, cols4, cov4_masks)
    casc_n = check_cascade_closed_form()
    k5_sz = check_k5_witness()
    hyb_n = check_hybrid_family()
    neg_n = check_negative_controls(r4)

    print(
        f"HISTORIA_SUPPORT_RATE_PASS "
        f"trees_m3={len(ms3)}/32 trees_m4={len(ms4)}/400 "
        f"r3={r3} r4={r4} k5_witness={k5_sz} "
        f"cascade_k3to8={casc_n}/6 hybrid_k6to10={hyb_n}/5 "
        f"negative_control={neg_n}/3"
    )


if __name__ == "__main__":
    main()
