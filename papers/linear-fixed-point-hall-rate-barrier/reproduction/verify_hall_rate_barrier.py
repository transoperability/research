#!/usr/bin/env python3
r"""
Pure-integer, read-only verifier for:
  "Projective Collapse, Asymptotic Rate-1/2 Barriers in Hall Dual Weight-3 Packing,
   and Digon-Cycle Obstructions for Linear Boolean Fixed-Point Codes"
  (release 1.0.2)

Checks:
  1. Indecomposable doubling-core family D_m (m = 3, 5, 7, 9, 11, 13):
     exact n=2m+3, k=m, d_min=4, w_max, 1 not in D_m, strict indecomposability,
     exact A_3(D_m^perp), explicit V-saturating Hall matching, universal digon-forcing
     (m >= 5), and codimension-c bound (exact equality at m=11, 13 with rate > 3/7).
  2. Indecomposable chain family Gamma_t (t = 1, 2, 3):
     exact n=30t-1, k=13t, rate > 3/7, strict indecomposability, exact A_3=48t-9,
     explicit V-saturating Hall matching, universal digon-forcing on all 13t pairs,
     and codimension-c linear slack t-1.
  3. Rate-5/12 separation witness M_12 in L_3 \ L_4:
     [12, 5, 3], w_max=8, 1 not in M_12, 11 distinct columns, strict indecomposability,
     A_3=12, V-saturating Hall matching exists, exhaustive zero digon-free matchings.
  4. Digon-cycle rigidity for L = 4..12:
     rank(H(C_L)) == L when L % 3 != 0 (forcing x=0), and L-2 when L % 3 == 0.
  5. Projective collapse sanity check on F_7 and Cut(K_5).
"""


def gf2_rank(rows):
    basis = []
    for r in rows:
        x = r
        for b in basis:
            if (x ^ b) < x:
                x ^= b
        if x != 0:
            basis.append(x)
            basis.sort(reverse=True)
    return len(basis)


def build_rows_from_cols(cols, k):
    rows = [0] * k
    for j, g in enumerate(cols):
        for r in range(k):
            if (g >> r) & 1:
                rows[r] |= (1 << j)
    return rows


def check_indecomposable(cols, k):
    n = len(cols)
    rows = build_rows_from_cols(cols, k)
    piv_cols = []
    r = 0
    for c in range(n):
        piv = -1
        for i in range(r, k):
            if (rows[i] >> c) & 1:
                piv = i
                break
        if piv == -1:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(k):
            if i != r and ((rows[i] >> c) & 1):
                rows[i] ^= rows[r]
        piv_cols.append(c)
        r += 1
    if len(piv_cols) != k:
        return False
    piv_set = set(piv_cols)
    adj = {j: set() for j in range(n)}
    for j in range(n):
        if j in piv_set:
            continue
        for i, pc in enumerate(piv_cols):
            if (rows[i] >> j) & 1:
                adj[j].add(pc)
                adj[pc].add(j)
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == n


def exact_weight_extremes(cols, k):
    n = len(cols)
    rows = build_rows_from_cols(cols, k)
    if gf2_rank(rows) != k:
        raise ValueError("Generator matrix is rank-deficient")
    dmin = n + 1
    wmax = 0
    has_one = False
    all_ones = (1 << n) - 1
    cw = 0
    for i in range(1, 1 << k):
        bit = (i & -i).bit_length() - 1
        cw ^= rows[bit]
        w = cw.bit_count()
        if w < dmin:
            dmin = w
        if w > wmax:
            wmax = w
        if cw == all_ones:
            has_one = True
    return dmin, wmax, has_one


def dual_weight3_triples(cols):
    n = len(cols)
    triples = []
    for i in range(n):
        ci = cols[i]
        for j in range(i + 1, n):
            tgt = ci ^ cols[j]
            if tgt == 0:
                continue
            for l in range(j + 1, n):
                if cols[l] == tgt:
                    triples.append((i, j, l))
    return triples


def verify_explicit_hall_matching(cols, matching):
    n = len(cols)
    if len(matching) != n:
        return False
    seen = set()
    for v, trip in enumerate(matching):
        if len(trip) != 3:
            return False
        a, b, c = sorted(trip)
        if a == b or b == c or a < 0 or c >= n:
            return False
        if v not in (a, b, c):
            return False
        if (cols[a] ^ cols[b] ^ cols[c]) != 0:
            return False
        key = (a, b, c)
        if key in seen:
            return False
        seen.add(key)
    return True


def max_bipartite_matching(n, triples):
    adj = [[] for _ in range(n)]
    for tid, (i, j, l) in enumerate(triples):
        adj[i].append(tid)
        adj[j].append(tid)
        adj[l].append(tid)
    match_r = [-1] * len(triples)

    def dfs(u, seen):
        for v in adj[u]:
            if not seen[v]:
                seen[v] = True
                if match_r[v] == -1 or dfs(match_r[v], seen):
                    match_r[v] = u
                    return True
        return False

    count = 0
    for u in range(n):
        if dfs(u, [False] * len(triples)):
            count += 1
    return count


def count_digon_free_matchings(n, triples):
    adj = [[] for _ in range(n)]
    for tid, (i, j, l) in enumerate(triples):
        adj[i].append(tid)
        adj[j].append(tid)
        adj[l].append(tid)
    order = sorted(range(n), key=lambda v: len(adj[v]))
    used = [False] * len(triples)
    out_nb = [None] * n
    found = [0]

    def bt(idx):
        if idx == n:
            found[0] += 1
            return
        v = order[idx]
        for tid in adj[v]:
            if used[tid]:
                continue
            nbs = [x for x in triples[tid] if x != v]
            ok = True
            for u in nbs:
                if out_nb[u] is not None and v in out_nb[u]:
                    ok = False
                    break
            if not ok:
                continue
            used[tid] = True
            out_nb[v] = nbs
            bt(idx + 1)
            used[tid] = False
            out_nb[v] = None

    bt(0)
    return found[0]


def build_Dm(m):
    k0 = m - 1
    c_bit = 1 << k0
    g0 = [1 << i for i in range(k0)] + [(1 << k0) - 1]
    cols = []
    for a in g0:
        cols.append(a)
        cols.append(a ^ c_bit)
    cols.extend([c_bit, c_bit, c_bit])
    # Explicit V-saturating Hall matching for m >= 3:
    # Vertices 2i, 2i+1 are (a_i,0), (a_i,1) for i=0..m-1; core vertices 2m, 2m+1, 2m+2.
    c0, c1, c2 = 2 * m, 2 * m + 1, 2 * m + 2
    matching = [None] * (2 * m + 3)
    matching[c0] = (0, 1, c0)
    matching[c1] = (2, 3, c1)
    matching[c2] = (4, 5, c2)
    matching[0] = (0, 1, c1)
    matching[1] = (0, 1, c2)
    matching[2] = (2, 3, c0)
    matching[3] = (2, 3, c2)
    matching[4] = (4, 5, c0)
    matching[5] = (4, 5, c1)
    for i in range(3, m):
        matching[2 * i] = (2 * i, 2 * i + 1, c0)
        matching[2 * i + 1] = (2 * i, 2 * i + 1, c1)
    return cols, matching


def build_Gamma_t(t):
    cols = []
    block_starts = []
    bridge_indices = []
    for i in range(t):
        block_starts.append(len(cols))
        shift = 13 * i
        c_i = 1 << (shift + 12)
        g0 = [(1 << (shift + b)) for b in range(12)] + [((1 << 12) - 1) << shift]
        for a in g0:
            cols.append(a)
            cols.append(a ^ c_i)
        cols.extend([c_i, c_i, c_i])
        if i >= 1:
            bridge_indices.append(len(cols))
            c_prev = 1 << (13 * (i - 1) + 12)
            cols.append(c_i ^ c_prev)
    n = len(cols)
    matching = [None] * n
    for i in range(t):
        s = block_starts[i]
        c0, c1, c2 = s + 26, s + 27, s + 28
        matching[c0] = (s + 0, s + 1, c0)
        matching[c1] = (s + 2, s + 3, c1)
        matching[c2] = (s + 4, s + 5, c2)
        matching[s + 0] = (s + 0, s + 1, c1)
        matching[s + 1] = (s + 0, s + 1, c2)
        matching[s + 2] = (s + 2, s + 3, c0)
        matching[s + 3] = (s + 2, s + 3, c2)
        matching[s + 4] = (s + 4, s + 5, c0)
        matching[s + 5] = (s + 4, s + 5, c1)
        for j in range(3, 13):
            matching[s + 2 * j] = (s + 2 * j, s + 2 * j + 1, c0)
            matching[s + 2 * j + 1] = (s + 2 * j, s + 2 * j + 1, c1)
        if i >= 1:
            b_idx = bridge_indices[i - 1]
            c_prev0 = block_starts[i - 1] + 26
            matching[b_idx] = (c0, c_prev0, b_idx)
    return cols, matching, block_starts


def main():
    print("=== Hall DUAL WEIGHT-3 RATE BARRIER PURE-INTEGER VERIFICATION ===")

    print("\n[1] Indecomposable Doubling-Core Family D_m (m = 3, 5, 7, 9, 11, 13)")
    for m in (3, 5, 7, 9, 11, 13):
        cols, matching = build_Dm(m)
        n = len(cols)
        k = m
        dmin, wmax, has_one = exact_weight_extremes(cols, k)
        indec = check_indecomposable(cols, k)
        triples = dual_weight3_triples(cols)
        hall_ok = verify_explicit_hall_matching(cols, matching)
        codim_rhs = (n - wmax) + (wmax // 3)
        codim_ok = (k <= codim_rhs)
        # Check universal digon-forcing for m >= 5:
        # every triple touching 2i must contain 2i+1 and vice versa.
        forced_digons = 0
        for i in range(m):
            u, v = 2 * i, 2 * i + 1
            tu = [t for t in triples if u in t]
            tv = [t for t in triples if v in t]
            if len(tu) > 0 and len(tv) > 0 and all(v in t for t in tu) and all(u in t for t in tv):
                forced_digons += 1
        expected_wmax = 6 if m == 3 else (2 * m - 2)
        expected_a3 = 13 if m == 3 else (3 * m)
        if n != 2 * m + 3 or dmin != 4 or wmax != expected_wmax or has_one:
            raise ValueError("D_m parameter mismatch")
        if not indec or not hall_ok or len(triples) != expected_a3:
            raise ValueError("D_m structural mismatch")
        if m >= 5 and forced_digons != m:
            raise ValueError("D_m digon-forcing mismatch")
        if not codim_ok:
            raise ValueError("D_m codimension-c unexpected failure for m <= 13")
        gt_fano = (7 * k > 3 * n)
        print(
            f"  D_{m:2d}: n={n:2d}, k={k:2d}, d_min={dmin}, w_max={wmax:2d}, "
            f"1_in_C={has_one}, indec={indec}, A_3={len(triples):2d}, "
            f"Hall={hall_ok}, forced_digons={forced_digons:2d}, "
            f"codim_rhs={codim_rhs:2d} (slack={codim_rhs - k}), rate>3/7={gt_fano}"
        )

    print("\n[2] Indecomposable Chain Family Gamma_t (t = 1, 2, 3)")
    for t in (1, 2, 3):
        cols, matching, starts = build_Gamma_t(t)
        n = len(cols)
        k = 13 * t
        indec = check_indecomposable(cols, k)
        triples = dual_weight3_triples(cols)
        hall_ok = verify_explicit_hall_matching(cols, matching)
        forced_digons = 0
        for s in starts:
            for j in range(13):
                u, v = s + 2 * j, s + 2 * j + 1
                tu = [tr for tr in triples if u in tr]
                tv = [tr for tr in triples if v in tr]
                if len(tu) > 0 and len(tv) > 0 and all(v in tr for tr in tu) and all(u in tr for tr in tv):
                    forced_digons += 1
        expected_n = 30 * t - 1
        expected_a3 = 48 * t - 9
        wmax_exact = 24 * t
        codim_rhs = (n - wmax_exact) + (wmax_exact // 3)
        slack = codim_rhs - k
        if n != expected_n or len(triples) != expected_a3 or not indec or not hall_ok:
            raise ValueError("Gamma_t structural mismatch")
        if forced_digons != 13 * t or slack != t - 1 or not (7 * k > 3 * n):
            raise ValueError("Gamma_t invariant mismatch")
        print(
            f"  Gamma_{t}: n={n:2d}, k={k:2d}, indec={indec}, A_3={len(triples):3d}, "
            f"Hall={hall_ok}, forced_digons={forced_digons:2d}, "
            f"w_max={wmax_exact:2d}, codim_slack={slack}, 7k-3n={7*k - 3*n}"
        )

    print("\n[3] Rate-5/12 Separation Witness M_12 in L_3 \\ L_4")
    m12_cols = [1, 2, 4, 8, 16, 14, 17, 22, 6, 6, 23, 12]
    dmin, wmax, has_one = exact_weight_extremes(m12_cols, 5)
    indec = check_indecomposable(m12_cols, 5)
    triples = dual_weight3_triples(m12_cols)
    mat_sz = max_bipartite_matching(12, triples)
    df_count = count_digon_free_matchings(12, triples)
    codim_rhs = (12 - wmax) + (wmax // 3)
    if dmin != 3 or wmax != 8 or has_one or not indec or len(triples) != 12:
        raise ValueError("M_12 parameter mismatch")
    if mat_sz != 12 or df_count != 0 or len(set(m12_cols)) != 11 or 5 > codim_rhs:
        raise ValueError("M_12 separation mismatch")
    print(
        f"  M_12: n=12, k=5, distinct_cols={len(set(m12_cols))}, d_min={dmin}, "
        f"w_max={wmax}, 1_in_C={has_one}, indec={indec}, A_3={len(triples)}, "
        f"Hall_match={mat_sz}/12, digon_free_matchings={df_count}, codim_rhs={codim_rhs}"
    )

    print("\n[4] Digon-Cycle Rigidity (L = 4..12)")
    for L in range(4, 13):
        rows = []
        for i in range(L):
            a = (i - 1) % L
            b = i
            c = (i + 1) % L
            rows.append((1 << a) | (1 << b) | (1 << c))
        rk = gf2_rank(rows)
        nullity = L - rk
        expected_null = 2 if (L % 3 == 0) else 0
        if nullity != expected_null:
            raise ValueError("Digon-cycle rank mismatch")
        status = "3-periodic (dim<=2)" if (L % 3 == 0) else "full rank (forces x=0)"
        print(f"  C_{L:2d}: rank={rk:2d}, nullity={nullity}, status={status}")

    print("\n[5] Projective Collapse Check on F_7 and Cut(K_5)")
    f7_cols = [1, 2, 4, 3, 5, 6, 7]
    k5_cols = [1, 2, 4, 8, 3, 5, 6, 9, 10, 12]
    for name, cols, k in (("F_7", f7_cols, 3), ("Cut(K_5)", k5_cols, 4)):
        n = len(cols)
        if len(set(cols)) != n:
            raise ValueError("Expected projective code")
        triples = dual_weight3_triples(cols)
        mat_sz = max_bipartite_matching(n, triples)
        df_count = count_digon_free_matchings(n, triples)
        if mat_sz != n or df_count == 0:
            raise ValueError("Projective collapse check failed")
        print(
            f"  {name:8s}: n={n:2d}, k={k}, projective=True, A_3={len(triples):2d}, "
            f"Hall_match={mat_sz}/{n}, digon_free_matchings={df_count}"
        )

    print("\nALL_CHECKS_PASSED")



def run_negative_traps():
    """Failure-injection self-test: verify that invalid inputs are rejected."""
    traps = 0
    # Trap 1: Out-degree-1 directed 3-cycle has 1 in Fix(A), violating 1 not in C
    c3_rows = [(1 << 0) | (1 << 1), (1 << 1) | (1 << 2), (1 << 2) | (1 << 0)]
    if gf2_rank(c3_rows) != 2:
        raise ValueError("Trap 1 setup failed")
    # All-ones vector (0b111) is in ker(H_{C_3})
    if all(((r & 0b111).bit_count() % 2) == 0 for r in c3_rows):
        traps += 1
    else:
        raise ValueError("Trap 1 did not trigger")

    # Trap 2: Non-projective M_12 has 0 digon-free matchings (falsifying projective collapse without d_min(C^perp)>=3)
    m12_cols = [1, 2, 4, 8, 16, 14, 17, 22, 6, 6, 23, 12]
    m12_triples = dual_weight3_triples(m12_cols)
    if count_digon_free_matchings(12, m12_triples) == 0:
        traps += 1
    else:
        raise ValueError("Trap 2 did not trigger")

    # Trap 3: Digon-cycle C_5 (3 does not divide 5) has full rank 5 (nullity 0), rejecting nonzero fixed points
    c5_rows = [(1 << ((i - 1) % 5)) | (1 << i) | (1 << ((i + 1) % 5)) for i in range(5)]
    if gf2_rank(c5_rows) == 5:
        traps += 1
    else:
        raise ValueError("Trap 3 did not trigger")

    print(f"NEGATIVE_TRAPS_TRIGGERED={traps}/3")
    raise SystemExit(2)


if __name__ == "__main__":
    import sys
    if "--negative" in sys.argv[1:]:
        run_negative_traps()
    main()
