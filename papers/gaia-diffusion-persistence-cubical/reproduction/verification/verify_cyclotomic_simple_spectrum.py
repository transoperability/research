#!/usr/bin/env python3
"""
Pure-integer cyclotomic verification of uniform Cartesian path-grid spectral
simplicity for SELF-24780883 (v1.0.2-rc2).

Verifies exact eigenvalue multiplicities in Q[X] / Phi_N(X) without floating-point
or division operators (AST 0 float, 0 assert, 0 /, 0 //, 0 eval/exec).
"""

from math import gcd, lcm


def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION_FAILED: " + msg)


def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca:
            for j, cb in enumerate(b):
                res[i + j] += ca * cb
    return res


def poly_exact_div_monic(a, b):
    """Exact polynomial division a(x) / b(x) where b is monic in Z[x]."""
    require(b[-1] == 1, "divisor must be monic")
    rem = list(a)
    deg_b = len(b) - 1
    deg_a = len(rem) - 1
    if deg_a < deg_b:
        require(all(c == 0 for c in rem), "non-zero remainder")
        return [0]
    quot = [0] * (deg_a - deg_b + 1)
    for k in range(deg_a, deg_b - 1, -1):
        coeff = rem[k]
        if coeff:
            quot[k - deg_b] = coeff
            for j in range(deg_b + 1):
                rem[k - deg_b + j] -= coeff * b[j]
    require(all(c == 0 for c in rem), "non-exact polynomial division")
    return quot


_PHI_CACHE = {1: [-1, 1]}


def cyclotomic_poly_coeffs(n):
    if n in _PHI_CACHE:
        return _PHI_CACHE[n]
    # Start with x^n - 1 and divide by Phi_d(x) for all proper divisors d | n.
    poly = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0:
            poly = poly_exact_div_monic(poly, cyclotomic_poly_coeffs(d))
    _PHI_CACHE[n] = poly
    return poly


_POWERS_CACHE = {}


def root_powers(n):
    if n in _POWERS_CACHE:
        return _POWERS_CACHE[n]
    phi = cyclotomic_poly_coeffs(n)
    d = len(phi) - 1
    coeff = tuple(phi[:d])
    v = (1,) + (0,) * (d - 1)
    out = []
    for _ in range(n):
        out.append(v)
        last = v[-1]
        v = tuple((v[i - 1] if i else 0) - last * coeff[i] for i in range(d))
    require(v == out[0], "cyclotomic periodicity check failed")
    res = tuple(out)
    _POWERS_CACHE[n] = res
    return res


def distinct_grid_eigenvalues(m, k):
    n = lcm(2 * m, 2 * k)
    r_pows = root_powers(n)

    def path_rates(r):
        step = divmod(n, 2 * r)[0]
        rates = []
        for i in range(r):
            pos = (i * step) % n
            neg = (-i * step) % n
            rates.append(tuple(a + b for a, b in zip(r_pows[pos], r_pows[neg])))
        return rates

    pm = path_rates(m)
    pk = path_rates(k)
    return len({tuple(a + b for a, b in zip(u, v)) for u in pm for v in pk})


def main():
    prime_checks = 0
    for p in (7, 11, 13, 17, 19, 23):
        for k in range(2, 31):
            simple = distinct_grid_eigenvalues(p, k) == p * k
            require(simple == (k % p != 0), f"prime check failed at ({p}, {k})")
            prime_checks += 1

    table_expected = {
        (4, 3): 1,
        (5, 3): 2,
        (5, 4): 0,
        (6, 3): 5,
        (6, 4): 2,
        (6, 5): 6,
        (7, 3): 0,
    }
    table_checks = 0
    for (m, k), expected_defect in table_expected.items():
        defect = m * k - distinct_grid_eigenvalues(m, k)
        require(defect == expected_defect, f"table defect mismatch at ({m}, {k})")
        table_checks += 1

    common_divisor_checks = 0
    for m in range(2, 16):
        for k in range(m, 16):
            if gcd(m, k) > 1:
                require(
                    distinct_grid_eigenvalues(m, k) < m * k,
                    f"common divisor failed at ({m}, {k})",
                )
                common_divisor_checks += 1

    composite_rough_checks = 0
    for m in (49, 77, 91, 121, 143):
        for k in (2, 3, 4, 5, 6, 7, 11, 13, 14):
            simple = distinct_grid_eigenvalues(m, k) == m * k
            require(simple == (gcd(m, k) == 1), f"composite rough failed at ({m}, {k})")
            composite_rough_checks += 1

    # Negative controls:
    # 1. Coprime pair (3, 5) has gcd(3, 30) > 1 and fails simple spectrum (defect 1).
    require(distinct_grid_eigenvalues(3, 5) == 13, "3x5 negative control failed")
    # 2. Prime p=5 violates sparse cyclotomic independence for 5 terms: Phi_5(1)=... sum of 5 roots = 0.
    p5 = root_powers(5)
    sum5 = tuple(sum(p5[j][c] for j in range(5)) for c in range(4))
    require(all(v == 0 for v in sum5), "Phi_5 5-term relation negative control failed")

    print(
        "CYCLOTOMIC_SPECTRUM_PASS "
        f"prime_checks={prime_checks} "
        f"table_checks={table_checks} "
        f"common_divisor_checks={common_divisor_checks} "
        f"composite_rough_checks={composite_rough_checks} "
        "negative_controls=2"
    )


if __name__ == "__main__":
    main()
