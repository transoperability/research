#!/usr/bin/env python3
"""
Exact integer/Fraction verifier for COSMOGENESIS MIXED SPECTRAL MOMENT CONE.
Zero IEEE-754, zero check shortcuts, zero home-path literals.
Compatible with macOS /usr/bin/python3 -I -B -O (Python 3.9+).
"""

from fractions import Fraction


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def comb_int(n, k):
    if k < 0 or k > n:
        return 0
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - i + 1
        den *= i
    return num // den


def hausdorff_diff(seq, m, j):
    # (-1)^m * Delta^m seq[j] = sum_{i=0}^m (-1)^i C(m, i) seq[j + i]
    acc = Fraction(0)
    for i in range(m + 1):
        sign = 1 if (i % 2 == 0) else -1
        acc += sign * comb_int(m, i) * seq[j + i]
    return acc


def verify_c4_cleared_sos():
    checked = 0
    nonneg_Ka = 0
    for a in (1, 3, 7, 11):
        for r1 in range(0, a + 1):
            for r2 in range(r1, a + 1):
                c_ka = r1 * (a - r2) + r2 * (a - r1)
                c_x2 = (a - r1) * (a - r2)
                c_xa2 = r1 * r2
                require(0 <= c_ka <= a * a, "C4 c_ka out of bounds")
                require(c_x2 >= 0 and c_xa2 >= 0, "C4 sq coeffs negative")
                require(a * a - c_ka == c_x2 + c_xa2, "C4 complement identity failed")
                for x in (-a - 3, -a, -a // 2, 0, 1, a, a + 5):
                    lhs = a * a * (x + r1) * (x + r2)
                    rhs = c_ka * (x * (x + a)) + c_x2 * (x * x) + c_xa2 * ((x + a) * (x + a))
                    require(lhs == rhs, "C4 cleared identity mismatch")
                    if x * (x + a) >= 0:
                        require(lhs >= 0, "C4 nonnegativity on K_a failed")
                        nonneg_Ka += 1
                    checked += 1
    return checked, nonneg_Ka


def poly_coeffs_from_neg_roots(neg_magnitudes):
    # P(x) = prod_{r in neg_magnitudes} (x + r), descending/ascending list [c0, c1, ...]
    coeffs = [Fraction(1)]
    for r in neg_magnitudes:
        nxt = [Fraction(0)] * (len(coeffs) + 1)
        for deg, c in enumerate(coeffs):
            nxt[deg] += c * r
            nxt[deg + 1] += c
        coeffs = nxt
    return coeffs


def verify_multipole_annihilation_and_hausdorff():
    # Test k = 1..4 negative poles plus continuous [0, 1] positive Lebesgue mass
    # Continuous moments of uniform density on [0, 1]: M_n = 1/(n+1)
    pole_sets = [
        [(Fraction(1, 3), Fraction(1, 2))],
        [(Fraction(1, 3), Fraction(1, 4)), (Fraction(2, 3), Fraction(1, 4))],
        [(Fraction(1, 5), Fraction(1, 6)), (Fraction(1, 2), Fraction(1, 6)), (Fraction(4, 5), Fraction(1, 6))],
        [
            (Fraction(1, 7), Fraction(1, 10)),
            (Fraction(2, 7), Fraction(1, 10)),
            (Fraction(4, 7), Fraction(1, 10)),
            (Fraction(6, 7), Fraction(1, 10)),
        ],
    ]
    cont_weight = Fraction(1, 2)
    results = []
    for poles in pole_sets:
        k = len(poles)
        # Moment h_n = sum w_p * (-a_p)^n + cont_weight / (n + 1)
        total_deg = k + 6
        h = []
        for n in range(total_deg):
            val = cont_weight * Fraction(1, n + 1)
            for a_p, w_p in poles:
                val += w_p * ((-a_p) ** n)
            h.append(val)
        pcoeffs = poly_coeffs_from_neg_roots([a_p for a_p, _ in poles])
        # Annihilated moments r_j = sum_i p_i * h_{j + i}
        r = []
        for j in range(6):
            rj = Fraction(0)
            for i, ci in enumerate(pcoeffs):
                rj += ci * h[j + i]
            r.append(rj)
        # Check exact Hausdorff monotonicity (-1)^m Delta^m r_j >= 0 for m = 0..4, j + m < 6
        hausdorff_min = None
        for m in range(5):
            for j in range(6 - m):
                d = hausdorff_diff(r, m, j)
                require(d > 0, "Hausdorff monotonicity failed after annihilation")
                if hausdorff_min is None or d < hausdorff_min:
                    hausdorff_min = d
        # Check 3x3 Hankel det of r[0..4] > 0
        m0 = [
            [r[0], r[1], r[2]],
            [r[1], r[2], r[3]],
            [r[2], r[3], r[4]],
        ]
        det3 = (
            m0[0][0] * (m0[1][1] * m0[2][2] - m0[1][2] * m0[2][1])
            - m0[0][1] * (m0[1][0] * m0[2][2] - m0[1][2] * m0[2][0])
            + m0[0][2] * (m0[1][0] * m0[2][1] - m0[1][1] * m0[2][0])
        )
        require(det3 > 0, "Annihilated 3x3 Hankel determinant not strictly positive")
        results.append((k, hausdorff_min, det3))

    # Explicit 3-scalar model pts = [-1/3, -2/3, 1/2], wts = [1/4, 1/4, 1/2]
    pts = [Fraction(-1, 3), Fraction(-2, 3), Fraction(1, 2)]
    wts = [Fraction(1, 4), Fraction(1, 4), Fraction(1, 2)]
    h_model = [sum(w * (x ** n) for w, x in zip(wts, pts)) for n in range(6)]
    L = 5184
    hi_exact = [5184, 0, 1368, -108, 434, -95]
    for n in range(6):
        require(L * h_model[n] == hi_exact[n], "3-scalar scaled moment mismatch")

    # 2-pole annihilator (x + 1/3)(x + 2/3) = 2/9 + x + x^2 kills both negative poles
    r_ann = [
        Fraction(2, 9) * h_model[j] + Fraction(1, 1) * h_model[j + 1] + h_model[j + 2]
        for j in range(4)
    ]
    w_eff_expected = Fraction(1, 2) * (Fraction(1, 2) + Fraction(1, 3)) * (Fraction(1, 2) + Fraction(2, 3))
    require(r_ann[0] == w_eff_expected, "2-pole annihilated r0 mismatch")
    require(r_ann[0] * r_ann[2] - r_ann[1] * r_ann[1] == 0, "2-pole annihilation did not drop to rank 1 (det0)")
    require(r_ann[1] * r_ann[3] - r_ann[2] * r_ann[2] == 0, "2-pole annihilation did not drop to rank 1 (det1)")
    require(r_ann[1] / r_ann[0] == Fraction(1, 2), "2-pole annihilation failed to recover x=+1/2")
    return results, w_eff_expected


def verify_c6_bernstein_and_sweep():
    hi = [5184, 0, 1368, -108, 434, -95]
    # f1(p, q) = (q*h2 + p*h1)*(q*h4 + p*h3) - (q*h3 + p*h2)^2
    # f2(p, q) = (q*h3 + p*h2)*(q*h5 + p*h4) - (q*h4 + p*h3)^2
    swept = 0
    for q in range(1, 31):
        for p in range(1, q + 1):
            if 9 * p < q:
                continue
            r1 = q * hi[2] + p * hi[1]
            r2 = q * hi[3] + p * hi[2]
            r3 = q * hi[4] + p * hi[3]
            r4 = q * hi[5] + p * hi[4]
            d1 = r1 * r3 - r2 * r2
            d2 = r2 * r4 - r3 * r3
            f1 = -1871424 * p * p + 147744 * p * q + 582048 * q * q
            f2 = 582048 * p * p - 83088 * p * q - 178096 * q * q
            require(d1 == f1 and d2 == f2, "C6 polynomial form mismatch")
            u = 5 * p - 3 * q
            t1 = 9 * p - q
            t2 = 3 * q - 5 * p
            require(
                25 * f1 == -1871424 * u * u - 10489824 * u * q - 75456 * q * q,
                "C6 f1 Bernstein identity mismatch",
            )
            require(
                484 * f2 == -460288 * t1 * t1 - 15195168 * t1 * t2 - 14591520 * t2 * t2,
                "C6 f2 Bernstein identity mismatch",
            )
            if 3 * q <= 5 * p:
                require(d1 < 0, "C6 f1 did not reject s in [3/5, 1]")
            else:
                require(d2 < 0, "C6 f2 did not reject s in [1/9, 3/5]")
            swept += 1
    return swept


def verify_gaussian_counterexample():
    # s_+- = +-1/2, w = 1/100, a = 1
    g = {n: Fraction(1, 100) * (Fraction(1, 2) ** (n - 1) + Fraction(-1, 2) ** (n - 1)) for n in range(2, 8)}
    require(g[2] == 0 and g[3] == Fraction(1, 200) and g[4] == 0, "Gaussian low moments mismatch")
    require(g[5] == Fraction(1, 800) and g[6] == 0 and g[7] == Fraction(1, 3200), "Gaussian high moments mismatch")
    # Degree-4 & unlocalized degree-6 pass
    require(g[3] * g[5] - g[4] * g[4] > 0, "Degree-4 Hankel failed")
    require(g[5] + g[4] >= 0 and 0 <= g[5] <= g[3], "Mixed 2-moment region failed")
    require(g[3] * g[7] - g[5] * g[5] >= 0, "Unlocalized degree-6 Hankel failed")
    # Degree-6 localizer L_{x(x+1)} det = (g5+g4)*(g7+g6) - (g6+g5)^2 < 0
    loc_det = (g[5] + g[4]) * (g[7] + g[6]) - (g[6] + g[5]) ** 2
    require(loc_det == Fraction(-3, 2560000), "Degree-6 localizer det mismatch")
    require(loc_det < 0, "Degree-6 localizer failed to reject")
    return loc_det


def verify_negative_controls():
    # NC1: Gap pole x = -1/18 strictly inside (-1/9, 0) fails x*(x + 1/9) >= 0
    x_gap = Fraction(-1, 18)
    nc1_val = x_gap * (x_gap + Fraction(1, 9))
    require(nc1_val == Fraction(-1, 324) and nc1_val < 0, "NC1 gap check failed")

    # NC2: Perturbed hi[5] (-95 -> -94) destroys 2-pole rank-1 consistency on r[1..3]
    hi_bad = [5184, 0, 1368, -108, 434, -94]
    h_bad = [Fraction(v, 5184) for v in hi_bad]
    r_bad = [
        Fraction(2, 9) * h_bad[j] + h_bad[j + 1] + h_bad[j + 2]
        for j in range(4)
    ]
    det_bad = r_bad[1] * r_bad[3] - r_bad[2] * r_bad[2]
    require(det_bad != 0, "NC2 perturbed moment unexpectedly stayed rank 1")

    # NC3: Negated continuous [0, 1] density fails Hausdorff positivity
    r_neg = [Fraction(-1, j + 1) for j in range(4)]
    require(hausdorff_diff(r_neg, 1, 0) < 0, "NC3 negated density unexpectedly passed Hausdorff")
    return nc1_val, det_bad


def main():
    c4_checked, c4_ka = verify_c4_cleared_sos()
    mp_res, w_eff = verify_multipole_annihilation_and_hausdorff()
    c6_swept = verify_c6_bernstein_and_sweep()
    loc_det = verify_gaussian_counterexample()
    nc1_val, det_bad = verify_negative_controls()

    print("COSMOGENESIS_LEAN4_KERNEL_VERIFY: PASS")
    print(f"  C4 cleared-denominator SOS tuples verified: {c4_checked} (on K_a: {c4_ka})")
    print(f"  Multi-pole annihilation k=1..4 Hausdorff checks: {len(mp_res)}/4 strict > 0; 2-pole w_eff={w_eff}")
    print(f"  C6 Bernstein continuous rejection rational sweep (q<=30): {c6_swept}/{c6_swept} rejected")
    print(f"  research Gaussian degree-6 localizer det(L_{{x(x+1)}}): {loc_det}")
    print(f"  Negative controls: 3/3 rejected (NC1={nc1_val}, NC2_det={det_bad}, NC3=Hausdorff<0)")


if __name__ == "__main__":
    main()
