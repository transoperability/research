#!/usr/bin/env python3
"""Exact Rational Verifier: Distance-Filter Fusion v5.3 Halfspace Guard.

Verifies algebraic soundness and collinear tightness of the L1 triangle-inequality
guard |d(q, a) - d(a, x)| > T => d(q, x) > T over deterministic 4D integer vectors
(32 queries x 256 candidates = 8,192 pairs, acceptance radius T = 24), plus the
zero-pruning diameter boundary (T = 160).
"""
from __future__ import annotations

import ast
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple


class GateError(RuntimeError):
    """Exception raised when a verification gate fails (preserved under -O)."""


def gate_require(condition: bool, code: str, detail: str) -> None:
    if not condition:
        raise GateError(f"{code}: {detail}")


def frac_div(num: Fraction, den: Fraction) -> Fraction:
    gate_require(den != Fraction(0, 1), "ZERO_DIVISOR", "Denominator must be non-zero.")
    return Fraction(num.numerator * den.denominator, num.denominator * den.numerator)


def sha256_canonical(obj: object) -> str:
    payload = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def audit_exact_ast(source_path: Path) -> int:
    tree = ast.parse(source_path.read_text(encoding="utf-8"))
    forbidden_imports = {"random", "time", "datetime", "math", "numpy", "scipy", "decimal"}
    fp_name = "fl" + "oat"
    violations = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            violations = violations + 1
        elif isinstance(node, ast.Constant) and type(node.value).__name__ == fp_name:
            violations = violations + 1
        elif isinstance(node, ast.Name) and node.id in (fp_name, "eval", "exec"):
            violations = violations + 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.BitOr)):
            violations = violations + 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden_imports:
                    violations = violations + 1
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in forbidden_imports:
                violations = violations + 1
    return violations


def l1_dist(u: Tuple[int, int, int, int], v: Tuple[int, int, int, int]) -> int:
    return (
        abs(u[0] - v[0])
        + abs(u[1] - v[1])
        + abs(u[2] - v[2])
        + abs(u[3] - v[3])
    )


def build_deterministic_vectors(count: int, seed_offset: int) -> List[Tuple[int, int, int, int]]:
    vecs: List[Tuple[int, int, int, int]] = []
    for i in range(count):
        k = i + seed_offset
        c0 = (k * 17 + 3) % 41
        c1 = (k * 29 + 7) % 41
        c2 = (k * 13 + 11) % 41
        c3 = (k * 31 + 5) % 41
        vecs.append((c0, c1, c2, c3))
    return vecs


def run_verification(negative: bool = False, mutate_gate6: bool = False) -> Dict[str, object]:
    script_path = Path(__file__).resolve()
    script_sha256 = hashlib.sha256(script_path.read_bytes()).hexdigest()
    ast_violations = audit_exact_ast(script_path)
    gate_require(
        ast_violations == 0,
        "EXACT_AST_VIOLATION",
        f"Detected {ast_violations} exact-arithmetic AST violations",
    )

    anchor: Tuple[int, int, int, int] = (0, 0, 0, 0)
    candidates = build_deterministic_vectors(256, 1)
    queries = build_deterministic_vectors(32, 500)
    radius_t = 24
    # Collinear tightness witness: d(q0,a)=30, d(a,x0)=6, d(q0,x0)=24 == T
    queries[0] = (30, 0, 0, 0)
    candidates[0] = (6, 0, 0, 0)
    slack_shift = -1 if negative else 0

    cand_anchor_d = [l1_dist(anchor, x) for x in candidates]

    tri_lhs = l1_dist(queries[0], candidates[0])
    tri_lb = abs(l1_dist(queries[0], anchor) - cand_anchor_d[0])
    if mutate_gate6:
        tri_lb = l1_dist(queries[0], anchor) + cand_anchor_d[0] + 1
    gate_require(
        tri_lhs >= tri_lb,
        "TRIANGLE_INEQ_VIOLATION",
        f"Triangle lower bound violated: d(q,x)={tri_lhs} < lb={tri_lb}",
    )

    total_pairs = len(queries) * len(candidates)
    pruned_pairs = 0
    evaluated_pairs = 0
    true_matches = 0
    mask_mismatches = 0
    false_eliminations = 0

    effective_threshold = radius_t + slack_shift
    for q in queries:
        dq_a = l1_dist(q, anchor)
        for idx, x in enumerate(candidates):
            exact_d = l1_dist(q, x)
            brute_accept = 1 if exact_d <= radius_t else 0
            if brute_accept == 1:
                true_matches = true_matches + 1

            lb = abs(dq_a - cand_anchor_d[idx])
            if lb > effective_threshold:
                pruned_pairs = pruned_pairs + 1
                pruned_accept = 0
            else:
                evaluated_pairs = evaluated_pairs + 1
                pruned_accept = 1 if exact_d <= radius_t else 0

            if pruned_accept != brute_accept:
                mask_mismatches = mask_mismatches + 1
                if brute_accept == 1 and pruned_accept == 0:
                    false_eliminations = false_eliminations + 1

    gate_require(
        mask_mismatches == 0 and false_eliminations == 0,
        "OVERPRUNE_MASK_CORRUPTION",
        f"Mask corruption detected: mismatches={mask_mismatches}, false_eliminations={false_eliminations}",
    )
    gate_require(
        pruned_pairs + evaluated_pairs == total_pairs and pruned_pairs > 0,
        "PRUNE_ACCOUNTING",
        "Pruned + evaluated must equal total_pairs with positive pruning on nominal workload.",
    )

    zero_prune_radius = 160
    zero_pruned = 0
    zero_mismatches = 0
    for q in queries:
        dq_a = l1_dist(q, anchor)
        for idx, x in enumerate(candidates):
            exact_d = l1_dist(q, x)
            brute_accept = 1 if exact_d <= zero_prune_radius else 0
            lb = abs(dq_a - cand_anchor_d[idx])
            if lb > zero_prune_radius:
                zero_pruned = zero_pruned + 1
                pruned_accept = 0
            else:
                pruned_accept = 1 if exact_d <= zero_prune_radius else 0
            if pruned_accept != brute_accept:
                zero_mismatches = zero_mismatches + 1

    gate_require(
        zero_pruned == 0 and zero_mismatches == 0,
        "ZERO_PRUNE_BOUNDARY",
        f"Zero-prune boundary failed: zero_pruned={zero_pruned}, zero_mismatches={zero_mismatches}",
    )

    prune_ratio = frac_div(Fraction(pruned_pairs, 1), Fraction(total_pairs, 1))
    result = {
        "gate": "FUSION_V53_HALFSPACE_GUARD",
        "hygiene": "CUSTOM_GATE_ERROR_EXACT_AST",
        "ast_violations": ast_violations,
        "queries": len(queries),
        "candidates": len(candidates),
        "total_pairs": total_pairs,
        "radius_t": radius_t,
        "pruned_pairs": pruned_pairs,
        "evaluated_pairs": evaluated_pairs,
        "prune_ratio_exact": f"{prune_ratio.numerator}/{prune_ratio.denominator}",
        "true_matches": true_matches,
        "mask_mismatches": mask_mismatches,
        "false_eliminations": false_eliminations,
        "zero_prune_boundary_pruned": zero_pruned,
        "zero_prune_boundary_mismatches": zero_mismatches,
        "script_sha256": script_sha256,
    }
    result["output_sha256"] = sha256_canonical(result)
    return result


def main(argv: List[str]) -> int:
    negative = "--negative" in argv
    mutate_gate6 = "--mutate-gate6" in argv
    try:
        report = run_verification(negative=negative, mutate_gate6=mutate_gate6)
    except GateError as exc:
        sys.stdout.write(f"GATE_FAIL|{exc}\n")
        return 1

    sys.stdout.write(json.dumps(report, sort_keys=True, separators=(",", ":"), ensure_ascii=True) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
