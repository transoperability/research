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
    if a == b:
        return None
    c2 = (b ** n - a ** n - n * (a ** (n - 1)) * (b - a)) / ((b - a) ** 2)
    c1 = n * (a ** (n - 1)) - 2 * c2 * a
    c0 = (a ** n) - c1 * a - c2 * (a ** 2)
    return c0, c1, c2


def verify_case(L, M, d, v, k_values, negative_mode=False):
    errors = []
    if not (0 < d < L < M):
        errors.append("inadmissible (L, M, d)")
        return None, errors
    v_min = d * d
    v_R = (M * M * d) / (2 * M - d)
    v_hi = d * (L + M) / 2
    if not (v_min <= v <= v_hi):
        errors.append("v out of [d^2, v_hi]")
        return None, errors

    if v <= v_R:
        mode = "int"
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
            errors.append("int primal feasibility failed")
        results = {}
        for k in k_values:
            n = 2 * k
            c0, c1, c2 = dual_coeffs(a, M, k)
            if negative_mode and k == k_values[0]:
                c0 -= Fraction(1, 1000)
            primal = sum((x ** n) * p for x, p in supp)
            dual = c0 + c1 * d + c2 * v
            if primal != dual:
                errors.append(f"int primal!=dual at k={k}")
            for u in [Fraction(0), a / 2, a, (a + L) / 2, L, (L + M) / 2, M]:
                lhs = (u ** n) - c0 - c1 * u - c2 * (u ** 2)
                rhs = ((u - a) ** 2) * (u - M) * q_poly(u, a, M, n)
                if not negative_mode and lhs != rhs:
                    errors.append(f"int factorization failed at k={k}, u={u}")
                if lhs > 0:
                    errors.append(f"int slack > 0 at k={k}, u={u}")
                if u in (a, M) and lhs != 0:
                    errors.append(f"int contact failed at k={k}, u={u}")
                if u not in (a, M) and lhs >= 0:
                    errors.append(f"int strictness failed at k={k}, u={u}")
            results[k] = primal
        return (mode, a, results), errors

    mode = "pin"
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
        errors.append("pin primal feasibility failed")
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
            errors.append(f"pin primal!=dual at k={k}")
        if h_minus_M <= 0:
            errors.append(f"pin h_minus(M) <= 0 at k={k}")
        h_pp_L = n * (n - 1) * (L ** (n - 2)) - 2 * c2
        if h_pp_L <= 0:
            errors.append(f"pin convexity h_+''(L) <= 0 at k={k}")
        for u in [Fraction(0), a / 2, a, (a + L) / 2, L]:
            lhs = (u ** n) - c0 - c1m * u - c2 * (u ** 2)
            rhs = ((u - a) ** 2) * (u - L) * q_poly(u, a, L, n)
            if not negative_mode and lhs != rhs:
                errors.append(f"pin h_- factorization failed at k={k}, u={u}")
            if lhs > 0:
                errors.append(f"pin h_- > 0 at k={k}, u={u}")
            if u in (a, L) and lhs != 0:
                errors.append(f"pin h_- contact failed at k={k}, u={u}")
            if u not in (a, L) and lhs >= 0:
                errors.append(f"pin h_- strictness failed at k={k}, u={u}")
        for u in [Fraction(0), L / 2, L, (L + M) / 2, M]:
            hp = (u ** n) - c0 - c1p * u - c2 * (u ** 2)
            if hp > 0:
                errors.append(f"pin h_+ > 0 at k={k}, u={u}")
            if u == M and hp != 0:
                errors.append(f"pin h_+(M) != 0 at k={k}")
            if u == 0 and a == 0 and hp != 0:
                errors.append(f"pin h_+(0) != 0 at a=0, k={k}")
            if (u != M and not (u == 0 and a == 0)) and hp >= 0:
                errors.append(f"pin h_+ strictness failed at k={k}, u={u}")
        results[k] = primal
    return (mode, a, results), errors


def main():
    negative_mode = "--negative" in sys.argv[1:]
    k_values = (2, 3, 4, 5)
    cases = [
        ("U1", Fraction(2), Fraction(5), Fraction(1), Fraction(1)),
        ("U2", Fraction(2), Fraction(5), Fraction(1), Fraction(3, 2)),
        ("U3", Fraction(2), Fraction(5), Fraction(1), Fraction(2)),
        ("U4", Fraction(2), Fraction(5), Fraction(1), Fraction(5, 2)),
        ("U5", Fraction(2), Fraction(5), Fraction(1), Fraction(25, 9)),
        ("U6", Fraction(2), Fraction(5), Fraction(1), Fraction(3)),
        ("U7", Fraction(2), Fraction(5), Fraction(1), Fraction(13, 4)),
        ("U8", Fraction(2), Fraction(5), Fraction(1), Fraction(7, 2)),
        ("V1", Fraction(3), Fraction(7), Fraction(3, 2), Fraction(49, 10)),
        ("V2", Fraction(3), Fraction(7), Fraction(3, 2), Fraction(6)),
    ]

    all_errors = []
    out_lines = []
    out_lines.append("UNIVERSAL_EVEN_UPPER_VERIFICATION")
    out_lines.append("k_values=" + ",".join(str(k) for k in k_values))
    for label, L, M, d, v in cases:
        res, errs = verify_case(L, M, d, v, k_values, negative_mode=negative_mode)
        all_errors.extend([f"{label}: {e}" for e in errs])
        if res is not None:
            mode, a_val, vals = res
            out_lines.append(
                f"{label} ({mode}): L={L} M={M} d={d} v={v} a={a_val} "
                f"K4={vals[2]} K6={vals[3]} K8={vals[4]} K10={vals[5]}"
            )

    # Verify k-independent threshold v_R consistency check across (L, M, d)
    # V1 has L=3, M=7, d=3/2: v_R = M^2 d / (2M - d) = 49*(3/2) / (25/2) = 147/25 = 5.88
    # Note: U5 is exact v_R = 25/9 for (2, 5, 1)
    u5_int, errs_u5 = verify_case(Fraction(2), Fraction(5), Fraction(1), Fraction(25, 9), k_values, negative_mode=negative_mode)
    # Compute pinned branch right at v_R manually to confirm C0 continuity
    if u5_int is not None:
        _, a_int, vals_int = u5_int
        a_R = Fraction(5, 9)
        p_M = Fraction(1, 10)
        p_neg = Fraction(9, 10)
        for k in k_values:
            val_pin = p_neg * (a_R ** (2 * k)) + p_M * (Fraction(5) ** (2 * k))
            if vals_int[k] != val_pin:
                all_errors.append(f"C0 continuity failed at v_R, k={k}")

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
