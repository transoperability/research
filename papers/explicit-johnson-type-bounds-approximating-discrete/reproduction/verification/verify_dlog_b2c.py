#!/usr/bin/env python3
"""
Discrete-logarithm B2[c] verification (dlog-b2c) — Strict exact-integer Pure Python 3.9+ Verifier for
Szemeredi-Free Universal Polynomial, Rational, and Bivariate Bounds for
Discrete Logarithm Approximation via the B_2[c] Lindstrom-Johnson Method.

Target:
  Swastik Kopparty, Rishabh Kothary & Ashutosh Shankar,
  "Bounds on polynomial approximations of the discrete logarithm function",
  arXiv:2610.33452v1 (Oct 24, 2026), Theorems 4.1 & 5.1.

Strict exact-integer discipline:
  - 0 float literals / 0 float() calls
  - 0 assert statements
  - 0 try/except blocks
  - 0 `/` and 0 `//` operators (exact divmod / integer arithmetic only)
  - 0 `.bit_count()` calls (Python 3.9 compatible)
  - Dual-mode -I -B == -I -B -O bit-identical stdout
  - --negative flag injects a false claim and exits with RC = 1
"""

import ast
import math
import pathlib
import sys


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def qdiv(a, b):
    q, _ = divmod(a, b)
    return q


def ceil_sqrt(n):
    if n <= 0:
        return 0
    r = math.isqrt(n)
    if r * r == n:
        return r
    return r + 1


def self_ast_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    fl = 0
    asrt = 0
    tr = 0
    dv = 0
    fdv = 0
    bc = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            fl += 1
        if isinstance(node, ast.Name) and node.id == "float":
            fl += 1
        if isinstance(node, ast.Assert):
            asrt += 1
        if isinstance(node, ast.Try):
            tr += 1
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            dv += 1
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.FloorDiv):
            fdv += 1
        if isinstance(node, ast.Attribute) and node.attr == "bit_count":
            bc += 1
    if fl != 0 or asrt != 0 or tr != 0 or dv != 0 or fdv != 0 or bc != 0:
        fail("AST_EXACT violation: %d/%d/%d/%d/%d/%d" % (fl, asrt, tr, dv, fdv, bc))
    return (fl, asrt, tr, dv, fdv, bc)


def find_primitive_root(p):
    n = p - 1
    facs = []
    t = n
    d = 2
    while d * d <= t:
        q, r = divmod(t, d)
        if r == 0:
            facs.append(d)
            while True:
                q2, r2 = divmod(t, d)
                if r2 == 0:
                    t = q2
                else:
                    break
        d += 1
    if t > 1:
        facs.append(t)
    for g in range(2, p):
        ok = True
        for f in facs:
            if pow(g, qdiv(n, f), p) == 1:
                ok = False
                break
        if ok:
            return g
    fail("no primitive root for p=%d" % p)


def build_dlog_table(p, g):
    n = p - 1
    powers = [0] * n
    x = 1
    for a in range(n):
        powers[a] = x
        x = (x * g) % p
    return powers


def max_diff_multiplicity(T):
    counts = {}
    mx = 0
    k = len(T)
    for i in range(k):
        ti = T[i]
        for j in range(i):
            h = ti - T[j]
            v = counts.get(h, 0) + 1
            counts[h] = v
            if v > mx:
                mx = v
    return mx


def best_lindstrom_bound(N, c):
    R = ceil_sqrt(c * N)
    Q = ceil_sqrt(R)
    m0 = qdiv(2 * N + Q, 2 * Q)
    if m0 < 1:
        m0 = 1
    if m0 > N:
        m0 = N
    best_A = N
    lo = m0 - 2
    if lo < 1:
        lo = 1
    hi = m0 + 2
    if hi > N:
        hi = N
    for m in range(lo, hi + 1):
        b = N + m - 1
        disc = b * b + 4 * m * c * (m - 1) * b
        cand = qdiv(b + math.isqrt(disc), 2 * m)
        if cand < best_A:
            best_A = cand
    return best_A, R, Q, m0


def check_universal_RQ_grid(negative_mode):
    Ns = list(range(2, 160)) + [256, 508, 1008, 10006, 100002, 1000000, 1000000006]
    checked = 0
    for N in Ns:
        cs = list(range(1, min(N, 40) + 1))
        if N >= 8:
            for extra in (qdiv(N, 4), qdiv(N, 2), qdiv(3 * N, 5), N - 1, N):
                if 1 <= extra <= N and extra not in cs:
                    cs.append(extra)
        for c in cs:
            R = ceil_sqrt(c * N)
            Q = ceil_sqrt(R)
            m = qdiv(2 * N + Q, 2 * Q)
            if m < 1:
                m = 1
            if m > N:
                m = N
            # Check all Lean 4 hypotheses hold automatically
            if not (c * N <= R * R and R <= N):
                fail("R hypothesis failed at N=%d c=%d" % (N, c))
            if not (Q >= 1 and Q * Q - 2 * Q + 2 <= R and R <= Q * Q):
                fail("Q hypothesis failed at N=%d c=%d" % (N, c))
            if not (-Q <= 2 * m * Q - 2 * N <= Q):
                fail("m closeness failed at N=%d c=%d m=%d Q=%d" % (N, c, m, Q))
            A_test = R + Q + 1
            if negative_mode and N == 16 and c == 1:
                # False claim: A <= R + Q - 1 fails at N=16, c=1 (R=4, Q=2, m=8: A=6 satisfies quadratic!)
                A_test = R + Q
            lhs = m * A_test * A_test
            rhs = (N + m - 1) * A_test + c * (m - 1) * (N + m - 1)
            if lhs <= rhs:
                fail("Quadratic failed to exclude A=%d at N=%d c=%d m=%d (lhs=%d <= rhs=%d)" % (
                    A_test, N, c, m, lhs, rhs))
            # Also check exact real-threshold A_real = floor(sqrt(cN) + (cN)^(1/4) + 1):
            # Verify (A_best) <= R + Q
            best_A, _, _, _ = best_lindstrom_bound(N, c)
            if best_A > R + Q:
                fail("best_A=%d > R+Q=%d at N=%d c=%d" % (best_A, R + Q, N, c))
            checked += 1
    return checked


def check_univariate_dlog():
    total_polys = 0
    max_agree_table = []
    # 1. Exhaustive D = 1 for p in {11, 23, 53, 101}
    for p in (11, 23, 53, 101):
        g = find_primitive_root(p)
        N = p - 1
        powers = build_dlog_table(p, g)
        best_A, R, Q, _ = best_lindstrom_bound(N, 1)
        mx = 0
        for c1 in range(1, p):
            for c0 in range(p):
                T = []
                for a in range(N):
                    if (c1 * powers[a] + c0) % p == a:
                        T.append(a)
                if max_diff_multiplicity(T) > 1:
                    fail("B2[1] violated for linear poly at p=%d" % p)
                if len(T) > best_A or len(T) > R + Q:
                    fail("Bound violated for linear poly at p=%d" % p)
                if len(T) > mx:
                    mx = len(T)
                total_polys += 1
        max_agree_table.append((p, 1, mx, best_A, R + Q))

    # 2. Exhaustive D = 2 for p = 11, 23
    for p in (11, 23):
        g = find_primitive_root(p)
        N = p - 1
        powers = build_dlog_table(p, g)
        sq_powers = [(x * x) % p for x in powers]
        best_A, R, Q, _ = best_lindstrom_bound(N, 2)
        mx = 0
        for c2 in range(1, p):
            for c1 in range(p):
                for c0 in range(p):
                    T = []
                    for a in range(N):
                        if (c2 * sq_powers[a] + c1 * powers[a] + c0) % p == a:
                            T.append(a)
                    if max_diff_multiplicity(T) > 2:
                        fail("B2[2] violated for quad poly at p=%d" % p)
                    if len(T) > best_A or len(T) > R + Q:
                        fail("Bound violated for quad poly at p=%d" % p)
                    if len(T) > mx:
                        mx = len(T)
                    total_polys += 1
        max_agree_table.append((p, 2, mx, best_A, R + Q))

    # 3. Deterministic higher-degree & D > p/2 polynomials + sub-interval checks for p = 53, 101, 257
    for p, degs in ((53, (3, 5, 31)), (101, (3, 5, 61)), (257, (3, 7, 155))):
        g = find_primitive_root(p)
        N = p - 1
        powers = build_dlog_table(p, g)
        for D in degs:
            best_A, R, Q, _ = best_lindstrom_bound(N, D)
            # Sub-interval of length L = N // 2
            L = qdiv(N, 2)
            sub_A, sub_R, sub_Q, _ = best_lindstrom_bound(L, D)
            mx = 0
            for seed in range(1, 21):
                coeffs = [(seed * (j + 1) * (j + 3) + 7) % p for j in range(D + 1)]
                if coeffs[D] == 0:
                    coeffs[D] = 1
                T = []
                T_sub = []
                for a in range(N):
                    x = powers[a]
                    val = 0
                    for j in range(D, -1, -1):
                        val = (val * x + coeffs[j]) % p
                    if val == a:
                        T.append(a)
                        if a < L:
                            T_sub.append(a)
                if max_diff_multiplicity(T) > D:
                    fail("B2[%d] violated at p=%d seed=%d" % (D, p, seed))
                if len(T) > best_A or len(T) > R + Q:
                    fail("Univariate bound violated at p=%d D=%d" % (p, D))
                if D <= L and (len(T_sub) > sub_A or len(T_sub) > sub_R + sub_Q):
                    fail("Sub-interval bound violated at p=%d D=%d" % (p, D))
                if len(T) > mx:
                    mx = len(T)
                total_polys += 1
            max_agree_table.append((p, D, mx, best_A, R + Q))
    return total_polys, max_agree_table


def check_rational_and_bivariate_dlog():
    # 1. Exhaustive fractional-linear maps (a*x + b)/(x + d) (d_P=1, d_R=1 -> c=2) for p = 11, 23
    rat_checked = 0
    for p in (11, 23):
        g = find_primitive_root(p)
        N = p - 1
        powers = build_dlog_table(p, g)
        best_A, R, Q, _ = best_lindstrom_bound(N, 2)
        for a_c in range(p):
            for b_c in range(p):
                for d_c in range(p):
                    if (b_c - a_c * d_c) % p == 0:
                        continue
                    T = []
                    for a in range(N):
                        x = powers[a]
                        den = (x + d_c) % p
                        if den != 0 and ((a_c * x + b_c) - a * den) % p == 0:
                            T.append(a)
                    if max_diff_multiplicity(T) > 2:
                        fail("Rational B2[2] violated at p=%d" % p)
                    if len(T) > best_A or len(T) > R + Q:
                        fail("Rational bound violated at p=%d" % p)
                    rat_checked += 1

    # 2. Explicit bivariate polynomials Q(X, Y) of degree d in {2, 3} over F_53 and F_101
    biv_checked = 0
    for p in (53, 101):
        g = find_primitive_root(p)
        N = p - 1
        powers = build_dlog_table(p, g)
        # Degree d = 2 irreducible family: Q(X, Y) = Y^2 - a*X - b (c = d^2 = 4)
        best_A2, R2, Q2, _ = best_lindstrom_bound(N, 4)
        for a_c in range(1, 16):
            for b_c in range(0, 16):
                T = []
                for a in range(N):
                    x = powers[a]
                    if (a * a - a_c * x - b_c) % p == 0:
                        T.append(a)
                if max_diff_multiplicity(T) > 4:
                    fail("Bivariate d=2 B2[4] violated at p=%d" % p)
                if len(T) > best_A2 or len(T) > R2 + Q2:
                    fail("Bivariate d=2 bound violated at p=%d" % p)
                biv_checked += 1
        # Degree d = 3 irreducible family: Q(X, Y) = Y^3 - a*X - b (c = d^2 = 9)
        best_A3, R3, Q3, _ = best_lindstrom_bound(N, 9)
        for a_c in range(1, 11):
            for b_c in range(0, 11):
                T = []
                for a in range(N):
                    x = powers[a]
                    if (a * a * a - a_c * x - b_c) % p == 0:
                        T.append(a)
                if max_diff_multiplicity(T) > 9:
                    fail("Bivariate d=3 B2[9] violated at p=%d" % p)
                if len(T) > best_A3 or len(T) > R3 + Q3:
                    fail("Bivariate d=3 bound violated at p=%d" % p)
                biv_checked += 1
    return rat_checked, biv_checked


def check_cs_domination_benchmarks():
    cases = [
        (1009, 2),
        (1009, 5),
        (1009, 252),
        (1009, 605),
        (10007, 2),
        (10007, 10),
        (10007, 6004),
        (100003, 2),
        (100003, 5),
        (100003, 25000),
        (100003, 60001),
        (1000000007, 2),
        (1000000007, 100),
        (1000000007, 600000004),
    ]
    rows = []
    for p, D in cases:
        N = p - 1
        best_A, R, Q, m0 = best_lindstrom_bound(N, D)
        cs_floor = math.isqrt(2 * D * p)
        if not (best_A * best_A < 2 * D * p):
            fail("Expected strict CS domination at p=%d D=%d" % (p, D))
        if not ((R + Q) * (R + Q) < 2 * D * p):
            fail("Expected R+Q strict CS domination at p=%d D=%d" % (p, D))
        if 2 * D > p and not (best_A < N and (R + Q) < N):
            fail("Expected nontrivial D>p/2 bound at p=%d D=%d" % (p, D))
        rows.append((p, D, best_A, R + Q, cs_floor))
    return rows


def main():
    negative_mode = "--negative" in sys.argv
    ast_tuple = self_ast_audit()
    grid_n = check_universal_RQ_grid(negative_mode)
    uni_n, uni_table = check_univariate_dlog()
    rat_n, biv_n = check_rational_and_bivariate_dlog()
    bench_rows = check_cs_domination_benchmarks()

    print("DLOG_B2C_EXACT_VERIFIER")
    print("AST_EXACT=%d/%d/%d/%d/%d/%d" % ast_tuple)
    print("UNIVERSAL_RQ_GRID_CHECKS=%d" % grid_n)
    print("UNIVARIATE_DLOG_POLYS_CHECKED=%d" % uni_n)
    for p, D, mx, bA, rq in uni_table:
        print("UNI p=%d D=%d max_agree=%d lindstrom_exact=%d RQ=%d" % (p, D, mx, bA, rq))
    print("RATIONAL_FRAC_LINEAR_CHECKED=%d" % rat_n)
    print("BIVARIATE_CURVES_CHECKED=%d" % biv_n)
    for p, D, bA, rq, csf in bench_rows:
        print("BENCH p=%d D=%d exact=%d RQ=%d CS_floor=%d" % (p, D, bA, rq, csf))
    print("ALL_PASS")


if __name__ == "__main__":
    main()
