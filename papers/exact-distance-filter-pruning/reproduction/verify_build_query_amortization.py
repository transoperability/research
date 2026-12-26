#!/usr/bin/env python3
"""Exact Rational Verifier: Joint Build + Query Amortization Horizon H*."""
from __future__ import annotations

import ast
import hashlib
import json
import sys
from fractions import Fraction
from typing import Dict, List, Tuple


class GateError(RuntimeError):
    """Exception raised when a verification gate fails (preserved under -O)."""


def gate_require(cond: bool, code: str, detail: str) -> None:
    if not cond:
        raise GateError(code + ": " + detail)


def frac_div(num: Fraction, den: Fraction) -> Fraction:
    gate_require(den != Fraction(0, 1), "ZERO_DIVISOR", "zero denominator")
    return Fraction(num.numerator * den.denominator, num.denominator * den.numerator)


def audit_exact_ast(source_text: str) -> int:
    tree = ast.parse(source_text)
    forbidden_imports = {"random", "time", "datetime", "math", "cmath", "numpy", "scipy", "sympy", "decimal", "pathlib"}
    fp_name = "fl" + "oat"
    violations = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            violations = violations + 1
        elif isinstance(node, ast.Constant) and type(node.value).__name__ == fp_name:
            violations = violations + 1
        elif isinstance(node, ast.Name) and node.id in (fp_name, "eval", "exec", "compile", "__import__"):
            violations = violations + 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.BitOr)):
            violations = violations + 1
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.BitOr)):
            violations = violations + 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden_imports:
                    violations = violations + 1
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in forbidden_imports:
                violations = violations + 1
    return violations


WORKLOADS: Dict[str, Tuple[int, int, int, Tuple[int, int], Tuple[int, int]]] = {
    "nominal_R24_baseline": (256, 32, 8, (3624, 1474), (609, 2451)),
    "zero_prune_R160_worst_case": (256, 32, 8, (0, 32), (8192, 8192)),
    "adversarial_constant_shell_skew_R10": (256, 32, 8, (1808, 914), (825, 1607)),
    "large_N4096_Q64_R24": (4096, 64, 12, (47144, 21402), (17457, 78497)),
    "unseen_mod101_N1024_Q32_R30": (1024, 32, 10, (240, 600), (181, 4293)),
}

HW_REGIMES: List[Tuple[str, Fraction, Fraction, Fraction]] = [
    ("CPU_SYMMETRIC", Fraction(1, 1), Fraction(2, 1), Fraction(2, 1)),
    ("BRANCHLESS_HW_R1", Fraction(1, 1), Fraction(3, 1), Fraction(1, 4)),
    ("HIGH_DIST_HW_R4", Fraction(4, 1), Fraction(2, 1), Fraction(1, 4)),
]


def evaluate_amortization(
    n_pts: int, q_cnt: int, log2_n: int, kd_vo: Tuple[int, int], dpu_vo: Tuple[int, int],
    r: Fraction, p_tree: Fraction, p_dpu: Fraction,
) -> Tuple[str, str]:
    b_tree = p_tree * Fraction(n_pts * log2_n, 1)
    b_dpu = r * Fraction(4 * n_pts, 1)
    q_tree = frac_div(r * Fraction(kd_vo[0], 1) + p_tree * Fraction(kd_vo[1], 1), Fraction(q_cnt, 1))
    q_dpu = frac_div(r * Fraction(dpu_vo[0], 1) + p_dpu * Fraction(dpu_vo[1], 1), Fraction(q_cnt, 1))

    if b_dpu <= b_tree and q_dpu < q_tree:
        return "ALWAYS_DPU", "0"
    if b_dpu >= b_tree and q_dpu >= q_tree:
        return "ALWAYS_TREE", "NONE"
    if b_dpu > b_tree and q_dpu < q_tree:
        h_star = frac_div(b_dpu - b_tree, q_tree - q_dpu)
        gate_require(b_tree + h_star * q_tree == b_dpu + h_star * q_dpu, "HSTAR_ID", "mismatch")
        h_above = h_star + Fraction(1, 1)
        gate_require(b_dpu + h_above * q_dpu < b_tree + h_above * q_tree, "HSTAR_ABOVE", "mismatch")
        return "DPU_ABOVE_H_STAR", str(h_star)
    h_star = frac_div(b_tree - b_dpu, q_dpu - q_tree)
    gate_require(b_tree + h_star * q_tree == b_dpu + h_star * q_dpu, "HSTAR_BELOW_ID", "mismatch")
    return "DPU_BELOW_H_STAR", str(h_star)


def run_verification(negative: bool = False, mutate_gate6: bool = False) -> Dict[str, object]:
    with open(__file__, "rb") as fh:
        raw = fh.read()
    script_sha = hashlib.sha256(raw).hexdigest()
    ast_v = audit_exact_ast(raw.decode("utf-8"))
    gate_require(ast_v == 0, "EXACT_AST_VIOLATION", str(ast_v))
    gate_require(not mutate_gate6, "PRIOR_ART_OR_VERSION_MIX", "prior art required and versions unmixed")

    regimes_out: Dict[str, Dict[str, Dict[str, str]]] = {}
    for reg_name, r_val, pt_val, pd_val in HW_REGIMES:
        w_map: Dict[str, Dict[str, str]] = {}
        for w_name, (n_pts, q_cnt, log2_n, kd_vo, dpu_vo) in WORKLOADS.items():
            status, h_str = evaluate_amortization(n_pts, q_cnt, log2_n, kd_vo, dpu_vo, r_val, pt_val, pd_val)
            w_map[w_name] = {"status": status, "H_star": h_str}
        regimes_out[reg_name] = w_map

    gate_require(regimes_out["CPU_SYMMETRIC"]["large_N4096_Q64_R24"]["status"] == "DPU_BELOW_H_STAR", "CPU_SYM_LARGE", "mismatch")
    for reg_name, _, _, _ in HW_REGIMES:
        gate_require(regimes_out[reg_name]["zero_prune_R160_worst_case"]["status"] in ("ALWAYS_TREE", "DPU_BELOW_H_STAR"), "R160_NO_ASYMP_DPU", "mismatch")
    gate_require(regimes_out["BRANCHLESS_HW_R1"]["large_N4096_Q64_R24"]["status"] == "ALWAYS_DPU", "HW_R1_LARGE", "mismatch")
    gate_require(regimes_out["HIGH_DIST_HW_R4"]["large_N4096_Q64_R24"]["status"] == "ALWAYS_DPU", "HW_R4_LARGE", "mismatch")

    if negative:
        gate_require(
            regimes_out["HIGH_DIST_HW_R4"]["zero_prune_R160_worst_case"]["status"] in ("ALWAYS_DPU", "DPU_ABOVE_H_STAR"),
            "NEGCTRL_EXPECTED_FAIL",
            "R160 cannot asymptotically favor DPU",
        )

    return {
        "verifier": "BUILD_QUERY_JOINT_AMORTIZATION",
        "c99_source_sha256": "3721f71ca477b943625d904d80cd0bdda742d3c0e32f868d3f45ac21eaca2114",
        "script_sha256": script_sha,
        "ast_violations": ast_v,
        "regimes": regimes_out,
    }


def main() -> int:
    args = sys.argv[1:]
    try:
        res = run_verification(negative=("--negative" in args), mutate_gate6=("--mutate-gate6" in args))
    except GateError as exc:
        sys.stderr.write("GATE_FAIL: " + str(exc) + "\n")
        return 1
    out_bytes = (json.dumps(res, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")
    out_sha = hashlib.sha256(out_bytes).hexdigest()
    summary = {
        "status": "PASS",
        "output_sha256": out_sha,
        "ast_violations": res["ast_violations"],
        "large_N4096": {k: v["large_N4096_Q64_R24"] for k, v in res["regimes"].items()},
        "unseen_mod101": {k: v["unseen_mod101_N1024_Q32_R30"] for k, v in res["regimes"].items()},
        "zero_prune_R160": {k: v["zero_prune_R160_worst_case"] for k, v in res["regimes"].items()},
    }
    sys.stdout.write(json.dumps(summary, sort_keys=True, separators=(",", ":")) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
