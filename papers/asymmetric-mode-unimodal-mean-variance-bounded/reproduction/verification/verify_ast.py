#!/usr/bin/env python3
"""
Pure-stdlib AST auditor for verify_release.py (v1.0.3).
Checks divs=0, floats=0, asserts=0, evals=0.
"""
import ast
from pathlib import Path
import sys


def audit(path):
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    divs = 0
    floats = 0
    asserts = 0
    evals = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            divs += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("eval", "exec", "float"):
            evals += 1
    sys.stdout.write(f"AST_AUDIT: divs={divs} floats={floats} asserts={asserts} evals={evals}\n")
    return 0 if (divs == 0 and floats == 0 and asserts == 0 and evals == 0) else 1


if __name__ == "__main__":
    target = Path(__file__).resolve().parent / "verify_release.py"
    raise SystemExit(audit(target))
