#!/usr/bin/env python3
"""Reusable exact-rational toolkit for adaptive minimax duality on stop-loss curves.
  - global_opt_3regime(m, v): exact three-regime global optimizer for max alpha*(b-a)
  - legendre_separator_gap(k): exact rational midpoint gap Delta_k
  - hankel_r3_feasible(v, tau, alpha): rank-three Hausdorff localizing PSD test
  - ln_int_bounds(N, K): positive hyperbolic rational bounds for ln(N)
  - classify_noisy_regime(loss, adaptive): exact noisy minimax exponent and log-factor regime

Pure Python 3 stdlib (-I -B -O), ZERO float in exact checks, ZERO assert.
"""
from fractions import Fraction as F
import math


def global_opt_3regime(m, v):
    """Exact 3-regime global solution for max alpha*(b-a) on [0,1] for m in (0, 1/2], v in (0, m(1-m)).
    Proof basis (the midpoint-gap theorem W.2 and the global ceilings):
      For ANY feasible (a, b, alpha) with 0 <= a < b <= 1 and w = b - a:
        (1) Mean ceiling:    alpha*w = 2*(m - (1-alpha)*E[nu]) - 2*alpha*a <= 2*m.
        (2) Variance ceiling: v >= alpha*w^2/12 => alpha*w <= sqrt(12*alpha*v) <= 2*sqrt(3*v).
        (3) X(1-X) ceiling:  E_{U[a,b]}[X(1-X)] >= w(3-2w)/6 >= w/6 => alpha*w <= 6*(m(1-m) - v).
      Boundaries meet continuously at 3*v = m^2 (Regime A <-> B) and 3*(m^2 + v) = 2*m (Regime B <-> C).
    Returns dict with regime, a, b, alpha, opt_val (exact Fraction for B/C; opt_sq=12*v for A).
    """
    m, v = F(m), F(v)
    if not (F(0) < m <= F(1, 2) and F(0) < v < m * (1 - m)):
        raise ValueError("Require 0 < m <= 1/2 and 0 < v < m(1-m)")
    s = m * m + v
    if 3 * v <= m * m:
        return {"regime": "A", "alpha": F(1), "opt_sq": 12 * v, "ceiling": "2*sqrt(3v)"}
    elif 3 * s <= 2 * m:
        b_star = 3 * s / (2 * m)
        alpha_star = 4 * m * m / (3 * s)
        return {"regime": "B", "a": F(0), "b": b_star, "alpha": alpha_star, "opt_val": 2 * m, "ceiling": "2m"}
    else:
        alpha_c = 6 * (m * (1 - m) - v)
        return {"regime": "C", "a": F(0), "b": F(1), "alpha": alpha_c, "opt_val": alpha_c, "ceiling": "6(m(1-m)-v)"}


def legendre_separator_gap(k):
    """Exact rational midpoint stop-loss gap Delta_k for the Legendre polynomial P_{2k}(2x-1)."""
    if k < 1:
        raise ValueError("k >= 1 required")
    return F(math.comb(2 * k, k), 2 * (4 ** k) * (2 * k - 1) * (2 * k + 2))


def hankel_r3_feasible(v, tau, alpha):
    """Exact zero-float r=3 Hausdorff localizing PSD check on [-1/2, 1/2] for m=1/2, var=v, skew=tau."""
    v, tau, alpha = F(v), F(tau), F(alpha)
    if not (F(0) <= alpha <= F(1)):
        return False
    m0 = 1 - alpha
    mu2 = v - alpha / 12
    if m0 < 0 or mu2 < 0:
        return False
    d_pos = (m0 / 2) * (mu2 / 2 + tau) - mu2 * mu2
    d_neg = (m0 / 2) * (mu2 / 2 - tau) - mu2 * mu2
    return (mu2 / 2 + tau >= 0) and (mu2 / 2 - tau >= 0) and (d_pos >= 0) and (d_neg >= 0)


def ln_int_bounds(N, K=35):
    """Exact positive hyperbolic series rational bounds for ln(N), N >= 2."""
    if N < 2:
        raise ValueError("N >= 2 required")
    u = F(N - 1, N + 1)
    u2 = u * u
    lo = F(0)
    pw = u
    for k in range(K):
        lo += pw / (2 * k + 1)
        pw *= u2
    rem = pw / ((2 * K + 1) * (1 - u2))
    return 2 * lo, 2 * (lo + rem)


def classify_noisy_regime(loss, adaptive):
    """Return certified minimax regime for interior moment vectors M in int(K_r) under Gaussian noise."""
    if loss in ("L1", "L2") and adaptive:
        return "Theta((sigma^2 / q)^(2/5)) [ZERO LOG]"
    if loss == "L_inf" and adaptive:
        return "Theta((sigma^2 * ln q / q)^(2/5)) [LOG NECESSARY]"
    if loss == "L_inf" and not adaptive:
        return "Omega((sigma^2 / q)^(1/3)) .. O((sigma^2 * ln q / q)^(1/3)) [PASSIVE LOG OPEN]"
    return "Omega((sigma^2 / q)^(2/5))"


def _self_test():
    rb = global_opt_3regime(F(1, 4), F(1, 12))
    if not (rb["regime"] == "B" and rb["b"] == F(7, 8) and rb["alpha"] == F(4, 7) and rb["opt_val"] == F(1, 2)):
        raise RuntimeError("Regime B self-test failed")
    rc = global_opt_3regime(F(1, 4), F(1, 8))
    if not (rc["regime"] == "C" and rc["opt_val"] == F(3, 8)):
        raise RuntimeError("Regime C self-test failed")
    if legendre_separator_gap(1) != F(1, 16):
        raise RuntimeError("Delta_1 self-test failed")
    if not hankel_r3_feasible(F(1, 8), F(3, 160), F(3, 8)) or hankel_r3_feasible(F(1, 8), F(3, 160), F(3, 8) + F(1, 1000)):
        raise RuntimeError("Hankel r=3 self-test failed")
    ln4_lo, _ = ln_int_bounds(4)
    if not (ln4_lo > F(64, 49)):
        raise RuntimeError("ln(4) > 64/49 self-test failed")
    print("ADAPTIVE_DUALITY_PASS global_opt_3regime legendre_Delta hankel_r3 ln_int_bounds")


if __name__ == "__main__":
    _self_test()
