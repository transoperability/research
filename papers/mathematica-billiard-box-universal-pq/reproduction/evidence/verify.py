"""
Exact pure-Python verifier for:
  Universal Real-Shift Rigidity, Ordered Site-Count Laws (2p, 2q), and
  2-Subcube Classification for Cyclic Billiard Four-Box Strips.

Contract:
  - Python 3.9+ standard library only
  - 0 float, 0 assert (safe under /usr/bin/python3 -I -B -O)
  - Exact integer CRT and BFS sign propagation on Z/(2N Z)
  - 3 explicit negative controls (negative_control=3/3)
"""

from collections import deque
from itertools import combinations
import math
import sys


def crt_t10(r, s):
    """
    Solve t10 == r + 1 (mod 2r) and t10 == 0 (mod 2s) for odd coprime r, s.
    Returns residue in [0, 2*r*s - 1], or -1 if incompatible.
    """
    if (r + 1) % 2 != 0:
        return -1
    if math.gcd(r, s) != 1:
        return -1
    # t10 = 2*s*k, need 2*s*k == r + 1 (mod 2*r) <=> s*k == (r + 1)//2 (mod r)
    inv_s = pow(s, -1, r)
    k = (((r + 1) // 2) * inv_s) % r
    return (2 * s * k) % (2 * r * s)


def propagate_signs(centers_mod_2N, N):
    """
    Exact BFS sign propagation on Z/(2N Z) for reflection centers.
    Returns (ok, total_sites, neg_sites, pos_sites).
    """
    mod = 2 * N
    # Fixed sites of R_c(x) = (2c - x) mod 2N are c mod N and (c mod N) + N
    fixed = set()
    uniq_centers = sorted(set(c % N for c in centers_mod_2N))
    for c in uniq_centers:
        fixed.add(c)
        fixed.add(c + N)

    sign = {}
    q = deque()
    for x in sorted(fixed):
        sign[x] = -1
        q.append(x)

    while q:
        x = q.popleft()
        sx = sign[x]
        for c in uniq_centers:
            y = (2 * c - x) % mod
            if y == x:
                continue
            sy = -sx
            if y in sign:
                if sign[y] != sy:
                    return (False, 0, 0, 0)
            else:
                sign[y] = sy
                q.append(y)

    neg = sum(1 for v in sign.values() if v == -1)
    pos = sum(1 for v in sign.values() if v == 1)
    return (True, len(sign), neg, pos)


def exhaustive_4box_alignments(offsets_mod_2N, N):
    """
    Exhaustively find all normalized integral shift vectors (0, d2, d3, d4) in [0, N-1]^4
    with at most 2 upper classes mod N and at most 2 lower classes mod N that are consistent
    on both boundaries.
    """
    # At most 2 upper classes: all entries in {0, u} for some u in 0..N-1
    tested = set()
    passing = []
    for u in range(N):
        for mask in range(8):
            d2 = u if (mask & 1) else 0
            d3 = u if (mask & 2) else 0
            d4 = u if (mask & 4) else 0
            vec = (0, d2, d3, d4)
            if vec in tested:
                continue
            tested.add(vec)
            lower = tuple((vec[i] + offsets_mod_2N[i]) % (2 * N) for i in range(4))
            if len(set(c % N for c in lower)) > 2:
                continue
            ok_u, tu, nu, pu = propagate_signs(vec, N)
            if not ok_u:
                continue
            ok_l, tl, nl, pl = propagate_signs(lower, N)
            if not ok_l:
                continue
            passing.append((vec, lower, (tu, tl), (nu, pu, nl, pl)))
    return passing


def main():
    fails = 0

    # ------------------------------------------------------------------
    # 1. Theorems 1 & 2: Exact CRT idempotents, consistency, ordered site
    #    counts (2p, 2q) & (2q, 2p), and exact sign partitions (p+1, p-1)
    #    across ALL odd coprime pairs 3 <= p < q <= 25.
    # ------------------------------------------------------------------
    pq_pairs = [
        (p, q)
        for p in range(3, 26, 2)
        for q in range(p + 2, 26, 2)
        if math.gcd(p, q) == 1
    ]
    pq_ok = 0
    for p, q in pq_pairs:
        N = p * q
        t0 = crt_t10(1, N)
        alpha = crt_t10(p, q)
        beta = crt_t10(q, p)
        t3 = crt_t10(N, 1)
        if t0 != 0 or t3 != (alpha + beta) % (2 * N):
            fails += 1
            continue
        offsets = (t0, alpha, beta, t3)

        # Alignment A: (0, -alpha, 0, -alpha) mod N -> ordered (2p, 2q)
        uA = (-alpha) % N
        vecA = (0, uA, 0, uA)
        lowA = tuple((vecA[i] + offsets[i]) % (2 * N) for i in range(4))
        ok_uA, tuA, nuA, puA = propagate_signs(vecA, N)
        ok_lA, tlA, nlA, plA = propagate_signs(lowA, N)

        # Alignment B: (0, 0, -beta, -beta) mod N -> ordered (2q, 2p)
        uB = (-beta) % N
        vecB = (0, 0, uB, uB)
        lowB = tuple((vecB[i] + offsets[i]) % (2 * N) for i in range(4))
        ok_uB, tuB, nuB, puB = propagate_signs(vecB, N)
        ok_lB, tlB, nlB, plB = propagate_signs(lowB, N)

        condA = (
            ok_uA and ok_lA
            and (tuA, tlA) == (2 * p, 2 * q)
            and (nuA, puA) == (p + 1, p - 1)
            and (nlA, plA) == (q + 1, q - 1)
        )
        condB = (
            ok_uB and ok_lB
            and (tuB, tlB) == (2 * q, 2 * p)
            and (nuB, puB) == (q + 1, q - 1)
            and (nlB, plB) == (p + 1, p - 1)
        )
        if condA and condB:
            pq_ok += 1
        else:
            fails += 1

    # ------------------------------------------------------------------
    # 2. Exhaustive uniqueness check on N = 15, 21, 33, 35:
    #    Confirm EXACTLY 2 normalized integral alignments matching A and B.
    # ------------------------------------------------------------------
    exh_ok = 0
    for p, q in ((3, 5), (3, 7), (3, 11), (5, 7)):
        N = p * q
        alpha = crt_t10(p, q)
        beta = crt_t10(q, p)
        offsets = (0, alpha, beta, (alpha + beta) % (2 * N))
        passing = exhaustive_4box_alignments(offsets, N)
        want_vecs = {(0, (-alpha) % N, 0, (-alpha) % N), (0, 0, (-beta) % N, (-beta) % N)}
        got_vecs = {row[0] for row in passing}
        want_counts = {(2 * p, 2 * q), (2 * q, 2 * p)}
        got_counts = {row[2] for row in passing}
        if len(passing) == 2 and got_vecs == want_vecs and got_counts == want_counts:
            exh_ok += 1
        else:
            fails += 1

    # ------------------------------------------------------------------
    # 3. Theorem 3: General t-prime 2-subcube classification at N = 105 = 3*5*7
    #    All C(8, 4) = 70 four-subsets of the 8 coprime factorizations:
    #    EXACTLY (4^3 - 2*3^3 + 2^3)//2 = 9 admit consistent alignments!
    # ------------------------------------------------------------------
    primes = (3, 5, 7)
    N105 = 105
    facts = []
    for bits in range(8):
        r = 1
        s = 1
        for i, pr in enumerate(primes):
            if (bits >> i) & 1:
                r *= pr
            else:
                s *= pr
        facts.append((bits, r, s, crt_t10(r, s)))

    n105_total_subsets = 0
    n105_consistent_subsets = 0
    n105_subcube_match = 0
    for quad in combinations(facts, 4):
        n105_total_subsets += 1
        offs = tuple(x[3] for x in quad)
        # Check whether bit-vectors form a 2-subcube (some pairing has b0+b3 == b1+b2 in Z^3)
        bvs = [tuple((x[0] >> i) & 1 for i in range(3)) for x in quad]
        is_subcube = False
        for perm in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)):
            a, b, c, d = bvs[perm[0]], bvs[perm[1]], bvs[perm[2]], bvs[perm[3]]
            if all(a[i] + d[i] == b[i] + c[i] for i in range(3)):
                is_subcube = True
                break
        passing = exhaustive_4box_alignments(offs, N105)
        has_align = len(passing) > 0
        if has_align:
            n105_consistent_subsets += 1
        if has_align == is_subcube and (not has_align or len(passing) == 2):
            n105_subcube_match += 1
        else:
            fails += 1

    formula_t3 = (6 ** 3 - 2 * (4 ** 3) + 2 ** 3) // 8
    if n105_consistent_subsets != formula_t3:
        fails += 1

    # ------------------------------------------------------------------
    # 4. Negative Controls (negative_control=3/3)
    # ------------------------------------------------------------------
    negative_control = 0

    # NC1: Non-subcube 4-subset at N=105: {(1,105),(3,35),(5,21),(7,15)} has 0 consistent alignments
    nc1_offs = tuple(crt_t10(r, s) for r, s in ((1, 105), (3, 35), (5, 21), (7, 15)))
    if len(exhaustive_4box_alignments(nc1_offs, 105)) == 0:
        negative_control += 1
    else:
        fails += 1

    # NC2: Perturbing alignment A at N=21 from (0,7,0,7) to (0,1,0,1) gives >2 lower classes
    o21 = (0, crt_t10(3, 7), crt_t10(7, 3), crt_t10(21, 1))
    low_nc2 = tuple(((0, 1, 0, 1)[i] + o21[i]) % 21 for i in range(4))
    if len(set(low_nc2)) > 2:
        negative_control += 1
    else:
        fails += 1

    # NC3: Even factor p=2, q=3 fails CRT compatibility (r+1 odd)
    if crt_t10(2, 3) == -1:
        negative_control += 1
    else:
        fails += 1

    if fails != 0:
        print(f"BILLIARD_BOX_FAIL fails={fails}")
        sys.exit(1)

    print(
        "BILLIARD_BOX_PQ_PASS "
        f"pq_pairs={pq_ok}/{len(pq_pairs)} "
        f"exh_unique={exh_ok}/4 "
        f"n105_subcubes={n105_consistent_subsets}/{n105_total_subsets}(match={n105_subcube_match}/{n105_total_subsets}) "
        f"negative_control={negative_control}/3"
    )


if __name__ == "__main__":
    main()
