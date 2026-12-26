"""Exact 3-adic verifier for MOD202755595904452569706561330872953769-TRICOSIC.

Certifies the fourth and final level of the four-level tricosic window (m = 23) at
precision 3^74 = 202755595904452569706561330872953769 (M_D = 3^71, mod 81),
using the division-free 3-adic polynomial shift-lifting engine at B = 3^15.

CLI flags:
  (no args)     Run all exact checks (exit 0 on pass, 1 on failure).
  --mutate 1    Negative control: flip expected c_23_mod_D by +1 (exit 1).
  --mutate 2    Negative control: perturb Q81_23_count 50 -> 49 (exit 1).
  --mutate 3    Negative control: perturb B15_defect_mod_3p75 by +1 (exit 1).
  --negative    Alias for --mutate 1.
  Any unknown or out-of-range flag prints usage to stderr and exits with code 2.

Pure Python standard library (fractions, math, sys). Read-only, zero floats,
zero asserts, deterministic across standard and -O modes.
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 74
MOD_D = 3 ** 71
MOD_PREV = 3 ** 73
MOD_CHK = 3 ** 75
N_SERIES = 120
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 15

PASSED = 0
FAILED = 0


def check(label, got, expected):
    global PASSED, FAILED
    if got == expected:
        PASSED += 1
    else:
        FAILED += 1
        print(f"FAIL: {label} (got={got}, expected={expected})")


def v3(n):
    if n == 0:
        return 999
    n = abs(n)
    c = 0
    while n % 3 == 0:
        n //= 3
        c += 1
    return c


def catalan(j):
    return math.comb(2 * j, j) // (j + 1)


def hensel_S_mod(N, mod):
    c3 = [0] * (N + 1)
    c3[0] = (-20) % mod
    c3[1] = 4 % mod
    c2 = [0] * (N + 1)
    c2[0] = 4 % mod
    c2[1] = 16 % mod
    c2[2] = 2 % mod
    c1 = [0] * (N + 1)
    c1[2] = (-4) % mod
    c1[3] = (-4) % mod
    c0 = [0] * (N + 1)
    c0[4] = 1 % mod
    inv4 = pow(4, -1, mod)
    p0 = [0] * (N + 1)
    r0 = [0] * (N + 1)
    P = [0] * (N + 1)
    R = [0] * (N + 1)
    P[0] = 20 % mod
    R[0] = 4 % mod
    for k in range(1, N + 1):
        s0 = sum(r0[i] * R[k - i] for i in range(k)) % mod
        r0[k] = ((c0[k] - s0) * inv4) % mod
        s1 = (sum(p0[i] * R[k - i] for i in range(k)) - sum(r0[i] * P[k - i] for i in range(k + 1))) % mod
        p0[k] = ((c1[k] - s1) * inv4) % mod
        P[k] = (p0[k] - c3[k]) % mod
        s2 = sum(p0[i] * P[k - i] for i in range(k + 1)) % mod
        R[k] = (c2[k] - r0[k] + s2) % mod
    rho = [0] * (N + 1)
    rho[0] = 2
    for k in range(1, N + 1):
        conv = sum(rho[i] * rho[k - i] for i in range(1, k)) % mod
        rho[k] = ((R[k] - conv) * inv4) % mod
    return [((P[k] + 2 * rho[k]) * inv4) % mod for k in range(N + 1)]


def pow_gamma_series(two_p, N, mod):
    out = [0] * (N + 1)
    num = 1
    den = 1
    out[0] = 1
    for k in range(1, N + 1):
        num *= two_p - 2 * (k - 1)
        den *= 4 * k
        while num % 3 == 0 and den % 3 == 0:
            num //= 3
            den //= 3
        out[k] = (num * pow(den, -1, mod)) % mod
    return out


def poly_mul(a, b, N, mod):
    out = [0] * (N + 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        lim = min(len(b), N + 1 - i)
        for j in range(lim):
            out[i + j] = (out[i + j] + ai * b[j]) % mod
    return out


def poly_mul_dict(a, b, mod, max_deg=N_SERIES - 1):
    out = {}
    for ia, va in a.items():
        if va == 0:
            continue
        for ib, vb in b.items():
            if vb == 0:
                continue
            idx = ia + ib
            if max_deg is None or idx <= max_deg:
                out[idx] = (out.get(idx, 0) + va * vb) % mod
    return {k: v for k, v in out.items() if v != 0}


def poly_pow_dict(a, e, mod, max_deg=N_SERIES - 1):
    res = {0: 1}
    base = {k: v % mod for k, v in a.items() if v % mod != 0}
    while e > 0:
        if e & 1:
            res = poly_mul_dict(res, base, mod, max_deg=max_deg)
        base = poly_mul_dict(base, base, mod, max_deg=max_deg)
        e >>= 1
    return res


def lift_block_polys(r_start, r_target, mod):
    """Exact division-free 3-adic polynomial shift-lifting for B_k = 3^k."""
    d = (80 // r_start) + 1
    Bk = 3 ** r_start
    P0 = 1
    F = [0] * (d + 1)
    F[0] = 1
    for j in range(1, Bk):
        if j % 3 == 0:
            continue
        P0 = (P0 * j) % mod
        ij = pow(j, -1, mod)
        for t in range(d, 0, -1):
            F[t] = (F[t] + ij * F[t - 1]) % mod

    def shift_poly(poly, c):
        res = [0] * (d + 1)
        for coef in reversed(poly):
            for t in range(d, 0, -1):
                res[t] = (res[t] * c + res[t - 1]) % mod
            res[0] = (res[0] * c + coef) % mod
        return res

    def pmul(a, b):
        res = [0] * (d + 1)
        for i in range(d + 1):
            ai = a[i]
            if ai == 0:
                continue
            for j in range(d + 1 - i):
                res[i + j] = (res[i + j] + ai * b[j]) % mod
        return res

    levels = {r_start: (Bk, P0, F[:])}
    for k in range(r_start, r_target):
        Bk = 3 ** k
        f1 = shift_poly(F, Bk)
        f2 = shift_poly(F, (2 * Bk) % mod)
        v1 = f1[0]
        v2 = f2[0]
        P0 = (pow(P0, 3, mod) * v1 * v2) % mod
        iv1 = pow(v1, -1, mod)
        iv2 = pow(v2, -1, mod)
        g1 = [(x * iv1) % mod for x in f1]
        g2 = [(x * iv2) % mod for x in f2]
        F = pmul(pmul(F, g1), g2)
        levels[k + 1] = (3 * Bk, P0, F[:])
    return levels


def eval_poly(poly, x, mod):
    res = 0
    for c in reversed(poly):
        res = (res * x + c) % mod
    return res


def parse_args(argv):
    if len(argv) == 1:
        return 0
    if len(argv) == 2 and argv[1] == "--negative":
        return 1
    if len(argv) == 3 and argv[1] == "--mutate":
        if argv[2] in ("1", "2", "3"):
            return int(argv[2])
    print("usage: verify_mod202755595904452569706561330872953769_tricosic.py [--negative | --mutate {1,2,3}]", file=sys.stderr)
    sys.exit(2)


def main():
    mutate = parse_args(sys.argv)

    check("MOD_Y", MOD_Y, 202755595904452569706561330872953769)
    check("MOD_D", MOD_D, 7509466514979724803946715958257547)
    check("MOD_PREV", MOD_PREV, 67585198634817523235520443624317923)
    check("MOD_CHK", MOD_CHK, 608266787713357709119683992618861307)

    S = hensel_S_mod(N_SERIES, MOD_Y)
    check("S_0_exact_6", S[0], 6)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    A = [0] * (N_SERIES + 1)
    A[0] = 1
    A[1] = INV2
    div27_ok = True
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        if T[k] % 27 != 0:
            div27_ok = False
        A[k] = T[k]
        q[k] = ((T[k] // 27) * INV2) % MOD_D
    check("T_div27_exact", div27_ok, True)

    expected_T = {
        64: 31071404889826945473668876408903769,
        65: 92551513692164381511467664352480074,
        66: 183029082356872085482201987855034424,
        67: 45149508553026246660766057674955869,
        68: 174850047496935320743746991324367082,
        69: 198027413283909780015187472677013832,
        70: 63413272793162120566661156980841508,
        71: 135170397269635046471040887248635846,
        72: 75094665149797248039467159582575470,
        73: 67585198634817523235520443624317923,
        74: 67585198634817523235520443624317923,
        75: 0,
    }
    expected_q = {
        64: 4330129644338509540374633468182547,
        65: 1713916920225266324286438228749631,
        66: 3389427451053186768188925701019156,
        67: 4590835267731089191987544232368697,
        68: 3237963842535839273032351691191983,
        69: 3667174320072403333614582827352108,
        70: 1174319866540039269752984388534102,
        71: 2503155504993241601315571986085849,
        72: 1390641947218467556286428881158805,
        73: 5006311009986483202631143972171698,
        74: 5006311009986483202631143972171698,
        75: 0,
    }
    for k in range(64, 76):
        check(f"T[{k}]", T[k], expected_T[k])
        check(f"q[{k}]", q[k], expected_q[k])

    cm = {}
    for m in range(1, 27):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D

    check("v3_C23", v3(catalan(23)), 2)
    check("c22_mod_D", cm[22], 2465384982970023963984335646103758)
    expected_c23 = 927094631478978370857619254105870 + (1 if mutate == 1 else 0)
    check("c23_mod_D", cm[23], expected_c23)
    check("c23_v3", v3(cm[23]), 67)
    check("c23_u3", (cm[23] // (3 ** 67)) % 3, 1)
    check("c23_u9", (cm[23] // (3 ** 67)) % 9, 1)
    check("c23_u27", (cm[23] // (3 ** 67)) % 27, 10)
    check("c23_u81", (cm[23] // (3 ** 67)) % 81, 10)
    check("c24_mod_D", cm[24], 0)
    check("c25_mod_D", cm[25], 0)
    check("c26_mod_D", cm[26], 0)

    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    d_direct = [(((y[k] - gamma[k]) % MOD_Y) // 27) for k in range(N_SERIES)]

    d_doc = [0] * N_SERIES
    d_tri = [0] * N_SERIES
    q_pow = [0] * (N_SERIES + 1)
    q_pow[0] = 1
    for m in range(1, 24):
        q_pow = poly_mul(q_pow, q, N_SERIES, MOD_D)
        g_exp = pow_gamma_series(1 - 2 * m, N_SERIES, MOD_D)
        t_m = poly_mul(q_pow, g_exp, N_SERIES, MOD_D)
        for k in range(N_SERIES):
            add = (cm[m] * t_m[k]) % MOD_D
            if m <= 22:
                d_doc[k] = (d_doc[k] + add) % MOD_D
            d_tri[k] = (d_tri[k] + add) % MOD_D

    mm_tri = [k for k in range(N_SERIES) if d_tri[k] != d_direct[k]]
    mm_doc = [k for k in range(N_SERIES) if d_doc[k] != d_direct[k]]
    check("tricosic_mismatches", len(mm_tri), 0)
    check("doc_only_mismatches", len(mm_doc), 71)
    check("doc_only_first", mm_doc[0], 46)
    check("doc_only_last", mm_doc[-1], 119)
    check("mm_doc_split", (sum(k % 3 == 0 for k in mm_doc), sum(k % 3 == 1 for k in mm_doc), sum(k % 3 == 2 for k in mm_doc)), (24, 22, 25))
    sub67 = [k for k in mm_doc if v3((d_direct[k] - d_doc[k]) % MOD_D) == 67]
    sub68 = [k for k in mm_doc if v3((d_direct[k] - d_doc[k]) % MOD_D) == 68]
    sub69 = [k for k in mm_doc if v3((d_direct[k] - d_doc[k]) % MOD_D) == 69]
    sub70 = [k for k in mm_doc if v3((d_direct[k] - d_doc[k]) % MOD_D) == 70]
    check("mm_doc_v67", (len(sub67), (sum(k % 3 == 0 for k in sub67), sum(k % 3 == 1 for k in sub67), sum(k % 3 == 2 for k in sub67))), (42, (18, 11, 13)))
    check("mm_doc_v68", (len(sub68), (sum(k % 3 == 0 for k in sub68), sum(k % 3 == 1 for k in sub68), sum(k % 3 == 2 for k in sub68))), (15, (3, 7, 5)))
    check("mm_doc_v69", (len(sub69), (sum(k % 3 == 0 for k in sub69), sum(k % 3 == 1 for k in sub69), sum(k % 3 == 2 for k in sub69))), (11, (1, 3, 7)))
    check("mm_doc_v70", (len(sub70), (sum(k % 3 == 0 for k in sub70), sum(k % 3 == 1 for k in sub70), sum(k % 3 == 2 for k in sub70))), (3, (2, 1, 0)))

    Q81 = {k: q[k] % 81 for k in range(2, N_SERIES) if q[k] % 81 != 0}
    check("Q81_poly", sorted(Q81.items()), [(2, 10), (3, 47), (4, 47), (5, 51), (6, 54)])
    Q81_23_full = poly_pow_dict(Q81, 23, 81, max_deg=None)
    nz = sorted(Q81_23_full.items())
    check("Q81_23_count", len(nz), 50 - (1 if mutate == 2 else 0))
    check("Q81_23_range", (nz[0][0], nz[-1][0]), (46, 95))
    check("Q81_23_split", (sum(k % 3 == 0 for k, _ in nz), sum(k % 3 == 1 for k, _ in nz), sum(k % 3 == 2 for k, _ in nz)), (16, 17, 17))
    v0_terms = [(k, val) for k, val in nz if v3(val) == 0]
    v1_terms = [(k, val) for k, val in nz if v3(val) == 1]
    v2_terms = [(k, val) for k, val in nz if v3(val) == 2]
    v3_terms = [(k, val) for k, val in nz if v3(val) == 3]
    check("Q81_23_v0", (len(v0_terms), (sum(k % 3 == 0 for k, _ in v0_terms), sum(k % 3 == 1 for k, _ in v0_terms), sum(k % 3 == 2 for k, _ in v0_terms))), (33, (15, 9, 9)))
    check("Q81_23_v1", (len(v1_terms), (sum(k % 3 == 0 for k, _ in v1_terms), sum(k % 3 == 1 for k, _ in v1_terms), sum(k % 3 == 2 for k, _ in v1_terms))), (10, (1, 5, 4)))
    check("Q81_23_v2", (len(v2_terms), (sum(k % 3 == 0 for k, _ in v2_terms), sum(k % 3 == 1 for k, _ in v2_terms), sum(k % 3 == 2 for k, _ in v2_terms))), (4, (0, 2, 2)))
    check("Q81_23_v3", v3_terms, [(70, 54), (74, 54), (95, 54)])
    nz_keys = {k for k, _ in nz}
    gaps_mod81 = [k for k in range(46, 96) if k not in nz_keys]
    check("Q81_23_remaining_gaps", gaps_mod81, [])

    # Verify exact gap cascade across moduli 3, 9, 27, 81 (interior gaps on [46, 92] / full [46, 95])
    gap_counts_full = []
    for mod in (3, 9, 27, 81):
        m_keys = {k for k, v in nz if v % mod != 0}
        gap_counts_full.append(sum(1 for k in range(46, 96) if k not in m_keys))
    check("Q81_23_full_gaps_3_9_27_81", tuple(gap_counts_full), (17, 7, 3, 0))
    check("Q81_23_interior_gaps_3_9_27_81", tuple(sum(1 for k in range(46, max(k for k, v in nz if v % mod != 0)) if all(kk != k or vv % mod == 0 for kk, vv in nz)) for mod in (3, 9, 27, 81)), (14, 5, 2, 0))

    levels = lift_block_polys(7, 15, MOD_CHK)
    B15, P0, F15 = levels[15]
    S1 = F15[1]
    e2 = F15[2]
    check("B15_val", B15, 14348907)
    check("B15_P0_mod_3p74", P0 % MOD_Y, 48732149328826884429981624821557424)
    check("B15_BS1_mod_3p74", (B15 * S1) % MOD_Y, 33927642603076464850757032737433278)
    check("B15_B2e2_mod_3p74", (B15 * B15 * e2) % MOD_Y, 33927642603076464850757032737433278)
    expected_defect = 405511191808905139413122661745907538 + (1 if mutate == 3 else 0)
    check("B15_defect_mod_3p75", (B15 * S1 - B15 * B15 * e2) % MOD_CHK, expected_defect)
    check("B15_v3_B3e3_mod_3p75", v3((pow(B15, 3, MOD_CHK) * F15[3]) % MOD_CHK), 74)
    check("B15_v3_B4e4_mod_3p75", v3((pow(B15, 4, MOD_CHK) * F15[4]) % MOD_CHK), 74)
    check("B15_B5e5_mod_3p75", (pow(B15, 5, MOD_CHK) * F15[5]) % MOD_CHK, 0)

    def u3_fact_fast(n, mod):
        res = 1
        p0_m = P0 % mod
        bs1_m = (B15 * S1) % mod
        b2e2_m = (B15 * B15 * e2) % mod
        while n > 0:
            qb, rem = divmod(n, B15)
            if qb > 0:
                s_r = (qb * (qb - 1) // 2) % mod
                s_r2 = (qb * (qb - 1) * (2 * qb - 1) // 6) % mod
                shift = (1 + s_r * bs1_m + s_r2 * b2e2_m) % mod
                res = (res * pow(p0_m, qb, mod) * shift) % mod
            offset = (qb * B15) % mod
            for r in range(14, 6, -1):
                Br, P0r, Fr = levels[r]
                cnt, rem = divmod(rem, Br)
                for _ in range(cnt):
                    res = (res * (P0r % mod) * eval_poly(Fr, offset, mod)) % mod
                    offset = (offset + Br) % mod
            for j in range(1, rem + 1):
                if j % 3 != 0:
                    res = (res * (offset + j)) % mod
            n //= 3
        return res

    def u3_fact_exact_blocks(n, mod):
        """Full degree-d shifted block evaluation (no quadratic truncation)."""
        res = 1
        while n > 0:
            qb, rem = divmod(n, B15)
            offset = 0
            for _ in range(qb):
                res = (res * (P0 % mod) * eval_poly(F15, offset, mod)) % mod
                offset = (offset + B15) % mod
            for r in range(14, 6, -1):
                Br, P0r, Fr = levels[r]
                cnt, rem = divmod(rem, Br)
                for _ in range(cnt):
                    res = (res * (P0r % mod) * eval_poly(Fr, offset, mod)) % mod
                    offset = (offset + Br) % mod
            for j in range(1, rem + 1):
                if j % 3 != 0:
                    res = (res * (offset + j)) % mod
            n //= 3
        return res

    for qb_t, rem_t in ((1, 17), (2, 5), (3, 19)):
        nt = qb_t * B15 + rem_t
        check(f"qb_pos_check_qb{qb_t}", u3_fact_fast(nt, MOD_Y), u3_fact_exact_blocks(nt, MOD_Y))

    def v3_fact(n):
        c = 0
        while n > 0:
            n //= 3
            c += n
        return c

    def comb_window_mod(lo, hi, mod_w):
        u_2lo = u3_fact_fast(2 * lo, mod_w)
        u_lo = u3_fact_fast(lo, mod_w)
        v_2lo = v3_fact(2 * lo)
        v_lo = v3_fact(lo)
        cw = {}
        for x in range(lo, hi + 1):
            if x > lo:
                for val in (2 * x - 1, 2 * x):
                    vv = v3(val)
                    v_2lo += vv
                    u_2lo = (u_2lo * (val // (3 ** vv))) % mod_w
                vv = v3(x)
                v_lo += vv
                u_lo = (u_lo * (x // (3 ** vv))) % mod_w
            vc = v_2lo - 2 * v_lo
            uc = (u_2lo * pow((u_lo * u_lo) % mod_w, -1, mod_w)) % mod_w
            cw[x] = (uc * pow(3, vc, mod_w)) % mod_w
        return cw

    q_polys = {}
    max_shift = 0
    for m in range(1, 24):
        vm = v3(cm[m])
        m_sub = MOD_D // (3 ** vm)
        qm = {k: q[k] % m_sub for k in range(2, N_SERIES) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qm, m, m_sub)
        qp = {k: v for k, v in qp.items() if k < N_SERIES and v != 0}
        q_polys[m] = (m_sub, qp)
        if qp:
            ms = max(qp.keys())
            if ms > max_shift:
                max_shift = ms

    def eval_yk_fast(k):
        lo = max(0, k - max_shift)
        d0 = 2 * k - 1
        vd0 = v3(d0)
        mod_w = MOD_Y * (3 ** vd0)
        cw = comb_window_mod(lo, k, mod_w)
        du0 = d0 // (3 ** vd0)
        gk = ((cw[k] // (3 ** vd0)) * pow(du0, -1, MOD_Y)) % MOD_Y
        if (k - 1) % 2 == 1:
            gk = (-gk) % MOD_Y
        yk = (gk * pow(8, -k, MOD_Y)) % MOD_Y
        dk = 0
        for m in range(1, 24):
            m_sub, qp = q_polys[m]
            r = m - 1
            den = 1
            for j in range(1, r + 1):
                den *= 2 * j - 1
            vden = v3(den)
            inv_den_u = pow(den // (3 ** vden), -1, m_sub)
            m_hi = m_sub * (3 ** vden)
            tm = 0
            for idx, coeff in qp.items():
                x = k - idx
                if x < 0:
                    continue
                c_hi = cw[x] % m_hi
                prod_num = 1
                for j in range(1, r + 1):
                    prod_num = (prod_num * (2 * x + 2 * j - 1)) % m_hi
                total = (c_hi * prod_num) % m_hi
                total = ((total // (3 ** vden)) * inv_den_u) % m_sub
                if x % 2 == 1:
                    total = (-total) % m_sub
                gx = (total * pow(8, -x, m_sub)) % m_sub
                tm = (tm + coeff * gx) % m_sub
            dk = (dk + cm[m] * tm) % MOD_D
        return (yk + 27 * dk) % MOD_Y

    for kt in (70, 85, 119):
        check(f"sanity_k{kt}", eval_yk_fast(kt), y[kt])

    check("y_366", eval_yk_fast(366), 74655090276263636507411364332341290)
    check("y_367", eval_yk_fast(367), 149736706635760633365078683832177051)
    check("y_368", eval_yk_fast(368), 192346734091954641943969516470511626)

    expected_tower = {
        59: (187736662874493120098667898956438675, 97623064694736422451307307457348111),
        60: (45056799089878348823680295749545282, 112641997724695872059200739373863205),
        61: (67585198634817523235520443624317923, 67585198634817523235520443624317923),
        62: (0, 0),
    }
    for m, (e1, e2_val) in expected_tower.items():
        k1 = (3 ** (m + 11) + 1) // 2 + 12395
        k2 = (3 ** (m + 12) + 1) // 2 + 71444
        check(f"tower_m{m}_k1", eval_yk_fast(k1), e1)
        check(f"tower_m{m}_k2", eval_yk_fast(k2), e2_val)

    print(f"passed={PASSED} failed={FAILED}")
    sys.exit(0 if FAILED == 0 else 1)


if __name__ == "__main__":
    main()
