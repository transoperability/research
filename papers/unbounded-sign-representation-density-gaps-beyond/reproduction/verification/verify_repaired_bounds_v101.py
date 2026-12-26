#!/usr/bin/env python3
"""Exact integer-arithmetic verifier for the repaired v1.0.1 closed-form bounds.

Scope: checks the arithmetic identities and explicit margin bounds assuming
the repaired block-splitting lower-bound recurrences in Sections 4 and 5:
  - M_{k,s}: u = 17k-7+s, v >= 18k-8+s, gap >= k-1 (both conventions)
  - M_3^r:   2n+3 = 17*3^r, 4u = 35*5^r+1, v >= 9*5^r+1, gap >= (5^r+3)/4
             (strict for r >= 0; non-strict for r >= 1; r = 0 is strict only)
  - L_2^r:   n = 8*2^r-1, 2u = 17*3^r+1, uncond v >= (17*3^r+3)/2 (gap >= 1,
             strict for r >= 0; non-strict for r >= 1; r = 0 is strict only),
             cond strict v >= 9*3^r+1 (gap >= (3^r+1)/2)
Does NOT verify the block-splitting proof itself or the minimality of d(f)=9,
d_in(f)=10. Pure integer arithmetic, stdlib only.
"""
import sys


def check_mks(neg: int) -> None:
    count = 0
    for k in range(2, 201):
        for s in range(0, 8):
            u = 17 * k - 7 + s
            v = 18 * k - 8 + s
            gap = v - u
            expected_gap = k - 1
            if neg == 1 and k == 2 and s == 0:
                gap = 0
            if gap != expected_gap or gap < 1:
                sys.stderr.write(f"FAIL: M_{{{k},{s}}} gap mismatch ({gap} vs {expected_gap})\n")
                sys.exit(1)
            # Explicit w(z) >= 2 lower margin from Theorem 4
            margin_w2 = 194 * k + 88 * k * s + 5929 + 4256 * s
            if margin_w2 < 1:
                sys.stderr.write(f"FAIL: M_{{{k},{s}}} w>=2 margin < 1\n")
                sys.exit(1)
            count += 1
    print(f"REPAIRED_MKS: PASS count={count} k2_s0_u=27 k2_s0_v=28 gap_k2=1")


def check_m3r(neg: int) -> None:
    n, u, v = 7, 9, 10
    for r in range(0, 13):
        if 2 * n + 3 != 17 * (3 ** r):
            sys.stderr.write(f"FAIL: M_3^{r} n mismatch\n")
            sys.exit(1)
        if 4 * u != 35 * (5 ** r) + 1:
            sys.stderr.write(f"FAIL: M_3^{r} u mismatch\n")
            sys.exit(1)
        if v != 9 * (5 ** r) + 1:
            sys.stderr.write(f"FAIL: M_3^{r} v mismatch\n")
            sys.exit(1)
        gap = v - u
        if neg == 2 and r == 5:
            gap += 1
        if 4 * gap != (5 ** r) + 3:
            sys.stderr.write(f"FAIL: M_3^{r} gap closed form mismatch\n")
            sys.exit(1)
        if r == 5:
            r5_v, r5_gap = v, gap
        n = 3 * n + 3
        u = 5 * u - 1
        v = 5 * v - 4
    print(f"REPAIRED_M3R: PASS r_levels=13 M3_r5_v={r5_v} M3_r5_gap={r5_gap}")


def check_l2r(neg: int) -> None:
    n, u, w_uncond, w_cond = 7, 9, 9, 9
    for r in range(0, 13):
        if n != 8 * (2 ** r) - 1:
            sys.stderr.write(f"FAIL: L_2^{r} n mismatch\n")
            sys.exit(1)
        if 2 * u != 17 * (3 ** r) + 1:
            sys.stderr.write(f"FAIL: L_2^{r} u mismatch\n")
            sys.exit(1)
        v_uncond = w_uncond + 1
        if 2 * v_uncond != 17 * (3 ** r) + 3:
            sys.stderr.write(f"FAIL: L_2^{r} uncond v mismatch\n")
            sys.exit(1)
        if neg == 3 and r == 5:
            v_uncond = u
        if v_uncond - u != 1:
            sys.stderr.write(f"FAIL: L_2^{r} uncond gap != 1\n")
            sys.exit(1)
        v_cond = w_cond + 1
        if v_cond != 9 * (3 ** r) + 1:
            sys.stderr.write(f"FAIL: L_2^{r} cond v mismatch\n")
            sys.exit(1)
        if 2 * (v_cond - u) != (3 ** r) + 1:
            sys.stderr.write(f"FAIL: L_2^{r} cond gap mismatch\n")
            sys.exit(1)
        if r == 5:
            r5_uncond_gap = v_uncond - u
            r5_cond_gap = v_cond - u
        n = 2 * n + 1
        u = 3 * u - 1
        w_uncond = 3 * w_uncond - 1
        w_cond = 3 * w_cond
    print(f"REPAIRED_L2R: PASS r_levels=13 L2_r5_uncond_gap={r5_uncond_gap} L2_r5_cond_gap={r5_cond_gap}")


def main() -> None:
    neg = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg = int(sys.argv[2])
        if neg not in (1, 2, 3):
            sys.stderr.write("Usage: verify_repaired_bounds_v101.py [--negative 1|2|3]\n")
            sys.exit(2)
    elif len(sys.argv) != 1:
        sys.stderr.write("Usage: verify_repaired_bounds_v101.py [--negative 1|2|3]\n")
        sys.exit(2)

    check_mks(neg)
    check_m3r(neg)
    check_l2r(neg)
    print("REPAIRED_R0_LABEL=strict_only")
    print("REPAIRED_V101_ALL_PASS")


if __name__ == "__main__":
    main()
