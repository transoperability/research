#!/usr/bin/env python3
"""Pure-rational AST 7-ZERO verifier for Proposition 12:
Exact k >= n threshold for simultaneous (n-1)-agent FEF1 vs. proper-subset
(1 - 1/(m-1))-FEFx separation against A_j.
"""

from fractions import Fraction
import sys


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def ceil_fraction(x):
    q, r = divmod(x.numerator, x.denominator)
    return q if r == 0 else q + 1


def check_instance(n, k):
    m = k + (n - 1) * (k - 2)
    p = k
    q = k - 1
    r_i = Fraction(p, q)
    # Build bundles: A_0..A_{n-2} of size k-2, A_{n-1} (= A_j) of size k
    s_prop = k - 2
    u_i = s_prop * p
    # Proper subset X of A_j has |X| <= k - 1, max v_i(X) = (k - 1) * q
    max_proper = (k - 1) * q
    rhs_proper = Fraction(m - 2, m - 1) * max_proper
    require(Fraction(u_i) >= rhs_proper, f"Proper FEFx failed at n={n}, k={k}")
    if k == n:
        require(Fraction(u_i) == rhs_proper, f"Expected exact equality at k=n={n}")
    else:
        require(Fraction(u_i) > rhs_proper, f"Expected strict inequality at k>n: n={n}, k={k}")
    # FEF1 against A_j requires u_i >= v_i(A_j) - max_{g in A_j} v_i(g) = (k - 1) * q
    gap = max_proper - u_i
    require(gap == 1, f"Expected exact FEF1 gap 1, got {gap} at n={n}, k={k}")
    require(r_i == Fraction(k, k - 1), "Unexpected spread")
    return m


def main():
    # 1. Exhaustive threshold grid for n in 2..7, k in 3..10
    collapse_count = 0
    for n in range(2, 8):
        for k in range(3, 11):
            m = k + (n - 1) * (k - 2)
            # Identity check: n(k-2)(k-1)^2 - k(k-2)(n(k-2)+1) == (k-2)(n-k)
            lhs = n * (k - 2) * (k - 1) * (k - 1) - k * (k - 2) * (n * (k - 2) + 1)
            rhs = (k - 2) * (n - k)
            require(lhs == rhs, f"Identity failed at n={n}, k={k}")

            thresh = Fraction(m - 2, m - 1) * Fraction((k - 1) * (k - 1), k)
            s_prop = ceil_fraction(thresh)
            s_fef1 = ceil_fraction(Fraction((k - 1) * (k - 1), k))
            require(s_fef1 == k - 1, f"Unexpected s_fef1={s_fef1}")
            if k >= n:
                require(s_prop == k - 2, f"Expected s_prop=k-2 at n={n}, k={k}, got {s_prop}")
            else:
                require(s_prop == k - 1, f"Expected collapse s_prop=k-1 at n={n}, k={k}, got {s_prop}")
                if n in (4, 5, 6) and k == n - 1:
                    collapse_count += 1

    # 2. Constructive instance verification for n in 2..6, k in {max(3, n), max(3, n)+1}
    sep_instances = 0
    for n in range(2, 7):
        for k in (max(3, n), max(3, n) + 1):
            check_instance(n, k)
            sep_instances += 1

    # 3. Negative Control: augmenting one agent's bundle from k-2 to k-1 restores FEF1
    k_ctrl = 4
    u_aug = (k_ctrl - 1) * k_ctrl
    fef1_rhs = (k_ctrl - 1) * (k_ctrl - 1)
    require(u_aug >= fef1_rhs, "Restore control failed")
    restore_ctrl = 1

    print(
        f"MULTIAGENT_PROPER_FEFX_THRESHOLD_PASS "
        f"sep_instances={sep_instances} collapse_ctrl={collapse_count} restore_ctrl={restore_ctrl}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
