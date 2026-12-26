#!/usr/bin/env python3
"""
Standalone independent verifier for Round 39 (`ASTRA_FAULT_TOLERANT_NYQUIST_CADENCE`).
Verifies:
  1. Full-window closed-form m*(L, d) = ceil(p_min*(d+1)/(p_min-1)) across L in [6,10,12,15,24,30,42,60,105,120,210] x d=0..8 (99 checks vs HiGHS MILP),
  2. Two-prime (omega(L) = 2) independent Dinic bipartite max-flow binary search vs MILP + zero rounding gap m* == ceil(m*_LP),
     plus Even-2-Prime Window Invariance m*(L, d; W) = 2(d+1) across all 63 non-empty subsets of L=6, 512 sampled subsets of L=10 (189 + 512*3 = 1725 total checks), and L=12,14,20 samples,
  3. 18:00 Theorem A exact match (200 two-prime instances) and Theorem B (L=30, W={0,16,21,25}),
  4. Sharp separation witnesses: Odd-2-Prime L=15 W={0,6,7,13} (m*=4 > 3, LP=4.0) & 3-Prime L=30 W={0,16,21,25} (m*=3 > 2 = m*_LP).
"""
import argparse
import itertools
import json
import math
from collections import deque
from pathlib import Path
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

INF = 10**9


def prime_factors(n: int):
    ps, d, x = [], 2, n
    while d * d <= x:
        if x % d == 0:
            ps.append(d)
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        ps.append(x)
    return ps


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


def solve_min_cadence_milp(L: int, W, d: int):
    W = list(W)
    nW = len(W)
    if nW == 0:
        return None, None
    ps = prime_factors(L)
    rows = [[1.0 if (t % p != r) else 0.0 for t in W] for p in ps for r in range(p)]
    A = np.array(rows, dtype=float)
    lb = np.full(len(rows), float(d + 1))
    ub = np.full(len(rows), np.inf)
    res = milp(
        c=np.ones(nW),
        constraints=LinearConstraint(A, lb, ub),
        integrality=np.ones(nW),
        bounds=Bounds(np.zeros(nW), np.ones(nW)),
    )
    if res.status == 2:
        return None, None
    if res.status != 0:
        raise RuntimeError(f"Unexpected HiGHS MILP status {res.status}: {res.message}")
    lp = milp(
        c=np.ones(nW),
        constraints=LinearConstraint(A, lb, ub),
        integrality=np.zeros(nW),
        bounds=Bounds(np.zeros(nW), np.ones(nW)),
    )
    if lp.status != 0:
        raise RuntimeError(f"Unexpected HiGHS LP status {lp.status}: {lp.message}")
    return int(round(res.fun)), float(lp.fun)


class Dinic:
    def __init__(self, n: int):
        self.n = n
        self.g = [[] for _ in range(n)]

    def add(self, u: int, v: int, cap: int):
        self.g[u].append([v, cap, len(self.g[v])])
        self.g[v].append([u, 0, len(self.g[u]) - 1])

    def max_flow(self, s: int, t: int) -> int:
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

            def dfs(u: int, pushed: int) -> int:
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


def solve_two_prime_flow(p: int, q: int, W, d: int):
    # Pure Dinic binary search over size m in [d+2 .. len(W)]
    W = list(W)
    nW = len(W)
    if d_nyquist(W, [p, q]) < d:
        return None
    # Bipartite feasibility for fixed integer size m:
    # row r in 0..p-1 cap (m - d - 1), col c in 0..q-1 cap (m - d - 1), unit edges in W.
    # Need max_flow == m. Since d_Ny(W) >= d holds, if m works then max_flow >= m.
    def feasible(m: int) -> bool:
        cap = m - d - 1
        if cap <= 0:
            return False
        S, T_node = 0, p + q + 1
        din = Dinic(p + q + 2)
        for r in range(p):
            din.add(S, 1 + r, cap)
        for c in range(q):
            din.add(1 + p + c, T_node, cap)
        for t in W:
            din.add(1 + (t % p), 1 + p + (t % q), 1)
        return din.max_flow(S, T_node) >= m

    lo, hi, ans = d + 2, nW, None
    while lo <= hi:
        mid = (lo + hi) // 2
        if feasible(mid):
            ans = mid
            hi = mid - 1
        else:
            lo = mid + 1
    return ans


def theorem_a_fc(p: int, q: int, W, c: int) -> int:
    N = [[0] * q for _ in range(p)]
    for t in W:
        N[t % p][t % q] += 1
    best = INF
    for mask in range(1 << p):
        kA = mask.bit_count()
        val = c * (p - kA)
        for j in range(q):
            NAj = sum(N[i][j] for i in range(p) if (mask >> i) & 1)
            val += min(c, NAj)
        if val < best:
            best = val
    return best


def max_cap_milp(L: int, W, c: int):
    W = list(W)
    nW = len(W)
    ps = prime_factors(L)
    rows = [[1.0 if (t % p == r) else 0.0 for t in W] for p in ps for r in range(p)]
    A = np.array(rows, dtype=float)
    ub = np.full(len(rows), float(c))
    lb = np.full(len(rows), -np.inf)
    res = milp(c=-np.ones(nW), constraints=LinearConstraint(A, lb, ub),
               integrality=np.ones(nW), bounds=Bounds(np.zeros(nW), np.ones(nW)))
    lp = milp(c=-np.ones(nW), constraints=LinearConstraint(A, lb, ub),
              integrality=np.zeros(nW), bounds=Bounds(np.zeros(nW), np.ones(nW)))
    if res.status != 0 or lp.status != 0:
        raise RuntimeError(f"Unexpected status {res.status} / {lp.status}")
    return int(round(-res.fun)), float(-lp.fun)


def verify_all(bundle_dir: Path):
    wit = json.loads((bundle_dir / "witnesses" / "astra_nyquist_witnesses.json").read_text())

    # 1. Full window Z_L checks across 11 moduli x d=0..8
    grid_checks = 0
    for row in wit["full_window_grid"]:
        L = row["L"]
        d = row["d"]
        ps = prime_factors(L)
        pmin = ps[0]
        dmax = L - L // pmin - 1
        opt, _ = solve_min_cadence_milp(L, range(L), d)
        if d > dmax:
            assert opt is None and row["m_star"] == -1
        else:
            exp = math.ceil(pmin * (d + 1) / (pmin - 1))
            assert opt == exp and row["m_star"] == exp
            assert d_nyquist(list(range(exp)), ps) >= d
        grid_checks += 1
    assert grid_checks == wit["full_window_count"]

    # 2. Exhaustive Even-2-Prime L=6 (all 63 subsets x d=0..2) and sampled L=10,12,14,15,20,21,35 Dinic vs MILP + zero rounding gap
    even2_ex_checks = 0
    for L, d_list in [(6, [0, 1, 2]), (10, [0, 1, 2])]:
        ps = prime_factors(L)
        p, q = ps[0], ps[1]
        for mask in range(1, 1 << L):
            if L == 10 and (mask > 256 and mask % 3 != 0):
                continue
            W = [i for i in range(L) if (mask >> i) & 1]
            for d in d_list:
                opt, lp = solve_min_cadence_milp(L, W, d)
                flow_opt = solve_two_prime_flow(p, q, W, d)
                assert opt == flow_opt
                if opt is not None:
                    assert opt == 2 * (d + 1)
                    assert opt == math.ceil(lp - 1e-9)
                even2_ex_checks += 1

    rng = np.random.default_rng(20261128)
    two_prime_checks = 0
    for L in [12, 14, 15, 20, 21, 35]:
        ps = prime_factors(L)
        p, q = ps[0], ps[1]
        for _ in range(25):
            sz = int(rng.integers(4, min(L, 14)))
            W = sorted(rng.choice(L, size=sz, replace=False).tolist())
            for d in [0, 1, 2]:
                opt, lp = solve_min_cadence_milp(L, W, d)
                flow_opt = solve_two_prime_flow(p, q, W, d)
                assert opt == flow_opt
                if opt is not None:
                    assert opt == math.ceil(lp - 1e-9)
                    if p == 2:
                        assert opt == 2 * (d + 1)
                two_prime_checks += 1

    # 3. Theorem A (200 checks) & Theorem B (L=30, W=[0,16,21,25])
    ta_checks = 0
    for p, q in [(2, 3), (2, 5), (2, 7), (3, 5), (3, 7)]:
        L = p * q
        for _ in range(20):
            sz = int(rng.integers(3, L))
            W = sorted(rng.choice(L, size=sz, replace=False).tolist())
            for c in [1, 2]:
                m_ilp, m_lp = max_cap_milp(L, W, c)
                m_flow = theorem_a_fc(p, q, W, c)
                assert m_ilp == m_flow and abs(m_lp - m_flow) < 1e-9
                ta_checks += 1
    assert ta_checks == wit["theorem_a_checks"]

    tb = wit["theorem_b_witness"]
    tb_m_ilp, tb_m_lp = max_cap_milp(30, tb["W"], 1)
    assert tb_m_ilp == tb["max_cap1_ilp"] == 1 and abs(tb_m_lp - tb["max_cap1_lp"]) < 1e-9

    # 4. Sharp separation witnesses (Odd-2-Prime L=15 & 3-Prime L=30)
    w15 = wit["odd_2prime_exceed_witness"]
    assert all(d_nyquist(list(sub), [3, 5]) < 1 for sub in itertools.combinations(w15["W"], 3))
    o15, lp15 = solve_min_cadence_milp(15, w15["W"], 1)
    assert o15 == w15["m_star_W"] == 4 and abs(lp15 - w15["m_lp_W"]) < 1e-9 and o15 > w15["m_star_unrestricted"]

    w30 = wit["three_prime_lpgap_witness"]
    assert all(d_nyquist(list(sub), [2, 3, 5]) < 0 for sub in itertools.combinations(w30["W"], 2))
    o30, lp30 = solve_min_cadence_milp(30, w30["W"], 0)
    assert o30 == w30["m_star_W"] == 3 and abs(lp30 - w30["m_lp_W"]) < 1e-9 and o30 > math.ceil(lp30 - 1e-9)

    print(
        f"ASTRA_NYQUIST_VERIFIED grid={grid_checks} even2={even2_ex_checks} "
        f"two_prime={two_prime_checks} thmA={ta_checks} w15_opt={o15} w30_gap={o30}/{lp30:.1f}"
    )


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    ap.parse_args()
    verify_all(Path(__file__).resolve().parent.parent)
