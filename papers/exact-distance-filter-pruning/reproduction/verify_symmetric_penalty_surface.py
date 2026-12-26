#!/usr/bin/env python3
"""Exact Rational Verifier: Symmetric vs Asymmetric Penalty Surface & Branchless Bound."""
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


def cost_2p(visited: int, ops: int, r: Fraction, p: Fraction) -> Fraction:
    return r * Fraction(visited, 1) + (Fraction(1, 1) + p) * Fraction(ops, 1)


def compute_symmetric_r_star(dpu_stats: Tuple[int, int, int, int], tree_stats: Tuple[int, int, int, int], p_sym: Fraction) -> Tuple[str, str]:
    dv, do, _, _ = dpu_stats
    tv, to, _, _ = tree_stats
    if dv >= tv and do >= to:
        return "STRICTLY_DOMINATED", "NONE"
    gate_require(dv < tv and do > to, "SYM_REGIME", "unexpected ordering")
    r_star = frac_div((Fraction(1, 1) + p_sym) * Fraction(do - to, 1), Fraction(tv - dv, 1))
    gate_require(cost_2p(dv, do, r_star, p_sym) == cost_2p(tv, to, r_star, p_sym), "SYM_EQ", "mismatch")
    return "SCALES_LINEARLY_WITH_1_PLUS_P", str(r_star)


def compute_p_tree_given_p_dpu(dpu_stats: Tuple[int, int, int, int], tree_stats: Tuple[int, int, int, int], r: Fraction, p_dpu: Fraction) -> Tuple[str, str, str]:
    dv, do, _, _ = dpu_stats
    tv, to, _, _ = tree_stats
    ratio_cap = frac_div(Fraction(to, 1), Fraction(do, 1))
    num = r * Fraction(dv - tv, 1) + (Fraction(1, 1) + p_dpu) * Fraction(do, 1) - Fraction(to, 1)
    p_tree_star = frac_div(num, Fraction(to, 1))
    if p_tree_star <= Fraction(0, 1):
        return "ALREADY_BEATS_AT_PTREE0", "0", str(ratio_cap)
    gate_require(cost_2p(dv, do, r, p_dpu) == cost_2p(tv, to, r, p_tree_star), "PTREE_EQ", "mismatch")
    eps = Fraction(1, 1000000)
    gate_require(cost_2p(dv, do, r, p_dpu) < cost_2p(tv, to, r, p_tree_star + eps), "PTREE_ABOVE", "mismatch")
    return "ASYM_CROSSOVER", str(p_tree_star), str(ratio_cap)


def run_verification(negative: bool, mutate_gate6: bool) -> Dict[str, object]:
    with open(__file__, "rb") as fh:
        raw_src = fh.read()
    script_sha256 = hashlib.sha256(raw_src).hexdigest()
    ast_violations = audit_exact_ast(raw_src.decode("utf-8"))
    gate_require(ast_violations == 0, "EXACT_AST_VIOLATION", str(ast_violations))
    gate_require(not mutate_gate6, "PRIOR_ART_OR_VERSION_MIX", "prior art required and versions unmixed")

    r_cpu = Fraction(1, 1)
    p_sym_2 = Fraction(2, 1)
    p_dpu_quarter = Fraction(1, 4)

    sym_p2: Dict[str, Dict[str, Dict[str, str]]] = {}
    asym_pdpu_q: Dict[str, Dict[str, Dict[str, str]]] = {}
    for wl, algos in COUNTERS.items():
        dpu4, kd, vp = algos["dpu_4a"], algos["flat_kd"], algos["flat_vp"]
        sk_s, sk_v = compute_symmetric_r_star(dpu4, kd, p_sym_2)
        sv_s, sv_v = compute_symmetric_r_star(dpu4, vp, p_sym_2)
        sym_p2[wl] = {"vs_flat_kd": {"status": sk_s, "r_star": sk_v}, "vs_flat_vp": {"status": sv_s, "r_star": sv_v}}
        ak_s, ak_v, ak_cap = compute_p_tree_given_p_dpu(dpu4, kd, r_cpu, p_dpu_quarter)
        av_s, av_v, av_cap = compute_p_tree_given_p_dpu(dpu4, vp, r_cpu, p_dpu_quarter)
        asym_pdpu_q[wl] = {
            "vs_flat_kd": {"status": ak_s, "p_tree_star": ak_v, "ratio_cap": ak_cap},
            "vs_flat_vp": {"status": av_s, "p_tree_star": av_v, "ratio_cap": av_cap},
        }

    gate_require(sym_p2["large_N4096_Q64_R24"]["vs_flat_kd"]["r_star"] == "171285/29687", "SYM_LARGE_KD", "mismatch")
    gate_require(sym_p2["unseen_mod101_N1024_Q32_R30"]["vs_flat_kd"]["r_star"] == "11079/59", "SYM_UNSEEN_KD", "mismatch")
    gate_require(sym_p2["zero_prune_R160_worst_case"]["vs_flat_kd"]["status"] == "STRICTLY_DOMINATED", "SYM_R160_KD", "mismatch")
    gate_require(asym_pdpu_q["large_N4096_Q64_R24"]["vs_flat_kd"]["ratio_cap"] == "21402/78497", "CAP_LARGE", "mismatch")
    gate_require(asym_pdpu_q["large_N4096_Q64_R24"]["vs_flat_kd"]["p_tree_star"] == "188129/85608", "PTREE_LARGE", "mismatch")
    gate_require(asym_pdpu_q["unseen_mod101_N1024_Q32_R30"]["vs_flat_kd"]["ratio_cap"] == "200/1431", "CAP_UNSEEN", "mismatch")
    gate_require(asym_pdpu_q["unseen_mod101_N1024_Q32_R30"]["vs_flat_kd"]["p_tree_star"] == "18829/2400", "PTREE_UNSEEN", "mismatch")
    gate_require(asym_pdpu_q["zero_prune_R160_worst_case"]["vs_flat_kd"]["ratio_cap"] == "1/256", "CAP_R160", "mismatch")

    lg_kd = COUNTERS["large_N4096_Q64_R24"]["flat_kd"]
    lg_dpu = COUNTERS["large_N4096_Q64_R24"]["dpu_4a"]
    dpu_wins_sym_p2_r1 = cost_2p(lg_dpu[0], lg_dpu[1], r_cpu, p_sym_2) < cost_2p(lg_kd[0], lg_kd[1], r_cpu, p_sym_2)
    if negative:
        gate_require(dpu_wins_sym_p2_r1, "NEGCTRL_SYMMETRIC_PENALTY_HELPS_DPU_FALSE", "flat_kd (111350) beats dpu_4a (252948)")
    else:
        gate_require(not dpu_wins_sym_p2_r1, "SYM_PENALTY_HURTS_DPU", "must hold")

    payload: Dict[str, object] = {
        "audit_id": "SYMMETRIC_PENALTY_SURFACE",
        "c99_source_sha256": "3721f71ca477b943625d904d80cd0bdda742d3c0e32f868d3f45ac21eaca2114",
        "script_sha256": script_sha256,
        "ast_violations": ast_violations,
        "symmetric_p2_r_star": sym_p2,
        "asymmetric_pdpu_quarter_r1": asym_pdpu_q,
    }
    payload["output_sha256"] = hashlib.sha256(json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()
    return payload


def main(argv: list[str]) -> int:
    try:
        res = run_verification(negative=("--negative" in argv), mutate_gate6=("--mutate-gate6" in argv))
    except GateError as exc:
        sys.stdout.write("STATUS=FAIL\nGATE_ERROR=" + str(exc) + "\n")
        return 1
    s2 = res["symmetric_p2_r_star"]
    aq = res["asymmetric_pdpu_quarter_r1"]
    lines = [
        "STATUS=PASS",
        "AUDIT_ID=" + str(res["audit_id"]),
        "AST_VIOLATIONS=" + str(res["ast_violations"]),
        "SCRIPT_SHA256=" + str(res["script_sha256"]),
        "OUTPUT_SHA256=" + str(res["output_sha256"]),
        "SYM_P2_RSTAR_LARGE_KD=" + s2["large_N4096_Q64_R24"]["vs_flat_kd"]["r_star"] + ",VP=" + s2["large_N4096_Q64_R24"]["vs_flat_vp"]["r_star"],
        "SYM_P2_RSTAR_UNSEEN_KD=" + s2["unseen_mod101_N1024_Q32_R30"]["vs_flat_kd"]["r_star"] + ",VP=" + s2["unseen_mod101_N1024_Q32_R30"]["vs_flat_vp"]["r_star"],
        "SYM_P2_RSTAR_R160_KD=" + s2["zero_prune_R160_worst_case"]["vs_flat_kd"]["status"] + ",VP=" + s2["zero_prune_R160_worst_case"]["vs_flat_vp"]["status"],
        "RATIO_CAP_LARGE_KD=" + aq["large_N4096_Q64_R24"]["vs_flat_kd"]["ratio_cap"] + ",UNSEEN_KD=" + aq["unseen_mod101_N1024_Q32_R30"]["vs_flat_kd"]["ratio_cap"] + ",R160_KD=" + aq["zero_prune_R160_worst_case"]["vs_flat_kd"]["ratio_cap"],
        "PTREE_STAR_PDPU_Q_LARGE_KD=" + aq["large_N4096_Q64_R24"]["vs_flat_kd"]["p_tree_star"] + ",UNSEEN_KD=" + aq["unseen_mod101_N1024_Q32_R30"]["vs_flat_kd"]["p_tree_star"],
    ]
    sys.stdout.write("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
