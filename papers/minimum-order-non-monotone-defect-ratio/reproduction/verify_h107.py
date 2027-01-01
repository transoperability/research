"""Exact dual-mode verifier for minimum-order non-monotone defect ratios (v1.0.1).

Verifies:
1. Exact UB - F = D_twin + D_block identity for K_3(1,2,5) and P_4(1,2,5,1), plus W(1,a)=0.
2. Exact single-term ratio check: W(3,a)/W(2,a) = 3, 7/2, 4, 9/2 for a = 2..5 (strictly increasing).
3. Exact star monotonicity formula on K_{1,s} (s = 2, 3, 4) across sample vectors (k0 >= 2).
4. Exact Vandermonde-factorization STP2 spot check for g_a(d) = sum c_r(d) b_r(a) (2 <= d,a <= 8).
5. Global exact sign certification (all integers a >= 2 via Cauchy root bound on the forward
   difference numerator Delta(a)) for ALL sorted K_3 blow-ups with total order N = k1+k2+k3 <= 9:
   no instance with N <= 7 is non-monotone; for N = 8 the unique instance is (1,2,5);
   for N = 9 the unique instance is (1,2,6) with R(2)=9/4 > R(3)=28/13 < R(4)=263/123.
6. Exact reduced rational form of R(a_hat) for K_3(1,2,5) after canceling (a_hat - 1).
7. Exact degree-6 positive-integer certificate for Delta_red(u + 3) proving strict
   increase on all of Z_{>= 3} and unique global minimum 39/16 at a_hat = 3.
8. Values of R(a_hat) for a_hat = 2..10 matching the manuscript table.

Pure integer / Fraction arithmetic: zero assert statements, zero float calls.
CLI modes:
  (no args)   run all exact checks and exit 0 with STATUS=PASS_ALL
  --negative  mutate expected R(2) from 27/11 to 28/11 and exit 1 if caught
  <other>     reject unknown argument (exit 2)
"""

import sys
from fractions import Fraction
import math


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def W(d, a):
    if d < 2 or a < 2:
        return 0
    return math.comb(a + d - 1, d - 1) - d


def g(d, a):
    check(d >= 2 and a >= 2, "Invalid arguments to g")
    return Fraction(W(d, a), d - 1)


def poly_add(p, q):
    n = max(len(p), len(q))
    res = [Fraction(0)] * n
    for i, c in enumerate(p):
        res[i] += c
    for i, c in enumerate(q):
        res[i] += c
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def poly_sub(p, q):
    return poly_add(p, [-c for c in q])


def poly_mul(p, q):
    res = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            res[i + j] += x * y
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def poly_shift(p, s):
    res = [Fraction(0)]
    for c in reversed(p):
        res = poly_add(poly_mul(res, [Fraction(s), Fraction(1)]), [c])
    return res


def poly_eval(p, x):
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def poly_div_linear(p, r):
    n = len(p)
    q = [Fraction(0)] * max(1, n - 1)
    rem = p[-1]
    for i in range(n - 2, -1, -1):
        q[i] = rem
        rem = p[i] + rem * r
    while len(q) > 1 and q[-1] == 0:
        q.pop()
    return q, rem


def poly_W(d):
    if d < 2:
        return [Fraction(0)]
    p = [Fraction(1)]
    for j in range(1, d):
        p = poly_mul(p, [Fraction(j), Fraction(1)])
    fac = Fraction(1, math.factorial(d - 1))
    p = [c * fac for c in p]
    return poly_sub(p, [Fraction(d)])


def poly_defect_split(adj, k):
    n = len(adj)
    d = [len(adj[u]) for u in range(n)]
    dk = [sum(k[w] for w in adj[v]) for v in range(n)]
    n_poly = [Fraction(0)]
    d_poly = [Fraction(0)]
    for v in range(n):
        if k[v] > 1:
            n_poly = poly_add(n_poly, [c * (k[v] - 1) for c in poly_W(dk[v])])
        if d[v] > 1:
            d_poly = poly_add(d_poly, [c * (d[v] - 1) for c in poly_W(k[v])])
    return n_poly, d_poly


def cauchy_root_bound_int(p):
    """Strict integer upper bound B such that p(x) has the sign of its leading coeff for all x >= B."""
    if len(p) <= 1:
        return 2
    lead = abs(p[-1])
    max_ratio = Fraction(0)
    for c in p[:-1]:
        r = abs(c) / lead
        if r > max_ratio:
            max_ratio = r
    # ceil(1 + max_ratio) computed in pure integer arithmetic
    return 1 + (max_ratio.numerator + max_ratio.denominator - 1) // max_ratio.denominator


def is_globally_nonmonotone(n_poly, d_poly):
    """Exact decision for whether R(a) = N(a)/D(a) is non-monotone on ALL integers a >= 2."""
    delta = poly_sub(
        poly_mul(poly_shift(n_poly, 1), d_poly),
        poly_mul(n_poly, poly_shift(d_poly, 1)),
    )
    if len(delta) == 1 and delta[0] == 0:
        return False
    lead_sign = 1 if delta[-1] > 0 else -1
    bound = max(2, cauchy_root_bound_int(delta))
    has_pos = lead_sign > 0
    has_neg = lead_sign < 0
    for a in range(2, bound + 1):
        val = poly_eval(delta, a)
        if val > 0:
            has_pos = True
        elif val < 0:
            has_neg = True
        if has_pos and has_neg:
            return True
    return False


def defect_split(adj, k, a):
    n = len(adj)
    d = [len(adj[u]) for u in range(n)]
    dk = [sum(k[w] for w in adj[v]) for v in range(n)]
    total_n = sum(k)
    ub = total_n + sum(k[v] * W(dk[v], a) for v in range(n))
    f_val = (
        total_n
        + sum(W(dk[v], a) for v in range(n))
        - sum((d[u] - 1) * W(k[u], a) for u in range(n))
    )
    d_twin = sum((k[v] - 1) * W(dk[v], a) for v in range(n))
    d_block = sum((d[u] - 1) * W(k[u], a) for u in range(n))
    check(ub - f_val == d_twin + d_block, "Defect split identity failed")
    return d_twin, d_block


def run_all(negative=False):
    checks = 0

    # 1. Verify exact identity for K_3(1,2,5) and P_4(1,2,5,1), plus W(1,a) = 0
    k3_adj = [[1, 2], [0, 2], [0, 1]]
    p4_adj = [[1], [0, 2], [1, 3], [2]]
    for a in range(1, 13):
        check(W(1, a) == 0, f"W(1,{a}) != 0")
        t3, b3 = defect_split(k3_adj, [1, 2, 5], a)
        t4, b4 = defect_split(p4_adj, [1, 2, 5, 1], a)
        check(t3 == t4 and b3 == b4, f"K3/P4 split mismatch at a={a}")
        check(t3 == 4 * W(3, a) + W(6, a), f"Closed-form twin mismatch at a={a}")
        check(b3 == W(2, a) + W(5, a), f"Closed-form block mismatch at a={a}")
        checks += 5

    # 2. Single-term monotonicity counterexample check for Introduction
    w32_vals = [Fraction(W(3, a), W(2, a)) for a in (2, 3, 4, 5)]
    check(
        w32_vals == [Fraction(3), Fraction(7, 2), Fraction(4), Fraction(9, 2)],
        f"W(3,a)/W(2,a) mismatch: {w32_vals}",
    )
    checks += 1

    # 3. Vandermonde factorization & STP2 check for g_a(d) (2 <= d, a <= 8)
    for d in range(2, 9):
        for a in range(2, 9):
            rhs = sum(
                (Fraction(math.comb(d, r), d - 1) * math.comb(a - 1, r - 1) for r in range(2, min(d, a) + 1)),
                Fraction(0),
            )
            check(rhs == g(d, a), f"Factorization mismatch at d={d}, a={a}")
            checks += 1
    for s in range(2, 6):
        for k in range(s + 1, 8):
            for a1 in range(2, 7):
                a2 = a1 + 1
                check(g(k, a2) * g(s, a1) - g(k, a1) * g(s, a2) > 0, "STP2 minor <= 0")
                checks += 1

    # 4. Star formula & monotonicity for K_{1,s}, s = 2, 3, 4 (k0 >= 2)
    for s in (2, 3, 4):
        adj = [list(range(1, s + 1))] + [[0] for _ in range(s)]
        for k0 in (2, 3, 4):
            for leaf_sum_case in (k0, k0 + 1, k0 + 2):
                leaves = [1] * s
                rem = leaf_sum_case - s
                if rem < 0:
                    continue
                leaves[0] += rem
                k = [k0] + leaves
                S = sum(leaves)
                vals = []
                for a in range(2, 10):
                    dt, db = defect_split(adj, k, a)
                    r = Fraction(dt, db)
                    rhs = Fraction(S - s, s - 1) + Fraction(k0 - 1, s - 1) * Fraction(
                        W(S, a), W(k0, a)
                    )
                    check(r == rhs, "Star formula mismatch")
                    vals.append(r)
                    checks += 2
                diffs = [vals[i + 1] - vals[i] for i in range(len(vals) - 1)]
                if S > k0:
                    check(all(x > 0 for x in diffs), "Star S>k0 not increasing")
                elif S == k0:
                    check(all(x == 0 for x in diffs), "Star S=k0 not constant")
                else:
                    check(all(x < 0 for x in diffs), "Star S<k0 not decreasing")
                checks += 1

    # 5. Global exact sign certification for ALL sorted K_3 blow-ups with N = k1 + k2 + k3 <= 9
    nonmono_k3_le9 = []
    for total_n in range(3, 10):
        for k1 in range(1, total_n):
            for k2 in range(k1, total_n - k1 + 1):
                k3 = total_n - k1 - k2
                if k3 < k2 or k3 == 1:
                    continue
                n_poly, d_poly = poly_defect_split(k3_adj, [k1, k2, k3])
                if is_globally_nonmonotone(n_poly, d_poly):
                    nonmono_k3_le9.append((total_n, (k1, k2, k3)))
                checks += 1
    check(
        nonmono_k3_le9 == [(8, (1, 2, 5)), (9, (1, 2, 6))],
        f"Expected global K3 nonmonotone list [(8,(1,2,5)),(9,(1,2,6))], got {nonmono_k3_le9}",
    )
    # Check next witness K_3(1,2,6) values
    r2_126 = Fraction(*defect_split(k3_adj, [1, 2, 6], 2))
    r3_126 = Fraction(*defect_split(k3_adj, [1, 2, 6], 3))
    r4_126 = Fraction(*defect_split(k3_adj, [1, 2, 6], 4))
    check(
        r2_126 == Fraction(9, 4) and r3_126 == Fraction(28, 13) and r4_126 == Fraction(263, 123),
        f"K3(1,2,6) mismatch: {r2_126}, {r3_126}, {r4_126}",
    )
    checks += 2

    # 6. Exact reduced rational form and degree-6 positivity certificate for K_3(1,2,5)
    N_poly = poly_add([c * 4 for c in poly_W(3)], poly_W(6))
    D_poly = poly_add(poly_W(2), poly_W(5))
    Nq, Nr = poly_div_linear(N_poly, Fraction(1))
    Dq, Dr = poly_div_linear(D_poly, Fraction(1))
    check(Nr == 0 and Dr == 0, "(a - 1) must divide both N and D")
    expected_num = [Fraction(c) for c in (1560, 566, 101, 16, 1)]
    expected_den = [Fraction(c) for c in (120, 46, 11, 1)]
    check([c * 120 for c in Nq] == expected_num, "Reduced numerator mismatch")
    check([c * 24 for c in Dq] == expected_den, "Reduced denominator mismatch")
    checks += 3

    Delta = poly_sub(
        poly_mul(poly_shift(N_poly, 1), D_poly),
        poly_mul(N_poly, poly_shift(D_poly, 1)),
    )
    Delta_red = poly_sub(
        poly_mul(poly_shift(Nq, 1), Dq),
        poly_mul(Nq, poly_shift(Dq, 1)),
    )
    factor_aa1 = [Fraction(0), Fraction(-1), Fraction(1)]
    check(Delta == poly_mul(factor_aa1, Delta_red), "Factorization Delta failed")
    check(poly_eval(Delta_red, 2) == -3, "Delta_red(2) must be -3")
    check(len(Delta_red) - 1 == 6, "deg(Delta_red) must be 6")

    scaled = [c * 2880 for c in Delta_red]
    shifted = poly_shift(scaled, 3)
    expected_cert = [34560, 71824, 35218, 7333, 781, 43, 1]
    check(
        len(shifted) == len(expected_cert)
        and all(c.denominator == 1 and int(c) == e for c, e in zip(shifted, expected_cert)),
        "Degree-6 certificate mismatch",
    )
    check(all(c > 0 for c in shifted), "Certificate coefficients must be positive")
    checks += 5

    # 7. Table values for a = 2..10
    expected_table = {
        2: Fraction(28, 11) if negative else Fraction(27, 11),
        3: Fraction(39, 16),
        4: Fraction(42, 17),
        5: Fraction(318, 125),
        6: Fraction(278, 105),
        7: Fraction(918, 331),
        8: Fraction(207, 71),
        9: Fraction(1102, 359),
        10: Fraction(1083, 335),
    }
    for a in range(2, 11):
        dt, db = defect_split(k3_adj, [1, 2, 5], a)
        r = Fraction(dt, db)
        check(r == expected_table[a], f"Table mismatch at a={a}")
        r_red = Fraction(1, 5) * (poly_eval(expected_num, a) / poly_eval(expected_den, a))
        check(r == r_red, f"Reduced form mismatch at a={a}")
        checks += 2

    check(expected_table[2] > expected_table[3], "R(2) > R(3) failed")
    check(expected_table[3] < expected_table[4], "R(3) < R(4) failed")
    checks += 2

    print(
        f"N_MIN=3 N_MIN_TREE=4 TOTAL_N_MIN_K3=8 "
        f"K3_GLOBAL_N_LE9=1,2,5|1,2,6 "
        f"R2=27/11 R3=39/16 R4=42/17 "
        f"DEG_CERT=6 CERT_POS=TRUE MIN_ORDER_CHECKS={checks} STATUS=PASS_ALL"
    )


def main():
    args = sys.argv[1:]
    if not args:
        run_all(negative=False)
        return 0
    if args == ["--negative"]:
        try:
            run_all(negative=True)
        except AssertionError as exc:
            print(f"MUTATION_CAUGHT=1 ({exc})")
            return 1
        print("MUTATION_CAUGHT=0")
        return 0
    print("usage: verify_h107.py [--negative]", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
