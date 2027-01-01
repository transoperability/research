#!/usr/bin/env python3
"""Pure-integer numpy verification for m7 = 510510 (c = 2..8) and (30, 2, 113)."""

import ast
import sys
from math import gcd, isqrt

import numpy as np


def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limit = isqrt(n)
    d = 3
    while d <= limit:
        if n % d == 0:
            return False
        d += 2
    return True


def is_prime_power(n):
    if n < 2:
        return False
    if is_prime(n):
        return True
    d = 2
    limit = isqrt(n)
    while d <= limit:
        if n % d == 0:
            if not is_prime(d):
                return False
            tmp = n
            while tmp % d == 0:
                tmp, _ = divmod(tmp, d)
            return tmp == 1
        d += 1 if d == 2 else 2
    return False


def largest_coprime_prime_power(m, upper):
    candidate = upper
    while candidate >= 2:
        if gcd(candidate, m) == 1 and is_prime_power(candidate):
            return candidate
        candidate -= 1
    return 0


def unitary_divisors_primorial_7():
    primes = (2, 3, 5, 7, 11, 13, 17)
    divs = [1]
    for p in primes:
        divs.extend([d * p for d in divs])
    divs.sort()
    return divs


def c_triangular_deficit(c, delta):
    disc = c * c + 8 * c * delta
    root = isqrt(disc)
    q, _ = divmod(root - c, 2)
    return q


def run_ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    floats = 0
    divs = 0
    fdivs = 0
    asserts = 0
    trys = 0
    dyn = 0
    aug_fdivs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                floats += 1
            elif node.func.id in ("eval", "exec"):
                dyn += 1
        elif isinstance(node, ast.BinOp):
            if isinstance(node.op, ast.Div):
                divs += 1
            elif isinstance(node.op, ast.FloorDiv):
                fdivs += 1
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            aug_fdivs += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, ast.Try):
            trys += 1
    return (floats, divs, fdivs, aug_fdivs, asserts, trys, dyn)


def verify_m7_row(m, U, c, q):
    sigma = sum(U)
    S = c * sigma
    INF = 30000
    ell = np.full(S + 1, INF, dtype=np.int16)
    ell[0] = 0
    max_sum = 0
    for d in U:
        new_max = max_sum + c * d
        prev = ell[:max_sum + 1].copy()
        for a in range(1, c + 1):
            sh = a * d
            target = ell[sh:max_sum + sh + 1]
            cand = prev + a
            np.minimum(target, cand, out=target)
        max_sum = new_max

    pp_ok = is_prime_power(q) and gcd(q, m) == 1
    max_ok = largest_coprime_prime_power(m, S + 1) == q
    delta = 1 + S - q
    L_delta = c * len(U) - int(ell[S - delta])
    fc_m = int(ell[1:m].max())
    tri = c_triangular_deficit(c, delta)
    tri_lb = fc_m + c * len(U) - tri
    sharp_lb = fc_m + c * len(U) - L_delta

    v0 = ell[:q]
    v1 = np.full(q, INF, dtype=np.int16)
    valid = S - q + 1
    v1[:valid] = ell[q:S + 1]
    best_f = int(v0[1:].max())

    pairs = (v0.astype(np.int32) << 16) | v1.astype(np.int32)
    upairs = np.unique(pairs)
    uv0 = (upairs >> 16).astype(np.int16)
    uv1 = (upairs & 0xFFFF).astype(np.int16)

    ea_all = ell[1:m]
    ea1_all = ell[0:m - 1]
    apairs = np.unique((ea_all.astype(np.int32) << 16) | ea1_all.astype(np.int32))
    ua = (apairs >> 16).astype(np.int16)
    ua1 = (apairs & 0xFFFF).astype(np.int16)

    val = np.minimum(ua[:, None] + uv0[None, :], ua1[:, None] + uv1[None, :])
    max_val = int(val.max())
    if max_val > best_f:
        best_f = max_val

    witness_ok = True
    if c == 4:
        wa = 488374
        wb = q - 2
        witness_ok = (
            int(ell[wa]) == 7
            and int(ell[wb]) == 501
            and wb + q > S
            and int(ell[wa]) + int(ell[wb]) == 508
        )

    return {
        "pp_ok": pp_ok,
        "max_ok": max_ok,
        "delta": delta,
        "L_delta": L_delta,
        "fc_m": fc_m,
        "tri": tri,
        "tri_lb": tri_lb,
        "sharp_lb": sharp_lb,
        "fc_qm": best_f,
        "witness_ok": witness_ok,
    }


def verify_submax_30_2_113():
    m = 30
    U = [1, 2, 3, 5, 6, 10, 15, 30]
    c = 2
    q = 113
    sigma = sum(U)
    S = c * sigma
    delta = 1 + S - q
    tri = c_triangular_deficit(c, delta)
    INF = 1000
    ell = np.full(S + 1, INF, dtype=np.int16)
    ell[0] = 0
    for d in U:
        prev = ell.copy()
        for a in range(1, c + 1):
            sh = a * d
            target = ell[sh:S + 1]
            cand = prev[:S + 1 - sh] + a
            np.minimum(target, cand, out=target)
    L_delta = c * len(U) - int(ell[S - delta])
    smallest_ten = sum([1, 1, 2, 2, 3, 3, 5, 5, 6, 6])
    ok = (
        is_prime_power(q)
        and gcd(q, m) == 1
        and delta == 32
        and tri == 10
        and L_delta == 9
        and smallest_ten == 34
        and smallest_ten > delta
    )
    return ok, (m, c, q, delta, tri, L_delta)


def main(argv):
    negative_mode = False
    if len(argv) == 1:
        pass
    elif len(argv) == 2 and argv[1] == "--negative":
        negative_mode = True
    else:
        print(f"ERROR: unexpected arguments: {argv[1:]}", file=sys.stderr)
        sys.exit(2)

    ast_tuple = run_ast_audit(__file__)
    ast_clean = (sum(ast_tuple) == 0)

    m = 510510
    U = unitary_divisors_primorial_7()
    c4_exp = 509 if negative_mode else 508
    cases = [
        (2, 3483643, 6, 4, 259, 259, 259),
        (3, 5225471, 2, 2, 389, 389, 389),
        (4, 6967273, 24, 12, 507, 507, c4_exp),
        (5, 8709121, 0, 0, 647, 647, 647),
        (6, 10450943, 2, 2, 773, 773, 773),
        (7, 12192769, 0, 0, 903, 903, 903),
        (8, 13934579, 14, 11, 1020, 1020, 1020),
    ]
    rows_ok = True
    summary = []
    for c, q, exp_delta, exp_L, exp_tri_lb, exp_sharp_lb, exp_fc in cases:
        res = verify_m7_row(m, U, c, q)
        ok = (
            res["pp_ok"]
            and res["max_ok"]
            and res["delta"] == exp_delta
            and res["L_delta"] == exp_L
            and res["tri_lb"] == exp_tri_lb
            and res["sharp_lb"] == exp_sharp_lb
            and res["fc_qm"] == exp_fc
            and res["witness_ok"]
        )
        if not ok:
            rows_ok = False
        summary.append((c, q, res["delta"], res["L_delta"], res["tri_lb"], res["sharp_lb"], res["fc_qm"]))

    submax_ok, submax_info = verify_submax_30_2_113()
    overall = ast_clean and rows_ok and submax_ok
    status = "PASS" if overall else "FAIL"
    print(f"M7_PRIMORIAL_{status} ast={ast_tuple} m={m} submax={submax_info} rows={summary}")
    sys.exit(0 if overall else 1)


if __name__ == "__main__":
    main(sys.argv)
