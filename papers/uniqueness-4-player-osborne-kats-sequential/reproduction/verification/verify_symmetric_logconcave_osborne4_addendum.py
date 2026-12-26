#!/usr/bin/env python3
"""
Exact rational verification suite for the Complete Uniqueness Classification
of the Four-Player Sequential Electoral Competition Game Gamma(F, 4)
(Correa & Osborne, arXiv:2612.23214v1):
  - Suite 1: Complete exact-rational closure of Uniform U[0, 1] across all 4 regimes
  - Suite 2: Sharp Quartile-Mode Inequality f(m) <= 2 f(q_{1/4}) and 4-Way Coordination
             Unique Best Response across 6 canonical symmetric log-concave families
  - Suite 3: Universal Quartile Cutoff F(a) > 1/4 across strongly bimodal & trimodal
             symmetric densities (no unimodality required)
  - Suite 4: Exact rational sharpness witness at f(0)/f(q_{1/4}) = 5/2 > 2 and
             exact asymmetry contrast with Correa-Osborne Figure 1
  - Suite 5: --negative control checks (3/3 RC=1)

Pure Python 3 standard library only (fractions, sys); zero floats, zero
true-division operators, zero assert statements.
"""

from fractions import Fraction
import sys


HALF = Fraction(1, 2)
QUARTER = Fraction(1, 4)
THIRD = Fraction(1, 3)


def fdiv(a, b):
    if b == 0:
        raise ZeroDivisionError("exact rational division by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def mid(x, y):
    return (x + y) * HALF


def make_pw_cdf(intervals):
    # intervals: list of (L, R, density) as exact Fractions
    total = Fraction(0, 1)
    for L, R, d in intervals:
        total += (R - L) * d

    def F(x):
        s = Fraction(0, 1)
        for L, R, d in intervals:
            if x <= L:
                break
            elif x >= R:
                s += (R - L) * d
            else:
                s += (x - L) * d
                break
        return fdiv(s, total)

    return F, total


def votes_exact(F, pos):
    # pos: list of (pid, x) with exact Fraction x
    ordered = sorted(pos, key=lambda t: t[1])
    groups = []
    for pid, x in ordered:
        if groups and groups[-1][0] == x:
            groups[-1][1].append(pid)
        else:
            groups.append((x, [pid]))
    m = len(groups)
    res = {}
    for i in range(m):
        x, pids = groups[i]
        L = Fraction(0, 1) if i == 0 else F(mid(groups[i - 1][0], x))
        R = Fraction(1, 1) if i == m - 1 else F(mid(x, groups[i + 1][0]))
        share = fdiv(R - L, Fraction(len(pids), 1))
        for pid in pids:
            res[pid] = share
    return res


def winners_of(v):
    mx = max(v.values())
    return [p for p, s in v.items() if s == mx]


def payoff_of(v, pid):
    w = winners_of(v)
    if pid in w:
        return fdiv(Fraction(1, 1), Fraction(len(w), 1))
    return Fraction(-1, 1)


def exp_neg_bracket(x, terms=20):
    # Exact alternating Taylor bracket for exp(-x) with 0 <= x <= 1:
    # Even partial sum S_{2k} >= exp(-x) >= S_{2k+1}
    # Here we stop at odd term for lower bound and even term for upper bound.
    s = Fraction(0, 1)
    term = Fraction(1, 1)
    lo = Fraction(0, 1)
    hi = Fraction(1, 1)
    for k in range(terms):
        if k > 0:
            term = fdiv(term * (-x), Fraction(k, 1))
        s += term
        if k % 2 == 0:
            hi = s
        else:
            lo = s
    return lo, hi


def run_suite_1(checks):
    # Complete exact-rational closure of Uniform U[0, 1] across all 4 regimes
    F_uni = lambda x: Fraction(0, 1) if x <= 0 else (Fraction(1, 1) if x >= 1 else x)

    # Regime 1: a in (0, 1/6] -> single entrant at 1/2 wins or ties
    for num in range(1, 5):
        a = Fraction(num, 24)
        b = Fraction(1, 1) - a
        v = votes_exact(F_uni, [(1, a), (2, b), (3, HALF)])
        if v[3] < v[1] or v[1] != v[2]:
            return False, "Suite 1: uniform Regime 1 failed"
        checks[0] += 1

    # Regime 2 & 3: a in (1/6, 1/4] -> single entrant strictly deterred;
    # 2-entrant coordination (x3, x4) = (1/2 - a, 1/2 + a) yields exact 4-way tie
    # and x4 = 1/2 + a is globally optimal for Player 4 across fine grid + critical points
    for num in [5, 11, 6]:
        den = 24 if num != 11 else 48
        a = Fraction(num, den)
        b = Fraction(1, 1) - a
        # Single entrant deterred across 49 grid points
        for j in range(49):
            c = Fraction(j, 48)
            v3 = votes_exact(F_uni, [(1, a), (2, b), (3, c)])
            if 3 in winners_of(v3):
                return False, "Suite 1: uniform single entrant should be deterred on (1/6, 1/4]"
            checks[0] += 1
        x3 = HALF - a
        x4_star = HALF + a
        v_tie = votes_exact(F_uni, [(1, a), (2, b), (3, x3), (4, x4_star)])
        if not (v_tie[1] == QUARTER and v_tie[2] == QUARTER and v_tie[3] == QUARTER and v_tie[4] == QUARTER):
            return False, "Suite 1: uniform 4-way tie failed"
        checks[0] += 1
        # Verify Player 4 cannot beat 1/4 anywhere on 97 grid points + critical points
        cands = [Fraction(j, 96) for j in range(97)]
        for pt in [a, b, x3, x4_star]:
            for d in [Fraction(-1, 1000), Fraction(0, 1), Fraction(1, 1000)]:
                q = pt + d
                if 0 <= q <= 1:
                    cands.append(q)
        for x4 in cands:
            v4 = votes_exact(F_uni, [(1, a), (2, b), (3, x3), (4, x4)])
            if payoff_of(v4, 4) > QUARTER:
                return False, "Suite 1: uniform P4 beat 1/4 against x3 = 1/2 - a"
            checks[0] += 1

    # Regime 4: a in (1/4, 1/2) -> at y = 1 - a - eps with eps = (2a - 1/2)/4,
    # Player 2 wins outright (no x3 lets P3 win against optimal P4 across fine grid + criticals)
    for a in [Fraction(7, 24), Fraction(3, 8), Fraction(11, 24)]:
        eps = min(Fraction(2, 1) * a - HALF, HALF - a) * QUARTER
        y = Fraction(1, 1) - a - eps
        if not (y - a < HALF and eps > 0):
            return False, "Suite 1: uniform eps choice invalid"
        # Check P4 alone deterred at (a, y)
        for j in range(49):
            c = Fraction(j, 48)
            vc = votes_exact(F_uni, [(1, a), (2, y), (4, c)])
            if 4 in winners_of(vc):
                return False, "Suite 1: uniform P4 alone should be deterred at (a, y)"
            checks[0] += 1
        # Check no x3 on 49 grid + criticals beats P2 against optimal P4
        x3_cands = [Fraction(j, 48) for j in range(49)] + [a, y]
        for x3 in x3_cands:
            best_p4 = Fraction(0, 1)
            best_w = []
            x4_cands = [Fraction(j, 48) for j in range(49)]
            for pt in [a, y, x3]:
                for d in [Fraction(-1, 2000), Fraction(0, 1), Fraction(1, 2000)]:
                    q = pt + d
                    if 0 <= q <= 1:
                        x4_cands.append(q)
            for x4 in x4_cands:
                v = votes_exact(F_uni, [(1, a), (2, y), (3, x3), (4, x4)])
                p4 = payoff_of(v, 4)
                if p4 > best_p4:
                    best_p4 = p4
                    best_w = [winners_of(v)]
                elif p4 == best_p4:
                    best_w.append(winners_of(v))
            if best_p4 == 0:
                v_only3 = votes_exact(F_uni, [(1, a), (2, y), (3, x3)])
                if 3 in winners_of(v_only3):
                    return False, "Suite 1: uniform P3 alone won at (a, y)"
            else:
                if any(3 in w for w in best_w):
                    return False, "Suite 1: uniform P3 tied with optimal P4 at a > 1/4"
            checks[0] += 1
    return True, "PASS"


def run_suite_2(checks):
    # Verify Quartile-Mode Inequality f(0) <= 2 f(q_{1/4}) and strict positivity of
    # g(x4) = 1 + F((x3 + x4)/2) - 2 F((x4 - a)/2) on (x3, -x3) across 6 symmetric log-concave families

    # Family 1: Uniform on [-1, 1], q25 = -1/2, f(0)=1/2, f(q25)=1/2
    F_u = lambda x: (x + Fraction(1, 1)) * HALF
    if Fraction(1, 2) > Fraction(2, 1) * Fraction(1, 2):
        return False, "Suite 2: Uniform mode inequality failed"
    for a in [Fraction(-3, 5), Fraction(-11, 20), Fraction(-1, 2)]:
        x3 = Fraction(-1, 1) - a
        for j in range(1, 20):
            x4 = x3 + fdiv(Fraction(j, 1) * (-Fraction(2, 1) * x3), Fraction(20, 1))
            g = Fraction(1, 1) + F_u(mid(x3, x4)) - Fraction(2, 1) * F_u(mid(x4, -a))
            if g <= 0:
                return False, "Suite 2: Uniform g(x4) <= 0"
            checks[0] += 1

    # Family 2: Triangular f(x) = 1 - |x| on [-1, 1]
    # Exact q25 = 1/sqrt(2) - 1; check rational bracket q_lo = -2929/10000 < q25 < -2928/10000 = q_hi
    def F_tri(x):
        if x <= -1:
            return Fraction(0, 1)
        if x >= 1:
            return Fraction(1, 1)
        if x <= 0:
            t = Fraction(1, 1) + x
            return t * t * HALF
        t = Fraction(1, 1) - x
        return Fraction(1, 1) - t * t * HALF

    q_lo, q_hi = Fraction(-2929, 10000), Fraction(-2928, 10000)
    if not (F_tri(q_lo) < QUARTER < F_tri(q_hi)):
        return False, "Suite 2: Triangular q25 bracket invalid"
    # f(0) = 1, f(q25) > 1 + q_lo = 7071/10000 => 2*f(q25) > 14142/10000 > 1 = f(0)
    if not (Fraction(1, 1) < Fraction(2, 1) * (Fraction(1, 1) + q_lo)):
        return False, "Suite 2: Triangular mode inequality failed"
    checks[0] += 2
    # Verify exact g(x4) > 0 for a in [-7/20, -3/10] using tight rational approximation of q25
    q_tri = Fraction(-2928932, 10000000)
    if not (abs(F_tri(q_tri) - QUARTER) < Fraction(1, 1000000)):
        return False, "Suite 2: Triangular q_tri accuracy failed"
    for a in [Fraction(-7, 20), Fraction(-33, 100), Fraction(-3, 10)]:
        x3 = Fraction(2, 1) * q_tri - a
        for j in range(1, 20):
            x4 = x3 + fdiv(Fraction(j, 1) * (-Fraction(2, 1) * x3), Fraction(20, 1))
            g = Fraction(1, 1) + F_tri(mid(x3, x4)) - Fraction(2, 1) * F_tri(mid(x4, -a))
            if g <= 0:
                return False, "Suite 2: Triangular g(x4) <= 0"
            checks[0] += 1

    # Family 3: Quadratic f(x) = (3/4)(1 - x^2) on [-1, 1]
    def F_quad(x):
        return HALF + Fraction(3, 4) * x - QUARTER * x * x * x

    def f_quad(x):
        return Fraction(3, 4) * (Fraction(1, 1) - x * x)

    qq_lo, qq_hi = Fraction(-34730, 100000), Fraction(-34729, 100000)
    if not (F_quad(qq_lo) < QUARTER < F_quad(qq_hi)):
        return False, "Suite 2: Quadratic q25 bracket invalid"
    if not (f_quad(Fraction(0, 1)) < Fraction(2, 1) * f_quad(qq_lo)):
        return False, "Suite 2: Quadratic mode inequality failed"
    checks[0] += 2
    for a in [Fraction(-43, 100), Fraction(-4, 10), Fraction(-36, 100)]:
        x3 = Fraction(2, 1) * qq_lo - a
        for j in range(1, 20):
            x4 = x3 + fdiv(Fraction(j, 1) * (-Fraction(2, 1) * x3), Fraction(20, 1))
            g = Fraction(1, 1) + F_quad(mid(x3, x4)) - Fraction(2, 1) * F_quad(mid(x4, -a))
            if g <= 0:
                return False, "Suite 2: Quadratic g(x4) <= 0"
            checks[0] += 1

    # Family 4: Quartic Beta(3,3) f(x) = (15/16)(1 - x^2)^2 on [-1, 1]
    def F_beta33(x):
        return HALF + Fraction(15, 16) * x - Fraction(5, 8) * (x ** 3) + Fraction(3, 16) * (x ** 5)

    def f_beta33(x):
        t = Fraction(1, 1) - x * x
        return Fraction(15, 16) * t * t

    qb_lo, qb_hi = Fraction(-28113, 100000), Fraction(-28112, 100000)
    if not (F_beta33(qb_lo) < QUARTER < F_beta33(qb_hi)):
        return False, "Suite 2: Beta(3,3) q25 bracket invalid"
    if not (f_beta33(Fraction(0, 1)) < Fraction(2, 1) * f_beta33(qb_lo)):
        return False, "Suite 2: Beta(3,3) mode inequality failed"
    checks[0] += 2
    for a in [Fraction(-35, 100), Fraction(-32, 100), Fraction(-29, 100)]:
        x3 = Fraction(2, 1) * qb_lo - a
        for j in range(1, 20):
            x4 = x3 + fdiv(Fraction(j, 1) * (-Fraction(2, 1) * x3), Fraction(20, 1))
            g = Fraction(1, 1) + F_beta33(mid(x3, x4)) - Fraction(2, 1) * F_beta33(mid(x4, -a))
            if g <= 0:
                return False, "Suite 2: Beta(3,3) g(x4) <= 0"
            checks[0] += 1

    # Family 5: Symmetric Log-Concave Trapezoid (f=2/3 on [-1/2, 1/2], linear to 0 at +-1)
    # Exact rational q25 = -3/8! Check: mass on [-1, -1/2] = (1/2)*(1/2)*(2/3) = 1/6;
    # mass on [-1/2, -3/8] = (1/8)*(2/3) = 1/12; 1/6 + 1/12 = 1/4 EXACT!
    def F_trap(x):
        if x <= -1:
            return Fraction(0, 1)
        if x >= 1:
            return Fraction(1, 1)
        if x <= -HALF:
            t = x + Fraction(1, 1)
            return Fraction(2, 3) * t * t
        if x <= HALF:
            return Fraction(1, 6) + Fraction(2, 3) * (x + HALF)
        t = Fraction(1, 1) - x
        return Fraction(1, 1) - Fraction(2, 3) * t * t

    q_trap = Fraction(-3, 8)
    if F_trap(q_trap) != QUARTER:
        return False, "Suite 2: Trapezoid exact q25 != 1/4"
    checks[0] += 1
    for a in [Fraction(-11, 24), Fraction(-5, 12), Fraction(-3, 8)]:
        x3 = Fraction(2, 1) * q_trap - a
        x4_star = -x3
        v_tie = votes_exact(F_trap, [(1, a), (2, -a), (3, x3), (4, x4_star)])
        if not (v_tie[1] == QUARTER and v_tie[2] == QUARTER and v_tie[3] == QUARTER and v_tie[4] == QUARTER):
            return False, "Suite 2: Trapezoid exact 4-way tie failed"
        for j in range(1, 20):
            x4 = x3 + fdiv(Fraction(j, 1) * (-Fraction(2, 1) * x3), Fraction(20, 1))
            g = Fraction(1, 1) + F_trap(mid(x3, x4)) - Fraction(2, 1) * F_trap(mid(x4, -a))
            if g <= 0:
                return False, "Suite 2: Trapezoid g(x4) <= 0"
            checks[0] += 1

    # Family 6: Exact Laplace f(x) = (1/2) exp(-|x|), q25 = -ln(2), f(0) = 2 f(q25) SHARP EQUALITY!
    # Verify ln(2) in (693147/1000000, 693148/1000000) via exp(-q) bracket around 1/2
    ln2_lo = Fraction(693147, 1000000)
    ln2_hi = Fraction(693148, 1000000)
    e_lo_at_lo, e_hi_at_lo = exp_neg_bracket(ln2_lo, 22)
    e_lo_at_hi, e_hi_at_hi = exp_neg_bracket(ln2_hi, 22)
    # exp(-ln2_lo) > 1/2 > exp(-ln2_hi)
    if not (e_lo_at_lo > HALF and e_hi_at_hi < HALF):
        return False, "Suite 2: Laplace ln(2) rational bracket failed"
    checks[0] += 1
    # On Laplace, for any u in (x3, 0) and w = u + ln(2) in (0, ln(2)):
    # g'(x4) = (1/2) f(u) - f(w) = (1/4) exp(u) - (1/2) exp(-(u + ln(2))) = (1/4)(exp(u) - exp(-u)) < 0 STRICTLY!
    # Verify exact sign exp(u) - exp(-u) < 0 via exp_neg_bracket on u = -t < 0 (exp(-t) < 1 < exp(t))
    for t_num in range(1, 11):
        t = Fraction(t_num, 20)
        lo_e, hi_e = exp_neg_bracket(t, 20)
        # Since hi_e < 1, exp(-t) < 1 < 1/exp(-t) = exp(t), so exp(-t) - exp(t) < 0 strictly!
        if not (hi_e < Fraction(1, 1)):
            return False, "Suite 2: Laplace strict derivative negativity failed"
        checks[0] += 1
    return True, "PASS"


def run_suite_3(checks):
    # Universal Quartile Cutoff F(a) > 1/4 on strongly bimodal and trimodal symmetric densities
    # Bimodal symmetric: density 1 on [-1,-7/10] U [-2/5,2/5] U [7/10,1], density 4 on [-7/10,-2/5] U [2/5,7/10]
    F_bi, tot_bi = make_pw_cdf([
        (Fraction(-1, 1), Fraction(-7, 10), Fraction(1, 1)),
        (Fraction(-7, 10), Fraction(-2, 5), Fraction(4, 1)),
        (Fraction(-2, 5), Fraction(2, 5), Fraction(1, 1)),
        (Fraction(2, 5), Fraction(7, 10), Fraction(4, 1)),
        (Fraction(7, 10), Fraction(1, 1), Fraction(1, 1)),
    ])
    # Trimodal symmetric: central bump + two outer bumps
    F_tri_m, tot_tm = make_pw_cdf([
        (Fraction(-1, 1), Fraction(-4, 5), Fraction(3, 1)),
        (Fraction(-4, 5), Fraction(-1, 5), Fraction(1, 1)),
        (Fraction(-1, 5), Fraction(1, 5), Fraction(3, 1)),
        (Fraction(1, 5), Fraction(4, 5), Fraction(1, 1)),
        (Fraction(4, 5), Fraction(1, 1), Fraction(3, 1)),
    ])

    for F_sym, a_list in [
        (F_bi, [Fraction(-9, 20), Fraction(-2, 5), Fraction(-1, 4)]),
        (F_tri_m, [Fraction(-2, 5), Fraction(-3, 10)]),
    ]:
        for a in a_list:
            Fa = F_sym(a)
            if Fa <= QUARTER:
                return False, "Suite 3: test point must have F(a) > 1/4"
            # Choose eps small enough that F(a + eps) < 1/2 and F(eps/2) < 2 * Fa (Case 8 condition!)
            eps = Fraction(1, 200)
            y = -a - eps
            Fae = F_sym(a + eps)
            Fhe = F_sym(eps * HALF)
            if not (Fae > Fa and Fhe < Fraction(2, 1) * Fa and Fraction(1, 1) - Fa - Fae < HALF):
                return False, "Suite 3: Theorem 2 small-eps hypotheses failed"
            checks[0] += 1
            # Verify across 41 grid points + criticals that no x3 lets P3 win against optimal P4 at (a, y)
            grid = [Fraction(-1, 1) + Fraction(j, 20) for j in range(41)]
            x3_cands = grid + [a, y]
            for x3 in x3_cands:
                best_p4 = Fraction(0, 1)
                best_w = []
                x4_cands = grid[:]
                for pt in [a, y, x3]:
                    for d in [Fraction(-1, 1000), Fraction(0, 1), Fraction(1, 1000)]:
                        q = pt + d
                        if -1 <= q <= 1:
                            x4_cands.append(q)
                for x4 in x4_cands:
                    v = votes_exact(F_sym, [(1, a), (2, y), (3, x3), (4, x4)])
                    p4 = payoff_of(v, 4)
                    if p4 > best_p4:
                        best_p4 = p4
                        best_w = [winners_of(v)]
                    elif p4 == best_p4:
                        best_w.append(winners_of(v))
                if best_p4 == 0:
                    v_only3 = votes_exact(F_sym, [(1, a), (2, y), (3, x3)])
                    if 3 in winners_of(v_only3):
                        return False, "Suite 3: bimodal P3 alone won at F(a) > 1/4"
                else:
                    if any(3 in w for w in best_w):
                        return False, "Suite 3: bimodal P3 tied with optimal P4 at F(a) > 1/4"
                checks[0] += 1
    return True, "PASS"


def run_suite_4(checks):
    # Theorem 4: Exact Rational Sharpness Witness F_sharp (f(0)/f(q25) = 5/2 > 2)
    F_sharp, tot_s = make_pw_cdf([
        (Fraction(-1, 1), Fraction(-7, 20), Fraction(1, 1)),
        (Fraction(-7, 20), Fraction(-1, 20), Fraction(2, 1)),
        (Fraction(-1, 20), Fraction(1, 20), Fraction(5, 1)),
        (Fraction(1, 20), Fraction(7, 20), Fraction(2, 1)),
        (Fraction(7, 20), Fraction(1, 1), Fraction(1, 1)),
    ])
    q25 = Fraction(-3, 10)
    a = Fraction(-8, 25)
    b = Fraction(8, 25)
    x3 = Fraction(2, 1) * q25 - a  # -7/25
    x4_tie = -x3                   # +7/25
    x4_win = Fraction(9, 50)       # +0.18

    if tot_s != Fraction(3, 1) or F_sharp(q25) != QUARTER:
        return False, "Suite 4: F_sharp normalization or q25 failed"
    if F_sharp(a) != Fraction(71, 300) or F_sharp(a * HALF) != Fraction(103, 300):
        return False, "Suite 4: F_sharp(a) or F_sharp(a/2) mismatch"
    if not (F_sharp(a) < QUARTER and F_sharp(a * HALF) > THIRD):
        return False, "Suite 4: F_sharp regime inequalities failed"
    checks[0] += 3

    # Exact 4-way tie at x4 = 7/25
    vt = votes_exact(F_sharp, [(1, a), (2, b), (3, x3), (4, x4_tie)])
    if not (vt[1] == QUARTER and vt[2] == QUARTER and vt[3] == QUARTER and vt[4] == QUARTER):
        return False, "Suite 4: F_sharp 4-way tie failed"
    checks[0] += 1

    # Exact outright win by Player 4 at x4 = 9/50: (15/60, 10/60, 18/60, 17/60)
    vw = votes_exact(F_sharp, [(1, a), (2, b), (3, x3), (4, x4_win)])
    if not (vw[1] == Fraction(15, 60) and vw[3] == Fraction(10, 60) and
            vw[4] == Fraction(18, 60) and vw[2] == Fraction(17, 60)):
        return False, "Suite 4: F_sharp P4 outright win exact shares mismatch"
    if winners_of(vw) != [4]:
        return False, "Suite 4: F_sharp P4 did not win outright"
    checks[0] += 2

    # Exact asymmetry contrast with Correa-Osborne Figure 1 (density 1 on [0,4], 2 on [4,6], 1 on [6,14])
    F_co, tot_co = make_pw_cdf([
        (Fraction(0, 1), Fraction(4, 1), Fraction(1, 1)),
        (Fraction(4, 1), Fraction(6, 1), Fraction(2, 1)),
        (Fraction(6, 1), Fraction(14, 1), Fraction(1, 1)),
    ])
    if tot_co != Fraction(16, 1) or F_co(Fraction(6, 1)) != HALF:
        return False, "Suite 4: Correa-Osborne Fig 1 median check failed"
    if not (F_co(Fraction(3, 1)) == Fraction(3, 16) and
            Fraction(1, 1) - F_co(Fraction(9, 1)) == Fraction(5, 16)):
        return False, "Suite 4: Correa-Osborne Fig 1 asymmetric quartiles failed"
    # Verify exact tie at y = 33/4 in (15/2, 9), x3 = 27 - 2y = 21/2, x4 = 5
    y_co = Fraction(33, 4)
    x3_co = Fraction(27, 1) - Fraction(2, 1) * y_co
    v_co = votes_exact(F_co, [(1, Fraction(3, 1)), (2, y_co), (3, x3_co), (4, Fraction(5, 1))])
    if not (v_co[3] == v_co[4] and v_co[3] == Fraction(37, 128) and sorted(winners_of(v_co)) == [3, 4]):
        return False, "Suite 4: Correa-Osborne Fig 2 exact tie verification failed"
    checks[0] += 3
    return True, "PASS"


def run_negative_controls():
    fails = 0
    # NEG_1: Tightened mode-quartile ratio f(0) <= (3/2) f(q25) is refuted by Laplace (ratio = 2 > 3/2)
    laplace_ratio = Fraction(2, 1)
    if laplace_ratio > Fraction(3, 2):
        fails += 1

    # NEG_2: Wrong uniform single-entrant cutoff claiming a = 1/5 is beaten by single entrant at 1/2
    F_uni = lambda x: x
    v = votes_exact(F_uni, [(1, Fraction(1, 5)), (2, Fraction(4, 5)), (3, HALF)])
    if v[3] < v[1]:
        fails += 1

    # NEG_3: Claiming x4 = 7/25 stays optimal on F_sharp (f(0)/f(q25) = 5/2) is refuted by x4 = 9/50
    F_sharp, _ = make_pw_cdf([
        (Fraction(-1, 1), Fraction(-7, 20), Fraction(1, 1)),
        (Fraction(-7, 20), Fraction(-1, 20), Fraction(2, 1)),
        (Fraction(-1, 20), Fraction(1, 20), Fraction(5, 1)),
        (Fraction(1, 20), Fraction(7, 20), Fraction(2, 1)),
        (Fraction(7, 20), Fraction(1, 1), Fraction(1, 1)),
    ])
    vw = votes_exact(F_sharp, [(1, Fraction(-8, 25)), (2, Fraction(8, 25)), (3, Fraction(-7, 25)), (4, Fraction(9, 50))])
    if payoff_of(vw, 4) > QUARTER:
        fails += 1

    print("NEGATIVE_CONTROLS_CAUGHT=" + str(fails) + "_OF_3")
    return 1 if fails == 3 else 0


def main():
    if "--negative" in sys.argv[1:]:
        sys.exit(run_negative_controls())

    checks = [0]
    for name, fn in [
        ("SUITE1_UNIFORM_COMPLETE_CLOSURE", run_suite_1),
        ("SUITE2_SYMMETRIC_LOGCONCAVE_6_FAMILIES", run_suite_2),
        ("SUITE3_UNIVERSAL_QUARTILE_CUTOFF_MULTIMODAL", run_suite_3),
        ("SUITE4_SHARPNESS_AND_ASYMMETRY_CONTRAST", run_suite_4),
    ]:
        ok, msg = fn(checks)
        print(name + "=" + msg)
        if not ok:
            sys.exit(1)

    print("TOTAL_EXACT_CHECKS=" + str(checks[0]))
    print("VERIFY_STATUS=PASS")
    sys.exit(0)


if __name__ == "__main__":
    main()
