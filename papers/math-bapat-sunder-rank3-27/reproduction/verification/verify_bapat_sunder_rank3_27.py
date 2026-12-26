#!/usr/bin/env python3
"""Zero-float, zero-assert exact integer/Fraction verifier for BAPAT_SUNDER_RANK3_27."""

import json
import math
import pathlib
import sys


def poly_gram_coeffs(vecs, skip=-1):
    """Exact polynomial expansion of prod_{k != skip} (v_k . t) over Z."""
    C = {(): 1}
    if not vecs:
        return C
    r = len(vecs)
    n = len(vecs[0])
    C = {(0,) * r: 1}
    for k in range(n):
        if k == skip:
            continue
        col = [vecs[d][k] for d in range(r)]
        nxt = {}
        for exp, val in C.items():
            for d in range(r):
                c = col[d]
                if c != 0:
                    e2 = list(exp)
                    e2[d] += 1
                    t2 = tuple(e2)
                    nxt[t2] = nxt.get(t2, 0) + val * c
        C = nxt
    return C


def fock_dot(C1, C2, fact):
    """Exact Bargmann-Fock inner product sum alpha! * c1_alpha * c2_alpha."""
    total = 0
    for exp, v1 in C1.items():
        v2 = C2.get(exp, 0)
        if v2 != 0:
            w = 1
            for a in exp:
                w *= fact[a]
            total += w * v1 * v2
    return total


def eval_gram_bapat_sunder(vecs):
    """Compute exact integer per(A) and matrix F_A for A = V^T V."""
    r = len(vecs)
    n = len(vecs[0])
    fact = [math.factorial(i) for i in range(n + 1)]
    C = poly_gram_coeffs(vecs, -1)
    perA = fock_dot(C, C, fact)
    Q = [poly_gram_coeffs(vecs, i) for i in range(n)]
    F = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            pmin = fock_dot(Q[i], Q[j], fact)
            dot_ij = sum(vecs[d][i] * vecs[d][j] for d in range(r))
            val = dot_ij * pmin
            F[i][j] = val
            F[j][i] = val
    return perA, F


def ryser_permanent(M):
    """Exact Ryser formula over Z for cross-checking Lemma 1."""
    n = len(M)
    if n == 0:
        return 1
    total = 0
    for mask in range(1, 1 << n):
        bits = 0
        tmp = mask
        while tmp:
            bits += tmp & 1
            tmp >>= 1
        prod = 1
        for i in range(n):
            s = 0
            row = M[i]
            for j in range(n):
                if (mask >> j) & 1:
                    s += row[j]
            prod *= s
        if (n - bits) & 1:
            total -= prod
        else:
            total += prod
    return total


def bareiss_all_positive(M):
    """Exact integer Bareiss check that all leading principal minors are > 0."""
    m = len(M)
    A = [row[:] for row in M]
    prev = 1
    for k in range(m):
        piv = A[k][k]
        if piv <= 0:
            return False, k
        if k == m - 1:
            return True, m
        row_k = A[k]
        for i in range(k + 1, m):
            aik = A[i][k]
            row_i = A[i]
            for j in range(k + 1, m):
                row_i[j] = (row_i[j] * piv - aik * row_k[j]) // prev
        prev = piv
    return True, m


def quad_form(F, w):
    n = len(w)
    total = 0
    for i in range(n):
        wi = w[i]
        row = F[i]
        s = 0
        for j in range(n):
            s += row[j] * w[j]
        total += wi * s
    return total


def main():
    root = pathlib.Path(__file__).resolve().parent.parent
    data = json.loads((root / "witnesses" / "rank3_n27_witnesses.json").read_text())

    checks = 0
    fails = 0
    posctrl = 0
    negctrl = 0

    def record(ok, label):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1
            print(f"FAIL: {label}")

    # 1. Core witness: rank 3, n = 27 in [-10, 10]
    w27 = data["rank3_n27"]
    V = w27["V"]
    w0 = w27["w0"]
    n = w27["n"]
    record(len(V) == 3 and all(len(row) == 27 for row in V), "V_27 dimensions 3x27")
    max_entry = max(abs(x) for row in V for x in row)
    record(max_entry == 10 and max_entry == w27["max_abs_entry"], "V_27 max_abs_entry == 10")

    det3 = (
        V[0][0] * (V[1][1] * V[2][2] - V[1][2] * V[2][1])
        - V[0][1] * (V[1][0] * V[2][2] - V[1][2] * V[2][0])
        + V[0][2] * (V[1][0] * V[2][1] - V[1][1] * V[2][0])
    )
    record(det3 == -46 and det3 != 0, "V_27 leading 3x3 minor == -46 != 0 -> rank == 3")

    perA, F = eval_gram_bapat_sunder(V)
    record(perA > 0, "per(A_27) > 0")
    record(all(sum(F[i]) == perA for i in range(n)), "F_A27 Laplace row-sum identity exact")
    record(all(F[i][j] == F[j][i] for i in range(n) for j in range(n)), "F_A27 exact symmetry")

    q_w0 = quad_form(F, w0)
    n_w0 = sum(x * x for x in w0)
    margin_w0 = q_w0 - perA * n_w0
    record(margin_w0 > 0, "w0^T F_A w0 - per(A) w0^T w0 > 0")

    s0 = sum(w0)
    wc = [n * x - s0 for x in w0]
    record(sum(wc) == 0, "centered delay wc sums to 0")
    q_wc = quad_form(F, wc)
    n_wc = sum(x * x for x in wc)
    margin_wc = q_wc - perA * n_wc
    record(margin_wc == n * n * margin_w0, "centering margin scaling identity exact")
    record(100000 * q_wc > 100318 * perA * n_wc, "wc Rayleigh ratio strictly > 1.00318")

    # 2. Cross-check Lemma 1 against Ryser on V[:, :9] (9x9 full Ryser)
    V9 = [row[:9] for row in V]
    A9 = [[sum(V9[d][i] * V9[d][j] for d in range(3)) for j in range(9)] for i in range(9)]
    per9_fock, F9_fock = eval_gram_bapat_sunder(V9)
    per9_ryser = ryser_permanent(A9)
    record(per9_fock == per9_ryser, "Lemma 1 vs Ryser exact match on A9")
    ryser_f_ok = True
    for i in range(9):
        for j in range(9):
            sub = [[A9[r][c] for c in range(9) if c != j] for r in range(9) if r != i]
            if A9[i][j] * ryser_permanent(sub) != F9_fock[i][j]:
                ryser_f_ok = False
    record(ryser_f_ok, "All 81 entries of F_A9 match Ryser minors")

    # 3. 1-deletion minimality: 27/27 single-column deletions pass C_{123, 125} Bareiss
    del_pass = 0
    for d in range(27):
        Vd = [row[:d] + row[d + 1:] for row in V]
        pd, Fd = eval_gram_bapat_sunder(Vd)
        m = 26
        C_123_125 = [
            [125 * pd - 125 * m * Fd[i][j] + (123 * m * pd if i == j else 0) for j in range(m)]
            for i in range(m)
        ]
        ok_b, _ = bareiss_all_positive(C_123_125)
        if ok_b:
            del_pass += 1
    record(del_pass == 27, "27/27 single-column deletions below (123/125)*per(A')")

    # 4. Corollary 1: Real Hadamard-product counterexample at n=27, ranks (3, 2), B > 0
    # Construct B = N^2 * J + wc * wc^T with N = 10^35 -> strictly positive rank-2 PSD integer matrix.
    # Let D = wc * wc^T, so A o B = N^2 A + D_wc A D_wc = N^2 (A + delta * A_diag), delta = 1 / N^2.
    N_had = 10 ** 35
    N2 = N_had * N_had
    B_diag = [N2 + wc[i] * wc[i] for i in range(n)]
    B_min_entry = min(N2 + wc[i] * wc[j] for i in range(n) for j in range(n))
    record(B_min_entry > 0, "Hadamard matrix B = N^2 J + wc wc^T entrywise strictly positive")
    # Exact tail certificate comparing (per(A o B) - per(A) prod B_ii) scaled cleanly:
    # per(N^2 A + D_wc A D_wc) >= N^{2n} per(A) + N^{2n-2} (wc^T F_A wc) - Tail_A
    # where Tail_A <= (n! * 2^n * max|A|^{n} * max(wc^2)^2) * N^{2n-4}
    # and per(A) prod (N^2 + wc_i^2) <= N^{2n} per(A) + N^{2n-2} per(A)*normSq(wc) + Tail_B * N^{2n-4}.
    A27 = [[sum(V[d][i] * V[d][j] for d in range(3)) for j in range(n)] for i in range(n)]
    maxA = max(abs(x) for row in A27 for x in row)
    max_w2 = max(x * x for x in wc)
    fact27 = math.factorial(n)
    tail_A_coeff = fact27 * (1 << n) * (maxA ** n) * (max_w2 ** 2)
    # Prod_{i} (1 + wc_i^2 / N^2) - 1 - n_wc/N^2 <= (1 << n) * max_w2^2 / N^4 * N2^{...}? Wait:
    # Exact upper bound for prod_{i=0}^{26} (N^2 + u_i) - N^{2n} - N^{2n-2} sum u_i:
    # Since u_i <= max_w2 < N^2, for k >= 2 each term is binom(27, k) * max_w2^k * N^{2(27-k)} <= 2^27 * max_w2^2 * N^{2n-4}!
    tail_B_coeff = perA * (1 << n) * (max_w2 ** 2)
    record(margin_wc * N2 > tail_A_coeff + tail_B_coeff, "Exact big-int tail proves per(A o B) > per(A) prod B_ii")

    # 5. Corollary 2: 30-mode real orthogonal interferometer (27 + 3) trace/PSD check
    VVT = [[sum(V[a][k] * V[b][k] for k in range(n)) for b in range(3)] for a in range(3)]
    trVVT = sum(VVT[a][a] for a in range(3))
    record(trVVT == 2693, "tr(V V^T) == 2693")
    inv_gamma = 2 * trVVT
    M_orth = [[(inv_gamma if a == b else 0) - VVT[a][b] for b in range(3)] for a in range(3)]
    ok_orth, _ = bareiss_all_positive(M_orth)
    record(ok_orth and inv_gamma == 5386, "I_3 - gamma V V^T strictly positive definite via Bareiss")

    # 6. POSCTRL (4 families): rank-3 n=28, 30, chalmers rank-4 n=32, rank-1 uniformity & rank-2 Fock collapse
    for tag in ["rank3_n28", "rank3_n30"]:
        rec = data[tag]
        pt, Ft = eval_gram_bapat_sunder(rec["V"])
        wt = rec["w"]
        if quad_form(Ft, wt) > pt * sum(x * x for x in wt):
            posctrl += 1
        else:
            record(False, f"posctrl {tag}")

    ch = data["chalmers_rank4_n32"]
    pch, Fch = eval_gram_bapat_sunder(ch["V"])
    xch = ch["x"]
    if quad_form(Fch, xch) > pch * sum(x * x for x in xch):
        posctrl += 1
    else:
        record(False, "posctrl chalmers_rank4_n32")

    # Rank-1 uniformity POSCTRL
    v1 = [[2, -3, 5, -7, 11, -13]]
    p1, F1 = eval_gram_bapat_sunder(v1)
    if all(6 * F1[i][j] == p1 for i in range(6) for j in range(6)):
        posctrl += 1
    else:
        record(False, "posctrl rank1 uniformity")

    # Rank-2 Fock curl collapse identity POSCTRL (exact big-int check on n=7)
    r2x = [1, 2, -3, 5, -7, 11, 13]
    r2y = [-4, 1, 2, -3, 4, -5, 6]
    w_r2 = [1, -2, 3, -4, 5, -6, 3]  # sum == 0
    _, F_r2 = eval_gram_bapat_sunder([r2x, r2y])
    lhs_r2 = quad_form(F_r2, w_r2)
    # Build H_w via x H_w = sum w_i b_i Q_i
    fact7 = [math.factorial(i) for i in range(8)]
    Q_r2 = [poly_gram_coeffs([r2x, r2y], i) for i in range(7)]
    Ry = {}
    for i in range(7):
        for exp, val in Q_r2[i].items():
            Ry[exp] = Ry.get(exp, 0) + w_r2[i] * r2y[i] * val
    H_r2 = {(e0 - 1, e1): v for (e0, e1), v in Ry.items() if e0 >= 1}
    ry_deg0 = Ry.get((0, 6), 0)
    rhs_r2 = 7 * fock_dot(H_r2, H_r2, fact7)
    if ry_deg0 == 0 and lhs_r2 == rhs_r2:
        posctrl += 1
    else:
        record(False, "posctrl rank2 Fock collapse")

    # 7. NEGCTRL (4 checks): all-ones eigenvector (margin 0), broken vector, rank-2 Bareiss C_{1,1} >= 0, deletion 0
    ones27 = [1] * 27
    if quad_form(F, ones27) - perA * 27 == 0:
        negctrl += 1
    else:
        record(False, "negctrl ones27 margin == 0")

    bad_w = [(-1) ** i for i in range(27)]
    if quad_form(F, bad_w) < perA * 27:
        negctrl += 1
    else:
        record(False, "negctrl alternating vector")

    V0_del = [row[1:] for row in V]
    p0_del, F0_del = eval_gram_bapat_sunder(V0_del)
    C_1_1_del0 = [
        [p0_del - 26 * F0_del[i][j] + (26 * p0_del if i == j else 0) for j in range(26)]
        for i in range(26)
    ]
    ok_del0, _ = bareiss_all_positive(C_1_1_del0)
    if ok_del0:
        negctrl += 1
    else:
        record(False, "negctrl del0 C_{1,1}")

    _, F_r2_check = eval_gram_bapat_sunder([r2x, r2y])
    p_r2 = sum(F_r2_check[0])
    C_1_1_r2 = [
        [p_r2 - 7 * F_r2_check[i][j] + (7 * p_r2 if i == j else 0) for j in range(7)]
        for i in range(7)
    ]
    ok_r2_neg, _ = bareiss_all_positive(C_1_1_r2)
    if ok_r2_neg:
        negctrl += 1
    else:
        record(False, "negctrl rank2 C_{1,1} positive")

    print(
        f"VERIFIED_BAPAT_SUNDER_R3_27 checks={checks} fails={fails} "
        f"posctrl={posctrl} negctrl={negctrl} det3={det3} del26={del_pass}/27 trVVT={trVVT}"
    )
    sys.exit(0 if fails == 0 else 1)


if __name__ == "__main__":
    main()
