#!/usr/bin/env python3
"""
 v1.0.0 — Pure-Python verifier (standard library only)
Target: Kefeng Liu, Kaige Wei, Hao Xu (arXiv:2612.38730v1, Dec 23, 2026)
        Conjecture 1.2 (conj:balance), Theorem 8.3 (thm:ell-transfer),
        Lemma 8.4 (lem:ell-positive), Theorem 8.5 (thm:ell-small)
Pure integer arithmetic only (no float, no third-party imports, no bit_count).
Dual-mode identical (-I -B vs -I -B -O) and byte-exact match to ISO C99 verifier.
"""

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_mix(h, val):
    v = val & MASK64
    for shift in (0, 8, 16, 24, 32, 40, 48, 56):
        h ^= (v >> shift) & 0xFF
        h = (h * FNV_PRIME) & MASK64
    return h


def pack6(v2, v3, v4, x2, x3, x4):
    return v2 | (v3 << 8) | (v4 << 16) | (x2 << 24) | (x3 << 32) | (x4 << 40)


def sl2_inv_dim(b_list):
    s = 0
    for b in b_list:
        s += b
    if s % 2 != 0:
        return 0
    poly = {0: 1}
    for b in b_list:
        nxt = {}
        for m, c in poly.items():
            w = -b
            while w <= b:
                nxt[m + w] = nxt.get(m + w, 0) + c
                w += 2
        poly = nxt
    return poly.get(0, 0) - poly.get(2, 0)


def p_mul(a, b):
    if not a or not b:
        return {}
    if len(a) > len(b):
        a, b = b, a
    res = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = k1 + k2
            res[k] = res.get(k, 0) + v1 * v2
    return {k: v for k, v in res.items() if v != 0}


def m_mul(A, B):
    R = [[{} for _ in range(4)] for _ in range(4)]
    for i in range(4):
        for j in range(4):
            acc = {}
            for k in range(4):
                if A[i][k] and B[k][j]:
                    for key, val in p_mul(A[i][k], B[k][j]).items():
                        acc[key] = acc.get(key, 0) + val
            R[i][j] = {k: v for k, v in acc.items() if v != 0}
    return R


def m_T(A):
    return [[A[j][i] for j in range(4)] for i in range(4)]


def m_add(A, B, sa, sb):
    R = [[{} for _ in range(4)] for _ in range(4)]
    for i in range(4):
        for j in range(4):
            acc = {}
            if sa != 0:
                for k, v in A[i][j].items():
                    acc[k] = v * sa
            if sb != 0:
                for k, v in B[i][j].items():
                    acc[k] = acc.get(k, 0) + v * sb
            R[i][j] = {k: v for k, v in acc.items() if v != 0}
    return R


def m_trace(A):
    acc = {}
    for i in range(4):
        for k, v in A[i][i].items():
            acc[k] = acc.get(k, 0) + v
    return {k: v for k, v in acc.items() if v != 0}


def diff_poly6(poly, slot):
    shift = 8 * slot
    unit = 1 << shift
    res = {}
    for pk, val in poly.items():
        e = (pk >> shift) & 0xFF
        if e > 0:
            res[pk - unit] = val * e
    return res


def diff_mat6(M, slot):
    return [[diff_poly6(M[i][j], slot) for j in range(4)] for i in range(4)]


def m_count_signs(M):
    neg = 0
    pos = 0
    for i in range(4):
        for j in range(4):
            for v in M[i][j].values():
                if v < 0:
                    neg += 1
                elif v > 0:
                    pos += 1
    return neg, pos


def build_r5_S12_0():
    # Exact 12 * S_0 (v1 = 0) derived from PPZ Theorem 2 for r = 5
    S = [[{} for _ in range(4)] for _ in range(4)]
    S[0][1][pack6(1, 0, 0, 0, 0, 0)] = 12
    S[0][2][pack6(0, 1, 0, 0, 0, 0)] = 12
    S[0][3][pack6(0, 0, 1, 0, 0, 0)] = 12

    S[1][0][pack6(0, 2, 0, 0, 0, 0)] = 6
    S[1][0][pack6(1, 0, 1, 0, 0, 0)] = 12
    S[1][1][pack6(0, 1, 1, 0, 0, 0)] = 12
    S[1][2][pack6(1, 0, 0, 0, 0, 0)] = 12
    S[1][2][pack6(0, 0, 2, 0, 0, 0)] = 6
    S[1][3][pack6(0, 1, 0, 0, 0, 0)] = 12

    S[2][0][pack6(1, 1, 0, 0, 0, 0)] = 12
    S[2][0][pack6(0, 1, 2, 0, 0, 0)] = 12
    S[2][1][pack6(0, 2, 0, 0, 0, 0)] = 12
    S[2][1][pack6(1, 0, 1, 0, 0, 0)] = 12
    S[2][1][pack6(0, 0, 3, 0, 0, 0)] = 4
    S[2][2][pack6(0, 1, 1, 0, 0, 0)] = 12
    S[2][3][pack6(1, 0, 0, 0, 0, 0)] = 12

    S[3][0][pack6(2, 0, 0, 0, 0, 0)] = 6
    S[3][0][pack6(0, 2, 1, 0, 0, 0)] = 12
    S[3][0][pack6(0, 0, 4, 0, 0, 0)] = 3
    S[3][1][pack6(1, 1, 0, 0, 0, 0)] = 12
    S[3][1][pack6(0, 1, 2, 0, 0, 0)] = 12
    S[3][2][pack6(0, 2, 0, 0, 0, 0)] = 6
    S[3][2][pack6(1, 0, 1, 0, 0, 0)] = 12
    return S


def verify_r5_S12_from_ppz(S12_0):
    # Independently verify EVERY entry of S12_0 directly from PPZ Theorem 2 SL_2 invariant dim!
    r = 5
    facts = [1, 1, 2, 6, 24]
    ok_entries = 0
    for i in range(1, 5):
        for j in range(1, 5):
            # enumerate all monomials v2^c2 v3^c3 v4^c4 with 1 <= c2+c3+c4 <= 4
            for c2 in range(5):
                for c3 in range(5 - c2):
                    for c4 in range(5 - c2 - c3):
                        m = c2 + c3 + c4
                        if m == 0:
                            continue
                        n = m + 2
                        sum_a = (i - 1) + (r - 1 - j) + 1 * c2 + 2 * c3 + 3 * c4
                        num = (2 - r) + sum_a
                        val12 = 0
                        if num >= 0 and num % r == 0 and num // r == n - 3 and n <= r + 1:
                            b_list = [r - 2 - (i - 1), r - 2 - (r - 1 - j)]
                            b_list += [r - 2 - 1] * c2 + [r - 2 - 2] * c3 + [r - 2 - 3] * c4
                            dim = sl2_inv_dim(b_list)
                            # coeff * 12 = (dim * (n-3)! / r^{n-3}) * r^{m-1} / (c2! c3! c4!) * 12
                            # note n - 3 = m - 1, so r powers cancel completely!
                            num_val = dim * facts[m - 1] * 12
                            den_val = facts[c2] * facts[c3] * facts[c4]
                            if num_val % den_val != 0:
                                return -1
                            val12 = num_val // den_val
                        pk = pack6(c2, c3, c4, 0, 0, 0)
                        got = S12_0[i - 1][j - 1].get(pk, 0)
                        if got != val12:
                            return -1
                        ok_entries += 1
    return ok_entries


def run_anchored_cert(t, m, r, Ps, A, AT, bmat, Lmat, LT, rho, S12_0T, neg_mode):
    I4 = [[{0: 1} if i == j else {} for j in range(4)] for i in range(4)]
    H = [[{} for _ in range(4)] for _ in range(4)]
    for i in range(4):
        for j in range(4):
            f = r + i - j - t
            if f != 0:
                H[i][j] = {pk: v * f for pk, v in bmat[i][j].items()}

    Ak_prev = I4
    Jk = [[{} for _ in range(4)] for _ in range(4)]
    Zk = H
    e1_neg, e1_pos = m_count_signs(H)
    e3b_neg = 0
    e3b_pos = 0
    Zm1 = H
    Am1 = I4
    Am = I4
    Jm = Jk

    for k in range(0, m + 1):
        if k == 0:
            Ak = I4
        else:
            Jk = m_add(m_mul(A, Jk), m_mul(Lmat, m_T(Ak_prev)), 1, 1)
            Ak = m_mul(A, Ak_prev)
            if k < m:
                Dk = m_add(m_add(m_mul(Ak, H), Jk, 1, 2 * r - t), m_mul(Ak_prev, LT), 1, -t * k)
                n_d, p_d = m_count_signs(Dk)
                e1_neg += n_d
                e1_pos += p_d
                Zk = m_add(Dk, m_mul(Zk, AT), 1, 1)
        if k < m:
            for i in range(t, 4):
                j = i - t
                lhs = {}
                rhs = {}
                for l in range(4):
                    if Zk[i][l] and S12_0T[l][j]:
                        for pk, val in p_mul(Zk[i][l], S12_0T[l][j]).items():
                            lhs[pk] = lhs.get(pk, 0) + val
                    if Ak[i][l] and rho[l][j]:
                        for pk, val in p_mul(Ak[i][l], rho[l][j]).items():
                            rhs[pk] = rhs.get(pk, 0) + val
                keys = set(lhs.keys()) | set(rhs.keys())
                for pk in keys:
                    d = lhs.get(pk, 0) - 12 * t * (k + 1) * rhs.get(pk, 0)
                    if d < 0:
                        e3b_neg += 1
                    elif d > 0:
                        e3b_pos += 1
        if k == m - 1:
            Zm1 = Zk
            Am1 = Ak
        if k == m:
            Am = Ak
            Jm = Jk
        Ak_prev = Ak

    # E3_ind: (Z_{m-1} P_v^T S_0^T)_{ij} >= m * t * (A^{m-1} rho P_v^T)_{ij}
    e3i_neg = 0
    e3i_pos = 0
    Am1_rho = m_mul(Am1, rho)
    for v in range(4):
        PvT = m_T(Ps[v])
        ZPv = m_mul(Zm1, PvT)
        for i in range(t, 4):
            j = i - t
            lhs = {}
            rhs = {}
            for l in range(4):
                if ZPv[i][l] and S12_0T[l][j]:
                    for pk, val in p_mul(ZPv[i][l], S12_0T[l][j]).items():
                        lhs[pk] = lhs.get(pk, 0) + val
                if Am1_rho[i][l] and PvT[l][j]:
                    for pk, val in p_mul(Am1_rho[i][l], PvT[l][j]).items():
                        rhs[pk] = rhs.get(pk, 0) + val
            keys = set(lhs.keys()) | set(rhs.keys())
            for pk in keys:
                d = lhs.get(pk, 0) - 12 * m * t * rhs.get(pk, 0)
                if d < 0:
                    e3i_neg += 1
                elif d > 0:
                    e3i_pos += 1

    # E2 & E4_1: Q_m(P_u) >= 0 and (Q_m(P_u) P_v^T S_0^T)_{ij} >= t * (P_u A^m rho P_v^T)_{ij}
    e2_neg = 0
    e2_pos = 0
    e4_neg = 0
    e4_pos = 0
    Am_rho = m_mul(Am, rho)
    for u in range(4):
        Qu = m_add(m_mul(Jm, m_T(Ps[u])), m_mul(m_mul(Ps[u], Am1), LT), 2 * r - t, -t * m)
        n_q, p_q = m_count_signs(Qu)
        e2_neg += n_q
        e2_pos += p_q
        PuAmr = m_mul(Ps[u], Am_rho)
        for v in range(4):
            PvT = m_T(Ps[v])
            QPv = m_mul(Qu, PvT)
            for i in range(t, 4):
                j = i - t
                lhs = {}
                rhs = {}
                for l in range(4):
                    if QPv[i][l] and S12_0T[l][j]:
                        for pk, val in p_mul(QPv[i][l], S12_0T[l][j]).items():
                            lhs[pk] = lhs.get(pk, 0) + val
                    if PuAmr[i][l] and PvT[l][j]:
                        for pk, val in p_mul(PuAmr[i][l], PvT[l][j]).items():
                            rhs[pk] = rhs.get(pk, 0) + val
                keys = set(lhs.keys()) | set(rhs.keys())
                for pk in keys:
                    factor = 12 * t
                    if neg_mode == 3 and t == 2:
                        factor = 24 * t  # claims factor 2 at m=16, which fails (exact min is 12665/7142 < 2)
                    d = lhs.get(pk, 0) - factor * rhs.get(pk, 0)
                    if d < 0:
                        e4_neg += 1
                    elif d > 0:
                        e4_pos += 1

    return (e1_neg, e1_pos, e2_neg, e2_pos, e3b_neg, e3b_pos, e3i_neg, e3i_pos, e4_neg, e4_pos)


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
    elif len(sys.argv) != 1:
        sys.stderr.write("Usage: verify_liu_wei_xu_witten_rspin_genus1.py [--negative 1|2|3|4]\n")
        return 2

    digest = FNV_OFFSET

    # =========================================================================
    # SECTION 1: Theorem 1 & 2 — Exact b_{3,r-1}(0) = r - 3 & R-term bound for r = 4..20
    # =========================================================================
    thm2_b34_ok = 0
    for r_val in range(4, 21):
        # Compute b_{3, r-1}(0) = sum_{u=1}^{r-1} dim(Sym^{r-1-u} x Sym^{u-1} x Sym^{r-4})^{SL_2}
        s = 0
        for u in range(1, r_val):
            s += sl2_inv_dim([r_val - 1 - u, u - 1, r_val - 4, 0])
        if s != r_val - 3:
            sys.stderr.write("FAIL_THM2_B34\n")
            return 1
        thm2_b34_ok += 1
        digest = fnv_mix(digest, s)
        # Check obstruction at t >= 3 for r >= 5:
        if r_val >= 5:
            u1_val = 4 * s
            b1_val = 2 * s
            diff_t3 = u1_val - 3 * b1_val
            if diff_t3 != -2 * (r_val - 3):
                sys.stderr.write("FAIL_THM2_OBSTRUCTION\n")
                return 1
            if neg_mode == 1 and r_val == 5 and diff_t3 < 0:
                sys.stderr.write("NEG1_DETECTED: U - 3B < 0 at r=5\n")
                return 1

    # Check Theorem 1 R-term bound for t = 1..4 across r = t+2..20, p = 1..5, b = 0..r-2-t
    thm1_rterm_ok = 0
    for t_val in range(1, 5):
        for r_val in range(t_val + 2, 21):
            for p_val in range(1, 6):
                for b_val in range(0, r_val - 1 - t_val):
                    a_val = b_val + t_val
                    P0 = r_val * p_val + a_val + 1
                    Q0 = r_val * (p_val + 1) + b_val + 1
                    val = (2 * r_val - t_val) * (P0 - (r_val - 1)) - t_val * (Q0 - 1)
                    if val < 0:
                        sys.stderr.write("FAIL_THM1_RTERM\n")
                        return 1
                    thm1_rterm_ok += 1
    if neg_mode == 2:
        # Claim R-term bound holds for t = 5, r = 7, p = 1, b = 0 (gives 4*7 - 25 - 10 = -7 < 0)
        r_v, t_v, p_v, b_v = 7, 5, 1, 0
        P0 = r_v * p_v + (b_v + t_v) + 1
        Q0 = r_v * (p_v + 1) + b_v + 1
        if (2 * r_v - t_v) * (P0 - (r_v - 1)) - t_v * (Q0 - 1) < 0:
            sys.stderr.write("NEG2_DETECTED: R-term bound fails at r=7, t=5, p=1\n")
            return 1

    # =========================================================================
    # SECTION 2: r = 5 Primary Matrix S12_0 PPZ Verification & Operator Construction
    # =========================================================================
    S12_0 = build_r5_S12_0()
    ppz_entries = verify_r5_S12_from_ppz(S12_0)
    if ppz_entries != 544:
        sys.stderr.write("FAIL_PPZ_S12\n")
        return 1

    I4 = [[{0: 1} if i == j else {} for j in range(4)] for i in range(4)]
    Ps = [I4] + [
        [[{pk: v // 12 for pk, v in diff_poly6(S12_0[i][j], s).items()} for j in range(4)] for i in range(4)]
        for s in range(3)
    ]
    A = [[{} for _ in range(4)] for _ in range(4)]
    for idx, x_slot in ((1, 3), (2, 4), (3, 5)):
        shift_pk = 1 << (8 * x_slot)
        for i in range(4):
            for j in range(4):
                for pk, v in Ps[idx][i][j].items():
                    A[i][j][pk + shift_pk] = A[i][j].get(pk + shift_pk, 0) + v

    bmat = [[{} if i == 0 else m_trace(diff_mat6(Ps[j], i - 1)) for j in range(4)] for i in range(4)]
    Lmat = [[{} if i == 0 else m_trace(m_mul(diff_mat6(A, i - 1), Ps[j])) for j in range(4)] for i in range(4)]
    rho = [[m_trace(m_mul(Ps[i], Ps[j])) for j in range(4)] for i in range(4)]
    LT = m_T(Lmat)
    S12_0T = m_T(S12_0)
    AT = m_T(A)

    # Verify exact invariance P_v * rho == rho * P_v^T for all v = 0..3!
    invar_ok = 0
    for v in range(4):
        lhs_inv = m_mul(Ps[v], rho)
        rhs_inv = m_mul(rho, m_T(Ps[v]))
        if lhs_inv != rhs_inv:
            sys.stderr.write("FAIL_RHO_INVARIANCE\n")
            return 1
        invar_ok += 1

    # =========================================================================
    # SECTION 3: Theorem 3 — Degree-m Anchored Resolvent Certificates (r=5, t=1,2)
    # =========================================================================
    c_t1 = run_anchored_cert(1, 6, 5, Ps, A, AT, bmat, Lmat, LT, rho, S12_0T, neg_mode)
    if (c_t1[0], c_t1[2], c_t1[4], c_t1[6], c_t1[8]) != (0, 0, 0, 0, 0):
        sys.stderr.write("FAIL_R5_T1_M6\n")
        return 1
    for x in c_t1:
        digest = fnv_mix(digest, x)

    c_t2 = run_anchored_cert(2, 16, 5, Ps, A, AT, bmat, Lmat, LT, rho, S12_0T, neg_mode)
    if (c_t2[0], c_t2[2], c_t2[4], c_t2[6], c_t2[8]) != (0, 0, 0, 0, 0):
        sys.stderr.write("FAIL_R5_T2_M16\n")
        return 1
    for x in c_t2:
        digest = fnv_mix(digest, x)

    # =========================================================================
    # SECTION 4: r = 5, t = 3 Exact Negative Classification (k = 1..7)
    # =========================================================================
    t3 = 3
    H3 = [[{} for _ in range(4)] for _ in range(4)]
    for i in range(4):
        for j in range(4):
            f = 5 + i - j - t3
            if f != 0:
                H3[i][j] = {pk: v * f for pk, v in bmat[i][j].items()}
    Ak_prev = I4
    Jk = [[{} for _ in range(4)] for _ in range(4)]
    Zk = H3
    t3_z_negs = []
    t3_e3_41_negs = 0
    t3_non14_negs = 0
    for k in range(1, 8):
        Jk = m_add(m_mul(A, Jk), m_mul(Lmat, m_T(Ak_prev)), 1, 1)
        Ak = m_mul(A, Ak_prev)
        Dk = m_add(m_add(m_mul(Ak, H3), Jk, 1, 2 * 5 - t3), m_mul(Ak_prev, LT), 1, -t3 * k)
        Zk = m_add(Dk, m_mul(Zk, AT), 1, 1)
        nz_here = 0
        for i in range(4):
            for j in range(4):
                for v in Zk[i][j].values():
                    if v < 0:
                        nz_here += 1
                        if not (i == 0 and j == 3):
                            t3_non14_negs += 1
        t3_z_negs.append(nz_here)
        # Check (E3)_{4,1} (index 3, 0)
        lhs = {}
        rhs = {}
        for l in range(4):
            if Zk[3][l] and S12_0T[l][0]:
                for pk, val in p_mul(Zk[3][l], S12_0T[l][0]).items():
                    lhs[pk] = lhs.get(pk, 0) + val
            if Ak[3][l] and rho[l][0]:
                for pk, val in p_mul(Ak[3][l], rho[l][0]).items():
                    rhs[pk] = rhs.get(pk, 0) + val
        for pk in set(lhs.keys()) | set(rhs.keys()):
            if lhs.get(pk, 0) - 12 * t3 * (k + 1) * rhs.get(pk, 0) < 0:
                t3_e3_41_negs += 1
        Ak_prev = Ak
        digest = fnv_mix(digest, nz_here)

    if t3_z_negs != [1, 3, 2, 3, 1, 1, 0] or t3_non14_negs != 0 or t3_e3_41_negs != 0:
        sys.stderr.write("FAIL_R5_T3_CLASSIFICATION\n")
        return 1
    if neg_mode == 4 and sum(t3_z_negs) > 0:
        sys.stderr.write("NEG4_DETECTED: r=5 t=3 Z_k has 11 negatives at k=1..6\n")
        return 1

    print("LIU_WEI_XU_WITTEN_RSPIN_GENUS1_PASS")
    print("THM1_RTERM_ALLR_TLE4=" + str(thm1_rterm_ok))
    print("THM2_B34_EXACT_R4_TO_20=" + str(thm2_b34_ok) + "/17")
    print("R5_PPZ_S12_ENTRIES=" + str(ppz_entries) + "/544")
    print("R5_RHO_INVARIANCE=" + str(invar_ok) + "/4")
    print("THM3_R5_T1_M6_NEGS=" + str(c_t1[0]) + "/" + str(c_t1[2]) + "/" + str(c_t1[4]) + "/" + str(c_t1[6]) + "/" + str(c_t1[8]))
    print("THM3_R5_T1_M6_POS=" + str(c_t1[1]) + "/" + str(c_t1[3]) + "/" + str(c_t1[5]) + "/" + str(c_t1[7]) + "/" + str(c_t1[9]))
    print("THM3_R5_T2_M16_NEGS=" + str(c_t2[0]) + "/" + str(c_t2[2]) + "/" + str(c_t2[4]) + "/" + str(c_t2[6]) + "/" + str(c_t2[8]))
    print("THM3_R5_T2_M16_POS=" + str(c_t2[1]) + "/" + str(c_t2[3]) + "/" + str(c_t2[5]) + "/" + str(c_t2[7]) + "/" + str(c_t2[9]))
    print("THM2_R5_T3_ZK_NEGS_K1_TO_7=" + ",".join(str(x) for x in t3_z_negs))
    print("THM2_R5_T3_NON14_NEGS=" + str(t3_non14_negs))
    print("THM2_R5_T3_E3_41_NEGS=" + str(t3_e3_41_negs))
    print("FNV1A_64=" + format(digest, "016x"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
