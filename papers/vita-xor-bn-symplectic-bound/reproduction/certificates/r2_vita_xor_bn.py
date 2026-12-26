#!/usr/bin/env python3
"""
Exact F_2 / PBH Minimal Input Controllability for k-regular XOR Boolean Networks (arXiv:2611.08101v1 GENESIS).
By Kalman-PBH over algebraic closure F_2bar:
  The minimum number of control driver nodes u_min(A) required to make (A, B) controllable over F_2
  equals max_{irreducible p(x) dividing det(xI - A)} (number of zero-rows / nullity of p(A) over F_2[x]/(p(x)))
  OR equivalently: compute the exact Invariant Factors of (xI - A) over F_2[x] via Smith Normal Form (SNF)!
Wait: SNF of (xI - A) in F_2[x]^{n x n} directly gives invariant factors d_1(x) | d_2(x) | ... | d_n(x),
and the number of NON-UNIT invariant factors d_i(x) != 1 IS EXACTLY the minimal number of control inputs u_min(A)!!
Let's double check that classical theorem!
In ANY PID F[x], a pair (A, B) can have minimal column rank of B = k iff the cyclic decomposition of F^n as an F[x]-module
has AT MOST k non-trivial cyclic summands (invariant factors != 1)!
Over F_2, that gives the EXACT integer u_min(A) in deterministic polynomial time with ZERO approximation!
"""
import itertools, math, random, time
from collections import Counter

# Represent polynomial in F_2[x] as Python int bitmask (bit k = coeff of x^k)
def p_deg(a):
    return a.bit_length() - 1

def p_mul(a, b):
    res = 0
    while b:
        if b & 1:
            res ^= a
        a <<= 1
        b >>= 1
    return res

def p_divmod(a, b):
    """Return q, r in F_2[x] such that a = q*b + r, deg(r) < deg(b)."""
    db = p_deg(b)
    assert db >= 0
    q = 0
    while a and p_deg(a) >= db:
        shift = p_deg(a) - db
        q ^= (1 << shift)
        a ^= (b << shift)
    return q, a

def smith_invariant_factors_f2(adj):
    """Exact Smith Normal Form over F_2[x] of M = x*I + A (since + == - in F_2).
    Returns non-unit invariant factors [d_1, d_2, ...] (sorted dividing) and exact u_min!"""
    n = len(adj)
    # Build matrix of F_2[x] polynomials as ints
    M = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            M[i][j] = adj[i][j] & 1
        M[i][i] ^= 2 # + x

    invs = []
    for k in range(n):
        # Find pivot with minimal degree >= 0 in submatrix M[k:, k:]
        while True:
            best = None
            best_deg = 10**9
            for i in range(k, n):
                for j in range(k, n):
                    val = M[i][j]
                    if val != 0:
                        d = p_deg(val)
                        if d < best_deg:
                            best_deg = d
                            best = (i, j)
                            if d == 0: break
                if best_deg == 0: break
            if best is None:
                # Rest of matrix is 0
                return invs
            pi, pj = best
            if pi != k:
                M[k], M[pi] = M[pi], M[k]
            if pj != k:
                for row in M:
                    row[k], row[pj] = row[pj], row[k]
            piv = M[k][k]
            # Eliminate row k and col k
            changed = False
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    q, r = p_divmod(M[i][k], piv)
                    if q:
                        for c in range(k, n):
                            M[i][c] ^= p_mul(q, M[k][c])
                    if M[i][k] != 0:
                        changed = True
            if changed:
                continue
            for j in range(k + 1, n):
                if M[k][j] != 0:
                    q, r = p_divmod(M[k][j], piv)
                    if q:
                        for row_idx in range(k, n):
                            M[row_idx][j] ^= p_mul(q, M[row_idx][k])
                    if M[k][j] != 0:
                        changed = True
            if changed:
                continue
            # Also check if piv divides EVERY remaining entry M[i][j] (k+1 <= i,j < n)
            div_fail = None
            for i in range(k + 1, n):
                for j in range(k + 1, n):
                    if M[i][j] != 0:
                        _, r = p_divmod(M[i][j], piv)
                        if r != 0:
                            div_fail = (i, j)
                            break
                if div_fail: break
            if div_fail:
                fi, fj = div_fail
                for c in range(k, n):
                    M[k][c] ^= M[fi][c]
                continue
            break
        if M[k][k] != 1:
            invs.append(M[k][k])
    return invs

def all_graphs_n6_k3_4_5():
    """Enumerate ALL labeled simple graphs of degree k on small n (exact up to isomorphism by degree/spectrum)."""
    # For n=6: K_6 minus a 1-factor (4-regular: UNIQUE!), K_6 (5-regular: UNIQUE!), and 3-regular (K_{3,3} & prism_3: 2 graphs!)
    # For n=8: enumerate all 5-regular simple graphs directly via backtracking (n=8 -> 28 edges, k=5 -> complement is 2-regular!
    # WAIT A SECOND!! Complement of 5-regular on n=8 is 2-regular on 8 vertices!!
    # There are ONLY THREE 2-regular simple graphs on 8 vertices: C_8, C_5+C_3, C_4+C_4!!
    # Complement of 5-regular on n=10 is 4-regular on 10 vertices!
    # Wait: even better, for n=6,8,10,12,14 let's inspect exact minimal controllability u_min for:
    #   n=6, k=5 (K_6)
    #   n=8, k=5 (ALL 3 isomorphism classes: comp(C_8), comp(C_5+C_3), comp(C_4+C_4)!)
    #   n=8, k=3,4 (calibrate vs k<=4 results!)
    #   n=10,12,14: random + structured k=5 regular graphs (circulants, K_6-products, Petersen complement, Clebsch, etc.)!
    pass

def make_complement(n, edges_comp):
    adj = [[1]*n for _ in range(n)]
    for i in range(n): adj[i][i] = 0
    for u, v in edges_comp:
        adj[u][v] = 0; adj[v][u] = 0
    return adj

def cycle_edges(verts):
    return [(verts[i], verts[(i+1)%len(verts)]) for i in range(len(verts))]

def sample_k_regular(n, k, rng):
    while True:
        stubs = []
        for v in range(n):
            stubs.extend([v]*k)
        rng.shuffle(stubs)
        adj = [[0]*n for _ in range(n)]
        ok = True
        for i in range(0, len(stubs), 2):
            u, v = stubs[i], stubs[i+1]
            if u == v or adj[u][v]:
                ok = False; break
            adj[u][v] = 1; adj[v][u] = 1
        if ok:
            return adj

if __name__ == '__main__':
    print("=== VITA (GENESIS) Calibration & 5-Regular XOR-BN Controllability (2611.08101v1) ===")
    # Test K_n (n-1 regular): notice A = J + I over F_2 -> A has rank 1 if n even? Wait: (J+I)v = v if sum=0 -> eig 1 mult n-1, or eig n-1!
    # Check small regular graphs:
    # 1. C_n (k=2) calibration
    for n in [4, 5, 6, 7, 8]:
        adj = [[0]*n for _ in range(n)]
        for i in range(n):
            adj[i][(i+1)%n] = 1; adj[i][(i-1)%n] = 1
        invs = smith_invariant_factors_f2(adj)
        print(f"  Calib 2-reg C_{n}: u_min={len(invs)}")

    # 2. Exact COMPLETE census of n=8, k=5 (complement of 2-regular on 8 verts: C8, C5+C3, C4+C4!)
    print("\n=== Complete Census: n=8, 5-regular XOR-BNs (ALL 3 isomorphism classes) ===")
    c8 = make_complement(8, cycle_edges(list(range(8))))
    c53 = make_complement(8, cycle_edges([0,1,2,3,4]) + cycle_edges([5,6,7]))
    c44 = make_complement(8, cycle_edges([0,1,2,3]) + cycle_edges([4,5,6,7]))
    for nm, adj in [("comp(C8)", c8), ("comp(C5+C3)", c53), ("comp(C4+C4)", c44)]:
        invs = smith_invariant_factors_f2(adj)
        print(f"  n=8, k=5 {nm:14s}: u_min={len(invs)}, degs={[p_deg(x) for x in invs]}")

    # 3. Exact K_6 (n=6, k=5) and n=10 5-regular family (e.g. Petersen complement is 6-regular; how about 5-regular circulants & 500 random 5-regular n=10,12,14,20!)
    k6 = make_complement(6, [])
    print(f"  n=6, k=5 K_6          : u_min={len(smith_invariant_factors_f2(k6))}")

    rng = random.Random(2026)
    for n in [10, 12, 16, 20]:
        dist = Counter()
        for _ in range(200):
            adj = sample_k_regular(n, 5, rng)
            u = len(smith_invariant_factors_f2(adj))
            dist[u] += 1
        print(f"  n={n:2d}, k=5 (200 random): u_min dist = {dict(sorted(dist.items()))}")
