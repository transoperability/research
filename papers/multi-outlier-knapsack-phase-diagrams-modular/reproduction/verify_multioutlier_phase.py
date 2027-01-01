#!/usr/bin/env python3
r"""
Exact rational verifier for:
  "Multi-Outlier Modular Knapsack Phase Diagrams on the Lorentz Cut-Cone Boundary"

Dependencies: Python standard library only (fractions, sys).
Zero floating-point operations, zero assert statements.
Dual-mode: identical output under `python3 -I -S -B -W error` and `python3 -I -S -B -O -W error`.
Negative control: `--negative` exits with code 2.
Fail-closed CLI: unrecognized flags exit with code 2.
"""

from fractions import Fraction
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(1)


def gcd_int(a, b):
    a = abs(a)
    b = abs(b)
    while b:
        a, b = b, a % b
    return a


def gcd_list(vals):
    g = 0
    for v in vals:
        g = gcd_int(g, v)
    return g


def bareiss_det_int(mat):
    """Exact integer determinant via fraction-free Bareiss algorithm."""
    n = len(mat)
    if n == 0:
        return 1
    a = [[int(x) for x in row] for row in mat]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            swap_row = -1
            for i in range(k + 1, n):
                if a[i][k] != 0:
                    swap_row = i
                    break
            if swap_row == -1:
                return 0
            a[k], a[swap_row] = a[swap_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = a[i][j] * pivot - a[i][k] * a[k][j]
                if num % prev_pivot != 0:
                    fail("Bareiss exact division failed")
                a[i][j] = num // prev_pivot
            a[i][k] = 0
        prev_pivot = pivot
    return sign * a[n - 1][n - 1]


def enumerate_feasible_excess(E_res, d, U):
    """Return (delta0, all_feasible_x, pareto_minimal_x) for x in {0..U-1}^m."""
    m = len(E_res)
    delta0 = (-sum(E_res)) % d
    feas = []

    def rec(idx, cur, s):
        if idx == m:
            if s % d == delta0:
                feas.append(tuple(cur))
            return
        e = E_res[idx]
        for val in range(U):
            cur.append(val)
            rec(idx + 1, cur, s + e * val)
            cur.pop()

    rec(0, [], 0)
    pmin = []
    for x in feas:
        dominated = False
        for y in feas:
            if y != x:
                le_all = True
                for i in range(m):
                    if y[i] > x[i]:
                        le_all = False
                        break
                if le_all:
                    dominated = True
                    break
        if not dominated:
            pmin.append(x)
    return delta0, feas, pmin


def lower_hull_2d_decreasing_x1(pmin):
    """
    Compute extreme points of conv(pmin) + R_{>=0}^2 ordered by strictly
    decreasing x1 (hence strictly increasing x2), and their strictly
    increasing critical slopes rho_k = (x2[k+1] - x2[k]) / (x1[k] - x1[k+1]).
    """
    pts = sorted(pmin, key=lambda pt: (-pt[0], pt[1]))
    hull = []
    for pt in pts:
        while len(hull) >= 2:
            p0 = hull[-2]
            p1 = hull[-1]
            # Slope (p1 - p0) vs (pt - p1) in decreasing-x1 order:
            # rho(p0, p1) = (p1[1] - p0[1]) / (p0[0] - p1[0])
            # rho(p1, pt) = (pt[1] - p1[1]) / (p1[0] - pt[0])
            # Strict convexity requires rho(p0, p1) < rho(p1, pt)
            lhs = (p1[1] - p0[1]) * (p1[0] - pt[0])
            rhs = (pt[1] - p1[1]) * (p0[0] - p1[0])
            if lhs >= rhs:
                hull.pop()
            else:
                break
        hull.append(pt)
    slopes = []
    for k in range(len(hull) - 1):
        num = hull[k + 1][1] - hull[k][1]
        den = hull[k][0] - hull[k + 1][0]
        if num <= 0 or den <= 0:
            fail("Non-positive critical slope in lower hull")
        slopes.append(Fraction(num, den))
    for k in range(len(slopes) - 1):
        if not (slopes[k] < slopes[k + 1]):
            fail("Critical slopes not strictly increasing")
    return hull, slopes


def eval_excess_cost(gamma_vec, x):
    total = Fraction(0, 1)
    for g, xi in zip(gamma_vec, x):
        total += g * xi
    return total


def solve_optimal_excess(gamma_vec, feas):
    """Exact minimum cost and all minimizers in feas."""
    best_cost = None
    best_xs = []
    for x in feas:
        c = eval_excess_cost(gamma_vec, x)
        if best_cost is None or c < best_cost:
            best_cost = c
            best_xs = [x]
        elif c == best_cost:
            best_xs.append(x)
    return best_cost, best_xs


def build_balanced_v(T, q_blocks):
    """Find balanced v_j >= 1 with sum(q_j * v_j) = T and max(v_j) ~ T/Q."""
    s = len(q_blocks)
    Q = sum(q_blocks)
    G = gcd_list(q_blocks)
    if T % G != 0:
        return None
    T_red = T // G
    a = [qj // G for qj in q_blocks]
    Q_red = Q // G
    base = T_red // Q_red
    rem = T_red - base * Q_red
    if s == 2:
        a0, a1 = a[0], a[1]
        for rad in range(0, 201):
            for dv0 in ((0,) if rad == 0 else (rad, -rad)):
                rhs = rem - a0 * dv0
                if rhs % a1 == 0:
                    dv1 = rhs // a1
                    v0 = base + dv0
                    v1 = base + dv1
                    if v0 >= 1 and v1 >= 1:
                        if q_blocks[0] * v0 + q_blocks[1] * v1 == T:
                            return [v0, v1]
        return None
    elif s == 3:
        a0, a1, a2 = a[0], a[1], a[2]
        for rad in range(0, 80):
            for dv0 in range(-rad, rad + 1):
                for dv1 in range(-rad, rad + 1):
                    if max(abs(dv0), abs(dv1)) != rad:
                        continue
                    rhs = rem - a0 * dv0 - a1 * dv1
                    if rhs % a2 == 0:
                        dv2 = rhs // a2
                        v0, v1, v2 = base + dv0, base + dv1, base + dv2
                        if v0 >= 1 and v1 >= 1 and v2 >= 1:
                            if q_blocks[0] * v0 + q_blocks[1] * v1 + q_blocks[2] * v2 == T:
                                return [v0, v1, v2]
        return None
    return None


def fill_unit_prefix(amount, k_unit, p_bg):
    """Represent 0 <= amount <= k_unit * p_bg across k_unit blocks of size p_bg."""
    if amount < 0 or amount > k_unit * p_bg:
        return None
    m_full = amount // p_bg
    r0 = amount % p_bg
    vec = [p_bg] * m_full
    if m_full < k_unit:
        vec.append(r0)
        vec.extend([0] * (k_unit - m_full - 1))
    return vec


def represent_weight_in_pos(target, k_unit, p_bg, E_blocks, u_E):
    """Represent target weight using E_blocks (weights u_E) and unit prefix."""
    m = len(E_blocks)
    a_E = [0] * m
    rem = target
    for idx in range(m):
        if rem > k_unit * p_bg - p_bg:
            need = rem - (k_unit * p_bg - p_bg)
            take = (need + u_E[idx] - 1) // u_E[idx]
            if take > E_blocks[idx]:
                take = E_blocks[idx]
            a_E[idx] = take
            rem -= take * u_E[idx]
    pref = fill_unit_prefix(rem, k_unit, p_bg)
    if pref is None:
        return None
    return pref, a_E


def build_multioutlier_orbit_matrix(p_bg, k_unit, thin_blocks, E_blocks, q_blocks, u_thin, u_E, v_vec):
    """
    Construct exact full-rank (r+s) x (r+s) cut-cone orbit matrix M for Lemma 2.1
    with m >= 2 macroscopic outliers E_1, ..., E_m.
    """
    t = len(thin_blocks)
    m = len(E_blocks)
    s = len(q_blocks)
    r = k_unit + t + m
    p_blocks = [p_bg] * k_unit + list(thin_blocks) + list(E_blocks)
    u_vec = [1] * k_unit + list(u_thin) + list(u_E)

    T_pos = sum(pi * ui for pi, ui in zip(p_blocks, u_vec))
    T_neg = sum(qj * vj for qj, vj in zip(q_blocks, v_vec))
    if T_pos != T_neg:
        fail("Unbalanced weight pair: T_pos != T_neg")

    W = q_blocks[-1] * v_vec[-1]
    U_pref = k_unit * p_bg
    u_max = max(u_vec)

    lo_R = u_max + 2
    hi_R = U_pref - p_bg - 2
    if lo_R > hi_R:
        fail("Unit prefix window empty")

    aE0 = [2] * m
    R_u = W - sum(aE0[idx] * u_E[idx] for idx in range(m))
    if R_u > hi_R:
        for idx in range(m):
            if R_u <= hi_R:
                break
            need = R_u - hi_R
            step = (need + u_E[idx] - 1) // u_E[idx]
            cap = (E_blocks[idx] - 2) - aE0[idx]
            add = step if step <= cap else cap
            aE0[idx] += add
            R_u -= add * u_E[idx]
    if R_u < lo_R or R_u > hi_R:
        fail("Could not place R_u=%d in [%d, %d] for E=%s u_E=%s W=%d" % (R_u, lo_R, hi_R, E_blocks, u_E, W))

    m_full = R_u // p_bg
    r0 = R_u % p_bg
    if r0 >= 1:
        pref0 = [p_bg] * m_full + [r0] + [0] * (k_unit - m_full - 1)
        piv_u = m_full
        sym_idx = -1
    else:
        pref0 = [p_bg] * (m_full - 1) + [p_bg - 1, 1] + [0] * (k_unit - m_full - 1)
        piv_u = m_full
        sym_idx = m_full - 1

    b0 = [0] * (s - 1) + [q_blocks[-1]]
    a0 = pref0 + [0] * t + list(aE0)

    orbits = [(a0, b0)]

    # Group 1: Unit-prefix rows (k_unit - 1 rows)
    for i in range(k_unit):
        if i == piv_u:
            continue
        pref = list(pref0)
        if i == sym_idx:
            pref[sym_idx] -= 1
            pref[piv_u + 1] += 1
        elif pref[i] > 0:
            pref[i] -= 1
            pref[piv_u] += 1
        else:
            pref[i] += 1
            pref[piv_u] -= 1
        orbits.append((pref + [0] * t + list(aE0), b0))

    # Group 2: Thin-component rows (t rows)
    for j in range(t):
        wj = u_thin[j]
        pref = fill_unit_prefix(R_u - wj, k_unit, p_bg)
        if pref is None:
            fail("Failed thin row prefix fill")
        thin_vec = [0] * t
        thin_vec[j] = 1
        orbits.append((pref + thin_vec + list(aE0), b0))

    # Group 3: Independent outlier pivot rows (m rows)
    for idx in range(m):
        aE = list(aE0)
        if 2 * aE0[idx] + 1 != E_blocks[idx]:
            aE[idx] = aE0[idx] + 1
            new_R = R_u - u_E[idx]
        else:
            aE[idx] = aE0[idx] - 1
            new_R = R_u + u_E[idx]
        pref = fill_unit_prefix(new_R, k_unit, p_bg)
        if pref is None:
            fail("Failed outlier pivot prefix fill")
        orbits.append((pref + [0] * t + aE, b0))

    # Group 4: Negative-side diagonal rows (s rows)
    for j in range(s):
        bj = [0] * s
        bj[j] = 1
        rep = represent_weight_in_pos(v_vec[j], k_unit, p_bg, E_blocks, u_E)
        if rep is None:
            fail("Failed negative-side representation for v_j")
        pref, aE = rep
        orbits.append((pref + [0] * t + aE, bj))

    if len(orbits) != r + s:
        fail("Orbit count mismatch")

    M = []
    for a_vec, b_vec in orbits:
        if len(a_vec) != r or len(b_vec) != s:
            fail("Orbit vector length mismatch")
        w_pos = 0
        for ai, pi, ui in zip(a_vec, p_blocks, u_vec):
            if ai < 0 or ai > pi:
                fail("Orbit positive coordinate out of range")
            w_pos += ai * ui
        w_neg = 0
        for bj, qj, vj in zip(b_vec, q_blocks, v_vec):
            if bj < 0 or bj > qj:
                fail("Orbit negative coordinate out of range")
            w_neg += bj * vj
        if w_pos != w_neg or w_pos == 0 or w_pos == T_pos:
            fail("Orbit not proper balanced")
        row = [ai * (pi - ai) for ai, pi in zip(a_vec, p_blocks)]
        row.extend([bj * (qj - bj) for bj, qj in zip(b_vec, q_blocks)])
        M.append(row)

    for i in range(r):
        for j in range(s):
            if M[i][r + j] != 0:
                fail("Upper-right block not zero")
    for j in range(s):
        for j2 in range(s):
            expected = (q_blocks[j] - 1) if j == j2 else 0
            if M[r + j][r + j2] != expected:
                fail("Lower-right block not diag(q_j - 1)")

    det_val = bareiss_det_int(M)
    if det_val == 0:
        fail("Orbit matrix is singular")
    return det_val, T_pos


def run_verification(negative_mode=False):
    total_checks = 0
    full_rank_dets = 0
    phase_chambers_checked = 0
    negative_controls = 0

    # =========================================================================
    # SECTION A: Modular Knapsack Phase Diagrams (m=2 and m=3)
    # =========================================================================

    # A1. Zero-Excess Collective Complementarity (Theorem 3.1a)
    delta0, feas, pmin = enumerate_feasible_excess((2, 3), 5, 1)
    if delta0 != 0 or pmin != [(0, 0)]:
        fail("A1 complementarity failed")
    total_checks += 1
    phase_chambers_checked += 1

    for e_single in (2, 3):
        for U_test in (1, 2, 3, 4):
            _, f_s, _ = enumerate_feasible_excess((e_single,), 5, U_test)
            if len(f_s) != 0:
                fail("A1 single-outlier trap failed")
            negative_controls += 1
    total_checks += 1

    # A2. Sub-Threshold Joint Unlocking (Theorem 3.1b)
    delta0, feas_u2, pmin_u2 = enumerate_feasible_excess((1, 2), 5, 2)
    if delta0 != 2 or pmin_u2 != [(0, 1)]:
        fail("A2 sub-threshold U=2 failed")
    _, feas_u3, pmin_u3 = enumerate_feasible_excess((1, 2), 5, 3)
    if set(pmin_u3) != {(0, 1), (2, 0)}:
        fail("A2 sub-threshold U=3 failed")
    hull_u3, slopes_u3 = lower_hull_2d_decreasing_x1(pmin_u3)
    if hull_u3 != [(2, 0), (0, 1)] or slopes_u3 != [Fraction(1, 2)]:
        fail("A2 decreasing-x1 slope law mismatch")
    c_left, b_left = solve_optimal_excess((Fraction(1, 5), Fraction(1, 2)), feas_u3)
    c_tie, b_tie = solve_optimal_excess((Fraction(1, 4), Fraction(1, 2)), feas_u3)
    c_right, b_right = solve_optimal_excess((Fraction(2, 5), Fraction(1, 2)), feas_u3)
    if b_left != [(2, 0)] or set(b_tie) != {(0, 1), (2, 0)} or b_right != [(0, 1)]:
        fail("A2 chamber split at rho=1/2 failed")
    total_checks += 3
    phase_chambers_checked += 2

    # A3. Degenerate Pareto-Minimal Point vs Extreme Points (Theorem 3.1c)
    delta0, feas_d7, pmin_d7 = enumerate_feasible_excess((1, 2), 7, 5)
    if delta0 != 4 or set(pmin_d7) != {(0, 2), (2, 1), (4, 0)}:
        fail("A3 d=7 pmin mismatch")
    hull_d7, slopes_d7 = lower_hull_2d_decreasing_x1(pmin_d7)
    if hull_d7 != [(4, 0), (0, 2)] or slopes_d7 != [Fraction(1, 2)]:
        fail("A3 d=7 decreasing-x1 slope law mismatch")
    total_checks += 1
    for num in range(1, 30):
        for den in range(1, 30):
            g = (Fraction(num, 100), Fraction(den, 100))
            if g[0] + g[1] >= 1:
                continue
            _, best = solve_optimal_excess(g, feas_d7)
            if best == [(2, 1)]:
                fail("A3 degenerate point (2,1) unexpectedly won strictly")
            if g[0] * 2 == g[1]:
                if set(best) != {(0, 2), (2, 1), (4, 0)}:
                    fail("A3 tie at rho=1/2 failed")
            elif g[0] * 2 < g[1]:
                if best != [(4, 0)]:
                    fail("A3 left chamber failed")
            else:
                if best != [(0, 2)]:
                    fail("A3 right chamber failed")
    total_checks += 2
    phase_chambers_checked += 2
    negative_controls += 1

    # A4. True 3-Chamber Two-Outlier Phase Diagram (Even d = 8, Theorem 3.1c)
    delta0, feas_d8, pmin_d8 = enumerate_feasible_excess((1, 3), 8, 5)
    if delta0 != 4 or set(pmin_d8) != {(0, 4), (1, 1), (4, 0)}:
        fail("A4 d=8 pmin mismatch")
    hull_d8, slopes_d8 = lower_hull_2d_decreasing_x1(pmin_d8)
    if hull_d8 != [(4, 0), (1, 1), (0, 4)] or slopes_d8 != [Fraction(1, 3), Fraction(3, 1)]:
        fail("A4 d=8 decreasing-x1 slope law mismatch")
    total_checks += 1
    test_pts_d8 = [
        ((Fraction(1, 10), Fraction(2, 5)), [(4, 0)]),          # rho = 1/4 < 1/3
        ((Fraction(1, 8), Fraction(3, 8)), [(1, 1), (4, 0)]),   # rho = 1/3 (critical)
        ((Fraction(1, 4), Fraction(1, 4)), [(1, 1)]),           # rho = 1 in (1/3, 3)
        ((Fraction(3, 8), Fraction(1, 8)), [(0, 4), (1, 1)]),   # rho = 3 (critical)
        ((Fraction(2, 5), Fraction(1, 10)), [(0, 4)]),          # rho = 4 > 3
    ]
    for g, exp_best in test_pts_d8:
        _, best = solve_optimal_excess(g, feas_d8)
        if set(best) != set(exp_best):
            fail("A4 d=8 chamber test failed for %s" % (g,))
        total_checks += 1
    phase_chambers_checked += 3

    # A5. True 3-Chamber Two-Outlier Phase Diagram (Composite d = 12)
    delta0, feas_d12, pmin_d12 = enumerate_feasible_excess((1, 5), 12, 7)
    if delta0 != 6 or set(pmin_d12) != {(0, 6), (1, 1), (6, 0)}:
        fail("A5 d=12 pmin mismatch")
    hull_d12, slopes_d12 = lower_hull_2d_decreasing_x1(pmin_d12)
    if hull_d12 != [(6, 0), (1, 1), (0, 6)] or slopes_d12 != [Fraction(1, 5), Fraction(5, 1)]:
        fail("A5 d=12 decreasing-x1 slope law mismatch")
    total_checks += 1
    for g, exp_best in [
        ((Fraction(1, 12), Fraction(1, 2)), [(6, 0)]),          # rho = 1/6 < 1/5
        ((Fraction(1, 10), Fraction(1, 2)), [(1, 1), (6, 0)]),  # rho = 1/5
        ((Fraction(1, 3), Fraction(1, 3)), [(1, 1)]),           # rho = 1
        ((Fraction(1, 2), Fraction(1, 10)), [(0, 6), (1, 1)]),  # rho = 5
        ((Fraction(1, 2), Fraction(1, 12)), [(0, 6)]),          # rho = 6 > 5
    ]:
        _, best = solve_optimal_excess(g, feas_d12)
        if set(best) != set(exp_best):
            fail("A5 d=12 chamber test failed")
        total_checks += 1
    phase_chambers_checked += 3

    # A6. Four-Chamber Three-Outlier Phase Diagram with Two Exact Triple Points (Theorem 3.1d)
    delta0, feas_3d, pmin_3d = enumerate_feasible_excess((2, 3, 5), 7, 4)
    exp_3d = {(0, 1, 3), (0, 2, 1), (1, 3, 0), (2, 0, 0)}
    if delta0 != 4 or set(pmin_3d) != exp_3d:
        fail("A6 m=3 d=7 pmin mismatch")
    test_pts_3d = [
        ((Fraction(1, 10), Fraction(3, 10), Fraction(3, 10)), [(2, 0, 0)]),
        ((Fraction(4, 10), Fraction(1, 10), Fraction(2, 10)), [(0, 2, 1)]),
        ((Fraction(5, 20), Fraction(1, 20), Fraction(10, 20)), [(1, 3, 0)]),
        ((Fraction(4, 10), Fraction(3, 10), Fraction(1, 10)), [(0, 1, 3)]),
        ((Fraction(3, 10), Fraction(1, 10), Fraction(4, 10)), [(2, 0, 0), (0, 2, 1), (1, 3, 0)]),
        ((Fraction(5, 16), Fraction(4, 16), Fraction(2, 16)), [(2, 0, 0), (0, 2, 1), (0, 1, 3)]),
    ]
    for g, exp_best in test_pts_3d:
        _, best = solve_optimal_excess(g, feas_3d)
        if set(best) != set(exp_best):
            fail("A6 m=3 chamber/triple-point failed for %s: got %s" % (g, best))
        total_checks += 1
    phase_chambers_checked += 4

    # A7. Infeasible Multi-Outlier Negative Controls
    for E_inf, d_inf, U_inf in [
        ((1, 1), 8, 2),
        ((1, 1), 8, 3),
        ((1, 1), 9, 4),
        ((1, 2), 8, 2),
        ((2, 2, 2), 8, 1),
        ((1, 1, 1), 7, 2),
        ((2, 4), 8, 1),
    ]:
        _, f_inf, _ = enumerate_feasible_excess(E_inf, d_inf, U_inf)
        if len(f_inf) != 0:
            fail("A7 expected infeasible case had solutions: %s" % ((E_inf, d_inf, U_inf),))
        negative_controls += 1
        total_checks += 1

    # Negative mode trigger check (--negative)
    if negative_mode:
        _, f_neg, _ = enumerate_feasible_excess((1, 1), 8, 3)
        if len(f_neg) == 0:
            sys.stderr.write("NEGATIVE_CONTROL_TRIGGERED: modular knapsack infeasible for E=(1, 1) mod 8 at U=3 (delta0=6 > max_sum=4)\n")
            sys.exit(2)
        fail("Negative control failed to trigger")

    # =========================================================================
    # SECTION B: Exact Full-Rank Multi-Outlier Orbit Matrix Realizations (Lemma 2.1)
    # =========================================================================
    realization_cases = [
        ("Complementarity U=1, d=5", [15, 25], 5, 20, [5], [1], [27, 38], [1, 1], 5, 1),
        ("Sub-threshold U=2, d=5", [15, 25], 5, 16, [5], [1], [21, 32], [1, 2], 5, 2),
        ("Sub-threshold U=3 ch(2,0)", [15, 25], 5, 16, [5], [1], [11, 52], [3, 1], 5, 3),
        ("d=8 Phase 1 u=(5,1)", [24, 40], 8, 12, [8], [1], [17, 75], [5, 1], 8, 5),
        ("d=8 Phase 2 u=(2,2)", [24, 40], 8, 12, [8], [1], [41, 43], [2, 2], 8, 5),
        ("d=8 Phase 3 u=(1,5)", [24, 40], 8, 12, [8], [1], [73, 19], [1, 5], 8, 5),
        ("d=8 Large-Gamma 161/183", [24, 40], 8, 10, [8], [1], [321, 323], [2, 2], 8, 5),
        ("d=12 3-neg Phase 2 u=(2,2)", [24, 36, 60], 12, 10, [12], [1], [61, 65], [2, 2], 12, 7),
        ("m=3 d=7 Ch1 u=(3,1,1)", [21, 35], 7, 14, [7], [1], [16, 45, 47], [3, 1, 1], 7, 4),
        ("m=3 d=7 Ch2 u=(1,3,2)", [21, 35], 7, 14, [7], [1], [58, 17, 33], [1, 3, 2], 7, 4),
        ("m=3 d=7 Ch3 u=(2,4,1)", [21, 35], 7, 14, [7], [1], [44, 10, 75], [2, 4, 1], 7, 4),
        ("m=3 d=7 Ch4 u=(1,2,4)", [21, 35], 7, 14, [7], [1], [58, 45, 19], [1, 2, 4], 7, 4),
        ("m=3 d=7 Large-Gamma 500/591", [21, 35], 7, 12, [7], [1], [282, 73, 145], [1, 3, 2], 7, 4),
        ("Sub-modulus G=12 d=4", [24, 36], 12, 10, [4, 8], [1, 2], [25, 27], [1, 1], 4, 2),
    ]

    for (label, q_blocks, p_bg, k_unit, thin_blocks, u_thin, E_blocks, u_E, d_trap, U_cap) in realization_cases:
        G = gcd_list(q_blocks)
        if p_bg % G != 0:
            fail("%s: p_bg not divisible by G" % label)
        if gcd_list(list(thin_blocks) + [G]) != d_trap:
            fail("%s: thin gcd mismatch" % label)
        for ue in u_E:
            if ue < 1 or ue > U_cap:
                fail("%s: u_E out of [1, U_cap]" % label)
        if sum(e * ue for e, ue in zip(E_blocks, u_E)) % d_trap != 0:
            fail("%s: outlier sum not 0 mod d_trap" % label)

        P_tot = k_unit * p_bg + sum(thin_blocks) + sum(E_blocks)
        gamma_emp = tuple(Fraction(e, P_tot) for e in E_blocks)
        if label == "d=8 Large-Gamma 161/183" and sum(gamma_emp) != Fraction(161, 183):
            fail("Exact Gamma mismatch for d=8 Large-Gamma")
        if label == "m=3 d=7 Large-Gamma 500/591" and sum(gamma_emp) != Fraction(500, 591):
            fail("Exact Gamma mismatch for m=3 Large-Gamma")
        E_res = tuple(e % d_trap for e in E_blocks)
        _, feas_loc, _ = enumerate_feasible_excess(E_res, d_trap, U_cap)
        x_chosen = tuple(ue - 1 for ue in u_E)
        opt_cost, opt_xs = solve_optimal_excess(gamma_emp, feas_loc)
        if x_chosen not in opt_xs:
            fail("%s: chosen x=%s not optimal (opt=%s)" % (label, x_chosen, opt_xs))

        for x_alt in feas_loc:
            if x_alt not in opt_xs:
                if eval_excess_cost(gamma_emp, x_alt) <= opt_cost:
                    fail("%s: alternative x not strictly suboptimal" % label)
                negative_controls += 1

        T_pos = k_unit * p_bg + sum(b * w for b, w in zip(thin_blocks, u_thin)) + sum(e * ue for e, ue in zip(E_blocks, u_E))
        v_vec = build_balanced_v(T_pos, q_blocks)
        if v_vec is None:
            fail("%s: could not balance v_vec for T=%d" % (label, T_pos))

        det_val, T_chk = build_multioutlier_orbit_matrix(
            p_bg, k_unit, thin_blocks, E_blocks, q_blocks, u_thin, u_E, v_vec
        )
        if det_val == 0 or T_chk != T_pos:
            fail("%s: determinant check failed" % label)
        full_rank_dets += 1
        total_checks += 1

    print(
        "ALL_CHECKS_PASSED: total_checks=%d, full_rank_dets=%d, phase_chambers=%d, negative_controls=%d"
        % (total_checks, full_rank_dets, phase_chambers_checked, negative_controls)
    )


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 0:
        run_verification(negative_mode=False)
    elif args == ["--negative"]:
        run_verification(negative_mode=True)
    else:
        sys.stderr.write("VERIFICATION_FAILED: Unrecognized CLI arguments: %s. Allowed: none or --negative\n" % (args,))
        sys.exit(2)
