"""Exact stdlib verifier for single-seed majority cascades on trees,
d-regular graphs, stars, rings, and the linear public-goods window."""

from fractions import Fraction
from itertools import combinations
import sys


def run_cascade(adj, seed, strict):
    """Run monotone synchronous majority contagion; return (final_size, steps, final_set)."""
    n = len(adj)
    active = set(seed)
    steps = 0
    while True:
        newly = set()
        for v in range(n):
            if v in active:
                continue
            deg = len(adj[v])
            if deg == 0:
                continue
            hits = len(active & adj[v])
            if strict:
                if 2 * hits > deg:
                    newly.add(v)
            else:
                if 2 * hits >= deg:
                    newly.add(v)
        if not newly:
            return len(active), steps, frozenset(active)
        active |= newly
        steps += 1


def make_star(n):
    return [set(range(1, n))] + [{0} for _ in range(n - 1)]


def make_ring(n):
    return [{(i - 1) % n, (i + 1) % n} for i in range(n)]


def make_path(n):
    adj = [set() for _ in range(n)]
    for i in range(n - 1):
        adj[i].add(i + 1)
        adj[i + 1].add(i)
    return adj


def make_complete(n):
    return [set(range(n)) - {i} for i in range(n)]


def make_circulant(n, offsets):
    adj = [set() for _ in range(n)]
    for i in range(n):
        for d in offsets:
            j = (i + d) % n
            if j != i:
                adj[i].add(j)
                adj[j].add(i)
    return adj


def make_spider(leg_lengths):
    """Hub is vertex 0; each leg i has length leg_lengths[i]."""
    adj = [set()]
    for length in leg_lengths:
        prev = 0
        for _ in range(length):
            cur = len(adj)
            adj.append(set())
            adj[prev].add(cur)
            adj[cur].add(prev)
            prev = cur
    return adj


def tree_reachable_strict(adj, seed):
    """Predicted fixed point for single-seed strict majority on a tree."""
    return frozenset({seed} | {u for u in adj[seed] if len(adj[u]) == 1})


def tree_reachable_weak(adj, seed):
    """Predicted fixed point for single-seed weak majority on a tree."""
    visited = {seed}
    stack = [seed]
    while stack:
        v = stack.pop()
        for u in adj[v]:
            if u not in visited and len(adj[u]) <= 2:
                visited.add(u)
                stack.append(u)
    return frozenset(visited)


def all_labeled_trees(n):
    """Enumerate labeled trees on n vertices via Prufer sequences (exact for small n)."""
    if n == 1:
        yield [set()]
        return
    if n == 2:
        yield [{1}, {0}]
        return
    total = n ** (n - 2)
    for code in range(total):
        seq = []
        x = code
        for _ in range(n - 2):
            seq.append(x % n)
            x //= n
        deg = [1] * n
        for v in seq:
            deg[v] += 1
        adj = [set() for _ in range(n)]
        for v in seq:
            for leaf in range(n):
                if deg[leaf] == 1:
                    adj[leaf].add(v)
                    adj[v].add(leaf)
                    deg[leaf] -= 1
                    deg[v] -= 1
                    break
        rem = [i for i in range(n) if deg[i] == 1]
        adj[rem[0]].add(rem[1])
        adj[rem[1]].add(rem[0])
        yield adj


def verify(negative_check=False):
    # 1. Stars and rings for n = 3..40
    for n in range(3, 41):
        star = make_star(n)
        ring = make_ring(n)
        if run_cascade(star, {0}, True)[:2] != (n, 1):
            raise ValueError(f"star hub strict failed at n={n}")
        if n >= 4:
            leaf_res = run_cascade(star, {1}, True)[:2]
            expected_leaf = (n, 1) if (negative_check and n == 8) else (1, 0)
            if leaf_res != expected_leaf:
                raise ValueError(f"star leaf strict failed at n={n}: {leaf_res}")
            if run_cascade(star, {1}, False)[:2] != (1, 0):
                raise ValueError(f"star leaf weak failed at n={n}")
        if run_cascade(ring, {0}, True)[:2] != (1, 0):
            raise ValueError(f"ring strict failed at n={n}")
        if run_cascade(ring, {0}, False)[:2] != (n, n // 2):
            raise ValueError(f"ring weak failed at n={n}")

    # 2. All labeled trees on n = 3..6 (exhaustive check of Theorems 2 & 3)
    tree_count = 0
    for n in range(3, 7):
        for tree in all_labeled_trees(n):
            tree_count += 1
            for s in range(n):
                sz_s, st_s, fin_s = run_cascade(tree, {s}, True)
                if fin_s != tree_reachable_strict(tree, s) or st_s > 1:
                    raise ValueError(f"tree strict theorem failed n={n} s={s}")
                sz_w, st_w, fin_w = run_cascade(tree, {s}, False)
                if fin_w != tree_reachable_weak(tree, s):
                    raise ValueError(f"tree weak theorem failed n={n} s={s}")
                if st_w > n - 1:
                    raise ValueError(f"tree weak time bound failed n={n} s={s}")
                # Check strict global spread iff star hub
                is_star_hub = (len(tree[s]) == n - 1) and all(len(tree[u]) == 1 for u in range(n) if u != s)
                if (sz_s == n) != is_star_hub:
                    raise ValueError(f"star-hub characterization failed n={n} s={s}")

    # 3. Paths and spiders (worked examples)
    for n in (3, 5, 8, 12):
        p = make_path(n)
        for s in (0, n // 2):
            exp_t = max(s, n - 1 - s)
            if run_cascade(p, {s}, False)[:2] != (n, exp_t):
                raise ValueError(f"path weak failed n={n} s={s}")
    sp = make_spider((2, 3, 4))
    if run_cascade(sp, {0}, False)[:2] != (10, 4):
        raise ValueError("spider hub weak failed")
    if run_cascade(sp, {1}, False)[:2] != (2, 1):
        raise ValueError("spider leg weak failed")
    if run_cascade(sp, {0}, True)[:2] != (1, 0):
        raise ValueError("spider hub strict failed")

    # 4. d-regular graphs with d >= 3: no spread under strict or weak
    reg_cases = [
        ("K4", make_complete(4)),
        ("K5", make_complete(5)),
        ("C8(1,2)", make_circulant(8, (1, 2))),
        ("C10(1,2)", make_circulant(10, (1, 2))),
        ("C12(1,2,3)", make_circulant(12, (1, 2, 3))),
    ]
    for name, g in reg_cases:
        degs = {len(nb) for nb in g}
        if len(degs) != 1 or next(iter(degs)) < 3:
            raise ValueError(f"not d>=3 regular: {name}")
        for strict in (True, False):
            if run_cascade(g, {0}, strict)[:2] != (1, 0):
                raise ValueError(f"regular obstruction failed for {name} strict={strict}")

    # 5. Linear public-goods dilemma window: 1 < r < N
    for N in (3, 4, 5, 8, 10, 20, 50):
        count = sum(1 for r in range(1, 2 * N + 1) if Fraction(r, N) < 1 and r > 1)
        if count != N - 2:
            raise ValueError(f"pgg window count failed at N={N}: {count}")

    print("MAJORITY_CASCADES_PASS")
    print(f"stars_and_rings_n=3..40; n=8 star_hub_strict={run_cascade(make_star(8), {0}, True)[:2]} "
          f"star_leaf_strict={run_cascade(make_star(8), {1}, True)[:2]} "
          f"ring_strict={run_cascade(make_ring(8), {0}, True)[:2]} "
          f"ring_weak={run_cascade(make_ring(8), {0}, False)[:2]}")
    print(f"labeled_trees_checked_n=3..6: {tree_count}")
    print(f"spider_2_3_4_weak_hub={run_cascade(sp, {0}, False)[:2]} "
          f"leg={run_cascade(sp, {1}, False)[:2]} "
          f"strict_hub={run_cascade(sp, {0}, True)[:2]}")
    print(f"regular_d>=3_cases_checked: {len(reg_cases)}")
    # 6. Small trees (n=1,2), triangular prism, Q3, Q4, and K_{1,3} two-leaf pincer
    for n in (1, 2):
        for tree in all_labeled_trees(n):
            for s in range(n):
                sz_s, st_s, fin_s = run_cascade(tree, {s}, True)
                if fin_s != tree_reachable_strict(tree, s) or st_s > 1:
                    raise ValueError(f"small tree strict failed n={n} s={s}")
                sz_w, st_w, fin_w = run_cascade(tree, {s}, False)
                if fin_w != tree_reachable_weak(tree, s):
                    raise ValueError(f"small tree weak failed n={n} s={s}")

    def make_prism():
        adj = [set() for _ in range(6)]
        for a, b in [(0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(0,3),(1,4),(2,5)]:
            adj[a].add(b); adj[b].add(a)
        return adj

    def make_hypercube(d):
        n = 1 << d
        return [{u ^ (1 << i) for i in range(d)} for u in range(n)]

    prism = make_prism()
    prism_p2 = sum(1 for S in combinations(range(6), 2) if run_cascade(prism, S, False)[0] == 6)
    if prism_p2 != 6 or run_cascade(prism, {0, 4}, False)[:2] != (6, 2):
        raise ValueError(f"prism 2-seed check failed: {prism_p2}")

    q3 = make_hypercube(3)
    q3_p2 = sum(1 for S in combinations(range(8), 2) if run_cascade(q3, S, False)[0] == 8)
    q3_p3 = sum(1 for S in combinations(range(8), 3) if run_cascade(q3, S, False)[0] == 8)
    if q3_p2 != 0 or q3_p3 != 32 or run_cascade(q3, {0, 1, 6}, False)[:2] != (8, 3):
        raise ValueError(f"Q3 check failed: p2={q3_p2} p3={q3_p3}")

    q4 = make_hypercube(4)
    q4_p2 = sum(1 for S in combinations(range(16), 2) if run_cascade(q4, S, False)[0] == 16)
    q4_p3 = sum(1 for S in combinations(range(16), 3) if run_cascade(q4, S, False)[0] == 16)
    if q4_p2 != 0 or q4_p3 != 144 or run_cascade(q4, {0, 3, 12}, False)[:2] != (16, 4):
        raise ValueError(f"Q4 check failed: p2={q4_p2} p3={q4_p3}")

    k13 = make_star(4)
    if run_cascade(k13, {1, 2}, False)[:2] != (4, 2):
        raise ValueError("K_{1,3} two-leaf weak pincer check failed")

    print("pgg_window_N=3,4,5,8,10,20,50: exact N-2 integer multipliers")
    print(f"prism_2seed={prism_p2}/15 Q3_2seed={q3_p2}/28 Q3_3seed={q3_p3}/56 "
          f"Q4_2seed={q4_p2}/120 Q4_3seed={q4_p3}/560 K13_two_leaf_weak={run_cascade(k13, {1, 2}, False)[:2]}")


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--negative-check"]):
        print("usage: verify_majority_cascades.py [--negative-check]", file=sys.stderr)
        sys.exit(2)
    verify(negative_check=("--negative-check" in sys.argv))
