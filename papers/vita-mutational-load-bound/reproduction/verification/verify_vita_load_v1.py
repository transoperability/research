#!/usr/bin/env python3
"""Independent verifier for `VITA-genome-functional-fraction-bound`.
Verifies:
1. Forensic 176-cell audit of Graur (2017/2019 Corrigendum PMC6836708) Table 1:
   proves g=6.114e9 misses 128/176 cells (up to 44.6%), while g=6.144e9 matches 176/176 (<=1.5%).
2. GSSE (2020 PMC7151545) Table 1 reproduction, exact Gaussian overshoot identity (4nu < z^2 s),
   and mutation-rate-independent crossover f_fin / f_ideal = 2*ln(W)/(z^2*s).
3. Exact Wright-Fisher diploid mutation-selection balance variance sigma^2(u, s, h):
   non-monotonicity and cube-root valley at h_* ~ (u/s)^(1/3).
4. Observed-load unification (Eory 2010 L_hat=0.99) & Rands (2014) 8.2% noncoding thresholds.
"""

from fractions import Fraction
import json
import math
import pathlib
import sys

GRAUR_COLS = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.50, 0.80, 1.00]
GRAUR_TABLE1_CORR = [
    (4.0e-10, [1.3, 1.6, 2.1, 2.7, 3.4, 4.4, 5.6, 7.1, 12.0, 51.0, 136.0]),
    (5.0e-10, [1.4, 1.8, 2.5, 3.4, 4.6, 6.3, 8.6, 12.0, 22.0, 136.0, 466.0]),
    (6.0e-10, [1.4, 2.1, 3.0, 4.4, 6.3, 9.1, 13.0, 19.0, 40.0, 364.0, 1.6e3]),
    (7.0e-10, [1.5, 2.4, 3.6, 5.6, 8.6, 13.0, 20.0, 31.0, 74.0, 974.0, 5.4e3]),
    (8.0e-10, [1.6, 2.7, 4.4, 7.1, 12.0, 19.0, 31.0, 51.0, 136.0, 2.6e3, 1.9e4]),
    (9.0e-10, [1.7, 3.0, 5.3, 9.1, 16.0, 28.0, 48.0, 83.0, 252.0, 7.0e3, 6.4e4]),
    (1.0e-09, [1.8, 3.4, 6.3, 12.0, 22.0, 40.0, 74.0, 136.0, 466.0, 1.9e4, 2.2e5]),
    (2.0e-09, [3.4, 12.0, 40.0, 136.0, 466.0, 1.6e3, 5.4e3, 1.9e4, 2.2e5, 3.5e8, 4.7e10]),
    (3.0e-09, [6.3, 40.0, 252.0, 1.6e3, 1.0e4, 6.4e4, 4.0e5, 2.5e6, 1.0e8, 6.4e12, 1.0e16]),
    (4.0e-09, [12.0, 136.0, 1.6e3, 1.9e4, 2.2e5, 2.5e6, 3.0e7, 3.5e8, 4.7e10, 1.2e17, 2.2e21]),
    (5.0e-09, [22.0, 466.0, 1.0e4, 2.2e5, 4.7e6, 1.0e8, 2.2e9, 4.7e10, 2.2e13, 2.2e21, 4.8e26]),
    (6.0e-09, [40.0, 1.6e3, 6.4e4, 2.5e6, 1.0e8, 4.0e9, 1.6e11, 6.4e12, 1.0e16, 4.1e25, 1.0e32]),
    (7.0e-09, [74.0, 5.4e3, 4.0e5, 3.0e7, 2.2e9, 1.6e11, 1.2e13, 8.8e14, 4.8e18, 7.7e29, 2.3e37]),
    (8.0e-09, [136.0, 1.9e4, 2.5e6, 3.5e8, 4.7e10, 6.4e12, 8.8e14, 1.2e17, 2.2e21, 1.4e34, 4.9e42]),
    (9.0e-09, [252.0, 6.4e4, 1.6e7, 4.0e9, 1.0e12, 2.6e14, 6.5e16, 1.6e19, 1.0e24, 2.7e38, 1.1e48]),
    (1.0e-08, [466.0, 2.2e5, 1.0e8, 4.7e10, 2.2e13, 1.0e16, 4.8e18, 2.2e21, 4.8e26, 4.9e42, 2.3e53]),
]


def fmt_graur(v: float) -> float:
    if v < 10.0:
        return float(f"{v:.2g}")
    if v < 1000.0:
        return float(str(round(v)))
    return float(f"{v:.2g}")


def verify_graur_table1() -> dict:
    assert len(GRAUR_TABLE1_CORR) == 16
    mism_6114 = 0
    mism_6144 = 0
    max_rel_6114 = 0.0
    max_rel_6144 = 0.0
    for mu, row in GRAUR_TABLE1_CORR:
        assert len(row) == 11
        for f, pub in zip(GRAUR_COLS, row):
            v6114 = fmt_graur((1.0 - 2.0 * mu) ** (-f * 6.114e9))
            v6144 = fmt_graur((1.0 - 2.0 * mu) ** (-f * 6.144e9))
            r1 = abs(v6114 - pub) / pub
            r2 = abs(v6144 - pub) / pub
            max_rel_6114 = max(max_rel_6114, r1)
            max_rel_6144 = max(max_rel_6144, r2)
            if r1 > 0.015:
                mism_6114 += 1
            if r2 > 0.015:
                mism_6144 += 1
    assert mism_6114 == 128 and max_rel_6114 > 0.30
    assert mism_6144 == 0 and max_rel_6144 < 0.015
    return {
        "cells": 176,
        "mismatches_6_114e9": mism_6114,
        "max_rel_err_6_114e9": round(max_rel_6114, 4),
        "mismatches_6_144e9": mism_6144,
        "max_rel_err_6_144e9": round(max_rel_6144, 4),
    }


def verify_gsse_overshoot_and_crossover() -> dict:
    # GSSE Table 1 reproduction (g=6.4e9, u=5e-9, z=5)
    g = 6.4e9
    u = 5e-9
    z = 5.0
    expected_t1 = {
        (0.02, 1e-4): 1.03, (0.05, 1e-4): 1.05, (0.10, 1e-4): 1.07,
        (0.25, 1e-4): 1.11, (0.50, 1e-4): 1.15, (1.00, 1e-4): 1.22,
        (0.02, 1e-3): 1.09, (0.05, 1e-3): 1.15, (0.10, 1e-3): 1.22,
        (0.25, 1e-3): 1.37, (0.50, 1e-3): 1.56, (1.00, 1e-3): 1.88,
        (0.02, 1e-2): 1.33, (0.05, 1e-2): 1.56, (0.10, 1e-2): 1.88,
        (0.25, 1e-2): 2.72, (0.50, 1e-2): 4.11, (1.00, 1e-2): 7.39,
    }
    for (f, s), exp in expected_t1.items():
        n = 0.5 * f * g
        val = round(math.exp(z * math.sqrt(n * u * s)), 2)
        assert abs(val - exp) <= 0.01 + 1e-9, f"Mismatch at {(f,s)}: {val} vs {exp}"

    # Verify Gaussian overshoot iff 4nu < z^2 * s (Fraction exact integer test)
    overshoot_cases = []
    for f_num, s_num, s_den in [(2, 1, 10), (1, 1, 100), (1, 1, 20), (5, 1, 100)]:
        # f in units of 1/1000
        f = Fraction(f_num, 1000)
        s = Fraction(s_num, s_den)
        n = f * Fraction(6400000000, 2)
        u_frac = Fraction(5, 10**9)
        z_frac = Fraction(5, 1)
        m = 4 * n * u_frac / s
        lhs = (2 * n * u_frac) ** 2
        rhs = (z_frac ** 2) * n * u_frac * s
        is_over = m < (z_frac ** 2)
        assert (rhs > lhs) == is_over
        w_ideal = math.exp(float(2 * n * u_frac))
        w_gsse = math.exp(float(z_frac) * math.sqrt(float(n * u_frac * s)))
        assert (w_gsse > w_ideal) == is_over
        overshoot_cases.append({
            "f": str(f), "s": str(s), "m_mean_AM": float(m),
            "overshoots_AA": is_over, "w_ideal": round(w_ideal, 5), "w_gsse_unclamped": round(w_gsse, 5),
        })

    # Verify exact u,g-independence of f_fin / f_ideal = 2*ln(W)/(z^2 * s)
    ratios = []
    for W in [1.8, 2.0]:
        for s in [1e-4, 1e-3, 1e-2, 0.05545177444479562, 0.1]:
            f_fin = 2.0 * (math.log(W) ** 2) / ((z ** 2) * g * u * s)
            f_id = math.log(W) / (g * u)
            r_dir = f_fin / f_id
            r_formula = 2.0 * math.log(W) / ((z ** 2) * s)
            assert abs(r_dir - r_formula) < 1e-12
            ratios.append({"W": W, "s": round(s, 6), "ratio": round(r_dir, 4)})

    # Normal quantile at N=10^9: erfc(z/sqrt(2))/2 = 1e-9 => z ~ 5.9978
    lo, hi = 5.0, 7.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if 0.5 * math.erfc(mid / math.sqrt(2.0)) > 1e-9:
            lo = mid
        else:
            hi = mid
    z_exact_1e9 = 0.5 * (lo + hi)
    assert abs(z_exact_1e9 - 5.9978) < 1e-3
    return {
        "t1_cells_matched": len(expected_t1),
        "overshoot_cases": overshoot_cases,
        "crossover_ratios": ratios,
        "z_exact_N1e9": round(z_exact_1e9, 4),
    }


def solve_wf_eq(u: float, s: float, h: float) -> float:
    """Solve deterministic diploid mutation-selection balance via exact bisection on q in [0, 1]."""
    def f(q: float) -> float:
        p = 1.0 - q
        wb = p * p + 2.0 * p * q * (1.0 - h * s) + q * q * (1.0 - s)
        q_sel = (p * q * (1.0 - h * s) + q * q * (1.0 - s)) / wb
        return (q_sel + u * (1.0 - q_sel)) - q

    lo, hi = 0.0, 1.0
    assert f(lo) > 0 and f(hi) <= 0
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if f(mid) > 0.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def verify_dominance_variance_valley() -> dict:
    u, s = 5e-9, 1e-2
    h_star = (u / s) ** (1.0 / 3.0)
    rows = []
    min_ratio = 10.0
    min_h = None
    for h in [0.0, 1e-4, 5e-4, 1e-3, 2e-3, 5e-3, h_star, 0.01, 0.05, 0.25, 0.5, 1.0]:
        q = solve_wf_eq(u, s, h)
        p = 1.0 - q
        wb = p * p + 2.0 * p * q * (1.0 - h * s) + q * q * (1.0 - s)
        var_rel = (p * p * (1.0 / wb - 1.0) ** 2 + 2.0 * p * q * ((1.0 - h * s) / wb - 1.0) ** 2 + q * q * ((1.0 - s) / wb - 1.0) ** 2)
        ratio = var_rel / (u * s)
        if ratio < min_ratio:
            min_ratio = ratio
            min_h = h
        rows.append({"h": round(h, 6), "q": float(f"{q:.4e}"), "var_over_us": round(ratio, 5)})
    assert abs(rows[0]["var_over_us"] - 1.0) < 1e-4      # h = 0 -> us
    assert abs(rows[-2]["var_over_us"] - 1.0) < 1e-4     # h = 0.5 -> us
    assert abs(rows[-1]["var_over_us"] - 2.0) < 1e-4     # h = 1.0 -> 2us
    assert min_ratio < 0.025 and abs(min_h - h_star) < 0.003  # >40x collapse at cube-root valley
    return {"h_star_cube_root": round(h_star, 6), "min_var_over_us": round(min_ratio, 5), "curve": rows}


def verify_observed_load_and_rands() -> dict:
    g_dip = 6.114e9
    l_hat = 0.99
    scale_ratio = -math.log(1.0 - l_hat) / math.log(2.0)
    assert abs(scale_ratio - 2.0 * math.log(10.0) / math.log(2.0)) < 1e-12
    f_low = -math.log(1.0 - l_hat) / (4e-10 * g_dip)
    f_high = -math.log(1.0 - l_hat) / (1e-8 * g_dip)
    assert abs(f_low / f_high - 25.0) < 1e-9
    # Rands 2014 8.2% diploid bounds
    mu_max_f2 = math.log(2.0) / (0.082 * g_dip)
    mu_max_l99 = -math.log(0.01) / (0.082 * g_dip)
    assert 1.3e-9 < mu_max_f2 < 1.4e-9
    assert 9.1e-9 < mu_max_l99 < 9.2e-9
    # Exact integer witness matching Lean Theorem 6
    assert 7000000 < 100 * 82 * 6114
    return {
        "obs_to_ideal_ratio": round(scale_ratio, 5),
        "f_obs_span_ratio": round(f_low / f_high, 2),
        "rands_mu_max_F2": float(f"{mu_max_f2:.4e}"),
        "rands_mu_max_L99": float(f"{mu_max_l99:.4e}"),
    }


def main() -> int:
    t1 = verify_graur_table1()
    gsse = verify_gsse_overshoot_and_crossover()
    valley = verify_dominance_variance_valley()
    obs = verify_observed_load_and_rands()
    report = {
        "round": 27,
        "card": "VITA-genome-functional-fraction-bound",
        "graur_table1_forensics": t1,
        "gsse_overshoot_crossover": gsse,
        "dominance_variance_valley": valley,
        "observed_load_rands": obs,
        "status": "ALL_CHECKS_PASSED",
    }
    script_dir = pathlib.Path(__file__).resolve().parent
    base_dir = script_dir.parent
    wpath = base_dir / "witnesses/vita_mutational_load_witnesses.json"
    if wpath.exists():
        stored = json.loads(wpath.read_text(encoding="utf-8"))
        assert stored == report
    elif script_dir.name == "scratch":
        (script_dir / "vita_mutational_load_witnesses.json").write_text(
            json.dumps(report, indent=2) + "\n", encoding="utf-8"
        )
    print(f"VERIFIED_OK t1_6144={176 - t1['mismatches_6_144e9']}/176 valley={valley['min_var_over_us']} obs_ratio={obs['obs_to_ideal_ratio']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
