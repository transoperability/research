"""Independent pure-Python witness tabulator and F_2 verifier for VITA_XOR_BN_LOOPLESS_4T_ALL_K.

Standard library only, 0 float, 0 assert (safe under python3 -I -B -O).
Generates witnesses/v10_all_288_witnesses.txt and independently verifies every
tabulated connection set S_{n,k} by direct F_2 matrix Krylov rank and direct
F_2 linear solve for P in F_2[A] (without using the generator's algebra).
"""

import os
import sys


def fail(msg):
    sys.stderr.write("INDEPENDENT_CHECK_FAIL: " + msg + "\n")
    sys.exit(1)


def generate_connection_set(t, k):
    """Explicit construction rule for loopless k-regular circulant on n = 4t nodes."""
    n = 4 * t
    if k == n - 2:
        # Boundary degree k = 4t - 2: A = J + I + P (all shifts except 0 and 1)
        return [s for s in range(2, n)], "boundary_4tm2"
    if k % 2 == 1:
        num_pairs = (k - 1) // 2
        shifts = [1]
        mode = "odd"
    else:
        num_pairs = (k - 2) // 2
        shifts = [1, 2 * t]
        mode = "even"
    # Fill even half-period pairs {2j, 2t + 2j} for j = 1..t-1 first,
    # then odd half-period pairs {2j + 1, 2t + 2j + 1} for j = 1..t-1.
    e_count = min(num_pairs, t - 1)
    o_count = num_pairs - e_count
    for j in range(1, e_count + 1):
        shifts.append(2 * j)
        shifts.append(2 * t + 2 * j)
    for j in range(1, o_count + 1):
        shifts.append(2 * j + 1)
        shifts.append(2 * t + 2 * j + 1)
    shifts.sort()
    return shifts, mode


def build_circulant_columns(n, shifts):
    """Build n x n adjacency matrix columns (each col is an n-bit int) from shifts."""
    # Row i has 1s at (i + s) % n, so column j has 1s at (j - s) % n.
    # For Krylov span of A^r e_0, we need A * v using rows:
    rows = []
    for i in range(n):
        m = 0
        for s in shifts:
            m |= 1 << ((i + s) % n)
        rows.append(m)
    return rows


def check_loopless_regular_direct(n, rows, k):
    col_deg = [0] * n
    for i in range(n):
        r = rows[i]
        if (r >> i) & 1:
            return False
        if bin(r).count("1") != k:
            return False
        for j in range(n):
            if (r >> j) & 1:
                col_deg[j] += 1
    return all(d == k for d in col_deg)


def apply_matrix_f2(rows, vec):
    out = 0
    for i, r in enumerate(rows):
        if bin(r & vec).count("1") & 1:
            out |= 1 << i
    return out


def solve_f2_krylov_and_shift(n, rows):
    """Independently compute Krylov rank from e_0 AND solve sum c_r (A^r e_0) = P e_0."""
    # Because A and P are circulants, sum c_r A^r = P iff sum c_r (A^r e_0) = P e_0 = e_{n-1}.
    # Wait: (P e_0)_i = P_{i,0} = 1 iff (i + 1) % n == 0 iff i == n - 1.
    target = 1 << (n - 1)
    basis_vec = {}
    basis_comb = {}
    v = 1  # e_0
    rank = 0
    for r in range(n):
        x = v
        comb = 1 << r
        while x:
            h = x.bit_length() - 1
            if h in basis_vec:
                x ^= basis_vec[h]
                comb ^= basis_comb[h]
            else:
                basis_vec[h] = x
                basis_comb[h] = comb
                rank += 1
                break
        v = apply_matrix_f2(rows, v)
    # Solve for target in the Krylov basis
    rem = target
    sol_mask = 0
    while rem:
        h = rem.bit_length() - 1
        if h not in basis_vec:
            return rank, None
        rem ^= basis_vec[h]
        sol_mask ^= basis_comb[h]
    # Directly verify sum_{r in sol_mask} A^r e_0 == target
    check_v = 0
    cur = 1
    for r in range(n):
        if (sol_mask >> r) & 1:
            check_v ^= cur
        cur = apply_matrix_f2(rows, cur)
    if check_v != target:
        return rank, None
    return rank, sol_mask


def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    wit_path = os.path.join(base_dir, "witnesses", "v10_all_288_witnesses.txt")

    # Step 1: Tabulate all 288 pairs (t=1..12, 1<=k<=4t-2) and 7 large-order pairs
    lines = [
        "# Complete witness table for VITA_XOR_BN_LOOPLESS_4T_ALL_K",
        "# Format: n k mode | S_{n,k} (shifts in Z_n) | f_{n,k} exponents (P = sum_{r} A^r over F_2)",
        "# Construction rule (n=4t, 1<=k<=4t-3): base shifts {1} (odd k) or {1, 2t} (even k),",
        "#   plus e = min(p, t-1) even half-period pairs {2j, 2t+2j} (j=1..e) and",
        "#   o = p - e odd half-period pairs {2j+1, 2t+2j+1} (j=1..o), where p = floor((k-1)/2).",
        "# Boundary (k=4t-2): A = J + I + P, S_{n,4t-2} = {2, 3, ..., n-1}.",
    ]

    entries = []
    for t in range(1, 13):
        n = 4 * t
        for k in range(1, n - 1):
            shifts, mode = generate_connection_set(t, k)
            entries.append((n, k, mode, shifts))

    # Step 2: Independently verify EVERY entry from its shift list and record f_{n,k}
    verified_288 = 0
    for n, k, mode, shifts in entries:
        rows = build_circulant_columns(n, shifts)
        if not check_loopless_regular_direct(n, rows, k):
            fail(f"regularity/loopless failed at n={n}, k={k}")
        rk, sol_mask = solve_f2_krylov_and_shift(n, rows)
        if rk != n or sol_mask is None:
            fail(f"Krylov/shift solve failed at n={n}, k={k}: rank={rk}")
        exps = [r for r in range(n) if (sol_mask >> r) & 1]
        s_str = ",".join(str(x) for x in shifts)
        f_str = ",".join(str(x) for x in exps)
        lines.append(f"{n} {k} {mode} | {s_str} | {f_str}")
        verified_288 += 1

    # Step 3: Append the 7 large-order pairs explicitly and verify shift-level properties
    large_pairs = [(100, 6), (100, 51), (100, 98), (200, 6), (200, 198), (400, 6), (400, 398)]
    lines.append("# Seven large-order spot-check pairs (n > 48):")
    large_ok = 0
    for n, k in large_pairs:
        t = n // 4
        shifts, mode = generate_connection_set(t, k)
        if 0 in shifts or len(shifts) != k or len(set(shifts)) != k:
            fail(f"large shift check failed at n={n}, k={k}")
        s_str = ",".join(str(x) for x in shifts)
        lines.append(f"LARGE {n} {k} {mode} | {s_str}")
        large_ok += 1

    with open(wit_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")

    # Step 4: Re-read witness table from disk and verify parse integrity
    reread = 0
    with open(wit_path, "r", encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#") or line.startswith("LARGE") or not line.strip():
                continue
            head, s_part, f_part = [p.strip() for p in line.split("|")]
            n_s, k_s, _ = head.split()
            n_v, k_v = int(n_s), int(k_s)
            sh = [int(x) for x in s_part.split(",")]
            if len(sh) != k_v or 0 in sh:
                fail(f"reread mismatch at n={n_v}, k={k_v}")
            reread += 1

    # Step 5: Independent J + I verification for t = 1..6
    ji_ok = 0
    for t in range(1, 7):
        n = 4 * t
        shifts = list(range(1, n))
        rows = build_circulant_columns(n, shifts)
        if not check_loopless_regular_direct(n, rows, n - 1):
            fail(f"J+I regularity fail at n={n}")
        rk, sol_mask = solve_f2_krylov_and_shift(n, rows)
        if rk != 2 or sol_mask is not None:
            fail(f"J+I rank/shift check fail at n={n}: rk={rk}")
        ji_ok += 1

    # Step 6: Three independent negative controls
    neg = 0
    # NC1: Adding self-loop 0 to (8, 5) fails loopless check
    sh_nc1 = [0, 1, 2, 6, 3]
    if not check_loopless_regular_direct(8, build_circulant_columns(8, sh_nc1), 5):
        neg += 1
    else:
        fail("NC1 failed")
    # NC2: Breaking half-period pairing at (12, 6) drops Krylov rank below 12
    rk_nc2, sol_nc2 = solve_f2_krylov_and_shift(12, build_circulant_columns(12, [1, 2, 4, 6, 9, 10]))
    if rk_nc2 < 12 and sol_nc2 is None:
        neg += 1
    else:
        fail("NC2 failed")
    # NC3: J + I at n = 12 has Krylov rank 2 < 12 and P not in F_2[J+I]
    rk_nc3, sol_nc3 = solve_f2_krylov_and_shift(12, build_circulant_columns(12, list(range(1, 12))))
    if rk_nc3 == 2 and sol_nc3 is None:
        neg += 1
    else:
        fail("NC3 failed")

    print(
        "INDEPENDENT_CHECK_V10_PASS "
        f"verified_288={verified_288}/288 "
        f"reread={reread}/288 "
        f"large_7={large_ok}/7 "
        f"ji_t1_6={ji_ok}/6 "
        f"negctrl={neg}/3"
    )


if __name__ == "__main__":
    main()
