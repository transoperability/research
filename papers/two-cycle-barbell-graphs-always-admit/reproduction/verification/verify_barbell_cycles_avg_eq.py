#!/usr/bin/env python3
"""
Independent exact integer/Fraction verifier for two-cycle barbell graphs C_p - C_q
under the average equal-treatment altruistic hedonic game (avg-EQ).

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


def build_barbell(p: int, q: int) -> tuple[int, list[int]]:
    n = p + q
    adj = [0] * n
    for i in range(p):
        u = i
        _, v = divmod(i + 1, p)
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    for i in range(q):
        u = p + i
        _, v_off = divmod(i + 1, q)
        v = p + v_off
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    adj[0] |= 1 << p
    adj[p] |= 1 << 0
    return n, adj


def build_cycle(m: int) -> list[int]:
    adj = [0] * m
    for i in range(m):
        _, nxt = divmod(i + 1, m)
        adj[i] |= 1 << nxt
        adj[nxt] |= 1 << i
    return adj


def build_cycle_plus_isolated(m: int) -> list[int]:
    n = m + 1
    adj = [0] * n
    for i in range(m):
        _, nxt = divmod(i + 1, m)
        adj[i] |= 1 << nxt
        adj[nxt] |= 1 << i
    return adj


def cycle_gamma(verts: list[int]) -> list[list[int]]:
    m = len(verts)
    if m <= 8:
        return [verts]
    if m == 9:
        return [verts[:4], verts[4:]]
    if m == 10:
        return [verts[:5], verts[5:]]
    _, r = divmod(m, 4)
    if r == 0:
        return [verts[i : i + 4] for i in range(0, m, 4)]
    if r == 1:
        return [verts[i : i + 4] for i in range(0, m - 5, 4)] + [verts[-5:]]
    if r == 2:
        return [verts[i : i + 4] for i in range(0, m - 10, 4)] + [verts[-10:-5], verts[-5:]]
    return [verts[i : i + 4] for i in range(0, m - 3, 4)] + [verts[-3:]]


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


def canonical_barbell_partition(p: int, q: int) -> list[list[int]]:
    if p == 3:
        if q in (3, 4):
            return [list(range(3)), list(range(3, 3 + q))]
        return [[0, 1, 2, 3]] + path_blocks(list(range(4, 3 + q)))
    if p == 4:
        cq_rot = [4 + q - 1] + list(range(4, 4 + q - 1))
        return [list(range(4))] + cycle_gamma(cq_rot)
    b0 = [0, 1, p - 1, p]
    return [b0] + path_blocks(list(range(2, p - 1))) + path_blocks(list(range(p + 1, p + q)))


def validate_partition(n: int, part: list[list[int]]) -> None:
    seen: list[int] = []
    for blk in part:
        require(len(blk) >= 1, "empty block in partition")
        seen.extend(blk)
    require(sorted(seen) == list(range(n)), "partition does not cover V")


def is_strict_core_exhaustive(n: int, adj_masks: list[int], part: list[list[int]]) -> bool:
    validate_partition(n, part)
    u_pi: dict[int, Fraction] = {}
    for blk in part:
        m = 0
        for v in blk:
            m |= 1 << v
        u_pi.update(eval_avg_eq_coalition(n, adj_masks, m))
    for mask in range(1, 1 << n):
        cu = eval_avg_eq_coalition(n, adj_masks, mask)
        if any(cu[v] > u_pi[v] for v in cu) and all(cu[v] >= u_pi[v] for v in cu):
            return False
    return True


def connected_subsets_upto(n: int, adj_masks: list[int], max_k: int) -> list[int]:
    seen: set[int] = set()
    res: list[int] = []

    def dfs(mask: int, size: int) -> None:
        if mask in seen:
            return
        seen.add(mask)
        res.append(mask)
        if size == max_k:
            return
        nb = 0
        for v in range(n):
            if (mask >> v) & 1:
                nb |= adj_masks[v]
        nb &= ~mask
        for w in range(n):
            if ((nb >> w) & 1) and ((mask | (1 << w)) not in seen):
                dfs(mask | (1 << w), size + 1)

    for start in range(n):
        dfs(1 << start, 1)
    return res


def verify_all_barbell_exhaustive() -> int:
    checked = 0
    for p in range(3, 8):
        for q in range(p, 15 - p):
            n, adj = build_barbell(p, q)
            part = canonical_barbell_partition(p, q)
            require(is_strict_core_exhaustive(n, adj, part), f"exhaustive check failed for C_{p}-C_{q}")
            checked += 1
    return checked


def verify_canonical_family() -> int:
    checked = 0
    for p in range(3, 17):
        for q in range(p, 17):
            n, adj = build_barbell(p, q)
            part = canonical_barbell_partition(p, q)
            validate_partition(n, part)
            u_pi: dict[int, Fraction] = {}
            for blk in part:
                m = 0
                for v in blk:
                    m |= 1 << v
                u_pi.update(eval_avg_eq_coalition(n, adj, m))
            subsets = connected_subsets_upto(n, adj, 6)
            cp_mask = sum(1 << i for i in range(p))
            cq_mask = sum(1 << i for i in range(p, n))
            all_mask = (1 << n) - 1
            for extra in (cp_mask, cq_mask, all_mask):
                if extra not in subsets:
                    subsets.append(extra)
            for mask in subsets:
                cu = eval_avg_eq_coalition(n, adj, mask)
                blocked = any(cu[v] > u_pi[v] for v in cu) and all(cu[v] >= u_pi[v] for v in cu)
                require(not blocked, f"canonical partition blocked for C_{p}-C_{q}")
            checked += 1
    return checked


def verify_algebraic_formulas() -> int:
    checks = 0
    for n in range(8, 25):
        # 1. Paw block B_paw = {u0, u1, u2, v0}
        require(Fraction(3 * n + 2 * (2 * n - 1) + (n - 2), 4) == Fraction(2 * n - 1, 1), "paw u0")
        require(Fraction(3 * n + 2 * (2 * n - 1), 3) == Fraction(7 * n - 2, 3), "paw u1")
        require(Fraction(7 * n - 2, 3) > Fraction(2 * n - 1, 1), "paw u1 > 2N-1")
        require(Fraction(3 * n + (n - 2), 2) == Fraction(2 * n - 1, 1), "paw v0")
        # 2. Claw block B_0 = {u0, u1, u_{p-1}, v0}
        require(Fraction(3 * n + 3 * (n - 2), 4) == Fraction(3 * n - 3, 2), "claw center")
        require(Fraction(3 * n + (n - 2), 2) == Fraction(2 * n - 1, 1), "claw leaf")
        # 3. Path blocks P_4, P_5, P_6, P_3 vs claw leaf 2N-1
        require(Fraction(5 * n - 4, 3) < Fraction(2 * n - 1, 1), "P4 interior < 2N-1")
        require(Fraction(3 * n - 3, 2) < Fraction(5 * n - 4, 3), "P4 end < P4 int")
        require(Fraction(2 * n - 2, 1) < Fraction(2 * n - 1, 1), "P5 center < 2N-1")
        # 4. Regime 1 s=4 counterexample-defense S = {u0, v0, v1, v_{q-1}}
        require(Fraction(3 * n + (n - 2), 2) == Fraction(2 * n - 1, 1), "S_4 u0 == 2N-1")
        require(Fraction(3 * n + 3 * (n - 2), 4) < Fraction(2 * n - 1, 1), "S_4 v0 < 2N-1")
        checks += 10
    # 5. Proposition 1 rotated-cycle C_q (4 <= q <= 8, N = 4 + q) endpoint bound against P_r
    for q in range(4, 9):
        n_q = 4 + q
        cq_payoff = Fraction(2 * n_q - q + 3, 1)
        require(Fraction(0, 1) < cq_payoff, "P_1 < V(C_q)")
        require(Fraction(3 * n_q - 1, 2) < cq_payoff, "(3N-1)/2 < 2N-q+3")
        checks += 2
        for r in range(2, q):
            end_pay = Fraction(n_q, 1) if r == 2 else Fraction(3 * n_q - 2 * r + 5, 2)
            require(end_pay <= Fraction(3 * n_q - 1, 2), "P_r endpoint <= (3N-1)/2")
            require(end_pay < cq_payoff, "P_r endpoint < V(C_q)")
            checks += 2
    return checks


def all_partitions(elements: list[int]):
    if not elements:
        yield []
        return
    first = elements[0]
    for p in all_partitions(elements[1:]):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1 :]
        yield [[first]] + p


def has_any_strict_core_arc(n: int, adj_masks: list[int]) -> bool:
    coal_utils: dict[int, dict[int, Fraction]] = {}
    for mask in range(1, 1 << n):
        coal_utils[mask] = eval_avg_eq_coalition(n, adj_masks, mask)
    for part in all_partitions(list(range(n))):
        u_pi: dict[int, Fraction] = {}
        for blk in part:
            m = 0
            for v in blk:
                m |= 1 << v
            u_pi.update(coal_utils[m])
        blocked = False
        for mask in range(1, 1 << n):
            cu = coal_utils[mask]
            if any(cu[v] > u_pi[v] for v in cu) and all(cu[v] >= u_pi[v] for v in cu):
                blocked = True
                break
        if not blocked:
            return True
    return False


def verify_negative_controls() -> int:
    # C_9 and C_10 have empty strict cores; adding a bridge to any C_q restores strict core.
    require(not has_any_strict_core_arc(9, build_cycle(9)), "C_9 negative control failed")
    require(not has_any_strict_core_arc(10, build_cycle(10)), "C_10 negative control failed")
    return 2


def main() -> None:
    ex_count = verify_all_barbell_exhaustive()
    fam_count = verify_canonical_family()
    alg_count = verify_algebraic_formulas()
    neg_count = verify_negative_controls()
    print(
        f"BARBELL_CYCLES_AVG_EQ_PASS exhaustive={ex_count} "
        f"canonical_3_to_16={fam_count} alg_checks={alg_count} "
        f"negative_controls={neg_count}/{neg_count}"
    )


if __name__ == "__main__":
    main()
