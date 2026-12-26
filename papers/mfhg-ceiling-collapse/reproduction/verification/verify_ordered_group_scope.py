#!/usr/bin/env python3
"""Independent pure-integer stdlib verifier for ordered-group scope in MFHG ceiling."""
import ast
import os
import sys


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def all_partitions(items):
    if len(items) == 1:
        yield (tuple(items),)
        return
    first = items[0]
    for smaller in all_partitions(items[1:]):
        for idx, subset in enumerate(smaller):
            yield smaller[:idx] + ((first,) + subset,) + smaller[idx + 1:]
        yield ((first,),) + smaller


def sgn_int(x):
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def sgn_prod2(v):
    x, y = v
    if (x > 0 and y >= 0) or (x >= 0 and y > 0):
        return 1
    if (x < 0 and y <= 0) or (x <= 0 and y < 0):
        return -1
    return 0


def check_mod5_counterexample():
    # Abelian group (Z/5Z, +) with linear representative order 0 < 1 < 2 < 3 < 4
    # (no 3-torsion since gcd(3, 5) = 1; violates translation invariance).
    m = 5
    n = 4
    W = [[0] * n for _ in range(n)]
    W[2][3] = 2
    W[3][2] = 2
    parts = list(all_partitions(list(range(n))))
    grand = ((0, 1, 2, 3),)
    min_margin = 999
    rival_count = 0
    for p in parts:
        if p == grand:
            continue
        rival_count += 1
        margin = 0
        for C in p:
            d_p = len(C) - 1 if len(C) >= 2 else 1
            for i in C:
                a_N = sum(W[i][j] for j in range(n) if j != i) % m
                a_p = sum(W[i][j] for j in C if j != i) % m
                lhs = (d_p * a_N) % m
                rhs = (3 * a_p) % m
                if lhs > rhs:
                    margin += 1
                elif lhs < rhs:
                    margin -= 1
        if margin <= 0:
            fail("Z/5Z counterexample failed against rival " + str(p))
        if margin < min_margin:
            min_margin = margin
    if rival_count != 14 or min_margin != 2:
        fail("Unexpected Z/5Z stats: rivals=%d min_margin=%d" % (rival_count, min_margin))
    return rival_count, min_margin


def check_integer_control_for_same_weights():
    # Over (Z, +, <=) with the exact same weights W[2][3] = W[3][2] = 2,
    # grand coalition is NOT strongly popular (loses to {{0},{1},{2,3}}).
    n = 4
    W = [[0] * n for _ in range(n)]
    W[2][3] = 2
    W[3][2] = 2
    parts = list(all_partitions(list(range(n))))
    grand = ((0, 1, 2, 3),)
    worst = 999
    for p in parts:
        if p == grand:
            continue
        margin = 0
        for C in p:
            d_p = len(C) - 1 if len(C) >= 2 else 1
            for i in C:
                a_N = sum(W[i][j] for j in range(n) if j != i)
                a_p = sum(W[i][j] for j in C if j != i)
                margin += sgn_int(d_p * a_N - 3 * a_p)
        if margin < worst:
            worst = margin
    if worst >= 1:
        fail("Integer control unexpectedly strongly popular: worst=%d" % worst)
    return worst


def check_partial_order_z2_bipartitions():
    # Partially ordered abelian group (Z^2, +, <=_prod) with abstention on incomparable pairs:
    # Theorem 1 identity and <= n bound still hold on all 7 bipartitions of n=4.
    n = 4
    W = [
        [(0, 0), (1, 0), (0, 1), (1, 1)],
        [(1, 0), (0, 0), (2, -1), (0, 2)],
        [(0, 1), (-1, 2), (0, 0), (1, 0)],
        [(1, 1), (0, 2), (1, 0), (0, 0)],
    ]
    S = []
    for i in range(n):
        sx = sum(W[i][j][0] for j in range(n) if j != i)
        sy = sum(W[i][j][1] for j in range(n) if j != i)
        S.append((sx, sy))
    bipart_sum = 0
    bipart_cnt = 0
    for mask in range(1, 1 << (n - 1)):
        bipart_cnt += 1
        m = 0
        for i in range(n):
            bi = (mask >> i) & 1
            k = 0
            px = 0
            py = 0
            for j in range(n):
                if j != i and (((mask >> j) & 1) == bi):
                    k += 1
                    px += W[i][j][0]
                    py += W[i][j][1]
            if k == 0:
                m += sgn_prod2(S[i])
            else:
                diff = (k * S[i][0] - (n - 1) * px, k * S[i][1] - (n - 1) * py)
                m += sgn_prod2(diff)
        bipart_sum += m
    expected = sum(sgn_prod2(S[i]) for i in range(n))
    if bipart_sum != expected or bipart_sum > n:
        fail("Partial-order Z^2 identity mismatch: sum=%d expected=%d" % (bipart_sum, expected))
    return bipart_cnt, bipart_sum


def check_partial_order_triple_obstruction():
    # n=3 over (Z^2, +, <=_prod) with w01=(1,0), w02=(0,1), w12=(0,0):
    # no maximum-weight pair exists, and grand coalition ties {{0,1},{2}} with margin 0.
    W = [
        [(0, 0), (1, 0), (0, 1)],
        [(1, 0), (0, 0), (0, 0)],
        [(0, 1), (0, 0), (0, 0)],
    ]
    # Split into {0,1} and {2}
    # Agent 0: a0(N)=(1,1), d(N)=2 vs a0({0,1})=(1,0), d=1 -> 1*(1,1)-2*(1,0) = (-1,1) incomparable -> 0
    # Agent 1: a1(N)=(1,0), d(N)=2 vs a1({0,1})=(1,0), d=1 -> (-1,0) < 0 -> -1
    # Agent 2: a2(N)=(0,1), d(N)=2 vs a2({2})=(0,0), d=1 -> (0,1) > 0 -> +1
    votes = []
    parts_split = [(0, 1), (2,)]
    for C in parts_split:
        d_p = len(C) - 1 if len(C) >= 2 else 1
        for i in C:
            aN_x = sum(W[i][j][0] for j in range(3) if j != i)
            aN_y = sum(W[i][j][1] for j in range(3) if j != i)
            ap_x = sum(W[i][j][0] for j in C if j != i)
            ap_y = sum(W[i][j][1] for j in C if j != i)
            diff = (d_p * aN_x - 2 * ap_x, d_p * aN_y - 2 * ap_y)
            votes.append((i, sgn_prod2(diff)))
    votes.sort()
    margin = sum(v for _, v in votes)
    if votes != [(0, 0), (1, -1), (2, 1)] or margin != 0:
        fail("Partial-order triple check failed: votes=%s margin=%d" % (str(votes), margin))
    return margin


def ast_self_audit():
    with open(os.path.abspath(__file__), "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    floats = 0
    asserts = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, ast.Div):
            divs += 1
    if floats != 0 or asserts != 0 or divs != 0:
        fail("pure-integer AST violation: floats=%d asserts=%d divs=%d" % (floats, asserts, divs))
    return floats, asserts, divs


def main():
    rivals, min_m = check_mod5_counterexample()
    int_worst = check_integer_control_for_same_weights()
    bp_cnt, bp_sum = check_partial_order_z2_bipartitions()
    triple_m = check_partial_order_triple_obstruction()
    fl, asrt, dv = ast_self_audit()
    overall = (rivals == 14 and min_m == 2 and int_worst < 0 and bp_cnt == 7 and bp_sum <= 4 and triple_m == 0 and fl == 0 and asrt == 0 and dv == 0)
    if not overall:
        sys.exit(1)
    print(
        "PASS: verify_ordered_group_scope (mod5_rivals=%d min_margin=%d int_worst=%d "
        "z2_bipart=%d z2_sum=%d triple_margin=%d floats=%d asserts=%d divs=%d)"
        % (rivals, min_m, int_worst, bp_cnt, bp_sum, triple_m, fl, asrt, dv)
    )


if __name__ == "__main__":
    main()
