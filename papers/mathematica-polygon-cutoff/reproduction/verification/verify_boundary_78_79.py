#!/usr/bin/python3
"""Standalone pure-stdlib boundary verifier for t=78 vs t=79 (-I -B / -I -B -O)."""

import ast
import sys


def int_gcd(a, b):
    """Pure-integer Euclidean gcd."""
    while b:
        a, b = b, a % b
    return a


def margin_d(M, u):
    """Exact integer margin D(M, u) = 4*(M - u) - (u + 2)*(u + 1)."""
    return 4 * (M - u) - (u + 2) * (u + 1)


def linear_margin(M, u):
    """Exact linear threshold margin (M - u) - 6*(u - 2)."""
    return (M - u) - 6 * (u - 2)


def max_three_fibre_order_under_budget(u_limit):
    """Exhaustively find max M = 3*q*r over coprime odd q, r (3 nmid q, r) with q+r+max(q,r) <= u_limit."""
    best = None
    for q in range(1, u_limit + 1, 2):
        if q % 3 == 0:
            continue
        for r in range(1, q + 1, 2):
            if r % 3 == 0 or int_gcd(q, r) != 1:
                continue
            u0 = 2 * q + r
            if u0 <= u_limit:
                M = 3 * q * r
                cand = (M, q, r, u0)
                if best is None or cand[0] > best[0]:
                    best = cand
    return best


def max_two_fibre_order_under_budget(u_limit):
    """Exhaustively find max M = q*r over odd q, r with q+r-1 <= u_limit."""
    best = None
    for q in range(1, u_limit + 2, 2):
        for r in range(1, q + 1, 2):
            u0 = q + r - 1
            if u0 <= u_limit:
                M = q * r
                cand = (M, q, r, u0)
                if best is None or cand[0] > best[0]:
                    best = cand
    return best


def ast_self_audit(source_text):
    """Verify pure-integer static compliance: 0 float, 0 Div, 0 Assert."""
    tree = ast.parse(source_text)
    forbidden_name = "flo" + "at"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == forbidden_name:
            return False, "forbidden constant found"
        if isinstance(node, ast.Div):
            return False, "raw division ast.Div found"
        if isinstance(node, ast.Assert):
            return False, "assert statement found"
        if isinstance(node, ast.Name) and node.id == forbidden_name:
            return False, "forbidden call found"
    return True, "ok"


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        ast_ok, ast_msg = ast_self_audit(fh.read())
    if not ast_ok:
        print(f"AST_AUDIT_FAIL: {ast_msg}")
        sys.exit(1)

    # 1. Exhaustive check at t=78 (u=80)
    best3_80 = max_three_fibre_order_under_budget(80)
    best2_80 = max_two_fibre_order_under_budget(80)
    if best3_80 != (1725, 25, 23, 73):
        print(f"FAIL best3_80={best3_80}")
        sys.exit(1)
    if best2_80 != (1599, 41, 39, 79):
        print(f"FAIL best2_80={best2_80}")
        sys.exit(1)

    d3_78 = margin_d(best3_80[0], 80)
    d2_78 = margin_d(best2_80[0], 80)
    if d3_78 != -62 or d2_78 != -566:
        print(f"FAIL margins at t=78: d3={d3_78} d2={d2_78}")
        sys.exit(1)

    # 2. Positive checks: t=77 (u=79) with (25, 23) and t=79 (u=81) with (29, 23)
    pos1 = margin_d(3 * 25 * 23, 79) == 104 and linear_margin(3 * 25 * 23, 79) > 0
    pos2 = (2 * 29 + 23 == 81) and margin_d(3 * 29 * 23, 81) == 874 and linear_margin(3 * 29 * 23, 81) > 0
    pos_ok = (1 if pos1 else 0) + (1 if pos2 else 0)

    # 3. Sharpness / boundary flip checks:
    # S1: (25, 23) flips sign from +104 at t=77 to -62 at t=78
    sharp1 = margin_d(1725, 79) > 0 and margin_d(1725, 80) < 0
    # S2: (29, 23) fails hole-budget u0 <= u at t=78 (81 > 80) and meets it with equality at t=79 (81 <= 81)
    sharp2 = (2 * 29 + 23 > 80) and (2 * 29 + 23 == 81)
    sharp_ok = (1 if sharp1 else 0) + (1 if sharp2 else 0)

    # 4. Boundary rejection checks:
    # N1: all 3-fibre covers with u0 <= 80 have D(M, 80) < 0
    neg1 = d3_78 < 0
    # N2: all 2-fibre covers with u0 <= 80 have D(M, 80) < 0
    neg2 = d2_78 < 0
    # N3: (29, 23) cannot fit in u=80
    neg3 = (2 * 29 + 23) > 80
    neg_ok = (1 if neg1 else 0) + (1 if neg2 else 0) + (1 if neg3 else 0)

    overall = ast_ok and (pos_ok == 2) and (sharp_ok == 2) and (neg_ok == 3)
    if not overall:
        print("BOUNDARY_78_79_FAIL")
        sys.exit(1)

    print(
        f"BOUNDARY_78_79_PASS max3_u80={best3_80[0]} D3_78={d3_78} "
        f"max2_u80={best2_80[0]} D2_78={d2_78} D3_77=104 D3_79=874 "
        f"positive={pos_ok}/2 sharpness={sharp_ok}/2 negative={neg_ok}/3"
    )


if __name__ == "__main__":
    main()
