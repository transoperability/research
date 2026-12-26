"""
Standalone pure-integer verifier for:
  "The Exact (1/sqrt(3)) * 2^m + 19 Even-Redundancy Theorem:
   Closing the Multiplicative Gap via Depth-Offset P_max <= 3 Collapse and
   Second-Order Floor-Remainder Cancellation for All m >= 1"

Verifies:
  1. Exact second-order cancellation identity along n = 2^m/sqrt(3) + c,
     D = (n - rho)/4 + d: (6c + 8d - 2*rho - 43) + 2*(6c - 4d + rho - 129)
     = 18c - 301 (c*_fixed = 301/18), uniform-rho critical point (c*_unif, d*_unif) = (307/18, -20/3), and exact
     rational bounds 3*4^2 = 48 < 49 = 7^2 (1/sqrt(3) > 4/7) and
     3*(55 - 18)^2 = 4107 > 4096 = 64^2 (m = 6 threshold n_0 = 55);
  2. Uniform Case 1 shifted-polynomial certificates at c = 18, d = -7,
     m >= 6 (n >= 55): all 16 univariate polynomials in x = n - 55 >= 0
     across eps in {0, 1}, rho in {0, 3}, w^0..w^3 have strictly positive
     integer coefficients;
  3. Uniform Case 2 cubic-dominance certificates at m >= 6 (M >= 64):
     all 3 shifted cubics in y = M - 64 >= 0 for s in {1, 2, 3} using
     n > (4/7)*M + 18 and D + 1 >= (n - 27)/4 have strictly positive
     integer coefficients;
  4. Uniform Trimmed Case 3 certificates at m >= 6 (n >= 55) with
     P_max <= 3 (from delta <= n/4 - 7 < t/4): all 5 univariate polynomials
     in x = n - 55 >= 0 for -4*f'(n/4 - 7) and 8*f(n/4 - 7) have strictly
     positive integer coefficients;
  5. Finite base closure for m in {1, 2, 3, 4} via (n - 6)^2 + n > 4^m and
     for m = 5 (r = 10, M = 32, n >= 37, D >= 2) via direct Case 2 check
     (3*26*22 = 1716 > 1536) plus uniform Case 1 and Case 3 at n = 37;
  6. Direct hand-check and frontier comparison across m = 6..20
     (r = 12..40), verifying floor(2^m/sqrt(3)) + 19 via exact integer
     square roots and confirming strict improvement over ceil((5/6)*K)
     for every m >= 11;
  7. Boundary sensitivity check confirming c = 17, d = -7, rho = 3 fails
     the Case 1 second-order condition (-3 < 0) and c = 16 fails 18c - 301.

Zero float, zero division, zero assert, zero file I/O, zero subprocess calls.
"""

import sys


def fail(msg):
    sys.stdout.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(1)


def int_divmod(a, b):
    if b <= 0:
        fail("non-positive divisor")
    if a < 0:
        fail("negative dividend")
    q = 0
    r = a
    shift = 0
    while (b << (shift + 1)) <= r:
        shift += 1
    while shift >= 0:
        bs = b << shift
        if r >= bs:
            r -= bs
            q |= 1 << shift
        shift -= 1
    return q, r


def int_isqrt(n):
    if n < 0:
        fail("negative isqrt")
    if n == 0:
        return 0
    x = 1 << ((n.bit_length() + 1) >> 1)
    while True:
        q, _ = int_divmod(n, x)
        y = (x + q) >> 1
        if y >= x:
            return x
        x = y


def poly_add(p, q):
    n = len(p) if len(p) >= len(q) else len(q)
    out = []
    for i in range(n):
        a = p[i] if i < len(p) else 0
        b = q[i] if i < len(q) else 0
        out.append(a + b)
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
            out[i + j] += a * b
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_shift(p, x0):
    res = [0]
    base = [x0, 1]
    cur = [1]
    for c in p:
        res = poly_add(res, poly_scale(cur, c))
        cur = poly_mul(cur, base)
    return res


def poly_all_pos(p, label):
    if not p:
        fail("empty polynomial: " + label)
    for idx, c in enumerate(p):
        if c <= 0:
            fail(label + " non-positive coeff at deg " + str(idx) + ": " + str(c))


def bivar_add(A, B):
    res = {}
    for k, v in A.items():
        res[k] = v
    for k, v in B.items():
        nv = res.get(k, 0) + v
        if nv == 0:
            if k in res:
                del res[k]
        else:
            res[k] = nv
    return res


def bivar_scale(A, c):
    if c == 0:
        return {}
    return {k: v * c for k, v in A.items()}


def bivar_mul(A, B):
    res = {}
    for (i1, j1), v1 in A.items():
        for (i2, j2), v2 in B.items():
            key = (i1 + i2, j1 + j2)
            res[key] = res.get(key, 0) + v1 * v2
    return {k: v for k, v in res.items() if v != 0}


def floor_pow2_over_sqrt3(m):
    """Exact integer floor(2^m / sqrt(3)) = isqrt(floor(4^m / 3))."""
    q, _ = int_divmod(1 << (2 * m), 3)
    val = int_isqrt(q)
    if 3 * val * val > (1 << (2 * m)):
        fail("isqrt upper bound violated at m=" + str(m))
    if 3 * (val + 1) * (val + 1) <= (1 << (2 * m)):
        fail("isqrt lower bound violated at m=" + str(m))
    return val


def verify_second_order_cancellation_and_bounds():
    # Exact rational bound 1/sqrt(3) > 4/7 <=> 3*16 = 48 < 49 = 7^2
    if not (3 * 4 * 4 < 7 * 7):
        fail("rational bound 1/sqrt(3) > 4/7 failed")
    # Exact m = 6 threshold: floor(64/sqrt(3)) = 36 (3*36^2 = 3888 < 4096 < 4107 = 3*37^2)
    f6 = floor_pow2_over_sqrt3(6)
    if f6 != 36:
        fail("m=6 floor(64/sqrt(3)) mismatch: " + str(f6))
    if f6 + 19 != 55:
        fail("m=6 threshold mismatch")
    # Cancellation identity: (6c + 8d - 2*rho - 43) + 2*(6c - 4d + rho - 129) = 18c - 301
    for c_test in (16, 17, 18, 19, 20):
        for d_test in (-8, -7, -6):
            for rho_test in (0, 1, 2, 3):
                c1_num = 6 * c_test + 8 * d_test - 2 * rho_test - 43
                c3_num = 6 * c_test - 4 * d_test + rho_test - 129
                if c1_num + 2 * c3_num != 18 * c_test - 301:
                    fail("cancellation identity mismatch")
    # At (c, d) = (18, -7), both numerators are strictly positive for all rho in {0,1,2,3}
    for rho_test in (0, 1, 2, 3):
        c1_num = 6 * 18 + 8 * (-7) - 2 * rho_test - 43
        c3_num = 6 * 18 - 4 * (-7) + rho_test - 129
        if c1_num <= 0 or c3_num <= 0:
            fail("positivity failed at (18, -7) for rho=" + str(rho_test))
    # Sensitivity check: c = 17, d = -7, rho = 3 gives c1_num = -3 < 0; c = 16 gives 18*16 - 301 = -13 < 0
    if 6 * 17 + 8 * (-7) - 2 * 3 - 43 != -3:
        fail("sensitivity check c=17, d=-7, rho=3 mismatch")
    if 18 * 16 - 301 != -13:
        fail("sensitivity check c=16 mismatch")
    # Uniform-rho critical point: (49 - 6c)/8 < (6c - 129)/4 <=> 18c > 307 (c*_unif = 307/18, d*_unif = -20/3)
    if 18 * 17 - 307 != -1 or 18 * 18 - 307 != 17:
        fail("uniform-rho threshold 307/18 mismatch")
    if 6 * 307 + 8 * (-120) - 49 * 18 != 0 or 6 * 307 - 4 * (-120) - 129 * 18 != 0:
        fail("uniform-rho critical point (307/18, -20/3) mismatch")
    return 8


def build_case1_poly(eps, rho):
    """
    Exact integer polynomial 8 * e_eps((3/2)*(n - 18)^2, n, n + w, (n - rho)/4 - 7)
    in bivariate basis (deg_n, deg_w).
    """
    N = {(1, 0): 1}
    W = {(0, 1): 1}
    T = bivar_add(N, W)
    N2 = bivar_mul(N, N)
    T2 = bivar_mul(T, T)
    T3 = bivar_mul(T2, T)
    # 4*D = n - rho - 28
    D4 = bivar_add(N, {(0, 0): -rho - 28})
    # 2*K2_ub = 3*(n - 18)^2
    Nm18 = bivar_add(N, {(0, 0): -18})
    K2_x2 = bivar_scale(bivar_mul(Nm18, Nm18), 3)

    # Term 1: 8 * K2_ub * n * (-t^2 + 2*D*t + eps*(3*t - 2 - 2*D))
    #       = (2*K2_ub) * n * (4*(-t^2 + 2*D*t + eps*(3*t - 2 - 2*D)))
    #       = (2*K2_ub) * n * (-4*t^2 + 2*(4D)*t + eps*(12*t - 8 - 2*(4D)))
    inner1 = bivar_add(bivar_scale(T2, -4), bivar_scale(bivar_mul(D4, T), 2))
    if eps:
        inner1 = bivar_add(inner1, bivar_add(bivar_scale(T, 12), {(0, 0): -8}))
        inner1 = bivar_add(inner1, bivar_scale(D4, -2))
    term1 = bivar_mul(bivar_mul(K2_x2, N), inner1)

    # Term 2: 2 * (4D) * (-n^2*t^2 - 2*n^2*t + 48*n^2 + 11*n*t^2 - 74*n*t
    #         + eps*(2*n^2*t + n^2 - 10*n*t + n))
    NT = bivar_mul(N, T)
    NT2 = bivar_mul(N, T2)
    N2T = bivar_mul(N2, T)
    N2T2 = bivar_mul(N2, T2)
    inner2 = bivar_add(bivar_scale(N2T2, -1), bivar_scale(N2T, -2))
    inner2 = bivar_add(inner2, bivar_scale(N2, 48))
    inner2 = bivar_add(inner2, bivar_scale(NT2, 11))
    inner2 = bivar_add(inner2, bivar_scale(NT, -74))
    if eps:
        inner2 = bivar_add(inner2, bivar_scale(N2T, 2))
        inner2 = bivar_add(inner2, N2)
        inner2 = bivar_add(inner2, bivar_scale(NT, -10))
        inner2 = bivar_add(inner2, N)
    term2 = bivar_mul(bivar_scale(D4, 2), inner2)

    # Term 3: 8 * ((n^2 - 14n + 36)t^3 + (n^2 + 79n - 216)t^2 + (-50n^2 + 70n)t + 48n^2
    #         + eps*((-2n^2 + 16n - 36)t^2 + (n^2 - 8n)t + (n^2 + n)))
    c_t3 = bivar_add(N2, bivar_add(bivar_scale(N, -14), {(0, 0): 36}))
    c_t2 = bivar_add(N2, bivar_add(bivar_scale(N, 79), {(0, 0): -216}))
    c_t1 = bivar_add(bivar_scale(N2, -50), bivar_scale(N, 70))
    c_t0 = bivar_scale(N2, 48)
    inner3 = bivar_add(bivar_mul(c_t3, T3), bivar_mul(c_t2, T2))
    inner3 = bivar_add(inner3, bivar_add(bivar_mul(c_t1, T), c_t0))
    if eps:
        e_t2 = bivar_add(bivar_scale(N2, -2), bivar_add(bivar_scale(N, 16), {(0, 0): -36}))
        e_t1 = bivar_add(N2, bivar_scale(N, -8))
        e_t0 = bivar_add(N2, N)
        inner3 = bivar_add(inner3, bivar_mul(e_t2, T2))
        inner3 = bivar_add(inner3, bivar_add(bivar_mul(e_t1, T), e_t0))
    term3 = bivar_scale(inner3, 8)

    return bivar_add(term1, bivar_add(term2, term3))


def verify_uniform_case1(x0, check_expected_at_55):
    checked = 0
    expected_w0_deg4 = {(0, 0): 18, (0, 3): 6, (1, 0): 36, (1, 3): 24}
    expected_w0_const_55 = {
        (0, 0): 678900750,
        (0, 3): 650750100,
        (1, 0): 705658140,
        (1, 3): 677029320,
    }
    for eps in (0, 1):
        for rho in (0, 3):
            P = build_case1_poly(eps, rho)
            # Confirm exact cancellation of n^5 term at w^0
            if P.get((5, 0), 0) != 0:
                fail("Case1 n^5 term did not cancel for " + str((eps, rho)))
            for deg_w in range(4):
                max_dn = max((dn for (dn, dw) in P if dw == deg_w), default=0)
                poly_n = [P.get((dn, deg_w), 0) for dn in range(max_dn + 1)]
                shifted = poly_shift(poly_n, x0)
                poly_all_pos(shifted, "Case1(eps=" + str(eps) + ",rho=" + str(rho) + ",w^" + str(deg_w) + ",x0=" + str(x0) + ")")
                if deg_w == 0:
                    if shifted[-1] != expected_w0_deg4[(eps, rho)]:
                        fail("Case1 leading n^4 mismatch at " + str((eps, rho)) + ": " + str(shifted[-1]))
                    if check_expected_at_55 and shifted[0] != expected_w0_const_55[(eps, rho)]:
                        fail("Case1 w^0 const mismatch at x0=55 for " + str((eps, rho)) + ": " + str(shifted[0]))
                checked += 1
    return checked


def verify_uniform_case2():
    """
    Verify Branch 2c cubics at m >= 6 (M = 64 + y, y >= 0) for s in {1, 2, 3}:
      n > (4/7)*M + 18, D + 1 >= (n - 27)/4 = (4*M - 63)/28,
      2744 * ((D + 1)*(n - 5 - 2s)*(n - M/2 - 5 + 2s) - s*M^2/2)
      = (4*M - 63)*(4*M + 91 - 14*s)*(M + 182 + 28*s) - 1372*s*M^2 > 0.
    """
    expected_consts_64 = {
        1: 11989994,
        2: 7353810,
        3: 2566314,
    }
    checked = 0
    for s in (1, 2, 3):
        p1 = [-63, 4]
        p2 = [91 - 14 * s, 4]
        p3 = [182 + 28 * s, 1]
        prod = poly_mul(poly_mul(p1, p2), p3)
        sub = [0, 0, -1372 * s]
        cubic = poly_add(prod, sub)
        shifted = poly_shift(cubic, 64)
        poly_all_pos(shifted, "Case2_Branch2c(s=" + str(s) + ")")
        if shifted[-1] != 16:
            fail("Case2 leading coeff mismatch at s=" + str(s))
        if shifted[0] != expected_consts_64[s]:
            fail("Case2 const mismatch at s=" + str(s) + ": " + str(shifted[0]))
        checked += 1
    return checked


def verify_uniform_case3(x0, check_expected_at_55):
    """
    Verify Half-Stratum Trimmed Case 3 with P_max <= 3 (n - 11) and
    K^2 <= (3/2)*(n - 18)^2 at delta_max = n/4 - 7:
      f(delta) = 2*((n - 11)*(t - delta) - 6*t)^2
                 - (n + 6)*(t - delta)*((3/2)*(n - 18)^2 - 2*t + 2*delta).
    Check -4*f'(n/4 - 7) > 0 and 8*f(n/4 - 7) > 0 in (x = n - x0, w = t - n).
    """
    N = {(1, 0): 1}
    W = {(0, 1): 1}
    T = bivar_add(N, W)
    Nm11 = bivar_add(N, {(0, 0): -11})
    Np6 = bivar_add(N, {(0, 0): 6})
    Nm18 = bivar_add(N, {(0, 0): -18})
    # 4*(t - delta_max) = 4*(n + w - n/4 + 7) = 3*n + 4*w + 28
    TD4 = bivar_add(bivar_scale(N, 3), bivar_add(bivar_scale(W, 4), {(0, 0): 28}))
    # 4*A(delta_max) = 4*((n - 11)*(t - delta_max) - 6*t) = (n - 11)*TD4 - 24*T
    A4 = bivar_add(bivar_mul(Nm11, TD4), bivar_scale(T, -24))
    # 2*Q(delta_max) = 2*((3/2)*(n - 18)^2 - 2*t + 2*(n/4 - 7))
    #                = 3*(n - 18)^2 - 4*T + n - 28
    Q2 = bivar_add(bivar_scale(bivar_mul(Nm18, Nm18), 3), bivar_scale(T, -4))
    Q2 = bivar_add(Q2, bivar_add(N, {(0, 0): -28}))

    # 8*f(delta_max) = 8*(2*A^2 - (n+6)*(t-d)*Q) = (4*A)^2 - (n+6)*(4*(t-d))*(2*Q)
    F8 = bivar_add(bivar_mul(A4, A4), bivar_scale(bivar_mul(bivar_mul(Np6, TD4), Q2), -1))

    # f'(delta) = -4*(n - 11)*A + (n + 6)*Q - 2*(n + 6)*(t - delta)
    # -4*f'(delta_max) = 4*(n - 11)*(4*A) - 2*(n + 6)*(2*Q) + 2*(n + 6)*(4*(t - d))
    NFp4 = bivar_scale(bivar_mul(Nm11, A4), 4)
    NFp4 = bivar_add(NFp4, bivar_scale(bivar_mul(Np6, Q2), -2))
    NFp4 = bivar_add(NFp4, bivar_scale(bivar_mul(Np6, TD4), 2))

    # Confirm exact cancellation of n^4 term at w^0 in F8
    if F8.get((4, 0), 0) != 0:
        fail("Case3 n^4 term did not cancel")

    checked = 0
    for name, P, exp_w0_55 in [
        ("Case3_-4f'", NFp4, 808310),
        ("Case3_8f", F8, 5358062),
    ]:
        max_dw = max(dw for (_, dw) in P)
        for deg_w in range(max_dw + 1):
            max_dn = max((dn for (dn, dw) in P if dw == deg_w), default=0)
            poly_n = [P.get((dn, deg_w), 0) for dn in range(max_dn + 1)]
            shifted = poly_shift(poly_n, x0)
            poly_all_pos(shifted, name + "(w^" + str(deg_w) + ",x0=" + str(x0) + ")")
            if check_expected_at_55 and deg_w == 0 and shifted[0] != exp_w0_55:
                fail(name + " w^0 const mismatch at x0=55: " + str(shifted[0]))
            checked += 1
    return checked


def verify_finite_base_m1_to_m5():
    # m = 1, 2, 3, 4: elementary second-moment bound (n - 6)^2 + n > 4^m
    for m in (1, 2, 3, 4):
        n0 = floor_pow2_over_sqrt3(m) + 19
        lhs = (n0 - 6) * (n0 - 6) + n0
        rhs = 1 << (2 * m)
        if lhs <= rhs:
            fail("second-moment bound failed at m=" + str(m))
    # m = 5 (r = 10, M = 32, n0 = floor(32/sqrt(3)) + 19 = 18 + 19 = 37, D >= 2)
    n5 = floor_pow2_over_sqrt3(5) + 19
    if n5 != 37:
        fail("m=5 threshold mismatch: " + str(n5))
    # Uniform Case 1 and Case 3 already hold at x0 = 37!
    c1_m5 = verify_uniform_case1(37, False)
    c3_m5 = verify_uniform_case3(37, False)
    # Direct Case 2 Branch 2c check at M = 32, n >= 37, D + 1 >= 3:
    # (D + 1)*(n - 5 - 2s)*(n - 16 - 5 + 2s) >= 3*(32 - 2s)*(16 + 2s) > 512*s
    for s in (1, 2, 3):
        lhs = 3 * (32 - 2 * s) * (16 + 2 * s)
        rhs = 512 * s
        if lhs <= rhs:
            fail("m=5 Case2 Branch 2c failed at s=" + str(s))
    return 4 + c1_m5 + c3_m5 + 3


def verify_frontier_comparison_m6_to_m20():
    # Compare exact floor(2^m/sqrt(3)) + 19 vs prior uniform ceil((5/6)*2^(m-1/2))
    # For m >= 11, verify strict improvement: new_bound < prior_uniform
    expected_samples = {
        6: 55,
        7: 92,
        8: 166,
        9: 314,
        10: 610,
        11: 1201,
        12: 2383,
        15: 18937,
        20: 605414,
    }
    checked = 0
    for m in range(6, 21):
        new_b = floor_pow2_over_sqrt3(m) + 19
        if m in expected_samples and new_b != expected_samples[m]:
            fail("frontier sample mismatch at m=" + str(m) + ": " + str(new_b))
        # Exact ceil((5/6)*2^(m - 1/2)): smallest n with 36*n^2 >= 25 * 2^(2m - 1)
        rhs = 25 * (1 << (2 * m - 1))
        q, rem = int_divmod(rhs, 36)
        n_est = int_isqrt(q)
        while 36 * n_est * n_est < rhs:
            n_est += 1
        if m >= 11 and not (new_b < n_est):
            fail("new bound not strictly tighter than 5/6 uniform at m=" + str(m))
        checked += 1
    return checked


def main():
    c_cancel = verify_second_order_cancellation_and_bounds()
    c_c1 = verify_uniform_case1(55, True)
    c_c2 = verify_uniform_case2()
    c_c3 = verify_uniform_case3(55, True)
    c_base = verify_finite_base_m1_to_m5()
    c_front = verify_frontier_comparison_m6_to_m20()

    sys.stdout.write("SECOND_ORDER_CANCELLATION_CHECKS: " + str(c_cancel) + "\n")
    sys.stdout.write("UNIFORM_CASE1_SHIFTED_POLYS_M6: " + str(c_c1) + "\n")
    sys.stdout.write("UNIFORM_CASE2_SHIFTED_CUBICS_M6: " + str(c_c2) + "\n")
    sys.stdout.write("UNIFORM_CASE3_TRIMMED_POLYS_M6: " + str(c_c3) + "\n")
    sys.stdout.write("FINITE_BASE_M1_TO_M5_CHECKS: " + str(c_base) + "\n")
    sys.stdout.write("FRONTIER_COMPARISON_M6_TO_M20: " + str(c_front) + "\n")
    sys.stdout.write("ALL_CHECKS_PASSED: TRUE\n")


if __name__ == "__main__":
    main()
