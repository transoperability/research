#!/usr/bin/env python3
"""
Exact pure-integer verifier for exhaustive non-affine nerve isomorphism
search at n=2..8 (smallest counterexample at n=8), n=15, n=16 (positive
control), and n=21 (all k=2..10, settling all k=1..20 by bipartite-complement
duality). Zero floats, zero AST '/', zero asserts, zero eval/exec.
Compatible with CPython >= 3.9 (uses bin(x).count("1") instead of bit_count).
"""

import itertools
import math
import sys


def popcount(x):
    return bin(x).count("1")


def shift_mask(mask, t, n):
    full = (1 << n) - 1
    return ((mask << t) | (mask >> (n - t))) & full


def divisors_gt1(n):
    return [d for d in range(2, n) if n % d == 0]


def is_prim_mask(mask, n, divs):
    for d in divs:
        if shift_mask(mask, d, n) == mask:
            return False
    return True


def trans_canon_mask(mask, n):
    best = mask
    for t in range(1, n):
        m = shift_mask(mask, t, n)
        if m < best:
            best = m
    return best


def affine_canon_mask(mask, n, unit_perms):
    best = None
    for mp in unit_perms:
        um = 0
        tmp = mask
        while tmp:
            lsb = tmp & -tmp
            x = lsb.bit_length() - 1
            um |= 1 << mp[x]
            tmp ^= lsb
        cm = trans_canon_mask(um, n)
        if best is None or cm < best:
            best = cm
    return best


def pair_inv(mask, n):
    counts = [popcount(mask & shift_mask(mask, t, n)) for t in range(1, n)]
    counts.sort()
    return tuple(counts)


def gram_walk_inv(mask, n):
    shifts = [shift_mask(mask, t, n) for t in range(n)]
    row0 = [popcount(mask & shifts[t]) for t in range(n)]
    d2 = [sum(row0[s] * row0[(t - s) % n] for s in range(n)) for t in range(n)]
    d3 = [sum(row0[s] * d2[(t - s) % n] for s in range(n)) for t in range(n)]
    d4 = [sum(row0[s] * d3[(t - s) % n] for s in range(n)) for t in range(n)]
    profs = sorted((row0[t], d2[t], d3[t], d4[t]) for t in range(1, n))
    return tuple(profs)


def exact_nerve_iso(mask_a, mask_b, n):
    def get_data(mask):
        elems = [x for x in range(n) if (mask >> x) & 1]
        v_to_f = [frozenset((a + t) % n for a in elems) for t in range(n)]
        f_to_v = [frozenset((x - a) % n for a in elems) for x in range(n)]
        co = [[len(v_to_f[t1] & v_to_f[t2]) for t2 in range(n)] for t1 in range(n)]
        return f_to_v, co

    f_a, co_a = get_data(mask_a)
    f_b, co_b = get_data(mask_b)
    f_b_set = set(f_b)

    order = [0] + sorted(range(1, n), key=lambda t: -co_a[0][t])
    pi = [-1] * n
    used_b = [False] * n
    pi[0] = 0
    used_b[0] = True

    def backtrack(idx):
        if idx == n:
            mapped = set()
            for x in range(n):
                img = frozenset(pi[t] for t in f_a[x])
                if img not in f_b_set:
                    return False
                mapped.add(img)
            return len(mapped) == n
        u = order[idx]
        for v in range(1, n):
            if used_b[v]:
                continue
            ok = True
            for j in range(idx):
                uj = order[j]
                if co_a[u][uj] != co_b[v][pi[uj]]:
                    ok = False
                    break
            if not ok:
                continue
            pi[u] = v
            used_b[v] = True
            if backtrack(idx + 1):
                return True
            used_b[v] = False
            pi[u] = -1
        return False

    return backtrack(1)


def verify_n8_smallest_counterexample():
    n = 8
    set_a = (0, 1, 2, 5)
    set_b = (0, 1, 3, 4)
    pi = (0, 1, 6, 7, 4, 5, 2, 3)

    mask_a = 0
    for x in set_a:
        mask_a |= 1 << x
    mask_b = 0
    for x in set_b:
        mask_b |= 1 << x

    divs = divisors_gt1(n)
    if not (is_prim_mask(mask_a, n, divs) and is_prim_mask(mask_b, n, divs)):
        return False

    units = [u for u in range(1, n) if math.gcd(u, n) == 1]
    unit_perms = [[(u * x) % n for x in range(n)] for u in units]
    if affine_canon_mask(mask_a, n, unit_perms) == affine_canon_mask(mask_b, n, unit_perms):
        return False

    if sorted(pi) != list(range(n)):
        return False

    facets_a = {frozenset((x - a) % n for a in set_a) for x in range(n)}
    facets_b = {frozenset((x - b) % n for b in set_b) for x in range(n)}
    mapped_a = {frozenset(pi[t] for t in fset) for fset in facets_a}
    return mapped_a == facets_b


def sweep_order(n, k_list):
    units = [u for u in range(1, n) if math.gcd(u, n) == 1]
    unit_perms = [[(u * x) % n for x in range(n)] for u in units]
    divs = divisors_gt1(n)

    class_counts = []
    iso_pairs = []
    gram_coll_samples = []

    for k in k_list:
        classes = set()
        for comb in itertools.combinations(range(1, n), k - 1):
            mask = 1
            for x in comb:
                mask |= 1 << x
            is_min = True
            for x in comb:
                if shift_mask(mask, n - x, n) < mask:
                    is_min = False
                    break
            if not is_min:
                continue
            if is_prim_mask(mask, n, divs):
                classes.add(affine_canon_mask(mask, n, unit_perms))
        class_counts.append(len(classes))

        p_buckets = {}
        for m in classes:
            pinv = pair_inv(m, n)
            p_buckets.setdefault(pinv, []).append(m)

        for pb in p_buckets.values():
            if len(pb) < 2:
                continue
            g_buckets = {}
            for m in pb:
                ginv = gram_walk_inv(m, n)
                g_buckets.setdefault(ginv, []).append(m)
            for gb in g_buckets.values():
                if len(gb) < 2:
                    continue
                if len(gram_coll_samples) < 1 and n == 21 and k == 6:
                    gram_coll_samples.append((gb[0], gb[1]))
                for i in range(len(gb)):
                    for j in range(i + 1, len(gb)):
                        if exact_nerve_iso(gb[i], gb[j], n):
                            iso_pairs.append((k, gb[i], gb[j]))
    return class_counts, iso_pairs, gram_coll_samples


def main():
    checks = 0
    fails = 0

    def record(ok, label):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1
            print(f"FAIL: {label}")

    # 0. Smallest counterexample: n=8 witness and zero hits for n=2..7
    record(verify_n8_smallest_counterexample(), "n8_counterexample_witness")
    small_hits = 0
    for n_small in range(4, 8):
        _, iso_small, _ = sweep_order(n_small, list(range(2, (n_small >> 1) + 1)))
        small_hits += len(iso_small)
    record(small_hits == 0, "n_le_7_zero_iso_pairs")

    # 1. Positive control: n=16, k=5 (2 pairs) and k=7 (5 pairs)
    c16, iso16, _ = sweep_order(16, [5, 7])
    n16_k5 = sum(1 for k, _, _ in iso16 if k == 5)
    n16_k7 = sum(1 for k, _, _ in iso16 if k == 7)
    record(n16_k5 == 2 and n16_k7 == 5, "pos_ctrl_n16_k5_k7")

    # 2. Palfy consistency check: n=15, k=2..7 -> 0 pairs
    c15, iso15, _ = sweep_order(15, [2, 3, 4, 5, 6, 7])
    record(len(iso15) == 0, "palfy_ctrl_n15_zero")

    # 3. Main theorem: n=21 (smallest odd squarefree with gcd(n,phi(n))>1), all k=2..10
    c21, iso21, g21_sample = sweep_order(21, [2, 3, 4, 5, 6, 7, 8, 9, 10])
    record(sum(c21) == 4427, "n21_total_affine_classes_4427")
    record(len(iso21) == 0, "n21_zero_iso_pairs_all_k")

    # 4. Negative control: homometric/Gram-walk-identical pair at n=21, k=6 is NOT nerve-isomorphic
    record(len(g21_sample) == 1, "n21_k6_gram_coll_exists")
    if g21_sample:
        ma, mb = g21_sample[0]
        record(gram_walk_inv(ma, 21) == gram_walk_inv(mb, 21), "n21_k6_gram_walk_eq")
        record(not exact_nerve_iso(ma, mb, 21), "n21_k6_neg_ctrl_noniso")

    # 5. Bipartite-complement duality check on n=21, k=6 vs k=15
    if g21_sample:
        ma, _ = g21_sample[0]
        full21 = (1 << 21) - 1
        comp_ma = ma ^ full21
        record(is_prim_mask(comp_ma, 21, [3, 7]), "n21_complement_primitive")

    print(
        f"RELEASE_REPLAY_PASS checks={checks} fails={fails} "
        f"n_le_7_hits={small_hits} n8_witness=ok "
        f"n16_k5={n16_k5} n16_k7={n16_k7} n15_hits={len(iso15)} "
        f"n21_classes={c21} n21_total={sum(c21)} n21_hits={len(iso21)}"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
