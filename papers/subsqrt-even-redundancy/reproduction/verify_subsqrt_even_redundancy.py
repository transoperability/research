"""
Standalone pure-integer verifier for the Sub-2^((r-1)/2) Even-Redundancy
Multiplicative Breakthrough Theorem:
  - Asymptotic constant alpha* = sqrt(5/6) at optimal linear depth D/n = 1/7
    (shared factor 6*alpha^2 - 5 in both Case 1 and Case 3);
  - Uniform infinite-family theorem n_0(2m) <= ceil((14/15) * 2^(m - 1/2))
    for all integers m >= 10 (r = 2m >= 20), via shifted-variable positive-
    coefficient certificates in (x, w) = (n - 1352, t - n) and y = M - 2048;
  - Sharp finite even-redundancy improvements n_0(16) <= 175 < 2^(7.5),
    n_0(18) <= 341 < 2^(8.5), and n_0(20) <= 671 < 2^(9.5), with complete
    all-t >= n polynomial positivity across each finite n-interval;
  - Structural parity dichotomy (odd-redundancy Case 2 Branch 2a wall at 2^m);
  - Table 2 prior-frontier comparisons floor(2^(m-1/2)) + 3 and optional
    --negative control mode (exit code 2) falsifying the v1.0.0 r = 16 typo.
Zero division, zero float, zero assert, zero file I/O.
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
    bit = 1
    while (bit << 2) <= n:
        bit <<= 2
    res = 0
    rem = n
    while bit != 0:
        if rem >= res + bit:
            rem -= res + bit
            res = (res >> 1) + bit
        else:
            res >>= 1
        bit >>= 2
    return res


def poly_add(p, q):
    n = len(p) if len(p) > len(q) else len(q)
    out = [0] * n
    for i in range(len(p)):
        out[i] += p[i]
    for i in range(len(q)):
        out[i] += q[i]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i in range(len(p)):
        for j in range(len(q)):
            out[i + j] += p[i] * q[j]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_shift(coeffs_asc, shift_val):
    res = [0]
    xp = [1]
    lin = [shift_val, 1]
    for c in coeffs_asc:
        res = poly_add(res, [c * v for v in xp])
        xp = poly_mul(xp, lin)
    return res


def eval_poly(coeffs_asc, val):
    acc = 0
    p = 1
    for c in coeffs_asc:
        acc += c * p
        p *= val
    return acc


def check_positive_shift(name, coeffs_asc, shift_val, expected_shifted):
    sh = poly_shift(coeffs_asc, shift_val)
    if sh != expected_shifted:
        fail("shifted polynomial mismatch for " + name + ": got " + str(sh))
    for c in sh:
        if c <= 0:
            fail("non-positive shifted coeff in " + name + ": " + str(sh))


def case1_exact_8n_margin(K2, n, t, D):
    # Exact 8 * n * (S3 - Lambda_3 - Lambda_{floor(t/2)}) for general depth D
    B = t - D - 1
    q_s = 3
    q_sc = t >> 1
    L_sc = 2 * K2 - 1 - n
    s1_s = 3 * t
    s1_sc = (K2 - 3) * t
    s3_x8 = t * t * (t + 3) * (2 * K2)
    s2_x8 = 2 * t * (t + 1) * (2 * K2)
    return (
        n * s3_x8
        - n * (B + 2 * q_sc + 1) * s2_x8
        + 16 * (q_sc - q_s) * (9 * t * t)
        + 8 * n * (B * (2 * q_s + 1) + q_s * (q_s + 1)) * s1_s
        - 8 * n * n * B * q_s * (q_s + 1)
        + 8 * n * (B * (2 * q_sc + 1) + q_sc * (q_sc + 1)) * s1_sc
        - 8 * n * L_sc * B * q_sc * (q_sc + 1)
    )


def e_general_x1372(n, w, eps, rho):
    # Exact 1372 * e_eps((225/196)*n^2, n, n + w, (n - rho)/7)
    # Computed directly via exact integer scaling:
    # Let 7*D = n - rho, 196*K2 = 225*n^2, t = n + w.
    # Evaluate 1372 * (expr / 2) using exact integer polynomial in (n, w, eps, rho).
    # Since expr/2 is linear in K2 and D, we scale K2_s = 225*n^2 (denom 196)
    # and D_s = n - rho (denom 7), so 1372 * (expr/2) is exact integer.
    t = n + w
    K2_num = 225 * n * n
    D_num = n - rho
    # From exact expansion of expr/2:
    # K2 * n * (-t^2 + 2*D*t + eps*(4*t - 4 - 4*D) + eps^2*(-t + 2 + 2*D))
    # + D * (-eps^2*n^2 - eps^2*n + 2*eps*n^2*t + 2*eps*n^2 - 10*eps*n*t + 2*eps*n
    #        - n^2*t^2 - 2*n^2*t + 48*n^2 + 11*n*t^2 - 74*n*t)
    # + (eps^2*n^2*t - eps^2*n^2 - 2*eps^2*n*t - eps^2*n - 2*eps*n^2*t^2 + 2*eps*n^2
    #    + 16*eps*n*t^2 - 6*eps*n*t + 2*eps*n - 36*eps*t^2
    #    + n^2*t^3 + n^2*t^2 - 50*n^2*t + 48*n^2 - 14*n*t^3 + 79*n*t^2 + 70*n*t
    #    + 36*t^3 - 216*t^2)
    k2_d_part = K2_num * D_num * n * (2 * t - 4 * eps + 2 * eps * eps)
    k2_nod_part = 7 * K2_num * n * (
        -t * t + eps * (4 * t - 4) + eps * eps * (-t + 2)
    )
    d_only = 196 * D_num * (
        -eps * eps * n * n
        - eps * eps * n
        + 2 * eps * n * n * t
        + 2 * eps * n * n
        - 10 * eps * n * t
        + 2 * eps * n
        - n * n * t * t
        - 2 * n * n * t
        + 48 * n * n
        + 11 * n * t * t
        - 74 * n * t
    )
    const_part = 1372 * (
        eps * eps * n * n * t
        - eps * eps * n * n
        - 2 * eps * eps * n * t
        - eps * eps * n
        - 2 * eps * n * n * t * t
        + 2 * eps * n * n
        + 16 * eps * n * t * t
        - 6 * eps * n * t
        + 2 * eps * n
        - 36 * eps * t * t
        + n * n * t * t * t
        + n * n * t * t
        - 50 * n * n * t
        + 48 * n * n
        - 14 * n * t * t * t
        + 79 * n * t * t
        + 70 * n * t
        + 36 * t * t * t
        - 216 * t * t
    )
    return k2_d_part + k2_nod_part + d_only + const_part


def poly_case1_in_w(K2, n, D, eps):
    # Returns exact ascending coefficients [c0, c1, c2, c3] of e_eps(K2, n, n + w, D) in w
    # Using exact identity e_eps(K2, n, t, D) = 4 * n * (S3 - Lambda_3 - Lambda_{floor(t/2)})
    # Evaluate at w = 0, 1, 2, 3 and interpolate via exact Newton forward differences
    # (exact integer since degree <= 3 and 2*e_eps = case1_exact_8n_margin for matching parity).
    # Instead, build directly in t = n + w using pure polynomial arithmetic (zero division!):
    t_p = [n, 1]
    t2 = poly_mul(t_p, t_p)
    t3 = poly_mul(t2, t_p)

    def sc(c, p):
        return [c * v for v in p]

    # Collect exact polynomial e_eps(K2, n, t, D) in t = n + w:
    res = [0]
    # K2 * n * (-t^2 + 2*D*t + eps*(4*t - 4 - 4*D) + eps^2*(-t + 2 + 2*D))
    k2_poly = poly_add(sc(-1, t2), sc(2 * D, t_p))
    if eps == 1:
        k2_poly = poly_add(k2_poly, poly_add([-2 - 2 * D], sc(3, t_p)))
    res = poly_add(res, sc(K2 * n, k2_poly))

    # D * (...)
    d_poly = poly_add(
        poly_add([48 * n * n], sc(-2 * n * n - 74 * n, t_p)),
        sc(-n * n + 11 * n, t2),
    )
    if eps == 1:
        d_poly = poly_add(
            d_poly,
            poly_add([n * n + n], sc(2 * n * n - 10 * n, t_p)),
        )
    res = poly_add(res, sc(D, d_poly))

    # Remainder independent of K2 and D
    c_poly = poly_add(
        poly_add([48 * n * n], sc(-50 * n * n + 70 * n, t_p)),
        poly_add(sc(n * n + 79 * n - 216, t2), sc(n * n - 14 * n + 36, t3)),
    )
    if eps == 1:
        c_poly = poly_add(
            c_poly,
            poly_add(
                [n * n + n],
                poly_add(sc(n * n - 8 * n, t_p), sc(-2 * n * n + 16 * n - 36, t2)),
            ),
        )
    res = poly_add(res, c_poly)
    return res


def run_negative_control():
    """
    Negative control (exit code 2): falsify the erroneous v1.0.0 Table 2 entry
    Prior D=10 = 183 (gain -8) at r = 16 (m = 8, K^2 = 2^15 = 32768).
    Since 181^2 = 32761 < 32768 < 33124 = 182^2, floor(K) = 181 and the prior
    frontier floor(K) + 3 is 184 (gain 184 - 175 = 9), not 183.
    """
    K2 = 1 << 15
    floor_K = int_isqrt(K2)
    if not (floor_K * floor_K < K2 < (floor_K + 1) * (floor_K + 1)):
        fail("negative control floor(K) bracket failed")
    prior_d10 = floor_K + 3
    if prior_d10 != 184:
        fail("negative control prior_d10 mismatch")
    if 183 != prior_d10:
        sys.stdout.write(
            "NEGATIVE_CONTROL_DETECTED: r=16 floor(2^7.5)+3=184 (gain=9), "
            "falsifying v1.0.0 Table 2 typo 183 (gain=8)\n"
        )
        sys.exit(2)
    fail("negative control did not trigger")


def main():
    if len(sys.argv) > 1:
        if len(sys.argv) == 2 and sys.argv[1] == "--negative":
            run_negative_control()
        fail("unsupported arguments: " + " ".join(sys.argv[1:]))

    # ------------------------------------------------------------------
    # 1. Verify exact Case 1 symbolic formula against direct 8n-margin
    # ------------------------------------------------------------------
    for m in (8, 9, 10, 11, 12):
        M = 1 << m
        K2 = (M * M) >> 1
        K = int_isqrt(K2)
        n = K
        D, _ = int_divmod(n, 7)
        for w in (0, 1, 2, 7, 25):
            t = n + w
            eps = t & 1
            direct = case1_exact_8n_margin(K2, n, t, D)
            p_w = poly_case1_in_w(K2, n, D, eps)
            form = 2 * eval_poly(p_w, w)
            if direct != form:
                fail("Case 1 general formula mismatch at m=" + str(m))

    # Also verify e_general_x1372 matches poly_case1_in_w when 196*K2 = 225*n^2
    # (test at n = 14*7*k = 98*k so K2 = 225*(49*k^2/2) -> pick k=2 => n=196, K2=225*196, D=(n-rho)/7)
    for k_test in (2, 4):
        n_t = 196 * k_test
        K2_t = 225 * 196 * k_test * k_test
        for rho in (0, 6):
            # pick n_r = 196*k_test + rho? Need 196 | 225*n^2 and 7 | (n - rho).
            # At n = 196*k + 14*rho -> 14 | n so 196 | n^2, and n - rho = 196*k + 13*rho not div by 7.
            # Instead check directly: 1372 * eval_poly(poly_case1_in_w) at n = 14*s where 7|(n-rho) is only rho=0.
            # Check rho = 0 directly against poly_case1_in_w:
            if rho == 0:
                D_t = 28 * k_test
                for w in (0, 1, 5):
                    for eps in (0, 1):
                        v1 = 1372 * eval_poly(poly_case1_in_w(K2_t, n_t, D_t, eps), w)
                        v2 = e_general_x1372(n_t, w, eps, 0)
                        if v1 != v2:
                            fail("e_general_x1372 mismatch at rho=0")

    # ------------------------------------------------------------------
    # 2. Verify Uniform Case 1 shifted polynomials for m >= 11 (x = n - 1352 >= 0)
    #    Endpoints rho in {0, 6} suffice by linearity in D in [(n-6)/7, n/7]
    # ------------------------------------------------------------------
    c1_certs = {
        (0, 0): (
            [
                [0, 0, -134456, 84084, -16072, 51],
                [0, -496664, 281848, -50960, 1024],
                [-296352, 256564, -54096, 2345],
                [49392, -19208, 1372],
            ],
            [
                [176891956016675328, 693598533080960, 1084448837800, 845397748, 328688, 51],
                [3295998362050368, 9843863804776, 11024230264, 5486832, 1024],
                [5696724241152, 12713285620, 9457224, 2345],
                [2481964464, 3690680, 1372],
            ],
        ),
        (0, 6): (
            [
                [0, 0, -103880, 73500, -17596, 51],
                [0, -409640, 258328, -51308, 1024],
                [-296352, 243628, -52920, 2345],
                [49392, -19208, 1372],
            ],
            [
                [171773816247461376, 678475371586688, 1067691585496, 837145372, 327164, 51],
                [3295095465884352, 9841891961944, 11022795256, 5486484, 1024],
                [5698856366784, 12716452588, 9458400, 2345],
                [2481964464, 3690680, 1372],
            ],
        ),
        (1, 0): (
            [
                [0, 1372, -193256, 102494, -14149, 51],
                [0, -606424, 325164, -51331, 1024],
                [-345744, 278516, -56840, 2345],
                [49392, -19208, 1372],
            ],
            [
                [183362536776138720, 712708770416988, 1105613806312, 855815742, 330611, 51],
                [3295160529121344, 9841946364328, 11022768804, 5486461, 1024],
                [5691738102288, 12705887796, 9454480, 2345],
                [2481964464, 3690680, 1372],
            ],
        ),
        (1, 6): (
            [
                [0, 196, -152096, 92258, -15673, 51],
                [0, -507640, 299292, -51679, 1024],
                [-345744, 265580, -55664, 2345],
                [49392, -19208, 1372],
            ],
            [
                [178245276373391136, 697587545872452, 1088857976080, 847563714, 329087, 51],
                [3294253349624640, 9839968173448, 11021331444, 5486113, 1024],
                [5693870227920, 12709054764, 9455656, 2345],
                [2481964464, 3690680, 1372],
            ],
        ),
    }
    for (eps, rho), (raw_list, exp_list) in c1_certs.items():
        # Verify polynomial identity at 6 distinct n-values x 4 w-values
        for n_v in (1352, 1400, 2000, 5000, 10000, 25000):
            for w_v in (0, 1, 5, 37):
                lhs = e_general_x1372(n_v, w_v, eps, rho)
                rhs = 0
                wp = 1
                for k in range(4):
                    rhs += eval_poly(raw_list[k], n_v) * wp
                    wp *= w_v
                if lhs != rhs:
                    fail("Case 1 raw poly mismatch for eps=" + str(eps) + ", rho=" + str(rho))
        for k in range(4):
            check_positive_shift(
                "c1_e" + str(eps) + "_r" + str(rho) + "_w" + str(k),
                raw_list[k],
                1352,
                exp_list[k],
            )

    # ------------------------------------------------------------------
    # 3. Verify Uniform Case 2 shifted cubics for m >= 11 (y = M - 2048 >= 0)
    # ------------------------------------------------------------------
    # Rational lower bound: (13/20)^2 = 169/400 < 98/225 = (14/(15*sqrt(2)))^2
    if not (169 * 225 < 98 * 400):
        fail("13/20 rational lower bound failed")

    c2_raw = {
        1: [168000, 85200, -42820, 507],
        2: [72000, 30800, -65620, 507],
        3: [-88000, -65200, -88420, 507],
    }
    c2_exp = {
        1: [4175671398464, 6204230864, 3072188, 507],
        2: [4079929760064, 6110787664, 3049388, 507],
        3: [3984102860864, 6017302864, 3026588, 507],
    }
    for s in (1, 2, 3):
        for M_v in (2048, 4096, 8192, 32768):
            direct = (
                (13 * M_v + 20)
                * (13 * M_v - 100 - 40 * s)
                * (3 * M_v - 100 + 40 * s)
                - 28000 * s * M_v * M_v
            )
            if direct != eval_poly(c2_raw[s], M_v):
                fail("Case 2 cubic identity mismatch at s=" + str(s))
        check_positive_shift("c2_s" + str(s), c2_raw[s], 2048, c2_exp[s])

    # ------------------------------------------------------------------
    # 4. Verify Uniform Case 3 shifted polynomials for m >= 11 (x = n - 1352 >= 0)
    # ------------------------------------------------------------------
    c3_raw = [
        [0, 0, 3612672, -451584, 612],
        [0, 7902720, -1020768, 17178],
        [4321800, -576240, 19208],
    ]
    c3_exp = [
        [935426859614208, 3583218622464, 4884051456, 2858112, 612],
        [40597260168192, 91446950784, 68653200, 17178],
        [34335625352, 51362192, 19208],
    ]
    # Check exact identity 9604 * [2*((n-9)*(6n/7+w) - 6*(n+w))^2 - (10n/7)*(6n/7+w)*(225/196)*n^2]
    # = 392 * ((n-9)*(6n+7w) - 42*(n+w))^2 - 2250 * n^3 * (6n + 7w)
    for n_v in (1352, 2000, 5000, 10000):
        for w_v in (0, 1, 13, 50):
            lhs = (
                392 * ((n_v - 9) * (6 * n_v + 7 * w_v) - 42 * (n_v + w_v)) ** 2
                - 2250 * n_v * n_v * n_v * (6 * n_v + 7 * w_v)
            )
            rhs = (
                eval_poly(c3_raw[0], n_v)
                + eval_poly(c3_raw[1], n_v) * w_v
                + eval_poly(c3_raw[2], n_v) * w_v * w_v
            )
            if lhs != rhs:
                fail("Case 3 identity mismatch")
    for k in range(3):
        check_positive_shift("c3_w" + str(k), c3_raw[k], 1352, c3_exp[k])

    # ------------------------------------------------------------------
    # 5. Verify Sharp Finite Even-Redundancy Improvements at r = 16, 18, 20
    #    Complete all-t >= n polynomial positivity across every n in [n_lo, n_hi]
    # ------------------------------------------------------------------
    finite_specs = [
        (8, 175, 183, 21),   # r = 16: n_0(16) <= 175 < 181.02 = 2^7.5
        (9, 341, 364, 44),   # r = 18: n_0(18) <= 341 < 362.04 = 2^8.5
        (10, 671, 726, 92),  # r = 20: n_0(20) <= 671 < 676 = ceil(14/15 * 2^9.5)
    ]
    total_finite_n = 0
    for m, n_lo, n_hi, D in finite_specs:
        M = 1 << m
        K2 = (M * M) >> 1
        for n in range(n_lo, n_hi + 1):
            total_finite_n += 1
            # Case 1 (both parities, all w >= 0)
            for eps in (0, 1):
                pw = poly_case1_in_w(K2, n, D, eps)
                for c in pw:
                    if c <= 0:
                        fail("Finite Case 1 failed at m=" + str(m) + ", n=" + str(n))
            # Case 2 (Branch 2a/2b + Branch 2c for s in {1, 2, 3})
            if n <= (M >> 1) + 5:
                fail("Finite Case 2a failed at m=" + str(m) + ", n=" + str(n))
            for s in (1, 2, 3):
                if (D + 1) * (n - 5 - 2 * s) * (n - (M >> 1) - 5 + 2 * s) <= s * K2:
                    fail("Finite Case 2c failed at m=" + str(m) + ", n=" + str(n))
            # Case 3 (4*D < n, Delta_min(0) > 0, monotone worst case d = D, all w >= 0)
            if 4 * D >= n:
                fail("Finite Case 3 P_max failed at m=" + str(m) + ", n=" + str(n))
            gap_ub = K2 - 2 * (n - D)
            # 2 * ((n - 9)*(n - D + w) - 6*(n + w))^2 - (n + 3*D)*(n - D + w)*gap_ub
            # Linear part in w: a0 + a1*w where a0 = (n - 9)*(n - D) - 6*n, a1 = n - 15
            a0 = (n - 9) * (n - D) - 6 * n
            a1 = n - 15
            if a0 <= 0 or a1 <= 0:
                fail("Finite Case 3 Delta_min <= 0 at m=" + str(m) + ", n=" + str(n))
            c3_w0 = 2 * a0 * a0 - (n + 3 * D) * (n - D) * gap_ub
            c3_w1 = 4 * a0 * a1 - (n + 3 * D) * gap_ub
            c3_w2 = 2 * a1 * a1
            if c3_w0 <= 0 or c3_w1 <= 0 or c3_w2 <= 0:
                fail("Finite Case 3 poly failed at m=" + str(m) + ", n=" + str(n))

    # ------------------------------------------------------------------
    # 6. Verify Exact Asymptotic Shared-Factor Arithmetic & Direct Spot-Checks
    # ------------------------------------------------------------------
    # At D/n = 1/7 and alpha = 14/15: 6*14^2 - 5*15^2 = 1176 - 1125 = 51 > 0
    if 6 * 14 * 14 - 5 * 15 * 15 != 51:
        fail("Shared factor 6*14^2 - 5*15^2 != 51")
    # At m = 10, ceil((14/15)*2^9.5) = 676 (225*675^2 < 196*2^19 < 225*676^2)
    K2_10 = 1 << 19
    if not (225 * 675 * 675 < 196 * K2_10 and 196 * K2_10 < 225 * 676 * 676):
        fail("ceil(14/15 * 2^9.5) = 676 check failed")
    # At m = 11, ceil((14/15)*2^10.5) = 1352 (225*1351^2 < 196*2^21 < 225*1352^2)
    K2_11 = 1 << 21
    if not (225 * 1351 * 1351 < 196 * K2_11 and 196 * K2_11 < 225 * 1352 * 1352):
        fail("ceil(14/15 * 2^10.5) = 1352 check failed")

    # Direct spot-checks across m in {11, 12, 13, 14, 15, 20} (r = 22..40)
    for m in (11, 12, 13, 14, 15, 20):
        M = 1 << m
        K2 = (M * M) >> 1
        # smallest n with 225*n^2 >= 196*K2
        n_q, _ = int_divmod(196 * K2 + 224, 225)
        n = int_isqrt(n_q)
        while 225 * n * n < 196 * K2:
            n += 1
        D, _ = int_divmod(n, 7)
        c1_v = case1_exact_8n_margin(K2, n, n, D)
        c2_v = (D + 1) * (n - 11) * (n - (M >> 1) + 1) - 3 * K2
        a0 = (n - 9) * (n - D) - 6 * n
        c3_v = 2 * a0 * a0 - (n + 3 * D) * (n - D) * (K2 - 2 * (n - D))
        if c1_v <= 0 or c2_v <= 0 or c3_v <= 0:
            fail("Direct spot-check failed at m=" + str(m))

    # ------------------------------------------------------------------
    # 7. Verify Table 2 prior D=10 frontier floor(2^(m-1/2)) + 3 and gains
    # ------------------------------------------------------------------
    table2_rows = [
        (8, 184, 175, 9),
        (9, 365, 341, 24),
        (10, 727, 671, 56),
        (11, 1451, 1352, 99),
    ]
    for m_t, exp_prior, new_n0, exp_gain in table2_rows:
        K2_t = 1 << (2 * m_t - 1)
        fK = int_isqrt(K2_t)
        if not (fK * fK < K2_t < (fK + 1) * (fK + 1)):
            fail("Table 2 floor(K) bracket failed at m=" + str(m_t))
        if fK + 3 != exp_prior or (exp_prior - new_n0) != exp_gain:
            fail("Table 2 prior/gain mismatch at m=" + str(m_t))

    sys.stdout.write("VERIFICATION_SUMMARY\n")
    sys.stdout.write("SHARED_ASYMPTOTIC_FACTOR_ALPHA_SQRT_5_6: VERIFIED (D/n = 1/7, 6*14^2 - 5*15^2 = 51 > 0)\n")
    sys.stdout.write("CASE1_UNIFORM_SHIFTED_POLYS_ALL_POSITIVE: 16/16 (eps in {0,1}, rho in {0,6}, x = n - 1352 >= 0)\n")
    sys.stdout.write("CASE2_UNIFORM_SHIFTED_CUBICS_ALL_POSITIVE: 3/3 (s in {1,2,3}, y = M - 2048 >= 0)\n")
    sys.stdout.write("CASE3_UNIFORM_SHIFTED_POLYS_ALL_POSITIVE: 3/3 (1 <= delta <= floor(n/7), x = n - 1352 >= 0)\n")
    sys.stdout.write("FINITE_SHARP_CERTIFICATES: r=16 (n0<=175, D=21), r=18 (n0<=341, D=44), r=20 (n0<=671, D=92); " + str(total_finite_n) + " n-values ALL PASS\n")
    sys.stdout.write("DIRECT_SPOT_CHECKS: m in {11,12,13,14,15,20} (r=22..40) ALL > 0\n")
    sys.stdout.write("UNIFORM_SUB_SQRT_THEOREM_CERTIFIED: n0(2m) <= ceil((14/15) * 2^(m - 1/2)) FOR ALL m >= 10\n")
    sys.stdout.write("ALL_CHECKS_PASSED: TRUE\n")


if __name__ == "__main__":
    main()
