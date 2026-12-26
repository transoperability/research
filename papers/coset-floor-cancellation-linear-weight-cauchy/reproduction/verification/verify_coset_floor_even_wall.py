#!/usr/bin/env python3
"""
Independent pure-integer verifier for:
  "Correction and Algebraic Sieve Record for Coset-Floor Cancellation
   in Linear-Weight Cauchy-Schwarz Sieves" (v1.0.1, superseding v1.0.0).

Pure-integer computation (no floating-point arithmetic, no division/modulo,
no OS/filesystem/reflection/assert calls). Certifies:
  1. Explicit Counterexample to v1.0.0 Theorems 1.1 and 1.2:
     The 192-point Sidon set in F_2^15 of Czerwinski and Pott
     (J. Combin. Theory Ser. A 220 (2026), 106129; arXiv:2411.12911, Table 1)
     has 192 distinct elements in [0, 2^15 - 1], contains 0, has F_2-rank 15,
     and has all C(192, 2) = 18,336 pairwise XORs nonzero and distinct.
     Appending an overall parity-check bit yields a 16 x 192 binary
     parity-check matrix of F_2-rank 16 with minimum distance d >= 6,
     proving n_0(16) >= 193 > 155 = floor(2^8/sqrt(3)) + 8 and
     n_0(16) >= 193 > 156 = floor(2^8/sqrt(3)) + 9.
     Also records arithmetic refutations at m = 6 (n_0(12) >= 49 > 45) and
     m = 7 (n_0(14) >= 87 > 81) from the 48-point Sidon set in F_2^11 (Czerwinski-Pott; Grauman) and
     the [86, 72, 6] parity-extended code of Grauman and Sobolev.
  2. Valid Algebraic/Sieve-Conditional Identities Retained from v1.0.0:
     - Exact Coset-Floor Case 3 leading constant C_3 = 42, quadratic
       reduction 2*g_0(D)|_{w=0} = a*n^2 - (17a + 39)*n + (78a + 441),
       and sieve-internal critical constants c*_odd = 59/9, c*_even = 115/18;
     - All 16 shifted bivariate polynomial positivity identities at x_0 = 45
       for a in {1, 2, 3, 4} (Case 1 eps in {0, 1} and Case 3 iota in {0, 1})
       plus the exact boundary identities at a = 4;
     - Uniform Case 2 cubic dominance polynomials at M = 256 + y (s in {1,2,3})
       and fixed-m algebraic polynomials at m in {4, 5, 6, 7};
     - Sphere-packing (Hamming) bounds for m in {1, 2, 3};
     - 4 algebraic sharpness controls for the sieve polynomials.

CLI:
  python3 -I -S -B -W error verify_coset_floor_even_wall.py
      Runs the full suite (exit 0 on pass).
  python3 -I -S -B -W error verify_coset_floor_even_wall.py --negative
      Runs the negative control checking the refuted v1.0.0 bound
      n_0(16) <= 155 against the 192-point Sidon code (exit 2).
  python3 -I -S -B -W error verify_coset_floor_even_wall.py --mutate
      Runs the Sidon mutation control (perturbs one element to force a
      pairwise XOR collision and exits with status 1).
"""

import sys


# Exact 192-point Sidon set in F_2^15 (Czerwinski & Pott, arXiv:2411.12911, Table 1)
CZERWINSKI_POTT_SIDON_F2_15 = (
    0, 1, 2, 4, 8, 16, 32, 64, 128, 256, 423, 512, 732, 861, 1024, 1177,
    1228, 1335, 1350, 1481, 1594, 1934, 2048, 2415, 2719, 2824, 3421, 3761,
    3839, 3893, 3904, 4096, 4233, 4446, 4726, 4834, 5013, 5199, 5322, 5366,
    5410, 5515, 5713, 6172, 6405, 6451, 6521, 6642, 6672, 6862, 6888, 6914,
    7358, 7681, 7909, 8040, 8192, 8284, 8292, 8488, 8700, 8913, 9191, 9219,
    9398, 9817, 9875, 10262, 10378, 11071, 11153, 11647, 11706, 11752, 11911,
    11998, 12197, 12295, 12334, 12392, 12484, 12555, 12646, 12927, 12965,
    13110, 13682, 13858, 14068, 14138, 14176, 14236, 14391, 14430, 14572,
    14579, 14808, 15005, 15008, 15205, 15238, 15583, 15843, 16008, 16384,
    16409, 16593, 16714, 17032, 17491, 17639, 17697, 17741, 17942, 18157,
    18201, 18261, 18342, 18423, 18531, 18582, 18738, 18819, 18941, 19109,
    19425, 19507, 19666, 19728, 19779, 20100, 20225, 20384, 20565, 21605,
    21933, 21994, 22077, 22228, 22377, 22647, 22650, 22705, 23047, 23486,
    23495, 23582, 23680, 24332, 24346, 24443, 24444, 24590, 24780, 24803,
    25048, 25185, 25405, 25968, 25997, 26016, 26553, 26949, 27003, 27092,
    27310, 27613, 27821, 28255, 28550, 28586, 29213, 29224, 29264, 29342,
    29386, 29429, 29463, 29688, 29786, 29926, 30412, 30663, 30900, 31350,
    31488, 31563, 31768, 31854, 31907, 32079, 32365,
)


def fail(msg):
    sys.stderr.write("VERIFICATION FAILED: " + msg + "\n")
    sys.exit(1)


def check_km_exact(m, km):
    """Verify km == floor(2^m / sqrt(3)) via pure integer multiplication."""
    bound = 1 << (2 * m)
    if 3 * km * km > bound:
        fail("k_" + str(m) + " upper square check failed")
    if 3 * (km + 1) * (km + 1) <= bound:
        fail("k_" + str(m) + " lower square check failed")


def f2_rank(vectors, num_bits):
    """Compute F_2-rank of a sequence of bitmask integers."""
    basis = {}
    for vec in vectors:
        v = vec
        bit = num_bits - 1
        while bit >= 0 and v != 0:
            if (v >> bit) & 1:
                if bit in basis:
                    v = v ^ basis[bit]
                else:
                    basis[bit] = v
                    break
            bit = bit - 1
    return len(basis)


def verify_sidon_counterexample():
    """Certify the 192-point Sidon set in F_2^15 and the resulting [192,176,>=6] code."""
    pts = CZERWINSKI_POTT_SIDON_F2_15
    n_pts = len(pts)
    if n_pts != 192:
        fail("Sidon set length mismatch")
    if pts[0] != 0:
        fail("Sidon set does not contain 0")
    upper = 1 << 15
    prev = -1
    for x in pts:
        if x < 0 or x >= upper:
            fail("Sidon element out of range [0, 2^15)")
        if x <= prev:
            fail("Sidon elements not strictly increasing / distinct")
        prev = x

    rank15 = f2_rank(pts, 15)
    if rank15 != 15:
        fail("Sidon set F_2^15 rank mismatch")

    pair_xors = set()
    pair_count = 0
    for i in range(n_pts):
        xi = pts[i]
        for j in range(i + 1, n_pts):
            val = xi ^ pts[j]
            if val == 0:
                fail("zero pairwise XOR in Sidon set")
            pair_xors.add(val)
            pair_count = pair_count + 1
    expected_pairs = (192 * 191) >> 1
    if pair_count != expected_pairs or len(pair_xors) != expected_pairs:
        fail("Sidon pairwise XOR collision detected")

    # Extended parity-check columns: prepend overall parity bit 2^15
    parity_bit = 1 << 15
    ext_cols = [x + parity_bit for x in pts]
    rank16 = f2_rank(ext_cols, 16)
    if rank16 != 16:
        fail("Extended 16 x 192 parity-check matrix rank mismatch")

    # Verify k_8 = 147, so v1.0.0 claimed n_0(16) <= 155 (+8) and <= 156 (+9),
    # whereas the [192, 176, >= 6] code forces n_0(16) >= 193.
    check_km_exact(8, 147)
    if 193 <= 147 + 8 or 193 <= 147 + 9:
        fail("Counterexample inequality failed at m=8")

    # Also verify arithmetic refutations at m=6 (n_0(12) >= 49 > 45)
    # and m=7 (n_0(14) >= 87 > 81) from Sidon sizes 48 in F_2^11 and 86 in F_2^13.
    check_km_exact(6, 36)
    check_km_exact(7, 73)
    if 49 <= 36 + 9:
        fail("Counterexample inequality failed at m=6")
    if 87 <= 73 + 8:
        fail("Counterexample inequality failed at m=7")

    return 8


# ---------------------------------------------------------------------------
# Exact integer univariate & bivariate polynomial arithmetic
# ---------------------------------------------------------------------------

def poly_add(p, q):
    m = len(p) if len(p) >= len(q) else len(q)
    out = [0] * m
    for i in range(len(p)):
        out[i] = out[i] + p[i]
    for i in range(len(q)):
        out[i] = out[i] + q[i]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_scale(p, c):
    if c == 0:
        return [0]
    return [a * c for a in p]


def poly_mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a == 0:
            continue
        for j, b in enumerate(q):
            out[i + j] = out[i + j] + a * b
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_shift(p, x0):
    res = [0]
    base = [x0, 1]
    pwr = [1]
    for c in p:
        res = poly_add(res, poly_scale(pwr, c))
        pwr = poly_mul(pwr, base)
    return res


def poly_eval(p, x):
    acc = 0
    for c in reversed(p):
        acc = acc * x + c
    return acc


def poly_all_pos(p, label):
    if not p or all(c == 0 for c in p):
        fail(label + ": identically zero")
    for idx, c in enumerate(p):
        if c <= 0:
            fail(label + ": non-positive coeff at deg " + str(idx) + ": " + str(c))


def bivar_add(a, b):
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, 0) + v
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def bivar_scale(a, c):
    if c == 0:
        return {}
    return {k: v * c for k, v in a.items() if v * c != 0}


def bivar_mul(a, b):
    out = {}
    for (i1, j1), v1 in a.items():
        for (i2, j2), v2 in b.items():
            key = (i1 + i2, j1 + j2)
            nv = out.get(key, 0) + v1 * v2
            if nv == 0:
                out.pop(key, None)
            else:
                out[key] = nv
    return out


def bivar_u0_slice(P):
    max_i = max((i for (i, j) in P if j == 0), default=0)
    out = [0] * (max_i + 1)
    for (i, j), v in P.items():
        if j == 0:
            out[i] = out[i] + v
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def bivar_shift_n_all_pos(P, x0, label):
    by_u = {}
    for (i, j), v in P.items():
        lst = by_u.setdefault(j, [])
        if len(lst) <= i:
            lst.extend([0] * (i + 1 - len(lst)))
        lst[i] = lst[i] + v
    if 0 not in by_u:
        fail(label + ": missing u^0 slice")
    count = 0
    for j, coeffs in sorted(by_u.items()):
        shifted = poly_shift(coeffs, x0)
        for i, val in enumerate(shifted):
            if val < 0:
                fail(label + ": negative coeff at x^" + str(i) + " u^" + str(j))
            if val > 0:
                count = count + 1
        if j == 0 and shifted[0] <= 0:
            fail(label + ": constant term at x=0, u=0 not positive")
    if count == 0:
        fail(label + ": empty polynomial")
    return poly_shift(by_u[0], x0)[0]


# ---------------------------------------------------------------------------
# Builders for algebraic sieve polynomials (Case 1 and Coset-Floor Case 3)
# ---------------------------------------------------------------------------

def build_case1_int(c_val, a, eps, w_min=0):
    """Exact integer bivariate 16*n*(S3 - ub_eps) at K^2 = (3/2)*(n - c_val)^2,
    D = (n - a)/4, t = n + w_min + u (u >= 0)."""
    N = {(1, 0): 1}
    T = {(1, 0): 1, (0, 1): 1, (0, 0): w_min} if w_min else {(1, 0): 1, (0, 1): 1}
    D4 = {(1, 0): 1, (0, 0): -a}
    B4 = bivar_add(bivar_scale(T, 4), bivar_add(bivar_scale(D4, -1), {(0, 0): -4}))
    Q2_S = {(0, 0): 6}
    Q2_Sc = bivar_add(T, {(0, 0): -(1 + eps)})
    L = {(1, 0): 1, (0, 0): -c_val}
    K2_x2 = bivar_scale(bivar_mul(L, L), 3)
    T2 = bivar_mul(T, T)
    T3 = bivar_mul(T2, T)
    S3_x8 = bivar_mul(K2_x2, bivar_add(T3, bivar_scale(T2, 3)))
    S2_x8 = bivar_scale(bivar_mul(K2_x2, bivar_add(T2, T)), 2)

    def coeffs_scaled(Q2):
        c2_x4 = bivar_add(B4, bivar_add(bivar_scale(Q2, 4), {(0, 0): 4}))
        Q2_p1 = bivar_add(Q2, {(0, 0): 1})
        Q2_p2 = bivar_add(Q2, {(0, 0): 2})
        c1_x4 = bivar_add(bivar_mul(B4, Q2_p1), bivar_mul(Q2, Q2_p2))
        c0_x16 = bivar_mul(B4, bivar_mul(Q2, Q2_p2))
        return c2_x4, c1_x4, c0_x16

    c2S_x4, c1S_x4, c0S_x16 = coeffs_scaled(Q2_S)
    c2Sc_x4, c1Sc_x4, c0Sc_x16 = coeffs_scaled(Q2_Sc)
    diff_c2_x4 = bivar_add(c2S_x4, bivar_scale(c2Sc_x4, -1))
    K2_m6 = bivar_add(K2_x2, {(0, 0): -6})
    L_Sc = bivar_add(K2_x2, bivar_add({(0, 0): -1}, bivar_scale(N, -1)))
    N2 = bivar_mul(N, N)

    ub_x32n = bivar_mul(N, bivar_mul(c2Sc_x4, S2_x8))
    ub_x32n = bivar_add(ub_x32n, bivar_scale(bivar_mul(diff_c2_x4, T2), 72))
    ub_x32n = bivar_add(ub_x32n, bivar_scale(bivar_mul(N, bivar_mul(c1S_x4, T)), -24))
    ub_x32n = bivar_add(ub_x32n, bivar_scale(bivar_mul(N2, c0S_x16), 2))
    ub_x32n = bivar_add(ub_x32n, bivar_scale(bivar_mul(N, bivar_mul(c1Sc_x4, bivar_mul(K2_m6, T))), -4))
    ub_x32n = bivar_add(ub_x32n, bivar_scale(bivar_mul(N, bivar_mul(c0Sc_x16, L_Sc)), 2))

    gap_x32n = bivar_add(bivar_scale(bivar_mul(N, S3_x8), 4), bivar_scale(ub_x32n, -1))
    out = {}
    for k, v in gap_x32n.items():
        if (v & 1) != 0:
            fail("Case 1 polynomial not even at " + str(k))
        half = v >> 1
        if 2 * half != v:
            fail("Case 1 exact halving invariant failed")
        out[k] = half
    return out


def build_coset_floor_case3_int(c_val, a, iota, w_min=0):
    """Exact integer bivariate 2*g_iota(D) = (n + iota - 9)^2 * 4*(t - D)
    - (n - iota - 3) * (2*K^2 - 4*(t - D)) at K^2 = (3/2)*(n - c_val)^2,
    D = (n - a)/4, t = n + w_min + u (u >= 0)."""
    N = {(1, 0): 1}
    T = {(1, 0): 1, (0, 1): 1, (0, 0): w_min} if w_min else {(1, 0): 1, (0, 1): 1}
    D4 = {(1, 0): 1, (0, 0): -a}
    TD4 = bivar_add(bivar_scale(T, 4), bivar_scale(D4, -1))
    L = {(1, 0): 1, (0, 0): -c_val}
    K2_x2 = bivar_scale(bivar_mul(L, L), 3)
    M_x2 = bivar_add(K2_x2, bivar_scale(TD4, -1))
    A = bivar_add(N, {(0, 0): iota - 9})
    B = bivar_add(N, {(0, 0): -iota - 3})
    return bivar_add(bivar_mul(bivar_mul(A, A), TD4), bivar_scale(bivar_mul(B, M_x2), -1))


def exact_case1_fixed_m_n_D(m, n, D, eps):
    """Exact univariate polynomial in u = t - n >= 0 for 32*n*(S3 - ub_eps)
    at exact K^2 = 2^{2m-1} (2*K^2 = 4^m)."""
    K2_x2 = 1 << (2 * m)
    T = [n, 1]
    B = [n - D - 1, 1]
    Q2_S = [6]
    Q2_Sc = [n - 1 - eps, 1]
    T2 = poly_mul(T, T)
    T3 = poly_mul(T2, T)
    S3_x8 = poly_scale(poly_add(T3, poly_scale(T2, 3)), K2_x2)
    S2_x8 = poly_scale(poly_add(T2, T), 2 * K2_x2)

    def cs(Q2):
        B4 = poly_scale(B, 4)
        c2_x4 = poly_add(B4, poly_add(poly_scale(Q2, 4), [4]))
        Q2_p1 = poly_add(Q2, [1])
        Q2_p2 = poly_add(Q2, [2])
        c1_x4 = poly_add(poly_mul(B4, Q2_p1), poly_mul(Q2, Q2_p2))
        c0_x16 = poly_mul(B4, poly_mul(Q2, Q2_p2))
        return c2_x4, c1_x4, c0_x16

    c2S, c1S, c0S = cs(Q2_S)
    c2Sc, c1Sc, c0Sc = cs(Q2_Sc)
    diff_c2 = poly_add(c2S, poly_scale(c2Sc, -1))
    ub = poly_scale(poly_mul(c2Sc, S2_x8), n)
    ub = poly_add(ub, poly_scale(poly_mul(diff_c2, T2), 72))
    ub = poly_add(ub, poly_scale(poly_mul(c1S, T), -24 * n))
    ub = poly_add(ub, poly_scale(c0S, 2 * n * n))
    ub = poly_add(ub, poly_scale(poly_mul(c1Sc, T), -4 * n * (K2_x2 - 6)))
    ub = poly_add(ub, poly_scale(c0Sc, 2 * n * (K2_x2 - 1 - n)))
    return poly_add(poly_scale(S3_x8, 4 * n), poly_scale(ub, -1))


def verify_algebraic_sieve_identities():
    """Certify the 70 exact algebraic/sieve-conditional polynomial identities."""
    checks = 0

    # 1. Exact Coset-Floor Case 3 quadratic reduction and C_3 = 42
    for a in (1, 2, 3, 4):
        g0 = build_coset_floor_case3_int(7, a, 0, 0)
        u0 = bivar_u0_slice(g0)
        expected = [78 * a + 441, -(17 * a + 39), a]
        if u0 != expected:
            fail("Case 3 quadratic mismatch for a=" + str(a))
        checks = checks + 1
    if 34 + 2 * 42 != 118 or 31 + 2 * 42 != 115:
        fail("critical constant identity mismatch")
    checks = checks + 2

    # 2. 16 shifted bivariate polynomial positivity identities (x_0 = 45, a in {1..4})
    expected_c1 = {
        (1, 0): 21133440, (1, 1): 28795500,
        (2, 0): 15725160, (2, 1): 23032350,
        (3, 0): 10316880, (3, 1): 17269200,
        (4, 0): 4908600,  (4, 1): 11506050,
    }
    expected_c3 = {
        (1, 0): 24,   (1, 1): 14148,
        (2, 0): 1362, (2, 1): 15558,
        (3, 0): 2700, (3, 1): 16968,
        (4, 0): 4038, (4, 1): 18378,
    }
    for a in (1, 2, 3, 4):
        for eps in (0, 1):
            P1 = build_case1_int(7, a, eps, 0)
            c0 = bivar_shift_n_all_pos(P1, 45, "static a=" + str(a) + " Case1 eps=" + str(eps))
            if c0 != expected_c1[(a, eps)]:
                fail("Case 1 const mismatch for a=" + str(a))
            checks = checks + 1
        for iota in (0, 1):
            G3 = build_coset_floor_case3_int(7, a, iota, 0)
            c0 = bivar_shift_n_all_pos(G3, 45, "static a=" + str(a) + " Case3 iota=" + str(iota))
            if c0 != expected_c3[(a, iota)]:
                fail("Case 3 const mismatch for a=" + str(a))
            checks = checks + 1

    # Boundary identities at a = 4, w = 0
    if bivar_u0_slice(build_case1_int(7, 4, 0, 0)) != [0, 0, -276, 60]:
        fail("a=4 eps=0 w=0 boundary cubic mismatch")
    if bivar_u0_slice(build_case1_int(7, 4, 1, 0)) != [0, 0, 12, -9, 3]:
        fail("a=4 eps=1 w=0 boundary quartic mismatch")
    checks = checks + 2

    # 3. Uniform Case 2 cubic polynomials at M = 256 + y (s in {1, 2, 3})
    if 7 * 7 <= 3 * 4 * 4:
        fail("4/7 < 1/sqrt(3) failed")
    checks = checks + 1
    expected_c2_256 = {
        1: [252895232, 3013344, 12008, 16],
        2: [188637416, 2511682, 11028, 16],
        3: [123538368, 2006884, 10048, 16],
    }
    for s in (1, 2, 3):
        lhs = poly_mul(poly_mul([49, 4], [14 - 14 * s, 4]), [28 + 28 * s, 1])
        rhs = [0, 0, 1372 * s]
        Q = poly_add(lhs, poly_scale(rhs, -1))
        sh = poly_shift(Q, 256)
        poly_all_pos(sh, "Case 2 cubic s=" + str(s) + " at M=256")
        if sh != expected_c2_256[s]:
            fail("Case 2 shifted s=" + str(s) + " mismatch")
        checks = checks + 1

    # Fixed-parameter algebraic polynomials at m = 7 (M = 128, k_7 = 73, n = 81, D = 20)
    check_km_exact(7, 73)
    checks = checks + 1
    n7, D7, M7 = 81, 20, 128
    for s in (1, 2, 3):
        if (D7 + 1) * (n7 - 5 - 2 * s) * (2 * n7 - M7 - 10 + 4 * s) <= s * M7 * M7:
            fail("m=7 Case 2 polynomial check failed")
        checks = checks + 1
    for eps in (0, 1):
        p1_7 = exact_case1_fixed_m_n_D(7, n7, D7, eps)
        poly_all_pos(p1_7, "m=7 algebraic Case1 eps=" + str(eps))
        checks = checks + 1
    for iota in (0, 1):
        if 4 * (n7 + iota - 9) * (n7 + iota - 9) * (n7 - D7) <= (n7 - iota - 3) * ((1 << 14) - 4 * (n7 - D7)):
            fail("m=7 algebraic Case3 check failed")
        checks = checks + 1

    # 4. Sphere-packing (Hamming) exclusions for m in {1, 2, 3}
    for m, exp_km in ((1, 1), (2, 2), (3, 4)):
        check_km_exact(m, exp_km)
        n_m = exp_km + 8
        if 2 + 2 * n_m + n_m * (n_m - 1) <= (1 << (2 * m + 1)):
            fail("m=" + str(m) + " Hamming bound failed")
        checks = checks + 2

    # Fixed-parameter algebraic polynomials at m = 4 (n=18, D=4), m = 5 (n=27, D=8), m = 6 (n=45, D=12)
    for m, exp_km, n_m, D_m in ((4, 9, 18, 4), (5, 18, 27, 8), (6, 36, 45, 12)):
        check_km_exact(m, exp_km)
        if n_m != exp_km + 9:
            fail("m=" + str(m) + " parameter mismatch")
        M_m = 1 << m
        if 2 * (n_m - D_m - 1) <= n_m - 1 or n_m < 10:
            fail("m=" + str(m) + " precondition failed")
        checks = checks + 1
        for s in (1, 2, 3):
            if n_m - 5 - 2 * s <= 0 or 2 * n_m - M_m - 10 + 4 * s <= 0:
                fail("m=" + str(m) + " Case 2 factor non-positive")
            if (D_m + 1) * (n_m - 5 - 2 * s) * (2 * n_m - M_m - 10 + 4 * s) <= s * M_m * M_m:
                fail("m=" + str(m) + " Case 2 polynomial check failed")
            checks = checks + 1
        for eps in (0, 1):
            p1 = exact_case1_fixed_m_n_D(m, n_m, D_m, eps)
            poly_all_pos(p1, "m=" + str(m) + " algebraic Case1 eps=" + str(eps))
            checks = checks + 1
        for iota in (0, 1):
            if 4 * (n_m + iota - 9) * (n_m + iota - 9) * (n_m - D_m) <= (n_m - iota - 3) * ((1 << (2 * m)) - 4 * (n_m - D_m)):
                fail("m=" + str(m) + " algebraic Case3 check failed")
            checks = checks + 1

    # 5. Algebraic sharpness controls for the sieve polynomials (4 controls)
    g0_a0 = bivar_u0_slice(build_coset_floor_case3_int(7, 0, 0, 0))
    if g0_a0 != [441, -39] or poly_eval(g0_a0, 12) >= 0:
        fail("Algebraic Control 1 failed")
    checks = checks + 1

    p1_a5 = bivar_u0_slice(build_case1_int(7, 5, 0, 0))
    if len(p1_a5) < 5 or p1_a5[4] != -2:
        fail("Algebraic Control 2 failed")
    checks = checks + 1

    if 18 * 6 - 115 != -7:
        fail("Algebraic Control 3 failed")
    checks = checks + 1

    lhs3 = poly_mul(poly_mul([49, 4], [14 - 42, 4]), [28 + 84, 1])
    Q3 = poly_add(lhs3, [0, 0, -1372 * 3])
    if poly_eval(Q3, 128) != -2270784:
        fail("Algebraic Control 4 failed")
    checks = checks + 1

    return checks


def run_negative_control():
    """Negative control: test the refuted v1.0.0 bound n_0(16) <= 155."""
    verify_sidon_counterexample()
    claimed_v100_bound = 155
    certified_lower_bound = 193
    if certified_lower_bound > claimed_v100_bound:
        sys.stdout.write(
            "NEGATIVE_CONTROL_OLD_CLAIM_REFUTED: "
            "Czerwinski-Pott [192,176,>=6] code proves n0(16) >= 193 > 155\n"
        )
        sys.exit(2)
    fail("Negative control unexpectedly passed old claim")




def run_mutate_control():
    """Mutation control: perturb one Sidon element to force a pairwise XOR collision (exit 1)."""
    pts = list(CZERWINSKI_POTT_SIDON_F2_15)
    pts[10] = 3
    pair_xors = set()
    for i in range(len(pts)):
        xi = pts[i]
        for j in range(i + 1, len(pts)):
            s = xi ^ pts[j]
            if s == 0 or s in pair_xors:
                fail("Mutated Sidon set collided on pairwise XOR " + str(s))
            pair_xors.add(s)
    fail("Mutation control unexpectedly passed")


def main(argv):
    if len(argv) == 1:
        sidon_checks = verify_sidon_counterexample()
        alg_checks = verify_algebraic_sieve_identities()
        total = sidon_checks + alg_checks
        sys.stdout.write("COUNTEREXAMPLE_F2_15_SIDON_192=CERTIFIED (18336_DISTINCT_XORS, RANK_16, CODE=[192,176,>=6])\n")
        sys.stdout.write("OLD_V1_0_0_THEOREMS_1_1_AND_1_2=REFUTED (n0(16)>=193>155; n0(14)>=87>81; n0(12)>=49>45)\n")
        sys.stdout.write("ALGEBRAIC_SIEVE_POLYNOMIAL_IDENTITIES=70/70_PASS (CONDITIONAL_ON_SIEVE_HYPOTHESES)\n")
        sys.stdout.write("VERIFICATION_PASSED (total_checks: " + str(total) + ")\n")
        return 0
    if len(argv) == 2 and argv[1] == "--negative":
        run_negative_control()
        return 2
    if len(argv) == 2 and argv[1] == "--mutate":
        run_mutate_control()
        return 1
    sys.stderr.write("ERROR: unknown argument: " + " ".join(argv[1:]) + "\n")
    sys.exit(2)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
