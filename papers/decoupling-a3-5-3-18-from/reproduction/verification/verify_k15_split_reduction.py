#!/usr/bin/env python3
"""Pure-integer, division-free verifier for K(1,5) split reduction (1.0.0-rc2).

Verifies the certificate-reuse reduction from the (20,25) split in K(1,5)
to A_3(5,3) <= 18:
  - Exact ball sizes (11) and pairwise intersections (3, 2, 0) in Z_3^5
  - Exhaustive check of all C(11,3) = 165 triples in B_1(0^5): mu(z)>=3 => Delta >= 3
  - Sphere-covering exclusion for m0 <= 19 and boundary excess Delta <= 2 at (20,25)
  - Explicit (5,18,3)_3 witness code of size 18 and minimum distance 3
"""

import json
from itertools import combinations, product
from pathlib import Path


def dist5(a: tuple[int, ...], b: tuple[int, ...]) -> int:
    d = 0
    for i in range(5):
        if a[i] != b[i]:
            d += 1
    return d


def main() -> None:
    words = list(product(range(3), repeat=5))
    assert len(words) == 243

    balls = {}
    for w in words:
        balls[w] = {u for u in words if dist5(w, u) <= 1}
        assert len(balls[w]) == 11

    origin = (0, 0, 0, 0, 0)
    d1_cnt = 0
    d2_cnt = 0
    for u in words:
        d = dist5(origin, u)
        inter = len(balls[origin] & balls[u])
        if d == 0:
            assert inter == 11
        elif d == 1:
            assert inter == 3
            d1_cnt += 1
        elif d == 2:
            assert inter == 2
            d2_cnt += 1
        else:
            assert inter == 0
    assert d1_cnt == 10 and d2_cnt == 40

    # Exhaustive check of all C(11, 3) = 165 triples in B_1(origin)
    b0 = sorted(balls[origin])
    triple_count = 0
    min_triple_excess = 999
    for x, y, w in combinations(b0, 3):
        triple_count += 1
        union_size = len(balls[x] | balls[y] | balls[w])
        excess = 33 - union_size
        assert excess >= 3
        if excess < min_triple_excess:
            min_triple_excess = excess
    assert triple_count == 165
    assert min_triple_excess == 5  # Actually >= 5 for every triple in B_1(origin)!

    # Sphere-covering split bounds for total size 45: (m0, 45 - m0)
    # 11 * m0 + (45 - m0) < 243 for m0 <= 19
    for m0 in range(20):
        m1 = 45 - m0
        assert 11 * m0 + m1 < 243

    # Boundary split (20, 25): 11 * 20 + 25 = 245 => Delta <= 2
    assert 11 * 20 + 25 - 243 == 2

    # Explicit (5, 18, 3)_3 code (6 Z_3-shift orbits of (1,1,1,1,1))
    base6 = [
        (0, 0, 0, 0, 0),
        (0, 0, 1, 1, 2),
        (0, 1, 0, 2, 1),
        (0, 1, 2, 0, 2),
        (0, 2, 1, 2, 0),
        (0, 2, 2, 1, 1),
    ]
    c18 = []
    for b in base6:
        for k in range(3):
            c18.append(tuple((b[i] + k) % 3 for i in range(5)))
    assert len(c18) == 18
    min_d = 5
    for i in range(18):
        for j in range(i + 1, 18):
            d = dist5(c18[i], c18[j])
            if d < min_d:
                min_d = d
    assert min_d == 3

    summary = {
        "z3_5_size": 243,
        "ball_radius1_size": 11,
        "overlap_d1": 3,
        "overlap_d2": 2,
        "triples_in_ball_checked": triple_count,
        "min_triple_excess": min_triple_excess,
        "boundary_split": [20, 25],
        "boundary_excess_max": 2,
        "explicit_c18_size": len(c18),
        "explicit_c18_min_dist": min_d,
        "explicit_c18_base6": [list(x) for x in base6],
    }

    out_path = Path(__file__).resolve().parent.parent / "witnesses" / "k15_split_reduction.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("VERIFICATION_OK: Z_3^5 overlaps, 165 triples (min excess 5), (20,25) reduction, and (5,18,3)_3 code verified.")


if __name__ == "__main__":
    main()
