#!/usr/bin/env python3
"""
Pure-integer verifier for the role separation in Proposition 1 (G_137 <= 1609):
  1. Order-140 Goethals-Seidel truncation budget alone excludes T >= 1617 (K < 0)
     but leaves T in {1611, 1613, 1615} open (K >= 0).
  2. Integer Farkas dual multipliers exclude T = 1611 (K=13, sigma=-1) and
     T = 1615 (K=1, sigma=-1), whereas T = 1613 (K=7, sigma=+1) is excluded
     by the column-49 forcing and 37-row lower bound.
  3. Upper-bound vs exact-optimum separation: greedy witness T = 1473 <= M(A) <= 1609.

Pure integer arithmetic only (0 floats, 0 asserts, 0 true-division).
Run with:
  python3 -I -B verification/verify_n137_role_separation_v2.py
  python3 -I -B -O verification/verify_n137_role_separation_v2.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_berlekamp_v21 import build_farkas_system, build_h140_gs, eval_farkas


def main():
    checks = 0
    fails = 0

    def record(ok, label):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1
            print(f"FAIL: {label}")

    # 1. Budget K(T) = (284*137 - 24*T - 140) // 8 for odd T
    #    Truncation alone excludes T >= 1617 (K < 0), NOT T in {1611, 1613, 1615}
    k_1617 = (284 * 137 - 24 * 1617 - 140) // 8
    k_1615 = (284 * 137 - 24 * 1615 - 140) // 8
    k_1613 = (284 * 137 - 24 * 1613 - 140) // 8
    k_1611 = (284 * 137 - 24 * 1611 - 140) // 8
    k_1609 = (284 * 137 - 24 * 1609 - 140) // 8

    record((284 * 137 - 24 * 1617 - 140) % 8 == 0 and k_1617 == -5, "k_1617_negative")
    record((284 * 137 - 24 * 1615 - 140) % 8 == 0 and k_1615 == 1, "k_1615_nonneg")
    record((284 * 137 - 24 * 1613 - 140) % 8 == 0 and k_1613 == 7, "k_1613_nonneg")
    record((284 * 137 - 24 * 1611 - 140) % 8 == 0 and k_1611 == 13, "k_1611_nonneg")
    record((284 * 137 - 24 * 1609 - 140) % 8 == 0 and k_1609 == 19, "k_1609_nonneg")

    # 2. Parity sigma = (-1)^((137^2 - T)//2)
    record(((137 * 137 - 1611) // 2) % 2 == 1, "sigma_1611_minus1")
    record(((137 * 137 - 1615) // 2) % 2 == 1, "sigma_1615_minus1")
    record(((137 * 137 - 1613) // 2) % 2 == 0, "sigma_1613_plus1")
    record(((137 * 137 - 1609) // 2) % 2 == 0, "sigma_1609_plus1")

    # 3. Verify Farkas certificate role: excludes 1611 & 1615, does NOT exclude 1609
    H = build_h140_gs()
    R = (61, 131, 137)
    D = (55, 119, 125)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    wit_path = os.path.join(os.path.dirname(script_dir), "witnesses", "n137_farkas_1609.json")
    with open(wit_path, "r", encoding="utf-8") as f:
        cert = json.load(f)
    duals = cert["duals"]

    nv11, rows11, _, _, _, K11, sig11, _, _ = build_farkas_system(H, R, D, 1611)
    ok_1611, rhs_1611, mc_1611 = eval_farkas(nv11, rows11, duals)

    nv15, rows15, _, _, _, K15, sig15, _, _ = build_farkas_system(H, R, D, 1615)
    ok_1615, rhs_1615, mc_1615 = eval_farkas(nv15, rows15, duals)

    nv09, rows09, _, _, _, K09, sig09, _, _ = build_farkas_system(H, R, D, 1609)
    ok_1609, rhs_1609, mc_1609 = eval_farkas(nv09, rows09, duals)

    record(K11 == 13 and sig11 == -1 and ok_1611 and rhs_1611 == -10022 and mc_1611 >= 1, "farkas_excludes_1611")
    record(K15 == 1 and sig15 == -1 and ok_1615 and rhs_1615 == -508934 and mc_1615 >= 1, "farkas_excludes_1615")
    record(K09 == 19 and sig09 == 1 and (not ok_1609) and rhs_1609 > 0, "farkas_does_not_exclude_1609")

    # 4. Verify T = 1613 forced-column argument on A137 (independent of Farkas)
    U = [H[i][D[0]] * H[i][D[1]] * H[i][D[2]] for i in range(140)]
    V = [H[R[0]][j] * H[R[1]][j] * H[R[2]][j] for j in range(140)]
    W = [-(sum(H[i][j] * V[j] for j in range(140)) + 12 * U[i]) // 4 for i in range(140)]
    Z = [-(sum(H[i][j] * U[i] for i in range(140)) + 12 * V[j]) // 4 for j in range(140)]
    w_ge_5 = sum(1 for w in W if abs(w) >= 5)
    record((49 not in D) and Z[49] == 22 and V[49] == -1, "col49_retained_and_z49_22")
    record(w_ge_5 == 37 and w_ge_5 > k_1613, "t1613_37_rows_exceed_k7")

    # 5. Non-optimality separation: greedy switching achieves T = 1473 < 1609
    kept_r = [i for i in range(140) if i not in R]
    kept_c = [j for j in range(140) if j not in D]
    A = [[H[i][j] for j in kept_c] for i in kept_r]
    x = [1 if ((123 * (i + 1) + i * i) % 2 == 0) else -1 for i in range(137)]
    for _ in range(20):
        y = [1 if sum(x[i] * A[i][j] for i in range(137)) >= 0 else -1 for j in range(137)]
        x = [1 if sum(A[i][j] * y[j] for j in range(137)) >= 0 else -1 for i in range(137)]
    t_greedy = sum(x[i] * A[i][j] * y[j] for i in range(137) for j in range(137))
    record(t_greedy <= 1609 and t_greedy < 1609, "witness_strictly_below_1609")

    status = "ROLE_SEP_V2_PASS" if fails == 0 else "ROLE_SEP_V2_FAIL"
    print(
        f"{status} checks={checks} fails={fails} "
        f"k_1617={k_1617} k_1615={k_1615} k_1613={k_1613} k_1611={k_1611} "
        f"rhs_1611={rhs_1611} rhs_1615={rhs_1615} w_ge_5={w_ge_5} t_greedy={t_greedy}"
    )
    sys.exit(0 if fails == 0 else 1)


if __name__ == "__main__":
    main()
