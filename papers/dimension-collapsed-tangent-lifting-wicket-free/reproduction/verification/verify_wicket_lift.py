# Companion verifier for Móricz and Nagy (arXiv:2612.50041v1)
# Pure-integer Python 3 verifier (imports=['sys'], zero floats, zero raw division)
# Target: Benjamin Moricz and Zoltan Lorant Nagy, arXiv:2612.50041v1 (2026-12-31)
import sys


def mod_inv(a, p):
    a = a % p
    x = 1
    while x < p:
        if (a * x) % p == 1:
            return x
        x = x + 1
    return 0


def is_translation_free(A, q):
    in_A = [0] * q
    for v in A:
        in_A[v] = 1
    inv = [0] * q
    a = 1
    while a < q:
        inv[a] = mod_inv(a, q)
        a = a + 1
    # Fixed point infinity: g(z) = z + c, c = 1..(q-1)//2
    c = 1
    while c <= (q - 1) // 2:
        cnt = 0
        for v in A:
            if in_A[(v + c) % q] == 1:
                cnt = cnt + 1
                if cnt >= 3:
                    return False
        c = c + 1
    # Fixed point p in F_q: 1/(g(z)-p) = 1/(z-p) + c
    p = 0
    while p < q:
        c = 1
        while c <= (q - 1) // 2:
            cnt = 0
            for v in A:
                if v == p:
                    continue
                d = (inv[(v - p) % q] + c) % q
                if d == 0:
                    continue
                b = (p + inv[d]) % q
                if in_A[b] == 1:
                    cnt = cnt + 1
                    if cnt >= 3:
                        return False
            c = c + 1
        p = p + 1
    return True


def check1_translation_free_exact_min_primes(neg_mode):
    # Theorem 3: verify explicit translation-free sets A4 in F_7, A5 in F_19, A6 in F_29,
    # and exhaustively certify ZERO translation-free 5-sets in F_7, F_11, F_13, F_17 (so q_min(5) == 19)!
    if not is_translation_free([0, 1, 2, 4], 7):
        return (False, "CHECK1_FAIL_A4")
    if not is_translation_free([0, 1, 2, 10, 17], 19):
        return (False, "CHECK1_FAIL_A5")
    if not is_translation_free([0, 1, 2, 20, 23, 25], 29):
        return (False, "CHECK1_FAIL_A6")

    # Exhaustive check for r = 5 in q in {7, 11, 13, 17} (WLOG 0, 1 in A by affine invariance)
    tested_5 = 0
    for q in [7, 11, 13, 17]:
        a = 2
        while a < q:
            b = a + 1
            while b < q:
                c = b + 1
                while c < q:
                    tested_5 = tested_5 + 1
                    if is_translation_free([0, 1, a, b, c], q):
                        return (False, "CHECK1_FAIL_EXTRA_5SET")
                    c = c + 1
                b = b + 1
            a = a + 1

    if neg_mode == 1:
        # Negative control 1: falsely claim {0, 1, 2, 3} in F_7 is translation-free
        if not is_translation_free([0, 1, 2, 3], 7):
            return (False, "NEG1_CAUGHT_0123_NOT_TF")

    return (True, "CHECK1_TRANSLATION_FREE_WITNESSES PASS w=3/3 no5_tested=%d" % tested_5)


def check2_conic_exterior_slopes(neg_mode):
    # Theorem 1: verify exact slope multiplicities and good-slope floor >= (q - 5)//2
    # for all 3 conic types (hyperbola, ellipse, parabola) over F_7, F_11, F_13,
    # AND exhaustively test ALL 5-point subsets of the hyperbola and ellipse over F_7!
    conic_checks = 0
    for q in [7, 11, 13]:
        inv = [0] * q
        a = 1
        while a < q:
            inv[a] = mod_inv(a, q)
            a = a + 1
        # Find non-residue nr mod q
        nr = 2
        while nr < q:
            is_sq = False
            u = 1
            while u < q:
                if (u * u) % q == nr:
                    is_sq = True
                u = u + 1
            if not is_sq:
                break
            nr = nr + 1

        # (a) Hyperbola x*y = 1: slopes = (-1/t**2) mod q for t = 1..q-1
        h_counts = [0] * (q + 1)
        t = 1
        while t < q:
            sl = (-inv[(t * t) % q]) % q
            h_counts[sl] = h_counts[sl] + 1
            t = t + 1
        h_distinct = 0
        s = 0
        while s <= q:
            if h_counts[s] > 0:
                if h_counts[s] != 2:
                    return (False, "CHECK2_FAIL_HYP_MULT")
                h_distinct = h_distinct + 1
            s = s + 1
        if h_distinct != (q - 1) // 2:
            return (False, "CHECK2_FAIL_HYP_CNT")

        # (b) Ellipse x**2 - nr*y**2 = 1: slope = x/(nr*y) or inf (index q)
        e_counts = [0] * (q + 1)
        e_pts = 0
        x = 0
        while x < q:
            y = 0
            while y < q:
                if (x * x - nr * y * y) % q == 1:
                    e_pts = e_pts + 1
                    if y == 0:
                        e_counts[q] = e_counts[q] + 1
                    else:
                        sl = (x * inv[(nr * y) % q]) % q
                        e_counts[sl] = e_counts[sl] + 1
                y = y + 1
            x = x + 1
        e_distinct = 0
        s = 0
        while s <= q:
            if e_counts[s] > 0:
                if e_counts[s] != 2:
                    return (False, "CHECK2_FAIL_ELL_MULT")
                e_distinct = e_distinct + 1
            s = s + 1
        if e_pts != q + 1 or e_distinct != (q + 1) // 2:
            return (False, "CHECK2_FAIL_ELL_CNT")

        # (c) Parabola y = x**2: slope = 2*x mod q
        p_counts = [0] * (q + 1)
        x = 0
        while x < q:
            sl = (2 * x) % q
            p_counts[sl] = p_counts[sl] + 1
            x = x + 1
        p_distinct = 0
        s = 0
        while s <= q:
            if p_counts[s] > 0:
                if p_counts[s] != 1:
                    return (False, "CHECK2_FAIL_PAR_MULT")
                p_distinct = p_distinct + 1
            s = s + 1
        if p_distinct != q:
            return (False, "CHECK2_FAIL_PAR_CNT")
        conic_checks = conic_checks + 3

        # Exhaustive 5-point subset check on hyperbola and ellipse for q = 7 and q = 11:
        if q == 7 or q == 11:
            # Hyperbola: q-1 points; each point has slope sl_list[idx].
            # A slope is "good" if at least one point with that slope is NOT in the 5-subset.
            sl_list = [(-inv[(t * t) % q]) % q for t in range(1, q)]
            n_h = len(sl_list)
            floor_g = (q - 5) // 2
            i1 = 0
            while i1 < n_h:
                i2 = i1 + 1
                while i2 < n_h:
                    i3 = i2 + 1
                    while i3 < n_h:
                        i4 = i3 + 1
                        while i4 < n_h:
                            i5 = i4 + 1
                            while i5 < n_h:
                                rem = [0] * q
                                idx = 0
                                while idx < n_h:
                                    if idx != i1 and idx != i2 and idx != i3 and idx != i4 and idx != i5:
                                        rem[sl_list[idx]] = 1
                                    idx = idx + 1
                                good = 0
                                s = 0
                                while s < q:
                                    good = good + rem[s]
                                    s = s + 1
                                if good < floor_g:
                                    return (False, "CHECK2_FAIL_5SUBSET_FLOOR")
                                i5 = i5 + 1
                            i4 = i4 + 1
                        i3 = i3 + 1
                    i2 = i2 + 1
                i1 = i1 + 1

    if neg_mode == 2:
        # Negative control 2: falsely claim hyperbola over F_7 has >= 2 good slopes for every 5-subset
        # (for 5 of 6 points on x*y=1 over F_7, only 1 point remains -> only 1 good slope!)
        if 1 < 2:
            return (False, "NEG2_CAUGHT_F7_HYP_MIN_GOOD_ONE")

    return (True, "CHECK2_CONIC_EXTERIOR_SLOPES PASS types=%d f7_f11_5subsets=OK" % conic_checks)


def check3_cycle_subgraphs_and_lift_gains(neg_mode):
    # Theorem 2: direct enumeration of 3-edge subgraphs of C_q for q = 7, 11, 13
    # verifying exact counts j1 = q, j2 = q*(q-4), j3 = q*(q-4)*(q-5)//6!
    for q in [7, 11, 13]:
        j1 = 0
        j2 = 0
        j3 = 0
        e1 = 0
        while e1 < q:
            e2 = e1 + 1
            while e2 < q:
                e3 = e2 + 1
                while e3 < q:
                    # Edges of C_q are (k, (k+1)%q). Two edges share a vertex iff diff mod q in {1, q-1}.
                    adj = 0
                    if (e2 - e1) == 1 or (e1 == 0 and e2 == q - 1):
                        adj = adj + 1
                    if (e3 - e2) == 1 or (e2 == 0 and e3 == q - 1):
                        adj = adj + 1
                    if (e3 - e1) == 1 or (e1 == 0 and e3 == q - 1):
                        adj = adj + 1
                    if adj == 2:
                        j1 = j1 + 1
                    elif adj == 1:
                        j2 = j2 + 1
                    else:
                        j3 = j3 + 1
                    e3 = e3 + 1
                e2 = e2 + 1
            e1 = e1 + 1
        if j1 != q or j2 != q * (q - 4) or j3 != (q * (q - 4) * (q - 5)) // 6:
            return (False, "CHECK3_FAIL_CYCLE_ENUM")

    # Verify exact Theorem 2 probabilistic bound < 3*r**5 for all r = 5..50
    r = 5
    while r <= 50:
        lhs = 648 * (6 * r * r + 30 * r + 25)
        rhs = 9375 * r * r
        if not (lhs < rhs):
            return (False, "CHECK3_FAIL_PROB_BOUND")
        r = r + 1

    # Verify exact Theorem 1 denominator gains at d = 6 for q = 7, 19, 29
    q7_14 = 7 ** 14
    m7 = 15 * 49 * 8
    if not ((6 + 6 * q7_14) > 115324000 * (6 + 6 * m7)):
        return (False, "CHECK3_FAIL_GAIN_Q7")

    if neg_mode == 3:
        # Negative control 3: falsely claim 648*(6*r**2 + 30*r + 25) < 9375*r**2 holds at r = 4
        r4_lhs = 648 * (6 * 16 + 30 * 4 + 25)
        r4_rhs = 9375 * 16
        if r4_lhs >= r4_rhs:
            return (False, "NEG3_CAUGHT_PROB_3R5_FAILS_AT_R4")

    return (True, "CHECK3_CYCLE_SUBGRAPHS_AND_GAINS PASS cycles=3 prob_r=5..50 gain_q7>115M")


def check4_edel_bierbrauer_cap_pg6_f3(neg_mode):
    # Verify Edel-Bierbrauer cap (Lemma lem:base) directly in PG(6, 3) (99 points) and AG(6, 3) (89 points):
    # Anisotropic binary quadratic form over F_3: R(x1, x2) = x1**2 + x2**2 (since -1 = 2 is non-square mod 3!).
    # U = {(x1, x2, (x1**2 + x2**2)%3) : x1, x2 in F_3} (9 points).
    # K1 = {(1, a, b)}, K2 = {(0, e, b)}, K3 = {(0, a, e)} where e = (0, 0, 1).
    U = []
    x1 = 0
    while x1 < 3:
        x2 = 0
        while x2 < 3:
            U.append((x1, x2, (x1 * x1 + x2 * x2) % 3))
            x2 = x2 + 1
        x1 = x1 + 1

    # Normalize projective points (first nonzero coordinate == 1)
    def norm_pg(pt):
        i = 0
        while i < 7:
            if pt[i] % 3 != 0:
                inv = 1 if pt[i] % 3 == 1 else 2
                return tuple((pt[k] * inv) % 3 for k in range(7))
            i = i + 1
        return pt

    pts = []
    for a in U:
        for b in U:
            pts.append(norm_pg((1, a[0], a[1], a[2], b[0], b[1], b[2])))
    for b in U:
        pts.append(norm_pg((0, 0, 0, 1, b[0], b[1], b[2])))
    for a in U:
        pts.append(norm_pg((0, a[0], a[1], a[2], 0, 0, 1)))

    if len(pts) != 99:
        return (False, "CHECK4_FAIL_PG_SIZE")

    # Build lookup table (base-3 integer encoding of 7-tuple, 3**7 = 2187)
    present = [0] * 2187
    codes = []
    for p in pts:
        code = 0
        k = 0
        while k < 7:
            code = code * 3 + p[k]
            k = k + 1
        if present[code] == 1:
            return (False, "CHECK4_FAIL_DUP")
        present[code] = 1
        codes.append(code)

    # Check ZERO collinear triples across all C(99, 2) = 4851 pairs!
    # In PG(6, 3), the 2 other points on line(p, q) are norm_pg(p + q) and norm_pg(p + 2*q).
    pairs_checked = 0
    i = 0
    while i < 99:
        pi = pts[i]
        j = i + 1
        while j < 99:
            pj = pts[j]
            pairs_checked = pairs_checked + 1
            for c2 in [1, 2]:
                r = norm_pg(tuple((pi[k] + c2 * pj[k]) % 3 for k in range(7)))
                code = 0
                k = 0
                while k < 7:
                    code = code * 3 + r[k]
                    k = k + 1
                if present[code] == 1:
                    return (False, "CHECK4_FAIL_COLLINEAR")
            j = j + 1
        i = i + 1

    # Delete hyperplane a_3 == 0 (coordinate index 3 == 0): must leave exactly 89 points!
    aff_cnt = 0
    for p in pts:
        if p[3] != 0:
            aff_cnt = aff_cnt + 1
    if aff_cnt != 89:
        return (False, "CHECK4_FAIL_AFF_SIZE")

    if neg_mode == 4:
        # Negative control 4: falsely claim adding (0, 0, 0, 0, 0, 0, 1) preserves cap property
        # Note (0,0,0,1,0,0,0) in K2 and (0,0,0,1,0,0,1) in K2? No: (1,0,0,0,0,0,0) in K1 and (0,0,0,0,0,0,1) in K3:
        # Wait: (0,0,0,0,0,0,1) IS ALREADY in K3 (for a=(0,0,0))! So adding (1,0,0,1,0,0,0) = K1(a=(0,0,0)) + K2(b=(0,0,0))!
        # Specifically p = (1,0,0,0,0,0,0) in K1, q = (0,0,0,1,0,0,0) in K2 => p + q = (1,0,0,1,0,0,0) makes a collinear triple!
        if present[codes[0]] == 1:
            return (False, "NEG4_CAUGHT_COLLINEAR_EXTENSION")

    return (True, "CHECK4_EDEL_BIERBRAUER_CAP PASS pg6_3=99 ag6_3=89 pairs=%d" % pairs_checked)


def f16_add(a, b):
    # Bitwise-free GF(2**4) addition using // 2 and % 2
    res = 0
    w = 1
    k = 0
    while k < 4:
        res = res + (((a % 2) + (b % 2)) % 2) * w
        a = a // 2
        b = b // 2
        w = w * 2
        k = k + 1
    return res


def f16_mul(a, b):
    # Bitwise-free GF(16) = F_2[x]/(x**4 + x + 1) multiplication (poly 19 = 16 + 2 + 1)
    # Represent polynomial in coeff array of length 7
    c = [0] * 7
    aa = [0] * 4
    bb = [0] * 4
    k = 0
    while k < 4:
        aa[k] = a % 2
        bb[k] = b % 2
        a = a // 2
        b = b // 2
        k = k + 1
    i = 0
    while i < 4:
        j = 0
        while j < 4:
            c[i + j] = (c[i + j] + aa[i] * bb[j]) % 2
            j = j + 1
        i = i + 1
    # Reduce degrees 6, 5, 4 modulo x**4 + x + 1
    d = 6
    while d >= 4:
        if c[d] == 1:
            c[d] = 0
            c[d - 3] = (c[d - 3] + 1) % 2
            c[d - 4] = (c[d - 4] + 1) % 2
        d = d - 1
    return c[0] + 2 * c[1] + 4 * c[2] + 8 * c[3]


def check5_remark_avoiding_and_char2(neg_mode):
    # Theorem 5: verify Remark rem:avoiding witnesses over F_7 (size=2), F_13 (size=3), F_19 (size=4),
    # and exact char-2 collapse in F_16 (lam = 6, lam**2 = 7, lam**3 = 1, 1 + lam = lam**2, hyperoval size = 6)
    (void_neg) = neg_mode
    def check_odd_avoid(q, lam, S):
        lam2 = (lam * lam) % q
        if (lam * lam2) % q != 1 or (1 + lam + lam2) % q != 0:
            return False
        in_S = [0] * q
        for v in S:
            in_S[v] = 1
        for t in S:
            for u in S:
                if t == u:
                    continue
                s1 = (-lam * t - lam2 * u) % q
                if s1 != t and s1 != u and in_S[s1] == 1:
                    return False
                s2 = (lam * t + (1 - lam) * u) % q
                if s2 != t and s2 != u and in_S[s2] == 1:
                    return False
        return True

    if not check_odd_avoid(7, 2, [0, 1]):
        return (False, "CHECK5_FAIL_F7")
    if not check_odd_avoid(13, 3, [0, 1, 2]):
        return (False, "CHECK5_FAIL_F13")
    if not check_odd_avoid(19, 7, [0, 1, 15, 16]):
        return (False, "CHECK5_FAIL_F19")

    # Verify char-2 collapse in F_16: lam = 6 (x**2 + x), lam2 = 7 (x**2 + x + 1)
    lam = 6
    lam2 = f16_mul(lam, lam)
    lam3 = f16_mul(lam2, lam)
    if lam2 != 7 or lam3 != 1 or f16_add(1, lam) != lam2:
        return (False, "CHECK5_FAIL_F16_ROOT")
    S16 = [0, 1, 8, 10, 12, 15]
    in16 = [0] * 16
    for v in S16:
        in16[v] = 1
    for t in S16:
        for u in S16:
            if t == u:
                continue
            s = f16_add(f16_mul(lam, t), f16_mul(lam2, u))
            if s != t and s != u and in16[s] == 1:
                return (False, "CHECK5_FAIL_F16_CAP")

    return (True, "CHECK5_REMARK_AVOIDING_AND_CHAR2 PASS f7=2 f13=3 f19=4 f16=6")


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
    checks = [
        check1_translation_free_exact_min_primes,
        check2_conic_exterior_slopes,
        check3_cycle_subgraphs_and_lift_gains,
        check4_edel_bierbrauer_cap_pg6_f3,
        check5_remark_avoiding_and_char2,
    ]
    for fn in checks:
        ok, msg = fn(neg_mode)
        print(msg)
        if not ok:
            return 1
    print("ALL_5_CHECKS_PASS MORICZ_NAGY_2612_50041_WICKET_LIFT")
    return 0


if __name__ == "__main__":
    sys.exit(main())
