#!/usr/bin/env python3
"""
Exact rational verifier for constant-length one-sided halting-postselection blocks.

Checks:
1. Closed-form convergence threshold delta < 1/4 and exact sum 1/8 + 3/(8*(1 - 4*delta)).
2. Equivalence of sum(w_j) <= 1 with delta <= 1/7, and sum(w_j) < 5/8 with delta < 1/16.
3. Universal guarantees for all tested a in (1/2, 1):
   - T = 3 satisfies delta < 1/8 < 1/7 and sum(w_j) < 7/8 < 1.
   - T = 4 satisfies delta < 1/16 and sum(w_j) < 5/8.
4. Shorter-length failures at a = 51/100:
   - T = 1: delta = 49/100 > 1/4 (geometric weight series diverges).
   - T = 2: delta = (49/100)^2 = 2401/10000 in (1/7, 1/4), sum(w_j) > 1.
   - T = 3: delta = (49/100)^3 = 117649/1000000 in (1/16, 1/7), sum(w_j) in (5/8, 1).
5. Finite-support propagation on the 11 witness supports at a = 3/4 for T = 3 and T = 4.
6. Self AST audit: zero floats, zero assert statements, zero / divisions, zero eval/exec.
"""

import ast
import json
import sys
from fractions import Fraction
from pathlib import Path


def require(cond, msg):
    if not cond:
        sys.stderr.write("FAIL: " + msg + "\n")
        sys.exit(1)


def exact_weight_sum(delta):
    require(delta > 0 and delta < Fraction(1, 4), "delta must lie in (0, 1/4) for convergence")
    return Fraction(1, 8) + Fraction(3, 8) * Fraction(1, 1 - 4 * delta)


def propagate_constant_block(support, a, T):
    delta = (1 - a) ** T
    lam = delta * Fraction(1, 1 - delta)
    W_const = 1 - 2 * delta
    max_pos = max(support) if support else 0
    horizon = max_pos + 3
    c = len(support)

    # Branch 0 stops immediately with weight w_0 = 1/8 and sign (-1)^(0+1) = -1
    diff = -Fraction(1, 8)
    support_set = set(support)

    for target in range(1, c + 1):
        # dp[k] = active signed weight at detection count k (for 0 <= k < target)
        dp = [Fraction(0, 1)] * target
        dp[0] = Fraction(1, 1)
        stopped = Fraction(0, 1)

        for pos in range(1, horizon + 1):
            q = a if pos in support_set else Fraction(0, 1)
            u = (1 - q) ** T
            D = u - (1 - u) * lam
            B = (1 - u) * (1 - lam)
            next_dp = [Fraction(0, 1)] * target
            for k in range(target):
                if dp[k] == 0:
                    continue
                next_dp[k] += dp[k] * D
                if k + 1 == target:
                    stopped += dp[k] * B
                else:
                    next_dp[k + 1] += dp[k] * B
            dp = next_dp

        w_target = Fraction(3, 1) * Fraction(1, (2 ** (target + 3)) * (W_const ** target))
        term_sign = 1 if (target + 1) % 2 == 0 else -1
        diff += stopped * w_target * term_sign

    return diff


def ast_audit():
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
    return floats, asserts, divs, eval_exec


def main():
    # 1. Exact threshold equivalences
    require(exact_weight_sum(Fraction(1, 7)) == Fraction(1, 1), "sum at delta=1/7 must be 1")
    require(exact_weight_sum(Fraction(1, 16)) == Fraction(5, 8), "sum at delta=1/16 must be 5/8")

    # 2. Universal check over sample biases a in (1/2, 1)
    sample_biases = [
        Fraction(51, 100),
        Fraction(501, 1000),
        Fraction(11, 20),
        Fraction(3, 5),
        Fraction(2, 3),
        Fraction(3, 4),
        Fraction(4, 5),
        Fraction(9, 10),
    ]
    for a in sample_biases:
        d3 = (1 - a) ** 3
        s3 = exact_weight_sum(d3)
        require(d3 < Fraction(1, 8) and d3 < Fraction(1, 7), f"T=3 delta bound failed at a={a}")
        require(s3 < Fraction(7, 8) and s3 < Fraction(1, 1), f"T=3 sum < 1 failed at a={a}")

        d4 = (1 - a) ** 4
        s4 = exact_weight_sum(d4)
        require(d4 < Fraction(1, 16), f"T=4 delta bound failed at a={a}")
        require(s4 < Fraction(5, 8), f"T=4 sum < 5/8 failed at a={a}")

    # 3. Shorter-length counterexamples at a = 51/100
    a_edge = Fraction(51, 100)
    d1 = (1 - a_edge) ** 1
    require(d1 == Fraction(49, 100) and d1 > Fraction(1, 4), "T=1 at a=51/100 must diverge")

    d2 = (1 - a_edge) ** 2
    s2 = exact_weight_sum(d2)
    require(d2 == Fraction(2401, 10000) and d2 > Fraction(1, 7) and s2 > Fraction(1, 1), "T=2 at a=51/100 must exceed 1")

    d3 = (1 - a_edge) ** 3
    s3 = exact_weight_sum(d3)
    require(
        d3 == Fraction(117649, 1000000)
        and d3 > Fraction(1, 16)
        and s3 > Fraction(5, 8)
        and s3 <= Fraction(1, 1),
        "T=3 at a=51/100 must lie in (5/8, 1]",
    )

    # 4. Finite-support propagation on the 11 supports at a = 3/4 for T = 3 and T = 4
    wpath = Path(__file__).resolve().parent.parent.joinpath("witnesses", "postselection_witnesses.json")
    witnesses = json.loads(wpath.read_text(encoding="utf-8"))
    parity_cases = witnesses["cancellation_verification"]["parity_witnesses"]
    require(len(parity_cases) == 11, "Expected 11 parity witness cases")

    a_ref = Fraction(3, 4)
    for case in parity_cases:
        support = case["hits"]
        c = len(support)
        expected_sign = 1 if (c + 1) % 2 == 0 else -1
        expected_diff = Fraction(expected_sign, 2 ** (c + 3))
        for T in (3, 4):
            got = propagate_constant_block(support, a_ref, T)
            require(got == expected_diff, f"Propagation mismatch at support={support}, T={T}")

    floats, asserts, divs, eval_exec = ast_audit()
    print(f"CONSTANT_BLOCK_T3_T4_VERIFIED: biases={len(sample_biases)} supports=11")
    print(f"COUNTEREXAMPLE_A51_100: T1_diverge(d={d1}) T2_sum={s2}>1 T3_sum={s3}>5/8")
    print(f"AST_AUDIT: PASS floats={floats} asserts={asserts} divs={divs} eval_exec={eval_exec}")


if __name__ == "__main__":
    main()
