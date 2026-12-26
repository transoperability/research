"""Independent pure Python 3.9 (-I -B -O, zero float, zero assert) verification of:
  1. Bit-branch number D(M) == 6 and D(M^T) == 6 for 32x32 AES MixColumns
     (exhaustive over all nonzero x with wt(x) <= 5; for wt(x) >= 6, wt(x)+wt(Mx) >= 7 > 6!).
  2. Exact D(M16) == D(M16^T) == 6 for 16x16 small-scale AES (exhaustive over all 2^16-1 nonzero x).
  3. Theorem 1' bound: ceil((2D-1)*n / D) => 59 (n=32), 30 (n=16), 22 (n=12).
"""
from itertools import combinations
import time


def fail(msg):
    raise RuntimeError("BITBRANCH_FAIL: " + msg)


def gf_mul(a, b, m, poly):
    res = 0
    hi_mask = 1 << (m - 1)
    mod_mask = (1 << m) - 1
    for _ in range(m):
        if b & 1:
            res ^= a
        hi = a & hi_mask
        a = (a << 1) & mod_mask
        if hi:
            a ^= poly
        b >>= 1
    return res


def build_mixcolumns_circ2311(m, poly):
    mc = [[2, 3, 1, 1], [1, 2, 3, 1], [1, 1, 2, 3], [3, 1, 1, 2]]
    n = 4 * m
    rows = [0] * n
    for ob in range(4):
        for ib in range(4):
            coeff = mc[ob][ib]
            for ibit in range(m):
                val = gf_mul(coeff, 1 << ibit, m, poly)
                col = ib * m + ibit
                for obit in range(m):
                    if (val >> obit) & 1:
                        rows[ob * m + obit] |= 1 << col
    return rows


def transpose_n(M):
    n = len(M)
    T = [0] * n
    for r in range(n):
        for c in range(n):
            if (M[r] >> c) & 1:
                T[c] |= 1 << r
    return T


def cols_of_rows(M):
    return transpose_n(M)


def min_bitbranch(M, max_w=5):
    """Compute min_{1 <= wt(x) <= max_w} (wt(x) + wt(M x)) using column XORs."""
    n = len(M)
    cols = cols_of_rows(M)
    best = 2 * n
    best_x = 0
    for w in range(1, max_w + 1):
        if w >= best:
            break
        for comb in combinations(range(n), w):
            y = 0
            for c in comb:
                y ^= cols[c]
            tot = w + bin(y).count("1")
            if tot < best:
                best = tot
                x = 0
                for c in comb:
                    x |= (1 << c)
                best_x = x
    return best, best_x


def main():
    t0 = time.time()
    M16 = build_mixcolumns_circ2311(4, 0x03)
    d16, x16 = min_bitbranch(M16, max_w=16)
    d16t, _ = min_bitbranch(transpose_n(M16), max_w=16)
    if d16 != 6 or d16t != 6:
        fail(f"16x16 D mismatch: {d16}, {d16t}")

    M32 = build_mixcolumns_circ2311(8, 0x1B)
    d32, x32 = min_bitbranch(M32, max_w=5)
    d32t, _ = min_bitbranch(transpose_n(M32), max_w=5)
    if d32 != 6 or d32t != 6:
        fail(f"32x32 D mismatch: {d32}, {d32t}")

    lb16 = ((2 * d16 - 1) * 16 + d16 - 1) // d16
    lb32 = ((2 * d32 - 1) * 32 + d32 - 1) // d32
    print(f"BITBRANCH_D6_PASS m16: D={d16},Dt={d16t},thm1'={lb16} | m32: D={d32},Dt={d32t},thm1'={lb32} ({time.time()-t0:.2f}s)")


if __name__ == "__main__":
    main()
