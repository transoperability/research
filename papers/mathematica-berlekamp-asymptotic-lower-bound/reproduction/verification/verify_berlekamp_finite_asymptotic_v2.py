#!/usr/bin/env python3
"""
Pure-rational verifier for the separated asymptotic bound, finite-order
error budget, small-threshold non-monotonicity, and exact 8725^2 crossover in:
  Soft rounding raises the Brown-Spencer lower bound for the Gale-Berlekamp switching game.

Uses only Python standard library exact arithmetic (no floats, no assert).
Run with:
  python3 -I -B verification/verify_berlekamp_finite_asymptotic_v2.py
  python3 -I -B -O verification/verify_berlekamp_finite_asymptotic_v2.py
"""
import math
import sys
from fractions import Fraction


# Inlined pure-stdlib interval helpers (self-contained; no sibling import)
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


def frac_str_up(q, digits=10):
    """Outward (ceiling) decimal formatting for nonnegative rational upper bounds."""
    scale = 10 ** digits
    num = q.numerator * scale
    den = q.denominator
    n = (num + den - 1) // den
    neg = n < 0
    if neg:
        n = -n
    ip = n // scale
    fp = n % scale
    return ("-" if neg else "") + str(ip) + "." + str(fp).zfill(digits)


def main():
    if len(sys.argv) > 1:
        print(f"usage: {sys.argv[0]} (no arguments; controls are internal)")
        sys.exit(2)
    checks = 0
    fails = 0

    def record(ok, label):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1
            print(f"FAIL: {label}")

    pi_lo, pi_hi = pi_interval()
    bs_lo, bs_hi = isqrt_interval(Fraction(2) / pi_hi)[0], isqrt_interval(Fraction(2) / pi_lo)[1]
    sqrt2_lo, sqrt2_hi = isqrt_interval(Fraction(2))

    # 1. Why soft rounding beats hard rounding only at moderate threshold t:
    #    At t = 1/2, psi(mu(1/2), sigma(1/2)) < sqrt(2/pi) (alignment loss dominates).
    #    At t = 63/50 and t = 6309/5000, psi(mu(t), sigma(t)) > sqrt(2/pi).
    _, _, sig2_half, sig_half, psi_half = clip_params_interval(Fraction(1, 2))
    _, _, sig2_c, sig_c, psi_c = clip_params_interval(Fraction(63, 50))
    _, _, sig2_o, sig_o, psi_o = clip_params_interval(Fraction(6309, 5000))

    record(psi_half[1] < bs_lo, "t_half_below_brown_spencer")
    record(psi_c[0] > bs_hi, "t_63_50_above_brown_spencer")
    record(psi_o[0] > bs_hi + Fraction(57312918, 10 ** 10), "asymptotic_gain_at_6309_5000")

    # 2. Separated finite-order error budget at t = 63/50, n >= 4000:
    #    (i)   Row-wise Stein error: 6 / sqrt(n)
    #    (ii)  First-moment alignment error: 6 / sqrt(n)
    #    (iii) Variance expectation shift: sqrt(2/pi) * 6 / (t * sigma(t)) / sqrt(n)
    #    (iv)  Variance concentration (n >= 4000 => mu_Y > 1/2): sqrt(2/pi) * sqrt(2) * (1/(4*sqrt(4000)) + pi/8 + 36/t) / sqrt(n)
    t_clean = Fraction(63, 50)
    mu_y_lo = sig_c[0] * sig_c[0] - Fraction(6) / (t_clean * isqrt_interval(Fraction(4000))[0])
    record(mu_y_lo > Fraction(1, 2), "mu_y_gt_half_at_n4000")

    err_rows = Fraction(6)
    err_align = Fraction(6)
    err_var_mean_hi = bs_hi * Fraction(6) / (t_clean * sig_c[0])
    sqrt4000_lo = isqrt_interval(Fraction(4000))[0]
    err_var_conc_hi = bs_hi * sqrt2_hi * (
        Fraction(1) / (Fraction(4) * sqrt4000_lo) + pi_hi / Fraction(8) + Fraction(36) / t_clean
    )
    c_total_hi = err_rows + err_align + err_var_mean_hi + err_var_conc_hi

    record(err_var_mean_hi < Fraction(5), "error_term_3_lt_5")
    record(err_var_conc_hi < Fraction(33), "error_term_4_lt_33")
    record(c_total_hi < Fraction(4967782, 100000), "c_total_lt_49_67782")
    record(c_total_hi < Fraction(4968, 100), "c_total_lt_49_68")
    record(c_total_hi < Fraction(50), "c_total_lt_50")

    # 3. Exact 8725^2 = 76,125,625 crossover check for 0.8036158195 - 50/sqrt(n) > sqrt(2/pi)
    c_0 = Fraction(8036158195, 10 ** 10)
    record(psi_c[0] > c_0, "psi_63_50_gt_0_8036158195")
    record(psi_c[0] > Fraction(803615819504, 10 ** 12), "psi_63_50_gt_0_803615819504")
    record(psi_o[0] > Fraction(803615852681, 10 ** 12), "psi_6309_5000_gt_0_803615852681")

    n_pass = 8725 * 8725
    n_fail = 8724 * 8724
    record(n_pass == 76125625, "exact_square_8725")
    record(c_0 - Fraction(50, 8725) > bs_hi, "crossover_passes_at_8725_sq")
    record(c_0 - Fraction(50, 8724) < bs_lo, "crossover_fails_at_8724_sq")

    # 4. Also check 49.68/sqrt(n) crossover at 8669^2
    record(c_0 - Fraction(4968, 100) / Fraction(8669) > bs_hi, "tighter_crossover_8669_sq")
    record(c_0 - Fraction(4968, 100) / Fraction(8668) < bs_lo, "tighter_crossover_fails_8668_sq")

    status = "BERLEKAMP_V2_PASS" if fails == 0 else "BERLEKAMP_V2_FAIL"
    print(
        f"{status} checks={checks} fails={fails} "
        f"c_hi={frac_str_up(c_total_hi, 5)} "
        f"err3_hi={frac_str_up(err_var_mean_hi, 4)} err4_hi={frac_str_up(err_var_conc_hi, 4)} "
        f"n_cross={n_pass}"
    )
    sys.exit(0 if fails == 0 else 1)


if __name__ == "__main__":
    main()
