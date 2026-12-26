from fractions import Fraction
import sys

def phi_pow(p):
    return lambda t: t ** p

def dphi_pow(p):
    return lambda t: Fraction(p) * (t ** (p - 1))

def phi_res(theta):
    return lambda t: Fraction(1) / (Fraction(1) - theta * t)

def dphi_res(theta):
    return lambda t: theta / ((Fraction(1) - theta * t) ** 2)

def phi_cosh_trunc(lam, M):
    def f(t):
        total = Fraction(0)
        fact = 1
        for m in range(M + 1):
            if m > 0:
                fact *= (2 * m - 1) * (2 * m)
            total += ((lam * t) ** (2 * m)) / Fraction(fact)
        return total
    return f

def dphi_cosh_trunc(lam, M):
    def df(t):
        total = Fraction(0)
        fact = 1
        for m in range(1, M + 1):
            if m == 1:
                fact = 1
            else:
                fact *= (2 * m - 2) * (2 * m - 1)
            total += lam * ((lam * t) ** (2 * m - 1)) / Fraction(fact)
        return total
    return df

def hermite_coeffs_gen(T, c, phi, dphi):
    denom = (T - c) * (T - c)
    fc = phi(c)
    fT = phi(T)
    dfc = dphi(c)
    a2 = (fT - fc - dfc * (T - c)) / denom
    a1 = dfc - Fraction(2) * a2 * c
    a0 = fc - a1 * c - a2 * c * c
    return a0, a1, a2

def hermite_bound_gen(L, d, v, phi, neg_mode=False):
    R = Fraction(1) - L
    T = L if L > R else R
    c = (T * d - v) / (T - d)
    pT = (d - c) / (T - c)
    if neg_mode:
        pT = pT / Fraction(2)
    return pT * phi(T) + (Fraction(1) - pT) * phi(c)

def eval_law_abs(law, phi):
    total = Fraction(0)
    for y, p in law:
        total += p * phi(abs(y))
    return total

def mad_law(law):
    return sum(p * abs(y) for y, p in law)

def mu_law(law, power):
    return sum(p * (y ** power) for y, p in law)

def is_valid_law(law, L, R):
    if sum(p for _, p in law) != Fraction(1):
        return False
    for y, p in law:
        if p < Fraction(0) or y < -L or y > R:
            return False
    return mu_law(law, 1) == Fraction(0)

def vmin_func(L, d):
    R = Fraction(1) - L
    S = L if L < R else R
    if d <= S:
        return d * d
    return (S * S * d) / (Fraction(2) * S - d)

def sym_law(d, v):
    T = Fraction(1, 2)
    c = (T * d - v) / (T - d)
    pT = (d - c) / (T - c)
    pm = Fraction(1) - pT
    return [(-T, pT / Fraction(2)), (-c, pm / Fraction(2)), (c, pm / Fraction(2)), (T, pT / Fraction(2))]

def asym_law(L, d, v):
    R = Fraction(1) - L
    T = L if L > R else R
    c = (T * d - v) / (T - d)
    pT = (d - c) / (T - c)
    po = d / (Fraction(2) * c)
    ps = Fraction(1) - pT - po
    if R <= L:
        return [(-L, pT), (-c, ps), (c, po)]
    return [(-c, po), (c, ps), (R, pT)]

def run_checks(neg_mode=False):
    passed = 0
    failed = 0
    test_phis = [
        ("t3", phi_pow(3), dphi_pow(3), True),
        ("t4", phi_pow(4), dphi_pow(4), True),
        ("t5", phi_pow(5), dphi_pow(5), True),
        ("res_half", phi_res(Fraction(1, 2)), dphi_res(Fraction(1, 2)), True),
        ("cosh_M3", phi_cosh_trunc(Fraction(1), 3), dphi_cosh_trunc(Fraction(1), 3), True),
    ]

    # 1. Symmetric exact attainment on T_{1/2} for all 5 test functions
    sym_ok = 0
    sym_tot = 0
    Lh = Fraction(1, 2)
    for _, phi, _, _ in test_phis:
        for df in [Fraction(1, 5), Fraction(2, 5), Fraction(4, 5)]:
            d = Fraction(1, 2) * df
            vmin = vmin_func(Lh, d)
            vmax = d / Fraction(2)
            for vf in [Fraction(0), Fraction(1, 2), Fraction(1)]:
                v = vmin + (vmax - vmin) * vf
                law = sym_law(d, v)
                ok_basic = is_valid_law(law, Lh, Lh) and (mad_law(law) == d) and (mu_law(law, 2) == v)
                sym_tot += 1
                if ok_basic and (eval_law_abs(law, phi) == hermite_bound_gen(Lh, d, v, phi, neg_mode=neg_mode)):
                    sym_ok += 1
    print(f"SYM_GEN={sym_ok}/{sym_tot}")
    if sym_ok == sym_tot:
        passed += 1
    else:
        failed += 1

    # 2. Asymmetric exact 3-point attainment for all 5 test functions
    asym_ok = 0
    asym_tot = 0
    for L in [Fraction(4, 5), Fraction(3, 4), Fraction(2, 3)]:
        R = Fraction(1) - L
        T = L if L > R else R
        S = L if L < R else R
        d = Fraction(2) * S * T * Fraction(1, 2)
        vmin = vmin_func(L, d)
        vmax = d / Fraction(2)
        for vf in [Fraction(0), Fraction(1, 2), Fraction(3, 4)]:
            v = vmin + (vmax - vmin) * vf
            c = (T * d - v) / (T - d)
            if c <= Fraction(0) or c > S:
                continue
            pT = (d - c) / (T - c)
            po = d / (Fraction(2) * c)
            if Fraction(1) - pT - po < Fraction(0):
                continue
            law = asym_law(L, d, v)
            ok_basic = is_valid_law(law, L, R) and (mad_law(law) == d) and (mu_law(law, 2) == v)
            for _, phi, _, _ in test_phis:
                asym_tot += 1
                if ok_basic and (eval_law_abs(law, phi) == hermite_bound_gen(L, d, v, phi, neg_mode=neg_mode)):
                    asym_ok += 1
    print(f"ASYM_GEN={asym_ok}/{asym_tot}")
    if asym_ok == asym_tot and asym_tot > 0:
        passed += 1
    else:
        failed += 1

    # 3. Hermite majorant residual P(t) - phi(t) >= 0 on [0, T] for all 5 test functions
    res_ok = 0
    res_tot = 0
    for L in [Fraction(4, 5), Fraction(2, 3), Fraction(1, 2)]:
        R = Fraction(1) - L
        T = L if L > R else R
        c = T * Fraction(1, 4)
        for _, phi, dphi, _ in test_phis:
            a0, a1, a2 = hermite_coeffs_gen(T, c, phi, dphi)
            res_tot += 1
            good = True
            for i in range(17):
                t = (T * Fraction(i)) / Fraction(16)
                val = a0 + a1 * t + a2 * t * t - phi(t)
                if val < Fraction(0):
                    good = False
            if good:
                res_ok += 1
    print(f"RESIDUAL_POS={res_ok}/{res_tot}")
    if res_ok == res_tot:
        passed += 1
    else:
        failed += 1

    # 4. Reverse inequality check: phi(t) = 1/(1+t) has phi''' < 0, so P(t) <= phi(t) on [0, T]
    rev_ok = 0
    rev_tot = 0
    phi_inv = lambda t: Fraction(1) / (Fraction(1) + t)
    dphi_inv = lambda t: Fraction(-1) / ((Fraction(1) + t) ** 2)
    for L in [Fraction(4, 5), Fraction(2, 3), Fraction(1, 2)]:
        R = Fraction(1) - L
        T = L if L > R else R
        for cf in [Fraction(1, 5), Fraction(2, 5), Fraction(3, 5)]:
            c = T * cf
            a0, a1, a2 = hermite_coeffs_gen(T, c, phi_inv, dphi_inv)
            rev_tot += 1
            good = True
            for i in range(17):
                t = (T * Fraction(i)) / Fraction(16)
                val = phi_inv(t) - (a0 + a1 * t + a2 * t * t)
                if val < Fraction(0):
                    good = False
            if good:
                rev_ok += 1
    print(f"REVERSE_RES={rev_ok}/{rev_tot}")
    if rev_ok == rev_tot:
        passed += 1
    else:
        failed += 1

    # 5. Exact dual expectation identity a0 + a1*d + a2*v == H_phi(L, d, v)
    id_ok = 0
    id_tot = 0
    for L in [Fraction(4, 5), Fraction(2, 3), Fraction(1, 2)]:
        R = Fraction(1) - L
        T = L if L > R else R
        S = L if L < R else R
        d = Fraction(2) * S * T * Fraction(1, 2)
        vmin = vmin_func(L, d)
        v = vmin + (d / Fraction(2) - vmin) * Fraction(1, 2)
        c = (T * d - v) / (T - d)
        for _, phi, dphi, _ in test_phis:
            id_tot += 1
            a0, a1, a2 = hermite_coeffs_gen(T, c, phi, dphi)
            if (a0 + a1 * d + a2 * v) == hermite_bound_gen(L, d, v, phi, neg_mode=neg_mode):
                id_ok += 1
    print(f"DUAL_ID={id_ok}/{id_tot}")
    if id_ok == id_tot:
        passed += 1
    else:
        failed += 1

    # 6. Exact cubic remainder identity: P(t) - t^3 == (t - c)^2 * (T - t)
    cub_ok = 0
    cub_tot = 0
    for T in [Fraction(4, 5), Fraction(2, 3), Fraction(1, 2)]:
        c = T * Fraction(1, 3)
        a0, a1, a2 = hermite_coeffs_gen(T, c, phi_pow(3), dphi_pow(3))
        for i in range(11):
            t = (T * Fraction(i)) / Fraction(10)
            cub_tot += 1
            lhs = (a0 + a1 * t + a2 * t * t) - (t ** 3)
            rhs = ((t - c) ** 2) * (T - t)
            if neg_mode:
                rhs = rhs * Fraction(2)
            if lhs == rhs:
                cub_ok += 1
    print(f"CUBIC_EXACT={cub_ok}/{cub_tot}")
    if cub_ok == cub_tot:
        passed += 1
    else:
        failed += 1

    # 7. Exact dominance over lower-corner value phi(d) for all phi with phi''' >= 0
    dom_ok = 0
    dom_tot = 0
    for L in [Fraction(4, 5), Fraction(2, 3), Fraction(1, 2)]:
        R = Fraction(1) - L
        S = L if L < R else R
        d = S * Fraction(1, 2)
        vmin = d * d
        v = vmin + (d / Fraction(2) - vmin) * Fraction(1, 2)
        for _, phi, _, _ in test_phis:
            dom_tot += 1
            hi = hermite_bound_gen(L, d, v, phi, neg_mode=neg_mode)
            lo = phi(d)
            if hi > lo:
                dom_ok += 1
    print(f"DOM_OVER_PHID={dom_ok}/{dom_tot}")
    if dom_ok == dom_tot:
        passed += 1
    else:
        failed += 1

    # 8. Exact witness table at (L, R, d, v) = (4/5, 1/5, 1/5, 7/100), c=3/20, pT=1/13
    Lw, dw, vw = Fraction(4, 5), Fraction(1, 5), Fraction(7, 100)
    law_w = asym_law(Lw, dw, vw)
    w_ok = True
    for name, phi, _, _ in test_phis:
        hv = hermite_bound_gen(Lw, dw, vw, phi, neg_mode=neg_mode)
        ev = eval_law_abs(law_w, phi)
        if hv != ev:
            w_ok = False
        print(f"WITNESS {name}={hv}")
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
