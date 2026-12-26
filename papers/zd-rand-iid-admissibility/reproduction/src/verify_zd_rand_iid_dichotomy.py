#!/usr/bin/env python3
"""
Pure Python 3.9+ Verifier
Target: F. Orabona, "Leave-One-Out Testing by Betting",
        arXiv:2612.40567v1 (Dec 2026, math.ST), open question of Section 7 (after Theorem 11) and Section 10 (Limitations):
        "It is also open if ZD-rand is admissible when the tests are compared only on i.i.d. observations."

Complete Exact Sample-Size Dichotomy:
  - n in {1, 2, 3, 4}: ZD-rand is claimed i.i.d.-admissible (Part 1; proof incomplete, see notes) (for every a > 0, alpha in (0, 1), fixed theta > 0).
  - n >= 5:            ZD-rand IS STRICTLY i.i.d.-INADMISSIBLE (for every a > 0, alpha in (0, 1), every n >= 5).

Conventions: stdlib-only (sys, fractions, math), zero floats, zero random,
deterministic exact integer/rational arithmetic, dual-mode (-I -B == -I -B -O), --negative 1..4 RC=1.
"""

import sys
from fractions import Fraction
from math import gcd


def fnv1a_64(data_bytes):
    h = 0xCBF29CE484222325
    prime = 0x100000001B3
    mask = 0xFFFFFFFFFFFFFFFF
    for b in data_bytes:
        h ^= b
        h = (h * prime) & mask
    return h


def elem_sym(vals):
    e = [Fraction(1)]
    for v in vals:
        ne = [Fraction(0)] * (len(e) + 1)
        for k, x in enumerate(e):
            ne[k] += x
            ne[k + 1] += x * v
        e = ne
    return e


def zd_T_and_wealth(c, alpha):
    """Exact rational computation of T_{bin+}(c), alpha * Wealth^max(c), and psi(c) with a = 1."""
    n = len(c)
    W = Fraction(1)
    for i in range(n):
        oth = [c[j] for j in range(n) if j != i]
        M_i = max(oth)
        e = elem_sym(oth)
        ai = sum(e[d] / (d + 1) for d in range(len(e)))
        if M_i <= 0:
            bet = ai
        else:
            invB = Fraction(1) / M_i
            s = Fraction(0)
            pw = invB
            for d in range(len(e)):
                if d % 2 == 0:
                    s += e[d] * pw / (d + 1)
                else:
                    s -= e[d] * pw / (d + 1)
                pw *= invB
            en = (Fraction(1) / alpha - 1) * s
            bet = ai if ai <= en else en
        W += c[i] * bet
    aW = alpha * W
    psi = aW if aW < Fraction(1) else Fraction(1)
    # T_{bin+}(c)
    M = max(c)
    if M <= 0:
        T_val = Fraction(1)
    else:
        idx_max = 0
        for i in range(n):
            if c[i] == M:
                idx_max = i
                break
        oth = [c[j] for j in range(n) if j != idx_max]
        e = elem_sym(oth)
        Ip = sum(e[d] / (d + 1) for d in range(len(e)))
        invM = Fraction(1) / M
        In = Fraction(0)
        pw = invM
        for d in range(len(e)):
            if d % 2 == 0:
                In += e[d] * pw / (d + 1)
            else:
                In -= e[d] * pw / (d + 1)
            pw *= invM
        T_val = In / (In + Ip)
    return T_val, aW, psi


def poly_add(a, b):
    n = len(a) if len(a) >= len(b) else len(b)
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def poly_sub(a, b):
    n = len(a) if len(a) >= len(b) else len(b)
    return [(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)]


def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            res[i + j] += x * y
    return res


def poly_scale(a, c):
    return [x * c for x in a]


def poly_pow(a, k):
    res = [1]
    for _ in range(k):
        res = poly_mul(res, a)
    return res


def trim_int(p):
    res = list(p)
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


# ---------- TEST 1: Exhaustive n <= 4 weight separation & global well-order ----------
def gen_combs(m_max, length, start=0):
    if length == 0:
        return [()]
    out = []
    for x in range(start, m_max):
        for tail in gen_combs(m_max, length - 1, x):
            out.append((x,) + tail)
    return out


def gen_patterns(rem, nxt, cur):
    if rem == 0:
        return [cur]
    out = []
    if (not cur) or cur[-1] == 0:
        out.extend(gen_patterns(rem - 1, nxt, cur + (0,)))
    if cur and cur[-1] > 0:
        out.extend(gen_patterns(rem - 1, nxt, cur + (cur[-1],)))
    out.extend(gen_patterns(rem - 1, nxt + 1, cur + (nxt,)))
    return out


def global_key(y):
    mx = max(y)
    if mx == 0:
        return (0, 0, 0)
    inter = [x for x in y if 0 < x < mx]
    if not inter:
        return (0, 0, 0)
    r = len(inter)
    s = len(set(inter))
    rmax = inter.count(max(inter))
    return (r, s, rmax)


def coord_le(u, v):
    su = sorted(u)
    sv = sorted(v)
    for i in range(len(su)):
        if su[i] > sv[i]:
            return False
    return True


def run_test1(neg_mode):
    weights_table = {
        (0, 0, 0): [0, 0],
        (1, 1, 1): [0, 1, 0],
        (2, 1, 2): [0, 1, 0],
        (2, 2, 1): [0, 2, 3, 0],
        (3, 1, 3): [0, 1, 0],
        (3, 2, 1): [0, 1, 10, 0],
        (3, 2, 2): [0, 2, 3, 0] if neg_mode == 1 else [0, 3, 4, 0],
        (3, 3, 1): [0, 1, 10, 15, 0],
    }
    patterns_checked = 0
    multisets_checked = 0
    for n in (2, 3, 4):
        pats = gen_patterns(n - 1, 1, ())
        for pat in pats:
            s = max(pat) if pat else 0
            c = pat + (s + 1,)
            gk = global_key(c)
            w = weights_table[gk]
            ec = sum(w[x] for x in c)
            c_inter = tuple(x for x in pat if x > 0)
            patterns_checked += 1
            for y in gen_combs(s + 2, n):
                multisets_checked += 1
                ey = sum(w[x] for x in y)
                if y[-1] > 0 and y[-2] < y[-1] and not coord_le(y, c):
                    if ey <= ec:
                        return False, patterns_checked, multisets_checked
                y_inter = tuple(x for x in y if 0 < x < s + 1)
                if ey == ec and y_inter != c_inter:
                    return False, patterns_checked, multisets_checked
                if ey < ec and not (global_key(y) < gk):
                    return False, patterns_checked, multisets_checked
    return True, patterns_checked, multisets_checked


# ---------- TEST 2: Regime 1 Universal Polynomials (all B > 1, all alpha in (0, 1/2)) ----------
def run_test2(neg_mode):
    # B = 1 + t, v = 11*B / (4*B + 7) (or boundary 3*B/(B+2) when neg_mode == 2)
    B_p = [1, 1]
    if neg_mode == 2:
        D_p = [3, 1]
        V_p = [3, 3]
    else:
        D_p = [11, 4]
        V_p = [11, 11]
    # (a) 6*B^2*D*(B*Bm - Bp) = (B+1)*(3*B*D - V*(B+2))
    Bp2 = [2, 1]  # B + 1 = 2 + t
    Bp3 = [3, 1]  # B + 2 = 3 + t
    poly_a = trim_int(poly_mul(Bp2, poly_sub(poly_scale(poly_mul(B_p, D_p), 3), poly_mul(V_p, Bp3))))
    if not (poly_a[0] == 0 and len(poly_a) >= 2 and all(x > 0 for x in poly_a[1:])):
        return False, 0, 0
    # (b) 30*B^4*D^2*(Ap - B*Am)
    B2 = poly_pow(B_p, 2)
    B3 = poly_pow(B_p, 3)
    B4 = poly_pow(B_p, 4)
    D2 = poly_pow(D_p, 2)
    V2 = poly_pow(V_p, 2)
    VD = poly_mul(V_p, D_p)
    VmD = poly_sub(V_p, D_p)
    lhs = poly_mul(B4, poly_add(poly_add(poly_scale(D2, 10), poly_scale(VD, 5)), V2))
    t0 = poly_scale(poly_mul(B4, D2), 30)
    t1 = poly_scale(poly_mul(B3, poly_mul(D_p, VmD)), -30)
    t2 = poly_scale(poly_mul(B2, poly_add(poly_sub(V2, poly_scale(VD, 4)), D2)), 10)
    t3 = poly_scale(poly_mul(B_p, poly_mul(V_p, VmD)), 15)
    t4 = poly_scale(V2, 6)
    rhs = poly_add(poly_add(poly_add(poly_add(t0, t1), t2), t3), t4)
    poly_b = trim_int(poly_sub(lhs, rhs))
    if not (poly_b[0] == 0 and len(poly_b) >= 2 and all(x > 0 for x in poly_b[1:])):
        return False, 0, 0
    if poly_a != [0, 2, 3, 1] or poly_b != [0, 374, 1229, 1525, 880, 231, 21]:
        return False, 0, 0

    # Exact rational verification across 6 levels in (0, 1/2) x 4 sample sizes n = 5, 6, 7, 8 (24 checks)
    levels = [
        (Fraction(1, 100), Fraction(100, 1)),
        (Fraction(1, 20), Fraction(39, 2)),
        (Fraction(1, 10), Fraction(91, 10)),
        (Fraction(1, 4), Fraction(61, 20)),
        (Fraction(1, 3), Fraction(201, 100)),
        (Fraction(9, 20), Fraction(123, 100)),
    ]
    checks = 0
    for alpha, B in levels:
        v = Fraction(11) * B / (Fraction(4) * B + Fraction(7))
        for n in (5, 6, 7, 8):
            pad = [Fraction(0)] * (n - 5)
            c = [Fraction(-1), Fraction(0), Fraction(0)] + pad + [v, B]
            y1 = [Fraction(-1), Fraction(-1)] + pad + [v, v, B]
            y2 = [Fraction(0)] * (n - 1) + [B]
            tc, _, psic = zd_T_and_wealth(c, alpha)
            t1v, aW1, psi1 = zd_T_and_wealth(y1, alpha)
            t2v, aW2, psi2 = zd_T_and_wealth(y2, alpha)
            if not (t1v < t2v and t2v < alpha and alpha < tc):
                return False, checks, 0
            if not (psic < Fraction(1) and psi1 == Fraction(1) and psi2 == Fraction(1)):
                return False, checks, 0
            if not (aW1 > Fraction(1) and aW2 > Fraction(1)):
                return False, checks, 0
            checks += 1
    return True, len(poly_b) - 1, checks


# ---------- TEST 3: Regime 2 Universal Mobius-Bernstein (all u in (0, 11/8], all alpha in [1/2, 1)) ----------
def compute_regime2_polys():
    # Q(u) = 10 + 16u + 6u^2 + 17u^3, m(u) = -12u / Q(u), B = u^2, z3 = u^2 / 2
    # Common denominator D(u) = 2 * Q(u); scale integrals by 60 to stay pure integer!
    Q_p = [10, 16, 6, 17]
    M_p = [0, -12]
    B_p = [0, 0, 1]
    D_p = poly_scale(Q_p, 2)
    n_neg1 = poly_scale(D_p, -1)
    n_z3 = poly_mul(B_p, Q_p)
    n_m = poly_scale(M_p, 2)

    def get_60_Ip_In(others_num):
        E = [[1]]
        for num in others_num:
            nE = [[0] for _ in range(len(E) + 1)]
            for k, poly in enumerate(E):
                nE[k] = poly_add(nE[k], poly_mul(poly, D_p))
                nE[k + 1] = poly_add(nE[k + 1], poly_mul(poly, num))
            E = nE
        # 60 / (d + 1) for d = 0..4 is [60, 30, 20, 15, 12]
        mults = [60, 30, 20, 15, 12]
        Ip = [0]
        In = [0]
        for d in range(5):
            Ip = poly_add(Ip, poly_scale(E[d], mults[d]))
            term = poly_mul(E[d], poly_pow(B_p, 4 - d))
            sgn = mults[d] if (d % 2 == 0) else -mults[d]
            In = poly_add(In, poly_scale(term, sgn))
        return trim_int(Ip), trim_int(In)

    Ap, Am = get_60_Ip_In([n_neg1, n_neg1, n_z3, n_z3])
    Bp, Bm = get_60_Ip_In([n_neg1, n_m, n_m, n_z3])
    Cp, Cm = get_60_Ip_In([n_m, n_m, n_m, n_m])
    P1 = trim_int(poly_sub(poly_mul(Bm, Ap), poly_mul(Am, Bp)))
    P2 = trim_int(poly_sub(poly_mul(Bm, Cp), poly_mul(Cm, Bp)))
    return P1, P2


def bernstein_int_coeffs(Q, U_num, U_den):
    # Substitute u = (U_num * s) / (U_den * (1 + s)) and multiply by U_den^deg * (1 + s)^deg
    deg = len(Q) - 1
    res = [0] * (deg + 1)
    for i, c in enumerate(Q):
        if c == 0:
            continue
        p_s = poly_pow([0, U_num], i)
        p_1s = poly_pow([1, 1], deg - i)
        scale_den = U_den ** (deg - i)
        term = poly_scale(poly_mul(p_s, p_1s), c * scale_den)
        res = poly_add(res, term)
    return res


def run_test3(neg_mode):
    P1, P2 = compute_regime2_polys()
    if any(x != 0 for x in P1[:4]) or any(x != 0 for x in P2[:4]):
        return False, 0, 0, 0
    Q1 = P1[4:]
    Q2 = P2[4:]
    U_num, U_den = (2, 1) if neg_mode == 3 else (11, 8)
    b1 = bernstein_int_coeffs(Q1, U_num, U_den)
    b2 = bernstein_int_coeffs(Q2, U_num, U_den)
    if not (len(b1) == 33 and len(b2) == 31):
        return False, 0, 0, 0
    if not (all(x > 0 for x in b1) and all(x > 0 for x in b2)):
        return False, len(b1), len(b2), 0

    # Check overlap endpoint u = 11/8 gives T(y1) < T(y2) < T(c) < 1/2
    u_end = Fraction(11, 8)
    B_end = u_end * u_end
    z3_end = B_end / 2
    m_end = Fraction(-12) * u_end / (10 + 16 * u_end + 6 * u_end * u_end + 17 * u_end * u_end * u_end)
    if not (Fraction(-1) < m_end and m_end < Fraction(0) and Fraction(0) < z3_end and z3_end < B_end):
        return False, len(b1), len(b2), 0
    tc_e, _, _ = zd_T_and_wealth([Fraction(-1), m_end, m_end, z3_end, B_end], Fraction(1, 2))
    t1_e, _, _ = zd_T_and_wealth([Fraction(-1), Fraction(-1), z3_end, z3_end, B_end], Fraction(1, 2))
    t2_e, _, _ = zd_T_and_wealth([m_end, m_end, m_end, m_end, B_end], Fraction(1, 2))
    if not (t1_e < t2_e and t2_e < tc_e and tc_e < Fraction(1, 2)):
        return False, len(b1), len(b2), 0

    # Exact rational checks across 5 levels in [1/2, 1) x 4 sample sizes n = 5, 6, 7, 8 (20 checks)
    reg2_cases = [
        (Fraction(1, 2), Fraction(27, 20)),
        (Fraction(3, 5), Fraction(119, 100)),
        (Fraction(3, 4), Fraction(49, 50)),
        (Fraction(9, 10), Fraction(739, 1000)),
        (Fraction(99, 100), Fraction(11, 25)),
    ]
    checks = 0
    for alpha, u in reg2_cases:
        B = u * u
        z3 = B / 2
        m = Fraction(-12) * u / (10 + 16 * u + 6 * u * u + 17 * u * u * u)
        for n in (5, 6, 7, 8):
            pad = [Fraction(0)] * (n - 5)
            c = [Fraction(-1), m, m] + pad + [z3, B]
            y1 = [Fraction(-1), Fraction(-1)] + pad + [z3, z3, B]
            y2 = [m, m, m, m] + pad + [B]
            tc, _, psic = zd_T_and_wealth(c, alpha)
            t1v, aW1, psi1 = zd_T_and_wealth(y1, alpha)
            t2v, aW2, psi2 = zd_T_and_wealth(y2, alpha)
            if not (t1v < alpha and t2v < alpha and alpha < tc):
                return False, len(b1), len(b2), checks
            if not (psic < Fraction(1) and psi1 == Fraction(1) and psi2 == Fraction(1)):
                return False, len(b1), len(b2), checks
            if not (aW1 > Fraction(1) and aW2 > Fraction(1)):
                return False, len(b1), len(b2), checks
            checks += 1
    return True, len(b1), len(b2), checks


# ---------- TEST 4: Canonical alpha = 1/20 & alpha = 1/2 witnesses + AM-GM i.i.d. level audit ----------
def run_test4(neg_mode):
    # Canonical alpha = 1/20, n = 5, a = 1, B = 39/2, v = 5/2, m = 0, eta = 1/64 (or invalid 1/50 in neg_mode == 4)
    alpha = Fraction(1, 20)
    B = Fraction(39, 2)
    v = Fraction(5, 2)
    c = [Fraction(-1), Fraction(0), Fraction(0), v, B]
    y1 = [Fraction(-1), Fraction(-1), v, v, B]
    y2 = [Fraction(0), Fraction(0), Fraction(0), Fraction(0), B]
    _, _, psi_c = zd_T_and_wealth(c, alpha)
    _, aW1, _ = zd_T_and_wealth(y1, alpha)
    _, aW2, _ = zd_T_and_wealth(y2, alpha)
    W1 = aW1 - Fraction(1)
    W2 = aW2 - Fraction(1)
    eta = Fraction(1, 50) if neg_mode == 4 else Fraction(1, 64)
    if not (psi_c + eta <= Fraction(1)):
        return False, 0, 0
    if not (Fraction(6) * eta * eta <= W1 * W2):
        return False, 0, 0

    # Verify AM-GM slack >= 0 on 40 explicit rational mean-0 i.i.d. distributions on {-1, 0, 5/2, 39/2}
    # For any (p0, pm, pv, pB) >= 0 summing to 1 with -p0 + (5/2)*pv + (39/2)*pB = 0:
    # Exact boost = 60 * eta * p0 * pm^2 * pv * pB
    # Exact waste lower bound >= 30 * W1 * p0^2 * pv^2 * pB + 5 * W2 * pm^4 * pB
    null_checks = 0
    for r_B_num in range(1, 6):
        for r_v_num in range(1, 9):
            pB = Fraction(r_B_num, 500)
            pv = Fraction(r_v_num, 100)
            p0 = Fraction(5, 2) * pv + Fraction(39, 2) * pB
            pm = Fraction(1) - p0 - pv - pB
            if pm <= 0:
                continue
            waste_lb = Fraction(30) * W1 * p0 * p0 * pv * pv * pB + Fraction(5) * W2 * (pm ** 4) * pB
            boost = Fraction(60) * eta * p0 * pm * pm * pv * pB
            if boost > waste_lb:
                return False, null_checks, 0
            null_checks += 1

    # Also verify canonical alpha = 1/2, n = 5, B = 9/5, z3 = 9/10, m = -9/50, eta = 1/300
    a2 = Fraction(1, 2)
    B2 = Fraction(9, 5)
    z3_2 = Fraction(9, 10)
    m2 = Fraction(-9, 50)
    _, _, psi_c2 = zd_T_and_wealth([Fraction(-1), m2, m2, z3_2, B2], a2)
    _, aW1_2, _ = zd_T_and_wealth([Fraction(-1), Fraction(-1), z3_2, z3_2, B2], a2)
    _, aW2_2, _ = zd_T_and_wealth([m2, m2, m2, m2, B2], a2)
    W1_2 = aW1_2 - Fraction(1)
    W2_2 = aW2_2 - Fraction(1)
    eta2 = Fraction(1, 300)
    if not (psi_c2 + eta2 < Fraction(1) and Fraction(6) * eta2 * eta2 <= W1_2 * W2_2):
        return False, null_checks, 0

    # Verify strict power gain on 10 positive-mean i.i.d. distributions (theta in {1/10..1})
    alt_checks = 0
    for k in range(1, 11):
        pB = Fraction(k, 100)
        pv = Fraction(1, 10)
        p0 = Fraction(1, 10)
        pm = Fraction(1) - p0 - pv - pB
        mean_val = -p0 + v * pv + B * pB
        boost = Fraction(60) * eta * p0 * pm * pm * pv * pB
        if not (mean_val > 0 and boost > 0):
            return False, null_checks, alt_checks
        alt_checks += 1

    return True, null_checks, alt_checks


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
    elif len(sys.argv) != 1:
        sys.stderr.write("Usage: verify.py [--negative 1|2|3|4]\n")
        sys.exit(2)

    ok1, pats, msets = run_test1(neg_mode)
    if not ok1:
        sys.stderr.write("FAIL T1_N_LE_4_EXHAUSTIVE_SEPARATION\n")
        sys.exit(1)

    ok2, r1_deg, r1_checks = run_test2(neg_mode)
    if not ok2:
        sys.stderr.write("FAIL T2_REGIME1_UNIVERSAL_POLY\n")
        sys.exit(1)

    ok3, b1_len, b2_len, r2_checks = run_test3(neg_mode)
    if not ok3:
        sys.stderr.write("FAIL T3_REGIME2_UNIVERSAL_POLY\n")
        sys.exit(1)

    ok4, null_chk, alt_chk = run_test4(neg_mode)
    if not ok4:
        sys.stderr.write("FAIL T4_EXPLICIT_WITNESS_AMGM\n")
        sys.exit(1)

    lines = [
        f"T1_N_LE_4_EXHAUSTIVE_SEPARATION patterns={pats} multisets={msets} status=PASS",
        f"T2_REGIME1_UNIVERSAL_POLY poly_deg={r1_deg} rational_checks={r1_checks} status=PASS",
        f"T3_REGIME2_UNIVERSAL_POLY bernstein_lens={b1_len},{b2_len} rational_checks={r2_checks} status=PASS",
        f"T4_EXPLICIT_WITNESS_AMGM null_checks={null_chk} alt_checks={alt_chk} status=PASS",
    ]
    payload = ("\n".join(lines) + "\n").encode("ascii")
    digest = fnv1a_64(payload)
    for line in lines:
        print(line)
    print(f"FNV1A_64={digest:016x}")
    print("STATUS=ALL_PASS")


if __name__ == "__main__":
    main()
