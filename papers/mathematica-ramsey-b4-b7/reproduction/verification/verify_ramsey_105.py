"""Pure-integer verifier for R(B4,B7) (1.0.5):
1) Exhaustive enumeration of all 2,541 admissible degree distributions (Delta_R in {9,10,11}).
2) Table-1 vertex multiplicity lower bounds: k_min = 6 globally (k=6 forces n_5=n_6=n_7=0, n_8<=1; 145 distributions compatible),
   and k_min = 11 for Delta_R = 9 (k=11 forces 9-regularity with 11*(9,13,36)).
3) Verification on C_BEST_ERR2_n22 (14 Table-1 vertices) and 2 negative controls.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def require(cond, msg="verification failed"):
    if not cond:
        raise RuntimeError(str(msg))


def enumerate_admissible_distributions(rhs=132):
    # Coefficients of 3 * [(d - 10)^2 + (d % 2)/3] for d in 5..11:
    coeffs = (76, 48, 28, 12, 4, 0, 4)
    degs = (5, 6, 7, 8, 9, 10, 11)
    by_delta = {9: 0, 10: 0, 11: 0}
    dists = []
    for n5 in range(2):
        for n6 in range(3):
            for n7 in range(5):
                for n8 in range(12):
                    for n9 in range(23 - n5 - n6 - n7 - n8):
                        for n10 in range(23 - n5 - n6 - n7 - n8 - n9):
                            n11 = 22 - n5 - n6 - n7 - n8 - n9 - n10
                            counts = (n5, n6, n7, n8, n9, n10, n11)
                            if sum(d * c for d, c in zip(degs, counts)) % 2 != 0:
                                continue
                            if sum(k * c for k, c in zip(coeffs, counts)) <= rhs:
                                delta = max(d for d, c in zip(degs, counts) if c > 0)
                                if delta in by_delta:
                                    by_delta[delta] += 1
                                    dists.append((delta, counts))
    return by_delta, dists


def min_table1_vertices(dists, delta_filter=None, rhs=132):
    coeffs_low = (76, 48, 28, 12)  # d = 5, 6, 7, 8 (never in Table 1)
    k_min = 22
    k_min_dists = []
    for delta, counts in dists:
        if delta_filter is not None and delta != delta_filter:
            continue
        n5, n6, n7, n8, n9, n10, n11 = counts
        base = 76 * n5 + 48 * n6 + 28 * n7 + 12 * n8
        m = n9 + n10 + n11
        for k in range(m + 1):
            # Best-case Table-1 assignment: use as many d=10 (3*f_v=0) as possible,
            # then d in {9,11} (3*f_v=4); remaining m-k vertices have 3*f_v >= 8.
            k10 = min(k, n10)
            k_odd = k - k10
            # Parity check: if all 22 vertices are d=10, ok; if n9+n11 > 0, n9+n11 is even
            # when n5+n7=0. Just compute exact lower bound on 3*sum(f_v):
            min_sum = base + 4 * k_odd + 8 * (m - k)
            if min_sum <= rhs:
                if k < k_min:
                    k_min = k
                    k_min_dists = [counts]
                elif k == k_min:
                    k_min_dists.append(counts)
                break
    return k_min, k_min_dists


def main():
    if len(sys.argv) != 1:
        print(f"Usage: python3 {Path(sys.argv[0]).name}", file=sys.stderr)
        sys.exit(2)
    by_delta, dists = enumerate_admissible_distributions(rhs=132)
    require(by_delta == {9: 5, 10: 327, 11: 2209}, ("by_delta", by_delta))
    require(len(dists) == 2541, ("total dists", len(dists)))

    k_min_all, k_min_all_dists = min_table1_vertices(dists)
    require(k_min_all == 6, ("k_min_all", k_min_all))
    require(all(c[0] == 0 and c[1] == 0 and c[2] == 0 and c[3] <= 1 for c in k_min_all_dists), ("k_min_all_dists", len(k_min_all_dists)))

    k_min_d9, k_min_d9_dists = min_table1_vertices(dists, delta_filter=9)
    require(k_min_d9 == 11, ("k_min_d9", k_min_d9))
    require(k_min_d9_dists == [(0, 0, 0, 0, 22, 0, 0)], ("k_min_d9_dists", k_min_d9_dists))

    # Check C_BEST_ERR2_n22 Table-1 vertex count
    w = json.loads(ROOT.joinpath("witnesses", "witnesses_b4b7.json").read_text())
    adj = w["C_BEST_ERR2_n22"]
    require(len(adj) == 22, "expected 22 vertices in C_BEST_ERR2_n22")
    in_table1 = 0
    for v in range(22):
        nr = [u for u in range(22) if u != v and adj[v][u] == 1]
        nb = [u for u in range(22) if u != v and adj[v][u] == 0]
        d = len(nr)
        er = sum(adj[nr[i]][nr[j]] for i in range(len(nr)) for j in range(i + 1, len(nr)))
        eb = sum(1 - adj[nb[i]][nb[j]] for i in range(len(nb)) for j in range(i + 1, len(nb)))
        sr = 3 * d - 2 * er
        sb = 6 * (21 - d) - 2 * eb
        f3 = 3 * (d - 10) ** 2 + sr + sb
        if sr >= 0 and sb >= 0 and f3 <= 6:
            in_table1 += 1
    require(in_table1 == 14 and in_table1 >= k_min_all, ("C_BEST_ERR2_n22 in_table1", in_table1))

    # Negative controls:
    # 1) Increasing slack budget to 45 (rhs=136) allows k_min < 6 (specifically k_min = 5).
    neg_ctrl = 0
    _, dists_136 = enumerate_admissible_distributions(rhs=136)
    k_min_136, _ = min_table1_vertices(dists_136, rhs=136)
    if k_min_136 < 6:
        neg_ctrl += 1

    # 2) Decreasing Delta_R=9 rhs to 128 (4*11 + 8*11 = 132) forces k_min=12 at rhs=128.
    _, dists_128 = enumerate_admissible_distributions(rhs=128)
    k_min_d9_128, _ = min_table1_vertices(dists_128, delta_filter=9, rhs=128)
    if k_min_d9_128 > 11:
        neg_ctrl += 1

    require(neg_ctrl == 2, ("neg_ctrl", neg_ctrl))
    print(
        f"RAMSEY_105_VERIFIED dists={len(dists)} "
        f"k_min_all={k_min_all} k_min_d9={k_min_d9} "
        f"c_best_table1={in_table1} neg_ctrl={neg_ctrl}/2"
    )


if __name__ == "__main__":
    main()
