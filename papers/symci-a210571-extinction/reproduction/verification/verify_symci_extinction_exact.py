#!/usr/bin/env python3
"""Independent Zero-Float Verifier for Exact 2/3-Residue Extinction &
Quadratic Adjacent-Collision Infinite Families in OEIS A210571 (Symmetric 1-CI Boolean Functions).

Replay command:
  /usr/bin/python3 -I -B -O verification/verify_symci_extinction_exact.py

Pure Python 3.9 stdlib, zero float, zero assert, 3 callable NEGCTRLs.
"""
from collections import Counter
import math
import time


def require(cond, msg):
    if not cond:
        raise RuntimeError("SYMCI_EXTINCTION_FAIL: " + msg)


def c_weight(n, i):
    """Exact 1-CI Walsh coefficient c_i = C(n-1, i) - C(n-1, i-1)."""
    if i == 0:
        return 1
    return math.comb(n - 1, i) - math.comb(n - 1, i - 1)


def is_1ci_symmetric(n, b_vec):
    """Check 1st-order correlation immunity: sum_{i=0}^n b_i * c_i == 0."""
    require(len(b_vec) == n + 1, "b_vec length must be n+1")
    total = 0
    for i in range(n + 1):
        c_i = math.comb(n - 1, i) - (math.comb(n - 1, i - 1) if i > 0 else 0)
        total += b_vec[i] * c_i
    return total == 0


def is_mirror(n, b_vec):
    return all(b_vec[i] == b_vec[n - i] for i in range(n + 1))


def verify_odd_parity_family(max_n=101):
    """Theorem 1A: For every odd n >= 3, b_i = i mod 2 is 1-CI and strictly non-mirror."""
    count = 0
    for n in range(3, max_n + 1, 2):
        b = [i & 1 for i in range(n + 1)]
        require(is_1ci_symmetric(n, b), f"Odd parity failed 1-CI at n={n}")
        require(not is_mirror(n, b), f"Odd parity unexpectedly mirror at n={n}")
        count += 1
    return count


def verify_multiple_of_3_telescoping(max_m=30):
    """Theorem 1B: For every m >= 1 (n = 3m), sum_{i=0}^{m-1} c_i - c_m == 0,
    yielding >= 2^(t+1) explicit non-mirror 1-CI functions for every n = 6t."""
    count = 0
    for m in range(1, max_m + 1):
        n = 3 * m
        lhs = sum(c_weight(n, i) for i in range(m)) - c_weight(n, m)
        require(lhs == 0, f"Telescoping identity failed at n=3*{m}")
        # Build explicit non-mirror b vector: b[0..m-1]=1, b[m]=0, b[2m]=1, b[2m+1..3m]=0
        b = [0] * (n + 1)
        for i in range(m):
            b[i] = 1
        b[2 * m] = 1
        require(is_1ci_symmetric(n, b), f"n=3m explicit non-mirror failed 1-CI at n={n}")
        require(not is_mirror(n, b), f"n=3m explicit witness unexpectedly mirror at n={n}")
        count += 1
    return count


def verify_adjacent_collision_family(max_m=25):
    """Theorem 2: c_r == c_{r+1} iff (n - 2r - 1)^2 == n + 1.
    For every m >= 3, n = m^2 - 1, r = (m-2)*(m+1)//2 satisfies c_r == c_{r+1},
    generating an explicit non-mirror 1-CI family (including infinitely many n == 2 mod 6)."""
    count = 0
    mod6_2_hits = []
    for m in range(3, max_m + 1):
        n = m * m - 1
        r = (m - 2) * (m + 1) // 2
        cr = c_weight(n, r)
        cr1 = c_weight(n, r + 1)
        require(cr == cr1 and cr > 0, f"Adjacent collision failed at m={m}, n={n}, r={r}")
        # Construct explicit non-mirror 1-CI vector: b[r]=1, b[n-r]=0, b[r+1]=0, b[n-r-1]=1
        b = [0] * (n + 1)
        b[r] = 1
        b[n - r - 1] = 1
        require(is_1ci_symmetric(n, b), f"Adjacent-collision witness failed 1-CI at n={n}")
        require(not is_mirror(n, b), f"Adjacent-collision witness unexpectedly mirror at n={n}")
        count += 1
        if n % 6 == 2:
            mod6_2_hits.append(n)
    return count, mod6_2_hits


def exact_a210571_mitm(n):
    m = (n + 1) // 2
    ws = [c_weight(n, i) for i in range(m)]

    def enum_half(arr):
        ctr = Counter({0: 1})
        for w in arr:
            nxt = Counter()
            for s, cnt in ctr.items():
                nxt[s - w] += cnt
                nxt[s] += 2 * cnt
                nxt[s + w] += cnt
            ctr = nxt
        return ctr

    mid = len(ws) // 2
    left = enum_half(ws[:mid])
    right = enum_half(ws[mid:])
    total = sum(cnt * right.get(-s, 0) for s, cnt in left.items())
    if n % 2 == 0:
        total *= 2
    return total


def run_negctrls():
    # NEGCTRL-1: n=1 parity b=[0,1] is NOT 1-CI (proving n >= 3 is sharp in Theorem 1A)
    require(not is_1ci_symmetric(1, [0, 1]), "NEGCTRL-1 failed: n=1 parity should not be 1-CI")

    # NEGCTRL-2: Mirror-only n=4, 10 have zero non-mirror 1-CI functions (a(n) == 2^(n//2+1))
    for n in (4, 10):
        a_n = exact_a210571_mitm(n)
        t_n = 1 << (n // 2 + 1)
        require(a_n == t_n, f"NEGCTRL-2 failed: n={n} expected mirror-only {t_n}, got {a_n}")

    # NEGCTRL-3: Non-square n+1 (e.g. n=10, n+1=11) has NO adjacent collision c_r == c_{r+1}
    n = 10
    for r in range(n // 2 - 1):
        require(c_weight(n, r) != c_weight(n, r + 1), f"NEGCTRL-3 failed at n=10, r={r}")
    return 3


def main():
    t0 = time.time()
    n_odd = verify_odd_parity_family(101)
    n_mult3 = verify_multiple_of_3_telescoping(30)
    n_quad, mod6_2_hits = verify_adjacent_collision_family(25)

    # Verify tightness at n=6: a(6) = 20 == T(6) + 2^(1+1) = 16 + 4
    a6 = exact_a210571_mitm(6)
    require(a6 == 20 and a6 == (1 << 4) + (1 << 2), f"Tightness check failed at n=6: {a6}")
    # Verify n=12: a(12) = 144 >= T(12) + 2^(2+1) = 128 + 8 = 136
    a12 = exact_a210571_mitm(12)
    require(a12 == 144 and a12 >= (1 << 7) + (1 << 3), f"Bound check failed at n=12: {a12}")

    n_neg = run_negctrls()
    print(f"THM1A_ODD_EXTINCTION verified={n_odd} (n=3..101)")
    print(f"THM1B_MULT3_TELESCOPING verified={n_mult3} (n=3..90) tight_n6={a6}")
    print(f"THM2_QUAD_ADJ_COLLISION verified={n_quad} (m=3..25) mod6_eq_2_hits={mod6_2_hits[:5]}")
    print(f"NEGCTRL_OK {n_neg}/3 CALLABLE_NEGCTRL_PASS")
    print(f"SYMCI_EXTINCTION_ALL_PASS time={time.time() - t0:.3f}s")


if __name__ == "__main__":
    main()
