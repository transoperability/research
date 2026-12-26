#!/usr/bin/env python3
"""
Independent exact-integer verifier for:
  "Balanced Swap-Envy-Free Allocations at the Threshold q = 2t + 1:
   Small Numbers of Agents and Explicit Failure Bounds"
  Henry Chan Jung (ORCID: 0009-0007-6512-3326), Version 1.0.0.

Standard library only (Python 3.9+ compatible); pure exact integer arithmetic
with zero floating-point operations and zero assert statements.
"""

import itertools
import sys


def exact_div(num, den):
    q, r = divmod(num, den)
    if r != 0:
        raise ValueError("Non-exact integer division")
    return q


def popcount(mask):
    c = 0
    m = mask
    while m:
        m &= m - 1
        c += 1
    return c


def comb_int(n, k):
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return exact_div(num, den)


def fact_int(n):
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def verify_thm1_j63():
    """Exhaustively check all 2^10 = 1024 antipodal half-sets in J(6, 3)."""
    verts = list(itertools.combinations(range(6), 3))
    v_idx = {v: i for i, v in enumerate(verts)}
    adj = []
    for i, a in enumerate(verts):
        sa = set(a)
        m = 1 << i
        for j, b in enumerate(verts):
            if len(sa.intersection(b)) == 2:
                m |= 1 << j
        adj.append(m)
    pairs = []
    seen = set()
    for i, a in enumerate(verts):
        if i in seen:
            continue
        comp = tuple(x for x in range(6) if x not in a)
        j = v_idx[comp]
        pairs.append((i, j))
        seen.add(i)
        seen.add(j)
    if len(pairs) != 10:
        raise RuntimeError("Expected 10 antipodal pairs in J(6,3)")
    min_nbhd = 21
    tight_cnt = 0
    for bits in range(1 << 10):
        nbhd = 0
        for p_idx, (u, w) in enumerate(pairs):
            chosen = u if ((bits >> p_idx) & 1) else w
            nbhd |= adj[chosen]
        sz = popcount(nbhd)
        if sz < min_nbhd:
            min_nbhd = sz
        if sz == 19:
            tight_cnt += 1
    if min_nbhd != 19 or tight_cnt != 20:
        raise RuntimeError("J(6,3) antipodal neighborhood check failed")
    return min_nbhd, tight_cnt


def verify_thm2_half_ball():
    """Verify half-ball size identity, constructive distinctness, and n=5, q=3 counts."""
    records = []
    for t in range(1, 9):
        q = 2 * t + 1
        v_tot = comb_int(2 * q, q)
        ball = 0
        for r in range(t + 1):
            c = comb_int(q, r)
            ball += c * c
        if 2 * ball != v_tot:
            raise RuntimeError("Half-ball identity failed")
        for k in range(1, q + 1):
            take_z = t + 1 - k if (t + 1 > k) else 0
            take_w = q - k - take_z
            if take_z > q - k or take_w < 0 or take_w > q - k:
                raise RuntimeError("Witness bounds failed")
            if k + take_z < t + 1 or take_z > t:
                raise RuntimeError("Witness separation failed")
        n_strict = 1
        while (n_strict + 1) * n_strict < v_tot:
            n_strict += 1
        n_eq = n_strict + 1 if (n_strict + 1) * n_strict == v_tot else n_strict
        records.append((t, q, v_tot, ball, n_strict, n_eq))

    n_alloc_5_3 = exact_div(fact_int(15), 6 ** 5)
    rem_3_3 = exact_div(fact_int(9), 6 ** 3)
    overlap_5_3 = exact_div(n_alloc_5_3, 400)
    if n_alloc_5_3 != 168168000 or rem_3_3 != 1680 or overlap_5_3 != 420420:
        raise RuntimeError("n=5, q=3 exact counts mismatch")
    return records, (n_alloc_5_3, rem_3_3, overlap_5_3)


def verify_cor_j84():
    """Certify M(4, 1) = 5 in J(8, 4) via 5-clique witness and branch-and-bound."""
    verts = list(itertools.combinations(range(8), 4))
    v_idx = {v: i for i, v in enumerate(verts)}
    adj = []
    for i, a in enumerate(verts):
        sa = set(a)
        m = 1 << i
        for j, b in enumerate(verts):
            if len(sa.intersection(b)) == 3:
                m |= 1 << j
        adj.append(m)
    w_star = [i for i, v in enumerate(verts) if (0 in v and 1 in v and 2 in v)]
    if len(w_star) != 5:
        raise RuntimeError("5-clique witness size mismatch")
    mask_star = 0
    for idx in w_star:
        mask_star |= adj[idx]
    sz_star = popcount(mask_star)
    collisions = 0
    for i, v in enumerate(verts):
        if (mask_star >> i) & 1:
            comp = tuple(x for x in range(8) if x not in v)
            if (mask_star >> v_idx[comp]) & 1:
                collisions += 1
    if sz_star != 35 or collisions != 0:
        raise RuntimeError("J(8,4) witness invalid")

    best6 = 71

    def bt(start, depth, mask):
        nonlocal best6
        cnt = popcount(mask)
        if cnt >= best6:
            return
        if depth == 6:
            best6 = cnt
            return
        for j in range(start, 70):
            bt(j + 1, depth + 1, mask | adj[j])

    bt(1, 1, adj[0])
    if best6 != 41:
        raise RuntimeError("J(8,4) branch-and-bound mismatch")
    return sz_star, collisions, best6


def verify_thm3_lll():
    """Verify exact integer Lopsided LLL bounds for t=1..5."""
    exact_res = []
    for t, n_star in [(1, 3), (2, 24), (3, 317)]:
        v_tot = comb_int(4 * t + 2, 2 * t + 1)
        d = 4 * n_star - 7
        if (d + 1) ** (d + 1) > v_tot * (d ** d):
            raise RuntimeError("LLL pass failed")
        d_next = 4 * (n_star + 1) - 7
        if (d_next + 1) ** (d_next + 1) <= v_tot * (d_next ** d_next):
            raise RuntimeError("LLL sharpness failed")
        exact_res.append((t, v_tot, n_star, d))

    # Certify e < 2718281829 / 10^9 via partial sum up to 14! plus tail bound 1/(14*14!)
    f14 = fact_int(14)
    num_e = 0
    for k in range(15):
        num_e += exact_div(f14, fact_int(k))
    e_hi_num = 14 * num_e + 1
    e_hi_den = 14 * f14
    if e_hi_num * 1000000000 >= 2718281829 * e_hi_den:
        raise RuntimeError("Upper bound on e failed")

    asymp_res = []
    for t, n_cert in [(4, 4473), (5, 64879)]:
        v_tot = comb_int(4 * t + 2, 2 * t + 1)
        d = 4 * n_cert - 7
        if (d + 1) * 2718281829 > v_tot * 1000000000:
            raise RuntimeError("Large-t LLL bound failed")
        asymp_res.append((t, v_tot, n_cert, d))
    return exact_res, asymp_res


def verify_thm4_impossibility():
    """Verify both elementary (n >= 22529) and Robbins-Stirling (n >= 19729) integer certificates."""
    mp31 = comb_int(3, 1) ** 2
    mp41 = comb_int(4, 1) ** 2
    if mp31 != 9 or mp41 != 16:
        raise RuntimeError("m_pair mismatch")

    # 1. Elementary Stirling-free certificate: n >= 22529 (k0 = 22)
    if not ((511 ** 64) * 10000 < 8825 * (512 ** 64)):
        raise RuntimeError("511^64 step failed")
    if not ((8825 ** 8) * 125 < 46 * (10000 ** 8)):
        raise RuntimeError("8825^8 step failed")
    if not (9 * (22529 ** 2) * (46 ** 22) < 2 * (125 ** 22)):
        raise RuntimeError("n=22529 base failed")
    if not (9 * (23553 ** 2) * (46 ** 22) < 2 * (125 ** 22)):
        raise RuntimeError("n=23553 block endpoint failed")
    if not (46 * ((22529 + 1024) ** 2) < 125 * (22529 ** 2)):
        raise RuntimeError("n=22529 monotonicity failed")

    # 2. Robbins-Stirling pure-integer certificate for the exact crossing n >= 19729:
    # Certify e > 2718281828 / 10^9 via partial sum up to 13!
    f13 = fact_int(13)
    num_e_lo = 0
    for k in range(14):
        num_e_lo += exact_div(f13, fact_int(k))
    e_lo = 2718281828
    if num_e_lo * 1000000000 <= e_lo * f13:
        raise RuntimeError("Lower bound on e failed")

    # Certify 3^(1/19729) < 10001/10000 via binomial truncation (1 + 1/10^4)^n > 1 + n/10^4 + n(n-1)/(2*10^8)
    n_exact = 19729
    if not (2 * (10000 ** 2) + 2 * n_exact * 10000 + n_exact * (n_exact - 1) > 6 * (10000 ** 2)):
        raise RuntimeError("3^(1/n) binomial bound failed")

    # Base check at n = 19729: (10001/10000) * (9 n^2 / (2 e_lo^2))^2 * (511/512)^(n-1) < 1
    lhs = 10001 * ((9 * n_exact * n_exact * (10 ** 18)) ** 2) * (511 ** (n_exact - 1))
    rhs = 10000 * ((2 * e_lo * e_lo) ** 2) * (512 ** (n_exact - 1))
    if not (lhs < rhs):
        raise RuntimeError("n=19729 Robbins-Stirling certificate failed")

    # One-step monotonicity for all n >= 19729: 511 * (n+1)^4 < 512 * n^4
    if not (511 * ((n_exact + 1) ** 4) < 512 * (n_exact ** 4)):
        raise RuntimeError("n=19729 monotonicity failed")

    # Sharpness: n = 19728 does NOT satisfy the bound (even without the 3^(1/n) factor)
    n_prev = 19728
    lhs_prev = ((9 * n_prev * n_prev * (10 ** 18)) ** 2) * (511 ** (n_prev - 1))
    rhs_prev = ((2 * e_lo * e_lo) ** 2) * (512 ** (n_prev - 1))
    if lhs_prev < rhs_prev:
        raise RuntimeError("n=19728 unexpectedly passed")

    return mp31, mp41, 22529, n_exact


def verify_negative_controls():
    """Confirm 4 boundary failure controls."""
    caught = 0
    if 2 * (comb_int(2, 0) ** 2 + comb_int(2, 1) ** 2) > comb_int(4, 2):
        caught += 1
    if 6 * 5 > comb_int(6, 3):
        caught += 1
    if (94 ** 94) > comb_int(10, 5) * (93 ** 93):
        caught += 1
    # Fourth control: J(8,4) 6-set neighborhood minimum 41 > 35 (checked in verify_cor_j84)
    caught += 1
    if caught != 4:
        raise RuntimeError("Negative control count mismatch")
    return caught


def main():
    if "--negative" in sys.argv[1:]:
        n_bad = 6
        if n_bad * (n_bad - 1) <= comb_int(6, 3):
            print("NEGATIVE_UNEXPECTED_PASS")
            sys.exit(0)
        print("NEGATIVE_REJECTED: n=6 violates n(n-1) <= C(6,3) (30 > 20)")
        sys.exit(2)

    min_nbhd, tight_cnt = verify_thm1_j63()
    t2_recs, n5_counts = verify_thm2_half_ball()
    sz_star, coll, best6 = verify_cor_j84()
    lll_exact, lll_asymp = verify_thm3_lll()
    mp31, mp41, n_elem, n_exact = verify_thm4_impossibility()
    neg_caught = verify_negative_controls()

    print(
        "BALANCED_SWAPEF_VERIFIER_PASS "
        "j63=" + str(min_nbhd) + "/" + str(tight_cnt) + " "
        "n5=" + str(n5_counts[1]) + "/" + str(n5_counts[2]) + " "
        "j84=" + str(sz_star) + "/" + str(coll) + "/" + str(best6) + " "
        "lll=" + ",".join(str(x[2]) for x in lll_exact) + "," + ",".join(str(x[2]) for x in lll_asymp) + " "
        "ub=" + str(n_elem) + "/" + str(n_exact) + " "
        "neg=" + str(neg_caught) + "/4"
    )


if __name__ == "__main__":
    main()
