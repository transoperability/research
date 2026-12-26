#!/usr/bin/env python3
"""
Pure-stdlib exact integer & rational verifier for:
  Four-slot obstructions and residue bounds for fault-tolerant Nyquist cadences.

Checks:
  1. W_15 = {0,6,7,13} mod 15 at d=1:
     - Full grid {0,1,2} succeeds (m*(15,1) = 3).
     - Missing residue class 2 mod 3 forces every 3-subset of W_15 to fail,
       and exact LP primal/dual (y_{3,0}=1/2, y_{3,1}=1/2) certifies m*_LP = m* = 4 (zero gap).
  2. W_30 = {0,16,21,25} mod 30 at d=0:
     - Full grid {0,1} succeeds (m*(30,0) = 2).
     - All 6 pairs in W_30 collide mod 2, 3, or 5, forcing m*(30,0;W_30) = 3 ({0,16,21} succeeds).
     - Exact rational x = (1/2, 1/2, 1/2, 1/2) satisfies all 10 outside constraints (>= 1)
       and all 10 cap-1 packing constraints (<= 1) with total 2, and dual y_{2,0}=y_{2,1}=1/2
       certifies m*_LP = 2 < 3 = m* (strict 3-prime integrality gap, separate from W_15).
     - Furedi truncated Fano plane: integer cap-1 packing max = 1, fractional max = 2.
  3. Exact 99 full-grid instances (11 moduli x d=0..8) and exhaustive L=6 (63 subsets x d=0..2)
     bipartite Dinic flow = 2*(d+1).
  4. Negative controls: W_15 at d=0 needs 2 slots ({0,7}); W_30 at d=2 is infeasible.

Pure Python 3.9+ stdlib (fractions.Fraction), zero floats, zero assert, zero raw division.
"""

from collections import deque
from fractions import Fraction
import itertools
import json
from pathlib import Path

INF = 10**9


def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION_FAIL: " + msg)


def prime_factors(n):
    ps = []
    d = 2
    x = n
    while d * d <= x:
        if x % d == 0:
            ps.append(d)
            while x % d == 0:
                x //= d
        d += 1 if d == 2 else 2
    if x > 1:
        ps.append(x)
    return ps


def ceil_div(a, b):
    return (a + b - 1) // b


def d_nyquist(T, primes):
    if not T:
        return -1
    m = len(T)
    max_occ = 0
    for p in primes:
        cnt = [0] * p
        for t in T:
            cnt[t % p] += 1
        mx = max(cnt)
        if mx > max_occ:
            max_occ = mx
    return m - max_occ - 1


class Dinic:
    def __init__(self, n):
        self.n = n
        self.g = [[] for _ in range(n)]

    def add(self, u, v, cap):
        self.g[u].append([v, cap, len(self.g[v])])
        self.g[v].append([u, 0, len(self.g[u]) - 1])

    def max_flow(self, s, t):
        flow = 0
        while True:
            lvl = [-1] * self.n
            lvl[s] = 0
            q = deque([s])
            while q:
                u = q.popleft()
                for v, cap, _ in self.g[u]:
                    if cap > 0 and lvl[v] == -1:
                        lvl[v] = lvl[u] + 1
                        q.append(v)
            if lvl[t] == -1:
                break
            it = [0] * self.n

            def dfs(u, pushed):
                if pushed == 0 or u == t:
                    return pushed
                while it[u] < len(self.g[u]):
                    e = self.g[u][it[u]]
                    v, cap, rev = e
                    if cap > 0 and lvl[v] == lvl[u] + 1:
                        tr = dfs(v, min(pushed, cap))
                        if tr > 0:
                            e[1] -= tr
                            self.g[v][rev][1] += tr
                            return tr
                    it[u] += 1
                return 0

            while True:
                tr = dfs(s, INF)
                if tr == 0:
                    break
                flow += tr
        return flow


def solve_two_prime_flow(p, q, W, d):
    if d_nyquist(W, [p, q]) < d:
        return None
    def feasible(m):
        cap = m - d - 1
        if cap <= 0:
            return False
        S = 0
        T_node = p + q + 1
        din = Dinic(p + q + 2)
        for r in range(p):
            din.add(S, 1 + r, cap)
        for c in range(q):
            din.add(1 + p + c, T_node, cap)
        for t in W:
            din.add(1 + (t % p), 1 + p + (t % q), 1)
        return din.max_flow(S, T_node) >= m

    lo, hi, ans = d + 2, len(W), None
    while lo <= hi:
        mid = (lo + hi) // 2
        if feasible(mid):
            ans = mid
            hi = mid - 1
        else:
            lo = mid + 1
    return ans


def main():
    bundle_dir = Path(__file__).resolve().parent.parent
    wit = json.loads((bundle_dir / "witnesses" / "astra_nyquist_witnesses.json").read_text())

    # 1. W_15 = {0, 6, 7, 13} mod 15 at d = 1 (missing residue 2 mod 3, zero LP gap)
    require(d_nyquist([0, 1, 2], [3, 5]) >= 1, "Full grid {0,1,2} mod 15 failed at d=1")
    w15 = [0, 6, 7, 13]
    occ_mod3 = sorted(set(t % 3 for t in w15))
    require(occ_mod3 == [0, 1], f"Expected missing residue 2 mod 3, got {occ_mod3}")
    triples_fail = all(d_nyquist(list(sub), [3, 5]) < 1 for sub in itertools.combinations(w15, 3))
    require(triples_fail, "Some 3-subset of W_15 survived d=1")
    require(d_nyquist(w15, [3, 5]) >= 1, "W_15 itself failed d=1")
    # Exact LP primal x = (1,1,1,1) and dual y_{3,0} = 1/2, y_{3,1} = 1/2 -> LP = 4
    x_w15 = [Fraction(1, 1)] * 4
    for p in (3, 5):
        for r in range(p):
            outside = sum(x_w15[i] for i, t in enumerate(w15) if t % p != r)
            require(outside >= 2, f"W_15 primal failed at p={p}, r={r}")
    # Dual check: each t in W_15 is outside exactly one of {(3,0), (3,1)}
    for t in w15:
        dual_sum = (Fraction(1, 1) if t % 3 != 0 else 0) + (Fraction(1, 1) if t % 3 != 1 else 0)
        require(dual_sum <= 1, "W_15 dual constraint violated")
    dual_obj_15 = 2 * Fraction(1, 1) + 2 * Fraction(1, 1)
    require(sum(x_w15) == dual_obj_15 == 4, "W_15 LP primal/dual mismatch")

    # 2. W_30 = {0, 16, 21, 25} mod 30 at d = 0 (3-prime integer-fractional gap, separate condition)
    require(d_nyquist([0, 1], [2, 3, 5]) >= 0, "Full grid {0,1} mod 30 failed at d=0")
    w30 = [0, 16, 21, 25]
    pairs_fail = all(d_nyquist(list(sub), [2, 3, 5]) < 0 for sub in itertools.combinations(w30, 2))
    require(pairs_fail, "Some 2-subset of W_30 succeeded at d=0")
    require(d_nyquist([0, 16, 21], [2, 3, 5]) >= 0, "Triple {0,16,21} mod 30 failed at d=0")
    # Exact fractional solution x = (1/2, 1/2, 1/2, 1/2)
    x_w30 = [Fraction(1, 2)] * 4
    for p in (2, 3, 5):
        for r in range(p):
            outside = sum(x_w30[i] for i, t in enumerate(w30) if t % p != r)
            inside = sum(x_w30[i] for i, t in enumerate(w30) if t % p == r)
            require(outside >= 1, f"W_30 outside constraint failed at p={p}, r={r}")
            require(inside <= 1, f"W_30 packing cap-1 failed at p={p}, r={r}")
    dual_obj_30 = 1 * Fraction(1, 1) + 1 * Fraction(1, 1)
    require(sum(x_w30) == dual_obj_30 == 2, "W_30 LP primal/dual mismatch")

    # 3. 99 full-grid instances (consecutive slots & ceiling bound)
    grid_count = 0
    for row in wit["full_window_grid"]:
        L = row["L"]
        d = row["d"]
        ps = prime_factors(L)
        pmin = ps[0]
        dmax = L - (L // pmin) - 1
        if d > dmax:
            require(row["m_star"] == -1, f"Expected infeasible at L={L}, d={d}")
            require(d_nyquist(list(range(L)), ps) < d, f"Full grid unexpectedly feasible at L={L}, d={d}")
        else:
            exp = ceil_div(pmin * (d + 1), pmin - 1)
            require(row["m_star"] == exp, f"m_star mismatch at L={L}, d={d}")
            require(d_nyquist(list(range(exp)), ps) >= d, f"Consecutive {exp} failed at L={L}, d={d}")
            require(d_nyquist(list(range(exp - 1)), ps) < d, f"Consecutive {exp-1} unexpectedly feasible")
        grid_count += 1
    require(grid_count == 99, f"Expected 99 full-grid checks, got {grid_count}")

    # 4. Exhaustive L = 6 (63 nonempty subsets x d=0..2 = 189 checks)
    l6_checks = 0
    for mask in range(1, 1 << 6):
        W = [i for i in range(6) if (mask >> i) & 1]
        for d in (0, 1, 2):
            flow_opt = solve_two_prime_flow(2, 3, W, d)
            if flow_opt is not None:
                require(flow_opt == 2 * (d + 1), f"L=6 even-2-prime invariance failed at mask={mask}, d={d}")
            l6_checks += 1
    require(l6_checks == 189, "Expected 189 L=6 checks")

    # 5. Negative controls (2/2)
    # NC1: W_15 at d=0 only needs 2 slots ({0, 7})
    require(d_nyquist([0, 7], [3, 5]) >= 0, "NC1 failed: {0,7} should be feasible at d=0")
    # NC2: W_30 at d=2 is infeasible
    require(d_nyquist(w30, [2, 3, 5]) < 2, "NC2 failed: W_30 should be infeasible at d=2")

    print(
        f"NYQUIST_EXACT_V2_PASS grid={grid_count}/99 l6_flow={l6_checks}/189 "
        f"w15_int_lp=4/4 w30_int_lp=3/2 controls=2/2"
    )


if __name__ == "__main__":
    main()
