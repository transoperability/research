#!/usr/bin/env python3
"""Independent exact check of the money-burning ratio claims for independent
bilateral trade (Babaioff-Nisan-Shaulker, arXiv:2611.05505, Table 1 entry
"General DSIC / Independent / Traders' Utility": > 1 and <= 1.355).

Written separately from the main verifier. Everything is exact (Fraction).
Utilities are NOT typed in by hand: for a step allocation rule x(s, b) the
script integrates x numerically-exactly (piecewise constant, midpoint rule
between breakpoints) to get the Myerson utilities
    u_B(s, b) = int_s^b x(s, z) dz,   u_S(s, b) = int_s^b x(z, b) dz,
checks monotonicity and the Lemma 3.6 inequality u_B + u_S <= (b - s) x(s, b)
(the WBB condition), and takes the SBB optimum as the best posted price over
ALL prices (Hagerty-Rogerson 1987; Copic-Ponsati 2016, as cited in the paper).

Checks
  A. 2x2 supports: FB <= (4/3) * best posted price, exhaustive small grid,
     all orderings of the four values (plus the near-extremal family of B).
  B. 3-block mechanism (2x2 lower bound): WBB + monotone on a dense grid for
     several parameter sets; exact TU ratio on a 2x2 family with
     eps << delta << 1/M increases towards 4/3 and stays below 4/3.
  C. 3-tier mechanism: WBB + monotone for many random threshold sets;
     zero burn on the three seller-low rectangles.
  D. 3x3 equalized instance: closed-form limit 308177/228433 and
     2479411780817/1837827712595 from (c, q2, A); exact finite ratio at
     M = 10^10 (report scales) > 1349/1000; a family with
     eps << delta1 << 1/M << Delta2 approaches the limit from below;
     the same at the sharper parameters (151/100, 363/1000, 57/50);
     every finite ratio stays below 1/0.738024.

usage: python3 -I -B check_independent_money_burning.py [--mutate 1|2|3]
  --mutate 1  use x1 = x2 in the 3-tier rule (must fail check C)
  --mutate 2  claim the 2x2 bound 5/4 instead of 4/3 (must fail check A/B)
  --mutate 3  move one seller probability by 1/9129 (must fail check D)
Exit code 0 = all checks pass; 1 = a check failed; 2 = bad usage.
"""
import sys
from fractions import Fraction as F
from itertools import product

MUT = 0


def fail(msg):
    sys.stdout.write("FAIL " + msg + "\n")
    sys.exit(1)


# ---------- generic tools ----------

def integral(f, lo, hi, cuts):
    """Exact integral of a piecewise-constant f over [lo, hi]."""
    if hi <= lo:
        return F(0)
    pts = sorted(set([lo, hi] + [c for c in cuts if lo < c < hi]))
    tot = F(0)
    for a, b in zip(pts, pts[1:]):
        tot += (b - a) * f((a + b) / 2)
    return tot


def utilities(x, s, b, cuts):
    ub = integral(lambda z: x(s, z), s, b, cuts)
    us = integral(lambda z: x(z, b), s, b, cuts)
    return ub, us


def probe_points(cuts, top):
    pts = set([F(0), top])
    for c in cuts:
        for d in (F(-1, 10 ** 9), F(0), F(1, 10 ** 9)):
            v = c + d * top
            if 0 <= v <= top:
                pts.add(v)
    srt = sorted(pts)
    for a, b in zip(srt, srt[1:]):
        pts.add((a + b) / 2)
    return sorted(pts)


def check_wbb_monotone(x, cuts, top, tag, zero_burn=None):
    pts = probe_points(cuts, top)
    for s in pts:
        for b in pts:
            if s > b:
                if x(s, b) != 0:
                    fail(tag + " trades with s > b")
                continue
            ub, us = utilities(x, s, b, cuts)
            if ub + us > (b - s) * x(s, b):
                fail(tag + " WBB violated at (%s, %s)" % (s, b))
            if zero_burn is not None and zero_burn(s, b):
                if ub + us != (b - s) * x(s, b):
                    fail(tag + " burn on a zero-burn rectangle")
    for i in range(len(pts) - 1):
        for v in pts:
            if x(pts[i + 1], v) > x(pts[i], v):
                fail(tag + " not non-increasing in s")
            if x(v, pts[i + 1]) < x(v, pts[i]):
                fail(tag + " not non-decreasing in b")


def tu_mech(x, S, pS, B, pB, cuts):
    es = sum(p * v for v, p in zip(S, pS))
    ts = F(0)
    ub_tot = F(0)
    us_tot = es
    for (s, ps), (b, pb) in product(zip(S, pS), zip(B, pB)):
        if s <= b:
            ub, us = utilities(x, s, b, cuts)
            ts += ps * pb * (ub + us)
            ub_tot += ps * pb * ub
            us_tot += ps * pb * us
    return es + ts, ub_tot, us_tot


def best_posted_price(S, pS, B, pB):
    es = sum(p * v for v, p in zip(S, pS))
    cand = sorted(set(S + B))
    more = [(a + b) / 2 for a, b in zip(cand, cand[1:])]
    best = es
    for q in cand + more:
        g = sum(ps * pb * (b - s) for (s, ps), (b, pb)
                in product(zip(S, pS), zip(B, pB)) if s <= q <= b)
        if es + g > best:
            best = es + g
    return best


def first_best(S, pS, B, pB):
    es = sum(p * v for v, p in zip(S, pS))
    return es + sum(ps * pb * max(b - s, 0) for (s, ps), (b, pb)
                    in product(zip(S, pS), zip(B, pB)))


# ---------- A: 2x2 upper bound ----------

def check_A():
    bound = F(5, 4) if MUT == 2 else F(4, 3)
    vals = [F(k, 6) for k in range(7)]
    probs = [F(k, 5) for k in range(1, 5)]
    worst = F(1)
    n = 0
    for s0, s1, b0, b1 in product(vals, repeat=4):
        if not (s0 <= s1 and b0 <= b1):
            continue
        for p, q in product(probs, repeat=2):
            S, pS, B, pB = [s0, s1], [p, 1 - p], [b0, b1], [q, 1 - q]
            fb = first_best(S, pS, B, pB)
            sb = best_posted_price(S, pS, B, pB)
            n += 1
            if sb == 0:
                continue
            r = fb / sb
            if r > bound:
                fail("A: FB/SBB = %s > %s at %s" % (r, bound, (S, pS, B, pB)))
            worst = max(worst, r)
    return n, worst


# ---------- B: 3-block mechanism ----------

def three_block(b, s, t):
    xm = (t - b) / (t + s - 2 * b)

    def x(sp, bp):
        if sp <= b and bp >= t:
            return F(1)
        if (sp <= b and b <= bp < t) or (b < sp <= s and bp >= t):
            return xm
        return F(0)
    return x


def check_B():
    for b, s, t in [(F(1, 5), F(2, 5), F(3, 5)), (F(1, 10), F(1, 9), F(1, 2)),
                    (F(99, 1000), F(101, 1000), F(111, 1000))]:
        x = three_block(b, s, t)
        check_wbb_monotone(x, [b, s, t], F(1), "B",
                           zero_burn=lambda sp, bp, b=b: sp <= b <= bp)
    out = []
    prev = F(0)
    # eps/delta -> 0 and delta*M -> 0 (the report's fixed eps/delta = 1e-3
    # stops near 1.33200 instead of 4/3)
    for M in [10, 100, 1000, 10000, 100000]:
        p = F(1, M)
        eps = F(1, M ** 3)
        dl = F(1, M ** 2)
        b, s = p - eps, p + eps
        t = s + dl
        x = three_block(b, s, t)
        S, pS = [F(0), s], [F(1, 2), F(1, 2)]
        B, pB = [b, F(1)], [1 - F(1, M), F(1, M)]
        tu, _, _ = tu_mech(x, S, pS, B, pB, [b, s, t])
        sb = best_posted_price(S, pS, B, pB)
        bound = F(5, 4) if MUT == 2 else F(4, 3)
        if first_best(S, pS, B, pB) > bound * sb:
            fail("B: FB/SBB > %s on the 2x2 family" % bound)
        r = tu / sb
        if not (prev < r < F(4, 3)):
            fail("B: 2x2 ratio not increasing below 4/3")
        prev = r
        out.append((M, r))
    if F(4, 3) - out[-1][1] > F(1, 10 ** 4):
        fail("B: 2x2 ratio does not approach 4/3")
    return out


# ---------- C: 3-tier mechanism ----------

def three_tier(b1, s1, t1, s2, t2):
    x2 = (t2 - s2) / (t2 - s1)
    x1 = x2 if MUT == 1 else (t1 - s1) / (t1 - b1) * x2

    def x(sp, bp):
        if sp <= s2 and t2 <= bp:
            return F(1)
        if sp <= s1 and t1 <= bp < t2:
            return x2
        if sp <= b1 and b1 <= bp < t1:
            return x1
        return F(0)
    return x, x1, x2


def lcg(seed):
    st = [seed]

    def nxt():
        st[0] = (st[0] * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        return st[0] >> 11
    return nxt


def check_C():
    rnd = lcg(20261224)
    sets = [[F(k, 7) for k in range(1, 7)]]
    for _ in range(25):
        raw = sorted(set(F(1 + rnd() % 997, 1000) for _ in range(12)))
        if len(raw) >= 6:
            pick = [raw[(i * (len(raw) - 1)) // 5] for i in range(6)]
            if len(set(pick)) == 6:
                sets.append(pick)
    for b1, s1, t1, b2, s2, t2 in sets:
        x, x1, x2 = three_tier(b1, s1, t1, s2, t2)
        check_wbb_monotone(x, [b1, s1, t1, b2, s2, t2], F(1), "C",
                           zero_burn=lambda sp, bp, b1=b1: sp <= b1 <= bp)
        if not (0 < x1 < x2 < 1):
            fail("C: 0 < x1 < x2 < 1 fails")
    return len(sets)


# ---------- D: 3x3 equalized instance ----------

def limit_from(c, q2, A):
    q1 = 1 - q2
    xa = q2 * (c - 1)
    p0 = A / (1 + xa + A)
    p1 = A * q1 / ((1 + xa + A) * (xa + A))
    p2 = 1 - p0 - p1
    # scaled gains of the three posted prices near 1, 1, c (times M)
    g0 = p0 * (q1 + q2 * c + A)
    g1 = p0 * (q2 * c + A) + p1 * (q2 * (c - 1) + A)
    g2 = A
    if not (g0 == g1 == g2 and p2 > 0):
        fail("D: equalization fails")
    es = p1 + p2 * c
    fb = es + A + p0 * (1 + xa) + p1 * xa
    return (p0, p1, p2), fb / (es + A)


def instance(M, pS, c, q2, A, eps, d1, D2):
    p1s, p2s = F(1, M), F(c) / M
    b1, s1 = p1s - eps, p1s + eps
    b2, s2 = p2s - eps, p2s + eps
    t1, t2 = s1 + d1, s2 + D2
    x, _, _ = three_tier(b1, s1, t1, s2, t2)
    S = [F(0), s1, s2]
    B = [b1, b2, F(1)]
    pB = [(1 - q2) * (1 - F(A) / M), q2 * (1 - F(A) / M), F(A) / M]
    cuts = [b1, s1, t1, b2, s2, t2]
    tu, ub, us = tu_mech(x, S, pS, B, pB, cuts)
    sb = best_posted_price(S, pS, B, pB)
    fb = first_best(S, pS, B, pB)
    return tu / sb, tu / fb, sb / fb


def check_D():
    ps, L1 = limit_from(F(3, 2), F(4, 11), F(8, 7))
    if ps != (F(4488, 9129), F(2156, 9129), F(2485, 9129)):
        fail("D: seller distribution differs from (4488, 2156, 2485)/9129")
    if L1 != F(308177, 228433):
        fail("D: clean limit differs")
    ps2, L2 = limit_from(F(151, 100), F(363, 1000), F(57, 50))
    if L2 != F(2479411780817, 1837827712595):
        fail("D: sharp limit differs")
    if not L1 < L2 < 1 / F(738024, 1000000):
        fail("D: limits out of order")
    Mk = 10 ** 20
    r2, _, _ = instance(Mk, list(ps2), F(151, 100), F(363, 1000), F(57, 50),
                        F(1, Mk ** 3), F(1, Mk ** 2), F(1, 10 ** 10))
    if not (L1 < r2 < L2 and L2 - r2 < F(1, 10 ** 9)):
        fail("D: sharp-parameter instance at M=10^20 not within 1e-9 below its limit")
    pS = list(ps)
    if MUT == 3:
        pS = [pS[0] + F(1, 9129), pS[1] - F(1, 9129), pS[2]]
    upper = 1 / F(738024, 1000000)
    # report's concrete scales: eps = 1e-8/M, d1 = 1e-4/M, Delta2 = 1/sqrt(M)
    M = 10 ** 10
    r, wf, sf = instance(M, pS, F(3, 2), F(4, 11), F(8, 7),
                         F(1, 10 ** 8 * M), F(1, 10 ** 4 * M), F(1, 10 ** 5))
    if not (F(1349, 1000) < r < upper):
        fail("D: M=10^10 ratio %s not in (1.349, 1/0.738024)" % float(r))
    conc = (r, wf, sf)
    # family with eps << d1 << 1/M << Delta2 -> limit from below
    fam = []
    prev = F(0)
    for k in [2, 4, 6, 8, 10]:
        Mk = 10 ** (2 * k)
        rk, wfk, _ = instance(Mk, pS, F(3, 2), F(4, 11), F(8, 7),
                              F(1, Mk ** 3), F(1, Mk ** 2), F(1, 10 ** k))
        if not (prev < rk < L1):
            fail("D: family ratio not increasing below the limit")
        prev = rk
        fam.append((Mk, rk, wfk))
    if L1 - fam[-1][1] > F(1, 10 ** 9):
        fail("D: family does not approach the limit")
    return conc, fam, L1, L2, r2


def main():
    global MUT
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "--mutate" and a[1] in ("1", "2", "3"):
        MUT = int(a[1])
    elif a:
        sys.stdout.write("usage: python3 -I -B check_independent_money_burning.py [--mutate 1|2|3]\n")
        return 2
    n, worst = check_A()
    sys.stdout.write("A 2x2 instances=%d max FB/SBB=%s (%.9f) <= 4/3\n" % (n, worst, float(worst)))
    out = check_B()
    for M, r in out:
        sys.stdout.write("B 2x2 M=%d TU_WBB/TU_SBB=%.9f\n" % (M, float(r)))
    sys.stdout.write("C 3-tier threshold sets checked=%d (WBB, monotone, zero burn)\n" % check_C())
    conc, fam, L1, L2, r2 = check_D()
    sys.stdout.write("D limits %s=%.12f  %s=%.12f\n" % (L1, float(L1), L2, float(L2)))
    sys.stdout.write("D sharp parameters M=10^20 TU ratio=%.12f\n" % float(r2))
    sys.stdout.write("D M=10^10 report scales: TU ratio=%.9f WBB/FB=%.9f SBB/FB=%.9f\n"
                     % tuple(float(v) for v in conc))
    for Mk, rk, wfk in fam:
        sys.stdout.write("D family M=10^%d TU ratio=%.12f WBB/FB=%.12f\n"
                         % (len(str(Mk)) - 1, float(rk), float(wfk)))
    sys.stdout.write("ALL CHECKS PASS\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
