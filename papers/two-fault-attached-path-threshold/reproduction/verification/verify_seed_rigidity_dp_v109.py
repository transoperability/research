"""Pure-integer verification of Optimal Seed Rigidity and O(k+r) Weighted Fort DP."""


def build_qk(k):
    """Return (n_ext, edges) for the (2k+2)-vertex exterior Q^{(k)} (k >= 3)."""
    edges = [
        (0, 2), (0, 3), (0, 7),
        (1, 6), (1, 7),
        (2, 5), (2, 6),
        (3, 4), (3, 6),
    ]
    n_ext = 2 * k + 2
    prev = 4
    for v in range(8, n_ext):
        edges.append((prev, v))
        prev = v
    return n_ext, edges


def build_gr(k, r):
    """Return (n_total, adj_masks) for G_r^{(k)} with r internal path vertices."""
    n_ext, edges = build_qk(k)
    n_total = n_ext + r
    adj = [0] * n_total
    for a, b in edges:
        adj[a] |= 1 << b
        adj[b] |= 1 << a
    if r > 0:
        adj[0] |= 1 << n_ext
        adj[n_ext] |= 1 << 0
        for i in range(r - 1):
            u = n_ext + i
            v = n_ext + i + 1
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        last = n_ext + r - 1
        adj[last] |= 1 << 1
        adj[1] |= 1 << last
    else:
        adj[0] |= 1 << 1
        adj[1] |= 1 << 0
    return n_total, adj


def is_fort(n_total, adj, mask):
    """Return True iff mask is a nonempty fort in (n_total, adj)."""
    if mask == 0:
        return False
    for u in range(n_total):
        if not ((mask >> u) & 1):
            if (adj[u] & mask).bit_count() == 1:
                return False
    return True


def chain_transfer(chain_weights, left_bit, right_bit):
    """Return dict {(first_bit, last_bit, nonempty): min_cost} for a degree-2 chain."""
    if not chain_weights:
        return {(right_bit, left_bit, 0): 0}
    dp = {}
    w0 = chain_weights[0]
    for c0 in (0, 1):
        st = (left_bit, c0, c0, c0)
        dp[st] = w0 * c0
    for idx in range(1, len(chain_weights)):
        wi = chain_weights[idx]
        ndp = {}
        for (a, b, f, h), cost in dp.items():
            for c in (0, 1):
                if b == 1 or a == c:
                    nst = (b, c, f, h | c)
                    ncost = cost + wi * c
                    if nst not in ndp or ncost < ndp[nst]:
                        ndp[nst] = ncost
        dp = ndp
    out = {}
    for (a, b, f, h), cost in dp.items():
        if b == 1 or a == right_bit:
            key = (f, b, h)
            if key not in out or cost < out[key]:
                out[key] = cost
    return out


CORE_VERTS = (0, 1, 2, 3, 5, 6, 7)
CORE_BASE_EDGES = (
    (0, 2), (0, 3), (0, 7),
    (1, 6), (1, 7),
    (2, 5), (2, 6),
    (3, 6),
)


def dp_min_weighted_fort(k, r, weights):
    """Compute min_{F != empty fort} sum_{v in F} weights[v] in O(k + r) operations."""
    n_ext = 2 * k + 2
    n_total = n_ext + r
    if len(weights) != n_total:
        raise RuntimeError("Weight vector length mismatch")
    core_adj = [0] * 7
    v_to_c = {v: idx for idx, v in enumerate(CORE_VERTS)}
    for u, v in CORE_BASE_EDGES:
        iu = v_to_c[u]
        iv = v_to_c[v]
        core_adj[iu] |= 1 << iv
        core_adj[iv] |= 1 << iu
    # At r == 0, the attached path is the direct edge (0,1): f_P = b1, b_P = b0.

    p_weights = [weights[n_ext + i] for i in range(r)]
    l_verts = [4] + list(range(8, n_ext))
    l_weights = [weights[v] for v in l_verts]

    best = None
    for core_mask in range(128):
        core_cost = 0
        for idx, v in enumerate(CORE_VERTS):
            if (core_mask >> idx) & 1:
                core_cost += weights[v]
        b0 = core_mask & 1
        b1 = (core_mask >> 1) & 1
        b3 = (core_mask >> 3) & 1

        p_tab = chain_transfer(p_weights, b0, b1)
        l_tab = chain_transfer(l_weights, b3, 0)

        for (pf, pb, ph), p_cost in p_tab.items():
            for (lf, lb, lh), l_cost in l_tab.items():
                if core_mask == 0 and ph == 0 and lh == 0:
                    continue
                ok = True
                for idx in range(7):
                    if not ((core_mask >> idx) & 1):
                        deg_f = (core_adj[idx] & core_mask).bit_count()
                        if idx == 0:
                            deg_f += pf
                        elif idx == 1:
                            deg_f += pb
                        elif idx == 3:
                            deg_f += lf
                        if deg_f == 1:
                            ok = False
                            break
                if ok:
                    tot = core_cost + p_cost + l_cost
                    if best is None or tot < best:
                        best = tot
    if best is None:
        raise RuntimeError("No fort found by DP")
    return best


def brute_min_weighted_fort(k, r, weights):
    """Brute-force min weighted fort over all 2^n subsets (small n only)."""
    n_total, adj = build_gr(k, r)
    best = None
    for mask in range(1, 1 << n_total):
        if is_fort(n_total, adj, mask):
            tot = 0
            for v in range(n_total):
                if (mask >> v) & 1:
                    tot += weights[v]
            if best is None or tot < best:
                best = tot
    if best is None:
        raise RuntimeError("No fort found by brute force")
    return best


def deterministic_weight_vector(n_total, seed_idx):
    """Generate a deterministic nonnegative integer weight vector."""
    if seed_idx == 0:
        return [1] * n_total
    if seed_idx == 1:
        return [((v * 17 + 5) % 13) for v in range(n_total)]
    if seed_idx == 2:
        return [((v * 31 + seed_idx) % 7) + 1 for v in range(n_total)]
    return [((v * (seed_idx + 3) + 1) % 5) for v in range(n_total)]


def check_dp_vs_brute():
    """Compare O(k+r) DP against brute-force fort enumeration."""
    checked = 0
    for k in (3, 4):
        for r in range(2 * k + 2):
            n_total = 2 * k + 2 + r
            if n_total > 16:
                continue
            for s in range(6):
                w = deterministic_weight_vector(n_total, s)
                d_dp = dp_min_weighted_fort(k, r, w)
                d_bf = brute_min_weighted_fort(k, r, w)
                if d_dp != d_bf:
                    raise RuntimeError(
                        f"DP mismatch at k={k}, r={r}, s={s}: {d_dp} != {d_bf}"
                    )
                checked += 1
    return checked


def check_rigidity_exhaustive():
    """Verify exact optimal seed sets in the three regimes for k=3..8."""
    counts = []
    for k in range(3, 9):
        n_ext = 2 * k + 2
        a_set = {2, 3, 5, 4} | set(range(8, n_ext))
        # Regime r = 2k - 2: |X| = 1
        r1 = 2 * k - 2
        n1 = n_ext + r1
        opt1 = []
        for x in range(n1):
            if x in a_set:
                continue
            w = [0 if v == x else 1 for v in range(n1)]
            if dp_min_weighted_fort(k, r1, w) >= k + 1:
                opt1.append(x)
        if opt1 != [0, 1, 6]:
            raise RuntimeError(f"Regime 2k-2 mismatch at k={k}: {opt1}")

        # Regime r = 2k - 1: |X| = 1
        r2 = 2 * k - 1
        n2 = n_ext + r2
        opt2 = []
        for x in range(n2):
            if x in a_set:
                continue
            w = [0 if v == x else 1 for v in range(n2)]
            if dp_min_weighted_fort(k, r2, w) >= k + 1:
                opt2.append(x)
        expected2 = [0, 1, 6] + [n_ext + (2 * j - 1) for j in range(1, k)]
        if opt2 != expected2:
            raise RuntimeError(f"Regime 2k-1 mismatch at k={k}: {opt2} != {expected2}")

        # Regime r = 2k: |X| = 3
        r3 = 2 * k
        n3 = n_ext + r3
        cand = [v for v in range(n3) if v not in a_set]
        opt3 = []
        nc = len(cand)
        for i in range(nc):
            for j in range(i + 1, nc):
                for l in range(j + 1, nc):
                    triple = (cand[i], cand[j], cand[l])
                    w = [0 if v in triple else 1 for v in range(n3)]
                    if dp_min_weighted_fort(k, r3, w) >= k + 1:
                        opt3.append(triple)
        if opt3 != [(0, 1, 7)]:
            raise RuntimeError(f"Regime 2k mismatch at k={k}: {opt3}")

        counts.append((len(opt1), len(opt2), len(opt3)))
    return counts


def check_r2k_structural_forts():
    """Verify B_s, C_j, and D are forts in G_{2k}^{(k)} for k=3..25."""
    checked = 0
    for k in range(3, 26):
        n_ext, _ = build_qk(k)
        r = 2 * k
        n_total, adj = build_gr(k, r)
        p_verts = [n_ext + i for i in range(r)]
        # B_s for 0 <= s <= k - 1
        for s in range(k):
            bs = [7] + [p_verts[2 * i] for i in range(s + 1)] + [p_verts[2 * i + 1] for i in range(s, k)]
            if len(bs) != k + 2:
                raise RuntimeError(f"B_s size mismatch at k={k}, s={s}")
            mask = sum(1 << v for v in bs)
            if not is_fort(n_total, adj, mask):
                raise RuntimeError(f"B_s not a fort at k={k}, s={s}")
            checked += 1
        # C_j for 0 <= j <= k
        for j in range(k + 1):
            cj = [0, 1, 6] + [p_verts[2 * i + 1] for i in range(j)] + [p_verts[2 * i] for i in range(j, k)]
            if len(cj) != k + 3:
                raise RuntimeError(f"C_j size mismatch at k={k}, j={j}")
            mask = sum(1 << v for v in cj)
            if not is_fort(n_total, adj, mask):
                raise RuntimeError(f"C_j not a fort at k={k}, j={j}")
            checked += 1
        # D
        m = k - 3
        pendant = [4] + list(range(8, n_ext))
        d_set = [2, 5, 6, 7] + [pendant[2 * i] for i in range(m + 1)]
        if len(d_set) != k + 2:
            raise RuntimeError(f"D size mismatch at k={k}")
        d_mask = sum(1 << v for v in d_set)
        if not is_fort(n_total, adj, d_mask):
            raise RuntimeError(f"D not a fort at k={k}")
        checked += 1
    return checked


def check_negative_controls():
    """Verify threshold violations and invalid fort controls are rejected."""
    # Control 1: X = {0, 6, 7} at k=3, r=6 fails (needs k+1=4, gets <= 3)
    n1 = 2 * 3 + 2 + 6
    w1 = [0 if v in (0, 6, 7) else 1 for v in range(n1)]
    if dp_min_weighted_fort(3, 6, w1) >= 4:
        raise RuntimeError("Negative control 1 unexpectedly passed")

    # Control 2: X = {p_1} (vertex 8) at k=3, r=5 fails
    n2 = 2 * 3 + 2 + 5
    w2 = [0 if v == 8 else 1 for v in range(n2)]
    if dp_min_weighted_fort(3, 5, w2) >= 4:
        raise RuntimeError("Negative control 2 unexpectedly passed")

    # Control 3: Mutated D \ {2} at k=3, r=6 is not a fort
    n_total, adj = build_gr(3, 6)
    mut_mask = (1 << 5) | (1 << 6) | (1 << 7) | (1 << 4)
    if is_fort(n_total, adj, mut_mask):
        raise RuntimeError("Negative control 3 unexpectedly passed")
    return 3


def main():
    dp_checked = check_dp_vs_brute()
    counts = check_rigidity_exhaustive()
    forts_checked = check_r2k_structural_forts()
    neg_ctrl = check_negative_controls()
    print(
        f"SEED_RIGIDITY_DP_PASS dp_vs_brute={dp_checked} "
        f"rigidity_k3_to_8={len(counts)} forts_k3_to_25={forts_checked} "
        f"neg_ctrl={neg_ctrl}"
    )


if __name__ == "__main__":
    main()
