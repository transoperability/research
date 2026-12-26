#!/usr/bin/env python3
"""
Exact pure-Python verifier for:
  Universal Group-Isotope Censuses, the Uniqueness of Order 4 for Distance-4
  Isotopes, and Tightened Arbitrary-Order Sample Complexity.

Zero floating-point operations, zero assert statements, Python 3.9+ stdlib only.
"""

from fractions import Fraction
import itertools
import math
import sys


def check(cond, msg):
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)


def make_cyclic(n):
    return [[(i + j) % n for j in range(n)] for i in range(n)]


def make_direct_product(t1, t2):
    n1 = len(t1)
    n2 = len(t2)
    n = n1 * n2
    out = [[0] * n for _ in range(n)]
    for a1 in range(n1):
        for a2 in range(n2):
            i = a1 * n2 + a2
            for b1 in range(n1):
                for b2 in range(n2):
                    j = b1 * n2 + b2
                    out[i][j] = t1[a1][b1] * n2 + t2[a2][b2]
    return out


def make_s3():
    perms = list(itertools.permutations(range(3)))
    idx = {p: i for i, p in enumerate(perms)}
    n = len(perms)
    table = [[0] * n for _ in range(n)]
    for i, p in enumerate(perms):
        for j, q in enumerate(perms):
            comp = tuple(p[q[k]] for k in range(3))
            table[i][j] = idx[comp]
    return table


def make_d4():
    # Elements (r, s) with r in Z_4, s in Z_2: (r1, s1)(r2, s2)
    # If s1 == 0: (r1 + r2 mod 4, s2); if s1 == 1: (r1 - r2 mod 4, 1 - s2)
    elems = [(r, s) for s in range(2) for r in range(4)]
    idx = {e: i for i, e in enumerate(elems)}
    table = [[0] * 8 for _ in range(8)]
    for i, (r1, s1) in enumerate(elems):
        for j, (r2, s2) in enumerate(elems):
            if s1 == 0:
                prod = ((r1 + r2) % 4, s2)
            else:
                prod = ((r1 - r2) % 4, 1 - s2)
            table[i][j] = idx[prod]
    return table


def make_q8():
    # Elements: 0:1, 1:-1, 2:i, 3:-i, 4:j, 5:-j, 6:k, 7:-k
    # Signed basis multiplication
    base_mul = {
        (0, 0): (1, 0), (0, 1): (1, 1), (0, 2): (1, 2), (0, 3): (1, 3),
        (1, 0): (1, 1), (1, 1): (-1, 0), (1, 2): (1, 3), (1, 3): (-1, 2),
        (2, 0): (1, 2), (2, 1): (-1, 3), (2, 2): (-1, 0), (2, 3): (1, 1),
        (3, 0): (1, 3), (3, 1): (1, 2), (3, 2): (-1, 1), (3, 3): (-1, 0),
    }
    table = [[0] * 8 for _ in range(8)]
    for a in range(8):
        sa = 1 if a % 2 == 0 else -1
        ba = a // 2
        for b in range(8):
            sb = 1 if b % 2 == 0 else -1
            bb = b // 2
            sm, bm = base_mul[(ba, bb)]
            sgn = sa * sb * sm
            table[a][b] = 2 * bm + (0 if sgn == 1 else 1)
    return table


def find_identity(table):
    n = len(table)
    for e in range(n):
        ok = True
        for x in range(n):
            if table[e][x] != x or table[x][e] != x:
                ok = False
                break
        if ok:
            return e
    return -1


def count_involutions(table):
    n = len(table)
    e = find_identity(table)
    check(e != -1, "Group must have identity")
    return sum(1 for x in range(n) if x != e and table[x][x] == e)


def count_automorphisms_exact(table):
    n = len(table)
    e = find_identity(table)
    non_e = [x for x in range(n) if x != e]
    cnt = 0
    for perm in itertools.permutations(non_e):
        phi = [0] * n
        phi[e] = e
        for src, dst in zip(non_e, perm):
            phi[src] = dst
        ok = True
        for x in range(n):
            for y in range(n):
                if phi[table[x][y]] != table[phi[x]][phi[y]]:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            cnt += 1
    return cnt


def find_intercalates(table):
    n = len(table)
    intercalates = []
    for r1 in range(n):
        for r2 in range(r1 + 1, n):
            for c1 in range(n):
                for c2 in range(c1 + 1, n):
                    if table[r1][c1] == table[r2][c2] and table[r1][c2] == table[r2][c1]:
                        intercalates.append((r1, r2, c1, c2))
    return intercalates


def switch_intercalate(table, q):
    r1, r2, c1, c2 = q
    out = [row[:] for row in table]
    a = out[r1][c1]
    b = out[r1][c2]
    out[r1][c1] = b
    out[r2][c2] = b
    out[r1][c2] = a
    out[r2][c1] = a
    return out


def satisfies_quadrangle_criterion(table):
    """Exact O(n^3) isotopism test: normalize to loop (0 identity) and check associativity."""
    n = len(table)
    # Build loop isotope L*(x, y) where row 0 and col 0 are identity 0:
    # Let p(x) = table[x][0], q(y) = table[0][y], and define M(a, b) = table[p^{-1}(a)][q^{-1}(b)].
    # Then M(a, c0) = a where c0 = table[0][0], and M(c0, b) = b.
    inv_row = [0] * n
    inv_col = [0] * n
    for x in range(n):
        inv_row[table[x][0]] = x
        inv_col[table[0][x]] = x
    # Verify Latin property first
    for i in range(n):
        if len(set(table[i])) != n:
            return False
    for j in range(n):
        if len({table[i][j] for i in range(n)}) != n:
            return False
    # Check associativity of normalized loop M
    m = [[table[inv_row[a]][inv_col[b]] for b in range(n)] for a in range(n)]
    for a in range(n):
        for b in range(n):
            ab = m[a][b]
            for c in range(n):
                if m[ab][c] != m[a][m[b][c]]:
                    return False
    return True


def count_distance_2n_transpositions(table):
    n = len(table)
    seen = set()
    # Row swaps
    for i in range(n):
        for j in range(i + 1, n):
            t = [row[:] for row in table]
            t[i], t[j] = t[j], t[i]
            seen.add(tuple(tuple(r) for r in t))
    # Col swaps
    for i in range(n):
        for j in range(i + 1, n):
            t = [row[:] for row in table]
            for r in range(n):
                t[r][i], t[r][j] = t[r][j], t[r][i]
            seen.add(tuple(tuple(r) for r in t))
    # Symbol swaps
    for i in range(n):
        for j in range(i + 1, n):
            t = [
                [j if v == i else (i if v == j else v) for v in row]
                for row in table
            ]
            seen.add(tuple(tuple(r) for r in t))
    # Verify every distinct isotope is at distance exactly 2*n
    orig = tuple(tuple(r) for r in table)
    for cand in seen:
        d = sum(1 for r in range(n) for c in range(n) if cand[r][c] != orig[r][c])
        check(d == 2 * n, f"Expected distance {2*n}, got {d}")
    return len(seen)


def main():
    c2 = make_cyclic(2)
    c3 = make_cyclic(3)
    c4 = make_cyclic(4)
    v4 = make_direct_product(c2, c2)
    c5 = make_cyclic(5)
    c6 = make_cyclic(6)
    s3 = make_s3()
    c7 = make_cyclic(7)
    c8 = make_cyclic(8)
    c4xc2 = make_direct_product(c4, c2)
    d4 = make_d4()
    q8 = make_q8()
    c2_3 = make_direct_product(v4, c2)

    groups_all = [
        ("C3", c3, 2),
        ("C4", c4, 2),
        ("V4", v4, 6),
        ("C5", c5, 4),
        ("C6", c6, 2),
        ("S3", s3, 6),
        ("C7", c7, 6),
        ("C8", c8, 4),
        ("C4xC2", c4xc2, 8),
        ("D4", d4, 8),
        ("Q8", q8, 24),
        ("C2^3", c2_3, 168),
    ]

    print("=== THEOREM 1: EXACT AUTOTOPISM & GROUP-ISOTOPE CENSUS ===")
    order_totals = {}
    for name, table, expected_aut in groups_all:
        n = len(table)
        check(satisfies_quadrangle_criterion(table), f"{name} must be a group")
        aut = count_automorphisms_exact(table)
        check(aut == expected_aut, f"{name}: Aut mismatch {aut} != {expected_aut}")
        num = math.factorial(n) * (math.factorial(n - 1) ** 2)
        check(num % aut == 0, f"{name}: isotope count must be integer")
        iso_cnt = num // aut
        order_totals[n] = order_totals.get(n, 0) + iso_cnt
        print(f"  {name:6s} (n={n}): |Aut|={aut:3d}, |Atp|={n*n*aut:5d}, |I(G)|={iso_cnt}")

    check(order_totals[3] == 12, "Order 3 total")
    check(order_totals[4] == 576, "Order 4 total")
    check(order_totals[5] == 17280, "Order 5 total")
    check(order_totals[6] == 6912000, "Order 6 total")
    check(order_totals[7] == 435456000, "Order 7 total")
    check(order_totals[8] == 560867328000, "Order 8 total")
    print(f"  Order totals: n=3:{order_totals[3]}, n=4:{order_totals[4]}, n=5:{order_totals[5]}, n=6:{order_totals[6]}, n=7:{order_totals[7]}, n=8:{order_totals[8]}")

    print("\n=== THEOREM 2: UNIVERSAL INTERCALATE FORMULA & n>=5 IMPOSSIBILITY ===")
    total_ge5_switches = 0
    total_ge5_group_hits = 0
    for name, table, _ in groups_all:
        n = len(table)
        inv = count_involutions(table)
        intercalates = find_intercalates(table)
        formula = (n * n * inv) // 4
        check((n * n * inv) % 4 == 0, f"{name}: n^2*I2(G) divisible by 4")
        check(len(intercalates) == formula, f"{name}: Int={len(intercalates)} != {formula}")
        group_hits = 0
        for q in intercalates:
            sw = switch_intercalate(table, q)
            if satisfies_quadrangle_criterion(sw):
                group_hits += 1
        if n >= 5:
            check(group_hits == 0, f"{name}: found group isotope at distance 4!")
            total_ge5_switches += len(intercalates)
            total_ge5_group_hits += group_hits
        d2n_cnt = count_distance_2n_transpositions(table)
        expected_d2n = 3 * (n * (n - 1) // 2)
        check(d2n_cnt == expected_d2n, f"{name}: d=2n swaps {d2n_cnt} != {expected_d2n}")
        print(f"  {name:6s} (n={n}): I2={inv:2d}, Int={len(intercalates):3d} (formula={formula:3d}), group_switches={group_hits}/{len(intercalates)}, d=2n_swaps={d2n_cnt}")

    check(total_ge5_group_hits == 0, "Zero group switches across all n>=5")
    print(f"  TOTAL n>=5 intercalate switches checked: {total_ge5_switches}, group_isotope_hits={total_ge5_group_hits}/{total_ge5_switches}")

    print("\n=== THEOREM 3: EXACT FINITE-n CHEBYSHEV & SHARPEST BLR THRESHOLD (alpha=1/37, C>111) ===")
    alpha = Fraction(1, 37)
    eta = alpha + (2 * alpha) / (1 - alpha)
    check(eta == Fraction(55, 666), f"Expected eta=55/666, got {eta}")
    check(eta < Fraction(1, 12), "eta < 1/12")
    frac1 = eta / (1 - 2 * eta)
    check(frac1 == Fraction(55, 556), f"Expected 55/556, got {frac1}")
    check(frac1 < Fraction(1, 10), "eta/(1-2eta) < 1/10")
    shift_err = frac1 + (2 * alpha) / (1 - alpha)
    check(shift_err == Fraction(773, 5004), f"Expected 773/5004, got {shift_err}")
    check(shift_err < Fraction(1, 6), "shift_err < 1/6")
    c_distant = Fraction(3, 1) / alpha
    check(c_distant == 111, "C_distant = 111")
    print(f"  alpha=1/37: eta={eta} (<1/12), eta/(1-2eta)={frac1} (<1/10), shift_err={shift_err} (<1/6), C_distant>{c_distant}")

    # Exact Chebyshev rational verification at n=5, m=4 and n=10, m=10
    for n_val, m_val in [(5, 4), (10, 10), (20, 25)]:
        mu = n_val * (Fraction(n_val - 1, n_val) ** m_val)
        check(mu > 1, "mu > 1")
        cheb_upper_x_lt_2 = mu / ((mu - 1) ** 2)
        p_err_lb = Fraction(1, 2) * (1 - cheb_upper_x_lt_2)
        # Verify exact negative correlation (1-2/n)^m < (1-1/n)^(2m)
        lhs_nc = Fraction(n_val - 2, n_val) ** m_val
        rhs_nc = Fraction(n_val - 1, n_val) ** (2 * m_val)
        check(lhs_nc < rhs_nc, "Negative correlation failed")
        print(f"  Chebyshev (n={n_val:2d}, m={m_val:2d}): mu={mu.numerator}/{mu.denominator} (>1), p_err_lb>={p_err_lb.numerator}/{p_err_lb.denominator}")

    print("\n=== NEGATIVE CONTROLS (3/3) ===")
    neg_pass = 0

    # NC1: At n=4, switching an intercalate of C4 or V4 DOES yield a group isotope (sharpness of n>=5)
    c4_ints = find_intercalates(c4)
    v4_ints = find_intercalates(v4)
    c4_hits = sum(1 for q in c4_ints if satisfies_quadrangle_criterion(switch_intercalate(c4, q)))
    v4_hits = sum(1 for q in v4_ints if satisfies_quadrangle_criterion(switch_intercalate(v4, q)))
    check(c4_hits == 4 and v4_hits == 12, "NC1 failed: expected 4/4 for C4 and 12/12 for V4")
    neg_pass += 1
    print(f"  NC1 PASS (n>=5 sharpness): C4 switches={c4_hits}/4, V4 switches={v4_hits}/12 yield group isotopes")

    # NC2: alpha = 1/36 FAILS the strict BLR stability threshold eta < 1/12
    alpha_bad = Fraction(1, 36)
    eta_bad = alpha_bad + (2 * alpha_bad) / (1 - alpha_bad)
    check(eta_bad == Fraction(107, 1260) and eta_bad > Fraction(1, 12), "NC2 failed: 1/36 must exceed 1/12")
    neg_pass += 1
    print(f"  NC2 PASS (alpha=1/37 sharpness): alpha=1/36 gives eta={eta_bad} > 1/12 (rejected)")

    # NC3: Non-associative order-5 loop with intercalate fails Quadrangle Criterion
    non_group_5 = [
        [0, 1, 2, 3, 4],
        [1, 0, 3, 4, 2],
        [2, 4, 0, 1, 3],
        [3, 2, 4, 0, 1],
        [4, 3, 1, 2, 0],
    ]
    check(len(find_intercalates(non_group_5)) >= 1, "NC3 must contain an intercalate")
    check(not satisfies_quadrangle_criterion(non_group_5), "NC3 must fail Quadrangle Criterion")
    neg_pass += 1
    print(f"  NC3 PASS (non-group loop rejected): order-5 intercalate square has {len(find_intercalates(non_group_5))} intercalate(s), Quadrangle=False")

    check(neg_pass == 3, "Expected 3/3 negative controls")
    print(f"\nALL CHECKS PASSED: groups=12/12, ge5_intercalate_switches=0/{total_ge5_switches}, controls={neg_pass}/3, floats=0, asserts=0")


if __name__ == "__main__":
    main()
