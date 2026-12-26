#!/usr/bin/env python3
"""
Standalone exact verification of G30 x GG-03 Non-Adaptive Future-Goal Observation Gap
and the Petersen_10 minimal-fort family.
Pure stdlib, 0 assert, 0 float. Includes positive and negative controls.

Revision 2026-12-05 (2nd pass): the previous fort enumerator built forts as
complements of zero-forcing closures from seed sets of size <= 5. That enumeration
returns closure complements, not inclusion-minimal forts, so it reported 45 "forts"
for the Petersen graph where the fort predicate yields 20. The enumerator below tests
the fort predicate on every nonempty vertex subset and filters by proper-subset
minimality. Every printed value is checked against an expected value and a mismatch
exits 1.
"""
import itertools
import time


def forts_by_predicate(adj, n):
    """All nonempty F with every outside vertex having 0 or >= 2 neighbours in F."""
    all_forts = []
    for mask in range(1, 1 << n):
        F = frozenset(i for i in range(n) if (mask >> i) & 1)
        ok = True
        for v in range(n):
            if v in F:
                continue
            if len(adj[v] & F) == 1:
                ok = False
                break
        if ok:
            all_forts.append(F)
    minimal = [F for F in all_forts if not any(G < F for G in all_forts)]
    return all_forts, minimal


def make_cycle(n):
    adj = [set() for _ in range(n)]
    for i in range(n):
        j = (i + 1) % n
        adj[i].add(j)
        adj[j].add(i)
    return adj


def make_petersen():
    """Outer cycle 0-1-2-3-4-0, inner cycle 5-7-9-6-8-5, spokes i -- i+5."""
    adj = [set() for _ in range(10)]
    for i in range(5):
        j = (i + 1) % 5
        adj[i].add(j)
        adj[j].add(i)
        adj[i].add(i + 5)
        adj[i + 5].add(i)
        adj[i + 5].add(5 + (i + 2) % 5)
        adj[5 + (i + 2) % 5].add(i + 5)
    return adj


def hamming(a, b):
    return len(a ^ b)


def td_of(forts, idx, n):
    target = forts[idx]
    for k in range(n + 1):
        for Q in itertools.combinations(range(n), k):
            qs = set(Q)
            if all((target ^ g) & qs for j, g in enumerate(forts) if j != idx):
                return k
    return n


def na_obs(forts, eps, n):
    bad = [a ^ b for a, b in itertools.combinations(forts, 2) if hamming(a, b) > eps]
    if not bad:
        return 0, ()
    for k in range(1, n + 1):
        for Q in itertools.combinations(range(n), k):
            qs = set(Q)
            if all(d & qs for d in bad):
                return k, Q
    return n, tuple(range(n))


def count_separating(forts, n, k):
    return sum(1 for Q in itertools.combinations(range(n), k)
               if all((a ^ b) & set(Q) for a, b in itertools.combinations(forts, 2)))


def pair_cover(forts, n):
    covered = set()
    dist = {}
    for a, b in itertools.combinations(forts, 2):
        d = hamming(a, b)
        dist[d] = dist.get(d, 0) + 1
        if d == 2:
            covered.add(tuple(sorted(a ^ b)))
    return len(covered), dist


def expect(name, got, want):
    if got != want:
        raise SystemExit(f"MISMATCH {name}: got {got} want {want}")


def main():
    t0 = time.monotonic_ns()

    # 1) OneHot_w=1 for n=5,7,9: TD_max=1, NA_0=NA_1=n-1, all pairs covered.
    for n in (5, 7, 9):
        oh = [frozenset([i]) for i in range(n)]
        cov, _ = pair_cover(oh, n)
        expect(f"onehot{n}_cov", cov, n * (n - 1) // 2)
        expect(f"onehot{n}_td", max(td_of(oh, i, n) for i in range(n)), 1)
        expect(f"onehot{n}_na0", na_obs(oh, 0, n)[0], n - 1)
        expect(f"onehot{n}_na1", na_obs(oh, 1, n)[0], n - 1)

    # 2) Petersen_10: 20 inclusion-minimal forts, all of size 4.
    adj_p = make_petersen()
    all_p, min_p = forts_by_predicate(adj_p, 10)
    expect("petersen_all_forts", len(all_p), 286)
    expect("petersen_min_forts", len(min_p), 20)
    expect("petersen_min_sizes", sorted({len(f) for f in min_p}), [4])
    cov_p, dist_p = pair_cover(min_p, 10)
    expect("petersen_pair_cover", cov_p, 0)
    expect("petersen_dist", dict(sorted(dist_p.items())), {4: 105, 6: 70, 8: 15})
    td_p = max(td_of(min_p, i, 10) for i in range(20))
    expect("petersen_td_max", td_p, 3)
    na0_p, _ = na_obs(min_p, 0, 10)
    na1_p, _ = na_obs(min_p, 1, 10)
    na2_p, _ = na_obs(min_p, 2, 10)
    expect("petersen_na0", na0_p, 5)
    expect("petersen_na1", na1_p, 5)
    expect("petersen_na2", na2_p, 5)
    sep5 = count_separating(min_p, 10, 5)
    expect("petersen_sep_5", sep5, 12)
    outer = set(range(5))
    expect("petersen_outer_separates", len({frozenset(fort & outer) for fort in min_p}), 20)
    expect("petersen_sep_le4", sum(count_separating(min_p, 10, k) for k in range(5)), 0)
    expect("petersen_td_sets_le2", sum(
        1 for i in range(20) for k in (0, 1, 2)
        if any(all((min_p[i] ^ g) & set(Q) for j, g in enumerate(min_p) if j != i)
               for Q in itertools.combinations(range(10), k))), 0)

    # 3) Negative control: Cycle_C6 has 5 minimal forts, no exact pair cover, NA_0=3<5.
    adj_c = make_cycle(6)
    all_c, min_c = forts_by_predicate(adj_c, 6)
    expect("c6_min_forts", len(min_c), 5)
    cov_c, dist_c = pair_cover(min_c, 6)
    expect("c6_pair_cover", cov_c, 0)
    expect("c6_dist", sorted(dist_c.items()), [(3, 6), (4, 3), (6, 1)])
    expect("c6_td", {td_of(min_c, i, 6) for i in range(5)}, {2})
    triple = {0, 1, 3}
    expect("c6_triple_separates", len({frozenset(fort & triple) for fort in min_c}), 5)
    na0_c, _ = na_obs(min_c, 0, 6)
    expect("c6_na0", na0_c, 3)
    expect("c6_sep_le2", sum(count_separating(min_c, 6, k) for k in (1, 2)), 0)

    ms = (time.monotonic_ns() - t0) // 1_000_000
    print(
        f"VERIFIED_G30_NONADAPTIVE_GAP onehot_5_7_9=PASS "
        f"petersen10_minforts={len(min_p)} pair_cover={cov_p}/45 "
        f"dist=105_70_15 td_max={td_p} na0={na0_p} na1={na1_p} na2={na2_p} "
        f"sep5={sep5} negctrl_C6_forts={len(min_c)} cov={cov_c}/15 na0={na0_c} "
        f"elapsed={ms}ms"
    )


if __name__ == "__main__":
    main()
