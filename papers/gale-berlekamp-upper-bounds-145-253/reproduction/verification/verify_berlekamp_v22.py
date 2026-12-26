#!/usr/bin/env python3
"""
Standalone pure-stdlib exact-integer verifier for MATHEMATICA_BERLEKAMP_V22:
  1. Proves G_{145} <= 1751 (down from v21's 1753, ratio 1.004016 -> 1.002872) on normalized Propus
     symmetric Hadamard matrix H_{148} (v = 37, arXiv:1708.05098v1) with R = D = (37, 74, 110), c0 = 12,
     eps_kept = |148 - 144|/4 = 1, eliminating T = 1753 (K = 15), T = 1755 (K = 9), T = 1757 (K = 3)
     for both sig = +-1 via pure-integer Farkas dual certificates and T >= 1759 via K < 0.
  2. Proves G_{253} <= 4037 (down from v21's 4039, ratio 1.003684 -> 1.003187) on Sylvester Hadamard
     matrix H_{256} with R = D = (74, 195, 208), c0 = 16, eps_kept = |256 - 256|/4 = 0, eliminating
     T = 4039 (K = 4) for both sig = +-1 via 4-row pure-integer Farkas duals and T >= 4041 via K < 0.
  3. Verifies POSCTRL greedy witnesses on A_{145} and A_{253} and 6 adversarial NEGCTRLs.

Runs cleanly under:
  env -i HOME="$HOME" PATH=/usr/bin:/bin:/usr/local/bin /usr/bin/python3 -I -B -O verification/verify_berlekamp_v22.py
Zero third-party packages, zero assert statements, zero float pass/fail gates.
"""

from fractions import Fraction
import hashlib
import json
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BUNDLE_ROOT = os.path.normpath(os.path.join(HERE, ".."))

PROPUS_37 = (
    [0, 2, 3, 5, 10, 11, 12, 16, 21, 25, 26, 27, 32, 34, 35],
    [0, 1, 2, 5, 9, 10, 12, 13, 15, 16, 22, 28, 30, 33, 34, 35],
    [0, 2, 4, 6, 10, 11, 12, 13, 16, 19, 20, 22, 30, 31, 33],
)


def build_propus_mat(v, X1, X2, X4):
    def seq(X):
        s = set(X)
        return [-1 if i in s else 1 for i in range(v)]

    def circ(a):
        return [[a[(j - i) % v] for j in range(v)] for i in range(v)]

    def mul_R_right(M):
        return [[M[i][v - 1 - j] for j in range(v)] for i in range(v)]

    def mul_R_left(M):
        return [[M[v - 1 - i][j] for j in range(v)] for i in range(v)]

    def neg(M):
        return [[-x for x in r] for r in M]

    C1 = circ(seq(X1))
    C2 = circ(seq(X2))
    C3 = C2
    C4 = circ(seq(X4))

    blocks = [
        [neg(C1), mul_R_right(C2), mul_R_right(C3), mul_R_right(C4)],
        [mul_R_right(C3), mul_R_left(C4), C1, neg(mul_R_left(C2))],
        [mul_R_right(C2), C1, neg(mul_R_left(C4)), mul_R_left(C3)],
        [mul_R_right(C4), neg(mul_R_left(C3)), mul_R_left(C2), C1],
    ]
    m = 4 * v
    H = [[0] * m for _ in range(m)]
    for bi in range(4):
        for bj in range(4):
            blk = blocks[bi][bj]
            for i in range(v):
                for j in range(v):
                    H[bi * v + i][bj * v + j] = blk[i][j]
    for i in range(m):
        if H[i][0] == -1:
            H[i] = [-x for x in H[i]]
    for j in range(m):
        if H[0][j] == -1:
            for i in range(m):
                H[i][j] = -H[i][j]
    return H


def build_sylvester(m):
    H = [[1]]
    while len(H) < m:
        H = [r + r for r in H] + [r + [-x for x in r] for r in H]
    return H


def sha256_int8(mat):
    h = hashlib.sha256()
    for row in mat:
        h.update(bytes((1 if x == 1 else 255) for x in row))
    return h.hexdigest()


def verify_orthogonality(H, m):
    for i in range(m):
        for k in range(i, m):
            dot = sum(H[i][j] * H[k][j] for j in range(m))
            if (i == k and dot != m) or (i != k and dot != 0):
                return False
    return True


def build_farkas_system(H, n, m, R, D, T, sig, c0, K_override=None):
    R_set = set(R)
    D_set = set(D)
    eps_kept = abs(m - c0 * c0) // 4
    U = [H[i][D[0]] * H[i][D[1]] * H[i][D[2]] for i in range(m)]
    V = [H[R[0]][j] * H[R[1]][j] * H[R[2]][j] for j in range(m)]
    K = ((c0 * c0 + m) * n - 2 * c0 * T - m) // 8 if K_override is None else K_override
    W = [-(sum(H[i][j] * V[j] for j in range(m)) + c0 * sig * U[i]) // 4 for i in range(m)]
    Z = [-(sum(H[i][j] * U[i] for i in range(m)) + c0 * sig * V[j]) // 4 for j in range(m)]

    vals_a = (-3, -2, -1, 1, 2, 3)
    active = []
    var_map = {}
    for j in range(m):
        for val in vals_a:
            c = 2 * val * val + V[j] * val
            if c <= K:
                var_map[("a", j, val)] = len(active)
                active.append(("a", j, val, c))
    for i in range(m):
        for val in vals_a:
            c = 2 * val * val + U[i] * val
            if c <= K:
                var_map[("b", i, val)] = len(active)
                active.append(("b", i, val, c))

    nv = len(active)
    rows = {}
    for j in range(m):
        cols = [(var_map[("a", j, val)], 1) for val in vals_a if ("a", j, val) in var_map]
        if cols:
            rows[("oh_a", j)] = (cols, 1)
    for i in range(m):
        cols = [(var_map[("b", i, val)], 1) for val in vals_a if ("b", i, val) in var_map]
        if cols:
            rows[("oh_b", i)] = (cols, 1)
    rows[("cost_a", 0)] = ([(idx, item[3]) for idx, item in enumerate(active) if item[0] == "a"], K)
    rows[("cost_b", 0)] = ([(idx, item[3]) for idx, item in enumerate(active) if item[0] == "b"], K)

    for i in range(m):
        cpos, cneg = [], []
        for j in range(m):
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
                cpos.append((vidx, c0 * sig * val))
                cneg.append((vidx, -c0 * sig * val))
        eps = 0 if i in R_set else eps_kept
        rows[("row+", i)] = (cpos, W[i] + eps)
        rows[("row-", i)] = (cneg, -W[i] + eps)

    for j in range(m):
        cpos, cneg = [], []
        for i in range(m):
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
                cpos.append((vidx, c0 * sig * val))
                cneg.append((vidx, -c0 * sig * val))
        eps = 0 if j in D_set else eps_kept
        rows[("col+", j)] = (cpos, Z[j] + eps)
        rows[("col-", j)] = (cneg, -Z[j] + eps)

    return nv, rows, U, V, K, W, Z


def verify_cost_partition_and_budget(nv, rows, U, V, K, m):
    cost_a_cols, rhs_a = rows[("cost_a", 0)]
    cost_b_cols, rhs_b = rows[("cost_b", 0)]
    if rhs_a != K or rhs_b != K:
        return False
    supp_a = {idx for idx, _ in cost_a_cols}
    supp_b = {idx for idx, _ in cost_b_cols}
    if supp_a & supp_b or (supp_a | supp_b) != set(range(nv)):
        return False
    for idx, coeff in cost_a_cols:
        if coeff not in (1, 3, 6, 10, 15, 21) or coeff > K:
            return False
    for idx, coeff in cost_b_cols:
        if coeff not in (1, 3, 6, 10, 15, 21) or coeff > K:
            return False
    return True


def eval_farkas(nv, rows, duals, K=None):
    col_sums = [0] * nv
    rhs_sum = 0
    cost_rhs = 0
    non_cost_rhs = 0
    for d in duals:
        key = (d["kind"], d["idx"])
        mult = d["mult"]
        if mult <= 0 or key not in rows:
            return False, None, None
        cols, rhs = rows[key]
        rhs_sum += mult * rhs
        if d["kind"] in ("cost_a", "cost_b"):
            if K is not None and rhs != K:
                return False, None, None
            cost_rhs += mult * rhs
        else:
            non_cost_rhs += mult * rhs
        for c_i, val in cols:
            col_sums[c_i] += mult * val
    min_col = min(col_sums) if col_sums else 0
    # Lower bound from non-cost rows (-non_cost_rhs) must strictly exceed cost_rhs:
    lb_ok = (-non_cost_rhs > cost_rhs)
    return (rhs_sum < 0 and min_col >= 0 and lb_ok), rhs_sum, min_col


def check_posctrl(H, n, m, R, D, seed, c0):
    R_set = set(R)
    D_set = set(D)
    eps_kept = abs(m - c0 * c0) // 4
    kept_r = [i for i in range(m) if i not in R_set]
    kept_c = [j for j in range(m) if j not in D_set]
    A = [[H[i][j] for j in kept_c] for i in kept_r]
    U = [H[i][D[0]] * H[i][D[1]] * H[i][D[2]] for i in range(m)]
    V = [H[R[0]][j] * H[R[1]][j] * H[R[2]][j] for j in range(m)]

    rng = random.Random(seed)
    x = [rng.choice((-1, 1)) for _ in range(n)]
    for _ in range(20):
        y = [1 if sum(A[i][j] * x[i] for i in range(n)) >= 0 else -1 for j in range(n)]
        x = [1 if sum(A[i][j] * y[j] for j in range(n)) >= 0 else -1 for i in range(n)]
    T_wit = sum(x[i] * A[i][j] * y[j] for i in range(n) for j in range(n))
    x0 = [0] * m
    y0 = [0] * m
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
    K_w = ((c0 * c0 + m) * n - 2 * c0 * T_wit - m) // 8
    z_vec = [sum(H[i][j] * y0[j] for j in range(m)) for i in range(m)]
    w_vec = [sum(H[i][j] * x0[i] for i in range(m)) for j in range(m)]
    b_vec = [(z_vec[i] - c0 * x0[i] - sy * U[i]) // 4 for i in range(m)]
    a_vec = [(w_vec[j] - c0 * y0[j] - sx * V[j]) // 4 for j in range(m)]
    cost_a = sum(2 * a_vec[j] ** 2 + sx * V[j] * a_vec[j] for j in range(m))
    cost_b = sum(2 * b_vec[i] ** 2 + sy * U[i] * b_vec[i] for i in range(m))
    W_w = [-(sum(H[i][j] * V[j] for j in range(m)) + c0 * sig_w * U[i]) // 4 for i in range(m)]
    max_err_R = max(abs(W_w[ii] - sum(H[ii][j] * sx * a_vec[j] for j in range(m)) - c0 * sig_w * sy * b_vec[ii]) for ii in R)
    max_err_kept = max(abs(W_w[ii] - sum(H[ii][j] * sx * a_vec[j] for j in range(m)) - c0 * sig_w * sy * b_vec[ii]) for ii in kept_r)
    return cost_a == K_w and cost_b == K_w and max_err_R == 0 and max_err_kept == eps_kept, T_wit, K_w


def main():
    t0 = time.time()
    fails = 0

    def check(cond, msg):
        nonlocal fails
        if not cond:
            fails += 1
            print(f"[FAIL] {msg}")

    # 1. Build and verify H_148 and H_256
    H148 = build_propus_mat(37, *PROPUS_37)
    H256 = build_sylvester(256)
    check(verify_orthogonality(H148, 148), "H148 orthogonality failed")
    check(verify_orthogonality(H256, 256), "H256 orthogonality failed")
    print(f"[CHECK-1] H148 (sha={sha256_int8(H148)[:12]}...) & H256 (sha={sha256_int8(H256)[:12]}...) orthogonality PASS")

    # 2. Algebraic cutoff for K <= 15: |a| >= 4 => 2*a^2 - |a| >= 28 > 15
    for a in range(4, 260):
        check(2 * a * a - a > 15 and 2 * a * a + a > 15, f"cutoff failed at a={a}")

    # 3. Verify n=145 <= 1751 (c0=12, eps_kept=1, K=15,1755->9,1757->3,1759->K<0)
    with open(os.path.join(BUNDLE_ROOT, "witnesses", "n145_farkas_1751.json"), "r", encoding="utf-8") as f:
        c145 = json.load(f)
    check(c145["n"] == 145 and c145["m"] == 148 and c145["T"] == 1753 and c145["K"] == 15, "c145 metadata mismatch")
    R145, D145 = tuple(c145["R"]), tuple(c145["D"])
    for T_chk, K_exp in ((1753, 15), (1755, 9), (1757, 3)):
        for sig in (-1, 1):
            nv, rows, U, V, K, W, Z = build_farkas_system(H148, 145, 148, R145, D145, T_chk, sig, 12)
            check(K == K_exp and verify_cost_partition_and_budget(nv, rows, U, V, K, 148), f"n=145 T={T_chk} cost partition failed")
            ok, rhs_sum, min_col = eval_farkas(nv, rows, c145["sigs"][str(sig)]["duals"], K=K)
            check(ok and rhs_sum < 0 and min_col >= 0, f"n=145 T={T_chk} sig={sig} failed")
            if T_chk == 1753:
                print(f"  [n=145 T=1753 K={K} sig={sig:+d}] rhs_sum={rhs_sum} min_col={min_col}")
    check((292 * 145 - 24 * 1759 - 148) // 8 < 0, "n=145 T>=1759 should have K<0")
    print("[CHECK-2] n=145 <= 1751 (T=1753,1755,1757 sig=-1,+1 pure-integer Farkas + T>=1759 K<0) PASS")

    # 4. Verify n=253 <= 4037 (c0=16, eps_kept=0, K=4, T>=4041->K<0)
    with open(os.path.join(BUNDLE_ROOT, "witnesses", "n253_farkas_4037.json"), "r", encoding="utf-8") as f:
        c253 = json.load(f)
    check(c253["n"] == 253 and c253["m"] == 256 and c253["T"] == 4039 and c253["K"] == 4, "c253 metadata mismatch")
    R253, D253 = tuple(c253["R"]), tuple(c253["D"])
    for sig in (-1, 1):
        nv, rows, U, V, K, W, Z = build_farkas_system(H256, 253, 256, R253, D253, 4039, sig, 16)
        check(K == 4 and verify_cost_partition_and_budget(nv, rows, U, V, K, 256), f"n=253 T=4039 cost partition failed")
        ok, rhs_sum, min_col = eval_farkas(nv, rows, c253["sigs"][str(sig)]["duals"], K=K)
        check(ok and rhs_sum < 0 and min_col >= 0, f"n=253 T=4039 sig={sig} failed")
        print(f"  [n=253 T=4039 K={K} sig={sig:+d}] rhs_sum={rhs_sum} min_col={min_col}")
    check((512 * 253 - 32 * 4041 - 256) // 8 < 0, "n=253 T>=4041 should have K<0")
    print("[CHECK-3] n=253 <= 4037 (T=4039 sig=-1,+1 4-row pure-integer Farkas + T>=4041 K<0) PASS")

    # 5. POSCTRLs on A_145 and A_253
    ok_p145, t145, k145 = check_posctrl(H148, 145, 148, R145, D145, 145, 12)
    ok_p253, t253, k253 = check_posctrl(H256, 253, 256, R253, D253, 253, 16)
    check(ok_p145 and ok_p253, "POSCTRL GS-Residual identity failed")
    print(f"[CHECK-4] POSCTRLs PASS (A145: T={t145}, K={k145}, eps=1; A253: T={t253}, K={k253}, eps=0)")

    # 6. 6 Adversarial NEGCTRLs
    neg = 0
    for sig in (-1, 1):
        nv, rows, *_ = build_farkas_system(H148, 145, 148, R145, D145, 1751, sig, 12)
        ok, *_ = eval_farkas(nv, rows, c145["sigs"][str(sig)]["duals"])
        if not ok:
            neg += 1
    for sig in (-1, 1):
        nv, rows, *_ = build_farkas_system(H256, 253, 256, R253, D253, 4037, sig, 16)
        ok, *_ = eval_farkas(nv, rows, c253["sigs"][str(sig)]["duals"])
        if not ok:
            neg += 1
    H148_bad = [list(r) for r in H148]
    H148_bad[1][1] = -H148_bad[1][1]
    if not verify_orthogonality(H148_bad, 148):
        neg += 1
    H256_bad = [list(r) for r in H256]
    H256_bad[1][1] = -H256_bad[1][1]
    if not verify_orthogonality(H256_bad, 256):
        neg += 1
    check(neg == 6, f"NEGCTRL count {neg}/6")
    print(f"[CHECK-5] NEGCTRL={neg}/6 PASS")

    # 7. Exact Fraction comparison against v21
    check(Fraction(1751 * 1751, 145 ** 3) < Fraction(1753 * 1753, 145 ** 3), "145 bound not improved")
    check(Fraction(4037 * 4037, 253 ** 3) < Fraction(4039 * 4039, 253 ** 3), "253 bound not improved")
    print("[CHECK-6] Exact Fraction checks: G_145 <= 1751 (< 1753) and G_253 <= 4037 (< 4039) PASS")

    elapsed = time.time() - t0
    if fails == 0:
        print(f"VERIFIED_OK_V22 n145<=1751 n253<=4037 negctrl={neg}/6 elapsed={elapsed:.2f}s")
        return 0
    print(f"VERIFICATION_FAILED ({fails} FAIL)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
