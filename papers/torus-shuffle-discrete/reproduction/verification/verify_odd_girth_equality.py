#!/usr/bin/env python3
"""Independent verification of the shortest odd return equality classification
for odd n >= 3 (n = 3 exhaustive, n = 5 meet-in-the-middle over all 20^5 sequences).
"""

from itertools import product


def signed_rotations(n: int) -> list[tuple[str, tuple[int, ...]]]:
    moves: list[tuple[str, tuple[int, ...]]] = []
    for r in range(n):
        for s in (1, -1):
            p = list(range(n * n))
            for c in range(n):
                p[r * n + c] = r * n + ((c + s) % n)
            moves.append((f"R{r}{'+' if s == 1 else '-'}", tuple(p)))
    for c in range(n):
        for s in (1, -1):
            p = list(range(n * n))
            for r in range(n):
                p[r * n + c] = ((r + s) % n) * n + c
            moves.append((f"C{c}{'+' if s == 1 else '-'}", tuple(p)))
    return moves


def compose(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
    """Left multiplication p o q."""
    return tuple(p[x] for x in q)


def inv(p: tuple[int, ...]) -> tuple[int, ...]:
    res = [0] * len(p)
    for i, v in enumerate(p):
        res[v] = i
    return tuple(res)


def verify_n3() -> None:
    n = 3
    moves = signed_rotations(n)
    assert len(moves) == 4 * n
    assert len({p for _, p in moves}) == 4 * n

    identity = tuple(range(n * n))
    hits: list[tuple[str, ...]] = []
    for seq in product(moves, repeat=n):
        cur = identity
        for _, m in seq:
            cur = compose(m, cur)
        if cur == identity:
            hits.append(tuple(name for name, _ in seq))

    assert len(hits) == 4 * n, f"Expected {4 * n}, got {len(hits)}"
    assert all(len(set(seq)) == 1 for seq in hits)
    undirected = {frozenset((seq[0][:-1],)) for seq in hits}
    assert len(undirected) == 2 * n


def verify_n5() -> None:
    n = 5
    moves = signed_rotations(n)
    assert len(moves) == 4 * n
    assert len({p for _, p in moves}) == 4 * n

    # Split length-5 sequence (m1, m2, m3, m4, m5) as:
    # A = m3 o m2 o m1, B = m5 o m4, so B o A = id iff A = B^{-1}.
    inv_suffixes: dict[tuple[int, ...], list[tuple[str, str]]] = {}
    for (n4, m4), (n5, m5) in product(moves, repeat=2):
        b = compose(m5, m4)
        inv_suffixes.setdefault(inv(b), []).append((n4, n5))

    hits: list[tuple[str, ...]] = []
    for (n1, m1), (n2, m2), (n3, m3) in product(moves, repeat=3):
        a = compose(m3, compose(m2, m1))
        if a in inv_suffixes:
            for n4, n5 in inv_suffixes[a]:
                hits.append((n1, n2, n3, n4, n5))

    assert len(hits) == 4 * n, f"Expected {4 * n}, got {len(hits)}"
    assert all(len(set(seq)) == 1 for seq in hits)
    undirected = {frozenset((seq[0][:-1],)) for seq in hits}
    assert len(undirected) == 2 * n


def main() -> None:
    verify_n3()
    verify_n5()
    print("ODD_GIRTH_EQUALITY_PASS n3_seqs=12 n3_undir=6 n5_seqs=20 n5_undir=10")


if __name__ == "__main__":
    main()
