"""Certifies the n_0(k) table and non-path gaps n - 6 in Open Questions (1) for 2 <= k <= 25.

Uses min_lower, exact_gap, and path_weights from verification/verify_hta_dk21.py.
CLI:    no args     -> full verification (exit 0 on PASS)
        --negative  -> mutates n_0(14) from 30 to 31 (exit 1)
        unknown arg -> exit 2
Standard library only; integers only; no files are read or written.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_hta_dk21 import min_lower, exact_gap, path_weights


def need(cond, msg):
    if not cond:
        raise SystemExit("FAIL " + msg)


def L(n, k):
    return sum(path_weights(n)[:k])


TABLE = {
    14: 30,
    15: 33,
    16: 38,
    17: 41,
    18: 46,
    19: 51,
    20: 56,
    21: 61,
    22: 68,
    23: 73,
    24: 80,
    25: 85,
}


def main():
    neg = False
    if len(sys.argv) == 1:
        pass
    elif len(sys.argv) == 2 and sys.argv[1] == "--negative":
        neg = True
    else:
        arg = sys.argv[1] if len(sys.argv) > 1 else ""
        print(f"UNKNOWN_ARG={arg}", file=sys.stderr)
        raise SystemExit(2)

    for k in range(2, 14):
        need(min_lower(2 * k, k) == L(2 * k, k), f"min_lower({2 * k}, {k})")
        need(min_lower(2 * k + 1, k) == L(2 * k + 1, k), f"min_lower({2 * k + 1}, {k})")

    for k, n0 in TABLE.items():
        if neg and k == 14:
            n0 = n0 + 1
        need(min_lower(n0 - 1, k) < L(n0 - 1, k), f"sharpness({n0 - 1}, {k})")
        need(min_lower(n0, k) == L(n0, k), f"min_lower({n0}, {k})")
        need(min_lower(n0 + 1, k) == L(n0 + 1, k), f"min_lower({n0 + 1}, {k})")
        for n in range(2 * k, n0):
            path_val, best_nonpath = exact_gap(n, k)
            need(path_val - best_nonpath == n - 6, f"gap({k}, {n}): {path_val - best_nonpath} != {n - 6}")

    print("N0_TABLE_PASS k=2..25", flush=True)


if __name__ == "__main__":
    main()
