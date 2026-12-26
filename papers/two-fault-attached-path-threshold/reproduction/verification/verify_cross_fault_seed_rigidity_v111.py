"""Independent pure-integer verifier for Theorem 6 (cross-fault optimal seed classification).

Verifies:
1. Structural fort families (F_even, F_t, K_u, H_s, B_j, C''_j, B'_0j, C'_0j, D) for 3 <= j <= k <= 12.
2. Exhaustive A-projection check over all (2k-2 choose 2s) subsets of A for 3 <= j <= k <= 7,
   confirming that ONLY the monotone-pair sets X_A satisfy |X_A cap F| <= s (for |F|=k+1)
   and |X_A cap K_u| <= s+1 (for |K_u|=k+2), with exact count C(2k-j-3, 2(k-j)).
3. Full DP survival verification of EVERY predicted optimal seed set S = V(G_r^(k)) \\ (X_A U X_ext)
   across all 3 <= j <= k <= 7 and r in {2j-2, 2j-1, 2j}.
4. Unconstrained full-subset brute-force cross-check at k=3 (j=3, r=4..6) and k=4 (j=3,4, r=2j-2..2j).
5. Three negative controls (F_t violation, K_u crossing-pair violation, and exterior-complement violation).

Pure integer and bitmask arithmetic only (0 floats, 0 divisions, 0 asserts).
"""

import itertools
import math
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


def l_vertex(idx):
    """Return vertex ID for v_idx in L = (v_0, ..., v_{2m})."""
    if idx == 0:
        return 4
    return 7 + idx


def chain_transfer(weights, beta_l, beta_r):
    """Exact bounded-state chain DP along (u_1, ..., u_l) with endpoint bits (beta_l, beta_r)."""
    inf = 1 << 60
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
        skey = (f << 2) | (b << 1) | h
        if cur < summary[skey]:
            summary[skey] = cur
    return summary


def dp_min_weighted_fort(k, r, weights):
    """O(k + r) exact minimum weighted fort oracle on G_r^(k)."""
    inf = 1 << 60
    m = k - 3
    p_start = 2 * k + 2
    p_weights = [weights[p_start + i] for i in range(r)]
    l_weights = [weights[4]] + [weights[8 + i] for i in range(2 * m)]

    core_adj = [0] * 7
    for u, v in CORE_BASE_EDGES:
        iu = CORE_IDX[u]
        iv = CORE_IDX[v]
        core_adj[iu] |= 1 << iv
        core_adj[iv] |= 1 << iu

    p_tables = {}
    if r >= 1:
        for b0 in (0, 1):
            for b1 in (0, 1):
                p_tables[(b0, b1)] = chain_transfer(p_weights, b0, b1)

    l_tables = {}
    for b3 in (0, 1):
        l_tables[b3] = chain_transfer(l_weights, b3, 0)

    best = inf
    for sigma in range(128):
        core_cost = 0
        for idx, v in enumerate(CORE_VERTS):
            if (sigma >> idx) & 1:
                core_cost += weights[v]
        b0 = (sigma >> 0) & 1
        b1 = (sigma >> 1) & 1
        b3 = (sigma >> 3) & 1
        ltab = l_tables[b3]

        if r == 0:
            p_opts = [(b1, b0, 0, 0)]
        else:
            ptab = p_tables[(b0, b1)]
            p_opts = []
            for skey in range(8):
                pc = ptab[skey]
                if pc < inf:
                    p_opts.append(((skey >> 2) & 1, (skey >> 1) & 1, skey & 1, pc))

        for f_p, b_p, h_p, p_cost in p_opts:
            for lkey in range(8):
                l_cost = ltab[lkey]
                if l_cost >= inf:
                    continue
                f_l = (lkey >> 2) & 1
                h_l = lkey & 1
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
                    tot = core_cost + p_cost + l_cost
                    if tot < best:
                        best = tot
    return best


def set_to_mask(verts):
    mask = 0
    for v in verts:
        mask |= 1 << v
    return mask


def mask_min_fort_size(k, r, x_verts):
    """Return minimum size of F \\ X over all nonempty forts F, via DP."""
    n = 2 * k + 2 + r
    weights = [1] * n
    for v in x_verts:
        weights[v] = 0
    return dp_min_weighted_fort(k, r, weights)


def a_fort_masks(k):
    """Return F_even, F_t (0 <= t <= m-1), and K_u (0 <= u <= m-1) as bitmasks."""
    m = k - 3
    base = {2, 3, 5}
    f_even = set_to_mask(base | {l_vertex(2 * i) for i in range(m + 1)})
    f_t_list = []
    k_u_list = []
    for t in range(m):
        ft = (
            base
            | {l_vertex(2 * i + 1) for i in range(t + 1)}
            | {l_vertex(2 * i) for i in range(t + 1, m + 1)}
        )
        f_t_list.append(set_to_mask(ft))
        ku = (
            base
            | {l_vertex(2 * i) for i in range(t + 1)}
            | {l_vertex(2 * i + 1) for i in range(t, m)}
            | {l_vertex(2 * m)}
        )
        k_u_list.append(set_to_mask(ku))
    return f_even, f_t_list, k_u_list


def verify_structural_forts():
    """Verify F_even, F_t, K_u, and all exterior lower-bound forts for 3 <= j <= k <= 12."""
    checked = 0
    for k in range(3, 13):
        m = k - 3
        f_even, f_t_list, k_u_list = a_fort_masks(k)
        for j in range(3, k + 1):
            for r in (2 * j - 2, 2 * j - 1, 2 * j):
                n, adj = build_gr(k, r)
                if not is_fort(adj, n, f_even) or f_even.bit_count() != k + 1:
                    sys.exit(f"F_even fort failure at k={k}, j={j}, r={r}")
                checked += 1
                for ft in f_t_list:
                    if not is_fort(adj, n, ft) or ft.bit_count() != k + 1:
                        sys.exit(f"F_t fort failure at k={k}, j={j}, r={r}")
                    checked += 1
                for ku in k_u_list:
                    if not is_fort(adj, n, ku) or ku.bit_count() != k + 2:
                        sys.exit(f"K_u fort failure at k={k}, j={j}, r={r}")
                    checked += 1

                p_start = 2 * k + 2
                if r == 2 * j - 2:
                    for s_idx in range(j - 1):
                        hs = {7} | {p_start + 2 * i for i in range(s_idx + 1)} | {
                            p_start + 2 * i + 1 for i in range(s_idx, j - 1)
                        }
                        if not is_fort(adj, n, set_to_mask(hs)) or len(hs) != j + 1:
                            sys.exit(f"H_s failure at k={k}, j={j}, s={s_idx}")
                        checked += 1
                    c_dp = {0, 1, 6} | {p_start + 2 * i + 1 for i in range(j - 1)}
                    if not is_fort(adj, n, set_to_mask(c_dp)) or len(c_dp) != j + 2:
                        sys.exit(f"C''_j failure at k={k}, j={j}")
                    checked += 1
                elif r == 2 * j - 1:
                    b_j = {7} | {p_start + 2 * i for i in range(j)}
                    c_dp = {0, 1, 6} | {p_start + 2 * i + 1 for i in range(j - 1)}
                    if not is_fort(adj, n, set_to_mask(b_j)) or len(b_j) != j + 1:
                        sys.exit(f"B_j failure at k={k}, j={j}")
                    if not is_fort(adj, n, set_to_mask(c_dp)) or len(c_dp) != j + 2:
                        sys.exit(f"C''_j failure at k={k}, j={j}, r=2j-1")
                    checked += 2
                elif r == 2 * j:
                    for s_idx in range(j):
                        bs = (
                            {7}
                            | {p_start + 2 * i for i in range(s_idx + 1)}
                            | {p_start + 2 * i + 1 for i in range(s_idx, j)}
                        )
                        if not is_fort(adj, n, set_to_mask(bs)) or len(bs) != j + 2:
                            sys.exit(f"B_s failure at k={k}, j={j}, s={s_idx}")
                        checked += 1
                    for c_idx in range(j + 1):
                        cj = (
                            {0, 1, 6}
                            | {p_start + 2 * i + 1 for i in range(c_idx)}
                            | {p_start + 2 * i for i in range(c_idx, j)}
                        )
                        if not is_fort(adj, n, set_to_mask(cj)) or len(cj) != j + 3:
                            sys.exit(f"C_j failure at k={k}, j={j}, idx={c_idx}")
                        checked += 1
                    d_fort = {2, 5, 6, 7} | {l_vertex(2 * i) for i in range(m + 1)}
                    if not is_fort(adj, n, set_to_mask(d_fort)) or len(d_fort) != k + 2:
                        sys.exit(f"D fort failure at k={k}, j={j}")
                    checked += 1
    return checked


def monotone_pair_xa_list(k, s):
    """Generate all valid X_A sets via strict bijection 0 <= c_1 < ... < c_{2s} <= m+s-1."""
    m = k - 3
    if s == 0:
        return [()]
    res = []
    for comb in itertools.combinations(range(m + s), 2 * s):
        verts = []
        for i in range(s):
            a_i = comb[2 * i] - i
            b_i = comb[2 * i + 1] - (i + 1)
            verts.append(l_vertex(2 * a_i))
            verts.append(l_vertex(2 * b_i + 1))
        res.append(tuple(sorted(verts)))
    return res


def verify_a_projection_and_dp_classification():
    """Verify exact A-projection and full DP survival for all 3 <= j <= k <= 7."""
    total_xa_checked = 0
    total_dp_checked = 0
    for k in range(3, 8):
        m = k - 3
        a_verts = [2, 3, 5] + [l_vertex(i) for i in range(2 * m + 1)]
        f_even, f_t_list, k_u_list = a_fort_masks(k)
        f_m_minus_1 = f_t_list[-1] if f_t_list else f_even

        for j in range(3, k + 1):
            s = k - j
            expected_xa_count = math.comb(2 * k - j - 3, 2 * s)
            predicted_xa = set(monotone_pair_xa_list(k, s))
            if len(predicted_xa) != expected_xa_count:
                sys.exit(f"Bijection count mismatch at k={k}, j={j}: {len(predicted_xa)} != {expected_xa_count}")

            # Exhaustively filter all subsets of A of size 2*s against {F_even, F_t, K_u}
            surviving_xa = set()
            for sub in itertools.combinations(a_verts, 2 * s):
                total_xa_checked += 1
                mask = set_to_mask(sub)
                if (mask & f_even).bit_count() > s:
                    continue
                if (mask & f_m_minus_1).bit_count() > s:
                    continue
                ok = True
                for ft in f_t_list:
                    if (mask & ft).bit_count() > s:
                        ok = False
                        break
                if not ok:
                    continue
                for ku in k_u_list:
                    if (mask & ku).bit_count() > s + 1:
                        ok = False
                        break
                if ok:
                    surviving_xa.add(tuple(sorted(sub)))

            if surviving_xa != predicted_xa:
                sys.exit(
                    f"A-projection mismatch at k={k}, j={j}: "
                    f"surviving={len(surviving_xa)}, predicted={len(predicted_xa)}"
                )

            # Verify every predicted (X_A, X_ext) passes DP survival at all three finite regimes
            for r in (2 * j - 2, 2 * j - 1, 2 * j):
                p_start = 2 * k + 2
                if r == 2 * j - 2:
                    x_exts = [(0,), (1,), (6,)]
                elif r == 2 * j - 1:
                    x_exts = [(0,), (1,), (6,)] + [(p_start + 2 * i + 1,) for i in range(j - 1)]
                else:
                    x_exts = [(0, 1, 7)]

                for xa in sorted(predicted_xa):
                    for xext in x_exts:
                        total_dp_checked += 1
                        x_full = xa + xext
                        if mask_min_fort_size(k, r, x_full) < j + 1:
                            sys.exit(f"Predicted optimum failed DP at k={k}, j={j}, r={r}, X={x_full}")

    return total_xa_checked, total_dp_checked


def verify_unconstrained_bruteforce():
    """Full unconstrained (n choose |X|) cross-check at k=3 (j=3) and k=4 (j=3,4)."""
    cases = [
        (3, 3, 4, 1, 3),
        (3, 3, 5, 1, 5),
        (3, 3, 6, 3, 1),
        (4, 4, 6, 1, 3),
        (4, 4, 7, 1, 6),
        (4, 4, 8, 3, 1),
        (4, 3, 4, 3, 3),
        (4, 3, 5, 3, 5),
        (4, 3, 6, 5, 1),
    ]
    checked = 0
    for k, j, r, x_size, expected_count in cases:
        n = 2 * k + 2 + r
        s = k - j
        predicted_xa = set(monotone_pair_xa_list(k, s))
        p_start = 2 * k + 2
        if r == 2 * j - 2:
            x_exts = [(0,), (1,), (6,)]
        elif r == 2 * j - 1:
            x_exts = [(0,), (1,), (6,)] + [(p_start + 2 * i + 1,) for i in range(j - 1)]
        else:
            x_exts = [(0, 1, 7)]
        expected_set = {tuple(sorted(xa + xext)) for xa in predicted_xa for xext in x_exts}
        if len(expected_set) != expected_count:
            sys.exit(f"Expected count mismatch at k={k}, j={j}, r={r}")

        found = set()
        for sub in itertools.combinations(range(n), x_size):
            checked += 1
            if mask_min_fort_size(k, r, sub) >= j + 1:
                found.add(sub)
        if found != expected_set:
            sys.exit(f"Brute-force optimum mismatch at k={k}, j={j}, r={r}: {len(found)} vs {len(expected_set)}")
    return checked


def verify_negative_controls():
    """Verify that F_t violations, K_u crossing-pair violations, and bad X_ext fail."""
    # Control 1: k=5, j=3 (s=2), a_1=1, b_1=0, a_2=2, b_2=2 -> violates F_0 (a_1 > b_1)
    x_ctrl1 = (l_vertex(2), l_vertex(1), l_vertex(4), l_vertex(5), 0)
    if mask_min_fort_size(5, 4, x_ctrl1) >= 4:
        sys.exit("Negative control 1 unexpectedly passed")

    # Control 2: k=6, j=4 (s=2), a_1=0, a_2=1, b_1=1, b_2=2 -> crossing pair violates K_1
    x_ctrl2 = (l_vertex(0), l_vertex(2), l_vertex(3), l_vertex(5), 0)
    if mask_min_fort_size(6, 6, x_ctrl2) >= 5:
        sys.exit("Negative control 2 unexpectedly passed")

    # Control 3: k=5, j=3 (s=2), valid X_A = {v_0, v_1, v_2, v_3} with invalid X_ext = {7} at r=4
    x_ctrl3 = (l_vertex(0), l_vertex(1), l_vertex(2), l_vertex(3), 7)
    if mask_min_fort_size(5, 4, x_ctrl3) >= 4:
        sys.exit("Negative control 3 unexpectedly passed")

    return 3


def main():
    struct_cnt = verify_structural_forts()
    xa_cnt, dp_cnt = verify_a_projection_and_dp_classification()
    bf_cnt = verify_unconstrained_bruteforce()
    neg_cnt = verify_negative_controls()
    print(f"STRUCTURAL_FORTS_VERIFIED={struct_cnt}")
    print(f"A_PROJECTION_SUBSETS_EXHAUSTED={xa_cnt}")
    print(f"PREDICTED_OPTIMA_DP_VERIFIED={dp_cnt}")
    print(f"UNCONSTRAINED_BRUTEFORCE_SUBSETS={bf_cnt}")
    print(f"NEGATIVE_CONTROLS_REJECTED={neg_cnt}")
    print("CROSS_FAULT_SEED_RIGIDITY_V111_PASS")


if __name__ == "__main__":
    main()
