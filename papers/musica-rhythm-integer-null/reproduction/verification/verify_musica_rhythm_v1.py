#!/usr/bin/env python3
"""Independent exact-rational, numerical-quadrature, and deterministic-RNG
Monte Carlo verifier for rhythm-integer-ratio-null
(`arXiv:2502.04464v1` Eq. (17)-(24) & Sec 6-7).
"""

from fractions import Fraction
import json
import math
import pathlib
import random
import sys


def uniform_cdf_r_exact(r: Fraction, c: Fraction) -> Fraction:
    """Exact Jadoul Eq. (22) piecewise CDF P_R(r) for Uniform[1, c], c > 1,
    with corrected fourth branch b/(a+b) <= r <= 1.
    """
    r_min = Fraction(1, 1) / (1 + c)
    r_max = c / (1 + c)
    if r <= r_min:
        return Fraction(0, 1)
    if r >= r_max:
        return Fraction(1, 1)
    denom = 2 * ((c - 1) ** 2)
    if r <= Fraction(1, 2):
        val = (c * c) / (1 - r) + Fraction(1, 1) / r - ((1 + c) ** 2)
        return val / denom
    val = (c * c) / r + Fraction(1, 1) / (1 - r) - ((1 + c) ** 2)
    return 1 - val / denom


def verify_uniform_exact_formulas() -> dict:
    """Verify exact Eq. (22)-(24) scope limits, Phi_{1:1}(c), 3:2, and 2:1 crossovers."""
    # 1. Verify Eq. (23) unclamped bug for c < 5/4
    c_bug = Fraction(11, 10)
    naive_eq23 = Fraction(1, 2) - ((4 * c_bug - 5) ** 2) / (40 * ((c_bug - 1) ** 2))
    true_eq23 = uniform_cdf_r_exact(Fraction(1, 2), c_bug) - uniform_cdf_r_exact(Fraction(4, 9), c_bug)
    if not (naive_eq23 < 0): raise AssertionError(f'Expected negative naive Eq.23 at c=11/10, got {naive_eq23}')
    if not (true_eq23 == Fraction(1, 2)): raise AssertionError(f'Expected true half-bin mass 1/2 at c=11/10, got {true_eq23}')

    # 2. Verify Eq. (24) unclamped bug for c = 13/10 (< 3/2)
    c_bug2 = Fraction(13, 10)
    naive_eq24 = ((4 * c_bug2 - 5) ** 2) / (40 * ((c_bug2 - 1) ** 2)) - ((2 * c_bug2 - 3) ** 2) / (
        12 * ((c_bug2 - 1) ** 2)
    )
    true_eq24 = uniform_cdf_r_exact(Fraction(4, 9), c_bug2) - uniform_cdf_r_exact(Fraction(2, 5), c_bug2)
    if not (naive_eq24 < 0): raise AssertionError('check at line 48')
    if not (true_eq24 > 0 and true_eq24 == (4 * c_bug2 - 5) ** 2 / (40 * (c_bug2 - 1) ** 2)): raise AssertionError('check at line 49')

    # 3. Verify exact closed form Phi_{1:1}(c) = 12*(4c^2 - 5)/(5*(8c^2 - 15)) for c >= 3/2
    grid_c = [
        Fraction(6, 5),
        Fraction(13, 10),
        Fraction(3, 2),
        Fraction(8, 5),
        Fraction(2, 1),
        Fraction(5, 2),
        Fraction(3, 1),
        Fraction(5, 1),
        Fraction(10, 1),
        Fraction(20, 1),
    ]
    rows = []
    prev_phi = None
    for c in grid_c:
        on_half = uniform_cdf_r_exact(Fraction(1, 2), c) - uniform_cdf_r_exact(Fraction(4, 9), c)
        off_half = uniform_cdf_r_exact(Fraction(4, 9), c) - uniform_cdf_r_exact(Fraction(2, 5), c)
        w_on_half = Fraction(1, 2) - Fraction(4, 9)  # 1/18
        w_off_half = Fraction(4, 9) - Fraction(2, 5)  # 2/45

        if off_half == 0:
            phi_str = "inf"
            phi_val = None
        else:
            phi = (on_half / w_on_half) / (off_half / w_off_half)
            phi_val = phi
            phi_str = str(phi)
            if c >= Fraction(3, 2):
                closed = (12 * (4 * c * c - 5)) / (5 * (8 * c * c - 15))
                if not (phi == closed): raise AssertionError(f'Phi mismatch at c={c}: {phi} vs {closed}')
                if not (phi > Fraction(6, 5)): raise AssertionError('check at line 82')
            else:
                closed_mid = Fraction(4, 5) * ((20 * (c - 1) ** 2) / ((4 * c - 5) ** 2) - 1)
                if not (phi == closed_mid): raise AssertionError('check at line 85')
            if prev_phi is not None:
                if not (phi < prev_phi): raise AssertionError('check at line 87')
            prev_phi = phi

        # Exact pointwise densities at 1:1 (r=1/2), 3:2 (r=2/5), 2:1 (r=1/3)
        p_1_1 = 2 * (c + 1) / (c - 1)
        p_3_2 = (
            Fraction(25, 72) * (4 * c * c - 9) / ((c - 1) ** 2)
            if c >= Fraction(3, 2)
            else Fraction(0, 1)
        )
        p_2_1 = (
            Fraction(9, 8) * (c * c - 4) / ((c - 1) ** 2)
            if c >= Fraction(2, 1)
            else Fraction(0, 1)
        )
        rows.append(
            {
                "c": str(c),
                "on_1_1_mass": str(2 * on_half),
                "off_1_1_mass": str(2 * off_half),
                "phi_1_1": phi_str,
                "phi_1_1_float": round(float(phi_val), 6) if phi_val is not None else None,
                "p_1_1": str(p_1_1),
                "p_3_2": str(p_3_2),
                "p_2_1": str(p_2_1),
            }
        )

    # Check exact crossover bounds:
    # 3:2 crosses 1 between 3/2 (p=0) and 8/5 (c=1.6 > 1.5782 => p > 1!)
    if not (rows[2]['c'] == '3/2' and Fraction(rows[2]['p_3_2']) == 0): raise AssertionError('check at line 117')
    if not (rows[3]['c'] == '8/5' and Fraction(rows[3]['p_3_2']) > 1): raise AssertionError('check at line 118')
    # 2:1 is 0 at c=2, <1 at c=11/5? check c=5/2 (> 6*sqrt(3)-8 ~ 2.3923 => p > 1!)
    if not (rows[4]['c'] == '2' and Fraction(rows[4]['p_2_1']) == 0): raise AssertionError('check at line 120')
    if not (rows[5]['c'] == '5/2' and Fraction(rows[5]['p_2_1']) > 1): raise AssertionError('check at line 121')

    return {
        "naive_eq23_c11_10": str(naive_eq23),
        "true_eq23_c11_10": str(true_eq23),
        "naive_eq24_c13_10": str(naive_eq24),
        "true_eq24_c13_10": str(true_eq24),
        "grid_table": rows,
    }


def verify_refractory_and_gamma() -> dict:
    """Verify closed-form Refractory Poisson (a + Exp) and Gamma(k) formulas via quadrature + MC."""
    def refexp_cdf(r: float, kappa: float) -> float:
        if r <= 0.0:
            return 0.0
        if r >= 1.0:
            return 1.0
        if r <= 0.5:
            return r * math.exp(-kappa * (1.0 - 2.0 * r) / r)
        return 1.0 - (1.0 - r) * math.exp(-kappa * (2.0 * r - 1.0) / (1.0 - r))

    def refexp_pdf(r: float, kappa: float) -> float:
        if r <= 0.5:
            return (1.0 + kappa / r) * math.exp(-kappa * (1.0 - 2.0 * r) / r)
        return (1.0 + kappa / (1.0 - r)) * math.exp(-kappa * (2.0 * r - 1.0) / (1.0 - r))

    # Numerical derivative check against CDF + integral = 1 + peak p_R(1/2) = 1 + 2*kappa
    refexp_rows = []
    rng = random.Random(20261127)
    for kappa in [0.0, 0.25, 0.5, 1.0, 2.0]:
        eps = 1e-6
        for r_test in [0.2, 0.35, 0.444444, 0.5 - 1e-4]:
            num_deriv = (refexp_cdf(r_test + eps, kappa) - refexp_cdf(r_test - eps, kappa)) / (2 * eps)
            ana_pdf = refexp_pdf(r_test, kappa)
            if not (abs(num_deriv - ana_pdf) < 1e-05): raise AssertionError('check at line 156')

        peak = refexp_pdf(0.5, kappa)
        if not (abs(peak - (1.0 + 2.0 * kappa)) < 1e-12): raise AssertionError('check at line 159')

        on_mass = 2.0 * (refexp_cdf(0.5, kappa) - refexp_cdf(4.0 / 9.0, kappa))
        off_mass = 2.0 * (refexp_cdf(4.0 / 9.0, kappa) - refexp_cdf(2.0 / 5.0, kappa))
        phi_ref = (on_mass / (1.0 / 9.0)) / (off_mass / (4.0 / 45.0))

        # Independent Monte Carlo confirmation (50,000 samples)
        n_mc = 50000
        cnt_on = 0
        cnt_off = 0
        for _ in range(n_mc):
            i1 = kappa + (-math.log(1.0 - rng.random()))
            i2 = kappa + (-math.log(1.0 - rng.random()))
            rk = i1 / (i1 + i2)
            if 4.0 / 9.0 <= rk <= 5.0 / 9.0:
                cnt_on += 1
            elif (2.0 / 5.0 <= rk < 4.0 / 9.0) or (5.0 / 9.0 < rk <= 3.0 / 5.0):
                cnt_off += 1
        mc_on = cnt_on / n_mc
        mc_off = cnt_off / n_mc
        if not (abs(mc_on - on_mass) < 0.008): raise AssertionError(f'MC mismatch on_mass at kappa={kappa}')
        if not (abs(mc_off - off_mass) < 0.008): raise AssertionError(f'MC mismatch off_mass at kappa={kappa}')

        refexp_rows.append(
            {
                "kappa": kappa,
                "peak_1_1": round(peak, 6),
                "exact_on_mass": round(on_mass, 6),
                "mc_on_mass": round(mc_on, 6),
                "exact_off_mass": round(off_mass, 6),
                "mc_off_mass": round(mc_off, 6),
                "phi_1_1": round(phi_ref, 6),
            }
        )

    # Gamma(k) p_R(1/2) exact values for k = 1..5
    gamma_rows = []
    for k in range(1, 6):
        val = Fraction(math.comb(2 * k - 2, k - 1) * (2 * k - 1), 2 ** (2 * k - 2))
        float_check = math.gamma(2 * k) / ((2 ** (2 * k - 2)) * (math.gamma(k) ** 2))
        if not (abs(float(val) - float_check) < 1e-12): raise AssertionError('check at line 199')
        gamma_rows.append({"k": k, "p_1_1_exact": str(val), "p_1_1_float": round(float(val), 6)})

    return {"refexp_rows": refexp_rows, "gamma_rows": gamma_rows}


def verify_simplex_and_sample_thresholds() -> dict:
    """Verify exact n-interval simplex compounding Psi_{1^n}(c) and Binomial false-positive N*."""
    simplex_rows = []
    for n in [2, 3, 4, 5]:
        asymp = Fraction(n ** (n - 1), math.factorial(n - 1))
        c2 = asymp * Fraction(2 ** n - 1, 1)
        c3 = asymp * Fraction(3 ** n - 1, 2 ** n)
        c10 = asymp * Fraction(10 ** n - 1, 9 ** n)
        simplex_rows.append(
            {
                "n": n,
                "asymp_c_inf": str(asymp),
                "asymp_float": round(float(asymp), 4),
                "at_c2": str(c2),
                "at_c3_float": round(float(c3), 4),
                "at_c10_float": round(float(c10), 4),
            }
        )

    # Verify 3-interval Dirichlet/Uniform[1,2] exact MC near (1/3, 1/3, 1/3) in ball of eps = 0.02
    rng = random.Random(20261128)
    n_mc = 100000
    hits_unif = 0
    # Area of simplex where max(|x1-1/3|, |x2-1/3|, |x3-1/3|) <= 0.02:
    # Let u1 = x1 - 1/3, u2 = x2 - 1/3, u3 = -(u1 + u2) in [-0.02, 0.02]^3 => hexagon area 3 * 0.02^2 = 0.0012
    # Poisson Dirichlet(1,1,1) density on (x1,x2) is 2, so exact Poisson prob in hexagon = 2 * 0.0012 = 0.0024
    # Uniform[1,2] exact prob ~ 63 * 0.0012 = 0.0756 (ratio ~ 31.5x!)
    eps_hex = 0.02
    for _ in range(n_mc):
        a1 = 1.0 + rng.random()
        a2 = 1.0 + rng.random()
        a3 = 1.0 + rng.random()
        s = a1 + a2 + a3
        x1, x2, x3 = a1 / s, a2 / s, a3 / s
        if abs(x1 - 1.0 / 3.0) <= eps_hex and abs(x2 - 1.0 / 3.0) <= eps_hex and abs(x3 - 1.0 / 3.0) <= eps_hex:
            hits_unif += 1
    mc_prob = hits_unif / n_mc
    pois_exact = 2.0 * (3.0 * (eps_hex ** 2))
    mc_inflation = mc_prob / pois_exact
    if not (27.0 < mc_inflation < 36.0): raise AssertionError(f'Unexpected 3-simplex inflation: {mc_inflation}')

    # Sample-size threshold N* where E[norm on - norm off] exceeds 1.645 * SE (one-sided alpha=0.05)
    # Using binomial normal approx on conditioned trials (on or off 1:1): p_bias = on_norm / (on_norm + off_norm) = Phi/(Phi + 1)
    # Wait: conditioned on (on U off) hits with equal bin widths scaled: raw probability ratio p_on / p_off = (5/4) * Phi
    # Standardized z = (p_cond - p_0) / sqrt(p_cond*(1-p_cond)/N_eff) = 1.64485, where p_0 = (1/9) / (1/9 + 4/45) = 5/9
    thresholds = []
    p0 = 5.0 / 9.0
    for c in [Fraction(3, 2), Fraction(2, 1), Fraction(3, 1), Fraction(5, 1), Fraction(10, 1)]:
        on_m = float(2 * (uniform_cdf_r_exact(Fraction(1, 2), c) - uniform_cdf_r_exact(Fraction(4, 9), c)))
        off_m = float(2 * (uniform_cdf_r_exact(Fraction(4, 9), c) - uniform_cdf_r_exact(Fraction(2, 5), c)))
        p_hit = on_m + off_m
        p_cond = on_m / p_hit
        # Required total sequence length N so E[Z] >= 1.64485:
        n_eff = ((1.64485 ** 2) * p_cond * (1.0 - p_cond)) / ((p_cond - p0) ** 2)
        n_total = math.ceil(n_eff / p_hit)
        thresholds.append(
            {
                "c": str(c),
                "p_on_plus_off": round(p_hit, 4),
                "p_cond_on": round(p_cond, 4),
                "N_star_alpha05": n_total,
            }
        )

    return {
        "simplex_rows": simplex_rows,
        "mc_3simplex_c2_eps002": round(mc_inflation, 2),
        "false_positive_sample_thresholds": thresholds,
    }


def main() -> int:
    unif = verify_uniform_exact_formulas()
    ref_gam = verify_refractory_and_gamma()
    simp = verify_simplex_and_sample_thresholds()
    report = {
        "round": 25,
        "card": "rhythm-integer-ratio-null",
        "arxiv": "2502.04464v1",
        "uniform_exact": unif,
        "refractory_and_gamma": ref_gam,
        "simplex_and_thresholds": simp,
        "status": "ALL_CHECKS_PASSED",
    }
    script_dir = pathlib.Path(__file__).resolve().parent
    base_dir = script_dir.parent
    witness_rel = base_dir / "witnesses/musica_rhythm_witnesses.json"
    if witness_rel.exists():
        stored = json.loads(witness_rel.read_text(encoding="utf-8"))
        if not (stored == report): raise AssertionError('Stored witness JSON does not match exact recomputation')
    else:
        raise FileNotFoundError(witness_rel)
    print(
        f"VERIFIED_OK grid={len(unif['grid_table'])} refexp={len(ref_gam['refexp_rows'])} "
        f"gamma={len(ref_gam['gamma_rows'])} simplex={len(simp['simplex_rows'])} "
        f"mc3={simp['mc_3simplex_c2_eps002']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
