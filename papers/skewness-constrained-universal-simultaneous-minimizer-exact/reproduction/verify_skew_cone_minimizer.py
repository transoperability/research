#!/usr/bin/env python3
"""
Exact rational dual-mode verifier for:
Skewness-Constrained Universal Simultaneous Minimizer and Exact Cone Threshold
Under Fixed Support, Mean Absolute Deviation, Variance, and Third Moment.

Strictly standard library (fractions.Fraction, sys) only; zero floats; zero asserts.
"""

from fractions import Fraction
import sys

def check(cond, msg, results):
    results.append((bool(cond), msg))

def eval_moments5(pts, wts):
    m0 = sum(wts, Fraction(0))
    m1 = sum(w * x for x, w in zip(pts, wts))
    md = sum(w * abs(x) for x, w in zip(pts, wts))
    mv = sum(w * x * x for x, w in zip(pts, wts))
    m3 = sum(w * (x ** 3) for x, w in zip(pts, wts))
    return m0, m1, md, mv, m3

def law_from_ab(a, b, d):
    pts = [-a, Fraction(0), b]
    pm = d / (2 * a)
    pp = d / (2 * b)
    p0 = Fraction(1) - pm - pp
    return pts, [pm, p0, pp]

def ab_from_moments(d, v, gam):
    a = v / d - gam / (2 * v)
    b = v / d + gam / (2 * v)
    return a, b

def dual_coeffs_power(p, a, b):
    """For g(u) = u^p (p >= 3), return (a1, b1, a2, a3) for psi(t) = a2 t^2 + a3 t^3 + a1 t_+ + b1 t_-."""
    a3 = Fraction(p - 1) * (b ** (p - 2) - a ** (p - 2)) / (2 * (a + b))
    a2 = Fraction(p - 1) * (a * (b ** (p - 2)) + b * (a ** (p - 2))) / (a + b)
    a1 = Fraction(p) * (b ** (p - 1)) - 2 * a2 * b - 3 * a3 * (b ** 2)
    b1 = Fraction(p) * (a ** (p - 1)) - 2 * a2 * a + 3 * a3 * (a ** 2)
    return a1, b1, a2, a3

def eval_psi(t, a1, b1, a2, a3):
    if t >= 0:
        return a1 * t + a2 * (t ** 2) + a3 * (t ** 3)
    u = -t
    return b1 * u + a2 * (u ** 2) - a3 * (u ** 3)

def main():
    results = []

    # 1. Parameter sweep over interior 3-point laws (a, b, d) with b >= a > 0 and p0 >= 0
    ab_pairs = [
        (Fraction(1, 2), Fraction(1, 2)),
        (Fraction(1, 2), Fraction(1)),
        (Fraction(1, 2), Fraction(2)),
        (Fraction(1, 4), Fraction(2)),
        (Fraction(1, 3), Fraction(3, 2)),
        (Fraction(2, 3), Fraction(3, 2)),
        (Fraction(1), Fraction(2)),
        (Fraction(1), Fraction(3)),
        (Fraction(1), Fraction(5)),
        (Fraction(3, 2), Fraction(3)),
    ]

    total_laws = 0
    moment_ok = True
    inv_ok = True
    duality_ok = True
    closed_ok = True
    gap_nonneg_ok = True
    sign_ok = True

    for a, b in ab_pairs:
        d_max = (2 * a * b) / (a + b)
        for num in (1, 2, 3, 4):
            d = d_max * Fraction(num, 4)
            pts, wts = law_from_ab(a, b, d)
            m0, m1, md, mv, m3 = eval_moments5(pts, wts)
            total_laws += 1
            if not (m0 == 1 and m1 == 0 and md == d and all(w >= 0 for w in wts)):
                moment_ok = False
            # Verify inverse formula (a, b) from (d, v, gamma)
            a_rec, b_rec = ab_from_moments(md, mv, m3)
            if not (a_rec == a and b_rec == b):
                inv_ok = False
            # Verify closed-form p=3 and kurtosis p=4
            e3_exact = sum(w * (abs(x) ** 3) for x, w in zip(pts, wts))
            e3_cf = (mv * mv) / md + (md * m3 * m3) / (4 * mv * mv)
            e4_exact = sum(w * (abs(x) ** 4) for x, w in zip(pts, wts))
            kurt_cf = mv / (md * md) + (3 * m3 * m3) / (4 * (mv ** 3))
            if not (e3_exact == e3_cf and e4_exact / (mv * mv) == kurt_cf):
                closed_ok = False
            # Verify dual certificates for p = 3, 4, 5, 6
            for p in (3, 4, 5, 6):
                a1, b1, a2, a3 = dual_coeffs_power(p, a, b)
                if a3 < 0 or a2 <= 0:
                    sign_ok = False
                # Verify primal == dual == closed form
                primal = sum(w * (abs(x) ** p) for x, w in zip(pts, wts))
                dual = sum(w * eval_psi(x, a1, b1, a2, a3) for x, w in zip(pts, wts))
                dual_cf = a2 * mv + a3 * m3 + (md / 2) * (a1 + b1)
                pow_cf = (md / 2) * ((a ** (p - 1)) + (b ** (p - 1)))
                if not (primal == dual == dual_cf == pow_cf):
                    duality_ok = False
                # Verify nonnegativity of h_+(u) on [0, 2b] and h_-(u) on [0, 2a]
                # plus exact zeros at 0, b (and 0, a)
                if eval_psi(b, a1, b1, a2, a3) != b ** p or eval_psi(-a, a1, b1, a2, a3) != a ** p:
                    gap_nonneg_ok = False
                for j in range(17):
                    up = (2 * b) * Fraction(j, 8)
                    if (up ** p) - eval_psi(up, a1, b1, a2, a3) < 0:
                        gap_nonneg_ok = False
                    um = (2 * a) * Fraction(j, 8)
                    if (um ** p) - eval_psi(-um, a1, b1, a2, a3) < 0:
                        gap_nonneg_ok = False

    check(moment_ok, f"Exact 5-moment feasibility (1,0,d,v,gamma) across {total_laws} interior laws", results)
    check(inv_ok, f"Exact inversion a,b = v/d -/+ gamma/(2v) across {total_laws} laws", results)
    check(closed_ok, f"Exact closed-form E[|Y|^3] and kurtosis floor across {total_laws} laws", results)
    check(sign_ok, f"Dual slope signs a3>=0 and a2>0 across {total_laws * 4} certificates", results)
    check(duality_ok, f"Exact primal=dual=closed-form for p=3..6 across {total_laws * 4} certificates", results)
    check(gap_nonneg_ok, f"Exact dual minorant nonnegativity h_+(u)>=0, h_-(u)>=0 across {total_laws * 4 * 34} evals", results)

    # 2. Exact symmetry reduction at gamma = 0
    a0, b0 = ab_from_moments(Fraction(1), Fraction(3, 2), Fraction(0))
    check(a0 == b0 == Fraction(3, 2), "Reduction at gamma=0 recovers symmetric law {-v/d, 0, v/d}", results)

    # 3. Exact rational p_0 >= 0 condition: 4 d^2 v^3 <= 4 v^4 - d^2 gamma^2
    p0_ok = True
    for a, b in ab_pairs:
        d_max = (2 * a * b) / (a + b)
        for num in (1, 2, 3, 4):
            d = d_max * Fraction(num, 4)
            pts, wts = law_from_ab(a, b, d)
            _, _, md, mv, m3 = eval_moments5(pts, wts)
            lhs = 4 * md * md * (mv ** 3)
            rhs = 4 * (mv ** 4) - md * md * m3 * m3
            if not ((wts[1] >= 0) == (lhs <= rhs)):
                p0_ok = False
    check(p0_ok, f"Exact p0 >= 0 characterization 4 d^2 v^3 <= 4 v^4 - d^2 gamma^2 across {total_laws} laws", results)

    # 4. Exact rational counterexample (G_inc \ G_conv2) AND positive gap for p=3..6 on SAME pair!
    a_c, b_c, d_c = Fraction(1, 4), Fraction(2), Fraction(9, 25)
    pts_s, wts_s = law_from_ab(a_c, b_c, d_c)
    ms = eval_moments5(pts_s, wts_s)

    pts_a = [Fraction(-1, 3), Fraction(0), Fraction(107, 84), Fraction(5, 2)]
    wts_a = [Fraction(27, 50), Fraction(9497, 26750), Fraction(18522, 275525), Fraction(486, 12875)]
    ma = eval_moments5(pts_a, wts_a)
    check(ms == ma and all(w >= 0 for w in wts_a), "Counterexample 4-point law matches all 5 moments (1,0,9/25,81/200,567/800)", results)

    # g(u) = u^3 - (1/10) u^4 => g''(u) = 6u - (6/5)u^2, g'''(u) = 6 - (12/5)u > 0 on (0, 5/2)
    g_ce = lambda u: (u ** 3) - Fraction(1, 10) * (u ** 4)
    e_s_ce = sum(w * g_ce(abs(x)) for x, w in zip(pts_s, wts_s))
    e_a_ce = sum(w * g_ce(abs(x)) for x, w in zip(pts_a, wts_a))
    check(
        e_s_ce == Fraction(18783, 32000)
        and e_a_ce == Fraction(130577, 224000)
        and e_a_ce - e_s_ce == Fraction(-113, 28000),
        "Exact G_inc \\ G_conv2 counterexample: E[g(|Y_alt|)] - E[g(|Y_*|)] = -113/28000 < 0",
        results,
    )

    # On the exact SAME pair, every p in {3,4,5,6} has E[|Y_alt|^p] > E[|Y_*|^p]!
    pow_gaps = []
    pow_ok = True
    for p in (3, 4, 5, 6):
        es = sum(w * (abs(x) ** p) for x, w in zip(pts_s, wts_s))
        ea = sum(w * (abs(x) ** p) for x, w in zip(pts_a, wts_a))
        if not (ea > es):
            pow_ok = False
        pow_gaps.append((p, es, ea, ea - es))
    check(pow_ok, "Same 4-point pair strictly satisfies E[|Y_alt|^p] > E[|Y_*|^p] for p=3,4,5,6", results)

    # 5. Reflection symmetry check (gamma < 0)
    a_r, b_r = ab_from_moments(d_c, ms[3], -ms[4])
    check(a_r == b_c and b_r == a_c, "Reflection symmetry: gamma -> -gamma swaps (a, b)", results)

    passed = sum(1 for ok, _ in results if ok)
    total = len(results)
    for ok, msg in results:
        print(f"[{'PASS' if ok else 'FAIL'}] {msg}")
    print("\n--- EXACT WITNESS SUMMARY ---")
    print(f"Y_* = {pts_s}, wts = {wts_s}, moments = {ms}")
    print(f"Y_alt = {pts_a}, wts = {wts_a}")
    print(f"g(u) = u^3 - (1/10) u^4: E[g(|Y_*|)] = {e_s_ce}, E[g(|Y_alt|)] = {e_a_ce}, diff = {e_a_ce - e_s_ce}")
    for p, es, ea, g in pow_gaps:
        print(f"  p={p}: E[|Y_*|^p]={es}, E[|Y_alt|^p]={ea}, diff={g}")
    print(f"SUMMARY={passed}/{total}")
    print(f"LAWS={total_laws},CERTS={total_laws * 4},EVALS={total_laws * 4 * 34}")
    if passed != total:
        sys.exit(1)

if __name__ == "__main__":
    main()
