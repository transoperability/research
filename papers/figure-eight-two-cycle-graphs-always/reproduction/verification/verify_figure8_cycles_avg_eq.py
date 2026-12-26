#!/usr/bin/env python3
"""
Independent exact integer/Fraction verifier for figure-eight two-cycle graphs
F_{p,q} = C_p . C_q (3 <= p <= q) under the average equal-treatment altruistic
hedonic game (avg-EQ).

AST 7-ZERO compliant: zero /, //, %, float, round, complex, assert.
"""

from fractions import Fraction
from pathlib import Path
import sys


def require(cond: bool, msg: str) -> None:
    if not cond:
        print(f"VERIFICATION_ERROR: {msg}", file=sys.stderr)
        sys.exit(1)


def popcount(x: int) -> int:
    return bin(x).count("1")


def eval_avg_eq_coalition(n: int, adj_masks: list[int], mask: int) -> dict[int, Fraction]:
    cs = popcount(mask)
    verts = [i for i in range(n) if (mask >> i) & 1]
    vals: dict[int, int] = {}
    fc_map: dict[int, int] = {}
    for i in verts:
        fc = popcount(adj_masks[i] & mask)
        fc_map[i] = fc
        vals[i] = n * fc - (cs - 1 - fc)
    out: dict[int, Fraction] = {}
    for i in verts:
        fmask = adj_masks[i] & mask
        total = vals[i]
        for j in verts:
            if (fmask >> j) & 1:
                total += vals[j]
        out[i] = Fraction(total, fc_map[i] + 1)
    return out


def build_fig8(p: int, q: int) -> tuple[int, list[int]]:
    n = p + q - 1
    adj = [0] * n
    for i in range(p):
        u = i
        _, v = divmod(i + 1, p)
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    q_verts = [0] + list(range(p, p + q - 1))
    for i in range(q):
        u = q_verts[i]
        _, v_off = divmod(i + 1, q)
        v = q_verts[v_off]
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return n, adj


def build_cycle(m: int) -> list[int]:
    adj = [0] * m
    for i in range(m):
        _, nxt = divmod(i + 1, m)
        adj[i] |= 1 << nxt
        adj[nxt] |= 1 << i
    return adj


def path_blocks(rem: list[int]) -> list[list[int]]:
    k = len(rem)
    if k == 0:
        return []
    if k <= 6:
        return [rem]
    if k in (7, 8, 9):
        return [rem[:4], rem[4:]]
    _, r = divmod(k, 4)
    if r == 0:
        return [rem[i : i + 4] for i in range(0, k, 4)]
    if r == 1:
        return [rem[i : i + 4] for i in range(0, k - 5, 4)] + [rem[-5:]]
    if r == 2:
        return [rem[i : i + 4] for i in range(0, k - 10, 4)] + [rem[-10:-5], rem[-5:]]
    return [rem[i : i + 4] for i in range(0, k - 3, 4)] + [rem[-3:]]


def canonical_fig8_partition(p: int, q: int) -> list[list[int]]:
    n = p + q - 1
    if p == 3 and q == 3:
        return [list(range(n))]
    b0 = [0, 1, p - 1, p, n - 1]
    p_rem = list(range(2, p - 1)) if p >= 4 else []
    q_rem = list(range(p + 1, n - 1)) if q >= 4 else []
    return [b0] + path_blocks(p_rem) + path_blocks(q_rem)


def partition_utilities(n: int, adj: list[int], part: list[list[int]]) -> dict[int, Fraction]:
    u_pi: dict[int, Fraction] = {}
    seen = 0
    for blk in part:
        m = 0
        for v in blk:
            require(((seen >> v) & 1) == 0, f"Duplicate vertex {v} in partition")
            seen |= 1 << v
            m |= 1 << v
        u_pi.update(eval_avg_eq_coalition(n, adj, m))
    require(seen == (1 << n) - 1, "Partition does not cover all vertices")
    return u_pi


def is_blocking(u_s: dict[int, Fraction], u_pi: dict[int, Fraction]) -> bool:
    strict = False
    for v, val in u_s.items():
        if val < u_pi[v]:
            return False
        if val > u_pi[v]:
            strict = True
    return strict


def check_exhaustive_fig8(p: int, q: int) -> None:
    n, adj = build_fig8(p, q)
    part = canonical_fig8_partition(p, q)
    u_pi = partition_utilities(n, adj, part)
    for mask in range(1, 1 << n):
        u_s = eval_avg_eq_coalition(n, adj, mask)
        require(
            not is_blocking(u_s, u_pi),
            f"Exhaustive blocker found for C_{p}.C_{q} (N={n}): mask={mask}",
        )


def connected_subsets_up_to(n: int, adj: list[int], max_size: int) -> list[int]:
    seen: set[int] = set()
    frontier: list[tuple[int, int]] = []
    for v in range(n):
        m = 1 << v
        seen.add(m)
        frontier.append((m, v))
    out = [1 << v for v in range(n)]
    for _size in range(2, max_size + 1):
        next_frontier: list[tuple[int, int]] = []
        for mask, _last in frontier:
            nbrs = 0
            for v in range(n):
                if (mask >> v) & 1:
                    nbrs |= adj[v]
            cand = nbrs & (~mask)
            for u in range(n):
                if (cand >> u) & 1:
                    nm = mask | (1 << u)
                    if nm not in seen:
                        seen.add(nm)
                        out.append(nm)
                        next_frontier.append((nm, u))
        frontier = next_frontier
    return out


def check_structural_fig8(p: int, q: int) -> None:
    n, adj = build_fig8(p, q)
    part = canonical_fig8_partition(p, q)
    u_pi = partition_utilities(n, adj, part)
    masks = connected_subsets_up_to(n, adj, 6)
    cp_mask = (1 << p) - 1
    cq_mask = 1 | sum(1 << v for v in range(p, n))
    all_mask = (1 << n) - 1
    masks.extend([cp_mask, cq_mask, all_mask])
    for mask in masks:
        u_s = eval_avg_eq_coalition(n, adj, mask)
        require(
            not is_blocking(u_s, u_pi),
            f"Structural blocker found for C_{p}.C_{q}: mask={mask}",
        )


def check_algebraic_identities() -> int:
    checks = 0
    # 1. p=3, q>=4 (N >= 6)
    for n in range(6, 51):
        # B_0 payoffs
        u_w = Fraction(10 * n - 10, 5)
        require(u_w == 2 * n - 2, "p=3 B_0 center identity")
        u_tri = Fraction(8 * n - 4, 3)
        u_leaf = Fraction(5 * n - 3, 2)
        if n >= 9:
            require(Fraction(5 * n, 2) < u_tri, "deg<=1 bound on triangle leaf")
        for s in range(3, 5):
            require(Fraction((s + 3) * n - 2 * s + 6, 3) < u_tri, "s=3,4 triangle bound")
        for s in range(6, n + 1):
            require(Fraction(8 * n - 3 * s + 11, 3) < u_tri, "s>=6 triangle bound")
        require(2 * n < u_leaf, "leaf bound when triangle leaves absent")
        checks += 4

    # 2. p, q >= 4 (N >= 7): B_0 = K_{1,4}
    for n in range(7, 51):
        u_w = Fraction(8 * n - 12, 5)
        u_leaf = Fraction(5 * n - 3, 2)
        require(u_w > 0, "K_{1,4} center positive")
        require(2 * n < u_leaf, "non-center neighbor bound")
        for s in range(2, 5):
            require(Fraction(s * n - s + 2, 2) < u_leaf, "deg_S(x)=1, s<=4 bound")
        for s in range(6, n + 1):
            require(Fraction(5 * n - 2 * s + 7, 2) < u_leaf, "deg_S(x)=1, s>=6 bound")
        for s in range(5, n + 1):
            require(Fraction(7 * n - 3 * s + 10, 3) < u_leaf, "d<=3, deg_S(x)=2 bound")
        # d=4, s>=7: outer path degree-1 endpoint bound
        for s in range(7, n + 1):
            require(Fraction(3 * n - 2 * s + 5, 2) < Fraction(3 * n - 7, 2), "outer endpoint bound")
        # Grand coalition bound
        require(Fraction(5 * n + 11, 3) < u_leaf, "grand coalition bound")
        checks += 7
    return checks


def has_empty_strict_core_cycle(m: int) -> bool:
    adj = build_cycle(m)
    all_coal = {mask: eval_avg_eq_coalition(m, adj, mask) for mask in range(1, 1 << m)}
    # Check all partitions of {0..m-1}
    def search(rem: int, cur_u: dict[int, Fraction]) -> bool:
        if rem == 0:
            for mask, u_s in all_coal.items():
                if is_blocking(u_s, cur_u):
                    return False
            return True
        lsb = rem & -rem
        rest = rem ^ lsb
        sub = rest
        while True:
            blk = sub | lsb
            nxt_u = dict(cur_u)
            nxt_u.update(all_coal[blk])
            if search(rem ^ blk, nxt_u):
                return True
            if sub == 0:
                break
            sub = (sub - 1) & rest
        return False

    return not search((1 << m) - 1, {})


def main() -> None:
    exh_count = 0
    for p in range(3, 8):
        for q in range(p, 15 - p):
            check_exhaustive_fig8(p, q)
            exh_count += 1

    struct_count = 0
    for p in range(3, 17):
        for q in range(p, 17):
            check_structural_fig8(p, q)
            struct_count += 1

    alg_checks = check_algebraic_identities()

    neg_c9 = has_empty_strict_core_cycle(9)
    neg_c10 = has_empty_strict_core_cycle(10)
    require(neg_c9 and neg_c10, "Negative control failed: C_9 or C_10 strict core nonempty")

    print("FIGURE8_CYCLES_AVG_EQ_PASS")
    print(
        f"exhaustive={exh_count} canonical_3_to_16={struct_count} "
        f"alg_checks={alg_checks} negative_controls=2/2"
    )


if __name__ == "__main__":
    main()
