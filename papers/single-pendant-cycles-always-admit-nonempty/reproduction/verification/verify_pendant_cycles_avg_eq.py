#!/usr/bin/env python3
"""
Independent exact integer/Fraction verifier for single-pendant cycles C_m + e_pend
under the average equal-treatment altruistic hedonic game (avg-EQ).

Zero floats, zero asserts; the only division is the integer divmod used for block splitting (uses Fraction and integer cross-multiplication elsewhere).
"""

from fractions import Fraction
from itertools import combinations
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
    vals = {}
    fc_map = {}
    for i in verts:
        fc = popcount(adj_masks[i] & mask)
        fc_map[i] = fc
        vals[i] = n * fc - (cs - 1 - fc)
    out = {}
    for i in verts:
        fmask = adj_masks[i] & mask
        total = vals[i]
        for j in verts:
            if (fmask >> j) & 1:
                total += vals[j]
        out[i] = Fraction(total, fc_map[i] + 1)
    return out


def build_pendant_cycle(m: int) -> list[int]:
    n = m + 1
    adj = [0] * n
    for i in range(m):
        adj[i] |= (1 << ((i - 1) % m)) | (1 << ((i + 1) % m))
    adj[0] |= 1 << m
    adj[m] |= 1 << 0
    return adj


def build_cycle_plus_isolated(m: int) -> list[int]:
    n = m + 1
    adj = [0] * n
    for i in range(m):
        adj[i] |= (1 << ((i - 1) % m)) | (1 << ((i + 1) % m))
    return adj


def canonical_pendant_partition(m: int) -> list[list[int]]:
    if m in (3, 4):
        return [list(range(m)), [m]]
    claw = [0, 1, m - 1, m]
    rem = list(range(2, m - 1))
    k = len(rem)
    _, r = divmod(k, 4)
    blocks = [claw]
    if k == 2:
        blocks.append(rem)
    elif r == 0:
        for idx in range(0, k, 4):
            blocks.append(rem[idx : idx + 4])
    elif r == 1:
        blocks.append([rem[0]])
        for idx in range(1, k, 4):
            blocks.append(rem[idx : idx + 4])
    elif r == 2:
        blocks.append([rem[0]])
        for idx in range(1, k - 1, 4):
            blocks.append(rem[idx : idx + 4])
        blocks.append([rem[-1]])
    else:  # r == 3
        for idx in range(0, k - 3, 4):
            blocks.append(rem[idx : idx + 4])
        blocks.append(rem[k - 3 : k])
    return blocks


def is_strict_core_exhaustive(n: int, adj_masks: list[int], blocks: list[list[int]]) -> bool:
    u = [Fraction(0)] * n
    seen = 0
    for b in blocks:
        mask = 0
        for v in b:
            mask |= 1 << v
            seen |= 1 << v
        out = eval_avg_eq_coalition(n, adj_masks, mask)
        for v, val in out.items():
            u[v] = val
    require(seen == (1 << n) - 1, "Partition does not cover all vertices")

    for size in range(1, n + 1):
        for comb in combinations(range(n), size):
            mask = 0
            for v in comb:
                mask |= 1 << v
            u_s = eval_avg_eq_coalition(n, adj_masks, mask)
            all_ge = True
            any_gt = False
            for v in comb:
                if u_s[v] < u[v]:
                    all_ge = False
                    break
                if u_s[v] > u[v]:
                    any_gt = True
            if all_ge and any_gt:
                return False
    return True


def gen_all_partitions(items: list[int]):
    if not items:
        yield ()
        return
    first, rest = items[0], items[1:]
    for p in gen_all_partitions(rest):
        yield (1 << first,) + p
        for idx in range(len(p)):
            yield p[:idx] + (p[idx] | (1 << first),) + p[idx + 1 :]


def count_strict_core_all_partitions(n: int, adj_masks: list[int]) -> int:
    all_s = [(m_mask, eval_avg_eq_coalition(n, adj_masks, m_mask)) for m_mask in range(1, 1 << n)]
    sc_count = 0
    for part in gen_all_partitions(list(range(n))):
        u = [Fraction(0)] * n
        for block in part:
            out = eval_avg_eq_coalition(n, adj_masks, block)
            for v, val in out.items():
                u[v] = val
        blocked = False
        for _, u_s in all_s:
            all_ge = True
            any_gt = False
            for v, val in u_s.items():
                if val < u[v]:
                    all_ge = False
                    break
                if val > u[v]:
                    any_gt = True
            if all_ge and any_gt:
                blocked = True
                break
        if not blocked:
            sc_count += 1
    return sc_count


def check_algebraic_claw_and_path_bounds() -> int:
    checked = 0
    for n in range(6, 50):
        # Claw leaf utility 2N - 1 strictly exceeds:
        # 1) disconnected/no-0 bound (3/2)N
        require(Fraction(3 * n, 2) < Fraction(2 * n - 1), f"claw no-0 failed at N={n}")
        # 2) d<=2 with m in S bound (3N - 1)/2
        require(Fraction(3 * n - 1, 2) < Fraction(2 * n - 1), f"claw d<=2 failed at N={n}")
        # 3) d=1 single leaf bound (5N - 1)/3
        require(Fraction(5 * n - 1, 3) < Fraction(2 * n - 1), f"claw d=1 failed at N={n}")
        # 4) P4 inner utility (5N - 4)/3 exceeds P3 center (4N - 2)/3 and P3 endpoint (3N - 1)/2
        require(Fraction(4 * n - 2, 3) < Fraction(5 * n - 4, 3), f"P4 inner vs P3 center failed at N={n}")
        require(Fraction(3 * n - 1, 2) < Fraction(5 * n - 4, 3), f"P4 inner vs P3 end failed at N={n}")
        # 5) P4 endpoint (3N - 3)/2 exceeds P3 center (4N - 2)/3 and P2 utility N
        require(Fraction(4 * n - 2, 3) < Fraction(3 * n - 3, 2), f"P4 end vs P3 center failed at N={n}")
        require(Fraction(n) < Fraction(3 * n - 3, 2), f"P4 end vs P2 failed at N={n}")
        # 6) P3 endpoint (3N - 1)/2 exceeds P4 endpoint (3N - 3)/2 and P3 center (4N - 2)/3
        require(Fraction(3 * n - 3, 2) < Fraction(3 * n - 1, 2), f"P3 end vs P4 end failed at N={n}")
        # 7) Connected S subseteq P_{m-3} of size s >= 5 has endpoint utility <= (3N - 5)/2 < 3(N - 1)/2
        require(Fraction(3 * n - 5, 2) < Fraction(3 * n - 3, 2), f"s>=5 endpoint bound failed at N={n}")
        checked += 9

    # 8) [1, 4, ..., 4, 1] full-path S = P_{m-3} (s = 4q + 2 >= 6, N = s + 4):
    # Second vertex w has deg_S(w) = 2 with one deg-1 and one deg-2 neighbor in S,
    # receiving (5N - 3s + 8)/3 = (2s + 28)/3 < 3(N - 1)/2 = 3(s + 3)/2.
    for q in range(1, 12):
        s = 4 * q + 2
        n = s + 4
        u_w = Fraction(5 * n - 3 * s + 8, 3)
        u_pi_w = Fraction(3 * (n - 1), 2)
        require(u_w < u_pi_w, f"[1,4,...,4,1] second-vertex bound failed at s={s}, N={n}")
        checked += 1
    return checked


def main() -> None:
    # 1. Exhaustive all-partition checks for m=3, 4, and 9
    sc3 = count_strict_core_all_partitions(4, build_pendant_cycle(3))
    sc4 = count_strict_core_all_partitions(5, build_pendant_cycle(4))
    sc9 = count_strict_core_all_partitions(10, build_pendant_cycle(9))
    require(sc3 == 2, f"Expected 2 strict-core partitions for C3+pend, got {sc3}")
    require(sc4 == 2, f"Expected 2 strict-core partitions for C4+pend, got {sc4}")
    require(sc9 == 4, f"Expected 4 strict-core partitions for C9+pend, got {sc9}")

    # 2. Exhaustive subset checks for canonical partition on m=3..14 (all 2^N - 1 coalitions)
    for m in range(3, 15):
        n = m + 1
        adj = build_pendant_cycle(m)
        part = canonical_pendant_partition(m)
        ok = is_strict_core_exhaustive(n, adj, part)
        require(ok, f"Canonical partition failed strict core at m={m}")

    # 3. Algebraic inequality checks across N=6..49 and [1,4,...,4,1] cases
    alg_checks = check_algebraic_claw_and_path_bounds()

    # 4. Explicit check of m=9 (N=10), Pi_9|_{P_6}=[1,4,1], S={2,3,4,5,6}:
    # Inner vertex 4 gets 18 > 46/3, yet endpoints 2 and 6 get 25/2 < 27/2 = u_Pi(6), so S does not block.
    adj_9 = build_pendant_cycle(9)
    mask_s5 = 0
    for v in (2, 3, 4, 5, 6):
        mask_s5 |= 1 << v
    u_s5 = eval_avg_eq_coalition(10, adj_9, mask_s5)
    require(u_s5[4] == Fraction(18) and Fraction(18) > Fraction(46, 3), "Expected u_S(4)=18 > 46/3 for m=9 S={2..6}")
    require(u_s5[2] == Fraction(25, 2) and u_s5[6] == Fraction(25, 2), "Expected endpoints 25/2 for m=9 S={2..6}")
    require(u_s5[6] < Fraction(27, 2), "Endpoint 6 must strictly lose vs 27/2 in Pi_9")

    # 5. Counter-checks:
    # Counter-check A: C_9 without pendant has empty strict core
    adj_c9 = [0] * 9
    for i in range(9):
        adj_c9[i] |= (1 << ((i - 1) % 9)) | (1 << ((i + 1) % 9))
    require(count_strict_core_all_partitions(9, adj_c9) == 0, "C9 must have empty strict core")

    # Counter-check B: C_10 + isolated K_1 fails strict core on cycle+singleton
    adj_c10_k1 = build_cycle_plus_isolated(10)
    ok_disc = is_strict_core_exhaustive(11, adj_c10_k1, [list(range(10)), [10]])
    require(not ok_disc, "C10 U K1 cycle+singleton must NOT be in strict core")

    # Counter-check C: [4, 3, 3] path splitting on C_9 + e_pend fails strict core (blocked by P4 bridging the two P3s)
    ok_33 = is_strict_core_exhaustive(10, build_pendant_cycle(9), [[0, 1, 8, 9], [2, 3, 4], [5, 6, 7]])
    require(not ok_33, "[4, 3, 3] on C9+pend must fail strict core")

    print(
        f"PENDANT_CYCLE_AVG_EQ_PASS exhaustive_sc=(2,2,4) canonical_m=3..14 alg_checks={alg_checks} counterchecks=3/3"
    )


if __name__ == "__main__":
    main()
