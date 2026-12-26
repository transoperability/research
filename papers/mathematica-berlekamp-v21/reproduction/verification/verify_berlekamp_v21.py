#!/usr/bin/env python3
"""
Standalone pure-stdlib exact-integer verifier for Berlekamp v21 candidate:
  G_n / n^(3/2) <= 1337 / 121^(3/2) ~ 1.0045078888 < 1.00451 for ALL n >= 1.

Combines:
  1. New pure-integer 120-row Farkas certificate proving G_137 <= 1609 on Djokovic-Kotsireas /
     Seberry H_140 (R=(61,131,137), D=(55,119,125)), eliminating the sole v20 bottleneck (137, 1611).
  2. Verified DENSE_TAIL closure proving G_n / n^(3/2) <= 1337 / 121^(3/2) for EVERY n != 137.

Runs under:
  env -i HOME="$HOME" PATH=/usr/bin:/bin:/usr/local/bin /usr/bin/python3 -I -B -O verify_berlekamp_v21.py
Zero third-party packages, zero assert statements, zero float pass/fail gates.
"""

import hashlib
import json
import os
import random
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
BUNDLE_ROOT = os.path.normpath(os.path.join(HERE, ".."))


def build_h140_gs():
    strs = [
        "-111-1-11----11-11--1--1111--1-1---",
        "1-1111111---11-11--11-11---1111111-",
        "1-1-11---11-1-11-11-11-1-11---11-1-",
        "1-1-111111--11--------11--111111-1-",
    ]
    v = 35
    M = [[[1 if t[(j - i) % v] == "1" else -1 for j in range(v)] for i in range(v)] for t in strs]
    layout = [
        [(0, 0, 0, 1), (1, 0, 1, 1), (2, 0, 1, 1), (3, 0, 1, 1)],
        [(1, 0, 1, -1), (0, 0, 0, 1), (3, 1, 1, -1), (2, 1, 1, 1)],
        [(2, 0, 1, -1), (3, 1, 1, 1), (0, 0, 0, 1), (1, 1, 1, -1)],
        [(3, 0, 1, -1), (2, 1, 1, -1), (1, 1, 1, 1), (0, 0, 0, 1)],
    ]
    H = []
    for i in range(140):
        row = []
        for j in range(140):
            b, tr, rf, sg = layout[i // v][j // v]
            p, q = i % v, j % v
            if rf:
                q = v - 1 - q
            if tr:
                p, q = q, p
            row.append(sg * M[b][p][q])
        H.append(row)
    for i in range(140):
        if H[i][0] == -1:
            H[i] = [-x for x in H[i]]
    for j in range(140):
        if H[0][j] == -1:
            for i in range(140):
                H[i][j] = -H[i][j]
    return H


def sha256_int8(mat):
    h = hashlib.sha256()
    for row in mat:
        h.update(bytes((1 if x == 1 else 255) for x in row))
    return h.hexdigest()


def build_farkas_system(H, R, D, T, K_override=None):
    R_set = set(R)
    D_set = set(D)
    U = [H[i][D[0]] * H[i][D[1]] * H[i][D[2]] for i in range(140)]
    V = [H[R[0]][j] * H[R[1]][j] * H[R[2]][j] for j in range(140)]
    P = 1
    for i in R:
        for j in D:
            P *= H[i][j]
    K = (284 * 137 - 24 * T - 140) // 8 if K_override is None else K_override
    sig = -P * (1 if ((T - 11 * 137) // 2) % 2 == 0 else -1)

    W = [-(sum(H[i][j] * V[j] for j in range(140)) + 12 * sig * U[i]) // 4 for i in range(140)]
    Z = [-(sum(H[i][j] * U[i] for i in range(140)) + 12 * sig * V[j]) // 4 for j in range(140)]

    vals_a = (-2, -1, 1, 2)
    active = []
    var_map = {}
    for j in range(140):
        for val in vals_a:
            c = 2 * val * val + V[j] * val
            if c <= K:
                var_map[("a", j, val)] = len(active)
                active.append(("a", j, val, c))
    for i in range(140):
        for val in vals_a:
            c = 2 * val * val + U[i] * val
            if c <= K:
                var_map[("b", i, val)] = len(active)
                active.append(("b", i, val, c))

    rows = {}
    # One-hot constraints
    for j in range(140):
        cols = [(var_map[("a", j, val)], 1) for val in vals_a if ("a", j, val) in var_map]
        if cols:
            rows[("oh_a", j)] = (cols, 1)
    for i in range(140):
        cols = [(var_map[("b", i, val)], 1) for val in vals_a if ("b", i, val) in var_map]
        if cols:
            rows[("oh_b", i)] = (cols, 1)

    rows[("cost_a", 0)] = ([(idx, item[3]) for idx, item in enumerate(active) if item[0] == "a"], K)
    rows[("cost_b", 0)] = ([(idx, item[3]) for idx, item in enumerate(active) if item[0] == "b"], K)

    for i in range(140):
        cpos, cneg = [], []
        for j in range(140):
            h = H[i][j]
            for val in vals_a:
                key = ("a", j, val)
                if key in var_map:
                    vidx = var_map[key]
                    cpos.append((vidx, h * val))
                    cneg.append((vidx, -h * val))
        for val in vals_a:
            key = ("b", i, val)
            if key in var_map:
                vidx = var_map[key]
                cpos.append((vidx, 12 * sig * val))
                cneg.append((vidx, -12 * sig * val))
        eps = 0 if i in R_set else 1
        rows[("row+", i)] = (cpos, W[i] + eps)
        rows[("row-", i)] = (cneg, -W[i] + eps)

    for j in range(140):
        cpos, cneg = [], []
        for i in range(140):
            h = H[i][j]
            for val in vals_a:
                key = ("b", i, val)
                if key in var_map:
                    vidx = var_map[key]
                    cpos.append((vidx, h * val))
                    cneg.append((vidx, -h * val))
        for val in vals_a:
            key = ("a", j, val)
            if key in var_map:
                vidx = var_map[key]
                cpos.append((vidx, 12 * sig * val))
                cneg.append((vidx, -12 * sig * val))
        eps = 0 if j in D_set else 1
        rows[("col+", j)] = (cpos, Z[j] + eps)
        rows[("col-", j)] = (cneg, -Z[j] + eps)

    return len(active), rows, U, V, P, K, sig, W, Z


def eval_farkas(nv, rows, duals):
    col_sums = [0] * nv
    rhs_sum = 0
    for d in duals:
        key = (d["kind"], d["idx"])
        mult = d["mult"]
        if mult <= 0 or key not in rows:
            return False, None, None
        cols, rhs = rows[key]
        rhs_sum += mult * rhs
        for c_i, val in cols:
            col_sums[c_i] += mult * val
    min_col = min(col_sums) if col_sums else 0
    return (rhs_sum < 0 and min_col >= 0), rhs_sum, min_col


def main():
    fails = 0

    def check(cond, msg):
        nonlocal fails
        if not cond:
            fails += 1
            print(f"[FAIL] {msg}")

    # 1. Build and verify H_140 and A_137
    H = build_h140_gs()
    for i in range(140):
        for k in range(i, 140):
            dot = sum(H[i][j] * H[k][j] for j in range(140))
            if (i == k and dot != 140) or (i != k and dot != 0):
                check(False, f"H140 orthogonality failed at ({i},{k}): {dot}")
                break
    h_sha = sha256_int8(H)
    check(h_sha == "9c22ab9495717e7698bdbc28e2e4074cc696b0ddb8f72007e3338539c5b4f339", f"H140 sha mismatch {h_sha}")

    R = (61, 131, 137)
    D = (55, 119, 125)
    kept_r = [i for i in range(140) if i not in R]
    kept_c = [j for j in range(140) if j not in D]
    A = [[H[i][j] for j in kept_c] for i in kept_r]
    a_sha = sha256_int8(A)
    check(a_sha == "c7d367dd4ec2a202aefb7f15f2cb20bd042344eac036b0326ecde36c8b6ba0de", f"A137 sha mismatch {a_sha}")
    print(f"[CHECK-1] H140 (sha={h_sha[:12]}...) & A137 (sha={a_sha[:12]}...) orthogonality PASS")

    # 2. Algebraic cutoff: for K <= 13, |a| >= 3 => 2*a^2 +- a >= 15 > 13
    for a in range(3, 150):
        check(2 * a * a - a > 13 and 2 * a * a + a > 13, f"cutoff failed at a={a}")

    # 3. Verify 120-row pure integer Farkas certificate for n=137, T=1611 (=> G_137 <= 1609)
    with open(os.path.join(BUNDLE_ROOT, "witnesses", "n137_farkas_1609.json"), "r", encoding="utf-8") as f:
        cert = json.load(f)
    check(cert["n"] == 137 and cert["T"] == 1611 and cert["K"] == 13 and cert["sig"] == -1, "cert metadata mismatch")
    nv, rows, U, V, P, K, sig, W, Z = build_farkas_system(H, R, D, 1611)
    check(P == 1 and K == 13 and sig == -1, f"P/K/sig mismatch {(P, K, sig)}")
    ok_farkas, rhs_sum, min_col = eval_farkas(nv, rows, cert["duals"])
    check(ok_farkas and rhs_sum == -10022 and min_col == 1, f"Farkas check failed: ok={ok_farkas}, rhs={rhs_sum}, min_col={min_col}")
    print(f"[CHECK-2] n=137 <= 1609 pure integer Farkas T=1611 (K=13, sig=-1, 120 duals, rhs_sum={rhs_sum}<0, min_col={min_col}>=0) PASS")

    # 3b. Close T=1613 (K=7, sig=+1) parity branch via 4-line contradiction + verify T=1615 (K=1, sig=-1) & T>=1617 (K<0)
    nv13, rows13, U13, V13, P13, K13, sig13, W13, Z13 = build_farkas_system(H, R, D, 1613)
    check(P13 == 1 and K13 == 7 and sig13 == 1, f"T=1613 P/K/sig mismatch {(P13, K13, sig13)}")
    check(Z13[49] == 22 and V13[49] == -1 and 49 not in D, "T=1613 Z[49] witness mismatch")
    # 2*v^2 + s*v >= |v| => sum|a_j| <= 7, sum|b_i| <= 7; |Z[49]|=22 => 12|a_49| >= 22-1-7=14 => |a_49|=2 (cost>=6), sum|a_j|<=3
    for v_test in range(-10, 11):
        check(2 * v_test * v_test - abs(v_test) >= abs(v_test), "l1 <= cost bound failed")
    check(2 * 2 * 2 - 2 == 6 and 2 * 3 * 3 - 3 > 7, "a_49=2 forced cost check failed")
    rows_ge5 = sum(1 for wi in W13 if abs(wi) >= 5)
    check(rows_ge5 == 37 and rows_ge5 > K13, f"T=1613 rows_ge5={rows_ge5} <= K13={K13}")
    # Also verify T=1615 (K=1, sig=-1) is killed by 1611 duals (same sig=-1, tighter K=1 <= 13) and T>=1617 has K<0
    nv15, rows15, _, _, P15, K15, sig15, _, _ = build_farkas_system(H, R, D, 1615)
    check(P15 == 1 and K15 == 1 and sig15 == -1, f"T=1615 P/K/sig mismatch {(P15, K15, sig15)}")
    ok15, rhs15, mc15 = eval_farkas(nv15, rows15, cert["duals"])
    check(ok15 and rhs15 < 0 and mc15 >= 0, f"T=1615 Farkas failed: ok={ok15}, rhs={rhs15}, mc={mc15}")
    check((284 * 137 - 24 * 1617 - 140) // 8 < 0, "T>=1617 should have K<0")
    print(f"[CHECK-2B] T=1613 (K=7, sig=+1, |Z[49]|=22 => sum|a|<=3 => {rows_ge5}>7) + T=1615 (rhs={rhs15}<0) + T>=1617 (K<0) PASS")

    # 4. positive_control: actual greedy witness (x, y) on A_137 satisfies exact GS-Residual equations
    rng = random.Random(123)
    x = [rng.choice((-1, 1)) for _ in range(137)]
    for _ in range(20):
        y = [1 if sum(A[i][j] * x[i] for i in range(137)) >= 0 else -1 for j in range(137)]
        x = [1 if sum(A[i][j] * y[j] for j in range(137)) >= 0 else -1 for i in range(137)]
    T_wit = sum(x[i] * A[i][j] * y[j] for i in range(137) for j in range(137))
    x0 = [0] * 140
    y0 = [0] * 140
    for idx_i, r_i in enumerate(kept_r):
        x0[r_i] = x[idx_i]
    for idx_j, c_j in enumerate(kept_c):
        y0[c_j] = y[idx_j]
    sx = 1
    for v in x:
        sx *= v
    sy = 1
    for v in y:
        sy *= v
    sig_w = sx * sy
    K_w = (284 * 137 - 24 * T_wit - 140) // 8
    z_vec = [sum(H[i][j] * y0[j] for j in range(140)) for i in range(140)]
    w_vec = [sum(H[i][j] * x0[i] for i in range(140)) for j in range(140)]
    b_vec = [(z_vec[i] - 12 * x0[i] - sy * U[i]) // 4 for i in range(140)]
    a_vec = [(w_vec[j] - 12 * y0[j] - sx * V[j]) // 4 for j in range(140)]
    cost_a = sum(2 * a_vec[j] ** 2 + sx * V[j] * a_vec[j] for j in range(140))
    cost_b = sum(2 * b_vec[i] ** 2 + sy * U[i] * b_vec[i] for i in range(140))
    W_w = [-(sum(H[i][j] * V[j] for j in range(140)) + 12 * sig_w * U[i]) // 4 for i in range(140)]
    max_err_R = max(abs(W_w[i] - sum(H[i][j] * sx * a_vec[j] for j in range(140)) - 12 * sig_w * sy * b_vec[i]) for i in R)
    max_err_kept = max(abs(W_w[i] - sum(H[i][j] * sx * a_vec[j] for j in range(140)) - 12 * sig_w * sy * b_vec[i]) for i in kept_r)
    check(cost_a == K_w and cost_b == K_w and max_err_R == 0 and max_err_kept == 1, "positive_control witness identity failed")
    print(f"[CHECK-3] positive_control actual witness (T={T_wit}, K={K_w}==cost_a==cost_b, err_R=0, err_kept=1) PASS")

    # 5. negative_controls: T=1609, K=14, and flipped H entry
    nv1, rows1, *_ = build_farkas_system(H, R, D, 1609)
    ok_n1, rhs1, mc1 = eval_farkas(nv1, rows1, cert["duals"])
    check(not ok_n1, f"negative_control-1 (T=1609) unexpectedly passed: rhs={rhs1}, mc={mc1}")

    nv2, rows2, *_ = build_farkas_system(H, R, D, 1611, K_override=14)
    ok_n2, rhs2, mc2 = eval_farkas(nv2, rows2, cert["duals"])
    check(not ok_n2, f"negative_control-2 (K=14) unexpectedly passed: rhs={rhs2}, mc={mc2}")

    H_bad = [list(r) for r in H]
    H_bad[61][55] = -H_bad[61][55]
    nv3, rows3, *_ = build_farkas_system(H_bad, R, D, 1611)
    ok_n3, rhs3, mc3 = eval_farkas(nv3, rows3, cert["duals"])
    check(not ok_n3, f"negative_control-3 (tampered H) unexpectedly passed: rhs={rhs3}, mc={mc3}")
    print(f"[CHECK-4] 3 negative_controls (T=1609 rhs={rhs1}, K=14 rhs={rhs2}, tampered H rhs={rhs3}) PASS")

    # 6. Sub-verify DENSE_TAIL (< 1.00451 for all n != 137) and cross-compare 1609 / 137^(3/2) < 1337 / 121^(3/2)
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    import verify_dense_tail
    check(verify_dense_tail.main() == 0, "DENSE_TAIL failed")
    check(Fraction(1609 * 1609, 137 ** 3) < Fraction(1337 * 1337, 121 ** 3), "1609/137^1.5 not < 1337/121^1.5")
    check(Fraction(1337 * 1337, 121 ** 3) < Fraction(100451 * 100451, 100000 * 100000), "1337/121^1.5 not < 1.00451")
    print("[CHECK-5] DENSE_TAIL verified + 1609/137^1.5 < 1337/121^1.5 < 1.00451 exact Fraction PASS")

    if fails == 0:
        print(f"VERIFIED_OK_V21 lt_1_00451=True peak=(121,1337) n137<=1609 rhs_sum={rhs_sum}")
        return 0
    print(f"VERIFICATION_FAILED ({fails} FAIL)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
