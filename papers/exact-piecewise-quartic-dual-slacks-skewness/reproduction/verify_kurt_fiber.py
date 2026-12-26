import sys
from fractions import Fraction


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
        [Fraction(1), -a, a, a * a, -a ** 3],
        [Fraction(0), Fraction(-1), Fraction(1), Fraction(2) * a, Fraction(-3) * a * a],
        [Fraction(1), x, x, x * x, x ** 3],
        [Fraction(0), Fraction(1), Fraction(1), Fraction(2) * x, Fraction(3) * x * x],
        [Fraction(1), M, M, M * M, M ** 3],
    ]


def eval_psi(coeffs, t):
    a0, a1, b, a2, a3 = coeffs
    at = t if t >= 0 else -t
    return a0 + a1 * t + b * at + a2 * t * t + a3 * t * t * t


def moments(law):
    return (
        sum(p for _, p in law),
        sum(p * t for t, p in law),
        sum(p * (t if t >= 0 else -t) for t, p in law),
        sum(p * t * t for t, p in law),
        sum(p * t * t * t for t, p in law),
    )


def fourth_moment(law):
    return sum(p * (t ** 4) for t, p in law)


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

    # 1. Closed-form quartic slack factorization across D > 0 and D < 0 (including non-unit M)
    triples = (
        (Fraction(1), Fraction(3, 10), Fraction(2, 5)),
        (Fraction(1), Fraction(2, 5), Fraction(3, 5)),
        (Fraction(2), Fraction(1), Fraction(3, 2)),
        (Fraction(3), Fraction(1), Fraction(3, 2)),
        (Fraction(1), Fraction(3, 10), Fraction(49, 100)),
    )
    fac_ok = True
    fac_evals = 0
    for M, a, x in triples:
        D = Fraction(2) * a * a - M * (x - a)
        r = (a * a * (Fraction(2) * M + x + Fraction(3) * a)) / D
        B = (M * x * x * (Fraction(2) * M + x + Fraction(3) * a)) / D
        C = r - M - Fraction(2) * x - Fraction(2) * a
        sol = solve_exact(hermite_matrix(M, a, x), [a ** 4, Fraction(4) * a ** 3, x ** 4, Fraction(4) * x ** 3, M ** 4])
        if sol is None:
            fac_ok = False
            continue
        if sol[0] != a * a * B or sol[0] != r * M * x * x or sol[4] != M + Fraction(2) * x - r:
            fac_ok = False
        qM = -M * M + C * M + B
        qM_rhs = (M * ((a * a + x * x) * (Fraction(2) * M + x + Fraction(3) * a) - Fraction(2) * (M + x + a) * D)) / D
        if qM != qM_rhs:
            fac_ok = False
        if D > 0:
            diff_pos = (a * a + x * x) * (Fraction(2) * M + x + Fraction(3) * a) - Fraction(4) * a * a * (M + x + a)
            factored = (x - a) * ((x + a) * (Fraction(2) * M + x + Fraction(3) * a) - Fraction(2) * a * a)
            if diff_pos != factored or factored <= 0 or B <= 0 or qM <= 0 or r <= 0:
                fac_ok = False
        for k in range(0, 41):
            u = M * Fraction(k, 40)
            sp = eval_psi(sol, u) - u ** 4
            sn = eval_psi(sol, -u) - u ** 4
            fp = (M - u) * ((u - x) ** 2) * (u + r)
            fn = ((u - a) ** 2) * (-u * u + C * u + B)
            if sp != fp or sn != fn:
                fac_ok = False
            if D > 0:
                if sp < 0 or sn < 0:
                    fac_ok = False
                if (sp == 0) != (u == x or u == M) or (sn == 0) != (u == a):
                    fac_ok = False
            fac_evals += 1
    check("QUARTIC_SLACK_FACTORIZATION", fac_ok, f"evals={fac_evals}")

    # 2. Super-critical witness (3, 1, 3/2) primal == dual fourth moment and kurtosis
    M, a, x = Fraction(3), Fraction(1), Fraction(3, 2)
    orig_sup = [(-a, Fraction(27, 40)), (x, Fraction(1, 5)), (M, Fraction(1, 8))]
    mom_sup = moments(orig_sup)
    k4_sup = fourth_moment(orig_sup)
    sol_sup = solve_exact(hermite_matrix(M, a, x), [a ** 4, Fraction(4) * a ** 3, x ** 4, Fraction(4) * x ** 3, M ** 4])
    k4_dual = sol_sup[0] + sol_sup[2] * mom_sup[2] + sol_sup[3] * mom_sup[3] + sol_sup[4] * mom_sup[4]
    check(
        "SUPERCRITICAL_WITNESS_K4",
        mom_sup[0] == 1 and mom_sup[1] == 0 and k4_sup == k4_dual and sol_sup[4] == Fraction(-15),
        f"k4={k4_sup}, dual={k4_dual}, a3={sol_sup[4]}",
    )

    # 3. D = 0 singleton boundary check across M = 1, 2, 3
    d0_ok = True
    d0_checks = 0
    for M0 in (Fraction(1), Fraction(2), Fraction(3)):
        for j in (3, 6, 9, 12):
            a0 = M0 * Fraction(j, 40)
            x0 = a0 + Fraction(2) * a0 * a0 / M0
            B0 = M0 + Fraction(2) * x0 + Fraction(2) * a0
            if M0 * x0 * x0 != a0 * a0 * B0:
                d0_ok = False
            for k in range(0, 21):
                u = M0 * Fraction(k, 20)
                if (u - x0) ** 2 * (M0 - u) < 0 or (u - a0) ** 2 * (B0 + u) < 0:
                    d0_ok = False
            d0_checks += 1
    check("D_ZERO_SINGLETON", d0_ok, f"checks={d0_checks}")

    # 4. D < 0 smooth Psi_4(0) < 0 and exact 4-atom competitor fourth-moment gain
    Mf, af, xf = Fraction(1), Fraction(3, 10), Fraction(49, 100)
    Df = Fraction(2) * af * af - Mf * (xf - af)
    rf = (af * af * (Fraction(2) * Mf + xf + Fraction(3) * af)) / Df
    psi4_0 = rf * Mf * xf * xf

    orig = [(-af, Fraction(69, 100)), (xf, Fraction(103, 510)), (Mf, Fraction(551, 5100))]
    target = moments(orig)
    m, v, gam = target[2] / 2, target[3], target[4]
    b = Fraction(301, 1000)
    vplus = v - m * b
    y = (Mf * vplus - gam - m * b * b) / (Mf * m - vplus)
    p = m / b
    q = (Mf * m - vplus) / (y * (Mf - y))
    r_wt = (vplus - m * y) / (Mf * (Mf - y))
    p0 = Fraction(1) - p - q - r_wt
    rival = [(-b, p), (Fraction(0), p0), (y, q), (Mf, r_wt)]
    k4_orig = fourth_moment(orig)
    k4_rival = fourth_moment(rival)
    gain4 = k4_rival - k4_orig
    if neg_mode:
        target = (target[0], target[1], target[2], target[3], target[4] + Fraction(1, 1000))
    comp_ok = (
        Df == Fraction(-1, 100)
        and psi4_0 < 0
        and moments(rival) == target
        and all(w > 0 for _, w in rival)
        and Fraction(0) < y < Mf
        and k4_orig == Fraction(125270853, 1000000000)
        and k4_rival == Fraction(37507573723287, 298100000000000)
        and gain4 == Fraction(164332443987, 298100000000000)
    )
    check("D_NEG_PSI4_AND_RIVAL_K4", comp_ok, f"psi4_0={psi4_0}, gain4={gain4}")

    if neg_mode:
        print(f"NEG_MODE_COMP_OK={comp_ok}")
        return 0 if comp_ok else 1

    print(f"FAC_EVALS={fac_evals}")
    print(f"K4_SUP={k4_sup} KURT_SUP={k4_sup / (mom_sup[3] * mom_sup[3])}")
    print(f"D0_CHECKS={d0_checks}")
    print(f"PSI4_ZERO={psi4_0}")
    print(f"K4_ORIG={k4_orig} K4_RIVAL={k4_rival} GAIN4={gain4}")
    print(f"SUMMARY={passed}/{total}")
    return 0 if passed == total else 1


if __name__ == "__main__":
    neg = "--negative" in sys.argv
    sys.exit(run_all(neg_mode=neg))
