#!/usr/bin/env python3
"""
Pure-integer verifier for odd-composite STGC orbit counts (m=3..199),
short-period vertex & eligible-arc enumeration at m=21 (3*7),
and nonsquarefree parity obstruction at m=25 (5^2).
Zero floats, zero asserts, zero divisions, zero eval/exec.
"""

from __future__ import annotations

import math


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILURE: {msg}")


def mobius(n: int) -> int:
    if n == 1:
        return 1
    p_cnt = 0
    d = 2
    temp = n
    while d * d <= temp:
        q, r = divmod(temp, d)
        if r == 0:
            temp = q
            _, r2 = divmod(temp, d)
            if r2 == 0:
                return 0
            p_cnt += 1
        d += 1
    if temp > 1:
        p_cnt += 1
    return -1 if (p_cnt & 1) == 1 else 1


def r_full_exact(m: int) -> int:
    num = 0
    for d in range(1, m + 1):
        if m % d == 0:
            q, _ = divmod(m, d)
            num += mobius(q) * (1 << (2 * (d - 1)))
    val, rem = divmod(num, m)
    require(rem == 0, f"non-integer r_full at m={m}")
    return val


def verify_extended_parity() -> tuple[int, int]:
    """Verify r_full(m) mod 4 congruence for all odd m in 3..199, plus m=21 and m=25."""
    checked = 0
    for m in range(3, 200, 2):
        rf = r_full_exact(m)
        mu_m = mobius(m)
        if mu_m == 0:
            require(rf % 4 == 0, f"nonsquarefree m={m} not divisible by 4")
        else:
            c = 1 if (m % 4 == 1) else 3
            require((rf & 1) == 1, f"squarefree m={m} not odd")
            require((-rf) % 4 == (mu_m * (-c)) % 4, f"sign mismatch at m={m}")
        checked += 1
    rf21 = r_full_exact(21)
    rf25 = r_full_exact(25)
    require(rf21 == 52357696365 and rf21 % 4 == 1, f"unexpected r_full(21)={rf21}")
    require(rf25 == 11258999068416 and rf25 % 4 == 0, f"unexpected r_full(25)={rf25}")
    return rf21, rf25


def verify_m21_short_periods() -> tuple[int, int, int]:
    """
    Exact enumeration of even-weight words in F_2^21 by rotation period d in {1, 3, 7, 21}
    and exact eligible-arc counts at each short-period vertex class.
    """
    m = 21
    # Number of even-weight words of length d is 2^(d-1) for d >= 1:
    # For odd divisor d of 21, repeating a d-bit word (21/d) times preserves weight parity!
    # Let N_exact(d) be the number of even-weight words in F_2^21 with exact period d.
    even_div = {d: 1 << (d - 1) for d in (1, 3, 7, 21)}
    n1 = even_div[1]                  # 1 (all-zero word)
    n3 = even_div[3] - n1             # 4 - 1 = 3 -> 3/3 = 1 rotation class
    n7 = even_div[7] - n1             # 64 - 1 = 63 -> 63/7 = 9 rotation classes
    n21 = even_div[21] - n1 - n3 - n7 # 1048576 - 1 - 3 - 63 = 1048509

    v1, r1 = divmod(n1, 1)
    v3, r3 = divmod(n3, 3)
    v7, r7 = divmod(n7, 7)
    v21, r21 = divmod(n21, 21)
    require(r1 == 0 and r3 == 0 and r7 == 0 and r21 == 0, "period divisibility failure at m=21")
    require((v1, v3, v7, v21) == (1, 1, 9, 49929), f"unexpected vertex counts: {(v1, v3, v7, v21)}")

    # At a middle vertex [v] of period d in {1, 3, 7}, an outer word u is eligible iff lcm(per(u), d) == 21:
    # - d=1: per(u) must be 21 -> n21 words in R^1-orbits of size 21/1 = 21 -> n21 / 21 = 49929 arcs
    # - d=3: per(u) in {7, 21} -> (n7 + n21) words in R^3-orbits of size 21/3 = 7 -> (n7 + n21) / 7 arcs
    # - d=7: per(u) in {3, 21} -> (n3 + n21) words in R^7-orbits of size 21/7 = 3 -> (n3 + n21) / 3 arcs
    arcs_1, rem1 = divmod(n21, 21)
    arcs_3, rem3 = divmod(n7 + n21, 7)
    arcs_7, rem7 = divmod(n3 + n21, 3)
    require(rem1 == 0 and rem3 == 0 and rem7 == 0, "arc orbit divisibility failure at m=21")
    require((arcs_1, arcs_3, arcs_7) == (49929, 149796, 349504), f"unexpected arcs: {(arcs_1, arcs_3, arcs_7)}")

    # Total eligible directed arcs across all vertices:
    # sum_{lcm(du, dv) == 21} n_{du} * n_{dv} / 21 == r_full(21)
    elig_pairs = (
        n1 * n21 + n21 * n1
        + n3 * (n7 + n21) + n7 * (n3 + n21)
        + n21 * (n3 + n7 + n21)
    )
    tot_orbits, rem_tot = divmod(elig_pairs, 21)
    require(rem_tot == 0 and tot_orbits == r_full_exact(21), "m=21 total eligible arc count mismatch")

    return arcs_1, arcs_3, arcs_7


def main() -> None:
    rf21, rf25 = verify_extended_parity()
    a1, a3, a7 = verify_m21_short_periods()
    print(
        f"STGC_M21_PARITY_VERIFIED: odd_m=3..199(99/99) m21_rfull={rf21} "
        f"m21_short_verts=(1,1,9) m21_arcs=({a1},{a3},{a7}) m25_rfull={rf25} PASS"
    )


if __name__ == "__main__":
    main()
