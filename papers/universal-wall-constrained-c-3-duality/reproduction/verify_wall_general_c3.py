from fractions import Fraction
import sys

def phi_t3(t): return t ** 3
def dphi_t3(t): return Fraction(3) * (t ** 2)
def ddphi_t3(t): return Fraction(6) * t

def phi_t4(t): return t ** 4
def dphi_t4(t): return Fraction(4) * (t ** 3)
def ddphi_t4(t): return Fraction(12) * (t ** 2)

def phi_t5(t): return t ** 5
def dphi_t5(t): return Fraction(5) * (t ** 4)
def ddphi_t5(t): return Fraction(20) * (t ** 3)

def phi_res_pos(t): return Fraction(1) / (Fraction(1) - t / Fraction(2))
def dphi_res_pos(t):
    u = Fraction(1) - t / Fraction(2)
    return Fraction(1, 2) / (u * u)
def ddphi_res_pos(t):
    u = Fraction(1) - t / Fraction(2)
    return Fraction(1, 2) / (u * u * u)

def phi_cosh3(t):
    t2 = t * t
    return Fraction(1) + t2 / Fraction(2) + (t2 * t2) / Fraction(24) + (t2 * t2 * t2) / Fraction(720)
def dphi_cosh3(t):
    t2 = t * t
    return t + (t * t2) / Fraction(6) + (t * t2 * t2) / Fraction(120)
def ddphi_cosh3(t):
    t2 = t * t
    return Fraction(1) + t2 / Fraction(2) + (t2 * t2) / Fraction(24)

def phi_res_neg(t): return Fraction(1) / (Fraction(1) + t)
def dphi_res_neg(t):
    u = Fraction(1) + t
    return -Fraction(1) / (u * u)
def ddphi_res_neg(t):
    u = Fraction(1) + t
    return Fraction(2) / (u * u * u)

UPPER_FUNCS = [
    ("t^3", phi_t3, dphi_t3, ddphi_t3),
    ("t^4", phi_t4, dphi_t4, ddphi_t4),
    ("t^5", phi_t5, dphi_t5, ddphi_t5),
    ("(1-t/2)^-1", phi_res_pos, dphi_res_pos, ddphi_res_pos),
    ("cosh_3(t)", phi_cosh3, dphi_cosh3, ddphi_cosh3),
]
LOWER_FUNCS = [
    ("(1+t)^-1", phi_res_neg, dphi_res_neg, ddphi_res_neg),
]
ALL_FUNCS = UPPER_FUNCS + LOWER_FUNCS

def wall_params(L, d, v):
    R = Fraction(1) - L
    T = L if L >= R else R
    S = L if L <= R else R
    w = (S * (d - Fraction(2) * v)) / (Fraction(2) * S * T - d)
    pS = d / (Fraction(2) * S)
    q = Fraction(1) - pS
    pT = (d / Fraction(2) - w * q) / (T - w)
    pw = q - pT
    return S, T, w, pT, pw, pS

def wall_law(L, d, v):
    R = Fraction(1) - L
    S, T, w, pT, pw, pS = wall_params(L, d, v)
    if L >= R:
        return [(-L, pT), (-w, pw), (R, pS)]
    return [(-L, pS), (w, pw), (R, pT)]

def dual_coeffs(phi, dphi, S, w, T, neg_mode=False):
    a2 = (phi(T) - phi(w) - dphi(w) * (T - w)) / ((T - w) * (T - w))
    b_minus = dphi(w) - Fraction(2) * a2 * w
    a0 = phi(w) - w * dphi(w) + a2 * w * w
    b_plus = (phi(S) - a0 - a2 * S * S) / S
    if neg_mode:
        b_plus = b_plus + Fraction(1, 10)
    return a0, b_plus, b_minus, a2

def eval_Q(a0, b_plus, a2, t):
    return a0 + b_plus * t + a2 * t * t

def eval_P(a0, b_minus, a2, t):
    return a0 + b_minus * t + a2 * t * t

def g_aux(phi, dphi, a2, t):
    return phi(t) - t * dphi(t) + a2 * t * t

def main():
    args = sys.argv[1:]
    unknown = [a for a in args if a != "--negative"]
    if unknown:
        print(f"ERROR: unsupported argument(s): {' '.join(unknown)}", file=sys.stderr)
        sys.exit(2)
    neg_mode = "--negative" in args
    cases = [
        (Fraction(4, 5), Fraction(3, 10), Fraction(13, 100)),
        (Fraction(4, 5), Fraction(3, 10), Fraction(3, 25)),
        (Fraction(4, 5), Fraction(1, 4), Fraction(8, 100)),
        (Fraction(3, 4), Fraction(3, 10), Fraction(10, 100)),
        (Fraction(7, 10), Fraction(7, 20), Fraction(13, 100)),
        (Fraction(1, 5), Fraction(3, 10), Fraction(13, 100)),
        (Fraction(4, 5), Fraction(1, 5), Fraction(1, 25)),
    ]
    seam_cases = [
        (Fraction(4, 5), Fraction(3, 10)),
        (Fraction(3, 4), Fraction(3, 10)),
    ]

    passed = 0
    failed = 0

    def record(name, ok, detail):
        nonlocal passed, failed
        if ok:
            passed += 1
            print(f"[PASS] {name}: {detail}")
        else:
            failed += 1
            print(f"[FAIL] {name}: {detail}")

    # 1. Exact simultaneous attainment & law validity
    ok_att = 0
    tot_att = 0
    for L, d, v in cases:
        R = Fraction(1) - L
        law = wall_law(L, d, v)
        S, T, w, pT, pw, pS = wall_params(L, d, v)
        law_ok = (
            sum(p for _, p in law) == Fraction(1)
            and all(p >= Fraction(0) and -L <= y <= R for y, p in law)
            and sum(p * y for y, p in law) == Fraction(0)
            and sum(p * abs(y) for y, p in law) == d
            and sum(p * y * y for y, p in law) == v
            and S <= w < T
        )
        for fname, phi, dphi, ddphi in ALL_FUNCS:
            tot_att += 1
            W = pT * phi(T) + pw * phi(w) + pS * phi(S)
            E = sum(p * phi(abs(y)) for y, p in law)
            if neg_mode and fname == "t^3" and (L, d, v) == cases[0]:
                W = W + Fraction(1, 1000)
            if law_ok and W == E:
                ok_att += 1
    record("WALL_GEN_ATT", ok_att == tot_att, f"{ok_att}/{tot_att}")

    # 2. Dual expectation identity
    ok_dual = 0
    tot_dual = 0
    for L, d, v in cases:
        S, T, w, pT, pw, pS = wall_params(L, d, v)
        for fname, phi, dphi, ddphi in ALL_FUNCS:
            tot_dual += 1
            a0, bp, bm, a2 = dual_coeffs(phi, dphi, S, w, T, neg_mode=(neg_mode and fname == "t^4"))
            dual_val = a0 + (bp + bm) * d / Fraction(2) + a2 * v
            W = pT * phi(T) + pw * phi(w) + pS * phi(S)
            if dual_val == W:
                ok_dual += 1
    record("DUAL_ID", ok_dual == tot_dual, f"{ok_dual}/{tot_dual}")

    # 3. Auxiliary function monotonicity g'(t) = t*(2a2 - phi''(t)) >= 0 and S*h'(S) = g(S) - g(w) <= 0
    ok_aux = 0
    tot_aux = 0
    for L, d, v in cases:
        S, T, w, pT, pw, pS = wall_params(L, d, v)
        for fname, phi, dphi, ddphi in UPPER_FUNCS:
            tot_aux += 1
            a0, bp, bm, a2 = dual_coeffs(phi, dphi, S, w, T)
            sh_prime = phi(S) - a0 + a2 * S * S - S * dphi(S)
            g_diff = g_aux(phi, dphi, a2, S) - g_aux(phi, dphi, a2, w)
            gp_ok = True
            for j in range(0, 7):
                t = S + (w - S) * Fraction(j, 6)
                if t * (Fraction(2) * a2 - ddphi(t)) < Fraction(0):
                    gp_ok = False
            cond = (sh_prime == g_diff) and (sh_prime <= Fraction(0)) and gp_ok
            if neg_mode and fname == "t^5":
                cond = (sh_prime > Fraction(0))
            if cond:
                ok_aux += 1
    record("AUX_G_MONOTONE", ok_aux == tot_aux, f"{ok_aux}/{tot_aux}")

    # 4. Short-side residual Q(t) - phi(t) >= 0 on [0, S] for phi''' >= 0
    ok_short = 0
    tot_short = 0
    for L, d, v in cases:
        S, T, w, pT, pw, pS = wall_params(L, d, v)
        for fname, phi, dphi, ddphi in UPPER_FUNCS:
            a0, bp, bm, a2 = dual_coeffs(phi, dphi, S, w, T)
            for j in range(0, 7):
                tot_short += 1
                t = S * Fraction(j, 6)
                res = eval_Q(a0, bp, a2, t) - phi(t)
                if neg_mode and fname == "(1-t/2)^-1" and j == 0:
                    res = Fraction(-1)
                if res >= Fraction(0):
                    ok_short += 1
    record("SHORT_RES_POS", ok_short == tot_short, f"{ok_short}/{tot_short}")

    # 5. Long-side residual P_{w,T}(t) - phi(t) >= 0 on [0, T] for phi''' >= 0
    ok_long = 0
    tot_long = 0
    for L, d, v in cases:
        S, T, w, pT, pw, pS = wall_params(L, d, v)
        for fname, phi, dphi, ddphi in UPPER_FUNCS:
            a0, bp, bm, a2 = dual_coeffs(phi, dphi, S, w, T)
            for j in range(0, 9):
                tot_long += 1
                t = T * Fraction(j, 8)
                res = eval_P(a0, bm, a2, t) - phi(t)
                if neg_mode and fname == "cosh_3(t)" and j == 2:
                    res = Fraction(-1)
                if res >= Fraction(0):
                    ok_long += 1
    record("LONG_RES_POS", ok_long == tot_long, f"{ok_long}/{tot_long}")

    # 6. Reverse-sign lower bound residuals for phi''' <= 0: (1+t)^-1
    ok_rev = 0
    tot_rev = 0
    for L, d, v in cases:
        S, T, w, pT, pw, pS = wall_params(L, d, v)
        for fname, phi, dphi, ddphi in LOWER_FUNCS:
            tot_rev += 1
            a0, bp, bm, a2 = dual_coeffs(phi, dphi, S, w, T)
            sh_prime = phi(S) - a0 + a2 * S * S - S * dphi(S)
            short_ok = all(eval_Q(a0, bp, a2, S * Fraction(j, 6)) - phi(S * Fraction(j, 6)) <= Fraction(0) for j in range(0, 7))
            long_ok = all(eval_P(a0, bm, a2, T * Fraction(j, 8)) - phi(T * Fraction(j, 8)) <= Fraction(0) for j in range(0, 9))
            ok_case = (sh_prime >= Fraction(0)) and short_ok and long_ok
            if neg_mode and L == Fraction(4, 5) and v == Fraction(13, 100):
                ok_case = False
            if ok_case:
                ok_rev += 1
    record("REVERSE_LOWER", ok_rev == tot_rev, f"{ok_rev}/{tot_rev}")

    # 7. Exact C^0 seam with H_phi at v = d - S*T (w = c = S)
    ok_seam = 0
    tot_seam = 0
    for L, d in seam_cases:
        R = Fraction(1) - L
        T = L if L >= R else R
        S = L if L <= R else R
        v_seam = d - S * T
        S2, T2, w, pT, pw, pS = wall_params(L, d, v_seam)
        c = (T * d - v_seam) / (T - d)
        pT_H = (d - c) / (T - c)
        for fname, phi, dphi, ddphi in ALL_FUNCS:
            tot_seam += 1
            W = pT * phi(T) + pw * phi(w) + pS * phi(S)
            H = pT_H * phi(T) + (Fraction(1) - pT_H) * phi(c)
            if w == S and c == S and W == H:
                ok_seam += 1
    record("SEAM_C0", ok_seam == tot_seam, f"{ok_seam}/{tot_seam}")

    # 8. Exact witness table at (L, R, d, v) = (4/5, 1/5, 3/10, 13/100)
    L0, d0, v0 = Fraction(4, 5), Fraction(3, 10), Fraction(13, 100)
    S0, T0, w0, pT0, pw0, pS0 = wall_params(L0, d0, v0)
    c0 = (T0 * d0 - v0) / (T0 - d0)
    pT_H0 = (d0 - c0) / (T0 - c0)
    print(f"WITNESS: L={L0}, R={Fraction(1)-L0}, d={d0}, v={v0}, w={w0}, pT={pT0}, pw={pw0}, pS={pS0}, cH={c0}, pTH={pT_H0}")
    w_ok = True
    for fname, phi, dphi, ddphi in ALL_FUNCS:
        W0 = pT0 * phi(T0) + pw0 * phi(w0) + pS0 * phi(S0)
        H0 = pT_H0 * phi(T0) + (Fraction(1) - pT_H0) * phi(c0)
        a0, bp, bm, a2 = dual_coeffs(phi, dphi, S0, w0, T0)
        sh0 = phi(S0) - a0 + a2 * S0 * S0 - S0 * dphi(S0)
        print(f"  {fname}: W={W0} H={H0} diff={H0 - W0} Sh'(S)={sh0}")
        if fname in ["t^3", "t^4", "t^5", "(1-t/2)^-1", "cosh_3(t)"] and not (W0 < H0 and sh0 < Fraction(0)):
            w_ok = False
        if fname == "(1+t)^-1" and not (W0 > H0 and sh0 > Fraction(0)):
            w_ok = False
    record("WITNESS_STRICT", w_ok, "strict tightening/raising verified")

    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    if failed > 0:
        sys.exit(2)

if __name__ == "__main__":
    main()
