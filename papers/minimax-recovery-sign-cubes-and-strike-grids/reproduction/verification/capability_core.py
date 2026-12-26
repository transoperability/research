#!/usr/bin/env python3
"""Exact rational helper functions for replay."""
from fractions import Fraction
import itertools


def crossing_strike_at_point(c, l, r, m):
    """Exact rational R(c; l, r, m) on [0, 1] for l <= c <= r."""
    if c <= l or c >= r:
        return Fraction(0)
    e = (c - l) * (r - c) / (r - l)
    w = (Fraction(1) - m) / (Fraction(1) - c) if c <= m else (m / c)
    return e * w / 2


def robust_synergy_exact(etas):
    """Exact minimax error R(ALL; eta) = min(1, eta_h + sum_{i<h} min(eta_i, 1))
    plus constructive expectation-difference witness (z, [w_1..w_{h-1}]).
    """
    etas = [Fraction(x) for x in etas]
    h = len(etas)
    eta_h = etas[-1]
    caps = [min(e, Fraction(1)) for e in etas[:-1]]
    z = min(Fraction(1), eta_h + sum(caps))
    # Distribute negative sum = -(z - min(z, eta_h)) across w_i in [-caps[i], 0]
    need = z - min(z, eta_h)
    ws = []
    for cap in caps:
        take = min(cap, need)
        ws.append(-take)
        need -= take
    return z, ws


def in_span_mod_const(target, obs_list):
    """Exact rational Gaussian elimination checking whether target in span({1} U obs_list)."""
    # Build matrix with rows = [1..1] + obs_list, check if target is in row space
    n = len(target)
    basis = [[Fraction(1)] * n] + [[Fraction(x) for x in v] for v in obs_list]
    pivots = []
    for row in basis:
        r = row[:]
        for col, prow in pivots:
            if r[col] != 0:
                fac = r[col]
                r = [r[j] - fac * prow[j] for j in range(n)]
        pcol = next((j for j in range(n) if r[j] != 0), None)
        if pcol is not None:
            inv = Fraction(1) / r[pcol]
            r = [x * inv for x in r]
            pivots.append((pcol, r))
    # Reduce target
    t = [Fraction(x) for x in target]
    for col, prow in pivots:
        if t[col] != 0:
            fac = t[col]
            t = [t[j] - fac * prow[j] for j in range(n)]
    return all(x == 0 for x in t)


def minimal_capability_circuits(target, obs_list):
    """Return all inclusion-minimal subsets S of range(len(obs_list)) that recover target mod constants."""
    m = len(obs_list)
    minimal = []
    for r in range(m + 1):
        for comb in itertools.combinations(range(m), r):
            s = set(comb)
            if any(prev.issubset(s) for prev in minimal):
                continue
            if in_span_mod_const(target, [obs_list[i] for i in comb]):
                minimal.append(s)
    return minimal


def euclidean_variance(points, weights):
    """Exact rational sum_i w_i ||v_i||^2 - ||sum_i w_i v_i||^2."""
    d = len(points[0])
    mean = [sum(w * p[j] for p, w in zip(points, weights)) for j in range(d)]
    e_sq = sum(w * sum(p[j] * p[j] for j in range(d)) for p, w in zip(points, weights))
    mean_sq = sum(x * x for x in mean)
    return e_sq - mean_sq
