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

def wall_w(S, T, d, v):
    return (S * (d - Fraction(2) * v)) / (Fraction(2) * S * T - d)

def high_z(S, T, d, v):
    return (T * (d - Fraction(2) * v)) / (Fraction(2) * S * T - d)

def high_law(L, d, v):
    R = Fraction(1) - L
    T = L if L > R else R
    S = L if L < R else R
    z = high_z(S, T, d, v)
    qp = Fraction(1) - d / (Fraction(2) * T)
    pS = (d / Fraction(2) - z * qp) / (S - z)
    pz = qp - pS
    pTp = d / (Fraction(2) * T)
    if R <= L:
        return [(-L, pTp), (z, pz), (R, pS)]
    return [(-L, pS), (-z, pz), (R, pTp)]

def high_upper_formula(L, d, v, k, neg_mode=False):
    R = Fraction(1) - L
    T = L if L > R else R
    S = L if L < R else R
    z = high_z(S, T, d, v)
    if neg_mode:
        z = z + S / Fraction(4)
    qp = Fraction(1) - d / (Fraction(2) * T)
    pS = (d / Fraction(2) - z * qp) / (S - z)
    pz = qp - pS
    return (d / Fraction(2)) * (T ** (2 * k - 1)) + pz * (z ** (2 * k)) + pS * (S ** (2 * k))

def wall_law(L, d, v):
    R = Fraction(1) - L
    T = L if L > R else R
    S = L if L < R else R
    w = wall_w(S, T, d, v)
    pS = d / (Fraction(2) * S)
    q = Fraction(1) - pS
    pT = (d / Fraction(2) - w * q) / (T - w)
    pw = q - pT
    if R <= L:
        return [(-L, pT), (-w, pw), (R, pS)]
    return [(-L, pS), (w, pw), (R, pT)]

def wall_upper_formula(L, d, v, k, neg_mode=False):
    R = Fraction(1) - L
    T = L if L > R else R
    S = L if L < R else R
    w = wall_w(S, T, d, v)
    if neg_mode:
        w = w / Fraction(2)
    pS = d / (Fraction(2) * S)
    q = Fraction(1) - pS
    pT = (d / Fraction(2) - w * q) / (T - w)
    pw = q - pT
    return pT * (T ** (2 * k)) + pw * (w ** (2 * k)) + pS * (S ** (2 * k))

def hermite_coeffs(T, w, k):
    denom = (T - w) * (T - w)
    a2 = (T ** (2 * k) - w ** (2 * k) - Fraction(2 * k) * (w ** (2 * k - 1)) * (T - w)) / denom
    a1 = Fraction(2 * k) * (w ** (2 * k - 1)) - Fraction(2) * a2 * w
    a0 = (w ** (2 * k)) - a1 * w - a2 * w * w
    return a0, a1, a2

def hermite_h133(L, d, v, k):
    R = Fraction(1) - L
    T = L if L > R else R
    c = (T * d - v) / (T - d)
    pT = (d - c) / (T - c)
    return pT * (T ** (2 * k)) + (Fraction(1) - pT) * (c ** (2 * k))

def h132_min_formula(L, d, v, k):
    R = Fraction(1) - L
    S = L if L < R else R
    if v <= S * d:
        return (v ** (2 * k - 1)) / (d ** (2 * k - 2))
    s = (Fraction(2) * v) / d - S
    return (d / Fraction(2)) * (S ** (2 * k - 1) + s ** (2 * k - 1))

def run_checks(neg_mode=False):
    passed = 0
    failed = 0
    L_vals = [Fraction(4, 5), Fraction(3, 4), Fraction(2, 3), Fraction(3, 5)]
    k_vals = [1, 2, 3, 4]

    # 1. Exact feasibility & attainment across the entire wall regime {v_min <= v <= d - ST}
    att_ok = 0
    att_tot = 0
    for L in L_vals:
        R = Fraction(1) - L
        T = L if L > R else R
        S = L if L < R else R
        dmax = Fraction(2) * S * T
        for df in [Fraction(1, 2), Fraction(3, 4), Fraction(7, 8), Fraction(15, 16)]:
            d = dmax * df
            vmin = vmin_func(L, d)
            v_seam = d - S * T
            if v_seam < vmin:
                continue
            for vf in [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]:
                v = vmin + (v_seam - vmin) * vf
                law = wall_law(L, d, v)
                ok_basic = is_valid_law(law, L, R) and (mad_law(law) == d) and (mu_law(law, 2) == v)
                for k in k_vals:
                    att_tot += 1
                    if ok_basic and (mu_law(law, 2 * k) == wall_upper_formula(L, d, v, k, neg_mode=neg_mode)):
                        att_ok += 1
    print(f"WALL_ATT={att_ok}/{att_tot}")
    if att_ok == att_tot and att_tot > 0:
        passed += 1
    else:
        failed += 1

    # 2. Strict convexity & endpoint derivative check of h(t) = Q(t) - t^{2k} on [0, S]
    dual_ok = 0
    dual_tot = 0
    for L in L_vals:
        R = Fraction(1) - L
        T = L if L > R else R
        S = L if L < R else R
        for wf in [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]:
            w = S + (T - S) * wf
            for k in [2, 3, 4]:
                dual_tot += 1
                a0, a1, a2 = hermite_coeffs(T, w, k)
                b_plus = (S ** (2 * k) - a0 - a2 * S * S) / S
                hprime_S = b_plus + Fraction(2) * a2 * S - Fraction(2 * k) * (S ** (2 * k - 1))
                hpp_S = Fraction(2) * a2 - Fraction(2 * k * (2 * k - 1)) * (S ** (2 * k - 2))
                res_ok = True
                for i in range(11):
                    t = (S * Fraction(i)) / Fraction(10)
                    if a0 + b_plus * t + a2 * t * t - (t ** (2 * k)) < Fraction(0):
                        res_ok = False
                if (a0 > Fraction(0)) and (hprime_S <= Fraction(0)) and (hpp_S > Fraction(0)) and res_ok:
                    dual_ok += 1
    print(f"Q_DUAL={dual_ok}/{dual_tot}")
    if dual_ok == dual_tot:
        passed += 1
    else:
        failed += 1

    # 3. Exact C0 seam continuity with H133 at v = d - ST (where w = c = S)
    seam_ok = 0
    seam_tot = 0
    for L in L_vals:
        R = Fraction(1) - L
        T = L if L > R else R
        S = L if L < R else R
        dmax = Fraction(2) * S * T
        for df in [Fraction(3, 4), Fraction(7, 8), Fraction(15, 16)]:
            d = dmax * df
            v_seam = d - S * T
            if v_seam < vmin_func(L, d) or d >= T:
                continue
            for k in k_vals:
                seam_tot += 1
                if wall_upper_formula(L, d, v_seam, k, neg_mode=neg_mode) == hermite_h133(L, d, v_seam, k):
                    seam_ok += 1
    print(f"SEAM_H133={seam_ok}/{seam_tot}")
    if seam_ok == seam_tot and seam_tot > 0:
        passed += 1
    else:
        failed += 1

    # 4. Exact lower-end collapse at v = vmin(L, d) (w = u(S, d), equals H132 lower bound)
    low_ok = 0
    low_tot = 0
    for L in L_vals:
        R = Fraction(1) - L
        T = L if L > R else R
        S = L if L < R else R
        dmax = Fraction(2) * S * T
        for df in [Fraction(3, 4), Fraction(7, 8), Fraction(15, 16)]:
            d = dmax * df
            if d <= S:
                continue
            vmin = vmin_func(L, d)
            for k in k_vals:
                low_tot += 1
                if wall_upper_formula(L, d, vmin, k, neg_mode=neg_mode) == h132_min_formula(L, d, vmin, k):
                    low_ok += 1
    print(f"VMIN_COLLAPSE={low_ok}/{low_tot}")
    if low_ok == low_tot and low_tot > 0:
        passed += 1
    else:
        failed += 1

    # 5. Exact dual expectation identity: a0 + (d/2)*(a1 + b_plus) + a2*v == W_{2k}(L, d, v)
    id_ok = 0
    id_tot = 0
    for L in L_vals:
        R = Fraction(1) - L
        T = L if L > R else R
        S = L if L < R else R
        d = Fraction(2) * S * T * Fraction(7, 8)
        vmin = vmin_func(L, d)
        v_seam = d - S * T
        if v_seam < vmin:
            continue
        v = vmin + (v_seam - vmin) * Fraction(1, 2)
        w = wall_w(S, T, d, v)
        for k in k_vals:
            id_tot += 1
            a0, a1, a2 = hermite_coeffs(T, w, k)
            b_plus = (S ** (2 * k) - a0 - a2 * S * S) / S
            lhs = a0 + (d / Fraction(2)) * (a1 + b_plus) + a2 * v
            rhs = wall_upper_formula(L, d, v, k, neg_mode=neg_mode)
            if lhs == rhs:
                id_ok += 1
    print(f"DUAL_ID={id_ok}/{id_tot}")
    if id_ok == id_tot and id_tot > 0:
        passed += 1
    else:
        failed += 1

    # 6. Strict tightening over H133 Hermite bound on interior v < d - ST
    tight_ok = 0
    tight_tot = 0
    for L in L_vals:
        R = Fraction(1) - L
        T = L if L > R else R
        S = L if L < R else R
        d = Fraction(2) * S * T * Fraction(15, 16)
        vmin = vmin_func(L, d)
        v_seam = d - S * T
        if v_seam <= vmin or d >= T:
            continue
        for vf in [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]:
            v = vmin + (v_seam - vmin) * vf
            for k in [2, 3, 4]:
                tight_tot += 1
                wv = wall_upper_formula(L, d, v, k, neg_mode=neg_mode)
                hv = hermite_h133(L, d, v, k)
                if wv < hv and (not neg_mode):
                    tight_ok += 1
                elif neg_mode and wv > hv:
                    tight_ok += 1
    print(f"STRICT_TIGHT={tight_ok}/{tight_tot}")
    if tight_ok == tight_tot and tight_tot > 0:
        passed += 1
    else:
        failed += 1

    # 7. Exact k=1 identity W_2(L, d, v) == v
    k1_ok = 0
    k1_tot = 0
    for L in L_vals:
        R = Fraction(1) - L
        T = L if L > R else R
        S = L if L < R else R
        d = Fraction(2) * S * T * Fraction(15, 16)
        vmin = vmin_func(L, d)
        v_seam = d - S * T
        if v_seam < vmin:
            continue
        for vf in [Fraction(0), Fraction(1, 2), Fraction(1)]:
            v = vmin + (v_seam - vmin) * vf
            k1_tot += 1
            if wall_upper_formula(L, d, v, 1, neg_mode=neg_mode) == v:
                k1_ok += 1
    print(f"K1_EQ_V={k1_ok}/{k1_tot}")
    if k1_ok == k1_tot and k1_tot > 0:
        passed += 1
    else:
        failed += 1

    # 8. Exact witness at L=4/5, R=1/5, d=3/10, v=13/100 (S=1/5, T=4/5, w=2/5, pT=1/8, pw=1/8, pS=3/4)
    w_ok = True
    Lw = Fraction(4, 5)
    dw = Fraction(3, 10)
    vw = Fraction(13, 100)
    for k in k_vals:
        val = wall_upper_formula(Lw, dw, vw, k, neg_mode=neg_mode)
        if val != mu_law(wall_law(Lw, dw, vw), 2 * k):
            w_ok = False
        print(f"WITNESS k={k} wall_W={val} h133_H={hermite_h133(Lw, dw, vw, k)}")
    if w_ok:
        passed += 1
    else:
        failed += 1

    # 9. High-variance regime W'_{2k} for T^2 d/(2T-d) < v <= d/2 (where p_same < 0)
    hi_ok = 0
    hi_tot = 0
    for L in L_vals:
        R = Fraction(1) - L
        T = L if L > R else R
        S = L if L < R else R
        dmax = Fraction(2) * S * T
        for df in [Fraction(1, 2), Fraction(3, 4), Fraction(7, 8), Fraction(15, 16)]:
            d = dmax * df
            v_hi = (T * T * d) / (Fraction(2) * T - d)
            v_max = d / Fraction(2)
            for vf in [Fraction(0), Fraction(1, 2), Fraction(1)]:
                v = v_hi + (v_max - v_hi) * vf
                law = high_law(L, d, v)
                ok_basic = is_valid_law(law, L, R) and (mad_law(law) == d) and (mu_law(law, 2) == v)
                for k in k_vals:
                    hi_tot += 1
                    val = high_upper_formula(L, d, v, k, neg_mode=neg_mode)
                    if ok_basic and (mu_law(law, 2 * k) == val) and (val <= hermite_h133(L, d, v, k)):
                        hi_ok += 1
    # Explicit witness at L=4/5, R=1/5, d=3/10, v=3/20
    wp4 = high_upper_formula(Fraction(4, 5), Fraction(3, 10), Fraction(3, 20), 2, neg_mode=neg_mode)
    h4 = hermite_h133(Fraction(4, 5), Fraction(3, 10), Fraction(3, 20), 2)
    print(f"HIGH_WP={hi_ok}/{hi_tot} WP4_MAX={wp4} H4_MAX={h4}")
    if hi_ok == hi_tot and hi_tot > 0 and wp4 == Fraction(39, 500) and h4 == Fraction(20031, 250000):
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
