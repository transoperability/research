"""Independent exact implementation of ZD-rand (Orabona, arXiv:2612.40567v1, Section 6,
equations (17)-(18) and Proposition 8), written from the paper's definitions only.

Payoffs c_i >= -a. P_{-i}(t) = prod_{j != i} (1 + t c_j).
  x_all(c_{-i})      = int_0^{1/a} P_{-i}(t) dt
  x_just_B(c_{-i})   = (1/alpha - 1) int_{-1/B}^0 P_{-i}(t) dt        (B > 0)
  x_max(c_{-i})      = min{x_all, x_just_{M_{-i}}}, second term = +inf if M_{-i} <= 0
  Wealth_max(c)      = 1 + sum_i c_i x_max(c_{-i})
  psi(c)             = min{1, alpha * Wealth_max(c)}
  T(c) (= T_bin+)    = int_{-1/M}^0 P_{-j} / int_{-1/M}^{1/a} P_{-j}, c_j = M > 0; 1 if M <= 0.
All arithmetic is exact (fractions.Fraction); polynomials are coefficient lists.
"""
from fractions import Fraction as F


def pmul_linear(p, c):
    """p(t) * (1 + c t)."""
    out = [F(0)] * (len(p) + 1)
    for k, x in enumerate(p):
        out[k] += x
        out[k + 1] += x * c
    return out


def prod_poly(vals):
    p = [F(1)]
    for v in vals:
        p = pmul_linear(p, F(v))
    return p


def antider(p, x):
    """Value at x of the antiderivative of p vanishing at 0."""
    s = F(0)
    xp = F(x)
    for k, coef in enumerate(p):
        s += coef * xp / (k + 1)
        xp *= x
    return s


def integral(p, lo, hi):
    return antider(p, hi) - antider(p, lo)


def wealth_max(c, alpha, a=F(1)):
    c = [F(x) for x in c]
    alpha = F(alpha)
    a = F(a)
    n = len(c)
    W = F(1)
    for i in range(n):
        oth = c[:i] + c[i + 1:]
        P = prod_poly(oth)
        x_all = integral(P, F(0), 1 / a)
        Mi = max(oth) if oth else None
        if Mi is None or Mi <= 0:
            x = x_all
        else:
            x_just = (1 / alpha - 1) * integral(P, -1 / Mi, F(0))
            x = min(x_all, x_just)
        W += c[i] * x
    return W


def psi(c, alpha, a=F(1)):
    aw = F(alpha) * wealth_max(c, alpha, a)
    return min(F(1), aw), aw


def T_bin(c, a=F(1)):
    c = [F(x) for x in c]
    a = F(a)
    M = max(c)
    if M <= 0:
        return F(1)
    j = c.index(M)
    P = prod_poly(c[:j] + c[j + 1:])
    neg = integral(P, -1 / M, F(0))
    pos = integral(P, F(0), 1 / a)
    return neg / (neg + pos)
