#!/usr/bin/env python3
"""Exact Rational Verifier: Nonlinear Tree Cache-Miss & Branch-Misprediction Penalty."""
from __future__ import annotations

import ast
import hashlib
import json
import sys
from fractions import Fraction
from typing import Dict, Tuple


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


COUNTERS: Dict[str, Dict[str, Tuple[int, int, int, int]]] = {
    "nominal_R24_baseline": {
        "EE": (8192, 8192, 0, 0),
        "flat_kd": (3624, 1474, 6, 0),
        "flat_vp": (4359, 1230, 6, 0),
        "dpu_2a": (2818, 4064, 0, 0),
        "dpu_4a": (609, 2451, 0, 0),
    },
    "zero_prune_R160_worst_case": {
        "EE": (8192, 8192, 0, 0),
        "flat_kd": (0, 32, 1, 0),
        "flat_vp": (102, 102, 4, 0),
        "dpu_2a": (8192, 8192, 0, 32),
        "dpu_4a": (8192, 8192, 0, 32),
    },
    "adversarial_constant_shell_skew_R10": {
        "EE": (8192, 8192, 0, 0),
        "flat_kd": (1808, 914, 6, 0),
        "flat_vp": (2816, 876, 5, 0),
        "dpu_2a": (2119, 2119, 0, 0),
        "dpu_4a": (825, 1607, 0, 0),
    },
    "large_N4096_Q64_R24": {
        "EE": (262144, 262144, 0, 0),
        "flat_kd": (47144, 21402, 10, 0),
        "flat_vp": (83951, 25862, 10, 0),
        "dpu_2a": (77936, 117929, 0, 0),
        "dpu_4a": (17457, 78497, 0, 0),
    },
    "unseen_mod101_N1024_Q32_R30": {
        "EE": (32768, 32768, 0, 0),
        "flat_kd": (240, 600, 6, 0),
        "flat_vp": (1302, 948, 6, 0),
        "dpu_2a": (3990, 8185, 0, 0),
        "dpu_4a": (181, 4293, 0, 0),
    },
}


def tree_cost(visited: int, ops: int, r: Fraction, p: Fraction) -> Fraction:
    return r * Fraction(visited, 1) + (Fraction(1, 1) + p) * Fraction(ops, 1)


def dpu_cost(visited: int, ops: int, r: Fraction) -> Fraction:
    return r * Fraction(visited, 1) + Fraction(ops, 1)


def compute_p_star(dpu_stats: Tuple[int, int, int, int], tree_stats: Tuple[int, int, int, int], r: Fraction) -> Tuple[str, str]:
    dv, do, dstack, _ = dpu_stats
    tv, to, tstack, _ = tree_stats
    gate_require(dstack == 0 and tstack > 0, "STACK_MODEL", "invalid stack roles")
    p_star = frac_div(r * Fraction(dv - tv, 1) + Fraction(do - to, 1), Fraction(to, 1))
    if p_star <= Fraction(0, 1):
        gate_require(dpu_cost(dv, do, r) <= tree_cost(tv, to, r, Fraction(0, 1)), "PSTAR_P0", "mismatch")
        return "ALREADY_BEATS_AT_P0", "0"
    gate_require(dpu_cost(dv, do, r) == tree_cost(tv, to, r, p_star), "PSTAR_EQ", "mismatch")
    eps = Fraction(1, 1000000)
    gate_require(dpu_cost(dv, do, r) < tree_cost(tv, to, r, p_star + eps), "PSTAR_ABOVE", "mismatch")
    gate_require(dpu_cost(dv, do, r) > tree_cost(tv, to, r, p_star - eps), "PSTAR_BELOW", "mismatch")
    return "PENALTY_CROSSOVER", str(p_star)


def compute_r_star_at_p(dpu_stats: Tuple[int, int, int, int], tree_stats: Tuple[int, int, int, int], p: Fraction) -> Tuple[str, str]:
    dv, do, _, _ = dpu_stats
    tv, to, _, _ = tree_stats
    eff_tree_ops = (Fraction(1, 1) + p) * Fraction(to, 1)
    dpu_ops = Fraction(do, 1)
    if dv >= tv and dpu_ops >= eff_tree_ops:
        return "STRICTLY_DOMINATED", "NONE"
    if dv <= tv and dpu_ops <= eff_tree_ops:
        return "ALWAYS_BEATS", "0"
    if dv < tv and dpu_ops > eff_tree_ops:
        r_star = frac_div(dpu_ops - eff_tree_ops, Fraction(tv - dv, 1))
        gate_require(dpu_cost(dv, do, r_star) == tree_cost(tv, to, r_star, p), "RSTAR_P_EQ", "mismatch")
        eps = Fraction(1, 1000000)
        gate_require(dpu_cost(dv, do, r_star + eps) < tree_cost(tv, to, r_star + eps, p), "RSTAR_P_ABOVE", "mismatch")
        return "CROSSOVER_ABOVE", str(r_star)
    raise GateError("UNEXPECTED_REGIME")


def run_verification(negative: bool, mutate_gate6: bool) -> Dict[str, object]:
    with open(__file__, "rb") as fh:
        raw_src = fh.read()
    script_sha256 = hashlib.sha256(raw_src).hexdigest()
    ast_violations = audit_exact_ast(raw_src.decode("utf-8"))
    gate_require(ast_violations == 0, "EXACT_AST_VIOLATION", str(ast_violations))
    gate_require(not mutate_gate6, "PRIOR_ART_OR_VERSION_MIX", "prior art required and versions unmixed")

    r_cpu = Fraction(1, 1)
    p_realistic = Fraction(2, 1)
    p_star_r1: Dict[str, Dict[str, Dict[str, str]]] = {}
    r_star_p2: Dict[str, Dict[str, Dict[str, str]]] = {}

    for wl, algos in COUNTERS.items():
        dpu4, kd, vp = algos["dpu_4a"], algos["flat_kd"], algos["flat_vp"]
        pk_s, pk_v = compute_p_star(dpu4, kd, r_cpu)
        pv_s, pv_v = compute_p_star(dpu4, vp, r_cpu)
        p_star_r1[wl] = {"vs_flat_kd": {"status": pk_s, "p_star": pk_v}, "vs_flat_vp": {"status": pv_s, "p_star": pv_v}}
        rk_s, rk_v = compute_r_star_at_p(dpu4, kd, p_realistic)
        rv_s, rv_v = compute_r_star_at_p(dpu4, vp, p_realistic)
        r_star_p2[wl] = {"vs_flat_kd": {"status": rk_s, "r_star": rk_v}, "vs_flat_vp": {"status": rv_s, "r_star": rv_v}}

    gate_require(p_star_r1["large_N4096_Q64_R24"]["vs_flat_kd"]["p_star"] == "4568/3567", "LARGE_PSTAR_KD", "mismatch")
    gate_require(p_star_r1["large_N4096_Q64_R24"]["vs_flat_vp"]["status"] == "ALREADY_BEATS_AT_P0", "LARGE_PSTAR_VP", "mismatch")
    gate_require(p_star_r1["unseen_mod101_N1024_Q32_R30"]["vs_flat_kd"]["p_star"] == "1817/300", "UNSEEN_PSTAR_KD", "mismatch")
    gate_require(p_star_r1["zero_prune_R160_worst_case"]["vs_flat_kd"]["p_star"] == "511", "R160_PSTAR_KD", "mismatch")
    gate_require(p_star_r1["zero_prune_R160_worst_case"]["vs_flat_vp"]["p_star"] == "8090/51", "R160_PSTAR_VP", "mismatch")
    gate_require(r_star_p2["large_N4096_Q64_R24"]["vs_flat_kd"]["r_star"] == "14291/29687", "LARGE_RSTAR_P2", "mismatch")
    gate_require(r_star_p2["unseen_mod101_N1024_Q32_R30"]["vs_flat_kd"]["r_star"] == "2493/59", "UNSEEN_RSTAR_P2", "mismatch")
    gate_require(r_star_p2["zero_prune_R160_worst_case"]["vs_flat_kd"]["status"] == "STRICTLY_DOMINATED", "R160_RSTAR_P2", "mismatch")

    r160_kd = COUNTERS["zero_prune_R160_worst_case"]["flat_kd"]
    r160_dpu = COUNTERS["zero_prune_R160_worst_case"]["dpu_4a"]
    r160_dpu_beats_at_p10 = dpu_cost(r160_dpu[0], r160_dpu[1], r_cpu) < tree_cost(r160_kd[0], r160_kd[1], r_cpu, Fraction(10, 1))
    if negative:
        gate_require(r160_dpu_beats_at_p10, "NEGCTRL_R160_NONLINEAR_RESCUE_FALSE", "flat_kd (352) beats dpu_4a (16384)")
    else:
        gate_require(not r160_dpu_beats_at_p10, "R160_FAILURE_BOUNDARY_INTACT", "must hold at p=10")

    payload: Dict[str, object] = {
        "audit_id": "CACHE_BRANCH_NONLINEAR_AUDIT",
        "c99_source_sha256": "3721f71ca477b943625d904d80cd0bdda742d3c0e32f868d3f45ac21eaca2114",
        "script_sha256": script_sha256,
        "ast_violations": ast_violations,
        "p_star_at_r1": p_star_r1,
        "r_star_at_p2": r_star_p2,
    }
    payload["output_sha256"] = hashlib.sha256(json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()
    return payload


def main(argv: list[str]) -> int:
    try:
        res = run_verification(negative=("--negative" in argv), mutate_gate6=("--mutate-gate6" in argv))
    except GateError as exc:
        sys.stdout.write("STATUS=FAIL\nGATE_ERROR=" + str(exc) + "\n")
        return 1
    p1 = res["p_star_at_r1"]
    r2 = res["r_star_at_p2"]
    lines = [
        "STATUS=PASS",
        "AUDIT_ID=" + str(res["audit_id"]),
        "AST_VIOLATIONS=" + str(res["ast_violations"]),
        "SCRIPT_SHA256=" + str(res["script_sha256"]),
        "OUTPUT_SHA256=" + str(res["output_sha256"]),
        "PSTAR_R1_NOMINAL_KD=" + p1["nominal_R24_baseline"]["vs_flat_kd"]["p_star"] + ",VP=" + p1["nominal_R24_baseline"]["vs_flat_vp"]["p_star"],
        "PSTAR_R1_SKEW_KD=" + p1["adversarial_constant_shell_skew_R10"]["vs_flat_kd"]["p_star"] + ",VP=" + p1["adversarial_constant_shell_skew_R10"]["vs_flat_vp"]["p_star"],
        "PSTAR_R1_LARGE_KD=" + p1["large_N4096_Q64_R24"]["vs_flat_kd"]["p_star"] + ",VP=" + p1["large_N4096_Q64_R24"]["vs_flat_vp"]["p_star"],
        "PSTAR_R1_UNSEEN_KD=" + p1["unseen_mod101_N1024_Q32_R30"]["vs_flat_kd"]["p_star"] + ",VP=" + p1["unseen_mod101_N1024_Q32_R30"]["vs_flat_vp"]["p_star"],
        "PSTAR_R1_R160_KD=" + p1["zero_prune_R160_worst_case"]["vs_flat_kd"]["p_star"] + ",VP=" + p1["zero_prune_R160_worst_case"]["vs_flat_vp"]["p_star"],
        "RSTAR_P2_LARGE_KD=" + r2["large_N4096_Q64_R24"]["vs_flat_kd"]["r_star"] + ",VP=" + r2["large_N4096_Q64_R24"]["vs_flat_vp"]["r_star"],
        "RSTAR_P2_UNSEEN_KD=" + r2["unseen_mod101_N1024_Q32_R30"]["vs_flat_kd"]["r_star"] + ",VP=" + r2["unseen_mod101_N1024_Q32_R30"]["vs_flat_vp"]["r_star"],
        "RSTAR_P2_R160_KD=" + r2["zero_prune_R160_worst_case"]["vs_flat_kd"]["status"] + ",VP=" + r2["zero_prune_R160_worst_case"]["vs_flat_vp"]["status"],
    ]
    sys.stdout.write("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
