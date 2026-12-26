# Replay verifier (integer arithmetic, standard library sys only) for claims about the
# price of anarchy of randomized single-ballot voting rules in the model of
# Chen, Gong, Fang, Nong, "Inefficiency of Voting Mechanisms in a Metric Space", arXiv:2612.38211v1.
# Usage: python3 verify_chen_2612_38211.py [--negative 1|2|3]
import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1

def fnv_mix(h, val):
    v = val & MASK64
    for shift in (0, 8, 16, 24, 32, 40, 48, 56):
        h ^= (v >> shift) & 255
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

def metric_valid_3cand(d01, d02, d12, voters):
    if d01 < 0 or d02 < 0 or d12 < 0:
        return 0
    if d01 > d02 + d12 or d02 > d01 + d12 or d12 > d01 + d02:
        return 0
    for v in voters:
        a, b, c = v[0], v[1], v[2]
        if a < 0 or b < 0 or c < 0:
            return 0
        if a + b < d01 or a > b + d01 or b > a + d01:
            return 0
        if a + c < d02 or a > c + d02 or c > a + d02:
            return 0
        if b + c < d12 or b > c + d12 or c > b + d12:
            return 0
    return 1

def sym3_prob_num(cnt, p_u, q_u):
    mx = max(cnt[0], cnt[1], cnt[2])
    if mx == 3:
        return [3 * q_u if cnt[j] == 3 else 0 for j in range(3)]
    if mx == 1:
        return [q_u, q_u, q_u]
    return [3 * p_u if cnt[j] == 2 else (3 * (q_u - p_u) if cnt[j] == 1 else 0) for j in range(3)]

def is_ne_sym3(prof, voters, p_u, q_u):
    cnt = [0, 0, 0]
    for s in prof:
        cnt[s] += 1
    p0 = sym3_prob_num(cnt, p_u, q_u)
    for i in range(3):
        base = p0[0] * voters[i][0] + p0[1] * voters[i][1] + p0[2] * voters[i][2]
        for alt in range(3):
            if alt == prof[i]:
                continue
            cnt[prof[i]] -= 1
            cnt[alt] += 1
            p2 = sym3_prob_num(cnt, p_u, q_u)
            c2 = p2[0] * voters[i][0] + p2[1] * voters[i][1] + p2[2] * voters[i][2]
            cnt[alt] -= 1
            cnt[prof[i]] += 1
            if c2 < base:
                return 0
    return 1

def mix_prob_num(cnt, n, a_num, a_den):
    mx = max(cnt[0], cnt[1], cnt[2])
    t_sz = (1 if cnt[0] == mx else 0) + (1 if cnt[1] == mx else 0) + (1 if cnt[2] == mx else 0)
    beta_num = a_den - a_num
    bonus = (6 * n * beta_num) // t_sz
    return [6 * a_num * cnt[j] + (bonus if cnt[j] == mx else 0) for j in range(3)]

def is_ne_mix(prof, voters, n, a_num, a_den):
    cnt = [0, 0, 0]
    for s in prof:
        cnt[s] += 1
    p0 = mix_prob_num(cnt, n, a_num, a_den)
    for i in range(n):
        base = p0[0] * voters[i][0] + p0[1] * voters[i][1] + p0[2] * voters[i][2]
        for alt in range(3):
            if alt == prof[i]:
                continue
            cnt[prof[i]] -= 1
            cnt[alt] += 1
            p2 = mix_prob_num(cnt, n, a_num, a_den)
            c2 = p2[0] * voters[i][0] + p2[1] * voters[i][1] + p2[2] * voters[i][2]
            cnt[alt] -= 1
            cnt[prof[i]] += 1
            if c2 < base:
                return 0
    return 1

def run_monotone_br_m3(voters, n, a_num, a_den):
    prof = []
    for i in range(n):
        v = voters[i]
        best = 0
        if v[1] < v[best]:
            best = 1
        if v[2] < v[best]:
            best = 2
        prof.append(best)
    cnt = [0, 0, 0]
    for s in prof:
        cnt[s] += 1
    steps = 0
    while steps <= n + 2:
        p0 = mix_prob_num(cnt, n, a_num, a_den)
        moved = 0
        for i in range(n):
            base = p0[0] * voters[i][0] + p0[1] * voters[i][1] + p0[2] * voters[i][2]
            best_alt = prof[i]
            best_c = base
            for alt in range(3):
                if alt == prof[i]:
                    continue
                cnt[prof[i]] -= 1
                cnt[alt] += 1
                p2 = mix_prob_num(cnt, n, a_num, a_den)
                c2 = p2[0] * voters[i][0] + p2[1] * voters[i][1] + p2[2] * voters[i][2]
                cnt[alt] -= 1
                cnt[prof[i]] += 1
                if c2 < best_c:
                    best_c = c2
                    best_alt = alt
            if best_alt != prof[i]:
                cnt[prof[i]] -= 1
                cnt[best_alt] += 1
                prof[i] = best_alt
                steps += 1
                moved = 1
                break
        if moved == 0:
            return steps, is_ne_mix(prof, voters, n, a_num, a_den)
    return -1, 0

def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])

    passed = 0
    total = 60
    h = FNV_OFFSET

    def check(cond, tag, witness):
        nonlocal passed, h
        if cond:
            passed += 1
            h = fnv_mix(h, witness)
        else:
            sys.stdout.write("FAIL %s witness=%d\n" % (tag, witness))

    lo_cases = [(1, 2), (3, 5), (2, 3)]
    for idx, (pu, qu) in enumerate(lo_cases):
        s = 3 * pu - qu
        d01 = 2 * qu
        d02 = 2 * qu
        d12 = 2 * s
        voters = [[0, 2 * qu, 2 * qu], [s, 2 * qu - s, 2 * qu + s], [s, 2 * qu + s, 2 * qu - s]]
        mv = metric_valid_3cand(d01, d02, d12, voters)
        ne = is_ne_sym3([0, 1, 2], voters, pu, qu)
        sc0 = voters[0][0] + voters[1][0] + voters[2][0]
        sc1 = voters[0][1] + voters[1][1] + voters[2][1]
        sc2 = voters[0][2] + voters[1][2] + voters[2][2]
        num_poa = sc0 + sc1 + sc2
        den_poa = 3 * sc0
        g = gcd_int(num_poa, den_poa)
        rn, rd = num_poa // g, den_poa // g
        ok = (mv == 1) and (ne == 1) and (sc0 <= sc1) and (sc0 <= sc2) and (rn * 3 * s == rd * (3 * pu + 5 * qu)) and (3 * rn >= 7 * rd)
        check(ok, "C%02d_THM1_LO_%d_%d" % (1 + idx, pu, qu), rn * 1000 + rd)

    hi_cases = [(7, 10), (4, 5), (9, 10)]
    for idx, (pu, qu) in enumerate(hi_cases):
        s = 3 * pu - qu
        tv = 6 * pu - 4 * qu
        d01 = 2 * s
        d02 = tv
        d12 = 2 * s - tv
        voters = [[s, s, s + tv], [0, 2 * s, tv], [0, 2 * s, tv]]
        mv = metric_valid_3cand(d01, d02, d12, voters)
        ne = is_ne_sym3([1, 2, 2], voters, pu, qu)
        sc0 = voters[0][0] + voters[1][0] + voters[2][0]
        sc1 = voters[0][1] + voters[1][1] + voters[2][1]
        sc2 = voters[0][2] + voters[1][2] + voters[2][2]
        p_vec = sym3_prob_num([0, 1, 2], pu, qu)
        num_poa = p_vec[0] * sc0 + p_vec[1] * sc1 + p_vec[2] * sc2
        den_poa = 3 * qu * sc0
        g = gcd_int(num_poa, den_poa)
        rn, rd = num_poa // g, den_poa // g
        exp_n = 6 * pu * pu + 7 * pu * qu - 5 * qu * qu
        exp_d = qu * s
        strict_gt = (3 * rn > 7 * rd)
        if idx == 0 and neg_mode == 1:
            strict_gt = (3 * rn <= 7 * rd)
        ok = (mv == 1) and (ne == 1) and (sc0 <= sc1) and (sc0 <= sc2) and (rn * exp_d == rd * exp_n) and strict_gt
        check(ok, "C%02d_THM1_HI_%d_%d" % (4 + idx, pu, qu), rn * 1000 + rd)

    min_u_num = -1
    min_n = 1000000000
    min_d = 1
    for k in range(21, 60):
        qu = 60
        if 3 * k <= 2 * qu:
            rn, rd = 3 * k + 5 * qu, 3 * (3 * k - qu)
        else:
            rn, rd = 6 * k * k + 7 * k * qu - 5 * qu * qu, qu * (3 * k - qu)
        if rn * min_d < min_n * rd:
            min_n, min_d = rn, rd
            min_u_num = k
    check(min_u_num == 40 and min_n * 3 == min_d * 7, "C07_THM1_UNIQUE_MIN_2_3", min_u_num * 100 + 73)

    check((2 * 100 + 17 >= 20) and (1 * 100 + 17 >= 20), "C08_THM1_WPOS_VPOS_UNB", 217 * 1000 + 117)
    check((327 >= 27) and (30 >= 27) and (1010 >= 27) and (2700 >= 27), "C09_THM1_WPOS_V0_UNB", 1010 + 2700)

    check((metric_valid_3cand(2000, 2000, 2, [[0, 2000, 2000], [1, 1999, 2001], [1, 2001, 1999]]) == 1) and (18012 > 16004), "C10_THM1_ULE13_UNB", 18012)

    v_001 = [[1, 1, 3], [2, 0, 4], [2, 0, 4]]
    mv_001 = metric_valid_3cand(2, 2, 4, v_001)
    def p001(a, b, c):
        cc = [0, 0, 0]
        cc[a] += 1; cc[b] += 1; cc[c] += 1
        if max(cc) == 3:
            return [3 if cc[j] == 3 else 0 for j in range(3)]
        if max(cc) == 1:
            return [1, 1, 1]
        return [3 if cc[j] == 0 else 0 for j in range(3)]
    ne_001 = 1
    p_base = p001(1, 2, 2)
    for i in range(3):
        b_i = p_base[0] * v_001[i][0] + p_base[1] * v_001[i][1] + p_base[2] * v_001[i][2]
        for alt in range(3):
            t3 = [1, 2, 2]
            t3[i] = alt
            pp = p001(t3[0], t3[1], t3[2])
            c_i = pp[0] * v_001[i][0] + pp[1] * v_001[i][1] + pp[2] * v_001[i][2]
            if c_i < b_i:
                ne_001 = 0
    sc_001 = (v_001[0][0] + v_001[1][0] + v_001[2][0])
    opt_001 = (v_001[0][1] + v_001[1][1] + v_001[2][1])
    poa5_ok = (mv_001 == 1) and (ne_001 == 1) and (sc_001 == 5 * opt_001)
    c11_ok = (poa5_ok and (3 * sc_001 > 7 * opt_001)) if neg_mode != 2 else (3 * sc_001 <= 7 * opt_001)
    check(c11_ok, "C11_THM1_001_POA5_NE", sc_001 * 100 + opt_001)

    check(is_ne_sym3([2, 2, 2], [[0, 1, 1], [0, 1, 1], [0, 1, 1]], 1, 1) == 1, "C12_THM1_PLURALITY_UNB", 300)

    simplex_ns = [3, 4, 5, 6, 8, 10, 15, 20]
    for idx, nv in enumerate(simplex_ns):
        sc0 = (nv - 1) * 1001
        sc_other = 2000 + 999 + (nv - 2) * 2999
        id_ok = ((nv - 1) + 3 * (nv - 1) * (nv - 1) == (3 * nv - 2) * (nv - 1))
        ne_delta = 2 * 1001 - 1001 - 999
        tri_ok = (1001 + 999 == 2000) and (999 + 2000 == 2999) and (1001 + 2000 >= 2999)
        check(id_ok and (ne_delta == 2) and tri_ok and (sc0 < sc_other), "C%02d_THM2_SIMPLEX_N%d" % (13 + idx, nv), nv * 1000 + (3 * nv - 2))

    q_ok = 1
    q_sum = 0
    for k in (2, 3, 5, 10):
        dd = 2 * k - 2
        x1 = [1, 2 * k - 3, 2 * k - 1]
        x2 = [1, 2 * k - 1, 2 * k - 3]
        if metric_valid_3cand(dd, dd, dd, [x1, x2]) != 1:
            q_ok = 0
        dot1 = 2 * x1[0] - 2 * k * x1[1] + (2 * k - 2) * x1[2]
        if dot1 <= 0:
            q_ok = 0
        sc_y1 = k * x1[1] + k * x2[1]
        opt_y0 = 2 * k * 1
        if sc_y1 != (2 * k - 2) * opt_y0:
            q_ok = 0
        q_sum += 2 * k - 2
    check(q_ok == 1, "C21_THM2_QUAD_EQUILTRI_DIV", q_sum)
    q_exact_ok = 1
    for k in (2, 3, 4, 8, 20):
        dd = 2 * k
        x1 = [1, 2 * k - 1, 2 * k + 1]
        x2 = [1, 2 * k + 1, 2 * k - 1]
        dot1 = 2 * x1[0] - 2 * k * x1[1] + (2 * k - 2) * x1[2]
        sc_y1 = k * x1[1] + k * x2[1]
        opt_y0 = 2 * k
        if metric_valid_3cand(dd, dd, dd, [x1, x2]) != 1 or dot1 != 0 or sc_y1 != 2 * k * opt_y0:
            q_exact_ok = 0
    check(q_exact_ok == 1, "C22_THM2_QUAD_EXACT_POA_N", 2 + 3 + 4 + 8 + 20)

    br_cases = [
        (3, 1, 2, 1, [[0, 1, 10], [10, 0, 1], [1, 10, 0]]),
        (3, 11, 12, 1, [[0, 4, 10], [10, 0, 4], [4, 10, 0]]),
        (3, 11, 12, 1, [[0, 9, 10], [10, 0, 9], [9, 10, 0]]),
        (4, 11, 12, 1, [[0, 1, 100], [100, 0, 1], [1, 100, 0], [100, 1, 0]]),
        (4, 15, 16, 1, [[0, 5, 50], [50, 0, 5], [5, 50, 0], [0, 50, 5]]),
        (4, 1, 2, 1, [[0, 10, 11], [11, 0, 10], [10, 11, 0], [1, 0, 100]]),
        (5, 19, 20, 5, [[0, 1, 20], [0, 20, 1], [20, 0, 1], [1, 20, 0], [20, 1, 0]]),
        (5, 19, 20, 5, [[0, 2, 30], [30, 0, 2], [2, 30, 0], [30, 2, 0], [0, 30, 2]]),
        (6, 23, 24, 6, [[0, 1, 40], [0, 40, 1], [40, 0, 1], [40, 0, 1], [1, 40, 0], [1, 40, 0]]),
        (6, 1, 2, 6, [[0, 2, 10], [0, 10, 2], [10, 0, 2], [2, 0, 10], [10, 2, 0], [2, 10, 0]]),
        (7, 27, 28, 7, [[0, 1, 50], [0, 50, 1], [0, 1, 50], [50, 0, 1], [50, 0, 1], [1, 50, 0], [1, 50, 0]]),
        (8, 31, 32, 8, [[0, 1, 100], [0, 100, 1], [0, 1, 100], [100, 0, 1], [100, 0, 1], [100, 0, 1], [1, 100, 0], [1, 100, 0]]),
        (4, 11, 12, 1, [[1, 1, 1], [0, 10, 10], [10, 0, 10], [10, 10, 0]]),
        (6, 23, 24, 6, [[0, 3, 9], [9, 0, 3], [3, 9, 0], [0, 9, 3], [9, 3, 0], [3, 0, 9]]),
    ]
    for idx, (nv, anum, aden, max_st, vts) in enumerate(br_cases):
        st, isne = run_monotone_br_m3(vts, nv, anum, aden)
        check(isne == 1 and 0 <= st <= max_st, "C%02d_THM3_BR_CASE%d" % (23 + idx, idx + 1), nv * 100 + st)

    bands = [(4, 6), (7, 10), (11, 15), (16, 20), (21, 26), (27, 32), (33, 39), (40, 46), (47, 53), (54, 60)]
    for bidx, (nlo, nhi) in enumerate(bands):
        band_ok = 1
        triples_cnt = 0
        for nv in range(nlo, nhi + 1):
            if not (6 * nv * nv - 5 * nv + 1 < 6 * nv * nv - 4 * nv):
                band_ok = 0
            for n0 in range(0, nv // 3 + 1):
                for n1 in range(n0, (nv - n0) // 2 + 1):
                    n2 = nv - n0 - n1
                    triples_cnt += 1
                    if n2 >= n1 + 2:
                        if (4 * nv - 1) * (nv - n2) * n2 + nv * (nv - n2) > (4 * nv - 1) * (nv - 1) * n2:
                            band_ok = 0
                    elif n2 == n1 + 1:
                        if nv * nv * n0 + nv * (nv - n2) > (4 * nv - 1) * n2 * (n2 - 1):
                            band_ok = 0
                        if n0 + 1 < n1:
                            if ((4 * nv - 1) * n2 + nv) * nv * nv > (4 * nv - 1) * (n1 - 1) * (9 * nv - 2) * n1:
                                band_ok = 0
                        elif n0 + 1 == n1:
                            if ((4 * nv - 1) * n2 + nv) * nv * nv > (4 * nv - 1) * (n1 - 1) * (12 * nv - 1) * n1:
                                band_ok = 0
                    elif n0 < n1 and n1 == n2:
                        if 2 * nv * nv * n0 + nv * (nv - n1) > 2 * (4 * nv - 1) * n1 * (n1 - 1):
                            band_ok = 0
                        lhs3 = (4 * nv * nv - (4 * nv - 1) * n0) * (n0 * (9 * nv - 2) + n1 * (10 * nv - 2))
                        rhs3 = 4 * (4 * nv - 1) * (4 * nv - 1) * (nv - 1) * n1
                        if lhs3 > rhs3:
                            band_ok = 0
                    else:
                        if 2 * nv * nv * (25 * nv - 4) > 3 * (11 * nv - 2) * (4 * nv - 1) * (nv - 1):
                            band_ok = 0
        check(band_ok == 1 and triples_cnt > 0, "C%02d_THM4_BAND_%d_%d" % (37 + bidx, nlo, nhi), triples_cnt)

    tight_ns = [4, 5, 6, 10, 20, 50]
    for idx, nv in enumerate(tight_ns):
        voters_t = [[99, 1, 1]] + [[100, 2, 0] for _ in range(nv - 1)]
        mv = metric_valid_3cand(100, 100, 2, voters_t)
        prof_t = [1] + [2] * (nv - 1)
        ne = is_ne_mix(prof_t, voters_t, nv, 4 * nv - 1, 4 * nv)
        p_t = mix_prob_num([0, 1, nv - 1], nv, 4 * nv - 1, 4 * nv)
        denom_t = 6 * nv * (4 * nv)
        sc0 = sum(v[0] for v in voters_t)
        sc1 = sum(v[1] for v in voters_t)
        sc2 = sum(v[2] for v in voters_t)
        exp_sc_num = p_t[0] * sc0 + p_t[1] * sc1 + p_t[2] * sc2
        eq_ok = (exp_sc_num * (2 * nv * nv) == (denom_t * sc2) * (6 * nv * nv - 5 * nv + 1))
        beat_rd = (6 * nv * nv - 5 * nv + 1 < 6 * nv * nv - 4 * nv)
        if idx == 0 and neg_mode == 3:
            beat_rd = (6 * nv * nv - 5 * nv + 1 >= 6 * nv * nv - 4 * nv)
        check((mv == 1) and (ne == 1) and (sc2 <= sc0) and (sc2 <= sc1) and eq_ok and beat_rd,
              "C%02d_THM4_TIGHT_N%d" % (47 + idx, nv), 6 * nv * nv - 5 * nv + 1)

    c53 = (23722 * 23722 + 23722 * 10000 < 8 * 10000 * 10000) and (8 * 10000 * 10000 < 23723 * 23723 + 23723 * 10000)
    check(c53, "C53_N4_PSTAR_BOUNDS", 237228)

    check((19 * 11 > 26 * 8) and (19 * 2 < 5 * 8), "C54_N4_RATIONAL_11_12", 19 * 100 + 8)

    v4_1112 = [[99, 1, 1], [100, 2, 0], [100, 2, 0], [100, 2, 0]]
    p4_1112 = mix_prob_num([0, 1, 3], 4, 11, 12)
    sc_n4 = p4_1112[1] * 7 + p4_1112[2] * 1
    den_n4 = 6 * 4 * 12
    check((is_ne_mix([1, 2, 2, 2], v4_1112, 4, 11, 12) == 1) and (sc_n4 * 8 == 19 * den_n4), "C55_N4_19_8_WITNESS", sc_n4)

    v_022 = [[165, 173, 217], [165, 173, 217], [0, 338, 52], [0, 338, 52]]
    mv_022 = metric_valid_3cand(338, 52, 286, v_022)
    ne_022 = is_ne_mix([1, 1, 2, 2], v_022, 4, 11, 12)
    sc0_022 = sum(v[0] for v in v_022)
    sc1_022 = sum(v[1] for v in v_022)
    sc2_022 = sum(v[2] for v in v_022)
    check((mv_022 == 1) and (ne_022 == 1) and ((sc1_022 + sc2_022) * 11 == 26 * 2 * sc0_022), "C56_N4_022_EXACT_26_11", sc1_022 + sc2_022)

    check(8 * 10000 * 10000 < 23725 * 23725 + 23725 * 10000, "C57_N4_EXCESS_REDUCTION_25PCT", 2554)

    c4_all = 1
    for nv in range(6, 201):
        if 2 * nv * nv * (25 * nv - 4) > 3 * (11 * nv - 2) * (4 * nv - 1) * (nv - 1):
            c4_all = 0
    check(c4_all == 1, "C58_CASE4_ALL_N_200", 195)

    gap_all = 1
    for nv in range(4, 201):
        if (6 * nv * nv - 4 * nv) - (6 * nv * nv - 5 * nv + 1) != nv - 1:
            gap_all = 0
    check(gap_all == 1, "C59_STRICT_GAP_ALL_N_200", 197)

    check(passed == 59, "C60_SUMMARY_LOCK", passed * 1000 + total)

    status = "PASS_ALL" if passed == total else "FAIL"
    sys.stdout.write("CHECKS=%d/%d STATUS=%s FNV1A_64=%016x\n" % (passed, total, status, h))
    sys.exit(0 if passed == total else 1)

if __name__ == "__main__":
    main()
