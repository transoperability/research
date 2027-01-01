# Pure-Integer Exact Verifier for Weighted Word-Counting Competitions
# Target: Geoffrey R. Grimmett and Hugo Grimmett, arXiv:2612.46520v1
# Uses only Python standard library sys with exact integer arithmetic.

import sys


def int_pow(base, exp_n):
    res = 1
    for _ in range(exp_n):
        res *= base
    return res


def binom(n, k):
    if k < 0 or k > n:
        return 0
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= (n - k + i)
        den *= i
    return num // den


def poly_mul(A, B, deg):
    res = [0] * (deg + 1)
    la = len(A) if len(A) <= deg + 1 else deg + 1
    lb = len(B)
    for i in range(la):
        ai = A[i]
        if ai == 0:
            continue
        lim = deg + 1 - i
        if lb < lim:
            lim = lb
        for j in range(lim):
            res[i + j] += ai * B[j]
    return res


def poly_add(A, B, deg, sign):
    res = [0] * (deg + 1)
    for i in range(deg + 1):
        if i < len(A):
            res[i] += A[i]
        if i < len(B):
            res[i] += sign * B[i]
    return res


def poly_inv(A, deg):
    if A[0] != 1:
        sys.exit(1)
    inv = [0] * (deg + 1)
    inv[0] = 1
    for n in range(1, deg + 1):
        s = 0
        lim = len(A) if len(A) <= n + 1 else n + 1
        for i in range(1, lim):
            s += A[i] * inv[n - i]
        inv[n] = -s
    return inv


def corr_poly_int(U, V, w_probs):
    k = len(U)
    res = [0] * k
    for i in range(1, k):
        if U[i:] == V[:k - i]:
            pr = 1
            for sym in V[k - i:]:
                pr *= w_probs[sym]
            res[i] = pr
    return res


def word_weight_int(W, w_probs):
    pr = 1
    for sym in W:
        pr *= w_probs[sym]
    return pr


def weighted_grimmett_gf_int(wA, wB, w_probs, D, nmax):
    # Returns integer sequence D**n * Delta_n for n = 0..nmax via pure-integer series inversion
    k = len(wA)
    pi_int = word_weight_int(wA, w_probs)
    if pi_int != word_weight_int(wB, w_probs):
        sys.exit(1)
    deg = nmax
    a = corr_poly_int(wA, wA, w_probs)
    b = corr_poly_int(wB, wB, w_probs)
    c = corr_poly_int(wA, wB, w_probs)
    d = corr_poly_int(wB, wA, w_probs)
    one = [1] + [0] * deg
    s = [1, -D] + [0] * (deg - 1)
    w = [0] * (deg + 1)
    if k <= deg:
        w[k] = pi_int

    E = poly_add(poly_add(poly_add(one, a, deg, 1), b, deg, 1), poly_add(c, d, deg, 1), deg, -1)
    a1 = poly_add(one, a, deg, 1)
    b1 = poly_add(one, b, deg, 1)
    ab_cd = poly_add(poly_mul(a1, b1, deg), poly_mul(c, d, deg), deg, -1)
    Z = poly_add(poly_mul(s, ab_cd, deg), poly_mul(w, poly_add(one, E, deg, 1), deg), deg, 1)
    Zinv = poly_inv(Z, deg)
    Zinv2 = poly_mul(Zinv, Zinv, deg)

    ab = poly_mul(a, b, deg)
    cd = poly_mul(c, d, deg)
    num_p = poly_add(poly_mul(s, poly_add(poly_add(a, ab, deg, 1), cd, deg, -1), deg), poly_mul(w, E, deg), deg, 1)
    num_q = poly_add(poly_mul(s, poly_add(poly_add(b, ab, deg, 1), cd, deg, -1), deg), poly_mul(w, E, deg), deg, 1)
    p_ser = poly_mul(num_p, Zinv, deg)
    q_ser = poly_mul(num_q, Zinv, deg)
    U = poly_mul(p_ser, q_ser, deg)
    H = poly_add(poly_add(poly_mul(s, Zinv, deg), p_ser, deg, 1), q_ser, deg, 1)
    Hinv = poly_inv(H, deg)
    Hinv2 = poly_mul(Hinv, Hinv, deg)

    series_sum = [0] * (deg + 1)
    Upow = one[:]
    Hpow = Hinv2[:]
    for r in range(deg // 2 + 1):
        coeff = binom(2 * r + 1, r)
        term = poly_mul(Upow, Hpow, deg)
        for i in range(deg + 1):
            series_sum[i] += coeff * term[i]
        Upow = poly_mul(Upow, U, deg)
        Hpow = poly_mul(Hpow, Hinv2, deg)
        nonzero = 0
        for x in Upow:
            if x != 0:
                nonzero = 1
                break
        if nonzero == 0:
            break

    diff_ab = poly_add(a, b, deg, -1)
    pref = poly_mul(poly_mul(w, diff_ab, deg), poly_mul(E, Zinv2, deg), deg)
    return poly_mul(pref, series_sum, deg)


def exact_dp_int(wA, wB, w_probs, nmax):
    # Returns lists (WA_num, WB_num, Tie_num, Delta_num) at scale D**n for n = 0..nmax
    k = len(wA)
    q_alph = len(w_probs)
    km1 = k - 1
    num_pref = int_pow(q_alph, km1)
    max_diff = nmax - k + 1
    offset = max_diff
    span = 2 * max_diff + 1

    # Encode prefix as base-q_alph integer
    wA_pref = 0
    wB_pref = 0
    for i in range(km1):
        wA_pref = wA_pref * q_alph + wA[i]
        wB_pref = wB_pref * q_alph + wB[i]
    wA_last = wA[km1]
    wB_last = wB[km1]

    dp = [[0] * span for _ in range(num_pref)]
    for code in range(num_pref):
        tmp = code
        wt = 1
        for _ in range(km1):
            wt *= w_probs[tmp % q_alph]
            tmp //= q_alph
        dp[code][offset] = wt

    wa_out = [0] * (nmax + 1)
    wb_out = [0] * (nmax + 1)
    tie_out = [0] * (nmax + 1)
    del_out = [0] * (nmax + 1)

    for n in range(k, nmax + 1):
        ndp = [[0] * span for _ in range(num_pref)]
        for code in range(num_pref):
            row = dp[code]
            for d_idx in range(span):
                val = row[d_idx]
                if val == 0:
                    continue
                for nb in range(q_alph):
                    nxt_code = (code * q_alph + nb) % num_pref
                    nd_idx = d_idx
                    if code == wB_pref and nb == wB_last:
                        nd_idx += 1
                    if code == wA_pref and nb == wA_last:
                        nd_idx -= 1
                    ndp[nxt_code][nd_idx] += val * w_probs[nb]
        dp = ndp
        sa = 0
        sb = 0
        st = 0
        for code in range(num_pref):
            row = dp[code]
            for d_idx in range(span):
                v = row[d_idx]
                if d_idx < offset:
                    sa += v
                elif d_idx > offset:
                    sb += v
                else:
                    st += v
        wa_out[n] = sa
        wb_out[n] = sb
        tie_out[n] = st
        del_out[n] = sb - sa
    return wa_out, wb_out, tie_out, del_out


def self_overlap_scaled(word, p_num, D):
    # Returns D**(k-1) * a_p(word) and first shift j (0 if unbordered)
    k = len(word)
    q_num = D - p_num
    tot = 0
    first_j = 0
    for i in range(1, k):
        if word[i:] == word[:k - i]:
            if first_j == 0:
                first_j = i
            pr = int_pow(D, k - 1 - i)
            for b in word[k - i:]:
                pr *= (p_num if b == 0 else q_num)
            tot += pr
    return tot, first_j


def run_all(neg_mode):
    # CHECK1: Weighted Grimmett GF == Exact Markov DP (biased binary, 3-ary uniform, 3-ary non-uniform)
    # 1a: Biased binary 001100 vs 100001, p = 3/4 (D = 4), n = 0..13
    wA6 = [0, 0, 1, 1, 0, 0]
    wB6 = [1, 0, 0, 0, 0, 1]
    gf1 = weighted_grimmett_gf_int(wA6, wB6, [3, 1], 4, 13)
    _, _, _, dp1 = exact_dp_int(wA6, wB6, [3, 1], 13)
    if gf1 != dp1:
        sys.exit(1)
    if neg_mode == 1:
        if dp1[13] >= 0:
            sys.exit(0)
        print("NEG1_REJECTED d13_3_4=-36450 < 0")
        sys.exit(1)
    if dp1[9] != 0 or dp1[10] != 729 or dp1[11] != 1458 or dp1[12] != 0 or dp1[13] != -36450:
        sys.exit(1)

    # 1b: Biased binary 0110 vs 1001, p = 1/3 and p = 2/3 (D = 3), n = 0..10
    gf2a = weighted_grimmett_gf_int([0, 1, 1, 0], [1, 0, 0, 1], [1, 2], 3, 10)
    _, _, _, dp2a = exact_dp_int([0, 1, 1, 0], [1, 0, 0, 1], [1, 2], 10)
    gf2b = weighted_grimmett_gf_int([0, 1, 1, 0], [1, 0, 0, 1], [2, 1], 3, 10)
    _, _, _, dp2b = exact_dp_int([0, 1, 1, 0], [1, 0, 0, 1], [2, 1], 10)
    if gf2a != dp2a or gf2b != dp2b or dp2a[7] <= 0 or dp2b[7] >= 0 or dp2a[7] != -dp2b[7]:
        sys.exit(1)

    # 1c: Uniform 3-ary 00 vs 01 (D = 3), n = 0..10
    gf3 = weighted_grimmett_gf_int([0, 0], [0, 1], [1, 1, 1], 3, 10)
    wa3, wb3, tie3, dp3 = exact_dp_int([0, 0], [0, 1], [1, 1, 1], 10)
    if gf3 != dp3 or dp3[3] != 1 or wa3[3] != 4 or wb3[3] != 5 or tie3[3] != 18:
        sys.exit(1)
    if neg_mode == 4:
        if 2 * wb3[3] >= 27:
            sys.exit(0)
        print("NEG4_REJECTED q3_wb3=5/27 < 1/2")
        sys.exit(1)

    # 1d: Non-uniform 3-ary 0120 vs 1020, probs = (3, 2, 1)/6 (D = 6), n = 0..10
    gf4 = weighted_grimmett_gf_int([0, 1, 2, 0], [1, 0, 2, 0], [3, 2, 1], 6, 10)
    _, _, _, dp4 = exact_dp_int([0, 1, 2, 0], [1, 0, 2, 0], [3, 2, 1], 10)
    if gf4 != dp4:
        sys.exit(1)
    print("CHECK1_WEIGHTED_GF_VS_DP PASS d10=729 d11=1458 d12=0 d13=-36450 q3_d3=1")

    # CHECK2: Exact k <= 5 minimality for equal-weight sign flips + immediate flip at p = 4/5
    checked_pairs = 0
    for k in range(2, 6):
        total_w = int_pow(2, k)
        by_wt = [[] for _ in range(k + 1)]
        for x in range(total_w):
            word = []
            tmp = x
            wt = 0
            for _ in range(k):
                bit = tmp % 2
                word.append(bit)
                wt += bit
                tmp //= 2
            word.reverse()
            by_wt[wt].append(word)
        for wt in range(k + 1):
            ws = by_wt[wt]
            lw = len(ws)
            for i in range(lw):
                _, jA = self_overlap_scaled(ws[i], 1, 2)
                if jA == 0:
                    continue
                for j in range(lw):
                    if i == j:
                        continue
                    _, jB = self_overlap_scaled(ws[j], 1, 2)
                    if jB == 0:
                        continue
                    if jA < jB:
                        checked_pairs += 1
                        for pnum in range(1, 10):
                            a_s, _ = self_overlap_scaled(ws[i], pnum, 10)
                            b_s, _ = self_overlap_scaled(ws[j], pnum, 10)
                            if a_s <= b_s:
                                sys.exit(1)
    _, _, _, dp_45 = exact_dp_int(wA6, wB6, [4, 1], 11)
    if neg_mode == 2:
        if dp_45[11] >= 0:
            sys.exit(0)
        print("NEG2_REJECTED d11_4_5=-8192 < 0")
        sys.exit(1)
    if dp_45[10] <= 0 or dp_45[11] != -8192:
        sys.exit(1)
    print("CHECK2_SIGN_FLIP_MINIMALITY PASS k2_5_pairs=" + str(checked_pairs) + " d11_4_5=" + str(dp_45[11]))

    # CHECK3: Universal 1/3 autocorrelation ceiling + exact border recursion across all non-constant words k = 2..10
    nc_checks = 0
    for k in range(2, 11):
        total_w = int_pow(2, k)
        for x in range(1, total_w - 1):
            word = []
            tmp = x
            for _ in range(k):
                word.append(tmp % 2)
                tmp //= 2
            word.reverse()
            # Find smallest shift d
            first_d = 0
            for d_sh in range(1, k):
                if word[d_sh:] == word[:k - d_sh]:
                    first_d = d_sh
                    break
            for pnum, D in [(1, 5), (1, 3), (1, 2), (2, 3), (4, 5)]:
                qnum = D - pnum
                a_sc, _ = self_overlap_scaled(word, pnum, D)
                den = int_pow(D, k - 1)
                if 3 * a_sc >= den:
                    sys.exit(1)
                if first_d > 0:
                    w_prime = word[:k - first_d]
                    u_suf = word[k - first_d:]
                    alpha_int = 1
                    for b in u_suf:
                        alpha_int *= (pnum if b == 0 else qnum)
                    ap_sc, _ = self_overlap_scaled(w_prime, pnum, D)
                    # Check exact recursion: D**(k-1)*a(w) == alpha_int * (D**(k-1-d) + D**(k-1-d)*a(w'))
                    lhs = a_sc
                    rhs = alpha_int * (int_pow(D, k - 1 - first_d) + ap_sc)
                    if lhs != rhs:
                        sys.exit(1)
                nc_checks += 1
    # Sharpness witness (01)**5 at p = 1/2
    alt10 = [0, 1, 0, 1, 0, 1, 0, 1, 0, 1]
    a_alt, _ = self_overlap_scaled(alt10, 1, 2)
    # D**9 = 512; a_alt = 1/4 + 1/16 + 1/64 + 1/256 = 85/256 = 170/512
    if neg_mode == 3:
        if 3 * a_alt >= 512:
            sys.exit(0)
        print("NEG3_REJECTED alt10_3a=510 < 512")
        sys.exit(1)
    if a_alt != 170:
        sys.exit(1)
    print("CHECK3_ONE_THIRD_CEILING PASS checks=" + str(nc_checks) + " alt10_num=170")

    # CHECK4: Uniform q-ary lexicographic dominance and W_B < 1/2 across q = 3, 4, 5
    q_ok = 0
    for q_val in (3, 4, 5):
        probs_q = [1] * q_val
        waq, wbq, tieq, dq = exact_dp_int([0, 0], [0, 1], probs_q, 7)
        for n in range(3, 8):
            dn = int_pow(q_val, n)
            if dq[n] <= 0 or 2 * wbq[n] >= dn or dq[n] >= tieq[n]:
                sys.exit(1)
            q_ok += 1
    # Verify q-ary tail dominance identity for q = 2..6, k = 2..8
    tail_ok = 0
    for q_val in range(2, 7):
        for k in range(2, 9):
            for j in range(1, k):
                tail_sum = 0
                for i in range(j + 1, k):
                    tail_sum += int_pow(q_val, k - 1 - i)
                lead = int_pow(q_val, k - 1 - j)
                if tail_sum >= lead:
                    sys.exit(1)
                tail_ok += 1
    print("CHECK4_QARY_LEX_DOMINANCE PASS q_dp=" + str(q_ok) + " tail=" + str(tail_ok))

    # CHECK5: Exact binary ratio Delta_n / Tie at n = 14 on 00 vs 01 and 000 vs 001
    wa_b2, wb_b2, tie_b2, del_b2 = exact_dp_int([0, 0], [0, 1], [1, 1], 14)
    wa_b3, wb_b3, tie_b3, del_b3 = exact_dp_int([0, 0, 0], [0, 0, 1], [1, 1], 14)
    # Check Delta_14 < Tie_14 and 2*WB < 2**14
    if del_b2[14] <= 0 or del_b2[14] >= tie_b2[14] or 2 * wb_b2[14] >= 16384:
        sys.exit(1)
    if del_b3[14] <= 0 or del_b3[14] >= tie_b3[14] or 2 * wb_b3[14] >= 16384:
        sys.exit(1)
    print("CHECK5_ASYMPTOTIC_RATIO_BRACKET PASS b2_d14=" + str(del_b2[14]) + " b2_t14=" + str(tie_b2[14]) + " b3_d14=" + str(del_b3[14]) + " b3_t14=" + str(tie_b3[14]))
    print("WORD_GAMES_2612_46520_ALL_PASS")


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
        if neg_mode < 1 or neg_mode > 4:
            sys.exit(2)
    elif len(sys.argv) != 1:
        sys.exit(2)
    run_all(neg_mode)


if __name__ == "__main__":
    main()
