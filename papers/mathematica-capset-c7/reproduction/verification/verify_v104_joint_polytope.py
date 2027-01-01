#!/usr/bin/env python3
"""
Pure-integer/rational verification for Zenodo 24705589 (1.0.4):
  Proposition 5: Joint (nu, mu) frequency polytope and forced near-balanced
  directions for any 288-point cap in AG(7,3), where:
    nu = count of directions with profile (111, 110, 67),
    mu = count of directions with profile (110, 110, 68).
Pure Python stdlib, pure-integer/rational (0 floats, 0 division operators, 0 asserts).
"""
from fractions import Fraction
from math import gcd


def comb3(x):
    return divmod(x * (x - 1) * (x - 2), 6)[0]


def diagram_point(a, b, c):
    return (a * a + b * b + c * c, 2 * comb3(a) + 2 * comb3(b) + 2 * comb3(c))


def build_T():
    triples = []
    for a in range(289):
        if a > 112:
            continue
        for b in range(a + 1):
            c = 288 - a - b
            if c < 0 or c > b:
                continue
            if a == 112 and b == 112 and c > 34:
                continue
            if a + b >= 222 and c > 55:
                continue
            triples.append((a, b, c))
    return triples


def main():
    triples = build_T()
    if len(triples) != 213:
        raise RuntimeError(f"Expected 213 triples in T, got {len(triples)}")

    H0 = divmod(3**7 - 1, 2)[0]
    H1 = divmod(3**6 - 1, 2)[0]
    H2 = divmod(3**5 - 1, 2)[0]
    if (H0, H1, H2) != (1093, 364, 121):
        raise RuntimeError("Unexpected hyperplane counts")

    s = 288
    pcr_x = Fraction(s * H0 + s * (s - 1) * H1, H0)
    pcr_y = Fraction(s * (s - 1) * (s - 2) * H2, 3 * H0)

    p96 = diagram_point(96, 96, 96)
    p111_109 = diagram_point(111, 109, 68)
    p111 = diagram_point(111, 110, 67)
    p110 = diagram_point(110, 110, 68)

    if p96 != (27648, 857280):
        raise RuntimeError("Mismatch at P(96,96,96)")
    if p111_109 != (28826, 963730):
        raise RuntimeError("Mismatch at P(111,109,68)")

    # Supporting line L2 through P(96,96,96) and P(111,109,68)
    slope2 = Fraction(p111_109[1] - p96[1], p111_109[0] - p96[0])

    def dev2(px, py):
        return py - (p96[1] + slope2 * (px - p96[0]))

    excluded = {(111, 110, 67), (112, 109, 67), (110, 110, 68)}
    for t in triples:
        px, py = diagram_point(*t)
        if px < p96[0]:
            raise RuntimeError(f"Triple {t} has x < 27648")
        if t not in excluded and dev2(px, py) < 0:
            raise RuntimeError(f"Triple {t} lies strictly below L2")

    d_pcr_total = H0 * dev2(pcr_x, pcr_y)
    d_111 = dev2(*p111)
    d_110 = dev2(*p110)

    if d_pcr_total != Fraction(-9679392, 589):
        raise RuntimeError(f"Unexpected H0*dev2(Pcr): {d_pcr_total}")
    if d_111 != Fraction(-141750, 589):
        raise RuntimeError(f"Unexpected dev2(111,110,67): {d_111}")
    if d_110 != Fraction(-21952, 589):
        raise RuntimeError(f"Unexpected dev2(110,110,68): {d_110}")

    # Clear denominator 589 and divide by gcd(141750, 21952, 9679392) = 2
    a1 = -d_111.numerator
    b1 = -d_110.numerator
    c1 = -d_pcr_total.numerator
    g1 = gcd(a1, gcd(b1, c1))
    a1, b1, c1 = divmod(a1, g1)[0], divmod(b1, g1)[0], divmod(c1, g1)[0]
    if (a1, b1, c1) != (70875, 10976, 4839696):
        raise RuntimeError(f"Unexpected L2 integer coefficients: {(a1, b1, c1)}")

    # First-moment x-budget: sum_d (x_d - 27648) = H0 * (pcr_x - 27648) = 182304
    dx_total_frac = H0 * (pcr_x - p96[0])
    if dx_total_frac.denominator != 1 or dx_total_frac.numerator != 182304:
        raise RuntimeError(f"Unexpected x-budget: {dx_total_frac}")
    dx_total = dx_total_frac.numerator
    dx_111 = p111[0] - p96[0]
    dx_110 = p110[0] - p96[0]
    g2 = gcd(dx_111, gcd(dx_110, dx_total))
    a2, b2, c2 = divmod(dx_111, g2)[0], divmod(dx_110, g2)[0], divmod(dx_total, g2)[0]
    if (a2, b2, c2) != (631, 588, 91152):
        raise RuntimeError(f"Unexpected x-moment coefficients: {(a2, b2, c2)}")

    # Enumerate all nonnegative integer (nu, mu) in the joint polytope
    feasible = []
    for nu in range(H0 + 1):
        if a2 * nu > c2:
            break
        for mu in range(H0 + 1 - nu):
            if a2 * nu + b2 * mu > c2:
                break
            if a1 * nu + b1 * mu >= c1:
                feasible.append((nu, mu))

    if len(feasible) != 3771:
        raise RuntimeError(f"Expected 3771 lattice points, got {len(feasible)}")

    min_nu = min(nu for nu, _ in feasible)
    max_nu = max(nu for nu, _ in feasible)
    max_mu = max(mu for _, mu in feasible)
    min_sum = min(nu + mu for nu, mu in feasible)
    max_sum = max(nu + mu for nu, mu in feasible)
    mu_at_54 = [mu for nu, mu in feasible if nu == 54]

    if (min_nu, max_nu, max_mu, min_sum, max_sum) != (54, 144, 97, 69, 151):
        raise RuntimeError(f"Unexpected polytope extrema: {(min_nu, max_nu, max_mu, min_sum, max_sum)}")
    if mu_at_54 != [93, 94, 95, 96, 97]:
        raise RuntimeError(f"Unexpected mu range at nu=54: {mu_at_54}")

    # Forced near-balanced directions: a <= A - 1
    expected_thresholds = {
        104: (96, 33),
        105: (122, 244),
        106: (150, 390),
        107: (182, 501),
        108: (216, 584),
        109: (254, 650),
        110: (294, 701),
        111: (338, 743),
    }
    for A, (exp_dmin, exp_worst) in expected_thresholds.items():
        d_min = min(diagram_point(a, b, c)[0] - p96[0] for a, b, c in triples if a >= A)
        if d_min != exp_dmin:
            raise RuntimeError(f"Mismatch d_min for a>={A}: got {d_min}, expected {exp_dmin}")
        worst = min(
            (H0 - nu - mu) - divmod(dx_total - dx_111 * nu - dx_110 * mu, d_min)[0]
            for nu, mu in feasible
        )
        if worst != exp_worst:
            raise RuntimeError(f"Mismatch forced count for a<={A-1}: got {worst}, expected {exp_worst}")

    # Negative control: nu = 53 is infeasible (requires mu >= 99, violating 631*nu + 588*mu <= 91152)
    neg_53 = [
        mu for mu in range(H0 + 1 - 53)
        if a1 * 53 + b1 * mu >= c1 and a2 * 53 + b2 * mu <= c2
    ]
    if neg_53:
        raise RuntimeError(f"Negative control failed: nu=53 unexpectedly feasible at {neg_53}")

    print(
        "V104_JOINT_POLYTOPE_VERIFIED lattice_points=3771 "
        "nu_range=[54,144] mu_range=[0,97] sum_range=[69,151] "
        "forced_a_le_103=33 negative_controls=1"
    )


if __name__ == "__main__":
    main()
