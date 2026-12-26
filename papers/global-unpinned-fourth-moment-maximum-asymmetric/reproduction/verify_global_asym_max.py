"""Exact rational verifier for SELF-24961794-H107 (v1.0.1).

Pure stdlib: fractions, sys. Zero floats, zero asserts.
Dual-mode identical under `python3 -I -B` and `python3 -O`.
Pass `--negative` to execute the negative control (exits 1).
"""
from fractions import Fraction
import sys


def d_harm(L, M):
    return 2 * L * M / (L + M)


def v_hi(d, L, M):
    return (L + M) * d / 2


def v_ceil(d, S):
    return S * S * d / (2 * S - d)


def coeffs_max(L, a):
    c0 = L * a * a * (L + 2 * a)
    c1m = 2 * a * (L + a) ** 2
    c2 = L * L + 2 * L * a + 3 * a * a
    return c0, c1m, c2


def s_max(x, L, M, a):
    c0, c1m, c2 = coeffs_max(L, a)
    if x <= 0:
        y = -x
        return (y - a) ** 2 * (y - L) * (y + 2 * a + L)
    c1p = (c0 + c2 * M * M - M ** 4) / M
    return x ** 4 - c2 * x * x + c1p * x - c0


def s_max_expanded(x, L, M, a):
    c0, c1m, c2 = coeffs_max(L, a)
    if x <= 0:
        return x ** 4 - c2 * x * x - c1m * x - c0
    c1p = (c0 + c2 * M * M - M ** 4) / M
    return x ** 4 - c2 * x * x + c1p * x - c0


def p_cubic(t, r, s):
    return r * (t ** 3) + (r ** 2) * (t ** 2) + r * (r * r - 1 - 2 * s - 3 * s * s) * t + s * s * (1 + 2 * s)


def p_cubic_deriv(t, r, s):
    return 3 * r * (t ** 2) + 2 * (r ** 2) * t + r * (r * r - 1 - 2 * s - 3 * s * s)


def p_cubic_identity(t, r, s):
    return r * ((t - s) ** 2) * (t + 2 * s + r) + (r - 1) * (r + 2 * s + 1) * (r * t - s * s)


def mu_minus(d, v, L, M):
    D = 2 * L * M - d * (L + M)
    vh = v_hi(d, L, M)
    a = 2 * M * (vh - v) / D
    pM = d / (2 * M)
    pL = (d / 2 - (1 - pM) * a) / (L - a)
    pa = 1 - pM - pL
    return (-L, -a, M), (pL, pa, pM)


def mu_plus(d, v, L, M):
    D = 2 * L * M - d * (L + M)
    vh = v_hi(d, L, M)
    b = 2 * L * (vh - v) / D
    pL = d / (2 * L)
    pM = (d / 2 - (1 - pL) * b) / (M - b)
    pb = 1 - pL - pM
    return (-L, b, M), (pL, pb, pM)


def mu_3L(d, v, L):
    b3 = 2 * v / d - L
    pL = d / (2 * L)
    pb3 = d / (2 * b3)
    p0 = 1 - pL - pb3
    return (-L, Fraction(0), b3), (pL, p0, pb3)


def fourth_moment(pts, probs):
    total = Fraction(0)
    for x, p in zip(pts, probs):
        total += p * (x ** 4)
    return total


def check_all(negative=False):
    # Strictly inside v_R < v < v_hi and 0 < d < d_harm(L, M)
    cases = [
        (Fraction(1), Fraction(7, 5), Fraction(1), Fraction(2)),
        (Fraction(1), Fraction(29, 20), Fraction(1), Fraction(2)),
        (Fraction(1, 2), Fraction(5, 8), Fraction(1), Fraction(2)),
        (Fraction(1, 2), Fraction(7, 10), Fraction(1), Fraction(2)),
        (Fraction(3, 2), Fraction(9, 2), Fraction(2), Fraction(5)),
        (Fraction(1), Fraction(5, 2), Fraction(2), Fraction(4)),
    ]

    sign_ok = 0
    zero_ok = 0
    id_ok = 0
    bound_ok = 0
    sandwich_ok = 0

    for d, v, L, M in cases:
        pts_m, pr_m = mu_minus(d, v, L, M)
        a = -pts_m[1]
        c0, c1m, c2 = coeffs_max(L, a)
        c1p = (c0 + c2 * M * M - M ** 4) / M

        # 1. Exact sign S_max(x) <= 0 and expansion equality on 17 grid points spanning [-L, M]
        g_ok = True
        for k in range(9):
            xk = -L * Fraction(k, 8)
            if s_max(xk, L, M, a) != s_max_expanded(xk, L, M, a) or s_max(xk, L, M, a) > 0:
                g_ok = False
        for k in range(9):
            xk = M * Fraction(k, 8)
            if s_max(xk, L, M, a) != s_max_expanded(xk, L, M, a) or s_max(xk, L, M, a) > 0:
                g_ok = False
        if g_ok:
            sign_ok += 1

        # 2. Exact zero set {-L, -a, M} and strict negativity at M/2
        if (
            s_max(-L, L, M, a) == 0
            and s_max(-a, L, M, a) == 0
            and s_max(M, L, M, a) == 0
            and s_max(M / 2, L, M, a) < 0
        ):
            zero_ok += 1

        # 3. Exact polynomial division M*S_max(x) == (x - M)*L^4*P(x/L) and cubic identity
        r = M / L
        s = a / L
        t_ok = True
        for k in range(9):
            tk = r * Fraction(k, 8)
            xk = L * tk
            if M * s_max(xk, L, M, a) != (xk - M) * (L ** 4) * p_cubic(tk, r, s):
                t_ok = False
            if p_cubic(tk, r, s) != p_cubic_identity(tk, r, s):
                t_ok = False
        if t_ok:
            id_ok += 1

        # 4. Exact dual upper bound matches E_{mu_-}[X^4] directly
        k4_m = fourth_moment(pts_m, pr_m)
        k4_dual = c2 * v - (d / 2) * (c1m + c1p) + c0
        if k4_m == k4_dual and pr_m[0] > 0 and pr_m[1] > 0 and pr_m[2] > 0:
            bound_ok += 1

        # 5. Global unpinned comparison: E_{mu_3^L}[X^4] < E_{mu_+}[X^4] < E_{mu_-}[X^4]
        pts_p, pr_p = mu_plus(d, v, L, M)
        pts_3, pr_3 = mu_3L(d, v, L)
        k4_p = fourth_moment(pts_p, pr_p)
        k4_3 = fourth_moment(pts_3, pr_3)
        if k4_3 < k4_p < k4_m:
            sandwich_ok += 1

    # 6. Exact boundary check at v = v_R and v = v_hi
    bdy_ok = 0
    for d, L, M in [(Fraction(1), Fraction(1), Fraction(2)), (Fraction(3, 2), Fraction(2), Fraction(5))]:
        vr = v_ceil(d, M)
        vh = v_hi(d, L, M)
        pm_r, pr_r = mu_minus(d, vr, L, M)
        if pr_r[0] == 0 and s_max(pm_r[1], L, M, -pm_r[1]) == 0 and s_max(M, L, M, -pm_r[1]) == 0:
            bdy_ok += 1
        pm_h, pr_h = mu_minus(d, vh, L, M)
        if pm_h[1] == 0 and pr_h[1] > 0 and fourth_moment(pm_h, pr_h) == fourth_moment(mu_plus(d, vh, L, M)[0], mu_plus(d, vh, L, M)[1]):
            bdy_ok += 1

    # 7. Exact Case 2 derivative, quadratic certificate, and lower-bound checks
    case2_ok = 0
    case2_probes = [
        (Fraction(3, 2), Fraction(1, 2), Fraction(1, 240)),
        (Fraction(2), Fraction(197, 200), Fraction(1, 20)),
    ]
    for r, s, t in case2_probes:
        rp = r * p_cubic_deriv(s * s / r, r, s)
        exact_rp = r ** 4 - (r ** 2) * ((1 + s) ** 2) + 3 * (s ** 4)
        V = 1 + 2 * s - 2 * s * s
        U = 3 * (s ** 4) / V
        c_U = U * U - ((1 + s) ** 2) * U + 3 * (s ** 4)
        c_1 = 1 - ((1 + s) ** 2) + 3 * (s ** 4)
        lb = s * s * (1 + 2 * s - 2 * s * s - 3 * (s ** 4) / (r * r))
        if (
            rp == exact_rp
            and rp > 0
            and V > 1
            and (V * V - ((1 + s) ** 2) * V + 3 * (s ** 4)) == -3 * s * s * (1 - s) * (1 + 3 * s)
            and c_U < 0
            and c_1 == -s * (1 - s) * (2 + 3 * s + 3 * s * s)
            and c_1 < 0
            and lb > 0
            and t <= s * s / r
            and p_cubic(t, r, s) >= lb
        ):
            case2_ok += 1

    if negative:
        # Negative control: evaluate S_max(x) OUTSIDE [-L, M] at x = M + 1/2
        L, M, a = Fraction(1), Fraction(2), Fraction(2, 5)
        x_out = M + Fraction(1, 2)
        val = s_max(x_out, L, M, a)
        print(f"NEGATIVE_TEST_SMAX_OUTSIDE S_max({x_out})={val} <= 0? {val <= 0}")
        return 1 if not (val <= 0) else 0

    print(f"GLOBAL_DUAL_SIGN_CHECKS={sign_ok}/{len(cases)}")
    print(f"ZERO_SET_CHECKS={zero_ok}/{len(cases)}")
    print(f"CUBIC_IDENTITY_CHECKS={id_ok}/{len(cases)}")
    print(f"EXACT_DUAL_BOUND_CHECKS={bound_ok}/{len(cases)}")
    print(f"UNPINNED_SANDWICH_CHECKS={sandwich_ok}/{len(cases)}")
    print(f"BOUNDARY_CHECKS={bdy_ok}/4")
    print(f"CASE2_CERT_CHECKS={case2_ok}/{len(case2_probes)}")
    total = (
        int(sign_ok == len(cases))
        + int(zero_ok == len(cases))
        + int(id_ok == len(cases))
        + int(bound_ok == len(cases))
        + int(sandwich_ok == len(cases))
        + int(bdy_ok == 4)
        + int(case2_ok == len(case2_probes))
    )
    print(f"SUMMARY={total}/7")
    return 0 if total == 7 else 1


def main():
    negative = "--negative" in sys.argv[1:]
    return check_all(negative=negative)


if __name__ == "__main__":
    raise SystemExit(main())
