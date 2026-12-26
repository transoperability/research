#!/usr/bin/env python3
"""Exact arithmetic witnesses for the finite-aperture study."""

from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, factorial
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def determinant(rows):
    result = F(0)
    for order in permutations(range(len(rows))):
        sign = (-1) ** sum(a > b for a, b in combinations(order, 2))
        product = F(sign)
        for row, col in enumerate(order):
            product *= rows[row][col]
        result += product
    return result


def solve(rows, rhs):
    det = determinant(rows)
    require(det != 0, "singular system")
    return [
        determinant([row[:col] + [val] + row[col + 1:]
                     for row, val in zip(rows, rhs)]) / det
        for col in range(len(rows))
    ]


def beta_pi(n):
    return F(comb(2 * n - 2, n - 1), 4 ** (n - 1))


def basis():
    sigma = {4: F(4, 3), 6: F(16, 15)}
    gravity, transverse, los = {}, {}, {}
    for m in (5, 7):
        exponent = (m + 1) // 2
        coeff = beta_pi(exponent)
        gravity[m] = coeff
        transverse[m] = coeff / (2 * (m + 1))
        los[m] = los.get(m, 0) + coeff / (2 * (m + 1))
        om = coeff / (2 * (m - 1) * (m + 1))
        los[m] += om
        los[m + 2] = los.get(m + 2, 0) + m * om
    require(gravity == {5: F(3, 8), 7: F(5, 16)}, "gravity projection")
    require(transverse == {5: F(1, 32), 7: F(5, 256)}, "TD projection")
    require(los == {5: F(60, 1536), 7: F(95, 1536), 9: F(35, 1536)},
            "LOS projection")
    return sigma, los, gravity, transverse


def evaluate(terms, x, order=0):
    return sum(coeff * F(factorial(power), factorial(power - order))
               * x ** (power - order) for power, coeff in terms.items())


def quotient_derivatives(num, den, x):
    n, dn, ddn = [evaluate(num, x, order) for order in range(3)]
    d, dd, ddd = [evaluate(den, x, order) for order in range(3)]
    first = (dn * d - n * dd) / d**2
    second = (ddn * d - n * ddd) / d**2 - 2 * first * dd / d
    return first, second


def annulus(terms, lo, hi):
    """Integrate with measure R dR; x decreases as R increases."""
    return sum(coeff * (hi**(power - 2) - lo**(power - 2)) / (power - 2)
               for power, coeff in terms.items())


def verify_apertures(profiles):
    sigma, los, gravity, transverse = profiles
    for i in range(1, 65):
        x = F(i, 64)
        fp, fpp = quotient_derivatives(sigma, transverse, x)
        gp, gpp = quotient_derivatives(los, transverse, x)
        denom = 5*x*x + 8
        require(fp == -1024 * (20*x**4 + 43*x*x + 40) / (15*x*x*denom**2),
                "first nuisance derivative")
        polynomial = 420*x**6 + 1281*x**4 + 2432*x*x + 1380
        require(gpp*fp - gp*fpp == -1024*polynomial/(9*x*x*denom**3),
                "strict nuisance curvature")
    points = [F(1, 2), F(3, 5), F(3, 4), F(7, 8), F(1)]
    rows = [[annulus(p, lo, hi) for p in profiles]
            for lo, hi in zip(points, points[1:])]
    rows = [[val / row[0] for val in row] for row in rows]
    parameters = [F(1, 50), F(2, 3), F(2), F(3)]
    record = [sum(a*b for a, b in zip(row, parameters)) for row in rows]
    require(solve(rows, record) == parameters, "four-annulus parameter recovery")
    for selected in combinations(range(4), 3):
        nuisance = [[rows[i][j] for j in (0, 1, 3)] for i in selected]
        delta = F(1, 500)
        new_rhs = [record[i] - (parameters[2] + delta)*rows[i][2] for i in selected]
        replacement = solve(nuisance, new_rhs)
        require(replacement != [parameters[j] for j in (0, 1, 3)],
                "three-annulus algebraic degeneracy")
        modes = []
        for i in selected:
            lo, hi = points[i:i+2]
            modes.append([
                annulus({s: 1 - F(s, 2), s + 2: F(s, 2)}, lo, hi)
                for s in (5, 6, 7)
            ])
        require(determinant(modes) != 0, "positive DF tangent modes span")
    pure = [{4: F(4, 3)}, {5: F(1, 16), 7: F(5, 64)},
            {5: F(3, 8)}, {5: F(1, 32)}]
    require(determinant([[annulus(p, lo, hi) for p in pure]
                         for lo, hi in zip(points, points[1:])]) == 0,
            "single-power negative control")
    print("FINITE_ANNULAR_RANK_PASS derivatives=64 recovery=4 ambiguous_subsets=4")


def verify_bessel_minors(profiles):
    # Exact truncated unweighted Bessel matrices. Positive one-variable
    # Gaussian factors do not affect the sign used in the proof.
    abscissas = [F(1, 4), F(1, 2), F(3, 4), F(5, 4), F(7, 4)]
    ordinates = [F(9, 10), F(4, 5), F(3, 4), F(3, 5), F(1, 2)]
    kernel = [[sum((x*y/4)**k / factorial(k)**2 for k in range(5))
               for y in abscissas] for x in abscissas]
    checks = 0
    for size in range(2, 5):
        for i in combinations(range(5), size):
            for j in combinations(range(5), size):
                require(determinant([[kernel[u][v] for v in j] for u in i]) > 0,
                        "truncated Bessel minor")
                checks += 1
    for cols in ((0, 3, 1), (0, 1, 2, 3)):
        n = len(cols)
        basis = [[evaluate(profiles[j], x) for j in cols] for x in ordinates]
        composed = [[sum(kernel[i][k] * basis[k][j] for k in range(5))
                     for j in range(n)] for i in range(n)]
        sign = determinant(basis[:n])
        require(sign * determinant(composed) > 0, "discrete Bessel preserves sign")
    print(f"BESSEL_KERNEL_PASS positive_minors={checks} rank_controls=2")


def verify_precision(profiles):
    sigma = profiles[0]
    for i in range(1, 33):
        x = F(i, 32)
        ss, ps, gs, js = [[evaluate(p, x, j) for j in range(3)] for p in profiles]
        w2g = determinant([[ss[j], gs[j]] for j in range(2)])
        w2j = determinant([[ss[j], js[j]] for j in range(2)])
        w3g = determinant([[ss[j], gs[j], ps[j]] for j in range(3)])
        w3j = determinant([[ss[j], js[j], ps[j]] for j in range(3)])
        require(w2g == x**8*(20*x**4+51*x*x+30)/60, "gravity Wronskian 2")
        require(w2j == x**8*(20*x**4+43*x*x+40)/960, "TD Wronskian 2")
        require(w3g == x**13*(140*x**6+539*x**4+628*x*x+270)/3072,
                "gravity Wronskian 3")
        require(w3j == x**13*(420*x**6+1281*x**4+2432*x*x+1380)/147456,
                "TD Wronskian 3")

    points = [F(1, 10), F(1, 4), F(1, 2), F(3, 4), F(1)]
    rows = []
    for lo, hi in zip(points, points[1:]):
        light = annulus(sigma, lo, hi)
        rows.append([annulus(p, lo, hi)/light for p in profiles])
    choices = [
        (rows, 2, F(320450224667, 81721224), (0, 1, 2, 3)),
        ([[s, p, g+j] for s, p, g, j in rows], 2, F(105244926594304, 1295561615575),
         (0, 2, 3)),
        ([[s, g, j] for s, p, g, j in rows], 1, F(63201334, 166213), (0, 2, 3)),
        ([[s, g+j] for s, p, g, j in rows], 1, F(18264064, 1965829), (0, 3)),
    ]
    for design, target, expected, expected_sel in choices:
        n = len(design[0])
        results = []
        for sel in combinations(range(4), n):
            transpose = [list(col) for col in zip(*(design[i] for i in sel))]
            weights = solve(transpose, [int(i == target) for i in range(n)])
            results.append((sum(map(abs, weights)), sel))
        require(min(results) == (expected, expected_sel), "calibration precision")
    print("CALIBRATION_PRECISION_PASS wronskians=128 exact_design_costs=4")


def verify_large_disk():
    for a, b, expected in [
        (F(15, 8), F(17, 8), F(918731, 732726)),
        (F(35, 12), F(37, 12), F(41231542, 38281875)),
    ]:
        require(b*b == 1 + a*a, "Pythagorean aperture")
        iso = (1 - 1/b**3)/24
        low = iso - a*a/(16*b**5)
        high = iso + a*a/12 * (1/a - 1/b - 1/(2*b**3))
        require(0 < low < iso < high and high/low == expected,
                "aperture envelopes")
    product = F(77812, 100000) * F(918731, 732726)
    precision = (1-product)/(1+product)
    require(precision == F(446075857, 36190224143) > F(3, 250),
            "conservative original pair precision")
    require(F(41231542, 38281875) < F(730, 673), "small gap")
    require(F(4, 5) * F(918731, 732726) > 1, "overlap negative control")
    print("FINITE_DISPERSION_ENVELOPE_PASS two_radii precision_gt_1p2pct")


def verify_low_redshift():
    def third_coefficient(m):
        return m*(27*m*m-30*m+4)/32

    for i in range(33):
        m = F(i, 32)
        t1 = -F(3, 4)*m
        t2 = -m/2+F(9, 8)*m*m
        t3 = -m/8+F(27, 16)*m*m-F(135, 64)*m**3
        require(t1*t1-t2 == m*(8-9*m)/16, "reciprocal linear coefficient")
        require(-t1**3+2*t1*t2-t3 == third_coefficient(m), "reciprocal quadratic")
    require(third_coefficient(F(8, 9)) == -F(1, 27), "recrossing shift")
    m = F(4, 9)
    require((81*m*m-60*m+4)/32 == -F(5, 24), "maximum shift")
    for i in range(1, 16):
        lo = F(i, 36)
        hi = F(8, 9)-lo
        require(third_coefficient(hi)-third_coefficient(lo)
                == (hi-lo)*(-F(4, 3)-27*lo*hi)/32, "cubic Hubble difference")
    print("LOW_REDSHIFT_CUBIC_SCALE_PASS expansion_cases=33 companion_cases=15")




def verify_proposition2_boundary(negative_mode=False):
    """Exact verification of the third derivative (-15 c1 + 3 c2 y) / (8 y^(7/2)) for Prop. 2."""
    c1, c2_crit = F(1), F(5)
    for i in range(1, 64):
        y = F(i, 64)
        require(-15 * c1 + 3 * c2_crit * y < 0, "critical ratio negative on (0,1)")
    val_at_1 = -15 * c1 + 3 * c2_crit * F(1)
    require(val_at_1 == 0, "critical ratio vanishes at y=1")
    c2_over = F(51, 10)
    require(-15 * c1 + 3 * c2_over * F(1) > 0, "supercritical ratio positive at y=1")
    if negative_mode:
        if val_at_1 < 0:
            raise ValueError("Unexpected strict negativity at y=1")
        sys.stderr.write("NEGATIVE_CONTROL_TRIGGERED: c2/c1=5 gives third derivative 0 at y=1, falsifying strict negativity on (0,1]\n")
        sys.exit(2)
    print("PROP2_BOUNDARY_PASS open_points=63 endpoint_zero=True supercritical_flip=True")


if __name__ == "__main__":
    neg = ("--negative" in sys.argv[1:])
    profiles = basis()
    verify_apertures(profiles)
    verify_bessel_minors(profiles)
    verify_precision(profiles)
    verify_large_disk()
    verify_low_redshift()
    verify_proposition2_boundary(negative_mode=neg)
