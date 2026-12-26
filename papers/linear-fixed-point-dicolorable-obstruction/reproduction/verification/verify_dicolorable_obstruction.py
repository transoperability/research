"""
Pure-integer, argument-free, read-only verification script for:
  "The Universal Half-Rate Obstruction for All 2-Dicolorable and 2-Regular
   Hall Matching Digraphs, Exact Parity Sharpness, and the [8,4,>=3]
   Dual-Triple Barrier"

Checks performed (zero floats, zero asserts, zero divisions, zero file I/O):
  [1/5] Exhaustive check of 2-dicolored k=3 (n=6) Schur-complement solutions:
        confirms duplicate rows occur in all 96 d_min>=3 solutions and 0 distinct-row
        solutions exist (illustrating Theorem 2.1).
  [2/5] Bidirected odd cycle circulant nullity dim(ker(H_{C_{2r+1}})) for r=2..12
        (Corollary 2.2(c)).
  [3/5] Sharpness families:
        - Even n=2k bipartite family B^(k) for k=3..10: dim = k - 1 (Theorem 3.1(a)).
        - Odd n=7 Fano 2-regular oriented graph F^(3): dim = 3, d_min = 4, 0 digons (Theorem 3.1(b)).
        - Odd n=2k+1 2-dicolored family O^(k) for k=4..10: dim = k (Theorem 3.1(c)).
  [4/5] Exhaustive Hall-matching maxima for n=4, 5, 6 over all C(C(n,3), n)
        distinct triple sets (Theorem 4.1(a)).
  [5/5] Exhaustive [8, 4, >=3] dual weight-3 distribution over all C(15, 8) = 6435
        subsets of F_2^4 \ {0} (Theorem 4.1(b)).
"""

import itertools
import sys


def fail(msg):
    print("FAIL: " + msg)
    sys.exit(1)


def gf2_rank(rows):
    basis = {}
    for r in rows:
        x = r
        while x:
            b = x.bit_length() - 1
            if b in basis:
                x ^= basis[b]
            else:
                basis[b] = x
                break
    return len(basis)


def gf2_nullspace(rows, n):
    pivots = {}
    for r in rows:
        x = r
        while x:
            b = x.bit_length() - 1
            if b in pivots:
                x ^= pivots[b]
            else:
                pivots[b] = x
                break
    pcols = sorted(pivots.keys(), reverse=True)
    for c in pcols:
        for c2 in pcols:
            if c2 != c and ((pivots[c2] >> c) & 1):
                pivots[c2] ^= pivots[c]
    free = [c for c in range(n) if c not in pivots]
    ns = []
    for f in free:
        vec = 1 << f
        for pc, prow in pivots.items():
            if (prow >> f) & 1:
                vec |= 1 << pc
        ns.append(vec)
    return ns


def code_weight_bounds(basis, n):
    k = len(basis)
    wmin = n + 1
    wmax = 0
    for mask in range(1, 1 << k):
        v = 0
        for i in range(k):
            if (mask >> i) & 1:
                v ^= basis[i]
        w = v.bit_count()
        if w < wmin:
            wmin = w
        if w > wmax:
            wmax = w
    return wmin, wmax


def is_acyclic_subdigraph(adj_masks, size):
    # Kahn's algorithm on out-neighbor bitmasks
    indeg = [0] * size
    for u in range(size):
        m = adj_masks[u]
        for v in range(size):
            if (m >> v) & 1:
                indeg[v] += 1
    queue = [u for u in range(size) if indeg[u] == 0]
    visited = 0
    while queue:
        u = queue.pop()
        visited += 1
        m = adj_masks[u]
        for v in range(size):
            if (m >> v) & 1:
                indeg[v] -= 1
                if indeg[v] == 0:
                    queue.append(v)
    return visited == size


def check_1_schur_k3():
    print("[1/5] Exhaustive k=3 (n=6) 2-dicolored Schur-complement check (Theorem 2.1)")
    k = 3
    row_opts = []
    for i in range(k):
        opts = []
        l_row = 1 << i
        for a1, a2 in itertools.combinations(range(k), 2):
            opts.append(((1 << a1) | (1 << a2), l_row))
        for j in range(i):
            l_row = (1 << i) | (1 << j)
            for a1 in range(k):
                opts.append((1 << a1, l_row))
        row_opts.append(opts)
    halves = []
    for combo in itertools.product(*row_opts):
        A = [c[0] for c in combo]
        L = [c[1] for c in combo]
        if gf2_rank(A) == k:
            X = [0] * k
            for i in range(k):
                val = A[i]
                for j in range(i):
                    if (L[i] >> j) & 1:
                        val ^= X[j]
                X[i] = val
            halves.append((A, L, X))
    total_acyc = 0
    d3_with_dup = 0
    distinct_any = 0
    for A, L, X in halves:
        per_i = []
        ok = True
        for i in range(k):
            opts = []
            for j in range(k):
                m = X[j]
                if ((m >> i) & 1) and m.bit_count() == 2:
                    opts.append((m, 1 << j))
            for j1, j2 in itertools.combinations(range(k), 2):
                m = X[j1] ^ X[j2]
                if m == (1 << i):
                    opts.append((m, (1 << j1) | (1 << j2)))
            if not opts:
                ok = False
                break
            per_i.append(opts)
        if not ok:
            continue
        for mc in itertools.product(*per_i):
            M = [c[0] for c in mc]
            B = [c[1] for c in mc]
            m_adj = [M[i] ^ (1 << i) for i in range(k)]
            if not is_acyclic_subdigraph(m_adj, k):
                continue
            rows = [M[i] | (B[i] << k) for i in range(k)] + [A[i] | (L[i] << k) for i in range(k)]
            ns = gf2_nullspace(rows, 2 * k)
            if len(ns) >= k:
                total_acyc += 1
                if len(set(rows)) == 2 * k:
                    distinct_any += 1
                wmin, _ = code_weight_bounds(ns, 2 * k)
                if wmin >= 3:
                    d3_with_dup += 1
    if len(halves) != 78 or total_acyc != 222 or d3_with_dup != 96 or distinct_any != 0:
        fail("k=3 Schur check mismatch")
    print("  full_rank_halves=78 total_acyc_half_rate=222 d>=3_with_duplicates=96 distinct_rows=0")


def check_2_bidirected_odd_cycles():
    print("[2/5] Bidirected odd cycles C_{2r+1} circulant nullity (Corollary 2.2(c), r=2..12)")
    for r in range(2, 13):
        n = 2 * r + 1
        rows = []
        for v in range(n):
            rows.append((1 << ((v - 1) % n)) | (1 << v) | (1 << ((v + 1) % n)))
        if len(set(rows)) != n:
            fail("Duplicate triple in bidirected odd cycle")
        dim = n - gf2_rank(rows)
        expected = 2 if (n % 3 == 0) else 0
        if dim != expected or dim > r:
            fail("Circulant nullity mismatch at n=" + str(n))
    print("  Verified all r=2..12 (n=5..25): dim = 2 if 3|n else 0, always <= (n-1)//2")


def check_3_sharpness_families():
    print("[3/5] Exact parity sharpness families B^(k), F^(3), and O^(k) (Theorem 3.1)")
    # (a) Bipartite even family B^(k), k=3..10
    for k in range(3, 11):
        n = 2 * k
        A = [(1 << 1) | (1 << 2), (1 << 0) | (1 << 2), (1 << 0) | (1 << 1)]
        for j in range(3, k):
            A.append((1 << 0) | (1 << j))
        B = list(A)
        rows = [(1 << i) | (B[i] << k) for i in range(k)] + [A[i] | ((1 << i) << k) for i in range(k)]
        if len(set(rows)) != n:
            fail("B^(k) duplicate rows")
        for r in rows:
            if r.bit_count() != 3:
                fail("B^(k) non-weight-3 row")
        dim = n - gf2_rank(rows)
        if dim != k - 1:
            fail("B^(k) dim mismatch")
    print("  (a) Bipartite even family B^(k) (k=3..10, n=6..20): all distinct, dim = k-1 = (n-2)//2")

    # (b) Fano 2-regular oriented graph F^(3) on n=7
    fano_triples = [
        (0, 5, 6),
        (1, 2, 5),
        (2, 3, 6),
        (3, 0, 1),
        (4, 0, 2),
        (5, 3, 4),
        (6, 1, 4),
    ]
    n = 7
    rows = [(1 << a) | (1 << b) | (1 << c) for (a, b, c) in fano_triples]
    if len(set(rows)) != 7:
        fail("Fano duplicate triples")
    # Check 2-regularity (every vertex has in-degree 2) and 0 digons
    adj = [rows[v] ^ (1 << v) for v in range(7)]
    indeg = [0] * 7
    digons = 0
    for u in range(7):
        for v in range(7):
            if (adj[u] >> v) & 1:
                indeg[v] += 1
                if u < v and ((adj[v] >> u) & 1):
                    digons += 1
    if indeg != [2, 2, 2, 2, 2, 2, 2] or digons != 0:
        fail("Fano 2-regularity or 0-digon check failed")
    # Check 2-dicoloring V1={0,1,2}, V2={3,4,5,6}
    v1_adj = [adj[u] & 0b111 for u in range(3)]
    v2_adj = [(adj[3 + j] >> 3) & 0b1111 for j in range(4)]
    if not (is_acyclic_subdigraph(v1_adj, 3) and is_acyclic_subdigraph(v2_adj, 4)):
        fail("Fano 2-dicoloring check failed")
    ns = gf2_nullspace(rows, 7)
    wmin, wmax = code_weight_bounds(ns, 7)
    codim_rhs = 7 - wmax + (wmax // 3)
    if len(ns) != 3 or wmin != 4 or wmax != 4 or 3 > codim_rhs:
        fail("Fano code parameters mismatch")
    print("  (b) Fano F^(3) (n=7): [7,3,4], w_max=4, codim_rhs=4, 2-regular, 0 digons, 2-dicolorable")

    # (c) Odd 2-dicolored family O^(k), k=4..10
    for k in range(4, 11):
        n = 2 * k + 1
        L = [0] * (k + 1)
        A = [0] * (k + 1)
        L[0] = 1 << 0
        A[0] = (1 << 0) | (1 << 1)
        L[1] = (1 << 1) | (1 << 0)
        A[1] = 1 << 1
        L[2] = 1 << 2
        A[2] = (1 << 0) | (1 << 2)
        L[3] = (1 << 3) | (1 << 2)
        A[3] = 1 << 2
        for j in range(4, k + 1):
            L[j] = (1 << j) | (1 << 3)
            A[j] = 1 << (j - 1)
        M = [0] * k
        B = [0] * k
        M[0] = (1 << 0) | (1 << 3)
        B[0] = 1 << 4
        M[1] = 1 << 1
        B[1] = (1 << 0) | (1 << 3)
        M[2] = 1 << 2
        B[2] = (1 << 2) | (1 << 1)
        for u in range(3, k):
            M[u] = 1 << u
            B[u] = (1 << (u + 1)) | (1 << 1)
        v1_adj = [M[u] ^ (1 << u) for u in range(k)]
        v2_adj = [L[j] ^ (1 << j) for j in range(k + 1)]
        if not (is_acyclic_subdigraph(v1_adj, k) and is_acyclic_subdigraph(v2_adj, k + 1)):
            fail("O^(k) acyclicity failed")
        rows = [M[u] | (B[u] << k) for u in range(k)] + [A[j] | (L[j] << k) for j in range(k + 1)]
        if len(set(rows)) != n:
            fail("O^(k) duplicate rows")
        for r in rows:
            if r.bit_count() != 3:
                fail("O^(k) non-weight-3 row")
        dim = n - gf2_rank(rows)
        if dim != k:
            fail("O^(k) dim mismatch")
    print("  (c) Non-bipartite 2-dicolored odd family O^(k) (k=4..10, n=9..21): all distinct, dim = k = (n-1)//2")


def check_4_exhaustive_small_n():
    print("[4/5] Exhaustive Hall-matching maxima for n=4, 5, 6 (Theorem 4.1(a))")
    expected = {4: 0, 5: 1, 6: 2}
    for n in (4, 5, 6):
        w3 = [(1 << a) | (1 << b) | (1 << c) for a, b, c in itertools.combinations(range(n), 3)]
        min_rk = n
        total_combos = 0
        for comb in itertools.combinations(w3, n):
            total_combos += 1
            rk = gf2_rank(comb)
            if rk < min_rk:
                used = [False] * n

                def can_match(v):
                    if v == n:
                        return True
                    for idx in range(n):
                        if (not used[idx]) and ((comb[idx] >> v) & 1):
                            used[idx] = True
                            if can_match(v + 1):
                                return True
                            used[idx] = False
                    return False

                if can_match(0):
                    min_rk = rk
        max_dim = n - min_rk
        if max_dim != expected[n]:
            fail("Small-n exhaustive max_dim mismatch at n=" + str(n))
        print("  n=" + str(n) + ": combinations=" + str(total_combos) + " min_rank=" + str(min_rk) + " max_dim=" + str(max_dim))


def check_5_exhaustive_8_4_3():
    print("[5/5] Exhaustive [8, 4, >=3] dual weight-3 barrier over C(15,8)=6435 codes (Theorem 4.1(b))")
    vecs = list(range(1, 16))
    ip = [[(u & v).bit_count() & 1 for v in range(16)] for u in range(16)]
    dist = {}
    max_a3 = 0
    total = 0
    for comb in itertools.combinations(vecs, 8):
        total += 1
        a3 = 0
        for u in range(1, 16):
            wt = 0
            for v in comb:
                wt += ip[u][v]
            if wt == 3:
                a3 += 1
        dist[a3] = dist.get(a3, 0) + 1
        if a3 > max_a3:
            max_a3 = a3
    expected_dist = {0: 555, 2: 2520, 3: 840, 4: 2520}
    if total != 6435 or max_a3 != 4 or dist != expected_dist:
        fail("[8,4,>=3] dual weight-3 distribution mismatch")
    print("  total_codes=6435 distribution=" + str(sorted(dist.items())) + " max_A3=4 < 8")


def main():
    check_1_schur_k3()
    check_2_bidirected_odd_cycles()
    check_3_sharpness_families()
    check_4_exhaustive_small_n()
    check_5_exhaustive_8_4_3()
    print("")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
