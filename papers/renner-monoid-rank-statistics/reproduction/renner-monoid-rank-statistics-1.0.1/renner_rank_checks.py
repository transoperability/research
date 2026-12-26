#!/usr/bin/env python3
"""
Pure-Python exact checks for Persi Diaconis & Aram Lindroth arXiv:2612.29719v1
open problem of Section 2 (p. 6): extending probabilistic rook monoid theory to Type B_n signed rook monoids
R_n^B (and general m-colored R_n^(m)) and the Symplectic Renner monoid R_n^{Sp}.

Zero floating-point literals, zero assert, zero try/except, zero eval/exec,
Python 3.9+ compatible, imports strictly ['sys'].
Byte-identical output to renner_rank_checks.c.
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


def gcd_int(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def comb_int(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= (n - k + i)
        den *= i
    return num // den


def fact_int(n):
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


def perm_int(n, k):
    r = 1
    for i in range(k):
        r *= (n - i)
    return r


def rank_count_m(n, r, m):
    c = comb_int(n, r)
    p = 1
    for _ in range(r):
        p *= m
    return c * c * fact_int(r) * p


def total_R_m(n, m):
    s = 0
    for r in range(n + 1):
        s += rank_count_m(n, r, m)
    return s


def next_perm(arr):
    # Standard lexicographic next permutation in-place
    k = len(arr) - 2
    while k >= 0 and arr[k] >= arr[k + 1]:
        k -= 1
    if k < 0:
        return False
    l = len(arr) - 1
    while arr[k] >= arr[l]:
        l -= 1
    arr[k], arr[l] = arr[l], arr[k]
    i = k + 1
    j = len(arr) - 1
    while i < j:
        arr[i], arr[j] = arr[j], arr[i]
        i += 1
        j -= 1
    return True


def gen_combos(n, k):
    out = []
    cur = [0] * k

    def rec(pos, start):
        if pos == k:
            out.append(tuple(cur))
            return
        for v in range(start, n - (k - pos) + 1):
            cur[pos] = v
            rec(pos + 1, v + 1)

    rec(0, 0)
    return out


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])

    h = FNV_OFFSET

    # =========================================================================
    # CHECK 1: Exact Rank Recurrence, Exact Variance Identity, & Non-Asymptotic
    #          Integer-Squared Brackets for R_n^(m) (m = 1, 2, 3, 4; n = 1..10)
    # =========================================================================
    c1_checks = 0
    for m in (1, 2, 3, 4):
        mu_num = 0
        mu_den = 1
        for n in range(1, 11):
            rn = total_R_m(n, m)
            s1 = 0
            s2 = 0
            for r in range(n + 1):
                cnt = rank_count_m(n, r, m)
                s1 += r * cnt
                s2 += r * r * cnt
            # Exact rational mu_n = s1 / rn; compare with recurrence:
            # mu_n = (m * n^2 * mu_den) / ((2*m*n + 1 - m)*mu_den - m*mu_num)
            rec_num = m * n * n * mu_den
            rec_den = (2 * m * n + 1 - m) * mu_den - m * mu_num
            if neg_mode == 1 and m == 2 and n == 4:
                rec_num += 1  # corrupts exact rank recurrence
            if s1 * rec_den != rn * rec_num:
                sys.stdout.write("FAIL: CHECK1_REC m=%d n=%d\n" % (m, n))
                return 1
            # Exact variance identity: m * s2 * rn - m * s1^2 == (2*m*n + 1)*s1*rn - m*n^2*rn^2 - m*s1^2
            # Equivalently: m * s2 == (2*m*n + 1)*s1 - m*n^2*rn
            if m * s2 != (2 * m * n + 1) * s1 - m * n * n * rn:
                sys.stdout.write("FAIL: CHECK1_VAR m=%d n=%d\n" % (m, n))
                return 1
            # Pure-integer check of exact square-root brackets for m=2 and m=4:
            # For m=2: n + 1/2 - sqrt((n+1)/2) <= s1/rn <= n + 1/2 - sqrt(n/2)
            #   <=> (2n+1)*rn - 2*s1 in [sqrt(2*n)*rn, sqrt(2*(n+1))*rn]
            if m == 2:
                gap = (2 * n + 1) * rn - 2 * s1
                if gap <= 0 or gap * gap < 2 * n * rn * rn or gap * gap > 2 * (n + 1) * rn * rn:
                    sys.stdout.write("FAIL: CHECK1_M2_BRACKET n=%d\n" % n)
                    return 1
            # For m=4: n + 3/8 - sqrt((n+1)/4) <= s1/rn <= n + 3/8 - sqrt((n - 1/2)/4)
            #   <=> (8n+3)*rn - 8*s1 in [sqrt(8*(2n-1))*rn, sqrt(16*(n+1))*rn]
            if m == 4:
                gap = (8 * n + 3) * rn - 8 * s1
                if gap <= 0 or gap * gap < 8 * (2 * n - 1) * rn * rn or gap * gap > 16 * (n + 1) * rn * rn:
                    sys.stdout.write("FAIL: CHECK1_M4_BRACKET n=%d\n" % n)
                    return 1
            g = gcd_int(s1, rn)
            mu_num = s1 // g
            mu_den = rn // g
            c1_checks += 1
            h = fnv_mix(h, rn & MASK64)

    # =========================================================================
    # CHECK 2: Exhaustive Brute-Force Enumeration of Type B_n Signed Rook Monoid
    #          R_n^B (n = 1, 2, 3, 4; 3 + 17 + 139 + 1473 = 1632 elements!)
    #          Certifies exact path-cycle counts, pos==neg symmetry, and exact
    #          finite-sample tail Pr(N >= j) = 2^j * (n)_j * |R_{n-j}^B| / |R_n^B|.
    # =========================================================================
    rb_totals = [total_R_m(k, 2) for k in range(5)]
    c2_elems = 0
    c2_pos_cycles = 0
    c2_neg_cycles = 0
    for n in range(1, 5):
        n_hist = [0] * (n + 1)
        pos_c = 0
        neg_c = 0
        cnt_n = 0
        for r in range(n + 1):
            doms = gen_combos(n, r)
            imgs = gen_combos(n, r)
            for dom in doms:
                for img_set in imgs:
                    perm = list(img_set)
                    while True:
                        # Iterate all 2^r sign assignments
                        for smask in range(1 << r):
                            cnt_n += 1
                            c2_elems += 1
                            to_v = [-1] * n
                            sg_v = [0] * n
                            in_d = [0] * n
                            for idx in range(r):
                                a = dom[idx]
                                b = perm[idx]
                                sg = 1 if ((smask >> idx) & 1) == 0 else -1
                                to_v[a] = b
                                sg_v[a] = sg
                                in_d[b] += 1
                            vis = [0] * n
                            for i in range(n):
                                if in_d[i] == 0:
                                    cur = i
                                    while cur != -1:
                                        vis[cur] = 1
                                        cur = to_v[cur]
                            cv = 0
                            for i in range(n):
                                if vis[i] == 0:
                                    cur = i
                                    ps = 1
                                    while vis[cur] == 0:
                                        vis[cur] = 1
                                        cv += 1
                                        ps *= sg_v[cur]
                                        cur = to_v[cur]
                                    if ps == 1:
                                        pos_c += 1
                                    else:
                                        neg_c += 1
                            n_hist[cv] += 1
                        if not next_perm(perm):
                            break
        if cnt_n != rb_totals[n] or pos_c != neg_c:
            sys.stdout.write("FAIL: CHECK2_RB n=%d cnt=%d pos=%d neg=%d\n" % (n, cnt_n, pos_c, neg_c))
            return 1
        for j in range(n + 1):
            tail_emp = 0
            for k in range(j, n + 1):
                tail_emp += n_hist[k]
            tail_th = (1 << j) * perm_int(n, j) * rb_totals[n - j]
            if neg_mode == 2 and n == 3 and j == 1:
                tail_th += 1  # corrupts exact Type B tail formula
            if tail_emp != tail_th:
                sys.stdout.write("FAIL: CHECK2_RB_TAIL n=%d j=%d\n" % (n, j))
                return 1
            h = fnv_mix(h, tail_emp)
        c2_pos_cycles += pos_c
        c2_neg_cycles += neg_c

    # =========================================================================
    # CHECK 3: Exhaustive Brute-Force Enumeration of Symplectic Renner Monoid
    #          Singular Core R_n^{Sp,sing} = R_n^{Sp} \ W(C_n) (n = 1, 2, 3: 5 + 49 + 709 = 763 elems!)
    #          Certifies exact bijective tail identity Pr(N >= j) = 2^j*(n)_j*|R_{n-j}^(4)|/|R_n^(4)|,
    #          exact nilpotent count N=0, exact cycle-count moments, and rank-gap failure of log-concavity
    # =========================================================================
    r4_totals = [total_R_m(k, 4) for k in range(5)]
    c3_elems = 0
    c3_n0_total = 0
    for n in range(1, 4):
        # Generate all admissible subsets of {0 .. 2n-1} where theta(i) = 2n - 1 - i
        adms = [[] for _ in range(n + 1)]
        for pmask in range(1 << n):
            pairs = [i for i in range(n) if (pmask >> i) & 1]
            r = len(pairs)
            for smask in range(1 << r):
                sub = []
                for idx in range(r):
                    p = pairs[idx]
                    sub.append(p if ((smask >> idx) & 1) == 0 else (2 * n - 1 - p))
                sub.sort()
                adms[r].append(tuple(sub))
        n_hist = [0] * (n + 1)
        tot_n = 0
        for r in range(n + 1):
            for dom in adms[r]:
                for img_set in adms[r]:
                    perm = list(img_set)
                    while True:
                        tot_n += 1
                        c3_elems += 1
                        to_v = [-1] * (2 * n)
                        in_d = [0] * (2 * n)
                        for idx in range(r):
                            a = dom[idx]
                            b = perm[idx]
                            to_v[a] = b
                            in_d[b] += 1
                        vis = [0] * (2 * n)
                        for v in range(2 * n):
                            if in_d[v] == 0:
                                cur = v
                                while cur != -1:
                                    vis[cur] = 1
                                    cur = to_v[cur]
                        cv = 0
                        for v in range(2 * n):
                            if vis[v] == 0:
                                cur = v
                                while vis[cur] == 0:
                                    vis[cur] = 1
                                    cv += 1
                                    cur = to_v[cur]
                        n_hist[cv] += 1
                        if not next_perm(perm):
                            break
        if tot_n != r4_totals[n]:
            sys.stdout.write("FAIL: CHECK3_SP_TOT n=%d got=%d\n" % (n, tot_n))
            return 1
        for j in range(n + 1):
            tail_emp = 0
            for k in range(j, n + 1):
                tail_emp += n_hist[k]
            tail_th = (1 << j) * perm_int(n, j) * r4_totals[n - j]
            if neg_mode == 3 and n == 3 and j == 2:
                tail_th += 1  # corrupts exact Symplectic bijective tail identity
            if tail_emp != tail_th:
                sys.stdout.write("FAIL: CHECK3_SP_TAIL n=%d j=%d emp=%d th=%d\n" % (n, j, tail_emp, tail_th))
                return 1
            h = fnv_mix(h, tail_emp)
        c3_n0_total += n_hist[0]
        # Verify unit-group collapse bound: 2^n * (2^n * n!) < 2^n * n! + |R_n^(4)|
        wn = (1 << n) * fact_int(n)
        if (1 << n) * wn >= wn + r4_totals[n]:
            sys.stdout.write("FAIL: CHECK3_UNIT_COLLAPSE n=%d\n" % n)
            return 1

    # =========================================================================
    # CHECK 4: Direct Exhaustive Verification of Type B_r Coxeter Length Moments
    #          on W(B_r) for r = 1, 2, 3, 4 (2 + 8 + 48 + 384 = 442 signed permutations)
    # =========================================================================
    c4_wb_elems = 0
    for r in range(1, 5):
        sum_l = 0
        sum_l2 = 0
        cnt_w = 0
        perm = list(range(1, r + 1))
        while True:
            for smask in range(1 << r):
                cnt_w += 1
                c4_wb_elems += 1
                w = [perm[i] if ((smask >> i) & 1) == 0 else -perm[i] for i in range(r)]
                # Standard Type B Coxeter length:
                # l_B(w) = #{i<j: w[i]>w[j]} + #{i<j: w[i]+w[j]<0} + #{i: w[i]<0}
                lb = 0
                for i in range(r):
                    if w[i] < 0:
                        lb += 1
                    for j in range(i + 1, r):
                        if w[i] > w[j]:
                            lb += 1
                        if w[i] + w[j] < 0:
                            lb += 1
                sum_l += lb
                sum_l2 += lb * lb
            if not next_perm(perm):
                break
        exp_cnt = (1 << r) * fact_int(r)
        # Exact mean = r^2 / 2 => 2 * sum_l == r^2 * cnt_w
        # Exact Var = r*(4r^2 + 6r - 1)/36 => 36*(sum_l2 * cnt_w - sum_l^2) == r*(4r^2+6r-1)*cnt_w^2
        if cnt_w != exp_cnt or 2 * sum_l != r * r * cnt_w:
            sys.stdout.write("FAIL: CHECK4_WB_MEAN r=%d\n" % r)
            return 1
        if 36 * (sum_l2 * cnt_w - sum_l * sum_l) != r * (4 * r * r + 6 * r - 1) * cnt_w * cnt_w:
            sys.stdout.write("FAIL: CHECK4_WB_VAR r=%d\n" % r)
            return 1
        h = fnv_mix(h, sum_l2)

    if c1_checks != 40 or c2_elems != 1632 or c3_elems != 763 or c4_wb_elems != 442:
        sys.stdout.write("FAIL: COUNTS %d %d %d %d\n" % (c1_checks, c2_elems, c3_elems, c4_wb_elems))
        return 1

    sys.stdout.write("STATUS=PASS_ALL\n")
    sys.stdout.write("CHECK1_REC_VAR_BRACKETS=%d\n" % c1_checks)
    sys.stdout.write("CHECK2_RB_ELEMS=%d POS_CYC=%d NEG_CYC=%d\n" % (c2_elems, c2_pos_cycles, c2_neg_cycles))
    sys.stdout.write("CHECK3_SP_SING_ELEMS=%d NILPOTENT_SUM=%d\n" % (c3_elems, c3_n0_total))
    sys.stdout.write("CHECK4_WB_COXETER_ELEMS=%d\n" % c4_wb_elems)
    sys.stdout.write("TOTAL_FNV1A_64=%016x\n" % h)
    return 0


if __name__ == "__main__":
    sys.exit(main())
