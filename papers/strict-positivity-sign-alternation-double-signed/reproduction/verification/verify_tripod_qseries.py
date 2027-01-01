# Pure-integer Python 3.9+ verifier for double-signed tripod generating functions (arXiv:2612.50658v1)
# Target: George E. Andrews and Mohamed El Bachraoui, arXiv:2612.50658v1 (math.CO, math.NT, 2026-12-31)
#         "Tripods, Overpartitions, and Parity-Restricted Companions"
# Zero floats, zero true-div, zero bit ops, IMPORTS=['sys'] only.

import sys

D = 60


def poly_mul(a, b):
    c = [0] * (D + 1)
    i = 0
    while i <= D:
        ai = a[i]
        if ai != 0:
            j = 0
            lim = D - i
            while j <= lim:
                c[i + j] += ai * b[j]
                j += 1
        i += 1
    return c


def poly_inv(a):
    if a[0] != 1:
        return None
    b = [0] * (D + 1)
    b[0] = 1
    n = 1
    while n <= D:
        s = 0
        k = 1
        while k <= n:
            if a[k] != 0:
                s += a[k] * b[n - k]
            k += 1
        b[n] = -s
        n += 1
    return b


def poch(a_sign, start, step, count):
    # count < 0 means infinite up to degree D
    p = [0] * (D + 1)
    p[0] = 1
    j = 0
    while True:
        if count >= 0 and j >= count:
            break
        deg = start + j * step
        if deg > D:
            break
        k = D
        while k >= deg:
            p[k] -= a_sign * p[k - deg]
            k -= 1
        j += 1
    return p


def q_negq_poch(m):
    # (q; -q)_m = prod_{j=1..m} (1 + (-1)**j q**j)
    p = [0] * (D + 1)
    p[0] = 1
    j = 1
    while j <= m:
        if j <= D:
            sgn = 1 if (j % 2 == 0) else -1
            k = D
            while k >= j:
                p[k] += sgn * p[k - j]
                k -= 1
        j += 1
    return p


def neg_q_sub(a):
    r = [0] * (D + 1)
    i = 0
    while i <= D:
        r[i] = a[i] if (i % 2 == 0) else -a[i]
        i += 1
    return r


def div_count(n):
    if n <= 0:
        return 0
    c = 0
    k = 1
    while k <= n:
        if n % k == 0:
            c += 1
        k += 1
    return c


def f14(m):
    if m < 0:
        return 0
    return m // 4 + 1


def l_closed(n):
    return f14(n - 2) + 2 * f14(n - 4) + 2 * f14(n - 5) + 2 * f14(n - 7)


def rf_term_negq(m, k):
    deg = m * m + m + (m + 1) * k
    res = [0] * (D + 1)
    if deg > D:
        return res
    num = [0] * (D + 1)
    num[0] = 1
    i = 1
    while i <= D:
        if not (k + 1 <= i and i <= k + m + 1):
            c = D
            while c >= i:
                num[c] += num[c - i]
                c -= 1
        i += 2
    den = [0] * (D + 1)
    den[0] = 1
    i = k + 1
    while i <= k + m + 1:
        if i % 2 == 0 and i <= D:
            c = D
            while c >= i:
                den[c] -= den[c - i]
                c -= 1
        i += 1
    qm = q_negq_poch(m)
    val = poly_mul(num, poly_mul(poly_inv(den), poly_inv(qm)))
    sgn_m = 1 if (m == 0) else (1 if ((m - 1) % 2 == 0) else -1)
    sgn_k = 1 if (((m + 1) * k) % 2 == 0) else -1
    sgn = sgn_m * sgn_k
    idx = 0
    lim = D - deg
    while idx <= lim:
        res[idx + deg] = sgn * val[idx]
        idx += 1
    return res


def run_all(neg_mode):
    q_inf = poch(1, 1, 1, -1)
    neg_q_inf = poch(-1, 1, 1, -1)
    q2_inf = poch(1, 2, 2, -1)
    neg_q2_inf = poch(-1, 2, 2, -1)
    q4_inf = poch(1, 4, 4, -1)
    q_odd_inf = poch(1, 1, 2, -1)
    neg_q_odd_inf = poch(-1, 1, 2, -1)
    theta4 = poly_mul(q_inf, poly_inv(neg_q_inf))

    inv_neg_poch = [poly_inv(poch(-1, 1, 1, m)) for m in range(D + 1)]
    q_poch = [poch(1, 1, 1, n) for n in range(D + 1)]
    neg_q_poch = [poch(-1, 1, 1, n) for n in range(D + 1)]

    # ============================================================
    # CHECK 1: Theorem 1 — Complete Resolution of Conjecture 1
    # ============================================================
    s_f1 = [0] * (D + 1)
    m = 0
    while m <= D:
        n = 0
        while m + n <= D:
            nn = m + n
            term = poly_mul(q_poch[nn], poly_mul(inv_neg_poch[m], inv_neg_poch[n]))
            k = 0
            lim = D - nn
            while k <= lim:
                s_f1[k + nn] += term[k]
                k += 1
            n += 1
        m += 1
    p_f1 = poly_mul(neg_q_inf, s_f1)

    euler_sign = 2 if neg_mode == 1 else -2
    rhs1 = [neg_q_inf[i] + euler_sign * q_inf[i] + theta4[i] for i in range(D + 1)]
    if rhs1[0] != 0:
        if neg_mode == 1:
            print("NEG1_CAUGHT_CONJ1_PLUS_2_EULER_MISMATCH")
            return 1
        return 1
    i = 0
    while i < D:
        if p_f1[i] != rhs1[i + 1]:
            if neg_mode == 1:
                print("NEG1_CAUGHT_CONJ1_PLUS_2_EULER_MISMATCH")
                return 1
            return 1
        i += 1
    if neg_mode == 1:
        return 0

    min_pf1 = p_f1[0]
    i = 0
    while i < D:
        if p_f1[i] < min_pf1:
            min_pf1 = p_f1[i]
        i += 1
    if min_pf1 < 1:
        return 1

    # Verify Q(M) >= 5 for M = 7..60
    mm = 7
    while mm <= D:
        if neg_q_inf[mm] < 5:
            return 1
        mm += 1

    print("CHECK1_PASS conj1_exact_deg=60 min_pf1=" + str(min_pf1) + " pf1_59=" + str(p_f1[59]))

    # ============================================================
    # CHECK 2: Theorem 2 — Complete Sign Resolution of Conjecture 2
    # ============================================================
    s_fm = [0] * (D + 1)
    m = 0
    while m <= D:
        n = 0
        while m + n <= D:
            nn = m + n
            term = poly_mul(neg_q_poch[nn], poly_mul(inv_neg_poch[m], inv_neg_poch[n]))
            k = 0
            lim = D - nn
            while k <= lim:
                s_fm[k + nn] += term[k]
                k += 1
            n += 1
        m += 1
    f_mmm = poly_mul(poly_inv(neg_q_inf), s_fm)
    f_neg = neg_q_sub(f_mmm)

    if neg_mode == 2:
        if f_neg[1] <= 0:
            print("NEG2_CAUGHT_CONJ2_N1_IS_NEGATIVE_1")
            return 1
        return 0

    # Check single-sum telescoping identity
    sum_a = [0] * (D + 1)
    sum_b = [0] * (D + 1)
    n = 0
    while n <= D:
        inv1 = poly_inv(poch(1, n + 1, 1, 1))
        tb = poly_mul(inv_neg_poch[n], inv1)
        k = 0
        lim = D - n
        while k <= lim:
            sum_a[k + n] += inv1[k]
            sum_b[k + n] += tb[k]
            k += 1
        n += 1
    diff_ab = [2 * sum_a[i] - sum_b[i] for i in range(D + 1)]
    f_single = poly_mul(poly_inv(neg_q_inf), diff_ab)
    if f_single != f_mmm:
        return 1

    # Check Rogers-Fine positive-pair decomposition T(r, k) >= 0 and total match
    rf_tot = [0] * (D + 1)
    k = 0
    while k <= D:
        t0 = rf_term_negq(0, k)
        i = 0
        while i <= D:
            rf_tot[i] += t0[i]
            i += 1
        k += 1

    pairs_checked = 0
    r = 1
    while (2 * r - 1) * (2 * r) <= D:
        k = 0
        while (2 * r - 1) * (2 * r) + 2 * r * k <= D:
            ta = rf_term_negq(2 * r - 1, k)
            tb = rf_term_negq(2 * r, k)
            i = 0
            while i <= D:
                v = ta[i] + tb[i]
                if v < 0:
                    return 1
                rf_tot[i] += v
                i += 1
            pairs_checked += 1
            k += 1
        r += 1
    if rf_tot != f_neg:
        return 1

    # Check 2-line (-q**5; q**2)_inf domination lemma (and NEG3 mutant without +q**6)
    u5 = poch(-1, 5, 2, -1)
    dom_poly = [0] * (D + 1)
    dom_poly[1] = -1
    dom_poly[3] = 1
    if neg_mode != 3:
        dom_poly[6] = 1
    dom_res = poly_mul(dom_poly, u5)
    dom_res[1] += 1
    i = 0
    while i <= D:
        if dom_res[i] < 0:
            if neg_mode == 3:
                print("NEG3_CAUGHT_U5_NEEDS_Q6_AT_DEG6")
                return 1
            return 1
        i += 1
    if neg_mode == 3:
        return 0

    # Check Q_dom(n) and strict positivity of f_neg[2..D]
    n = 5
    while n <= D:
        if n % 2 == 1:
            nn = (n + 1) // 2
            neg_c = div_count(nn) + div_count(nn - 2)
        else:
            nn = n // 2
            neg_c = div_count(nn) + div_count(nn - 1)
        q_rem = l_closed(n) - neg_c - (1 if n == 6 else 0)
        if q_rem < 1:
            return 1
        n += 1
    n = 2
    while n <= D:
        if f_neg[n] < 1:
            return 1
        n += 1

    print("CHECK2_PASS conj2_sign_deg=60 rf_pairs=" + str(pairs_checked) + " fneg_60=" + str(f_neg[60]))

    # ============================================================
    # CHECK 3: Theorem 3 — Companion Product Law and Monotonicity Sub-Theorems
    # ============================================================
    g_lhs = poly_mul(poly_mul(neg_q_inf, neg_q_inf), f_mmm)
    g_rhs = [0] * (D + 1)
    j = 1
    while j * (j - 1) // 2 <= D:
        tr = j * (j - 1) // 2
        inv_qj = poly_inv(poch(1, 1, 1, j))
        inner = [0] * (D + 1)
        m = 1
        while m <= j:
            if m - 1 <= D:
                tm = poly_inv(poch(1, m, 1, 1))
                k = 0
                lim = D - (m - 1)
                while k <= lim:
                    inner[k + m - 1] += tm[k]
                    k += 1
            m += 1
        prod = poly_mul(inv_qj, inner)
        k = 0
        lim = D - tr
        while k <= lim:
            g_rhs[k + tr] += prod[k]
            k += 1
        j += 1
    if g_lhs != g_rhs:
        return 1
    i = 0
    while i <= D:
        if g_rhs[i] < 1:
            return 1
        i += 1

    # Check Lemma M1: (1 - q**2) * sum_{s>=2} q**(2s) (-q; q**2)_inf / (1 + q**(2s+1)) >= 0
    s_ev = [0] * (D + 1)
    s = 2
    while 2 * s <= D:
        t = poly_mul(neg_q_odd_inf, poly_inv(poch(-1, 2 * s + 1, 1, 1)))
        k = 0
        lim = D - 2 * s
        while k <= lim:
            s_ev[k + 2 * s] += t[k]
            k += 1
        s += 1
    i = 2
    while i <= D:
        if s_ev[i] < s_ev[i - 2]:
            return 1
        i += 1

    # Check (1 - q**2) * T(1, k) >= 0 for all k with 2 + 2k <= D
    k = 0
    while 2 + 2 * k <= D:
        ta = rf_term_negq(1, k)
        tb = rf_term_negq(2, k)
        t1k = [ta[i] + tb[i] for i in range(D + 1)]
        i = 2
        while i <= D:
            if t1k[i] < t1k[i - 2]:
                return 1
            i += 1
        k += 1

    # Check strict monotonicity of f_neg on N = 5..60
    n = 5
    while n <= D:
        if f_neg[n] <= f_neg[n - 2]:
            return 1
        n += 1

    print("CHECK3_PASS companion_G60=" + str(g_rhs[60]) + " mono_deg=60 m1_ok=1")

    # ============================================================
    # CHECK 4: Theorem 4 — Conjecture 3 Single-Sum, Leading Product, Heine-1
    # ============================================================
    inv_neg_q2 = [poly_inv(poch(-1, 2, 2, m)) for m in range(D + 1)]
    q_odd_poch = [poch(1, 1, 2, n) for n in range(D + 1)]
    inv_q_odd_inf = poly_inv(q_odd_inf)

    s_e = [0] * (D + 1)
    s_w = [0] * (D + 1)
    m = 0
    while m <= D:
        n = 0
        while m + 2 * n <= D:
            nn = m + n
            term = poly_mul(q_odd_poch[nn], poly_mul(inv_neg_q2[m], inv_neg_q2[n]))
            if 2 * nn <= D:
                k = 0
                lim = D - 2 * nn
                while k <= lim:
                    s_e[k + 2 * nn] += term[k]
                    k += 1
            k = 0
            lim = D - (m + 2 * n)
            while k <= lim:
                s_w[k + m + 2 * n] += term[k]
                k += 1
            n += 1
        m += 1
    p_e = poly_mul(q4_inf, poly_mul(inv_q_odd_inf, s_e))
    p_w = poly_mul(q4_inf, poly_mul(inv_q_odd_inf, s_w))

    # Single-sum telescoping verification for E and W
    e_p1 = [0] * (D + 1)
    e_p2 = [0] * (D + 1)
    w_p1 = [0] * (D + 1)
    w_p2 = [0] * (D + 1)
    n = 0
    while n <= D:
        den1 = poly_mul(poch(-1, 2 * n + 1, 2, 1), poch(1, 2 * n + 1, 2, -1))
        t1 = poly_mul(q4_inf, poly_mul(inv_neg_q2[n], poly_inv(den1)))
        t2 = poly_mul(q2_inf, poly_mul(inv_neg_q2[n], poly_inv(poch(-1, 2 * n + 1, 2, 1))))
        if 2 * n <= D:
            k = 0
            lim = D - 2 * n
            while k <= lim:
                e_p1[k + 2 * n] += 2 * t1[k]
                e_p2[k + 2 * n] += t2[k]
                k += 1
        k = 0
        lim = D - n
        while k <= lim:
            w_p1[k + n] += 2 * t1[k]
            w_p2[k + n] += t2[k]
            k += 1
        n += 1
    if [e_p1[i] - e_p2[i] for i in range(D + 1)] != p_e:
        return 1
    if [w_p1[i] - w_p2[i] for i in range(D + 1)] != p_w:
        return 1

    # Verify exact telescoping remainder for q * E_p1(q)
    fac3 = poly_mul(q4_inf, inv_q_odd_inf)
    rem_e = [0] * (D + 1)
    n = 0
    while 2 * n + 1 <= D:
        den = poly_mul(poch(-1, 2, 2, n + 1), poly_mul(poch(-1, 2 * n + 1, 2, 1), poch(1, 2 * n + 3, 2, -1)))
        t = poly_mul(q4_inf, poly_inv(den))
        k = 0
        lim = D - (2 * n + 1)
        while k <= lim:
            rem_e[k + 2 * n + 1] += t[k]
            k += 1
        n += 1
    rem_1mq = poly_mul(poch(1, 1, 1, 1), rem_e)
    lhs_e = [0] + e_p1[:D]
    if neg_mode == 4:
        rhs_bad = [fac3[i] - q2_inf[i] for i in range(D + 1)]
        if lhs_e != rhs_bad:
            print("NEG4_CAUGHT_CONJ3_REMAINDER_NONZERO")
            return 1
        return 0
    rhs_e = [fac3[i] - q2_inf[i] + rem_1mq[i] for i in range(D + 1)]
    if lhs_e != rhs_e:
        return 1

    # Verify fac3 == (-q; q**2)_inf * psi(q**2)
    psi2 = [0] * (D + 1)
    k = 0
    while k * (k + 1) <= D:
        psi2[k * (k + 1)] = 1
        k += 1
    if fac3 != poly_mul(neg_q_odd_inf, psi2):
        return 1

    # Verify all 4 unified Heine-1 Lambert identities
    h_ep1 = [0] * (D + 1)
    h_ep2 = [0] * (D + 1)
    h_wp1 = [0] * (D + 1)
    h_wp2 = [0] * (D + 1)
    j = 0
    while j <= D:
        in_e = [0] * (D + 1)
        in_w = [0] * (D + 1)
        k = 0
        while k <= D:
            sgn = 1 if (k % 2 == 0) else -1
            te = poly_inv(poch(1, 2 * (k + j + 1), 1, 1))
            tw = poly_inv(poch(1, 2 * (k + j) + 1, 1, 1))
            idx = 0
            lim = D - k
            while idx <= lim:
                in_e[idx + k] += sgn * te[idx]
                in_w[idx + k] += sgn * tw[idx]
                idx += 1
            k += 1
        w1 = poly_mul(poch(-1, 1, 2, j), poly_inv(poch(1, 2, 2, j)))
        pe1 = poly_mul(w1, in_e)
        pw1 = poly_mul(w1, in_w)
        idx = 0
        lim = D - j
        while idx <= lim:
            h_ep1[idx + j] += 2 * pe1[idx]
            h_wp1[idx + j] += 2 * pw1[idx]
            idx += 1
        jj = j * (j + 1)
        if jj <= D:
            w2 = poly_inv(poch(1, 2, 2, j))
            pe2 = poly_mul(w2, in_e)
            pw2 = poly_mul(w2, in_w)
            idx = 0
            lim = D - jj
            while idx <= lim:
                h_ep2[idx + jj] += pe2[idx]
                h_wp2[idx + jj] += pw2[idx]
                idx += 1
        j += 1
    th4_q2 = poly_mul(q2_inf, poly_inv(neg_q2_inf))
    if poly_mul(q2_inf, h_ep1) != e_p1:
        return 1
    if poly_mul(th4_q2, h_ep2) != e_p2:
        return 1
    if poly_mul(q2_inf, h_wp1) != w_p1:
        return 1
    if poly_mul(th4_q2, h_wp2) != w_p2:
        return 1

    # Check P_E and P_W strict positivity on deg 0..60
    i = 0
    while i <= D:
        if p_e[i] < 1 or p_w[i] < 1:
            return 1
        i += 1

    print("CHECK4_PASS conj3_deg=60 pe_60=" + str(p_e[60]) + " pw_60=" + str(p_w[60]) + " fac3_60=" + str(fac3[60]))
    print("ALL_CHECKS_PASSED TRIPOD_QSERIES_2612_50658")
    return 0


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        if sys.argv[2] not in ("1", "2", "3", "4"):
            print("USAGE: verify [--negative 1|2|3|4]", file=sys.stderr)
            return 2
        neg_mode = int(sys.argv[2])
    elif len(sys.argv) != 1:
        return 2
    return run_all(neg_mode)


if __name__ == "__main__":
    sys.exit(main())
