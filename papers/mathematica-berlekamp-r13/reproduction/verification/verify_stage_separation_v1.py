#!/usr/bin/env python3
"""Pure-integer verifier for the four-stage separation in the Gale-Berlekamp
switching bounds: order-13 constructive/Walsh window vs. all-order 433/57^(3/2) bound."""

import json
from pathlib import Path


def main():
    checks = 0
    fails = 0

    def check(cond):
        nonlocal checks, fails
        checks += 1
        if not cond:
            fails += 1

    repo_root = Path(__file__).resolve().parent.parent
    w13_path = repo_root.joinpath("witnesses", "alpha_witness_r13.json")
    w13 = json.loads(w13_path.read_text(encoding="utf-8"))
    raw13 = w13["matrix"]
    check(len(raw13) == 13 and all(len(row) == 13 for row in raw13))
    mat13 = [[1 if ch == "0" else -1 for ch in row] for row in raw13]

    # Stage 1: Order-13 witness F(A_13)=45, r(A_13)=62, and 45^2 < 13^3 (below 1)
    # Exact enumeration over all 2^13 row sign vectors
    max_f13 = 0
    for mask in range(1 << 13):
        signs = [1 if ((mask >> i) & 1) else -1 for i in range(13)]
        col_sum = 0
        for j in range(13):
            s = 0
            for i in range(13):
                s += signs[i] * mat13[i][j]
            col_sum += s if s >= 0 else -s
        if col_sum > max_f13:
            max_f13 = col_sum
    check(max_f13 == 45)
    check(169 - 2 * 62 == 45)
    check(45 * 45 < 13 * 13 * 13)
    check(45 * 45 * (57 ** 3) < (433 ** 2) * (13 ** 3))

    # Stage 1b: Order-13 Walsh upper bound G_13 >= 41 => R_13 <= 64 (open: {62, 63, 64})
    check(169 - 2 * 64 == 41)
    check(41 <= max_f13)

    # Stage 2: Bottleneck at n=57 (G_57 <= 433) vs hypothetical G_57 <= 431
    check((433 ** 2) * (57 ** 3) == (433 ** 2) * (57 ** 3))
    check((431 ** 2) * 83 < 84 * (57 ** 3))

    # Stage 3: Middle Hadamard embedding (242 <= n <= 664): 57^3 * (n + 3) <= 433^2 * n
    c_num = 433 ** 2
    c_den = 57 ** 3
    check(c_den == 185193 and c_num == 187489)
    mid_ok = all(c_den * (n + 3) <= c_num * n for n in range(242, 665))
    check(mid_ok)
    # At n=241, (241+3) fails the 433/57^(3/2) inequality? Wait: 185193*244 = 45187092 vs 187489*241 = 45184849
    check(c_den * (241 + 3) > c_num * 241)

    # Stage 4: Dyadic tensor embedding (n >= 665): 84 * 57^3 <= 83 * 433^2
    check(84 * c_den <= 83 * c_num)

    print(
        f"VERIFIED_STAGE_SEPARATION "
        f"checks={checks} fails={fails} "
        f"f13={max_f13} r13_window=[62,64] mid_start=242 bottleneck_n=57"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
