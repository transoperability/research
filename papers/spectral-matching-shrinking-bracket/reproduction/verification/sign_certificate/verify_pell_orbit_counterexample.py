"""
Pure-integer and exact-rational verifier for the congruence-preserving Pell orbit
counterexample and infinite ceiling-mismatch family (Version 1.0.1).

Checks:
1. Orbit seed (U0, V0) = (1659, -291) stepped 10 times by 55 + 12*sqrt(21)
   gives U === -1197 (mod 2744), V === -179 (mod 392), N = U^2 - 21*V^2 = 973980.
2. Exact integer norm inequalities confirm c_lo(beta) < n < c_hi(beta),
   so ceil(c_lo) = n and ceil(c_hi) = n + 1.
3. Period 686 congruence (55 + 12*sqrt(21))^686 === 1 (mod 2744) and asymptotic
   band (12*N)^2 > 21*(2*2744*392)^2 > (8*N)^2 prove infinitely many mismatches.
4. Exact Fraction bisection (201 steps) at c = n establishes Phi_{beta,n}(r) > 0,
   hence n < gamma_beta < c_hi(beta) < n + 1 and M_beta = B_beta + n + 1.
5. Negative controls (wrong period 685, shifted c = n + 1, wrong step count 9).
"""

from fractions import Fraction


def check(ok, msg):
    if not ok:
        raise ValueError("Verification failed: " + msg)


def step(u, v):
    return 55 * u + 252 * v, 12 * u + 55 * v


def main():
    # 1. Explicit witness via 10 unit multiplications from (1659, -291)
    u, v = 1659, -291
    for _ in range(10):
        u, v = step(u, v)

    check((v + 179) % 392 == 0, "V congruence mod 392")
    check((u + 1197) % 2744 == 0, "U congruence mod 2744")

    beta = (v + 179) // 392
    n = (u + 1197) // 2744
    norm_val = u * u - 21 * v * v
    check(beta == 23477603875063170985, "expected beta")
    check(n == 15369699556237933302, "expected n")
    check(norm_val == 973980, "expected norm 973980")

    # 2. Exact integer inequalities for 1/(12*beta) < n - L(beta) < 1/(8*beta)
    for k, sgn in [(12, 1), (8, -1)]:
        q = k * beta * u - 2744
        check(q > 0, "positive factor q")
        check(sgn * (q * q - 21 * (k * beta * v) ** 2) > 0, "bracket inequality")

    # 3. Modular period 686 and asymptotic limit in (1/12, 1/8)
    a_mod, b_mod = 1, 0
    for _ in range(686):
        a_mod, b_mod = step(a_mod, b_mod)
        a_mod %= 2744
        b_mod %= 2744
    check((a_mod, b_mod) == (1, 0), "period 686 mod 2744")

    denom_const = 2 * 2744 * 392
    check((12 * norm_val) ** 2 > 21 * denom_const * denom_const > (8 * norm_val) ** 2,
          "asymptotic limit strictly inside (1/12, 1/8)")

    # 4. Exact Fraction bisection at c = n to prove n < gamma_beta
    tau = beta * (beta - 1) // 2
    p = tau + n
    a_pt = 2 * beta - 2

    def f_poly(x):
        return x * x * (x - a_pt) - (a_pt + 1 + p) * x + a_pt * p

    def phi_poly(x):
        return tau * (x - a_pt) * (x + beta) - n * n * (x + a_pt + 1) + n * (x + beta)

    lo = Fraction(a_pt)
    hi = Fraction(4 * beta)
    half = Fraction(1, 2)
    check(f_poly(lo) < 0 < f_poly(hi), "root bracket for f_{tau+n}")

    bisections = 0
    for idx in range(202):
        if phi_poly(lo) > 0:
            bisections = idx
            break
        mid = half * (lo + hi)
        if f_poly(mid) > 0:
            hi = mid
        else:
            lo = mid
    else:
        raise ValueError("no positive Phi certificate within 202 bisections")

    check(bisections == 201 and phi_poly(lo) > 0, "exact 201-bisection Phi certificate")
    m_beta = tau + beta * (2 * beta - 1) + n + 1
    check(m_beta == 1377994709285953055853781104552007852388, "expected M_beta")

    # 5. Three negative controls
    neg = 0

    # NC1: period 685 fails congruence mod 2744
    a1, b1 = 1, 0
    for _ in range(685):
        a1, b1 = step(a1, b1)
        a1 %= 2744
        b1 %= 2744
    if (a1, b1) != (1, 0):
        neg += 1

    # NC2: c = n + 1 lies above gamma_beta (Phi_{beta, n+1} is negative at the root)
    n1 = n + 1
    p1 = tau + n1
    def f1(x):
        return x * x * (x - a_pt) - (a_pt + 1 + p1) * x + a_pt * p1
    def phi1(x):
        return tau * (x - a_pt) * (x + beta) - n1 * n1 * (x + a_pt + 1) + n1 * (x + beta)
    lo1, hi1 = Fraction(a_pt), Fraction(4 * beta)
    for _ in range(205):
        if phi1(hi1) < 0:
            break
        mid1 = half * (lo1 + hi1)
        if f1(mid1) > 0:
            hi1 = mid1
        else:
            lo1 = mid1
    if phi1(hi1) < 0:
        neg += 1

    # NC3: step 9 instead of 10 from (1659, -291) does not satisfy the congruence
    u9, v9 = 1659, -291
    for _ in range(9):
        u9, v9 = step(u9, v9)
    if (v9 + 179) % 392 != 0 or (u9 + 1197) % 2744 != 0:
        neg += 1

    check(neg == 3, "negative controls")

    print(
        f"PELL_ORBIT_COUNTEREXAMPLE_PASS beta={beta} n={n} norm={norm_val} "
        f"period=686 bisections={bisections} m_beta={m_beta} negative_controls={neg}/3"
    )


if __name__ == "__main__":
    main()
