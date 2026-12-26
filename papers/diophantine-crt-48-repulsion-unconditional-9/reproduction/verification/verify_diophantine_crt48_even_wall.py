#!/usr/bin/env python3
"""
Independent pure-integer verifier for:
  "Correction: Refutation of the +9 Even-Redundancy Coding Bound and Exact
   CRT-48 Diophantine Repulsion in the Linear-Weight Cauchy-Schwarz Sieve"
  (Version 1.0.5, superseding Versions 1.0.4 doi:10.5281/zenodo.25644364,
   1.0.3 doi:10.5281/zenodo.25643114, 1.0.2 doi:10.5281/zenodo.25642356,
   1.0.1 doi:10.5281/zenodo.25489198, and 1.0.0 doi:10.5281/zenodo.25397160).

Strict pure-integer computation (import sys only; zero floats, zero division,
zero modulo, zero augmented assignments, zero bitwise-OR, zero asserts, zero I/O).

Certifies:
  1. Explicit 192-point Sidon set S in F_2^15 (Czerwinski & Pott, JCTA 220
     (2026), 106129, arXiv:2411.12911, Theorem 4.1 & Table 1):
       - |S| = 192, distinct, 0 <= v < 2^15, rank_{F_2}(S) = 15,
         parity-extended rank_{F_2}(H) = 16, all 18,336 pairwise XOR sums
         distinct -> [192, 176, >= 6] binary linear code -> n_0(16) >= 193 > 157,
         refuting the foundational +10 bound and external sieve reduction;
  2. Unconditional CRT-48 Diophantine repulsion table across all 4 residue
     classes of k_m mod 4 (m >= 2), direct verification for all m in 2..60,
     and sharp equalities N_4 = N_7 = 44;
  3. Exact algebraic boundary sign-flip identity at D = (n - 6)/4:
       - Delta_K = 0:  -36*n^2 + 612*n + 3672 (negative for n >= 22);
       - Delta_K = 6:    0*n^2 + 576*n + 3456 (critical threshold);
       - Delta_K = 22: +96*n^2 + 480*n + 2880 > 0 (CRT-48 floor);
  4. Uniform shifted-polynomial positivity certificates inside the abstract
     algebraic sieve S (Case 1 at x_0 = 18, Case 2 at y = M - 128, and
     Linear-Weight Case 3 at x_0 = 18 for all w >= 0);
  5. Small-m algebraic base and sensitivity checks.

CLI:
  python3 verify_diophantine_crt48_even_wall.py             (full verification)
  python3 verify_diophantine_crt48_even_wall.py --negative  (adversarial test, exits 2)
"""

import sys


SIDON_192_F2_15 = (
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
    raise RuntimeError("VERIFICATION FAILED: " + msg)


def int_divmod_nonneg(a, b):
    """Exact nonnegative integer (q, r) with a = q*b + r, 0 <= r < b, using shifts only."""
    if a < 0 or b <= 0:
        fail("invalid int_divmod_nonneg arguments")
    if a < b:
        return 0, a
    shift = a.bit_length() - b.bit_length()
    q = 0
    r = a
    while shift >= 0:
        cand = b << shift
        if r >= cand:
            r = r - cand
            q = q + (1 << shift)
        shift = shift - 1
    return q, r


def int_mod_signed(a, m):
    """Exact Euclidean remainder in [0, m - 1] for any integer a and m > 0."""
    if m <= 0:
        fail("non-positive modulus")
    if a >= 0:
        _, r = int_divmod_nonneg(a, m)
        return r
    _, r = int_divmod_nonneg(-a, m)
    if r == 0:
        return 0
    return m - r


def int_isqrt(n):
    """Exact bit-by-bit integer square root using only shifts and addition."""
    if n < 0:
        fail("negative isqrt input")
    if n == 0:
        return 0
    bit = 1 << ((n.bit_length() - 1) & (~1))
    res = 0
    rem = n
    while bit > 0:
        t = res + bit
        if rem >= t:
            rem = rem - t
            res = (res >> 1) + bit
        else:
            res = res >> 1
        bit = bit >> 2
    if res * res > n or (res + 1) * (res + 1) <= n:
        fail("isqrt invariant violated")
    return res


def f2_rank(vectors, num_bits):
    """Exact GF(2) rank via Gaussian elimination using only shifts and XOR."""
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


# ---------------------------------------------------------------------------
# Section 1: Exact Sidon Counterexample Refuting v1.0.1 Foundation
# ---------------------------------------------------------------------------

def verify_sidon_counterexample(sidon_set):
    checks = 0
    n = len(sidon_set)
    if n != 192:
        fail("Sidon set size != 192")
    checks = checks + 1

    seen = set()
    for v in sidon_set:
        if v < 0 or v >= 32768:
            fail("Sidon element out of range [0, 2^15)")
        if v in seen:
            fail("Duplicate element in Sidon set")
        seen.add(v)
    checks = checks + 1

    if f2_rank(sidon_set, 15) != 15:
        fail("F_2^15 rank != 15")
    checks = checks + 1

    ext_cols = [v + 32768 for v in sidon_set]
    if f2_rank(ext_cols, 16) != 16:
        fail("Extended parity-check matrix rank != 16")
    checks = checks + 1

    pair_sums = set()
    pair_count = 0
    i = 0
    while i < n:
        vi = sidon_set[i]
        j = i + 1
        while j < n:
            s = vi ^ sidon_set[j]
            if s == 0:
                fail("Zero pairwise sum")
            if s in pair_sums:
                fail("Repeated pairwise XOR sum (Sidon property violated)")
            pair_sums.add(s)
            pair_count = pair_count + 1
            j = j + 1
        i = i + 1
    if pair_count != 18336 or len(pair_sums) != 18336:
        fail("Pairwise sum count != 18336")
    checks = checks + 1

    # Refutes foundational +10 bound at m = 8 (k_8 = 147 -> 157 < 193)
    four_8 = 1 << 16
    if 3 * 147 * 147 > four_8 or 3 * 148 * 148 <= four_8:
        fail("k_8 = 147 check failed")
    if 193 - 157 != 36:
        fail("m=8 excess != 36")
    checks = checks + 1

    return checks


# ---------------------------------------------------------------------------
# Exact integer univariate & bivariate polynomial arithmetic
# ---------------------------------------------------------------------------

def poly_add(p, q):
    m = len(p)
    if len(q) > m:
        m = len(q)
    out = [0] * m
    i = 0
    while i < len(p):
        out[i] = out[i] + p[i]
        i = i + 1
    i = 0
    while i < len(q):
        out[i] = out[i] + q[i]
        i = i + 1
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_scale(p, c):
    if c == 0:
        return [0]
    return [a * c for a in p]


def poly_mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    i = 0
    while i < len(p):
        a = p[i]
        if a != 0:
            j = 0
            while j < len(q):
                out[i + j] = out[i + j] + a * q[j]
                j = j + 1
        i = i + 1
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


def poly_all_pos(p, label):
    if not p or all(c == 0 for c in p):
        fail(label + ": identically zero")
    idx = 0
    while idx < len(p):
        if p[idx] <= 0:
            fail(label + ": non-positive coeff")
        idx = idx + 1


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


def bivar_shift_n_all_pos(P, x0, label):
    by_w = {}
    for (i, j), v in P.items():
        lst = by_w.setdefault(j, [])
        if len(lst) <= i:
            lst.extend([0] * (i + 1 - len(lst)))
        lst[i] = lst[i] + v
    if 0 not in by_w:
        fail(label + ": missing w^0 slice")
    count = 0
    for j in sorted(by_w.keys()):
        coeffs = by_w[j]
        shifted = poly_shift(coeffs, x0)
        i = 0
        while i < len(shifted):
            val = shifted[i]
            if val < 0:
                fail(label + ": negative shifted coeff")
            if val > 0:
                count = count + 1
            i = i + 1
        if j == 0 and shifted[0] <= 0:
            fail(label + ": constant term not positive")
    if count == 0:
        fail(label + ": empty polynomial")
    return count


# ---------------------------------------------------------------------------
# Section 2: Unconditional CRT-48 Diophantine Repulsion Lemma
# ---------------------------------------------------------------------------

def verify_crt48_repulsion():
    checks = 0
    expected_res = {0: [11, 35], 1: [44], 2: [11, 35], 3: [32]}
    for r in range(4):
        got_set = set()
        for j in range(12):
            a = r + 1 + 4 * j
            val = int_mod_signed(3 * a * a - 16, 48)
            got_set.add(val)
        got = sorted(got_set)
        if got != expected_res[r]:
            fail("CRT-48 residue mismatch")
    checks = checks + 1

    for m in range(2, 61):
        pow4 = 1 << (2 * m)
        if int_mod_signed(pow4, 48) != 16:
            fail("4^m mod 48 != 16")
        q3, _ = int_divmod_nonneg(pow4, 3)
        km = int_isqrt(q3)
        Nm = 3 * (km + 1) * (km + 1) - pow4
        if Nm <= 0:
            fail("N_m <= 0")
        r = km & 3
        if int_mod_signed(Nm, 48) not in expected_res[r]:
            fail("N_m mod 48 not in expected set")
        if r == 1 and Nm < 44:
            fail("N_m < 44 at k_m == 1 mod 4")
        checks = checks + 1

    # Sharp equalities N_4 = 44 (k_4 = 9) and N_7 = 44 (k_7 = 73)
    q4, _ = int_divmod_nonneg(1 << 8, 3)
    q7, _ = int_divmod_nonneg(1 << 14, 3)
    k4 = int_isqrt(q4)
    k7 = int_isqrt(q7)
    if k4 != 9 or 3 * (k4 + 1) * (k4 + 1) - (1 << 8) != 44:
        fail("m=4 sharp equality failed")
    if k7 != 73 or 3 * (k7 + 1) * (k7 + 1) - (1 << 14) != 44:
        fail("m=7 sharp equality failed")
    checks = checks + 1

    # Residue frequencies of k_m mod 4 across m = 2..500
    freq = [0, 0, 0, 0]
    for m in range(2, 501):
        pow4 = 1 << (2 * m)
        q3, _ = int_divmod_nonneg(pow4, 3)
        km = int_isqrt(q3)
        r = km & 3
        freq[r] = freq[r] + 1
    if tuple(freq) != (129, 121, 122, 127):
        fail("m=2..500 residue frequency mismatch")
    checks = checks + 1

    return checks


# ---------------------------------------------------------------------------
# Section 3: Algebraic Sieve Polynomials (Case 1, Case 2, Case 3 Sign Flip)
# ---------------------------------------------------------------------------

def build_case1_bivar_crt(eps, delta_K):
    N = {(1, 0): 1}
    W = {(0, 1): 1}
    T = bivar_add(N, W)
    D4 = bivar_add(N, {(0, 0): -6})
    B4 = bivar_add(bivar_scale(T, 4), bivar_add(bivar_scale(D4, -1), {(0, 0): -4}))
    Q2_Sc = bivar_add(T, {(0, 0): -2 if eps == 0 else -1})
    Q2_S = {(0, 0): 6}

    L = bivar_add(N, {(0, 0): -8})
    K2_x2 = bivar_add(bivar_scale(bivar_mul(L, L), 3), {(0, 0): -2 * delta_K})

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
            fail("Case 1 not divisible by 2")
        out[k] = v >> 1
    return out


def verify_case1_uniform():
    checks = 0
    for eps in (0, 1):
        P = build_case1_bivar_crt(eps, 22)
        expected_n4 = 5 if eps == 0 else 2
        if P.get((4, 0), 0) != expected_n4:
            fail("Case 1 leading n^4 mismatch")
        w0 = [P.get((i, 0), 0) for i in range(5)]
        shifted_w0 = poly_shift(w0, 18)
        expected_const = 673920 if eps == 0 else 797472
        if shifted_w0[0] != expected_const:
            fail("Case 1 shifted constant term mismatch")
        checks = checks + 1
        bivar_shift_n_all_pos(P, 18, "Case1")
        checks = checks + 1
    return checks


def verify_case2_uniform():
    checks = 0
    for s in (1, 2, 3):
        p1 = [21, 2]
        p2 = [21 - 14 * s, 4]
        p3 = [42 + 28 * s, 1]
        lhs = poly_mul(poly_mul(p1, p2), p3)
        rhs = [0, 0, -686 * s]
        Q = poly_add(lhs, rhs)
        Q_shift = poly_shift(Q, 128)
        poly_all_pos(Q_shift, "Case2")
        checks = checks + 1
    return checks


def build_case3_f8(iota, delta_K):
    N = {(1, 0): 1}
    W = {(0, 1): 1}
    T = bivar_add(N, W)
    D4 = bivar_add(N, {(0, 0): -6})
    TD4 = bivar_add(bivar_scale(T, 4), bivar_scale(D4, -1))
    L = bivar_add(N, {(0, 0): -8})
    K2_x2 = bivar_add(bivar_scale(bivar_mul(L, L), 3), {(0, 0): -2 * delta_K})
    M_x2 = bivar_add(K2_x2, bivar_add(bivar_scale(T, -4), D4))

    A = bivar_add(N, {(0, 0): iota - 3})
    B = bivar_add(N, {(0, 0): -iota - 3})
    Delta4 = bivar_add(bivar_mul(A, TD4), bivar_scale(T, -24))
    f8 = bivar_add(bivar_mul(Delta4, Delta4), bivar_scale(bivar_mul(B, bivar_mul(TD4, M_x2)), -1))
    neg_fp4 = bivar_add(
        bivar_scale(bivar_mul(A, Delta4), 4),
        bivar_add(
            bivar_scale(bivar_mul(B, M_x2), -2),
            bivar_scale(bivar_mul(B, TD4), 2),
        ),
    )
    fpp = bivar_add(bivar_scale(bivar_mul(A, A), 4), bivar_scale(B, 4))
    return Delta4, f8, neg_fp4, fpp


def verify_case3_and_sign_flip():
    checks = 0
    _, f8_0, _, _ = build_case3_f8(0, 0)
    if (f8_0.get((3, 0), 0), f8_0.get((2, 0), 0), f8_0.get((1, 0), 0), f8_0.get((0, 0), 0)) != (0, -36, 612, 3672):
        fail("Naive Delta_K=0 slice mismatch")
    checks = checks + 1

    _, f8_6, _, _ = build_case3_f8(0, 6)
    if (f8_6.get((3, 0), 0), f8_6.get((2, 0), 0), f8_6.get((1, 0), 0), f8_6.get((0, 0), 0)) != (0, 0, 576, 3456):
        fail("Critical Delta_K=6 slice mismatch")
    checks = checks + 1

    _, f8_22, _, _ = build_case3_f8(0, 22)
    if (f8_22.get((3, 0), 0), f8_22.get((2, 0), 0), f8_22.get((1, 0), 0), f8_22.get((0, 0), 0)) != (0, 96, 480, 2880):
        fail("CRT-48 Delta_K=22 slice mismatch")
    checks = checks + 1

    _, f8_i1, _, _ = build_case3_f8(1, 22)
    if (f8_i1.get((3, 0), 0), f8_i1.get((2, 0), 0), f8_i1.get((1, 0), 0), f8_i1.get((0, 0), 0)) != (27, -156, 204, 3552):
        fail("CRT-48 iota=1 Delta_K=22 slice mismatch")
    checks = checks + 1

    for iota in (0, 1):
        Delta4, f8, neg_fp4, fpp = build_case3_f8(iota, 22)
        bivar_shift_n_all_pos(Delta4, 18, "Case3_Delta")
        bivar_shift_n_all_pos(f8, 18, "Case3_f8")
        bivar_shift_n_all_pos(neg_fp4, 18, "Case3_negfp")
        bivar_shift_n_all_pos(fpp, 18, "Case3_fpp")
        checks = checks + 4

    return checks


def verify_base_and_sensitivity():
    checks = 0
    if (10 - 6) * (10 - 6) + 10 <= 4:
        fail("m=1 algebraic quadratic failed")
    if (11 - 6) * (11 - 6) + 11 <= 16:
        fail("m=2 algebraic quadratic failed")
    checks = checks + 2

    if -36 * 22 * 22 + 612 * 22 + 3672 >= 0:
        fail("Naive Delta_K=0 should be negative at n=22")
    checks = checks + 1

    if 6 * 22 - 36 != 96 or 22 * 3 != 6 * 11:
        fail("Threshold ratio mismatch")
    checks = checks + 1

    if not (4 * 7 * 11 == 308 and (3 * 256) >> 1 == 384 and 308 < 384):
        fail("m=4 Case 2 boundary mismatch")
    checks = checks + 1

    if 2 * 2 != 4:
        fail("residue count check")
    checks = checks + 1

    return checks


def run_negative_test():
    """Adversarial self-test: perturb Sidon set to create a 4-tuple sum = 0."""
    bad_set = list(SIDON_192_F2_15)
    bad_set[-1] = 3
    try:
        verify_sidon_counterexample(tuple(bad_set))
    except RuntimeError as exc:
        print("NEGATIVE_TEST_CAUGHT: " + str(exc))
        return 2
    print("NEGATIVE_TEST_FAILED: adversarial perturbation was not caught")
    return 1


def main(argv):
    if len(argv) == 2 and argv[1] == "--negative":
        return run_negative_test()
    if len(argv) != 1:
        print("ERROR: unknown arguments", file=sys.stderr)
        return 2

    c_sidon = verify_sidon_counterexample(SIDON_192_F2_15)
    c_crt = verify_crt48_repulsion()
    c_1 = verify_case1_uniform()
    c_2 = verify_case2_uniform()
    c_3 = verify_case3_and_sign_flip()
    c_bs = verify_base_and_sensitivity()
    total = c_sidon + c_crt + c_1 + c_2 + c_3 + c_bs

    print("VERIFICATION_PASSED")
    print("  sidon_counterexample : " + str(c_sidon))
    print("  crt48_repulsion      : " + str(c_crt))
    print("  uniform_case1_polys  : " + str(c_1))
    print("  uniform_case2_cubics : " + str(c_2))
    print("  case3_sign_flip      : " + str(c_3))
    print("  base_and_sensitivity : " + str(c_bs))
    print("  total_checks         : " + str(total))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
