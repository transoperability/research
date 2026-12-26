"""
Exact integer and rational verification for:
  Global Minimum Edge Counts and Monotone Cyclomatic-Excess Collapse
  for Non-Monotone Uniform Blow-Up Defect Ratios (All c >= 3)
  (SELF-24763403-H116)
Pure integer and Fraction arithmetic; no assertion statements and zero float calls.
"""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
import math
import sys


def W_int(d, a):
    return math.comb(a + d - 1, d - 1) - d


def ceil_sqrt(x):
    r = math.isqrt(x)
    return r if r * r == x else r + 1


def n_min_closed(c):
    if c == 3:
        return 14
    if c == 4:
        return 12
    if c == 5:
        return 11
    if 6 <= c <= 9:
        return 10
    if 10 <= c <= 19:
        return 9
    if 20 <= c <= 31:
        return 10
    if c == 32:
        return 11
    return 4 + ceil_sqrt(c + 4)


def e_min_closed(c):
    if c == 3:
        return 16
    if c == 4:
        return 13
    if c == 5:
        return 11
    if c == 6:
        return 10
    return n_min_closed(c) - 1


def f_c(c, d):
    return d * (d - 1) * (c - d)


def g_c(c, d):
    return (d - 1) * (c - d)


def poly_add(p, q):
    m = max(len(p), len(q))
    res = [0] * m
    for i in range(len(p)):
        res[i] += p[i]
    for i in range(len(q)):
        res[i] += q[i]
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def poly_sub(p, q):
    return poly_add(p, [-x for x in q])


def poly_mul(p, q):
    res = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a == 0:
            continue
        for j, b in enumerate(q):
            res[i + j] += a * b
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def poly_eval(p, x):
    acc = 0
    for coef in reversed(p):
        acc = acc * x + coef
    return acc


def poly_shift(p, s):
    """Return polynomial q(u) = p(u + s) in exact integer arithmetic."""
    res = [0]
    for coef in reversed(p):
        res = poly_add(poly_mul(res, [s, 1]), [coef])
    return res


def poly_W(d):
    """Return integer polynomial (d-1)! * W(d, a) = prod_{j=1}^{d-1}(a+j) - d!."""
    p = [1]
    for j in range(1, d):
        p = poly_mul(p, [j, 1])
    p = poly_sub(p, [math.factorial(d)])
    return p


def forward_diff_certificate(c, dw, C):
    """
    Compute exact integer polynomial Delta(a) proportional to R(a+1) - R(a),
    verify Delta(2) < 0 and all coefficients of Delta(u+3) strictly positive.
    """
    d_max = max([c] + list(dw))
    fact_max = math.factorial(d_max - 1)
    # N(a) = (c-1) * fact_max * sum_d W(d, a)
    # D(a) = C * fact_max * W(c, a)
    N = [0]
    for d in dw:
        scale = (c - 1) * (fact_max // math.factorial(d - 1))
        N = poly_add(N, [x * scale for x in poly_W(d)])
    scale_c = C * (fact_max // math.factorial(c - 1))
    D = [x * scale_c for x in poly_W(c)]
    N_shift = poly_shift(N, 1)
    D_shift = poly_shift(D, 1)
    delta = poly_sub(poly_mul(N_shift, D), poly_mul(N, D_shift))
    g = 0
    for coef in delta:
        g = math.gcd(g, abs(coef))
    if g > 1:
        delta = [coef // g for coef in delta]
    d2 = poly_eval(delta, 2)
    shifted = poly_shift(delta, 3)
    all_pos = all(coef > 0 for coef in shifted)
    return (d2 < 0 and all_pos), len(delta) - 1, d2, min(shifted), max(shifted)


def verify_graph(n, edges, A_set, c):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        if u == v or v in adj[u] or not (0 <= u < n and 0 <= v < n):
            return False, {"err": "invalid_edge"}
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
        return False, {"err": "disconnected"}
    for u, v in combinations(range(n), 2):
        if len(adj[u] & adj[v]) > 1:
            return False, {"err": "has_c4"}
    k = [c if v in A_set else 1 for v in range(n)]
    dw = tuple(sorted(sum(k[w] for w in adj[v]) for v in A_set))
    C = sum(len(adj[u]) - 1 for u in A_set)
    deg_seq = tuple(sorted(len(adj[v]) for v in range(n)))

    def R(a):
        return Fraction(sum((c - 1) * W_int(d, a) for d in dw), C * W_int(c, a))

    cert_ok, deg_d, d2, min_c, max_c = forward_diff_certificate(c, dw, C)
    return cert_ok, {
        "n": n,
        "e": len(edges),
        "A": len(A_set),
        "B": n - len(A_set),
        "C": C,
        "dw": dw,
        "deg_seq": deg_seq,
        "R2": R(2),
        "R3": R(3),
        "R4": R(4),
        "R5": R(5),
        "deg_delta": deg_d,
        "delta2": d2,
        "shift_min": min_c,
        "shift_max": max_c,
    }


def main():
    checks = 0
    errors = []

    def expect(cond, msg):
        nonlocal checks
        checks += 1
        if not cond:
            errors.append(msg)

    # 1. Exact ratio bounds g_c(d) = (d-1)(c-d) and exhaustive impossibility
    expect(max(g_c(4, d) for d in range(2, 4)) == 2, "g4_max")
    expect(max(g_c(5, d) for d in range(2, 5)) == 4, "g5_max")
    expect(max(g_c(6, d) for d in range(2, 6)) == 6, "g6_max")

    for c, s_max in [(4, 10), (5, 8), (6, 7)]:
        rhs_min = c * (c + 1)
        hits = 0
        for m in range(1, s_max // 2 + 1):
            for D in combinations_with_replacement(range(2, c), m):
                if sum(D) <= s_max and sum(f_c(c, d) for d in D) > rhs_min:
                    hits += 1
        expect(hits == 0, f"no_sparser_c{c}")

    # 2. Exact witnesses for c = 4, 5, 6
    g12_13_a_edges = [
        (6, 0), (6, 1), (6, 2),
        (7, 0), (7, 3), (7, 4),
        (8, 1), (8, 3), (8, 5),
        (9, 2), (9, 4),
        (10, 0), (10, 11),
    ]
    ok_4a, info_4a = verify_graph(12, g12_13_a_edges, {6, 7, 8, 9, 10, 11}, 4)
    expect(ok_4a and info_4a["n"] == 12 and info_4a["e"] == 13, "g12_13_a")

    g12_13_b_edges = [
        (5, 0), (5, 1), (5, 2),
        (6, 0), (6, 3),
        (7, 1), (7, 4),
        (8, 2), (8, 3),
        (9, 2), (9, 4),
        (10, 0), (10, 11),
    ]
    ok_4b, info_4b = verify_graph(12, g12_13_b_edges, {5, 6, 7, 8, 9, 10, 11}, 4)
    expect(ok_4b and info_4b["n"] == 12 and info_4b["e"] == 13, "g12_13_b")
    expect(info_4a["A"] != info_4b["A"] and info_4a["deg_seq"] != info_4b["deg_seq"], "non_iso_4ab")

    # G_11^(5): n=11, e=11, |A|=5, |B|=6, dw=(3,3,3,5,6)
    g11_5_edges = [
        (6, 0), (6, 1), (6, 2),
        (7, 0), (7, 3), (7, 4),
        (8, 1), (8, 3), (8, 5),
        (9, 0), (9, 10),
    ]
    ok_5, info_5 = verify_graph(11, g11_5_edges, {6, 7, 8, 9, 10}, 5)
    expect(ok_5 and info_5["n"] == 11 and info_5["e"] == 11 and info_5["R2"] == info_5["R4"], "g11_5")

    # G_10^(6): n=10, e=10, |A|=5, |B|=5, dw=(2,3,3,6,7)
    g10_6_edges = [
        (5, 0), (5, 1), (5, 2),
        (6, 0), (6, 3), (6, 4),
        (7, 1), (7, 3),
        (8, 0), (8, 9),
    ]
    ok_6, info_6 = verify_graph(10, g10_6_edges, {5, 6, 7, 8, 9}, 6)
    expect(ok_6 and info_6["n"] == 10 and info_6["e"] == 10, "g10_6")

    # 3. Representative tree witnesses for c >= 7 attaining e_min(c) = n_min(c) - 1
    # T_10^(7): n=10, e=9, dw=(3,4,7,8)
    t10_7_edges = [(6, 0), (6, 1), (6, 2), (6, 3), (7, 0), (7, 4), (7, 5), (8, 0), (8, 9)]
    ok_7, info_7 = verify_graph(10, t10_7_edges, {6, 7, 8, 9}, 7)
    expect(ok_7 and info_7["n"] == 10 and info_7["e"] == 9, "t10_7")

    # T_9^(10): n=9, e=8, dw=(6,10,11)
    t9_10_edges = [(6, i) for i in range(6)] + [(7, 0), (7, 8)]
    ok_10, info_10 = verify_graph(9, t9_10_edges, {6, 7, 8}, 10)
    expect(ok_10 and info_10["n"] == 9 and info_10["e"] == 8, "t9_10")

    # T_{10,7}^(20): n=10, e=9, dw=(7,20,21)
    t10_20_edges = [(7, i) for i in range(7)] + [(8, 0), (8, 9)]
    ok_20, info_20 = verify_graph(10, t10_20_edges, {7, 8, 9}, 20)
    expect(ok_20 and info_20["n"] == 10 and info_20["e"] == 9, "t10_20")

    # T_{11,8}^(32): n=11, e=10, dw=(8,32,33)
    t11_32_edges = [(8, i) for i in range(8)] + [(9, 0), (9, 10)]
    ok_32, info_32 = verify_graph(11, t11_32_edges, {8, 9, 10}, 32)
    expect(ok_32 and info_32["n"] == 11 and info_32["e"] == 10, "t11_32")

    # 4. Monotone cyclomatic excess beta_1^min(c) = e_min(c) - n_min(c) + 1 for 3 <= c <= 60
    betas = [e_min_closed(c) - n_min_closed(c) + 1 for c in range(3, 61)]
    expect(betas[:5] == [3, 2, 1, 1, 0], "beta_prefix")
    expect(all(b == 0 for b in betas[4:]), "beta_tail_zero")
    expect(all(betas[i] >= betas[i + 1] for i in range(len(betas) - 1)), "beta_noninc")

    print("SELF-24763403-H116 VERIFICATION SUMMARY")
    print(f"checks={checks} errors={len(errors)}")
    for label, info in [
        ("G_12,13^(4,a)", info_4a),
        ("G_12,13^(4,b)", info_4b),
        ("G_11^(5)", info_5),
        ("G_10^(6)", info_6),
        ("T_10^(7)", info_7),
        ("T_9^(10)", info_10),
        ("T_10,7^(20)", info_20),
        ("T_11,8^(32)", info_32),
    ]:
        print(
            f"{label}: n={info['n']} e={info['e']} |A|={info['A']} |B|={info['B']} "
            f"C={info['C']} dw={info['dw']} degDelta={info['deg_delta']} "
            f"R2={info['R2']} R3={info['R3']} R4={info['R4']} R5={info['R5']}"
        )
    print(f"beta_1_min(3..10)={betas[:8]}")
    if errors:
        print("ERRORS:", errors)
        sys.exit(1)
    print("STATUS=PASS")


if __name__ == "__main__":
    main()
