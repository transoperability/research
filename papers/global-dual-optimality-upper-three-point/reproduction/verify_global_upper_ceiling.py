#!/usr/bin/env python3
"""Pure-stdlib exact rational verifier for H89 (upper {-a,0,M} global ceiling & seams).

Verifies:
1. Global piecewise-quadratic dual majorant psi_a(t) = c1*t + c2*|t| + c3*t^2 >= t^3
   on [-M, M] for all 0 < a <= M, with exact residual factorizations
       psi_a(t) - t^3 = t*(M - t)*(t + M + 2*a)  (t in [0, M])
       psi_a(-u) + u^3 = u*(u - a)^2             (u = -t in [0, M])
2. Exact feasibility v_0(M, d) = M^2*d/(2*M - d) <= v < M*d and strong duality
       gamma = (2*v/d)*(M*d - v) = c2*d + c3*v
   for the three-point measure on {-a, 0, M} with a = 2*v/d - M.
3. Exact seam identity at v = v_0(M, d): p2 == 0, Q(a) == 0, p1 == M/(M + a),
   gamma_0 == gamma_h88 == 2*M^3*d*(M - d)/(2*M - d)^2, and transition at d = 2*M/3.
4. Lower two-point seam (p3 = 0) on {-a, x} with x = a + 2*a^2/M, v > d^2, and
   exact equality gamma_2pt == (d/2)*(x^2 - a^2) == gamma_h88.
5. Dual-mode determinism (-I -B vs -O) and --negative mutation check.
"""

from fractions import Fraction
import sys


def psi_coeffs(M, a):
    c1 = (M * M + 2 * a * M - a * a) / 2
    c2 = (M + a) ** 2 / 2
    c3 = -2 * a
    return c1, c2, c3


def eval_psi(c1, c2, c3, t):
    return c1 * t + c2 * abs(t) + c3 * t * t


def check_upper_region(neg_mode=False):
    ok = True
    cases = [
        (Fraction(1), Fraction(7, 10), Fraction(11, 20)),
        (Fraction(1), Fraction(7, 10), Fraction(14, 25)),
        (Fraction(1), Fraction(7, 10), Fraction(57, 100)),
        (Fraction(1), Fraction(1, 2), Fraction(2, 5)),
        (Fraction(1), Fraction(2, 5), Fraction(3, 10)),
        (Fraction(2), Fraction(6, 5), Fraction(2)),
        (Fraction(3), Fraction(2), Fraction(5)),
    ]
    rows = []
    for M, d, v in cases:
        v0 = M * M * d / (2 * M - d)
        a = 2 * v / d - M
        if not (v0 <= v < M * d and 0 < a <= M):
            ok = False
            continue
        p1 = d / (2 * a)
        p3 = d / (2 * M)
        p2 = 1 - p1 - p3
        if not (p1 > 0 and p2 >= 0 and p3 > 0):
            ok = False
            continue
        m0 = p1 + p2 + p3
        m1 = -p1 * a + p3 * M
        md = p1 * a + p3 * M
        mv = p1 * a * a + p3 * M * M
        gam = -p1 * a ** 3 + p3 * M ** 3
        c1, c2, c3 = psi_coeffs(M, a)
        if neg_mode and M == Fraction(1) and d == Fraction(7, 10) and v == Fraction(11, 20):
            c2 = c2 - Fraction(1, 100)  # break dual majorant
        dual = c2 * d + c3 * v
        closed = (2 * v / d) * (M * d - v)
        if m0 != 1 or m1 != 0 or md != d or mv != v or gam != dual or gam != closed:
            ok = False
        # Verify exact residual factorizations and nonnegativity on rational grid
        for k in range(-20, 21):
            t = M * Fraction(k, 20)
            gap = eval_psi(c1, c2, c3, t) - t ** 3
            if t >= 0:
                fac = t * (M - t) * (t + M + 2 * a)
            else:
                u = -t
                fac = u * (u - a) ** 2
            if not neg_mode and (gap != fac or gap < 0):
                ok = False
            elif neg_mode and M == Fraction(1) and d == Fraction(7, 10) and v == Fraction(11, 20) and gap < 0:
                ok = False
        for t in (-a, Fraction(0), M):
            if not neg_mode and eval_psi(c1, c2, c3, t) - t ** 3 != 0:
                ok = False
        rows.append((M, d, v, v0, a, p1, p2, p3, gam))
    return ok, rows


def check_upper_seam():
    ok = True
    seam_rows = []
    seam_cases = [
        (Fraction(1), Fraction(3, 10)),
        (Fraction(1), Fraction(2, 5)),
        (Fraction(1), Fraction(1, 2)),
        (Fraction(1), Fraction(3, 5)),
        (Fraction(1), Fraction(2, 3)),
        (Fraction(1), Fraction(7, 10)),
        (Fraction(1), Fraction(4, 5)),
        (Fraction(2), Fraction(4, 5)),
        (Fraction(3), Fraction(2)),
    ]
    for M, d in seam_cases:
        v0 = M * M * d / (2 * M - d)
        a = M * d / (2 * M - d)
        Q = (2 * M - d) * a * a + M * (M - 2 * d) * a + M * (v0 - M * d)
        p1 = d / (2 * a)
        p3 = d / (2 * M)
        p2 = 1 - p1 - p3
        hi = M / (M + a)
        gam0 = (2 * v0 / d) * (M * d - v0)
        gam88 = (M + 2 * a * a / M) * v0 - a * a * (M + 2 * a)
        gam_s = 2 * M ** 3 * d * (M - d) / (2 * M - d) ** 2
        if Q != 0 or p2 != 0 or p1 != hi or gam0 != gam88 or gam0 != gam_s:
            ok = False
        if (a < M / 2) != (d < Fraction(2, 3) * M):
            ok = False
        if d == Fraction(2, 3) * M:
            thresh = Fraction(9, 4) * M * d - M * M
            if thresh != v0 or a != M / 2:
                ok = False
        seam_rows.append((M, d, v0, a, p1, p3, gam0))
    return ok, seam_rows


def check_lower_seam():
    ok = True
    M = Fraction(1)
    lower_rows = []
    for a in (Fraction(1, 5), Fraction(3, 10), Fraction(2, 5)):
        x = a + 2 * a * a / M
        d = 2 * a * x / (a + x)
        d_form = a * (M + 2 * a) / (M + a)
        v = a * x
        v_form = a * a * (M + 2 * a) / M
        diff_vd2 = v - d * d
        # Exact identity: v - d^2 = (a^2*(M+2a)/M) * (1 - M*(M+2a)/(M+a)^2) = a^4*(M+2a) / (M*(M+a)^2)
        diff_exact = a ** 4 * (M + 2 * a) / (M * (M + a) ** 2)
        p1 = x / (a + x)
        p2 = a / (a + x)
        lo = (M + 2 * a) / (2 * (M + a))
        gam_2pt = -p1 * a ** 3 + p2 * x ** 3
        gam_d = (d / 2) * (x * x - a * a)
        gam88 = (M + 2 * a * a / M) * v - a * a * (M + 2 * a)
        if (
            d != d_form
            or v != v_form
            or diff_vd2 != diff_exact
            or diff_vd2 <= 0
            or p1 != lo
            or gam_2pt != gam_d
            or gam_2pt != gam88
        ):
            ok = False
        lower_rows.append((a, x, d, v, diff_vd2, p1, p2, gam_2pt))
    return ok, lower_rows


def main():
    neg_mode = "--negative" in sys.argv[1:]
    ok_up, rows = check_upper_region(neg_mode=neg_mode)
    ok_seam, seam_rows = check_upper_seam()
    ok_low, low_rows = check_lower_seam()

    print(f"MODE={'NEGATIVE' if neg_mode else 'POSITIVE'}")
    print(f"UPPER_OK={ok_up}")
    for M, d, v, v0, a, p1, p2, p3, gam in rows:
        print(f"UPPER M={M} d={d} v={v} v0={v0} a={a} p=({p1},{p2},{p3}) gam={gam}")
    print(f"SEAM_OK={ok_seam}")
    for M, d, v0, a, p1, p3, gam0 in seam_rows:
        print(f"SEAM M={M} d={d} v0={v0} a={a} p1={p1} p3={p3} gam={gam0}")
    print(f"LOWER_OK={ok_low}")
    for a, x, d, v, dvd2, p1, p2, gam in low_rows:
        print(f"LOWER a={a} x={x} d={d} v={v} v-d2={dvd2} p=({p1},{p2}) gam={gam}")

    if neg_mode:
        if not ok_up:
            print("NEGATIVE_CONTROL_CAUGHT=True")
            sys.exit(1)
        print("NEGATIVE_CONTROL_CAUGHT=False")
        sys.exit(0)

    if ok_up and ok_seam and ok_low:
        print("ALL_CHECKS_PASSED=True")
        sys.exit(0)
    print("ALL_CHECKS_PASSED=False")
    sys.exit(1)


if __name__ == "__main__":
    main()
