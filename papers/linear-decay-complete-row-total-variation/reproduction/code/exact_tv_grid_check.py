#!/usr/bin/env python3
"""
IEEE-754 double-precision complete-row total-variation distance computation on
the noisy two-dimensional directed triangular grid for the implication gate
x => y, with identity one-parent boundary vertices (model of Fritschek and
Schaefer, arXiv:2612.34641v1; abstract-level reference), for depths k = 1..11.

Uses IEEE-754 double-precision NumPy arrays for probability evolution on
finite rows of width k + 1 <= 12 (tolerance 1e-12 against the shipped CSV). (For exact arbitrary-precision rational
certification at k = 0..6, see verify_implication_linear_decay_exact.py.)

Read-only script: does not write any files. When passed a CSV path as argv[1],
compares computed values read-only against the shipped data/exact_tv_table.csv.
"""
import csv
import math
import sys
import numpy as np


def step(P, k, d):
    n = k + 1
    Q = np.zeros(1 << n, dtype=np.float64)
    states = np.arange(1 << k)
    bits = (states[:, None] >> np.arange(k)) & 1
    p1 = np.zeros((1 << k, n), dtype=np.float64)
    noisy = lambda a: a * (1.0 - d) + (1.0 - a) * d
    p1[:, 0] = noisy(bits[:, 0])
    p1[:, n - 1] = noisy(bits[:, k - 1])
    for j in range(1, n - 1):
        a = noisy(bits[:, j - 1])
        b = noisy(bits[:, j])
        p1[:, j] = 1.0 - a * (1.0 - b)
    out = np.arange(1 << n)
    ob = (out[:, None] >> np.arange(n)) & 1
    for s in range(1 << k):
        if P[s] == 0.0:
            continue
        pr = np.prod(np.where(ob == 1, p1[s], 1.0 - p1[s]), axis=1)
        Q += P[s] * pr
    return Q


def main():
    deltas = (0.02, 0.05, 0.1, 0.2, 0.3, 0.45)
    violations = 0
    rows = []
    summary = []
    for d in deltas:
        P0 = np.array([1.0, 0.0], dtype=np.float64)
        P1 = np.array([0.0, 1.0], dtype=np.float64)
        C = (8.0 + 4.0 * d + 2.0 * d * d) / (3.0 * (d ** 3) * ((1.0 - d) ** 4))
        tv_list = []
        for k in range(1, 12):
            P0 = step(P0, k, d)
            P1 = step(P1, k, d)
            tv = 0.5 * float(np.abs(P0 - P1).sum())
            lb = (1.0 - 2.0 * d) ** k
            ub = C * ((1.0 - d) ** k)
            if tv < lb - 1e-12:
                violations += 1
            if tv > ub + 1e-12:
                violations += 1
            tv_list.append(tv)
            rows.append((f"{d:.2f}", str(k), f"{tv:.12e}", f"{lb:.12e}", f"{ub:.12e}", f"{-math.log(tv) / k:.8f}"))
        rate = -math.log(tv_list[-1] / tv_list[-2])
        summary.append((d, C, tv_list[0], tv_list[4], tv_list[-1], rate, rate / d))

    if len(sys.argv) >= 2:
        ref_csv = sys.argv[1]
        mismatches = 0
        with open(ref_csv, "r", newline="") as f:
            reader = list(csv.reader(f))
        data_rows = reader[1:]
        if len(data_rows) != len(rows):
            sys.stderr.write(f"FAIL: row count mismatch {len(data_rows)} vs {len(rows)}\n")
            sys.exit(1)
        for i, (exp, got) in enumerate(zip(data_rows, rows)):
            if tuple(exp) != got:
                sys.stderr.write(f"FAIL: row {i} mismatch: {exp} vs {got}\n")
                mismatches += 1
        if mismatches > 0:
            sys.exit(1)
        print(f"CSV_COMPARE_OK={len(rows)}/{len(rows)}")

    print(f"violations={violations}")
    for d, C, t1, t5, t11, rate, ratio in summary:
        print(f"delta={d:.2f} C={C:.4e} TV1={t1:.6f} TV5={t5:.6f} TV11={t11:.6f} rate11={rate:.4f} rate11/delta={ratio:.3f}")


if __name__ == "__main__":
    main()
