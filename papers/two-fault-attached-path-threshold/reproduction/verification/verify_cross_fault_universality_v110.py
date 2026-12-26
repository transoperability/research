"""Independent pure-integer verifier for Theorem 5 (cross-fault universality of Q^(k)).

Verifies:
1. Universal infeasibility Z_j(G_r^(k)) = +inf for j >= k + 1 (0 <= r <= 2k+2, 3 <= k <= 10).
2. Simultaneous sharpness at j = 1 and j = 2 for 3 <= k <= 10 via explicit witnesses
   and 3-disjoint-fort partitions (F_even, B, C).
3. Complete five-regime profile for all 3 <= j <= k <= 7:
   - small-fort infeasibility for 0 <= r <= 2j - 3,
   - DP survival of S_r^{*(k,j)} at r in {2j-2, 2j-1} and S_r^{(k,j)} at r in {2j, 2j+1},
   - structural lower-bound fort families (F_even, F_{m-1}, H_s, B_j, C''_j, B'_0, C'_0, B, C).
4. Exact exhaustive optimum cross-check at k=3 (j=1..3, r=0..7).
5. Three negative controls (sub-optimal seed sets at j=1,2 and j=k+1 infeasibility).

Pure integer and bitmask arithmetic only (0 floats, 0 divisions, 0 asserts).
"""

import itertools
import sys


CORE_VERTS = (0, 1, 2, 3, 5, 6, 7)
CORE_IDX = {0: 0, 1: 1, 2: 2, 3: 3, 5: 4, 6: 5, 7: 6}
CORE_BASE_EDGES = (
    (0, 2),
    (0, 3),
    (0, 7),
    (1, 6),
    (1, 7),
    (2, 5),
    (2, 6),
    (3, 6),
)


def build_gr(k, r):
    """Build adjacency bitmasks for G_r^(k) on n = 2*k + 2 + r vertices."""
    n = 2 * k + 2 + r
    adj = [0] * n
    edges = [
        (0, 2),
        (0, 3),
        (0, 7),
        (1, 6),
        (1, 7),
        (2, 5),
        (2, 6),
        (3, 4),
        (3, 6),
    ]
    m = k - 3
    if m > 0:
        edges.append((4, 8))
        for idx in range(1, 2 * m):
            edges.append((7 + idx, 8 + idx))
    if r == 0:
        edges.append((0, 1))
    elif r == 1:
        p1 = 2 * k + 2
        edges.append((0, p1))
        edges.append((p1, 1))
    elif r >= 2:
        p1 = 2 * k + 2
        edges.append((0, p1))
        for i in range(1, r):
            edges.append((p1 + i - 1, p1 + i))
        edges.append((p1 + r - 1, 1))
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return n, adj


def is_fort(adj, n, mask):
    """Return True iff nonempty vertex bitmask `mask` is a fort in `adj`."""
    if mask == 0:
        return False
    for u in range(n):
        if not ((mask >> u) & 1):
            deg = (adj[u] & mask).bit_count()
            if deg == 1:
                return False
    return True


def chain_transfer(weights, beta_l, beta_r):
    """Exact bounded-state chain DP along (u_1, ..., u_l) with endpoint bits (beta_l, beta_r)."""
    inf = 1 << 60
    # State index: (a << 3) | (b << 2) | (f << 1) | h in 0..15
    dp = [inf] * 16
    w0 = weights[0]
    for c0 in (0, 1):
        st = (beta_l << 3) | (c0 << 2) | (c0 << 1) | c0
        cost = w0 if c0 == 1 else 0
        if cost < dp[st]:
            dp[st] = cost

    for idx in range(1, len(weights)):
        w_i = weights[idx]
        ndp = [inf] * 16
        for st in range(16):
            cur = dp[st]
            if cur >= inf:
                continue
            a = (st >> 3) & 1
            b = (st >> 2) & 1
            f = (st >> 1) & 1
            h = st & 1
            for c in (0, 1):
                if b == 0 and a != c:
                    continue
                nst = (b << 3) | (c << 2) | (f << 1) | (h | c)
                ncost = cur + (w_i if c == 1 else 0)
                if ncost < ndp[nst]:
                    ndp[nst] = ncost
        dp = ndp

    # Project to (f, b, h) in 0..7 enforcing right boundary beta_r
    summary = [inf] * 8
    for st in range(16):
        cur = dp[st]
        if cur >= inf:
            continue
        a = (st >> 3) & 1
        b = (st >> 2) & 1
        f = (st >> 1) & 1
        h = st & 1
        if b == 0 and a != beta_r:
            continue
        key = (f << 2) | (b << 1) | h
        if cur < summary[key]:
            summary[key] = cur
    return summary


def dp_min_weighted_fort(k, r, weights):
    """Exact O(k + r) minimum-weight nonempty fort in G_r^(k) for nonnegative integer weights."""
    inf = 1 << 60
    l_verts = [4] + list(range(8, 2 * k + 2))
    l_weights = [weights[v] for v in l_verts]
    p_weights = [weights[2 * k + 2 + i] for i in range(r)]

    l_tables = [chain_transfer(l_weights, s3, 0) for s3 in (0, 1)]
    if r > 0:
        p_tables = [[chain_transfer(p_weights, s0, s1) for s1 in (0, 1)] for s0 in (0, 1)]
    else:
        p_tables = None

    core_adj = [0] * 7
    for u, v in CORE_BASE_EDGES:
        iu = CORE_IDX[u]
        iv = CORE_IDX[v]
        core_adj[iu] |= 1 << iv
        core_adj[iv] |= 1 << iu

    best = inf
    for sigma in range(128):
        core_cost = 0
        for idx, v in enumerate(CORE_VERTS):
            if (sigma >> idx) & 1:
                core_cost += weights[v]
        s0 = (sigma >> 0) & 1
        s1 = (sigma >> 1) & 1
        s3 = (sigma >> 3) & 1
        l_tab = l_tables[s3]

        if r == 0:
            p_opts = ((s1, s0, 0, 0),)
        else:
            p_tab = p_tables[s0][s1]
            p_opts = []
            for key in range(8):
                c_p = p_tab[key]
                if c_p < inf:
                    p_opts.append(((key >> 2) & 1, (key >> 1) & 1, key & 1, c_p))

        for f_p, b_p, h_p, c_p in p_opts:
            for key_l in range(8):
                c_l = l_tab[key_l]
                if c_l >= inf:
                    continue
                f_l = (key_l >> 2) & 1
                h_l = key_l & 1
                if sigma == 0 and h_p == 0 and h_l == 0:
                    continue
                ok = True
                for idx in range(7):
                    if not ((sigma >> idx) & 1):
                        deg = (core_adj[idx] & sigma).bit_count()
                        if idx == 0:
                            deg += f_p
                        elif idx == 1:
                            deg += b_p
                        elif idx == 3:
                            deg += f_l
                        if deg == 1:
                            ok = False
                            break
                if ok:
                    tot = core_cost + c_p + c_l
                    if tot < best:
                        best = tot
    return best


def l_sequence(k):
    """Return pendant path L = [v_0, ..., v_{2m}]."""
    return [4] + list(range(8, 2 * k + 2))


def mask_from_verts(verts):
    m = 0
    for v in verts:
        m |= 1 << v
    return m


def check_above_k_infeasible():
    """Verify F_even is a size-(k+1) fort for 3 <= k <= 10 and 0 <= r <= 2k+2."""
    count = 0
    for k in range(3, 11):
        l_seq = l_sequence(k)
        f_even = [2, 3, 5] + [l_seq[i] for i in range(0, len(l_seq), 2)]
        if len(f_even) != k + 1:
            raise RuntimeError("F_even size mismatch")
        f_mask = mask_from_verts(f_even)
        for r in range(0, 2 * k + 3):
            n, adj = build_gr(k, r)
            if not is_fort(adj, n, f_mask):
                raise RuntimeError("F_even failed fort check")
            count += 1
    return count


def check_low_fault_sharpness():
    """Verify j=1 and j=2 sharpness for all 3 <= k <= 10."""
    checks = 0
    for k in range(3, 11):
        l_seq = l_sequence(k)
        v2m = l_seq[-1]
        p_start = 2 * k + 2
        f_even_mask = mask_from_verts([2, 3, 5] + [l_seq[i] for i in range(0, len(l_seq), 2)])

        # j = 1: r = 2 upper bound (size 5)
        n1_2 = 2 * k + 4
        s1_2 = {0, 5, v2m, p_start, p_start + 1}
        if dp_min_weighted_fort(k, 2, [1 if v in s1_2 else 0 for v in range(n1_2)]) < 2:
            raise RuntimeError("j=1 r=2 upper bound failed")
        checks += 1

        # j = 1: r = 3 disjoint forts (F_even, B, C) -> Z_1 >= 6
        n1_3, adj1_3 = build_gr(k, 3)
        b1 = mask_from_verts([7, p_start, p_start + 2])
        c1 = mask_from_verts([0, 1, 6, p_start + 1])
        if not (is_fort(adj1_3, n1_3, f_even_mask) and is_fort(adj1_3, n1_3, b1) and is_fort(adj1_3, n1_3, c1)):
            raise RuntimeError("j=1 r=3 disjoint forts failed")
        if (f_even_mask & b1) != 0 or (f_even_mask & c1) != 0 or (b1 & c1) != 0:
            raise RuntimeError("j=1 r=3 forts not disjoint")
        checks += 1

        # j = 1: r in {3, 4, 5} stabilization upper bound (size 6)
        for r in (3, 4, 5):
            nr = 2 * k + 2 + r
            s1_stab = {0, 1, 2, 3, 7, p_start}
            if dp_min_weighted_fort(k, r, [1 if v in s1_stab else 0 for v in range(nr)]) < 2:
                raise RuntimeError("j=1 stabilization upper bound failed")
            checks += 1

        # j = 2: r = 4 upper bound (size 8)
        n2_4 = 2 * k + 6
        s2_4 = {2, 3, 5, 6, p_start, p_start + 1, p_start + 2, p_start + 3}
        if dp_min_weighted_fort(k, 4, [1 if v in s2_4 else 0 for v in range(n2_4)]) < 3:
            raise RuntimeError("j=2 r=4 upper bound failed")
        checks += 1

        # j = 2: r = 5 disjoint forts (F_even, B, C) -> Z_2 >= 9
        n2_5, adj2_5 = build_gr(k, 5)
        b2 = mask_from_verts([7, p_start, p_start + 2, p_start + 4])
        c2 = mask_from_verts([0, 1, 6, p_start + 1, p_start + 3])
        if not (is_fort(adj2_5, n2_5, f_even_mask) and is_fort(adj2_5, n2_5, b2) and is_fort(adj2_5, n2_5, c2)):
            raise RuntimeError("j=2 r=5 disjoint forts failed")
        if (f_even_mask & b2) != 0 or (f_even_mask & c2) != 0 or (b2 & c2) != 0:
            raise RuntimeError("j=2 r=5 forts not disjoint")
        checks += 1

        # j = 2: r in {5, 6, 7} stabilization upper bound (size 9)
        for r in (5, 6, 7):
            nr = 2 * k + 2 + r
            s2_stab = {2, 3, 5, 6, 7, p_start, p_start + 1, p_start + 2, p_start + 3}
            if dp_min_weighted_fort(k, r, [1 if v in s2_stab else 0 for v in range(nr)]) < 3:
                raise RuntimeError("j=2 stabilization upper bound failed")
            checks += 1
    return checks


def check_mid_fault_profiles():
    """Verify all five regimes for 3 <= j <= k <= 7."""
    infeas = 0
    regimes = 0
    for k in range(3, 8):
        l_seq = l_sequence(k)
        m = k - 3
        p_start = 2 * k + 2
        f_even = [2, 3, 5] + [l_seq[i] for i in range(0, len(l_seq), 2)]
        f_m1 = [2, 3, 5] + [l_seq[i] for i in range(1, len(l_seq), 2)] + [l_seq[-1]] if m >= 1 else f_even
        a_set = set([2, 3, 5] + l_seq)

        for j in range(3, k + 1):
            # 1. Infeasible: 0 <= r <= 2j - 3
            for r in range(0, 2 * j - 2):
                n, adj = build_gr(k, r)
                if r == 0:
                    fort = [0, 1, 6]
                elif (r & 1) == 1:
                    t = (r + 1) >> 1
                    fort = [7] + [p_start + 2 * i for i in range(t)]
                else:
                    t = r >> 1
                    fort = [7, p_start] + [p_start + 2 * i - 1 for i in range(1, t + 1)]
                if len(fort) > j or not is_fort(adj, n, mask_from_verts(fort)):
                    raise RuntimeError("Mid-fault infeasible fort failed")
                infeas += 1

            # 2. Finite regimes: r in {2j-2, 2j-1, 2j, 2j+1}
            d_kj = set(l_seq[: 2 * (k - j)])
            for r in (2 * j - 2, 2 * j - 1, 2 * j, 2 * j + 1):
                n, adj = build_gr(k, r)
                x_drop = ({0} | d_kj) if r <= 2 * j - 1 else ({0, 1, 7} | d_kj)
                expected_sz = (4 * j - 1) if (r == 2 * j - 2 or r == 2 * j) else (4 * j)
                if n - len(x_drop) != expected_sz:
                    raise RuntimeError("Seed set size mismatch")
                w = [0 if v in x_drop else 1 for v in range(n)]
                if dp_min_weighted_fort(k, r, w) < j + 1:
                    raise RuntimeError("Mid-fault DP survival failed")

                # Verify A = F_even U F_{m-1}
                if set(f_even) | set(f_m1) != a_set:
                    raise RuntimeError("F_even U F_{m-1} != A")
                if not (is_fort(adj, n, mask_from_verts(f_even)) and is_fort(adj, n, mask_from_verts(f_m1))):
                    raise RuntimeError("F_even or F_{m-1} not fort")

                # Verify V \ A covering forts at each regime
                p_list = [p_start + i for i in range(r)]
                if r == 2 * j - 2:
                    c_double = [0, 1, 6] + [p_list[i] for i in range(1, r, 2)]
                    if len(c_double) != j + 2 or not is_fort(adj, n, mask_from_verts(c_double)):
                        raise RuntimeError("C''_j failed at r=2j-2")
                    h_union = set()
                    for s in range(j - 1):
                        h_s = [7] + [p_list[2 * i] for i in range(s + 1)] + [p_list[2 * i + 1] for i in range(s, j - 1)]
                        if len(h_s) != j + 1 or not is_fort(adj, n, mask_from_verts(h_s)):
                            raise RuntimeError("H_s failed at r=2j-2")
                        h_union |= set(h_s)
                    if h_union != ({7} | set(p_list)):
                        raise RuntimeError("H_s union failed at r=2j-2")
                elif r == 2 * j - 1:
                    b_j = [7] + [p_list[i] for i in range(0, r, 2)]
                    c_double = [0, 1, 6] + [p_list[i] for i in range(1, r, 2)]
                    if len(b_j) != j + 1 or len(c_double) != j + 2:
                        raise RuntimeError("B_j or C''_j size failed at r=2j-1")
                    if not (is_fort(adj, n, mask_from_verts(b_j)) and is_fort(adj, n, mask_from_verts(c_double))):
                        raise RuntimeError("B_j or C''_j fort failed at r=2j-1")
                elif r == 2 * j:
                    b0 = [7, p_list[0]] + [p_list[i] for i in range(1, r, 2)]
                    c0 = [0, 1, 6, p_list[0]] + [p_list[i] for i in range(2, r, 2)]
                    if len(b0) != j + 2 or len(c0) != j + 3:
                        raise RuntimeError("B'_0 or C'_0 size failed at r=2j")
                    if not (is_fort(adj, n, mask_from_verts(b0)) and is_fort(adj, n, mask_from_verts(c0))):
                        raise RuntimeError("B'_0 or C'_0 fort failed at r=2j")
                else:
                    b_s = [7] + [p_list[i] for i in range(0, r, 2)]
                    c_s = [0, 1, 6] + [p_list[i] for i in range(1, r, 2)]
                    if len(b_s) != j + 2 or len(c_s) != j + 3:
                        raise RuntimeError("B_stab or C_stab size failed at r=2j+1")
                    if not (is_fort(adj, n, mask_from_verts(b_s)) and is_fort(adj, n, mask_from_verts(c_s))):
                        raise RuntimeError("B_stab or C_stab fort failed at r=2j+1")
                regimes += 1
    return infeas, regimes


def check_k3_exhaustive():
    """Exhaustive cross-check of exact Z_j(G_r^(3)) for j in {1,2,3}, 0 <= r <= 7."""
    expected = {
        1: [5, 6, 5, 6, 6, 6, 6, 6],
        2: [7, -1, 8, 9, 8, 9, 9, 9],
        3: [-1, -1, -1, -1, 11, 12, 11, 12],
    }
    checked = 0
    for r in range(8):
        n = 8 + r
        max_f = dp_min_weighted_fort(3, r, [1] * n)
        for j in (1, 2, 3):
            exp_val = expected[j][r]
            if exp_val == -1:
                if max_f >= j + 1:
                    raise RuntimeError("Expected +inf at k=3")
            else:
                if max_f < j + 1:
                    raise RuntimeError("Expected finite at k=3")
                # Check exp_val is achievable and exp_val - 1 is impossible
                x_ok = n - exp_val
                x_fail = x_ok + 1
                found_ok = False
                for comb in itertools.combinations(range(n), x_ok):
                    w = [0 if v in comb else 1 for v in range(n)]
                    if dp_min_weighted_fort(3, r, w) >= j + 1:
                        found_ok = True
                        break
                if not found_ok:
                    raise RuntimeError("Upper bound not achieved in exhaustive k=3 check")
                for comb in itertools.combinations(range(n), x_fail):
                    w = [0 if v in comb else 1 for v in range(n)]
                    if dp_min_weighted_fort(3, r, w) >= j + 1:
                        raise RuntimeError("Lower bound violated in exhaustive k=3 check")
            checked += 1
    return checked


def check_negative_controls():
    """Verify 3 negative controls are properly rejected."""
    # Control 1: drop vertex 0 from S_{1,2}^{(3)} -> fails j=1
    s1_bad = {5, 4, 8, 9}
    if dp_min_weighted_fort(3, 2, [1 if v in s1_bad else 0 for v in range(10)]) >= 2:
        raise RuntimeError("Negative control 1 unexpectedly passed")

    # Control 2: drop vertex 2 from S_{2,4}^{(3)} -> fails j=2
    s2_bad = {3, 5, 6, 8, 9, 10, 11}
    if dp_min_weighted_fort(3, 4, [1 if v in s2_bad else 0 for v in range(12)]) >= 3:
        raise RuntimeError("Negative control 2 unexpectedly passed")

    # Control 3: j = k + 1 = 4 at k = 3, r = 7 -> all-ones seed set fails
    if dp_min_weighted_fort(3, 7, [1] * 15) >= 5:
        raise RuntimeError("Negative control 3 unexpectedly passed")
    return 3


def main():
    above = check_above_k_infeasible()
    low = check_low_fault_sharpness()
    infeas, regimes = check_mid_fault_profiles()
    k3_ex = check_k3_exhaustive()
    ctrls = check_negative_controls()
    sys.stdout.write(
        f"CROSS_FAULT_UNIVERSALITY_PASS above_k={above} low_j={low} "
        f"mid_infeas={infeas} mid_regimes={regimes} k3_exhaustive={k3_ex} neg_ctrl={ctrls}\n"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
