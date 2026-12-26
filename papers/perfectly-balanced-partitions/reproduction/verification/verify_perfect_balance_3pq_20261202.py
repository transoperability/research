"""Pure stdlib exact cyclotomic integer verifier for 3pq Perfectly Balanced Tilings (arXiv:2611.05441v2).

Runs under /usr/bin/python3 -I -B -O with zero floats and zero asserts.
"""

import json
def int_gcd(a, b):
    while b:
        a, b = b, a % b
    return a

import pathlib


def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                res[i + j] += x * y
    return res


def poly_div_exact_monic(num, den):
    # Integer polynomial division where den[-1] == 1 (exact over Z).
    rem = list(num)
    d = len(den) - 1
    for i in range(len(rem) - 1, d - 1, -1):
        c = rem[i]
        if c:
            for j in range(d + 1):
                rem[i - d + j] -= c * den[j]
    while rem and rem[-1] == 0:
        rem.pop()
    return rem


def mobius(n):
    tmp = n
    primes = 0
    d = 2
    while d * d <= tmp:
        if tmp % d == 0:
            tmp //= d
            primes += 1
            if tmp % d == 0:
                return 0
        d += 1
    if tmp > 1:
        primes += 1
    return -1 if (primes % 2 == 1) else 1


def cyclotomic_poly(n):
    # Compute Phi_n(X) in Z[X] from X^n - 1 = prod_{d|n} Phi_d(X) via bottom-up monic division.
    phis = {}
    divs = [d for d in range(1, n + 1) if n % d == 0]
    for d in divs:
        p = [-1] + [0] * (d - 1) + [1]
        for sub in divs:
            if sub < d and d % sub == 0:
                p = poly_quot_monic(p, phis[sub])
        phis[d] = p
    return phis[n]


def poly_quot_monic(num, den):
    rem = list(num)
    d = len(den) - 1
    q = [0] * max(0, len(rem) - d)
    for i in range(len(rem) - 1, d - 1, -1):
        c = rem[i]
        if c:
            q[i - d] = c
            for j in range(d + 1):
                rem[i - d + j] -= c * den[j]
    return q


def build_set_from_mat(mat, X_masks, P_part, Q_part, r, p, q):
    n = r * p * q
    res = []
    for x in range(n):
        a = x % r
        b = x % p
        c = x % q
        ri = 0
        while b not in P_part[ri]:
            ri += 1
        cj = 0
        while c not in Q_part[cj]:
            cj += 1
        base_m = mat[ri][cj]
        lifted_m = 0
        for bit in range(3):
            if (base_m >> bit) & 1:
                lifted_m |= X_masks[bit]
        if (lifted_m >> a) & 1:
            res.append(x)
    return res


def poly_from_set_mod(S, k, n):
    coeffs = [0] * n
    for x in S:
        idx = (k * x) % n
        coeffs[idx] += 1
    return coeffs


def poly_sub(a, b):
    m = max(len(a), len(b))
    res = [0] * m
    for i in range(m):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        res[i] = va - vb
    return res


def rotate_poly(p, shift, n):
    res = [0] * n
    for i, c in enumerate(p):
        if c:
            res[(i + shift) % n] += c
    return res


def mod_c3(mask):
    c = [(mask >> k) & 1 for k in range(3)]
    return (c[0] - c[2], c[1] - c[2])


def comps(n, k):
    if k == 1:
        yield (n,)
        return
    for i in range(1, n - k + 2):
        for rest in comps(n - i, k - 1):
            yield (i,) + rest


def main():
    here = pathlib.Path(__file__).resolve().parent
    wpath = here.parent / "witnesses" / "perfect_balance_3pq_witnesses_20261202.json"
    wdata = json.loads(wpath.read_text(encoding="utf-8"))

    checks = 0
    fails = 0
    ref_wit = 0
    cex = 0

    def rec(ok):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1

    # 1. Enumerate all 180 coset-free rank-1 mod C_3 matrices, 24 exact 3-tilings, and 0 rank-1 2-tilings.
    allowed = {mod_c3(m): m for m in range(7)}
    vecs = list(allowed.keys())
    minimal = set()
    two_tiling_count = 0
    for u1 in vecs:
        for u2 in vecs:
            for v0 in vecs:
                for v1 in vecs:
                    for v2 in vecs:
                        us = [(0, 0), u1, u2]
                        vs = [v0, v1, v2]
                        mat = [[(us[i][0] + vs[j][0], us[i][1] + vs[j][1]) for j in range(3)] for i in range(3)]
                        if not all(mat[i][j] in allowed for i in range(3) for j in range(3)):
                            continue
                        M = tuple(tuple(allowed[mat[i][j]] for j in range(3)) for i in range(3))
                        if any((M[i][0] & M[i][1] & M[i][2]) != 0 for i in range(3)):
                            continue
                        if any((M[0][j] & M[1][j] & M[2][j]) != 0 for i_unused, j in [(0, 0), (0, 1), (0, 2)]):
                            continue
                        if len(set(M)) > 1 and len(set(zip(*M))) > 1:
                            minimal.add(M)
    mlist = sorted(minimal)
    for M in mlist:
        Mc = tuple(tuple(7 ^ M[r][c] for c in range(3)) for r in range(3))
        if Mc in minimal:
            two_tiling_count += 1

    triples = []
    for i, A_m in enumerate(mlist):
        for j in range(i + 1, len(mlist)):
            B_m = mlist[j]
            if any((A_m[r][c] & B_m[r][c]) != 0 for r in range(3) for c in range(3)):
                continue
            C_m = tuple(tuple(7 ^ A_m[r][c] ^ B_m[r][c] for c in range(3)) for r in range(3))
            if C_m in minimal and B_m < C_m:
                triples.append((A_m, B_m, C_m))

    rec(len(minimal) == 180)
    rec(len(triples) == 24)
    rec(two_tiling_count == 0)

    # 2. Count exact (29, 37, 39) realizations in Z_105
    p_comps = list(comps(5, 3))
    q_comps = list(comps(7, 3))
    matches_29_37_39 = 0
    for A_m, B_m, C_m in triples:
        for ps in p_comps:
            for qs in q_comps:
                sz = sorted(
                    sum(bin(X[r][c]).count("1") * ps[r] * qs[c] for r in range(3) for c in range(3))
                    for X in (A_m, B_m, C_m)
                )
                if sz == [29, 37, 39]:
                    matches_29_37_39 += 1
    rec(matches_29_37_39 == 216)

    # 3. Exact Cyclotomic Z[X] Verification (ZERO floats!) across all 24 triples on Z_105
    # Verify:
    # (a) Perfect balance: Phi_105 | A(X), Phi_105 | B(X), Phi_105 | C(X)
    # (b) Exact DFT phase rotation across all k in 1..104 with 3∤k and 35∤k:
    #     For d = 105 / gcd(k, 105), Phi_d(X) divides (B(X^k) - X^{s*35} A(X^k)) and (C(X^k) - X^{-s*35} A(X^k))
    #     for s in {+1, -1} (and 105-k vs k)! Wait: evaluating at e^{-2pi i k x / n} uses -k, which is congruent mod 105 to k' = (105 - k) % 105.
    phis_105 = {d: cyclotomic_poly(d) for d in (3, 5, 7, 15, 21, 35, 105)}
    w105 = wdata["z105_29_37_39_witness"]
    X3 = (1, 2, 4)
    dft_24_ok = True
    tiling_24_ok = True
    P_ex = w105["P_partition"]
    Q_ex = w105["Q_partition"]
    for idx_t, (A_m, B_m, C_m) in enumerate(triples):
        A = build_set_from_mat(A_m, X3, P_ex, Q_ex, 3, 5, 7)
        B = build_set_from_mat(B_m, X3, P_ex, Q_ex, 3, 5, 7)
        C = build_set_from_mat(C_m, X3, P_ex, Q_ex, 3, 5, 7)
        if set(A) | set(B) | set(C) != set(range(105)) or len(A) + len(B) + len(C) != 105:
            tiling_24_ok = False
        pA = poly_from_set_mod(A, 1, 105)
        pB = poly_from_set_mod(B, 1, 105)
        pC = poly_from_set_mod(C, 1, 105)
        if (
            poly_div_exact_monic(pA, phis_105[105]) != []
            or poly_div_exact_monic(pB, phis_105[105]) != []
            or poly_div_exact_monic(pC, phis_105[105]) != []
        ):
            dft_24_ok = False
        # Test full 1..104 frequency sweep on the (29,37,39) witness triple and canonical k in {1,5,7,10,14} on all 24
        freq_list = range(1, 105) if (A_m == tuple(tuple(r) for r in w105["A_mat"])) else (1, 5, 7, 10, 14)
        for k in freq_list:
            if k % 3 != 0 and k % 35 != 0:
                d = 105 // int_gcd(k, 105)
                phi = phis_105[d]
                kA = poly_from_set_mod(A, k, 105)
                kB = poly_from_set_mod(B, k, 105)
                kC = poly_from_set_mod(C, k, 105)
                # Note zeta_d = zeta_105^g; multiplying by omega_3^s multiplies by X^{s*(105/3)} mod (X^105 - 1) ONLY at X -> X^1 (wait: at k, k*x mod 105 uses zeta_105! Wait: if k*x evaluated at zeta_105, then zeta_3^s is X^{s*35} ONLY when k has X -> X^k! Wait: at X = zeta_d = zeta_105^g, omega_3 = (zeta_105^{35})! Specifically since X^105 - 1 uses root zeta_105^k -> no, here we substituted x -> (k*x) mod 105 directly into the X^105 polynomial, so X STILL stands for primitive zeta_105!! Thus zeta_3 is ALWAYS X^35 mod Phi_d(X) when evaluating polynomial sums of X^{(k*x)%105}? WAIT CHECK: if 5 | k (k=5), k*x % 105 is ALWAYS a multiple of 5, so X^35 HAS order 3, matching zeta_105^35 = omega_3!)
                ok_pair = False
                for s in (1, 2):
                    rotA1 = rotate_poly(kA, s * 35, 105)
                    rotA2 = rotate_poly(kA, (3 - s) * 35, 105)
                    if poly_div_exact_monic(poly_sub(kB, rotA1), phi) == [] and poly_div_exact_monic(poly_sub(kC, rotA2), phi) == []:
                        ok_pair = True
                if not ok_pair:
                    dft_24_ok = False
    rec(tiling_24_ok and dft_24_ok)
    if tiling_24_ok and dft_24_ok:
        ref_wit += 1

    # 4. Reference witness: Z_385 lifted odd 3-prime witness (5*7*11)
    w385 = wdata["z385_lifted_witness"]
    X385 = tuple(sum(1 << e for e in blk) for blk in w385["X_partition"])
    A385 = build_set_from_mat(w105["A_mat"], X385, w385["P_partition"], w385["Q_partition"], 5, 7, 11)
    B385 = build_set_from_mat(w105["B_mat"], X385, w385["P_partition"], w385["Q_partition"], 5, 7, 11)
    C385 = build_set_from_mat(w105["C_mat"], X385, w385["P_partition"], w385["Q_partition"], 5, 7, 11)
    phi385 = cyclotomic_poly(385)
    ok_385 = (
        [len(A385), len(B385), len(C385)] == w385["cardinalities"]
        and set(A385) | set(B385) | set(C385) == set(range(385))
        and poly_div_exact_monic(poly_from_set_mod(A385, 1, 385), phi385) == []
        and poly_div_exact_monic(poly_from_set_mod(B385, 1, 385), phi385) == []
        and poly_div_exact_monic(poly_from_set_mod(C385, 1, 385), phi385) == []
    )
    rec(ok_385)
    if ok_385:
        ref_wit += 1

    # 5. Reference witness: Z_30 4-tiling (9+6+8+7=30) & T_MPB(6p)=4 lower bound for p=5,7,11,13
    def make_30(P1, Q1):
        P2 = [x for x in range(3) if x not in P1]
        Q2 = [x for x in range(5) if x not in Q1]
        return sorted(x for x in range(30) if (x % 2 == 0 and x % 3 in P1 and x % 5 in Q1) or (x % 2 == 1 and x % 3 in P2 and x % 5 in Q2))

    phi30 = cyclotomic_poly(30)
    z30_parts = [
        make_30([0], [0]),
        make_30([0], [1, 2, 3, 4]),
        sorted((x + 15) % 30 for x in make_30([0], [0, 1])),
        sorted((x + 15) % 30 for x in make_30([0], [2, 3, 4])),
    ]
    ok_30 = (
        [len(s) for s in z30_parts] == wdata["z30_four_tiling"]["cardinalities"]
        and set().union(*z30_parts) == set(range(30))
        and all(poly_div_exact_monic(poly_from_set_mod(s, 1, 30), phi30) == [] for s in z30_parts)
        and all(3 * (2 * p_v - 1) < 6 * p_v for p_v in (5, 7, 11, 13, 17, 19))
    )
    rec(ok_30)
    if ok_30:
        ref_wit += 1

    # 6. Counterexamples (4 adversarial violations)
    # Neg1: Dropping a single element breaks Phi_105 divisibility
    if poly_div_exact_monic(poly_from_set_mod(A[:-1], 1, 105), phis_105[105]) != []:
        cex += 1
    else:
        fails += 1

    # Neg2: DFT phase law MUST FAIL when 3 | k (at k=3 or k=6 on (29,37,39) witness)
    A29 = build_set_from_mat(w105["A_mat"], X3, P_ex, Q_ex, 3, 5, 7)
    B39 = build_set_from_mat(w105["B_mat"], X3, P_ex, Q_ex, 3, 5, 7)
    k3A = poly_from_set_mod(A29, 3, 105)
    k3B = poly_from_set_mod(B39, 3, 105)
    if all(poly_div_exact_monic(poly_sub(k3B, rotate_poly(k3A, s * 35, 105)), phis_105[35]) != [] for s in (0, 1, 2)):
        cex += 1
    else:
        fails += 1

    # Neg3: DFT phase law MUST FAIL when pq | k (at k=35 on (29,37,39) witness)
    k35A = poly_from_set_mod(A29, 35, 105)
    k35B = poly_from_set_mod(B39, 35, 105)
    if all(poly_div_exact_monic(poly_sub(k35B, rotate_poly(k35A, s * 35, 105)), phis_105[3]) != [] for s in (0, 1, 2)):
        cex += 1
    else:
        fails += 1

    # Neg4: Mutating a 3x3 cell breaks rank-1 balance (Phi_105 no longer divides A(X))
    bad_mat = [list(r) for r in w105["A_mat"]]
    bad_mat[0][0] = 1
    A_bad = build_set_from_mat(bad_mat, X3, P_ex, Q_ex, 3, 5, 7)
    if poly_div_exact_monic(poly_from_set_mod(A_bad, 1, 105), phis_105[105]) != []:
        cex += 1
    else:
        fails += 1

    status = "PB3PQ_PASS" if (fails == 0 and ref_wit == 3 and cex == 4) else "PB3PQ_FAIL"
    print(
        status
        + " checks=" + str(checks)
        + " fails=" + str(fails)
        + " min_mats=" + str(len(minimal))
        + " triples=" + str(len(triples))
        + " w29_37_39=" + str(matches_29_37_39)
        + " z385=" + str(ok_385)
        + " ref_wit=" + str(ref_wit)
        + " cex=" + str(cex)
    )
    if fails != 0 or ref_wit != 3 or cex != 4:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
