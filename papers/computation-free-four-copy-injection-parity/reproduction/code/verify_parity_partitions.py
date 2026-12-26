#!/usr/bin/env python3
"""
Integer-only Python verifier for the four-copy map Psi (arXiv:2611.38934v1,
Conjecture 10.3 first part, Remark 10.4):
  1. p(m) > 4 * q_od^{eu,(A)}(2m)                checked for m = 1..60 by exact DP
  2. q_eu^{od,(A)}(2m) > 5 * q_od^{eu,(A)}(2m)   checked for 2m <= 120 by exact DP
Exhaustive check of Psi_1..Psi_4 : Q_od^{eu,(A)}(2m) -> P(m) minus {(m)} and its
left inverse decode for m <= 22, and of the staircase transfer of Theorem 1.7
into Q_eu^{od,(A)}(2m) minus the partitions into even parts.
"""
import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_mix(h, val):
    v = val & MASK64
    for _ in range(8):
        h ^= (v & 255)
        h = (h * FNV_PRIME) & MASK64
        v >>= 8
    return h


def is_desc_ge(xs, low):
    for i in range(len(xs)):
        if xs[i] < low:
            return False
        if i > 0 and xs[i - 1] < xs[i]:
            return False
    return True


def is_strict_desc_range(xs, lo, hi):
    for i in range(len(xs)):
        if xs[i] < lo or xs[i] > hi:
            return False
        if i > 0 and xs[i - 1] <= xs[i]:
            return False
    return True


def mid1(S):
    r = (len(S) + 1) // 2
    out = []
    for i in range(0, 2 * r - 2, 2):
        out.append(S[i] + 1)
        out.append(S[i + 1])
    out.append(S[-1] + 1)
    return tuple(out)


def mid2(S):
    r = (len(S) + 1) // 2
    out = [S[0] - 1, S[1]]
    for i in range(2, 2 * r - 2, 2):
        out.append(S[i] + 1)
        out.append(S[i + 1])
    out.append(S[-1] + 1)
    out.append(2)
    return tuple(out)


def mid3(S):
    r = (len(S) + 1) // 2
    if S[0] - S[1] <= 2:
        out = [S[0], S[1] + 1]
        for i in range(2, 2 * r - 2, 2):
            out.append(S[i] + 1)
            out.append(S[i + 1])
        out.append(S[-1] + 1)
        return tuple(out)
    if S[-1] <= 2:
        out = [S[0] - 3, S[1]]
        for i in range(2, 2 * r - 2, 2):
            out.append(S[i] + 1)
            out.append(S[i + 1])
        out.append(S[-1] + 1)
        out.append(2)
        out.append(2)
        return tuple(out)
    out = [S[0] - 2, S[1]]
    for i in range(2, 2 * r - 2, 2):
        out.append(S[i] + 1)
        out.append(S[i + 1])
    out.append(S[-1] + 1)
    out.append(3)
    return tuple(out)


def mid4(S, k):
    r = (len(S) + 1) // 2
    if r >= 3:
        if S[2] - S[3] <= 2:
            out = [S[0] - 1, S[1], S[2], S[3] + 1]
            for i in range(4, 2 * r - 2, 2):
                out.append(S[i] + 1)
                out.append(S[i + 1])
            out.append(S[-1] + 1)
            out.append(2)
            return tuple(out)
        if S[-1] <= 2:
            out = [S[0] - 1, S[1], S[2] - 3, S[3]]
            for i in range(4, 2 * r - 2, 2):
                out.append(S[i] + 1)
                out.append(S[i + 1])
            out.append(S[-1] + 1)
            out.append(2)
            out.append(2)
            out.append(2)
            return tuple(out)
        out = [S[0] - 1, S[1], S[2] - 1, S[3]]
        for i in range(4, 2 * r - 2, 2):
            out.append(S[i] + 1)
            out.append(S[i + 1])
        out.append(S[-1] + 1)
        out.append(4)
        return tuple(out)
    a2, a3, a4 = S[0], S[1], S[2]
    if a4 == 1:
        return (a2 + 1, a3 + 2)
    if a4 == 2:
        if a2 - a3 >= 2:
            return (a2 - 2, a3, 3, 3)
        if a3 == 3:
            if k == 5:
                return (5, 4, 2)
            if k == 6:
                return (5, 2, 2, 2)
            if k == 7:
                return None
            return (8, 3)
        if a3 == 4:
            return (5, 4, 4)
        return (a3 - 2, a3 - 2, 3, 2, 2, 2)
    if a2 - a3 >= 3:
        return (a2 - 3, a3, a4 + 1, 4)
    if a2 - a3 == 2:
        if a4 >= 5:
            return (a3, a3 - 1, a4, 5)
        if a4 == 4:
            return (a3, a3 - 1, 3, 2, 2, 2)
        return (a3, a3 - 1, 2, 2, 2, 2)
    if a4 >= 4:
        return (a3, a3, a4, 3)
    return (a3 - 1, a3 - 1, 2, 2, 2, 2)


def encode(e, k, S, c):
    if len(S) == 1:
        a = S[0]
        if c == 1:
            return e + (a + 1,) + (1,) * k
        if c == 2:
            return e + (k, a + 1)
        if c == 3:
            return e + (k + 1,) + (1,) * a
        if a >= 2:
            return e + (a, 2) + (1,) * (k - 1)
        if k >= 3:
            return e + (k - 1, 2, 1)
        if len(e) == 0:
            return (1, 1, 1, 1)
        if e[-1] == 3:
            return e[:-1] + (2, 2, 2, 1)
        return e[:-1] + (e[-1] - 2, 2, 2, 2)
    if c == 1:
        o = mid1(S)
    elif c == 2:
        o = mid2(S)
    elif c == 3:
        o = mid3(S)
    else:
        o = mid4(S, k)
        if o is None:
            return e + (7, 7, 4)
    return e + o + (1,) * k


def decode_tail_odd(xs):
    out = []
    for i in range(0, len(xs) - 1, 2):
        out.append(xs[i] - 1)
        out.append(xs[i + 1])
    out.append(xs[-1] - 1)
    return tuple(out)


def decode(pi):
    c1 = 0
    gt1 = []
    for x in pi:
        if x == 1:
            c1 += 1
        else:
            gt1.append(x)
    if c1 == 0:
        if len(gt1) < 2:
            return None
        if len(gt1) >= 3 and gt1[-2] == gt1[-3]:
            if gt1[-1] == 2 and gt1[-2] == 2 and gt1[-3] == 2 and len(gt1) >= 4:
                e = tuple(gt1[:-4] + [gt1[-4] + 2])
                return (e, 2, (1,), 4)
            if gt1[-1] == 4 and gt1[-2] == 7 and gt1[-3] == 7:
                e = tuple(gt1[:-3])
                return (e, 7, (4, 3, 2), 4)
            return None
        k = gt1[-2]
        a = gt1[-1] - 1
        e = tuple(gt1[:-2])
        return (e, k, (a,), 2)
    if c1 == 1:
        if len(gt1) == 0:
            return None
        if gt1[-1] >= 3:
            k = gt1[-1] - 1
            e = tuple(gt1[:-1])
            return (e, k, (1,), 3)
        if len(gt1) >= 3 and gt1[-1] == 2 and gt1[-2] == 2 and gt1[-3] == 2:
            e = tuple(gt1[:-3] + [3])
            return (e, 2, (1,), 4)
        if len(gt1) < 2:
            return None
        k = gt1[-2] + 1
        e = tuple(gt1[:-2])
        return (e, k, (1,), 4)
    if len(gt1) == 0:
        if c1 == 4:
            return ((), 2, (1,), 4)
        return None
    mid = []
    hi = []
    for x in gt1:
        if x <= c1:
            mid.append(x)
        else:
            hi.append(x)
    hi_t = tuple(hi)
    L = len(mid)
    if L == 0:
        k = hi_t[-1] - 1
        e = hi_t[:-1]
        return (e, k, (c1,), 3)
    if L == 1:
        return (hi_t, c1, (mid[0] - 1,), 1)
    if L == 2:
        if mid[1] == 2:
            return (hi_t, c1 + 1, (mid[0],), 4)
        if mid[1] == 3:
            return (hi_t, c1, (4, 3, 2), 4)
        return (hi_t, c1, (mid[0] - 1, mid[1] - 2, 1), 4)
    k = c1
    e = hi_t
    if L % 2 == 1:
        if L == 3 and mid[0] == 5 and mid[1] == 4 and mid[2] == 4:
            return (e, k, (5, 4, 2), 4)
        if L == 3 and k == 5 and mid[0] == 5 and mid[1] == 4 and mid[2] == 2:
            return (e, 5, (4, 3, 2), 4)
        if L >= 5 and mid[-1] == 2 and mid[-2] == 2 and mid[-3] <= 3:
            S = (mid[0] + 3, mid[1]) + decode_tail_odd(mid[2:-2])
            return (e, k, S, 3)
        if mid[0] - mid[1] <= 1:
            S = (mid[0], mid[1] - 1) + decode_tail_odd(mid[2:])
            return (e, k, S, 3)
        S = decode_tail_odd(mid)
        return (e, k, S, 1)
    if mid[-1] == 2:
        if L == 4 and k == 6 and mid[0] == 5 and mid[1] == 2 and mid[2] == 2 and mid[3] == 2:
            return (e, 6, (4, 3, 2), 4)
        if L == 6 and mid[3] == 2 and mid[4] == 2 and mid[5] == 2 and mid[2] <= 3:
            if mid[0] == mid[1]:
                if mid[2] == 3:
                    a3 = mid[0] + 2
                    return (e, k, (a3 + 1, a3, 2), 4)
                a3 = mid[0] + 1
                return (e, k, (a3 + 1, a3, 3), 4)
            a3 = mid[0]
            if mid[2] == 3:
                return (e, k, (a3 + 2, a3, 4), 4)
            return (e, k, (a3 + 2, a3, 3), 4)
        if L >= 8 and mid[-1] == 2 and mid[-2] == 2 and mid[-3] == 2 and mid[-4] <= 3:
            S = (mid[0] + 1, mid[1], mid[2] + 3, mid[3]) + decode_tail_odd(mid[4:-3])
            return (e, k, S, 4)
        if L >= 6 and mid[2] - mid[3] <= 1:
            S = (mid[0] + 1, mid[1], mid[2], mid[3] - 1) + decode_tail_odd(mid[4:-1])
            return (e, k, S, 4)
        S = (mid[0] + 1, mid[1]) + decode_tail_odd(mid[2:-1])
        return (e, k, S, 2)
    if mid[-1] == 3:
        if L == 4 and mid[2] == 3:
            return (e, k, (mid[0] + 2, mid[1], 2), 4)
        if L == 4 and mid[0] == mid[1]:
            return (e, k, (mid[0] + 1, mid[1], mid[2]), 4)
        S = (mid[0] + 2, mid[1]) + decode_tail_odd(mid[2:-1])
        return (e, k, S, 3)
    if mid[-1] == 4:
        if L == 4:
            return (e, k, (mid[0] + 3, mid[1], mid[2] - 1), 4)
        S = (mid[0] + 1, mid[1], mid[2] + 1, mid[3]) + decode_tail_odd(mid[4:-1])
        return (e, k, S, 4)
    if mid[-1] == 5 and L == 4:
        return (e, k, (mid[0] + 2, mid[0], mid[2]), 4)
    return None


def staircase_transfer(e, k, S):
    """Theorem 1.7 staircase transfer psi: Q_od^{eu,(A)}(2m) -> Q_eu^{od,(A)}(2m) \\ PureEven(2m)."""
    odd_parts = [2 * k + 1] + [2 * x + 1 for x in S]
    even_parts = [2 * x for x in e]
    if len(even_parts) == 0:
        return (tuple(odd_parts), ())
    a = len(even_parts)
    b = len(odd_parts)
    r = a if a < b else b
    up = []
    for i in range(r):
        s_i = 2 * (r - i) - 1
        up.append(even_parts[i] + s_i)
    for i in range(b - r):
        up.append(odd_parts[i])
    low = []
    for i in range(r, a):
        low.append(even_parts[i])
    for i in range(r):
        s_i = 2 * (r - i) - 1
        low.append(odd_parts[b - r + i] - s_i)
    return (tuple(up), tuple(low))


def staircase_inverse(up, low):
    if len(low) == 0:
        k = (up[0] - 1) // 2
        S = tuple((x - 1) // 2 for x in up[1:])
        return ((), k, S)
    a = len(low)
    b = len(up)
    r = a if a < b else b
    even_parts = []
    for i in range(r):
        s_i = 2 * (r - i) - 1
        even_parts.append(up[i] - s_i)
    for i in range(a - r):
        even_parts.append(low[i])
    odd_parts = []
    for i in range(r, b):
        odd_parts.append(up[i])
    for i in range(r):
        s_i = 2 * (r - i) - 1
        odd_parts.append(low[a - r + i] + s_i)
    e = tuple(x // 2 for x in even_parts)
    k = (odd_parts[0] - 1) // 2
    S = tuple((x - 1) // 2 for x in odd_parts[1:])
    return (e, k, S)


def compute_dp_tables(M):
    p = [0] * (M + 1)
    p[0] = 1
    for j in range(1, M + 1):
        for m in range(j, M + 1):
            p[m] += p[m - j]

    q_od_eu_A = [0] * (M + 1)
    for k in range(2, M + 1):
        dp0 = [0] * (2 * M + 1)
        dp1 = [0] * (2 * M + 1)
        dp0[0] = 1
        for odd in range(3, 2 * k, 2):
            for w in range(2 * M, odd - 1, -1):
                nv0 = dp0[w] + dp1[w - odd]
                nv1 = dp1[w] + dp0[w - odd]
                dp0[w] = nv0
                dp1[w] = nv1
        low = [0] * (M + 1)
        lim = 2 * M - (2 * k + 1)
        for w in range(0, lim + 1):
            if dp1[w]:
                low[(w + 2 * k + 1) // 2] += dp1[w]
        cur = low[:]
        for j in range(k + 1, M + 1):
            for m in range(j, M + 1):
                cur[m] += cur[m - j]
        for m in range(M + 1):
            q_od_eu_A[m] += cur[m]

    # q_eu^{od,(A)}(2m) = p(m) + q_od_pure(2m) + Q_eu^{od}_mixed(2m)
    q_eu_od = [p[m] for m in range(M + 1)]
    # Pure distinct odd parts >= 3 (even total sum 2m, non-empty)
    od_pure = [0] * (2 * M + 1)
    od_pure[0] = 1
    for odd in range(3, 2 * M + 1, 2):
        for w in range(2 * M, odd - 1, -1):
            od_pure[w] += od_pure[w - odd]
    for m in range(1, M + 1):
        q_eu_od[m] += od_pure[2 * m]
    # Mixed: max even part = 2b (b >= 1), even parts <= 2b unrestricted with 2b present,
    # odd parts >= 2b+1 distinct, non-empty, total sum 2m
    for b in range(1, M + 1):
        ev = [0] * (M + 1)
        ev[b] = 1
        for j in range(1, b + 1):
            for m in range(j, M + 1):
                ev[m] += ev[m - j]
        od = [0] * (2 * M + 1)
        od[0] = 1
        for odd in range(2 * b + 1, 2 * M + 1, 2):
            for w in range(2 * M, odd - 1, -1):
                od[w] += od[w - odd]
        od[0] = 0
        for a in range(b, M + 1):
            ea = ev[a]
            if ea:
                for u in range(1, M - a + 1):
                    ou = od[2 * u]
                    if ou:
                        q_eu_od[a + u] += ea * ou

    return p, q_od_eu_A, q_eu_od


def gen_q_od_eu_A_even(m):
    res = []

    def bt_e(rem_e, max_e, min_e, cur_e, k, S):
        if rem_e == 0:
            res.append((tuple(cur_e), k, S))
            return
        top = rem_e if rem_e < max_e else max_e
        for e_val in range(top, min_e - 1, -1):
            cur_e.append(e_val)
            bt_e(rem_e - e_val, e_val, min_e, cur_e, k, S)
            cur_e.pop()

    def bt_s(idx, cur, cur_sum, k):
        if len(cur) % 2 == 1:
            r = (len(cur) + 1) // 2
            rem = m - k - cur_sum - r
            if rem >= 0:
                S = tuple(reversed(cur))
                bt_e(rem, rem, k + 1, [], k, S)
        for nxt in range(idx, k):
            if k + cur_sum + nxt + 1 <= m:
                cur.append(nxt)
                bt_s(nxt + 1, cur, cur_sum + nxt, k)
                cur.pop()

    for k in range(2, m):
        bt_s(1, [], 0, k)
    return res


def run_verification(neg_mode):
    M_DP = 60
    M_EXH = 22
    p, q_od_eu_A, q_eu_od = compute_dp_tables(M_DP)

    h = FNV_OFFSET
    dp_min_margin_4 = 10 ** 18
    dp_min_margin_5 = 10 ** 18

    for m in range(1, M_DP + 1):
        gap4 = p[m] - 4 * q_od_eu_A[m]
        gap5 = q_eu_od[m] - 5 * q_od_eu_A[m]
        if neg_mode == 1 and m == 4:
            # Negative control 1: claim p(4) > 5 * q_od^{eu,(A)}(8) (false: 5 == 5)
            if not (p[m] > 5 * q_od_eu_A[m]):
                sys.stderr.write("NEG1_REJECTED: p(4)=5 is not > 5*q_od^eu_A(8)=5\n")
                return 1
        if neg_mode == 2 and m == 4:
            # Negative control 2: claim q_eu^{od,(A)}(8) > 6 * q_od^{eu,(A)}(8) (false: 6 == 6)
            if not (q_eu_od[m] > 6 * q_od_eu_A[m]):
                sys.stderr.write("NEG2_REJECTED: q_eu^od_A(8)=6 is not > 6*q_od^eu_A(8)=6\n")
                return 1
        if gap4 <= 0:
            sys.stderr.write("FAIL_GAP4\n")
            return 1
        if gap5 <= 0:
            sys.stderr.write("FAIL_GAP5\n")
            return 1
        if gap4 < dp_min_margin_4:
            dp_min_margin_4 = gap4
        if gap5 < dp_min_margin_5:
            dp_min_margin_5 = gap5
        h = fnv_mix(h, m)
        h = fnv_mix(h, p[m])
        h = fnv_mix(h, q_od_eu_A[m])
        h = fnv_mix(h, q_eu_od[m])

    total_dom = 0
    total_enc = 0
    total_stair = 0

    for m in range(1, M_EXH + 1):
        dom = gen_q_od_eu_A_even(m)
        if len(dom) != q_od_eu_A[m]:
            sys.stderr.write("FAIL_DOM_COUNT\n")
            return 1
        seen_enc = set()
        seen_stair = set()
        for e, k, S in dom:
            total_dom += 1
            if not (k >= 2 and len(S) % 2 == 1 and is_strict_desc_range(S, 1, k - 1) and is_desc_ge(e, k + 1)):
                sys.stderr.write("FAIL_DOM_VALID\n")
                return 1
            # Verify staircase transfer psi (Theorem 1.7)
            up, low = staircase_transfer(e, k, S)
            if len(up) == 0:
                sys.stderr.write("FAIL_STAIR_PURE_EVEN\n")
                return 1
            if sum(up) + sum(low) != 2 * m:
                sys.stderr.write("FAIL_STAIR_SUM\n")
                return 1
            for i in range(len(up)):
                if up[i] < 3 or up[i] % 2 != 1:
                    sys.stderr.write("FAIL_STAIR_UP_ODD\n")
                    return 1
                if i > 0 and up[i - 1] <= up[i]:
                    sys.stderr.write("FAIL_STAIR_UP_DIST\n")
                    return 1
            for i in range(len(low)):
                if low[i] < 2 or low[i] % 2 != 0:
                    sys.stderr.write("FAIL_STAIR_LOW_EVEN\n")
                    return 1
                if i > 0 and low[i - 1] < low[i]:
                    sys.stderr.write("FAIL_STAIR_LOW_DESC\n")
                    return 1
            if len(low) > 0 and up[-1] <= low[0]:
                sys.stderr.write("FAIL_STAIR_SEP\n")
                return 1
            if staircase_inverse(up, low) != (e, k, S):
                sys.stderr.write("FAIL_STAIR_INV\n")
                return 1
            if (up, low) in seen_stair:
                sys.stderr.write("FAIL_STAIR_COLLISION\n")
                return 1
            seen_stair.add((up, low))
            total_stair += 1

            # Verify 4-copy injection Psi_1..Psi_4 and deterministic left-inverse decode
            for c in (1, 2, 3, 4):
                pi = encode(e, k, S, c)
                if neg_mode == 3 and m == 18 and k == 7 and S == (4, 3, 2) and c == 4:
                    # Negative control 3: tamper k=7, S=(4,3,2), c=4 by using invalid (8,3) in A_7
                    pi = e + (8, 3) + (1,) * 7
                if neg_mode == 4 and m == 4 and k == 2 and S == (1,) and c == 4:
                    # Negative control 4: tamper c=4 at m=4 to hit excluded singleton (4,)
                    pi = (4,)
                if sum(pi) != m:
                    sys.stderr.write("FAIL_ENC_SUM\n")
                    return 1
                if not is_desc_ge(pi, 1):
                    sys.stderr.write("FAIL_ENC_DESC\n")
                    return 1
                if len(pi) < 2:
                    sys.stderr.write("FAIL_ENC_SINGLETON\n")
                    return 1
                dec = decode(pi)
                if dec != (e, k, S, c):
                    sys.stderr.write("FAIL_ENC_DECODE\n")
                    return 1
                if pi in seen_enc:
                    sys.stderr.write("FAIL_ENC_COLLISION\n")
                    return 1
                seen_enc.add(pi)
                total_enc += 1
        h = fnv_mix(h, len(seen_enc))
        h = fnv_mix(h, len(seen_stair))

    print("VERIFICATION=PASS")
    print("DP_MAX_M=%d" % M_DP)
    print("DP_MAX_N=%d" % (2 * M_DP))
    print("DP_P_60=%d" % p[60])
    print("DP_Q_OD_EU_A_120=%d" % q_od_eu_A[60])
    print("DP_Q_EU_OD_A_120=%d" % q_eu_od[60])
    print("DP_MIN_GAP_P_MINUS_4Q=%d" % dp_min_margin_4)
    print("DP_MIN_GAP_QEU_MINUS_5Q=%d" % dp_min_margin_5)
    print("EXH_MAX_M=%d" % M_EXH)
    print("EXH_MAX_N=%d" % (2 * M_EXH))
    print("EXH_TOTAL_DOM=%d" % total_dom)
    print("EXH_TOTAL_4COPY_ENCODINGS=%d" % total_enc)
    print("EXH_TOTAL_STAIRCASE=%d" % total_stair)
    print("FNV1A_64=%016x" % h)
    return 0


def main():
    neg_mode = 0
    if len(sys.argv) >= 2 and sys.argv[1] == "--negative":
        if len(sys.argv) < 3:
            sys.stderr.write("USAGE: --negative <1|2|3|4>\n")
            return 2
        neg_mode = int(sys.argv[2])
        if neg_mode not in (1, 2, 3, 4):
            sys.stderr.write("INVALID_NEG_MODE\n")
            return 2
    return run_verification(neg_mode)


if __name__ == "__main__":
    sys.exit(main())
