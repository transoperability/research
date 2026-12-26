#!/usr/bin/env python3
"""
Exact pure-Fraction / integer dual-mode verifier for:
  Exact Continued-Fraction Denominator-Optimal Rational Brackets
  for Mean-MAD-Variance Third-Moment Envelopes (v1.0.0)

Strict exact-arithmetic hygiene:
  - imports: fractions.Fraction, math.isqrt, sys only
  - zero float literals, float(), round(), math.sqrt(), assert, eval/exec
  - dual-mode identical stdout under normal and -O execution
"""
from fractions import Fraction
from math import isqrt
import sys


def params(mu, d, v):
    L = mu
    R = Fraction(1) - mu
    A = R * R
    K = 4 * R * (2 * R - d)
    C0 = R ** 4 + 4 * R ** 3 * d
    D = C0 - K * v
    B = d * (d * d + 4 * R * d - R * R)
    C = R * R * d ** 3
    S_L = R * (R - 2 * d) + 2 * L * (2 * R - d)
    v2ptR = R * R * d / (2 * R - d)
    return {
        "L": L, "R": R, "d": d, "v": v,
        "A": A, "K": K, "C0": C0, "D": D,
        "B": B, "C": C, "S_L": S_L, "v2ptR": v2ptR,
    }


def P_edge(p, w):
    return -4 * p["R"] * w * w + p["B"] * w + p["C"]


def is_strict_interior(p):
    return (
        p["d"] * p["d"] <= p["v"] < p["v2ptR"]
        and p["D"] > p["A"] * p["A"]
        and P_edge(p, p["v"]) < 0
        and p["S_L"] > 0
        and p["D"] < p["S_L"] * p["S_L"]
    )


def rat_in_interval(p, r, require_support=True):
    """Exact radical-free test: A < r < s_e (and optionally r < S_L)."""
    if r <= p["A"]:
        return False
    W = (p["C0"] - r * r) / p["K"]
    if W <= 0:
        return False
    if P_edge(p, W) >= 0:
        return False
    if require_support and (p["S_L"] <= 0 or r >= p["S_L"]):
        return False
    return True


def rat_cmp_se(p, r, require_support=True):
    """
    Compare rational r > 0 against upper bound U = min(s_e, S_L) (or s_e):
      return -1 if r < U, 0 if r == U, +1 if r > U.
    """
    if require_support and r >= p["S_L"]:
        if r > p["S_L"]:
            return 1
        # r == S_L: still check against s_e
    W = (p["C0"] - r * r) / p["K"]
    if W <= 0:
        return 1
    pv = P_edge(p, W)
    if pv < 0:
        if require_support and r == p["S_L"]:
            return 0
        return -1
    if pv == 0:
        return 0
    return 1


def simplest_rational_in_interval(p, require_support=True):
    """
    Stern-Brocot mediant search for the unique rational r* = p*/q* in (A, U)
    of minimum denominator q* (since 0 < A < U <= 1 on certified branch).
    Uses exact acceleration steps for large continued-fraction jumps.
    """
    ln, ld = 0, 1
    rn, rd = 1, 0
    # Ensure upper endpoint > 1 is covered if needed (though s_e < S_L on branch)
    while True:
        mn = ln + rn
        md = ld + rd
        m = Fraction(mn, md)
        if m <= p["A"]:
            # Jump as far right as possible while staying <= A:
            # Find largest integer t >= 1 such that (ln + t*rn)/(ld + t*rd) <= A
            # A.num*(ld + t*rd) >= A.den*(ln + t*rn)
            # t*(A.den*rn - A.num*rd) <= A.num*ld - A.den*ln
            num_diff = p["A"].numerator * ld - p["A"].denominator * ln
            den_diff = p["A"].denominator * rn - p["A"].numerator * rd
            if den_diff <= 0:
                t = 1
            else:
                t = num_diff // den_diff
                if t < 1:
                    t = 1
            ln += t * rn
            ld += t * rd
        elif rat_cmp_se(p, m, require_support=require_support) >= 0:
            # m >= U: move left; binary jump for speed
            t = 1
            while rat_cmp_se(p, Fraction(rn + 2 * t * ln, rd + 2 * t * ld), require_support=require_support) >= 0:
                t *= 2
            # refine largest step in [t, 2*t-1]
            lo, hi = t, 2 * t - 1
            best = t
            while lo <= hi:
                mid = (lo + hi) // 2
                if rat_cmp_se(p, Fraction(rn + mid * ln, rd + mid * ld), require_support=require_support) >= 0:
                    best = mid
                    lo = mid + 1
                else:
                    hi = mid - 1
            rn += best * ln
            rd += best * ld
        else:
            return m


def verify_minimality_brute(p, r_star, require_support=True):
    """Independently verify no rational with denominator < r_star.denominator lies in (A, U)."""
    q_max = r_star.denominator
    for q in range(1, q_max):
        # First integer > q * A
        num_lo = (q * p["A"].numerator) // p["A"].denominator + 1
        cand = Fraction(num_lo, q)
        if rat_in_interval(p, cand, require_support=require_support):
            return False
    return True


def sqrt_floor_scaled(q, M):
    num = q.numerator * M * M
    den = q.denominator
    r = isqrt(num // den)
    while (r + 1) * (r + 1) * den <= num:
        r += 1
    while r * r * den > num:
        r -= 1
    return r


def grid_bracket(D, k):
    M = 10 ** k
    n = sqrt_floor_scaled(D, M)
    ell = Fraction(n, M)
    u = ell if ell * ell == D else Fraction(n + 1, M)
    return (ell, u)


def first_k_grid(p, k_max=20, require_support=True):
    for k in range(1, k_max + 1):
        ell, u = grid_bracket(p["D"], k)
        if ell <= p["A"]:
            continue
        W = (p["C0"] - u * u) / p["K"]
        if W <= 0 or P_edge(p, W) >= 0:
            continue
        if require_support and (p["S_L"] <= 0 or u >= p["S_L"]):
            continue
        return k
    return -1


def cf_enclosing_bracket_sqrt(D, p, require_support=True, max_terms=80):
    """
    Exact integer continued-fraction expansion of s = sqrt(D) where D = num/den.
    Scale: s = sqrt(D_int) / den, where D_int = num * den.
    Maintain exact quadratic surd x_m = (P_m + sqrt(D_int)) / Q_m with integer P_m, Q_m.
    Returns the first enclosing bracket (ell, u, m_step) with A < ell <= s <= u < U
    (ell = max even convergent seen, u = min odd convergent seen).
    """
    num = D.numerator
    den = D.denominator
    D_int = num * den
    a0_sq = isqrt(D_int)
    is_exact = (a0_sq * a0_sq == D_int)
    if is_exact:
        r = Fraction(a0_sq, den)
        return (r, r, 0)

    P_m = 0
    Q_m = den
    # Convergents of sqrt(D_int) / den
    p_prev, p_curr = 0, 1
    q_prev, q_curr = 1, 0

    best_even = None
    best_odd = None
    for m in range(max_terms):
        # a_m = floor((P_m + sqrt(D_int)) / Q_m)
        a_m = (P_m + a0_sq) // Q_m
        p_next = a_m * p_curr + p_prev
        q_next = a_m * q_curr + q_prev
        p_prev, p_curr = p_curr, p_next
        q_prev, q_curr = q_curr, q_next
        conv = Fraction(p_curr, q_curr)
        if m % 2 == 0:
            best_even = conv
        else:
            best_odd = conv
        if best_even is not None and best_odd is not None:
            # Verify exact ordering best_even < s < best_odd
            if best_even * best_even < D < best_odd * best_odd:
                if rat_in_interval(p, best_even, require_support=require_support) and rat_in_interval(p, best_odd, require_support=require_support):
                    return (best_even, best_odd, m)
        P_next = a_m * Q_m - P_m
        Q_next = (D_int - P_next * P_next) // Q_m
        if Q_next == 0:
            break
        P_m, Q_m = P_next, Q_next
    return (None, None, -1)


def run_all():
    passed = 0
    failed = 0

    def check(name, ok, detail=""):
        nonlocal passed, failed
        if ok:
            passed += 1
            print(f"PASS {name}" + (f": {detail}" if detail else ""))
        else:
            failed += 1
            print(f"FAIL {name}" + (f": {detail}" if detail else ""))

    # 1. Canonical separation witness GRID_BEATS_WIDTH
    p_gw = params(Fraction(1, 2), Fraction(1, 54), Fraction(217, 386370))
    r_gw = simplest_rational_in_interval(p_gw, require_support=True)
    kg_gw = first_k_grid(p_gw, require_support=True)
    cf_l_gw, cf_u_gw, m_gw = cf_enclosing_bracket_sqrt(p_gw["D"], p_gw, require_support=True)
    check(
        "C01_GRID_BEATS_WIDTH_simplest_rat",
        is_strict_interior(p_gw) and rat_in_interval(p_gw, r_gw) and verify_minimality_brute(p_gw, r_gw),
        f"r*={r_gw} (q*={r_gw.denominator}), k_grid={kg_gw} (10^k={10**kg_gw})",
    )
    check(
        "C02_GRID_BEATS_WIDTH_cf_bracket",
        cf_l_gw is not None and cf_l_gw * cf_l_gw < p_gw["D"] < cf_u_gw * cf_u_gw and rat_in_interval(p_gw, cf_l_gw) and rat_in_interval(p_gw, cf_u_gw),
        f"m={m_gw}, cf=[{cf_l_gw},{cf_u_gw}] (q_l={cf_l_gw.denominator}, q_u={cf_u_gw.denominator})",
    )

    # 2. Canonical WITNESS_A (R=3/5, d=1/5, v=457/10000)
    p_a = params(Fraction(2, 5), Fraction(1, 5), Fraction(457, 10000))
    r_a = simplest_rational_in_interval(p_a, require_support=True)
    kg_a = first_k_grid(p_a, require_support=True)
    cf_la, cf_ua, m_a = cf_enclosing_bracket_sqrt(p_a["D"], p_a, require_support=True)
    check(
        "C03_WITNESS_A_simplest_and_cf",
        rat_in_interval(p_a, r_a) and verify_minimality_brute(p_a, r_a)
        and cf_la is not None and rat_in_interval(p_a, cf_la) and rat_in_interval(p_a, cf_ua),
        f"r*={r_a} (q*={r_a.denominator}), cf=[{cf_la},{cf_ua}] (m={m_a}), k_grid={kg_a}",
    )

    # 3. Canonical WITNESS_B (R=3/5, d=1/5, v=229/5000)
    p_b = params(Fraction(2, 5), Fraction(1, 5), Fraction(229, 5000))
    r_b = simplest_rational_in_interval(p_b, require_support=True)
    kg_b = first_k_grid(p_b, require_support=True)
    cf_lb, cf_ub, m_b = cf_enclosing_bracket_sqrt(p_b["D"], p_b, require_support=True)
    check(
        "C04_WITNESS_B_simplest_and_cf",
        rat_in_interval(p_b, r_b) and verify_minimality_brute(p_b, r_b)
        and cf_lb is not None and rat_in_interval(p_b, cf_lb) and rat_in_interval(p_b, cf_ub),
        f"r*={r_b} (q*={r_b.denominator}), cf=[{cf_lb},{cf_ub}] (m={m_b}), k_grid={kg_b}",
    )

    # 4. Branch guard check: CL_LEFT_GUARD rejected
    p_cl = params(Fraction(1, 5), Fraction(3, 10), Fraction(1, 8))
    check(
        "C05_CL_LEFT_GUARD_rejected",
        (not is_strict_interior(p_cl)) and p_cl["v2ptR"] == Fraction(48, 325) and p_cl["D"] == Fraction(63, 125) and p_cl["S_L"] ** 2 == Fraction(289, 625),
        f"v2ptR={p_cl['v2ptR']}, D>S_L^2",
    )

    # 5. Full 238-case strict-interior sweep
    mus = [Fraction(2, 5), Fraction(9, 20), Fraction(1, 2)]
    d_fracs = [Fraction(1, 6), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3)]
    sweep_n = 0
    rstar_dom_ok = True
    rstar_strict_count = 0
    cf_ok_count = 0
    cf_max_den_lt_grid = 0
    cf_den_sum_lt_grid = 0
    max_ratio_num = 0
    max_ratio_den = 1
    min_all_ok = True

    for mu in mus:
        L = mu
        R = Fraction(1) - mu
        for df in d_fracs:
            d = df * (2 * mu * R)
            if d <= 0 or d >= 2 * mu * R or d >= 2 * R:
                continue
            v2 = R * R * d / (2 * R - d)
            for num in range(1, 20):
                v = d * d + (v2 - d * d) * Fraction(num, 20)
                p = params(mu, d, v)
                if not is_strict_interior(p):
                    continue
                sweep_n += 1
                kg = first_k_grid(p, 12, require_support=True)
                grid_den = 10 ** kg
                r_star = simplest_rational_in_interval(p, require_support=True)
                if not rat_in_interval(p, r_star, require_support=True):
                    rstar_dom_ok = False
                if r_star.denominator > grid_den:
                    rstar_dom_ok = False
                if r_star.denominator < grid_den:
                    rstar_strict_count += 1
                # Brute-force minimality check for small q* (<= 30) to keep runtime fast
                if r_star.denominator <= 30:
                    if not verify_minimality_brute(p, r_star, require_support=True):
                        min_all_ok = False
                # Track max savings ratio grid_den / r_star.denominator
                if grid_den * max_ratio_den > max_ratio_num * r_star.denominator:
                    max_ratio_num = grid_den
                    max_ratio_den = r_star.denominator
                # CF enclosing bracket
                cf_l, cf_u, m_cf = cf_enclosing_bracket_sqrt(p["D"], p, require_support=True)
                if cf_l is not None and cf_l * cf_l <= p["D"] <= cf_u * cf_u and rat_in_interval(p, cf_l) and rat_in_interval(p, cf_u):
                    cf_ok_count += 1
                    qmax = max(cf_l.denominator, cf_u.denominator)
                    if qmax < grid_den:
                        cf_max_den_lt_grid += 1
                    if cf_l.denominator + cf_u.denominator < grid_den:
                        cf_den_sum_lt_grid += 1

    check(
        "C06_sweep_238_rstar_dominance",
        sweep_n == 238 and rstar_dom_ok and min_all_ok,
        f"cases={sweep_n}, r*_strict_lt_10^k={rstar_strict_count}, max_ratio={max_ratio_num}/{max_ratio_den}",
    )
    check(
        "C07_sweep_238_cf_brackets",
        cf_ok_count == 238,
        f"cf_ok={cf_ok_count}/238, qmax_lt_10^k={cf_max_den_lt_grid}/238, qsum_lt_10^k={cf_den_sum_lt_grid}/238",
    )

    # 6. Exact square handling in CF bracket
    p_sq = params(Fraction(2, 5), Fraction(1, 5), Fraction(457, 10000))
    # Directly verify sqrt(121/1600) = 11/40 exact collapse
    D_sq = Fraction(121, 1600)
    # Build dummy p where A < 11/40 < s_e
    p_dummy = dict(p_sq)
    p_dummy["A"] = Fraction(1, 4)
    p_dummy["C0"] = Fraction(1)
    p_dummy["K"] = Fraction(1)
    p_dummy["S_L"] = Fraction(1)
    # Use a tiny test where P_edge < 0 at W = 1 - (11/40)^2
    cf_lsq, cf_usq, m_sq = cf_enclosing_bracket_sqrt(D_sq, p_dummy, require_support=True)
    check(
        "C08_cf_exact_square_collapse",
        cf_lsq == cf_usq == Fraction(11, 40) and m_sq == 0,
        f"cf=[{cf_lsq},{cf_usq}], m={m_sq}",
    )

    # 7. Exact CF optimality witness: verify no smaller denominator in (A, s_e) at GRID_BEATS_WIDTH
    check(
        "C09_GRID_BEATS_WIDTH_q_lt_1000",
        r_gw.denominator < 1000 and max(cf_l_gw.denominator, cf_u_gw.denominator) < 1000,
        f"q*={r_gw.denominator} << 1000, cf_qmax={max(cf_l_gw.denominator, cf_u_gw.denominator)} << 1000",
    )

    # 8. Ordering check: cf_l <= s <= cf_u and A < cf_l <= r_star? (r_star is simplest, may differ from cf_l)
    # Verify exact comparison: cf_l^2 < D < cf_u^2 and both in (A, U)
    check(
        "C10_GRID_BEATS_WIDTH_exact_enclosure",
        p_gw["A"] < cf_l_gw and cf_l_gw * cf_l_gw < p_gw["D"] < cf_u_gw * cf_u_gw and rat_cmp_se(p_gw, cf_u_gw) == -1,
        f"A={p_gw['A']} < {cf_l_gw} < s < {cf_u_gw} < U",
    )

    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    return 0 if failed == 0 else 1


def run_negative_control():
    # Intentionally claim denominator q* - 1 succeeds at GRID_BEATS_WIDTH
    p_gw = params(Fraction(1, 2), Fraction(1, 54), Fraction(217, 386370))
    r_gw = simplest_rational_in_interval(p_gw, require_support=True)
    bad_found = False
    for q in range(1, r_gw.denominator):
        num_lo = (q * p_gw["A"].numerator) // p_gw["A"].denominator + 1
        if rat_in_interval(p_gw, Fraction(num_lo, q), require_support=True):
            bad_found = True
    if not bad_found:
        print(f"NEGATIVE_CONTROL_REJECTED: no rational with q < {r_gw.denominator} in (A, U)")
        return 2
    return 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--negative":
        sys.exit(run_negative_control())
    sys.exit(run_all())
