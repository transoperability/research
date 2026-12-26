"""Check the matrix and helper-count data for the XOR lower-bound note.

Python 3.9 or later, standard library only. The circuit reduction is proved in
the paper. With --small, check only the 16-by-16 panel.
"""
from itertools import combinations
import sys
import time


def fail(msg):
    raise RuntimeError("LB55_VERIFY_FAIL: " + msg)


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


def mat_rank_gf2(rows):
    basis = []
    for r in rows:
        x = r
        for b in basis:
            if (x ^ b) < x:
                x ^= b
        if x:
            basis.append(x)
            basis.sort(reverse=True)
    return len(basis)


def check_block_mds(matrix, width):
    count = 0
    block_mask = (1 << width) - 1
    for size in range(1, 5):
        for row_blocks in combinations(range(4), size):
            for column_blocks in combinations(range(4), size):
                mask = sum(block_mask << (column * width) for column in column_blocks)
                panel = [
                    matrix[row * width + bit] & mask
                    for row in row_blocks for bit in range(width)
                ]
                if mat_rank_gf2(panel) != size * width:
                    fail(f"Singular block submatrix: {width=}, {row_blocks=}, {column_blocks=}")
                count += 1
    if count != 69:
        fail(f"Block-submatrix count: {count}")
    return count


def compute_min1_6(M):
    n = len(M)
    mn = [n + 1] * 7
    for a in range(n):
        ra = M[a]
        w = bin(ra).count("1")
        if w < mn[1]: mn[1] = w
        for b in range(a + 1, n):
            rb = ra ^ M[b]
            w = bin(rb).count("1")
            if w < mn[2]: mn[2] = w
            for c in range(b + 1, n):
                rc = rb ^ M[c]
                w = bin(rc).count("1")
                if w < mn[3]: mn[3] = w
                for d in range(c + 1, n):
                    rd = rc ^ M[d]
                    w = bin(rd).count("1")
                    if w < mn[4]: mn[4] = w
                    for e in range(d + 1, n):
                        re = rd ^ M[e]
                        w = bin(re).count("1")
                        if w < mn[5]: mn[5] = w
                        for f in range(e + 1, n):
                            w = bin(re ^ M[f]).count("1")
                            if w < mn[6]: mn[6] = w
    return mn[1:]


def compute_dp(limit_s):
    max_out = [0] * (limit_s + 1)
    for c in range(1, limit_s + 1):
        best = c
        for t1 in range(c + 1):
            if t1 <= 1 or 2 * t1 + 1 <= c:
                best = max(best, (c - 1) + t1)
        for t1 in range(1, c + 1):
            if 2 * t1 + 3 <= c:
                best = max(best, (c - 1) + t1 + 1)
        max_out[c] = best
    dp = [0] * (limit_s + 1)
    for s in range(1, limit_s + 1):
        dp[s] = max(dp[s - c] + max_out[c] for c in range(1, s + 1))
    return dp


def main():
    t0 = time.time()
    small_only = ("--small" in sys.argv[1:])

    dp = compute_dp(32)

    # 16x16 small-scale AES over GF(2^4) = GF(2)[x]/(x^4 + x + 1) (poly 0x03)
    M16 = build_mixcolumns_circ2311(4, 0x03)
    rk16 = mat_rank_gf2(M16)
    mn16 = compute_min1_6(M16)
    if rk16 != 16 or mn16 != [5, 4, 3, 4, 3, 2]:
        fail(f"16x16 invariants failed: rk={rk16}, min1..6={mn16}")
    mds16 = check_block_mds(M16, 4)
    s_min16 = next(s for s in range(1, 17) if dp[s] >= 16)
    if s_min16 != 12 or dp[11] != 15 or dp[12] != 16:
        fail(f"16x16 DP unexpected: s_min16={s_min16}, dp[11]={dp[11]}, dp[12]={dp[12]}")

    if small_only:
        print(
            f"AES_MIXCOL_SMALL16_LB28_PASS rank={rk16} min1..6={mn16} "
            f"dp[11]={dp[11]} dp[12]={dp[12]} s_min={s_min16} L_ge={16 + s_min16} "
            f"block_mds={mds16} time={time.time()-t0:.2f}s"
        )
        return

    # 32x32 AES MixColumns over GF(2^8) = GF(2)[x]/(x^8 + x^4 + x^3 + x + 1) (poly 0x1B)
    M = build_mixcolumns_circ2311(8, 0x1B)
    rk = mat_rank_gf2(M)
    mn = compute_min1_6(M)
    if rk != 32 or mn != [5, 4, 3, 4, 3, 2]:
        fail(f"Invariants failed: rk={rk}, min1..6={mn}")
    mds32 = check_block_mds(M, 8)

    s_min = next(s for s in range(1, 33) if dp[s] >= 32)
    if s_min != 23 or dp[22] != 31 or dp[23] != 33:
        fail(f"Unexpected DP: s_min={s_min}, dp[22]={dp[22]}, dp[23]={dp[23]}")

    # 3 Negative controls
    I32 = [1 << i for i in range(32)]
    if compute_min1_6(I32)[0] >= 3:
        fail("NEGCTRL 1 failed")

    M_dup = list(M)
    M_dup[1] = M_dup[0]
    if mat_rank_gf2(M_dup) == 32:
        fail("NEGCTRL 2 failed")

    M_d2 = list(M)
    M_d2[1] = M_d2[0] ^ 0b11
    if compute_min1_6(M_d2)[1] >= 3:
        fail("NEGCTRL 3 failed")

    print(
        f"AES_MIXCOL_GLOBAL_LB55_PASS min1..6={mn} "
        f"dp[22]={dp[22]} dp[23]={dp[23]} s_min={s_min} L_ge={32 + s_min} "
        f"negctrl=3 small16_L_ge={16 + s_min16} block_mds={mds32}+{mds16} "
        f"time={time.time()-t0:.2f}s"
    )


if __name__ == "__main__":
    main()
