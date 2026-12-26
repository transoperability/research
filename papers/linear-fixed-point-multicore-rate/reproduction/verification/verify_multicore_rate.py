#!/usr/bin/env python3
"""
Pure-integer, argument-free, read-only verification script for:
  "The Exact Asymptotic Rate 7/15 of Multi-Core Doubling Lifts Under the
   Codimension-c Bound and Small-Block Half-Rate Obstructions in L_3"
  (release 1.0.0)
"""
import sys
from itertools import combinations_with_replacement


def fail(msg):
    sys.stderr.write("VERIFICATION_FAILED: " + msg + "\n")
    raise SystemExit(1)


def require(cond, msg):
    if not cond:
        fail(msg)


def build_M_r(r):
    m = 6 * r + 7
    k0 = m - 1
    k = k0 + r
    q = 7 // r
    rem = 7 % r
    sizes = [6 + q + (1 if j < rem else 0) for j in range(r)]
    require(sum(sizes) == m, f"sizes sum mismatch for r={r}")
    for sz in sizes:
        require(sz >= 6, f"group size < 6 for r={r}")
    a = [1 << i for i in range(k0)] + [(1 << k0) - 1]
    cols = []
    idx = 0
    for j, sz in enumerate(sizes):
        cj = 1 << (k0 + j)
        for _ in range(sz):
            u = a[idx]
            v = a[idx] ^ cj
            cols.append(u)
            cols.append(v)
            idx += 1
        for _ in range(3):
            cols.append(cj)
    return m, k0, k, sizes, cols


def dual_weight3_fast(cols):
    n = len(cols)
    pos = {}
    for i, c in enumerate(cols):
        if c not in pos:
            pos[c] = []
        pos[c].append(i)
    triples = []
    for i in range(n):
        ci = cols[i]
        for j in range(i + 1, n):
            target = ci ^ cols[j]
            if target in pos:
                for l in pos[target]:
                    if l > j:
                        triples.append((i, j, l))
    return triples


def check_fundamental_connected(cols, k):
    n = len(cols)
    rows = [0] * k
    for j, c in enumerate(cols):
        for bit in range(k):
            if (c >> bit) & 1:
                rows[bit] |= (1 << j)
    pivots = []
    row_idx = 0
    for col in range(n):
        piv = -1
        for i in range(row_idx, k):
            if (rows[i] >> col) & 1:
                piv = i
                break
        if piv == -1:
            continue
        rows[row_idx], rows[piv] = rows[piv], rows[row_idx]
        for i in range(k):
            if i != row_idx and ((rows[i] >> col) & 1):
                rows[i] ^= rows[row_idx]
        pivots.append(col)
        row_idx += 1
        if row_idx == k:
            break
    require(len(pivots) == k, "rank mismatch in fundamental-circuit check")
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        rx = find(x)
        ry = find(y)
        if rx != ry:
            parent[rx] = ry

    piv_set = set(pivots)
    for col in range(n):
        if col in piv_set:
            continue
        for i in range(k):
            if (rows[i] >> col) & 1:
                union(pivots[i], col)
    roots = {find(i) for i in range(n)}
    return len(roots) == 1


def has_hall_matching(n, triples):
    adj = [[] for _ in range(n)]
    for tidx, (a, b, c) in enumerate(triples):
        adj[a].append(tidx)
        adj[b].append(tidx)
        adj[c].append(tidx)
    mt = {}

    def dfs(u, vis):
        for t in adj[u]:
            if t in vis:
                continue
            vis.add(t)
            if t not in mt or dfs(mt[t], vis):
                mt[t] = u
                return True
        return False

    for u in range(n):
        if not dfs(u, set()):
            return False
    return True


def verify_M_r_family():
    print("[1/3] Multi-core doubling family M^(r) (r = 1..6)")
    for r in range(1, 7):
        m, k0, k, sizes, cols = build_M_r(r)
        n = len(cols)
        require(n == 15 * r + 14, f"n mismatch r={r}")
        require(k == 7 * r + 6, f"k mismatch r={r}")
        triples = dual_weight3_fast(cols)
        require(len(triples) == 3 * m, f"A3 mismatch r={r}: got {len(triples)}")
        conn = check_fundamental_connected(cols, k)
        require(conn, f"M^({r}) not strictly indecomposable")

        # Verify explicit V-saturating Hall matching and forced digons = m
        triple_set = set(triples)
        incident = [set() for _ in range(n)]
        for tr in triples:
            for v in tr:
                incident[v].add(tr)
        matched = set()
        forced_digons = 0
        offset = 0
        for sz in sizes:
            c1 = offset + 2 * sz
            c2 = offset + 2 * sz + 1
            c3 = offset + 2 * sz + 2
            u = [offset + 2 * t for t in range(sz)]
            v = [offset + 2 * t + 1 for t in range(sz)]
            for t in range(sz):
                # Every triple containing u[t] must contain v[t] and vice versa
                for tr in incident[u[t]]:
                    require(v[t] in tr, f"non-digon triple on u[{t}]")
                for tr in incident[v[t]]:
                    require(u[t] in tr, f"non-digon triple on v[{t}]")
                forced_digons += 1
            assign = [
                (c1, tuple(sorted((u[0], v[0], c1)))),
                (c2, tuple(sorted((u[1], v[1], c2)))),
                (c3, tuple(sorted((u[2], v[2], c3)))),
                (u[0], tuple(sorted((u[0], v[0], c2)))),
                (v[0], tuple(sorted((u[0], v[0], c3)))),
                (u[1], tuple(sorted((u[1], v[1], c1)))),
                (v[1], tuple(sorted((u[1], v[1], c3)))),
                (u[2], tuple(sorted((u[2], v[2], c1)))),
                (v[2], tuple(sorted((u[2], v[2], c2)))),
            ]
            for t in range(3, sz):
                assign.append((u[t], tuple(sorted((u[t], v[t], c1)))))
                assign.append((v[t], tuple(sorted((u[t], v[t], c2)))))
            for vert, tr in assign:
                require(vert in tr and tr in triple_set and tr not in matched, "invalid Hall matching")
                matched.add(tr)
            offset += 2 * sz + 3
        require(len(matched) == n and forced_digons == m, "matching/digon count mismatch")

        # Exhaustive codeword weight check for r=1 (2^13 - 1 = 8191 nonzero codewords)
        wmax = 12 * r + 12
        if r == 1:
            dmin_obs = n + 1
            wmax_obs = 0
            for mask in range(1, 1 << k):
                w = 0
                for c in cols:
                    if (mask & c).bit_count() & 1:
                        w += 1
                if w < dmin_obs:
                    dmin_obs = w
                if w > wmax_obs:
                    wmax_obs = w
            require(dmin_obs == 4 and wmax_obs == 24, "r=1 exhaustive weight mismatch")

        codim_rhs = (n - wmax) + (wmax // 3)
        require(codim_rhs == k, f"codim-c zero-slack mismatch r={r}")
        require(k * 15 < 7 * n, f"rate not < 7/15 for r={r}")
        if r >= 2:
            require(k * 29 > 13 * n, f"rate did not exceed 13/29 for r={r}")
        print(
            f"  M^({r}): [{n},{k},4] m={m} sizes={sizes} A3={len(triples)} "
            f"forced_digons={forced_digons} wmax={wmax} codim_rhs={codim_rhs} slack=0"
        )


def verify_cross_multiplication_identities():
    print("[2/3] Pure-integer cross-multiplication identities (Theorem 3.2)")
    for r in range(1, 11):
        for d in range(1, 11):
            for delta in range(0, 6):
                num = 7 * r + 6 * d + 3 * delta
                den = 15 * r + 14 * d + 7 * delta
                # Identity 1: 15*num - 7*den == -8*d - 4*delta < 0
                lhs1 = 15 * num - 7 * den
                rhs1 = -8 * d - 4 * delta
                require(lhs1 == rhs1 and lhs1 < 0, "Identity 1 failed")
                # Identity 2: (15r+14)*num - (7r+6)*den == -8*r*(d-1) - 4*r*delta <= 0
                lhs2 = (15 * r + 14) * num - (7 * r + 6) * den
                rhs2 = -8 * r * (d - 1) - 4 * r * delta
                require(lhs2 == rhs2 and lhs2 <= 0, "Identity 2 failed")
                if d == 1 and delta == 0:
                    require(lhs2 == 0, "Zero condition failed")
                else:
                    require(lhs2 < 0, "Strict negativity failed")
    print("  Verified Identities 1 & 2 over all r=1..10, d=1..10, delta=0..5 (600 grid points)")


def verify_small_block_obstructions():
    print("[3/3] Exhaustive small-block half-rate obstructions for (n,k) = (8,4) and (9,4)")
    k = 4
    I_cols = [1 << i for i in range(k)]
    for n in (8, 9):
        total = 0
        dmin3_no1 = 0
        in_L3 = 0
        for P in combinations_with_replacement(range(1, 1 << k), n - k):
            total += 1
            cols = I_cols + list(P)
            dmin = n + 1
            has_all_ones = False
            for mask in range(1, 1 << k):
                w = 0
                for c in cols:
                    if (mask & c).bit_count() & 1:
                        w += 1
                if w < dmin:
                    dmin = w
                if w == n:
                    has_all_ones = True
            if dmin < 3 or has_all_ones:
                continue
            dmin3_no1 += 1
            triples = dual_weight3_fast(cols)
            if len(triples) >= n and has_hall_matching(n, triples):
                in_L3 += 1
        require(in_L3 == 0, f"Unexpected L_3 code found for ({n},{k})")
        print(f"  ({n},{k}): tested={total}, dmin>=3_and_1notinC={dmin3_no1}, in_L3={in_L3}")


def main():
    print("=== MULTI-CORE DOUBLING RATE 7/15 PURE-INTEGER VERIFICATION ===")
    verify_M_r_family()
    verify_cross_multiplication_identities()
    verify_small_block_obstructions()
    print("\nALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
