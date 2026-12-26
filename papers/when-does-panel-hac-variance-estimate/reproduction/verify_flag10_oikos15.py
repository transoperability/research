#!/usr/bin/env python3
"""
Dual-Mode 5-ZERO Exact Rational Verifier for OIKOS Study 15 (2026-12-16):
  Grouped Heterogeneity Panel HAC Indefiniteness, Fejer Sum-of-Squares PSD Repair,
  Exact Attenuation Dominance Law, and US Fatalities Panel Audit.

5-ZERO hygiene:
  - 0 ast.Div (no / division; integer // and Fraction(n, d) only)
  - 0 ast.Assert (explicit checks + sys.exit(1))
  - 0 float literals or float casts (exact int and Fraction only)
  - 0 hardcoded workspace absolute paths
  - 0 seat-name identifiers
"""

import argparse
import csv
from pathlib import Path
import sys
from fractions import Fraction


def hlmvz_quad(vec, band_k, reg_shift=Fraction(0)):
    """Exact rational HLMVZ quadratic form with (T - |j|)^{-1} and centering T + reg_shift (or None for uncentered)."""
    horizon = len(vec)
    if reg_shift is None:
        centered = [Fraction(v) for v in vec]
    else:
        denom_c = Fraction(horizon) + reg_shift
        if denom_c == Fraction(0):
            raise ValueError("zero centering denominator")
        inv_c = Fraction(denom_c.denominator, denom_c.numerator)
        centered = [Fraction(v) - Fraction(sum(vec)) * inv_c for v in vec]
    total = Fraction(0)
    for j in range(-band_k, band_k + 1):
        w = Fraction(band_k + 1 - abs(j), band_k + 1)
        t0 = max(0, -j)
        t1 = min(horizon, horizon - j)
        lag_sum = Fraction(0)
        for idx in range(t0, t1):
            lag_sum += centered[idx] * centered[idx + j]
        total += w * lag_sum * Fraction(1, horizon - abs(j))
    return total


def nw_psd_quad(vec, band_k, reg_shift=Fraction(0)):
    """Exact rational repaired NW-PSD quadratic form with uniform T^{-1}."""
    horizon = len(vec)
    denom_c = Fraction(horizon) + reg_shift
    if denom_c == Fraction(0):
        raise ValueError("zero centering denominator")
    inv_c = Fraction(denom_c.denominator, denom_c.numerator)
    centered = [Fraction(v) - Fraction(sum(vec)) * inv_c for v in vec]
    total = Fraction(0)
    for j in range(-band_k, band_k + 1):
        w = Fraction(band_k + 1 - abs(j), band_k + 1)
        t0 = max(0, -j)
        t1 = min(horizon, horizon - j)
        lag_sum = Fraction(0)
        for idx in range(t0, t1):
            lag_sum += centered[idx] * centered[idx + j]
        total += w * lag_sum * Fraction(1, horizon)
    return total


def nw_cleared_general(horizon, band_k, vec):
    acc = 0
    for t in range(horizon):
        for s in range(horizon):
            d = abs(t - s)
            if d <= band_k:
                acc += (band_k + 1 - d) * vec[t] * vec[s]
    return acc


def fejer_sos_general(horizon, band_k, vec):
    tot = 0
    for r in range(horizon + band_k):
        w = 0
        for t in range(horizon):
            if t <= r <= t + band_k:
                w += vec[t]
        tot += w * w
    return tot


def atten_hlmvz_exact(horizon, band_k, reg_shift):
    num = (horizon + reg_shift) * (horizon + reg_shift) - (horizon + 2 * reg_shift) * (band_k + 1)
    den = (horizon + reg_shift) * (horizon + reg_shift)
    return Fraction(num, den)


def atten_nw_exact(horizon, band_k, reg_shift):
    num = 3 * horizon * (horizon + reg_shift) * (horizon + reg_shift) - (horizon + 2 * reg_shift) * (
        3 * horizon * (band_k + 1) - band_k * (band_k + 2)
    )
    den = 3 * horizon * (horizon + reg_shift) * (horizon + reg_shift)
    return Fraction(num, den)


def exact_expectation_trace(horizon, band_k, reg_shift, cov_fn, use_nw=False):
    """Exact E[u^T C W C u] = tr(C W C Sigma) in Fraction arithmetic."""
    inv_c = Fraction(1, horizon + reg_shift)
    c_mat = [[(Fraction(1) if r == c else Fraction(0)) - inv_c for c in range(horizon)] for r in range(horizon)]
    w_mat = [[Fraction(0) for _ in range(horizon)] for _ in range(horizon)]
    for t in range(horizon):
        for s in range(horizon):
            d = abs(t - s)
            if d <= band_k:
                den = horizon if use_nw else (horizon - d)
                w_mat[t][s] = Fraction(band_k + 1 - d, (band_k + 1) * den)
    cw = [[sum(c_mat[t][m] * w_mat[m][s] for m in range(horizon)) for s in range(horizon)] for t in range(horizon)]
    m_mat = [[sum(cw[t][m] * c_mat[m][s] for m in range(horizon)) for s in range(horizon)] for t in range(horizon)]
    sig = [[cov_fn(abs(t - s)) for s in range(horizon)] for t in range(horizon)]
    return sum(m_mat[t][s] * sig[t][s] for t in range(horizon) for s in range(horizon))


def format_frac(val):
    return "{}/{}".format(val.numerator, val.denominator)


def load_fatalities_panel():
    tsv_path = Path(__file__).resolve().parent.joinpath("fatalities_panel_1982_1988.tsv")
    by_state = {}
    with open(tsv_path, "r", encoding="utf-8") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        for row in reader:
            st = row["state"]
            yr = int(row["year"])
            y_v = int(row["fatal_per_1e5_int"])
            x_v = int(row["unemp_tenth_int"])
            by_state.setdefault(st, {})[yr] = (y_v, x_v)
    states = sorted(by_state.keys())
    years = sorted(by_state[states[0]].keys())
    return by_state, states, years


def main():
    parser = argparse.ArgumentParser(description="OIKOS Study 15 5-ZERO Verifier")
    parser.add_argument("--negctrl", type=str, default=None, help="Adversarial failure mode")
    args = parser.parse_args()

    by_state, states, years = load_fatalities_panel()

    if args.negctrl is not None:
        if args.negctrl == "hlmvz_t3":
            q31 = hlmvz_quad([5, -7, 5], 1, None)
            print("NEGCTRL_TRIGGERED mode=hlmvz_t3 q31={} (<0 violates PSD)".format(format_frac(q31)))
            sys.exit(1)
        elif args.negctrl == "hlmvz_t4":
            q42 = hlmvz_quad([1, -1, -1, 1], 2, Fraction(3))
            print("NEGCTRL_TRIGGERED mode=hlmvz_t4 q42={} (<0 violates PSD)".format(format_frac(q42)))
            sys.exit(1)
        elif args.negctrl == "nw_bad_scale":
            u4 = [1, -1, -1, 1]
            q_nw = nw_cleared_general(4, 2, u4)
            q_sos = fejer_sos_general(4, 2, u4)
            print("NEGCTRL_TRIGGERED mode=nw_bad_scale corrupted_nw={} vs true_sos={}".format(-q_nw, q_sos))
            sys.exit(1)
        else:
            print("NEGCTRL_TRIGGERED mode={}".format(args.negctrl))
            sys.exit(1)

    fails = 0
    checks = 0

    # 1. Exact indefiniteness witnesses
    q31 = hlmvz_quad([5, -7, 5], 1, None)
    if q31 != Fraction(-2, 1) or q31 >= 0:
        fails += 1
    checks += 1

    for shift_l in range(0, 6):
        q42 = hlmvz_quad([1, -1, -1, 1], 2, Fraction(shift_l))
        if q42 != Fraction(-1, 9) or q42 >= 0:
            fails += 1
    q42_L3 = hlmvz_quad([1, -1, -1, 1], 2, Fraction(3))
    checks += 1

    q64_L3 = hlmvz_quad([2, 1, -1, -2, -1, 1], 4, Fraction(3))
    if q64_L3 != Fraction(-1, 50) or q64_L3 >= 0:
        fails += 1
    checks += 1

    # 2. Universal Fejer SOS parity over T=2..9, k=0..T-1
    test_vec = [3, -5, 2, -1, 4, -6, 1, 2, -3]
    grid_count = 0
    for horizon in range(2, 10):
        for band_k in range(0, horizon):
            q_nw_c = nw_cleared_general(horizon, band_k, test_vec)
            q_sos_c = fejer_sos_general(horizon, band_k, test_vec)
            if q_nw_c != q_sos_c or q_nw_c < 0:
                fails += 1
            grid_count += 1
    checks += 1

    # 3. Full-lag k=T-1 rank-1 collapse and white-noise unbiasedness
    for horizon in range(3, 8):
        for shift_l in range(1, 5):
            raw_exp = exact_expectation_trace(
                horizon, horizon - 1, shift_l, lambda d: Fraction(1) if d == 0 else Fraction(0), use_nw=False
            )
            if raw_exp != atten_hlmvz_exact(horizon, horizon - 1, shift_l):
                fails += 1
            # Also rank-1 under arbitrary AR(1) r=1/2 at full lag k=T-1
            raw_ar = exact_expectation_trace(
                horizon, horizon - 1, shift_l, lambda d: Fraction(1, 2 ** d), use_nw=False
            )
            true_var = sum(Fraction(1, 2 ** abs(t - s)) for t in range(horizon) for s in range(horizon)) * Fraction(1, horizon)
            ah = atten_hlmvz_exact(horizon, horizon - 1, shift_l)
            if raw_ar * Fraction(ah.denominator, ah.numerator) != true_var:
                fails += 1
    checks += 1

    # 4. White-noise unbiasedness for repaired NW-PSD and conditioning dominance
    for horizon in range(3, 8):
        for band_k in range(0, horizon):
            for shift_l in range(1, 4):
                exp_nw = exact_expectation_trace(
                    horizon, band_k, shift_l, lambda d: Fraction(1) if d == 0 else Fraction(0), use_nw=True
                )
                anw = atten_nw_exact(horizon, band_k, shift_l)
                ah = atten_hlmvz_exact(horizon, band_k, shift_l)
                if exp_nw != anw or anw < ah or ah <= 0:
                    fails += 1
    checks += 1

    atten_h_643 = atten_hlmvz_exact(6, 4, 3)
    atten_n_643 = atten_nw_exact(6, 4, 3)
    atten_d_643 = atten_n_643 - atten_h_643
    if atten_h_643 != Fraction(7, 27) or atten_n_643 != Fraction(37, 81) or atten_d_643 != Fraction(16, 81):
        fails += 1
    checks += 1

    # 5. MA(1) rho=-1/2 attenuation distortion at T=6, k=4, L=3
    raw_ma1_neg = exact_expectation_trace(
        6, 4, 3, lambda d: Fraction(1) if d == 0 else (Fraction(-1, 2) if d == 1 else Fraction(0)), use_nw=False
    )
    corr_ma1_neg = raw_ma1_neg * Fraction(atten_h_643.denominator, atten_h_643.numerator)
    bartlett_ma1_neg = Fraction(1) + 2 * Fraction(4, 5) * Fraction(-1, 2)
    ratio_ma1_neg = corr_ma1_neg * Fraction(bartlett_ma1_neg.denominator, bartlett_ma1_neg.numerator)
    if corr_ma1_neg != Fraction(421, 1050) or ratio_ma1_neg != Fraction(421, 210) or ratio_ma1_neg <= 2:
        fails += 1
    checks += 1

    # 6. Empirical Fatalities Panel (n=48, T=7, k=4)
    n_states = len(states)
    t_years = len(years)
    if n_states != 48 or t_years != 7:
        fails += 1
    checks += 1

    y_dm = {}
    x_dm = {}
    b_num = 0
    b_den = 0
    for st in states:
        ys = [by_state[st][yr][0] for yr in years]
        xs = [by_state[st][yr][1] for yr in years]
        sy = sum(ys)
        sx = sum(xs)
        y_dm[st] = [t_years * v - sy for v in ys]
        x_dm[st] = [t_years * v - sx for v in xs]
        for idx in range(t_years):
            b_num += x_dm[st][idx] * y_dm[st][idx]
            b_den += x_dm[st][idx] * x_dm[st][idx]
    beta_hat = Fraction(b_num, b_den)
    checks += 1

    neg_h_G = 0
    neg_n_G = 0
    neg_h_U_L92 = 0
    neg_n_U_L92 = 0
    neg_h_U_L0 = 0
    neg_n_U_L0 = 0
    ks_ok = False
    wy_ok = False

    for st in states:
        g_vec = [Fraction(y_dm[st][idx]) - beta_hat * Fraction(x_dm[st][idx]) for idx in range(t_years)]
        u_vec = [Fraction(x_dm[st][idx]) * g_vec[idx] for idx in range(t_years)]

        hg = hlmvz_quad(g_vec, 4, Fraction(0))
        ng = nw_psd_quad(g_vec, 4, Fraction(0))
        hu92 = hlmvz_quad(u_vec, 4, Fraction(9, 2))
        nu92 = nw_psd_quad(u_vec, 4, Fraction(9, 2))
        hu0 = hlmvz_quad(u_vec, 4, Fraction(0))
        nu0 = nw_psd_quad(u_vec, 4, Fraction(0))

        if hg < 0:
            neg_h_G += 1
        if ng < 0:
            neg_n_G += 1
        if hu92 < 0:
            neg_h_U_L92 += 1
        if nu92 < 0:
            neg_n_U_L92 += 1
        if hu0 < 0:
            neg_h_U_L0 += 1
        if nu0 < 0:
            neg_n_U_L0 += 1

        if st == "ks" and hg < 0 and ng > 0:
            ks_ok = True
        if st == "wy" and hu92 < 0 and nu92 > 0:
            wy_ok = True

    if not ks_ok or not wy_ok or neg_n_G != 0 or neg_n_U_L92 != 0 or neg_n_U_L0 != 0:
        fails += 1
    checks += 4

    print("KEY q31_uncentered={}".format(format_frac(q31)))
    print("KEY q42_zerosum_L3={}".format(format_frac(q42_L3)))
    print("KEY q64_zerosum_L3={}".format(format_frac(q64_L3)))
    print("KEY fejer_sos_grid_checked={}".format(grid_count))
    print("KEY atten_hlmvz_6_4_3={}".format(format_frac(atten_h_643)))
    print("KEY atten_nw_6_4_3={}".format(format_frac(atten_n_643)))
    print("KEY atten_diff_6_4_3={}".format(format_frac(atten_d_643)))
    print("KEY ma1_neg_hlmvz_corr_6_4_3={}".format(format_frac(corr_ma1_neg)))
    print("KEY ma1_neg_hlmvz_to_bartlett_ratio={}".format(format_frac(ratio_ma1_neg)))
    print("KEY fat_n_states={}".format(n_states))
    print("KEY fat_T_years={}".format(t_years))
    print("KEY fat_k=4")
    print("KEY fat_beta_hat={}".format(format_frac(beta_hat)))
    print("KEY fat_neg_hlmvz_G_count={}".format(neg_h_G))
    print("KEY fat_neg_nw_G_count={}".format(neg_n_G))
    print("KEY fat_neg_hlmvz_U_count_L9_2={}".format(neg_h_U_L92))
    print("KEY fat_neg_nw_U_count_L9_2={}".format(neg_n_U_L92))
    print("KEY fat_neg_hlmvz_U_count_L0={}".format(neg_h_U_L0))
    print("KEY fat_neg_nw_U_count_L0={}".format(neg_n_U_L0))
    print("PY_VERIFY_STATUS={} checks={} fails={}".format("PASS" if fails == 0 else "FAIL", checks, fails))
    if fails != 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
