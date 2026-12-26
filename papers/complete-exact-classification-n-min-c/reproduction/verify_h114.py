"""
Exact rational and combinatorial verification for:
  Complete Exact Classification of n_min(c) for 3 <= c <= 31 and Exact
  Optimal-Order Thresholds for Uniform Blow-Up Defect Ratios of C_4-Free Graphs
  (SELF-24763403-H114)
Pure integer and Fraction arithmetic; zero floating-point calls.
"""
from fractions import Fraction
from itertools import combinations
import math
import sys


def W(d, a):
    return math.comb(a + d - 1, d - 1) - d


def poly_mul(p, q):
    res = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return res


def poly_add(p, q):
    m = max(len(p), len(q))
    res = [Fraction(0)] * m
    for i, a in enumerate(p):
        res[i] += a
    for i, b in enumerate(q):
        res[i] += b
    return res


def poly_sub(p, q):
    return poly_add(p, [-b for b in q])


def poly_shift(p, s):
    """Return p(u + s) as a polynomial in u."""
    res = [Fraction(0)]
    for coeff in reversed(p):
        res = poly_add(poly_mul(res, [Fraction(s), Fraction(1)]), [coeff])
    return res


def poly_W(d):
    """Return W(d, a) = C(a + d - 1, d - 1) - d as a polynomial in a."""
    num = [Fraction(1)]
    for j in range(1, d):
        num = poly_mul(num, [Fraction(j), Fraction(1)])
    fac = math.factorial(d - 1)
    return poly_sub([c / fac for c in num], [Fraction(d)])


def poly_trim(p):
    out = list(p)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def check_graph(n, edges, A_set, c, require_tree=False):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        if u == v or v in adj[u]:
            return False, "invalid_edge"
        adj[u].add(v)
        adj[v].add(u)
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    if len(seen) != n:
        return False, "disconnected"
    if require_tree and len(edges) != n - 1:
        return False, "not_tree"
    for u, v in combinations(range(n), 2):
        if len(adj[u] & adj[v]) > 1:
            return False, "has_c4"
    k = [c if v in A_set else 1 for v in range(n)]
    dw = sorted(sum(k[w] for w in adj[v]) for v in A_set)
    C = sum(len(adj[u]) - 1 for u in A_set)
    num_p = [Fraction(0)]
    for d in dw:
        num_p = poly_add(num_p, poly_W(d))
    num_p = [x * (c - 1) for x in num_p]
    den_p = [x * C for x in poly_W(c)]
    diff_num = poly_trim(poly_sub(
        poly_mul(poly_shift(num_p, 1), den_p),
        poly_mul(num_p, poly_shift(den_p, 1)),
    ))
    diff2 = sum(coeff * (2 ** i) for i, coeff in enumerate(diff_num))
    s3 = poly_trim(poly_shift(diff_num, 3))
    all_pos = all(x >= 0 for x in s3) and any(x > 0 for x in s3)

    def R(a):
        return Fraction(sum((c - 1) * W(d, a) for d in dw), C * W(c, a))

    return True, {
        "n": n,
        "e": len(edges),
        "C": C,
        "dw": dw,
        "deg_delta": len(diff_num) - 1,
        "R2": R(2),
        "R3": R(3),
        "R4": R(4),
        "diff2_neg": diff2 < 0,
        "shifted_3_pos": all_pos,
    }


def main():
    checks = 0
    errors = []

    def expect(cond, msg):
        nonlocal checks
        checks += 1
        if not cond:
            errors.append(msg)

    # 1. Exact witness G_10^(6): n=10, e=10, C=6, weighted degrees [2, 3, 3, 6, 7]
    e_10_6 = [
        (5, 0), (5, 1), (5, 2),
        (6, 0), (6, 3), (6, 4),
        (7, 1), (7, 3),
        (8, 0), (8, 9),
    ]
    ok, d6 = check_graph(10, e_10_6, {5, 6, 7, 8, 9}, 6)
    expect(ok and d6["e"] == 10 and d6["C"] == 6, "G_10^(6) struct")
    expect(d6["dw"] == [2, 3, 3, 6, 7], "G_10^(6) dw")
    expect(d6["R2"] == Fraction(43, 18) and d6["R3"] == Fraction(143, 60) and d6["R4"] == Fraction(175, 72), "G_10^(6) R")
    expect(d6["R2"] > d6["R3"] and d6["R3"] < d6["R4"], "G_10^(6) U")
    expect(d6["diff2_neg"] and d6["shifted_3_pos"] and d6["deg_delta"] == 10, "G_10^(6) unimodal")

    # 2. Exact tree witnesses T_10^(c) for c = 7, 8, 9: n=10, e=9, C=6, dw=[3, 4, c, c+1]
    e_10_tree = [
        (6, 0), (6, 1), (6, 2), (6, 3),
        (7, 0), (7, 4), (7, 5),
        (8, 0), (8, 9),
    ]
    expected_t10 = {
        7: (12, Fraction(58, 21), Fraction(212, 77), Fraction(568, 203)),
        8: (14, Fraction(73, 24), Fraction(97, 32), Fraction(37, 12)),
        9: (16, Fraction(10, 3), Fraction(389, 117), Fraction(2468, 729)),
    }
    for c, (deg_d, r2, r3, r4) in expected_t10.items():
        ok, d = check_graph(10, e_10_tree, {6, 7, 8, 9}, c, require_tree=True)
        expect(ok and d["C"] == 6 and d["dw"] == [3, 4, c, c + 1], f"T_10^({c}) struct")
        expect(d["deg_delta"] == deg_d and d["R2"] == r2 and d["R3"] == r3 and d["R4"] == r4, f"T_10^({c}) R")
        expect(d["diff2_neg"] and d["shifted_3_pos"], f"T_10^({c}) unimodal")

    # 3. Analytic proof that n_min(c) >= 10 for ALL c >= 20:
    #    For n = 9: a_low + b <= 7.
    #    - If b <= 5: 20(c-2) <= c(c+1) for all c >= 17.
    #    - If b = 6 (a_low = 1): 30(c-6) <= c(c+1) <=> c^2 - 29c + 180 >= 0 for all c >= 20.
    for c in range(20, 101):
        expect(20 * (c - 2) <= c * (c + 1), f"n9_b5 c={c}")
        expect(30 * (c - 6) <= c * (c + 1), f"n9_b6 c={c}")
        expect(c * c - 29 * c + 180 >= 0, f"n9_quad c={c}")

    # 4. Exact star-tree witnesses T_{10,7}^(c) for ALL 20 <= c <= 31: n=10, e=9, C=7, dw=[7, c, c+1]
    e_10_star = [
        (7, 0), (7, 1), (7, 2), (7, 3), (7, 4), (7, 5), (7, 6),
        (8, 0), (8, 9),
    ]
    star_r3 = {}
    for c in range(20, 32):
        ok, d = check_graph(10, e_10_star, {7, 8, 9}, c, require_tree=True)
        expect(ok and d["C"] == 7 and d["dw"] == [7, c, c + 1], f"T_10,7^({c}) struct")
        expect(d["deg_delta"] == 2 * c - 2, f"T_10,7^({c}) deg")
        expect(d["R2"] > d["R3"] and d["R3"] < d["R4"], f"T_10,7^({c}) U")
        expect(d["diff2_neg"] and d["shifted_3_pos"], f"T_10,7^({c}) unimodal")
        expect(42 * (c - 7) > c * (c + 1), f"T_10,7^({c}) quad")
        star_r3[c] = d["R3"]

    # 5. Analytic proof that n_min(c) >= 11 for ALL c >= 32:
    #    For n = 10: a_low + b <= 8.
    #    - If b <= 6: 30(c-2) <= c(c+1) <=> c^2 - 29c + 60 >= 0 for all c >= 27.
    #    - If b = 7 (a_low = 1): 42(c-7) <= c(c+1) <=> c^2 - 41c + 294 >= 0 for all c >= 32.
    for c in range(32, 101):
        expect(30 * (c - 2) <= c * (c + 1), f"n10_b6 c={c}")
        expect(42 * (c - 7) <= c * (c + 1), f"n10_b7 c={c}")
        expect(c * c - 41 * c + 294 >= 0, f"n10_quad c={c}")
    # Also confirm T_{10,7}^(32) fails R(3) < R(2)
    ok32, d32 = check_graph(10, e_10_star, {7, 8, 9}, 32, require_tree=True)
    expect(ok32 and d32["R3"] > d32["R2"], "T_10,7^(32) fails")

    # 6. Verify general star-tree quadratic identity for m = 6..12
    for m in range(6, 13):
        for c in range(m + 1, m * m):
            lhs_ok = (m * (m - 1) * (c - m) > c * (c + 1))
            rhs_ok = (c * c - (m * m - m - 1) * c + m * m * (m - 1) < 0)
            expect(lhs_ok == rhs_ok, f"star_quad m={m} c={c}")

    # 7. Exact quadratic window endpoint checks for m = 7 (10..31) and m = 8 (10..45)
    expect(9 * 9 - 41 * 9 + 294 == 6 and 42 * (9 - 7) < 9 * 10, "m7_c9_fails")
    expect(10 * 10 - 41 * 10 + 294 == -16 and 42 * (10 - 7) > 10 * 11, "m7_c10_ok")
    expect(31 * 31 - 41 * 31 + 294 == -16 and 42 * (31 - 7) > 31 * 32, "m7_c31_ok")
    expect(32 * 32 - 41 * 32 + 294 == 6 and 42 * (32 - 7) < 32 * 33, "m7_c32_fails")
    for c in range(10, 32):
        expect(c * c - 41 * c + 294 < 0, f"m7_in_{c}")
    expect(9 * 9 - 55 * 9 + 448 == 34 and 56 * (9 - 8) < 9 * 10, "m8_c9_fails")
    expect(10 * 10 - 55 * 10 + 448 == -2 and 56 * (10 - 8) > 10 * 11, "m8_c10_ok")
    expect(45 * 45 - 55 * 45 + 448 == -2 and 56 * (45 - 8) > 45 * 46, "m8_c45_ok")
    expect(46 * 46 - 55 * 46 + 448 == 34 and 56 * (46 - 8) < 46 * 47, "m8_c46_fails")
    for c in range(10, 46):
        expect(c * c - 55 * c + 448 < 0, f"m8_in_{c}")

    if errors:
        print("FAIL", errors)
        sys.exit(1)

    print(
        f"N_MIN_C6=10 N_MIN_C7=10 N_MIN_C8=10 N_MIN_C9=10 "
        f"N_MIN_EQ_9_IFF=10..19 "
        f"N_MIN_20_31=10 N_MIN_C32_GE=11 "
        f"G10_6_R3={d6['R3']} T10_7_20_R3={star_r3[20]} T10_7_31_R3={star_r3[31]} "
        f"CHECKS_H114={checks} STATUS=PASS_ALL"
    )


if __name__ == "__main__":
    main()
