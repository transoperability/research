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

def hermite_c(T, d, v):
    return (T * d - v) / (T - d)

def hermite_bound(L, d, v, k, neg_mode=False):
    R = Fraction(1) - L
    T = L if L > R else R
    c = hermite_c(T, d, v)
    pT = (d - c) / (T - c)
    if neg_mode:
        pT = pT / Fraction(2)
    return pT * (T ** (2 * k)) + (Fraction(1) - pT) * (c ** (2 * k))

def hermite_coeffs(T, c, k):
    denom = (T - c) * (T - c)
    a2 = (T ** (2 * k) - c ** (2 * k) - Fraction(2 * k) * (c ** (2 * k - 1)) * (T - c)) / denom
    a1 = Fraction(2 * k) * (c ** (2 * k - 1)) - Fraction(2) * a2 * c
    a0 = (c ** (2 * k)) - a1 * c - a2 * c * c
    return a0, a1, a2

def hermite_residual_nonneg(T, c, k, steps=16):
    a0, a1, a2 = hermite_coeffs(T, c, k)
    for i in range(steps + 1):
        t = (T * Fraction(i)) / Fraction(steps)
        val = a0 + a1 * t + a2 * t * t - (t ** (2 * k))
        if val < Fraction(0):
            return False
    return True

def asym_law(L, d, v):
    R = Fraction(1) - L
    T = L if L > R else R
    S = L if L < R else R
    c = hermite_c(T, d, v)
    pT = (d - c) / (T - c)
    p_opp = d / (Fraction(2) * c)
    p_same = Fraction(1) - pT - p_opp
    if R <= L:
        return [(-L, pT), (-c, p_same), (c, p_opp)]
    return [(-c, p_opp), (c, p_same), (R, pT)]

def sym_law(d, v):
    T = Fraction(1, 2)
    c = hermite_c(T, d, v)
    p_end = (d - c) / (T - c)
    p_mid = Fraction(1) - p_end
    return [(-T, p_end / Fraction(2)), (-c, p_mid / Fraction(2)), (c, p_mid / Fraction(2)), (T, p_end / Fraction(2))]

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
    L_vals = [Fraction(4, 5), Fraction(3, 4), Fraction(2, 3), Fraction(3, 5), Fraction(1, 2)]
    d_fracs = [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]
    v_fracs = [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]
    k_vals = [1, 2, 3, 4]

    # 1. Exact symmetric attainment on T_{1/2}
    sym_ok = 0
    sym_tot = 0
    Lh = Fraction(1, 2)
    for df in [Fraction(1, 5), Fraction(2, 5), Fraction(3, 5), Fraction(4, 5)]:
        d = Fraction(1, 2) * df
        vmin = vmin_func(Lh, d)
        vmax = d / Fraction(2)
        for vf in v_fracs:
            v = vmin + (vmax - vmin) * vf
            law = sym_law(d, v)
            ok_basic = is_valid_law(law, Lh, Lh) and (mad_law(law) == d) and (mu_law(law, 2) == v)
            for k in k_vals:
                sym_tot += 1
                if ok_basic and (mu_law(law, 2 * k) == hermite_bound(Lh, d, v, k, neg_mode=neg_mode)):
                    sym_ok += 1
    print(f"SYM_ATT={sym_ok}/{sym_tot}")
    if sym_ok == sym_tot:
        passed += 1
    else:
        failed += 1

    # 2. Exact asymmetric 3-point attainment on {c <= S, p_same >= 0}
    asym_ok = 0
    asym_tot = 0
    for L in [Fraction(4, 5), Fraction(3, 4), Fraction(2, 3), Fraction(3, 5)]:
        R = Fraction(1) - L
        T = L if L > R else R
        S = L if L < R else R
        dmax = Fraction(2) * L * R
        for df in d_fracs:
            d = dmax * df
            vmin = vmin_func(L, d)
            vmax = d / Fraction(2)
            for vf in v_fracs:
                v = vmin + (vmax - vmin) * vf
                c = hermite_c(T, d, v)
                if c <= Fraction(0) or c > S:
                    continue
                pT = (d - c) / (T - c)
                p_opp = d / (Fraction(2) * c)
                p_same = Fraction(1) - pT - p_opp
                if p_same < Fraction(0):
                    continue
                law = asym_law(L, d, v)
                ok_basic = is_valid_law(law, L, R) and (mad_law(law) == d) and (mu_law(law, 2) == v)
                for k in k_vals:
                    asym_tot += 1
                    if ok_basic and (mu_law(law, 2 * k) == hermite_bound(L, d, v, k, neg_mode=neg_mode)):
                        asym_ok += 1
    print(f"ASYM_ATT={asym_ok}/{asym_tot}")
    if asym_ok == asym_tot and asym_tot > 0:
        passed += 1
    else:
        failed += 1

    # 3. Hermite quadratic majorant P(t) >= t^{2k} on [0, T]
    res_ok = 0
    res_tot = 0
    for L in L_vals:
        R = Fraction(1) - L
        T = L if L > R else R
        dmax = Fraction(2) * L * R
        d = dmax * Fraction(1, 2)
        vmin = vmin_func(L, d)
        vmax = d / Fraction(2)
        for vf in [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]:
            v = vmin + (vmax - vmin) * vf
            c = hermite_c(T, d, v)
            if c <= Fraction(0) or c >= T:
                continue
            for k in [2, 3, 4]:
                res_tot += 1
                if hermite_residual_nonneg(T, c, k, steps=16):
                    res_ok += 1
    print(f"HERMITE_RES={res_ok}/{res_tot}")
    if res_ok == res_tot:
        passed += 1
    else:
        failed += 1

    # 4. Exact algebraic identity a0 + a1*d + a2*v == H_{2k}(L, d, v)
    id_ok = 0
    id_tot = 0
    for L in L_vals:
        R = Fraction(1) - L
        T = L if L > R else R
        dmax = Fraction(2) * L * R
        for df in [Fraction(1, 4), Fraction(1, 2)]:
            d = dmax * df
            vmin = vmin_func(L, d)
            vmax = d / Fraction(2)
            v = vmin + (vmax - vmin) * Fraction(1, 2)
            c = hermite_c(T, d, v)
            for k in k_vals:
                id_tot += 1
                a0, a1, a2 = hermite_coeffs(T, c, k)
                lhs = a0 + a1 * d + a2 * v
                rhs = hermite_bound(L, d, v, k, neg_mode=neg_mode)
                if lhs == rhs:
                    id_ok += 1
    print(f"DUAL_ID={id_ok}/{id_tot}")
    if id_ok == id_tot:
        passed += 1
    else:
        failed += 1

    # 5. Exact k=1 identity H_2(L, d, v) == v
    k1_ok = 0
    k1_tot = 0
    for L in L_vals:
        R = Fraction(1) - L
        dmax = Fraction(2) * L * R
        for df in d_fracs:
            d = dmax * df
            vmin = vmin_func(L, d)
            vmax = d / Fraction(2)
            for vf in [Fraction(0), Fraction(1, 2), Fraction(1)]:
                v = vmin + (vmax - vmin) * vf
                k1_tot += 1
                if hermite_bound(L, d, v, 1, neg_mode=neg_mode) == v:
                    k1_ok += 1
    print(f"K1_EQ_V={k1_ok}/{k1_tot}")
    if k1_ok == k1_tot:
        passed += 1
    else:
        failed += 1

    # 6. Lower corner coincidence at v = d^2 (d <= S)
    lc_ok = 0
    lc_tot = 0
    for L in L_vals:
        R = Fraction(1) - L
        S = L if L < R else R
        T = L if L > R else R
        for df in [Fraction(1, 2), Fraction(3, 4), Fraction(1)]:
            d = S * df
            if d >= T:
                continue
            v = d * d
            for k in k_vals:
                lc_tot += 1
                if hermite_bound(L, d, v, k, neg_mode=neg_mode) == (d ** (2 * k)):
                    lc_ok += 1
    print(f"LOWER_CORNER={lc_ok}/{lc_tot}")
    if lc_ok == lc_tot:
        passed += 1
    else:
        failed += 1

    # 7. Dominance over H132 lower bound: H_{2k}(L,d,v) >= M_{2k}^min(L,d,v)
    dom_ok = 0
    dom_tot = 0
    for L in L_vals:
        R = Fraction(1) - L
        dmax = Fraction(2) * L * R
        for df in d_fracs:
            d = dmax * df
            vmin = vmin_func(L, d)
            vmax = d / Fraction(2)
            for vf in [Fraction(0), Fraction(1, 2), Fraction(1)]:
                v = vmin + (vmax - vmin) * vf
                for k in [2, 3, 4]:
                    dom_tot += 1
                    hi = hermite_bound(L, d, v, k, neg_mode=neg_mode)
                    lo = h132_min_formula(L, d, v, k)
                    if hi >= lo:
                        dom_ok += 1
    print(f"DOM_OVER_MIN={dom_ok}/{dom_tot}")
    if dom_ok == dom_tot:
        passed += 1
    else:
        failed += 1

    # 8. Exact witnesses:
    #    Asym: L=4/5, R=1/5, d=1/5, v=7/100 => c=3/20, pT=1/13, p_same=10/39, p_opp=2/3
    #    Sym:  L=1/2, R=1/2, d=1/5, v=7/100 => c=1/10, p_end=1/4, p_mid=3/4
    w_ok = True
    for k in k_vals:
        wa = hermite_bound(Fraction(4, 5), Fraction(1, 5), Fraction(7, 100), k, neg_mode=neg_mode)
        ws = hermite_bound(Fraction(1, 2), Fraction(1, 5), Fraction(7, 100), k, neg_mode=neg_mode)
        if wa != mu_law(asym_law(Fraction(4, 5), Fraction(1, 5), Fraction(7, 100)), 2 * k):
            w_ok = False
        if ws != mu_law(sym_law(Fraction(1, 5), Fraction(7, 100)), 2 * k):
            w_ok = False
        print(f"WITNESS k={k} asym_H={wa} sym_H={ws}")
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
