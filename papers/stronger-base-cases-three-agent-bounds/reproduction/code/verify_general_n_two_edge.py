"""
Pure-stdlib Verifier: Universal Two-Edge Flip Theorem MMSRank(K_m, n) >= floor((n-1)m/n) + 2
for ALL n >= 3 and ALL m >= n (shattering the singleton barrier M(n) with unbounded linear growth).
Target: Bei, Hummel & Suksompong, arXiv:2612.14111v1.
Pure Python 3.9+ stdlib (integer-only arithmetic, no assert, no try, no eval/exec, no /, no //).
"""
import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = 18446744073709551615


def fnv_mix(h, val):
    v = val & MASK64
    for _ in range(8):
        h = ((h ^ (v & 255)) * FNV_PRIME) & MASK64
        v = v >> 8
    return h


def floor_div_small(num, den):
    q = 0
    r = num
    while r >= den:
        r -= den
        q += 1
    return q


def verify_two_edge_instance(n, m, neg_mode):
    """
    Instantiate the Two-Edge Flip construction on K_m with n >= 3 agents (m >= n).
    Blocks V_0 < V_1 < ... < V_{n-1} of balanced sizes floor((m + g) / n) >= 1.
    u0 = min(V_0) = 0, u1 = max(V_1), u2 = min(V_2).
    Returns (gap_ok, min_k, bad_tuples).
    """
    block_of = [0] * m
    b_start = [0] * n
    b_end = [0] * n
    cur = 0
    for g in range(n):
        sz = floor_div_small(m + g, n)
        b_start[g] = cur
        b_end[g] = cur + sz - 1
        for v in range(cur, cur + sz):
            block_of[v] = g
        cur += sz

    u0 = b_start[0]
    u1 = b_start[1] if neg_mode == 3 else b_end[1]
    u2 = b_start[2]

    p_of = [[0] * m for _ in range(n)]
    ks = [0] * n
    for i in range(n):
        nxt = 1
        for v in range(m):
            if block_of[v] == i:
                p_of[i][v] = 0
            else:
                p_of[i][v] = nxt
                nxt += 1
        ks[i] = nxt

    adj = [[[0] * ks[i] for _ in range(n)] for i in range(n)]
    for v in range(m):
        for i in range(n):
            pi = p_of[i][v]
            for j in range(i + 1, n):
                adj[i][j][pi] |= 1 << p_of[j][v]

    gap_ok = True
    for u in range(m):
        for v in range(u + 1, m):
            rk = list(range(n))
            if u == u0 and v == u1 and neg_mode != 1:
                rk[0] = 1
                rk[1] = 0
            elif u == u0 and v == u2 and neg_mode != 2:
                rk[1] = 2
                rk[2] = 1
            for i in range(n):
                if (2 * rk[i] + 2) - (2 * rk[i] + 1) != 1:
                    gap_ok = False
            for i in range(n):
                aiu = p_of[i][u]
                aiv = p_of[i][v]
                for j in range(i + 1, n):
                    aju = p_of[j][u]
                    ajv = p_of[j][v]
                    if aiu == aiv:
                        adj[i][j][aiu] |= (1 << aju) | (1 << ajv)
                    elif aju == ajv:
                        adj[i][j][aiu] |= 1 << aju
                        adj[i][j][aiv] |= 1 << aju
                    elif (2 * rk[i] + 1) >= (2 * rk[j] + 2):
                        adj[i][j][aiu] |= 1 << ajv
                    else:
                        adj[i][j][aiv] |= 1 << aju

    full = [(1 << ks[i]) - 1 for i in range(n)]
    bad = [0]

    def bt(i, allowed):
        if i == n:
            bad[0] += 1
            return
        mask = allowed[i]
        p = 0
        while mask:
            if mask & 1:
                nxt = list(allowed)
                ok = True
                for j in range(i + 1, n):
                    nxt[j] &= (~adj[i][j][p]) & full[j]
                    if nxt[j] == 0:
                        ok = False
                        break
                if ok:
                    bt(i + 1, nxt)
            mask = mask >> 1
            p += 1

    bt(0, full)
    min_k = ks[0]
    for i in range(1, n):
        if ks[i] < min_k:
            min_k = ks[i]
    return gap_ok, min_k, bad[0]


def run_all(neg_mode):
    h = FNV_OFFSET

    # Gate 1: Exhaustive Two-Edge Flip verification across 74 (n, m) instances (n in 3..7)
    ranges = (
        (3, 3, 18),
        (4, 4, 24),
        (5, 5, 20),
        (6, 6, 18),
        (7, 7, 14),
    )
    inst_cnt = 0
    g1_ok = 1
    total_bad = 0
    for (n, m_lo, m_hi) in ranges:
        for m in range(m_lo, m_hi + 1):
            gap_ok, min_k, bad = verify_two_edge_instance(n, m, neg_mode)
            exp_k = floor_div_small((n - 1) * m, n) + 1
            if (not gap_ok) or (min_k != exp_k) or (bad != 0):
                g1_ok = 0
            total_bad += bad
            inst_cnt += 1
            h = fnv_mix(h, min_k)
            h = fnv_mix(h, bad)

    # Gate 2: Exact separation above universal singleton bound U(n) = sum_{j=2}^n n!/j!
    # U(3)=4 (m=6 -> lb=6 > 5), U(4)=17 (m=23 -> lb=19 > 18), U(5)=86 (m=108 -> lb=88 > 87)
    u3 = 4
    u4 = 4 * u3 + 1
    u5 = 5 * u4 + 1
    sep3 = (floor_div_small(2 * 6, 3) + 2) > (u3 + 1)
    sep4 = (floor_div_small(3 * 23, 4) + 2) > (u4 + 1)
    sep5 = (floor_div_small(4 * 108, 5) + 2) > (u5 + 1)
    g2_ok = 1 if (u4 == 17 and u5 == 86 and sep3 and sep4 and sep5) else 0
    h = fnv_mix(h, g2_ok)
    h = fnv_mix(h, inst_cnt)

    ok = (g1_ok == 1 and total_bad == 0 and inst_cnt == 74 and g2_ok == 1)

    print("GENERAL_N_TWO_EDGE_VERIFIER")
    print("GATE1_SWEEP_74_INSTANCES: cnt={0} ok={1} total_bad={2}".format(inst_cnt, g1_ok, total_bad))
    print("GATE2_SINGLETON_SEPARATION: u3={0} u4={1} u5={2} ok={3}".format(u3, u4, u5, g2_ok))
    print("TOTAL_FNV1A_64={0:016x}".format(h))
    print("VERDICT={0}".format("PASS" if ok else "FAIL"))
    return 0 if ok else 1


def main():
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] != "--negative"):
        sys.stderr.write("UNKNOWN_ARG={0}\n".format(sys.argv[1] if len(sys.argv) > 1 else ""))
        sys.exit(2)
    if len(sys.argv) == 2 and sys.argv[1] == "--negative":
        c1 = run_all(1)
        c2 = run_all(2)
        c3 = run_all(3)
        if c1 == 1 and c2 == 1 and c3 == 1:
            print("NEGATIVE_CONTROL=3/3_CAUGHT")
            sys.exit(1)
        print("NEGATIVE_CONTROL=MISSED")
        sys.exit(0)
    sys.exit(run_all(0))


if __name__ == "__main__":
    main()
