#!/usr/bin/env python3
"""Independent exact checker for the shifted-range risk measure note on
arXiv:2612.31397v1 (Benyamine, Grand-Clement, Petrik, Jordan, Durmus).

Usage: python3 -I -B check_independent_epistemic_mdp.py [--mutate 1|2|3]

All arithmetic is exact (fractions.Fraction). Every maximum over a policy
square or a mixing weight is taken over a finite candidate set that provably
contains a maximiser (vertices of max-of-affine functions; endpoints and kinks
of piecewise-linear functions), so the checks are not grid samples.

Checked claims
  A. rho_c(X) = max(essinf X, esssup X - c) on the 4-state sa-product example:
     unique optimum alpha=1 at delta_s1 (value 3c), beta=0 at delta_s2 (2c),
     and at mu=(1/2,1/2) policy (1,0) gives 2c < 9c/4 given by (1,1).
  B. For every mu=(w,1-w), the best of pi_inf=(0,0) and pi_sup=(1,1) attains
     the supremum over all stationary (alpha,beta) (exact, all w in [0,1]).
  C. Functional equation max_l [(1-l)s + g(l t)] = s + g(t-s), 0<=s<=t:
     holds for g=0, g=u, g=max(0,u-c); fails for g=k*u (0<k<1), g=min(u,c),
     g=max(0,u-c)/2 at some (s,t).
  D. Robust instance P_hedge: unique optima 1/3 at s1 and s2 (value 2/3),
     mixture value 1 for (1,1) vs 2/3 for (1/3,1/3), for every p in [0,1];
     the s-rectangular hull contains a kernel outside P_hedge.
Mutations (each must make the run exit 1):
  1: reward 5c/2 at (s2,risk) replaced by 3c  (uniqueness at s2 breaks)
  2: g=min(u,c) offered as a solution of the functional equation
  3: P_hedge reward at a2 set to 2 (optimum at s1 moves off 1/3)
"""
import sys
from fractions import Fraction as F
from itertools import product

MUT = 0
COUNT = [0]


def check(name, ok):
    COUNT[0] += 1
    if not ok:
        sys.stdout.write("FAIL " + name + "\n")
        sys.exit(1)


def rho(c, lo, hi):
    return max(lo, hi - c)


# ---------- A/B: ambiguity-averse example ----------
def s_terms(c, alpha, beta):
    """Return (essinf, esssup) of V(s1), V(s2) under policy (alpha, beta).
    s1: safe -> 2c; risk -> 4c w.p. p1 ~ U[0,1]. s2: safe -> 2c; risk -> r2 w.p. p2."""
    r2 = F(3) * c if MUT == 1 else F(5, 2) * c
    lo1 = 2 * c * (1 - alpha)
    hi1 = lo1 + 4 * c * alpha
    lo2 = 2 * c * (1 - beta)
    hi2 = lo2 + r2 * beta
    return lo1, hi1, lo2, hi2


def val(c, w, alpha, beta):
    lo1, hi1, lo2, hi2 = s_terms(c, alpha, beta)
    # p1, p2 independent on [0,1]^2: mu^T V affine with nonneg coefficients
    return rho(c, w * lo1 + (1 - w) * lo2, w * hi1 + (1 - w) * hi2)


def part_ab():
    for c in [F(1, 1000), F(1, 7), F(1), F(13, 3), F(1000)]:
        # value is a max of two affine functions of (alpha,beta): convex, so its
        # max over [0,1]^2 is at a vertex; uniqueness via affine pieces below.
        v = {ab: val(c, F(1), *ab) for ab in product([F(0), F(1)], repeat=2)}
        check("A_s1_value", max(v.values()) == 3 * c)
        # pieces at s1: 2c(1-a) and c+2ca; both < 3c for a<1  <=> piece(0)<3c and piece(1)<=3c
        # pieces at s1: lo(a) and hi(a)-c, affine in a; unique max at a=1 iff
        # both pieces are < 3c at a=0 and the attaining piece is the only one = 3c at a=1
        l0, h0, _, _ = s_terms(c, F(0), F(0))
        l1, h1, _, _ = s_terms(c, F(1), F(0))
        check("A_s1_slope", (l1 - l0) < 0 and ((h1 - c) - (h0 - c)) > 0)
        check("A_s1_unique", l0 < 3 * c and h0 - c < 3 * c and max(l1, h1 - c) == 3 * c and l1 < 3 * c)
        vs2 = [val(c, F(0), F(0), b) for b in (F(0), F(1))]
        # pieces at s2: 2c(1-b) (strictly decreasing) and c + (r2-2c) b - ... evaluate exactly
        lo_b1 = s_terms(c, F(0), F(1))
        piece2_at1 = lo_b1[3] - c
        piece2_at0 = 2 * c - c
        uniq2 = vs2[0] == 2 * c and piece2_at1 < 2 * c and piece2_at0 < 2 * c
        lo_b0 = s_terms(c, F(0), F(0))[2]
        check("A_s2_slope", (lo_b1[2] - lo_b0) < 0 and (piece2_at1 - piece2_at0) > 0)
        check("A_s2_unique_beta0", uniq2)
        half = F(1, 2)
        check("A_mix_10", val(c, half, F(1), F(0)) == 2 * c)
        check("A_mix_11", val(c, half, F(1), F(1)) == F(9, 4) * c)
        check("A_margin", val(c, half, F(1), F(1)) - val(c, half, F(1), F(0)) == c / 4)
        # B: for all w in [0,1] exactly. Each vertex value is max of two affine
        # functions of w; compare on the merged breakpoint set (endpoints + kinks).
        bps = {F(0), F(1)}
        verts = list(product([F(0), F(1)], repeat=2))
        fns = []
        for ab in verts:
            lo1, hi1, lo2, hi2 = s_terms(c, *ab)
            fns.append(((lo1 - lo2, lo2), (hi1 - hi2 - 0, hi2 - c)))
        for (a1, b1), (a2, b2) in fns:
            if a1 != a2:
                x = (b2 - b1) / (a1 - a2)
                if 0 <= x <= 1:
                    bps.add(x)
        lines = [l for pair in fns for l in pair]
        for i in range(len(lines)):
            for j in range(i + 1, len(lines)):
                (a1, b1), (a2, b2) = lines[i], lines[j]
                if a1 != a2:
                    x = (b2 - b1) / (a1 - a2)
                    if 0 <= x <= 1:
                        bps.add(x)
        ok = True
        for w in sorted(bps):
            best = max(val(c, w, F(0), F(0)), val(c, w, F(1), F(1)))
            for ab in verts:
                if val(c, w, *ab) > best:
                    ok = False
        check("B_inf_sup_attain_all_mu", ok)


# ---------- C: functional equation ----------
def lhs_fe(g, kinks, s, t):
    cands = {F(0), F(1)}
    for k in kinks:
        if t > 0 and 0 <= k / t <= 1:
            cands.add(k / t)
    return max((1 - l) * s + g(l * t) for l in cands)


def part_c():
    pts = []
    for t in [F(1, 3), F(1), F(2), F(7, 2), F(10)]:
        for k in range(0, 9):
            pts.append((t * k / 8, t))
    for c in [F(1, 2), F(1), F(3)]:
        sols = [("zero", lambda u: F(0), []), ("id", lambda u: u, []),
                ("shift", lambda u, c=c: max(F(0), u - c), [c])]
        if MUT == 2:
            sols.append(("min", lambda u, c=c: min(u, c), [c]))
        for name, g, kn in sols:
            ok = all(lhs_fe(g, kn, s, t) == s + g(t - s) for s, t in pts)
            check("C_solution_" + name, ok)
        bad = [("lin", lambda u: u / 2, []), ("min", lambda u, c=c: min(u, c), [c]),
               ("halfshift", lambda u, c=c: max(F(0), u - c) / 2, [c])]
        for name, g, kn in bad:
            check("C_nonsolution_" + name,
                  any(lhs_fe(g, kn, s, t) != s + g(t - s) for s, t in pts))
    # boundary values s=0, s=t, t=c for g = shift
    c = F(1)
    g = lambda u: max(F(0), u - c)
    for s, t in [(F(0), c), (c, c), (F(0), F(0)), (F(1, 2), c)]:
        check("C_boundary", lhs_fe(g, [c], s, t) == s + g(t - s))


# ---------- D: robust instance ----------
def hedge_val(x, p, state):
    r1, r2 = F(2), (F(2) if MUT == 3 else F(1))
    if state == 1:
        return x * r1 * p + (1 - x) * r2 * (1 - p)
    return x * r1 * (1 - p) + (1 - x) * r2 * p


def worst(x, state):
    return min(hedge_val(x, F(0), state), hedge_val(x, F(1), state))  # affine in p


def part_d():
    third = F(1, 3)
    for st in (1, 2):
        # worst(x) = min of two affine functions: concave, max at endpoint or kink
        # kink where the two affine pieces (p=0 and p=1) cross, computed, not assumed
        a0, b0 = hedge_val(F(1), F(0), st) - hedge_val(F(0), F(0), st), hedge_val(F(0), F(0), st)
        a1, b1 = hedge_val(F(1), F(1), st) - hedge_val(F(0), F(1), st), hedge_val(F(0), F(1), st)
        cands = {F(0), F(1)}
        if a0 != a1 and 0 <= (b1 - b0) / (a0 - a1) <= 1:
            cands.add((b1 - b0) / (a0 - a1))
        best = max(worst(x, st) for x in cands)
        check("D_value_%d" % st, best == F(2, 3) and worst(third, st) == F(2, 3))
        # uniqueness: concave PL with kink at 1/3, slopes nonzero on both sides
        left = worst(F(0), st) < F(2, 3)
        right = worst(F(1), st) < F(2, 3)
        check("D_unique_%d" % st, left and right)
    half = F(1, 2)
    for p in (F(0), F(1)):  # mixture values affine in p
        m11 = half * hedge_val(F(1), p, 1) + half * hedge_val(F(1), p, 2)
        m33 = half * hedge_val(third, p, 1) + half * hedge_val(third, p, 2)
        check("D_mixture", m11 == 1 and m33 == F(2, 3))
    # kernel with s1-row from p=1 and s2-row from p=0: P(s1,a1,w)=1 and P(s2,a1,w)=1
    # rows of P^(p): s1 -> (p, 1-p) on w for (a1, a2); s2 -> (1-p, p)
    row = lambda pp, st: (pp, 1 - pp) if st == 1 else (1 - pp, pp)
    mixed = (row(F(1), 1), row(F(0), 2))  # product of the two row projections
    # the s1 row determines p uniquely (p = P(s1,a1,w)); test that p
    p_forced = mixed[0][0]
    check("D_not_s_rectangular", (row(p_forced, 1), row(p_forced, 2)) != mixed)


def main():
    global MUT
    args = sys.argv[1:]
    if args:
        if len(args) != 2 or args[0] != "--mutate" or args[1] not in ("1", "2", "3"):
            sys.stdout.write("usage: python3 -I -B check_independent_epistemic_mdp.py [--mutate 1|2|3]\n")
            sys.exit(2)
        MUT = int(args[1])
    part_ab()
    part_c()
    part_d()
    sys.stdout.write("ALL PASS checks=%d mutate=%d\n" % (COUNT[0], MUT))


if __name__ == "__main__":
    main()
