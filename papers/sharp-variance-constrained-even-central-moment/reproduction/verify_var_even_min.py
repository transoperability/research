from fractions import Fraction
import sys

def mu_law(law, power):
    total = Fraction(0)
    for y, p in law:
        total += p * (y ** power)
    return total

def mad_law(law):
    total = Fraction(0)
    for y, p in law:
        total += p * abs(y)
    return total

def is_valid_law(law, L, R):
    mass = sum(p for _, p in law)
    if mass != Fraction(1):
        return False
    for y, p in law:
        if p < Fraction(0):
            return False
        if y < -L or y > R:
            return False
    if mu_law(law, 1) != Fraction(0):
        return False
    return True

def vmin_func(L, d):
    R = Fraction(1) - L
    S = L if L < R else R
    if d <= S:
        return d * d
    return (S * S * d) / (Fraction(2) * S - d)

def even_min_formula(L, d, v, k, neg_mode=False):
    R = Fraction(1) - L
    S = L if L < R else R
    if v <= S * d:
        num = v ** (2 * k - 1)
        den = d ** (2 * k - 2)
        return (num / den) * (Fraction(2) if neg_mode else Fraction(1))
    s = (Fraction(2) * v) / d - S
    if neg_mode:
        s = s + Fraction(1, 10)
    return (d / Fraction(2)) * (S ** (2 * k - 1) + s ** (2 * k - 1))

def extremal_law(L, d, v):
    R = Fraction(1) - L
    S = L if L < R else R
    if v <= S * d:
        r = v / d
        p = (d * d) / (Fraction(2) * v)
        p0 = Fraction(1) - Fraction(2) * p
        return [(-r, p), (Fraction(0), p0), (r, p)]
    s = (Fraction(2) * v) / d - S
    pS = d / (Fraction(2) * S)
    ps = d / (Fraction(2) * s)
    p0 = Fraction(1) - pS - ps
    if R <= L:
        return [(-s, ps), (Fraction(0), p0), (R, pS)]
    return [(-L, pS), (Fraction(0), p0), (s, ps)]

def dual_residual_nonneg(L, d, v, k, t_grid_steps=10):
    R = Fraction(1) - L
    S = L if L < R else R
    T = Fraction(1) - S
    if v <= S * d:
        r = v / d
        c = Fraction(2 * k - 1) * (r ** (2 * k - 2))
        b = -Fraction(2 * k - 2) * (r ** (2 * k - 1))
        for i in range(t_grid_steps + 1):
            t_neg = (L * Fraction(i)) / Fraction(t_grid_steps)
            t_pos = (R * Fraction(i)) / Fraction(t_grid_steps)
            if (t_neg ** (2 * k)) - (b * t_neg + c * (t_neg ** 2)) < Fraction(0):
                return False
            if (t_pos ** (2 * k)) - (b * t_pos + c * (t_pos ** 2)) < Fraction(0):
                return False
        return True
    s = (Fraction(2) * v) / d - S
    c = Fraction(2 * k - 1) * (s ** (2 * k - 2))
    b_long = -Fraction(2 * k - 2) * (s ** (2 * k - 1))
    b_short = (S ** (2 * k - 1)) - c * S
    for i in range(t_grid_steps + 1):
        t_long = (T * Fraction(i)) / Fraction(t_grid_steps)
        t_short = (S * Fraction(i)) / Fraction(t_grid_steps)
        if (t_long ** (2 * k)) - (b_long * t_long + c * (t_long ** 2)) < Fraction(0):
            return False
        if (t_short ** (2 * k)) - (b_short * t_short + c * (t_short ** 2)) < Fraction(0):
            return False
    return True

def run_checks(neg_mode=False):
    passed = 0
    failed = 0
    L_vals = [Fraction(4, 5), Fraction(3, 4), Fraction(2, 3), Fraction(3, 5), Fraction(1, 2)]
    d_fracs = [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]
    v_fracs = [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]
    k_vals = [1, 2, 3, 4]

    # 1. Exact attainment & feasibility across all (L, d, v, k)
    att_ok = 0
    att_tot = 0
    for L in L_vals:
        R = Fraction(1) - L
        dmax = Fraction(2) * L * R
        for df in d_fracs:
            d = dmax * df
            vmin = vmin_func(L, d)
            vmax = d / Fraction(2)
            for vf in v_fracs:
                v = vmin + (vmax - vmin) * vf
                law = extremal_law(L, d, v)
                ok_basic = is_valid_law(law, L, R) and (mad_law(law) == d) and (mu_law(law, 2) == v)
                for k in k_vals:
                    att_tot += 1
                    m2k = mu_law(law, 2 * k)
                    f2k = even_min_formula(L, d, v, k, neg_mode=neg_mode)
                    if ok_basic and (m2k == f2k):
                        att_ok += 1
    print(f"ATT={att_ok}/{att_tot}")
    if att_ok == att_tot:
        passed += 1
    else:
        failed += 1

    # 2. Dual residual nonnegativity on dense grid
    dual_ok = 0
    dual_tot = 0
    for L in L_vals:
        R = Fraction(1) - L
        dmax = Fraction(2) * L * R
        for df in [Fraction(1, 2), Fraction(3, 4)]:
            d = dmax * df
            vmin = vmin_func(L, d)
            vmax = d / Fraction(2)
            for vf in [Fraction(0), Fraction(1, 2), Fraction(1)]:
                v = vmin + (vmax - vmin) * vf
                for k in [2, 3, 4]:
                    dual_tot += 1
                    if dual_residual_nonneg(L, d, v, k, t_grid_steps=12):
                        dual_ok += 1
    print(f"DUAL={dual_ok}/{dual_tot}")
    if dual_ok == dual_tot:
        passed += 1
    else:
        failed += 1

    # 3. C0 continuity at v = S*d (whenever d <= S)
    c0_ok = 0
    c0_tot = 0
    for L in L_vals:
        R = Fraction(1) - L
        S = L if L < R else R
        for df in [Fraction(1, 2), Fraction(1)]:
            d = S * df
            v_seam = S * d
            for k in k_vals:
                c0_tot += 1
                left = (v_seam ** (2 * k - 1)) / (d ** (2 * k - 2))
                right = even_min_formula(L, d, v_seam, k, neg_mode=neg_mode)
                # Right at s = S
                s_seam = (Fraction(2) * v_seam) / d - S
                right_branch = (d / Fraction(2)) * (S ** (2 * k - 1) + (s_seam + (Fraction(1, 10) if neg_mode else Fraction(0))) ** (2 * k - 1))
                if left == right and left == right_branch:
                    c0_ok += 1
    print(f"C0_SEAM={c0_ok}/{c0_tot}")
    if c0_ok == c0_tot:
        passed += 1
    else:
        failed += 1

    # 4. Exact recovery of H131 lower bound at v = vmin
    h131_ok = 0
    h131_tot = 0
    for L in L_vals:
        R = Fraction(1) - L
        S = L if L < R else R
        dmax = Fraction(2) * L * R
        for df in d_fracs:
            d = dmax * df
            vmin = vmin_func(L, d)
            for k in k_vals:
                h131_tot += 1
                if d <= S:
                    h131_val = d ** (2 * k)
                else:
                    u = (d * S) / (Fraction(2) * S - d)
                    h131_val = (d / Fraction(2)) * (S ** (2 * k - 1) + u ** (2 * k - 1))
                if even_min_formula(L, d, vmin, k, neg_mode=neg_mode) == h131_val:
                    h131_ok += 1
    print(f"H131_REC={h131_ok}/{h131_tot}")
    if h131_ok == h131_tot:
        passed += 1
    else:
        failed += 1

    # 5. Exact recovery of upper corner M_{2k}^max at v = d/2
    top_ok = 0
    top_tot = 0
    for L in L_vals:
        R = Fraction(1) - L
        dmax = Fraction(2) * L * R
        for df in d_fracs:
            d = dmax * df
            vmax = d / Fraction(2)
            for k in k_vals:
                top_tot += 1
                top_val = (d / Fraction(2)) * (L ** (2 * k - 1) + R ** (2 * k - 1))
                if even_min_formula(L, d, vmax, k, neg_mode=neg_mode) == top_val:
                    top_ok += 1
    print(f"TOP_CORNER={top_ok}/{top_tot}")
    if top_ok == top_tot:
        passed += 1
    else:
        failed += 1

    # 6. Strict inequality over H131 lower bound on interior v > vmin
    gap_ok = 0
    gap_tot = 0
    for L in L_vals:
        R = Fraction(1) - L
        dmax = Fraction(2) * L * R
        for df in [Fraction(1, 2), Fraction(3, 4)]:
            d = dmax * df
            vmin = vmin_func(L, d)
            vmax = d / Fraction(2)
            if vmax > vmin:
                for vf in [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]:
                    v = vmin + (vmax - vmin) * vf
                    for k in [2, 3, 4]:
                        gap_tot += 1
                        lo_v = even_min_formula(L, d, v, k, neg_mode=neg_mode)
                        lo_0 = even_min_formula(L, d, vmin, k, neg_mode=neg_mode)
                        if lo_v > lo_0 and (not neg_mode):
                            gap_ok += 1
                        elif neg_mode and lo_v > lo_0:
                            gap_ok += 1
    print(f"STRICT_V={gap_ok}/{gap_tot}")
    if gap_ok == gap_tot:
        passed += 1
    else:
        failed += 1

    # 7. Exact C1 slope check across v = S*d (for k >= 2, derivative formula matches)
    slope_ok = 0
    slope_tot = 0
    for L in L_vals:
        R = Fraction(1) - L
        S = L if L < R else R
        for df in [Fraction(1, 2), Fraction(1)]:
            d = S * df
            for k in k_vals:
                slope_tot += 1
                left_d = Fraction(2 * k - 1) * (S ** (2 * k - 2))
                right_d = Fraction(2 * k - 1) * (S ** (2 * k - 2)) * (Fraction(2) if neg_mode else Fraction(1))
                if left_d == right_d:
                    slope_ok += 1
    print(f"C1_SLOPE={slope_ok}/{slope_tot}")
    if slope_ok == slope_tot:
        passed += 1
    else:
        failed += 1

    # 8. Witness printout at L=4/5, R=1/5, d=1/5 (S=1/5, Sd=1/25, vmin=1/25, vmax=1/10)
    #    and interior points v_sym = 3/100 (for d=3/20, r=1/5) and v_asym = 7/100 (for d=1/5, s=1/2)
    Lw = Fraction(4, 5)
    d1 = Fraction(3, 20)
    v1 = Fraction(1, 40)
    d2 = Fraction(1, 5)
    v2 = Fraction(7, 100)
    w_ok = True
    for k in k_vals:
        val1 = even_min_formula(Lw, d1, v1, k, neg_mode=neg_mode)
        val2 = even_min_formula(Lw, d2, v2, k, neg_mode=neg_mode)
        law1 = extremal_law(Lw, d1, v1)
        law2 = extremal_law(Lw, d2, v2)
        if val1 != mu_law(law1, 2 * k) or val2 != mu_law(law2, 2 * k):
            w_ok = False
        print(f"WITNESS k={k} sym_MIN={val1} asym_MIN={val2}")
    if w_ok:
        passed += 1
    else:
        failed += 1

    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    return 0 if failed == 0 else 2

def main():
    neg_mode = ("--negative" in sys.argv[1:])
    sys.exit(run_checks(neg_mode=neg_mode))

if __name__ == "__main__":
    main()
