#!/usr/bin/env python3
"""
Exact integer verifier:
Exact Two-Round m'-to-(Delta+1) Color Reduction Threshold for All Delta >= 4
(Question of Kashyap, Huszar, Kerber, and Maus, arXiv:2612.21141v1, Section 7).

Zero floats, zero bit_count(), zero eval/exec, zero assert-guarded checks.
Supports --negative {1, 2, 3} adversarial failure tests (RC=1).
Produces byte-identical stdout and FNV-1a 64-bit checksum with the ISO C99 verifier.
"""

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1

# Constants exercised by the mutation tests
DELTA_SWEEP_MAX = 20
DELTA4_EXPECTED_MULTISETS = 2640
DELTA5_EXPECTED_MULTISETS = 11583


def fnv_mix(h, val):
    v = val & MASK64
    for _ in range(8):
        h ^= (v & 0xFF)
        h = (h * FNV_PRIME) & MASK64
        v >>= 8
    return h


def popcnt(x):
    c = 0
    while x:
        c += x & 1
        x >>= 1
    return c


def fact12_wmin(delta, k, d):
    if d >= delta - k + 1:
        return 1
    return delta - d


def fact12_profile_ok(delta, k, tup):
    if sum(tup) > delta + 1:
        return False
    n = len(tup)
    for i in range(n):
        wi = fact12_wmin(delta, k, tup[i])
        for j in range(i + 1, n):
            wj = fact12_wmin(delta, k, tup[j])
            if wi + wj > delta + 1:
                return False
    return True


def count_fact12_profiles(delta, k):
    sols = []

    def bt(idx, rem, mx, cur):
        if idx == k:
            sols.append(tuple(cur))
            return
        lim = rem if rem < mx else mx
        for v in range(lim, -1, -1):
            wv = fact12_wmin(delta, k, v)
            ok = True
            for prev in cur:
                if fact12_wmin(delta, k, prev) + wv > delta + 1:
                    ok = False
                    break
            if ok:
                cur.append(v)
                bt(idx + 1, rem - v, v, cur)
                cur.pop()

    bt(0, delta + 1, delta + 1, [])
    return sols


def edge_ok(y1, y2):
    for c1 in y1:
        for c2 in y2:
            found = False
            for s1 in c1:
                for s2 in c2:
                    if (s1 & s2) == 0:
                        found = True
                        break
                if found:
                    break
            if not found:
                return False
    return True


def inter_nonempty(cols, idx, mask):
    if mask == 0:
        return False
    if idx == len(cols):
        return True
    for s in cols[idx]:
        if not inter_nonempty(cols, idx + 1, mask & s):
            return False
    return True


def find_witness(ys, full_mask):
    n = len(ys)
    chosen = [None] * n

    def dfs(pos):
        if pos == n:
            return inter_nonempty(chosen, 0, full_mask)
        for c in ys[pos]:
            chosen[pos] = c
            if dfs(pos + 1):
                return True
        return False

    if dfs(0):
        return tuple(chosen)
    return None


def build_o4(corrupt_neg1):
    # 0-based colors 0..7; output palette 0..4 (masks 1,2,4,8,16; full=31)
    o = {}
    for u in range(8):
        for v in range(8):
            if u == v:
                continue
            if u < 5:
                o[(u, v)] = ((1 << u,),)
            elif v < 5:
                o[(u, v)] = ((31 ^ (1 << v),),)
    o[(5, 6)] = ((1,), (2,), (20, 24))
    if corrupt_neg1:
        o[(6, 5)] = ((4,), (8,), (7, 11, 13, 14))
    else:
        o[(6, 5)] = ((4,), (8,), (11, 29, 30))
    o[(5, 7)] = ((1,), (2,), (12, 20))
    o[(7, 5)] = ((16,), (7, 11, 13, 14))
    o[(6, 7)] = ((4,), (8,), (3, 17))
    o[(7, 6)] = ((16,), (7, 11, 13, 14))
    return o


def build_o5(corrupt_neg2):
    # 0-based colors 0..8; output palette 0..5 (masks 1,2,4,8,16,32; full=63)
    o = {}
    for u in range(9):
        for v in range(9):
            if u == v:
                continue
            if u < 6:
                o[(u, v)] = ((1 << u,),)
            elif v < 6:
                o[(u, v)] = ((63 ^ (1 << v),),)
    c6 = (28, 44, 52) if corrupt_neg2 else (28, 44, 52, 56)
    c7 = (19, 35, 49, 50)
    c8 = (7, 11, 13, 14)
    o[(6, 7)] = ((1,), (2,), c6)
    o[(6, 8)] = ((1,), (2,), (28, 44, 52, 56))
    o[(7, 6)] = ((4,), (8,), c7)
    o[(7, 8)] = ((4,), (8,), c7)
    o[(8, 6)] = ((16,), (32,), c8)
    o[(8, 7)] = ((16,), (32,), c8)
    return o


def supp_mask(y, full_mask):
    res = 0
    for c in y:
        inter = full_mask
        for s in c:
            inter &= s
        res |= inter
    return res


def half_edge_width(y):
    best = 0
    for c in y:
        mn = 999
        for s in c:
            pc = popcnt(s)
            if pc < mn:
                mn = pc
        if mn > best:
            best = mn
    return best


def verify_pi15(delta, m, m_prime, o, expected_multisets):
    full_mask = (1 << m) - 1
    edge_cnt = 0
    for u in range(m_prime):
        for v in range(u + 1, m_prime):
            edge_cnt += 1
            if not edge_ok(o[(u, v)], o[(v, u)]):
                return False, edge_cnt, 0, f"edge_fail ({u},{v})"

    ms_cnt = 0
    for d in range(delta + 1):
        for x in range(m_prime):
            nbrs = [y for y in range(m_prime) if y != x]
            n_nbr = len(nbrs)
            tup = [0] * d

            def gen(pos, start):
                nonlocal ms_cnt
                if pos == d:
                    ms_cnt += 1
                    ys = [o[(x, tup[i])] for i in range(d)]
                    if find_witness(ys, full_mask) is None:
                        return False
                    return True
                for idx in range(start, n_nbr):
                    tup[pos] = nbrs[idx]
                    if not gen(pos + 1, idx):
                        return False
                return True

            if not gen(0, 0):
                return False, edge_cnt, ms_cnt, f"node_fail deg={d} x={x}"

    if ms_cnt != expected_multisets:
        return False, edge_cnt, ms_cnt, f"multiset_count_mismatch {ms_cnt}!={expected_multisets}"

    return True, edge_cnt, ms_cnt, "OK"


def run_2round_decoder(delta, m, o, n, adj, col):
    full_mask = (1 << m) - 1
    chosen = {}
    for v in range(n):
        deg = len(adj[v])
        if deg > delta:
            return None
        ys = [o[(col[v], col[u])] for u in adj[v]]
        w = find_witness(ys, full_mask)
        if w is None:
            return None
        for idx in range(deg):
            chosen[(v, adj[v][idx])] = w[idx]

    s_edge = {}
    for v in range(n):
        for u in adj[v]:
            if col[v] < col[u]:
                cv = chosen[(v, u)]
                cu = chosen[(u, v)]
                pair = None
                for sv in cv:
                    for su in cu:
                        if (sv & su) == 0:
                            pair = (sv, su)
                            break
                    if pair is not None:
                        break
                if pair is None:
                    return None
                s_edge[(v, u)] = pair[0]
                s_edge[(u, v)] = pair[1]

    out = [0] * n
    for v in range(n):
        mask = full_mask
        for u in adj[v]:
            mask &= s_edge[(v, u)]
        if mask == 0:
            return None
        c = 0
        while not (mask & (1 << c)):
            c += 1
        out[v] = c

    for v in range(n):
        if out[v] < 0 or out[v] >= m:
            return None
        for u in adj[v]:
            if out[v] == out[u]:
                return None
    return out


def simulate_local_suite(delta, m, m_prime, o, h):
    graphs_ok = 0
    total_edges_checked = 0

    # 1. Clique K_{Delta+1} with top Delta+1 input colors
    n1 = delta + 1
    adj1 = [[j for j in range(n1) if j != i] for i in range(n1)]
    col1 = [m_prime - n1 + i for i in range(n1)]
    out1 = run_2round_decoder(delta, m, o, n1, adj1, col1)
    if out1 is None:
        return False, graphs_ok, total_edges_checked, h
    graphs_ok += 1
    total_edges_checked += (n1 * (n1 - 1)) // 2
    for c in out1:
        h = fnv_mix(h, c)

    # 2. Complete bipartite K_{Delta, Delta}
    n2 = 2 * delta
    adj2 = [[delta + j for j in range(delta)] for _ in range(delta)] + [
        [i for i in range(delta)] for _ in range(delta)
    ]
    col2 = [m_prime - 1 - (i % 3) for i in range(delta)] + [
        j % m for j in range(delta)
    ]
    out2 = run_2round_decoder(delta, m, o, n2, adj2, col2)
    if out2 is None:
        return False, graphs_ok, total_edges_checked, h
    graphs_ok += 1
    total_edges_checked += delta * delta
    for c in out2:
        h = fnv_mix(h, c)

    # 3. 30 deterministic LCG max-degree-Delta graphs (N = 40)
    seed = (1234567 + delta * 97) & 0x7FFFFFFF
    for trial in range(30):
        n3 = 40
        adj3 = [[] for _ in range(n3)]
        e_cnt = 0
        for _ in range(n3 * delta * 3):
            seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
            u = seed % n3
            seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
            v = seed % n3
            if u != v and v not in adj3[u] and len(adj3[u]) < delta and len(adj3[v]) < delta:
                adj3[u].append(v)
                adj3[v].append(u)
                e_cnt += 1
        col3 = [-1] * n3
        for v in range(n3):
            used = 0
            for u in adj3[v]:
                if col3[u] >= 0:
                    used |= 1 << col3[u]
            rot = (v + trial) % 3
            extra_ord = [m_prime - 1 - ((rot + t) % 3) for t in range(3)]
            order = extra_ord + list(range(m - 1, -1, -1))
            picked = -1
            for c in order:
                if not (used & (1 << c)):
                    picked = c
                    break
            if picked < 0:
                return False, graphs_ok, total_edges_checked, h
            col3[v] = picked
        out3 = run_2round_decoder(delta, m, o, n3, adj3, col3)
        if out3 is None:
            return False, graphs_ok, total_edges_checked, h
        graphs_ok += 1
        total_edges_checked += e_cnt
        for c in out3:
            h = fnv_mix(h, c)

    return True, graphs_ok, total_edges_checked, h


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

    # Negative mode 3: test impossible (3,2,2) profile at Delta=6, k=3
    if neg_mode == 3:
        if not fact12_profile_ok(6, 3, (3, 2, 2)):
            sys.stdout.write("NEG3_DETECTED_IMPOSSIBLE_PROFILE_DELTA6_K3\n")
            return 1
        return 0

    # Part 1: Fact 1 + Fact 2 sweep for Delta = 3..DELTA_SWEEP_MAX, k in {3, 4}
    zero_count_ge6 = 0
    d4_k3 = count_fact12_profiles(4, 3)
    d5_k3 = count_fact12_profiles(5, 3)
    d5_k4 = count_fact12_profiles(5, 4)
    if len(d4_k3) != 3 or len(d5_k3) != 2 or len(d5_k4) != 1 or d5_k4[0] != (2, 2, 2, 0):
        sys.stdout.write("FAIL_FACT12_BASE\n")
        return 1
    for delta in range(3, DELTA_SWEEP_MAX + 1):
        c3 = len(count_fact12_profiles(delta, 3))
        h = fnv_mix(h, delta)
        h = fnv_mix(h, c3)
        if delta >= 6:
            if c3 != 0:
                sys.stdout.write(f"FAIL_FACT12_DELTA_{delta}_K3={c3}\n")
                return 1
            zero_count_ge6 += 1
        if delta >= 4:
            c4 = len(count_fact12_profiles(delta, 4))
            h = fnv_mix(h, c4)
    if zero_count_ge6 != 15:
        sys.stdout.write(f"FAIL_ZERO_SWEEP_COUNT={zero_count_ge6}\n")
        return 1
    sys.stdout.write(
        f"PART1_FACT12_SWEEP: DELTA=3..{DELTA_SWEEP_MAX} ZERO_K3_GE6={zero_count_ge6}/15 "
        f"D4K3={len(d4_k3)} D5K3={len(d5_k3)} D5K4={len(d5_k4)} PASS\n"
    )

    # Part 2: Delta = 4, 8 -> 5 explicit Pi_{1.5}
    o4 = build_o4(neg_mode == 1)
    ok4, e4, ms4, msg4 = verify_pi15(4, 5, 8, o4, DELTA4_EXPECTED_MULTISETS)
    if not ok4:
        sys.stdout.write(f"FAIL_PI15_D4: {msg4}\n")
        return 1
    int4 = [
        popcnt(supp_mask(o4[(5, 6)], 31) & supp_mask(o4[(5, 7)], 31)),
        popcnt(supp_mask(o4[(6, 5)], 31) & supp_mask(o4[(6, 7)], 31)),
        popcnt(supp_mask(o4[(7, 5)], 31) & supp_mask(o4[(7, 6)], 31)),
    ]
    w4 = [
        half_edge_width(o4[(5, 6)]),
        half_edge_width(o4[(6, 5)]),
        half_edge_width(o4[(5, 7)]),
        half_edge_width(o4[(7, 5)]),
        half_edge_width(o4[(6, 7)]),
        half_edge_width(o4[(7, 6)]),
    ]
    if int4 != [2, 2, 1] or w4 != [2, 3, 2, 3, 2, 3]:
        sys.stdout.write("FAIL_D4_PROFILE_OR_WIDTH\n")
        return 1
    for val in [e4, ms4] + int4 + w4:
        h = fnv_mix(h, val)
    sys.stdout.write(
        f"PART2_PI15_D4_8TO5: EDGES={e4} MULTISETS={ms4} "
        f"PROFILE=({int4[0]},{int4[1]},{int4[2]}) WIDTHS=({w4[0]},{w4[1]},{w4[2]},{w4[3]},{w4[4]},{w4[5]}) PASS\n"
    )

    # Part 3: Delta = 5, 9 -> 6 explicit S3-symmetric Pi_{1.5}
    o5 = build_o5(neg_mode == 2)
    ok5, e5, ms5, msg5 = verify_pi15(5, 6, 9, o5, DELTA5_EXPECTED_MULTISETS)
    if not ok5:
        sys.stdout.write(f"FAIL_PI15_D5: {msg5}\n")
        return 1
    int5 = [
        popcnt(supp_mask(o5[(6, 7)], 63) & supp_mask(o5[(6, 8)], 63)),
        popcnt(supp_mask(o5[(7, 6)], 63) & supp_mask(o5[(7, 8)], 63)),
        popcnt(supp_mask(o5[(8, 6)], 63) & supp_mask(o5[(8, 7)], 63)),
    ]
    w5 = [
        half_edge_width(o5[(6, 7)]),
        half_edge_width(o5[(7, 6)]),
        half_edge_width(o5[(6, 8)]),
        half_edge_width(o5[(8, 6)]),
        half_edge_width(o5[(7, 8)]),
        half_edge_width(o5[(8, 7)]),
    ]
    if int5 != [2, 2, 2] or w5 != [3, 3, 3, 3, 3, 3]:
        sys.stdout.write("FAIL_D5_PROFILE_OR_WIDTH\n")
        return 1
    for val in [e5, ms5] + int5 + w5:
        h = fnv_mix(h, val)
    sys.stdout.write(
        f"PART3_PI15_D5_9TO6: EDGES={e5} MULTISETS={ms5} "
        f"PROFILE=({int5[0]},{int5[1]},{int5[2]}) WIDTHS=({w5[0]},{w5[1]},{w5[2]},{w5[3]},{w5[4]},{w5[5]}) PASS\n"
    )

    # Part 4: Direct 2-round anonymous LOCAL protocol simulation on concrete graphs
    sim4_ok, g4, te4, h = simulate_local_suite(4, 5, 8, o4, h)
    if not sim4_ok:
        sys.stdout.write("FAIL_SIM_D4\n")
        return 1
    sim5_ok, g5, te5, h = simulate_local_suite(5, 6, 9, o5, h)
    if not sim5_ok:
        sys.stdout.write("FAIL_SIM_D5\n")
        return 1
    sys.stdout.write(
        f"PART4_LOCAL_2ROUND_SIM: D4_GRAPHS={g4} D4_EDGES={te4} "
        f"D5_GRAPHS={g5} D5_EDGES={te5} PASS\n"
    )

    sys.stdout.write(f"TOTAL_FNV1A_64={h:016x}\n")
    sys.stdout.write("ALL_PASS\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
