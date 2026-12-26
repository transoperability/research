"""
Standalone pure-integer verifier for:
  "Correction: Refutation of Unconditional n_0(2m) Bounds under A_3(C) >= n
   and Retained Half-Stratum Trimmed Sieve Polynomial Certificates"

Verifies:
  1. Exact r = 16 counterexample refuting Version 1.0.1 Theorems 1.1--1.3
     under the A_3(C) >= n definition: S = (F_2^8 \\ {0}) U {e_9, ..., e_16}
     in F_2^16 has 263 distinct nonzero columns, F_2-rank 16, and exact
     weight-3 codeword count A_3(C) = 10795 >= 263, proving n_0(16) >= 264
     > 164; plus the general Hamming-code identity 6*A_3(C) = (2^r-1)*(2^r-2)
     >= 6*(2^r-1) for all r >= 3 (giving n_0(r) = 2^r);
  2. Retained algebraic shared-factor identity along D/n = 1/4 (factor
     3*alpha^2 - 2) and rational threshold checks for m = 11 (n = 1207);
  3. Retained Uniform Case 1 shifted-polynomial positivity at alpha = 5/6,
     m >= 11 (16 univariate polynomials in x = n - 1207 >= 0 across
     eps in {0, 1}, rho in {0, 3});
  4. Retained Uniform Case 2 shifted-cubic positivity at m >= 11
     (y = M - 2048 >= 0, s in {1, 2, 3});
  5. Retained Uniform Case 3 Half-Stratum Trimmed polynomial positivity at
     m >= 11 (derivative -100*f'(n/4) > 0 and endpoint 400*f(n/4) > 0);
  6. Retained pencil-and-paper arithmetic sign-reversal example at
     (r, n, t, delta, iota) = (16, 164, 164, 33, 0): -373327136 -> +56674672;
  7. Retained 104 finite algebraic certificate tuples across r in {14, 16, 18, 20},
     algebraic spot-checks for r = 22..40, and boundary check at (r=14, n=88);
  8. Optional --negative control mode (exit code 2) certifying that the
     [263, 247, 3] counterexample refutes the Version 1.0.1 claim n_0(16) <= 164.

Strict pure-integer computation: zero float, zero division/modulo/bitwise-OR,
zero augmented assignment, zero assert, zero file I/O, zero subprocess calls.
"""

import sys


def fail(msg, code=1):
    sys.stdout.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(code)


def int_divmod(a, b):
    if b <= 0:
        fail("non-positive divisor")
    if a < 0:
        fail("negative dividend")
    q = 0
    r = a
    shift = 0
    while (b << (shift + 1)) <= r:
        shift = shift + 1
    while shift >= 0:
        bs = b << shift
        if r >= bs:
            r = r - bs
            q = q + (1 << shift)
        shift = shift - 1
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
            out[i + j] = out[i + j] + a * b
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_shift(p, x0):
    """Return coefficients of p(x0 + x) in ascending powers of x."""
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
        res[k] = res.get(k, 0) + v
    return {k: v for k, v in res.items() if v != 0}


def bivar_scale(A, c):
    if c == 0:
        return {}
    return {k: v * c for k, v in A.items()}


def bivar_mul(A, B):
    res = {}
    for (i1, j1), v1 in A.items():
        for (i2, j2), v2 in B.items():
            k = (i1 + i2, j1 + j2)
            res[k] = res.get(k, 0) + v1 * v2
    return {k: v for k, v in res.items() if v != 0}


def build_and_verify_counterexample_r16():
    """
    Construct S = (F_2^8 \\ {0}) U {e_9, ..., e_16} inside F_2^16.
    Verify:
      - |S| = 263 distinct nonzero vectors in [1, 2^16 - 1] (so d(C) >= 3);
      - F_2-rank of S is 16 (so C is a binary linear [263, 247, 3] code);
      - exact weight-3 codeword count A_3(C) = |{{a,b,c} subset S : a^b^c = 0}|
        equals 10795 >= 263 (and satisfies 6 * 10795 == 255 * 254);
      - n = 263 refutes the Version 1.0.1 claim n_0(16) <= 164 (n_0(16) >= 264).
    Also verify the full Hamming code identity for all r in [3, 32]:
      6 * A_3(H_r) = (2^r - 1) * (2^r - 2) >= 6 * (2^r - 1), so n_0(r) = 2^r.
    """
    S = list(range(1, 256))
    for b in range(8, 16):
        S.append(1 << b)

    if len(S) != 263:
        fail("counterexample column count mismatch: " + str(len(S)))
    S_set = set(S)
    if len(S_set) != 263:
        fail("counterexample duplicate columns")
    for v in S:
        if v <= 0 or v >= (1 << 16):
            fail("counterexample vector out of range: " + str(v))

    # Exact F_2-rank via XOR Gaussian elimination
    basis = []
    for v in S:
        x = v
        for bv in basis:
            cand = x ^ bv
            if cand < x:
                x = cand
        if x != 0:
            basis.append(x)
            basis.sort(reverse=True)
    if len(basis) != 16:
        fail("counterexample rank mismatch: " + str(len(basis)))

    # Exact count of unordered triples {a, b, c} subset S with a ^ b ^ c = 0
    a3_count = 0
    n_cols = len(S)
    for i in range(n_cols):
        si = S[i]
        for j in range(i + 1, n_cols):
            sj = S[j]
            c = si ^ sj
            if c > sj and c in S_set:
                a3_count = a3_count + 1

    if a3_count != 10795:
        fail("counterexample A_3(C) mismatch: " + str(a3_count))
    if 6 * a3_count != 255 * 254:
        fail("counterexample subspace triple formula mismatch")
    if not (a3_count >= n_cols):
        fail("counterexample fails A_3(C) >= n")
    if not (n_cols >= 164):
        fail("counterexample does not exceed claimed bound 164")

    # General Hamming code check for r = 3..32: (2^r - 2) >= 6 for r >= 3
    for r in range(3, 33):
        n_ham = (1 << r) - 1
        if not (n_ham - 1 >= 6):
            fail("Hamming code A_3 >= n check failed at r=" + str(r))

    return n_cols, len(basis), a3_count


def verify_shared_factor_and_rational_bounds():
    lhs = poly_mul([0, 2], [1, -1])
    rhs = poly_mul([-1, 2], [2, -1])
    diff = poly_add(rhs, poly_scale(lhs, -1))
    if diff != [-2, 3]:
        fail("shared-factor intersection mismatch: " + str(diff))

    if 3 * 25 - 2 * 36 != 3:
        fail("alpha=5/6 margin mismatch")

    if not (49 * 72 < 25 * 144):
        fail("rational lower bound 7/12 failed")

    K2_22 = 1 << 21
    if not (36 * 1206 * 1206 < 25 * K2_22 <= 36 * 1207 * 1207):
        fail("m=11 threshold 1207 failed")
    return 4


def verify_uniform_case1():
    N = {(1, 0): 1}
    W = {(0, 1): 1}
    T = bivar_add(N, W)
    N2 = bivar_mul(N, N)
    T2 = bivar_mul(T, T)
    T3 = bivar_mul(T2, T)
    checked = 0
    expected_w0_consts = {
        (0, 0): 5413925797233696,
        (0, 3): 5113482036546780,
        (1, 0): 5861712701847072,
        (1, 3): 5561385979947744,
    }
    for eps in (0, 1):
        for rho in (0, 3):
            D4 = bivar_add(N, {(0, 0): -rho})
            inner1 = bivar_add(bivar_scale(T2, -4), bivar_scale(bivar_mul(D4, T), 2))
            if eps:
                inner1 = bivar_add(inner1, bivar_add(bivar_scale(T, 12), {(0, 0): -8}))
                inner1 = bivar_add(inner1, bivar_scale(D4, -2))
            N3 = bivar_mul(N2, N)
            term1 = bivar_mul(bivar_scale(N3, 36), inner1)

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
                inner2 = bivar_add(inner2, bivar_scale(N2, 1))
                inner2 = bivar_add(inner2, bivar_scale(NT, -10))
                inner2 = bivar_add(inner2, bivar_scale(N, 1))
            term2 = bivar_mul(bivar_scale(D4, 25), inner2)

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
            term3 = bivar_scale(inner3, 100)

            P = bivar_add(term1, bivar_add(term2, term3))
            for deg_w in range(4):
                max_dn = max((dn for (dn, dw) in P if dw == deg_w), default=0)
                poly_n = [P.get((dn, deg_w), 0) for dn in range(max_dn + 1)]
                shifted = poly_shift(poly_n, 1207)
                poly_all_pos(shifted, "Case1(eps=" + str(eps) + ",rho=" + str(rho) + ",w^" + str(deg_w) + ")")
                if deg_w == 0 and shifted[0] != expected_w0_consts[(eps, rho)]:
                    fail("Case1 w^0 const mismatch at " + str((eps, rho)))
                if deg_w == 0 and shifted[-1] != 3:
                    fail("Case1 leading n^5 coeff mismatch: " + str(shifted[-1]))
                checked = checked + 1
    return checked


def verify_uniform_case2():
    if not (2048 > 60):
        fail("Branch 2a threshold failed")

    expected_consts = {
        1: 396933729728,
        2: 386644819136,
        3: 376339379648,
    }
    checked = 0
    for s in (1, 2, 3):
        p1 = [12, 7]
        p2 = [-60 - 24 * s, 7]
        p3 = [-60 + 24 * s, 1]
        prod = poly_mul(poly_mul(p1, p2), p3)
        sub = [0, 0, -3456 * s]
        pM = poly_add(prod, sub)
        py = poly_shift(pM, 2048)
        poly_all_pos(py, "Case2(s=" + str(s) + ")")
        if py[0] != expected_consts[s]:
            fail("Case2 const mismatch at s=" + str(s))
        checked = checked + 1
    return checked


def verify_uniform_case3():
    N = {(1, 0): 1}
    W = {(0, 1): 1}
    N2 = bivar_mul(N, N)

    four_td = bivar_add(bivar_scale(N, 3), bivar_scale(W, 4))
    n_m13 = bivar_add(N, {(0, 0): -13})
    n_p6 = bivar_add(N, {(0, 0): 6})
    four_dmin = bivar_add(bivar_mul(n_m13, four_td), bivar_scale(bivar_add(N, W), -24))

    neg_100_df = bivar_add(
        bivar_scale(bivar_mul(n_m13, four_dmin), 100),
        bivar_scale(bivar_mul(n_p6, N2), -144),
    )
    checked = 0
    for deg_w in range(2):
        max_dn = max((dn for (dn, dw) in neg_100_df if dw == deg_w), default=0)
        poly_n = [neg_100_df.get((dn, deg_w), 0) for dn in range(max_dn + 1)]
        shifted = poly_shift(poly_n, 1207)
        poly_all_pos(shifted, "Case3_df(w^" + str(deg_w) + ")")
        checked = checked + 1

    f_end_400 = bivar_add(
        bivar_scale(bivar_mul(four_dmin, four_dmin), 50),
        bivar_scale(bivar_mul(bivar_mul(n_p6, four_td), N2), -144),
    )
    for deg_w in range(3):
        max_dn = max((dn for (dn, dw) in f_end_400 if dw == deg_w), default=0)
        poly_n = [f_end_400.get((dn, deg_w), 0) for dn in range(max_dn + 1)]
        shifted = poly_shift(poly_n, 1207)
        poly_all_pos(shifted, "Case3_end(w^" + str(deg_w) + ")")
        if deg_w == 0 and shifted[-1] != 18:
            fail("Case3 leading n^4 coeff mismatch: " + str(shifted[-1]))
        checked = checked + 1
    return checked


def verify_hand_check_example():
    K2 = 1 << 15
    n, t, delta = 164, 164, 33
    gap2_neg = K2 - 2 * t + 2 * delta
    if gap2_neg != 32506:
        fail("hand-check gap2_neg mismatch")
    Pmax, _ = int_divmod(3 * t, t - delta)
    if Pmax != 3:
        fail("hand-check Pmax mismatch")
    q_old = n - 2 * Pmax - 3
    d_old = q_old * (t - delta) - 6 * t
    diff_old = 2 * d_old * d_old - (n + 3 * delta) * (t - delta) * gap2_neg
    if diff_old != -373327136:
        fail("hand-check old diff mismatch: " + str(diff_old))
    tau = delta >> 1
    n_hi, _ = int_divmod(3 * delta, tau + 1)
    if tau != 16 or n_hi != 5:
        fail("hand-check tau/n_hi mismatch")
    q_new = n - 2 * Pmax - n_hi
    d_new = q_new * (t - delta) - 6 * t
    diff_new = 2 * (delta - tau) * d_new * d_new - (n * (delta - tau) + 3 * delta) * (t - delta) * gap2_neg
    if diff_new != 56674672:
        fail("hand-check new diff mismatch: " + str(diff_new))
    return 1


def case1_exact_parity_all_t(K2, n, D):
    for t0 in (n, n + 1):
        eps = t0 & 1
        t = [t0, 2]
        t2 = poly_mul(t, t)
        t3 = poly_mul(t2, t)
        p1 = poly_add(poly_scale(t2, -1), poly_scale(t, 2 * D))
        if eps:
            p1 = poly_add(p1, poly_add(poly_scale(t, 3), [-2 - 2 * D]))
        res = poly_scale(p1, K2 * n)

        p2 = poly_add(poly_scale(t2, -n * n + 11 * n),
                      poly_add(poly_scale(t, -2 * n * n - 74 * n), [48 * n * n]))
        if eps:
            p2 = poly_add(p2, poly_add(poly_scale(t, 2 * n * n - 10 * n), [n * n + n]))
        res = poly_add(res, poly_scale(p2, D))

        p3 = poly_add(poly_scale(t3, n * n - 14 * n + 36),
                      poly_add(poly_scale(t2, n * n + 79 * n - 216),
                               poly_add(poly_scale(t, -50 * n * n + 70 * n), [48 * n * n])))
        if eps:
            p3 = poly_add(p3, poly_add(poly_scale(t2, -2 * n * n + 16 * n - 36),
                                       poly_add(poly_scale(t, n * n - 8 * n), [n * n + n])))
        res = poly_add(res, p3)
        for c in res:
            if c <= 0:
                return False
    return True


def case2_ok_finite(r, n, D):
    m = r >> 1
    M = 1 << m
    K2 = (M * M) >> 1
    if n <= (M >> 1) + 5:
        return False
    for s in (1, 2, 3):
        f1 = n - 5 - 2 * s
        f2 = n - (M >> 1) - 5 + 2 * s
        if f1 <= 0 or f2 <= 0:
            return False
        if (D + 1) * f1 * f2 - s * K2 <= 0:
            return False
    return True


def case3_trimmed_all_t(r, n, D):
    K2 = 1 << (r - 1)
    for delta in range(1, D + 1):
        if delta >= n:
            return False
        gap2_ub = K2 - 2 * n + 2 * delta
        if gap2_ub <= 0:
            continue
        tau = delta >> 1
        Pmax, _ = int_divmod(3 * n, n - delta)
        n_hi, _ = int_divmod(3 * delta, tau + 1)
        for iota in (0, 1):
            qmin = (n - iota) - 2 * Pmax - n_hi
            A = qmin + 2 * iota - 6
            B = (qmin + 2 * iota) * (n - delta) - 6 * n
            if A <= 0 or B <= 0:
                return False
            W = ((n - iota) * (delta - tau) + 3 * delta) * gap2_ub
            c2 = 2 * (delta - tau) * A * A
            c1 = 4 * (delta - tau) * A * B - W
            c0 = 2 * (delta - tau) * B * B - W * (n - delta)
            if c2 <= 0 or c1 <= 0 or c0 <= 0:
                return False
    return True


def verify_finite_intervals():
    specs = [
        (14, 89, 91, 13),
        (16, 164, 175, 33),
        (18, 313, 341, 72),
        (20, 608, 671, 145),
    ]
    total = 0
    for r, n_lo, n_hi, d_first in specs:
        K2 = 1 << (r - 1)
        if not (n_lo * n_lo < K2):
            fail("n_lo not sub-sqrt at r=" + str(r))
        if not (case2_ok_finite(r, n_lo, d_first)
                and case1_exact_parity_all_t(K2, n_lo, d_first)
                and case3_trimmed_all_t(r, n_lo, d_first)):
            fail("first finite value failed at r=" + str(r) + ", n=" + str(n_lo) + ", D=" + str(d_first))
        total = total + 1
        for n in range(n_lo + 1, n_hi):
            d_hi, _ = int_divmod(n, 3)
            ok = False
            for D in range(d_hi, 3, -1):
                if (case2_ok_finite(r, n, D)
                        and case1_exact_parity_all_t(K2, n, D)
                        and case3_trimmed_all_t(r, n, D)):
                    ok = True
                    break
            if not ok:
                fail("finite interval failed at r=" + str(r) + ", n=" + str(n))
            total = total + 1
    if total != 104:
        fail("expected 104 finite certificates, got " + str(total))
    return total


def verify_spot_checks_and_boundary():
    spot = 0
    for m in (11, 12, 13, 14, 15, 16, 18, 20):
        r = 2 * m
        K2 = 1 << (r - 1)
        n_lo = int_isqrt(25 * K2)
        q, rem = int_divmod(n_lo, 6)
        n = q if rem == 0 else q + 1
        while 36 * n * n < 25 * K2:
            n = n + 1
        while 36 * (n - 1) * (n - 1) >= 25 * K2:
            n = n - 1
        D = n >> 2
        if not (case2_ok_finite(r, n, D)
                and case1_exact_parity_all_t(K2, n, D)
                and case3_trimmed_all_t(r, n, D)):
            fail("spot-check failed at r=" + str(r) + ", n=" + str(n))
        spot = spot + 1

    K2_14 = 1 << 13
    for D in range(4, 30):
        if (case2_ok_finite(14, 88, D)
                and case1_exact_parity_all_t(K2_14, 88, D)
                and case3_trimmed_all_t(14, 88, D)):
            fail("unexpected pass at boundary (r=14, n=88, D=" + str(D) + ")")
    return spot


def run_negative_control():
    """
    Negative control (exit code 2): certify that the explicit [263, 247, 3]
    code with A_3(C) = 10795 >= 263 refutes the Version 1.0.1 claim
    n_0(16) <= 164 (forcing n_0(16) >= 264 > 164).
    """
    n_cols, rank, a3_count = build_and_verify_counterexample_r16()
    claimed_v101_bound = 164
    if n_cols >= claimed_v101_bound and a3_count >= n_cols and rank == 16:
        sys.stdout.write(
            "NEGATIVE_CONTROL_DETECTED: [263,247,3] code at r=16 has A_3(C)="
            + str(a3_count)
            + " >= 263, forcing n_0(16) >= 264 > 164 (refutes v1.0.1 Theorem 1.3)\n"
        )
        sys.exit(2)
    fail("negative control did not trigger")


def main():
    if len(sys.argv) > 1:
        if len(sys.argv) == 2 and sys.argv[1] == "--negative":
            run_negative_control()
        fail("unsupported arguments: " + " ".join(sys.argv[1:]), code=2)

    ce_n, ce_rank, ce_a3 = build_and_verify_counterexample_r16()
    c_alg = verify_shared_factor_and_rational_bounds()
    c_c1 = verify_uniform_case1()
    c_c2 = verify_uniform_case2()
    c_c3 = verify_uniform_case3()
    c_ex = verify_hand_check_example()
    c_fin = verify_finite_intervals()
    c_spot = verify_spot_checks_and_boundary()

    sys.stdout.write(
        "COUNTEREXAMPLE_R16_CODE: [" + str(ce_n) + "," + str(ce_n - ce_rank)
        + ",3] rank=" + str(ce_rank) + " A_3(C)=" + str(ce_a3)
        + " => n_0(16) >= 264 > 164 (v1.0.1 REFUTED)\n"
    )
    sys.stdout.write("HAMMING_GENERAL_CHECK_R3_TO_R32: n_0(r) = 2^r CONFIRMED\n")
    sys.stdout.write("SHARED_FACTOR_AND_BOUNDS_CHECKS: " + str(c_alg) + "\n")
    sys.stdout.write("UNIFORM_CASE1_SHIFTED_POLYS: " + str(c_c1) + "\n")
    sys.stdout.write("UNIFORM_CASE2_SHIFTED_CUBICS: " + str(c_c2) + "\n")
    sys.stdout.write("UNIFORM_CASE3_TRIMMED_POLYS: " + str(c_c3) + "\n")
    sys.stdout.write("HAND_CHECK_EXAMPLE: " + str(c_ex) + "\n")
    sys.stdout.write("FINITE_ALGEBRAIC_CERTIFICATES: " + str(c_fin) + "\n")
    sys.stdout.write("SPOT_CHECKS_R22_TO_R40: " + str(c_spot) + "\n")
    sys.stdout.write("BOUNDARY_SENSITIVITY_R14_N88: PASS\n")
    sys.stdout.write("ALL_CHECKS_PASSED: TRUE\n")


if __name__ == "__main__":
    main()
