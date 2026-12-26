#!/usr/bin/env python3
"""Exact Rational Verifier: Gated Adaptive Probe Selection (gate 1/250, K = 4).

Computes exact worst-case competitive ratios across 16 (workload, refresh-regime)
cells within the fixed candidate family {STATIC_EE, STATIC_1a, STATIC_2a, STATIC_4a}
using sealed x86_64 GCC 12.2.0 C99 -O2 integer nanosecond medians.
"""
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


def exact_floor_fraction(x: Fraction) -> int:
    q, _ = divmod(x.numerator, x.denominator)
    return q


def exact_median_of_three(a: int, b: int, c: int) -> int:
    return sorted([a, b, c])[1]


def audit_exact_ast(source_text: str) -> int:
    tree = ast.parse(source_text)
    forbidden_imports = {"random", "time", "datetime", "math", "numpy", "scipy", "decimal", "pathlib"}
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


def cost_per_query_ns(build_ns: int, batch_ns: int, batch_q: int, rho: Fraction) -> Fraction:
    q_ns = frac_div(Fraction(batch_ns, 1), Fraction(batch_q, 1))
    return rho * Fraction(build_ns, 1) + q_ns


def select_oracle_mode(modes: Dict[str, Tuple[int, int]], batch_q: int, rho: Fraction) -> Tuple[str, Fraction]:
    best_name = ""
    best_cost = Fraction(-1, 1)
    for name in ("EE", "1a", "2a", "4a"):
        b_ns, qb_ns = modes[name]
        c = cost_per_query_ns(b_ns, qb_ns, batch_q, rho)
        if best_name == "" or c < best_cost:
            best_name = name
            best_cost = c
    return best_name, best_cost


def sha256_canonical(obj: object) -> str:
    payload = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def run_verification(negative: bool = False, mutate_gate6: bool = False) -> Dict[str, object]:
    with open(__file__, "rb") as fh:
        raw = fh.read()
    script_sha = hashlib.sha256(raw).hexdigest()
    ast_v = audit_exact_ast(raw.decode("utf-8"))
    gate_require(ast_v == 0, "EXACT_AST_VIOLATION", str(ast_v))

    workloads: Dict[str, Tuple[int, Dict[str, Tuple[int, int]]]] = {
        "nominal_R24_baseline": (
            32,
            {
                "EE": (0, exact_median_of_three(11365, 10392, 10392)),
                "1a": (exact_median_of_three(8349, 8228, 8122), exact_median_of_three(9327, 9413, 9413)),
                "2a": (exact_median_of_three(16989, 16704, 16368), exact_median_of_three(11161, 9596, 9596)),
                "4a": (exact_median_of_three(38272, 39672, 38827), exact_median_of_three(8430, 7819, 7819)),
            },
        ),
        "zero_prune_R160_worst_case": (
            32,
            {
                "EE": (0, exact_median_of_three(15199, 13802, 13802)),
                "1a": (exact_median_of_three(8082, 7575, 7586), exact_median_of_three(15804, 14422, 14422)),
                "2a": (exact_median_of_three(16422, 15351, 15681), exact_median_of_three(15957, 15101, 15101)),
                "4a": (exact_median_of_three(40038, 37019, 34464), exact_median_of_three(17622, 15938, 15938)),
            },
        ),
        "adversarial_constant_shell_skew_R10": (
            32,
            {
                "EE": (0, exact_median_of_three(9435, 8965, 8965)),
                "1a": (exact_median_of_three(4641, 4670, 3988), exact_median_of_three(10017, 9517, 9517)),
                "2a": (exact_median_of_three(13141, 12870, 11161), exact_median_of_three(8061, 7508, 7508)),
                "4a": (exact_median_of_three(37371, 35041, 30166), exact_median_of_three(8049, 7534, 7534)),
            },
        ),
        "large_N4096_Q64_R24": (
            64,
            {
                "EE": (0, exact_median_of_three(313156, 292591, 292591)),
                "1a": (exact_median_of_three(164600, 193629, 186038), exact_median_of_three(273555, 259389, 259389)),
                "2a": (exact_median_of_three(407509, 434295, 425922), exact_median_of_three(267539, 247329, 247329)),
                "4a": (exact_median_of_three(866473, 908881, 851433), exact_median_of_three(199658, 199721, 199721)),
            },
        ),
    }

    regimes: List[Tuple[str, Fraction]] = [
        ("dynamic_slam_1q", Fraction(1, 1)),
        ("sliding_window_10q", Fraction(1, 10)),
        ("semi_static_500q", Fraction(1, 500)),
        ("static_map_2000q", Fraction(1, 2000)),
    ]

    rho_gate = Fraction(1, 250)
    k_probe = Fraction(4, 1)
    worst_cr: Dict[str, Tuple[Fraction, str]] = {}
    probe_budgets: Dict[str, Dict[str, object]] = {}

    for w_name in sorted(workloads.keys()):
        batch_q, modes = workloads[w_name]
        b_ee, qb_ee = modes["EE"]
        gate_require(b_ee == 0, "EE_BUILD_NONZERO", w_name)
        q_ee = frac_div(Fraction(qb_ee, 1), Fraction(batch_q, 1))
        p_probe = k_probe * q_ee
        w_budgets: Dict[str, object] = {}

        for r_name, rho in regimes:
            oracle_mode, c_oracle = select_oracle_mode(modes, batch_q, rho)
            c_ee = cost_per_query_ns(0, qb_ee, batch_q, rho)
            c_1a = cost_per_query_ns(modes["1a"][0], modes["1a"][1], batch_q, rho)
            c_2a = cost_per_query_ns(modes["2a"][0], modes["2a"][1], batch_q, rho)
            c_4a = cost_per_query_ns(modes["4a"][0], modes["4a"][1], batch_q, rho)

            if c_oracle < c_ee:
                p_max = frac_div(c_ee - c_oracle, rho)
                k_max_exact = frac_div(p_max, q_ee)
                k_max_floor = exact_floor_fraction(k_max_exact)
            else:
                k_max_floor = 0

            use_gate = (not mutate_gate6) and (rho > rho_gate)
            if use_gate:
                c_adapt = c_ee
                adapt_mode = "EE_GATED"
            else:
                if negative and w_name == "zero_prune_R160_worst_case":
                    c_adapt = rho * p_probe + c_4a
                    adapt_mode = "4a_MISCLASSIFIED"
                else:
                    c_adapt = rho * p_probe + c_oracle
                    adapt_mode = oracle_mode + "_PROBED"

            cell_tag = w_name + "@" + r_name
            strat_costs = {
                "STATIC_EE": c_ee,
                "STATIC_1a": c_1a,
                "STATIC_2a": c_2a,
                "STATIC_4a": c_4a,
                "GATED_ADAPTIVE_K4": c_adapt,
            }
            for s_name, s_cost in strat_costs.items():
                cr = frac_div(s_cost, c_oracle)
                if s_name not in worst_cr or cr > worst_cr[s_name][0]:
                    worst_cr[s_name] = (cr, cell_tag)

            w_budgets[r_name] = {
                "adapt_mode": adapt_mode,
                "beats_ee_with_k4": (c_adapt < c_ee),
                "k_max_floor": k_max_floor,
                "oracle_mode": oracle_mode,
            }

        probe_budgets[w_name] = w_budgets

    cr_adapt = worst_cr["GATED_ADAPTIVE_K4"][0]
    cr_ee = worst_cr["STATIC_EE"][0]
    cr_1a = worst_cr["STATIC_1a"][0]
    cr_2a = worst_cr["STATIC_2a"][0]
    cr_4a = worst_cr["STATIC_4a"][0]

    gate_require(
        cr_adapt <= Fraction(101, 100),
        "ADAPT_CR_BOUND",
        "worst CR=" + str(cr_adapt) + " at " + worst_cr["GATED_ADAPTIVE_K4"][1],
    )
    for s_name, s_cr in (
        ("STATIC_EE", cr_ee),
        ("STATIC_1a", cr_1a),
        ("STATIC_2a", cr_2a),
        ("STATIC_4a", cr_4a),
    ):
        gate_require(
            cr_adapt < s_cr,
            "DOMINANCE_" + s_name,
            "cr_adapt=" + str(cr_adapt) + " not < " + str(s_cr),
        )
    for w_ok in ("nominal_R24_baseline", "adversarial_constant_shell_skew_R10", "large_N4096_Q64_R24"):
        entry = probe_budgets[w_ok]["static_map_2000q"]
        gate_require(bool(entry["beats_ee_with_k4"]), "STATIC_2000Q_NET_GAIN", w_ok)

    worst_cr_out: Dict[str, Dict[str, str]] = {}
    for s_name in ("GATED_ADAPTIVE_K4", "STATIC_EE", "STATIC_1a", "STATIC_2a", "STATIC_4a"):
        cr_val, cell_tag = worst_cr[s_name]
        worst_cr_out[s_name] = {"worst_cell": cell_tag, "worst_cr_exact": str(cr_val)}

    summary = {
        "k_probe_ee_equiv": 4,
        "probe_budgets": probe_budgets,
        "rho_gate_exact": str(rho_gate),
        "worst_case_competitive_ratio": worst_cr_out,
    }
    return {
        "basis": "C99_O2_MEDIAN_NS_FIXED_CANDIDATE_FAMILY",
        "gate": "GATED_ADAPTIVE_K4",
        "hygiene": "CUSTOM_GATE_ERROR_EXACT_AST",
        "output_sha256": sha256_canonical(summary),
        "script_sha256": script_sha,
        "ast_violations": ast_v,
        "summary": summary,
    }


def main(argv: List[str]) -> int:
    negative = "--negative" in argv
    mutate_gate6 = "--mutate-gate6" in argv
    try:
        res = run_verification(negative=negative, mutate_gate6=mutate_gate6)
    except GateError as exc:
        sys.stderr.write("GATE_FAIL|" + str(exc) + "\n")
        return 1
    sys.stdout.write(json.dumps(res, sort_keys=True, separators=(",", ":"), ensure_ascii=True) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
