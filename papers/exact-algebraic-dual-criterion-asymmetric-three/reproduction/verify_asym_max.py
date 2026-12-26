import sys
from fractions import Fraction


def det_exact(mat):
    n = len(mat)
    a = [row[:] for row in mat]
    sign = 1
    for col in range(n):
        piv = None
        for r in range(col, n):
            if a[r][col] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            sign = -sign
        pv = a[col][col]
        for r in range(col + 1, n):
            if a[r][col] != 0:
                f = a[r][col] / pv
                for j in range(col, n):
                    a[r][j] -= f * a[col][j]
    res = Fraction(sign)
    for i in range(n):
        res *= a[i][i]
    return res


def solve_exact(mat, rhs):
    n = len(rhs)
    m = [row[:] + [rhs[i]] for i, row in enumerate(mat)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if m[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
        pv = m[col][col]
        m[col] = [val / pv for val in m[col]]
        for r in range(n):
            if r != col and m[r][col] != 0:
                f = m[r][col]
                row_c = m[col]
                m[r] = [m[r][j] - f * row_c[j] for j in range(n + 1)]
    return [m[i][n] for i in range(n)]


def hermite_matrix(M, a, x):
    return [
        [Fraction(1), -a, a, a * a, -a * a * a],
        [Fraction(0), Fraction(-1), Fraction(1), Fraction(2) * a, Fraction(-3) * a * a],
        [Fraction(1), x, x, x * x, x * x * x],
        [Fraction(0), Fraction(1), Fraction(1), Fraction(2) * x, Fraction(3) * x * x],
        [Fraction(1), M, M, M * M, M * M * M],
    ]


def eval_psi(coeffs, t):
    a0, a1, b, a2, a3 = coeffs
    at = t if t >= 0 else -t
    return a0 + a1 * t + b * at + a2 * t * t + a3 * t * t * t


def g_hinge2(u, s):
    if u > s:
        d = u - s
        return d * d
    return Fraction(0)


def dg_hinge2(u, s):
    if u > s:
        return Fraction(2) * (u - s)
    return Fraction(0)


def moments(law):
    return (
        sum(p for _, p in law),
        sum(p * t for t, p in law),
        sum(p * (t if t >= 0 else -t) for t, p in law),
        sum(p * t * t for t, p in law),
        sum(p * t * t * t for t, p in law),
    )


def abs_cube(law):
    return sum(p * ((t if t >= 0 else -t) ** 3) for t, p in law)


def check_primal_competitor(corrupt_moment=False):
    a, x, M = Fraction(3, 10), Fraction(49, 100), Fraction(1)
    original = [(-a, Fraction(69, 100)), (x, Fraction(103, 510)), (M, Fraction(551, 5100))]
    target = moments(original)
    m = target[2] / 2
    v = target[3]
    gamma = target[4]
    b = Fraction(301, 1000)
    vplus = v - m * b
    y = (M * vplus - gamma - m * b * b) / (M * m - vplus)
    p = m / b
    q = (M * m - vplus) / (y * (M - y))
    r = (vplus - m * y) / (M * (M - y))
    p0 = Fraction(1) - p - q - r
    rival = [(-b, p), (Fraction(0), p0), (y, q), (M, r)]
    if corrupt_moment:
        target = (target[0], target[1], target[2], target[3], target[4] + Fraction(1, 1000))
    ok = (
        moments(rival) == target
        and all(w > 0 for _, w in rival)
        and Fraction(0) < y < M
        and m == Fraction(207, 1000)
        and v == Fraction(21863, 100000)
        and gamma == Fraction(1131697, 10000000)
        and y == Fraction(1435229, 2981000)
        and p0 == Fraction(760173, 21600196450)
        and abs_cube(rival) - abs_cube(original) == Fraction(2) * m * (b * b - a * a)
        and abs_cube(rival) - abs_cube(original) == Fraction(124407, 500000000)
    )
    return ok, abs_cube(rival) - abs_cube(original), y, p0


def run_all(neg_mode=False):
    passed = 0
    total = 0

    def check(name, cond, detail=""):
        nonlocal passed, total
        total += 1
        if cond:
            passed += 1
        else:
            print(f"FAIL {name}: {detail}")

    # 1. Exact determinant factorization identity across 12 triples (including non-unit M)
    det_checks = 0
    det_ok = True
    for M in (Fraction(1), Fraction(3), Fraction(5, 2)):
        for a, x in (
            (Fraction(1, 5), Fraction(1, 4)),
            (Fraction(2, 5), Fraction(3, 5)),
            (Fraction(1, 2), Fraction(4, 5)),
            (Fraction(3, 10), Fraction(49, 100)),
        ):
            aa = a * M
            xx = x * M
            d1 = det_exact(hermite_matrix(M, aa, xx))
            d2 = Fraction(2) * (M - xx) ** 2 * (aa + xx) * (Fraction(2) * aa * aa - M * (xx - aa))
            det_checks += 1
            if d1 != d2:
                det_ok = False
    check("DET_IDENTITY", det_ok, f"checked={det_checks}")

    # 2. Exact closed form of Phi_M(t) and positivity on [-M, M]
    phi_checks = 0
    phi_ok = True
    for M, a, x in (
        (Fraction(1), Fraction(3, 10), Fraction(2, 5)),
        (Fraction(1), Fraction(2, 5), Fraction(3, 5)),
        (Fraction(1), Fraction(2, 5), Fraction(71, 100)),
        (Fraction(1), Fraction(1, 2), Fraction(3, 4)),
        (Fraction(1), Fraction(1, 2), Fraction(99, 100)),
        (Fraction(3), Fraction(1), Fraction(3, 2)),
    ):
        D = Fraction(2) * a * a - M * (x - a)
        mat = hermite_matrix(M, a, x)
        phi = solve_exact(mat, [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1)])
        if phi is None or D <= 0:
            phi_ok = False
            continue
        a0, a1, b, a2, a3 = phi
        if a0 != (Fraction(2) * a * a * x * x) / ((M - x) ** 2 * D):
            phi_ok = False
        if a3 != -(x - a) / ((M - x) ** 2 * D):
            phi_ok = False
        for k in range(0, 41):
            u = M * Fraction(k, 40)
            vp = eval_psi(phi, u)
            vn = eval_psi(phi, -u)
            fp = ((u - x) ** 2 * (Fraction(2) * a * a - (x - a) * u)) / ((M - x) ** 2 * D)
            fn = ((u - a) ** 2 * (Fraction(2) * x * x + (x - a) * u)) / ((M - x) ** 2 * D)
            if vp != fp or vn != fn or vp < 0 or vn < 0:
                phi_ok = False
            if u != x and vp <= 0:
                phi_ok = False
            if u != a and vn <= 0:
                phi_ok = False
            if u >= x and u > 0:
                diff = vn - vp
                diff_id = ((x - a) * u * (Fraction(2) * u * u + x * x - Fraction(4) * a * x + a * a)) / ((M - x) ** 2 * D)
                if diff != diff_id or diff <= 0:
                    phi_ok = False
            phi_checks += 1
    check("PHI_M_EXACT", phi_ok, f"evals={phi_checks}")

    # 3. Case 2 exact inequality (s = x and x <= s < M)
    case2_ok = True
    case2_checks = 0
    for M, a, x in (
        (Fraction(1), Fraction(2, 5), Fraction(3, 5)),
        (Fraction(2), Fraction(4, 5), Fraction(6, 5)),
        (Fraction(3), Fraction(1), Fraction(3, 2)),
    ):
        D = Fraction(2) * a * a - M * (x - a)
        for s in (x, (x + M) / 2, x + Fraction(3, 4) * (M - x)):
            for k in range(0, 21):
                t = s + (M - s) * Fraction(k, 20)
                lhs = (M - s) * (t - x) - (M - x) * (t - s)
                rhs = (s - x) * (M - t)
                lin = Fraction(2) * a * a - (x - a) * t
                if lhs != rhs or lhs < 0 or lin < D:
                    case2_ok = False
                if t < M and lin <= D:
                    case2_ok = False
                case2_checks += 1
    check("CASE2_ELEMENTARY_INEQ", case2_ok, f"checks={case2_checks}")

    # 4. Case 3 full-interval Hermite interpolant Psi_s (a < s < x)
    case3_ok = True
    case3_checks = 0
    for M in (Fraction(1), Fraction(2)):
        for j_a in range(1, 11):
            a = M * Fraction(j_a, 12)
            for j_x in range(2, 12):
                x = M * Fraction(j_x, 12)
                D = Fraction(2) * a * a - M * (x - a)
                if a >= x or D <= 0:
                    continue
                for j_s in range(1, 24):
                    s = M * Fraction(j_s, 24)
                    if not (a < s < x):
                        continue
                    K = (s * s - a * a) / ((a + x) * D)
                    B = Fraction(1) + K * (M + Fraction(2) * x + Fraction(2) * a)
                    if K <= 0 or B <= 1:
                        case3_ok = False
                    if s * s + K * M * x * x != a * a * B:
                        case3_ok = False
                    if Fraction(1) + K * (M + Fraction(2) * x) != B - Fraction(2) * a * K:
                        case3_ok = False
                    for k in range(0, 25):
                        u = M * Fraction(k, 24)
                        vp = (u - s) ** 2 + K * (u - x) ** 2 * (M - u)
                        vn = (u - a) ** 2 * (B + K * u)
                        h = g_hinge2(u, s)
                        if vp < h or vn < h:
                            case3_ok = False
                        if (vp == h) != (u == x or u == M):
                            case3_ok = False
                        if (vn == h) != (u == a):
                            case3_ok = False
                    case3_checks += 1
    check("CASE3_HERMITE_INTERPOLANT", case3_ok, f"checks={case3_checks}")

    # 5. D = 0 singleton moment fiber skewness certificate (across M = 1, 2, 3)
    boundary_ok = True
    boundary_checks = 0
    for M in (Fraction(1), Fraction(2), Fraction(3)):
        for j_a in range(1, 20):
            a = M * Fraction(j_a, 40)
            x = a + Fraction(2) * a * a / M
            if x >= M:
                continue
            B = M + Fraction(2) * x + Fraction(2) * a
            if M * x * x != a * a * B:
                boundary_ok = False
            if det_exact(hermite_matrix(M, a, x)) != 0:
                boundary_ok = False
            for k in range(0, 41):
                u = M * Fraction(k, 40)
                sp = (u - x) ** 2 * (M - u)
                sn = (u - a) ** 2 * (B + u)
                if sp < 0 or sn < 0:
                    boundary_ok = False
                if (sp == 0) != (u == x or u == M):
                    boundary_ok = False
                if (sn == 0) != (u == a):
                    boundary_ok = False
            boundary_checks += 1
    check("D_ZERO_SINGLETON_SLACK", boundary_ok, f"checks={boundary_checks}")

    # 6. Concrete universal 3-point law witness (M, a, x) = (3, 1, 3/2) beyond gamma_crit
    M, a, x = Fraction(3), Fraction(1), Fraction(3, 2)
    p3 = Fraction(1, 8)
    p1 = (x * (Fraction(1) - p3) + M * p3) / (a + x)
    p2 = (Fraction(1) - p3) - p1
    d = a * p1 + x * p2 + M * p3
    v = a * a * p1 + x * x * p2 + M * M * p3
    gam = (-a) ** 3 * p1 + x ** 3 * p2 + M ** 3 * p3
    c = (M * d - v) / (M - d)
    q1 = (v - d * d) / (M * M - Fraction(2) * M * d + v)
    q2 = Fraction(1) - q1
    gcrit = min(M * (M * M - c * c) * q1, c * (M * M - c * c) * q2)
    D_wit = Fraction(2) * a * a - M * (x - a)
    check(
        "WITNESS_3PT_PRIMAL",
        p1 == Fraction(27, 40)
        and p2 == Fraction(1, 5)
        and p3 == Fraction(1, 8)
        and d == Fraction(27, 20)
        and v == Fraction(9, 4)
        and gam == Fraction(27, 8)
        and gam > gcrit
        and D_wit == Fraction(1, 2) > 0,
        f"gam={gam}, gcrit={gcrit}, D={D_wit}",
    )

    # 7. Exact dual certificates for u^3, u^4, u^5, u^6 on (3, 1, 3/2)
    mat_wit = hermite_matrix(M, a, x)
    pow_ok = True
    pow_evals = 0
    for p in (3, 4, 5, 6):
        rhs = [a ** p, Fraction(p) * a ** (p - 1), x ** p, Fraction(p) * x ** (p - 1), M ** p]
        sol = solve_exact(mat_wit, rhs)
        if sol is None or sol[4] >= 0:
            pow_ok = False
            continue
        lhs = p1 * a ** p + p2 * x ** p + p3 * M ** p
        dual_val = sol[0] + sol[2] * d + sol[3] * v + sol[4] * gam
        if lhs != dual_val:
            pow_ok = False
        for k in range(0, 61):
            u = M * Fraction(k, 60)
            if eval_psi(sol, u) - u ** p < 0 or eval_psi(sol, -u) - u ** p < 0:
                pow_ok = False
            pow_evals += 1
    check("WITNESS_POW_DUALS", pow_ok, f"evals={pow_evals}")

    # 8. D < 0 smooth Psi_3 identity (g(u)=u^3) + exact rational 4-atom competitor
    Mf, af, xf = Fraction(1), Fraction(3, 10), Fraction(49, 100)
    Df = Fraction(2) * af * af - Mf * (xf - af)
    K3 = (Fraction(4) * af ** 3) / ((af + xf) * Df)
    B3 = K3 * Mf * xf * xf / (af * af)
    psi3_0 = K3 * Mf * xf * xf
    psi3_ok = (
        Df == Fraction(-1, 100)
        and K3 < 0
        and psi3_0 < 0
        and K3 * (Mf + Fraction(2) * xf) == B3 - Fraction(2) * af * (K3 - Fraction(2))
    )
    comp_ok, gain, y_val, p0_val = check_primal_competitor(corrupt_moment=neg_mode)
    check(
        "D_NEG_SMOOTH_AND_RIVAL",
        psi3_ok and comp_ok,
        f"D={Df}, psi3_0={psi3_0}, gain={gain}, y={y_val}, p0={p0_val}",
    )

    # 9. Exact dual hinge failure check at (1, 3/10, 49/100), s = 1/2
    matf = hermite_matrix(Mf, af, xf)
    sf = Fraction(1, 2)
    rhsf = [g_hinge2(af, sf), dg_hinge2(af, sf), g_hinge2(xf, sf), dg_hinge2(xf, sf), g_hinge2(Mf, sf)]
    solf = solve_exact(matf, rhsf)
    fail_hm = eval_psi(solf, -Mf) - g_hinge2(Mf, sf)
    check(
        "BOUNDARY_FAILURE_WITNESS",
        solf[4] > 0 and fail_hm == Fraction(-110333, 3468),
        f"a3={solf[4]}, H-(-M)={fail_hm}",
    )

    if neg_mode:
        print(f"NEG_MODE_COMP_OK={comp_ok}")
        return 0 if comp_ok else 1

    print(f"DET_CHECKS={det_checks}")
    print(f"PHI_EVALS={phi_checks}")
    print(f"CASE2_CHECKS={case2_checks}")
    print(f"CASE3_CHECKS={case3_checks}")
    print(f"BOUNDARY_CHECKS={boundary_checks}")
    print(f"POW_EVALS={pow_evals}")
    print(f"RIVAL_GAIN={gain} Y={y_val} P0={p0_val}")
    print(f"PSI3_ZERO={psi3_0}")
    print(f"SUMMARY={passed}/{total}")
    return 0 if passed == total else 1


if __name__ == "__main__":
    neg = "--negative" in sys.argv
    sys.exit(run_all(neg_mode=neg))
