#!/usr/bin/env python3
"""
Exact pure-Fraction / integer dual-mode verifier for:
  Simultaneous Denominator-Optimal Rational Enclosing Bracket Pairs
  and Semiconvergent Characterization for Mean-MAD-Variance Third-Moment Envelopes

Strict hygiene:
  - imports: fractions.Fraction, math.isqrt, sys only
  - zero float literals, float(), round(), math.sqrt(), assert, eval/exec
  - dual-mode identical stdout under normal and -O execution
  - fail-closed CLI: unknown args exit 2; --negative exits 2; --brute verifies 487/487 minimality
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


def exact_sqrt_rat(D):
    """If D > 0 is a rational square, return Fraction sqrt(D); else None."""
    n = D.numerator
    m = D.denominator
    rn = isqrt(n)
    rm = isqrt(m)
    if rn * rn == n and rm * rm == m:
        return Fraction(rn, rm)
    return None


def rat_cmp_s(D, r):
    """Compare r > 0 with s = sqrt(D): -1 if r < s, 0 if r == s, +1 if r > s."""
    r2 = r * r
    if r2 < D:
        return -1
    if r2 > D:
        return 1
    return 0


def rat_cmp_U(p, r):
    """Compare r > 0 with U = min(s_e, S_L): -1 if r < U, 0 if r == U, +1 if r > U."""
    if r >= p["S_L"]:
        if r > p["S_L"]:
            return 1
    W = (p["C0"] - r * r) / p["K"]
    if W <= 0:
        return 1
    pv = P_edge(p, W)
    if pv < 0:
        if r == p["S_L"]:
            return 0
        return -1
    if pv == 0:
        return 0
    return 1


def rat_in_open_AU(p, r):
    return r > p["A"] and rat_cmp_U(p, r) < 0


def sb_simplest(cmp_lo, cmp_hi):
    """
    Accelerated Stern-Brocot search for the unique simplest rational r = p/q > 0
    satisfying cmp_lo(r) == True and cmp_hi(r) == True.
    """
    ln, ld = 0, 1
    rn, rd = 1, 0
    while True:
        mn = ln + rn
        md = ld + rd
        m = Fraction(mn, md)
        if not cmp_lo(m):
            t = 1
            while not cmp_lo(Fraction(ln + 2 * t * rn, ld + 2 * t * rd)):
                t *= 2
            lo, hi = t, 2 * t - 1
            best = t
            while lo <= hi:
                mid = (lo + hi) // 2
                if not cmp_lo(Fraction(ln + mid * rn, ld + mid * rd)):
                    best = mid
                    lo = mid + 1
                else:
                    hi = mid - 1
            ln += best * rn
            ld += best * rd
        elif not cmp_hi(m):
            t = 1
            while not cmp_hi(Fraction(rn + 2 * t * ln, rd + 2 * t * ld)):
                t *= 2
            lo, hi = t, 2 * t - 1
            best = t
            while lo <= hi:
                mid = (lo + hi) // 2
                if not cmp_hi(Fraction(rn + mid * ln, rd + mid * ld)):
                    best = mid
                    lo = mid + 1
                else:
                    hi = mid - 1
            rn += best * ln
            rd += best * ld
        else:
            return m


def simplest_in_AU(p):
    return sb_simplest(lambda r: r > p["A"], lambda r: rat_cmp_U(p, r) < 0)


def simplest_left(p):
    """Unique simplest rational ell* in (A, s]."""
    D = p["D"]
    A = p["A"]
    return sb_simplest(lambda r: r > A, lambda r: rat_cmp_s(D, r) <= 0)


def simplest_right(p):
    """Unique simplest rational u* in [s, U)."""
    D = p["D"]
    return sb_simplest(lambda r: rat_cmp_s(D, r) >= 0, lambda r: rat_cmp_U(p, r) < 0)


def grid_optimal_k(p):
    """Exact least k >= 1 such that aligned 10^-k bracket of s lies strictly in (A, U)."""
    D = p["D"]
    n = D.numerator
    d = D.denominator
    k = 1
    while True:
        scale = 10 ** k
        q_int = isqrt((n * scale * scale) // d)
        lo = Fraction(q_int, scale)
        if q_int * q_int * d == n * scale * scale:
            hi = lo
        else:
            hi = Fraction(q_int + 1, scale)
        if rat_in_open_AU(p, lo) and rat_in_open_AU(p, hi):
            return k, lo, hi
        k += 1


def cf_enclosing_bracket(p):
    """Exact integer quadratic-surd CF recurrence for s = sqrt(D_int)/M."""
    D = p["D"]
    sq = exact_sqrt_rat(D)
    if sq is not None:
        return sq, sq, 0, True
    N = D.numerator
    M = D.denominator
    D_int = N * M
    root_int = isqrt(D_int)
    P = 0
    Q = M
    p_prev, p_curr = 0, 1
    q_prev, q_curr = 1, 0
    best_lo = None
    best_hi = None
    m = 0
    while True:
        a = (P + root_int) // Q
        p_next = a * p_curr + p_prev
        q_next = a * q_curr + q_prev
        conv = Fraction(p_next, q_next)
        if m % 2 == 0:
            best_lo = conv
        else:
            best_hi = conv
        if (
            best_lo is not None
            and best_hi is not None
            and rat_in_open_AU(p, best_lo)
            and rat_in_open_AU(p, best_hi)
        ):
            return best_lo, best_hi, m, False
        P_next = a * Q - P
        Q_next = (D_int - P_next * P_next) // Q
        P, Q = P_next, Q_next
        p_prev, p_curr = p_curr, p_next
        q_prev, q_curr = q_curr, q_next
        m += 1


def is_cf_semiconvergent(D, target):
    """
    Exact test whether target = pt/qt is a convergent or semiconvergent
    of s = sqrt(D): (p_{m-1} + j*p_m)/(q_{m-1} + j*q_m) for some m >= 0, 1 <= j <= a_m.
    """
    sq = exact_sqrt_rat(D)
    if sq is not None and target == sq:
        return True, 0, 0
    N = D.numerator
    M = D.denominator
    D_int = N * M
    root_int = isqrt(D_int)
    P = 0
    Q = M
    p_prev, p_curr = 0, 1
    q_prev, q_curr = 1, 0
    m = 0
    while q_curr <= target.denominator and m <= 200:
        a = (P + root_int) // Q
        if q_curr > 0:
            num_j = target.denominator - q_prev
            if num_j % q_curr == 0:
                j = num_j // q_curr
                if 1 <= j <= a and p_prev + j * p_curr == target.numerator:
                    return True, m, j
        p_next = a * p_curr + p_prev
        q_next = a * q_curr + q_prev
        P_next = a * Q - P
        Q_next = (D_int - P_next * P_next) // Q
        P, Q = P_next, Q_next
        p_prev, p_curr = p_curr, p_next
        q_prev, q_curr = q_curr, q_next
        m += 1
    return False, -1, -1


def brute_min_denom(cmp_lo, cmp_hi, q_max):
    """Brute-force check that no rational with denominator < q_max satisfies both predicates."""
    for q in range(1, q_max):
        for num in range(1, q):
            r = Fraction(num, q)
            if r.denominator == q and cmp_lo(r) and cmp_hi(r):
                return r
    return None


def main():
    unknown = [a for a in sys.argv[1:] if a not in ("--negative", "--brute")]
    if unknown:
        print(f"UNKNOWN_ARGUMENT={unknown[0]}")
        sys.exit(2)
    neg = "--negative" in sys.argv
    do_brute = "--brute" in sys.argv

    passed = 0
    failed = 0

    def check(label, cond, detail=""):
        nonlocal passed, failed
        if cond:
            passed += 1
            print(f"PASS {label}" + (f" | {detail}" if detail else ""))
        else:
            failed += 1
            print(f"FAIL {label}" + (f" | {detail}" if detail else ""))

    if neg:
        p = params(Fraction(1, 2), Fraction(1, 54), Fraction(217, 386370))
        u_star = simplest_right(p)
        found = brute_min_denom(
            lambda r: rat_cmp_s(p["D"], r) >= 0,
            lambda r: rat_cmp_U(p, r) < 0,
            u_star.denominator,
        )
        print(f"NEGATIVE_CONTROL_CHECK u_star={u_star} found_smaller={found}")
        if found is None:
            print(f"NEGATIVE_CONTROL_REJECTED: no rational with q < {u_star.denominator} lies in [s, U)")
            sys.exit(2)
        sys.exit(0)

    witnesses = [
        ("MAX_CF_OVER_OPT", Fraction(2, 5), Fraction(6, 25), Fraction(6651, 100000)),
        ("MAX_GRID_OVER_OPT", Fraction(1, 2), Fraction(1, 6), Fraction(53, 1800)),
        ("MAX_RATIO_SINGLE", Fraction(9, 20), Fraction(33, 400), Fraction(1347093, 59200000)),
        ("GRID_BEATS_WIDTH", Fraction(1, 2), Fraction(1, 54), Fraction(217, 386370)),
        ("WITNESS_A", Fraction(2, 5), Fraction(1, 5), Fraction(457, 10000)),
    ]

    for name, L, d, v in witnesses:
        p = params(L, d, v)
        r_star = simplest_in_AU(p)
        ell_star = simplest_left(p)
        u_star = simplest_right(p)
        cf_lo, cf_hi, cf_m, cf_sq = cf_enclosing_bracket(p)
        k_grid, _, _ = grid_optimal_k(p)
        if rat_cmp_s(p["D"], r_star) < 0:
            decomp_ok = (ell_star == r_star) and (u_star != r_star)
        elif rat_cmp_s(p["D"], r_star) > 0:
            decomp_ok = (u_star == r_star) and (ell_star != r_star)
        else:
            decomp_ok = (ell_star == r_star) and (u_star == r_star)
        sc_l, ml, jl = is_cf_semiconvergent(p["D"], ell_star)
        sc_u, mu_idx, ju = is_cf_semiconvergent(p["D"], u_star)
        opt_max = max(ell_star.denominator, u_star.denominator)
        cf_max = max(cf_lo.denominator, cf_hi.denominator)
        print(
            f"WITNESS {name}: k={k_grid} r*={r_star} "
            f"pair=({ell_star}, {u_star}) q_pair=({ell_star.denominator},{u_star.denominator}) "
            f"cf=({cf_lo}, {cf_hi}) q_cf=({cf_lo.denominator},{cf_hi.denominator}) "
            f"sc_l=(m={ml},j={jl}) sc_u=(m={mu_idx},j={ju})"
        )
        check(
            f"WIT_{name}",
            is_strict_interior(p)
            and decomp_ok
            and rat_in_open_AU(p, ell_star)
            and rat_in_open_AU(p, u_star)
            and rat_cmp_s(p["D"], ell_star) <= 0
            and rat_cmp_s(p["D"], u_star) >= 0
            and sc_l
            and sc_u
            and opt_max <= cf_max
            and opt_max < 10 ** k_grid,
        )

    # Brute-force minimality check on MAX_CF_OVER_OPT and WITNESS_A
    p_mc = params(Fraction(2, 5), Fraction(6, 25), Fraction(6651, 100000))
    ell_mc = simplest_left(p_mc)
    u_mc = simplest_right(p_mc)
    check(
        "BRUTE_MAX_CF_OVER_OPT",
        brute_min_denom(lambda r: r > p_mc["A"], lambda r: rat_cmp_s(p_mc["D"], r) <= 0, ell_mc.denominator) is None
        and brute_min_denom(lambda r: rat_cmp_s(p_mc["D"], r) >= 0, lambda r: rat_cmp_U(p_mc, r) < 0, u_mc.denominator) is None,
        f"ell*={ell_mc}, u*={u_mc}",
    )

    p_wa = params(Fraction(2, 5), Fraction(1, 5), Fraction(457, 10000))
    ell_wa = simplest_left(p_wa)
    u_wa = simplest_right(p_wa)
    check(
        "BRUTE_WITNESS_A",
        brute_min_denom(lambda r: r > p_wa["A"], lambda r: rat_cmp_s(p_wa["D"], r) <= 0, ell_wa.denominator) is None
        and brute_min_denom(lambda r: rat_cmp_s(p_wa["D"], r) >= 0, lambda r: rat_cmp_U(p_wa, r) < 0, u_wa.denominator) is None,
        f"ell*={ell_wa}, u*={u_wa}",
    )

    # Exact square collapse: s = 2/5, v = 89/1500 at (L, d) = (2/5, 1/5)
    p_sq = params(Fraction(2, 5), Fraction(1, 5), Fraction(89, 1500))
    sq_val = exact_sqrt_rat(p_sq["D"])
    l_sq = simplest_left(p_sq)
    u_sq = simplest_right(p_sq)
    r_sq = simplest_in_AU(p_sq)
    check(
        "EXACT_SQUARE_COLLAPSE",
        is_strict_interior(p_sq)
        and sq_val == Fraction(2, 5)
        and r_sq == Fraction(2, 5)
        and l_sq == Fraction(2, 5)
        and u_sq == Fraction(2, 5),
        f"s={sq_val}, r*={r_sq}, pair=({l_sq}, {u_sq})",
    )

    # Exact 487-case certified sweep from 3 x 5 x 39 = 585 combinations
    Ls = [Fraction(2, 5), Fraction(9, 20), Fraction(1, 2)]
    fracs = [Fraction(1, 6), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3)]
    n_total = 0
    n_cases = 0
    n_decomp = 0
    n_sc_both = 0
    n_max_beats_cf = 0
    n_max_ties_cf = 0
    n_max_beats_grid = 0
    n_sum_beats_cf = 0
    n_sum_beats_grid = 0
    n_not_conv = 0
    n_brute_ok = 0
    max_cf_over_opt = Fraction(1, 1)
    max_grid_over_opt = Fraction(1, 1)

    for L in Ls:
        R = Fraction(1) - L
        d_max = 2 * L * R
        for fr in fracs:
            d = fr * d_max
            v_lo = d * d
            v_hi = R * R * d / (2 * R - d)
            span = v_hi - v_lo
            for j in range(1, 40):
                n_total += 1
                v = v_lo + Fraction(j, 40) * span
                p = params(L, d, v)
                if not is_strict_interior(p):
                    continue
                n_cases += 1
                r_star = simplest_in_AU(p)
                ell_star = simplest_left(p)
                u_star = simplest_right(p)
                cf_lo, cf_hi, cf_m, cf_sq = cf_enclosing_bracket(p)
                k_grid, _, _ = grid_optimal_k(p)

                if rat_cmp_s(p["D"], r_star) < 0:
                    ok_d = (ell_star == r_star) and (u_star != r_star)
                elif rat_cmp_s(p["D"], r_star) > 0:
                    ok_d = (u_star == r_star) and (ell_star != r_star)
                else:
                    ok_d = (ell_star == r_star) and (u_star == r_star)
                if ok_d:
                    n_decomp += 1

                sc_l, _, _ = is_cf_semiconvergent(p["D"], ell_star)
                sc_u, _, _ = is_cf_semiconvergent(p["D"], u_star)
                if sc_l and sc_u:
                    n_sc_both += 1

                if do_brute:
                    bl = brute_min_denom(lambda r: r > p["A"], lambda r: rat_cmp_s(p["D"], r) <= 0, ell_star.denominator)
                    bu = brute_min_denom(lambda r: rat_cmp_s(p["D"], r) >= 0, lambda r: rat_cmp_U(p, r) < 0, u_star.denominator)
                    if bl is None and bu is None:
                        n_brute_ok += 1

                opt_max = max(ell_star.denominator, u_star.denominator)
                opt_sum = ell_star.denominator + u_star.denominator
                cf_max = max(cf_lo.denominator, cf_hi.denominator)
                cf_sum = cf_lo.denominator + cf_hi.denominator
                grid_q = 10 ** k_grid

                if opt_max < cf_max:
                    n_max_beats_cf += 1
                elif opt_max == cf_max:
                    n_max_ties_cf += 1
                if opt_max < grid_q:
                    n_max_beats_grid += 1
                if opt_sum < cf_sum:
                    n_sum_beats_cf += 1
                if opt_sum < grid_q:
                    n_sum_beats_grid += 1
                if ell_star != cf_lo or u_star != cf_hi:
                    n_not_conv += 1

                r_cf = Fraction(cf_max, opt_max)
                if r_cf > max_cf_over_opt:
                    max_cf_over_opt = r_cf
                r_gr = Fraction(grid_q, opt_max)
                if r_gr > max_grid_over_opt:
                    max_grid_over_opt = r_gr

    print(
        f"SWEEP grid={n_total} n={n_cases} decomp={n_decomp}/{n_cases} sc_both={n_sc_both}/{n_cases} "
        f"opt_max<cf_max={n_max_beats_cf}/{n_cases} ties={n_max_ties_cf}/{n_cases} "
        f"opt_max<grid={n_max_beats_grid}/{n_cases} "
        f"opt_sum<cf_sum={n_sum_beats_cf}/{n_cases} opt_sum<grid={n_sum_beats_grid}/{n_cases} "
        f"pair!=cf={n_not_conv}/{n_cases} max_cf_ratio={max_cf_over_opt} max_grid_ratio={max_grid_over_opt}"
    )

    check("SWEEP_GRID_585", n_total == 585, f"grid={n_total}")
    check("SWEEP_COUNT_487", n_cases == 487, f"n={n_cases}")
    check("SWEEP_DECOMP_ALL", n_decomp == n_cases, f"{n_decomp}/{n_cases}")
    check("SWEEP_SC_ALL", n_sc_both == n_cases, f"{n_sc_both}/{n_cases}")
    check("SWEEP_DOM_CF", n_max_beats_cf + n_max_ties_cf == n_cases, f"beats={n_max_beats_cf}, ties={n_max_ties_cf}")
    check("SWEEP_DOM_GRID", n_max_beats_grid == n_cases, f"{n_max_beats_grid}/{n_cases}")
    if do_brute:
        check("SWEEP_BRUTE_MINIMAL", n_brute_ok == n_cases, f"{n_brute_ok}/{n_cases}")

    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    if failed != 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
