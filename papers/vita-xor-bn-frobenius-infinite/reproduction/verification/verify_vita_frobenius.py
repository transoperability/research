#!/usr/bin/env python3
"""Standalone exact F2 verifier for XOR_BN_FROBENIUS_INFINITE."""
import argparse, json, pathlib

def rank_f2(cols):
    basis = {}
    for x in cols:
        while x:
            b = (x & -x).bit_length() - 1
            if b in basis:
                x ^= basis[b]
            else:
                basis[b] = x
                break
    return len(basis)

def verify_rows_controllable_k_regular(rows, n, k, driver=0):
    assert len(rows) == n
    for i in range(n):
        assert rows[i].bit_count() == k, f"row {i} weight != {k} at n={n}"
    for j in range(n):
        cw = sum((rows[i] >> j) & 1 for i in range(n))
        assert cw == k, f"col {j} weight != {k} at n={n}"
    v = 1 << driver
    cols = []
    for _ in range(n):
        cols.append(v)
        w = 0
        for i in range(n):
            if (rows[i] & v).bit_count() & 1:
                w |= (1 << i)
        v = w
    assert rank_f2(cols) == n, f"not 1-controllable at n={n}, k={k}"

def verify_all():
    w = json.loads(pathlib.Path("witnesses/vita_frobenius_witnesses.json").read_text())
    # 1. Verify ALL even k in [4..14] and ALL 4|n >= 2k up to n=64 explicitly via exact F2 matrix Krylov rank
    cnt_even = 0
    for k in range(4, 15, 2):
        m = k // 2
        for n in range(max(8, 2 * k), 65, 4):
            r = n // 2
            sh = [0, 1, 2, r + 2] + [x for j in range(1, m - 1) for x in (2 * j + 2, r + 2 * j + 2)]
            assert len(set(s % n for s in sh)) == k
            rows = [sum(1 << ((i + s) % n) for s in sh) for i in range(n)]
            verify_rows_controllable_k_regular(rows, n, k, 0)
            cnt_even += 1
    assert cnt_even == w["even_k_4_to_14_all_4t_count"]

    # 2. Verify k=5 for ALL consecutive n in [6..60]
    entries = w["k5_consecutive_n6_to_60"]
    assert [e["n"] for e in entries] == list(range(6, 61))
    for e in entries:
        n = e["n"]
        if "shifts" in e:
            sh = e["shifts"]
            assert len(set(s % n for s in sh)) == 5
            rows = [sum(1 << ((i + s) % n) for s in sh) for i in range(n)]
        else:
            rows = e["row_masks"]
        verify_rows_controllable_k_regular(rows, n, 5, 0)
    print(f"XOR_BN_FROBENIUS_PASS even_k_cases={cnt_even} k5_n6_60_verified=55")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    verify_all()
