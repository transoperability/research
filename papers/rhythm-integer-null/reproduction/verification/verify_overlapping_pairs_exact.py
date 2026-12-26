#!/usr/bin/env python3
"""Exact rational Markov-transfer verifier for overlapping rhythm-ratio pairs (L = 2..6).

Computes exact distributions of Z_L = 4*U_L - 5*V_L (with T_L = (9/4)*Z_L) under:
1. Null H0: i.i.d. Exp(1) durations (closed under finite exponential mixtures w*exp(-lam*x)).
2. Alternative H1 (c = 3/2): i.i.d. Unif[1, 3/2] durations (closed under piecewise
   polynomials on rational-endpoint subintervals of [1, 3/2]).

Verifies L = 2..6 exact critical values at alpha = 1/20, exact null tails, exact
non-randomized powers, L=3 central-event probabilities (81/5551 vs 33/50), and
non-monotone power drops due to discrete thresholds. Pure Fraction arithmetic
(Syntax checks: zero float literals, zero asserts, zero / or // operators).
"""

from collections import defaultdict
from fractions import Fraction
import sys


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def fdiv(a: Fraction, b: Fraction) -> Fraction:
    require(b != 0, "Division by zero")
    return a * Fraction(b.denominator, b.numerator)


def exp_step(
    dist_state: dict[tuple[Fraction, int], Fraction],
    bounds: list[tuple[Fraction, Fraction | None, int]],
) -> dict[tuple[Fraction, int], Fraction]:
    nxt: dict[tuple[Fraction, int], Fraction] = defaultdict(Fraction)
    one = Fraction(1, 1)
    for (lam, z), w in dist_state.items():
        w_over_lam = fdiv(w, lam)
        for a, b, r in bounds:
            nxt[(one + lam * a, z + r)] += w_over_lam
            if b is not None:
                nxt[(one + lam * b, z + r)] -= w_over_lam
    return {k: v for k, v in nxt.items() if v != 0}


def exp_marginal(dist_state: dict[tuple[Fraction, int], Fraction]) -> dict[int, Fraction]:
    probs: dict[int, Fraction] = defaultdict(Fraction)
    for (lam, z), w in dist_state.items():
        probs[z] += fdiv(w, lam)
    require(min(probs.values()) >= 0, "Negative null probability")
    require(sum(probs.values()) == Fraction(1, 1), "Null probabilities do not sum to 1")
    return dict(probs)


def uniform_step(
    poly_state: dict[tuple[Fraction, Fraction, int, int], Fraction],
    intervals: list[tuple[Fraction, Fraction, int]],
) -> dict[tuple[Fraction, Fraction, int, int], Fraction]:
    nxt: dict[tuple[Fraction, Fraction, int, int], Fraction] = defaultdict(Fraction)
    one = Fraction(1, 1)
    top = Fraction(3, 2)
    half = Fraction(1, 2)
    for (lo, hi, deg, z), w in poly_state.items():
        for a, b, r in intervals:
            pts = {one, top}
            for coef in (a, b):
                if coef != 0:
                    for endpoint in (lo, hi):
                        cand = fdiv(endpoint, coef)
                        if one < cand < top:
                            pts.add(cand)
            breaks = sorted(pts)
            for p, q in zip(breaks, breaks[1:]):
                mid = (p + q) * half
                right_x = hi if hi < b * mid else b * mid
                left_x = lo if lo > a * mid else a * mid
                if right_x <= left_x:
                    continue
                deg1 = deg + 1
                u = w * Fraction(2, deg1)
                if hi < b * mid:
                    nxt[(p, q, 0, z + r)] += u * (hi ** deg1)
                else:
                    nxt[(p, q, deg1, z + r)] += u * (b ** deg1)
                if lo > a * mid:
                    nxt[(p, q, 0, z + r)] -= u * (lo ** deg1)
                else:
                    nxt[(p, q, deg1, z + r)] -= u * (a ** deg1)
    return {k: v for k, v in nxt.items() if v != 0}


def uniform_marginal(
    poly_state: dict[tuple[Fraction, Fraction, int, int], Fraction],
) -> dict[int, Fraction]:
    probs: dict[int, Fraction] = defaultdict(Fraction)
    for (lo, hi, deg, z), w in poly_state.items():
        deg1 = deg + 1
        probs[z] += w * (hi ** deg1 - lo ** deg1) * Fraction(1, deg1)
    require(min(probs.values()) >= 0, "Negative alternative probability")
    require(sum(probs.values()) == Fraction(1, 1), "Alternative probabilities do not sum to 1")
    return dict(probs)


def main() -> int:
    zero = Fraction(0, 1)
    one = Fraction(1, 1)
    two = Fraction(2, 1)
    top = Fraction(3, 2)
    b_2_3 = Fraction(2, 3)
    b_4_5 = Fraction(4, 5)
    b_5_4 = Fraction(5, 4)
    alpha = Fraction(1, 20)

    exp_bounds = [
        (zero, b_2_3, 0),
        (b_2_3, b_4_5, -5),
        (b_4_5, b_5_4, 4),
        (b_5_4, top, -5),
        (top, None, 0),
    ]
    unif_intervals = [
        (zero, b_4_5, -5),
        (b_4_5, b_5_4, 4),
        (b_5_4, top, -5),
    ]

    d_state: dict[tuple[Fraction, int], Fraction] = {(one, 0): one}
    g_state: dict[tuple[Fraction, Fraction, int, int], Fraction] = {(one, top, 0, 0): two}

    expected = {
        2: (None, zero, zero),
        3: (8, Fraction(81, 5551), Fraction(33, 50)),
        4: (8, None, Fraction(163, 300)),
        5: (12, None, Fraction(839, 1875)),
        6: (11, None, Fraction(16331, 22500)),
    }

    summary_parts = []
    powers = {}
    for seq_len in range(2, 7):
        d_state = exp_step(d_state, exp_bounds)
        p_null = exp_marginal(d_state)

        g_state = uniform_step(g_state, unif_intervals)
        p_alt = uniform_marginal(g_state)

        # Expectation checks: E_0[Z_L] = 0, E_{c=3/2}[Z_L] = (L - 1) * 11/5
        mean_null = sum((Fraction(z, 1) * v for z, v in p_null.items()), zero)
        mean_alt = sum((Fraction(z, 1) * v for z, v in p_alt.items()), zero)
        require(mean_null == zero, f"Null mean nonzero at L={seq_len}: {mean_null}")
        require(
            mean_alt == (seq_len - 1) * Fraction(11, 5),
            f"Alt mean mismatch at L={seq_len}: {mean_alt}",
        )

        # Find smallest attainable z with P_0(Z_L >= z) <= 1/20
        tail = zero
        crit = None
        for z in sorted(p_null.keys(), reverse=True):
            pz = p_null[z]
            if pz > zero:
                if tail + pz > alpha:
                    break
                tail += pz
                crit = z

        power = sum((v for z, v in p_alt.items() if crit is not None and z >= crit), zero)
        powers[seq_len] = power

        exp_crit, exp_tail, exp_power = expected[seq_len]
        require(crit == exp_crit, f"Crit mismatch at L={seq_len}: {crit} vs {exp_crit}")
        if exp_tail is not None:
            require(tail == exp_tail, f"Tail mismatch at L={seq_len}: {tail} vs {exp_tail}")
        require(power == exp_power, f"Power mismatch at L={seq_len}: {power} vs {exp_power}")

        if seq_len == 3:
            require(p_null[8] == Fraction(81, 5551), "L=3 null central mismatch")
            require(p_alt[8] == Fraction(33, 50), "L=3 alt central mismatch")
            # Contrast with independent-pair approximation: (1/9)^2 = 1/81, (4/5)^2 = 16/25
            require(p_null[8] > Fraction(1, 81), "Expected overlapping > independent under H0")
            require(p_alt[8] > Fraction(16, 25), "Expected overlapping > independent under H1")

        summary_parts.append(f"L{seq_len}:crit={crit},pow={power}")

    # Verify non-monotone power drops at L=4 and L=5 before rising at L=6
    require(powers[3] > powers[4] > powers[5], "Expected power drop across L=3,4,5")
    require(powers[6] > powers[3], "Expected power recovery at L=6")

    print("OVERLAPPING_PAIRS_PASS " + " ".join(summary_parts) + " L3_null_central=81/5551")
    return 0


if __name__ == "__main__":
    sys.exit(main())
