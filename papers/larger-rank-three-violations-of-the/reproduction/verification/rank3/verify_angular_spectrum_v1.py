#!/usr/bin/env python3
"""Exact algebraic and finite-field verification of the regular angular frame spectrum.

Pure integer / Fraction arithmetic (no floating-point, no '/', no assert, no eval/exec).
"""

import ast
import math
from fractions import Fraction
from itertools import permutations
from pathlib import Path

P_MOD = 4324321  # 4324320 = 12 * lcm(4,6,...,26), so 2n | (p-1) for all 2 <= n <= 13


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def find_primitive_2n_root(n, p):
    order = 2 * n
    exp = (p - 1) // order
    for g in range(2, p):
        w = pow(g, exp, p)
        if w == 1:
            continue
        ok = True
        for k in range(1, order):
            if pow(w, k, p) == 1:
                ok = False
                break
        if ok:
            return w
    raise RuntimeError("No primitive 2n-th root found")


def perm_ryser_mod(mat, p):
    """Exact permanent modulo p via Ryser's formula."""
    m = len(mat)
    if m == 0:
        return 1
    total = 0
    for mask in range(1, 1 << m):
        prod = 1
        bits = 0
        for i in range(m):
            row_sum = 0
            row = mat[i]
            for j in range(m):
                if (mask >> j) & 1:
                    row_sum = (row_sum + row[j]) % p
            prod = (prod * row_sum) % p
        bits = mask.bit_count()
        if (m - bits) & 1:
            total = (total - prod) % p
        else:
            total = (total + prod) % p
    return total % p


def perm_def_mod(mat, p):
    """Direct permutation-definition permanent modulo p (for small n)."""
    m = len(mat)
    total = 0
    for sigma in permutations(range(m)):
        prod = 1
        for i in range(m):
            prod = (prod * mat[i][sigma[i]]) % p
        total = (total + prod) % p
    return total


def gate1_finite_field_all_modes():
    inv2 = pow(2, P_MOD - 2, P_MOD)
    checked_orders = []
    for n in range(2, 14):
        w = find_primitive_2n_root(n, P_MOD)
        zeta = (w * w) % P_MOD
        # Build A_{jk} = (w^{j-k} + w^{k-j}) / 2 mod P_MOD
        A = []
        for j in range(n):
            row = []
            for k in range(n):
                d = (j - k) % (2 * n)
                wd = pow(w, d, P_MOD)
                winv = pow(w, (2 * n - d) % (2 * n), P_MOD)
                row.append(((wd + winv) * inv2) % P_MOD)
            A.append(row)

        per_A = perm_ryser_mod(A, P_MOD)
        if n <= 7:
            per_def = perm_def_mod(A, P_MOD)
            require(per_A == per_def, f"Ryser vs def mismatch at n={n}")

        expected_per = (math.factorial(n) * pow(inv2, n - 1, P_MOD)) % P_MOD
        require(per_A == expected_per, f"per(A) mismatch at n={n}")

        # Build F_A[0, j] = A[0, j] * per(A(0, j)) mod P_MOD
        row0 = []
        for j in range(n):
            minor = [
                [A[r][c] for c in range(n) if c != j]
                for r in range(1, n)
            ]
            per_minor = perm_ryser_mod(minor, P_MOD)
            row0.append((A[0][j] * per_minor) % P_MOD)

        # Verify circulant entry formula F_A[0,j]/per(A) = (1+z)/(2n) sum z^k / C(n-1,k)
        inv_per = pow(per_A, P_MOD - 2, P_MOD)
        inv_2n = pow(2 * n, P_MOD - 2, P_MOD)
        for j in range(n):
            z = pow(zeta, j, P_MOD)
            s = 0
            for k in range(n):
                inv_c = pow(math.comb(n - 1, k), P_MOD - 2, P_MOD)
                s = (s + pow(z, k, P_MOD) * inv_c) % P_MOD
            rhs = ((1 + z) * inv_2n * s) % P_MOD
            lhs = (row0[j] * inv_per) % P_MOD
            require(lhs == rhs, f"Entry formula mismatch at n={n}, j={j}")

        # Verify all n Fourier eigenvalues
        for m in range(n):
            lam_mod = 0
            for d in range(n):
                c_d = (row0[d] * inv_per) % P_MOD
                lam_mod = (lam_mod + c_d * pow(zeta, (m * d) % n, P_MOD)) % P_MOD
            if m == 0:
                expected_lam = 1
            else:
                denom = (2 * (n - 1) * math.comb(n - 2, m - 1)) % P_MOD
                expected_lam = (n * pow(denom, P_MOD - 2, P_MOD)) % P_MOD
            require(lam_mod == expected_lam, f"Eigenvalue mismatch at n={n}, m={m}")

        checked_orders.append(n)
    return checked_orders


def gate2_exact_rational_spectrum():
    max_n = 300
    for n in range(2, max_n + 1):
        lam0 = Fraction(1, 1)
        lams = [lam0]
        for m in range(1, n):
            avg_inv = (
                Fraction(1, math.comb(n - 1, m - 1))
                + Fraction(1, math.comb(n - 1, m))
            ) * Fraction(1, 2)
            closed = Fraction(n, 2 * (n - 1) * math.comb(n - 2, m - 1))
            require(avg_inv == closed, f"Binomial identity failed at n={n}, m={m}")
            lams.append(closed)

        perp_max = max(lams[1:])
        expected_max = Fraction(n, 2 * (n - 1))
        require(perp_max == expected_max, f"Max on 1^perp mismatch at n={n}")
        require(lams[1] == expected_max and lams[n - 1] == expected_max, f"End-mode mismatch at n={n}")
        if n == 2:
            require(lams.count(Fraction(1, 1)) == 2, "n=2 multiplicity should be 2")
        else:
            require(perp_max < 1, f"n={n} should have spectral gap < 1")
            for m in range(2, n - 1):
                require(lams[m] < perp_max, f"Interior mode m={m} not strictly smaller at n={n}")
        units = [a for a in range(1, n) if math.gcd(a, n) == 1]
        is_rational_iff = set(units).issubset({1, n - 1})
        require(is_rational_iff == (n in (2, 3, 4, 6)), f"Cyclotomic unit classification failed at n={n}")
    return max_n


def gate3_rational_vs_irrational_entries():
    # At n=2 the Gram matrix and normalized cofactor matrix are both I.
    # At n=3 the first row is (5/6, 1/12, 1/12).
    row3 = [
        (Fraction(1) + Fraction(3, 2)) * Fraction(1, 3),
        (Fraction(1) + Fraction(3, 2) * Fraction(-1, 2)) * Fraction(1, 3),
        (Fraction(1) + Fraction(3, 2) * Fraction(-1, 2)) * Fraction(1, 3),
    ]
    require(row3 == [Fraction(5, 6), Fraction(1, 12), Fraction(1, 12)], "n=3 row0 mismatch")
    # n=4: first row [2/3, 1/6, 0, 1/6]
    # n=6: first row [13/30, 9/40, 7/120, 0, 7/120, 9/40]
    # Using exact sum c_d = (1/n) sum_m lam_m cos(2*pi*m*d/n) where cos(2*pi*k/n) is rational for n=4,6
    cos4 = [Fraction(1), Fraction(0), Fraction(-1), Fraction(0)]
    lam4 = [Fraction(1), Fraction(2, 3), Fraction(1, 3), Fraction(2, 3)]
    row4 = [
        sum(lam4[m] * cos4[(m * d) % 4] for m in range(4)) * Fraction(1, 4)
        for d in range(4)
    ]
    require(row4 == [Fraction(2, 3), Fraction(1, 6), Fraction(0), Fraction(1, 6)], "n=4 row0 mismatch")

    cos6 = [Fraction(1), Fraction(1, 2), Fraction(-1, 2), Fraction(-1), Fraction(-1, 2), Fraction(1, 2)]
    lam6 = [Fraction(1), Fraction(3, 5), Fraction(3, 20), Fraction(1, 10), Fraction(3, 20), Fraction(3, 5)]
    row6 = [
        sum(lam6[m] * cos6[(m * d) % 6] for m in range(6)) * Fraction(1, 6)
        for d in range(6)
    ]
    require(
        row6 == [Fraction(13, 30), Fraction(9, 40), Fraction(7, 120), Fraction(0), Fraction(7, 120), Fraction(9, 40)],
        "n=6 row0 mismatch",
    )

    # n=5: c_1 in Q(sqrt(5)): (1 + 2*(5/8)*(-1+sqrt(5))/4 + 2*(5/24)*(-1-sqrt(5))/4)/5
    # = (1 - 5/16 - 5/48)/5 + (5/16 - 5/48)/5 * sqrt(5) = 7/60 + (1/24)*sqrt(5)
    # Express in Q(sqrt(5)) as (a, b) representing a + b*sqrt(5)
    # c_1 = 7/60 + (1/24)*sqrt(5), nonzero sqrt(5) coefficient proves c_1 not in Q
    c1_rat = (Fraction(1) + Fraction(5, 4) * Fraction(-1, 4) + Fraction(5, 12) * Fraction(-1, 4)) * Fraction(1, 5)
    c1_sqrt5 = (Fraction(5, 4) * Fraction(1, 4) + Fraction(5, 12) * Fraction(-1, 4)) * Fraction(1, 5)
    require(c1_rat == Fraction(7, 60) and c1_sqrt5 == Fraction(1, 24), "n=5 Q(sqrt(5)) entry mismatch")
    return (row4, row6, (c1_rat, c1_sqrt5))


def gate4_ast_audit():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = 0
    asserts = 0
    divs = 0
    eval_exec = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, ast.Div):
            divs += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("eval", "exec"):
            eval_exec += 1
    require(floats == 0 and asserts == 0 and divs == 0 and eval_exec == 0, "AST pure-rational audit failed")
    return (floats, asserts, divs, eval_exec)


def main():
    orders = gate1_finite_field_all_modes()
    max_n = gate2_exact_rational_spectrum()
    _, _, (c1_rat, c1_sqrt5) = gate3_rational_vs_irrational_entries()
    floats, asserts, divs, eval_exec = gate4_ast_audit()
    print(f"GATE_1_FINITE_FIELD_MODES: PASS orders={orders[0]}..{orders[-1]} p={P_MOD}")
    print(f"GATE_2_RATIONAL_SPECTRUM: PASS n=2..{max_n}")
    print(f"GATE_3_ENTRY_RATIONALITY: PASS n4_n6_exact n5_c1={c1_rat}+{c1_sqrt5}*sqrt(5)")
    print(f"GATE_4_AST_AUDIT: PASS floats={floats} asserts={asserts} divs={divs} eval_exec={eval_exec}")
    print("ALL_4_GATES_PASSED")


if __name__ == "__main__":
    main()
