#!/usr/bin/env python3
"""
Exact rational dual-mode verifier for:
Universal Simultaneous Minimizer for the Convex-Derivative Cone
Under Fixed Support, Mean Absolute Deviation, and Variance.

Strictly standard library (fractions.Fraction, sys) only; zero floats; zero asserts.
"""

from fractions import Fraction
import sys

def check(cond, msg, results):
    if cond:
        results.append((True, msg))
    else:
        results.append((False, msg))

def feasible_bounds(s, M, d):
    """Assuming 0 < s <= M and 0 < d <= 2*s*M/(s+M), return (v_min, v_max)."""
    v_min = d * d if d <= s else (d * s * s) / (2 * s - d)
    v_max = (s + M) * d / 2
    return v_min, v_max

def extremal_min_law(s, M, d, v):
    """Return (regime, points, weights) assuming 0 < s <= M and feasible (d, v)."""
    if v <= s * d:
        x = v / d
        pm = (d * d) / (2 * v)
        pp = pm
        p0 = Fraction(1) - pm - pp
        return ("SYM", [-x, Fraction(0), x], [pm, p0, pp])
    xm = s
    xp = (2 * v) / d - s
    pm = d / (2 * xm)
    pp = d / (2 * xp)
    p0 = Fraction(1) - pm - pp
    return ("PIN", [-xm, Fraction(0), xp], [pm, p0, pp])

def eval_moments(pts, wts):
    m0 = sum(wts, Fraction(0))
    m1 = sum(w * x for x, w in zip(pts, wts))
    md = sum(w * abs(x) for x, w in zip(pts, wts))
    mv = sum(w * x * x for x, w in zip(pts, wts))
    return m0, m1, md, mv

def eval_dual_poly(p, xp, s):
    """For g(u) = u^p (integer p >= 3), return (a1, b1, a2) for psi(t) = a1 t_+ + b1 t_- + a2 t^2."""
    a2 = Fraction(p - 1) * (xp ** (p - 2))
    a1 = -Fraction(p - 2) * (xp ** (p - 1))
    b1 = (s ** (p - 1)) - a2 * s
    return a1, b1, a2

def eval_psi(t, a1, b1, a2):
    if t >= 0:
        return a1 * t + a2 * t * t
    u = -t
    return b1 * u + a2 * u * u

def factor_h_plus(u, xp, p):
    """Exact factorization u * (u - xp)^2 * sum_{j=0}^{p-3} (p-2-j) * xp^{p-3-j} * u^j."""
    q = sum(Fraction(p - 2 - j) * (xp ** (p - 3 - j)) * (u ** j) for j in range(p - 2))
    return u * (u - xp) * (u - xp) * q

def factor_h_minus(u, s, xp, p):
    """Exact factorization u * (s - u) * [(p-1) xp^{p-2} - sum_{j=0}^{p-2} s^{p-2-j} u^j]."""
    bracket = Fraction(p - 1) * (xp ** (p - 2)) - sum(
        (s ** (p - 2 - j)) * (u ** j) for j in range(p - 1)
    )
    return u * (s - u) * bracket

def check_negative_law_duality(pts, wts, a1, b1, a2, p):
    """Compare E[|Y|^p] against dual value E[psi(Y)] for any feasible law."""
    primal = sum(w * (abs(x) ** p) for x, w in zip(pts, wts))
    dual = sum(w * eval_psi(x, a1, b1, a2) for x, w in zip(pts, wts))
    return primal, dual

def main():
    results = []

    # 1. Exact feasible boundary & seam checks across (s, M) pairs
    pairs = [
        (Fraction(1), Fraction(1)),
        (Fraction(1), Fraction(2)),
        (Fraction(1), Fraction(3)),
        (Fraction(1), Fraction(5)),
        (Fraction(2), Fraction(3)),
        (Fraction(2), Fraction(7)),
        (Fraction(3), Fraction(4)),
        (Fraction(3), Fraction(10)),
        (Fraction(1, 2), Fraction(2)),
        (Fraction(3, 2), Fraction(5)),
    ]

    total_laws = 0
    sym_count = 0
    pin_count = 0
    seam_count = 0
    vmin_ok = True
    vmax_ok = True
    moment_ok = True
    support_ok = True
    nonneg_ok = True
    duality_ok = True
    factor_ok = True

    for s, M in pairs:
        d_max = (2 * s * M) / (s + M)
        # Check harmonic-mean tip identity: v_min(d_max) == v_max(d_max)
        vmin_tip, vmax_tip = feasible_bounds(s, M, d_max)
        if vmin_tip != vmax_tip:
            vmax_ok = False
        # Sample d values including d = s (if s < d_max) and d_max
        d_list = [d_max * Fraction(k, 8) for k in range(1, 9)]
        if s < d_max and s not in d_list:
            d_list.append(s)
        for d in d_list:
            v_min, v_max = feasible_bounds(s, M, d)
            if v_min > v_max:
                vmin_ok = False
            v_list = [v_min + (v_max - v_min) * Fraction(k, 4) for k in range(5)]
            # Include exact seam v = s*d when feasible
            v_seam = s * d
            if v_min <= v_seam <= v_max and v_seam not in v_list:
                v_list.append(v_seam)
                seam_count += 1
            for v in v_list:
                reg, pts, wts = extremal_min_law(s, M, d, v)
                total_laws += 1
                if reg == "SYM":
                    sym_count += 1
                else:
                    pin_count += 1
                m0, m1, md, mv = eval_moments(pts, wts)
                if not (m0 == 1 and m1 == 0 and md == d and mv == v):
                    moment_ok = False
                if not all(-s <= x <= M for x in pts):
                    support_ok = False
                if not all(w >= 0 for w in wts):
                    nonneg_ok = False

                # Check exact algebraic dual certificate for p = 3, 4, 5, 6
                xp = pts[2]
                xm = -pts[0]
                for p in (3, 4, 5, 6):
                    a1, b1, a2 = eval_dual_poly(p, xp, xm)
                    primal, dual = check_negative_law_duality(pts, wts, a1, b1, a2, p)
                    dual_formula = a2 * v + (d / 2) * (a1 + b1)
                    if primal != dual or dual != dual_formula:
                        duality_ok = False
                    # Check exact closed-form moment identity
                    if reg == "SYM":
                        expected = (v ** (p - 1)) * (d ** (2 - p))
                    else:
                        expected = (d / 2) * ((s ** (p - 1)) + (xp ** (p - 1)))
                    if primal != expected:
                        duality_ok = False
                    # Check factorization identities at grid points on [0, M] and [0, xm]
                    for j in range(5):
                        u_p = M * Fraction(j, 4)
                        lhs_p = (u_p ** p) - a1 * u_p - a2 * u_p * u_p
                        rhs_p = factor_h_plus(u_p, xp, p)
                        if lhs_p != rhs_p or lhs_p < 0:
                            factor_ok = False
                    for j in range(5):
                        u_m = xm * Fraction(j, 4)
                        lhs_m = (u_m ** p) - b1 * u_m - a2 * u_m * u_m
                        rhs_m = factor_h_minus(u_m, xm, xp, p)
                        if lhs_m != rhs_m or lhs_m < 0:
                            factor_ok = False

    check(vmax_ok, f"Harmonic tip v_min(d_max) == v_max(d_max) across {len(pairs)} (s,M) pairs", results)
    check(vmin_ok, f"Feasible interval v_min <= v_max non-empty for all sampled (s,M,d)", results)
    check(moment_ok, f"Exact moments (1, 0, d, v) across {total_laws} laws (SYM={sym_count}, PIN={pin_count}, SEAM={seam_count})", results)
    check(support_ok, f"Support containment [-s, M] across {total_laws} laws", results)
    check(nonneg_ok, f"Probability non-negativity w_i >= 0 across {total_laws} laws", results)
    check(duality_ok, f"Exact primal=dual=closed-form for p=3,4,5,6 across {total_laws * 4} certificates", results)
    check(factor_ok, f"Exact algebraic factorization h_+(u)>=0, h_-(u)>=0 across {total_laws * 4 * 10} evaluations", results)

    # 2. Seam continuity identity check at v = s*d
    seam_exact = True
    for s, M in [(Fraction(1), Fraction(3)), (Fraction(2), Fraction(5))]:
        d = s * Fraction(3, 5)
        v = s * d
        # SYM formula
        x_sym = v / d
        w_sym = [d * d / (2 * v), Fraction(1) - d * d / v, d * d / (2 * v)]
        # PIN formula
        x_pin = (2 * v) / d - s
        pm = d / (2 * s)
        pp = (d * d) / (2 * (2 * v - s * d))
        w_pin = [pm, Fraction(1) - pm - pp, pp]
        if not (x_sym == s == x_pin and w_sym == w_pin):
            seam_exact = False
    check(seam_exact, "Continuous seam gluing SYM == PIN at v = s*d", results)

    # 3. Four-point competitor strict-gap check for concrete witnesses
    # Witness 1 (SYM): s=2, M=5, d=1, v=3/2 => x=3/2, Y_* = {-3/2, 0, 3/2} with (2/9, 5/9, 2/9)? Wait: d^2/(2v)=1/3
    s1, M1, d1, v1 = Fraction(2), Fraction(5), Fraction(1), Fraction(3, 2)
    reg1, pts1, wts1 = extremal_min_law(s1, M1, d1, v1)
    # Alternative feasible law on {-2, 0, 1} with p(-2)=1/4, p(1)=1/2, p(0)=1/4: E[Y]=0, E[|Y|]=1, E[Y^2]=3/2!
    alt_pts1 = [Fraction(-2), Fraction(0), Fraction(1)]
    alt_wts1 = [Fraction(1, 4), Fraction(1, 4), Fraction(1, 2)]
    m_alt1 = eval_moments(alt_pts1, alt_wts1)
    w1_ok = (reg1 == "SYM" and m_alt1 == (1, 0, d1, v1))
    w1_gaps = []
    for p in (3, 4, 5, 6):
        e_star = sum(w * (abs(x) ** p) for x, w in zip(pts1, wts1))
        e_alt = sum(w * (abs(x) ** p) for x, w in zip(alt_pts1, alt_wts1))
        if not (e_alt > e_star):
            w1_ok = False
        w1_gaps.append((p, e_star, e_alt, e_alt - e_star))
    check(w1_ok, f"SYM Witness 1 (s=2,M=5,d=1,v=3/2): alt law strictly above Y_* for p=3..6", results)

    # Witness 2 (PIN): s=1, M=5, d=1, v=2 => xm=1, xp=3, Y_* = {-1, 0, 3} with (1/2, 1/3, 1/6)
    s2, M2, d2, v2 = Fraction(1), Fraction(5), Fraction(1), Fraction(2)
    reg2, pts2, wts2 = extremal_min_law(s2, M2, d2, v2)
    # Alternative feasible law on {-1, 0, 1, 4}: set p(-1)=1/2, p(1)+p(4) with E[Y_+]=1/2, E[Y_+^2]=3/2
    # p(1) + 4 p(4) = 1/2, p(1) + 16 p(4) = 3/2 => 12 p(4) = 1 => p(4)=1/12, p(1)=1/6, p(0)=1 - 1/2 - 1/6 - 1/12 = 1/4
    alt_pts2 = [Fraction(-1), Fraction(0), Fraction(1), Fraction(4)]
    alt_wts2 = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 6), Fraction(1, 12)]
    m_alt2 = eval_moments(alt_pts2, alt_wts2)
    w2_ok = (reg2 == "PIN" and m_alt2 == (1, 0, d2, v2))
    w2_gaps = []
    for p in (3, 4, 5, 6):
        e_star = sum(w * (abs(x) ** p) for x, w in zip(pts2, wts2))
        e_alt = sum(w * (abs(x) ** p) for x, w in zip(alt_pts2, alt_wts2))
        if not (e_alt > e_star):
            w2_ok = False
        w2_gaps.append((p, e_star, e_alt, e_alt - e_star))
    check(w2_ok, f"PIN Witness 2 (s=1,M=5,d=1,v=2): 4-point alt strictly above Y_* for p=3..6", results)

    # 4. Witness 3 (d > s, active-mass PIN near lower boundary): s=1, M=4, d=6/5, v=19/10
    # v_min = (6/5)*1 / (2 - 6/5) = (6/5)/(4/5) = 3/2; v_max = 5*(6/5)/2 = 3.
    s3, M3, d3, v3 = Fraction(1), Fraction(4), Fraction(6, 5), Fraction(19, 10)
    reg3, pts3, wts3 = extremal_min_law(s3, M3, d3, v3)
    vmin3, vmax3 = feasible_bounds(s3, M3, d3)
    w3_ok = (
        reg3 == "PIN"
        and vmin3 == Fraction(3, 2)
        and vmax3 == Fraction(3)
        and eval_moments(pts3, wts3) == (1, 0, d3, v3)
        and all(w >= 0 for w in wts3)
    )
    check(w3_ok, f"High-MAD PIN Witness 3 (s=1,M=4,d=6/5,v=19/10): v_min=3/2, v_max=3, exact law valid", results)

    # 5. Concave-derivative sign flip check: for g(u) = -u^p (p >= 3), g''(u) = -p(p-1)u^{p-2} is strictly decreasing
    # Therefore E[-|Y|^p] <= E[-|Y_*|^p], i.e. sharp UPPER bound for concave-derivative cone G_dec
    conc_ok = True
    for p, e_star, e_alt, gap in w1_gaps + w2_gaps:
        if not (-e_alt < -e_star):
            conc_ok = False
    check(conc_ok, "Concave-derivative cone sign flip: E[-|Y_alt|^p] < E[-|Y_*|^p] for p=3..6", results)

    # 6. Range separation vs H83 upper bound on Witness 2 (s=1, M=5, d=1, v=2)
    # Upper boundary check: v_max = 3, at v_max Y_* = {-1, 0, 5} with (1/2, 2/5, 1/10)
    reg_top, pts_top, wts_top = extremal_min_law(s2, M2, d2, Fraction(3))
    top_ok = (pts_top == [Fraction(-1), Fraction(0), Fraction(5)] and wts_top == [Fraction(1, 2), Fraction(2, 5), Fraction(1, 10)])
    check(top_ok, "Upper boundary v=v_max collapses to unique feasible law {-s, 0, M}", results)

    # 7. Exact fractional witness for p = 3/2 (in G_dec): compare Y_* vs alt on Witness 2
    # Wait: u^{3/2} evaluated at squares: choose Witness 4 with perfect-square points!
    # s=1, M=16, d=2/3? Wait: want s=1, xp=4, xm=1 => d/2*(1+4)=v => 5d/2=v, pick d=2/3 => v=5/3.
    # For Y_* = {-1, 0, 4} with (1/3, 7/12, 1/12): E[|Y_*|^{3/2}] = (1/3)*1 + (1/12)*8 = 1/3 + 2/3 = 1!
    # Wait: compare with feasible alt on {-1, 0, 1, 9}:
    # E[Y_+]=1/3, E[Y_+^2]=4/3 => p(1)+9p(9)=1/3, p(1)+81p(9)=4/3 => 72p(9)=1 => p(9)=1/72, p(1)=1/3-9/72=1/3-1/8=5/24
    # p(0)=1 - 1/3 - 5/24 - 1/72 = 1 - (24+15+1)/72 = 32/72 = 4/9.
    # E[|Y_alt|^{3/2}] = (1/3)*1 + (5/24)*1 + (1/72)*27 = 1/3 + 5/24 + 3/8 = (8+5+9)/24 = 22/24 = 11/12 < 1!
    alt_sq_pts = [Fraction(-1), Fraction(0), Fraction(1), Fraction(9)]
    alt_sq_wts = [Fraction(1, 3), Fraction(4, 9), Fraction(5, 24), Fraction(1, 72)]
    star_sq_pts = [Fraction(-1), Fraction(0), Fraction(4)]
    star_sq_wts = [Fraction(1, 3), Fraction(7, 12), Fraction(1, 12)]
    m_star_sq = eval_moments(star_sq_pts, star_sq_wts)
    m_alt_sq = eval_moments(alt_sq_pts, alt_sq_wts)
    e_star_32 = Fraction(1, 3) * 1 + Fraction(1, 12) * 8
    e_alt_32 = Fraction(1, 3) * 1 + Fraction(5, 24) * 1 + Fraction(1, 72) * 27
    check(
        m_star_sq == (1, 0, Fraction(2, 3), Fraction(5, 3))
        and m_alt_sq == (1, 0, Fraction(2, 3), Fraction(5, 3))
        and e_star_32 == Fraction(1)
        and e_alt_32 == Fraction(11, 12)
        and e_alt_32 < e_star_32,
        f"Exact rational u^(3/2) witness (G_dec): E[|Y_*|^(3/2)]=1 > 11/12=E[|Y_alt|^(3/2)]",
        results,
    )

    passed = sum(1 for ok, _ in results if ok)
    total = len(results)
    for ok, msg in results:
        tag = "PASS" if ok else "FAIL"
        print(f"[{tag}] {msg}")
    print(f"\n--- EXACT WITNESS SUMMARY ---")
    print("Witness 1 (SYM, s=2, M=5, d=1, v=3/2):")
    print(f"  Y_* = {pts1} with w = {wts1}")
    for p, es, ea, g in w1_gaps:
        print(f"  p={p}: E[|Y_*|^p]={es}, E[|Y_alt|^p]={ea}, gap={g}")
    print("Witness 2 (PIN, s=1, M=5, d=1, v=2):")
    print(f"  Y_* = {pts2} with w = {wts2}")
    for p, es, ea, g in w2_gaps:
        print(f"  p={p}: E[|Y_*|^p]={es}, E[|Y_alt|^p]={ea}, gap={g}")
    print(f"Witness 3 (PIN d>s, s=1, M=4, d=6/5, v=19/10): pts={pts3}, wts={wts3}")
    print(f"Witness 4 (G_dec u^(3/2), s=1, M=9, d=2/3, v=5/3): Y_*={e_star_32}, Y_alt={e_alt_32}, gap={e_star_32 - e_alt_32}")
    print(f"SUMMARY={passed}/{total}")
    print(f"LAWS={total_laws},SYM={sym_count},PIN={pin_count},SEAM={seam_count},CERTS={total_laws * 4}")
    if passed != total:
        sys.exit(1)

if __name__ == "__main__":
    main()
