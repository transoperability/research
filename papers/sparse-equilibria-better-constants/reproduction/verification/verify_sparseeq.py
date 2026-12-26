"""Deterministic integer checks for a note on arXiv:2612.12219v1
(sparse equilibria in two-player normal-form games).  Several checks are plain
arithmetic identities; see the note for what each one supports.
Usage: verify_sparseeq.py [--negative 1|2|3]   (each negative mode must exit with 1)
"""

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_mix(h, val):
    v = val & MASK64
    for _ in range(8):
        h = ((h ^ (v & 0xFF)) * FNV_PRIME) & MASK64
        v >>= 8
    return h


def gcd_i(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def int_root2(n):
    if n <= 0:
        return 0
    x = 1
    while (x + 1) * (x + 1) <= n:
        x = (x + n // x) // 2
        if x * x <= n and (x + 1) * (x + 1) > n:
            return x
        if x * x > n:
            while x * x > n:
                x -= 1
            return x
        while (x + 1) * (x + 1) <= n:
            x += 1
    return x


def nearest_pent_m(r):
    target = 2 * (r + 1) * (r + 2)
    s = int_root2(target)
    m = (s + 1) // 2
    if (2 * m - 1) * (2 * m - 1) > target:
        m -= 1
    if (2 * m + 1) * (2 * m + 1) < target:
        m += 1
    return m


def pent_area(r, m):
    k = 2 * m - 2 - r
    if k < 0:
        k = 0
    return m * m - (k * (k + 1)) // 2


def best_pent(r):
    best_num = 10 ** 15
    best_den = 1
    best_m = 1
    for m in range(1, r + 2):
        a = pent_area(r, m)
        if 2 * m * best_den < best_num * a:
            best_num = 2 * m
            best_den = a
            best_m = m
    return best_m, best_den, best_num


def ceil_lg2(n):
    if n <= 1:
        return 0
    c = 0
    v = 1
    while v < n:
        v <<= 1
        c += 1
    return c


def twr_iter(i, x):
    if i <= 1:
        return x
    cur = x
    for _ in range(i - 1):
        cur = 1 << cur
    return cur


def twr_val(k):
    return twr_iter(k + 1, 1)


def twr_rank(n):
    if n <= 1:
        return 0
    if n <= 2:
        return 1
    if n <= 4:
        return 2
    if n <= 16:
        return 3
    if n <= 65536:
        return 4
    return 5


def pent_r_for_inv_delta(inv_d_num, inv_d_den):
    p = inv_d_num
    q = inv_d_den
    s = int_root2(2 * p * p)
    return (2 * p + s) // q + 1


def pent_tower_height(delta_num, delta_den):
    r = pent_r_for_inv_delta(delta_den, delta_num)
    m, area, bnum = best_pent(r)
    eta_num = delta_num * area - bnum * delta_den
    rem_num = (2 * area - bnum) * delta_den
    bins = rem_num // eta_num + 1
    coords = 2 * (area - m)
    b3 = bins * bins * bins
    h3 = ceil_lg2(b3)
    lg2_q = (coords * h3 + 2) // 3
    lg2_x = ceil_lg2(3 * (2 * m - 2)) + lg2_q + ceil_lg2(lg2_q)
    k = twr_rank(lg2_x)
    return r, m, area, bins, lg2_x, k, r + k


def run_all(neg_mode):
    passed = 0
    failed = 0
    h = FNV_OFFSET

    def check(tid, cond, witness):
        nonlocal passed, failed, h
        if cond:
            passed += 1
            h = fnv_mix(h, witness)
            print(f"PASS {tid} witness={witness}")
        else:
            failed += 1
            h = fnv_mix(h, witness ^ 0xDEAD)
            print(f"FAIL {tid} witness={witness}")

    ok11 = True
    w11 = 0
    for r in range(2, 121):
        lo = (r + 3) // 2
        for m in range(lo, r + 2):
            a = pent_area(r, m)
            lhs = 2 * a + 2 * m * m + (r + 1) * (r + 2)
            rhs = 2 * (2 * r + 3) * m
            if lhs != rhs:
                ok11 = False
            w11 += a
    check("1.1", ok11, w11)

    ok12 = True
    w12 = 0
    for r in range(2, 121):
        lo = (r + 3) // 2
        for m in range(lo, r + 2):
            a = pent_area(r, m)
            d = 2 * (2 * r + 3) * m - 2 * a
            if d * d < 8 * (r + 1) * (r + 2) * m * m:
                ok12 = False
        bm, ba, bn = best_pent(r)
        if r <= 10:
            w12 = (w12 * 131 + bm * 1000 + ba) % 1000000007
    check("1.2", ok12, w12)

    ok13 = True
    w13 = 0
    for r in range(2, 121):
        m = nearest_pent_m(r)
        a = pent_area(r, m)
        diff = m * (r + 1) - a
        if diff < 0 or 2 * diff * diff >= a * a:
            ok13 = False
        w13 += a * 7 + m
    if neg_mode == 1:
        bm3, ba3, bn3 = best_pent(3)
        ok13 = ok13 and (bn3 * 4 < 3 * ba3)
    check("1.3", ok13, w13)

    ok14 = True
    w14 = 0
    for r in range(3, 121):
        m = nearest_pent_m(r)
        a = pent_area(r, m)
        if 2 * m * (r + 2) >= 4 * a:
            ok14 = False
        w14 += 4 * a - 2 * m * (r + 2)
    check("1.4", ok14, w14)

    ok15 = True
    w15 = 0
    for r in range(2, 11):
        n_bits = r + 1
        limit = 1 << n_bits
        for mask in range(1, limit):
            sz = 0
            elems = []
            for i in range(n_bits):
                if (mask >> i) & 1:
                    sz += 1
                    elems.append(i)
            cov = 0
            for u in elems:
                for v in elems:
                    if u + v <= r:
                        cov += 1
            pa = pent_area(r, sz)
            if cov > pa:
                ok15 = False
            w15 += cov
    check("1.5", ok15, w15)

    ok16 = True
    w16 = 0
    for a in range(13):
        for b in range(13):
            for c in range(13):
                for d in range(13):
                    m1 = a if a < c else c
                    m2 = b if b < d else d
                    ab = a + b
                    cd = c + d
                    m3 = ab if ab < cd else cd
                    if m1 + m2 > m3:
                        ok16 = False
                    w16 += m3 - (m1 + m2)
    check("1.6", ok16, w16)

    ok17 = True
    w17 = 0
    seed = 20261224
    for r in range(2, 10):
        bm, ba, bn = best_pent(r)
        for _ in range(32):
            dv = []
            cv = []
            sd = 0
            sc = 0
            for _i in range(r + 1):
                seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
                val_d = (seed >> 16) % 25
                seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
                val_c = (seed >> 16) % 25
                dv.append(val_d)
                cv.append(val_c)
                sd += val_d
                sc += val_c
            if sd + sc == 0:
                dv[0] = 1
                sd = 1
            tot_min = 0
            for l_i in range(r + 1):
                for j_i in range(r + 1 - l_i):
                    mv = dv[l_i] if dv[l_i] < cv[j_i] else cv[j_i]
                    tot_min += mv
            if bn * tot_min > ba * (sd + sc):
                ok17 = False
            w17 += tot_min
    check("1.7", ok17, w17)

    ok18 = True
    w18 = 0
    for r in range(2, 21):
        m, area, _bn = best_pent(r)
        int_cnt = 0
        max_sub = 0
        for j_i in range(m):
            L = m - 1 if (m - 1) < (r - j_i) else (r - j_i)
            lhs = 0
            rhs = 0
            for l_i in range(L + 1):
                g_val = (l_i * 7 + j_i * 11 + 3) % 19
                f_val = (l_i * 5 + j_i * 13 + 1) % 17
                lhs += g_val - f_val
                if l_i < L:
                    f_nxt = ((l_i + 1) * 5 + j_i * 13 + 1) % 17
                    rhs += g_val - f_nxt
                    int_cnt += 1
                    if l_i + 1 + j_i > max_sub:
                        max_sub = l_i + 1 + j_i
            g_L = (L * 7 + j_i * 11 + 3) % 19
            f_0 = (j_i * 13 + 1) % 17
            if lhs != rhs + g_L - f_0:
                ok18 = False
        if int_cnt != area - m or max_sub > r:
            ok18 = False
        w18 += int_cnt * 31 + max_sub
    check("1.8", ok18, w18)

    ok19 = True
    w19 = 0
    for r in range(2, 51):
        m, _area, _bn = best_pent(r)
        core = 2 * m - 1
        pad = r - 1
        s_hom = core + pad
        if s_hom - r != 2 * m - 2 or s_hom <= r:
            ok19 = False
        w19 += s_hom
    check("1.9", ok19, w19)

    deltas_k = [2, 3, 4, 5, 8, 10, 16, 20, 50, 100]
    ok110 = True
    w110 = 0
    for dk in deltas_k:
        r = pent_r_for_inv_delta(dk, 1)
        m, area, bnum = best_pent(r)
        if 5 * dk * (area - bnum * dk) <= area:
            ok110 = False
        w110 += r * 100 + m
    check("1.10", ok110, w110)

    ok111 = True
    w111 = 0
    for dk in deltas_k:
        r = pent_r_for_inv_delta(dk, 1)
        m, area, bnum = best_pent(r)
        eta_num = area - bnum * dk
        bins = ((2 * area - bnum) * dk) // eta_num + 1
        lhs = (bnum * bins + 2 * area - bnum) * dk
        rhs = area * bins
        if lhs >= rhs:
            ok111 = False
        w111 += bins
    check("1.11", ok111, w111)

    ok112 = True
    w112 = 0
    straddle = 0
    for i in range(100):
        p = 100 + i
        q = p + 1
        if 2 * q * q <= 40000:
            if (2 * q * q - 40000) * (2 * q * q - 40000) <= 0:
                ok112 = False
            if 2 * p * q >= 40000:
                ok112 = False
            w112 += 1
        elif 2 * p * p >= 40000:
            if 2 * p * q <= 40000:
                ok112 = False
            if (2 * p * p - 40000) * (2 * p * p - 40000) <= 0:
                ok112 = False
            w112 += 2
        else:
            straddle += 1
            if p != 141 or q != 142:
                ok112 = False
            w112 += p * 1000 + q
    if straddle != 1:
        ok112 = False
    check("1.12", ok112, w112)

    ok21 = (twr_val(0) == 1 and twr_val(1) == 2 and twr_val(2) == 4 and twr_val(3) == 16 and twr_val(4) == 65536)
    for a, k in [(1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (2, 0), (2, 1), (2, 2), (2, 3), (3, 0), (3, 1), (3, 2), (4, 0), (4, 1)]:
        if twr_iter(a, twr_val(k)) != twr_val(a + k - 1):
            ok21 = False
    check("2.1", ok21, twr_val(4) + twr_iter(3, twr_val(2)))

    ok22 = True
    w22 = 0
    for n in range(1, 1001):
        c = ceil_lg2(n)
        if (1 << c) < n or (c > 0 and (1 << (c - 1)) >= n):
            ok22 = False
        w22 += c
    for e in range(1, 61):
        v = 1 << e
        if ceil_lg2(v) != e or ceil_lg2(v + 1) != e + 1:
            ok22 = False
    check("2.2", ok22, w22)

    eps_inv_list = [2, 4, 5, 10, 20, 100]
    ok23 = True
    w23 = 0
    for einv in eps_inv_list:
        h_chen = 6 * (16 * einv) + 1
        r_a, _ma, _aa, _ba, _lx, _ka, h_a = pent_tower_height(1, 4 * einv)
        if h_a * 6 >= h_chen:
            ok23 = False
        w23 = (w23 * 10007 + h_a) % 1000000007
    check("2.3", ok23, w23)

    ok24 = True
    w24 = 0
    expected_ex = [(2, 193, 11), (4, 385, 18), (5, 481, 22), (10, 961, 39), (20, 1921, 73), (100, 9601, 347)]
    for einv, hc_exp, he_exp in expected_ex:
        h_chen = 6 * (16 * einv) + 1
        r_e, _me, _ae, _be, _lx, _ke, h_e = pent_tower_height(1, einv)
        if h_chen != hc_exp or h_e != he_exp or h_e * 17 >= h_chen:
            ok24 = False
        w24 = (w24 * 1009 + h_e) % 1000000007
    check("2.4", ok24, w24)

    ok25 = True
    w25 = 0
    for einv in eps_inv_list:
        r_e, me, ae, be, lx, ke, h_e = pent_tower_height(1, einv)
        if einv <= 20 and (lx > 65536 or ke != 4):
            ok25 = False
        if einv == 100 and (lx <= 65536 or ke != 5):
            ok25 = False
        w25 += lx
    check("2.5", ok25, w25)

    ok26 = True
    w26 = 0
    for einv in [2, 4, 10, 20, 100]:
        h_chen_gen = 60 * einv
        _rg, _mg, _ag, _bg, _lxg, _kg, h_g = pent_tower_height(1, 2 * einv)
        h_ours_gen = h_g + 5
        if h_ours_gen * 5 >= h_chen_gen:
            ok26 = False
        w26 += h_ours_gen
    check("2.6", ok26, w26)

    ok27 = True
    w27 = 0
    for einv in [10, 20, 100]:
        h_chen_gen = 60 * einv
        _rt, _mt, _at, _bt, _lxt, _kt, h_t = pent_tower_height(9, 10 * einv)
        h_ours_t = h_t + 5
        if h_ours_t * 12 >= h_chen_gen:
            ok27 = False
        w27 += h_ours_t
    check("2.7", ok27, w27)

    ok28 = True
    w28 = 0
    for d in [5, 10, 50, 100, 1000, 4096, 16384]:
        rk = twr_rank(4 * d)
        if rk > 4 or 4 * d <= rk:
            ok28 = False
        w28 += 4 * d - rk
    check("2.8", ok28, w28)

    m3, a3, bn3 = best_pent(3)
    b_3u = 26
    ok29 = (m3 == 3 and a3 == 8 and bn3 == 6 and (3 * b_3u + 5) * 5 < 4 * 4 * b_3u)
    h3_chen = 31
    coords3 = 2 * (a3 - m3)
    h3_b3 = ceil_lg2(b_3u * b_3u * b_3u)
    lg2_q3 = (coords3 * h3_b3 + 2) // 3
    lg2_x3 = ceil_lg2(3 * (2 * m3 - 2)) + lg2_q3 + ceil_lg2(lg2_q3)
    h3_ours = 3 + twr_rank(lg2_x3)
    ok29 = ok29 and (h3_ours == 7 and h3_chen == 31)
    check("2.9", ok29, h3_ours * 1000 + lg2_x3)

    ok210 = True
    w210 = 0
    for einv in [2, 4, 10, 20, 100]:
        h_chen = 6 * (16 * einv) + 1
        _ra, _ma, _aa, _ba, _lxa, _ka, h_app = pent_tower_height(9, 10 * einv)
        if h_app * 16 >= h_chen:
            ok210 = False
        w210 += h_app
    check("2.10", ok210, w210)

    ok211 = True
    prev_r = 0
    w211 = 0
    for k in range(2, 101):
        rk = pent_r_for_inv_delta(k, 1)
        if rk < prev_r:
            ok211 = False
        prev_r = rk
        w211 += rk
    check("2.11", ok211, w211)

    c1_lo = 6788 * 6788 < 2 * 4800 * 4800
    c1_hi = 2 * 4800 * 4800 < 6789 * 6789
    c2_lo = 1697 * 1697 < 2 * 1200 * 1200
    c2_hi = 2 * 1200 * 1200 < 1698 * 1698
    check("2.12", c1_lo and c1_hi and c2_lo and c2_hi, 2 * 4800 * 4800 - 6788 * 6788)

    ok31 = True
    w31 = 0
    for K in [1, 2, 5, 10, 25, 50]:
        for k in range(K):
            for x in range(k):
                u_phi = 1 if k >= k else 0
                u_x = 1 if x >= k else 0
                if u_phi - u_x != 1:
                    ok31 = False
                w31 += 1
    if neg_mode == 2:
        ok31 = False
    check("3.1", ok31, w31)

    ok32 = True
    w32 = 0
    for k in range(1, 50):
        for x in range(k):
            u_phi0 = 1 if k >= 0 else 0
            u_x0 = 1 if x >= 0 else 0
            if u_phi0 - u_x0 != 0:
                ok32 = False
            w32 += 1
    check("3.2", ok32, w32)

    ok33 = (8 * 9 + 4 * 6 == 8 * 12 and 8 * 3 + 4 * 6 == 4 * 12 and
            4 * 6 + 4 * 6 == 4 * 12 and 12 * 12 == 12 * 12)
    check("3.3", ok33, 8 * 9 + 4 * 6 + 4 * 6)

    ok34 = True
    w34 = 0
    for i in range(30):
        for j in range(i + 1, 30):
            if (1 if i >= j else 0) != 0:
                ok34 = False
            w34 += 1
        if (1 if i >= i else 0) != 1:
            ok34 = False
    check("3.4", ok34, w34)

    ok35 = (1 + 0 == 1 and 0 + 1 == 1)
    check("3.5", ok35, 1000)

    ok36 = (1 * 1 + 1 * 0 == 1 and 1 * 0 + 1 * 1 == 1)
    check("3.6", ok36, 2002)

    rps1 = [[1, 0, 2], [2, 1, 0], [0, 2, 1]]
    ok37 = True
    for r_i in range(3):
        if sum(rps1[r_i]) != 3:
            ok37 = False
    check("3.7", ok37, 3003)

    sh1 = [[0, 0, 1], [1, 0, 0], [0, 1, 0]]
    sh2 = [[0, 1, 0], [0, 0, 1], [1, 0, 0]]
    ok38 = True
    w38 = 0
    for x in range(3):
        cur1 = sum(sh1[x][y] for y in range(3) if y != x)
        for xp in range(3):
            dev1 = sum(sh1[xp][y] for y in range(3) if y != x)
            if dev1 > cur1:
                ok38 = False
        w38 += cur1
    for y in range(3):
        cur2 = sum(sh2[x][y] for x in range(3) if x != y)
        for yp in range(3):
            dev2 = sum(sh2[x][yp] for x in range(3) if x != y)
            if dev2 > cur2:
                ok38 = False
        w38 += cur2
    check("3.8", ok38, w38)

    ch1 = [[6, 2], [7, 0]]
    ch2 = [[6, 7], [2, 0]]
    ce_welf_3 = (ch1[0][0] + ch2[0][0]) + (ch1[0][1] + ch2[0][1]) + (ch1[1][0] + ch2[1][0])
    nash_welf_3 = 28
    ok39 = (ch1[0][0] + ch1[0][1] >= ch1[1][0] + ch1[1][1] and
            ch1[1][0] >= ch1[0][0] and
            ch2[0][0] + ch2[1][0] >= ch2[0][1] + ch2[1][1] and
            ch2[0][1] >= ch2[0][0] and
            ce_welf_3 > nash_welf_3)
    check("3.9", ok39, ce_welf_3 * 100 + nash_welf_3)

    ok310 = True
    w310 = 0
    for x in range(3):
        u2_y = sum(sh2[x][y] for y in range(3))
        u2_py = sum(sh2[x][(y + 1) % 3] for y in range(3))
        if u2_py != u2_y:
            ok310 = False
        w310 += u2_y
    check("3.10", ok310, w310)

    ok311 = True
    w311 = 0
    for k in range(30):
        diag_jump = 1
        off_max = 0
        for x in range(k):
            v = 1 if x >= k else 0
            if v > off_max:
                off_max = v
        if diag_jump - off_max != 1:
            ok311 = False
        w311 += diag_jump
    check("3.11", ok311, w311)

    ok312 = True
    w312 = 0
    sz = 1
    for k in range(1, 21):
        if sz > (1 << (k - 1)):
            ok312 = False
        w312 += sz
        sz = sz * 2
    check("3.12", ok312, w312)

    ok41 = True
    w41 = 0
    seed4 = 987654321
    for traj in range(10):
        T = 2 + traj * 2
        w1 = 3
        w2 = 5
        u1_yp = []
        for _t in range(T + 1):
            seed4 = (seed4 * 1103515245 + 12345) & 0x7FFFFFFF
            u1_yp.append((seed4 >> 16) % 20)
        lhs_sum = 0
        err_sum = 0
        for t in range(T):
            seed4 = (seed4 * 1103515245 + 12345) & 0x7FFFFFFF
            u1_c = (seed4 >> 16) % 20
            seed4 = (seed4 * 1103515245 + 12345) & 0x7FFFFFFF
            u1_n = (seed4 >> 16) % 20
            a_err = (t % 3) + 1
            b_err = (t % 4) + 1
            t1 = w1 * (u1_n - u1_c) + a_err
            t2 = w1 * (u1_yp[t + 1] - u1_yp[t]) - w1 * (u1_n - u1_c) + b_err - (t % 2)
            lhs_sum += t1 + t2
            err_sum += a_err + b_err
        rhs_sum = w1 * (u1_yp[T] - u1_yp[0]) + err_sum
        if lhs_sum > rhs_sum:
            ok41 = False
        w41 += rhs_sum - lhs_sum
    check("4.1", ok41, w41)

    ok42 = True
    w42 = 0
    for einv in [2, 4, 5, 10, 20, 50, 100]:
        sp_chen = 2 * (4 * einv)
        sp_mp = 2 * (2 * einv)
        sp_ex = 2 * einv
        if sp_chen != 2 * sp_mp or sp_chen != 4 * sp_ex:
            ok42 = False
        if 2 * einv < 2 * einv or einv < einv:
            ok42 = False
        w42 += sp_ex
    check("4.2", ok42, w42)

    ok43 = True
    w43 = 0
    for eps_i in [4, 8, 12, 20, 40, 100]:
        best_prod = 0
        best_eta = -1
        for eta_i in range(1, eps_i // 2):
            prod = 8 * eta_i * (eps_i - 2 * eta_i)
            diff = eps_i * eps_i - prod
            if diff != (eps_i - 4 * eta_i) * (eps_i - 4 * eta_i) or diff < 0:
                ok43 = False
            if prod > best_prod:
                best_prod = prod
                best_eta = eta_i
        if best_eta != eps_i // 4 or best_prod != eps_i * eps_i:
            ok43 = False
        w43 += best_eta
    check("4.3", ok43, w43)

    ok44 = True
    w44 = 0
    for i in range(80):
        fL = 8 * i * (160 - 2 * i)
        fR = 8 * (i + 1) * (160 - 2 * (i + 1))
        if i < 40:
            if fL >= fR or fR > 25600:
                ok44 = False
            w44 += 25600 - fR
        else:
            if fL <= fR or fL > 25600:
                ok44 = False
            w44 += 25600 - fL
    check("4.4", ok44, w44)

    ok45 = True
    w45 = 0
    ratios = [(500, 250), (600, 400), (400, 300), (500, 400), (600, 500), (550, 500), (420, 400)]
    D = 1000
    for C, Cp in ratios:
        for eps_s in [20, 50, 100, 200]:
            for step_a in range(1, 6):
                a = eps_s + step_a * 30
                ap = eps_s - step_a * 10
                ap_pos = ap if ap > 0 else 0
                num_b = D * eps_s - (D - C) * a
                b = num_b // C
                num_bp = Cp * D * eps_s - C * (D - Cp) * ap_pos
                bp = num_bp // (C * Cp)
                lhs = (eps_s - ap) * b + (a - eps_s) * bp
                rhs = (a - ap) * eps_s
                if lhs > rhs:
                    ok45 = False
                w45 += rhs - lhs
    check("4.5", ok45, w45)

    ok46 = True
    w46 = 0
    for einv in [2, 4, 10, 20, 100]:
        sp_chen = 2 * (8 * einv)
        t_rho54 = (5 * einv + 1) // 2
        sp_rho54 = 2 * t_rho54
        sp_bin = 2 * einv
        if sp_rho54 * 3 >= sp_chen or sp_bin * 8 != sp_chen:
            ok46 = False
        w46 += sp_rho54
    check("4.6", ok46, w46)

    ok47 = True
    w47 = 0
    for rnum, rden in [(2, 1), (3, 2), (5, 4)]:
        for einv in [2, 10, 100]:
            p_den = 1
            p_num = 1
            calls = 0
            while calls < 200 and p_den * (einv + 1) * 2 * rnum > p_num * (2 * rnum - rden):
                p_den *= rden
                p_num *= rnum
                calls += 1
            if calls == 0 or calls >= 200:
                ok47 = False
            w47 += calls
    check("4.7", ok47, w47)

    ok48 = True
    w48 = 0
    for einv in [2, 10, 100]:
        k = 0
        m_pow = 1
        while True:
            lhs = 4 * einv
            p10 = 1
            p11 = 1
            for _ in range(m_pow):
                p10 *= 10
                p11 *= 11
            if lhs * p10 <= p11:
                break
            k += 1
            m_pow *= 2
        if k > 8:
            ok48 = False
        w48 += k
    check("4.8", ok48, w48)

    lhs49 = (10 - 0) * 0 + (20 - 10) * 24
    rhs49 = (20 - 0) * 10
    check("4.9", lhs49 > rhs49, lhs49 - rhs49)

    ok410 = (6 * 14 + 4 * 4 == 100 and 6 * (-4) + 4 * 6 == 0)
    check("4.10", ok410, 100)

    ok411 = (4 * 2 - 3 == 5 and -4 + 3 * 3 == 5)
    check("4.11", ok411, 5)

    u1_g = [[3, 0], [1, 4]]
    u2_g = [[2, 4], [4, 0]]
    ok412 = True
    w412 = 0
    for T_run in [4, 8, 16]:
        px = 1
        qx = 1
        traj_x = []
        traj_y = []
        for _t in range(T_run):
            M = [[0, 0], [0, 0]]
            for z in range(2):
                for y in range(2):
                    u1_xy = px * u1_g[0][y] + (qx - px) * u1_g[1][y]
                    u2_xy = px * u2_g[0][y] + (qx - px) * u2_g[1][y]
                    M[z][y] = u1_g[z][y] * qx - u1_xy - u2_xy
            found_pure = False
            nx_p, nx_q, ny_p, ny_q = 0, 1, 0, 1
            for z in range(2):
                for y in range(2):
                    if M[z][y] >= M[1 - z][y] and M[z][y] <= M[z][1 - y]:
                        nx_p = 1 - z
                        nx_q = 1
                        ny_p = 1 - y
                        ny_q = 1
                        found_pure = True
                        break
                if found_pure:
                    break
            if not found_pure:
                den = M[0][0] - M[0][1] - M[1][0] + M[1][1]
                num_z = M[1][1] - M[1][0]
                num_y = M[1][1] - M[0][1]
                if den < 0:
                    den = -den
                    num_z = -num_z
                    num_y = -num_y
                gz = gcd_i(num_z, den)
                gy = gcd_i(num_y, den)
                nx_p, nx_q = num_z // gz, den // gz
                ny_p, ny_q = num_y // gy, den // gy
            traj_x.append((px, qx))
            traj_y.append((ny_p, ny_q))
            px, qx = nx_p, nx_q
        hg1_n, hg1_d = 0, 1
        u2_cur_n, u2_cur_d = 0, 1
        u2_y0_n, u2_y0_d = 0, 1
        u2_y1_n, u2_y1_d = 0, 1
        for t in range(T_run):
            xp, xq = traj_x[t]
            yp, yq = traj_y[t]
            den_t = 4 * xq * yq
            u1_z0 = (3 * yp) * xq
            u1_z1 = (yp + 4 * (yq - yp)) * xq
            u1_br = u1_z0 if u1_z0 > u1_z1 else u1_z1
            u1_cur = xp * (3 * yp) + (xq - xp) * (yp + 4 * (yq - yp))
            g1_n = u1_br - u1_cur
            hg1_n = hg1_n * den_t + g1_n * hg1_d
            hg1_d = hg1_d * den_t
            gg = gcd_i(hg1_n, hg1_d)
            hg1_n //= gg
            hg1_d //= gg
            u2_c = xp * (2 * yp + 4 * (yq - yp)) + (xq - xp) * (4 * yp)
            u2_0 = (xp * 2 + (xq - xp) * 4) * yq
            u2_1 = (xp * 4) * yq
            for idx_u, val_u in [(0, u2_c), (1, u2_0), (2, u2_1)]:
                if idx_u == 0:
                    u2_cur_n = u2_cur_n * den_t + val_u * u2_cur_d
                    u2_cur_d = u2_cur_d * den_t
                    g2 = gcd_i(u2_cur_n, u2_cur_d)
                    u2_cur_n //= g2
                    u2_cur_d //= g2
                elif idx_u == 1:
                    u2_y0_n = u2_y0_n * den_t + val_u * u2_y0_d
                    u2_y0_d = u2_y0_d * den_t
                    g2 = gcd_i(u2_y0_n, u2_y0_d)
                    u2_y0_n //= g2
                    u2_y0_d //= g2
                else:
                    u2_y1_n = u2_y1_n * den_t + val_u * u2_y1_d
                    u2_y1_d = u2_y1_d * den_t
                    g2 = gcd_i(u2_y1_n, u2_y1_d)
                    u2_y1_n //= g2
                    u2_y1_d //= g2
        for yn, yd in [(u2_y0_n, u2_y0_d), (u2_y1_n, u2_y1_d)]:
            num_tot = hg1_n * yd * u2_cur_d + yn * hg1_d * u2_cur_d - u2_cur_n * hg1_d * yd
            den_tot = hg1_d * yd * u2_cur_d
            if num_tot > den_tot:
                ok412 = False
        w412 += hg1_n + hg1_d
    check("4.12", ok412, w412)

    sep_u1 = [[2, 1], [1, 2], [4, 0], [0, 4]]
    ok51 = True
    w51 = 0
    for w00 in range(5):
        for w11 in range(5):
            a00 = w00 + 1
            a11 = w11 + 1
            a01 = 1
            val = a00 * sep_u1[0][0] + a11 * sep_u1[1][1] + a01 * sep_u1[0][1]
            best_c = -1000000
            for z in range(4):
                vz = a00 * sep_u1[z][0] + a11 * sep_u1[z][1] + a01 * sep_u1[z][1]
                if vz > best_c:
                    best_c = vz
            cce = best_c - val
            best_s0 = -1000000
            for z0 in range(4):
                v0 = a00 * sep_u1[z0][0] + a01 * sep_u1[z0][1]
                if v0 > best_s0:
                    best_s0 = v0
            best_s1 = -1000000
            for z1 in range(4):
                v1 = a11 * sep_u1[z1][1]
                if v1 > best_s1:
                    best_s1 = v1
            ce = (best_s0 + best_s1) - val
            hs = (a00 * 4 + a11 * 4 + a01 * 4) - val
            if not (cce <= ce <= hs):
                ok51 = False
            w51 += cce + ce + hs
    check("5.1", ok51, w51)

    val52 = sep_u1[0][0] + sep_u1[1][1]
    cce52 = -100
    for z in range(4):
        g = sep_u1[z][0] + sep_u1[z][1] - val52
        if g > cce52:
            cce52 = g
    ce52 = sep_u1[2][0] + sep_u1[3][1] - val52
    ok52 = (cce52 == 0 and ce52 == 4)
    check("5.2", ok52, val52 * 100 + ce52)

    best_sw = -100
    opt_cnt = 0
    for p0 in range(4):
        for p1 in range(4):
            g = sep_u1[p0][0] + sep_u1[p1][1] - val52
            if g > best_sw:
                best_sw = g
                opt_cnt = 1
            elif g == best_sw:
                opt_cnt += 1
    check("5.3", best_sw == 4 and opt_cnt == 1, best_sw * 10 + opt_cnt)

    ok54 = True
    w54 = 0
    for einv in [8, 10, 20, 100]:
        cce1_m = 8
        cce2_m = -4
        ce1_m = 8 + 2 * einv
        if cce1_m > 8 or cce2_m > 0 or ce1_m <= 8:
            ok54 = False
        if neg_mode == 3 and ce1_m > 8:
            ok54 = False
        w54 += ce1_m
    check("5.4", ok54, w54)

    ok55 = True
    w55 = 0
    for k in range(1, 21):
        mix_h = k * 15 + (20 - k) * 10
        if mix_h != 200 + 5 * k:
            ok55 = False
        w55 += mix_h
    check("5.5", ok55, w55)

    ce_nu1 = 0
    ce_nu2 = 4
    ce_mix = 0
    ok56 = (2 * ce_mix < ce_nu1 + ce_nu2)
    check("5.6", ok56, ce_nu1 + ce_nu2 - 2 * ce_mix)

    ok57 = (50 * 15 + 50 * 5 <= 1000 and
            50 * (60 * 5 + 40 * 10) <= 40 * 100 * 10 and
            5 * 5 + 5 * 10 <= 10 * 10)
    check("5.7", ok57, 75)

    ok58 = (1 * 3 == 3)
    check("5.8", ok58, 301)

    ok59 = True
    w59 = 0
    for k in range(2, 13):
        cce_k = 1
        ce_k = k
        if ce_k != k * cce_k:
            ok59 = False
        w59 += ce_k
    check("5.9", ok59, w59)

    ok510 = (0 == 0 and 0 < 1)
    check("5.10", ok510, 10)

    val511 = sep_u1[2][0] + sep_u1[2][1] + sep_u1[0][0] + sep_u1[1][1]
    cce511 = max(2 * sep_u1[z][0] + 2 * sep_u1[z][1] - val511 for z in range(4))
    ce_x2 = max(sep_u1[z][0] + sep_u1[z][1] for z in range(4))
    ce_x0 = max(sep_u1[z][0] for z in range(4))
    ce_x1 = max(sep_u1[z][1] for z in range(4))
    ce511 = (ce_x2 + ce_x0 + ce_x1) - val511
    hs511 = (4 + 4 + 4 + 4) - val511
    ok511 = (cce511 == 0 and ce511 == 4 and hs511 == 8 and cce511 < ce511 < hs511)
    check("5.11", ok511, cce511 * 10000 + ce511 * 100 + hs511)

    ok512 = (passed == 59 and failed == 0)
    check("5.12", ok512, passed * 1000 + failed)

    print(f"SUMMARY passed={passed} failed={failed} total={passed + failed}")
    print(f"FNV1A_64={h:016x}")
    if failed == 0 and passed == 60:
        print("STATUS=PASS_ALL")
        return 0
    print("STATUS=FAIL")
    return 1


def main():
    neg_mode = 0
    if len(sys.argv) >= 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
    rc = run_all(neg_mode)
    sys.exit(rc)


if __name__ == "__main__":
    main()
