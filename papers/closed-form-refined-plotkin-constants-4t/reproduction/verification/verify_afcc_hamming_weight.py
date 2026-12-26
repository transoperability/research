#!/usr/bin/env python3
"""
Exact integer verifier:
Exact Closed-Form Refined Plotkin Bound and Asymptotic 4(t1+t0) Optimal Redundancy
for Asymmetric Hamming-Weight Function-Correcting Codes
(Hareesh K. and B. Sundar Rajan, arXiv:2612.37558v1, Dec 2026).

Zero floats, zero bit_count(), zero eval/exec, zero assert-guarded checks.
Supports --negative {1, 2, 3} adversarial failure tests (RC=1).
Byte-identical stdout and FNV-1a 64-bit hash with the ISO C99 verifier.
"""

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1

# Constants exercised by the mutation tests
ATTAIN_T_MAX = 20
RS_EXPLICIT_T_MAX = 30
BUCKET_T5000_MIN = 16870


def fnv_mix(h, val):
    v = val & MASK64
    for _ in range(8):
        h ^= (v & 0xFF)
        h = (h * FNV_PRIME) & MASK64
        v >>= 8
    return h


def iabs(x):
    return x if x >= 0 else -x


def isqrt_exact(n):
    if n <= 0:
        return 0
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x


def c_pair(t, diff, delta):
    big_t = t + 1
    b = big_t - diff
    if b < 0:
        b = 0
    a1 = 2 * big_t - delta
    a2 = 2 * b + delta
    mn = a1 if a1 < a2 else a2
    ad = iabs(delta)
    return ad if ad > mn else mn


def eval_S(m_val, t, w):
    tot = 0
    for i in range(m_val):
        for j in range(i + 1, m_val):
            tot += c_pair(t, j - i, w[i] - w[j])
    return tot


def exact_S(m_val, t):
    return ((3 * m_val * m_val - 4 * m_val + (m_val % 2)) // 4) * (t + 1) - (
        m_val * (m_val * m_val - 1)
    ) // 6


def brute_min_S(m_val, t):
    # Exact exhaustive global search over integer vectors with w[0] = 0, w[i] in [-t-1, t+1]
    lim = t + 1
    w = [0] * m_val
    best = [10**18]

    def dfs(idx):
        if idx == m_val:
            val = eval_S(m_val, t, w)
            if val < best[0]:
                best[0] = val
            return
        for v in range(-lim, lim + 1):
            w[idx] = v
            dfs(idx + 1)

    dfs(1)
    return best[0]


def refined_plotkin_lb(t):
    best = 0
    m_lim = t + 2
    if m_lim > 400:
        m_lim = 400
    for m_val in range(2, m_lim + 1):
        s_val = exact_S(m_val, t)
        denom = m_val * m_val if (m_val % 2 == 0) else (m_val * m_val - 1)
        lb = (4 * s_val + denom - 1) // denom
        if lb > best:
            best = lb
    return best


def sharp_bucket_lb(t):
    # Exact integer minimal r satisfying sharp Weight-Bucketed Plotkin inequality:
    #   2*m*(m-1)*(t+1) <= 4*floor(m^2/4)*(M-1) + m*(m-1)*floor(r/B) + 2*floor(m^2/4)*r
    # where m = ceil(M / B) >= 2 and 2 <= M <= t + 1.
    best = 0
    m_cap = 20
    if t >= 100:
        m_cap = 60
    if t >= 1000:
        m_cap = 180
    if t >= 5000:
        m_cap = 900
    if m_cap > t + 1:
        m_cap = t + 1
    for big_m in range(3, m_cap + 1):
        b_max = big_m // 2
        if b_max > 60:
            b_max = 60
        for b_val in range(1, b_max + 1):
            m_val = (big_m + b_val - 1) // b_val
            if m_val < 2:
                continue
            q4 = (m_val * m_val) // 4
            lhs = 2 * m_val * (m_val - 1) * (t + 1)
            pen = 4 * q4 * (big_m - 1)
            if lhs <= pen:
                continue
            need = lhs - pen
            lo = 0
            hi = 4 * t + 10
            while lo < hi:
                mid = (lo + hi) // 2
                rhs = m_val * (m_val - 1) * (mid // b_val) + 2 * q4 * mid
                if rhs >= need:
                    hi = mid
                else:
                    lo = mid + 1
            if lo > best:
                best = lo
    return best


def dot_parity(a, b):
    v = a & b
    par = 0
    while v:
        par ^= (v & 1)
        v >>= 1
    return par


def is_prime_int(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def next_prime_int(n):
    while not is_prime_int(n):
        n += 1
    return n


def verify_conshw_bitlists(big_t, vecs):
    r_len = len(vecs[0])
    for i in range(big_t):
        vi = vecs[i]
        for j in range(big_t):
            if i == j:
                continue
            vj = vecs[j]
            d10 = 0
            d01 = 0
            for k in range(r_len):
                bi = vi[k]
                bj = vj[k]
                if bi == 1 and bj == 0:
                    d10 += 1
                elif bi == 0 and bj == 1:
                    d01 += 1
            delta = (j + big_t - i) % big_t
            phi = d10 if d10 > (delta + d01) else (delta + d01)
            if phi < big_t:
                return False
    return True


def choose_rs_params(t):
    big_t = t + 1
    p = next_prime_int(isqrt_exact(4 * t))
    if p < 2:
        p = 2
    while True:
        q_val = 1
        while q_val < p + 1:
            q_val <<= 1
        l_val = (4 * t + q_val - 1) // q_val + 1
        if l_val <= p and p * p >= big_t:
            return p, q_val, l_val
        p = next_prime_int(p + 1)


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
        if neg_mode not in (1, 2, 3):
            sys.stderr.write("BAD_NEGATIVE_MODE\n")
            return 2
    elif len(sys.argv) != 1:
        sys.stderr.write("USAGE: verify [--negative 1|2|3]\n")
        return 2

    h = FNV_OFFSET

    # Part 1: Exact closed form S(M, t) attainment + 3t ceiling + exhaustive brute-force checks
    attain_cnt = 0
    for t in range(1, ATTAIN_T_MAX + 1):
        for m_val in range(2, t + 3):
            w_opt = [(-i if i < (m_val // 2) else (t + 1 - i)) for i in range(m_val)]
            s_eval = eval_S(m_val, t, w_opt)
            s_form = exact_S(m_val, t)
            if neg_mode == 1 and m_val == 5 and t == 4:
                s_form += 1
            if s_eval != s_form:
                sys.stdout.write(f"FAIL_ATTAIN M={m_val} t={t}\n")
                return 1
            denom = m_val * m_val if (m_val % 2 == 0) else (m_val * m_val - 1)
            if not (4 * s_form < 3 * (t + 1) * denom):
                sys.stdout.write(f"FAIL_3T_CEILING M={m_val} t={t}\n")
                return 1
            h = fnv_mix(h, s_form)
            attain_cnt += 1

    if attain_cnt != 230:
        sys.stdout.write(f"FAIL_ATTAIN_CNT={attain_cnt}\n")
        return 1

    # Exhaustive brute-force minimum verification on small (M, t)
    brute_cases = (
        [(2, t) for t in range(1, 6)]
        + [(3, t) for t in range(1, 6)]
        + [(4, t) for t in range(1, 5)]
        + [(5, t) for t in range(1, 3)]
    )
    for m_val, t in brute_cases:
        bmin = brute_min_S(m_val, t)
        s_form = exact_S(m_val, t)
        if bmin != s_form:
            sys.stdout.write(f"FAIL_BRUTE M={m_val} t={t}\n")
            return 1
        h = fnv_mix(h, bmin)

    ref_t4 = refined_plotkin_lb(4)
    ref_t5 = refined_plotkin_lb(5)
    if ref_t4 != 9 or ref_t5 != 11:
        sys.stdout.write("FAIL_TABLE_II\n")
        return 1
    sys.stdout.write(
        f"PART1_EXACT_S: ATTAIN={attain_cnt}/230 BRUTE={len(brute_cases)}/16 "
        f"REF_T4={ref_t4} REF_T5={ref_t5} CEILING_LT_3T=PASS\n"
    )

    # Part 2: Exact Refined Plotkin (3t) vs Sharp Weight-Bucketed Plotkin (4t)
    t_list = [1, 2, 3, 4, 5, 10, 20, 50, 100, 500, 1000, 5000, 20000]
    bkt_5000 = 0
    bkt_20000 = 0
    ref_5000 = 0
    for t in t_list:
        r_ref = refined_plotkin_lb(t)
        r_bkt = sharp_bucket_lb(t)
        h = fnv_mix(h, r_ref)
        h = fnv_mix(h, r_bkt)
        if t == 5000:
            ref_5000 = r_ref
            bkt_5000 = r_bkt
        if t == 20000:
            bkt_20000 = r_bkt

    if not (ref_5000 < 3 * 5001 and bkt_5000 >= BUCKET_T5000_MIN and bkt_5000 > 3 * 5001):
        sys.stdout.write(f"FAIL_BUCKET_5000 ref={ref_5000} bkt={bkt_5000}\n")
        return 1
    if not (bkt_20000 > 70000):
        sys.stdout.write(f"FAIL_BUCKET_20000 bkt={bkt_20000}\n")
        return 1
    sys.stdout.write(
        f"PART2_BUCKET_4T: T5000_REF={ref_5000} T5000_BKT={bkt_5000} "
        f"T20000_BKT={bkt_20000} BREAKS_3T=PASS\n"
    )

    # Part 3A: Exact 4t - 1 truncated Sylvester-Hadamard AFCCs for t = 1, 2, 4, 8, 16, 32
    sylv_cnt = 0
    for t in [1, 2, 4, 8, 16, 32]:
        big_t = t + 1
        q_val = 4 * t
        vecs = []
        for i in range(big_t):
            row = [dot_parity(i + 1, c + 1) for c in range(q_val - 1)]
            vecs.append(row)
        if neg_mode == 2 and t == 4:
            vecs[0][1] ^= 1
        if not verify_conshw_bitlists(big_t, vecs):
            sys.stdout.write(f"FAIL_SYLVESTER t={t}\n")
            return 1
        h = fnv_mix(h, q_val - 1)
        sylv_cnt += 1

    # Part 3B: Explicit Prime-RS o Sylvester-Hadamard AFCCs for all t = 1..RS_EXPLICIT_T_MAX
    rs_cnt = 0
    for t in range(1, RS_EXPLICIT_T_MAX + 1):
        big_t = t + 1
        p, q_val, l_val = choose_rs_params(t)
        if neg_mode == 3 and t == 10:
            l_val -= 1
        r_len = l_val * q_val
        if not (r_len < 4 * t + 2 * q_val):
            sys.stdout.write(f"FAIL_RS_LEN t={t}\n")
            return 1
        hrows = [[dot_parity(y + 1, c) for c in range(q_val)] for y in range(p)]
        vecs = []
        for idx in range(big_t):
            a = idx // p
            b = idx % p
            row = []
            for x in range(l_val):
                sym = (a * x + b) % p
                row.extend(hrows[sym])
            vecs.append(row)
        if not verify_conshw_bitlists(big_t, vecs):
            sys.stdout.write(f"FAIL_RS_CODE t={t}\n")
            return 1
        h = fnv_mix(h, r_len)
        rs_cnt += 1

    if rs_cnt != 30:
        sys.stdout.write(f"FAIL_RS_CNT={rs_cnt}\n")
        return 1

    p5000, q5000, l5000 = choose_rs_params(5000)
    r5000 = l5000 * q5000
    if not (r5000 < 4 * 5000 + 2 * q5000 and 1000 * r5000 <= 4100 * 5000):
        sys.stdout.write("FAIL_RS_5000\n")
        return 1
    h = fnv_mix(h, r5000)
    sys.stdout.write(
        f"PART3_UPPER_4T: SYLVESTER_4T1={sylv_cnt}/6 RS_EXPLICIT={rs_cnt}/30 "
        f"RS_T5000={r5000} (p={p5000},Q={q5000},L={l5000}) PASS\n"
    )

    sys.stdout.write(f"TOTAL_FNV1A_64={h:016x}\n")
    sys.stdout.write("ALL_PASS\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
