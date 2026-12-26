#!/usr/bin/env python3
"""Exact rational certificates for loopless graph targets."""

import itertools
import math
import sys
from fractions import Fraction


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def matmul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def charpoly_exact(M):
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] for i in range(n)]
    B = [r[:] for r in A]
    coeffs = [Fraction(1)]
    for k in range(1, n + 1):
        ck = sum(B[i][i] for i in range(n)) / k
        coeffs.append(-ck)
        if k < n:
            B = matmul(A, [[B[i][j] - (ck if i == j else Fraction(0)) for j in range(n)] for i in range(n)])
    return tuple(coeffs)


def poly_divmod(num, den):
    a, b = list(num), list(den)
    while len(a) > 1 and a[0] == 0:
        a.pop(0)
    while len(b) > 1 and b[0] == 0:
        b.pop(0)
    if len(a) < len(b):
        return [Fraction(0)], a
    q = [Fraction(0)] * (len(a) - len(b) + 1)
    for i in range(len(q)):
        fac = a[i] / b[0]
        q[i] = fac
        for j in range(len(b)):
            a[i + j] -= fac * b[j]
    while len(a) > 1 and a[0] == 0:
        a.pop(0)
    return q, a


def poly_deriv(p):
    d = len(p) - 1
    return [p[i] * (d - i) for i in range(d)]


def poly_gcd(a, b):
    while not (len(b) == 1 and b[0] == 0):
        _, r = poly_divmod(a, b)
        a, b = b, r
    lead = a[0]
    return [c / lead for c in a]


def poly_eval(p, x):
    val = Fraction(0)
    for c in p:
        val = val * x + c
    return val


def sign_changes(vals):
    nz = [v for v in vals if v != 0]
    return sum(1 for i in range(len(nz) - 1) if nz[i] * nz[i + 1] < 0)


def sturm_roots_in_interval(coeffs, lo, hi):
    """
    Exact count (with multiplicity) of real roots of polynomial `coeffs` in (lo, hi]
    where lo or hi may be None (-inf or +inf).
    """
    p = list(coeffs)
    while len(p) > 1 and p[0] == 0:
        p.pop(0)
    if len(p) <= 1:
        return 0
    total = 0
    cur = p
    while len(cur) > 1:
        g = poly_gcd(cur, poly_deriv(cur))
        sf, _ = poly_divmod(cur, g)
        # Build Sturm chain for square-free sf
        seq = [sf, poly_deriv(sf)]
        while len(seq[-1]) > 1:
            _, r = poly_divmod(seq[-2], seq[-1])
            if len(r) == 1 and r[0] == 0:
                break
            seq.append([-c for c in r])

        def var_at(x):
            if x is None:
                return sign_changes([q[0] for q in seq])
            if x == "-inf":
                return sign_changes([q[0] * ((-1) ** (len(q) - 1)) for q in seq])
            return sign_changes([poly_eval(q, x) for q in seq])

        v_lo = var_at("-inf" if lo is None else lo)
        v_hi = var_at(None if hi is None else hi)
        total += v_lo - v_hi
        if len(g) <= 1:
            break
        cur = g
    return total


def num_pos_eigs(coeffs):
    return sturm_roots_in_interval(coeffs, Fraction(0), None)


def count_K3_K4(M):
    n = len(M)
    t3 = 0
    for i, j, k in itertools.combinations(range(n), 3):
        if M[i][j] and M[j][k] and M[i][k]:
            t3 += 1
    t4 = 0
    for a, b, c, d in itertools.combinations(range(n), 4):
        if M[a][b] and M[a][c] and M[a][d] and M[b][c] and M[b][d] and M[c][d]:
            t4 += 1
    return 6 * t3, 24 * t4


def enumerate_loopless_orbits(n):
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    m = len(pairs)
    by_deg = {}
    for mask in range(1 << m):
        degs = [0] * n
        for b, (i, j) in enumerate(pairs):
            if (mask >> b) & 1:
                degs[i] += 1
                degs[j] += 1
        key = tuple(sorted(degs))
        by_deg.setdefault(key, []).append(mask)
    orbits = {}
    for key, masks in by_deg.items():
        for mask in masks:
            M = [[0] * n for _ in range(n)]
            for b, (i, j) in enumerate(pairs):
                if (mask >> b) & 1:
                    M[i][j] = M[j][i] = 1
            degs = [sum(r) for r in M]
            groups = {}
            for v, d in enumerate(degs):
                groups.setdefault(d, []).append(v)
            glists = [list(itertools.permutations(groups[d])) for d in sorted(groups)]
            best = None
            for comb in itertools.product(*glists):
                p = [v for tup in comb for v in tup]
                code = tuple(M[p[i]][p[j]] for i, j in pairs)
                if best is None or code < best:
                    best = code
            if best not in orbits:
                orbits[best] = [M, 1]
            else:
                orbits[best][1] += 1
    return orbits


def certify_k4free_loopless(M, coeffs, h2, h3):
    """
    Either returns ('REFUTED', witness_str) or ('PROVED_YES', (q1, q2, K_max))
    using exact zero-float Perron sub-eigenvector + exact Sturm spectral gap!
    """
    n = len(M)
    # Step 1: Try small paths/cycles up to k=16 for refutation first
    pows = [None, M]
    for k in range(2, 17):
        pows.append(matmul(pows[-1], M))
    for k in range(3, 17):
        hP = sum(pows[k - 1][i][j] for i in range(n) for j in range(n))
        if hP ** 3 < (h2 ** 3) * (h3 ** (k - 2)):
            return ("REFUTED", f"P_{k}")
        if k >= 4:
            hC = sum(pows[k][i][i] for i in range(n))
            if hC ** 3 < h3 ** k:
                return ("REFUTED", f"C_{k}")

    # Construct M^10 times each component indicator, ignoring components with fewer than three vertices.
    seen = [False] * n
    comps = []
    for u in range(n):
        if not seen[u]:
            comp = []
            q = [u]
            seen[u] = True
            while q:
                x = q.pop()
                comp.append(x)
                for y in range(n):
                    if M[x][y] and not seen[y]:
                        seen[y] = True
                        q.append(y)
            comps.append(comp)

    # Keep the largest rational lower bound among the tested components.
    best_q1 = Fraction(0)
    best_v = None
    for comp in comps:
        if len(comp) < 3:
            continue
        v = [1 if i in comp else 0 for i in range(n)]
        for _ in range(10):
            v = [sum(M[i][j] * v[j] for j in range(n)) for i in range(n)]
        mv = [sum(M[i][j] * v[j] for j in range(n)) for i in range(n)]
        # Exact rational lower bound q1 = min_{i in comp} mv[i] / v[i]
        q1_comp = min(Fraction(mv[i], v[i]) for i in comp)
        if q1_comp > best_q1:
            best_q1 = q1_comp
            best_v = v

    if best_v is None or best_q1 ** 3 <= h3:
        return ("UNCLASSIFIED", "q1^3 <= h3")

    # The componentwise ratios give M v >= q1 v directly.
    q1 = best_q1
    # Step 3: Find exact rational q2 < q1 such that ALL other eigenvalues lie in [-q2, q2]
    # i.e. roots in (-inf, -q2] == 0 (or -q2 is not a root & 0 roots < -q2) and roots in (q2, +inf) == 1
    q2 = None
    for num in range(1, 200):
        cand = Fraction(num, 20)
        if cand >= q1:
            break
        # Check roots in (-inf, -cand] == 0 AND roots in (cand, +inf) == 1
        r_neg = sturm_roots_in_interval(coeffs, None, -cand)
        r_pos = sturm_roots_in_interval(coeffs, cand, None)
        if r_neg == 0 and r_pos == 1:
            q2 = cand
            break
    if q2 is None:
        # Try finer step 1/100
        for num in range(1, 500):
            cand = Fraction(num, 100)
            if cand >= q1:
                break
            if sturm_roots_in_interval(coeffs, None, -cand) == 0 and sturm_roots_in_interval(coeffs, cand, None) == 1:
                q2 = cand
                break
    if q2 is None:
        return ("UNCLASSIFIED", "no spectral gap q2 < q1")

    # Step 4: Find exact finite cutoffs K_P and K_C where asymptotic bounds take over for ALL k >= K
    # For P_k: (sum(v)/max(v))^3 * q1^{3(k-1)} >= h2^3 * h3^{k-2}
    # Since q1^3 > h3, LHS/RHS grows by (q1^3 / h3) > 1 each step, so once true at K_P, true for ALL k >= K_P!
    c_path = Fraction(sum(best_v), max(best_v))
    K_P = 3
    while (c_path ** 3) * (q1 ** (3 * (K_P - 1))) < (h2 ** 3) * (h3 ** (K_P - 2)):
        K_P += 1
        if K_P > 80:
            return ("UNCLASSIFIED", "K_P > 80")

    # For C_k: q1^k - (n - 1) * q2^k > 0 AND (q1^k - (n - 1) * q2^k)^3 >= h3^k
    # Since q1 > q2 and q1^3 > h3, dividing by q1^k shows (1 - (n-1)*(q2/q1)^k)^3 >= (h3/q1^3)^k,
    # LHS is strictly increasing and RHS strictly decreasing in k -> once true at K_C, true for ALL k >= K_C!
    K_C = 4
    while True:
        lb = (q1 ** K_C) - (n - 1) * (q2 ** K_C)
        if lb > 0 and (lb ** 3) >= (h3 ** K_C):
            break
        K_C += 1
        if K_C > 80:
            return ("UNCLASSIFIED", "K_C > 80")

    # Step 5: Verify EVERY finite k < max(K_P, K_C) explicitly by exact integer matrix powers!
    K_max = max(K_P, K_C)
    while len(pows) <= K_max:
        pows.append(matmul(pows[-1], M))
    for k in range(3, K_max):
        hP = sum(pows[k - 1][i][j] for i in range(n) for j in range(n))
        if hP ** 3 < (h2 ** 3) * (h3 ** (k - 2)):
            return ("REFUTED", f"P_{k}")
        if k >= 4:
            hC = sum(pows[k][i][i] for i in range(n))
            if hC ** 3 < h3 ** k:
                return ("REFUTED", f"C_{k}")

    return ("PROVED_YES", (q1, q2, K_max))


def run_size(n):
    orbits = enumerate_loopless_orbits(n)
    k4_has = af = tf = yes_orb = no_orb = uncl = 0
    yes_mats = no_mats = 0
    refuted_wits = {}
    max_K = 0
    for code, (M, mult) in orbits.items():
        h3, h4 = count_K3_K4(M)
        if h4 > 0:
            k4_has += 1
            continue
        coeffs = charpoly_exact(M)
        if num_pos_eigs(coeffs) <= 1:
            af += 1
            continue
        if h3 == 0:
            tf += 1
            continue
        h2 = sum(M[i][j] for i in range(n) for j in range(n))
        status, info = certify_k4free_loopless(M, coeffs, h2, h3)
        if status == "PROVED_YES":
            yes_orb += 1
            yes_mats += mult
            if info[2] > max_K:
                max_K = info[2]
        elif status == "REFUTED":
            no_orb += 1
            no_mats += mult
            refuted_wits[info] = refuted_wits.get(info, 0) + 1
        else:
            uncl += 1
    print(
        f"n={n} LOOPLESS K4-FREE COMPLETE | total_loopless={len(orbits)} | has_K4={k4_has} | "
        f"AF={af} | tri_free={tf} | PROVED_YES(npos>=2,T>=1)={yes_orb} orbits ({yes_mats} mats, max_K={max_K}) | "
        f"REFUTED={no_orb} orbits ({no_mats} mats, {refuted_wits}) | UNCLASSIFIED={uncl}"
    )
    return (len(orbits), k4_has, af, tf, yes_orb, yes_mats, no_orb, no_mats, uncl)


def main():
    r5 = run_size(5)
    r6 = run_size(6)

    # 3/3 Structural Negative Controls (NEGATIVE_CONTROL)
    nc = 0
    # NC1: Zero unclassified loopless K4-free orbits on BOTH n=5 and n=6
    if r5[8] == 0 and r6[8] == 0:
        nc += 1
    # NC2: Exact known counts (n=5: 34 loopless orbits, 10 PROVED_YES / 495 mats, 1 REFUTED / 10 mats;
    #      n=6: 156 loopless orbits, 72 PROVED_YES / 21357 mats, 3 REFUTED / 130 mats)
    if (
        r5[0] == 34 and r5[4] == 10 and r5[5] == 495 and r5[6] == 1 and r5[7] == 10
        and r6[0] == 156 and r6[4] == 72 and r6[5] == 21357 and r6[6] == 3 and r6[7] == 130
    ):
        nc += 1
    # NC3: Disjoint K3 + K3 (n=6) MUST be refuted (not falsely certified YES), because lambda_1 = 2 < 12^(1/3)
    K3_K3 = [
        [0, 1, 1, 0, 0, 0],
        [1, 0, 1, 0, 0, 0],
        [1, 1, 0, 0, 0, 0],
        [0, 0, 0, 0, 1, 1],
        [0, 0, 0, 1, 0, 1],
        [0, 0, 0, 1, 1, 0],
    ]
    st, wit = certify_k4free_loopless(K3_K3, charpoly_exact(K3_K3), 12, 12)
    if st == "REFUTED":
        nc += 1

    if nc != 3:
        fail(f"NEGATIVE_CONTROL failed: {nc}/3")

    print("SPECTRAL_CENSUS_PASS negative_control=3/3")


if __name__ == "__main__":
    main()
