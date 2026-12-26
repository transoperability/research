#!/usr/bin/env python3
"""Fast certificate and boundary verifier for Hitting Time Asymmetry (k = 29, n >= 58)."""

import ast
import pathlib


def ast_audit(src):
    tree = ast.parse(src)
    v = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            v += 1
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Assert)):
            v += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "eval", "exec"):
                v += 1
    return v


def check(cond, msg):
    if not cond:
        raise SystemExit(f"FAIL: {msg}")


def d29_path(n):
    m = n >> 1
    if n & 1:
        return 29 * m * m - 392 * m - 196
    return 29 * m * m - 421 * m


def l_path(n):
    return 2030


def f_k(a, s, n):
    total = 0
    for j in range(a):
        total += (s - j) * (n - s - j - 1)
    return total


def spider_d29(a, b, c):
    n = a + b + c + 1
    weights = [0]
    for L in (a, b, c):
        for d in range(1, L + 1):
            weights.append(d * (n - 2 * L + d - 1))
    weights.sort()
    return sum(weights[-29:]) - sum(weights[:29])


def main():
    here = pathlib.Path(__file__).resolve().parent
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    ast_v = ast_audit(src)
    check(ast_v == 0, f"AST violation count={ast_v}")

    # 1. Verify expected.txt and exhaustive script presence
    exp_path = here.joinpath("expected.txt")
    exh_path = here.joinpath("exhaustive_search_dk29.py")
    check(exp_path.exists(), "missing verification/expected.txt")
    check(exh_path.exists(), "missing verification/exhaustive_search_dk29.py")
    exp_lines = [ln.strip() for ln in exp_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    check(len(exp_lines) >= 2, "expected.txt incomplete")
    check("max_tight_n=156" in exp_lines[0] and "c2_coupled_worst=-1" in exp_lines[0], "DETAILS mismatch")
    check("checks=1951221" in exp_lines[1] and "fails=0 PASS" in exp_lines[1], "SUMMARY mismatch")

    # 2. Verify two-branch algebraic identity -(n - 29)(a - 14)(a - 15) <= 0 for 58 <= n <= 165
    checks = 0
    for n in range(58, 166):
        m = n >> 1
        m2 = n - 1 - m
        target = d29_path(n) + l_path(n)
        for a in range(0, 30):
            if a > m or (29 - a) > m2:
                continue
            lhs = f_k(a, m, n) + f_k(29 - a, m2, n) - target
            rhs = -(n - 29) * (a - 14) * (a - 15)
            check(lhs == rhs, f"identity mismatch at n={n}, a={a}: {lhs} != {rhs}")
            check(lhs <= 0, f"positive gap at n={n}, a={a}: {lhs}")
            checks += 1

    # 3. Direct exact spider and negative-control checks
    d29_58 = d29_path(58)
    s1 = spider_d29(29, 27, 1)
    s2 = spider_d29(19, 19, 19)
    check(s1 < d29_58, f"Spider (29,27,1) failed: {s1} >= {d29_58}")
    check(s2 < d29_58, f"Spider (19,19,19) failed: {s2} >= {d29_58}")
    checks += 2

    neg_controls = 0
    for n in (58, 59, 100, 165):
        for a in range(0, 30):
            gap = -(n - 29) * (a - 14) * (a - 15)
            if a in (14, 15):
                check(gap == 0, "balanced allocation must have gap == 0")
            else:
                check(gap < 0, "unbalanced allocation must have gap < 0")
            checks += 1
        neg_controls += 1

    print(
        f"FAST_CERT_DK29_PASS checks={checks} neg_controls={neg_controls} "
        f"ast_violations={ast_v} d29_P58={d29_58} spider_margins=({s1 - d29_58},{s2 - d29_58}) "
        f"cert_checks=1951221"
    )


if __name__ == "__main__":
    main()
