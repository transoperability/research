#!/usr/bin/env python3
"""Exact checks for teaching-set exchanges in VC dimension two.

Verifies:
1. Exact Q_3 / Q_4 census of B-blocks (0 in B, VC <= 2, forall x != 0 TD(B, x) >= 3):
   0 in Q_3, 6 in Q_4 with minimum B4_min = [0, 5, 6, 7, 9, 10, 11, 13, 14] (|B|=9, E=6).
2. Exact Q_5 (t=3, a=3) 27/27 exhaustive check: only 1 VC <= 2 class, and TD_min = 2 < 3.
3. Full non-vacuous Q_28 (n=28, |C|=49) witness:
   - Exact VC <= 2 across all 3,276 triples
   - Exact TD_min(C) = 3 across all 49 rows x 378 pairs
   - Exact A_3 = {0, 1, 2} (|A_z| = 3) on globally minimum teaching key S = {0, 1, 2}
   - All (a+1 choose 2) = 6 fibers (F_0, F_1, F_2, H_01, H_02, H_12) satisfy
     z-parity law, |fiber| >= 2^(a-2), and mutually disjoint shattered pair sets (24 pairs).
4. Negative controls & boundary checks (e(1)=0 on {0,1}, Warmuth C_W max|A_z|=1, z=1 corruption breaks VC<=2).
"""
from __future__ import annotations

from itertools import combinations, product


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise SystemExit(f"RTD_EXCHANGE_FAIL: {msg}")


def is_vc_le2(rows: list[int], n: int) -> bool:
    for a, b, c in combinations(range(n), 3):
        m = 0
        for r in rows:
            m |= 1 << (((r >> a) & 1) | (((r >> b) & 1) << 1) | (((r >> c) & 1) << 2))
            if m == 0xFF:
                return False
    return True


def shattered_pairs(rows: list[int], coords: list[int]) -> set[tuple[int, int]]:
    out: set[tuple[int, int]] = set()
    for a, b in combinations(coords, 2):
        m = 0
        for r in rows:
            m |= 1 << (((r >> a) & 1) | (((r >> b) & 1) << 1))
            if m == 0xF:
                out.add((a, b))
                break
    return out


def min_td_row(rows: list[int], r: int, n: int) -> int:
    for k in range(1, n + 1):
        for comb in combinations(range(n), k):
            m = 0
            for b in comb:
                m |= 1 << b
            if all(((x ^ r) & m) != 0 for x in rows if x != r):
                return k
    return n


def all_min_keys(rows: list[int], c: int, n: int) -> tuple[int, list[tuple[int, ...]]]:
    for k in range(1, n + 1):
        keys: list[tuple[int, ...]] = []
        for comb in combinations(range(n), k):
            m = 0
            for b in comb:
                m |= 1 << b
            if all(((x ^ c) & m) != 0 for x in rows if x != c):
                keys.append(comb)
        if keys:
            return k, keys
    return n, []


def exchange_set(rows: list[int], c: int, S: tuple[int, ...], z: int) -> list[int]:
    Smask = 0
    for s in S:
        Smask |= 1 << s
    Az: list[int] = []
    for i in S:
        bit_i = 1 << i
        fi = [r ^ c for r in rows if ((r ^ c) & Smask) == bit_i]
        if fi and all(((x >> z) & 1) == 1 for x in fi):
            Az.append(i)
    return Az


def rotations(s: str) -> list[str]:
    return sorted({s[i:] + s[:i] for i in range(len(s))})


def main() -> None:
    # 1. Q_3 exhaustive B-block check: 0 solutions
    q3_cnt = 0
    for mask in range(1, 1 << 7):
        B = [0] + [1 + i for i in range(7) if (mask >> i) & 1]
        if len(B) < 3 or not is_vc_le2(B, 3):
            continue
        if all(min_td_row(B, x, 3) >= 3 for x in B[1:]):
            q3_cnt += 1
    require(q3_cnt == 0, f"Q3 B-block expected 0, got {q3_cnt}")

    # 2. Q_4 exhaustive B-block check: 6 solutions, min is B4_min
    q4_sols: list[tuple[int, int, list[int]]] = []
    for mask in range(1, 1 << 15):
        if bin(mask).count("1") < 4:
            continue
        B = [0] + [1 + i for i in range(15) if (mask >> i) & 1]
        if not is_vc_le2(B, 4):
            continue
        if all(min_td_row(B, x, 4) >= 3 for x in B[1:]):
            ep = len(shattered_pairs(B, [0, 1, 2, 3]))
            q4_sols.append((len(B), ep, B))
    require(len(q4_sols) == 6, f"Q4 B-block expected 6, got {len(q4_sols)}")
    q4_sols.sort()
    b4_min = [0, 5, 6, 7, 9, 10, 11, 13, 14]
    require(b4_min in [s[2] for s in q4_sols], "b4_min missing from Q4 sols")
    require(q4_sols[0][0] == 9 and q4_sols[0][1] == 6, "b4_min size/edges mismatch")

    # 3. Q_5 (t=3, a=3) 27/27 exhaustive check
    base_q5 = [0, 0b00011, 0b10011, 0b00101, 0b10101, 0b00110, 0b10110]
    opts = lambda s: [[s | 0b01000], [s | 0b11000], [s | 0b01000, s | 0b11000]]
    q5_vc2 = 0
    q5_td3 = 0
    for f0, f1, f2 in product(opts(0b00001), opts(0b00010), opts(0b00100)):
        C5 = base_q5 + f0 + f1 + f2
        if is_vc_le2(C5, 5):
            q5_vc2 += 1
            mtd = min(min_td_row(C5, r, 5) for r in C5)
            require(mtd == 2, f"Q5 candidate unexpected min_td {mtd}")
            if mtd >= 3:
                q5_td3 += 1
    require(q5_vc2 == 1 and q5_td3 == 0, f"Q5 expected (1, 0), got ({q5_vc2}, {q5_td3})")

    # 4. Non-vacuous Q_28 witness (n=28, |C|=49, VC=2, TD_min=3, |A_3|=3)
    b_nz = b4_min[1:]
    bases = [0b1001, 0b1010, 0b1100, 0b0011, 0b0101, 0b0110]
    C28 = [0]
    for bi, base in enumerate(bases):
        sh = 4 + 4 * bi
        for x in b_nz:
            C28.append(base | (x << sh))
    require(len(C28) == 49, f"Q28 size {len(C28)} != 49")
    require(is_vc_le2(C28, 28), "Q28 failed VC <= 2")
    require(len(shattered_pairs(C28, list(range(28)))) > 0, "Q28 has no shattered pairs")
    for r in C28:
        has_pair = False
        for a, b in combinations(range(28), 2):
            m = (1 << a) | (1 << b)
            if all(((x ^ r) & m) != 0 for x in C28 if x != r):
                has_pair = True
                break
        require(has_pair is False, f"Q28 row {r} had TD <= 2")
    # Confirm S={0,1,2} teaches 0 in size 3 and A_3 = {0,1,2}
    require(all(((x) & 0b111) != 0 for x in C28 if x != 0), "S={0,1,2} does not teach 0")
    Az = exchange_set(C28, 0, (0, 1, 2), 3)
    require(Az == [0, 1, 2], f"Q28 A_3 expected [0,1,2], got {Az}")

    # Verify all (3+1 choose 2) = 6 fibers (3 singleton + 3 pair) and mutually disjoint shattered pairs
    ext = list(range(4, 28))
    fibers = []
    for i in (0, 1, 2):
        fib = [r for r in C28 if (r & 0b111) == (1 << i)]
        require(len(fib) == 8 and all(((r >> 3) & 1) == 1 for r in fib), f"F_{i} parity/size fail")
        fibers.append(fib)
    for i, j in ((0, 1), (0, 2), (1, 2)):
        fib = [r for r in C28 if (r & 0b111) == ((1 << i) | (1 << j))]
        require(len(fib) == 8 and all(((r >> 3) & 1) == 0 for r in fib), f"H_{i}{j} z=0/size fail")
        fibers.append(fib)
    all_pair_sets = [shattered_pairs(fib, ext) for fib in fibers]
    for s in all_pair_sets:
        require(len(s) == 4, f"expected 4 shattered pairs in fiber, got {len(s)}")
    union_pairs = set().union(*all_pair_sets)
    require(len(union_pairs) == 24, f"shattered pair sets overlapped: union={len(union_pairs)} != 24")

    # 5. Negative controls & Warmuth C_W control
    # (a) e(1) = 0 witness: {0, 1} in Q_1 has TD_min = 1 and 0 shattered pairs
    c_e1 = [0, 1]
    require(min_td_row(c_e1, 0, 1) == 1 and min_td_row(c_e1, 1, 1) == 1, "e(1) TD fail")
    require(len(shattered_pairs(c_e1, [0])) == 0, "negctrl e(1) nonzero pairs")
    # (b) Warmuth C_W (n=5, |C|=10, VC=2, TD_min=3) has max |A_z| = 1
    cw_str = sorted(set(rotations("00011") + rotations("01011")))
    CW = [int(s[::-1], 2) for s in cw_str]
    require(is_vc_le2(CW, 5), "Warmuth C_W VC failed")
    max_cw_az = 0
    for c in CW:
        td_c, keys = all_min_keys(CW, c, 5)
        require(td_c == 3, f"Warmuth TD expected 3, got {td_c}")
        for S in keys:
            for z in range(5):
                if z not in S:
                    max_cw_az = max(max_cw_az, len(exchange_set(CW, c, S, z)))
    require(max_cw_az == 1, f"Warmuth max|A_z| expected 1, got {max_cw_az}")
    # (c) Corrupting H_01 in Q_28 with bit z=1 breaks VC <= 2
    bad_C28 = list(C28)
    idx_h01 = next(k for k, r in enumerate(bad_C28) if (r & 0b1111) == 0b0011)
    bad_C28[idx_h01] |= 1 << 3
    require(not is_vc_le2(bad_C28, 28), "negctrl corrupted H_01 stayed VC <= 2")

    print(
        "RTD_EXCHANGE_CLIQUE_PASS "
        "q3_B=0 q4_B=6(min=9,E=6) q5_27=(1,0) "
        "q28_nonvac=(n=28,|C|=49,VC=2,TDmin=3,Az=3,fibers=6,disjoint_pairs=24) "
        "warmuth_maxAz=1 e1=0 negctrl=3/3"
    )


if __name__ == "__main__":
    main()
