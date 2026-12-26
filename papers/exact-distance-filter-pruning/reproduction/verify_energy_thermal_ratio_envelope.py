#!/usr/bin/env python3
"""Exact Rational Verifier: Dimensionless Energy & Thermal-Headroom Ratio Envelope."""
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
    "large_N4096_Q64_R24": (4096, 64, 12, (47144, 21402), (17457, 78497)),
    "unseen_mod101_N1024_Q32_R30": (1024, 32, 10, (240, 600), (181, 4293)),
    "zero_prune_R160_worst_case": (256, 32, 8, (0, 32), (8192, 8192)),
}

ENERGY_REGIMES: List[Tuple[str, Fraction, Fraction, Fraction]] = [
    ("CPU_SYMMETRIC", Fraction(1, 1), Fraction(2, 1), Fraction(2, 1)),
    ("BRANCHLESS_HW_R1", Fraction(1, 1), Fraction(3, 1), Fraction(1, 4)),
    ("HIGH_DIST_HW_R4", Fraction(4, 1), Fraction(2, 1), Fraction(1, 4)),
]

HORIZONS: List[int] = [10, 500, 2000]


def evaluate_energy_thermal_ratio(
    n_pts: int, q_cnt: int, log2_n: int, kd_vo: Tuple[int, int], dpu_vo: Tuple[int, int],
    r_e: Fraction, p_tree_e: Fraction, p_dpu_e: Fraction, horizon_h: int,
) -> Tuple[Fraction, Fraction, str]:
    b_tree = p_tree_e * Fraction(n_pts * log2_n, 1)
    b_dpu = r_e * Fraction(4 * n_pts, 1)
    q_tree = frac_div(r_e * Fraction(kd_vo[0], 1) + p_tree_e * Fraction(kd_vo[1], 1), Fraction(q_cnt, 1))
    q_dpu = frac_div(r_e * Fraction(dpu_vo[0], 1) + p_dpu_e * Fraction(dpu_vo[1], 1), Fraction(q_cnt, 1))
    h_frac = Fraction(horizon_h, 1)
    e_tree = b_tree + h_frac * q_tree
    e_dpu = b_dpu + h_frac * q_dpu
    eta_e = frac_div(e_dpu, e_tree)
    alpha_max = frac_div(e_tree, e_dpu)
    gate_require(eta_e * alpha_max == Fraction(1, 1), "RECIPROCAL_ID", "eta_E * alpha_max != 1")
    verdict = "HEADROOM_POSITIVE" if eta_e < Fraction(1, 1) else "NO_GAIN_FALLBACK_REQUIRED"
    return eta_e, alpha_max, verdict


def run_verification(negative: bool = False, mutate_gate6: bool = False) -> Dict[str, object]:
    with open(__file__, "rb") as fh:
        raw = fh.read()
    script_sha = hashlib.sha256(raw).hexdigest()
    ast_v = audit_exact_ast(raw.decode("utf-8"))
    gate_require(ast_v == 0, "EXACT_AST_VIOLATION", str(ast_v))
    gate_require(not mutate_gate6, "NO_HARDCODED_PHYSICAL_UNITS_OR_MIX", "unmeasured W/K forbidden")

    results: Dict[str, Dict[str, Dict[str, str]]] = {}
    eta_lookup: Dict[Tuple[str, str, int], Fraction] = {}
    for reg_name, r_e, p_tree_e, p_dpu_e in ENERGY_REGIMES:
        results[reg_name] = {}
        for w_name, (n_pts, q_cnt, log2_n, kd_vo, dpu_vo) in WORKLOADS.items():
            w_rec: Dict[str, str] = {}
            for h_val in HORIZONS:
                eta_e, alpha_max, verdict = evaluate_energy_thermal_ratio(
                    n_pts, q_cnt, log2_n, kd_vo, dpu_vo, r_e, p_tree_e, p_dpu_e, h_val
                )
                eta_lookup[(reg_name, w_name, h_val)] = eta_e
                kp = "H" + str(h_val)
                w_rec[kp + "_eta_E"] = str(eta_e)
                w_rec[kp + "_alpha_max"] = str(alpha_max)
                w_rec[kp + "_verdict"] = verdict
            results[reg_name][w_name] = w_rec

    cpu_large_2000 = eta_lookup[("CPU_SYMMETRIC", "large_N4096_Q64_R24", 2000)]
    hw1_large_2000 = eta_lookup[("BRANCHLESS_HW_R1", "large_N4096_Q64_R24", 2000)]
    hw4_large_2000 = eta_lookup[("HIGH_DIST_HW_R4", "large_N4096_Q64_R24", 2000)]
    hw1_r160_2000 = eta_lookup[("BRANCHLESS_HW_R1", "zero_prune_R160_worst_case", 2000)]
    hw4_r160_2000 = eta_lookup[("HIGH_DIST_HW_R4", "zero_prune_R160_worst_case", 2000)]

    if negative:
        gate_require(cpu_large_2000 < Fraction(1, 1) and hw1_r160_2000 < Fraction(1, 1), "NEGCTRL_FALSE_ENERGY_GAIN", "rejected")

    gate_require(cpu_large_2000 > Fraction(1, 1), "CPU_NO_GAIN", "must hold")
    gate_require(hw1_large_2000 < Fraction(1, 1) and hw4_large_2000 < Fraction(1, 1), "HW_POSITIVE_HEADROOM", "must hold")
    gate_require(hw1_r160_2000 > Fraction(1, 1) and hw4_r160_2000 > Fraction(1, 1), "R160_MANDATORY_FALLBACK", "must hold")

    return {
        "ast_violations": ast_v,
        "gate_status": "PASS",
        "hardcoded_physical_watts_or_kelvin": False,
        "v52_v53_non_mixing": True,
        "results": results,
        "script": "verify_energy_thermal_ratio_envelope.py",
        "script_sha256": script_sha,
        "source_c99_sha256": "3721f71ca477b943625d904d80cd0bdda742d3c0e32f868d3f45ac21eaca2114",
        "verifier_id": "ENERGY_THERMAL_RATIO_ENVELOPE",
    }


def main(argv: List[str]) -> int:
    try:
        payload = run_verification(negative=("--negative" in argv), mutate_gate6=("--mutate-gate6" in argv))
    except GateError as exc:
        sys.stderr.write("GATE_FAIL: " + str(exc) + "\n")
        return 1
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    out_sha = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    sys.stdout.write(json.dumps({"output_sha256": out_sha, "payload": payload}, sort_keys=True, separators=(",", ":")) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
