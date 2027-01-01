# Exact Pure-Integer Verifier for Maximum Linear Arrangement Bounds
# Target: Biregular bipartite graphs, one-odd-cycle graphs, dumbbell graphs D(a, b, L), and theta graphs
# Pure standard-library Python (sys only), exact integer arithmetic, no floats.

import sys


def maxla_exact_dp(n, edges):
    total = 1 << n
    adj_mask = [0] * n
    deg = [0] * n
    for u, v in edges:
        adj_mask[u] |= 1 << v
        adj_mask[v] |= 1 << u
        deg[u] += 1
        deg[v] += 1
    cut = [0] * total
    for v_idx in range(n):
        bit = 1 << v_idx
        dv = deg[v_idx]
        am = adj_mask[v_idx]
        for prev in range(bit):
            x = prev & am
            in_prev = 0
            while x != 0:
                x &= x - 1
                in_prev += 1
            cut[prev | bit] = cut[prev] + dv - 2 * in_prev
    dp = [-1] * total
    dp[0] = 0
    full = total - 1
    for mask in range(full):
        val = dp[mask]
        if val < 0:
            continue
        nv = val + cut[mask]
        rem = full ^ mask
        while rem != 0:
            lsb = rem & -rem
            nxt = mask | lsb
            if nv > dp[nxt]:
                dp[nxt] = nv
            rem ^= lsb
    return dp[full]


def make_subdivision(n_base, base_edges):
    edges = []
    idx = n_base
    for u, v in base_edges:
        edges.append((u, idx))
        edges.append((v, idx))
        idx += 1
    return idx, edges


def make_cluster2(k):
    edges = []
    idx = 4
    for _ in range(k):
        edges.append((0, idx))
        edges.append((1, idx))
        idx += 1
        edges.append((2, idx))
        edges.append((3, idx))
        idx += 1
    edges.append((0, idx))
    edges.append((2, idx))
    idx += 1
    edges.append((1, idx))
    edges.append((3, idx))
    idx += 1
    return idx, edges


def make_dumbbell(a, b, bridge_len):
    edges = []
    for i in range(a):
        edges.append((i, (i + 1) % a))
    for i in range(b):
        edges.append((a + i, a + ((i + 1) % b)))
    if bridge_len == 1:
        edges.append((0, a))
        n = a + b
    else:
        prev = 0
        nxt = a + b
        for _ in range(bridge_len - 1):
            edges.append((prev, nxt))
            prev = nxt
            nxt += 1
        edges.append((prev, a))
        n = a + b + bridge_len - 1
    return n, edges


def make_theta(p, q, r):
    edges = []
    nxt = 2
    for length in (p, q, r):
        if length == 1:
            edges.append((0, 1))
        else:
            prev = 0
            for _ in range(length - 1):
                edges.append((prev, nxt))
                prev = nxt
                nxt += 1
            edges.append((prev, 1))
    return nxt, edges


def dumbbell_formula(a, b, bridge_len):
    n = a + b + bridge_len - 1
    nu = (a % 2) + (b % 2)
    base = (n * n) // 2 + n - 1
    if nu == 0:
        deficit = 0
    elif nu == 1:
        deficit = 0 if (n % 2 == 1) else 2
    else:
        deficit = 2 if (n % 2 == 0) else 3
    return base - deficit


def dumbbell_sigma(a, b, bridge_len):
    nu = (a % 2) + (b % 2)
    if nu == 0:
        x_side = [i for i in range(2, a, 2)] + [a + i for i in range(1, b, 2)]
        y_side = [i for i in range(1, a, 2)] + [a + i for i in range(2, b, 2)]
        mid = []
        if bridge_len % 2 == 1:
            for j in range(1, bridge_len):
                v = a + b + j - 1
                if j % 2 == 0:
                    x_side.append(v)
                else:
                    y_side.append(v)
        else:
            for j in range(1, bridge_len - 1):
                v = a + b + j - 1
                if j % 2 == 0:
                    x_side.append(v)
                else:
                    y_side.append(v)
            mid = [a + b + bridge_len - 2]
        return [0] + x_side + mid + y_side + [a]
    if nu == 1:
        if a % 2 == 1:
            if bridge_len % 2 == 1:
                x_side = [a - i for i in range(2, a - 1, 2)] + [a + i for i in range(1, b, 2)]
                y_side = [a - i for i in range(1, a, 2)] + [a + i for i in range(2, b, 2)]
                for j in range(1, bridge_len):
                    v = a + b + j - 1
                    if j % 2 == 0:
                        x_side.append(v)
                    else:
                        y_side.append(v)
                return [0] + x_side + [1] + y_side + [a]
            else:
                x_side = [a - i for i in range(2, a - 1, 2)] + [a + i for i in range(2, b, 2)]
                y_side = [a - i for i in range(1, a, 2)] + [a + i for i in range(1, b, 2)]
                for j in range(1, bridge_len):
                    v = a + b + j - 1
                    if j % 2 == 0:
                        x_side.append(v)
                    else:
                        y_side.append(v)
                return [0, a] + x_side + [1] + y_side
        else:
            if bridge_len % 2 == 1:
                x_side = [a + b - i for i in range(2, b - 1, 2)] + [i for i in range(1, a, 2)]
                y_side = [a + b - i for i in range(1, b, 2)] + [i for i in range(2, a, 2)]
                for j in range(1, bridge_len):
                    v = a + b + j - 1
                    if (1 + j) % 2 == 0:
                        x_side.append(v)
                    else:
                        y_side.append(v)
                return [a] + x_side + [a + 1] + y_side + [0]
            else:
                x_side = [a + b - i for i in range(2, b - 1, 2)] + [i for i in range(2, a, 2)]
                y_side = [a + b - i for i in range(1, b, 2)] + [i for i in range(1, a, 2)]
                for j in range(1, bridge_len):
                    v = a + b + j - 1
                    if j % 2 == 0:
                        x_side.append(v)
                    else:
                        y_side.append(v)
                return [0, a] + x_side + [a + 1] + y_side
    if bridge_len % 2 == 1:
        x_side = [a - i for i in range(2, a - 1, 2)] + [a + b - i for i in range(1, b, 2)]
        y_side = [a - i for i in range(1, a, 2)] + [a + b - i for i in range(2, b - 1, 2)]
        for j in range(1, bridge_len):
            v = a + b + j - 1
            if j % 2 == 0:
                x_side.append(v)
            else:
                y_side.append(v)
        return [0] + x_side + [a + 1, 1] + y_side + [a]
    else:
        x_side = [a - i for i in range(2, a - 1, 2)] + [a + b - i for i in range(2, b - 1, 2)]
        y_side = [a - i for i in range(1, a, 2)] + [a + b - i for i in range(1, b, 2)]
        for j in range(1, bridge_len):
            v = a + b + j - 1
            if j % 2 == 0:
                x_side.append(v)
            else:
                y_side.append(v)
        return [0, a] + x_side + [1, a + 1] + y_side


def eval_order(n, edges, order):
    pos = [-1] * n
    for i in range(n):
        v = order[i]
        if v < 0 or v >= n or pos[v] != -1:
            return -1
        pos[v] = i + 1
    tot = 0
    for u, v in edges:
        d = pos[u] - pos[v]
        tot += d if d >= 0 else -d
    return tot


def int_gcd(x, y):
    while y != 0:
        x, y = y, x % y
    return x


def run_all(neg_mode):
    # CHECK1: Biregular counterexamples, Cluster_2(k) family, and n=15 subdivisions
    e9 = [(0, 3), (1, 3), (0, 4), (1, 4), (1, 5), (2, 5), (1, 6), (2, 6), (2, 7), (0, 7), (2, 8), (0, 8)]
    s9 = maxla_exact_dp(9, e9)
    if s9 != 54:
        sys.exit(1)

    n_k4, e_subk4 = make_subdivision(4, [(i, j) for i in range(4) for j in range(i + 1, 4)])
    s_subk4 = maxla_exact_dp(n_k4, e_subk4)
    if s_subk4 != 60:
        sys.exit(1)

    n2, e2 = make_cluster2(2)
    s_c2 = maxla_exact_dp(n2, e2)
    if neg_mode == 1:
        if s_c2 <= 60:
            sys.exit(0)
        print("NEG1_REJECTED s_c2=64 > 60")
        sys.exit(1)
    if s_c2 != 64:
        sys.exit(1)

    n3, e3 = make_cluster2(3)
    s_c3 = maxla_exact_dp(n3, e3)
    if s_c3 != 110:
        sys.exit(1)

    n4, e4 = make_cluster2(4)
    s_c4 = maxla_exact_dp(n4, e4)
    if s_c4 != 168:
        sys.exit(1)

    n5, e5 = make_cluster2(5)
    s_c5 = maxla_exact_dp(n5, e5)
    if s_c5 != 238:
        sys.exit(1)

    n_k5, e_subk5 = make_subdivision(5, [(i, j) for i in range(5) for j in range(i + 1, 5)])
    s_subk5 = maxla_exact_dp(n_k5, e_subk5)
    if s_subk5 != 158:
        sys.exit(1)

    n_k33, e_subk33 = make_subdivision(6, [(i, 3 + j) for i in range(3) for j in range(3)])
    s_subk33 = maxla_exact_dp(n_k33, e_subk33)
    if s_subk33 != 139:
        sys.exit(1)

    prism_base = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]
    n_pr, e_subpr = make_subdivision(6, prism_base)
    s_subpr = maxla_exact_dp(n_pr, e_subpr)
    if s_subpr != 144:
        sys.exit(1)

    c2_ok = 0
    for k in range(2, 51):
        nk, ek = make_cluster2(k)
        b1 = [4 + 2 * i for i in range(k)]
        b2 = [5 + 2 * i for i in range(k)]
        br0 = 4 + 2 * k
        br1 = 5 + 2 * k
        order = [0, 1] + b2 + [br0, br1] + b1 + [2, 3]
        val = eval_order(nk, ek, order)
        want = 6 * k * k + 16 * k + 8
        mn2 = (4 * k + 4) * (2 * k + 6) // 2
        ub = (4 * k + 4) * (4 + 3 * (2 * k + 2)) // 4
        if val != want or val <= mn2 or ub - val != 2:
            sys.exit(1)
        c2_ok += 1
    print(
        "CHECK1_BIREG_COUNTEREX PASS s9=54 subK4=60 c2=64 c3=110 c4=168 c5=238"
        + " subK5=158 subK33=139 subPrism=144 family="
        + str(c2_ok)
    )

    # CHECK2: Exact 4-case universal biregular upper bound across 1 <= a <= b <= 25 (primitive degrees)
    bireg_ok = 0
    for a in range(1, 26):
        for b in range(a, 26):
            g = int_gcd(a, b)
            d_a = b // g
            d_b = a // g
            m = a * d_a
            n = a + b
            t = n // 2
            w = [t + 1 - i for i in range(1, t + 1)] + [i - t - 1 for i in range(t + 1, n + 1)]
            w.sort(reverse=True)
            ub_w = d_a * sum(w[:a]) + d_b * sum(w[a:])
            if n % 2 == 0 and a % 2 == 0:
                rhs = m * (a + 3 * b)
            elif n % 2 == 0 and a % 2 == 1:
                rhs = m * (a + 3 * b) + (d_a - d_b)
            elif n % 2 == 1 and a % 2 == 1:
                rhs = m * (a + 3 * b) - d_a
            else:
                rhs = m * (a + 3 * b) - d_b
            if 4 * ub_w != rhs or 4 * ub_w >= 3 * m * n:
                sys.exit(1)
            bireg_ok += 1
    print("CHECK2_BIREG_SANDWICH PASS pairs=" + str(bireg_ok))

    # CHECK3: One-odd-cycle equality graphs vs strict excess
    c3 = [(0, 1), (1, 2), (2, 0)]
    c5 = [(i, (i + 1) % 5) for i in range(5)]
    c7 = [(i, (i + 1) % 7) for i in range(7)]
    eq_cases = [
        (3, c3, 4),
        (4, c3 + [(0, 3)], 8),
        (5, c5, 12),
        (7, c7, 24),
    ]
    for ng, eg, want in eq_cases:
        mg = len(eg)
        lb = ((mg - 1) * (ng - 1) + 1) // 2 + (ng - 1)
        sg = maxla_exact_dp(ng, eg)
        if sg != want or sg != lb:
            sys.exit(1)

    c5_leaf_s = maxla_exact_dp(6, c5 + [(0, 5)])
    if neg_mode == 2:
        if c5_leaf_s <= 18:
            sys.exit(0)
        print("NEG2_REJECTED c5_leaf=19 > 18")
        sys.exit(1)

    strict_cases = [
        (5, c3 + [(0, 3), (0, 4)], 12, 13),
        (5, c3 + [(0, 3), (1, 4)], 12, 14),
        (5, c3 + [(0, 3), (3, 4)], 12, 13),
        (6, c5 + [(0, 5)], 18, 19),
        (6, c3 + [(0, 3), (3, 4), (4, 5), (5, 0)], 20, 22),
        (6, c3 + [(0, 3), (1, 4), (2, 5)], 18, 19),
        (7, c3 + [(3, 4), (4, 5), (5, 6), (6, 3), (0, 3)], 27, 30),
    ]
    for ng, eg, lb_want, s_want in strict_cases:
        mg = len(eg)
        lb = ((mg - 1) * (ng - 1) + 1) // 2 + (ng - 1)
        sg = maxla_exact_dp(ng, eg)
        if lb != lb_want or sg != s_want or sg <= lb:
            sys.exit(1)
    print("CHECK3_ONE_ODD_CYCLE PASS eq=4 strict=7 paw=8 c5leaf=19")

    # CHECK4: Universal dumbbell cut-sum upper bound across n=6..30, nu=0..2, all 1<=p1<p2<=n
    upper_ok = 0
    pair_cnt = 0
    for n in range(6, 31):
        for nu in (0, 1, 2):
            mc = n + 1 - nu
            best = -1
            for p1 in range(1, n):
                for p2 in range(p1 + 1, n + 1):
                    pair_cnt += 1
                    tot = 0
                    for k in range(1, n):
                        r = (1 if p1 <= k else 0) + (1 if p2 <= k else 0)
                        cmax = mc if (r % 2 == mc % 2) else (mc - 1)
                        v1 = 2 * k + r
                        v2 = 2 * (n - k) + 2 - r
                        mn = v1 if v1 < v2 else v2
                        tot += mn if mn < cmax else cmax
                    if tot > best:
                        best = tot
            base = (n * n) // 2 + n - 1
            if nu == 0:
                deficit = 0
            elif nu == 1:
                deficit = 0 if (n % 2 == 1) else 2
            else:
                deficit = 2 if (n % 2 == 0) else 3
            if best != base - deficit:
                sys.exit(1)
            upper_ok += 1
    print("CHECK4_DUMBBELL_UPPER PASS inst=" + str(upper_ok) + " pairs=" + str(pair_cnt))

    # CHECK5: Exact Held-Karp DP on 28 dumbbells + explicit sigma on 1,152 dumbbells
    dp_list = [
        (3, 3, 1), (3, 3, 2), (3, 3, 3), (3, 3, 4),
        (3, 4, 1), (3, 4, 2), (3, 4, 3), (3, 4, 4),
        (3, 5, 1), (3, 5, 2), (3, 5, 3), (3, 6, 1), (3, 6, 2),
        (4, 4, 1), (4, 4, 2), (4, 4, 3), (4, 4, 4),
        (4, 5, 1), (4, 5, 2), (4, 5, 3), (4, 6, 1), (4, 6, 2),
        (5, 5, 1), (5, 5, 2), (5, 5, 3), (5, 6, 1), (5, 6, 2), (6, 6, 1),
    ]
    for a, b, bridge_len in dp_list:
        nd, ed = make_dumbbell(a, b, bridge_len)
        sd = maxla_exact_dp(nd, ed)
        wf = dumbbell_formula(a, b, bridge_len)
        if neg_mode == 3 and a == 3 and b == 3 and bridge_len == 2:
            if sd >= 28:
                sys.exit(0)
            print("NEG3_REJECTED d332=27 < 28")
            sys.exit(1)
        if neg_mode == 4 and a == 3 and b == 4 and bridge_len == 2:
            if sd >= 39:
                sys.exit(0)
            print("NEG4_REJECTED d342=37 < 39")
            sys.exit(1)
        if sd != wf:
            sys.exit(1)

    sig_ok = 0
    for a in range(3, 15):
        for b in range(3, 15):
            for bridge_len in range(1, 9):
                nd, ed = make_dumbbell(a, b, bridge_len)
                order = dumbbell_sigma(a, b, bridge_len)
                val = eval_order(nd, ed, order)
                wf = dumbbell_formula(a, b, bridge_len)
                if val != wf:
                    sys.exit(1)
                sig_ok += 1
    print("CHECK5_DUMBBELL_EXACT PASS dp=" + str(len(dp_list)) + " exact=" + str(sig_ok))

    # CHECK6: Theta graphs counterexample Theta(2,2,2)=K_{2,3} (15 < 16) and 46-case DP check
    nt222, et222 = make_theta(2, 2, 2)
    st222 = maxla_exact_dp(nt222, et222)
    if neg_mode == 5:
        if st222 >= 16:
            sys.exit(0)
        print("NEG5_REJECTED theta222=15 < 16")
        sys.exit(1)
    if st222 != 15:
        sys.exit(1)

    theta_ok = 0
    for p in range(1, 7):
        for q in range(p, 7):
            for r in range(q, 7):
                nt = p + q + r - 1
                if nt > 14:
                    continue
                ones = (1 if p == 1 else 0) + (1 if q == 1 else 0) + (1 if r == 1 else 0)
                if ones > 1:
                    continue
                ng, eg = make_theta(p, q, r)
                st = maxla_exact_dp(ng, eg)
                bn = (ng * ng) // 2 + ng - 1
                if p % 2 == 1 and q % 2 == 1 and r % 2 == 1:
                    cand = bn
                elif p % 2 == 0 and q % 2 == 0 and r % 2 == 0:
                    cand = bn - 1
                elif ng % 2 == 1:
                    cand = bn
                else:
                    cand = bn - 2
                if st != cand:
                    sys.exit(1)
                theta_ok += 1
    print("CHECK6_THETA_DP PASS theta222=15 bound=16 cases=" + str(theta_ok))
    print("ALL_CHECKS_PASSED_MAXLA_BIPARTITE_BICYCLIC")


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        try:
            neg_mode = int(sys.argv[2])
        except ValueError:
            sys.exit(2)
        if neg_mode < 1 or neg_mode > 5:
            sys.exit(2)
    elif len(sys.argv) != 1:
        sys.exit(2)
    run_all(neg_mode)


if __name__ == "__main__":
    main()
