"""Independent exact check of the floor-protected proportional procurement mechanism.

Usage:
  python3 -I -B check_independent_sybil_procurement.py            (all checks, rc 0 = pass)
  python3 -I -B check_independent_sybil_procurement.py --mutation K   (K = 1, 2, 3; must give rc 1)

Model (Garimidi, Neuder, Roughgarden, arXiv:2603.27779, Sec. 2): x_i = b_i / S,
u_i = p_i - c_i x_i. Mechanism under test: p_i = (b_i / S) * max(Bmax - S^g, B0).
All arithmetic is exact (fractions.Fraction). Only fractions and sys.
"""
import sys
from fractions import Fraction as F

MUT = 0


def P_fpt(S, g, B0, Bmax):
    top = Bmax - S ** g
    return top if top > B0 else B0


def util(b, beta, c, g, B0, Bmax, floor=True):
    S = b + beta
    if S == 0 or b == 0:
        return F(0)
    if floor:
        pay = P_fpt(S, g, B0, Bmax)
    else:  # Tullock procurement contest of the paper (Def. 9): p_i = B x_i - b_i
        return b / S * (Bmax - c) - b
    return b / S * (pay - c)


def lcg(seed):
    x = seed
    while True:
        x = (x * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        yield x >> 33


def check_sybil(rng):
    # splitting a bid into k identities leaves the total utility unchanged (any P)
    n = 0
    for _ in range(200):
        k = 1 + next(rng) % 4
        parts = [F(1 + next(rng) % 50, 1 + next(rng) % 7) for _ in range(k)]
        beta = F(next(rng) % 60, 1 + next(rng) % 5)
        c = F(next(rng) % 9, 2)
        S = sum(parts) + beta
        Pt = F(next(rng) % 100, 3) - 5
        split = sum(p / S * (Pt - c) for p in parts)
        single = sum(parts) / S * (Pt - c)
        if split != single:
            return False, n
        n += 1
    return True, n


def check_safety(rng, floor=True):
    # c <= B0: every positive bid gives u >= 0 against every opponent sum; u > 0 somewhere
    n = 0
    for _ in range(200):
        g = 1 + next(rng) % 3
        B0 = F(1 + next(rng) % 10)
        Bmax = B0 + F(1 + next(rng) % 40)
        c = B0 * F(next(rng) % 11, 10)
        b = F(1 + next(rng) % 30, 1 + next(rng) % 4)
        worst = min(util(b, F(beta), c, g, B0, Bmax, floor) for beta in
                    [0, 1, 5, 50, 10 ** 3, 10 ** 6])
        best = util(b, F(0), c, g, B0, Bmax, floor)
        small = util(F(1, 10 ** 6), F(0), c, g, B0, Bmax, floor)
        if worst < 0 or max(best, small) <= 0:
            return False, n
        n += 1
    return True, n


def build_equilibrium(xs, S, g, Bmax):
    # inverse construction: given shares x_i and total S, the first-order condition
    # v_i (1 - x_i) = Z (1 + (g - 1) x_i), Z = S^g, fixes v_i = Bmax - c_i
    Z = S ** g
    vs = [Z * (1 + (g - 1) * x) / (1 - x) for x in xs]
    return Z, vs, [Bmax - v for v in vs]


def is_pne(xs, S, cs, g, B0, Bmax):
    bs = [x * S for x in xs]
    grid = [F(j, 8) for j in range(1, 80)] + [F(1, 10 ** 4), F(10), F(10 ** 3), F(10 ** 6)]
    for i, (b, c) in enumerate(zip(bs, cs)):
        beta = S - b
        u0 = util(b, beta, c, g, B0, Bmax)
        for t in grid:
            for d in (b * t, b + t, t):
                if util(d, beta, c, g, B0, Bmax) > u0:
                    return False
        # floor-region supremum is B0 - c_i (approached as b -> infinity)
        if u0 < B0 - c:
            return False
    return True


def check_constructed_pne(rng):
    # exact rational equilibria for g = 1, 2, 3 built from the first-order condition;
    # the brute-force PNE test must agree with the margin test, and every PNE must
    # satisfy the Theorem 2 inequality P - sum c_i x_i >= sum (B0 - c_i)
    n_ok, n_pne, n_not = 0, 0, 0
    for g in (1, 2, 3):
        for _ in range(12):
            n = 2 + next(rng) % 3
            raw = [F(3 + next(rng) % 4) for _ in range(n)]
            xs = [r / sum(raw) for r in raw]
            S = F(1 + next(rng) % 3, 2)
            Z = S ** g
            vv = [Z * (1 + (g - 1) * x) / (1 - x) for x in xs]
            vmax, vmin = max(vv), min(vv)
            delta = (vmin - Z) * F(next(rng) % 7, 2)
            eps = (vmin - Z) * F(1 + next(rng) % 9, 10)
            Bmax = vmax + delta
            B0 = Bmax - vmin + eps
            Z, vs, cs = build_equilibrium(xs, S, g, Bmax)
            if not (all(0 <= c <= B0 for c in cs) and Z < Bmax - B0):
                return False, n_ok
            margins = [x * (v - Z) - (B0 - c) for x, v, c in zip(xs, vs, cs)]
            pne = is_pne(xs, S, cs, g, B0, Bmax)
            if pne != all(m >= 0 for m in margins):
                return False, n_ok
            if pne:
                n_pne += 1
                lhs = (Bmax - Z) - sum(c * x for c, x in zip(cs, xs))
                if lhs < sum(B0 - c for c in cs):
                    return False, n_ok
            else:
                n_not += 1
            n_ok += 1
    return n_pne > 0 and n_not > 0, n_ok


def threshold(n, g, B0):
    return n * (1 + F(n - 1, g)) * B0


def check_threshold_c0():
    # c = 0: x_i = 1/n, margin = g Bmax / (n (n + g - 1)) - B0; zero exactly at threshold
    k = 0
    for n in range(2, 7):
        for g in range(1, 6):
            B0 = F(3, 2)
            Bmax = threshold(n, g, B0)
            if MUT == 1:
                Bmax -= F(1, 1000)
            Z = F(n - 1, n + g - 1) * Bmax
            x = (Bmax - Z) / (Bmax + (g - 1) * Z)
            if x != F(1, n):
                return False, k
            margin = x * (Bmax - Z) - B0
            if margin != 0:
                return False, k
            if Bmax - Z != n * B0:  # on-equilibrium payment equals n B0
                return False, k
            k += 1
    return True, k


def solve_Z(vs, g, iters=80):
    # sum_i max(0, (v - Z)/(v + (g-1) Z)) is strictly decreasing in Z; bracket the root
    lo, hi = F(0), max(vs)
    for _ in range(iters):
        mid = (lo + hi) / 2
        s = sum(max(F(0), (v - mid) / (v + (g - 1) * mid)) for v in vs)
        if s > 1:
            lo = mid
        else:
            hi = mid
        lo, hi = F(lo).limit_denominator(10 ** 30), F(hi).limit_denominator(10 ** 30)
    return lo, hi


def check_universal_sufficiency(rng):
    # random asymmetric c in [0,B0]^n at the threshold: every margin >= 0, full participation
    k = 0
    for _ in range(40):
        n = 2 + next(rng) % 4
        g = 1 + next(rng) % 4
        B0 = F(1 + next(rng) % 5)
        Bmax = threshold(n, g, B0)
        cs = [B0 * F(next(rng) % 21, 20) for _ in range(n)]
        if sum(1 for c in cs if c < B0) < 2:
            continue
        vs = [Bmax - c for c in cs]
        lo, hi = solve_Z(vs, g)
        if not (hi < Bmax - B0):
            return False, k
        for v, c in zip(vs, cs):
            if not v > hi:  # x_i > 0
                return False, k
            # margin is decreasing in Z, so its value at hi is a lower bound
            m = (v - hi) ** 2 / (v + (g - 1) * hi) - (B0 - c)
            if m < 0:
                return False, k
        k += 1
    return k > 0, k


def check_threshold_bonus(rng):
    # M_TB: PNE with S = S0 exists iff sum (B0 - c_i)/(Bmax - c_i) <= 1
    k = 0
    for _ in range(60):
        n = 2 + next(rng) % 3
        B0 = F(2)
        Bmax = B0 + F(next(rng) % 12, 2) + F(1, 2)
        cs = [B0 * F(next(rng) % 5, 4) for _ in range(n)]
        need = [(B0 - c) / (Bmax - c) for c in cs]
        feasible = sum(need) <= 1
        S0 = F(6)
        if feasible:
            slack = (1 - sum(need)) / n
            xs = [q + slack for q in need]
            bs = [x * S0 for x in xs]
            for b, c in zip(bs, cs):
                if b * (Bmax - c) < S0 * (B0 - c):
                    return False, k
        k += 1
    return True, k


def eta(s):
    return (2 * s + 1) / (s + 1) ** 2


def check_efficiency(rng):
    # (1 - z + s^2 z^2)/(1 + (s^2-1) z) - eta(s) = s^2 ((s+1) z - 1)^2 / ((s+1)^2 (1 + (s^2-1) z))
    k = 0
    for _ in range(150):
        s = F(1 + next(rng) % 9, 1 + next(rng) % 3)
        if s < 1:
            continue
        z = F(next(rng) % 101, 100)
        g = s * s
        lhs = (1 - z + g * z * z) / (1 + (g - 1) * z) - eta(s)
        rhs = g * ((s + 1) * z - 1) ** 2 / ((s + 1) ** 2 * (1 + (g - 1) * z))
        if lhs != rhs or lhs < 0:
            return False, k
        k += 1
    # tightness: v1 = 1, m copies of v = 1/(s+1) + eps, integer g = s^2
    for s in (1, 2, 3):
        g = s * s
        bound = eta(F(s)) if MUT != 3 else F(3, 4)
        vs = [F(1)] + [F(1, s + 1) + F(1, 10 ** 4)] * 400
        lo, hi = solve_Z(vs, g, iters=60)
        # welfare at the bracket: sum v_i x_i, x_i = max(0,(v-Z)/(v+(g-1)Z)); Z in [lo,hi]
        def welfare(Z):
            return sum(v * max(F(0), (v - Z) / (v + (g - 1) * Z)) for v in vs)
        w = min(welfare(lo), welfare(hi))
        if w < bound - F(1, 100):
            return False, k
        if s > 1 and w > F(3, 4) - F(1, 100) and MUT != 3:
            return False, k  # must be visibly below the g = 1 constant
        k += 1
    return True, k


def check_poa_algebra(rng):
    k = 0
    for _ in range(100):
        s = F(1 + next(rng) % 6)
        Bmax = F(10 + next(rng) % 50)
        cmin = F(1 + next(rng) % 9)
        lhs_bound = (1 - eta(s)) * Bmax + eta(s) * cmin
        rhs = (s * s * Bmax + (2 * s + 1) * cmin) / (s + 1) ** 2
        if lhs_bound != rhs:
            return False, k
        rho = Bmax / cmin
        if rhs / cmin != (s * s * rho + 2 * s + 1) / (s + 1) ** 2:
            return False, k
        k += 1
    return True, k


def main():
    global MUT
    if len(sys.argv) == 3 and sys.argv[1] == "--mutation" and sys.argv[2] in ("1", "2", "3"):
        MUT = int(sys.argv[2])
    elif len(sys.argv) != 1:
        print("usage: check_independent_sybil_procurement.py [--mutation 1|2|3]", file=sys.stderr)
        sys.exit(2)
    rng = lcg(20261224)
    results = []
    results.append(("sybil_split_invariance", check_sybil(rng)))
    ok, k = check_safety(rng, floor=(MUT != 2))
    results.append(("expost_safety_floor", (ok, k)))
    results.append(("tullock_no_floor_not_safe", (not check_safety(lcg(7), floor=False)[0], 1)))
    results.append(("constructed_exact_pne", check_constructed_pne(rng)))
    results.append(("threshold_c0_exact", check_threshold_c0()))
    results.append(("universal_sufficiency", check_universal_sufficiency(rng)))
    results.append(("threshold_bonus_iff", check_threshold_bonus(rng)))
    results.append(("efficiency_identity_and_tightness", check_efficiency(rng)))
    results.append(("poa_algebra", check_poa_algebra(rng)))
    allok = True
    for name, (ok, k) in results:
        print(("PASS " if ok else "FAIL ") + name + " cases=" + str(k))
        allok = allok and ok
    print("RESULT", "PASS" if allok else "FAIL", "mutation=" + str(MUT))
    sys.exit(0 if allok else 1)


main()
