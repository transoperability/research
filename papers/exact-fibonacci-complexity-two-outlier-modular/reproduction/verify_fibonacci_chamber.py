#!/usr/bin/env python3
r"""
Exact rational verifier for:
  "Exact Fibonacci Complexity of Two-Outlier Modular Knapsack Phase Diagrams
   on the Lorentz Cut-Cone Boundary"

Dependencies: Python standard library only (fractions, sys).
Zero floating-point operations, zero assert statements.
Dual-mode: identical output under `python3 -I -S -B` and `python3 -I -S -B -O`.
Negative control: `--negative` exits with code 2.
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


def fib_table(n_max):
    f = [0, 1]
    while len(f) <= n_max:
        f.append(f[-1] + f[-2])
    return f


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


def homogeneous_lower_hull(e1, e2, d, U):
    """
    Exact extreme points (u1, u2) in {1..U}^2 of conv(U_U(E, d)) + R_{>=0}^2
    where e1*u1 + e2*u2 == 0 (mod d), ordered by increasing u1.
    """
    pts = []
    # Exact scan using modular inverse when gcd(e1, d) == 1
    # General exact scan using modular step when gcd(e1,d)==1
    if gcd_int(e1, d) == 1:
        # Compute modular inverse of e1 mod d via extended Euclid
        t0, t1 = 0, 1
        r0, r1 = d, e1 % d
        while r1 != 0:
            q = r0 // r1
            r0, r1 = r1, r0 - q * r1
            t0, t1 = t1, t0 - q * t1
        inv_e1 = t0 % d
        for u2 in range(1, min(U, d) + 1):
            u1 = ((-e2 * u2) * inv_e1) % d
            if u1 == 0:
                u1 = d
            if u1 <= U:
                pts.append((u1, u2))
    else:
        for u1 in range(1, min(U, d) + 1):
            for u2 in range(1, min(U, d) + 1):
                if (e1 * u1 + e2 * u2) % d == 0:
                    pts.append((u1, u2))
                    break
    pts.sort()
    # Pareto-minimal filter: strictly increasing u1, strictly decreasing u2
    pmin = []
    best_u2 = U + 2
    for u1, u2 in pts:
        if u2 < best_u2:
            pmin.append((u1, u2))
            best_u2 = u2
    # Lower convex hull: strictly decreasing slopes (a.y - b.y)/(b.x - a.x)
    hull = []
    for p in pmin:
        while len(hull) >= 2:
            a, b = hull[-2], hull[-1]
            if (a[1] - b[1]) * (p[0] - b[0]) <= (b[1] - p[1]) * (b[0] - a[0]):
                hull.pop()
            else:
                break
        hull.append(p)
    return hull


def build_balanced_v2(T, q0, q1):
    G = gcd_int(q0, q1)
    if T % G != 0:
        return None
    T_red = T // G
    a0, a1 = q0 // G, q1 // G
    Q_red = a0 + a1
    base = T_red // Q_red
    rem = T_red - base * Q_red
    for rad in range(0, 300):
        for dv0 in ((0,) if rad == 0 else (rad, -rad)):
            rhs = rem - a0 * dv0
            if rhs % a1 == 0:
                dv1 = rhs // a1
                v0, v1 = base + dv0, base + dv1
                if v0 >= 1 and v1 >= 1 and q0 * v0 + q1 * v1 == T:
                    return [v0, v1]
    return None


def fill_unit_prefix(amount, k_unit, p_bg):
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


def build_two_outlier_orbit_matrix(p_bg, k_unit, thin_blocks, E_blocks, q_blocks, u_thin, u_E, v_vec):
    t = len(thin_blocks)
    m = len(E_blocks)
    s = len(q_blocks)
    r = k_unit + t + m
    p_blocks = [p_bg] * k_unit + list(thin_blocks) + list(E_blocks)
    u_vec = [1] * k_unit + list(u_thin) + list(u_E)
    T_pos = sum(pi * ui for pi, ui in zip(p_blocks, u_vec))
    T_neg = sum(qj * vj for qj, vj in zip(q_blocks, v_vec))
    if T_pos != T_neg:
        fail("Unbalanced weight pair")
    W = q_blocks[-1] * v_vec[-1]
    U_pref = k_unit * p_bg
    u_max = max(u_vec)
    lo_R = u_max + 2
    hi_R = U_pref - p_bg - 2
    if lo_R > hi_R:
        fail("Empty unit-prefix window")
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
        fail("Could not place R_u=%d in [%d, %d]" % (R_u, lo_R, hi_R))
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
    for j in range(t):
        wj = u_thin[j]
        pref = fill_unit_prefix(R_u - wj, k_unit, p_bg)
        if pref is None:
            fail("Failed thin row prefix fill")
        thin_vec = [0] * t
        thin_vec[j] = 1
        orbits.append((pref + thin_vec + list(aE0), b0))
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
    for j in range(s):
        bj = [0] * s
        bj[j] = 1
        rep = represent_weight_in_pos(v_vec[j], k_unit, p_bg, E_blocks, u_E)
        if rep is None:
            fail("Failed negative-side representation")
        pref, aE = rep
        orbits.append((pref + [0] * t + aE, bj))
    M = []
    for a_vec, b_vec in orbits:
        w_pos = sum(ai * ui for ai, ui in zip(a_vec, u_vec))
        w_neg = sum(bj * vj for bj, vj in zip(b_vec, v_vec))
        if w_pos != w_neg or w_pos == 0 or w_pos == T_pos:
            fail("Orbit not proper balanced")
        row = [ai * (pi - ai) for ai, pi in zip(a_vec, p_blocks)]
        row.extend([bj * (qj - bj) for bj, qj in zip(b_vec, q_blocks)])
        M.append(row)
    det_val = bareiss_det_int(M)
    if det_val == 0:
        fail("Singular orbit matrix")
    return det_val


def run_verification(negative_mode=False):
    F = fib_table(25)
    total_checks = 0
    full_rank_dets = 0
    fib_families = 0
    negative_controls = 0

    # =========================================================================
    # SECTION A: Exhaustive Verification of Exact Fibonacci Bound d >= F_{2K}
    #            and Coordinate Bounds across ALL 2 <= d <= 60 and coprime alpha
    # =========================================================================
    for d in range(2, 61):
        max_k_seen = 0
        for alpha in range(1, d):
            if gcd_int(alpha, d) != 1:
                continue
            hull = homogeneous_lower_hull(1, alpha, d, d)
            K = len(hull)
            if K > max_k_seen:
                max_k_seen = K
            if d < F[2 * K]:
                fail("Fibonacci bound violated at d=%d alpha=%d K=%d" % (d, alpha, K))
            for j in range(K):
                if hull[j][0] < F[2 * j + 1]:
                    fail("u1 coordinate bound violated at d=%d" % d)
                if hull[j][1] < F[2 * (K - 1 - j) + 1]:
                    fail("u2 coordinate bound violated at d=%d" % d)
            for j in range(K - 1):
                det_edge = hull[j + 1][0] * hull[j][1] - hull[j][0] * hull[j + 1][1]
                if det_edge < d or det_edge % d != 0:
                    fail("Edge determinant bound violated at d=%d" % d)
        # Check exact upper bound and record first d achieving each K
        exp_ub_k = 1
        while F[2 * (exp_ub_k + 1)] <= d:
            exp_ub_k += 1
        if max_k_seen > exp_ub_k:
            fail("Upper bound violated at d=%d: got %d > %d" % (d, max_k_seen, exp_ub_k))
        if d in (3, 8, 21, 55) and max_k_seen != exp_ub_k:
            fail("Fibonacci sharpness failed at d=%d: got %d expected %d" % (d, max_k_seen, exp_ub_k))
        if d in (9, 10) and max_k_seen != 2:
            fail("Non-monotonicity witness at d=%d failed: got %d" % (d, max_k_seen))
        if d in (32, 33, 54) and max_k_seen != 3:
            fail("Non-monotonicity witness at d=%d failed: got %d" % (d, max_k_seen))
        total_checks += 1

    # =========================================================================
    # SECTION B: Closed-Form Fibonacci Realization Family K = 1..8 (up to d=F_16=987)
    # =========================================================================
    for K in range(1, 9):
        d = F[2 * K]
        alpha = F[2 * K - 2] if K >= 2 else 1
        U_min = F[2 * K - 1]
        hull = homogeneous_lower_hull(1, alpha, d, U_min)
        exp_hull = [(F[2 * j + 1], F[2 * (K - j) - 1]) for j in range(K)]
        if hull != exp_hull:
            fail("Fibonacci closed-form hull mismatch at K=%d: got %s expected %s" % (K, hull, exp_hull))
        # Verify unimodularity, Klein-sail recurrence u^(j-1) + u^(j+1) = 3 u^(j),
        # and exact critical slopes rho_j = F_{2(K-j)-2} / F_{2j+2}
        for j in range(K - 1):
            det_edge = hull[j + 1][0] * hull[j][1] - hull[j][0] * hull[j + 1][1]
            if det_edge != d:
                fail("Fibonacci edge not unimodular at K=%d j=%d" % (K, j))
            slope = Fraction(hull[j][1] - hull[j + 1][1], hull[j + 1][0] - hull[j][0])
            exp_slope = Fraction(F[2 * (K - j) - 2], F[2 * j + 2])
            if slope != exp_slope:
                fail("Critical slope mismatch at K=%d j=%d" % (K, j))
        for j in range(1, K - 1):
            if hull[j - 1][0] + hull[j + 1][0] != 3 * hull[j][0]:
                fail("Klein-sail c_j=3 failed (u1) at K=%d j=%d" % (K, j))
            if hull[j - 1][1] + hull[j + 1][1] != 3 * hull[j][1]:
                fail("Klein-sail c_j=3 failed (u2) at K=%d j=%d" % (K, j))
        fib_families += 1
        total_checks += 1

        # Supporting functional L_j(z) = F_{2(K-j)-2} z_1 + F_{2j+2} z_2 = F_{2K}
        for j in range(K - 1):
            a_coeff = F[2 * (K - j) - 2]
            b_coeff = F[2 * j + 2]
            if a_coeff * hull[j][0] + b_coeff * hull[j][1] != d:
                fail("Supporting functional L_j(u^(j)) != F_{2K} at K=%d j=%d" % (K, j))
            if a_coeff * hull[j + 1][0] + b_coeff * hull[j + 1][1] != d:
                fail("Supporting functional L_j(u^(j+1)) != F_{2K} at K=%d j=%d" % (K, j))
        # Large-U sail completeness check up to U = 300 for K = 2..6
        if 2 <= K <= 6:
            hull_big = homogeneous_lower_hull(1, alpha, d, 300)
            if hull_big != exp_hull:
                fail("Large-U sail completeness failed at K=%d" % K)
            total_checks += 1
        # Cap-restricted negative control: U = F_{2K-1} - 1 drops to K - 2 chambers!
        if K >= 2:
            hull_capped = homogeneous_lower_hull(1, alpha, d, U_min - 1)
            if len(hull_capped) != K - 2:
                fail("Cap-restricted exact count failed at K=%d: got %d expected %d" % (K, len(hull_capped), K - 2))
            negative_controls += 1

    # Negative mode trigger check (--negative)
    if negative_mode:
        # At d = F_8 = 21, alpha = F_6 = 8, U = 12 < F_7 = 13: K=4 is impossible!
        hull_neg = homogeneous_lower_hull(1, 8, 21, 12)
        if len(hull_neg) < 4:
            sys.stderr.write("NEGATIVE_CONTROL_TRIGGERED: cap U=12 < F_7=13 reduces d=F_8=21 from K=4 to K=%d chambers\n" % len(hull_neg))
            sys.exit(2)
        fail("Negative control failed to trigger")

    # =========================================================================
    # SECTION C: Exact Full-Rank Bareiss Realizations Across ALL Chambers of
    #            d = F_6 = 8 (3 ch), d = F_8 = 21 (4 ch), d = F_10 = 55 (5 ch)
    # =========================================================================
    # For each K in {3, 4, 5}, d = F_{2K}, alpha = F_{2K-2}, q = (2d, 3d), G = d,
    # build an explicit finite realization inside EVERY single chamber j = 0..K-1!
    for K, k_unit in [(3, 14), (4, 14), (5, 16)]:
        d = F[2 * K]
        alpha = F[2 * K - 2]
        U_cap = F[2 * K - 1]
        q_blocks = [2 * d, 3 * d]
        p_bg = d
        thin_blocks = [d]
        u_thin = [1]
        hull = [(F[2 * j + 1], F[2 * (K - j) - 1]) for j in range(K)]
        for j in range(K):
            u1_star, u2_star = hull[j]
            # Choose interior ratio rho = E1/E2 strictly inside chamber j:
            # between rho_j (lower bound) and rho_{j-1} (upper bound)
            if j == 0:
                # rho > rho_0 = F_{2K-2}/F_2 = F_{2K-2}; pick ratio ~ 2 * F_{2K-2}
                r_num, r_den = 2 * F[2 * K - 2] + 1, 1
            elif j == K - 1:
                # rho < rho_{K-2} = F_2 / F_{2K-2} = 1 / F_{2K-2}
                r_num, r_den = 1, 2 * F[2 * K - 2] + 1
            else:
                # Geometric midpoint between rho_{j-1} and rho_j: u2_star / u1_star?
                # Check: rho_{j-1} = F_{2(K-j)} / F_{2j}, rho_j = F_{2(K-j)-2} / F_{2j+2}.
                # Use mediant: (F_{2(K-j)} + F_{2(K-j)-2}) / (F_{2j} + F_{2j+2})
                r_num = F[2 * (K - j)] + F[2 * (K - j) - 2]
                r_den = F[2 * j] + F[2 * j + 2]
            # Scale E1 = m1*d + 1, E2 = m2*d + alpha with E1/E2 close to r_num/r_den
            scale = 20
            m1 = max(1, (scale * r_num) // 10)
            m2 = max(1, (scale * r_den) // 10)
            E1 = m1 * d + 1
            E2 = m2 * d + alpha
            # Verify (u1_star, u2_star) is strictly unique minimizer of E1*u1 + E2*u2 on hull!
            best_val = E1 * u1_star + E2 * u2_star
            for j2, (u1_o, u2_o) in enumerate(hull):
                if j2 != j:
                    other_val = E1 * u1_o + E2 * u2_o
                    if other_val <= best_val:
                        fail("Chamber witness not strictly optimal at K=%d j=%d" % (K, j))
                    negative_controls += 1
            T_pos = k_unit * p_bg + d + E1 * u1_star + E2 * u2_star
            v_vec = build_balanced_v2(T_pos, q_blocks[0], q_blocks[1])
            if v_vec is None:
                fail("Balanced v failed at K=%d j=%d" % (K, j))
            det_val = build_two_outlier_orbit_matrix(
                p_bg, k_unit, thin_blocks, [E1, E2], q_blocks, u_thin, [u1_star, u2_star], v_vec
            )
            if det_val == 0:
                fail("Singular det at K=%d j=%d" % (K, j))
            full_rank_dets += 1
            total_checks += 1

    # =========================================================================
    # SECTION D: m = 4 CRT Cartesian-Product Lower Bound (d = 3 * 8 = 24 -> 2*3 = 6 chambers)
    # =========================================================================
    # E = (8, 8, 3, 9) mod 24: congruence 8(u1+u2) + 3(u3+3u4) == 0 mod 24
    # <=> u1+u2 == 0 (mod 3) AND u3+3u4 == 0 (mod 8)
    # Hull1 mod 3 = [(1,2), (2,1)] (2 vertices); Hull2 mod 8 = [(1,5), (2,2), (5,1)] (3 vertices)
    # Product = 6 strictly extreme points in {1..5}^4!
    h1 = homogeneous_lower_hull(1, 1, 3, 3)
    h2 = homogeneous_lower_hull(1, 3, 8, 5)
    prod_verts = [(a[0], a[1], b[0], b[1]) for a in h1 for b in h2]
    if len(prod_verts) != 6:
        fail("CRT product vertex count mismatch")
    # Verify each of the 6 product vertices is strictly unique for an explicit rational gamma
    g1_wits = [(Fraction(2, 10), Fraction(1, 10)), (Fraction(1, 10), Fraction(2, 10))]
    g2_wits = [
        (Fraction(4, 20), Fraction(1, 20)),
        (Fraction(2, 20), Fraction(2, 20)),
        (Fraction(1, 20), Fraction(4, 20)),
    ]
    for i1, gw1 in enumerate(g1_wits):
        for i2, gw2 in enumerate(g2_wits):
            g4 = gw1 + gw2
            exp_v = h1[i1] + h2[i2]
            exp_cost = sum(gi * ui for gi, ui in zip(g4, exp_v))
            for v in prod_verts:
                if v != exp_v:
                    c_other = sum(gi * ui for gi, ui in zip(g4, v))
                    if c_other <= exp_cost:
                        fail("CRT product vertex not strictly extreme")
                    negative_controls += 1
            total_checks += 1

    print(
        "ALL_CHECKS_PASSED: total_checks=%d, full_rank_dets=%d, fib_families=%d, negative_controls=%d"
        % (total_checks, full_rank_dets, fib_families, negative_controls)
    )


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 0:
        run_verification(negative_mode=False)
    elif args == ["--negative"]:
        run_verification(negative_mode=True)
    else:
        sys.stderr.write("UNKNOWN_ARGUMENT: %s\n" % " ".join(args))
        sys.exit(2)
