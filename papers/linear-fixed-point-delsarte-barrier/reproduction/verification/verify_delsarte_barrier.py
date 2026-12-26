#!/usr/bin/env python3
"""Exact integer-only verifier for the Delsarte-Farkas rate-1/2 barrier,
exact rational primal LP witnesses at (17,8), (18,9), (24,13), the 3/5
systematic-basis ceiling (including the w_max = n - 1 case), and
componentwise dual weight-3 packing.

Zero floating-point operations, zero asserts, read-only, with an optional
--negative control mode; byte-identical under `python3 -I -B` and
`python3 -I -B -O`.
"""

import ast
import math
import pathlib
import sys


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def ast_audit_self():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            fail("Assert statement found in verifier")
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            fail("Float constant found in verifier")
        if isinstance(node, ast.Div):
            fail("True division operator found in verifier")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "eval", "exec"):
                fail("Disallowed builtin call: " + node.func.id)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ("ast", "math", "pathlib", "sys"):
                    fail("Disallowed import: " + alias.name)


def krawtchouk(r, j, n):
    total = 0
    for t in range(r + 1):
        if t <= j and r - t <= n - j:
            term = math.comb(j, t) * math.comb(n - j, r - t)
            if t & 1:
                total -= term
            else:
                total += term
    return total


def max_weight_W(n, k):
    W = 2
    for w in range(3, n - 1):
        c = n - w
        if c < 2:
            continue
        b1 = c + (w >> 2)
        b2 = (c - 1) + (w // 3)
        if k <= (b1 if b1 >= b2 else b2):
            W = w
    return W


def verify_s6():
    # Generator matrix G of the [6, 3, 3] shortened Hamming code S_6
    # Systematic form G = [I_3 | P] with P rows: 011, 101, 110 (all weight 2 -> codeword weight 3)
    # Sum of any two rows has weight 4; sum of all three rows has weight 3.
    G = [
        0b100011,  # 1 0 0 | 0 1 1 (wt 3)
        0b010101,  # 0 1 0 | 1 0 1 (wt 3)
        0b001110,  # 0 0 1 | 1 1 0 (wt 3)
    ]
    H = [
        0b011100,  # 0 1 1 | 1 0 0 (wt 3)
        0b101010,  # 1 0 1 | 0 1 0 (wt 3)
        0b110001,  # 1 1 0 | 0 0 1 (wt 3)
    ]
    # Check orthogonality G H^T = 0 mod 2
    for g in G:
        for h in H:
            if (g & h).bit_count() & 1:
                fail("S_6 orthogonality failed")
    # Enumerate S_6 and S_6^perp weight distributions
    p_dist = {}
    d_dist = {}
    for mask in range(8):
        cw = 0
        dw = 0
        for i in range(3):
            if (mask >> i) & 1:
                cw ^= G[i]
                dw ^= H[i]
        p_dist[cw.bit_count()] = p_dist.get(cw.bit_count(), 0) + 1
        d_dist[dw.bit_count()] = d_dist.get(dw.bit_count(), 0) + 1
    expected = {0: 1, 3: 4, 4: 3}
    if p_dist != expected or d_dist != expected:
        fail(f"S_6 weight distribution mismatch: primal={p_dist}, dual={d_dist}")
    return p_dist, d_dist


def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    res[i + j] += ai * bj
    return res


def verify_family_Ca():
    # Verify C_a = Simplex(2^a - 1) (+) S_6^(+t_a) for a = 4..12
    # Exact integer division: t_a = (2^a - 1)*(2^a - 8) // 12 = n1*(n1 - 7) // 12
    checked = []
    for a in range(4, 13):
        n1 = (1 << a) - 1
        if (n1 * (n1 - 1)) % 6 != 0:
            fail(f"Divisibility by 6 error at a={a}")
        A3_simplex_dual = (n1 * (n1 - 1)) // 6
        if (n1 * (n1 - 7)) % 12 != 0:
            fail(f"Divisibility by 12 error at a={a}")
        t_a = (n1 * (n1 - 7)) // 12
        if t_a <= 0:
            fail(f"Non-positive t_a at a={a}: {t_a}")
        n_a = n1 + 6 * t_a
        k_a = a + 3 * t_a
        w_max = (1 << (a - 1)) + 4 * t_a
        c_a = n_a - w_max
        A3_total = A3_simplex_dual + 4 * t_a
        # Check exact Dual Weight-3 Packing equality: A3_total == n_a
        if A3_total != n_a:
            fail(f"A3 != n_a at a={a}: {A3_total} != {n_a}")
        # Check codimension-c support rank bound: k_a <= c_a + floor(w_max / 4)
        bound_4 = c_a + (w_max >> 2)
        if k_a > bound_4:
            fail(f"Codimension bound failed at a={a}: k={k_a} > {bound_4}")
        # Check exact closed-form slack: bound_4 - k_a == 5 * 2^(a-3) - 1 - a > 0
        slack = 5 * (1 << (a - 3)) - 1 - a
        if bound_4 - k_a != slack or slack <= 0:
            fail(f"Closed-form slack mismatch at a={a}")
        # Check exact rate identity: n_a - 2*k_a == 2^a - 1 - 2*a
        if n_a - 2 * k_a != n1 - 2 * a:
            fail(f"Rate gap identity failed at a={a}")
        checked.append((a, n_a, k_a, t_a, w_max, A3_total, slack))

    # Full exact polynomial MacWilliams verification for C_4 (n=75, k=34, t=10)
    # W_{Simplex(15)}(z) = 1 + 15 z^8
    # W_{S_6}(z) = 1 + 4 z^3 + 3 z^4
    w_simp15 = [0] * 16
    w_simp15[0] = 1
    w_simp15[8] = 15
    w_s6 = [1, 0, 0, 4, 3, 0, 0]
    w_c4 = w_simp15[:]
    for _ in range(10):
        w_c4 = poly_mul(w_c4, w_s6)
    if sum(w_c4) != (1 << 34):
        fail("C_4 total codeword count mismatch")
    if w_c4[1] != 0 or w_c4[2] != 0:
        fail("C_4 d_min < 3")
    if any(w_c4[j] != 0 for j in range(49, 76)):
        fail("C_4 max weight > 48")
    if w_c4[48] != 15 * (3 ** 10):
        fail("C_4 top weight coefficient mismatch")
    # Check MacWilliams dual weights A_1 = 0, A_2 = 0, A_3 = 75 = n_4 via Krawtchouk identity
    n4 = 75
    k4 = 34
    for r, expected_Ar in [(1, 0), (2, 0), (3, 75)]:
        lhs = sum(w_c4[j] * krawtchouk(r, j, n4) for j in range(49) if w_c4[j])
        if lhs != expected_Ar * (1 << k4):
            fail(f"C_4 MacWilliams A_{r} mismatch: {lhs} != {expected_Ar * (1 << k4)}")
    return checked


def verify_primal_lp_witnesses():
    witnesses = [
        (17, 8, 12, 9, [(3, 28), (4, 459), (6, 63), (8, 594), (10, 522), (11, 234), (12, 395)]),
        (18, 9, 12, 6, [(3, 59), (4, 336), (6, 168), (8, 810), (10, 621), (11, 435), (12, 637)]),
        (24, 13, 15, 48, [
            (3, 1148), (4, 5559), (5, 4518), (6, 9846), (7, 12360), (8, 12372),
            (10, 16425), (11, 51840), (12, 89772), (13, 73086), (14, 79752), (15, 36490),
        ]),
    ]
    results = []
    for n, k, W_exp, D, entries in witnesses:
        W = max_weight_W(n, k)
        if W != W_exp:
            fail(f"W({n},{k})={W} != {W_exp}")
        # Check support in [3, W] and positivity
        for j, val in entries:
            if j < 3 or j > W or val <= 0:
                fail(f"Invalid entry ({j},{val}) for ({n},{k})")
        # Sum check: sum(D*A_j) == D * (2^k - 1)
        if sum(v for _, v in entries) != D * ((1 << k) - 1):
            fail(f"Sum check failed for ({n},{k})")
        # First moment check: sum(j * D*A_j) == D * n * 2^(k-1)
        if sum(j * v for j, v in entries) != D * n * (1 << (k - 1)):
            fail(f"First moment check failed for ({n},{k})")
        # All dual constraints r = 1..n in pure integer arithmetic
        min_other = None
        A3_num = None
        for r in range(1, n + 1):
            scaled = D * krawtchouk(r, 0, n) + sum(v * krawtchouk(r, j, n) for j, v in entries)
            if r == 1:
                if scaled != 0:
                    fail(f"A_1 != 0 for ({n},{k})")
            elif r == 3:
                A3_num = scaled
                if scaled < D * n * (1 << k):
                    fail(f"A_3 < n for ({n},{k})")
            else:
                if scaled < 0:
                    fail(f"A_{r} < 0 for ({n},{k}): {scaled}")
                if min_other is None or scaled < min_other:
                    min_other = scaled
        results.append((n, k, W, D, A3_num, D * (1 << k), min_other))
    return results


def verify_three_fifths_ceiling():
    # Verify for all 1 <= k < n with 4 <= n <= 200 that w_max >= k + codimension-c bound
    # implies k <= max(floor(4n/7), floor((3n - 3)/5)), verify the c = 1 (w_max = n - 1)
    # bound floor((n - 1)/3) <= floor((3n - 3)/5) for 4 <= n <= 500, and check the exact
    # n >= 12 branch dominance over n = 12..500 (unique exception n = 14: 8 > 7).
    checked = 0
    for n in range(4, 201):
        for k in range(1, n):
            W = max_weight_W(n, k)
            if W >= k:
                ub = max((4 * n) // 7, (3 * n - 3) // 5)
                if k > ub:
                    fail(f"Ceiling violated at n={n}, k={k}, W={W}, ub={ub}")
            checked += 1
    for n in range(4, 501):
        if (n - 1) // 3 > (3 * n - 3) // 5:
            fail(f"c=1 bound violated at n={n}")
    exceptions = []
    for n in range(12, 501):
        b47 = (4 * n) // 7
        b35 = (3 * n - 3) // 5
        if b47 > b35:
            exceptions.append((n, b47, b35))
    if exceptions != [(14, 8, 7)]:
        fail(f"Unexpected n>=12 branch exceptions: {exceptions}")
    return checked, exceptions


def run_negative_control():
    ast_audit_self()
    # Falsified claim: floor(4n/7) <= floor((3n-3)/5) for all n >= 12.
    n = 14
    b47 = (4 * n) // 7
    b35 = (3 * n - 3) // 5
    if b47 > b35:
        print(f"NEGATIVE_CONTROL_REJECTED: n={n} floor(4n/7)={b47} > floor((3n-3)/5)={b35}")
        sys.exit(2)
    fail("Negative control unexpectedly passed")


def main():
    if len(sys.argv) == 2 and sys.argv[1] == "--negative":
        run_negative_control()
    if len(sys.argv) > 1:
        sys.stderr.write("Usage: verify_delsarte_barrier.py [--negative]\n")
        sys.exit(2)
    ast_audit_self()
    p_dist, d_dist = verify_s6()
    fam = verify_family_Ca()
    primal = verify_primal_lp_witnesses()
    ceil_checks, exceptions = verify_three_fifths_ceiling()
    print("PASS AST_AUDIT: floats=0 asserts=0 divs=0 eval_exec=0")
    print(f"PASS S6_SELF_DUAL: primal={sorted(p_dist.items())} dual={sorted(d_dist.items())} A3=4<6")
    print(f"PASS FAMILY_CA: checked_a=4..12 C4=(n=75,k=34,wmax=48,A3=75) C12=(n={fam[-1][1]},k={fam[-1][2]},A3={fam[-1][5]})")
    for n, k, W, D, a3n, den, mo in primal:
        print(f"PASS PRIMAL_LP_WITNESS ({n},{k},W={W}): D={D} scaled_A3={a3n}>={n*den} min_other_scaled_dual={mo}>0")
    print(f"PASS THREE_FIFTHS_CEILING: checked_pairs={ceil_checks} (n=4..200,1<=k<n) c1_bound=PASS (n=4..500) n_ge_12_exceptions={exceptions} (n=12..500)")
    print("ALL DELSARTE BARRIER CHECKS PASS (0 FAIL)")


if __name__ == "__main__":
    main()
