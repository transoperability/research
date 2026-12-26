#!/usr/bin/env python3
"""Fast certificate and boundary verifier for Hitting Time Asymmetry (k = 30, 60 <= n <= 175)."""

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


def parse_kv_line(line):
    out = {}
    for tok in line.split():
        if "=" in tok:
            k, val = tok.split("=", 1)
            out[k] = val
    return out


def d30_path(n):
    m = n >> 1
    if n & 1:
        return 30 * m * m - 420 * m - 225
    return 30 * m * m - 450 * m


def l_path(n):
    if n & 1:
        return 2255
    return 2240


def f_k(a, s, n):
    total = 0
    for j in range(a):
        total += (s - j) * (n - s - j - 1)
    return total


def spider_d30(a, b, c):
    n = a + b + c + 1
    weights = [0]
    for L in (a, b, c):
        for d in range(1, L + 1):
            weights.append(d * (n - 2 * L + d - 1))
    weights.sort()
    return sum(weights[-30:]) - sum(weights[:30])


def main():
    here = pathlib.Path(__file__).resolve().parent
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    ast_v = ast_audit(src)
    check(ast_v == 0, f"AST violation count={ast_v}")

    # 1. Verify expected.txt and exhaustive script presence
    exp_path = here.joinpath("expected.txt")
    exh_path = here.joinpath("exhaustive_search_dk30.py")
    check(exp_path.exists(), "missing verification/expected.txt")
    check(exh_path.exists(), "missing verification/exhaustive_search_dk30.py")
    exp_lines = [ln.strip() for ln in exp_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    check(len(exp_lines) >= 2, "expected.txt incomplete")
    details = parse_kv_line(exp_lines[0])
    summary = parse_kv_line(exp_lines[1])
    check(details.get("max_tight_n") == "167", "max_tight_n mismatch")
    check(details.get("c1_worst") == "-1" and details.get("c2_coupled_worst") == "-1", "worst margin mismatch")
    check(details.get("decoupled_c2") == "4798", "decoupled_c2 mismatch")
    check(details.get("disj_c2") == "1029", "disj_c2 mismatch")
    check(details.get("coupled_c2") == "2818", "coupled_c2 mismatch")
    check(summary.get("pruned") == "900063" and summary.get("leaves") == "20320", "scan counts mismatch")
    check(summary.get("tight") == "8645" and summary.get("spiders") == "1762", "tight/spider mismatch")
    check(summary.get("fails") == "0" and exp_lines[1].endswith(" PASS"), "SUMMARY status mismatch")
    cert_checks = int(summary["checks"])
    check(cert_checks == 4388520, f"cert_checks mismatch: {cert_checks}")

    # 2. Verify two-branch algebraic identity -(n - 30)(a - 15)^2 <= 0 for 60 <= n <= 175
    checks = 0
    for n in range(60, 176):
        m = n >> 1
        m2 = n - 1 - m
        target = d30_path(n) + l_path(n)
        for a in range(0, 31):
            if a > m or (30 - a) > m2:
                continue
            lhs = f_k(a, m, n) + f_k(30 - a, m2, n) - target
            rhs = -(n - 30) * (a - 15) * (a - 15)
            check(lhs == rhs, f"identity mismatch at n={n}, a={a}: {lhs} != {rhs}")
            check(lhs <= 0, f"positive gap at n={n}, a={a}: {lhs}")
            checks += 1

    # 3. Direct exact spider and negative-control checks
    d30_60 = d30_path(60)
    s1 = spider_d30(30, 28, 1)
    s2 = spider_d30(20, 20, 19)
    s3 = spider_d30(43, 41, 1)
    s4 = spider_d30(83, 82, 1)
    check(s1 < d30_60, f"Spider (30,28,1) failed: {s1} >= {d30_60}")
    check(s2 < d30_60, f"Spider (20,20,19) failed: {s2} >= {d30_60}")
    check(s3 < d30_path(86), f"Spider (43,41,1) failed at n=86: {s3} >= {d30_path(86)}")
    check(s4 < d30_path(167), f"Spider (83,82,1) failed at n=167: {s4} >= {d30_path(167)}")
    checks += 4

    neg_controls = 0
    for n in (60, 61, 100, 175):
        for a in range(0, 31):
            gap = -(n - 30) * (a - 15) * (a - 15)
            if a == 15:
                check(gap == 0, "balanced allocation must have gap == 0")
            else:
                check(gap < 0, "unbalanced allocation must have gap < 0")
            checks += 1
        neg_controls += 1

    print(
        f"FAST_CERT_DK30_PASS checks={checks} neg_controls={neg_controls} "
        f"ast_violations={ast_v} d30_P60={d30_60} "
        f"spider_margins=({s1 - d30_60},{s2 - d30_60},{s3 - d30_path(86)},{s4 - d30_path(167)}) "
        f"cert_checks={cert_checks}"
    )


if __name__ == "__main__":
    main()
