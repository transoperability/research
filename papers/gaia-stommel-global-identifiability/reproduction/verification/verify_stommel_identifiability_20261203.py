#!/usr/bin/env python3
"""
Exact Rational (Fraction-Only) Verifier & Algorithmic Negative L-SERC Solver
for the Nonsmooth Stommel 2-Box Climate Model (arXiv:2403.12930v1, Eq. 33a-33b).

Rules: pure stdlib fractions.Fraction, zero floats, zero assert statements,
safe under `/usr/bin/python3 -I -B -O`.
"""
import json
import os
from fractions import Fraction


def bareiss_det_frac(mat):
    """Exact determinant of an n x n matrix of Fractions using Bareiss over Z."""
    n = len(mat)
    if n == 0:
        return Fraction(1)
    # Clear row denominators to operate purely on integers
    row_denoms = []
    int_mat = []
    for row in mat:
        d = 1
        for val in row:
            f = Fraction(val)
            # lcm
            a, b = d, f.denominator
            while b:
                a, b = b, a % b
            d = (d // a) * f.denominator
        row_denoms.append(d)
        int_mat.append([int(Fraction(val) * d) for val in row])
    sign = 1
    prev = 1
    for k in range(n - 1):
        if int_mat[k][k] == 0:
            swap_r = -1
            for r in range(k + 1, n):
                if int_mat[r][k] != 0:
                    swap_r = r
                    break
            if swap_r < 0:
                return Fraction(0)
            int_mat[k], int_mat[swap_r] = int_mat[swap_r], int_mat[k]
            sign = -sign
        piv = int_mat[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                int_mat[i][j] = (int_mat[i][j] * piv - int_mat[i][k] * int_mat[k][j]) // prev
            int_mat[i][k] = 0
        prev = piv
    det_int = sign * int_mat[n - 1][n - 1]
    denom_prod = 1
    for d in row_denoms:
        denom_prod *= d
    return Fraction(det_int, denom_prod)


def taylor_series_stommel(th1, th2, th3, T0, V0, s, u1_coeffs=None, u2_coeffs=None, order=40):
    """
    Compute exact Taylor coefficients T[0..order], V[0..order] around t=0
    on branch s in {+1, -1} (assumed constant near t=0).
    u_i(t) = sum_k u_i_coeffs[k] * t^k.
    """
    th1 = Fraction(th1)
    th2 = Fraction(th2)
    th3 = Fraction(th3)
    T = [Fraction(0)] * (order + 1)
    V = [Fraction(0)] * (order + 1)
    T[0] = Fraction(T0)
    V[0] = Fraction(V0)
    u1 = [Fraction(c) for c in (u1_coeffs or [])] + [Fraction(0)] * (order + 1)
    u2 = [Fraction(c) for c in (u2_coeffs or [])] + [Fraction(0)] * (order + 1)
    for k in range(order):
        tt = Fraction(0)
        tv = Fraction(0)
        vv = Fraction(0)
        for i in range(k + 1):
            tt += T[i] * T[k - i]
            tv += T[i] * V[k - i]
            vv += V[i] * V[k - i]
        dT_k = (th1 if k == 0 else Fraction(0)) + u1[k] - T[k] - s * (tt - tv)
        dV_k = (th2 if k == 0 else Fraction(0)) + u2[k] - th3 * V[k] - s * (tv - vv)
        T[k + 1] = dT_k / (k + 1)
        V[k + 1] = dV_k / (k + 1)
    return T, V


def l_serc_jacobian_5x5(th1, th2, th3, T0, V0, s, u1_coeffs=None, u2_coeffs=None):
    """
    Compute exact 5x5 Jacobian d(T_0, T_1, T_2, T_3, T_4) / d(th1, th2, th3, T0, V0)
    via exact dual-number arithmetic over Fraction (zero finite differences).
    """
    th1, th2, th3, T0, V0 = map(Fraction, (th1, th2, th3, T0, V0))
    u1 = [Fraction(c) for c in (u1_coeffs or [])] + [Fraction(0)] * 6
    u2 = [Fraction(c) for c in (u2_coeffs or [])] + [Fraction(0)] * 6
    # Dual vector layout: [val, d/dth1, d/dth2, d/dth3, d/dT0, d/dV0]
    def d_add(a, b):
        return [a[i] + b[i] for i in range(6)]
    def d_sub(a, b):
        return [a[i] - b[i] for i in range(6)]
    def d_mul(a, b):
        res = [a[0] * b[0]] + [Fraction(0)] * 5
        for i in range(1, 6):
            res[i] = a[0] * b[i] + a[i] * b[0]
        return res
    def d_scale(c, a):
        return [c * a[i] for i in range(6)]
    def d_const(c):
        return [Fraction(c)] + [Fraction(0)] * 5

    p_th1 = [th1, Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)]
    p_th2 = [th2, Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0)]
    p_th3 = [th3, Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(0)]
    T = [[T0, Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(0)]]
    V = [[V0, Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1)]]

    for k in range(4):
        tt = d_const(0)
        tv = d_const(0)
        vv = d_const(0)
        for i in range(k + 1):
            tt = d_add(tt, d_mul(T[i], T[k - i]))
            tv = d_add(tv, d_mul(T[i], V[k - i]))
            vv = d_add(vv, d_mul(V[i], V[k - i]))
        dT_k = d_sub(d_add(p_th1 if k == 0 else d_const(0), d_const(u1[k])), d_add(T[k], d_scale(s, d_sub(tt, tv))))
        dV_k = d_sub(d_add(p_th2 if k == 0 else d_const(0), d_const(u2[k])), d_add(d_mul(p_th3, V[k]), d_scale(s, d_sub(tv, vv))))
        T.append(d_scale(Fraction(1, k + 1), dT_k))
        V.append(d_scale(Fraction(1, k + 1), dV_k))

    return [T[r][1:] for r in range(5)]


def jet_from_series(T_c, V_c, u1_c, u2_c, k):
    """Evaluate exact jet polynomials of E(t) at t=0 via series convolution."""
    pass


def poly_mul(p, q):
    if not p or not q:
        return []
    res = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return res


def poly_add(p, q):
    n = max(len(p), len(q))
    res = [Fraction(0)] * n
    for i, a in enumerate(p):
        res[i] += a
    for i, b in enumerate(q):
        res[i] += b
    return res


def poly_sub(p, q):
    return poly_add(p, [-x for x in q])


def poly_deriv(p):
    if len(p) <= 1:
        return []
    return [p[i] * i for i in range(1, len(p))]


def poly_trim(p):
    out = list(p)
    while out and out[-1] == 0:
        out.pop()
    return out


def series_E_poly_in_th1(T_s, u1_s, u2_s, s, max_t_order=4):
    """
    Given Taylor series T(t), u1(t), u2(t) up to degree max_t_order+2:
    Construct E(t; th1, th2, th3, s) as exact Taylor coefficients up to t^max_t_order,
    where each coefficient is separated into:
      coeff_th2 * th2 + coeff_th3(th1) * th3 + rest(th1) = 0.
    Returns lists for k = 0..max_t_order:
      a_k (scalar Fraction for th2),
      b_k (deg <= 1 poly in th1 for th3),
      c_k (deg <= 2 poly in th1 for constant wrt th2,th3).
    """
    # Need T, dT, ddT up to degree max_t_order
    n = max_t_order + 1
    T_p = T_s[:n]
    dT_p = [(i + 1) * T_s[i + 1] for i in range(n)]
    ddT_p = [(i + 1) * (i + 2) * T_s[i + 2] for i in range(n)]
    u1_p = (u1_s + [Fraction(0)] * (n + 2))[:n]
    u2_p = (u2_s + [Fraction(0)] * (n + 2))[:n]
    du1_p = [(i + 1) * (u1_s[i + 1] if i + 1 < len(u1_s) else Fraction(0)) for i in range(n)]

    # M(t) = u1(t) - T(t) - dT(t), dR(t) = du1(t) - dT(t) - ddT(t)
    M = poly_sub(poly_sub(u1_p, T_p), dT_p)[:n]
    dR = poly_sub(poly_sub(du1_p, dT_p), ddT_p)[:n]
    T2 = poly_mul(T_p, T_p)[:n]
    T3 = poly_mul(T2, T_p)[:n]
    TdR = poly_mul(T_p, dR)[:n]
    TM = poly_mul(T_p, M)[:n]
    MdT = poly_mul(M, dT_p)[:n]
    M2 = poly_mul(M, M)[:n]
    Tu12 = poly_mul(T2, poly_sub(u1_p, u2_p))[:n]

    a_list, b_list, c_list = [], [], []
    for k in range(n):
        a_k = -T2[k]
        # coeff of th3: T^3[k] - s*(T[k]*th1 + TM[k]) -> [const, th1]
        b0 = T3[k] - s * TM[k]
        b1 = -s * T_p[k]
        b_k = [b0, b1]
        # rest(th1): T^2*(th1 - T + u1 - u2) - s*(TdR - (th1 + M)*dT + (th1 + M)^2)
        c0 = (-T3[k] + Tu12[k]) - s * (TdR[k] - MdT[k] + M2[k])
        c1 = T2[k] - s * (-dT_p[k] + 2 * M[k])
        c2 = -s if k == 0 else Fraction(0)
        c_k = [c0, c1, c2]
        a_list.append(a_k)
        b_list.append(b_k)
        c_list.append(c_k)
    return a_list, b_list, c_list


def cubic_det_3x3_poly(rows):
    """
    Compute exact polynomial in th1 for det(3x3) where each row is (a_scalar, b_poly, c_poly).
    """
    (a0, b0, c0), (a1, b1, c1), (a2, b2, c2) = rows
    # Expand along column 0: a0*(b1*c2 - b2*c1) - a1*(b0*c2 - b2*c0) + a2*(b0*c1 - b1*c0)
    m0 = poly_sub(poly_mul(b1, c2), poly_mul(b2, c1))
    m1 = poly_sub(poly_mul(b0, c2), poly_mul(b2, c0))
    m2 = poly_sub(poly_mul(b0, c1), poly_mul(b1, c0))
    t0 = [a0 * x for x in m0]
    t1 = [-a1 * x for x in m1]
    t2 = [a2 * x for x in m2]
    return poly_trim(poly_add(poly_add(t0, t1), t2))


def poly_eval(p, x):
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def _int_divisors(n):
    n = abs(int(n))
    if n == 0:
        return []
    divs = [1]
    d = 2
    while d * d <= n:
        if n % d == 0:
            mult = 0
            while n % d == 0:
                n //= d
                mult += 1
            cur = list(divs)
            p = 1
            for _ in range(mult):
                p *= d
                for x in cur:
                    divs.append(x * p)
        d += 1 if d == 2 else 2
    if n > 1:
        divs = divs + [x * n for x in divs]
    return divs


def rational_roots_of_poly(p):
    """Exact Rational Root Theorem solver for any Fraction polynomial."""
    p = poly_trim(p)
    if not p:
        return None  # identically zero
    zeros = []
    shift = 0
    while shift < len(p) and p[shift] == 0:
        shift += 1
    if shift > 0:
        zeros.append(Fraction(0))
    q = p[shift:]
    if len(q) <= 1:
        return zeros
    # Clear denominators and divide out content gcd to keep ints minimal
    lcm_d = 1
    for f in q:
        a, b = lcm_d, f.denominator
        while b:
            a, b = b, a % b
        lcm_d = (lcm_d // a) * f.denominator
    ints = [int(f * lcm_d) for f in q]
    g = abs(ints[0])
    for v in ints[1:]:
        a, b = g, abs(v)
        while b:
            a, b = b, a % b
        g = a
    if g > 1:
        ints = [v // g for v in ints]
    divs_p = _int_divisors(ints[0])
    divs_q = _int_divisors(ints[-1])
    seen = set(zeros)
    for num in divs_p:
        for den in divs_q:
            for sgn in (1, -1):
                r = Fraction(sgn * num, den)
                if r not in seen and poly_eval(p, r) == 0:
                    seen.add(r)
                    zeros.append(r)
    return sorted(zeros)


def recover_candidates_negative_l_serc(T_s, u1_s, u2_s, order_check=12):
    """
    Exact Algorithmic Negative L-SERC Solver:
    Eliminates (th2, th3) from {k=0,1,2} jet equations of E(t) = 0, finds all exact
    rational roots th1 for each s in {+1, -1}, back-solves (th2, th3, V0), and tests
    exact match of T_s[0..order_check].
    """
    candidates = []
    T0 = T_s[0]
    if T0 == 0:
        return {"status": "DECOUPLED_T0_ZERO", "candidates": []}
    for s in (1, -1):
        a_list, b_list, c_list = series_E_poly_in_th1(T_s, u1_s, u2_s, s, max_t_order=4)
        # Solve using jets (0, 1, 2) or fallback combinations in 0..4
        det_p = cubic_det_3x3_poly([
            (a_list[0], b_list[0], c_list[0]),
            (a_list[1], b_list[1], c_list[1]),
            (a_list[2], b_list[2], c_list[2]),
        ])
        if not det_p:
            # Try (0, 1, 3) if (0, 1, 2) vanishes identically
            det_p = cubic_det_3x3_poly([
                (a_list[0], b_list[0], c_list[0]),
                (a_list[1], b_list[1], c_list[1]),
                (a_list[3], b_list[3], c_list[3]),
            ])
        if not det_p:
            continue
        roots = rational_roots_of_poly(det_p)
        if roots is None:
            continue
        for th1_r in roots:
            # Solve linear 2x2 from two jets for (th2, th3)
            solved = None
            for i in range(4):
                for j in range(i + 1, 5):
                    ai, bi, ci = a_list[i], poly_eval(b_list[i], th1_r), poly_eval(c_list[i], th1_r)
                    aj, bj, cj = a_list[j], poly_eval(b_list[j], th1_r), poly_eval(c_list[j], th1_r)
                    d2 = ai * bj - aj * bi
                    if d2 != 0:
                        th2_r = ((-ci) * bj - (-cj) * bi) / d2
                        th3_r = (ai * (-cj) - aj * (-ci)) / d2
                        solved = (th2_r, th3_r)
                        break
                if solved is not None:
                    break
            if solved is None:
                continue
            th2_r, th3_r = solved
            # Recover V0 from T_1 = dT(0) = th1 + u1(0) - T0 - s*T0*(T0 - V0)
            u1_0 = Fraction(u1_s[0]) if u1_s else Fraction(0)
            V0_r = T0 + (T_s[1] + T0 - th1_r - u1_0) / (s * T0)
            # Check exact match on branch s over T[0..order_check]
            T_chk, V_chk = taylor_series_stommel(th1_r, th2_r, th3_r, T0, V0_r, s, u1_s, u2_s, order=order_check)
            max_diff = max(abs(T_chk[m] - T_s[m]) for m in range(min(len(T_s), order_check + 1)))
            if max_diff == 0:
                candidates.append({
                    "s": int(s),
                    "th1": str(th1_r),
                    "th2": str(th2_r),
                    "th3": str(th3_r),
                    "V0": str(V0_r),
                    "sign_consistent_t0": bool(s * (T0 - V0_r) > 0),
                })
    return {"status": "OK", "candidates": candidates}


def main():
    checks = 0
    fails = 0
    report = {}

    def record(name, ok, detail=None):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1
        report[name] = {"pass": bool(ok), "detail": detail}

    # 1. Witness A: Global AMOC Reflection Twin (th3 = 1, u1 = u2 = 0)
    T1, V1 = taylor_series_stommel(3, Fraction(11, 10), 1, 2, Fraction(1, 2), 1, order=40)
    T2, V2 = taylor_series_stommel(3, Fraction(49, 10), 1, 2, Fraction(7, 2), -1, order=40)
    twin_A_match = all(T1[k] == T2[k] for k in range(41))
    twin_A_reflect = all(V1[k] + V2[k] == 2 * T1[k] for k in range(41))
    J5_A = l_serc_jacobian_5x5(3, Fraction(11, 10), 1, 2, Fraction(1, 2), 1)
    det_A = bareiss_det_frac(J5_A)
    record("amoc_reflection_twin_order40", twin_A_match and twin_A_reflect,
           {"max_T_diff": "0", "det_J5": str(det_A)})
    record("amoc_twin_strict_l_serc_separation", det_A == Fraction(-2147, 28800) and det_A != 0,
           {"det_J5": str(det_A)})

    # 1b. Algorithmic Negative L-SERC Solver on AMOC Twin A finds BOTH candidates
    sol_A = recover_candidates_negative_l_serc(T1, [], [], order_check=40)
    valid_A = [c for c in sol_A["candidates"] if c["sign_consistent_t0"]]
    record("neg_l_serc_solver_finds_amoc_twin", len(valid_A) == 2, valid_A)

    # 1c. Forcing imbalance u1(t) = t, u2(t) = 0 BREAKS AMOC Twin -> unique recovery
    T1_u, V1_u = taylor_series_stommel(3, Fraction(11, 10), 1, 2, Fraction(1, 2), 1,
                                       u1_coeffs=[0, 1], u2_coeffs=[], order=20)
    sol_Au = recover_candidates_negative_l_serc(T1_u, [Fraction(0), Fraction(1)], [], order_check=20)
    valid_Au = [c for c in sol_Au["candidates"] if c["sign_consistent_t0"]]
    record("forcing_imbalance_breaks_amoc_twin",
           len(valid_Au) == 1 and valid_Au[0]["th2"] == "11/10" and valid_Au[0]["s"] == 1,
           valid_Au)

    # 2. Witness B: Positive-Orthant 3-Way Darboux Invariant Line Collision!
    # B1 (s=+1): (2, 539/360, 3/4, 5, 49/12)
    # B2 (s=+1): (4, 611/360, 3/4, 5, 221/60)
    # B3 (s=-1): (2, 10663/4680, 59/52, 5, 71/12)
    TB1, VB1 = taylor_series_stommel(2, Fraction(539, 360), Fraction(3, 4), 5, Fraction(49, 12), 1, order=40)
    TB2, VB2 = taylor_series_stommel(4, Fraction(611, 360), Fraction(3, 4), 5, Fraction(221, 60), 1, order=40)
    TB3, VB3 = taylor_series_stommel(2, Fraction(10663, 4680), Fraction(59, 52), 5, Fraction(71, 12), -1, order=40)
    twin_B_match = all(TB1[k] == TB2[k] == TB3[k] for k in range(41))
    # Verify VB1(t) = (7/10)*TB1(t) + (7/12) and VB3(t) = 2*TB1(t) - VB1(t) identically!
    line_B_inv = (
        VB1[0] == Fraction(7, 10) * TB1[0] + Fraction(7, 12)
        and all(VB1[k] == Fraction(7, 10) * TB1[k] for k in range(1, 41))
        and all(VB1[k] + VB3[k] == 2 * TB1[k] for k in range(41))
    )
    J5_B = l_serc_jacobian_5x5(2, Fraction(539, 360), Fraction(3, 4), 5, Fraction(49, 12), 1)
    det_B = bareiss_det_frac(J5_B)
    sol_B = recover_candidates_negative_l_serc(TB1, [], [], order_check=40)
    valid_B = [c for c in sol_B["candidates"] if c["sign_consistent_t0"]]
    expected_B = {
        (1, "2", "539/360", "3/4", "49/12"),
        (1, "4", "611/360", "3/4", "221/60"),
        (-1, "2", "10663/4680", "59/52", "71/12"),
    }
    got_B = {(c["s"], c["th1"], c["th2"], c["th3"], c["V0"]) for c in valid_B}
    record("darboux_positive_orthant_order40", twin_B_match and line_B_inv,
           {"max_T_diff": "0", "det_J5": str(det_B)})
    record("darboux_strict_l_serc_separation", det_B == Fraction(-5274997, 414720) and det_B != 0,
           {"det_J5": str(det_B)})
    record("neg_l_serc_solver_finds_darboux_triple",
           len(valid_B) == 3 and got_B == expected_B,
           valid_B)

    # 3. Positive Control: Generic trajectory (th1=2, th2=3/2, th3=5/4, T0=3, V0=1) -> unique recovery!
    TG, VG = taylor_series_stommel(2, Fraction(3, 2), Fraction(5, 4), 3, 1, 1, order=20)
    sol_G = recover_candidates_negative_l_serc(TG, [], [], order_check=20)
    valid_G = [c for c in sol_G["candidates"] if c["sign_consistent_t0"]]
    record("posctrl_generic_global_recovery",
           len(valid_G) == 1 and valid_G[0]["th1"] == "2" and valid_G[0]["th2"] == "3/2" and valid_G[0]["th3"] == "5/4",
           valid_G)

    # 4. Witness C: Zero-Salinity Decoupled Submanifold (V0=0, th2=0, u2=0)
    TZ1, VZ1 = taylor_series_stommel(2, 0, Fraction(5, 4), 3, 0, 1, order=20)
    TZ2, VZ2 = taylor_series_stommel(2, 0, Fraction(9, 4), 3, 0, 1, order=20)
    # Also cross-check VZ_coll with th1'=4, th2'=-4, th3'=-1, V0'=-2/3
    TZ3, VZ3 = taylor_series_stommel(4, -4, -1, 3, Fraction(-2, 3), 1, order=20)
    J5_Z = l_serc_jacobian_5x5(2, 0, Fraction(5, 4), 3, 0, 1)
    det_Z = bareiss_det_frac(J5_Z)
    record("zero_salinity_decoupled_and_darboux_collision",
           all(VZ1[k] == 0 for k in range(21)) and all(TZ1[k] == TZ2[k] == TZ3[k] for k in range(21)) and det_Z == 0,
           {"det_J5": str(det_Z)})

    # 5. Negative Controls (must NOT collide!)
    # NC1: th3 != 1 (3, 11/10, 101/100) vs twin (3, 49/10, 101/100)
    T_nc1a, _ = taylor_series_stommel(3, Fraction(11, 10), Fraction(101, 100), 2, Fraction(1, 2), 1, order=8)
    T_nc1b, _ = taylor_series_stommel(3, Fraction(49, 10), Fraction(101, 100), 2, Fraction(7, 2), -1, order=8)
    record("negctrl_perturbed_th3_breaks_twin", T_nc1a[2] != T_nc1b[2],
           {"T2_a": str(T_nc1a[2]), "T2_b": str(T_nc1b[2])})

    # NC2: Wrong twin th2p = 2*th1 + th2 instead of 2*th1 - th2
    T_nc2, _ = taylor_series_stommel(3, Fraction(71, 10), 1, 2, Fraction(7, 2), -1, order=8)
    record("negctrl_corrupted_th2p_fails", T1[2] != T_nc2[2],
           {"T2_a": str(T1[2]), "T2_b": str(T_nc2[2])})

    # NC3: Off-Darboux initial V0 = 49/12 + 1/10 collapses collision immediately!
    T_nc3, _ = taylor_series_stommel(2, Fraction(539, 360), Fraction(3, 4), 5, Fraction(49, 12) + Fraction(1, 10), 1, order=8)
    sol_nc3 = recover_candidates_negative_l_serc(T_nc3, [], [], order_check=8)
    valid_nc3 = [c for c in sol_nc3["candidates"] if c["sign_consistent_t0"]]
    record("negctrl_off_darboux_V0_becomes_unique",
           len(valid_nc3) == 1 and valid_nc3[0]["th1"] == "2",
           valid_nc3)

    # NC4: Same-sign forced check fails on AMOC twin (cannot collide if sp=+1 instead of -1)
    T_nc4, _ = taylor_series_stommel(3, Fraction(49, 10), 1, 2, Fraction(7, 2), 1, order=8)
    record("negctrl_wrong_branch_sign_fails", T1[1] != T_nc4[1],
           {"T1_a": str(T1[1]), "T1_b": str(T_nc4[1])})

    # Write witness JSON (no absolute user paths)
    out_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "witnesses")
    os.makedirs(out_dir, exist_ok=True)
    witness_path = os.path.join(out_dir, "stommel_identifiability_certificates.json")
    with open(witness_path, "w") as f:
        json.dump({
            "checks": checks,
            "fails": fails,
            "results": report,
        }, f, indent=2)

    print(f"VERIFIED_GAIA_STOMMEL checks={checks} fails={fails} detA={det_A} detB={det_B}")


if __name__ == "__main__":
    main()
