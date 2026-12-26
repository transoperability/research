"""Exact stdlib-only isospectrality check across all 316 nine-vertex groups."""
from fractions import Fraction
import pathlib


def charpoly_norm_adj(bm):
    degs = [0] * 9
    edges = []
    bit = 0
    for i in range(9):
        for j in range(i + 1, 9):
            if (bm >> bit) & 1:
                degs[i] += 1
                degs[j] += 1
                edges.append((i, j))
            bit += 1
    m = len(edges)
    # Build M = T^{-1} A over Fraction
    M = [[Fraction(0)] * 9 for _ in range(9)]
    for u, v in edges:
        M[u][v] = Fraction(1, degs[u])
        M[v][u] = Fraction(1, degs[v])
    # Exact Faddeev-LeVerrier for charpoly of 9x9 matrix M
    B = [[Fraction(1 if i == j else 0) for j in range(9)] for i in range(9)]
    coeffs = [Fraction(1)]
    for k in range(1, 10):
        # MB = M @ B
        MB = [
            [sum(M[i][t] * B[t][j] for t in range(9)) for j in range(9)]
            for i in range(9)
        ]
        tr = sum(MB[i][i] for i in range(9))
        c = -tr / k
        coeffs.append(c)
        B = [
            [MB[i][j] + (c if i == j else Fraction(0)) for j in range(9)]
            for i in range(9)
        ]
    return (m, tuple(coeffs))


def main():
    d = pathlib.Path(__file__).resolve().parent.parent
    lines = (d / "raw/n9_groups.txt").read_text().splitlines()
    sizes = {}
    bad = 0
    for line in lines:
        bms = [int(x) for x in line.split()]
        sizes[len(bms)] = sizes.get(len(bms), 0) + 1
        specs = [charpoly_norm_adj(bm) for bm in bms]
        if len(set(specs)) != 1:
            bad += 1
    if bad != 0:
        raise ValueError(f"Spectrum mismatch in {bad} groups")
    print(f"PHYSICA_CHECK_OK groups={len(lines)} pairs={sizes.get(2,0)} triplets={sizes.get(3,0)} quads={sizes.get(4,0)} mismatch={bad}")


if __name__ == "__main__":
    main()
