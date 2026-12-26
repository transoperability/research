#!/usr/bin/env python3
"""Pure-rational deterministic verifier for circular j-intervals,
p-biased circular-to-linear reduction, and the 2- and 3-puncture
hypercube hierarchy under the standard max randomized Littlestone recursion."""

import ast
import itertools
import json
import sys
from fractions import Fraction
from functools import lru_cache
from math import comb
from pathlib import Path


def pow2(n):
    return 1 << n


def circular_runs(h):
    m = len(h)
    if all(b == 0 for b in h):
        return 0
    if all(b == 1 for b in h):
        return 1
    cnt = 0
    for i in range(m):
        prev_i = i - 1
        if prev_i < 0:
            prev_i = m - 1
        if h[i] == 1 and h[prev_i] == 0:
            cnt = cnt + 1
    return cnt


def linear_runs(h):
    m = len(h)
    cnt = 0
    for i in range(m):
        if h[i] == 1 and (i == 0 or h[i - 1] == 0):
            cnt = cnt + 1
    return cnt


@lru_cache(None)
def rl_p_exact(H, p):
    if len(H) <= 1:
        return Fraction(0, 1)
    n = len(H[0])
    step = Fraction(2, 1) * p * (Fraction(1, 1) - p)
    q0 = Fraction(1, 1) - p
    q1 = p
    best = None
    for x in range(n):
        H0 = tuple(h for h in H if h[x] == 0)
        H1 = tuple(h for h in H if h[x] == 1)
        if not H0 or not H1:
            continue
        v0 = rl_p_exact(H0, p)
        v1 = rl_p_exact(H1, p)
        val = max(step + q0 * v0 + q1 * v1, v0, v1)
        if best is None or val > best:
            best = val
    if best is None:
        return Fraction(0, 1)
    return best


def coord_values(H, p):
    n = len(H[0])
    step = Fraction(2, 1) * p * (Fraction(1, 1) - p)
    q0 = Fraction(1, 1) - p
    q1 = p
    res = {}
    for x in range(n):
        H0 = tuple(h for h in H if h[x] == 0)
        H1 = tuple(h for h in H if h[x] == 1)
        if not H0 or not H1:
            continue
        v0 = rl_p_exact(H0, p)
        v1 = rl_p_exact(H1, p)
        res[x] = max(step + q0 * v0 + q1 * v1, v0, v1)
    return res


def verify_circular_intervals():
    checked = 0
    table_rows = []
    half = Fraction(1, 2)
    for j in (1, 2):
        for m in range(1, 8):
            Cj = tuple(
                h for h in itertools.product((0, 1), repeat=m) if circular_runs(h) <= j
            )
            expected_size = 0
            for r in range(j + 1):
                if 2 * r <= m:
                    expected_size = expected_size + 2 * comb(m, 2 * r)
            if len(Cj) != expected_size:
                raise RuntimeError("Circular cardinality mismatch")
            Uj_prev = tuple(
                h
                for h in itertools.product((0, 1), repeat=m - 1)
                if linear_runs(h) <= j
            )
            rl_c = rl_p_exact(Cj, half)
            rl_u = rl_p_exact(Uj_prev, half)
            if rl_c != half + rl_u:
                raise RuntimeError("Circular-to-linear symmetry mismatch")
            checked = checked + 1
            if j == 1:
                table_rows.append(
                    {
                        "m": m,
                        "size_Cj": len(Cj),
                        "rl_C1": str(rl_c),
                        "rl_U1_prev": str(rl_u),
                    }
                )
    return checked, table_rows


def verify_p_biased_circular():
    checked = 0
    for p in (Fraction(1, 3), Fraction(2, 3)):
        one_minus_p = Fraction(1, 1) - p
        step = Fraction(2, 1) * p * one_minus_p
        for j in (1, 2):
            for m in range(1, 8):
                Cj = tuple(
                    h for h in itertools.product((0, 1), repeat=m) if circular_runs(h) <= j
                )
                Uj_prev = tuple(
                    h
                    for h in itertools.product((0, 1), repeat=m - 1)
                    if linear_runs(h) <= j
                )
                lhs = rl_p_exact(Cj, p)
                rhs = step + one_minus_p * rl_p_exact(Uj_prev, p) + p * rl_p_exact(Uj_prev, one_minus_p)
                if lhs != rhs:
                    raise RuntimeError("Asymmetric circular-to-linear mismatch")
                checked = checked + 1
    return checked


def verify_two_punctures():
    checked = 0
    half = Fraction(1, 2)
    for n in (2, 3, 4):
        cube = list(itertools.product((0, 1), repeat=n))
        u = (0,) * n
        expected = Fraction(n, 2) - Fraction(2, pow2(n))
        for d in range(1, n + 1):
            v = (1,) * d + (0,) * (n - d)
            H = tuple(h for h in cube if h != u and h != v)
            if rl_p_exact(H, half) != expected:
                raise RuntimeError("Two-puncture universal law mismatch")
            cv = coord_values(H, half)
            if n == 2 and d == 1:
                if list(cv.keys()) != [0] or cv[0] != expected:
                    raise RuntimeError("n=2 d_H=1 admissible coordinate mismatch")
            else:
                if len(cv) != n or any(val != expected for val in cv.values()):
                    raise RuntimeError("Two-puncture optimality mismatch")
            checked = checked + 1
    return checked


def verify_three_punctures():
    checked = 0
    half = Fraction(1, 2)
    for n in (2, 3, 4):
        cube = list(itertools.product((0, 1), repeat=n))
        seen = {}
        for P in itertools.combinations(cube, 3):
            a0 = 0
            for i in range(n):
                if P[0][i] == P[1][i] and P[1][i] == P[2][i]:
                    a0 = a0 + 1
            dists = []
            for a, b in ((0, 1), (0, 2), (1, 2)):
                da = 0
                for i in range(n):
                    if P[a][i] != P[b][i]:
                        da = da + 1
                dists.append(da)
            sig = (a0, tuple(sorted(dists)))
            if sig in seen:
                continue
            H = tuple(h for h in cube if h not in P)
            val = rl_p_exact(H, half)
            d_sub = n - a0
            if n == 2:
                expected = Fraction(0, 1)
                if val != expected:
                    raise RuntimeError("Three-puncture n=2 mismatch")
            else:
                expected = Fraction(n, 2) - Fraction(3, pow2(n))
                if val != expected:
                    raise RuntimeError("Three-puncture universal law mismatch")
                cv = coord_values(H, half)
                if d_sub >= 3 or n >= 4:
                    if len(cv) != n or any(v != expected for v in cv.values()):
                        raise RuntimeError("Three-puncture all-optimal mismatch")
                else:
                    agree = [i for i in range(n) if P[0][i] == P[1][i] and P[1][i] == P[2][i]]
                    disagree = [i for i in range(n) if i not in agree]
                    if any(cv[i] >= expected for i in agree):
                        raise RuntimeError("Three-puncture n=3 d=2 agreeing coord not suboptimal")
                    if any(cv[i] != expected for i in disagree):
                        raise RuntimeError("Three-puncture n=3 d=2 disagreeing coord not optimal")
            seen[sig] = str(val)
            checked = checked + 1
    return checked


def verify_negative_controls():
    half = Fraction(1, 2)
    C1_4 = tuple(h for h in itertools.product((0, 1), repeat=4) if circular_runs(h) <= 1)
    U1_4 = tuple(h for h in itertools.product((0, 1), repeat=4) if linear_runs(h) <= 1)
    if rl_p_exact(C1_4, half) == rl_p_exact(U1_4, half):
        raise RuntimeError("Negative control 1 failed: C1(4) == U1(4)")

    cube3 = list(itertools.product((0, 1), repeat=3))
    P_face3 = ((0, 0, 0), (0, 0, 1), (0, 1, 0))
    H_face3 = tuple(h for h in cube3 if h not in P_face3)
    cv3 = coord_values(H_face3, half)
    if cv3[0] != Fraction(1, 1) or cv3[1] != Fraction(9, 8) or cv3[2] != Fraction(9, 8):
        raise RuntimeError("Negative control 2 failed: n=3 d=2 coord separation")
    return 2


def audit_ast(path):
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src)
    divs = 0
    fdivs = 0
    mods = 0
    floats = 0
    rounds = 0
    asserts = 0
    evals = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            divs = divs + 1
        elif isinstance(node, ast.FloorDiv):
            fdivs = fdivs + 1
        elif isinstance(node, ast.Mod):
            mods = mods + 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats = floats + 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "round", "complex"):
                rounds = rounds + 1
            elif node.func.id in ("eval", "exec"):
                evals = evals + 1
        elif isinstance(node, (ast.Assert, ast.Try)):
            asserts = asserts + 1
    return (divs, fdivs, mods, floats, rounds, asserts, evals)


def main():
    if len(sys.argv) != 1:
        raise SystemExit("usage: verify.py (no arguments; negative controls are built in)")
    here = Path(__file__).resolve().parent
    ast_counts = audit_ast(Path(__file__).resolve())
    if ast_counts != (0, 0, 0, 0, 0, 0, 0):
        raise RuntimeError(f"AST audit failed: {ast_counts}")

    circ_checked, table_rows = verify_circular_intervals()
    p_checked = verify_p_biased_circular()
    two_checked = verify_two_punctures()
    three_checked = verify_three_punctures()
    neg_checked = verify_negative_controls()

    witness_path = here.parent.joinpath("witnesses", "circular_puncture_witnesses.json")
    witness_data = json.loads(witness_path.read_text(encoding="utf-8"))
    if len(witness_data["c1_table"]) != len(table_rows):
        raise RuntimeError("Witness JSON length mismatch")
    for w_row, c_row in zip(witness_data["c1_table"], table_rows):
        if w_row != c_row:
            raise RuntimeError("Witness JSON content mismatch")

    print(
        f"CIRCULAR_PUNCTURE_PASS circ={circ_checked} p_circ={p_checked} "
        f"p2={two_checked} p3={three_checked} neg={neg_checked}"
    )


if __name__ == "__main__":
    main()
