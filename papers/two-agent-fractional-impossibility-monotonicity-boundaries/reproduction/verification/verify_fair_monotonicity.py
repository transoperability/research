# Pure-integer Python 3.9+ verifier for fair-allocation monotonicity boundaries v1.0.0
# Target: Yasushi Kawase, Ryoga Mahara, Warut Suksompong, Hanna Sumita
#         arXiv:2612.50046v1 (econ.TH, cs.GT, 2026-12-31)
#         "Monotonicity in the Fair Allocation of Indivisible Goods"
# Zero floats, zero true-div, zero bit ops, IMPORTS=['sys'] only.

import sys


def ipow(base, n):
    res = 1
    i = 0
    while i < n:
        res = res * base
        i += 1
    return res


def is_fpo_2(u1, u2, assign):
    # Exact 2-agent fPO check using pure integer cross-multiplication:
    # An integral allocation is fPO iff max_{g in A2} u1[g]/u2[g] <= min_{g in A1} u1[g]/u2[g]
    # (for positive utilities, and no wasted zero-valued goods).
    m = len(u1)
    i = 0
    while i < m:
        j = 0
        while j < m:
            if assign[i] == 0 and assign[j] == 1:
                # i in A1, j in A2: require u1[j]/u2[j] <= u1[i]/u2[i] <=> u1[j]*u2[i] <= u1[i]*u2[j]
                if u1[j] * u2[i] > u1[i] * u2[j]:
                    return False
            j += 1
        i += 1
    return True


def is_efk_2(u1, u2, assign, k):
    m = len(u1)
    v1 = 0
    v2 = 0
    b2_for_1 = []
    b1_for_2 = []
    i = 0
    while i < m:
        if assign[i] == 0:
            v1 += u1[i]
            b1_for_2.append(u2[i])
        else:
            v2 += u2[i]
            b2_for_1.append(u1[i])
        i += 1
    b2_for_1.sort(reverse=True)
    b1_for_2.sort(reverse=True)
    rem1 = 0
    idx = k
    while idx < len(b2_for_1):
        rem1 += b2_for_1[idx]
        idx += 1
    rem2 = 0
    idx = k
    while idx < len(b1_for_2):
        rem2 += b1_for_2[idx]
        idx += 1
    return (v1 >= rem1) and (v2 >= rem2)


def decode_digits(code, base, length):
    out = [0] * length
    tmp = code
    i = 0
    while i < length:
        out[i] = tmp % base
        tmp = tmp // base
        i += 1
    return out


def check1_n2_fpo_impossibility(neg_mode):
    # Verify Theorem 1 exhaustively for k = 1, 2, 3, 4 on g_0=(4,4), e_1..e_k=(2,3):
    # 1) Starting from t=0 ({g_0}, alloc (0, 4)), at every step t = 1..k the unique fPO
    #    allocations dominating the previous utility vector keep Agent 2 holding {g_0, e_1..e_t}.
    # 2) At t = k, ZERO allocations are simultaneously fPO, EFk, and dominating step k-1!
    # 3) Contrast: under integral PO at k = 1 (m = 1 -> 2), ({e_1}, {g_0}) = (2, 4) IS integral PO,
    #    EF1, and dominates (0, 4)!
    k_verified = 0
    k = 1
    while k <= 4:
        prev_v1 = 0
        prev_v2 = 4
        t = 1
        while t <= k:
            u1 = [4] + [2] * t
            u2 = [4] + [3] * t
            m = t + 1
            total = ipow(2, m)
            fpo_dom = []
            fpo_dom_efk = []
            code = 0
            while code < total:
                assign = decode_digits(code, 2, m)
                v1 = 0
                v2 = 0
                i = 0
                while i < m:
                    if assign[i] == 0:
                        v1 += u1[i]
                    else:
                        v2 += u2[i]
                    i += 1
                if v1 >= prev_v1 and v2 >= prev_v2 and is_fpo_2(u1, u2, assign):
                    fpo_dom.append((v1, v2))
                    if is_efk_2(u1, u2, assign, k):
                        fpo_dom_efk.append((v1, v2))
                code += 1
            if len(fpo_dom) != 1 or fpo_dom[0] != (0, 4 + 3 * t):
                return (1, "CHECK1_FAIL BAD_FPO_DOM")
            if t == k:
                if len(fpo_dom_efk) != 0:
                    return (1, "CHECK1_FAIL EFk_SURVIVED")
            else:
                if len(fpo_dom_efk) != 1:
                    return (1, "CHECK1_FAIL INTERMEDIATE_STEP")
            prev_v1 = fpo_dom[0][0]
            prev_v2 = fpo_dom[0][1]
            t += 1
        k_verified += 1
        k += 1

    # Negative mutant 1: falsely claim ({e_1}, {g_0}) = (2, 4) is fPO on {(4,4), (2,3)}
    if neg_mode == 1:
        if is_fpo_2([4, 2], [4, 3], [1, 0]):
            pass
        else:
            return (1, "NEG1_CAUGHT_E1_TO_A1_G0_TO_A2_NOT_FPO")

    # Verify integral PO contrast at m = 2: ({e_1}, {g_0}) = (2, 4) is NOT dominated by any integral allocation
    u1_2 = [4, 2]
    u2_2 = [4, 3]
    int_po_ok = True
    code = 0
    while code < 4:
        a = decode_digits(code, 2, 2)
        w1 = (4 if a[0] == 0 else 0) + (2 if a[1] == 0 else 0)
        w2 = (4 if a[0] == 1 else 0) + (3 if a[1] == 1 else 0)
        if w1 >= 2 and w2 >= 4 and (w1 > 2 or w2 > 4):
            int_po_ok = False
        code += 1
    if (not int_po_ok) or (not is_efk_2(u1_2, u2_2, [1, 0], 1)):
        return (1, "CHECK1_FAIL INTEGRAL_PO_CONTRAST")

    return (0, "CHECK1_PASS n2_fpo_imposs_k=1.." + str(k_verified) + " int_po_contrast=1")


def mnw_bival_n2(p, q, r, s, a, b):
    best_prod = -1
    best_v1 = -1
    best_v2 = -1
    # Regime 1
    x = 0
    while x <= r:
        y = 0
        while y <= s:
            v1 = (p + x) * b + y * a
            v2 = (q + r - x) * b + (s - y) * a
            pr = v1 * v2
            if pr > best_prod or (pr == best_prod and v1 > best_v1):
                best_prod = pr
                best_v1 = v1
                best_v2 = v2
            y += 1
        x += 1
    # Regime 2
    t = 1
    while t <= p:
        v1 = (p - t) * b
        v2 = (q + r) * b + (s + t) * a
        pr = v1 * v2
        if pr > best_prod or (pr == best_prod and v1 > best_v1):
            best_prod = pr
            best_v1 = v1
            best_v2 = v2
        t += 1
    # Regime 3
    t = 1
    while t <= q:
        v1 = (p + r) * b + (s + t) * a
        v2 = (q - t) * b
        pr = v1 * v2
        if pr > best_prod or (pr == best_prod and v1 > best_v1):
            best_prod = pr
            best_v1 = v1
            best_v2 = v2
        t += 1
    return best_v1, best_v2


def all_mnw_3(mat):
    mm = len(mat[0])
    total = ipow(3, mm)
    best_p = -1
    vecs = []
    code = 0
    while code < total:
        a = decode_digits(code, 3, mm)
        v0 = 0
        v1 = 0
        v2 = 0
        j = 0
        while j < mm:
            if a[j] == 0:
                v0 += mat[0][j]
            elif a[j] == 1:
                v1 += mat[1][j]
            else:
                v2 += mat[2][j]
            j += 1
        pr = v0 * v1 * v2
        if pr > best_p:
            best_p = pr
            vecs = [(v0, v1, v2)]
        elif pr == best_p:
            tup = (v0, v1, v2)
            if tup not in vecs:
                vecs.append(tup)
        code += 1
    vecs.sort()
    return best_p, vecs


def check2_bivalued_dichotomy(neg_mode):
    # Verify Theorem 2:
    # Part A: Exhaustive verification of MNW (max-v1 tie-break) Resource-Monotonicity on n = 2
    #         bi-valued {a, b} across 8 diverse ratios x all 0 <= p, q, r, s <= 4 (2496 moves/ratio = 19968 moves)!
    ratios = [(1, 2), (2, 3), (3, 5), (2, 5), (3, 7), (4, 7), (5, 8), (10, 11)]
    moves = 0
    for a, b in ratios:
        p = 0
        while p <= 4:
            q = 0
            while q <= 4:
                r = 0
                while r <= 4:
                    s = 0
                    while s <= 4:
                        if p + q + r + s > 0:
                            v1, v2 = mnw_bival_n2(p, q, r, s, a, b)
                            deltas = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
                            for dp, dq, dr, ds in deltas:
                                w1, w2 = mnw_bival_n2(p + dp, q + dq, r + dr, s + ds, a, b)
                                if w1 < v1 or w2 < v2:
                                    return (1, "CHECK2_FAIL N2_BIVAL_RESMON")
                                moves += 1
                        s += 1
                    r += 1
                q += 1
            p += 1

    # Part B: Exhaustive verification of ALL-TIEBREAK MNW breakdown at n = 3 for bi-valued {a, b} (a < b < 2a)
    # on {(a,a,a)**4} -> +{(b,a,a), (a,b,a), (a,a,b)} across 5 pairs!
    n3_pairs = [(2, 3), (3, 4), (3, 5), (4, 7), (10, 11)]
    n3_ok = 0
    for a, b in n3_pairs:
        U4 = [[a, a, a, a], [a, a, a, a], [a, a, a, a]]
        bp4, vs4 = all_mnw_3(U4)
        if bp4 != 2 * a * a * a or len(vs4) != 3:
            return (1, "CHECK2_FAIL N3_BASE4")
        # Each of the 3 tied MNW vectors is killed by its corresponding 5th good!
        killers = [(b, a, a), (a, b, a), (a, a, b)]
        alive = list(vs4)
        for g in killers:
            U5 = [U4[0] + [g[0]], U4[1] + [g[1]], U4[2] + [g[2]]]
            bp5, vs5 = all_mnw_3(U5)
            if bp5 != 4 * a * a * b or len(vs5) != 1:
                return (1, "CHECK2_FAIL N3_STEP5_UNIQ")
            q5 = vs5[0]
            new_alive = []
            for p4 in alive:
                if q5[0] >= p4[0] and q5[1] >= p4[1] and q5[2] >= p4[2]:
                    new_alive.append(p4)
            alive = new_alive
        if len(alive) != 0:
            return (1, "CHECK2_FAIL N3_SURVIVOR_EXISTS")
        n3_ok += 1

    # Negative mutant 2: falsely claim n = 3 bi-valued {2, 3} MNW is resource-monotone on {(2,2,2)**4} + {(3,2,2)}
    if neg_mode == 2:
        U5 = [[2, 2, 2, 2, 3], [2, 2, 2, 2, 2], [2, 2, 2, 2, 2]]
        _, vs5 = all_mnw_3(U5)
        if vs5[0][0] >= 4:
            pass
        else:
            return (1, "NEG2_CAUGHT_N3_BIVAL_23_MNW_DROPS_AGENT1_4_TO_3")

    return (0, "CHECK2_PASS n2_bival_moves=" + str(moves) + " n3_all_tiebreak_breaks=" + str(n3_ok))


def check3_strictly_positive_resmon(neg_mode):
    # Verify Theorem 3 exact inequalities across all (n, k) in [3..12] x [1..10]
    # AND verify tight n = 3 bound (8k goods) for k = 1..20!
    checked = 0
    n = 3
    while n <= 12:
        k = 1
        while k <= 10:
            A = n * (n - 2) * k + 1
            M_ext = (2 * n - 1) * k + n
            a1_max = (n - 2) * k
            # Pigeonhole check: a1 <= A // n == a1_max
            if A // n != a1_max:
                return (1, "CHECK3_FAIL PIGEONHOLE")
            # Worst-case sum of original goods outside Agent 3: a1_max + (n - 2)*(a1_max + k) < A
            if not (a1_max + (n - 2) * (a1_max + k) < A):
                return (1, "CHECK3_FAIL A3_ZERO")
            # Worst-case EFk violation for Agent 2: 2*(a1_max + k) + 1 < (M_ext - (n - 1)) - (k - 1)
            u2_max = 2 * (a1_max + k) + 1
            env_min = (M_ext - (n - 1)) - (k - 1)
            if not (u2_max < env_min):
                return (1, "CHECK3_FAIL EFk_SLACK")
            checked += 1
            k += 1
        n += 1

    # Negative mutant 3: falsely claim A = n*(n - 2)*k (one fewer original good) still forces a3 >= 1 at n=4, k=1
    if neg_mode == 3:
        n_b = 4
        k_b = 1
        A_bad = n_b * (n_b - 2) * k_b
        a1_b = A_bad // n_b
        if a1_b + (n_b - 2) * (a1_b + k_b) < A_bad:
            pass
        else:
            return (1, "NEG3_CAUGHT_STRICT_POS_A_THRESHOLD_IS_SHARP")

    # Also verify tight n = 3 (8k goods) for k = 1..20
    n3_tight = 0
    k = 1
    while k <= 20:
        A3 = 3 * k - 1
        M3 = 5 * k + 1
        a1 = k - 1
        if not (a1 + (a1 + k) < A3 and 2 * (a1 + k) + 1 < (M3 - 2) - (k - 1)):
            return (1, "CHECK3_FAIL N3_TIGHT")
        n3_tight += 1
        k += 1

    return (0, "CHECK3_PASS strict_pos_grid=" + str(checked) + " n3_tight_8k=" + str(n3_tight))


def check4_fpo_popmon_and_weak_po(neg_mode):
    # Verify Theorem 4 Part A (fPO PopMon n = 9k, m = 90k**2 - 49k + 5) for k = 1..30
    pop_checked = 0
    k = 1
    while k <= 30:
        E = 9 * k - 3
        n_tot = E + 3
        r = 10 * k - 3
        s = r - 1
        A = 17 * k - 7
        B = E * s
        a1_min = 8 * k - 3
        # Check C2: a1 = a1_min - 1 => a2 <= a1 + k => a3 >= 1
        a1_bad = a1_min - 1
        a2_bad = a1_bad + k
        a3_bad = A - a1_bad - a2_bad
        if a3_bad != 1:
            return (1, "CHECK4_FAIL A3_BAD")
        u2_bad = a2_bad * r
        env_bad = B - (k - 1)
        if env_bad != u2_bad + 1:
            return (1, "CHECK4_FAIL C2_MARGIN")
        # Check C4: b3_final <= E * ((s + k) // 2) < (5*k - 2) * r
        b3_f = E * ((s + k) // 2)
        if not (b3_f < (5 * k - 2) * r):
            return (1, "CHECK4_FAIL C4_B3")
        # a3_f >= 2*k, a2_f >= 7*k - 3, a1 >= 8*k - 3 => sum = 17*k - 6 = A + 1 > A
        if (a1_min + (7 * k - 3) + (2 * k)) != A + 1:
            return (1, "CHECK4_FAIL C4_SUM")
        # Strict dominance over Kawase Thm 2: n_tot = 9k < 11k + 3 and A + B < 121k**2 + 11k
        if not (n_tot == 9 * k and n_tot < 11 * k + 3 and (A + B) < 121 * k * k + 11 * k):
            return (1, "CHECK4_FAIL KAWASE_DOM")
        pop_checked += 1
        k += 1

    # Verify Theorem 4 Part B: Lexicographic Round-Robin on u1=(10,7,6,5), u2=(10,3,2,1)
    # Enumerate all 24 permutations of 4 goods to verify unique Lex-RR outcome is (16, 4)
    u1 = [10, 7, 6, 5]
    u2 = [10, 3, 2, 1]
    best_lex = (-1, -1, -1, -1)
    lex_utils = []
    i0 = 0
    while i0 < 4:
        i1 = 0
        while i1 < 4:
            if i1 != i0:
                i2 = 0
                while i2 < 4:
                    if i2 != i0 and i2 != i1:
                        i3 = 6 - i0 - i1 - i2
                        tup = (u1[i0], u2[i1], u1[i2], u2[i3])
                        val = (u1[i0] + u1[i2], u2[i1] + u2[i3])
                        if tup > best_lex:
                            best_lex = tup
                            lex_utils = [val]
                        elif tup == best_lex:
                            lex_utils.append(val)
                    i2 += 1
            i1 += 1
        i0 += 1
    if len(lex_utils) != 1 or lex_utils[0] != (16, 4):
        return (1, "CHECK4_FAIL LEX_RR_RESULT")
    # Strict Weak-PO domination by ({g2, g3, g4}, {g1}) = (18, 10)
    dom_v1 = u1[1] + u1[2] + u1[3]
    dom_v2 = u2[0]
    if not (dom_v1 > lex_utils[0][0] and dom_v2 > lex_utils[0][1]):
        return (1, "CHECK4_FAIL WEAK_PO_DOM")

    # Negative mutant 4: falsely claim Lex-RR output (16, 4) is Weak PO on u1=(10,7,6,5), u2=(10,3,2,1)
    if neg_mode == 4:
        if not (dom_v1 > lex_utils[0][0] and dom_v2 > lex_utils[0][1]):
            pass
        else:
            return (1, "NEG4_CAUGHT_LEX_RR_STRICTLY_DOMINATED_16_4_BY_18_10")

    return (0, "CHECK4_PASS fpo_popmon_k=1.." + str(pop_checked) + " k1_rec=(9,46) lex_rr_weak_po_fail=(16,4)<(18,10)")


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
        if neg_mode < 1 or neg_mode > 4:
            sys.stdout.write("INVALID_NEG_MODE\n")
            sys.exit(2)
    elif len(sys.argv) != 1:
        sys.stdout.write("USAGE_ERROR\n")
        sys.exit(2)

    checks = [
        check1_n2_fpo_impossibility,
        check2_bivalued_dichotomy,
        check3_strictly_positive_resmon,
        check4_fpo_popmon_and_weak_po,
    ]
    for fn in checks:
        rc, msg = fn(neg_mode)
        sys.stdout.write(msg + "\n")
        if rc != 0:
            sys.exit(rc)

    sys.stdout.write("ALL_CHECKS_PASSED FAIR_MONOTONICITY_2612_50046\n")
    sys.exit(0)


if __name__ == "__main__":
    main()
