#!/usr/bin/env python3
"""Exact rational verifier for multimode relaxation in finite reversible Markov chains.

Verifies:
1. All-degree jump-energy polynomial identity (m = 2..6) and strict positivity of
   all Vandermonde coefficients C_{m,r} > 0 (m = 2..20, 190 pairs).
2. Continuum beta-law vanishing (6 parameters) and exact three-mode discrete Hahn
   birth-death chains (10 chains): detailed balance, eigenmodes 1..3, m=3 jump-energy
   identity, exact factored three-mode variance defect identity, universal cut-force
   lower bounds W_4 >= 4*A^2/n^2 and W_6 >= 16*A^3/n^4, and strict non-attainment.
3. Minimal (d+1)-state conductance formula: d=3 (N=4) uniform and weighted Haar-wavelet
   independent all-rate realizations up to rate ratio 10^6; d=4 (N=5) Helmert simplex
   sharp spectral ceiling rho_max = 5/3; disjoint-support dichotomy d <= 3 (d = 2..10);
   and d=4 (N=5) rooted binary-tree hierarchical Haar basis realizing ordered all-rate
   admissibility while failing independent acceleration.

Pure Python 3 standard library (fractions.Fraction, int); zero floats, zero assertions.
Supports --negative (fail-closed check, exits with code 2).
"""

from fractions import Fraction
import sys


def exact_div(num, den):
    q, r = divmod(num, den)
    if r != 0:
        raise ValueError("non-exact integer division")
    return q


def f_div(a, b):
    if b == 0:
        raise ZeroDivisionError("zero Fraction denominator")
    return a * Fraction(b.denominator, b.numerator)


def comb_int(n, k):
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    if k > n - k:
        k = n - k
    res = 1
    for i in range(1, k + 1):
        res = exact_div(res * (n - k + i), i)
    return res


def poly_mul(p, q):
    out = {}
    for (da1, db1), c1 in p.items():
        for (da2, db2), c2 in q.items():
            key = (da1 + da2, db1 + db2)
            out[key] = out.get(key, Fraction(0)) + c1 * c2
    return {k: v for k, v in out.items() if v != 0}


def poly_add(p, q, scale_q=Fraction(1)):
    out = dict(p)
    for k, v in q.items():
        out[k] = out.get(k, Fraction(0)) + scale_q * v
    return {k: v for k, v in out.items() if v != 0}


def poly_pow(p, exp):
    res = {(0, 0): Fraction(1)}
    base = dict(p)
    e = exp
    while e > 0:
        e, bit = divmod(e, 2)
        if bit == 1:
            res = poly_mul(res, base)
        if e > 0:
            base = poly_mul(base, base)
    return res


def vandermonde_cmr(m, r):
    term1 = m * m * comb_int(2 * m - 1, 2 * r + 1)
    sign = 1 if (r + 1) % 2 == 0 else -1
    inner = comb_int(2 * m, 2 * r + 2) - sign * comb_int(m, r + 1)
    half_inner = exact_div(inner, 2)
    return term1 - (2 * m - 1) * half_inner


def verify_theorem_1():
    p_a = {(1, 0): Fraction(1)}
    p_b = {(0, 1): Fraction(1)}
    p_s = poly_add(p_b, p_a, Fraction(1))
    p_d = poly_add(p_b, p_a, Fraction(-1))

    for m in range(2, 7):
        bm_am = poly_add(poly_pow(p_b, m), poly_pow(p_a, m), Fraction(-1))
        b2m1_a2m1 = poly_add(
            poly_pow(p_b, 2 * m - 1), poly_pow(p_a, 2 * m - 1), Fraction(-1)
        )
        lhs = poly_add(
            poly_mul({(0, 0): Fraction(m * m)}, poly_mul(p_d, b2m1_a2m1)),
            poly_mul(bm_am, bm_am),
            Fraction(-(2 * m - 1)),
        )
        scale_den = 1 << (2 * m - 2)
        q_poly = {}
        for r in range(1, m):
            cmr = vandermonde_cmr(m, r)
            if cmr <= 0:
                return False, f"NONPOS_CMR_m={m}_r={r}"
            coeff = Fraction(cmr, scale_den)
            term = poly_mul(
                {(0, 0): coeff},
                poly_mul(poly_pow(p_s, 2 * m - 2 - 2 * r), poly_pow(p_d, 2 * r - 2)),
            )
            q_poly = poly_add(q_poly, term)
        rhs = poly_mul(poly_pow(p_d, 4), q_poly)
        if lhs != rhs:
            return False, f"POLY_MISMATCH_m={m}"

    pair_count = 0
    for m in range(2, 21):
        for r in range(1, m):
            cmr = vandermonde_cmr(m, r)
            if cmr <= 0:
                return False, f"CMR_NONPOS_m={m}_r={r}"
            pair_count += 1
        lead = vandermonde_cmr(m, m - 1)
        expected_lead = m * m if m % 2 == 0 else (m - 1) * (m - 1)
        if lead != expected_lead:
            return False, f"LEAD_MISMATCH_m={m}"

    return True, f"poly_m2_to_6=exact,cmr_pos={pair_count}/190"


def verify_theorem_2():
    a0_list = [
        Fraction(1, 3),
        Fraction(1, 2),
        Fraction(2, 3),
        Fraction(1, 1),
        Fraction(3, 2),
        Fraction(2, 1),
    ]
    for a0 in a0_list:
        rho = Fraction(2) + f_div(Fraction(1), a0)
        sigma = Fraction(3) + f_div(Fraction(3), a0)
        if sigma != Fraction(3) * rho - Fraction(3):
            return False, "SIGMA_RELATION_FAIL"
        c2 = f_div(Fraction(1), Fraction(2) * a0 + Fraction(1))
        c3 = f_div(Fraction(3), Fraction(2) * a0 + Fraction(3))
        eu2 = c2
        eu4 = c2 * c3
        eu6 = eu4 * f_div(Fraction(5), Fraction(2) * a0 + Fraction(5))
        var3 = eu6 - Fraction(2) * c3 * eu4 + c3 * c3 * eu2
        c_cont = f_div(Fraction(4) * c2 * c3 * c3, Fraction(5) * sigma - Fraction(9))
        if var3 != c_cont:
            return False, f"CONT_VAR3_MISMATCH_a0={a0}"
        e_u3_u3 = sigma * var3 + c3 * c3 * eu2
        if Fraction(9) * eu6 - Fraction(5) * e_u3_u3 != Fraction(0):
            return False, f"CONT_ZERO_FAIL_a0={a0}"

    hahn_checked = 0
    for a0 in [Fraction(1, 2), Fraction(1, 1)]:
        rho = Fraction(2) + f_div(Fraction(1), a0)
        sigma = Fraction(3) + f_div(Fraction(3), a0)
        c2 = f_div(Fraction(1), Fraction(2) * a0 + Fraction(1))
        c3_cont = f_div(Fraction(3), Fraction(2) * a0 + Fraction(3))
        c_cont = f_div(Fraction(4) * c2 * c3_cont * c3_cont, Fraction(5) * sigma - Fraction(9))
        for n in [3, 4, 5, 6, 8]:
            d_scale = Fraction(n) * (Fraction(n) + Fraction(2) * a0)
            xs = [Fraction(2 * i - n) for i in range(n + 1)]
            qp = [
                f_div(Fraction(n - i) * (Fraction(i) + a0), Fraction(2) * a0)
                for i in range(n + 1)
            ]
            qm = [
                f_div(Fraction(i) * (Fraction(n - i) + a0), Fraction(2) * a0)
                for i in range(n + 1)
            ]
            p = [Fraction(1)]
            for i in range(n):
                p.append(f_div(p[-1] * qp[i], qm[i + 1]))
            z_norm = sum(p, Fraction(0))
            p = [f_div(pi, z_norm) for pi in p]
            j_edge = [p[i] * qp[i] for i in range(n)]

            for i in range(n):
                if p[i] * qp[i] != p[i + 1] * qm[i + 1] or j_edge[i] <= 0:
                    return False, f"HAHN_BALANCE_FAIL_n={n}"

            c3_n = None
            for i in range(n + 1):
                qx = Fraction(0)
                qx2 = Fraction(0)
                qx3 = Fraction(0)
                if i < n:
                    qx = qx + qp[i] * (xs[i + 1] - xs[i])
                    qx2 = qx2 + qp[i] * (xs[i + 1] ** 2 - xs[i] ** 2)
                    qx3 = qx3 + qp[i] * (xs[i + 1] ** 3 - xs[i] ** 3)
                if i > 0:
                    qx = qx + qm[i] * (xs[i - 1] - xs[i])
                    qx2 = qx2 + qm[i] * (xs[i - 1] ** 2 - xs[i] ** 2)
                    qx3 = qx3 + qm[i] * (xs[i - 1] ** 3 - xs[i] ** 3)
                if qx != -xs[i]:
                    return False, "HAHN_MODE1_FAIL"
                if qx2 != -rho * (xs[i] ** 2 - c2 * d_scale):
                    return False, "HAHN_MODE2_FAIL"
                if xs[i] != 0:
                    cand = f_div(qx3 + sigma * (xs[i] ** 3), (sigma - Fraction(1)) * d_scale * xs[i])
                    if c3_n is None:
                        c3_n = cand
                    elif cand != c3_n:
                        return False, "HAHN_MODE3_FAIL"
                elif qx3 != 0:
                    return False, "HAHN_MODE3_ZERO_FAIL"

            eu2 = f_div(sum((p[i] * xs[i] ** 2 for i in range(n + 1)), Fraction(0)), d_scale)
            eu4 = f_div(sum((p[i] * xs[i] ** 4 for i in range(n + 1)), Fraction(0)), d_scale ** 2)
            eu6 = f_div(sum((p[i] * xs[i] ** 6 for i in range(n + 1)), Fraction(0)), d_scale ** 3)
            e_u3 = f_div(
                sum((j_edge[i] * (xs[i + 1] ** 3 - xs[i] ** 3) ** 2 for i in range(n)), Fraction(0)),
                d_scale ** 3,
            )
            w4 = f_div(
                sum((j_edge[i] * (xs[i + 1] - xs[i]) ** 4 for i in range(n)), Fraction(0)),
                d_scale ** 2,
            )
            w6 = f_div(
                sum((j_edge[i] * (xs[i + 1] - xs[i]) ** 6 for i in range(n)), Fraction(0)),
                d_scale ** 3,
            )
            w42 = f_div(
                sum(
                    (
                        j_edge[i] * ((xs[i + 1] - xs[i]) ** 4) * ((xs[i + 1] + xs[i]) ** 2)
                        for i in range(n)
                    ),
                    Fraction(0),
                ),
                d_scale ** 3,
            )

            if eu2 != c2 or eu4 != c3_n * eu2:
                return False, f"HAHN_MOMENT_FAIL_n={n}"
            if eu4 != c2 * c3_cont - f_div(w4, Fraction(3) * rho - Fraction(4)):
                return False, f"HAHN_QUARTIC_FAIL_n={n}"
            if Fraction(9) * eu6 - Fraction(5) * e_u3 != Fraction(1, 4) * w6 + Fraction(15, 4) * w42:
                return False, f"HAHN_DEG6_FAIL_n={n}"

            var3_n = eu6 - Fraction(2) * c3_n * eu4 + c3_n * c3_n * eu2
            # Exact factored three-mode defect identity:
            # (5*sigma - 9) * (C_cont - var3_n) = 4*(c3_cont + c3_n)/(3*rho - 4)*W4 + W6/4 + 15*W42/4
            lhs_def = (Fraction(5) * sigma - Fraction(9)) * (c_cont - var3_n)
            rhs_def = (
                f_div(Fraction(4) * (c3_cont + c3_n), Fraction(3) * rho - Fraction(4)) * w4
                + Fraction(1, 4) * w6
                + Fraction(15, 4) * w42
            )
            if lhs_def != rhs_def:
                return False, f"HAHN_DEFECT_IDENTITY_FAIL_n={n}"

            # Universal cut-force lower bounds and explicit N^(-2) defect bound
            if w4 < f_div(Fraction(4) * eu2 * eu2, Fraction(n * n)):
                return False, f"W4_BOUND_FAIL_n={n}"
            if w6 < f_div(Fraction(16) * (eu2 ** 3), Fraction(n ** 4)):
                return False, f"W6_BOUND_FAIL_n={n}"
            defect_lb = (
                f_div(
                    Fraction(16) * c3_cont * c2 * c2,
                    (Fraction(5) * sigma - Fraction(9)) * (Fraction(3) * rho - Fraction(4)) * Fraction(n * n),
                )
                + f_div(
                    Fraction(4) * (c2 ** 3),
                    (Fraction(5) * sigma - Fraction(9)) * Fraction(n ** 4),
                )
            )
            if not (c_cont - var3_n >= defect_lb and var3_n < c_cont):
                return False, f"DEFECT_LB_FAIL_n={n}"
            hahn_checked += 1

    return True, f"cont_zero=6/6,hahn_chains={hahn_checked}/10"


def check_minimal_chain(xs, ps, lams):
    n = len(xs)
    d = len(lams)
    if n != d + 1 or sum(ps, Fraction(0)) != Fraction(1):
        return False, None
    for pi in ps:
        if pi <= 0:
            return False, None

    a_var = []
    for k in range(d):
        if sum((ps[i] * xs[i][k] for i in range(n)), Fraction(0)) != 0:
            return False, None
        var_k = sum((ps[i] * xs[i][k] * xs[i][k] for i in range(n)), Fraction(0))
        if var_k <= 0:
            return False, None
        a_var.append(var_k)
        for l_idx in range(k + 1, d):
            if sum((ps[i] * xs[i][k] * xs[i][l_idx] for i in range(n)), Fraction(0)) != 0:
                return False, None

    for i in range(n):
        for j in range(i + 1, n):
            s = sum((f_div(xs[i][k] * xs[j][k], a_var[k]) for k in range(d)), Fraction(0))
            if s != Fraction(-1):
                return False, None

    j_mat = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    lam1 = lams[0]
    min_j = None
    for i in range(n):
        for j in range(i + 1, n):
            bracket = lam1
            for k in range(1, d):
                bracket = bracket - (lams[k] - lam1) * f_div(xs[i][k] * xs[j][k], a_var[k])
            val = ps[i] * ps[j] * bracket
            j_mat[i][j] = val
            j_mat[j][i] = val
            if min_j is None or val < min_j:
                min_j = val

    if min_j < 0:
        return False, min_j

    for k in range(d):
        for i in range(n):
            lhs = sum((j_mat[i][j] * (xs[i][k] - xs[j][k]) for j in range(n)), Fraction(0))
            rhs = ps[i] * lams[k] * xs[i][k]
            if lhs != rhs:
                return False, None

    return True, min_j


def verify_theorem_3():
    # 3a. d=3 (N=4) uniform and weighted Haar-wavelet independent all-rate realizations
    xs_u = [
        (Fraction(1), Fraction(1), Fraction(0)),
        (Fraction(1), Fraction(-1), Fraction(0)),
        (Fraction(-1), Fraction(0), Fraction(1)),
        (Fraction(-1), Fraction(0), Fraction(-1)),
    ]
    ps_u = [Fraction(1, 4)] * 4
    for lams in [
        [Fraction(1), Fraction(2), Fraction(3)],
        [Fraction(1), Fraction(100), Fraction(10000)],
        [Fraction(1), Fraction(1000), Fraction(1000000)],
        [Fraction(1), Fraction(1000000), Fraction(2)],
    ]:
        ok, _ = check_minimal_chain(xs_u, ps_u, lams)
        if not ok:
            return False, "HAAR_UNIFORM_FAIL"

    xs_w = [
        (Fraction(1), Fraction(2), Fraction(0)),
        (Fraction(1), Fraction(-1), Fraction(0)),
        (Fraction(-1), Fraction(0), Fraction(1)),
        (Fraction(-1), Fraction(0), Fraction(-1)),
    ]
    ps_w = [Fraction(1, 6), Fraction(1, 3), Fraction(1, 4), Fraction(1, 4)]
    for lams in [
        [Fraction(1), Fraction(5), Fraction(17)],
        [Fraction(1), Fraction(500), Fraction(99999)],
        [Fraction(1), Fraction(99999), Fraction(500)],
    ]:
        ok, _ = check_minimal_chain(xs_w, ps_w, lams)
        if not ok:
            return False, "HAAR_WEIGHTED_FAIL"

    # 3b. d=4 (N=5) Helmert simplex exact ceiling rho_max = 5/3
    xs_helm = [
        (Fraction(1), Fraction(1), Fraction(1), Fraction(1)),
        (Fraction(-1), Fraction(1), Fraction(1), Fraction(1)),
        (Fraction(0), Fraction(-2), Fraction(1), Fraction(1)),
        (Fraction(0), Fraction(0), Fraction(-3), Fraction(1)),
        (Fraction(0), Fraction(0), Fraction(0), Fraction(-4)),
    ]
    ps_5 = [Fraction(1, 5)] * 5
    ok_at, min_at = check_minimal_chain(xs_helm, ps_5, [Fraction(1), Fraction(5, 3), Fraction(5, 3), Fraction(5, 3)])
    ok_lo, min_lo = check_minimal_chain(
        xs_helm, ps_5, [Fraction(1), Fraction(5, 3) - Fraction(1, 1000), Fraction(5, 3) - Fraction(1, 1000), Fraction(5, 3) - Fraction(1, 1000)]
    )
    ok_hi, min_hi = check_minimal_chain(
        xs_helm, ps_5, [Fraction(1), Fraction(5, 3) + Fraction(1, 1000), Fraction(5, 3) + Fraction(1, 1000), Fraction(5, 3) + Fraction(1, 1000)]
    )
    if not (ok_at and min_at == Fraction(0) and ok_lo and min_lo == Fraction(3, 50000) and (not ok_hi) and min_hi == Fraction(-3, 50000)):
        return False, "HELMERT_CEILING_FAIL"

    # 3c. Disjoint-support dichotomy d <= 3 for d = 2..10
    d_max = 0
    for d in range(2, 11):
        max_pairs, _ = divmod(d + 1, 2)
        if max_pairs >= d - 1:
            d_max = d
    if d_max != 3:
        return False, "DICHOTOMY_FAIL"

    # 3d. d=4 (N=5) hierarchical binary-tree Haar basis: ordered all-rate PASS, unordered FAIL
    xs_tree = [
        (Fraction(2), Fraction(1), Fraction(1), Fraction(0)),
        (Fraction(2), Fraction(1), Fraction(-1), Fraction(0)),
        (Fraction(2), Fraction(-2), Fraction(0), Fraction(0)),
        (Fraction(-3), Fraction(0), Fraction(0), Fraction(1)),
        (Fraction(-3), Fraction(0), Fraction(0), Fraction(-1)),
    ]
    ok_ord, min_ord = check_minimal_chain(xs_tree, ps_5, [Fraction(1), Fraction(100), Fraction(10000), Fraction(1000000)])
    ok_un, min_un = check_minimal_chain(xs_tree, ps_5, [Fraction(1), Fraction(100), Fraction(1), Fraction(1)])
    if not (ok_ord and min_ord == Fraction(1, 25) and (not ok_un) and min_un == Fraction(-163, 50)):
        return False, "HIERARCHICAL_TREE_FAIL"

    return True, "haar_d3=7/7,helmert_d4=5/3,dmax_indep=3,tree_d4_ordered=ok"


def run_negative_mode():
    xs_helm = [
        (Fraction(1), Fraction(1), Fraction(1), Fraction(1)),
        (Fraction(-1), Fraction(1), Fraction(1), Fraction(1)),
        (Fraction(0), Fraction(-2), Fraction(1), Fraction(1)),
        (Fraction(0), Fraction(0), Fraction(-3), Fraction(1)),
        (Fraction(0), Fraction(0), Fraction(0), Fraction(-4)),
    ]
    ps_5 = [Fraction(1, 5)] * 5
    rho_over = Fraction(5, 3) + Fraction(1, 1000)
    ok_over, min_over = check_minimal_chain(xs_helm, ps_5, [Fraction(1), rho_over, rho_over, rho_over])
    if not ok_over and min_over == Fraction(-3, 50000):
        print(f"NEGATIVE_REJECTED: d=4 Helmert over-ceiling rho={rho_over} yields negative conductance min_J={min_over}")
        return 2
    print("NEGATIVE_CHECK_ERROR: over-ceiling chain was not rejected")
    return 1


def main():
    if "--negative" in sys.argv[1:]:
        sys.exit(run_negative_mode())
    if len(sys.argv) > 1:
        print("USAGE: verify_multimode_reversible_chains.py [--negative]")
        sys.exit(2)

    ok1, m1 = verify_theorem_1()
    if not ok1:
        print(f"FAIL_THEOREM_1: {m1}")
        sys.exit(1)
    ok2, m2 = verify_theorem_2()
    if not ok2:
        print(f"FAIL_THEOREM_2: {m2}")
        sys.exit(1)
    ok3, m3 = verify_theorem_3()
    if not ok3:
        print(f"FAIL_THEOREM_3: {m3}")
        sys.exit(1)

    print(f"MULTIMODE_VERIFIER_PASS thm1=({m1}) thm2=({m2}) thm3=({m3})")


if __name__ == "__main__":
    main()
