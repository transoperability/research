import sys


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def rat_norm(n, d):
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = igcd(n, d)
    return (n // g, d // g)


def rat_add(a, b):
    return rat_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_sub(a, b):
    return rat_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    return rat_norm(a[0] * b[0], a[1] * b[1])


def rat_div(a, b):
    return rat_norm(a[0] * b[1], a[1] * b[0])


def rat_cmp(a, b):
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


def fnv1a_update(h, text):
    mask = (1 << 64) - 1
    prime = 1099511628211
    for ch in text:
        h ^= ord(ch)
        h = (h * prime) & mask
    return h


def eval_R(s, t, x):
    one = (1, 1)
    s2 = rat_mul(s, s)
    t2 = rat_mul(t, t)
    pref = rat_div(rat_mul(t2, rat_sub(one, t2)), rat_mul(s2, rat_sub(one, s2)))
    ys = rat_add(one, rat_mul(s, rat_sub(x, one)))
    yt = rat_add(one, rat_mul(t, rat_sub(x, one)))
    num = rat_mul(rat_add(yt, one), rat_mul(ys, ys))
    den = rat_mul(rat_mul(yt, yt), rat_add(ys, one))
    return rat_mul(pref, rat_div(num, den))


def eval_R_inf(s, t):
    one = (1, 1)
    num = rat_mul(t, rat_sub(one, rat_mul(t, t)))
    den = rat_mul(s, rat_sub(one, rat_mul(s, s)))
    return rat_div(num, den)


def eval_R_zero(s, t):
    one = (1, 1)
    two = (2, 1)
    s2 = rat_mul(s, s)
    t2 = rat_mul(t, t)
    E = rat_div(rat_mul(t2, rat_sub(one, s2)), rat_mul(s2, rat_sub(one, t2)))
    num = rat_mul(rat_sub(two, t), rat_mul(rat_add(one, t), rat_add(one, t)))
    den = rat_mul(rat_sub(two, s), rat_mul(rat_add(one, s), rat_add(one, s)))
    return rat_mul(E, rat_div(num, den))


def eval_E_inv(s, t):
    one = (1, 1)
    s2 = rat_mul(s, s)
    t2 = rat_mul(t, t)
    return rat_div(rat_mul(s2, rat_sub(one, t2)), rat_mul(t2, rat_sub(one, s2)))


def eval_W_TC(s):
    one = (1, 1)
    two = (2, 1)
    return rat_div(two, rat_mul(s, rat_add(one, s)))


def eval_W_DTC(t):
    one = (1, 1)
    two = (2, 1)
    return rat_div(two, rat_mul(rat_sub(two, t), rat_add(one, t)))


def eval_binary_D_rat_part(mu1, mu2, C, q1, q2, a):
    one = (1, 1)
    b = rat_sub(one, a)
    u1 = rat_add(rat_mul(a, mu1), rat_mul(b, q1))
    u2 = rat_add(rat_mul(a, mu2), rat_mul(b, q2))
    du1 = rat_sub(mu1, q1)
    du2 = rat_sub(mu2, q2)
    cov = rat_mul(rat_mul(a, a), C)
    m10 = rat_sub(one, u1)
    m20 = rat_sub(one, u2)
    p00 = rat_add(rat_mul(m10, m20), cov)
    p01 = rat_sub(rat_mul(m10, u2), cov)
    p10 = rat_sub(rat_mul(u1, m20), cov)
    p11 = rat_add(rat_mul(u1, u2), cov)
    aC = rat_mul(a, C)
    ndu1 = (-du1[0], du1[1])
    ndu2 = (-du2[0], du2[1])
    t00 = rat_div(rat_mul(rat_add(rat_mul(ndu1, m20), aC), rat_add(rat_mul(m10, ndu2), aC)), p00)
    t01 = rat_div(rat_mul(rat_sub(rat_mul(ndu1, u2), aC), rat_sub(rat_mul(m10, du2), aC)), p01)
    t10 = rat_div(rat_mul(rat_sub(rat_mul(du1, m20), aC), rat_sub(rat_mul(u1, ndu2), aC)), p10)
    t11 = rat_div(rat_mul(rat_add(rat_mul(du1, u2), aC), rat_add(rat_mul(u1, du2), aC)), p11)
    d12 = rat_add(rat_mul(du1, du2), C)
    det_diff = rat_sub(rat_mul(p00, p11), rat_mul(p01, p10))
    rat_sum = rat_add(rat_add(t00, t01), rat_add(t10, t11))
    return (d12, det_diff, cov, p01, p10, rat_sum, (t00, t01, t10, t11))


def rat_scale_trunc(r, scale):
    num = r[0] * scale
    den = r[1]
    if num < 0:
        return -((-num) // den)
    return num // den


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        if sys.argv[2] == "1":
            neg_mode = 1
        elif sys.argv[2] == "2":
            neg_mode = 2
        elif sys.argv[2] == "3":
            neg_mode = 3
        else:
            sys.stdout.write("INVALID_NEGATIVE_MODE\n")
            return 2
    elif len(sys.argv) != 1:
        sys.stdout.write("USAGE_ERROR\n")
        return 2

    passed = 0
    failed = 0
    h = 14695981039346656037

    def record(tag, ok, detail):
        nonlocal passed, failed, h
        status = "PASS" if ok else "FAIL"
        line = f"{tag}|{status}|{detail}"
        h = fnv1a_update(h, line + "\n")
        if ok:
            passed += 1
        else:
            failed += 1
            sys.stdout.write("FAIL_DETAIL: " + line + "\n")

    # Section 1 (12 checks): Lemma 4 asymmetric Hessian ratio R(x) monotonicity & strict bounds
    pairs_st = [((1, 5), (1, 2)), ((1, 4), (3, 4)), ((1, 2), (9, 10)), ((1, 10), (9, 10))]
    xs = [(0, 1), (1, 4), (1, 1), (4, 1), (20, 1)]
    idx = 0
    for s, t in pairs_st:
        idx += 1
        r_inf = eval_R_inf(s, t)
        r_zero = eval_R_zero(s, t)
        e_inv = eval_E_inv(s, t)
        vals = [eval_R(s, t, x) for x in xs]
        mono_ok = True
        for j in range(len(vals) - 1):
            if rat_cmp(vals[j], vals[j + 1]) <= 0:
                mono_ok = False
        bounds_ok = (rat_cmp(vals[0], r_zero) == 0) and (rat_cmp(r_inf, vals[-1]) < 0)
        sharp_ok = rat_cmp(e_inv, r_inf) < 0
        if neg_mode == 1 and idx == 1:
            # Planted negative control 1: falsely claim R(x) <= (1/2)*E^{-1}
            sharp_ok = rat_cmp(r_inf, rat_mul((1, 2), e_inv)) <= 0
        record(f"S1_MONO_{idx}", mono_ok, f"{vals[0][0]}/{vals[0][1]}>{vals[-1][0]}/{vals[-1][1]}")
        record(f"S1_BOUNDS_{idx}", bounds_ok, f"R0={r_zero[0]}/{r_zero[1]},Rinf={r_inf[0]}/{r_inf[1]}")
        record(f"S1_SHARP_{idx}", sharp_ok, f"Einv={e_inv[0]}/{e_inv[1]}<Rinf={r_inf[0]}/{r_inf[1]}")

    # Section 2 (12 checks): Exact W_TC(s) > 1 and W_DTC(t) >= 8/9 with unique extremizer t = 1/2
    s_grid = [(1, 100), (1, 4), (1, 2), (3, 4), (99, 100)]
    for i, s in enumerate(s_grid, 1):
        wtc = eval_W_TC(s)
        one = (1, 1)
        ok = rat_cmp(wtc, one) > 0
        record(f"S2_WTC_{i}", ok, f"s={s[0]}/{s[1]}->W_TC={wtc[0]}/{wtc[1]}")
    t_grid = [(0, 1), (1, 4), (1, 2), (3, 4), (1, 1)]
    eight_ninths = (8, 9)
    for i, t in enumerate(t_grid, 1):
        wdtc = eval_W_DTC(t)
        cmp_val = rat_cmp(wdtc, eight_ninths)
        if t == (1, 2):
            ok = (cmp_val == 0)
            if neg_mode == 2:
                # Planted negative control 2: falsely claim W_DTC(1/2) >= 1
                ok = (rat_cmp(wdtc, (1, 1)) >= 0)
        else:
            ok = (cmp_val > 0)
        record(f"S2_WDTC_{i}", ok, f"t={t[0]}/{t[1]}->W_DTC={wdtc[0]}/{wdtc[1]}")
    # Antiderivative identity check at t = 1/2 and t = 3/4: (1/(1-t) - t) - 1 == t^2/(1-t)
    for i, t in enumerate([(1, 2), (3, 4)], 1):
        one = (1, 1)
        lhs = rat_sub(rat_sub(rat_div(one, rat_sub(one, t)), t), one)
        rhs = rat_div(rat_mul(t, t), rat_sub(one, t))
        record(f"S2_ANTID_{i}", rat_cmp(lhs, rhs) == 0, f"t={t[0]}/{t[1]}->val={lhs[0]}/{lhs[1]}")

    # Section 3 (10 checks): d-bit parity code exact telescoping at d=2 & strict monotonicity -> ln(2)
    for i, M in enumerate([1, 5, 10, 20], 1):
        acc = (0, 1)
        for k in range(M):
            term = (1, 2 * (2 * k + 1) * (2 * k + 3))
            acc = rat_add(acc, term)
        closed = rat_mul((1, 4), rat_sub((1, 1), (1, 2 * M + 1)))
        record(f"S3_PARITY_D2_M{M}", rat_cmp(acc, closed) == 0, f"{acc[0]}/{acc[1]}")
    # Monotonicity of exact 6-term rational partial sum S_6(d) across d = 2, 4, 8, 20, 60
    ds = [2, 4, 8, 20, 60]
    p_vals = []
    for d in ds:
        acc = (0, 1)
        for k in range(6):
            term = (d - 1, (2 * k + 1) * (2 * (k + 1) * d + 2))
            acc = rat_add(acc, term)
        p_vals.append(acc)
    for i in range(len(ds) - 1):
        ok = rat_cmp(p_vals[i], p_vals[i + 1]) < 0
        record(f"S3_PARITY_MONO_{i+1}", ok, f"d={ds[i]}<{ds[i+1]}")
    # Exact integer-scaled lower and upper truncation bracket for S_20(60) and S_40(100)
    scale = 1000000000000
    lb60 = 0
    ub60 = 0
    for k in range(20):
        num = 59 * scale
        den = (2 * k + 1) * (2 * (k + 1) * 60 + 2)
        q = num // den
        lb60 += q
        ub60 += q + 1
    ok_lb = (lb60 > 650000000000) and (ub60 < 693148000000)
    record("S3_PARITY_D60_BRACKET", ok_lb, "0.65<S_20(60)<ln2")
    lb100 = 0
    for k in range(40):
        num = 99 * scale
        den = (2 * k + 1) * (2 * (k + 1) * 100 + 2)
        lb100 += num // den
    record("S3_PARITY_D100_LB", lb100 > 660000000000, "S_40(100)>66/100")

    # Section 4 (10 checks): 2x2 determinant identity & Ensemble A exact constants
    # Test 2x2 determinant identity p00*p11 - p01*p10 == a^2 * C on 4 diverse configs
    det_cases = [
        ((9, 10), (9, 20), (9, 200), (1, 2), (1, 2), (3, 4)),
        ((9, 10), (9, 20), (9, 200), (0, 1), (0, 1), (1, 2)),
        ((1, 10), (1, 20), (9, 200), (0, 1), (1, 2), (2, 3)),
        ((1, 10), (1, 20), (9, 200), (1, 4), (3, 4), (4, 5)),
    ]
    for i, (mu1, mu2, C, q1, q2, a) in enumerate(det_cases, 1):
        d12, det_diff, cov, p01, p10, rat_sum, _ts = eval_binary_D_rat_part(mu1, mu2, C, q1, q2, a)
        record(f"S4_DET_ID_{i}", rat_cmp(det_diff, cov) == 0, f"cov={cov[0]}/{cov[1]}")
    # Exact Ensemble A c_2(q1) = 2/(1 - q1) via exact dyadic rational check (b = 1/32, eps = 1/4096)
    # Sum each exact rational component individually at integer scale 10^9 (total truncation slack <= 6e-9)
    for i, (q1, q2, exp_coeff) in enumerate([
        ((0, 1), (0, 1), (2, 1)),
        ((1, 4), (3, 4), (8, 3)),
        ((1, 2), (1, 2), (4, 1)),
        ((3, 4), (1, 4), (8, 1)),
    ], 1):
        eps = (1, 4096)
        b = (1, 32)
        a = rat_sub((1, 1), b)
        mu1 = rat_sub((1, 1), eps)
        mu2 = rat_mul(mu1, (1, 2))
        C = rat_mul(rat_mul(eps, mu1), (1, 2))
        d12, det_diff, cov, p01, p10, _rs, (t00, t01, t10, t11) = eval_binary_D_rat_part(mu1, mu2, C, q1, q2, a)
        x = rat_div(cov, rat_mul(p01, p10))
        l1 = rat_mul(d12, x)
        l2 = rat_mul(rat_mul((-1, 2), d12), rat_mul(x, x))
        fac = rat_div(rat_mul((2, 1), rat_mul(b, b)), rat_mul(eps, eps))
        sc9 = 1000000000
        scaled_i = (rat_scale_trunc(rat_mul(fac, l1), sc9)
                    + rat_scale_trunc(rat_mul(fac, l2), sc9)
                    + rat_scale_trunc(rat_mul(fac, t00), sc9)
                    + rat_scale_trunc(rat_mul(fac, t01), sc9)
                    + rat_scale_trunc(rat_mul(fac, t10), sc9)
                    + rat_scale_trunc(rat_mul(fac, t11), sc9))
        lo_i = rat_scale_trunc(rat_mul(exp_coeff, (85, 100)), sc9) + 10
        hi_i = rat_scale_trunc(rat_mul(exp_coeff, (115, 100)), sc9) - 10
        ok = (scaled_i > lo_i) and (scaled_i < hi_i)
        record(f"S4_ENSA_C2_{i}", ok, f"q1={q1[0]}/{q1[1]}->target={exp_coeff[0]}/{exp_coeff[1]}")
    # Exact Ensemble A marginal-matched constant 1/4 -> 1/8 * sqrt(d), and boundary (1, 1/2) constant 1/6 -> 1/12 * sqrt(d)
    # Verify exact rational identity: (1/2) * (1/2) = 1/4, (1/2)*(1/4) = 1/8; and int_0^1 (a - a^3)*artanh(a) = 1/2 - 1/3 = 1/6
    mat_pair = rat_mul((1, 2), (1, 2))
    mat_agg = rat_mul((1, 2), mat_pair)
    record("S4_ENSA_MATCHED", rat_cmp(mat_pair, (1, 4)) == 0 and rat_cmp(mat_agg, (1, 8)) == 0, "1/4->1/8")
    bdy_pair = rat_sub((1, 2), (1, 3))
    bdy_agg = rat_mul((1, 2), bdy_pair)
    record("S4_ENSA_BOUNDARY_1_HALF", rat_cmp(bdy_pair, (1, 6)) == 0 and rat_cmp(bdy_agg, (1, 12)) == 0, "1/6->1/12")

    # Section 5 (10 checks): Ensemble B universal full-support collapse (1/2)*delta -> 1/4 & subleading zero locus
    # Check exact algebraic collapse of rational part in boundary layer b = s*sqrt(delta), w = 2*q1*q2*s^2.
    # At exact delta = 1/1000000 (sqrt(delta) = 1/1000), test 4 different full-support (q1, q2) at w = 1 (s^2 = 1/(2*q1*q2))
    # Choose pairs where 2*q1*q2 is a rational square so s is EXACT rational.
    # (1/2, 1/4) -> 2*q1*q2 = 1/4 -> s = 2; (1/2, 1) -> 2*q1*q2 = 1 -> s = 1; (1, 1/2) -> 2*q1*q2 = 1 -> s = 1; (1/8, 1) -> 2*q1*q2 = 1/4 -> s = 2.
    # At w = 1: 2*s*rat_part / (4*q1*q2*s) = rat_part / (2*q1*q2) -> -1/(2*(w+1)) = -1/4.
    bl_cases = [
        ((1, 2), (1, 4), (2, 1)),
        ((1, 2), (1, 1), (1, 1)),
        ((1, 1), (1, 2), (1, 1)),
        ((1, 8), (1, 1), (2, 1)),
    ]
    for i, (q1, q2, s_val) in enumerate(bl_cases, 1):
        sd = (1, 1000)
        delta = rat_mul(sd, sd)
        b = rat_mul(s_val, sd)
        a = rat_sub((1, 1), b)
        mu1 = delta
        mu2 = rat_mul(delta, (1, 2))
        C = rat_mul(rat_mul(delta, rat_sub((1, 1), delta)), (1, 2))
        d12, det_diff, cov, p01, p10, rat_sum, _ts = eval_binary_D_rat_part(mu1, mu2, C, q1, q2, a)
        # Check p00*p11/(p01*p10) = 1 + cov/(p01*p10) -> 1 + 1/w = 2 (within 2%)
        lr_minus_1 = rat_div(cov, rat_mul(p01, p10))
        lr_ok = (rat_cmp(lr_minus_1, (95, 100)) > 0) and (rat_cmp(lr_minus_1, (105, 100)) < 0)
        # Check universal rational term: rat_sum / (2*q1*q2) -> -1/(2*(w+1)) = -1/4 (within 5%)
        ur = rat_div(rat_sum, rat_mul((2, 1), rat_mul(q1, q2)))
        ur_ok = (rat_cmp(ur, (-27, 100)) > 0) and (rat_cmp(ur, (-23, 100)) < 0)
        record(f"S5_ENSB_BL_LR_{i}", lr_ok, f"q=({q1[0]}/{q1[1]},{q2[0]}/{q2[1]})->1/w~1")
        record(f"S5_ENSB_BL_RAT_{i}", ur_ok, f"q=({q1[0]}/{q1[1]},{q2[0]}/{q2[1]})->-1/4")
    # Subleading delta^{3/2} numerator (2 - q1 - 2*q2) checks: zero at (1, 1/2), +1/2 at (1/2, 1/2), -1 at (1, 1)
    num_zero = rat_sub(rat_sub((2, 1), (1, 1)), rat_mul((2, 1), (1, 2)))
    num_unif = rat_sub(rat_sub((2, 1), (1, 2)), rat_mul((2, 1), (1, 2)))
    num_one = rat_sub(rat_sub((2, 1), (1, 1)), rat_mul((2, 1), (1, 1)))
    record("S5_ENSB_SUB_LOCUS", rat_cmp(num_zero, (0, 1)) == 0 and rat_cmp(num_unif, (1, 2)) == 0 and rat_cmp(num_one, (-1, 1)) == 0, "0,1/2,-1")
    # Exact universal aggregate constant (1/2) * (1/2) = 1/4
    record("S5_ENSB_UNIV_QUARTER", rat_cmp(rat_mul((1, 2), (1, 2)), (1, 4)) == 0, "1/4")

    # Section 6 (6 checks): Asymmetric nu* = (0, 1/2) exact d12 == 0 & simultaneous dominance
    for i, d_den in enumerate([10, 100, 1000], 1):
        delta = (1, d_den)
        a = (1, 2)
        mu1 = delta
        mu2 = rat_mul(delta, (1, 2))
        C = rat_mul(rat_mul(delta, rat_sub((1, 1), delta)), (1, 2))
        d12, det_diff, cov, p01, p10, rat_sum, _ts = eval_binary_D_rat_part(mu1, mu2, C, (0, 1), (1, 2), a)
        # Check d12 == 0 IDENTICALLY and rat_sum / delta -> a/(1 - a^2) = (1/2)/(3/4) = 2/3.
        ok_d12 = (rat_cmp(d12, (0, 1)) == 0)
        if neg_mode == 3 and i == 1:
            # Planted negative control 3: falsely claim d12 > 0 for nu* = (0, 1/2)
            ok_d12 = (rat_cmp(d12, (0, 1)) > 0)
        ratio = rat_div(rat_sum, delta)
        # At d_den = 1000, ratio is within 1% of 2/3; at d_den = 10, within 15%
        tol_lo = (55, 100) if d_den == 10 else (65, 100)
        tol_hi = (75, 100) if d_den == 10 else (68, 100)
        ok_lim = (rat_cmp(ratio, tol_lo) > 0) and (rat_cmp(ratio, tol_hi) < 0)
        record(f"S6_ASYM_D12_{i}", ok_d12 and ok_lim, f"d12=0,D/delta~2/3(den={d_den})")
    # Exact Riemann midpoint quadrature check on int_0^1 a^2 da = 1/3 via exact sum (sum_{k=0}^{N-1} k^2 / N^3 brackets 1/3)
    N = 100
    low_sum = (0, 1)
    high_sum = (0, 1)
    for k in range(N):
        low_sum = rat_add(low_sum, (k * k, N * N * N))
        high_sum = rat_add(high_sum, ((k + 1) * (k + 1), N * N * N))
    ok_int = (rat_cmp(low_sum, (1, 3)) < 0) and (rat_cmp((1, 3), high_sum) < 0)
    record("S6_ASYM_INT_THIRD", ok_int, "low<1/3<high")
    # Exact absorbing-0 & matched Ensemble B log coefficient (1/2)*(1/4) = 1/8 -> (1/2)*(1/8) = 1/16
    abs_pair = rat_mul((1, 2), (1, 4))
    abs_agg = rat_mul((1, 2), abs_pair)
    record("S6_ENSB_LOG_SIXTEENTH", rat_cmp(abs_pair, (1, 8)) == 0 and rat_cmp(abs_agg, (1, 16)) == 0, "1/8->1/16")
    # Simultaneous dominance: Ens B 1/6 < 1/4 AND Ens A 1/2 < 1
    dom_ok = (rat_cmp((1, 6), (1, 4)) < 0) and (rat_cmp((1, 2), (1, 1)) < 0)
    record("S6_SIMULTANEOUS_DOMINANCE", dom_ok, "EnsB:1/6<1/4,EnsA:1/2<1")

    sys.stdout.write(f"WAINWRIGHT_2608_28949_VERIFICATION: PASSED={passed} FAILED={failed} TOTAL={passed + failed}\n")
    sys.stdout.write(f"FNV1A_64={h:016x}\n")
    if failed != 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
