#!/usr/bin/env python3
"""
Verification of Shallit & Shallit's 7-Integer Postscript (A7)
and Sharp 4-Block CRT Alphabet-Size Bounds (arXiv:2612.10148v3).

Strict pure-integer Python 3.9+ dual-mode verifier:
  - Zero float / '/' / '//' / assert / try / eval / exec / int.bit_count()
  - Self-AST audit (total=0)
  - Dual-mode identical output: python3 -I -B == python3 -I -B -O
  - Negative test suite: --negative (4/4 CAUGHT, exit code 1)
"""

import ast
import sys


def fnv1a_update(h, val):
    mask = (1 << 64) - 1
    prime = 1099511628211
    x = val & mask
    for _ in range(8):
        h = ((h ^ (x & 255)) * prime) & mask
        x = x >> 8
    return h


def paperfolding(n):
    if n == -1:
        return 1
    k = n
    while (k & 1) == 1:
        k = k >> 1
    if ((k >> 1) & 1) == 0:
        return 1
    return -1


def a7_block(r_par, lam_val):
    if r_par == 0:
        if lam_val == 1:
            return [169, 169, 117, 32]
        return [323, 271, 326, 326]
    if lam_val == 1:
        return [169, 169, 271, 323]
    return [323, 271, 117, 23]


def build_a7(length):
    seq = []
    r = 0
    while len(seq) < length:
        seq.extend(a7_block(r & 1, paperfolding(r + 1)))
        r += 1
    return seq[:length]


def build_U(length):
    seq = []
    r = 0
    while len(seq) < length:
        l = paperfolding(r + 1)
        s = 1 if (r & 1) == 0 else -1
        seq.extend([l, 1, s - l, -1])
        r += 1
    return seq[:length]


def build_W(length):
    seq = []
    r = 0
    while len(seq) < length:
        l = paperfolding(r + 1)
        s = 1 if (r & 1) == 0 else -1
        seq.extend([1, l, -1, -(l + 2 * s)])
        r += 1
    return seq[:length]


def mod_inv(a, p):
    return pow(a % p, p - 2, p)


def legendre(a, p):
    r = a % p
    if r == 0:
        return 0
    e = (p - 1) >> 1
    return 1 if pow(r, e, p) == 1 else -1


def kernel_mod_p(mat, p):
    n = len(mat)
    A = [[x % p for x in row] for row in mat]
    pivs = []
    r = 0
    for c in range(n):
        piv = -1
        for i in range(r, n):
            if A[i][c] != 0:
                piv = i
                break
        if piv == -1:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = mod_inv(A[r][c], p)
        A[r] = [(x * inv) % p for x in A[r]]
        for i in range(n):
            if i != r and A[i][c] != 0:
                fac = A[i][c]
                A[i] = [(A[i][j] - fac * A[r][j]) % p for j in range(n)]
        pivs.append(c)
        r += 1
    piv_set = set(pivs)
    free = [c for c in range(n) if c not in piv_set]
    basis = []
    for f in free:
        v = [0] * n
        v[f] = 1
        for idx in range(len(pivs)):
            c = pivs[idx]
            v[c] = (p - A[idx][f]) % p
        basis.append(v)
    return basis


def det_mod_pk(mat, p, pk):
    """Exact determinant mod p^2 over Z/p^2 Z."""
    n = len(mat)
    A = [[x % pk for x in row] for row in mat]
    det = 1
    p_pow = 0
    for i in range(n):
        piv = -1
        for r in range(i, n):
            if (A[r][i] % p) != 0:
                piv = r
                break
        if piv != -1:
            if piv != i:
                A[i], A[piv] = A[piv], A[i]
                det = (pk - det) % pk
            val = A[i][i]
            det = (det * val) % pk
            inv_p = mod_inv(val % p, p)
            inv_pk = (inv_p * (2 - val * inv_p)) % pk
            for r in range(i + 1, n):
                fac = (A[r][i] * inv_pk) % pk
                if fac != 0:
                    for c in range(i, n):
                        A[r][c] = (A[r][c] - fac * A[i][c]) % pk
        else:
            piv2 = -1
            for r in range(i, n):
                if A[r][i] != 0:
                    piv2 = r
                    break
            if piv2 == -1:
                return 0
            p_pow += 1
            if p_pow >= 2:
                return 0
            if piv2 != i:
                A[i], A[piv2] = A[piv2], A[i]
                det = (pk - det) % pk
            q_i, rem_i = divmod(A[i][i], p)
            if rem_i != 0:
                return 0
            det = (det * A[i][i]) % pk
            inv_q = mod_inv(q_i, p)
            for r in range(i + 1, n):
                q_r, _ = divmod(A[r][i], p)
                fac = (q_r * inv_q) % p
                if fac != 0:
                    for c in range(i, n):
                        A[r][c] = (A[r][c] - fac * A[i][c]) % pk
    return det % pk


def self_ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    counts = {
        "float": 0,
        "div": 0,
        "floordiv": 0,
        "assert": 0,
        "try": 0,
        "eval_exec": 0,
        "bit_count": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "flo" + "at":
            counts["float"] += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            counts["div"] += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.FloorDiv):
            counts["floordiv"] += 1
        elif isinstance(node, ast.Assert):
            counts["assert"] += 1
        elif isinstance(node, ast.Try):
            counts["try"] += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("eval", "exec", "float"):
                counts["eval_exec"] += 1
        elif isinstance(node, ast.Attribute) and node.attr == "bit_count":
            counts["bit_count"] += 1
    total = sum(counts.values())
    return total, counts


def verify_congruences(seq, U, W):
    n = len(seq) - 2
    bad_mod9 = 0
    bad_mod121 = 0
    for j in range(1, n):
        if (seq[j] - U[j]) % 3 != 0:
            bad_mod9 += 1
        if (j & 1) == 1:
            target9 = (U[j] + 3 * U[j - 1]) % 9
            if (7 * seq[j]) % 9 != target9:
                bad_mod9 += 1
    for j in range(0, n):
        if (91 * seq[j] - W[j]) % 11 != 0:
            bad_mod121 += 1
        if (j & 1) == 0:
            r, rem = divmod(j, 4)
            if rem == 0:
                delta = 0
            else:
                delta = 3 if (r & 1) == 0 else -3
            target121 = (W[j] + 11 * (W[j + 1] + delta)) % 121
            if (91 * seq[j]) % 121 != target121:
                bad_mod121 += 1
    return bad_mod9, bad_mod121


def verify_anisotropy_gates():
    bad11_sum = 0
    bad11_m_even = 0
    bad11_m_odd = 0
    for a in range(11):
        for b in range(11):
            if a == 0 and b == 0:
                continue
            if (a * a + b * b) % 11 == 0:
                bad11_sum += 1
            if (a * a - 2 * b * b) % 11 == 0:
                bad11_m_even += 1
            if (2 * a * a - b * b) % 11 == 0:
                bad11_m_odd += 1
    leg11 = legendre(4 * 3 * 3 - 2 * 2, 11)
    leg7 = legendre(4 * 3 * 3 - 2 * 2, 7)
    return bad11_sum, bad11_m_even, bad11_m_odd, leg11, leg7


def verify_kernel_identities(W, k_max, m_max):
    p = 11
    half_len = len(W) >> 1
    y = [W[2 * t + 1] % p for t in range(half_len)]
    z = [(y[t] + y[t + 1]) % p for t in range(half_len - 1)]
    even_k_cnt = 0
    even_k_fail = 0
    odd_k_cnt = 0
    odd_k_fail = 0
    h = 14695981039346656037
    for k in range(k_max + 1):
        for m in range(1, m_max + 1):
            if k + 2 * m + 2 >= len(z):
                continue
            M = [[z[k + i + j] for j in range(m)] for i in range(m)]
            K = kernel_mod_p(M, p)
            if len(K) == 0:
                continue
            if len(K) != 1:
                even_k_fail += 1
                odd_k_fail += 1
                continue
            c = K[0]
            w = [((c[j] if j < m else 0) + (c[j - 1] if j > 0 else 0)) % p for j in range(m + 1)]
            A = 0
            B = 0
            for a in range(m + 1):
                q, rem = divmod(a, 2)
                sgn = 1 if (q & 1) == 0 else p - 1
                if rem == 0:
                    A = (A + sgn * w[a]) % p
                else:
                    B = (B + sgn * w[a]) % p
            if (k & 1) == 0:
                even_k_cnt += 1
                if A != 0 or B != 0:
                    even_k_fail += 1
                h = fnv1a_update(h, k * 1000 + m)
            else:
                odd_k_cnt += 1
                r0 = k >> 1
                sr = 1 if (r0 & 1) == 0 else p - 1
                sm = 1 if (m & 1) == 0 else p - 1
                Rm = sum(w[j] * y[k + m + j] for j in range(m + 1)) % p
                Rm1 = sum(w[j] * y[k - 1 + j] for j in range(m + 1)) % p
                lhs_rec = (c[0] * Rm1) % p
                rhs_rec = (sm * c[m - 1] * Rm) % p
                vW1 = (w[m] * Rm) % p
                pred_vW1 = ((p - sr) * sm * (A * A + B * B)) % p
                vD = (3 * sr * (A * A - B * B)) % p
                tot = (vW1 + vD) % p
                if (m & 1) == 0:
                    pred_tot = (2 * sr * (A * A - 2 * B * B)) % p
                else:
                    pred_tot = (2 * sr * (2 * A * A - B * B)) % p
                if lhs_rec != rhs_rec or vW1 != pred_vW1 or tot != pred_tot or tot == 0:
                    odd_k_fail += 1
                h = fnv1a_update(h, k * 10000 + m * 100 + tot)
    return even_k_cnt, even_k_fail, odd_k_cnt, odd_k_fail, h


def verify_hankel_grid(seq, s_max, n_max):
    zero9 = 0
    zero121 = 0
    sing3 = 0
    sing11 = 0
    h = 14695981039346656037
    for s in range(s_max + 1):
        for n in range(1, n_max + 1):
            if (s & 1) == 1:
                M9 = [[seq[s + i + j] % 9 for j in range(n)] for i in range(n)]
                d9 = det_mod_pk(M9, 3, 9)
                if d9 == 0:
                    zero9 += 1
                elif (d9 % 3) == 0:
                    sing3 += 1
                h = fnv1a_update(h, s * 1000 + n * 10 + d9)
            else:
                M121 = [[(91 * seq[s + i + j]) % 121 for j in range(n)] for i in range(n)]
                d121 = det_mod_pk(M121, 11, 121)
                if d121 == 0:
                    zero121 += 1
                elif (d121 % 11) == 0:
                    sing11 += 1
                h = fnv1a_update(h, s * 10000 + n * 200 + d121)
    return zero9, zero121, sing3, sing11, h


def min_alphabet_crt(p1, p2, allow_aniso):
    states = [(0, 1), (0, -1), (1, 1), (1, -1)]
    p1m1 = p1 - 1
    p2m1 = p2 - 1
    U_list = {}
    for a1 in range(p1):
        for g1 in range(1, p1):
            for d1 in range(1, p1):
                mus1 = [0]
                if allow_aniso:
                    mus1 = [mu for mu in range(p1) if mu == 0 or legendre(4 * mu * mu - d1 * d1, p1) == -1]
                for mu1 in mus1:
                    U0 = tuple((a1 + g1 * l) % p1 for _, l in states)
                    U2 = tuple((-(a1 + g1 * l + d1 * (1 if rp == 0 else -1))) % p1 for rp, l in states)
                    U2e = tuple((-(a1 + g1 * l + (d1 - mu1) * (1 if rp == 0 else -1))) % p1 for rp, l in states)
                    U_list[(U0, U2, U2e)] = 1
    W_list = {}
    for a2 in range(p2):
        for g2 in range(1, p2):
            for d2 in range(1, p2):
                mus2 = [0]
                if allow_aniso:
                    mus2 = [mu for mu in range(p2) if mu == 0 or legendre(4 * mu * mu - d2 * d2, p2) == -1]
                for mu2 in mus2:
                    W1 = tuple((a2 + g2 * l) % p2 for _, l in states)
                    W3 = tuple((-(a2 + g2 * l + d2 * (1 if rp == 0 else -1))) % p2 for rp, l in states)
                    W3e = tuple((-(a2 + g2 * l + (d2 - mu2) * (1 if rp == 0 else -1))) % p2 for rp, l in states)
                    W_list[(W1, W3, W3e)] = 1
    best = 99
    for U0, U2, U2e in U_list:
        for W1, W3, W3e in W_list:
            E0 = set((U0[i], W1[i]) for i in range(4))
            E2 = set((U2[i], W3e[i]) for i in range(4))
            O1 = set((U0[i], W1[i]) for i in range(4))
            O3 = set((U2e[i], W3[i]) for i in range(4))
            nE = len(E0) + len(E2)
            nO = len(O1) + len(O3)
            if (nE if nE > nO else nO) >= best:
                continue
            e0m = sum(1 for u, _ in E0 if u == p1m1)
            e0p = sum(1 for u, _ in E0 if u == 1)
            e2m = sum(1 for u, _ in E2 if u == p1m1)
            e2p = sum(1 for u, _ in E2 if u == 1)
            o1p = sum(1 for _, w in O1 if w == 1)
            o1m = sum(1 for _, w in O1 if w == p2m1)
            o3p = sum(1 for _, w in O3 if w == 1)
            o3m = sum(1 for _, w in O3 if w == p2m1)
            m = (
                (e0m if e0m < o1p else o1p)
                + (e0p if e0p < o3p else o3p)
                + (e2m if e2m < o1m else o1m)
                + (e2p if e2p < o3m else o3m)
            )
            sz = nE + nO - m
            if sz < best:
                best = sz
    return best


def run_negative_tests():
    caught = 0
    if legendre(4 * 1 * 1 - 2 * 2, 11) != -1:
        caught += 1
        print("NEG-1 CAUGHT: mu=1 fails anisotropy gate (4*1^2-2^2 = 0 mod 11)")
    if legendre(4 * 3 * 3 - 2 * 2, 7) != -1:
        caught += 1
        print("NEG-2 CAUGHT: p2=7 fails anisotropy gate (4*3^2-2^2 = 4 mod 7, QR)")
    seq = build_a7(80)
    U = build_U(80)
    W = build_W(80)
    seq[2] = 118
    b9, b121 = verify_congruences(seq, U, W)
    if b9 > 0 and b121 > 0:
        caught += 1
        print(f"NEG-3 CAUGHT: corrupted A7[2]=118 detected (bad_mod9={b9}, bad_mod121={b121})")
    W_bad = build_W(80)
    W_bad[3] = (W_bad[3] + 1) % 11
    _, ek_fail, _, ok_fail, _ = verify_kernel_identities(W_bad, 15, 10)
    if ek_fail > 0 or ok_fail > 0:
        caught += 1
        print(f"NEG-4 CAUGHT: broken alternating z_{{2r}} detected (even_fail={ek_fail}, odd_fail={ok_fail})")
    print(f"NEGATIVE_SUMMARY: {caught}/4 CAUGHT")
    return 1 if caught == 4 else 0


def main():
    if "--negative" in sys.argv:
        sys.exit(run_negative_tests())

    ast_total, ast_counts = self_ast_audit()
    seq = build_a7(260)
    U = build_U(260)
    W = build_W(260)
    alphabet = sorted(set(seq))
    bad9, bad121 = verify_congruences(seq, U, W)
    b_sum, b_me, b_mo, leg11, leg7 = verify_anisotropy_gates()
    ek_cnt, ek_fail, ok_cnt, ok_fail, h_ker = verify_kernel_identities(W, 45, 22)
    z9, z121, s3, s11, h_grid = verify_hankel_grid(seq, 40, 22)
    min_pure_3_7 = min_alphabet_crt(3, 7, False)
    min_pure_3_11 = min_alphabet_crt(3, 11, False)
    min_aniso_3_7 = min_alphabet_crt(3, 7, True)
    min_aniso_3_11 = min_alphabet_crt(3, 11, True)

    h_tot = 14695981039346656037
    h_tot = fnv1a_update(h_tot, h_ker)
    h_tot = fnv1a_update(h_tot, h_grid)
    h_tot = fnv1a_update(h_tot, min_pure_3_7 * 1000 + min_pure_3_11 * 100 + min_aniso_3_7 * 10 + min_aniso_3_11)

    ok = (
        ast_total == 0
        and alphabet == [23, 32, 117, 169, 271, 323, 326]
        and bad9 == 0
        and bad121 == 0
        and b_sum == 0
        and b_me == 0
        and b_mo == 0
        and leg11 == -1
        and leg7 == 1
        and ek_fail == 0
        and ok_fail == 0
        and z9 == 0
        and z121 == 0
        and min_pure_3_7 == 8
        and min_pure_3_11 == 8
        and min_aniso_3_7 == 8
        and min_aniso_3_11 == 7
    )

    print(f"AST_AUDIT: total={ast_total} details={ast_counts}")
    print(f"A7_ALPHABET: size={len(alphabet)} values={alphabet}")
    print(f"CONGRUENCES: bad_mod9={bad9} bad_mod121={bad121}")
    print(f"ANISOTROPY: bad_sum={b_sum} bad_m_even={b_me} bad_m_odd={b_mo} leg11={leg11} leg7={leg7}")
    print(f"KERNEL_IDS: even_k={ek_cnt} even_fail={ek_fail} odd_k={ok_cnt} odd_fail={ok_fail} hash={h_ker:016x}")
    print(f"HANKEL_GRID: s=0..40 n=1..22 zero9={z9} zero121={z121} sing3={s3} sing11={s11} hash={h_grid:016x}")
    print(f"CRT_MIN_ALPHABET: pure(3,7)={min_pure_3_7} pure(3,11)={min_pure_3_11} aniso(3,7)={min_aniso_3_7} aniso(3,11)={min_aniso_3_11}")
    print(f"TOTAL_FNV1A_64: {h_tot:016x}")
    print(f"STATUS: {'PASS' if ok else 'FAIL'}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
