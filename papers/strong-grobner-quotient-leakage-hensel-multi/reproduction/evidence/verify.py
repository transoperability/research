#!/usr/bin/env python3
"""
Pure-integer exact verification for:
  1) Strong Grobner basis leakage on scaled non-grid domains T_a over Z/nZ,
  2) Multi-claim polynomial batching collapse & Hensel root multiplicity,
  3) General non-grid multivariate SNF kernel formula over Z/nZ.

Zero assert statements, zero float literals or calls, zero / or // operators,
zero eval/exec, zero third-party dependencies.
Deterministic across `/usr/bin/python3 -I -B` and `/usr/bin/python3 -I -B -O`.
"""

import json
from pathlib import Path


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"VERIFICATION_FAILED: {msg}")


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def ceil_div(a, b):
    q, r = divmod(a, b)
    if r > 0:
        return q + 1
    return q


def prime_factorization(n):
    fac = []
    x = n
    d = 2
    while d * d <= x:
        if x % d == 0:
            e = 0
            while x % d == 0:
                x, _ = divmod(x, d)
                e += 1
            fac.append((d, e))
        d += 1
    if x > 1:
        fac.append((x, 1))
    return fac


def v_p(x, p):
    if x == 0:
        return 10**9
    e = 0
    v = abs(x)
    while v % p == 0:
        v, _ = divmod(v, p)
        e += 1
    return e


def verify_scaled_triangle_strong_grobner():
    # T_a = {(0,0), (a,0), (0,a)} over Z/nZ
    cases = [
        (3, 15),   # g = 3, kernel = 9, leak = 5X, 5Y
        (6, 15),   # g = 3, kernel = 9, leak = 5X, 5Y
        (5, 15),   # g = 5, kernel = 25, leak = 3X, 3Y
        (1, 15),   # negative control: g = 1, kernel = 1, no leak
        (4, 15),   # coprime control: g = 1, kernel = 1, no leak
        (6, 36),   # g = 6, kernel = 36, leak = 6X, 6Y
    ]
    results = []
    for a, n in cases:
        g = gcd(a, n)
        n_div_g, rem = divmod(n, g)
        require(rem == 0, "n not divisible by g")

        # Count staircase polynomials c0 + c1*X + c2*Y vanishing on T_a mod n
        ker_count = 0
        for c0 in range(n):
            for c1 in range(n):
                for c2 in range(n):
                    v0 = c0 % n
                    v1 = (c0 + c1 * a) % n
                    v2 = (c0 + c2 * a) % n
                    if v0 == 0 and v1 == 0 and v2 == 0:
                        ker_count += 1
        require(ker_count == g * g, f"Kernel size mismatch at a={a}, n={n}: {ker_count} vs {g*g}")

        # Verify leak polynomials (n/g)*X and (n/g)*Y vanish on T_a mod n
        require((n_div_g * a) % n == 0, "Leak polynomial failed to vanish")

        # Verify SNF formula prod_{i=1}^3 gcd(d_i, n) for SNF = (1, a, a)
        snf_pred = gcd(1, n) * gcd(a, n) * gcd(a, n)
        require(snf_pred == ker_count, "SNF kernel formula mismatch on T_a")

        results.append({
            "a": a,
            "n": n,
            "gcd_a_n": g,
            "leak_coeff": n_div_g,
            "has_leak": g > 1,
            "kernel_order": ker_count,
            "snf": [1, a, a],
        })
    return results


def verify_polynomial_batching_hensel():
    # Theorem 2: Exact root count and unit root count for (gamma - r)^d = 0 mod p^e
    prime_power_cases = [
        (3, 2, 2, 1),   # p=3, e=2, d=2, r=1 -> ceil(2/2)=1 -> 3^(2-1)=3 roots (all units)
        (3, 3, 2, 1),   # p=3, e=3, d=2, r=1 -> ceil(3/2)=2 -> 3^(3-2)=3 roots (all units)
        (3, 4, 2, 1),   # p=3, e=4, d=2, r=1 -> ceil(4/2)=2 -> 3^(4-2)=9 roots (all units)
        (3, 4, 3, 1),   # p=3, e=4, d=3, r=1 -> ceil(4/3)=2 -> 3^(4-2)=9 roots (all units)
        (3, 4, 2, 3),   # p=3, e=4, d=2, r=3 -> 9 roots, 0 unit roots
        (5, 2, 2, 2),   # p=5, e=2, d=2, r=2 -> 5 roots (all units)
        (7, 1, 2, 1),   # field control: e=1 -> ceil(1/2)=1 -> 1 root
    ]
    pp_results = []
    for p, e, d, r in prime_power_cases:
        mod = p ** e
        roots = []
        unit_roots = []
        for gamma in range(mod):
            val = pow((gamma - r) % mod, d, mod)
            if val == 0:
                roots.append(gamma)
                if gcd(gamma, p) == 1:
                    unit_roots.append(gamma)
        exp_count = p ** (e - ceil_div(e, d))
        exp_units = exp_count if (r % p != 0) else 0
        require(len(roots) == exp_count, f"Root count mismatch at p={p},e={e},d={d},r={r}")
        require(len(unit_roots) == exp_units, f"Unit root count mismatch at p={p},e={e},d={d},r={r}")
        pp_results.append({
            "p": p,
            "e": e,
            "d": d,
            "r": r,
            "mod": mod,
            "roots": len(roots),
            "unit_roots": len(unit_roots),
        })

    # Composite CRT blowup: n = 225 = 3^2 * 5^2, (gamma - 1)^2 = 0 mod 225 -> 15 unit roots!
    # Also n = 1225 = 5^2 * 7^2, (gamma - 1)^2 = 0 mod 1225 -> 35 unit roots!
    crt_cases = [
        (225, 2, 1, 15, 15),
        (1225, 2, 1, 35, 35),
        (225, 1, 1, 1, 1),     # d=1 linear sharpness control: only 1 root!
        (17, 2, 1, 1, 1),      # field control F_17: only 1 root!
    ]
    crt_results = []
    for n, d, r, exp_tot, exp_unit in crt_cases:
        tot = 0
        unit = 0
        for gamma in range(n):
            if pow((gamma - r) % n, d, n) == 0:
                tot += 1
                if gcd(gamma, n) == 1:
                    unit += 1
        require(tot == exp_tot, f"CRT root mismatch at n={n}, d={d}: {tot} vs {exp_tot}")
        require(unit == exp_unit, f"CRT unit mismatch at n={n}, d={d}: {unit} vs {exp_unit}")
        crt_results.append({
            "n": n,
            "d": d,
            "r": r,
            "total_roots": tot,
            "unit_roots": unit,
        })

    return {"prime_power": pp_results, "composite_crt": crt_results}


def verify_nongrid_snf_kernel():
    # Non-grid 4-point set Omega_4 = {(0,0), (2,0), (0,2), (2,6)} over Z/nZ
    # Basis M = {1, X, Y, XY}:
    # E = [[1,0,0,0], [1,2,0,0], [1,0,2,0], [1,2,6,12]]
    # Row ops: subtract row0 from rows 1,2,3 -> [[1,0,0,0],[0,2,0,0],[0,0,2,0],[0,2,6,12]]
    # Subtract row1 and 3*row2 from row3 -> diag(1, 2, 2, 12), SNF = (1, 2, 2, 12)!
    omega = [(0, 0), (2, 0), (0, 2), (2, 6)]
    snf_diag = [1, 2, 2, 12]
    cases = [4, 6, 8, 12, 24, 5]  # 5 is coprime control (kernel = 1)
    results = []
    for n in cases:
        # Formula: prod_i gcd(d_i, n)
        pred_ker = 1
        for d in snf_diag:
            pred_ker *= gcd(d, n)

        # Also verify via prime-power valuation formula
        fac = prime_factorization(n)
        val_ker = 1
        for p, e in fac:
            s_exp = 0
            for d in snf_diag:
                vp = v_p(d, p)
                s_exp += vp if vp < e else e
            val_ker *= (p ** s_exp)
        require(val_ker == pred_ker, f"Valuation formula mismatch at n={n}")

        # Direct brute-force count of kernel of E over Z/nZ when n <= 12
        brute = None
        if n <= 12:
            brute = 0
            for c0 in range(n):
                for c1 in range(n):
                    for c2 in range(n):
                        for c3 in range(n):
                            ok = True
                            for x, y in omega:
                                if (c0 + c1 * x + c2 * y + c3 * x * y) % n != 0:
                                    ok = False
                                    break
                            if ok:
                                brute += 1
            require(brute == pred_ker, f"Brute kernel mismatch at n={n}: {brute} vs {pred_ker}")

        results.append({
            "n": n,
            "snf": snf_diag,
            "predicted_kernel": pred_ker,
            "brute_verified_kernel": brute,
        })
    return results


def main():
    report = {
        "scaled_triangle_strong_grobner": verify_scaled_triangle_strong_grobner(),
        "polynomial_batching_hensel": verify_polynomial_batching_hensel(),
        "nongrid_snf_kernel": verify_nongrid_snf_kernel(),
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
