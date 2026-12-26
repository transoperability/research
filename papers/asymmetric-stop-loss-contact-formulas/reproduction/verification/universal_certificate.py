#!/usr/bin/env python3
"""Exact rational helper functions for replay."""
from fractions import Fraction


class Poly:
    """Exact univariate polynomial over Q (coefficients low-to-high)."""
    def __init__(self, coeffs):
        c = [Fraction(x) for x in coeffs]
        while len(c) > 1 and c[-1] == 0:
            c.pop()
        self.c = c if c else [Fraction(0)]

    def __add__(self, o):
        o = o if isinstance(o, Poly) else Poly([o])
        n = max(len(self.c), len(o.c))
        return Poly([(self.c[i] if i < len(self.c) else 0) + (o.c[i] if i < len(o.c) else 0) for i in range(n)])

    def __radd__(self, o):
        return self + o

    def __sub__(self, o):
        o = o if isinstance(o, Poly) else Poly([o])
        n = max(len(self.c), len(o.c))
        return Poly([(self.c[i] if i < len(self.c) else 0) - (o.c[i] if i < len(o.c) else 0) for i in range(n)])

    def __rsub__(self, o):
        return Poly([o]) - self

    def __neg__(self):
        return Poly([-x for x in self.c])

    def __mul__(self, o):
        o = o if isinstance(o, Poly) else Poly([o])
        res = [Fraction(0)] * (len(self.c) + len(o.c) - 1)
        for i, a in enumerate(self.c):
            if a == 0:
                continue
            for j, b in enumerate(o.c):
                res[i + j] += a * b
        return Poly(res)

    def __rmul__(self, o):
        return self * o

    def __pow__(self, e):
        res = Poly([1])
        base = self
        while e:
            if e & 1:
                res = res * base
            base = base * base
            e >>= 1
        return res

    def __eq__(self, o):
        o = o if isinstance(o, Poly) else Poly([o])
        return self.c == o.c

    def deriv(self):
        if len(self.c) <= 1:
            return Poly([0])
        return Poly([self.c[i] * i for i in range(1, len(self.c))])

    def eval(self, x):
        x = Fraction(x)
        acc = Fraction(0)
        for coef in reversed(self.c):
            acc = acc * x + coef
        return acc


class Rat:
    """Exact rational function P(u)/Q(u) over Q."""
    def __init__(self, num, den=None):
        self.n = num if isinstance(num, Poly) else Poly([num])
        self.d = (den if isinstance(den, Poly) else Poly([den])) if den is not None else Poly([1])
        if self.d == Poly([0]):
            raise ZeroDivisionError("Zero denominator in Rat")

    def __add__(self, o):
        o = o if isinstance(o, Rat) else Rat(o)
        return Rat(self.n * o.d + o.n * self.d, self.d * o.d)

    def __radd__(self, o):
        return self + o

    def __sub__(self, o):
        o = o if isinstance(o, Rat) else Rat(o)
        return Rat(self.n * o.d - o.n * self.d, self.d * o.d)

    def __rsub__(self, o):
        return Rat(o) - self

    def __neg__(self):
        return Rat(-self.n, self.d)

    def __mul__(self, o):
        o = o if isinstance(o, Rat) else Rat(o)
        return Rat(self.n * o.n, self.d * o.d)

    def __rmul__(self, o):
        return self * o

    def __truediv__(self, o):
        o = o if isinstance(o, Rat) else Rat(o)
        return Rat(self.n * o.d, self.d * o.n)

    def __rtruediv__(self, o):
        return Rat(o) / self

    def __pow__(self, e):
        return Rat(self.n ** e, self.d ** e)

    def __eq__(self, o):
        o = o if isinstance(o, Rat) else Rat(o)
        return (self.n * o.d) == (o.n * self.d)

    def deriv(self):
        return Rat(self.n.deriv() * self.d - self.n * self.d.deriv(), self.d * self.d)

    def eval(self, x):
        return self.n.eval(x) / self.d.eval(x)


def lobatto_upper_3pt(a, b, m2, m3):
    """Exact Karlin-Studden 3-point upper principal measure on {a, u*, b} (m1 = 1)."""
    D = a + b - a * b - m2
    if D <= 0:
        raise ValueError("Degenerate moment triple (D <= 0)")
    u = ((a + b) * m2 - m3 - a * b) / D
    w_a = (-m3 + (b + 2 * u) * m2 - (2 * b * u + u * u) + b * u * u) / ((b - a) * ((a - u) ** 2))
    w_u = D / ((u - a) * (b - u))
    w_b = (m3 - (a + 2 * u) * m2 + (2 * a * u + u * u) - a * u * u) / ((b - a) * ((b - u) ** 2))
    return [(a, w_a), (u, w_u), (b, w_b)]


def strike_error(c, l, r, m, a=Fraction(0), b=Fraction(1)):
    """Exact strike minimax recovery error R*(c; m) on [l, r] subset [a, b]."""
    e = (c - l) * (r - c) / (r - l)
    fac = Fraction(1)
    if c > a:
        fac = min(fac, (m - a) / (c - a))
    if c < b:
        fac = min(fac, (b - m) / (b - c))
    return e * fac / 2
