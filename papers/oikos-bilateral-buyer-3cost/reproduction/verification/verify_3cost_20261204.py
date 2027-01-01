from fractions import Fraction

def frac_iv_Nc_max(x_max, A_max, m_min, rho, lam):
    if x_max <= 0:
        return Fraction(0)
    val = rho - (lam * m_min) / (A_max * x_max)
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
    step = (u_hi - u_lo) / K_u
    bma_max = max(Fraction(0), B1 - A0)
    bma_min = max(Fraction(0), B0 - A1)
    for k in range(K_u):
        ua = u_lo + step * k
        ub = u_lo + step * (k + 1)
        g_max = (B1 * c1 - bma_min * ua) / A0
        ng_max = frac_iv_Nc_max(g_max, A1, m_min, rho, lam)
        uc_max = max(Fraction(0), ub - c0)
        num_min = lam * m_min - bma_max * uc_max * ng_max
        if num_min >= 0:
            den = B1 * uc_max + A1 * c1
            val = rho - num_min / den
        else:
            uc_min = max(Fraction(0), ua - c1)
            den = B0 * uc_min + A0 * c0
            if den <= 0:
                return Fraction(2)
            val = rho - num_min / den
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
    B_crit = 1 - lam / rho
    h_max = (1 - c0 * B0) / (1 - B1)
    v_top_a = min(h_max, B1 * c1 / bma_min) if (B0 >= B_crit and bma_min > 0) else h_max
    if v_top_a > 1:
        step_v = (v_top_a - 1) / K_v
        for k in range(K_v):
            va = Fraction(1) + step_v * k
            vb = Fraction(1) + step_v * (k + 1)
            gv_max = (B1 * c1 - bma_min * va) / A0
            ngv_max = frac_iv_Nc_max(gv_max, A1, m_min, rho, lam)
            g2v_max = (1 - (1 - B1) * va) / B0
            ng2v_max = bound_N_full_max(g2v_max, A0, A1, B0, B1, c0, c1, m_min, rho, lam, K_u)
            t1 = bma_max * max(Fraction(0), vb - c0) / vb * ngv_max
            t2 = (1 - B0) * (vb - 1) / vb * ng2v_max
            ex = t1 + t2 - lam
            if ex > worst:
                worst = ex
                if worst >= 0:
                    return worst
    z_lo = max(m_min, (1 - A1) * (1 - c1 * B1) / (1 - B0))
    if z_lo < 1:
        step_z = (Fraction(1) - z_lo) / K_v
        for k in range(K_v):
            za = z_lo + step_z * k
            zb = z_lo + step_z * (k + 1)
            arg_max = (Fraction(1) - za) / A0
            narg_max = frac_iv_Nc_max(arg_max, A1, m_min, rho, lam)
            ex = max(Fraction(0), zb - m_min) / zb * narg_max - lam / (1 - A0)
            if ex > worst:
                worst = ex
                if worst >= 0:
                    return worst
    return worst

def main():
    rho = Fraction(82, 100)
    lam = 1 - rho
    lo, hi = Fraction(1, 20), Fraction(19, 20)
    stack = [(lo, hi, lo, hi, lo, hi, 0)]
    leaves = 0
    uncert = 0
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
        if depth >= 18 or leaves + len(stack) > 12000:
            uncert += 1
            continue
        dA, dB, dc = A1 - A0, B1 - B0, c1 - c0
        if dA >= dB and dA >= dc:
            Am = (A0 + A1) / 2
            stack.extend([(A0, Am, B0, B1, c0, c1, depth + 1), (Am, A1, B0, B1, c0, c1, depth + 1)])
        elif dB >= dc:
            Bm = (B0 + B1) / 2
            stack.extend([(A0, A1, B0, Bm, c0, c1, depth + 1), (A0, A1, Bm, B1, c0, c1, depth + 1)])
        else:
            cm = (c0 + c1) / 2
            stack.extend([(A0, A1, B0, B1, c0, cm, depth + 1), (A0, A1, B0, B1, cm, c1, depth + 1)])

    # Check admissibility of rational parameters taken from Bellam’s numerical comparison.
    A_ex = Fraction(636963, 1000000)
    B_ex = Fraction(773885, 1000000)
    c_ex = Fraction(632910, 1000000)
    h_ex = (1 - c_ex * B_ex) / (1 - B_ex)
    w_ex = h_ex - (h_ex - c_ex) * B_ex / A_ex
    # Cost and value ordering only. No welfare upper bound is computed here.
    ok_ext = (0 < A_ex < B_ex < 1) and (0 < c_ex < 1) and (w_ex > 0) and (w_ex < c_ex) and (Fraction(82, 100) < Fraction(849634, 1000000))
    status = "PASS" if (uncert == 0 and leaves == 2484 and ok_ext) else "FAIL"
    print(f"SUMMARY: leaves={leaves} uncert={uncert} extremal_ok={ok_ext} {status}")
    return 0 if status == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
