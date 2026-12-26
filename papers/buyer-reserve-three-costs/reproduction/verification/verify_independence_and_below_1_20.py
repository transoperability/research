"""Pure-integer and Fraction exact verification for Proposition 2 (below A = 1/20)."""

from fractions import Fraction


def fdiv(a, b):
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    if fb.numerator == 0:
        raise ZeroDivisionError("Zero denominator in fdiv")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def frac_iv_Nc_max(x_max, A_max, m_min, rho, lam):
    if x_max <= 0:
        return Fraction(0)
    val = rho - fdiv(lam * m_min, A_max * x_max)
    return val if val > 0 else Fraction(0)


def box_m_bounds(A0, A1, B0, B1, c0, c1):
    m_min = (1 - B1) * (1 - c0) + c0 * (1 - A1)
    if m_min < 0:
        m_min = Fraction(0)
    m_max = (1 - B0) * (1 - c1) + c1 * (1 - A0)
    return m_min, m_max


def bound_N_full_max(y_max, A0, A1, B0, B1, c0, c1, m_min, rho, lam, K_u):
    if y_max <= 0:
        return Fraction(0)
    best = frac_iv_Nc_max(min(y_max, c1), A1, m_min, rho, lam)
    if y_max <= c0:
        return best
    u_lo, u_hi = c0, y_max
    step = fdiv(u_hi - u_lo, K_u)
    bma_max = max(Fraction(0), B1 - A0)
    bma_min = max(Fraction(0), B0 - A1)
    for k in range(K_u):
        ua = u_lo + step * k
        ub = u_lo + step * (k + 1)
        g_max = fdiv(B1 * c1 - bma_min * ua, A0)
        ng_max = frac_iv_Nc_max(g_max, A1, m_min, rho, lam)
        uc_max = max(Fraction(0), ub - c0)
        num_min = lam * m_min - bma_max * uc_max * ng_max
        if num_min >= 0:
            den = B1 * uc_max + A1 * c1
            val = rho - fdiv(num_min, den)
        else:
            uc_min = max(Fraction(0), ua - c1)
            den = B0 * uc_min + A0 * c0
            if den <= 0:
                return Fraction(2)
            val = rho - fdiv(num_min, den)
        if val > best:
            best = val
    return best


def box_excess_adaptive(A0, A1, B0, B1, c0, c1, rho, lam, K_u, K_v):
    if A0 >= B1:
        return Fraction(-1)
    m_min, _ = box_m_bounds(A0, A1, B0, B1, c0, c1)
    worst = bound_N_full_max(Fraction(1), A0, A1, B0, B1, c0, c1, m_min, rho, lam, K_u) - 1
    if worst >= 0:
        return worst
    bma_max = max(Fraction(0), B1 - A0)
    bma_min = max(Fraction(0), B0 - A1)
    B_crit = 1 - fdiv(lam, rho)
    h_max = fdiv(1 - c0 * B0, 1 - B1)
    v_top_a = min(h_max, fdiv(B1 * c1, bma_min)) if (B0 >= B_crit and bma_min > 0) else h_max
    if v_top_a > 1:
        step_v = fdiv(v_top_a - 1, K_v)
        for k in range(K_v):
            va = Fraction(1) + step_v * k
            vb = Fraction(1) + step_v * (k + 1)
            gv_max = fdiv(B1 * c1 - bma_min * va, A0)
            ngv_max = frac_iv_Nc_max(gv_max, A1, m_min, rho, lam)
            g2v_max = fdiv(1 - (1 - B1) * va, B0)
            ng2v_max = bound_N_full_max(g2v_max, A0, A1, B0, B1, c0, c1, m_min, rho, lam, K_u)
            t1 = fdiv(bma_max * max(Fraction(0), vb - c0), vb) * ngv_max
            t2 = fdiv((1 - B0) * (vb - 1), vb) * ng2v_max
            ex = t1 + t2 - lam
            if ex > worst:
                worst = ex
                if worst >= 0:
                    return worst
    z_lo = max(m_min, fdiv((1 - A1) * (1 - c1 * B1), 1 - B0))
    if z_lo < 1:
        step_z = fdiv(Fraction(1) - z_lo, K_v)
        for k in range(K_v):
            za = z_lo + step_z * k
            zb = z_lo + step_z * (k + 1)
            arg_max = fdiv(Fraction(1) - za, A0)
            narg_max = frac_iv_Nc_max(arg_max, A1, m_min, rho, lam)
            ex = fdiv(max(Fraction(0), zb - m_min), zb) * narg_max - fdiv(lam, 1 - A0)
            if ex > worst:
                worst = ex
                if worst >= 0:
                    return worst
    return worst


def run_strip_subdivision(A_lo, A_hi, rho, lam, max_boxes=5000):
    lo, hi = Fraction(1, 20), Fraction(19, 20)
    stack = [(A_lo, A_hi, lo, hi, lo, hi, 0)]
    leaves = 0
    uncert = 0
    first_uncert = None
    while stack:
        A0, A1, B0, B1, c0, c1, depth = stack.pop()
        if A0 >= B1:
            leaves += 1
            continue
        ex = box_excess_adaptive(A0, A1, B0, B1, c0, c1, rho, lam, 4, 6)
        if ex < 0:
            leaves += 1
            continue
        if depth >= 14:
            ex = box_excess_adaptive(A0, A1, B0, B1, c0, c1, rho, lam, 16, 16)
            if ex < 0:
                leaves += 1
                continue
        if depth >= 18 or leaves + len(stack) > max_boxes:
            uncert += 1
            if first_uncert is None:
                first_uncert = (A0, A1, B0, B1, c0, c1, ex)
            continue
        dA, dB, dc = A1 - A0, B1 - B0, c1 - c0
        if dA >= dB and dA >= dc:
            Am = fdiv(A0 + A1, 2)
            stack.extend([(A0, Am, B0, B1, c0, c1, depth + 1), (Am, A1, B0, B1, c0, c1, depth + 1)])
        elif dB >= dc:
            Bm = fdiv(B0 + B1, 2)
            stack.extend([(A0, A1, B0, Bm, c0, c1, depth + 1), (A0, A1, Bm, B1, c0, c1, depth + 1)])
        else:
            cm = fdiv(c0 + c1, 2)
            stack.extend([(A0, A1, B0, B1, c0, cm, depth + 1), (A0, A1, B0, B1, cm, c1, depth + 1)])
    return leaves, uncert, first_uncert


def main():
    rho = Fraction(82, 100)
    lam = 1 - rho

    # Positive checks: strips just below A = 1/20 still close cleanly with 0 uncertified
    leaves_1_25, uncert_1_25, _ = run_strip_subdivision(Fraction(1, 25), Fraction(1, 20), rho, lam)
    leaves_1_100, uncert_1_100, _ = run_strip_subdivision(Fraction(1, 100), Fraction(1, 20), rho, lam)
    if leaves_1_25 != 78 or uncert_1_25 != 0:
        raise RuntimeError(f"Unexpected [1/25, 1/20] result: leaves={leaves_1_25}, uncert={uncert_1_25}")
    if leaves_1_100 != 435 or uncert_1_100 != 0:
        raise RuntimeError(f"Unexpected [1/100, 1/20] result: leaves={leaves_1_100}, uncert={uncert_1_100}")

    # Boundary check 1: [1/1000, 1/20] exhibits interval proof failure (19 uncertified boxes at depth 18)
    leaves_1_1000, uncert_1_1000, first_u = run_strip_subdivision(Fraction(1, 1000), Fraction(1, 20), rho, lam)
    if leaves_1_1000 != 1671 or uncert_1_1000 != 19 or first_u is None:
        raise RuntimeError(f"Unexpected [1/1000, 1/20] result: leaves={leaves_1_1000}, uncert={uncert_1_1000}")

    A0, A1, B0, B1, c0, c1, box_ex = first_u
    expected_box_ex = Fraction(8667267519877, 280868442400)
    if box_ex != expected_box_ex:
        raise RuntimeError(f"Unexpected first uncertified box excess: {box_ex}")

    # Boundary check 2: exact point evaluation at midpoint and corner of the failing box is strictly negative
    Am = fdiv(A0 + A1, 2)
    Bm = fdiv(B0 + B1, 2)
    cm = fdiv(c0 + c1, 2)
    mid_ex = box_excess_adaptive(Am, Am, Bm, Bm, cm, cm, rho, lam, 16, 16)
    cor_ex = box_excess_adaptive(A0, A0, B1, B1, c1, c1, rho, lam, 16, 16)
    if mid_ex >= 0 or cor_ex >= 0:
        raise RuntimeError(f"Unexpected point excess: mid={mid_ex}, cor={cor_ex}")

    # Boundary check 3: A_0 = 0 triggers ZeroDivisionError in the interval formula
    zero_div_caught = False
    try:
        box_excess_adaptive(Fraction(0), Fraction(1, 20), Fraction(1, 20), Fraction(19, 20), Fraction(1, 20), Fraction(19, 20), rho, lam, 4, 6)
    except ZeroDivisionError:
        zero_div_caught = True
    if not zero_div_caught:
        raise RuntimeError("Expected ZeroDivisionError at A0=0")

    # Exhaustive exact rational grid across A < 1/20 (2,527 points)
    As = [
        Fraction(1, 1000),
        Fraction(1, 200),
        Fraction(1, 100),
        Fraction(1, 40),
        Fraction(1, 25),
        Fraction(9, 200),
        Fraction(49, 1000),
    ]
    Bs = [Fraction(k, 20) for k in range(1, 20)]
    cs = [Fraction(k, 20) for k in range(1, 20)]
    grid_total = 0
    grid_fail = 0
    max_pt_ex = Fraction(-10)
    for A in As:
        for B in Bs:
            if B <= A:
                continue
            for c in cs:
                grid_total += 1
                ex = box_excess_adaptive(A, A, B, B, c, c, rho, lam, 16, 16)
                if ex >= 0:
                    grid_fail += 1
                if ex > max_pt_ex:
                    max_pt_ex = ex

    expected_max_pt = Fraction(-5580291, 76783700)
    if grid_total != 2527 or grid_fail != 0 or max_pt_ex != expected_max_pt:
        raise RuntimeError(
            f"Grid mismatch: total={grid_total}, fail={grid_fail}, max_pt_ex={max_pt_ex}"
        )

    print(
        f"BELOW_ONE_TWENTY_PASS strips_ok=2 leaves_1_25={leaves_1_25} "
        f"leaves_1_100={leaves_1_100} uncert_1_1000={uncert_1_1000} "
        f"zero_div_at_0={zero_div_caught} grid_points={grid_total} "
        f"grid_counterexamples={grid_fail} max_point_excess={max_pt_ex}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
