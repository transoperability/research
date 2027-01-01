#!/usr/bin/env python3
"""
Exact Integer Pure-Python Verifier — LCP-LCD Quadratic Horizon & Theorem 4 Regimes
Target: Ting Zheng (arXiv:2612.40561v1, cs.IT, Dec 2026)
"Exact Distance Gaps Between Binary Linear Complementary Pairs and LCD Codes"

Zero external imports (only sys), zero floats, zero random, zero bit_count(),
exact integer / GF(2) arithmetic.
"""
import sys


def popcount(x):
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


def rho(j):
    if j <= 0:
        return 0
    return (j + 3) // 4 + (1 if (j % 8 == 4) else 0)


def tau(ell):
    if ell <= 0:
        return 0
    t = 0
    while 2 * t - popcount(t) < ell:
        t += 1
    return t


def sum_j_plus_1(t):
    s = 0
    j = 0
    while t:
        if t & 1:
            s += j + 1
        t >>= 1
        j += 1
    return s


def gf2_rank_matrix(mat):
    k = len(mat)
    m = [row[:] for row in mat]
    r = 0
    for c in range(k):
        piv = -1
        for i in range(r, k):
            if m[i][c] & 1:
                piv = i
                break
        if piv < 0:
            continue
        m[r], m[piv] = m[piv], m[r]
        for i in range(k):
            if i != r and (m[i][c] & 1):
                for j in range(k):
                    m[i][j] ^= m[r][j]
        r += 1
    return r


def gram_from_cols(cols, k):
    M = [[0] * k for _ in range(k)]
    for v in cols:
        for i in range(k):
            if (v >> i) & 1:
                for j in range(k):
                    if (v >> j) & 1:
                        M[i][j] ^= 1
    return M


def is_self_inverse(M):
    k = len(M)
    for i in range(k):
        for j in range(k):
            acc = 0
            for t in range(k):
                acc ^= M[i][t] & M[t][j]
            if acc != (1 if i == j else 0):
                return 0
    return 1


def walsh_weights(cols, k):
    N = 1 << k
    F = [0] * N
    for v in cols:
        F[v] += 1
    n = len(cols)
    step = 1
    while step < N:
        i = 0
        while i < N:
            for j in range(step):
                u = F[i + j]
                v = F[i + j + step]
                F[i + j] = u + v
                F[i + j + step] = u - v
            i += step << 1
        step <<= 1
    min_w = n + 1
    max_w = -1
    for x in range(1, N):
        w = (n - F[x]) // 2
        if w < min_w:
            min_w = w
        if w > max_w:
            max_w = w
    return min_w, max_w


def max_loss_exact(del_cols, ins_cols, p):
    N = 1 << p
    best = -(1 << 30)
    for x in range(1, N):
        L = 0
        for v in del_cols:
            if popcount(x & v) & 1:
                L += 1
        for v in ins_cols:
            if popcount(x & v) & 1:
                L -= 1
        if L > best:
            best = L
    return best


def build_clique_cols(p):
    cols = []
    for i in range(p):
        cols.append(1 << i)
    for i in range(p):
        for j in range(i + 1, p):
            cols.append((1 << i) | (1 << j))
    return cols


def build_simplex_minus(k, del_cols, ins_cols):
    N = 1 << k
    cnt = [1] * N
    cnt[0] = 0
    for v in del_cols:
        if cnt[v] <= 0:
            raise RuntimeError("Invalid deletion")
        cnt[v] -= 1
    for v in ins_cols:
        cnt[v] += 1
    cols = []
    for v in range(1, N):
        for _ in range(cnt[v]):
            cols.append(v)
    return cols


def shift_cols(cols, offset):
    return [v << offset for v in cols]


def zheng_d_lcp(k, r):
    # Zheng Theorem 3: d_LCP(2^k - 2^r, k) = 2^{k-1} - 2^{r-1}
    return (1 << (k - 1)) - (1 << (r - 1))


# Zheng Lemma 2 base cases W(2, ell) and W(3, ell) using blocks A, D, N, P, U
_BASES_W2 = {
    -1: ([3], [1, 2]),     # P
    0: ([1], [2]),         # D (+) A
    1: ([1, 2], [3]),      # two deletions, one insertion
    2: ([1, 2], []),       # U = D^2
    3: ([1, 2, 3], []),    # N
}

_BASES_W3 = {
    -1: (shift_cols(_BASES_W2[0][0], 1), [1] + shift_cols(_BASES_W2[0][1], 1)),   # A (+) W(2,0)
    0: ([1] + shift_cols(_BASES_W2[-1][0], 1), shift_cols(_BASES_W2[-1][1], 1)),  # D (+) P
    1: ([1] + shift_cols(_BASES_W2[0][0], 1), shift_cols(_BASES_W2[0][1], 1)),    # D (+) W(2,0)
    2: (shift_cols(_BASES_W2[3][0], 1), [1] + shift_cols(_BASES_W2[3][1], 1)),    # A (+) N
    3: ([1] + shift_cols(_BASES_W2[2][0], 1), shift_cols(_BASES_W2[2][1], 1)),    # D (+) U
    4: ([1] + shift_cols(_BASES_W2[3][0], 1), shift_cols(_BASES_W2[3][1], 1)),    # D (+) N
}


def build_W(p, ell):
    if p == 2:
        return _BASES_W2[ell]
    if p == 3:
        return _BASES_W3[ell]
    lo2 = -((p - 2) // 2)
    hi2 = (3 * (p - 2)) // 2
    if lo2 <= ell - 3 <= hi2:
        d, i = build_W(p - 2, ell - 3)
        return ([1, 2, 3] + shift_cols(d, 2), shift_cols(i, 2))
    if lo2 <= ell + 1 <= hi2:
        d, i = build_W(p - 2, ell + 1)
        return ([3] + shift_cols(d, 2), [1, 2] + shift_cols(i, 2))
    raise RuntimeError(f"Unreachable W({p},{ell})")


def multi_block_consec(k):
    reach = {0: {0}}
    for p in range(2, k + 1, 2):
        s = set()
        for t in range(1, p // 2 + 1):
            prev = reach.get(p - 2 * t, set())
            de = t * (2 * t + 1)
            for e in prev:
                s.add(e + de)
        reach[p] = s
    ells = set()
    if k in reach:
        for e in reach[k]:
            ells.add(e)
    for p in range(0, k - 1, 2):
        rem = k - p
        lo = -(rem // 2)
        hi = (3 * rem) // 2
        for e in reach[p]:
            for ell0 in range(lo, hi + 1):
                ells.add(e + ell0)
    lo = -(k // 2)
    cur = lo
    while cur in ells:
        cur += 1
    return cur - 1, max(ells)


def main():
    neg = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg = int(sys.argv[2])
    elif len(sys.argv) != 1:
        sys.stderr.write("Usage: verify_lcp_lcd_bounds.py [--negative 1|2|3|4]\n")
        return 2

    # --- PART 1: Odd-Clique Zero-Waste Family E_t = K_{2t+1} & Even-Clique Mutant Contrast ---
    for t in [1, 2, 3, 4]:
        p = 2 * t
        cols = build_clique_cols(p)
        ell = len(cols)
        G = gram_from_cols(cols, p)
        rk = gf2_rank_matrix(G)
        sinv = is_self_inverse(G)
        _, max_l = walsh_weights(cols, p)
        cor1 = rho(p + 2 * ell)
        if ell != t * (2 * t + 1) or rk != p or sinv != 1 or max_l != t * (t + 1) or max_l != cor1:
            raise RuntimeError(f"E_{t} mismatch")
        print(f"P1_CLIQUE_ODD t={t} p={p} ell={ell} rk={rk}/{p} self_inv={sinv} max_loss={max_l} rho={cor1} PASS")

    for p in [3, 5, 7]:
        cols = build_clique_cols(p)
        ell = len(cols)
        G = gram_from_cols(cols, p)
        rk = gf2_rank_matrix(G)
        _, max_l = walsh_weights(cols, p)
        cor1 = rho(p + 2 * ell)
        if neg == 1 and p == 5:
            if rk != p:
                print(f"NEG1_REJECTED even_clique_K6_p5_rk={rk} lt_p={p}")
                return 1
        if rk != 1 or max_l != cor1:
            raise RuntimeError(f"Even clique p={p} mismatch")
        print(f"P1_CLIQUE_EVEN p={p} ell={ell} rk={rk}/{p} max_loss={max_l} rho={cor1} mutant_not_lcd=1 PASS")
    print("P1_SUMMARY odd_cliques=4 even_mutants=3 status=PASS")

    # --- PART 2: Quadratic Interval Coverage & LCP Exhaustive Check (k=6..27 + Table dims) ---
    for k in range(6, 28):
        zheng = (3 * k) // 2
        tmax = (2 * k - (k % 2) + 5) // 8
        u_single = 2 * tmax * (tmax - 1) + zheng
        # Interval coverage check
        covered = set()
        for t in range(0, tmax + 1):
            rem = k - 2 * t
            if rem < 2:
                raise RuntimeError(f"k-2t < 2 at k={k} t={t}")
            lo = t * (2 * t + 1) - (rem // 2)
            hi = t * (2 * t + 1) + (3 * rem) // 2
            for e in range(lo, hi + 1):
                covered.add(e)
        for ell in range(0, u_single + 1):
            if ell not in covered:
                raise RuntimeError(f"Uncovered ell={ell} at k={k}")
            tval = tau(ell)
            sjp1 = sum_j_plus_1(tval)
            if sjp1 > k or tval >= (1 << (k - 1)) or ell >= (1 << (k - 1)) - 1:
                raise RuntimeError(f"LCP check fail k={k} ell={ell}")
    print("P2_EXHAUSTIVE k_range=6..27 interval_cover=PASS lcp_all=PASS")

    ks = [6, 8, 9, 10, 12, 14, 16, 20, 24, 30]
    for k in ks:
        zheng = (3 * k) // 2
        tmax = (2 * k - (k % 2) + 5) // 8
        u_single = 2 * tmax * (tmax - 1) + zheng
        u_multi, l_max = multi_block_consec(k)
        max_sjp1 = 0
        for ell in range(0, u_single + 1):
            tval = tau(ell)
            sjp1 = sum_j_plus_1(tval)
            if sjp1 > max_sjp1:
                max_sjp1 = sjp1
            if sjp1 > k or ell >= (1 << (k - 1)) - 1:
                raise RuntimeError(f"LCP check fail k={k} ell={ell}")
        if u_single < zheng + 4 or u_multi < u_single:
            raise RuntimeError(f"Quadratic interval fail k={k}")
        print(f"P2_QUAD k={k} zheng={zheng} tmax={tmax} u_single={u_single} u_multi={u_multi} l_max={l_max} lcp_max_dim={max_sjp1} PASS")
    print(f"P2_SUMMARY dims={len(ks)} exhaustive_6_27=22 status=PASS")

    # --- PART 3: Explicit Optimal LCD Codes Closing Zheng Theorem 4 Cases ---
    del_q5 = [1, 2, 3, 4, 5, 6, 7, 8, 16, 24]
    ins_q5 = [1, 2, 4]
    cols_24 = build_simplex_minus(5, del_q5, ins_q5)
    G_24 = gram_from_cols(cols_24, 5)
    rk_24 = gf2_rank_matrix(G_24)
    d_24, _ = walsh_weights(cols_24, 5)
    dlcp_24 = zheng_d_lcp(5, 3)
    delta_24 = dlcp_24 - d_24
    if len(cols_24) != 24 or rk_24 != 5 or d_24 != 11 or delta_24 != rho(5 - 2):
        raise RuntimeError("LCD_24_5_11 fail")
    print(f"P3_CODE name=LCD_24_5_11 n={len(cols_24)} k=5 r=3 rk={rk_24}/5 d_lcd={d_24} d_lcp={dlcp_24} delta={delta_24} rho_km2={rho(3)} PASS")

    del_240 = build_clique_cols(4) + shift_cols([1, 2, 3], 4) + [1 << 6, 1 << 7]
    cols_240 = build_simplex_minus(8, del_240, [])
    G_240 = gram_from_cols(cols_240, 8)
    rk_240 = gf2_rank_matrix(G_240)
    d_240, _ = walsh_weights(cols_240, 8)
    dlcp_240 = zheng_d_lcp(8, 4)
    delta_240 = dlcp_240 - d_240
    if len(cols_240) != 240 or rk_240 != 8 or d_240 != 118 or delta_240 != rho(8 - 2):
        raise RuntimeError("LCD_240_8_118 fail")
    print(f"P3_CODE name=LCD_240_8_118 n={len(cols_240)} k=8 r=4 rk={rk_240}/8 d_lcd={d_240} d_lcp={dlcp_240} delta={delta_240} rho_km2={rho(6)} PASS")

    del_496 = build_clique_cols(4) + shift_cols([1, 2, 3], 4) + shift_cols([1, 2, 3], 6)
    ins_496 = [1 << 8]
    cols_496 = build_simplex_minus(9, del_496, ins_496)
    G_496 = gram_from_cols(cols_496, 9)
    rk_496 = gf2_rank_matrix(G_496)
    d_496, _ = walsh_weights(cols_496, 9)
    dlcp_496 = zheng_d_lcp(9, 4)
    delta_496 = dlcp_496 - d_496
    if neg == 2:
        if rk_496 == 9 and delta_496 == 2:
            print(f"NEG2_REJECTED lcd_496_9_246_delta={delta_496} refutes_false_claim_delta=3")
            return 1
    if len(cols_496) != 496 or rk_496 != 9 or d_496 != 246 or delta_496 != rho(9 - 2):
        raise RuntimeError("LCD_496_9_246 fail")
    print(f"P3_CODE name=LCD_496_9_246 n={len(cols_496)} k=9 r=4 rk={rk_496}/9 d_lcd={d_496} d_lcp={dlcp_496} delta={delta_496} rho_km2={rho(7)} PASS")

    del_992 = build_clique_cols(6) + shift_cols(build_clique_cols(4), 6)
    cols_992 = build_simplex_minus(10, del_992, [])
    if neg == 4:
        cols_mut = cols_992 + [1 << 6, 1 << 7, (1 << 6) | (1 << 7)]
        rk_mut = gf2_rank_matrix(gram_from_cols(cols_mut, 10))
        if rk_mut < 10:
            print(f"NEG4_REJECTED lcd_992_mutant_rk={rk_mut} lt_10")
            return 1
        raise RuntimeError("NEG4 did not break rank")
    G_992 = gram_from_cols(cols_992, 10)
    rk_992 = gf2_rank_matrix(G_992)
    d_992, _ = walsh_weights(cols_992, 10)
    dlcp_992 = zheng_d_lcp(10, 5)
    delta_992 = dlcp_992 - d_992
    if len(cols_992) != 992 or rk_992 != 10 or d_992 != 494 or delta_992 != rho(10 - 2):
        raise RuntimeError("LCD_992_10_494 fail")
    print(f"P3_CODE name=LCD_992_10_494 n={len(cols_992)} k=10 r=5 rk={rk_992}/10 d_lcd={d_992} d_lcp={dlcp_992} delta={delta_992} rho_km2={rho(8)} PASS")
    print("P3_SUMMARY codes=4 status=PASS")

    # --- PART 4: Complement-of-SPC Family S_{2t} \ C_{2t+1} (Exact t=2,3,4 & First Divergence t=5) ---
    for t in [2, 3, 4, 5]:
        p = 2 * t
        N = 1 << p
        spc = set([1 << i for i in range(p)] + [N - 1])
        cols = [v for v in range(1, N) if v not in spc]
        ell = len(cols)
        G = gram_from_cols(cols, p)
        rk = gf2_rank_matrix(G)
        sinv = is_self_inverse(G)
        _, max_l = walsh_weights(cols, p)
        cor1 = rho(p + 2 * ell)
        diff = max_l - cor1
        if neg == 3 and t == 5:
            if diff > 0:
                print(f"NEG3_REJECTED spc_comp_t5_loss={max_l} gt_rho={cor1} diff={diff}")
                return 1
        expected_diff = 0 if t <= 4 else 1
        if ell != N - p - 2 or rk != p or sinv != 1 or max_l != (1 << (p - 1)) - 2 or diff != expected_diff:
            raise RuntimeError(f"SPC comp t={t} mismatch")
        regime = "EXACT_ZERO_WASTE" if diff == 0 else "FIRST_DIVERGENCE"
        print(f"P4_SPC t={t} p={p} ell={ell} rk={rk}/{p} self_inv={sinv} max_loss={max_l} rho={cor1} diff={diff} regime={regime} PASS")
    print("P4_SUMMARY spc_cases=4 exact=3 first_div_t=5 status=PASS")

    # --- PART 5: Explicit Direct-Sum E_t (+) W(k-2t, ell') Gate for k=6..14 ---
    ds_pairs = 0
    for k in range(6, 15):
        tmax = (2 * k - (k % 2) + 5) // 8
        u_single = 2 * tmax * (tmax - 1) + (3 * k) // 2
        for ell in range(0, u_single + 1):
            found = False
            for t in range(0, tmax + 1):
                rem = k - 2 * t
                ell_p = ell - t * (2 * t + 1)
                if -(rem // 2) <= ell_p <= (3 * rem) // 2:
                    et = build_clique_cols(2 * t) if t > 0 else []
                    dw, iw = build_W(rem, ell_p)
                    dels = et + shift_cols(dw, 2 * t)
                    inss = shift_cols(iw, 2 * t)
                    if len(dels) != len(set(dels)) or (0 in dels):
                        raise RuntimeError(f"Duplicate/zero deletion at k={k} ell={ell}")
                    if len(dels) - len(inss) != ell:
                        raise RuntimeError(f"Deficit mismatch at k={k} ell={ell}")
                    rk = gf2_rank_matrix(gram_from_cols(dels + inss, k))
                    if rk != k:
                        raise RuntimeError(f"Rank fail at k={k} ell={ell}: rk={rk}")
                    et_loss = t * (t + 1)
                    if rem <= 10:
                        w_loss = max_loss_exact(dw, iw, rem)
                        if et_loss + w_loss > rho(k + 2 * ell):
                            raise RuntimeError(f"Loss fail at k={k} ell={ell}")
                    ds_pairs += 1
                    found = True
                    break
            if not found:
                raise RuntimeError(f"Unreachable k={k} ell={ell}")
    print(f"P5_DIRECT_SUM k_range=6..14 pairs={ds_pairs} status=PASS")
    print("ALL_5_PARTS_VERIFIED PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
