"""Exact pure-integer verification for:
Compact Profile Switching in C4-Free Graphs:
Exact Sharp Two-Hub Witness G_{11,12} (c=7) and Single-Hub Witness G_{14,14} (c=10).

Uses only Python standard library exact integer and Fraction arithmetic.
No floating-point operations and zero runtime-abort checks.
"""

from fractions import Fraction
from itertools import combinations
from math import comb, gcd, lcm


def W(d, a):
    return comb(a + d - 1, a) - d


def is_connected(adj):
    n = len(adj)
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == n


def is_c4_free(adj):
    n = len(adj)
    for i in range(n):
        for j in range(i + 1, n):
            if len(adj[i] & adj[j]) >= 2:
                return False
    return True


def make_adj(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    return adj


def defect_ratio_from_graph(adj, A, c, a):
    Aset = set(A)
    C = sum(len(adj[u]) - 1 for u in A)
    total = sum(W(sum(c if w in Aset else 1 for w in adj[v]), a) for v in A)
    return Fraction(c - 1, C * W(c, a)) * total


def poly_trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def poly_mul(p, q):
    res = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return poly_trim(res)


def poly_add(p, q, s=1):
    m = max(len(p), len(q))
    res = [Fraction(0)] * m
    for i, a in enumerate(p):
        res[i] += a
    for i, b in enumerate(q):
        res[i] += s * b
    return poly_trim(res)


def poly_shift(p, shift):
    res = [Fraction(0)]
    for coeff in reversed(p):
        res = poly_mul(res, [Fraction(shift), Fraction(1)])
        res[0] += coeff
    return poly_trim(res)


def poly_eval(p, x):
    acc = Fraction(0)
    for coeff in reversed(p):
        acc = acc * x + coeff
    return acc


def poly_W(d):
    p = [Fraction(1)]
    fact = 1
    for j in range(1, d):
        p = poly_mul(p, [Fraction(j), Fraction(1)])
        fact *= j
    p = [x / fact for x in p]
    p[0] -= d
    return poly_trim(p)


def poly_div_linear(p, r):
    n = len(p)
    q = [Fraction(0)] * (n - 1)
    rem = p[-1]
    for i in range(n - 2, -1, -1):
        q[i] = rem
        rem = p[i] + r * rem
    return poly_trim(q), rem


def cert_difference_poly(degs, c):
    N = [Fraction(0)]
    for d in degs:
        N = poly_add(N, poly_W(d))
    D = poly_W(c)
    diff = poly_add(
        poly_mul(poly_shift(N, 1), D),
        poly_mul(N, poly_shift(D, 1)),
        s=-1,
    )
    q1, rem1 = poly_div_linear(diff, Fraction(0))
    q2, rem2 = poly_div_linear(q1, Fraction(1))
    du = poly_shift(q2, 3)
    den = 1
    for x in du:
        den = lcm(den, x.denominator)
    icoeffs = [int(x * den) for x in du]
    g = 0
    for x in icoeffs:
        g = gcd(g, abs(x))
    icoeffs = [x // g for x in icoeffs]
    scale = Fraction(g, den)
    return diff, q2, icoeffs, scale, (rem1 == 0 and rem2 == 0)


def main():
    checks = 0
    errors = 0

    def check(cond, msg):
        nonlocal checks, errors
        checks += 1
        if not cond:
            errors += 1
            print(f"FAIL: {msg}")

    # 1. Verify G_{11,12} at c=7
    g11_edges = [
        (0, 1), (1, 2),
        (0, 3), (3, 5), (3, 6), (3, 7),
        (0, 4), (4, 8), (4, 9), (4, 10),
        (5, 6), (5, 8),
    ]
    g11 = make_adj(11, g11_edges)
    check(len(g11_edges) == 12, "G_{11,12} edge count")
    check(is_connected(g11), "G_{11,12} connected")
    check(is_c4_free(g11), "G_{11,12} C4-free")
    check(min(len(x) for x in g11) == 1, "G_{11,12} min degree 1")
    check(sorted(len(x) for x in g11) == [1, 1, 1, 1, 2, 2, 2, 3, 3, 4, 4], "G_{11,12} sorted deg")
    degs11 = [len(g11[i]) for i in range(11)]
    check(degs11 == [3, 2, 1, 4, 4, 3, 2, 1, 2, 1, 1], f"G_{{11,12}} degree seq {degs11}")

    A1 = (1, 2, 3, 4)
    A2 = (1, 2, 4, 5)
    A3 = (1, 2, 4, 5, 7)

    # Check exact Table 1 values and shifted degree-10 positivity certificates
    p1_expected = [203212800, 671398560, 533531520, 209805644, 49875596,
                   7792131, 826869, 59586, 2814, 79, 1]
    p2_expected = [423360000, 880891200, 613269360, 225648884, 51632036,
                   7895451, 829389, 59586, 2814, 79, 1]

    for label, A, degs, C_exp, p_exp, r_exp in [
        ("A1", A1, [4, 4, 7, 8], 7, p1_expected,
         [Fraction(122, 49), Fraction(1326, 539), Fraction(3522, 1421), Fraction(8058, 3185)]),
        ("A2", A2, [3, 4, 7, 8], 6, p2_expected,
         [Fraction(58, 21), Fraction(212, 77), Fraction(568, 203), Fraction(187, 65)]),
    ]:
        Aset = set(A)
        dks = sorted(sum(7 if w in Aset else 1 for w in g11[v]) for v in A)
        C = sum(len(g11[v]) - 1 for v in A)
        check(dks == degs and C == C_exp, f"{label} weighted degrees/C mismatch")
        for idx, a in enumerate([2, 3, 4, 5]):
            check(defect_ratio_from_graph(g11, A, 7, a) == r_exp[idx], f"{label} R({a})")
        check(r_exp[0] > r_exp[1] < r_exp[2] < r_exp[3], f"{label} U-shape at 2,3,4,5")

        diff_p, q2_p, icoeffs, scale, exact_div = cert_difference_poly(degs, 7)
        check(exact_div, f"{label} exact divisibility by a(a-1)")
        check(icoeffs == p_exp, f"{label} cert poly mismatch")
        check(len(icoeffs) == 11 and all(x > 0 for x in icoeffs), f"{label} all 11 coeffs positive")

        # Spot check polynomial identity against graph defect ratios for a in 2..20
        for a in range(2, 21):
            lhs = defect_ratio_from_graph(g11, A, 7, a + 1) - defect_ratio_from_graph(g11, A, 7, a)
            rhs = Fraction(6, C_exp * W(7, a) * W(7, a + 1)) * poly_eval(diff_p, Fraction(a))
            check(lhs == rhs, f"{label} diff identity at a={a}")
            if a >= 3:
                check(lhs > 0, f"{label} strict increase at a={a}")

    # Check A3 leaf-color duplicate of A2
    for a in range(2, 16):
        check(defect_ratio_from_graph(g11, A3, 7, a) == defect_ratio_from_graph(g11, A2, 7, a),
              f"A3 duplicates A2 at a={a}")

    # Complete exhaustive scan of all 2^11 - 2 = 2046 proper non-empty subsets of G_{11,12} at c=7
    total_subsets = 0
    u3_subsets = []
    for sz in range(1, 11):
        for A in combinations(range(11), sz):
            total_subsets += 1
            C = sum(len(g11[u]) - 1 for u in A)
            if C <= 0:
                continue
            Aset = set(A)
            dks = tuple(sorted(sum(7 if w in Aset else 1 for w in g11[v]) for v in A))
            r2 = Fraction(6, C * W(7, 2)) * sum(W(d, 2) for d in dks)
            r3 = Fraction(6, C * W(7, 3)) * sum(W(d, 3) for d in dks)
            if r2 > r3:
                r4 = Fraction(6, C * W(7, 4)) * sum(W(d, 4) for d in dks)
                if r3 < r4:
                    vals = [Fraction(6, C * W(7, a)) * sum(W(d, a) for d in dks) for a in range(2, 16)]
                    if all(vals[i + 1] > vals[i] for i in range(2, len(vals) - 1)):
                        u3_subsets.append(A)
    check(total_subsets == 2046, "G_{11,12} total proper non-empty subsets == 2046")
    check(u3_subsets == [A1, A2, A3], f"G_{{11,12}} U3 subset list {u3_subsets}")

    # Check non-isomorphism of (G_{11,12}, A1) vs (G_{11,12}, A2) via degree multiset of A
    check(sorted(len(g11[v]) for v in A1) != sorted(len(g11[v]) for v in A2),
          "A1 and A2 have distinct degree multisets")

    # 2. Verify single-hub lower bound q_m(c) > 0 => m >= 6 and c >= 10
    for c in range(3, 10):
        for m in range(2, c):
            q_val = m * (m - 1) * (c - m) - c * (c + 1)
            check(q_val <= 0, f"q_{m}({c}) > 0 unexpectedly")
    for m in range(2, 6):
        for c in range(m + 1, 61):
            q_val = m * (m - 1) * (c - m) - c * (c + 1)
            check(q_val < 0, f"m={m} c={c} q_val={q_val}")

    # 3. Verify unicyclic single-hub witness G_{14,14} at c=10
    g14_edges = [
        (0, 1), (1, 2),
        (0, 3), (0, 4), (3, 4),
        (3, 5), (3, 6), (3, 7), (3, 8),
        (4, 9), (4, 10), (4, 11), (4, 12), (4, 13),
    ]
    g14 = make_adj(14, g14_edges)
    check(len(g14_edges) == 14, "G_{14,14} edge count")
    check(is_connected(g14), "G_{14,14} connected")
    check(is_c4_free(g14), "G_{14,14} C4-free")

    B1 = (1, 2, 3)
    B2 = (1, 2, 4)
    for label, B, degs, C_exp, r_exp in [
        ("B1", B1, [6, 10, 11], 6, [Fraction(23, 6), Fraction(107, 28), Fraction(363, 94)]),
        ("B2", B2, [7, 10, 11], 7, [Fraction(121, 35), Fraction(843, 245), Fraction(5694, 1645)]),
    ]:
        Bset = set(B)
        dks = sorted(sum(10 if w in Bset else 1 for w in g14[v]) for v in B)
        C = sum(len(g14[v]) - 1 for v in B)
        check(dks == degs and C == C_exp, f"{label} weighted degrees/C mismatch")
        for idx, a in enumerate([2, 3, 4]):
            check(defect_ratio_from_graph(g14, B, 10, a) == r_exp[idx], f"{label} R({a})")
        check(r_exp[0] > r_exp[1] < r_exp[2], f"{label} U-shape at 2,3,4")
        diff_p, _, icoeffs, _, exact_div = cert_difference_poly(degs, 10)
        check(exact_div, f"{label} exact divisibility by a(a-1)")
        check(len(icoeffs) == 17 and all(x > 0 for x in icoeffs),
              f"{label} all 17 coeffs positive (len={len(icoeffs)}, min={min(icoeffs)})")
        for a in range(3, 18):
            lhs = defect_ratio_from_graph(g14, B, 10, a + 1) - defect_ratio_from_graph(g14, B, 10, a)
            check(lhs > 0, f"{label} strict increase at a={a}")

    # Print polynomial info for G_{14,14} and summary
    print(f"G11_12=(11,12,c=7) U3_SUBSETS=3 DISTINCT_PROFILES=2 CERT_DEG=10")
    print(f"G14_14=(14,14,c=10) DISTINCT_PROFILES=2 CERT_DEG=16")
    print(f"SINGLE_HUB_FLOOR=(c=10,n=14) checks={checks} errors={errors} STATUS={'PASS' if errors == 0 else 'FAIL'}")


if __name__ == "__main__":
    main()
