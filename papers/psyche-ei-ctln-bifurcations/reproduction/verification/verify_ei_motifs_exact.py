#!/usr/bin/env python3
"""Exact rational enclosures for the three six-vertex spectral witnesses."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import json


class Interval:
    def __init__(self, lo, hi=None):
        self.lo = Q(lo)
        self.hi = Q(lo if hi is None else hi)
        if self.lo > self.hi:
            raise ValueError("Invalid interval")

    def __add__(self, other):
        other = other if isinstance(other, Interval) else Interval(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        other = other if isinstance(other, Interval) else Interval(other)
        ends = [a*b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return Interval(min(ends), max(ends))

    __rmul__ = __mul__

    def __truediv__(self, other):
        if other.lo <= 0 <= other.hi:
            raise ValueError("Zero in interval divisor")
        return self * Interval(1/other.hi, 1/other.lo)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def polyadd(a, b):
    result = [Q(0)] * max(len(a), len(b))
    for i, val in enumerate(a):
        result[i] += val
    for i, val in enumerate(b):
        result[i] += val
    return result


def polymul(a, b):
    result = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i+j] += x*y
    return result


def polyneg(a):
    return [-x for x in a]


def evalpoly(a, x):
    value = Interval(0) if isinstance(x, Interval) else Q(0)
    for c in reversed(a):
        value = value*x + c
    return value


def det(matrix):
    result = [Q(0)]
    n = len(matrix)
    for perm in permutations(range(n)):
        parity = sum(perm[i] > perm[j] for j in range(n) for i in range(j)) % 2
        product = [Q(1 - 2*parity)]
        for i, j in enumerate(perm):
            product = polymul(product, matrix[i][j])
        result = polyadd(result, product)
    return result


def real_imag_on_axis(coefficients):
    real, imag = [Q(0)] * len(coefficients), [Q(0)] * len(coefficients)
    for i, val in enumerate(coefficients):
        (imag if i % 2 else real)[i] = (-1)**(i//2)*val
    return real, imag


def strictly_inside(interval, lo, hi):
    return Q(lo) < interval.lo <= interval.hi < Q(hi)


def routh_first_column(poly):
    """First column of the Routh array, with descending coefficient order."""
    rows = [list(poly[::2]), list(poly[1::2])]
    width = len(rows[0])
    rows[1].extend([Interval(0)] * (width - len(rows[1])))
    while len(rows) < len(poly):
        old, prev = rows[-2:]
        rows.append([(prev[0]*old[j+1] - old[0]*prev[j+1])/prev[0]
                     for j in range(width - 1)] + [Interval(0)])
    return [r[0] for r in rows]


def check_case(label, missing, a, w, frequency, expected_tau):
    require(len(missing) == 6 and all(len(row) == 6 for row in missing)
            and all(x in (0, 1) for row in missing for x in row)
            and all(missing[i][i] == 0 for i in range(6)), f"{label} input shape")
    jmat = [[a if i == j else 0 if missing[i][j] else w
             for j in range(6)] for i in range(6)]
    e_rows = [[Q(int(i == j)) - jmat[i][j] for j in range(6)]
              for i in range(6)]
    static_rows = [row + [a] for row in e_rows] + [[Q(-2)]*6 + [Q(2)]]
    base_det = det([[[entry] for entry in row] for row in static_rows])[0]
    require(base_det != 0, f"{label} nonsingular fixed-point system")
    drive = [Q(1,10)]*6 + [Q(0)]
    for col in range(7):
        replaced = [[[drive[i] if j == col else entry] for j, entry in enumerate(row)]
                    for i, row in enumerate(static_rows)]
        require(det(replaced)[0]/base_det > 0, f"{label} positive fixed-point coordinate {col}")

    def matrix(shift):
        return [[[val + shift, Q(1)] if i == j else [val + shift]
                 for j, val in enumerate(row)] for i, row in enumerate(e_rows)]

    p = det(matrix(0))
    q = polyadd(det(matrix(1)), polyneg(p))
    pr, pi = real_imag_on_axis(p)
    qr, qi = real_imag_on_axis(q)
    den = polyadd(polymul(pr, pr), polymul(pi, pi))
    real_num = polyadd(polymul(qr, pr), polymul(qi, pi))
    imag_num = polyadd(polymul(qi, pr), polyneg(polymul(qr, pi)))
    # D(s) = 2 + tau*s + 2*a*q(s)/p(s).
    real_eq = polyadd([2*c for c in den], [2*a*c for c in real_num])
    omega = Interval(*frequency)
    require(evalpoly(real_eq, omega.lo)*evalpoly(real_eq, omega.hi) < 0,
            f"{label} endpoints must bracket a root")
    den_interval = evalpoly(den, omega)
    require(den_interval.lo > 0, f"{label} nonzero Schur denominator")
    derivative = evalpoly([i*c for i,c in enumerate(real_eq) if i], omega)
    require(derivative.lo > 0, f"{label} positive spectral crossing")
    tau = (-2*a*evalpoly(imag_num, omega))/(omega*den_interval)
    require(strictly_inside(tau, *expected_tau), f"{label} inhibitory time constant enclosure")

    # The rows of the characteristic determinant are already scaled.
    # At the certified root, divide by s^2 + omega^2 in descending order.
    scaled_char = [p[i]*2 + (tau*p[i-1] if i else 0) + 2*a*q[i]
                   for i in range(len(p))] + [tau*p[-1]]
    quotient = []
    omega_sq = omega*omega
    for coefficient in reversed(scaled_char[2:]):
        quotient.append(coefficient - (omega_sq*quotient[-2] if len(quotient) >= 2 else 0))
    col = routh_first_column(quotient)
    signs = [1 if v.lo > 0 else -1 if v.hi < 0 else 0 for v in col]
    require(all(signs), f"{label} unresolved Routh sign: {signs}")
    unstable = sum(a != b for a,b in zip(signs, signs[1:]))
    require(signs == [1]*6, f"{label} remaining factor must be Hurwitz")
    print(f"{label}: tau bracket {expected_tau[0]}..{expected_tau[1]}, other RHP roots={unstable}")
    return unstable


def check_slab():
    s_min, s_max, eta = Q(3,100), Q(3,25), Q(1,50)
    b = Q(1,16)
    require(2*s_min + Q(1,20) - 2*eta > 0, "positive inhibitory input")
    require(-Q(13,4)*s_min + 3*b - Q(9,4)*eta == Q(9,200),
            "lower-rate face")
    def greatest_rate(s):
        cap = b + Q(3,4)*eta
        return sum(max(Q(0), cap - c*s) for c in (0,Q(3,4),Q(3,2))) - s
    require(greatest_rate(s_max) == -Q(17,400), "upper-rate face")
    require(greatest_rate(s_min) == Q(27,200), "sharp upper rate bound")
    tau = 3*eta/(2*greatest_rate(s_min))
    require(tau == Q(2,9) and 3*eta/tau > 2*s_max, "slab threshold")
    return tau


def main():
    path = Path(__file__).resolve().parent.parent / "witnesses" / "psyche_ei_ctln_witnesses.json"
    n6 = json.loads(path.read_text())["n6_motifs_ei"]
    rows = [
        ("M1", Q(221,210), Q(1,10), ("1.4794749829", "1.4794749830"), ("5.424521", "5.424523")),
        ("M2", Q(221,210), Q(1,10), ("1.4794749829", "1.4794749830"), ("5.424521", "5.424523")),
        ("M3", Q(841,820), Q(1,20), ("1.0246532218", "1.0246532219"), ("11.387618", "11.387620")),
    ]
    unstable = [check_case(label, n6[label+"_N"], a, w, om, tau)
                for label, a, w, om, tau in rows]
    print(f"EI_MOTIFS_EXACT positive_fp=3/3 imaginary_pair=3/3 crossing=3/3 other_rhp={unstable} slab={check_slab()}")


if __name__ == "__main__":
    main()
