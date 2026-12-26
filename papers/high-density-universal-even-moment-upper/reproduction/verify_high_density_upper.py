from fractions import Fraction
import sys


def q_poly(u, a, b, n):
    """Weighted complete homogeneous polynomial Q_{n-3}(u; a, b) = sum_{i+j+l=n-3} (i+1) a^i b^j u^l."""
    deg = n - 3
    total = Fraction(0)
    for i in range(deg + 1):
        for j in range(deg - i + 1):
            ell = deg - i - j
            total += (i + 1) * (a ** i) * (b ** j) * (u ** ell)
    return total


def dual_coeffs(a, b, k):
    """Unique (c0, c1, c2) such that u^(2k) - c0 - c1*u - c2*u^2 vanishes at b and doubly at a."""
    n = 2 * k
    c2 = (b ** n - a ** n - n * (a ** (n - 1)) * (b - a)) / ((b - a) ** 2)
    c1 = n * (a ** (n - 1)) - 2 * c2 * a
    c0 = (a ** n) - c1 * a - c2 * (a ** 2)
    return c0, c1, c2


def verify_case(L, M, d, v, k_values, negative_mode=False):
    errors = []
    d_harm = (2 * L * M) / (L + M)
    if not (0 < L < M and L <= d < d_harm):
        errors.append("inadmissible (L, M, d) for high-density regime")
        return None, errors

    v_sat = (L * L * d) / (2 * L - d)
    v_L = d * (L + M) - L * M
    v_R = (M * M * d) / (2 * M - d)
    v_hi = d * (L + M) / 2
    if not (v_sat <= v_L < v_R < v_hi):
        errors.append("threshold ordering v_sat <= v_L < v_R < v_hi failed")
    if not (v_sat <= v <= v_hi):
        errors.append("v out of [v_sat, v_hi]")
        return None, errors

    if v <= v_L:
        phase = "P1"
        p_L = d / (2 * L)
        qp = 1 - p_L
        b = (v_hi - v) / (M * qp - d / 2)
        p_M = (d / 2 - b * qp) / (M - b)
        p_b = (M * qp - d / 2) / (M - b)
        supp = [(-L, p_L), (b, p_b), (M, p_M)]
        m0 = sum(p for _, p in supp)
        m1 = sum(x * p for x, p in supp)
        ma = sum(abs(x) * p for x, p in supp)
        m2 = sum(x * x * p for x, p in supp)
        if any(p < 0 for _, p in supp) or m0 != 1 or m1 != 0 or ma != d or m2 != v:
            errors.append("P1 primal feasibility failed")
        results = {}
        for k in k_values:
            n = 2 * k
            c0, c1p, c2 = dual_coeffs(b, M, k)
            hp_L = (L ** n) - c0 - c1p * L - c2 * (L ** 2)
            c1m = c1p + hp_L / L
            if negative_mode and k == k_values[0]:
                c0 -= Fraction(1, 1000)
            primal = sum((x ** n) * p for x, p in supp)
            dual = c0 + (d / 2) * (c1m + c1p) + c2 * v
            if primal != dual:
                errors.append(f"P1 primal!=dual at k={k}")
            # Concavity check on [0, L]: h_-''(L) < 0 and h_-'(L) >= 0
            hm_pp_L = n * (n - 1) * (L ** (n - 2)) - 2 * c2
            hm_p_L = n * (L ** (n - 1)) - c1m - 2 * c2 * L
            if hm_pp_L >= 0:
                errors.append(f"P1 concavity h_-''(L) >= 0 at k={k}")
            if hm_p_L < 0:
                errors.append(f"P1 slope h_-'(L) < 0 at k={k}")
            for u in [Fraction(0), b / 2, b, (b + M) / 2, M]:
                lhs = (u ** n) - c0 - c1p * u - c2 * (u ** 2)
                rhs = ((u - b) ** 2) * (u - M) * q_poly(u, b, M, n)
                if not negative_mode and lhs != rhs:
                    errors.append(f"P1 h_+ factorization failed at k={k}, u={u}")
                if lhs > 0:
                    errors.append(f"P1 h_+ > 0 at k={k}, u={u}")
            for u in [Fraction(0), L / 3, (2 * L) / 3, L]:
                hm = (u ** n) - c0 - c1m * u - c2 * (u ** 2)
                if hm > 0:
                    errors.append(f"P1 h_- > 0 at k={k}, u={u}")
                if u == L and hm != 0:
                    errors.append(f"P1 h_-(L) != 0 at k={k}")
            results[k] = primal
        return (phase, b, results), errors

    if v <= v_R:
        phase = "P2"
        a = (d * M - v) / (M - d)
        p_neg = d / (2 * a)
        p_M = (v - d * a) / (M * (M - a))
        p_a = 1 - p_neg - p_M
        supp = [(-a, p_neg), (a, p_a), (M, p_M)]
        m0 = sum(p for _, p in supp)
        m1 = sum(x * p for x, p in supp)
        ma = sum(abs(x) * p for x, p in supp)
        m2 = sum(x * x * p for x, p in supp)
        if any(p < 0 for _, p in supp) or m0 != 1 or m1 != 0 or ma != d or m2 != v:
            errors.append("P2 primal feasibility failed")
        results = {}
        for k in k_values:
            n = 2 * k
            c0, c1, c2 = dual_coeffs(a, M, k)
            if negative_mode and k == k_values[0]:
                c0 -= Fraction(1, 1000)
            primal = sum((x ** n) * p for x, p in supp)
            dual = c0 + c1 * d + c2 * v
            if primal != dual:
                errors.append(f"P2 primal!=dual at k={k}")
            for u in [Fraction(0), a / 2, a, L, (L + M) / 2, M]:
                lhs = (u ** n) - c0 - c1 * u - c2 * (u ** 2)
                rhs = ((u - a) ** 2) * (u - M) * q_poly(u, a, M, n)
                if not negative_mode and lhs != rhs:
                    errors.append(f"P2 factorization failed at k={k}, u={u}")
                if lhs > 0:
                    errors.append(f"P2 slack > 0 at k={k}, u={u}")
            results[k] = primal
        return (phase, a, results), errors

    phase = "P3"
    p_M = d / (2 * M)
    q = 1 - p_M
    a = (v_hi - v) / (L * q - d / 2)
    p_L = (d / 2 - a * q) / (L - a)
    p_a = (L * q - d / 2) / (L - a)
    supp = [(-L, p_L), (-a, p_a), (M, p_M)]
    m0 = sum(p for _, p in supp)
    m1 = sum(x * p for x, p in supp)
    ma = sum(abs(x) * p for x, p in supp)
    m2 = sum(x * x * p for x, p in supp)
    if any(p < 0 for _, p in supp) or m0 != 1 or m1 != 0 or ma != d or m2 != v:
        errors.append("P3 primal feasibility failed")
    results = {}
    for k in k_values:
        n = 2 * k
        c0, c1m, c2 = dual_coeffs(a, L, k)
        h_minus_M = (M ** n) - c0 - c1m * M - c2 * (M ** 2)
        c1p = c1m + h_minus_M / M
        if negative_mode and k == k_values[0]:
            c0 -= Fraction(1, 1000)
        primal = sum((x ** n) * p for x, p in supp)
        dual = c0 + (d / 2) * (c1m + c1p) + c2 * v
        if primal != dual:
            errors.append(f"P3 primal!=dual at k={k}")
        if h_minus_M <= 0:
            errors.append(f"P3 h_minus(M) <= 0 at k={k}")
        h_pp_L = n * (n - 1) * (L ** (n - 2)) - 2 * c2
        if h_pp_L <= 0:
            errors.append(f"P3 convexity h_+''(L) <= 0 at k={k}")
        for u in [Fraction(0), a, L]:
            lhs = (u ** n) - c0 - c1m * u - c2 * (u ** 2)
            rhs = ((u - a) ** 2) * (u - L) * q_poly(u, a, L, n)
            if not negative_mode and lhs != rhs:
                errors.append(f"P3 h_- factorization failed at k={k}, u={u}")
            if lhs > 0:
                errors.append(f"P3 h_- > 0 at k={k}, u={u}")
        for u in [Fraction(0), L / 2, L, (L + M) / 2, M]:
            hp = (u ** n) - c0 - c1p * u - c2 * (u ** 2)
            if hp > 0:
                errors.append(f"P3 h_+ > 0 at k={k}, u={u}")
        results[k] = primal
    return (phase, a, results), errors


def main():
    negative_mode = "--negative" in sys.argv[1:]
    k_values = (2, 3, 4, 5)
    # L=2, M=6, d=5/2: v_sat=20/3, v_L=8, v_R=180/19, v_hi=10
    cases = [
        ("H1", Fraction(2), Fraction(6), Fraction(5, 2), Fraction(20, 3)),
        ("H2", Fraction(2), Fraction(6), Fraction(5, 2), Fraction(7)),
        ("H3", Fraction(2), Fraction(6), Fraction(5, 2), Fraction(15, 2)),
        ("H4", Fraction(2), Fraction(6), Fraction(5, 2), Fraction(8)),
        ("H5", Fraction(2), Fraction(6), Fraction(5, 2), Fraction(9)),
        ("H6", Fraction(2), Fraction(6), Fraction(5, 2), Fraction(180, 19)),
        ("H7", Fraction(2), Fraction(6), Fraction(5, 2), Fraction(97, 10)),
        ("H8", Fraction(2), Fraction(6), Fraction(5, 2), Fraction(10)),
        ("K1", Fraction(3), Fraction(9), Fraction(7, 2), Fraction(14)),
        ("K2", Fraction(2), Fraction(6), Fraction(2), Fraction(4)),
    ]

    all_errors = []
    out_lines = []
    out_lines.append("HIGH_DENSITY_UNIVERSAL_UPPER_VERIFICATION")
    out_lines.append("k_values=" + ",".join(str(k) for k in k_values))
    for label, L, M, d, v in cases:
        res, errs = verify_case(L, M, d, v, k_values, negative_mode=negative_mode)
        all_errors.extend([f"{label}: {e}" for e in errs])
        if res is not None:
            phase, param, vals = res
            out_lines.append(
                f"{label} ({phase}): L={L} M={M} d={d} v={v} param={param} "
                f"K4={vals[2]} K6={vals[3]} K8={vals[4]} K10={vals[5]}"
            )

    # Check exact C0 continuity at v_L = 8 and v_R = 180/19 for (2, 6, 5/2)
    h4_res, _ = verify_case(Fraction(2), Fraction(6), Fraction(5, 2), Fraction(8), k_values, negative_mode=negative_mode)
    if h4_res is not None:
        _, _, h4_vals = h4_res
        for k in k_values:
            p2_at_vL = (Fraction(5, 8) + Fraction(1, 4)) * (Fraction(2) ** (2 * k)) + Fraction(1, 8) * (Fraction(6) ** (2 * k))
            if h4_vals[k] != p2_at_vL:
                all_errors.append(f"C0 continuity failed at v_L=8, k={k}")
    h6_res, _ = verify_case(Fraction(2), Fraction(6), Fraction(5, 2), Fraction(180, 19), k_values, negative_mode=negative_mode)
    if h6_res is not None:
        _, _, h6_vals = h6_res
        a_R = Fraction(30, 19)
        for k in k_values:
            p3_at_vR = Fraction(19, 24) * (a_R ** (2 * k)) + Fraction(5, 24) * (Fraction(6) ** (2 * k))
            if h6_vals[k] != p3_at_vR:
                all_errors.append(f"C0 continuity failed at v_R=180/19, k={k}")

    out_lines.append(f"TOTAL_ERRORS={len(all_errors)}")
    if all_errors:
        out_lines.append("STATUS=FAIL")
        for err in all_errors:
            out_lines.append("ERROR: " + err)
        sys.stdout.write("\n".join(out_lines) + "\n")
        return 1

    out_lines.append("STATUS=PASS")
    sys.stdout.write("\n".join(out_lines) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
