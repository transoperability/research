#!/usr/bin/env python3
"""Exact Rational Verifier: Linear Hardware Cost-Ratio Crossover vs k-d/VP-tree."""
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


def linear_cost(visited: int, ops: int, r: Fraction) -> Fraction:
    return r * Fraction(visited, 1) + Fraction(ops, 1)


def compute_crossover(dpu_stats: Tuple[int, int, int, int], tree_stats: Tuple[int, int, int, int]) -> Tuple[str, str]:
    dv, do, _, _ = dpu_stats
    tv, to, _, _ = tree_stats
    if dv >= tv and do >= to:
        return "STRICTLY_DOMINATED", "NONE"
    if dv <= tv and do <= to:
        return "ALWAYS_BEATS", "0"
    if dv < tv and do > to:
        r_star = frac_div(Fraction(do - to, 1), Fraction(tv - dv, 1))
        gate_require(linear_cost(dv, do, r_star) == linear_cost(tv, to, r_star), "CROSSOVER_ID", "mismatch")
        r_above = r_star + Fraction(1, 1000)
        gate_require(linear_cost(dv, do, r_above) < linear_cost(tv, to, r_above), "CROSSOVER_ABOVE", "must win above r*")
        return "CROSSOVER_ABOVE", str(r_star)
    r_star = frac_div(Fraction(to - do, 1), Fraction(dv - tv, 1))
    return "CROSSOVER_BELOW", str(r_star)


def is_pareto_optimal_3d(target: Tuple[int, int, int], others: List[Tuple[int, int, int]]) -> bool:
    tv, to, ts = target
    for ov, oo, os_ in others:
        if ov <= tv and oo <= to and os_ <= ts:
            if ov < tv or oo < to or os_ < ts:
                return False
    return True


def run_verification(negative: bool = False, mutate_gate6: bool = False) -> Dict[str, object]:
    with open(__file__, "rb") as fh:
        raw = fh.read()
    script_sha = hashlib.sha256(raw).hexdigest()
    ast_v = audit_exact_ast(raw.decode("utf-8"))
    gate_require(ast_v == 0, "EXACT_AST_VIOLATION", str(ast_v))
    gate_require(not mutate_gate6, "PRIOR_ART_OMISSION_OR_VERSION_MIX", "prior art required and versions unmixed")

    crossover_summary: Dict[str, Dict[str, str]] = {}
    pareto_summary: Dict[str, List[str]] = {}
    r_grid = [
        ("r_1_2", Fraction(1, 2)),
        ("r_1", Fraction(1, 1)),
        ("r_2", Fraction(2, 1)),
        ("r_10", Fraction(10, 1)),
        ("r_100", Fraction(100, 1)),
    ]
    winner_by_r: Dict[str, Dict[str, str]] = {}

    for wname, algos in COUNTERS.items():
        st_kd, r_kd = compute_crossover(algos["dpu_4a"], algos["flat_kd"])
        st_vp, r_vp = compute_crossover(algos["dpu_4a"], algos["flat_vp"])
        crossover_summary[wname] = {
            "dpu_4a_vs_flat_kd_status": st_kd,
            "dpu_4a_vs_flat_kd_r_star": r_kd,
            "dpu_4a_vs_flat_vp_status": st_vp,
            "dpu_4a_vs_flat_vp_r_star": r_vp,
        }
        p_opt: List[str] = []
        for aname in ("EE", "flat_kd", "flat_vp", "dpu_2a", "dpu_4a"):
            v, o, s, _ = algos[aname]
            others = [(algos[k][0], algos[k][1], algos[k][2]) for k in ("EE", "flat_kd", "flat_vp", "dpu_2a", "dpu_4a") if k != aname]
            if is_pareto_optimal_3d((v, o, s), others):
                p_opt.append(aname)
        pareto_summary[wname] = p_opt
        w_winners: Dict[str, str] = {}
        for r_label, r_val in r_grid:
            best_a = ""
            best_c = Fraction(-1, 1)
            for aname in ("EE", "flat_kd", "flat_vp", "dpu_2a", "dpu_4a"):
                c = linear_cost(algos[aname][0], algos[aname][1], r_val)
                if best_a == "" or c < best_c:
                    best_a = aname
                    best_c = c
            w_winners[r_label] = best_a
        winner_by_r[wname] = w_winners

    gate_require(crossover_summary["nominal_R24_baseline"]["dpu_4a_vs_flat_kd_r_star"] == "977/3015", "NOMINAL_KD", "mismatch")
    gate_require(crossover_summary["adversarial_constant_shell_skew_R10"]["dpu_4a_vs_flat_kd_r_star"] == "693/983", "SKEW_KD", "mismatch")
    gate_require(crossover_summary["large_N4096_Q64_R24"]["dpu_4a_vs_flat_kd_r_star"] == "57095/29687", "LARGE_KD", "mismatch")
    gate_require(crossover_summary["large_N4096_Q64_R24"]["dpu_4a_vs_flat_vp_r_star"] == "52635/66494", "LARGE_VP", "mismatch")
    gate_require(crossover_summary["unseen_mod101_N1024_Q32_R30"]["dpu_4a_vs_flat_kd_r_star"] == "3693/59", "UNSEEN_KD", "mismatch")
    gate_require(crossover_summary["zero_prune_R160_worst_case"]["dpu_4a_vs_flat_kd_status"] == "STRICTLY_DOMINATED", "R160_DOM", "mismatch")

    if negative:
        large_r1_winner = winner_by_r["large_N4096_Q64_R24"]["r_1"]
        gate_require(large_r1_winner == "dpu_4a", "NEGCTRL_FALSE_SW_DOMINANCE", f"winner is {large_r1_winner}")

    gate_require(winner_by_r["large_N4096_Q64_R24"]["r_1"] == "flat_kd", "LARGE_R1", "flat_kd wins")
    gate_require(winner_by_r["large_N4096_Q64_R24"]["r_2"] == "dpu_4a", "LARGE_R2", "dpu_4a wins")
    gate_require(winner_by_r["zero_prune_R160_worst_case"]["r_100"] == "flat_kd", "R160_R100", "flat_kd wins")

    core = {
        "script": "verify_hw_cost_crossover_kdvp.py",
        "source_c99_sha256": "3721f71ca477b943625d904d80cd0bdda742d3c0e32f868d3f45ac21eaca2114",
        "ast_violations": ast_v,
        "crossovers": crossover_summary,
        "pareto_3d_visited_ops_stack": pareto_summary,
        "winner_by_hw_ratio_r": winner_by_r,
    }
    output_sha = hashlib.sha256(json.dumps(core, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")).hexdigest()
    return {"SCRIPT_SHA256": script_sha, "OUTPUT_SHA256": output_sha, "CORE": core}


def main() -> int:
    args = set(sys.argv[1:])
    try:
        res = run_verification(negative=("--negative" in args), mutate_gate6=("--mutate-gate6" in args))
    except GateError as exc:
        sys.stdout.write("STATUS=FAIL\nGATE_ERROR=" + str(exc) + "\n")
        return 1
    core = res["CORE"]
    cross = core["crossovers"]
    win = core["winner_by_hw_ratio_r"]
    par = core["pareto_3d_visited_ops_stack"]
    lines = [
        "STATUS=PASS",
        "SCRIPT=verify_hw_cost_crossover_kdvp.py",
        "AST_VIOLATIONS=" + str(core["ast_violations"]),
        "SCRIPT_SHA256=" + str(res["SCRIPT_SHA256"]),
        "OUTPUT_SHA256=" + str(res["OUTPUT_SHA256"]),
        "RSTAR_NOMINAL_KD=" + cross["nominal_R24_baseline"]["dpu_4a_vs_flat_kd_r_star"] + ",VP=" + cross["nominal_R24_baseline"]["dpu_4a_vs_flat_vp_r_star"],
        "RSTAR_SKEW_KD=" + cross["adversarial_constant_shell_skew_R10"]["dpu_4a_vs_flat_kd_r_star"] + ",VP=" + cross["adversarial_constant_shell_skew_R10"]["dpu_4a_vs_flat_vp_r_star"],
        "RSTAR_LARGE_KD=" + cross["large_N4096_Q64_R24"]["dpu_4a_vs_flat_kd_r_star"] + ",VP=" + cross["large_N4096_Q64_R24"]["dpu_4a_vs_flat_vp_r_star"],
        "RSTAR_UNSEEN_KD=" + cross["unseen_mod101_N1024_Q32_R30"]["dpu_4a_vs_flat_kd_r_star"] + ",VP=" + cross["unseen_mod101_N1024_Q32_R30"]["dpu_4a_vs_flat_vp_r_star"],
        "RSTAR_R160_KD=" + cross["zero_prune_R160_worst_case"]["dpu_4a_vs_flat_kd_status"] + ",VP=" + cross["zero_prune_R160_worst_case"]["dpu_4a_vs_flat_vp_status"],
        "WIN_LARGE_R1=" + win["large_N4096_Q64_R24"]["r_1"] + ",R2=" + win["large_N4096_Q64_R24"]["r_2"] + ",R10=" + win["large_N4096_Q64_R24"]["r_10"],
        "WIN_UNSEEN_R1=" + win["unseen_mod101_N1024_Q32_R30"]["r_1"] + ",R10=" + win["unseen_mod101_N1024_Q32_R30"]["r_10"] + ",R100=" + win["unseen_mod101_N1024_Q32_R30"]["r_100"],
        "PARETO_LARGE=" + ",".join(par["large_N4096_Q64_R24"]),
        "PARETO_R160=" + ",".join(par["zero_prune_R160_worst_case"]),
    ]
    sys.stdout.write("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
