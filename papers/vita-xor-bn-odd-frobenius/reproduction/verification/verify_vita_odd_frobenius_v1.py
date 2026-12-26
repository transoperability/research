#!/usr/bin/env python3
"""
Standalone (-I -B -O safe) verifier for XOR_BN_ODD_FROBENIUS:
Reads witnesses/vita_odd_frobenius_witnesses.json and verifies all cases over F_2.
"""
import itertools
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def circulant_krylov_rank(n, shifts):
    mask_all = (1 << n) - 1

    def apply(v):
        res = 0
        for d in shifts:
            d %= n
            res ^= ((v >> d) | ((v << (n - d)) & mask_all)) if d else v
        return res

    basis = {}
    cur = 1
    for _ in range(n):
        x = cur
        while x:
            lsb = x & -x
            if lsb in basis:
                x ^= basis[lsb]
            else:
                basis[lsb] = x
                break
        if len(basis) == n:
            return n
        cur = apply(cur)
    return len(basis)


def matrix_krylov_rank(n, rows_bits, b_mask=1):
    basis = {}
    cur = b_mask
    for _ in range(n):
        x = cur
        while x:
            lsb = x & -x
            if lsb in basis:
                x ^= basis[lsb]
            else:
                basis[lsb] = x
                break
        if len(basis) == n:
            return n
        nxt = 0
        for i in range(n):
            if bin(rows_bits[i] & cur).count("1") & 1:
                nxt |= 1 << i
        cur = nxt
    return len(basis)


def check_kk_weights(n, rows, k):
    col_w = [0] * n
    for i in range(n):
        if bin(rows[i]).count("1") != k:
            raise AssertionError(f"row {i} weight != {k}")
        for j in range(n):
            if (rows[i] >> j) & 1:
                col_w[j] += 1
    if not all(w == k for w in col_w):
        raise AssertionError("col weight mismatch")


def poly_gcd(a, b):
    while b:
        da = a.bit_length() - 1
        db = b.bit_length() - 1
        while da >= db and a:
            a ^= b << (da - db)
            da = a.bit_length() - 1
        a, b = b, a
    return a


def main():
    W = json.loads((ROOT / "witnesses" / "vita_odd_frobenius_witnesses.json").read_text())

    # 1. THM A
    cnt_a = 0
    for k in W["thm_a_odd_k_4divn"]["k_values"]:
        m = (k - 1) // 2
        for n in range(max(4, 2 * k - 2), W["thm_a_odd_k_4divn"]["n_max"] + 4, 4):
            t = n // 4
            r = 2 * t
            sh = [1, 0, r] + [2 * j for j in range(1, m)] + [r + 2 * j for j in range(1, m)]
            if len(set(x % n for x in sh)) != k or circulant_krylov_rank(n, sh) != n:
                raise AssertionError(f"THM A fail k={k} n={n}")
            cnt_a += 1
    if cnt_a != W["thm_a_odd_k_4divn"]["expected_cases"]:
        raise AssertionError("THM A count mismatch")

    # 2. THM B cyclotomic polynomials and 6|n instances
    for spec in W["thm_b_cyclotomic_6divn"]["failure_polynomials"].values():
        poly = 0
        for deg in spec["poly_degree_shifts"]:
            poly ^= 1 << deg
        prim = []
        for r in range(3, 180, 2):
            if poly_gcd(poly, (1 << r) ^ 1) != 1 and not any(r % p == 0 for p in prim):
                prim.append(r)
        if prim != spec["minimal_odd_divisors"]:
            raise AssertionError(f"cyclotomic mismatch: {prim}")
    cnt_b = 0
    for r in W["thm_b_cyclotomic_6divn"]["six_div_n_tested_r"]:
        n = 2 * r
        s = 2 if (r % 5 != 0) else (r - 1 if (r % 7 != 0) else 8)
        sh = [0, 1, r, (2 * s) % n, (r + 2 * s) % n]
        if len(set(sh)) != 5 or circulant_krylov_rank(n, sh) != n:
            raise AssertionError(f"THM B fail n={n}")
        cnt_b += 1

    # 3. THM C (k=6, n == 2 mod 4)
    if [r for r in range(3, 40, 2) if poly_gcd((1 << 3) ^ 2 ^ 1, (1 << r) ^ 1) != 1] != [7, 21, 35]:
        raise AssertionError("k=6 s=0 divisor check failed")
    if [r for r in range(3, 100, 2) if poly_gcd((1 << 5) ^ (1 << 3) ^ 1, (1 << r) ^ 1) != 1] != [31, 93]:
        raise AssertionError("k=6 s=1 divisor check failed")
    cnt_c = 0
    r0, r1 = W["thm_c_even_k6_2mod4"]["r_range"]
    for r in range(r0, r1 + 1, 2):
        n = 2 * r
        s = 0 if (r % 7 != 0) else 1
        sh = [0, 1, (2 * (1 + s)) % n, (r + 2 * (1 + s)) % n, (2 * (2 + s)) % n, (r + 2 * (2 + s)) % n]
        if len(set(sh)) != 6 or circulant_krylov_rank(n, sh) != n:
            raise AssertionError(f"THM C fail n={n}")
        cnt_c += 1
    if cnt_c != W["thm_c_even_k6_2mod4"]["expected_dims"]:
        raise AssertionError("THM C count mismatch")

    # 4. Exhaustive weight-5 circulant impossibility at n=7, 15
    for row in W["circulant_impossibility"]:
        n_c = row["n"]
        tot = 0
        ctrl = 0
        for comb in itertools.combinations(range(1, n_c), row["k"] - 1):
            tot += 1
            if circulant_krylov_rank(n_c, (0,) + comb) == n_c:
                ctrl += 1
        if tot != row["total_circulants"] or ctrl != row["controllable"]:
            raise AssertionError(f"circulant exhaust mismatch at n={n_c}")

    # 5. Deterministic 1-matching splits for odd n
    c1 = 0
    for n in range(13, 142, 4):
        n1 = n - 1
        r = n1 // 2
        rows = [sum(1 << ((i + d) % n1) for d in (0, 1, r, 2, r + 2)) for i in range(n1)]
        C = [1, 3, 2, (r + 5) % n1, (r + 4) % n1]
        nr = list(rows) + [sum(1 << c for c in C)]
        for ri, ci in zip(range(5), C):
            nr[ri] ^= 1 << ci
            nr[ri] |= 1 << n1
        check_kk_weights(n, nr, 5)
        if matrix_krylov_rank(n, nr, 1) != n:
            raise AssertionError(f"4t+1 fail n={n}")
        c1 += 1
    c2 = 0
    for n in range(11, 104, 4):
        n1 = n - 1
        r = n1 // 2
        if r % 3 != 0:
            s = 1
            perm = ("r", "0", "r2", "1", "2")
            bm = 1
        elif r % 5 != 0:
            s = 2
            perm = ("1", "2", "0", "r", "r2")
            bm = 1 << (n - 1)
        else:
            s = 3
            perm = ("1", "2", "0", "r", "r2")
            bm = 1 << (n - 1)
        tok = {"0": 0, "1": 1, "r": r, "2": (2 * s) % n1, "r2": (r + 2 * s) % n1}
        rows = [sum(1 << ((i + d) % n1) for d in tok.values()) for i in range(n1)]
        C = [(ri + tok[t_]) % n1 for ri, t_ in zip(range(5), perm)]
        nr = list(rows) + [sum(1 << c for c in C)]
        for ri, ci in zip(range(5), C):
            nr[ri] ^= 1 << ci
            nr[ri] |= 1 << n1
        check_kk_weights(n, nr, 5)
        if matrix_krylov_rank(n, nr, bm) != n:
            raise AssertionError(f"4t+3 fail n={n}")
        c2 += 1
    c3 = 0
    perm7 = ("r4", "1", "4", "r2", "0", "2", "r")
    for n in range(17, 62, 4):
        n1 = n - 1
        r = n1 // 2
        tok7 = {"0": 0, "1": 1, "r": r, "2": 2, "r2": r + 2, "4": 4, "r4": r + 4}
        rows = [sum(1 << ((i + d) % n1) for d in tok7.values()) for i in range(n1)]
        C = [(ri + tok7[t_]) % n1 for ri, t_ in zip(range(7), perm7)]
        nr = list(rows) + [sum(1 << c for c in C)]
        for ri, ci in zip(range(7), C):
            nr[ri] ^= 1 << ci
            nr[ri] |= 1 << n1
        check_kk_weights(n, nr, 7)
        if matrix_krylov_rank(n, nr, 1) != n:
            raise AssertionError(f"k=7 4t+1 fail n={n}")
        c3 += 1

    print(
        f"ODD_FROBENIUS_VERIFIED thmA={cnt_a} thmB_6divn={cnt_b} "
        f"thmC_k6={cnt_c} nocirc_7_15=True splits={c1}+{c2}+{c3}"
    )


if __name__ == "__main__":
    main()
