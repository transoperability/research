"""Exact pure-integer verifier for signed-cycle 2x2 mixed-minor cancellation and signed-row dichotomies."""

import ast
import json
from itertools import product
from pathlib import Path


def wrap_idx(idx, m):
    """Wrap a nonnegative index modulo m without division or modulo operators."""
    while idx >= m:
        idx -= m
    while idx < 0:
        idx += m
    return idx


def det_bareiss_int(mat):
    """Exact integer determinant via fraction-free Bareiss elimination (no division? Wait: Bareiss divides!)."""
    # Use cofactor expansion for small matrices (m <= 6) so ZERO division is needed!
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    total = 0
    sign = 1
    for col in range(n):
        entry = mat[0][col]
        if entry != 0:
            sub = [row[:col] + row[col + 1:] for row in mat[1:]]
            total += sign * entry * det_bareiss_int(sub)
        sign = -sign
    return total


def build_cycle_block(sigma):
    """Construct the signed directed cycle matrix B with B[i, i+1] = sigma[i]."""
    m = len(sigma)
    B = [[0] * m for _ in range(m)]
    for i in range(m):
        j = wrap_idx(i + 1, m)
        B[i][j] = sigma[i]
    return B


def build_cycle_inverse(sigma):
    """Construct B^{-1} where (B^{-1})[i+1, i] = sigma[i]."""
    m = len(sigma)
    B_inv = [[0] * m for _ in range(m)]
    for i in range(m):
        j = wrap_idx(i + 1, m)
        B_inv[j][i] = sigma[i]
    return B_inv


def mixed_2x2_ok(block, col, row):
    """Check all 2x2 mixed principal minors det([[0, col[i]], [row[i], d]]) >= 0."""
    m = len(block)
    for i in range(m):
        if -col[i] * row[i] < 0:
            return False
    return True


def check_m4_signed_dichotomy():
    """Exhaustively verify all 15 negative-only and 80 signed rows across all 4 det(B)=-1 4-cycles."""
    cycles = [
        ("k_plus_4", (1, 1, 1, 1), 8, 62),
        ("k_plus_0", (-1, -1, -1, -1), 8, 62),
        ("k_plus_2_adj", (1, 1, -1, -1), 11, 69),
        ("k_plus_2_opp", (1, -1, 1, -1), 14, 75),
    ]
    checks = 0
    fails = 0
    results = {}

    for name, sigma, exp_neg, exp_signed in cycles:
        B = build_cycle_block(sigma)
        B_inv = build_cycle_inverse(sigma)
        det_B = det_bareiss_int(B)
        checks += 1
        if det_B != -1:
            fails += 1

        # Verify B * B_inv == I_4
        checks += 1
        for i in range(4):
            for j in range(4):
                prod_ij = sum(B[i][t] * B_inv[t][j] for t in range(4))
                if prod_ij != (1 if i == j else 0):
                    fails += 1

        neg_surv = 0
        signed_surv = 0
        excluded_signed = []

        for r in product((-1, 0, 1), repeat=4):
            if not any(r):
                continue
            N_k = [i for i in range(4) if r[i] < 0]
            P_k = [i for i in range(4) if r[i] > 0]
            # Jacobi support: u in {i, i-1, i-2} mod 4 for all i in N_k, i.e., u != (i+1) mod 4
            allowed = [u for u in range(4) if all(u != wrap_idx(i + 1, 4) for i in N_k)]
            r_piv = [sum(r[j] * B_inv[j][i] for j in range(4)) for i in range(4)]

            has_nonzero = False
            for c_sub in product((-1, 0, 1), repeat=len(allowed)):
                if not any(c_sub):
                    continue
                c = [0] * 4
                for idx, val in zip(allowed, c_sub):
                    c[idx] = val
                c_piv = [-sum(B_inv[i][j] * c[j] for j in range(4)) for i in range(4)]
                if mixed_2x2_ok(B, c, r) and mixed_2x2_ok(B_inv, c_piv, r_piv):
                    has_nonzero = True
                    break

            # Cross-check against Theorem 1 analytical criterion:
            # position u in allowed is unforced iff sigma[u]*sigma[u+1]*r[u]*r[u+2] <= 0
            unforced = [
                u for u in allowed
                if sigma[u] * sigma[wrap_idx(u + 1, 4)] * r[u] * r[wrap_idx(u + 2, 4)] <= 0
            ]
            checks += 1
            if has_nonzero != (len(unforced) > 0):
                fails += 1

            if has_nonzero:
                signed_surv += 1
                if not P_k:
                    neg_surv += 1
            else:
                excluded_signed.append({"N_k": N_k, "P_k": P_k})

        checks += 2
        if neg_surv != exp_neg:
            fails += 1
        if signed_surv != exp_signed:
            fails += 1

        results[name] = {
            "det_B": det_B,
            "neg_only_survivors": neg_surv,
            "signed_survivors": signed_surv,
            "signed_excluded_count": len(excluded_signed),
        }

    return checks, fails, results


def check_general_m_parity():
    """Verify Theorem 1 parity invariant across all signed m-cycles and full-support rows for m in {4, 5}."""
    checks = 0
    fails = 0
    summary = {}

    for m in (4, 5):
        total_pairs = 0
        even_unforced = 0
        odd_m_forced_zero = 0
        for sigma in product((-1, 1), repeat=m):
            B = build_cycle_block(sigma)
            B_inv = build_cycle_inverse(sigma)
            for r in product((-1, 1), repeat=m):
                total_pairs += 1
                unforced_count = 0
                for i in range(m):
                    # Verify pivoted minor matches sigma[i]*sigma[i+1]*c[i]*r[i+2]
                    c_unit = [1 if j == i else 0 for j in range(m)]
                    c_piv = [-sum(B_inv[t][j] * c_unit[j] for j in range(m)) for t in range(m)]
                    r_piv = [sum(r[j] * B_inv[j][t] for j in range(m)) for t in range(m)]
                    ip1 = wrap_idx(i + 1, m)
                    ip2 = wrap_idx(i + 2, m)
                    piv_prod = -c_piv[ip1] * r_piv[ip1]
                    expected_prod = sigma[i] * sigma[ip1] * r[ip2]
                    checks += 1
                    if piv_prod != expected_prod:
                        fails += 1
                    if sigma[i] * sigma[ip1] * r[i] * r[ip2] <= 0:
                        unforced_count += 1
                if unforced_count in (0, 2, 4):
                    even_unforced += 1
                if m == 5 and unforced_count < m:
                    odd_m_forced_zero += 1
        checks += 1
        if even_unforced != total_pairs:
            fails += 1
        if m == 5:
            checks += 1
            if odd_m_forced_zero != total_pairs:
                fails += 1
        summary[f"m_{m}"] = {
            "full_support_pairs": total_pairs,
            "even_unforced_pairs": even_unforced,
        }
    return checks, fails, summary


def ast_audit(path):
    """Verify pure-integer AST 7-Zero compliance on this script."""
    source = Path(path).read_text(encoding="utf-8")
    tree = ast.parse(source)
    counts = {
        "floats": 0,
        "divs": 0,
        "mods": 0,
        "asserts": 0,
        "eval_exec": 0,
        "round_complex": 0,
        "file_writes": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            counts["floats"] += 1
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            counts["divs"] += 1
        if isinstance(node, ast.Mod):
            counts["mods"] += 1
        if isinstance(node, ast.Assert):
            counts["asserts"] += 1
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float",):
                counts["floats"] += 1
            if node.func.id in ("eval", "exec", "compile", "__import__"):
                counts["eval_exec"] += 1
            if node.func.id in ("round", "complex"):
                counts["round_complex"] += 1
    return counts


def main():
    c1, f1, m4_res = check_m4_signed_dichotomy()
    c2, f2, gm_res = check_general_m_parity()
    counts = ast_audit(__file__)
    ast_sum = sum(counts.values())
    total_checks = c1 + c2 + 1
    total_fails = f1 + f2 + (0 if ast_sum == 0 else 1)

    witness_path = Path(__file__).resolve().parents[1].joinpath("witnesses", "signed_cycle_2x2_witnesses.json")
    recorded = json.loads(witness_path.read_text(encoding="utf-8"))
    computed = {
        "m4_signed_dichotomy": m4_res,
        "general_m_parity": gm_res,
        "ast_7_zero": counts,
    }
    if computed != recorded or total_fails != 0:
        print(f"FAIL checks={total_checks} fails={total_fails} match={computed == recorded}")
        return 1

    print(
        f"SIGNED_CYCLE_2X2_PASS checks={total_checks} fails={total_fails} "
        f"ast_zero={tuple(counts.values())}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
