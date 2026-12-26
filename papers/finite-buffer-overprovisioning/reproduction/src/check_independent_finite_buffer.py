#!/usr/bin/env python3
"""Independent exact check of the finite-buffer claims (arXiv:2610.19179 model, buffer size B).

Usage: python3 -I -B check_independent_finite_buffer.py [--mutate 1|2|3]

Written from the model description, not from the authors' verifier:
  C1  per-server chain built from the step rule (accept w.p. p if Q<B, then serve w.p. mu
      if Q+>=1), stationary law solved by exact Gaussian elimination; compared with the
      closed-form reciprocal blocking formula and the flow-balance identity.
  C2  pi_B strictly decreasing in B, strictly increasing in p, limit 1-mu as p -> 1.
  C3  many-server limit: 1/pi_B(1/m, x/m) -> 1 + x + ... + x^B (gap shrinks in m).
  C4  stationary threshold x_B(lam) by exact bisection; B=2, lam=1/2 equals (sqrt5-1)/2;
      lower bound 1+(1-lam)lam^B < alpha for all B, lam; upper bound alpha <= 1+2(1-lam)lam^B
      under 4(B+1)(1-lam)lam^B <= 1 AND lam^(B+1) < 1/2; without the second condition the
      upper bound is false (B=1, lam=9/10: alpha = 10 > 1.18).
  C5  stationary no-regret single-queue utility >= Hamacher sum rho/(1+rho) for B=2,3,6,
      equality at B=1 with normalized odds; pathwise-type inequality mu*F <= (1-mu)*R + B
      in stationary frequencies.
  C6  rotating-epoch lower bound: regret inequality including the queue's own-server epochs
      (term mu/m) holds once m is large, fails for small m.
  C7  values at lam = B/(B+1).
Mutations (each must end with rc=1):
  1  exponent (1-p)^k instead of (1-p)^(k-1) in the reciprocal formula
  2  lower bound 1 + lam^B (factor (1-lam) dropped)
  3  rotating-epoch regret inequality with m = 2 servers per active fraction
"""
import sys
from fractions import Fraction as Fr
from itertools import product

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in ("1", "2", "3"):
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    sys.stdout.write("usage: python3 -I -B check_independent_finite_buffer.py [--mutate 1|2|3]\n")
    sys.exit(2)

COUNT = [0]


def need(cond, tag):
    if not cond:
        sys.stdout.write("FAIL " + tag + "\n")
        sys.exit(1)
    COUNT[0] += 1


def chain(p, mu, B):
    """Transition matrix on {0..B} from the step rule."""
    P = [[Fr(0)] * (B + 1) for _ in range(B + 1)]
    for q in range(B + 1):
        outs = []
        if q < B:
            outs.append((q + 1, p))
            outs.append((q, 1 - p))
        else:
            outs.append((q, Fr(1)))
        for q1, w in outs:
            if q1 >= 1:
                P[q][q1 - 1] += w * mu
                P[q][q1] += w * (1 - mu)
            else:
                P[q][q1] += w
    return P


def stationary(P):
    n = len(P)
    # rows: (P^T - I) pi = 0, replace last row by sum = 1
    A = [[P[j][i] - (1 if i == j else 0) for j in range(n)] + [Fr(0)] for i in range(n)]
    A[n - 1] = [Fr(1)] * n + [Fr(1)]
    for c in range(n):
        r = c
        while A[r][c] == 0:
            r += 1
        A[c], A[r] = A[r], A[c]
        piv = A[c][c]
        A[c] = [v / piv for v in A[c]]
        for r2 in range(n):
            if r2 != c and A[r2][c] != 0:
                f = A[r2][c]
                A[r2] = [a - f * b for a, b in zip(A[r2], A[c])]
    return [A[i][n] for i in range(n)]


def recip_formula(p, mu, B):
    rho = mu / (1 - mu)
    e = 0 if MUT != 1 else 1
    return 1 + sum((1 - p) ** (k - 1 + e) / p ** k * rho ** k for k in range(1, B + 1))


def S(x, B):
    return sum(x ** k for k in range(B + 1))


# C1
grid_p = [Fr(1, 7), Fr(1, 4), Fr(1, 2), Fr(5, 6)]
grid_mu = [Fr(1, 9), Fr(1, 3), Fr(3, 5), Fr(9, 10)]
for B in range(1, 7):
    for p, mu in product(grid_p, grid_mu):
        pi = stationary(chain(p, mu, B))
        need(sum(pi) == 1 and min(pi) > 0, "C1_dist")
        need(1 / pi[B] == recip_formula(p, mu, B), "C1_reciprocal B=%d" % B)
        need(p * (1 - pi[B]) == mu * (1 - (1 - p) * pi[0]), "C1_flow")

# C2
for p, mu in product(grid_p, grid_mu):
    prev = None
    for B in range(1, 8):
        v = 1 / recip_formula(p, mu, B)
        if prev is not None:
            need(v < prev, "C2_dec_B")
        prev = v
for mu in grid_mu:
    for B in (1, 2, 5):
        vals = [1 / recip_formula(Fr(k, 50), mu, B) for k in range(1, 50)]
        need(all(a < b for a, b in zip(vals, vals[1:])), "C2_inc_p")
        need(vals[-1] < 1 - mu, "C2_below_limit")
        need(1 / recip_formula(Fr(1), mu, B) == 1 - mu, "C2_limit_p1")

# C3
for B in (1, 2, 3, 5):
    for x in (Fr(1, 2), Fr(1), Fr(3, 2)):
        gaps = []
        for m in (10, 100, 1000, 10000):
            gaps.append(abs(recip_formula(Fr(1, m), x / m, B) - S(x, B)))
        need(all(a > b for a, b in zip(gaps, gaps[1:])) and gaps[-1] < Fr(1, 100), "C3_limit")


def root(lam, B, steps=70):
    t = 1 / (1 - lam)
    lo, hi = Fr(0), Fr(2)
    while S(hi, B) < t:
        hi *= 2
    for _ in range(steps):
        mid = (lo + hi) / 2
        if S(mid, B) < t:
            lo = mid
        else:
            hi = mid
    return lo, hi


# C4
lo, hi = root(Fr(1, 2), 2)
need(lo * lo + lo < 1 <= hi * hi + hi, "C4_golden_bracket")
need((2 * lo + 1) ** 2 < 5 <= (2 * hi + 1) ** 2, "C4_sqrt5")
for B in (1,):
    for lam in (Fr(1, 4), Fr(1, 2), Fr(3, 4)):
        lo, hi = root(lam, B)
        need(lo / lam < 1 / (1 - lam) <= hi / lam, "C4_B1_recovers")
cond_hits = 0
lams = [Fr(k, 20) for k in range(1, 20)]
for B in range(1, 13):
    for lam in lams:
        lb = 1 + (1 - lam) * lam ** B if MUT != 2 else 1 + lam ** B
        need(S(lam * lb, B) < 1 / (1 - lam), "C4_lower B=%d lam=%s" % (B, lam))
        if 4 * (B + 1) * (1 - lam) * lam ** B <= 1 and 2 * lam ** (B + 1) < 1:
            ub = 1 + 2 * (1 - lam) * lam ** B
            need(S(lam * ub, B) >= 1 / (1 - lam), "C4_upper_corrected")
            cond_hits += 1
need(cond_hits > 100, "C4_cond_coverage")
# the upper bound as stated (without lam^(B+1) < 1/2) is false: B=1, lam=9/10
lam, B = Fr(9, 10), 1
need(4 * (B + 1) * (1 - lam) * lam ** B <= 1, "C4_cex_condition_holds")
need(S(lam * (1 + 2 * (1 - lam) * lam ** B), B) < 1 / (1 - lam), "C4_cex_bound_fails")
need(1 / (1 - lam) > 1 + 2 * (1 - lam) * lam ** B, "C4_cex_alpha1_is_10")

# C5
def util(ps, mus, B):
    return sum(p * (1 - 1 / recip_formula(p, mu, B)) for p, mu in zip(ps, mus))


mu_sets = [(Fr(1, 2), Fr(1, 10), Fr(3, 10)), (Fr(1, 3), Fr(1, 3)), (Fr(2, 3), Fr(1, 5), Fr(1, 20))]
for mus in mu_sets:
    rho = sum(m / (1 - m) for m in mus)
    ham = rho / (1 + rho)
    odds = [(m / (1 - m)) / rho for m in mus]
    need(util(odds, mus, 1) == ham, "C5_B1_equality")
    # stationary no-regret policy: every arm has the same acceptance level c.
    # At level c = ham, the probability p_j solving 1 - pi_B(p_j, mu_j) = c is found by
    # bisection; sum_j p_j >= 1 means the no-regret level for buffer B is >= ham.
    for B in (2, 3, 6):
        tot = Fr(0)
        for mu in mus:
            lo, hi = Fr(0), Fr(1)
            for _ in range(60):
                mid = (lo + hi) / 2
                if 1 / recip_formula(mid, mu, B) < 1 - ham:
                    lo = mid
                else:
                    hi = mid
            tot += lo
        need(tot > 1, "C5_floor_B=%d" % B)
for p, mu in product(grid_p, grid_mu):
    for B in (1, 2, 4):
        piB = 1 / recip_formula(p, mu, B)
        F = piB
        R = p * (1 - piB)
        need(mu * F <= (1 - mu) * R, "C5_pathwise_stationary")

# C6  arbitrary tie-breaking; per-step rates; own-server epochs counted
for lam in (Fr(1, 4), Fr(1, 2), Fr(3, 4)):
    for B in (1, 2, 10, 100):
        eta = lam * (1 - lam) / 100
        mu = lam - eta
        E = Fr(int(8 * B / (eta * (1 - mu))) + 1)
        f = 1 - lam + 2 * eta
        need(mu + B / E < lam, "C6_unstable")
        m_big = 1
        while not (mu / m_big + B / E < eta):
            m_big += 1
        m_small = 2 if MUT == 3 else m_big
        hind = (1 - f) + mu / m_small
        need(hind < mu - B / E, "C6_regret m=%d" % m_small)
        need(m_big > 8, "C6_needs_many_servers")
        hind_small = (1 - f) + mu / 2
        need(not (hind_small < mu - B / E), "C6_small_m_breaks")
        alpha = mu / (f * lam)
        need(alpha > Fr(9, 10) / (1 - lam), "C6_alpha")

# C7
for B in range(1, 30):
    lam = Fr(B, B + 1)
    need(S(Fr(1), B) == 1 / (1 - lam), "C7_x_is_1")
    need(1 / lam == 1 + Fr(1, B), "C7_stat")
    need((2 - lam) / (2 * (1 - lam)) == Fr(B + 2, 2), "C7_rand")
    need(1 / (1 - lam) == B + 1, "C7_multi")

sys.stdout.write("PASS check_independent_finite_buffer CHECKS=%d\n" % COUNT[0])
