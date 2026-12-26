"""Exact rational verifier for symmetric-support universal maximizer and
boundary failure of minimum universality under (M, d, v, gamma).

Uses strictly Python standard library (fractions, sys). Zero floats, zero asserts.
"""

from fractions import Fraction
import sys


def solve_linear(A, b):
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        d = M[col][col]
        M[col] = [x / d for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [M[r][c] - f * M[col][c] for c in range(n + 1)]
    return [M[i][n] for i in range(n)]


def moments(law):
    m0 = sum(p for _, p in law)
    m1 = sum(p * x for x, p in law)
    ma = sum(p * abs(x) for x, p in law)
    m2 = sum(p * x * x for x, p in law)
    m3 = sum(p * x * x * x for x, p in law)
    return m0, m1, ma, m2, m3


def poly_div_linear(coeffs, r):
    """Divide polynomial sum coeffs[k]*u^k (highest degree last) by (u - r)."""
    deg = len(coeffs) - 1
    q = [Fraction(0)] * deg
    rem = coeffs[deg]
    q[deg - 1] = rem
    for k in range(deg - 2, -1, -1):
        rem = coeffs[k + 1] + r * rem
        q[k] = rem
    rem = coeffs[0] + r * rem
    return q, rem


def eval_poly(coeffs, u):
    val = Fraction(0)
    for c in reversed(coeffs):
        val = val * u + c
    return val


def verify_max_theorem():
    cases = [
        (Fraction(3), Fraction(1), Fraction(3, 2)),
        (Fraction(4), Fraction(1), Fraction(2)),
        (Fraction(5), Fraction(2), Fraction(6)),
        (Fraction(2), Fraction(1, 2), Fraction(3, 4)),
        (Fraction(3), Fraction(144, 143), Fraction(3, 2)),
        (Fraction(7, 2), Fraction(6, 5), Fraction(12, 5)),
    ]
    fracs = [Fraction(-1), Fraction(-1, 2), Fraction(0), Fraction(1, 2), Fraction(1)]
    powers = [3, 4, 5, 6]

    passed = 0
    total = 0
    laws_checked = 0
    certs_checked = 0
    evals_checked = 0

    for M, d, v in cases:
        c = (M * d - v) / (M - d)
        q1 = (d - c) / (M - c)
        q2 = (M - d) / (M - c)
        q1_alt = (v - d * d) / (M * M - 2 * M * d + v)
        q2_alt = (M - d) * (M - d) / (M * M - 2 * M * d + v)
        g_crit = min(M * (M * M - c * c) * q1, c * (M * M - c * c) * q2)

        ok_base = (
            Fraction(0) < c < M
            and Fraction(0) < q1 < Fraction(1)
            and Fraction(0) < q2 < Fraction(1)
            and q1 == q1_alt
            and q2 == q2_alt
            and g_crit > 0
        )
        total += 1
        if ok_base:
            passed += 1

        # Verify each skewness level in [-g_crit, g_crit]
        for sgn in fracs:
            gamma = sgn * g_crit
            denom_M = 2 * M * (M * M - c * c)
            denom_c = 2 * c * (M * M - c * c)
            p_M = q1 / 2 + gamma / denom_M
            p_mM = q1 / 2 - gamma / denom_M
            p_c = q2 / 2 - gamma / denom_c
            p_mc = q2 / 2 + gamma / denom_c
            law = [(-M, p_mM), (-c, p_mc), (c, p_c), (M, p_M)]
            m0, m1, ma, m2, m3 = moments(law)
            ok_law = (
                all(p >= 0 for _, p in law)
                and m0 == 1
                and m1 == 0
                and ma == d
                and m2 == v
                and m3 == gamma
            )
            laws_checked += 1
            if not ok_law:
                print(f"FAIL MAX LAW: M={M}, d={d}, v={v}, g={gamma}")
                return False, 0, 0, 0

        # Verify even quadratic dual phi(u) = a0 + a1*u + a2*u^2 for u^p
        for p in powers:
            A = [
                [Fraction(1), c, c * c],
                [Fraction(0), Fraction(1), 2 * c],
                [Fraction(1), M, M * M],
            ]
            b = [c ** p, Fraction(p) * (c ** (p - 1)), M ** p]
            a0, a1, a2 = solve_linear(A, b)
            # h(u) = phi(u) - u^p has exact factors (u - c)^2 * (M - u)
            coeffs = [a0, a1, a2] + [Fraction(0)] * (p - 2)
            coeffs[p] = Fraction(-1)
            q_a, rem1 = poly_div_linear(coeffs, c)
            q_b, rem2 = poly_div_linear(q_a, c)
            q_c, rem3 = poly_div_linear(q_b, M)
            # Check h(u) == (u - c)^2 * (M - u) * R(u) with R(u) > 0 on [0, M]
            # Note poly_div_linear divided by (u - M) = -(M - u), so negate q_c
            R = [-x for x in q_c]
            ok_rem = (rem1 == 0 and rem2 == 0 and rem3 == 0)
            ok_pos = all(r > 0 for r in R)
            # Check duality bound equals q1*M^p + q2*c^p
            dual_val = a0 + a1 * d + a2 * v
            primal_val = q1 * (M ** p) + q2 * (c ** p)
            ok_val = (dual_val == primal_val)
            # Grid sanity check at rational points on [0, M]
            ok_grid = True
            for step in range(11):
                u = M * Fraction(step, 10)
                hu = eval_poly(coeffs, u)
                if hu < 0:
                    ok_grid = False
                evals_checked += 1
            certs_checked += 1
            if not (ok_rem and ok_pos and ok_val and ok_grid):
                print(f"FAIL DUAL: M={M}, d={d}, v={v}, p={p}, ok={ok_rem},{ok_pos},{ok_val},{ok_grid}")
                return False, 0, 0, 0

    return (passed == total), laws_checked, certs_checked, evals_checked


def verify_theorem3_counterexample():
    M = Fraction(3, 1)
    d = Fraction(144, 143)
    v = Fraction(3, 2)
    gamma = Fraction(11, 4)

    # Check interior MIN threshold violation: gamma_0^2 < gamma^2
    gamma0_sq = 4 * (v ** 3) * (v - d * d) / (d * d)
    ok_min_viol = (gamma0_sq < gamma * gamma)

    # Check symmetric MAX threshold satisfied: gamma <= gamma_crit
    c_sym = (M * d - v) / (M - d)
    q1 = (d - c_sym) / (M - c_sym)
    q2 = (M - d) / (M - c_sym)
    g_crit = min(M * (M * M - c_sym * c_sym) * q1, c_sym * (M * M - c_sym * c_sym) * q2)
    ok_max_hold = (gamma <= g_crit)

    # Y_A = {-2/3: 108/143, 3/2: 2/13, 3: 1/11}
    Y_A = [
        (Fraction(-2, 3), Fraction(108, 143)),
        (Fraction(3, 2), Fraction(2, 13)),
        (Fraction(3, 1), Fraction(1, 11)),
    ]
    mA = moments(Y_A)
    ok_A = (
        all(p >= 0 and abs(t) <= M for t, p in Y_A)
        and mA == (Fraction(1), Fraction(0), d, v, gamma)
    )

    # Exact rational dual psi_3(t) = c0 + c1*t + c2*|t| + c3*t^2 + c4*t^3
    c0 = Fraction(-864, 377)
    c1 = Fraction(-380, 377)
    c2 = Fraction(140, 29)
    c3 = Fraction(-768, 377)
    c4 = Fraction(505, 377)

    # Check h_+(t) = t^3 - psi_3(t) == (128/377) * (t - 3/2)^2 * (3 - t)
    hp_coeffs = [-c0, -(c1 + c2), -c3, Fraction(1) - c4]
    # Expand (128/377) * (t^2 - 3t + 9/4) * (3 - t)
    # = (128/377) * (-t^3 + 6t^2 - 45/4 t + 27/4)
    fac_p = Fraction(128, 377)
    hp_expected = [
        fac_p * Fraction(27, 4),
        fac_p * Fraction(-45, 4),
        fac_p * Fraction(6, 1),
        fac_p * Fraction(-1, 1),
    ]
    ok_hp = (hp_coeffs == hp_expected)

    # Check h_-(u) = u^3 - psi_3(-u) == (18/377) * (u - 2/3)^2 * (49u + 108)
    hm_coeffs = [-c0, c1 - c2, -c3, Fraction(1) + c4]
    # Expand (18/377) * (u^2 - 4/3 u + 4/9) * (49u + 108)
    # Constant: 48; u: (4/9)*49 - (4/3)*108 = 196/9 - 144 = -1100/9; u^2: 108 - 196/3 = 128/3; u^3: 49
    fac_m = Fraction(18, 377)
    hm_expected = [
        fac_m * Fraction(48, 1),
        fac_m * Fraction(-1100, 9),
        fac_m * Fraction(128, 3),
        fac_m * Fraction(49, 1),
    ]
    ok_hm = (hm_coeffs == hm_expected)

    # Duality equality for Y_A
    E3_A = sum(p * (abs(t) ** 3) for t, p in Y_A)
    E4_A = sum(p * (abs(t) ** 4) for t, p in Y_A)
    dual_3 = c0 + c1 * Fraction(0) + c2 * d + c3 * v + c4 * gamma
    ok_dual3 = (dual_3 == E3_A)

    # Y_B supported on {-67/100, -33/50, 36/25, 29/20, 297/100}
    pts_B = [
        Fraction(-67, 100),
        Fraction(-33, 50),
        Fraction(36, 25),
        Fraction(29, 20),
        Fraction(297, 100),
    ]
    A_B = [
        [Fraction(1) for _ in pts_B],
        [t for t in pts_B],
        [abs(t) for t in pts_B],
        [t * t for t in pts_B],
        [t * t * t for t in pts_B],
    ]
    b_B = [Fraction(1), Fraction(0), d, v, gamma]
    p_B = solve_linear(A_B, b_B)
    Y_B = list(zip(pts_B, p_B))
    mB = moments(Y_B)
    ok_B = (
        all(p > 0 and abs(t) <= M for t, p in Y_B)
        and mB == (Fraction(1), Fraction(0), d, v, gamma)
    )
    E3_B = sum(p * (abs(t) ** 3) for t, p in Y_B)
    E4_B = sum(p * (abs(t) ** 4) for t, p in Y_B)
    ok_sep = (E3_B > E3_A and E4_B < E4_A)

    # Exact symmetric maximizer at the same tuple
    denom_M = 2 * M * (M * M - c_sym * c_sym)
    denom_c = 2 * c_sym * (M * M - c_sym * c_sym)
    Y_max = [
        (-M, q1 / 2 - gamma / denom_M),
        (-c_sym, q2 / 2 + gamma / denom_c),
        (c_sym, q2 / 2 - gamma / denom_c),
        (M, q1 / 2 + gamma / denom_M),
    ]
    mMax = moments(Y_max)
    ok_Ymax = (
        all(p > 0 for _, p in Y_max)
        and mMax == (Fraction(1), Fraction(0), d, v, gamma)
    )

    checks = [
        ("THM3_MIN_VIOL", ok_min_viol),
        ("THM3_MAX_HOLD", ok_max_hold),
        ("THM3_YA_FEAS", ok_A),
        ("THM3_HP_FAC", ok_hp),
        ("THM3_HM_FAC", ok_hm),
        ("THM3_DUAL_EQ", ok_dual3),
        ("THM3_YB_FEAS", ok_B),
        ("THM3_SEPARATION", ok_sep),
        ("THM3_YMAX_HOLD", ok_Ymax),
    ]
    for name, ok in checks:
        if not ok:
            print(f"FAIL {name}")

    print(f"WITNESS_E3_A={E3_A}")
    print(f"WITNESS_E3_B_MINUS_A={E3_B - E3_A}")
    print(f"WITNESS_E4_A={E4_A}")
    print(f"WITNESS_E4_B_MINUS_A={E4_B - E4_A}")
    print(f"WITNESS_GAMMA0_SQ={gamma0_sq}")
    print(f"WITNESS_GAMMA_CRIT={g_crit}")
    print(f"WITNESS_C_SYM={c_sym}")
    print(f"WITNESS_Q1={q1}")
    print(f"WITNESS_Q2={q2}")
    return all(ok for _, ok in checks), len(checks), sum(1 for _, ok in checks if ok)


def main():
    ok_max, laws, certs, evals = verify_max_theorem()
    ok_t3, t3_tot, t3_pass = verify_theorem3_counterexample()
    total = 1 + t3_tot
    passed = (1 if ok_max else 0) + t3_pass
    print(f"MAX_LAWS={laws}")
    print(f"MAX_CERTS={certs}")
    print(f"MAX_EVALS={evals}")
    print(f"SUMMARY={passed}/{total}")
    sys.exit(0 if passed == total else 1)


if __name__ == "__main__":
    main()
