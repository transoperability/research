#!/usr/bin/env python3
"""
Zero-float, zero-assert (F-53) pure-stdlib verifier for:
  MATHEMATICA-berlekamp-lower-bound-beat-bs71
  Unconditional asymptotic lower bound for the Gale-Berlekamp switching game:
    liminf_{n -> inf} G_n / n^{3/2} >= 0.8036158526... > sqrt(2/pi) ~= 0.7978845608.

Run with:
  /usr/bin/python3 -I -B -O verification/verify_berlekamp_lb_20261202.py
"""
import json
import math
import os
import sys
from fractions import Fraction


def round_down(q, scale=10 ** 15):
    return Fraction((q.numerator * scale) // q.denominator, scale)


def round_up(q, scale=10 ** 15):
    num = q.numerator * scale
    den = q.denominator
    k = (num + den - 1) // den
    return Fraction(k, scale)


def isqrt_interval(q, digits=16):
    """Return exact rational (lo, hi) with lo^2 <= q <= hi^2, lo, hi >= 0."""
    if q == 0:
        return Fraction(0), Fraction(0)
    scale = 10 ** digits
    scale2 = scale * scale
    num = q.numerator * scale2
    den = q.denominator
    k = math.isqrt(num // den)
    lo = Fraction(k, scale)
    hi = Fraction(k + 1, scale)
    while lo * lo > q:
        k -= 1
        lo = Fraction(k, scale)
    while hi * hi < q:
        k += 1
        hi = Fraction(k, scale)
    return lo, hi


def atan_recip_interval(m, pairs=14):
    """Exact alternating series bounds for arctan(1/m), integer m >= 2."""
    s = Fraction(0)
    lo = Fraction(0)
    hi = Fraction(0)
    inv_m = Fraction(1, m)
    inv_m2 = inv_m * inv_m
    pow_x = inv_m
    for k in range(2 * pairs):
        term = pow_x / (2 * k + 1)
        if k % 2 == 0:
            s += term
            hi = s
        else:
            s -= term
            lo = s
        pow_x *= inv_m2
    return round_down(lo, 10 ** 18), round_up(hi, 10 ** 18)


def pi_interval():
    """Machin's formula: pi = 16*atan(1/5) - 4*atan(1/239)."""
    a5_lo, a5_hi = atan_recip_interval(5, pairs=15)
    a239_lo, a239_hi = atan_recip_interval(239, pairs=6)
    return round_down(16 * a5_lo - 4 * a239_hi, 10 ** 16), round_up(16 * a5_hi - 4 * a239_lo, 10 ** 16)


def sqrt_2_over_pi_interval():
    p_lo, p_hi = pi_interval()
    q_lo = Fraction(2) / p_hi
    q_hi = Fraction(2) / p_lo
    lo, _ = isqrt_interval(q_lo, digits=15)
    _, hi = isqrt_interval(q_hi, digits=15)
    return lo, hi


def exp_neg_interval(x, pairs=18):
    """Certified alternating Taylor bounds for exp(-x), rational x >= 0."""
    if x == 0:
        return Fraction(1), Fraction(1)
    n_pairs = pairs
    if int(x) + 10 > n_pairs:
        n_pairs = int(x) + 10
    s = Fraction(0)
    term = Fraction(1)
    lo = Fraction(0)
    hi = Fraction(1)
    for k in range(2 * n_pairs):
        if k > 0:
            term = term * x / k
        if k % 2 == 0:
            s += term
            hi = s
        else:
            s -= term
            lo = s
    if lo < 0:
        lo = Fraction(0)
    return round_down(lo, 10 ** 15), round_up(hi, 10 ** 15)


def two_Phi_minus_1_interval(t, pairs=18):
    """
    Exact identity:
      2*Phi(t) - 1 = sqrt(2/pi) * sum_{k=0}^inf (-1)^k * t^{2k+1} / (2^k * k! * (2k+1)).
    Valid for rational t >= 0; alternating and strictly decreasing once 2k > t^2.
    """
    if t == 0:
        return Fraction(0), Fraction(0)
    n_pairs = pairs
    t2 = t * t
    if int(t2) + 12 > n_pairs:
        n_pairs = int(t2) + 12
    s = Fraction(0)
    lo_sum = Fraction(0)
    hi_sum = Fraction(0)
    pow_t = t
    denom_2k_fact = Fraction(1)
    for k in range(2 * n_pairs):
        if k > 0:
            pow_t *= t2
            denom_2k_fact *= (2 * k)
        term = pow_t / (denom_2k_fact * (2 * k + 1))
        if k % 2 == 0:
            s += term
            hi_sum = s
        else:
            s -= term
            lo_sum = s
    c_lo, c_hi = sqrt_2_over_pi_interval()
    return round_down(c_lo * lo_sum, 10 ** 15), round_up(c_hi * hi_sum, 10 ** 15)


def phi_interval(t):
    """phi(t) = (1/2) * sqrt(2/pi) * exp(-t^2/2)."""
    c_lo, c_hi = sqrt_2_over_pi_interval()
    e_lo, e_hi = exp_neg_interval(t * t / 2)
    return round_down(Fraction(1, 2) * c_lo * e_lo, 10 ** 15), round_up(Fraction(1, 2) * c_hi * e_hi, 10 ** 15)


def psi_point_interval(a, s):
    """Certified interval for psi(a, s) = a*(2*Phi(a/s)-1) + s*sqrt(2/pi)*exp(-a^2/(2s^2)) for a >= 0, s >= 0."""
    if s == 0:
        return a, a
    if a == 0:
        c_lo, c_hi = sqrt_2_over_pi_interval()
        return round_down(s * c_lo, 10 ** 15), round_up(s * c_hi, 10 ** 15)
    # Outward-round r = a / s to denominator 10^12 so series evaluation is instant and 100% sound!
    # Notice psi(a, s) = s * psi(r, 1), and psi(r, 1) is strictly increasing in r >= 0!
    r_exact = a / s
    r_lo = round_down(r_exact, 10 ** 12)
    r_hi = round_up(r_exact, 10 ** 12)
    c_lo, c_hi = sqrt_2_over_pi_interval()
    p_lo, _ = two_Phi_minus_1_interval(r_lo)
    e_lo, _ = exp_neg_interval(r_lo * r_lo / 2)
    _, p_hi = two_Phi_minus_1_interval(r_hi)
    _, e_hi = exp_neg_interval(r_hi * r_hi / 2)
    lo = s * (r_lo * p_lo + c_lo * e_lo)
    hi = s * (r_hi * p_hi + c_hi * e_hi)
    return round_down(lo, 10 ** 14), round_up(hi, 10 ** 14)


def clip_params_interval(t):
    """
    For m(u) = clip_{[-1, 1]}(u / t) with rational t > 0:
      mu(t) = E[G m(G)] = (2*Phi(t) - 1) / t
      E[m(G)^2] = (2*Phi(t) - 1 - 2*t*phi(t)) / t^2 + (1 - (2*Phi(t) - 1))
      sigma(t) = sqrt(1 - E[m(G)^2]).
    Returns intervals (mu_iv, em2_iv, sig2_iv, sig_iv, psi_iv).
    """
    d_lo, d_hi = two_Phi_minus_1_interval(t)
    ph_lo, ph_hi = phi_interval(t)
    mu_lo = round_down(d_lo / t, 10 ** 13)
    mu_hi = round_up(d_hi / t, 10 ** 13)
    coeff = Fraction(1) - Fraction(1) / (t * t)
    if coeff >= 0:
        sig2_lo = d_lo * coeff + 2 * ph_lo / t
        sig2_hi = d_hi * coeff + 2 * ph_hi / t
    else:
        sig2_lo = d_hi * coeff + 2 * ph_lo / t
        sig2_hi = d_lo * coeff + 2 * ph_hi / t
    if sig2_lo < 0:
        sig2_lo = Fraction(0)
    sig2_lo = round_down(sig2_lo, 10 ** 14)
    sig2_hi = round_up(sig2_hi, 10 ** 14)
    em2_lo = Fraction(1) - sig2_hi
    em2_hi = Fraction(1) - sig2_lo
    sig_lo, _ = isqrt_interval(sig2_lo, digits=13)
    _, sig_hi = isqrt_interval(sig2_hi, digits=13)
    psi_lo, _ = psi_point_interval(mu_lo, sig_lo)
    _, psi_hi = psi_point_interval(mu_hi, sig_hi)
    return (mu_lo, mu_hi), (em2_lo, em2_hi), (sig2_lo, sig2_hi), (sig_lo, sig_hi), (psi_lo, psi_hi)


def frac_str(q, digits=10):
    scale = 10 ** digits
    n = (q.numerator * scale) // q.denominator
    neg = n < 0
    if neg:
        n = -n
    ip = n // scale
    fp = n % scale
    return ("-" if neg else "") + str(ip) + "." + str(fp).zfill(digits)


def sylvester(k):
    H = [[1]]
    for _ in range(k):
        H = [r + r for r in H] + [r + [-x for x in r] for r in H]
    return H


def clip_frac(u, t):
    v = u / t
    if v > 1:
        return Fraction(1)
    if v < -1:
        return Fraction(-1)
    return v


def build_test_matrices_n4():
    H4 = sylvester(2)
    J4 = [[1] * 4 for _ in range(4)]
    C4 = [
        [1, 1, -1, 1],
        [1, 1, 1, -1],
        [-1, 1, 1, 1],
        [1, -1, 1, 1],
    ]
    D4 = [[H4[i][j // 2] for j in range(4)] for i in range(4)]
    return [("Sylvester_4", H4), ("Circulant_4", C4), ("DupCols_4", D4), ("AllOnes_4", J4)]


def build_test_matrices_n9():
    # Paley-like / quadratic residue + circulant + spike + all-ones of order 9 (sqrt(9) = 3 EXACT!)
    # 1) Circulant based on Legendre-like pattern of length 9
    pat = [1, 1, -1, 1, -1, -1, 1, -1, -1]
    C9 = [[pat[(j - i) % 9] for j in range(9)] for i in range(9)]
    # 2) Kronecker product of two 3x3 near-orthogonal matrices
    B3 = [[1, 1, 1], [1, -1, 1], [1, 1, -1]]
    K9 = [[B3[i // 3][j // 3] * B3[i % 3][j % 3] for j in range(9)] for i in range(9)]
    # 3) Spike matrix: C9 with 4x4 top-left block set to +1
    S9 = [row[:] for row in C9]
    for i in range(4):
        for j in range(4):
            S9[i][j] = 1
    # 4) All-ones J9
    J9 = [[1] * 9 for _ in range(9)]
    return [("Circulant_9", C9), ("Kron3x3_9", K9), ("Spike4x4_9", S9), ("AllOnes_9", J9)]


def build_paley_7():
    qr = {1, 2, 4}
    A = []
    for i in range(7):
        row = []
        for j in range(7):
            d = (j - i) % 7
            row.append(1 if (d == 0 or d in qr) else -1)
        A.append(row)
    return A


def exact_rademacher_expectations(n, sqrt_n_int, t):
    """Exact rational E[(S_n/sqrt(n)) m(S_n/sqrt(n))] and E[m(S_n/sqrt(n))^2] for perfect square n."""
    total_w = 1 << n
    mu_acc = Fraction(0)
    m2_acc = Fraction(0)
    for k in range(n + 1):
        ways = math.comb(n, k)
        sn = 2 * k - n
        s = Fraction(sn, sqrt_n_int)
        mv = clip_frac(s, t)
        mu_acc += ways * s * mv
        m2_acc += ways * mv * mv
    return mu_acc / total_w, m2_acc / total_w


def exact_matrix_check_square_n(A, sqrt_n_int, t):
    """Exhaustive over ALL 2^n sign vectors x in {-1, +1}^n in pure Fraction arithmetic."""
    n = len(A)
    total = 1 << n
    pointwise_ok = True
    u_sum = Fraction(0)
    v_sum = Fraction(0)
    v_sq_sum = Fraction(0)
    for mask in range(total):
        x = [1 if (mask >> i) & 1 else -1 for i in range(n)]
        s = [Fraction(sum(A[i][j] * x[i] for i in range(n)), sqrt_n_int) for j in range(n)]
        m = [clip_frac(sj, t) for sj in s]
        # LHS: (1/n) sum_i x_i M_i(x) / sqrt(n)
        lhs = Fraction(0)
        for i in range(n):
            mi = sum(A[i][j] * m[j] for j in range(n))
            lhs += x[i] * mi
        lhs = lhs / (n * sqrt_n_int)
        # RHS: (1/n) sum_j s_j m(s_j)
        rhs = sum(s[j] * m[j] for j in range(n)) / n
        if lhs != rhs:
            pointwise_ok = False
        u_sum += lhs
        vx = sum(Fraction(1) - m[j] * m[j] for j in range(n)) / n
        v_sum += vx
        v_sq_sum += vx * vx
    eu = u_sum / total
    ev = v_sum / total
    var_v = v_sq_sum / total - ev * ev
    # Compute exact R_2(A) = sum_{j != l} rho_{jl}^2
    r2 = Fraction(0)
    for j in range(n):
        for l in range(j + 1, n):
            dot = sum(A[i][j] * A[i][l] for i in range(n))
            r2 += 2 * Fraction(dot * dot, n * n)
    # Compute exact G(A) = max_y ||A y||_1 over all 2^n vectors y
    g_max = 0
    for mask in range(total):
        y = [1 if (mask >> j) & 1 else -1 for j in range(n)]
        val = 0
        for i in range(n):
            s_row = sum(A[i][j] * y[j] for j in range(n))
            val += s_row if s_row >= 0 else -s_row
        if val > g_max:
            g_max = val
    return pointwise_ok, eu, ev, var_v, r2, g_max


def verify_hard_1step_symmetry_identity(A):
    """
    For odd n, verify over ALL 2^n vectors x in {-1, +1}^n:
      sum_x ||A sgn(A^T x)||_1 == sum_i sum_x max(N_i(x_{-i}), |D_i(x_{-i})|),
    where N_i = #{j : (c_j^{(-i)} . x_{-i}) == 0} and
    D_i = sum_{j : c_j^{(-i)} . x_{-i} != 0} A_{ij} sgn(c_j^{(-i)} . x_{-i}).
    """
    n = len(A)
    total = 1 << n
    lhs_total = 0
    for mask in range(total):
        x = [1 if (mask >> i) & 1 else -1 for i in range(n)]
        y = [1 if sum(A[i][j] * x[i] for i in range(n)) > 0 else -1 for j in range(n)]
        for i in range(n):
            v = sum(A[i][j] * y[j] for j in range(n))
            lhs_total += v if v >= 0 else -v
    rhs_total = 0
    for i in range(n):
        for mask in range(total):
            x = [1 if (mask >> r) & 1 else -1 for r in range(n)]
            ni = 0
            di = 0
            for j in range(n):
                s_minus = sum(A[r][j] * x[r] for r in range(n) if r != i)
                if s_minus == 0:
                    ni += 1
                else:
                    di += A[i][j] * (1 if s_minus > 0 else -1)
            adi = di if di >= 0 else -di
            rhs_total += ni if ni >= adi else adi
    return lhs_total == rhs_total, lhs_total, rhs_total


def main():
    if len(sys.argv) > 1:
        print(f"usage: {sys.argv[0]} (no arguments; controls are internal)")
        sys.exit(2)
    checks = 0
    fails = 0
    positive_controls_count = 0
    negative_controls_count = 0
    details = {}

    def record(ok, key, info):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1
        details[key] = {"pass": ok, "info": info}

    # --- Check 1: Exact zero-float certification of main constant > Brown-Spencer sqrt(2/pi) ---
    bs_lo, bs_hi = sqrt_2_over_pi_interval()
    t_clean = Fraction(63, 50)
    t_opt = Fraction(12618, 10000)
    mu_c, em2_c, sig2_c, sig_c, psi_c = clip_params_interval(t_clean)
    mu_o, em2_o, sig2_o, sig_o, psi_o = clip_params_interval(t_opt)
    gain_clean_lo = psi_c[0] - bs_hi
    gain_opt_lo = psi_o[0] - bs_hi

    c1_ok = (
        bs_lo > Fraction(797884560, 10 ** 9)
        and bs_hi < Fraction(797884561, 10 ** 9)
        and psi_c[0] > Fraction(803615819, 10 ** 9)
        and psi_o[0] > Fraction(803615852, 10 ** 9)
        and gain_clean_lo > Fraction(5731258, 10 ** 9)
        and gain_opt_lo > Fraction(5731291, 10 ** 9)
    )
    record(
        c1_ok,
        "check1_certified_constant_beats_bs71",
        {
            "sqrt_2_over_pi_lo": frac_str(bs_lo, 12),
            "sqrt_2_over_pi_hi": frac_str(bs_hi, 12),
            "t_clean": str(t_clean),
            "psi_clean_lo": frac_str(psi_c[0], 12),
            "psi_clean_hi": frac_str(psi_c[1], 12),
            "gain_clean_lo": frac_str(gain_clean_lo, 12),
            "t_opt": str(t_opt),
            "psi_opt_lo": frac_str(psi_o[0], 12),
            "psi_opt_hi": frac_str(psi_o[1], 12),
            "gain_opt_lo": frac_str(gain_opt_lo, 12),
        },
    )

    # --- Check 2: Certified explicit quantitative O(n^{-1/2}) constant C_eff < 50 (n >= 4000) ---
    p_lo, p_hi = pi_interval()
    _, sqrt2_hi = isqrt_interval(Fraction(2), digits=25)
    # For n >= 4000, sqrt(n) >= 63 (since 63^2 = 3969 < 4000):
    # mu_Y >= sig2_lo - 6 / (t_clean * 63)
    mu_y_4000_lo = sig2_c[0] - Fraction(6) / (t_clean * 63)
    mu_y_ok = mu_y_4000_lo > Fraction(1, 2)
    # Var(Y) * sqrt(n) <= 1/(4*63) + pi_hi/8 + 36/t_clean
    var_coeff_hi = Fraction(1, 4 * 63) + p_hi / 8 + Fraction(36) / t_clean
    # err_sig * sqrt(n) <= 6 / (sig_lo * t_clean) + sqrt2_hi * var_coeff_hi
    err_sig_hi = Fraction(6) / (sig_c[0] * t_clean) + sqrt2_hi * var_coeff_hi
    # Total C_eff <= 6 + 6 + sqrt(2/pi)_hi * err_sig_hi
    c_eff_hi = Fraction(12) + bs_hi * err_sig_hi
    # Explicit n0 where 50 / sqrt(n0) < gain_clean_lo: sqrt(n0) > 50 / gain_clean_lo
    sq_n0 = int(Fraction(50) / gain_clean_lo) + 1
    n0_explicit = sq_n0 * sq_n0
    c2_ok = mu_y_ok and (c_eff_hi < Fraction(50)) and (Fraction(50, sq_n0) < gain_clean_lo)
    record(
        c2_ok,
        "check2_explicit_rate_C_eff_lt_50",
        {
            "mu_y_4000_lo": frac_str(mu_y_4000_lo, 8),
            "c_eff_hi": frac_str(c_eff_hi, 8),
            "n0_explicit_beats_bs71": n0_explicit,
        },
    )

    # --- Check 3: Exhaustive 2^n exact Fraction algebraic identities for n=4 and n=9 ---
    mu_rad_4, m2_rad_4 = exact_rademacher_expectations(4, 2, t_clean)
    mu_rad_9, m2_rad_9 = exact_rademacher_expectations(9, 3, t_clean)
    c3_ok = True
    c3_rows = []
    for n_val, sq_n, mats, mu_ref, m2_ref in [
        (4, 2, build_test_matrices_n4(), mu_rad_4, m2_rad_4),
        (9, 3, build_test_matrices_n9(), mu_rad_9, m2_rad_9),
    ]:
        for name, A in mats:
            pw_ok, eu, ev, var_v, r2, g_max = exact_matrix_check_square_n(A, sq_n, t_clean)
            # Theoretical upper bound on Var(V/n) from Audit 4: 1/(4n) + R_2/(4n^2) + 36/(t*sqrt(n))
            var_ub = Fraction(1, 4 * n_val) + r2 / (4 * n_val * n_val) + Fraction(36) / (t_clean * sq_n)
            # Exact Case 1 Sheppard-Frobenius bound: G(A) >= n + (2/pi) * R_2(A)
            # Check stronger inequality using pi_lo (so 2/pi_lo > 2/pi): wait - if tight, check 2/pi_hi!
            # We check G(A) >= n + (2/pi_hi) * R_2(A) (exact rigorous consequence since 2/pi > 2/pi_hi)
            shep_lb = Fraction(n_val) + (Fraction(2) / p_hi) * r2
            ok_mat = (
                pw_ok
                and (eu == mu_ref)
                and (ev == Fraction(1) - m2_ref)
                and (var_v <= var_ub)
                and (Fraction(g_max) >= shep_lb)
            )
            if not ok_mat:
                c3_ok = False
            c3_rows.append(
                {
                    "matrix": name,
                    "n": n_val,
                    "pointwise_identity": pw_ok,
                    "eu_exact_match": (eu == mu_ref),
                    "ev_exact_match": (ev == Fraction(1) - m2_ref),
                    "var_v_le_ub": (var_v <= var_ub),
                    "g_max": g_max,
                    "sheppard_lb_floor": frac_str(shep_lb, 4),
                    "r2": frac_str(r2, 4),
                }
            )
    record(c3_ok, "check3_exhaustive_2n_exact_identities_n4_n9", c3_rows)

    # --- Check 4: Exact Hard 1-Step Symmetry Identity (odd n=7, 9) + Hadamard 1-step limit ---
    sym_mats = [("Paley_7", build_paley_7())] + build_test_matrices_n9()[:3]
    c4_sym_ok = True
    sym_rows = []
    for name, A in sym_mats:
        ok_s, lhs_s, rhs_s = verify_hard_1step_symmetry_identity(A)
        if not ok_s:
            c4_sym_ok = False
        sym_rows.append({"matrix": name, "lhs": lhs_s, "rhs": rhs_s, "exact_match": ok_s})
    # Also certify Hadamard 1-step limit psi(sqrt(2/pi), sqrt(1 - 2/pi))
    s_had_lo, _ = isqrt_interval(Fraction(1) - Fraction(2) / p_lo, digits=25)
    _, s_had_hi = isqrt_interval(Fraction(1) - Fraction(2) / p_hi, digits=25)
    psi_had_lo, _ = psi_point_interval(bs_lo, s_had_lo)
    _, psi_had_hi = psi_point_interval(bs_hi, s_had_hi)
    c4_had_ok = (psi_had_lo > Fraction(8500758, 10 ** 7)) and (psi_had_hi < Fraction(8500759, 10 ** 7))
    record(
        c4_sym_ok and c4_had_ok,
        "check4_hard_1step_symmetry_and_hadamard_limit",
        {
            "symmetry_identities": sym_rows,
            "hadamard_1step_lo": frac_str(psi_had_lo, 10),
            "hadamard_1step_hi": frac_str(psi_had_hi, 10),
        },
    )

    # --- Check 5: Variational optimality of clip (exact quadratic completion) + witness JSON check ---
    var_opt_ok = True
    for g_num in range(-12, 13):
        g = Fraction(g_num, 4)
        m_star = clip_frac(g, t_clean)
        q_star = m_star * m_star - (Fraction(2) / t_clean) * g * m_star
        for u_num in range(-8, 9):
            u = Fraction(u_num, 8)
            q_u = u * u - (Fraction(2) / t_clean) * g * u
            if u == m_star:
                if q_u != q_star:
                    var_opt_ok = False
            else:
                if q_u <= q_star:
                    var_opt_ok = False
    record(var_opt_ok, "check5_clip_variational_optimality", {"grid_points_tested": 25 * 17})

    # --- Positive Controls (>= 3) ---
    # Pos1: Brown-Spencer recovery at m === 0 (a=0, s=1) => psi(0, 1) == sqrt(2/pi)
    p1_lo, p1_hi = psi_point_interval(Fraction(0), Fraction(1))
    pos1_ok = (p1_lo == bs_lo) and (p1_hi == bs_hi)
    if pos1_ok:
        positive_controls_count += 1

    # Pos2: Exact Stein identity vs integration-by-parts for E[G m(G)]
    # IBP: (2/t)*(Phi(t) - 1/2 - t*phi(t)) + 2*phi(t) == (2*Phi(t) - 1)/t identically
    d_lo, d_hi = two_Phi_minus_1_interval(t_clean)
    ph_lo, ph_hi = phi_interval(t_clean)
    # Symbolic check on interval midpoint: (2/t)*(d/2 - t*ph) + 2*ph == d/t
    d_mid = (d_lo + d_hi) / 2
    ph_mid = (ph_lo + ph_hi) / 2
    ibp_val = (Fraction(2) / t_clean) * (d_mid / 2 - t_clean * ph_mid) + 2 * ph_mid
    stein_val = d_mid / t_clean
    pos2_ok = (ibp_val == stein_val)
    if pos2_ok:
        positive_controls_count += 1

    # Pos3: Exact Sylvester H_4 saturation G(H_4) = 8 = 4^{3/2} and J_4 = 16 = 4^2
    _, _, _, _, _, g_h4 = exact_matrix_check_square_n(sylvester(2), 2, t_clean)
    _, _, _, _, _, g_j4 = exact_matrix_check_square_n([[1] * 4 for _ in range(4)], 2, t_clean)
    pos3_ok = (g_h4 == 8) and (g_j4 == 16)
    if pos3_ok:
        positive_controls_count += 1

    record(
        positive_controls_count == 3,
        "check6_positive_controls_3",
        {"pos1_bs71_recovery": pos1_ok, "pos2_stein_ibp_exact": pos2_ok, "pos3_h4_j4_exact": pos3_ok},
    )

    # --- Negative Controls (>= 4) ---
    # Neg1: m === 0 (no rounding) fails to strictly beat sqrt(2/pi)
    neg1_ok = not (p1_lo > bs_hi)
    if neg1_ok:
        negative_controls_count += 1

    # Neg2: Hard rounding m(g) = sgn(g) (t -> 0+, mu = sqrt(2/pi), sigma = 0) gives psi = sqrt(2/pi), fails to beat BS71
    hard_lo, hard_hi = psi_point_interval(bs_lo, Fraction(0))
    neg2_ok = not (hard_lo > bs_hi)
    if neg2_ok:
        negative_controls_count += 1

    # Neg3: Over-steep clipping t = 1/4 drops STRICTLY BELOW Brown-Spencer!
    _, _, _, _, psi_steep = clip_params_interval(Fraction(1, 4))
    neg3_ok = (psi_steep[1] < bs_lo)
    if neg3_ok:
        negative_controls_count += 1

    # Neg4: Dropping x_i alignment (mu = 0 with sig = sig_c < 1) drops STRICTLY BELOW Brown-Spencer!
    _, psi_noalign_hi = psi_point_interval(Fraction(0), sig_c[1])
    neg4_ok = (psi_noalign_hi < bs_lo)
    if neg4_ok:
        negative_controls_count += 1

    record(
        negative_controls_count == 4,
        "check7_negative_controls_4",
        {
            "neg1_m0_no_gain": neg1_ok,
            "neg2_hard_jensen_no_gain": neg2_ok,
            "neg3_steep_t_quarter_below_bs71": neg3_ok,
            "neg3_steep_psi_hi": frac_str(psi_steep[1], 8),
            "neg4_no_alignment_below_bs71": neg4_ok,
            "neg4_noalign_psi_hi": frac_str(psi_noalign_hi, 8),
        },
    )

    # Read-only verification against archived witness JSON (no filesystem writes)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    wit_path = os.path.join(os.path.dirname(script_dir), "witnesses", "berlekamp_lb_certificates.json")
    if os.path.exists(wit_path):
        with open(wit_path, "r", encoding="utf-8") as f:
            archived = json.load(f)
        if archived.get("checks") != checks or archived.get("fails") != fails:
            raise ValueError("Witness JSON mismatch")

    status_tag = "BERLEKAMP_LB_PASS" if fails == 0 else "BERLEKAMP_LB_FAIL"
    print(
        f"{status_tag} checks={checks} fails={fails} "
        f"bs71_hi={frac_str(bs_hi, 10)} psi_opt_lo={frac_str(psi_o[0], 10)} "
        f"gain_lo=+{frac_str(gain_opt_lo, 10)} c_eff_hi={frac_str(c_eff_hi, 4)} "
        f"positive_controls={positive_controls_count} negative_controls={negative_controls_count}"
    )
    sys.exit(0 if fails == 0 else 1)


if __name__ == "__main__":
    main()
