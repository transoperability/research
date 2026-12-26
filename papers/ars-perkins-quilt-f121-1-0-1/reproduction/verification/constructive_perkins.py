#!/usr/bin/env python3
"""Corner-gluing and constructive witnesses for Mrs Perkins's Quilt."""
import math
from typing import List, Tuple

Tile = Tuple[int, int, int]  # (x, y, s)

T41 = [
    (0,0,23), (23,0,18), (0,23,18), (29,29,12), (18,30,11), (30,18,11),
    (23,18,7), (18,23,3), (21,23,2), (21,25,1), (22,25,5),
    (27,25,3), (18,26,4), (27,28,2), (29,28,1)
]

T53 = [
    (0,0,29), (29,0,24), (0,29,24), (37,37,16), (24,40,13), (40,24,13),
    (29,24,6), (35,24,5), (24,29,4), (28,29,1), (35,29,5),
    (28,30,3), (31,30,4), (24,33,7), (31,34,6), (37,34,3)
]

T70 = [
    (0,0,39), (39,0,31), (0,39,31), (50,50,20), (31,51,19), (51,31,19),
    (39,31,12), (31,39,5), (36,39,3), (36,42,2), (38,42,1),
    (38,43,8), (46,43,5), (31,44,7), (46,48,3), (49,48,2), (49,50,1)
]

def verify(n: int, tiles: List[Tile]) -> bool:
    g = 0
    area = 0
    for x, y, s in tiles:
        if s <= 0 or x < 0 or y < 0 or x + s > n or y + s > n:
            return False
        g = math.gcd(g, s)
        area += s * s
    if g != 1 or area != n * n:
        return False
    for i in range(len(tiles)):
        x1, y1, s1 = tiles[i]
        for j in range(i + 1, len(tiles)):
            x2, y2, s2 = tiles[j]
            if x1 < x2 + s2 and x2 < x1 + s1 and y1 < y2 + s2 and y2 < y1 + s1:
                return False
    return True

def transform(tiles: List[Tile], n: int, corner: str) -> List[Tile]:
    # Move specified corner ('TL','TR','BL','BR') to TL (0,0) via symmetry
    out = []
    for x, y, s in tiles:
        if corner == 'TL':
            out.append((x, y, s))
        elif corner == 'TR':
            out.append((n - x - s, y, s))
        elif corner == 'BL':
            out.append((x, n - y - s, s))
        elif corner == 'BR':
            out.append((n - x - s, n - y - s, s))
    return out

def glue_step(tiles: List[Tile], a: int) -> List[Tuple[int, List[Tile]]]:
    res = []
    for c_name in ('TL', 'TR', 'BL', 'BR'):
        rot = transform(tiles, a, c_name)
        tl = [t for t in rot if t[0] == 0 and t[1] == 0]
        if not tl:
            continue
        u = tl[0][2]
        b = a - u
        if b <= 0:
            continue
        n = a + b
        rest = [(x + b, y + b, s) for (x, y, s) in rot if not (x == 0 and y == 0)]
        new_tiles = [(0, 0, a), (a, 0, b), (0, a, b)] + rest
        assert verify(n, new_tiles), f"Failed glue {n}"
        res.append((n, new_tiles))
    return res

if __name__ == "__main__":
    for name, base, a in [("T41", T41, 41), ("T53", T53, 53), ("T70", T70, 70)]:
        assert verify(a, base)
        print(f"=== {name} ({a}, K={len(base)}) verified ===")
        for n1, t1 in glue_step(base, a):
            print(f"  +2 -> n={n1}, N={len(t1)}")
            for n2, t2 in glue_step(t1, n1):
                if n2 in (91, 109, 120, 121, 122, 126) or n2 >= 110:
                    print(f"    +4 -> n={n2}, N={len(t2)}")
