from fractions import Fraction
import sys


def exact_poly_diff_pos(u, r, k):
    """Exact factorization of u^(2k-1) - (2k-1) r^(2k-2) u + (2k-2) r^(2k-1)."""
    lhs = u ** (2 * k - 1) - (2 * k - 1) * (r ** (2 * k - 2)) * u + (2 * k - 2) * (r ** (2 * k - 1))
    quot = Fraction(0)
    for j in range(2 * k - 2):
        quot += (2 * k - 2 - j) * (r ** (2 * k - 3 - j)) * (u ** j)
    rhs = (u - r) * (u - r) * quot
    return lhs, rhs


def verify_case(L, M, d, v, k_values, negative_mode=False):
    errors = []
    d_harm = (2 * L * M) / (L + M)
    v_hi = d * (L + M) / 2
    if not (0 < L < M and 0 < d < d_harm):
        errors.append("inadmissible (L, M, d)")
        return None, errors

    if d < L:
        v_min = d * d
    else:
        v_min = (L * L * d) / (2 * L - d)
        gap = v_min - d * d
        expected_gap = d * (d - L) * (d - L) / (2 * L - d)
        if gap != expected_gap or gap < 0:
            errors.append("high-density variance gap identity failed")

    if not (v_min <= v <= v_hi):
        errors.append("variance out of feasible range")
        return None, errors

    if v <= L * d:
        mode = "sym"
        b = v / d
        if not (d <= b <= L):
            errors.append("b out of [d, L]")
        supp = [(-b, d / (2 * b)), (Fraction(0), 1 - d / b), (b, d / (2 * b))]
        m0 = sum(p for _, p in supp)
        m1 = sum(x * p for x, p in supp)
        ma = sum(abs(x) * p for x, p in supp)
        m2 = sum(x * x * p for x, p in supp)
        if any(p < 0 for _, p in supp) or m0 != 1 or m1 != 0 or ma != d or m2 != v:
            errors.append("sym primal feasibility failed")
        results = {}
        for k in k_values:
            c2 = (2 * k - 1) * (b ** (2 * k - 2))
            c1 = -(2 * k - 2) * (b ** (2 * k - 1))
            if negative_mode and k == k_values[0]:
                c1 += Fraction(1, 1000)
            primal = sum((x ** (2 * k)) * p for x, p in supp)
            dual = c2 * v + c1 * d
            closed = (v ** (2 * k - 1)) / (d ** (2 * k - 2))
            if primal != dual or primal != closed:
                errors.append(f"sym dual/closed mismatch at k={k}")
            for u in [Fraction(0), b / 2, b, L, M]:
                lhs, rhs = exact_poly_diff_pos(u, b, k)
                slack = u * lhs
                if lhs != rhs or slack < 0:
                    errors.append(f"sym factorization/sign failed at k={k}, u={u}")
                if u in (Fraction(0), b) and slack != 0:
                    errors.append(f"sym zero contact failed at k={k}, u={u}")
                if u not in (Fraction(0), b) and slack <= 0:
                    errors.append(f"sym strict positivity failed at k={k}, u={u}")
            results[k] = primal
        return (mode, b, results), errors

    mode = "pin"
    r = (2 * v) / d - L
    if not (L <= r <= M):
        errors.append("r out of [L, M]")
    p_neg = d / (2 * L)
    p_pos = d / (2 * r)
    p0 = 1 - p_neg - p_pos
    supp = [(-L, p_neg), (Fraction(0), p0), (r, p_pos)]
    m0 = sum(p for _, p in supp)
    m1 = sum(x * p for x, p in supp)
    ma = sum(abs(x) * p for x, p in supp)
    m2 = sum(x * x * p for x, p in supp)
    if any(p < 0 for _, p in supp) or m0 != 1 or m1 != 0 or ma != d or m2 != v:
        errors.append("pin primal feasibility failed")
    results = {}
    for k in k_values:
        c2 = (2 * k - 1) * (r ** (2 * k - 2))
        c1p = -(2 * k - 2) * (r ** (2 * k - 1))
        c1m = (L ** (2 * k - 1)) - c2 * L
        if negative_mode and k == k_values[0]:
            c1m += Fraction(1, 1000)
        primal = sum((x ** (2 * k)) * p for x, p in supp)
        dual = c2 * v + (d / 2) * (c1m + c1p)
        closed = (d / 2) * (L ** (2 * k - 1) + r ** (2 * k - 1))
        if primal != dual or primal != closed:
            errors.append(f"pin dual/closed mismatch at k={k}")
        for u in [Fraction(0), r / 3, r, M]:
            lhs, rhs = exact_poly_diff_pos(u, r, k)
            slack_pos = u * lhs
            if lhs != rhs or slack_pos < 0:
                errors.append(f"pin positive slack failed at k={k}, u={u}")
            if u in (Fraction(0), r) and slack_pos != 0:
                errors.append(f"pin positive contact failed at k={k}, u={u}")
            if u not in (Fraction(0), r) and slack_pos <= 0:
                errors.append(f"pin positive strictness failed at k={k}, u={u}")
        for u in [Fraction(0), L / 4, L / 2, (3 * L) / 4, L]:
            slack_neg = u * (u ** (2 * k - 1) - c2 * u - c1m)
            geom_sum = sum((L ** (2 * k - 2 - j)) * (u ** j) for j in range(2 * k - 1))
            rhs_neg = u * (L - u) * (c2 - geom_sum)
            if slack_neg != rhs_neg or slack_neg < 0:
                errors.append(f"pin negative slack identity failed at k={k}, u={u}")
            if u in (Fraction(0), L) and slack_neg != 0:
                errors.append(f"pin negative contact failed at k={k}, u={u}")
            if u not in (Fraction(0), L) and slack_neg <= 0:
                errors.append(f"pin negative strictness failed at k={k}, u={u}")
        results[k] = primal
    return (mode, r, results), errors


def verify_phase_transition(L, d, k_values):
    errors = []
    v0 = L * d
    for k in k_values:
        val_l = (v0 ** (2 * k - 1)) / (d ** (2 * k - 2))
        val_r = (d / 2) * (L ** (2 * k - 1) + (2 * v0 / d - L) ** (2 * k - 1))
        d1_l = (2 * k - 1) * ((v0 / d) ** (2 * k - 2))
        d1_r = (2 * k - 1) * ((2 * v0 / d - L) ** (2 * k - 2))
        d2_l = (2 * k - 1) * (2 * k - 2) * (L ** (2 * k - 3)) / d
        d2_r = 2 * (2 * k - 1) * (2 * k - 2) * (L ** (2 * k - 3)) / d
        if val_l != val_r or d1_l != d1_r or d2_r != 2 * d2_l:
            errors.append(f"C1 curvature-doubling failed at k={k}")
        # Verify exact secant limit ratio at small step h
        h = Fraction(1, 10000)
        f_l = lambda vv: (vv ** (2 * k - 1)) / (d ** (2 * k - 2))
        f_r = lambda vv: (d / 2) * (L ** (2 * k - 1) + (2 * vv / d - L) ** (2 * k - 1))
        sec_l = (f_l(v0) - f_l(v0 - h)) / h
        sec_r = (f_r(v0 + h) - f_r(v0)) / h
        if not (sec_l < d1_l < sec_r):
            errors.append(f"convexity secant check failed at k={k}")
    return errors


def main():
    negative_mode = "--negative" in sys.argv[1:]
    k_values = (2, 3, 4, 5)
    cases = [
        ("A1", Fraction(2), Fraction(5), Fraction(1), Fraction(1)),
        ("A2", Fraction(2), Fraction(5), Fraction(1), Fraction(3, 2)),
        ("A3", Fraction(2), Fraction(5), Fraction(1), Fraction(2)),
        ("A4", Fraction(2), Fraction(5), Fraction(1), Fraction(5, 2)),
        ("A5", Fraction(2), Fraction(5), Fraction(1), Fraction(7, 2)),
        ("B1", Fraction(2), Fraction(6), Fraction(5, 2), Fraction(20, 3)),
        ("B2", Fraction(2), Fraction(6), Fraction(5, 2), Fraction(8)),
        ("B3", Fraction(2), Fraction(6), Fraction(5, 2), Fraction(10)),
        ("C1", Fraction(3, 2), Fraction(4), Fraction(3, 2), Fraction(9, 4)),
        ("C2", Fraction(3, 2), Fraction(4), Fraction(3, 2), Fraction(33, 8)),
    ]

    all_errors = []
    out_lines = []
    out_lines.append("UNIVERSAL_EVEN_LOWER_VERIFICATION")
    out_lines.append("k_values=" + ",".join(str(k) for k in k_values))
    for label, L, M, d, v in cases:
        res, errs = verify_case(L, M, d, v, k_values, negative_mode=negative_mode)
        all_errors.extend([f"{label}: {e}" for e in errs])
        if res is not None:
            mode, param, vals = res
            out_lines.append(
                f"{label} ({mode}): L={L} M={M} d={d} v={v} param={param} "
                f"K4={vals[2]} K6={vals[3]} K8={vals[4]} K10={vals[5]}"
            )

    pt_errors = []
    for L, d in [(Fraction(2), Fraction(1)), (Fraction(3, 2), Fraction(3, 4)), (Fraction(3), Fraction(2))]:
        pt_errors.extend(verify_phase_transition(L, d, k_values))
    all_errors.extend(pt_errors)
    out_lines.append(f"PHASE_TRANSITION_ERRORS={len(pt_errors)}")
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
