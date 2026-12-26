#!/usr/bin/env python3
"""
Read-only AST hygiene audit for verify_implication_linear_decay_exact.py.
Checks zero float constants, zero assert, zero try, zero / and // operators,
and zero non-docstring occurrences of bit_count.
"""
import ast
import os
import sys

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1].startswith("-")):
        sys.stderr.write("Usage: ast_audit.py [path/to/verify_implication_linear_decay_exact.py]\n")
        sys.exit(2)
    target = sys.argv[1] if len(sys.argv) == 2 else os.path.join(here, "verify_implication_linear_decay_exact.py")
    src = open(target, "r", encoding="utf-8").read()
    tree = ast.parse(src, filename=target)

    counts = {
        "float_const": 0,
        "assert": 0,
        "try": 0,
        "div": 0,
        "floordiv": 0,
        "bit_count_code": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            counts["float_const"] += 1
        elif isinstance(node, ast.Assert):
            counts["assert"] += 1
        elif isinstance(node, ast.Try):
            counts["try"] += 1
        elif isinstance(node, (ast.Div, ast.Div)) or (isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div)):
            counts["div"] += 1
        elif isinstance(node, ast.FloorDiv) or (isinstance(node, ast.AugAssign) and isinstance(node.op, ast.FloorDiv)):
            counts["floordiv"] += 1
        elif isinstance(node, ast.Attribute) and node.attr == "bit_count":
            counts["bit_count_code"] += 1
        elif isinstance(node, ast.Name) and node.id == "bit_count":
            counts["bit_count_code"] += 1

    print("AST_AUDIT_COUNTS=" + " ".join(f"{k}={v}" for k, v in counts.items()))
    if any(v != 0 for v in counts.values()):
        sys.stderr.write("FAIL: AST hygiene violation detected\n")
        sys.exit(1)
    print("AST_AUDIT_STATUS=PASS")

if __name__ == "__main__":
    main()
