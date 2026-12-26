#!/usr/bin/env python3
"""Pure-Python verifier for empty strict cores at all orders n >= n_min
via isolated-vertex extension of P_3 (min-EQ, n >= 3) and the butterfly (min-AL, n >= 5)."""
import itertools
from fractions import Fraction


def partitions(items):
    if not items:
        yield ()
        return
    first, rest = items[0], items[1:]
    for p in partitions(rest):
        yield ((first,),) + p
        for i in range(len(p)):
            yield p[:i] + (p[i] + (first,),) + p[i + 1:]


def min_eq_util(n, adj, block, i):
    s = len(block)
    fplus = (adj[i] & block) | {i}
    vals = [(n + 1) * len(adj[j] & block) - (s - 1) for j in fplus]
    return Fraction(min(vals))


def min_al_util(n, adj, block, i):
    s = len(block)
    w = n ** 4 + 1
    vi = (n + 1) * len(adj[i] & block) - (s - 1)
    fi = adj[i] & block
    if not fi:
        mf = 0
    else:
        mf = min((n + 1) * len(adj[j] & block) - (s - 1) for j in fi)
    return Fraction(vi + w * mf)


def verify_p3_min_eq(n_max):
    adj = {
        0: frozenset({1}),
        1: frozenset({0, 2}),
        2: frozenset({1}),
    }
    pairs = (frozenset({0, 1}), frozenset({1, 2}))
    p3_parts = list(partitions([0, 1, 2]))
    if len(p3_parts) != 5:
        raise SystemExit(f"Expected 5 partitions of P3, got {len(p3_parts)}")

    checked = 0
    for n in range(3, n_max + 1):
        # Isolated vertex escape check: any block of size >= 2 containing an isolated vertex
        # gives that vertex utility -(s - 1) <= -1 < 0 = singleton utility.
        for s in range(2, n + 1):
            if -(s - 1) >= 0:
                raise SystemExit(f"Isolated escape failed at n={n}, s={s}")
        for part in p3_parts:
            pu = {}
            for blk in part:
                bset = frozenset(blk)
                for x in blk:
                    pu[x] = min_eq_util(n, adj, bset, x)
            blocked = False
            for pair in pairs:
                u_pair = {x: min_eq_util(n, adj, pair, x) for x in pair}
                if all(u_pair[x] >= pu[x] for x in pair) and any(u_pair[x] > pu[x] for x in pair):
                    blocked = True
                    break
            if not blocked:
                raise SystemExit(f"Unblocked P3 partition {part} at n={n}")
            checked += 1
    return checked


def verify_butterfly_min_al(n_max):
    adj = {
        0: frozenset({1, 4}),
        1: frozenset({0, 4}),
        2: frozenset({3, 4}),
        3: frozenset({2, 4}),
        4: frozenset({0, 1, 2, 3}),
    }
    tris = (frozenset({0, 1, 4}), frozenset({2, 3, 4}))
    fly_parts = list(partitions([0, 1, 2, 3, 4]))
    if len(fly_parts) != 52:
        raise SystemExit(f"Expected 52 partitions of butterfly, got {len(fly_parts)}")

    checked = 0
    for n in range(5, n_max + 1):
        w = n ** 4 + 1
        # Check symbolic boundary inequalities for |T|=3 and |T|=4
        if 2 * n * (w + 1) <= 3 * n + w * (n - 2):
            raise SystemExit(f"|T|=3 inequality failed at n={n}")
        if 2 * n * (w + 1) <= 4 * n + w * (2 * n - 2):
            raise SystemExit(f"|T|=4 inequality failed at n={n}")
        for part in fly_parts:
            pu = {}
            for blk in part:
                bset = frozenset(blk)
                for x in blk:
                    pu[x] = min_al_util(n, adj, bset, x)
            blocked = False
            for tri in tris:
                u_tri = {x: min_al_util(n, adj, tri, x) for x in tri}
                if all(u_tri[x] >= pu[x] for x in tri) and any(u_tri[x] > pu[x] for x in tri):
                    blocked = True
                    break
            if not blocked:
                raise SystemExit(f"Unblocked butterfly partition {part} at n={n}")
            checked += 1
    return checked


def main():
    n_max = 101
    p3_checked = verify_p3_min_eq(n_max)
    fly_checked = verify_butterfly_min_al(n_max)
    print(
        f"ALL_VERIFIED n_max={n_max} "
        f"p3_orders={n_max - 3 + 1} p3_checks={p3_checked} "
        f"fly_orders={n_max - 5 + 1} fly_checks={fly_checked}"
    )


if __name__ == "__main__":
    main()
