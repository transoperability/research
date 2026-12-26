"""Independent checker for the DP facility-location notes on arXiv:2604.10443v1.

Usage: python3 -I -B check_independent_dp_facility.py [--mutate 1|2|3]

Domain V = [-1/2, 1/2] (m = 1).  Definitions follow the paper:
  q (Def 7.3), p_alpha (Def 7.4), DPExpMed_alpha density ~ exp(-eps/2 * p_alpha) (Def 7.5),
  CTM (Def 6.1), crossed set C (Def 4.2), SWDIFF (Def 2.6), KS distance (Def 6.3).
Checks:
  A. Eq. (11) of Thm 7.13 fails on stacked or tightly packed data; DPExpMed_{1/(n eps)}
     has SWDIFF >= 0.45/eps with probability >= 1/2 on D_tight (in CTM and SPM_{1/n})
     and SWDIFF >= 0.108/eps with probability >= 39/79 on D_mix (in CTM), including the
     truncation boundary case (n, eps) = (25, 2/25).
  B. A dataset with 2n/3 agents at m/2 and n/3 spread on [-m/2, 0] is NOT in CTM.
  C. Every dataset with a stack of k agents has KS >= k/(2n) to any continuous law
     (so Thm 6.7 fails for CTM datasets with ties).
  D. Clamping invariance (exhaustive small grid) and clamped sensitivity.
  E. 1D convex Gibbs tail Pr[gamma g > u] <= e^{-u} on piecewise-linear convex g.
  F. Phase-1 tail inequality with alpha_1 = min(1/2, 2/(n eps) + lambda).
  G. Lower-bound pair D1, D2: d_co = 2t, KS <= lambda, medians and gap slopes.
Mutations (each must make the run fail with rc 1):
  1: claim the dataset of check B is in CTM
  2: use s = floor(lambda n) + 1 instead of floor(lambda n) - 1 in check G
  3: tighten the Gibbs tail of check E to e^{-u}/2
"""
import math
import sys
from fractions import Fraction as Fr
from itertools import product

MUT = 0
COUNT = [0]


def ok(tag, cond):
    if not cond:
        sys.stdout.write("FAIL " + tag + "\n")
        sys.exit(1)
    COUNT[0] += 1


def med_index(n):
    return (n + 1) // 2  # ceil(n/2), 1-indexed


def median(xs):
    return xs[med_index(len(xs)) - 1]


def q_val(xs, a):
    n = len(xs)
    c = med_index(n)
    t = xs[c - 1]
    best = None
    if xs[0] <= a <= t:
        for i in range(1, n + 1):
            if xs[i - 1] <= a <= t:
                v = abs(c - i)
                best = v if best is None else min(best, v)
        return best
    if t < a <= xs[-1]:
        for i in range(1, n + 1):
            if t <= a <= xs[i - 1]:
                v = abs(c - i)
                best = v if best is None else min(best, v)
        return best
    return c


def p_alpha(xs, ell, am):
    # q is unimodal with minimum 0 at T(D): the minimum over the window is at the window
    # point nearest T(D).  Cross-checked against brute force below.
    t = median(xs)
    a = min(max(t, ell - am), ell + am)
    return q_val(xs, a)


def p_alpha_brute(xs, ell, am):
    cands = [ell - am, ell + am] + [x for x in xs if ell - am <= x <= ell + am]
    return min(q_val(xs, a) for a in cands)


def sw(xs, ell):
    return sum(abs(x - ell) for x in xs)


def swdiff(xs, ell):
    return sw(xs, ell) - sw(xs, median(xs))


def crossed(xs, ell):
    n = len(xs)
    c = med_index(n)
    t = xs[c - 1]
    if ell < t:
        return [i for i in range(1, n + 1) if i < c and ell <= xs[i - 1] <= t]
    if ell > t:
        return [i for i in range(1, n + 1) if i > c and t <= xs[i - 1] <= ell]
    return []


def in_ctm(xs):
    n = len(xs)
    c = med_index(n)
    g = [xs[i] - xs[i - 1] for i in range(1, n)]  # g[i-1] = x_{i+1} - x_i
    for i in range(1, c - 1):
        if g[i - 1] < g[i]:
            return False
    for i in range(c + 2, n + 1):  # d_i = x_i - x_{i-1} = g[i-2], nondecreasing for i > c
        if g[i - 2] < g[i - 3]:
            return False
    return True


def ks_to_cdf(xs, cdf):
    n = len(xs)
    vals = sorted(set(xs))
    worst = Fr(0)
    below = 0
    for v in vals:
        cnt = xs.count(v)
        worst = max(worst, abs(Fr(below, n) - cdf(v)), abs(Fr(below + cnt, n) - cdf(v)))
        below += cnt
    return worst


def unif_cdf(lo, hi):
    def f(x):
        if x <= lo:
            return Fr(0)
        if x >= hi:
            return Fr(1)
        return (x - lo) / (hi - lo)
    return f


def prob_far(xs, am, r, eps):
    """Pr[|L - T| >= r] for L ~ DPExpMed (density ~ exp(-eps/2 p_alpha)) on [-1/2, 1/2]."""
    t = median(xs)
    br = {Fr(-1, 2), Fr(1, 2), t - r, t + r}
    for x in xs + [t]:
        br.add(x - am)
        br.add(x + am)
    br = sorted(b for b in br if Fr(-1, 2) <= b <= Fr(1, 2))
    tot = 0.0
    far = 0.0
    for lo, hi in zip(br, br[1:]):
        mid = (lo + hi) / 2
        w = float(hi - lo) * math.exp(-float(eps) / 2 * p_alpha(xs, mid, am))
        tot += w
        if abs(mid - t) >= r:
            far += w
    return far / tot


def check_A():
    beta = Fr(1, 4)
    for n, eps in product([15, 51, 201, 1001], [Fr(1, 100), Fr(1, 10), Fr(1, 2), Fr(99, 100)]):
        if n * eps < 2:
            continue  # window alpha* m = 1/(n eps) must fit in V
        am = 1 / (n * eps)
        dstar = [Fr(0)] * n
        tight = [Fr(-1, 20) * am + Fr(i, 10 * (n - 1)) * am for i in range(n)]
        k = n // 3
        L = (n - k) // 2
        R = n - k - L
        h = Fr(1, 2) / max(L, R)
        w = min(am / 40, h / 2)
        mix = ([-i * h for i in range(1, L + 1)] + [i * h for i in range(1, R + 1)]
               + [-w + 2 * w * Fr(i, k - 1) for i in range(k)])
        for name, xs in (("Dstar", dstar), ("Dtight", tight), ("Dmix", mix)):
            xs = sorted(xs)
            t = median(xs)
            ok("A_median_inside_%s_%d" % (name, n), -am / 20 <= t <= am / 20)
            ok("A_ctm_%s_%d" % (name, n), in_ctm(xs))
            for ell in (t - am, t - am / 2, t + am / 3, t + am):
                ok("A_p_brute_%s_%d" % (name, n), p_alpha(xs, ell, am) == p_alpha_brute(xs, ell, am))
                ok("A_p_zero_%s_%d" % (name, n), p_alpha(xs, ell, am) == 0)
            ell = t + am / 2
            cr = len(crossed(xs, ell))
            # Eq. (11) claims |C| <= p - 1 = -1 here
            ok("A_eq11_fails_%s_%d" % (name, n), cr > p_alpha(xs, ell, am) - 1)
            # Thm 4.3 closed form agrees with direct SWDIFF
            closed = abs(ell - t) + 2 * sum(abs(xs[i - 1] - ell) for i in crossed(xs, ell))
            ok("A_thm43_%s_%d" % (name, n), closed == swdiff(xs, ell))
            lo_sw = min(swdiff(xs, t - am / 2), swdiff(xs, t + am / 2))
            # p = 0 on the window [T-am, T+am]; inner mass am, flank mass >= (39/40)*am
            # (truncation at dV loses at most |T| <= am/40), so Pr >= 1/2 for D_tight (T = 0)
            # and >= 39/79 for D_mix. Grid below avoids truncation; the boundary case
            # (25, 2/25) is checked separately after this loop.
            pf = prob_far(xs, am, am / 2, eps)
            ok("A_prob_%s_%d" % (name, n), pf >= (0.5 if name != "Dmix" else 39 / 79) - 1e-12)
            # SWDIFF >= lo_sw with probability >= 1/2 > beta; compare with m/(n eps^2) ln^2(1/beta)
            claimed_scale = (1 / (n * eps * eps)) * Fr(math.log(1 / beta) ** 2)
            ratio = lo_sw / claimed_scale
            if name in ("Dstar", "Dtight"):
                ok("A_size_%s_%d" % (name, n), lo_sw >= Fr(9, 20) / eps)
            else:
                ok("A_size_%s_%d" % (name, n), lo_sw >= Fr(27, 250) / eps)
            ok("A_ratio_grows_%s_%d" % (name, n), ratio >= Fr(n) * eps / 25)
        # KS memberships: Dtight in SPM_{1/n} (uniform law on its hull); Dstar in no SPM_lambda, lambda < 1/2
        lo, hi = tight[0], tight[-1]
        ok("A_tight_ks_%d" % n, ks_to_cdf(sorted(tight), unif_cdf(lo, hi)) <= Fr(1, n))

    # Small-eps CTM regression checks (post-release review: cluster half-width w = min(alpha* m/40, h/2))
    for n, eps in ((201, Fr(1, 100)), (3001, Fr(1, 1000))):
        am = 1 / (n * eps)
        k = n // 3
        L = (n - k) // 2
        R = n - k - L
        h = Fr(1, 2) / max(L, R)
        w = min(am / 40, h / 2)
        mix = sorted([-i * h for i in range(1, L + 1)] + [i * h for i in range(1, R + 1)]
                     + [-w + 2 * w * Fr(i, k - 1) for i in range(k)])
        ok("A_mix_small_eps_ctm_%d" % n, in_ctm(mix))
        t = median(mix)
        lo_sw = min(swdiff(mix, t - am / 2), swdiff(mix, t + am / 2))
        ok("A_mix_small_eps_sw_%d" % n, lo_sw >= Fr(27, 250) / eps)

    # Truncation boundary regression: (n, eps) = (25, 2/25)
    n, eps = 25, Fr(2, 25)
    am = 1 / (n * eps)
    k = n // 3
    L = (n - k) // 2
    R = n - k - L
    h = Fr(1, 2) / max(L, R)
    w = min(am / 40, h / 2)
    mix = sorted([-i * h for i in range(1, L + 1)] + [i * h for i in range(1, R + 1)]
                 + [-w + 2 * w * Fr(i, k - 1) for i in range(k)])
    t = median(mix)
    ok("A_mix_trunc_ctm_25", in_ctm(mix))
    ok("A_mix_trunc_prob_25", prob_far(mix, am, am / 2, eps) >= 39 / 79 - 1e-12)
    ok("A_mix_trunc_sw_25", min(swdiff(mix, t - am / 2), swdiff(mix, t + am / 2)) >= Fr(27, 250) / eps)


def check_B():
    for q in (5, 7, 33):
        n = 3 * q
        xs = sorted([Fr(1, 2)] * (2 * q) + [Fr(-1, 2) + Fr(i, 2 * (q - 1)) for i in range(q)])
        claim = in_ctm(xs)
        if MUT == 1:
            ok("B_mut_claims_ctm_%d" % n, claim)
        ok("B_dhalf_not_ctm_%d" % n, not claim)


def check_C():
    for n, k in ((15, 1), (15, 15), (51, 17), (101, 34)):
        xs = sorted([Fr(0)] * k + [Fr(-1, 2) + Fr(i, n) for i in range(n - k)])
        # left and right limits of any continuous CDF at 0 coincide, so KS >= k/(2n)
        jump = Fr(xs.count(Fr(0)), n)
        ok("C_stack_ks_%d_%d" % (n, k), jump / 2 >= Fr(k, 2 * n))
    dstar = [Fr(0)] * 21
    best = min(ks_to_cdf(dstar, unif_cdf(Fr(-w, 1000), Fr(w, 1000))) for w in range(1, 50))
    ok("C_dstar_ks_half", best >= Fr(1, 2))
    ok("C_dstar_ctm", in_ctm(dstar))


def clamp(x, a, b):
    return max(a, min(b, x))


def check_D():
    rng = range(-6, 7)
    for a, b in ((-3, 2), (0, 0), (-5, 5), (1, 4)):
        for x in rng:
            for ell in range(a, b + 1):
                for t in range(a, b + 1):
                    ok("D_inv", abs(x - ell) - abs(x - t) == abs(clamp(x, a, b) - ell) - abs(clamp(x, a, b) - t))
                for y in rng:
                    ok("D_sens", abs(abs(clamp(x, a, b) - ell) - abs(clamp(y, a, b) - ell)) <= b - a)


def gibbs_tail(xs, a, b, gamma, u):
    pts = sorted(set([a, b] + [clamp(x, a, b) for x in xs]))
    t = median(sorted(xs))
    g = lambda z: swdiff(sorted(xs), z)
    tot = 0.0
    tail = 0.0

    def mass(lo, hi):
        g0 = float(g(lo))
        g1 = float(g(hi))
        L = float(hi - lo)
        if L == 0:
            return 0.0
        s = (g1 - g0) / L
        if abs(s) < 1e-15:
            return L * math.exp(-gamma * g0)
        return math.exp(-gamma * g0) * (1 - math.exp(-gamma * s * L)) / (gamma * s)

    thr = u / gamma
    for lo, hi in zip(pts, pts[1:]):
        tot += mass(lo, hi)
        g0, g1 = float(g(lo)), float(g(hi))
        if g0 > thr and g1 > thr:
            tail += mass(lo, hi)
        elif g0 > thr or g1 > thr:
            z = float(lo) + (thr - g0) / (g1 - g0) * float(hi - lo)
            zf = Fr(z)
            tail += mass(zf, hi) if g1 > thr else mass(lo, zf)
    return tail / tot, (a <= t <= b)


def check_E():
    sets = [[Fr(i, 7) for i in (-3, -1, 0, 0, 2, 3, 3)],
            [Fr(0)] * 9,
            [Fr(i, 50) for i in range(-25, 26, 5)],
            [Fr(-1, 2)] * 4 + [Fr(1, 3)] * 5]
    for xs, (a, b), gamma, u in product(sets, ((Fr(-1, 2), Fr(1, 2)), (Fr(-1, 5), Fr(2, 5))),
                                        (0.5, 3.0, 40.0), (0.3, 1.0, 2.5, 6.0)):
        tail, inside = gibbs_tail(xs, a, b, gamma, u)
        if not inside:
            continue  # the lemma needs the minimiser of g inside [a, b]
        bound = math.exp(-u) / 2 if MUT == 3 else math.exp(-u)
        ok("E_gibbs", tail <= bound * (1 + 1e-9))
    # near-equality case: g linear from its zero on a long interval
    xs = [Fr(-1, 2)] * 6 + [Fr(1, 2)] * 5
    tail, _ = gibbs_tail(xs, Fr(-1, 2), Fr(1, 2), 200.0, 1.0)
    ok("E_tight", tail >= 0.99 * math.exp(-1.0) and tail <= math.exp(-1.0) * (1 + 1e-9))
    if MUT == 3:
        ok("E_mut_tight", tail <= math.exp(-1.0) / 2)


def check_F():
    for n, eps, lam in product([21, 101, 1001, 10001], [Fr(1, 100), Fr(1, 10), Fr(1, 2), Fr(99, 100)],
                               [Fr(0), Fr(1, 1000), Fr(1, 100), Fr(1, 10), Fr(1, 4)]):
        a1 = Fr(2) / (n * eps) + lam
        if a1 > Fr(1, 2):
            continue
        s = max(math.ceil(lam * n) - 1, 0)
        ok("F_geom", 1 / (1 - math.exp(-float(eps) / 4)) <= 6 / float(eps) * (1 + 1e-12))
        for k in range(0, n // 4 + 1, max(1, n // 40)):
            den = n // 2 - k + lam * n
            lhs = (Fr(6) / eps) / den + (lam * n + s) / den
            ok("F_tail_%d" % n, lhs <= 15 * a1)


def lb_pair(n, lam, t, s_override=None):
    c = (n + 1) // 2
    s = math.floor(lam * n) - 1 if s_override is None else s_override
    g = s - t
    grid = [Fr(-1, 2) + Fr(j, n) for j in range(1, n + 1)]
    kept = [grid[j - 1] for j in range(1, n + 1) if not (c - g + 1 <= j <= c + t)]
    d1 = sorted(kept + [Fr(-1, 2)] * s)
    d2 = sorted(kept + [Fr(-1, 2)] * (s - 2 * t) + [Fr(1, 2)] * (2 * t))
    a, b = grid[c - g - 1], grid[c + t]
    return d1, d2, a, b, s


def check_G():
    U = unif_cdf(Fr(-1, 2), Fr(1, 2))
    for n, lam in ((15, Fr(1, 5)), (25, Fr(1, 4)), (51, Fr(1, 10)), (101, Fr(1, 10)), (101, Fr(3, 101))):
        s = math.floor(lam * n) - 1
        if s < 2:
            continue
        for t in sorted(set([1, s // 2, max(1, s // 4)])):
            if MUT == 2:
                d1, d2, a, b, s2 = lb_pair(n, lam, t, s_override=math.floor(lam * n) + 1)
                ok("G_mut_ks", ks_to_cdf(d1, U) <= lam and ks_to_cdf(d2, U) <= lam)
            d1, d2, a, b, s = lb_pair(n, lam, t)
            diff = sum(abs(d1.count(v) - d2.count(v)) for v in set(d1 + d2)) // 2
            ok("G_dco", diff == 2 * t)
            ok("G_ks", ks_to_cdf(d1, U) <= lam and ks_to_cdf(d2, U) <= lam)
            ok("G_width", b - a == Fr(s + 1, n))
            ok("G_medians", median(d1) <= a and median(d2) >= b)
            mid = (a + b) / 2
            e = (b - a) / 10
            ok("G_slope1", (sw(d1, mid + e) - sw(d1, mid)) / e == 2 * t + 1)
            ok("G_slope2", (sw(d2, mid + e) - sw(d2, mid)) / e == -(2 * t - 1))
            ok("G_mid", swdiff(d1, mid) >= (2 * t + 1) * (b - a) / 2 and swdiff(d2, mid) >= (2 * t - 1) * (b - a) / 2)


def main():
    global MUT
    args = sys.argv[1:]
    if args:
        if len(args) != 2 or args[0] != "--mutate" or args[1] not in ("1", "2", "3"):
            sys.stdout.write("usage: python3 -I -B check_independent_dp_facility.py [--mutate 1|2|3]\n")
            sys.exit(2)
        MUT = int(args[1])
    for f in (check_A, check_B, check_C, check_D, check_E, check_F, check_G):
        f()
    if MUT:
        sys.stdout.write("MUTATION %d NOT DETECTED\n" % MUT)
        sys.exit(0)
    sys.stdout.write("ALL OK checks=%d\n" % COUNT[0])


if __name__ == "__main__":
    main()
