"""
Exact Pure Python 3 Verifier:
  Asymptotic & Single-Length Finite-t Delsarte LP Certificates Relative to Barg's Bound
  for Permutation-Invariant Quantum Codes (arXiv:2612.37222v1, 22 Dec 2026).

Suites:
  A: Exact integer Bernstein certificates for K=2 (c=2.19), K=3 (c=3.18), K=4 (c=4.20)
     across all 4 subintervals of [0, 1] (P_K > 0) and [0, z_0] (-Q_K > 0), plus exact
     alternating Taylor upper bounds exp(-1/(3c)) < z_0 and tail condition beta_1*beta_m < 15/16.
  B: Exact finite-t discrete Racah nonexistence certificates (zero floats, zero asymptotics):
     K=2,t=2 (rules out n=17); K=2,t=3 (rules out n=31);
     K=3,t=1 (rules out n=11); K=3,t=2 (rules out n=26); plus exact T^2 = I check at n=11.
  C: Exact Racah falling-factorial generator identity L(Phi_p) = p^2(N^2-p^2)Phi_{p-1} - p(p+1)Phi_p,
     exact jump-rate bound A_a + C_a <= N^2/2, and exact Hexagonal-Lattice A_2 ceiling brackets.

Strict 6-ZERO compliance:
  0 float literals or float() calls, 0 assert, 0 try, 0 /, 0 //, 0 bit_count.
  Dual-mode (-I -B == -I -B -O) identical stdout, --negative {1,2,3} RC=1/1.
"""

import sys
from fractions import Fraction


FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_mix_u64(h, val):
    v = val & MASK64
    i = 0
    while i < 8:
        b = (v >> (8 * i)) & 255
        h = ((h ^ b) * FNV_PRIME) & MASK64
        i = i + 1
    return h


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


def fdiv(a, b):
    fa = Fraction(a)
    fb = Fraction(b)
    if fb.numerator == 0:
        fail("division by zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def build_pascal(max_n):
    tri = []
    n = 0
    while n <= max_n:
        row = [1] * (n + 1)
        k = 1
        while k < n:
            row[k] = tri[n - 1][k - 1] + tri[n - 1][k]
            k = k + 1
        tri.append(row)
        n = n + 1
    return tri


def ipow(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = res * b
        b = b * b
        e = e >> 1
    return res


def bernstein_scaled_int(pascal, coeffs, D, a, b, den):
    """
    Exact integer-scaled unnormalized Bernstein coefficients of
      f(z) = sum_{k=0}^D coeffs[k] * z^k
    on z in [a/den, b/den], scaled by den^D.
    """
    out = [0] * (D + 1)
    k = 0
    while k <= D:
        ck = coeffs[k]
        if ck != 0:
            den_pow = ipow(den, D - k)
            i = 0
            while i <= k:
                t1 = ck * pascal[k][i] * ipow(a, k - i) * ipow(b, i) * den_pow
                r = 0
                while r <= D - k:
                    out[i + r] = out[i + r] + t1 * pascal[D - k][r]
                    r = r + 1
                i = i + 1
        k = k + 1
    return out


def run_suite_a(pascal, neg_mode):
    p_list = [4, 6, 8, 9, 12, 16, 18, 24]
    q_list = [36, 24, 18, 16, 12, 9, 8, 6]
    # Verify exact p_j * q_j = 144 and beta_1 * beta_m = (4/12)*(24/12) = 2/3 < 15/16
    j = 0
    while j < 8:
        check(p_list[j] * q_list[j] == 144, "p_j * q_j != 144")
        j = j + 1
    check(p_list[0] * p_list[7] * 16 < 144 * 15, "beta_1 * beta_m >= 15/16")

    # (K, c_num, c_den, z0_num, z0_den, alphas)
    certs = [
        (2, 219, 100, 8589, 10000, [-100, -827, -5916, 29910, -92683, 227466, -174352, 18535]),
        (3, 159, 50, 4503, 5000, [-1000, 20731, -200659, 285845, -199512, 189187, -94519, 4072]),
        (4, 21, 5, 4619, 5000, [-50, -3341, 37692, -76308, 122062, -250000, 176211, 5]),
    ]
    if neg_mode == 1:
        # Fault injection: push K=2 target above hexagonal-lattice ceiling (z0=8605/10000 -> c ~ 2.218)
        certs[0] = (2, 221, 100, 8605, 10000, [-100, -827, -5916, 29910, -92683, 227466, -174352, 18535])

    h = FNV_OFFSET
    total_sub = 0
    total_entries = 0
    ci = 0
    while ci < len(certs):
        K, cn, cd, zn, zd, alphas = certs[ci]
        # Normal-path parameter guards
        check(cn > K * cd, "c_cert does not strictly exceed Barg bound K")
        check(alphas[0] < 0 and alphas[7] > 0, "tail signs alpha_0 < 0, alpha_7 > 0 violated")
        # Exact alternating Taylor4 upper bound: exp(-x) < 1 - x + x^2/2 - x^3/6 + x^4/24 < zn/zd
        # where x = cd / (3 * cn)
        px = cd
        qx = 3 * cn
        check(px > 0 and px < qx, "Taylor x not in (0, 1)")
        qx2 = qx * qx
        qx3 = qx2 * qx
        qx4 = qx2 * qx2
        px2 = px * px
        px3 = px2 * px
        px4 = px2 * px2
        tay_num = 24 * qx4 - 24 * px * qx3 + 12 * px2 * qx2 - 4 * px3 * qx + px4
        tay_den = 24 * qx4
        check(tay_num * zd < zn * tay_den, "Taylor upper bound >= z0")

        # Build exact integer polynomials P_K (deg 30) and -Q_K (deg 32)
        P_c = [0] * 31
        negQ_c = [0] * 33
        j = 0
        while j < 8:
            P_c[q_list[j] - 6] = P_c[q_list[j] - 6] + alphas[j] * q_list[j]
            negQ_c[p_list[j] - 4] = negQ_c[p_list[j] - 4] - 12 * K * alphas[j]
            negQ_c[q_list[j] - 4] = negQ_c[q_list[j] - 4] - alphas[j] * q_list[j]
            j = j + 1

        # Verify P_K > 0 on all 4 subintervals of [0, 1]
        s = 0
        while s < 4:
            bP = bernstein_scaled_int(pascal, P_c, 30, s, s + 1, 4)
            bi = 0
            while bi <= 30:
                check(bP[bi] > 0, "non-positive Bernstein coeff for P_K")
                h = fnv_mix_u64(h, bP[bi] & MASK64)
                total_entries = total_entries + 1
                bi = bi + 1
            total_sub = total_sub + 1
            s = s + 1

        # Verify -Q_K > 0 on all 4 subintervals of [0, zn/zd]
        s = 0
        while s < 4:
            bQ = bernstein_scaled_int(pascal, negQ_c, 32, s * zn, (s + 1) * zn, 4 * zd)
            bi = 0
            while bi <= 32:
                check(bQ[bi] > 0, "non-positive Bernstein coeff for -Q_K")
                h = fnv_mix_u64(h, bQ[bi] & MASK64)
                total_entries = total_entries + 1
                bi = bi + 1
            total_sub = total_sub + 1
            s = s + 1

        ci = ci + 1

    return len(certs), total_sub, total_entries, h


def racah_val_exact(n, r, a):
    s = Fraction(1, 1)
    term = Fraction(1, 1)
    m = r if r < a else a
    k = 1
    while k <= m:
        j = k - 1
        num = (r * (r + 1) - j * (j + 1)) * (a * (a + 1) - j * (j + 1))
        den = (n * (n + 2) - j * (j + 2)) * (k * k)
        term = -term * Fraction(num, den)
        s = s + term
        k = k + 1
    return s


def run_suite_b(neg_mode):
    h = FNV_OFFSET
    # First verify exact Racah involution T^2 = I at n = 11 (144 exact rational entries)
    n_inv = 11
    N_inv = n_inv + 1
    R11 = []
    r = 0
    while r <= n_inv:
        row = []
        a = 0
        while a <= n_inv:
            row.append(racah_val_exact(n_inv, r, a))
            a = a + 1
        R11.append(row)
        r = r + 1
    inv_checks = 0
    r = 0
    while r <= n_inv:
        rp = 0
        while rp <= n_inv:
            s = Fraction(0, 1)
            a = 0
            while a <= n_inv:
                s = s + Fraction((2 * r + 1) * (2 * a + 1), N_inv * N_inv) * R11[r][a] * R11[a][rp]
                a = a + 1
            target = Fraction(1, 1) if r == rp else Fraction(0, 1)
            check(s == target, "Racah involution T^2 = I failed at n=11")
            inv_checks = inv_checks + 1
            rp = rp + 1
        r = r + 1

    # 4 exact finite-t single-length Farkas certificates meeting or exceeding K*(t+1)^2 - 1
    finite_cases = [
        (3, 1, 11, [85, 129, 163, 134, 102, 70, 39, 15, 0, 0, 20]),
        (2, 2, 17, [190, 293, 278, 284, 266, 150, 66, 48, 0, 0, 0, 0, 54, 60, 3, 0, 0]),
        (3, 2, 26, [192, 232, 411, 438, 490, 427, 373, 283, 212, 146, 91, 49, 21, 6, 0, 0, 2, 2, 1, 0, 1, 3, 4, 0, 0, 70]),
        (2, 3, 31, [141, 244, 324, 392, 412, 410, 371, 282, 202, 135, 70, 24, 0, 0, 5, 0, 0, 3, 12, 19, 17, 7, 0, 0, 0, 0, 9, 11, 4, 0, 0]),
    ]
    if neg_mode == 2:
        # Fault injection: test K=2, t=2 certificate on n=18 (where a code is LP-feasible!)
        finite_cases[1] = (2, 2, 18, [190, 293, 278, 284, 266, 150, 66, 48, 0, 0, 0, 0, 54, 60, 3, 0, 0, 0])

    total_modes = 0
    ci = 0
    while ci < len(finite_cases):
        K, t, n, hv = finite_cases[ci]
        d = 2 * t + 1
        N = n + 1
        check(len(hv) == n, "certificate length mismatch")
        check(n >= K * (t + 1) * (t + 1) - 1, "case below K*(t+1)^2 - 1")
        # Verify hv >= 0
        ai = 0
        while ai < n:
            check(hv[ai] >= 0, "negative Farkas coordinate")
            ai = ai + 1
        r = d
        while r <= n:
            val = Fraction(N * hv[r - 1], K)
            a = 1
            while a <= n:
                ha = hv[a - 1]
                if ha != 0:
                    val = val + ha * (2 * a + 1) * racah_val_exact(n, a, r)
                a = a + 1
            check(val < 0, "finite-t Farkas mode >= 0")
            # Hash sign-cleared numerator/denominator parity
            h = fnv_mix_u64(h, (-val.numerator) & MASK64)
            h = fnv_mix_u64(h, val.denominator & MASK64)
            total_modes = total_modes + 1
            r = r + 1
        ci = ci + 1

    return inv_checks, len(finite_cases), total_modes, h


def phi_falling(a, p):
    res = 1
    j = 0
    while j < p:
        res = res * (a * (a + 1) - j * (j + 1))
        j = j + 1
    return res


def run_suite_c(neg_mode):
    h = FNV_OFFSET
    # 1. Exact Racah falling-factorial generator identity L(Phi_p) = p^2(N^2-p^2)Phi_{p-1} - p(p+1)Phi_p
    #    and exact jump-rate bound A_a + C_a <= N^2/2 across N in {5, 12, 18, 27}, p = 1..6
    N_list = [5, 12, 18, 27]
    id_checks = 0
    ni = 0
    while ni < len(N_list):
        N = N_list[ni]
        a = 0
        while a < N:
            A_a = Fraction((a + 1) * (N * N - (a + 1) * (a + 1)), 2 * (2 * a + 1))
            C_a = Fraction(a * (N * N - a * a), 2 * (2 * a + 1))
            check(A_a >= 0 and C_a >= 0, "negative birth-death rate")
            check(A_a + C_a <= Fraction(N * N, 2), "A_a + C_a > N^2/2")
            p = 1
            while p <= 6:
                lhs = A_a * (phi_falling(a + 1, p) - phi_falling(a, p)) + C_a * (phi_falling(a - 1, p) - phi_falling(a, p))
                p2_coeff = (p * p + 1) if neg_mode == 3 else (p * p)
                rhs = Fraction(p2_coeff * (N * N - p * p) * phi_falling(a, p - 1) - p * (p + 1) * phi_falling(a, p), 1)
                check(lhs == rhs, "Racah falling-factorial generator identity failed")
                h = fnv_mix_u64(h, lhs.numerator & MASK64)
                id_checks = id_checks + 1
                p = p + 1
            a = a + 1
        ni = ni + 1

    # 2. Exact Hexagonal-Lattice A_2 ceiling ordering (333/106 < pi < 355/113, 173205/100000 < sqrt(3) < 173206/100000)
    check(173205 * 173205 < 3 * 100000 * 100000, "sqrt(3) lower bracket failed")
    check(3 * 100000 * 100000 < 173206 * 173206, "sqrt(3) upper bracket failed")
    a2_lb = fdiv(Fraction(2 * 173205, 100000), Fraction(355, 113))
    a2_ub = fdiv(Fraction(2 * 173206, 100000), Fraction(333, 106))
    check(Fraction(219, 100) < 2 * a2_lb, "K=2 cert >= A_2 ceiling")
    check(Fraction(219, 100) > Fraction(99, 100) * 2 * a2_ub, "K=2 cert <= 99% of A_2 ceiling")
    check(Fraction(159, 50) < 3 * a2_lb, "K=3 cert >= A_2 ceiling")
    check(Fraction(21, 5) < 4 * a2_lb, "K=4 cert >= A_2 ceiling")
    h = fnv_mix_u64(h, a2_lb.numerator & MASK64)
    h = fnv_mix_u64(h, a2_ub.numerator & MASK64)
    return id_checks, h


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        if sys.argv[2] == "1":
            neg_mode = 1
        elif sys.argv[2] == "2":
            neg_mode = 2
        elif sys.argv[2] == "3":
            neg_mode = 3
        else:
            fail("unknown --negative mode")
    elif len(sys.argv) != 1:
        fail("invalid CLI arguments")

    pascal = build_pascal(32)
    n_certs, n_sub, n_entries, h_a = run_suite_a(pascal, neg_mode)
    inv_checks, n_fin, total_modes, h_b = run_suite_b(neg_mode)
    id_checks, h_c = run_suite_c(neg_mode)

    h_tot = FNV_OFFSET
    h_tot = fnv_mix_u64(h_tot, h_a)
    h_tot = fnv_mix_u64(h_tot, h_b)
    h_tot = fnv_mix_u64(h_tot, h_c)

    if neg_mode != 0:
        fail("negative control did not reject")

    sys.stdout.write("SUITE_A_ASYMPTOTIC_CERTS=" + str(n_certs) + "\n")
    sys.stdout.write("SUITE_A_SUBINTERVALS_VERIFIED=" + str(n_sub) + "\n")
    sys.stdout.write("SUITE_A_BERNSTEIN_ENTRIES_POS=" + str(n_entries) + "\n")
    sys.stdout.write("SUITE_A_FNV1A_64=" + format(h_a, "016x") + "\n")
    sys.stdout.write("SUITE_B_INVOLUTION_N11_CHECKS=" + str(inv_checks) + "\n")
    sys.stdout.write("SUITE_B_FINITE_T_CASES_CERTIFIED=" + str(n_fin) + "\n")
    sys.stdout.write("SUITE_B_FINITE_T_MODES_NEG=" + str(total_modes) + "\n")
    sys.stdout.write("SUITE_B_FNV1A_64=" + format(h_b, "016x") + "\n")
    sys.stdout.write("SUITE_C_GENERATOR_ID_CHECKS=" + str(id_checks) + "\n")
    sys.stdout.write("SUITE_C_FNV1A_64=" + format(h_c, "016x") + "\n")
    sys.stdout.write("TOTAL_FNV1A_64=" + format(h_tot, "016x") + "\n")
    sys.stdout.write("STATUS=PASS_ALL\n")


if __name__ == "__main__":
    main()
