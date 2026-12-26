import sys
from fractions import Fraction


def mul_poly(p, q):
    res = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return res


def eval_poly(coeffs, u):
    val = Fraction(0)
    pw = Fraction(1)
    for c in coeffs:
        val += c * pw
        pw *= u
    return val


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

    # Witness grid including non-unit scales M = 1, 2, 3, 5/2 and the triple junction (2M/3, M^2/2)
    witnesses = (
        (Fraction(1), Fraction(1, 2), Fraction(3, 8)),
        (Fraction(1), Fraction(2, 3), Fraction(1, 2)),
        (Fraction(2), Fraction(4, 5), Fraction(1)),
        (Fraction(3), Fraction(2), Fraction(9, 2)),
        (Fraction(5, 2), Fraction(1), Fraction(3, 2)),
        (Fraction(4), Fraction(3), Fraction(10)),
    )

    # 1. Exact minimum dual slack S_min(u) = u(u-b)^2(u+2b) = u^4 - 3b^2 u^2 + 2b^3 u
    min_ok = True
    min_evals = 0
    for M, d, v in witnesses:
        b = v / d
        qb = (d * d) / v
        q0 = Fraction(1) - qb
        if not (Fraction(0) < d < M and d * d < v < M * d and Fraction(0) < b < M and Fraction(0) < qb < 1 and Fraction(0) < q0 < 1):
            min_ok = False
        p_neg = qb / 2
        p_pos = qb / 2
        if p_neg + q0 + p_pos != 1 or (-b) * p_neg + b * p_pos != 0:
            min_ok = False
        if b * p_neg + b * p_pos != d or b * b * (p_neg + p_pos) != v:
            min_ok = False
        kmin_primal = (b ** 4) * qb
        kmin_formula = (v ** 3) / (d * d)
        smin = mul_poly(mul_poly([Fraction(0), Fraction(1)], [b * b, -2 * b, Fraction(1)]), [2 * b, Fraction(1)])
        if smin != [Fraction(0), 2 * b ** 3, -3 * b * b, Fraction(0), Fraction(1)]:
            min_ok = False
        kmin_dual = -(smin[0] + smin[1] * d + smin[2] * v)
        if kmin_primal != kmin_formula or kmin_dual != kmin_formula:
            min_ok = False
        for k in range(0, 41):
            u = M * Fraction(k, 40)
            sv = eval_poly(smin, u)
            if sv < 0:
                min_ok = False
            if (sv == 0) != (u == 0 or u == b):
                min_ok = False
            min_evals += 1
    check("MIN_DUAL_AND_UNIQUENESS", min_ok, f"evals={min_evals}")

    # 2. Exact maximum dual slack S_max(u) = (M-u)(u-c)^2(u+M+2c)
    max_ok = True
    max_evals = 0
    for M, d, v in witnesses:
        c = (M * d - v) / (M - d)
        denom = M * M - 2 * M * d + v
        qM = (v - d * d) / denom
        qc = ((M - d) ** 2) / denom
        if not (Fraction(0) < c < M and qM > 0 and qc > 0 and qM + qc == 1):
            max_ok = False
        if c * qc + M * qM != d or c * c * qc + M * M * qM != v:
            max_ok = False
        kmax_primal = (M ** 4) * qM + (c ** 4) * qc
        kmax_var = v * v + ((M + c) ** 2) * (v - d * d)
        r = M + 2 * c
        smax = mul_poly(mul_poly([M, -Fraction(1)], [c * c, -2 * c, Fraction(1)]), [r, Fraction(1)])
        if smax[3] != 0 or smax[4] != -1:
            max_ok = False
        kmax_dual = smax[0] + smax[1] * d + smax[2] * v
        if kmax_primal != kmax_var or kmax_dual != kmax_primal:
            max_ok = False
        for k in range(0, 41):
            u = M * Fraction(k, 40)
            sv = eval_poly(smax, u)
            if sv < 0:
                max_ok = False
            if (sv == 0) != (u == c or u == M):
                max_ok = False
            max_evals += 1
    check("MAX_DUAL_EXACT", max_ok, f"evals={max_evals}")

    # 3. Exact kurtosis gap factorization and (M+c)*d - v == M*c identity
    gap_ok = True
    gap_checks = 0
    for M, d, v in witnesses:
        c = (M * d - v) / (M - d)
        kurt_min = v / (d * d)
        kurt_max = Fraction(1) + ((M + c) ** 2) * (v - d * d) / (v * v)
        gap_direct = kurt_max - kurt_min
        gap_factor = (M * c * (v - d * d) * ((M + c) * d + v)) / (d * d * v * v)
        if (M + c) * d - v != M * c:
            gap_ok = False
        if gap_direct != gap_factor or gap_direct <= 0:
            gap_ok = False
        gap_checks += 1
    check("KURT_GAP_FACTORIZATION", gap_ok, f"checks={gap_checks}")

    # 4. Exact skewness attainment interval [-gamma_crit, +gamma_crit] for kappa_max
    skew_ok = True
    skew_checks = 0
    for M, d, v in witnesses:
        c = (M * d - v) / (M - d)
        denom = M * M - 2 * M * d + v
        qM = (v - d * d) / denom
        qc = ((M - d) ** 2) / denom
        kmax = (M ** 4) * qM + (c ** 4) * qc
        gcrit = min(M * (M * M - c * c) * qM, c * (M * M - c * c) * qc)
        for sign in (-1, 0, 1):
            if sign == 0:
                pM_p = qM / 2
                pM_n = qM / 2
                pc_p = qc / 2
                pc_n = qc / 2
            elif M * qM <= c * qc:
                if sign == 1:
                    pM_p, pM_n = qM, Fraction(0)
                    pc_p = (qc - M * qM / c) / 2
                    pc_n = (qc + M * qM / c) / 2
                else:
                    pM_p, pM_n = Fraction(0), qM
                    pc_p = (qc + M * qM / c) / 2
                    pc_n = (qc - M * qM / c) / 2
            else:
                if sign == 1:
                    pc_p, pc_n = Fraction(0), qc
                    pM_p = (qM + c * qc / M) / 2
                    pM_n = (qM - c * qc / M) / 2
                else:
                    pc_p, pc_n = qc, Fraction(0)
                    pM_p = (qM - c * qc / M) / 2
                    pM_n = (qM + c * qc / M) / 2
            if pM_p < 0 or pM_n < 0 or pc_p < 0 or pc_n < 0:
                skew_ok = False
            if pM_p + pM_n + pc_p + pc_n != 1:
                skew_ok = False
            if M * (pM_p - pM_n) + c * (pc_p - pc_n) != 0:
                skew_ok = False
            if M * (pM_p + pM_n) + c * (pc_p + pc_n) != d:
                skew_ok = False
            if M * M * (pM_p + pM_n) + c * c * (pc_p + pc_n) != v:
                skew_ok = False
            if (M ** 4) * (pM_p + pM_n) + (c ** 4) * (pc_p + pc_n) != kmax:
                skew_ok = False
            gam = (M ** 3) * (pM_p - pM_n) + (c ** 3) * (pc_p - pc_n)
            if gam != sign * gcrit:
                skew_ok = False
            skew_checks += 1
    check("SKEW_INTERVAL_ATTAINMENT", skew_ok, f"checks={skew_checks}")

    # 5. Exact non-unit scaling homogeneity (M=1 vs M=3 triple junction)
    M1, d1, v1 = Fraction(1), Fraction(2, 3), Fraction(1, 2)
    M3, d3, v3 = Fraction(3), Fraction(2), Fraction(9, 2)
    kmin1, kmin3 = (v1 ** 3) / (d1 * d1), (v3 ** 3) / (d3 * d3)
    c1, c3 = (M1 * d1 - v1) / (M1 - d1), (M3 * d3 - v3) / (M3 - d3)
    kmax1 = v1 * v1 + ((M1 + c1) ** 2) * (v1 - d1 * d1)
    kmax3 = v3 * v3 + ((M3 + c3) ** 2) * (v3 - d3 * d3)
    scale_ok = (
        kmin1 == Fraction(9, 32)
        and kmax1 == Fraction(3, 8)
        and kmin3 == Fraction(81) * kmin1
        and kmax3 == Fraction(81) * kmax1
        and (kmin1 / (v1 * v1)) == Fraction(9, 8) == (kmin3 / (v3 * v3))
        and (kmax1 / (v1 * v1)) == Fraction(3, 2) == (kmax3 / (v3 * v3))
    )
    check("TRIPLE_JUNCTION_SCALING", scale_ok, f"kmin1={kmin1}, kmax1={kmax1}, kmin3={kmin3}, kmax3={kmax3}")

    # 6. Negative control: corrupt the fourth-moment target beyond kappa_max
    if neg_mode:
        print("NEG_MODE_CORRUPTED_TARGET=True (expected fail: 100/99 * kmax1 > kmax1)")
        check("NEG_CONTROL_UPPER_VIOLATION", Fraction(100, 99) * kmax1 <= kmax1, "exceeds kappa_max")
        return 1

    print(f"MIN_EVALS={min_evals}")
    print(f"MAX_EVALS={max_evals}")
    print(f"GAP_CHECKS={gap_checks}")
    print(f"SKEW_CHECKS={skew_checks}")
    print(f"TRIPLE_JUNCTION_M1=KURT:[{kmin1/(v1*v1)},{kmax1/(v1*v1)}]_GAP={((kmax1-kmin1)/(v1*v1))}")
    print(f"TRIPLE_JUNCTION_M3=KMIN:{kmin3}_KMAX:{kmax3}")
    print(f"SUMMARY={passed}/{total}")
    return 0 if passed == total else 1


if __name__ == "__main__":
    neg = "--negative" in sys.argv
    sys.exit(run_all(neg_mode=neg))
