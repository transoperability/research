#!/usr/bin/env python3
"""Independent verification of the optimal single-probe corollary on [1, 4].

Uses only Python 3 standard library modules (fractions.Fraction and decimal.Decimal)
to verify the piecewise inverse Lipschitz constant L_z(c), the endpoint-to-interior
transition at c_0 = sqrt(3) - 1, and the unique global minimum at c_* = (sqrt(109) - 5)/6.
"""

from decimal import Decimal as D, getcontext
from fractions import Fraction as Q

getcontext().prec = 60


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def lo(c):
    return (c + 2) ** 2 * (c + 4) ** 2 / c


def hi(c):
    return 4 * (c * c + 5 * c + 7) ** 2 / (3 * c)


def Lz_at_u(c, u):
    t = 3 / (c + 1)
    s = 1 / (c * 0 + 12)
    m = 1 / (c * 0 + 2)
    d = (1 + t * (m - u)) * (1 + t * (m + s / u))
    return 3 * (c + 1) / c * 4 * u * u * d * d / (t ** 3 * (u * u + s) ** 2)


def main() -> None:
    # 1. Exact rational checks across 150 grid points c = n/20
    for n in range(1, 151):
        c = Q(n, 20)
        require(lo(c) == Lz_at_u(c, Q(1, 6)), f"endpoint formula mismatch at c={c}")
        require(
            hi(c) - lo(c) == (c * c + 2 * c - 2) ** 2 / (3 * c),
            f"branch difference mismatch at c={c}",
        )

    # 2. Exact rational benchmarks at c = 5 and c = 6
    require(hi(Q(5)) == Q(4332, 5), "c=5 benchmark mismatch")
    require(hi(Q(6)) == Q(10658, 9), "c=6 benchmark mismatch")

    # 3. Transition c0 = sqrt(3) - 1 and unique global minimizer c_star = (sqrt(109) - 5)/6
    c0 = D(3).sqrt() - 1
    c_star = (D(109).sqrt() - 5) / 6
    require(c_star > c0, "c_star must lie strictly above c0")
    require(3 * c0 * c0 + 6 * c0 - 8 < 0, "first-branch derivative must remain negative at c0")
    require(3 * c0 * c0 + 5 * c0 - 7 < 0, "second-branch derivative must be negative at c0")
    require(abs(3 * c_star * c_star + 5 * c_star - 7) < D("1e-55"), "c_star stationarity mismatch")
    require(abs(hi(c0) - lo(c0)) < D("1e-52"), "continuity at c0 failed")

    # 4. 152 closed-form 60-digit comparisons against Theorem 2's clamped maximizer
    grid = [D(j) / 20 for j in range(1, 151)] + [c0, c_star]
    inv_sqrt12 = D(1) / D(12).sqrt()
    u_min = D(1) / D(6)
    for c in grid:
        t = D(3) / (c + 1)
        a = D(1) + t / 2
        u_unconstrained = inv_sqrt12 * (a - t * inv_sqrt12) / (a + t * inv_sqrt12)
        u_clamped = max(u_min, u_unconstrained)
        expected = lo(c) if c <= c0 else hi(c)
        require(abs(Lz_at_u(c, u_clamped) - expected) < D("1e-48"), f"high-prec mismatch at c={c}")

    L_min = hi(c_star)
    require(L_min < hi(D(5)) and L_min < hi(D(6)), "global minimum comparison failed")

    print(
        f"OPTIMAL_PROBE_RC2_PASS rational=150 high_prec=152 "
        f"c0={c0:.10f} c_star={c_star:.10f} L_min={L_min:.10f}"
    )


if __name__ == "__main__":
    main()
