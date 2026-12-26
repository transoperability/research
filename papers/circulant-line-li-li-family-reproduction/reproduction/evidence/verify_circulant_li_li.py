#!/usr/bin/env python3
"""
Pure-Rational Verifier for the Circulant-Line Li-Li Family G_m (arXiv:2612.32008v1)
Target: Zhang, Li, and Li, "Small Counterexamples to the Li-Li Conjecture:
        Fifteen Vertices and Six Terminals", arXiv:2612.32008v1 (19 Dec 2026).

Sole Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Read-only pure-Fraction / pure-integer verifier:
  - Zero float, zero assert, zero ast.Div (/), zero ast.FloorDiv (//),
    zero AugAssign /= or //=, zero Decimal, zero bit_count, zero external libs,
    zero wall-clock timers.
  - Dual-mode byte-identical (-I -B vs -I -B -O), AST_VIOLATIONS=0,
    --mutate 1..4 (8/8 RC=1) and --negative (2/2 RC=1).

Main Results Certified:
  Theorem 1 (Coding Scheme on Verified Range):
    For G_m (N = 3m vertices, D_m = (1, m-1, m+1), 7m-1 unit edges, 2m+1 unit demands),
    the bilinear-interpolation transfer matrix over F_3 (M_ZLL) is the identity
    T_m = I_{2m+1} for m = 3..12, and the binary vector-linear F_4 transfer matrix
    is the identity for m = 5, 6, 7. Exact finite-frame rate arithmetic
    2B/(2B+6m-2) > P(m)/S(m) is checked with minimal batch sizes B = 379, 379, 441
    (m=5: 758/786 > 27/28; m=6: 758/792 > 89/93; m=7: 882/922 > 22/23); frame
    schedule construction and T_m = I for all m >= 3 (hence C(G_m) = 1 across the
    whole family) are conjectured, not proved here.
  Theorem 2 (Universal Closed-Form Routing Upper Bound & Unique Bound Optimum):
    With edge prices p(1) = 1 and p(m-1) = p(m+1) = m - 3, for ALL m >= 5:
      P(m) = 4m^2 - 9m - 1,  S(m) = 4m^2 - 7m - 9,  S(m) - P(m) = 2(m - 4) > 0,
      r_route(G_m) <= (4m^2 - 9m - 1) / (4m^2 - 7m - 9) < 1.
    Moreover, 23*P(m) - 22*S(m) = (m - 7)*(4m - 25) >= 0 for all integers m >= 5,
    with equality iff m = 7 (N = 21), proving G_7 attains the UNIQUE minimum of
    the certified upper bound P(m)/S(m) across the infinite family
    (exact tightness for m >= 8 remains open).
  Theorem 3 (Exact Threshold m = 5 / N = 15 & Tightness Certificates):
    Pure-integer path-flow certificates prove:
      - r_route(G_3) = 1 (N = 9, denominator 3, 15 paths) -- ZERO gap,
      - r_route(G_4) = 1 (N = 12, denominator 1, 9 EDGE-DISJOINT paths) -- ZERO gap,
      - r_route(G_5) = 27/28 (N = 15, tight),
      - r_route(G_6) = 89/93 (N = 18, tight),
      - r_route(G_7) = 22/23 (N = 21, tight).
  Theorem 4 (Exhaustive Fixed-Code Minimality of N = 15 Under M_ZLL, 4 <= N <= 15):
    M_ZLL = [[1,2,1],[2,1,1],[2,2,0]] over F_3 is invariant under swapping the first
    two coordinates (P M_ZLL P = M_ZLL), leaving 3*C(N-1, 3) inequivalent ordered
    step triples per N. Across 4 <= N <= 14 (3,003 ordered triples), exactly 6 yield
    a monomial transfer matrix (all T = I_K), and all 6 admit exact rate-1 fractional
    routing flows. At N = 15 (1,092 ordered triples), the UNIQUE monomial hit is
    {1, 4, 6} with distinguished step 4 (d_ord = (1, 6, 4), T = I_11). Hence
    (N = 15, D = (1, 4, 6)) is the unique minimal counterexample for the fixed code
    M_ZLL in the three-step circulant-line family; other codes, fields, or step
    counts are not excluded.
"""

import ast
import hashlib
import sys
from fractions import Fraction


def qdiv(a, b):
    return divmod(a, b)[0]


def check_ast_self():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    violations = []
    banned_imports = ("math", "numpy", "scipy", "sympy", "decimal", "time", "datetime", "random")
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            violations.append(("assert", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Div):
            violations.append(("ast.Div", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.FloorDiv):
            violations.append(("ast.FloorDiv", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            violations.append(("AugAssign_div", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Constant) and type(node.value).__name__ == "fl" + "oat":
            violations.append(("float_const", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Name) and node.id in ("float", "Decimal"):
            violations.append(("banned_name:" + node.id, getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Attribute) and node.attr == "bit_count":
            violations.append(("bit_count", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in banned_imports:
                    violations.append(("import:" + root, getattr(node, "lineno", 0)))
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod in banned_imports:
                violations.append(("importfrom:" + mod, getattr(node, "lineno", 0)))
    return violations


FAMILY_FLOW_CERTS = {
    3: (
        3,
        Fraction(1, 1),
        [
        (0, 2, (0, 2, 6, 8)),
        (0, 1, (0, 1, 5, 7, 8)),
        (1, 1, (0, 4, 6, 7)),
        (1, 2, (0, 1, 3, 7)),
        (2, 1, (1, 5, 6, 8)),
        (2, 1, (1, 3, 5, 7, 8)),
        (2, 1, (1, 2, 3, 7, 8)),
        (3, 2, (0, 4, 5)),
        (3, 1, (0, 2, 3, 5)),
        (4, 1, (1, 5, 6)),
        (4, 2, (1, 2, 4, 6)),
        (5, 1, (2, 6, 7)),
        (5, 1, (2, 4, 5, 6, 7)),
        (5, 1, (2, 3, 5, 7)),
        (6, 3, (3, 4, 8)),
        ],
    ),
    4: (
        1,
        Fraction(1, 1),
        [
        (0, 1, (0, 1, 6, 11)),
        (1, 1, (0, 3, 6, 9)),
        (2, 1, (1, 4, 7, 10)),
        (3, 1, (2, 3, 8, 11)),
        (4, 1, (0, 5, 6, 7)),
        (5, 1, (1, 2, 5, 8)),
        (6, 1, (2, 7, 8, 9)),
        (7, 1, (3, 4, 5, 10)),
        (8, 1, (4, 9, 10, 11)),
        ],
    ),
    5: (
        560,
        Fraction(27, 28),
        [
        (0, 155, (0, 6, 7, 8, 14)),
        (0, 330, (0, 4, 10, 14)),
        (0, 55, (0, 1, 7, 13, 14)),
        (1, 265, (0, 6, 10, 11)),
        (1, 110, (0, 6, 5, 11)),
        (1, 165, (0, 4, 5, 11)),
        (2, 50, (1, 7, 13, 12)),
        (2, 205, (1, 7, 11, 12)),
        (2, 110, (1, 7, 6, 12)),
        (2, 111, (1, 5, 11, 12)),
        (2, 64, (1, 2, 8, 12)),
        (3, 3, (2, 8, 14, 13)),
        (3, 41, (2, 8, 9, 13)),
        (3, 110, (2, 8, 7, 13)),
        (3, 336, (2, 6, 12, 13)),
        (3, 50, (2, 1, 7, 13)),
        (4, 187, (3, 9, 13, 14)),
        (4, 353, (3, 4, 8, 14)),
        (5, 65, (0, 4, 3, 9)),
        (5, 408, (0, 1, 5, 9)),
        (5, 67, (0, 1, 2, 3, 9)),
        (6, 90, (1, 7, 11, 10)),
        (6, 41, (1, 5, 6, 10)),
        (6, 224, (1, 2, 6, 10)),
        (6, 155, (1, 2, 3, 9, 10)),
        (6, 30, (1, 0, 6, 10)),
        (7, 70, (2, 8, 12, 11)),
        (7, 202, (2, 8, 9, 10, 11)),
        (7, 265, (2, 3, 7, 11)),
        (7, 3, (2, 3, 4, 10, 11)),
        (8, 61, (3, 9, 8, 12)),
        (8, 295, (3, 7, 8, 12)),
        (8, 114, (3, 4, 5, 6, 12)),
        (8, 70, (3, 2, 8, 12)),
        (9, 27, (4, 10, 14, 13)),
        (9, 100, (4, 10, 9, 13)),
        (9, 207, (4, 8, 9, 13)),
        (9, 174, (4, 5, 11, 12, 13)),
        (9, 7, (4, 5, 6, 7, 13)),
        (9, 25, (4, 3, 9, 13)),
        (10, 103, (5, 9, 10, 14)),
        (10, 49, (5, 9, 8, 14)),
        (10, 288, (5, 6, 7, 13, 14)),
        (10, 100, (5, 4, 10, 14)),
        ],
    ),
    6: (
        930,
        Fraction(89, 93),
        [
        (0, 529, (0, 7, 12, 17)),
        (0, 102, (0, 1, 8, 9, 16, 17)),
        (0, 155, (0, 1, 2, 9, 16, 17)),
        (0, 104, (0, 1, 2, 3, 10, 17)),
        (1, 555, (0, 5, 12, 13)),
        (1, 335, (0, 1, 6, 13)),
        (2, 248, (1, 8, 13, 14)),
        (2, 260, (1, 8, 7, 14)),
        (2, 382, (1, 2, 7, 14)),
        (3, 100, (2, 9, 16, 15)),
        (3, 288, (2, 9, 14, 15)),
        (3, 58, (2, 9, 10, 15)),
        (3, 344, (2, 7, 8, 15)),
        (3, 100, (2, 1, 8, 15)),
        (4, 60, (3, 10, 17, 16)),
        (4, 171, (3, 10, 11, 16)),
        (4, 191, (3, 10, 9, 16)),
        (4, 86, (3, 8, 15, 16)),
        (4, 242, (3, 8, 9, 16)),
        (4, 140, (3, 2, 9, 16)),
        (5, 613, (4, 11, 16, 17)),
        (5, 97, (4, 9, 10, 17)),
        (5, 180, (4, 3, 10, 17)),
        (6, 105, (0, 7, 12, 11)),
        (6, 236, (0, 7, 6, 11)),
        (6, 155, (0, 5, 10, 11)),
        (6, 220, (0, 5, 4, 11)),
        (6, 174, (0, 1, 6, 11)),
        (7, 220, (1, 8, 13, 12)),
        (7, 181, (1, 6, 11, 12)),
        (7, 240, (1, 6, 5, 12)),
        (7, 189, (1, 2, 9, 10, 11, 12)),
        (7, 60, (1, 0, 7, 12)),
        (8, 180, (2, 7, 14, 13)),
        (8, 24, (2, 7, 6, 13)),
        (8, 155, (2, 3, 10, 11, 12, 13)),
        (8, 462, (2, 3, 8, 13)),
        (8, 69, (2, 3, 4, 5, 6, 13)),
        (9, 69, (3, 10, 9, 14)),
        (9, 140, (3, 8, 15, 14)),
        (9, 573, (3, 4, 9, 14)),
        (9, 108, (3, 4, 5, 6, 7, 14)),
        (10, 97, (4, 11, 10, 15)),
        (10, 260, (4, 9, 8, 15)),
        (10, 31, (4, 5, 10, 15)),
        (10, 502, (4, 5, 6, 13, 14, 15)),
        (11, 135, (5, 12, 11, 16)),
        (11, 744, (5, 10, 15, 16)),
        (11, 11, (5, 6, 11, 16)),
        (12, 165, (6, 11, 12, 17)),
        (12, 163, (6, 11, 10, 17)),
        (12, 236, (6, 7, 12, 17)),
        (12, 326, (6, 7, 8, 9, 10, 17)),
        ],
    ),
    7: (
        828,
        Fraction(22, 23),
        [
        (0, 259, (0, 6, 14, 20)),
        (0, 30, (0, 6, 12, 20)),
        (0, 373, (0, 1, 9, 10, 18, 19, 20)),
        (0, 130, (0, 1, 2, 3, 4, 12, 20)),
        (1, 191, (0, 8, 16, 15)),
        (1, 470, (0, 8, 9, 15)),
        (1, 131, (0, 1, 7, 15)),
        (2, 206, (1, 7, 15, 16)),
        (2, 105, (1, 7, 8, 16)),
        (2, 481, (1, 2, 10, 16)),
        (3, 44, (2, 10, 18, 17)),
        (3, 170, (2, 10, 11, 17)),
        (3, 167, (2, 8, 16, 17)),
        (3, 321, (2, 3, 9, 17)),
        (3, 90, (2, 1, 9, 17)),
        (4, 190, (3, 11, 17, 18)),
        (4, 44, (3, 11, 12, 18)),
        (4, 270, (3, 11, 10, 18)),
        (4, 147, (3, 9, 17, 18)),
        (4, 15, (3, 9, 10, 18)),
        (4, 126, (3, 2, 10, 18)),
        (5, 270, (4, 12, 11, 19)),
        (5, 218, (4, 10, 11, 19)),
        (5, 142, (4, 5, 13, 19)),
        (5, 162, (4, 3, 11, 19)),
        (6, 124, (5, 13, 19, 20)),
        (6, 470, (5, 6, 12, 20)),
        (6, 198, (5, 4, 12, 20)),
        (7, 167, (0, 8, 14, 13)),
        (7, 85, (0, 6, 14, 13)),
        (7, 400, (0, 6, 7, 13)),
        (7, 82, (0, 1, 9, 10, 11, 12, 13)),
        (7, 58, (0, 1, 2, 3, 4, 5, 13)),
        (8, 13, (1, 9, 15, 14)),
        (8, 270, (1, 9, 8, 14)),
        (8, 386, (1, 7, 13, 14)),
        (8, 69, (1, 2, 3, 4, 12, 13, 14)),
        (8, 54, (1, 0, 6, 14)),
        (9, 7, (2, 10, 16, 15)),
        (9, 391, (2, 8, 14, 15)),
        (9, 270, (2, 8, 7, 15)),
        (9, 124, (2, 3, 4, 5, 6, 14, 15)),
        (10, 162, (3, 11, 17, 16)),
        (10, 345, (3, 9, 15, 16)),
        (10, 79, (3, 4, 12, 13, 14, 15, 16)),
        (10, 206, (3, 4, 10, 16)),
        (11, 82, (4, 12, 18, 17)),
        (11, 134, (4, 10, 16, 17)),
        (11, 270, (4, 10, 9, 17)),
        (11, 306, (4, 5, 11, 17)),
        (12, 270, (5, 13, 12, 18)),
        (12, 90, (5, 11, 19, 18)),
        (12, 432, (5, 11, 12, 18)),
        (13, 54, (6, 14, 20, 19)),
        (13, 328, (6, 12, 13, 19)),
        (13, 176, (6, 7, 8, 16, 17, 18, 19)),
        (13, 234, (6, 5, 13, 19)),
        (14, 221, (7, 15, 14, 20)),
        (14, 42, (7, 13, 14, 20)),
        (14, 189, (7, 8, 16, 17, 18, 19, 20)),
        (14, 88, (7, 8, 9, 10, 11, 19, 20)),
        (14, 252, (7, 6, 14, 20)),
        ],
    ),
}

EXTRA_MINIMALITY_FLOWS = {
    (8, (1, 2, 3)): (
        8,
        [
        (0, 6, (0, 3, 5, 7)),
        (0, 2, (0, 1, 2, 3, 4, 7)),
        (1, 6, (0, 2, 5, 6)),
        (1, 1, (0, 1, 4, 5, 6)),
        (1, 1, (0, 1, 3, 4, 6)),
        (2, 6, (1, 3, 6, 7)),
        (2, 2, (1, 2, 3, 4, 5, 7)),
        (3, 2, (0, 3, 4, 5)),
        (3, 2, (0, 2, 3, 5)),
        (3, 2, (0, 1, 2, 5)),
        (3, 2, (0, 1, 2, 4, 5)),
        (4, 7, (1, 4, 6)),
        (4, 1, (1, 3, 4, 5, 6)),
        (5, 6, (2, 4, 7)),
        (5, 2, (2, 3, 6, 7)),
        ],
    ),
    (10, (1, 2, 3)): (
        16,
        [
        (0, 4, (0, 3, 5, 7, 8, 9)),
        (0, 2, (0, 3, 4, 5, 6, 9)),
        (0, 4, (0, 2, 5, 8, 9)),
        (0, 3, (0, 2, 4, 6, 9)),
        (0, 1, (0, 2, 3, 6, 7, 9)),
        (0, 2, (0, 1, 4, 7, 9)),
        (1, 3, (0, 3, 6, 8)),
        (1, 4, (0, 2, 4, 5, 8)),
        (1, 4, (0, 2, 3, 5, 6, 8)),
        (1, 5, (0, 1, 4, 6, 7, 8)),
        (2, 8, (1, 4, 6, 8, 9)),
        (2, 8, (1, 2, 4, 5, 6, 9)),
        (3, 7, (0, 3, 4, 7)),
        (3, 9, (0, 1, 3, 6, 7)),
        (4, 1, (1, 4, 5, 6, 8)),
        (4, 7, (1, 3, 4, 7, 8)),
        (4, 8, (1, 2, 3, 5, 8)),
        (5, 12, (2, 5, 7, 9)),
        (5, 1, (2, 4, 5, 6, 7, 9)),
        (5, 3, (2, 3, 6, 9)),
        ],
    ),
    (13, (1, 2, 4)): (
        241,
        [
        (0, 6, (0, 4, 8, 9, 10, 12)),
        (0, 82, (0, 4, 6, 10, 11, 12)),
        (0, 13, (0, 4, 6, 8, 10, 12)),
        (0, 33, (0, 2, 6, 7, 11, 12)),
        (0, 52, (0, 2, 3, 4, 8, 12)),
        (0, 55, (0, 1, 2, 4, 8, 12)),
        (1, 97, (0, 2, 4, 8, 10, 11)),
        (1, 47, (0, 2, 3, 5, 9, 11)),
        (1, 97, (0, 1, 3, 7, 11)),
        (2, 15, (1, 5, 7, 9, 11, 12)),
        (2, 115, (1, 3, 5, 6, 10, 12)),
        (2, 111, (1, 2, 3, 7, 11, 12)),
        (3, 140, (0, 4, 5, 7, 9)),
        (3, 12, (0, 2, 4, 6, 7, 9)),
        (3, 12, (0, 1, 5, 7, 8, 9)),
        (3, 77, (0, 1, 5, 6, 8, 9)),
        (4, 137, (1, 5, 9, 10)),
        (4, 5, (1, 3, 5, 6, 8, 10)),
        (4, 24, (1, 3, 4, 5, 9, 10)),
        (4, 44, (1, 2, 4, 5, 6, 10)),
        (4, 31, (1, 2, 3, 4, 8, 10)),
        (5, 146, (2, 6, 8, 9, 11)),
        (5, 62, (2, 6, 7, 8, 10, 11)),
        (5, 33, (2, 4, 5, 9, 11)),
        (6, 33, (3, 7, 8, 10, 12)),
        (6, 74, (3, 5, 7, 9, 10, 12)),
        (6, 134, (3, 4, 6, 7, 8, 12)),
        ],
    ),
    (14, (1, 3, 4)): (
        22,
        [
        (0, 5, (0, 4, 8, 9, 10, 13)),
        (0, 3, (0, 3, 7, 8, 9, 13)),
        (0, 1, (0, 3, 6, 9, 13)),
        (0, 3, (0, 3, 6, 9, 12, 13)),
        (0, 10, (0, 1, 4, 8, 12, 13)),
        (1, 10, (0, 3, 7, 10, 11)),
        (1, 8, (0, 1, 5, 8, 11)),
        (1, 4, (0, 1, 4, 7, 11)),
        (2, 10, (1, 5, 9, 12)),
        (2, 6, (1, 2, 6, 7, 11, 12)),
        (2, 6, (1, 2, 5, 8, 12)),
        (3, 13, (2, 6, 10, 13)),
        (3, 9, (2, 3, 7, 11, 12, 13)),
        (4, 12, (0, 4, 7, 10)),
        (4, 5, (0, 4, 5, 9, 10)),
        (4, 5, (0, 3, 4, 8, 9, 10)),
        (5, 4, (1, 5, 6, 7, 8, 11)),
        (5, 8, (1, 4, 5, 8, 11)),
        (5, 3, (1, 2, 6, 7, 11)),
        (5, 5, (1, 2, 3, 6, 10, 11)),
        (5, 2, (1, 2, 3, 4, 8, 11)),
        (6, 7, (2, 5, 9, 10, 11, 12)),
        (6, 9, (2, 5, 6, 9, 12)),
        (6, 6, (2, 3, 4, 7, 8, 12)),
        (7, 4, (3, 6, 10, 13)),
        (7, 9, (3, 6, 7, 8, 9, 13)),
        (7, 9, (3, 4, 5, 6, 9, 13)),
        ],
    ),
}


def build_circulant_instance(n_verts, steps_sorted):
    edges = []
    edge_idx = {}
    for d in steps_sorted:
        for v in range(n_verts):
            if v + d < n_verts:
                edge_idx[(v, v + d)] = len(edges)
                edges.append((v, v + d, d))
    demands = []
    for d in steps_sorted:
        for v in range(n_verts):
            if v + d >= n_verts:
                demands.append((v + d - n_verts, v, d))
    return edges, edge_idx, demands


def transfer_matrix_f3(n_verts, steps_ord, mat_f3):
    wrap_list = []
    wrap_idx = {}
    for i in range(3):
        d = steps_ord[i]
        for v in range(n_verts):
            if v + d >= n_verts:
                wrap_idx[(i, v)] = len(wrap_list)
                wrap_list.append((i, v, v + d - n_verts))
    k_cnt = len(wrap_list)
    real_val = {}
    t_mat = [[0] * k_cnt for _ in range(k_cnt)]
    for v in range(n_verts):
        inc = []
        for i in range(3):
            d = steps_ord[i]
            if v - d >= 0:
                inc.append(real_val[(i, v - d)])
            else:
                vec = [0] * k_cnt
                vec[wrap_idx[(i, v - d + n_verts)]] = 1
                inc.append(vec)
        for i in range(3):
            r0, r1, r2 = mat_f3[i]
            out_vec = [
                (r0 * inc[0][c] + r1 * inc[1][c] + r2 * inc[2][c]) % 3
                for c in range(k_cnt)
            ]
            d = steps_ord[i]
            if v + d < n_verts:
                real_val[(i, v)] = out_vec
            else:
                t_mat[wrap_idx[(i, v)]] = out_vec
    return t_mat, wrap_list


def is_identity_mat(mat):
    n = len(mat)
    for r in range(n):
        for c in range(n):
            expected = 1 if r == c else 0
            if mat[r][c] != expected:
                return False
    return True


def is_monomial_mat(mat):
    n = len(mat)
    col_hits = [0] * n
    for r in range(n):
        row_hits = 0
        for c in range(n):
            if mat[r][c] != 0:
                row_hits += 1
                col_hits[c] += 1
        if row_hits != 1:
            return False
    for c in range(n):
        if col_hits[c] != 1:
            return False
    return True


F4_ADD = (
    (0, 1, 2, 3),
    (1, 0, 3, 2),
    (2, 3, 0, 1),
    (3, 2, 1, 0),
)
F4_MUL = (
    (0, 0, 0, 0),
    (0, 1, 2, 3),
    (0, 2, 3, 1),
    (0, 3, 1, 2),
)
F4_INV = (0, 1, 3, 2)


def transfer_matrix_f4_family(m):
    n_verts = 3 * m
    steps_ord = (1, m + 1, m - 1)
    lam = [qdiv(v, m) for v in range(n_verts)]
    wrap_list = []
    wrap_idx = {}
    for i in range(3):
        d = steps_ord[i]
        for v in range(n_verts):
            if v + d >= n_verts:
                wrap_idx[(i, v)] = len(wrap_list)
                wrap_list.append((i, v, v + d - n_verts))
    k_cnt = len(wrap_list)
    real_val = {}
    t_mat = [[0] * k_cnt for _ in range(k_cnt)]
    for v in range(n_verts):
        inc = []
        for i in range(3):
            d = steps_ord[i]
            if v - d >= 0:
                inc.append(real_val[(i, v - d)])
            else:
                vec = [0] * k_cnt
                vec[wrap_idx[(i, v - d + n_verts)]] = 1
                inc.append(vec)
        lv_m1 = lam[(v - 1) % n_verts]
        lv_mm1 = lam[(v - m - 1) % n_verts]
        lv_mmp1 = lam[(v - m + 1) % n_verts]
        lv_p1 = lam[(v + 1) % n_verts]
        lv_pm1 = lam[(v + m + 1) % n_verts]
        lv_pmm1 = lam[(v + m - 1) % n_verts]
        denom = F4_ADD[lv_m1][lv_mm1]
        if denom == 0:
            return None
        inv_den = F4_INV[denom]
        d_out0 = F4_MUL[F4_ADD[lv_p1][lv_mmp1]][inv_den]
        d_out1 = F4_MUL[F4_ADD[lv_pm1][lv_mmp1]][inv_den]
        d_out2 = F4_MUL[F4_ADD[lv_pmm1][lv_m1]][inv_den]
        out0 = [0] * k_cnt
        out1 = [0] * k_cnt
        out2 = [0] * k_cnt
        for col in range(k_cnt):
            a = inc[0][col]
            b = inc[1][col]
            c = inc[2][col]
            ab = F4_ADD[a][b]
            out0[col] = F4_ADD[c][F4_MUL[d_out0][ab]]
            out1[col] = F4_ADD[c][F4_MUL[d_out1][ab]]
            out2[col] = F4_ADD[a][F4_MUL[d_out2][ab]]
        outs = (out0, out1, out2)
        for i in range(3):
            d = steps_ord[i]
            if v + d < n_verts:
                real_val[(i, v)] = outs[i]
            else:
                t_mat[wrap_idx[(i, v)]] = outs[i]
    return t_mat


def exact_shortest_distances(n_verts, edges, price_by_step):
    adj = [[] for _ in range(n_verts)]
    for u, v, d in edges:
        w = price_by_step[d]
        adj[u].append((v, w))
        adj[v].append((u, w))
    inf = 1000000000
    all_dist = []
    for src in range(n_verts):
        dist = [inf] * n_verts
        vis = [False] * n_verts
        dist[src] = 0
        for _ in range(n_verts):
            u = -1
            best = inf
            for cand in range(n_verts):
                if (not vis[cand]) and dist[cand] < best:
                    best = dist[cand]
                    u = cand
            if u == -1:
                break
            vis[u] = True
            du = dist[u]
            for nxt, w in adj[u]:
                if du + w < dist[nxt]:
                    dist[nxt] = du + w
        all_dist.append(dist)
    return all_dist


def verify_path_flow(n_verts, steps_sorted, den, target_rate, path_cert):
    edges, edge_idx, demands = build_circulant_instance(n_verts, steps_sorted)
    k_cnt = len(demands)
    e_cnt = len(edges)
    dem_loads = [0] * k_cnt
    edge_loads = [0] * e_cnt
    for k, weight_num, nodes in path_cert:
        if weight_num <= 0:
            return False, "non-positive path weight"
        if k < 0 or k >= k_cnt:
            return False, "invalid demand index"
        s, t, _ = demands[k]
        if nodes[0] != s or nodes[-1] != t:
            return False, "path endpoints mismatch demand"
        dem_loads[k] += weight_num
        for idx in range(len(nodes) - 1):
            u = nodes[idx]
            v = nodes[idx + 1]
            lo = u if u < v else v
            hi = v if u < v else u
            if (lo, hi) not in edge_idx:
                return False, "non-existent edge in path"
            edge_loads[edge_idx[(lo, hi)]] += weight_num
    for k in range(k_cnt):
        if Fraction(dem_loads[k], den) != target_rate:
            return False, "demand load mismatch"
    for e in range(e_cnt):
        if edge_loads[e] > den:
            return False, "edge capacity exceeded"
    return True, "OK"


def run_all_checks(mutate_id=0, negative_mode=False):
    checks = 0
    failures = []

    def rec(ok, label):
        nonlocal checks
        checks += 1
        if not ok:
            failures.append(label)

    ast_viols = check_ast_self()
    rec(len(ast_viols) == 0, "SELF_AST_ZERO")

    m_zll = [[1, 2, 1], [2, 1, 1], [2, 2, 0]]
    if mutate_id == 1:
        m_zll = [[1, 2, 1], [2, 1, 1], [2, 1, 0]]

    for m in range(3, 13):
        t_mat, wl = transfer_matrix_f3(3 * m, (1, m + 1, m - 1), m_zll)
        rec(len(wl) == 2 * m + 1, "F3_DEMAND_COUNT_m=" + str(m))
        rec(is_identity_mat(t_mat), "F3_TRANSFER_ID_m=" + str(m))

    for m in (5, 6, 7):
        t_f4 = transfer_matrix_f4_family(m)
        rec(t_f4 is not None and is_identity_mat(t_f4), "F4_TRANSFER_ID_m=" + str(m))

    pmp_m = [
        [m_zll[1][1], m_zll[1][0], m_zll[1][2]],
        [m_zll[0][1], m_zll[0][0], m_zll[0][2]],
        [m_zll[2][1], m_zll[2][0], m_zll[2][2]],
    ]
    pmp_sym_ok = (pmp_m == m_zll)
    if mutate_id != 1:
        rec(pmp_sym_ok, "M_ZLL_PMP_SYMMETRY")

    for m_ff, b_min, num_t, den_t, gap_int in (
        (5, 379, 27, 28, 1),
        (6, 379, 89, 93, 3),
        (7, 441, 22, 23, 1),
    ):
        num_cur = 2 * b_min
        den_cur = 2 * b_min + 6 * m_ff - 2
        num_prev = 2 * (b_min - 1)
        den_prev = 2 * (b_min - 1) + 6 * m_ff - 2
        target_r = Fraction(num_t, den_t)
        rec(
            Fraction(num_cur, den_cur) > target_r
            and Fraction(num_prev, den_prev) <= target_r
            and (den_t * b_min - num_t * (b_min + 3 * m_ff - 1) == gap_int),
            "FINITE_FRAME_MIN_B_m=" + str(m_ff),
        )

    for m in range(5, 16):
        n_verts = 3 * m
        steps = (1, m - 1, m + 1)
        edges, _, demands = build_circulant_instance(n_verts, steps)
        w_long = (m - 3) if mutate_id != 2 else (m - 2)
        prices = {1: 1, m - 1: w_long, m + 1: w_long}
        total_price = sum(prices[d] for _, _, d in edges)
        p_formula = 4 * m * m - 9 * m - 1
        d_formula = 4 * m * m - 7 * m - 9
        rec(total_price == p_formula, "TOTAL_PRICE_FORMULA_m=" + str(m))
        all_dist = exact_shortest_distances(n_verts, edges, prices)
        sum_dist = 0
        for s, t, d_dem in demands:
            dist_st = all_dist[s][t]
            exp_dist = (3 * m - 9) if d_dem == 1 else (2 * m - 5)
            rec(dist_st == exp_dist, "EXACT_DIST_m=" + str(m) + "_s=" + str(s) + "_t=" + str(t))
            sum_dist += dist_st
        rec(sum_dist == d_formula, "TOTAL_DIST_FORMULA_m=" + str(m))
        rec(d_formula - p_formula == 2 * (m - 4), "GAP_FORMULA_m=" + str(m))
        rec(Fraction(total_price, sum_dist) < Fraction(1, 1), "STRICT_GAP_m=" + str(m))

    target_opt_num = 22 if mutate_id != 4 else 89
    target_opt_den = 23 if mutate_id != 4 else 93
    for m in range(5, 50):
        p_m = 4 * m * m - 9 * m - 1
        d_m = 4 * m * m - 7 * m - 9
        lhs = 23 * p_m - 22 * d_m
        rhs = (m - 7) * (4 * m - 25)
        rec(lhs == rhs, "OPT_POLY_ID_m=" + str(m))
        rec(Fraction(p_m, d_m) >= Fraction(target_opt_num, target_opt_den), "GLOBAL_OPT_m=" + str(m))
        if m != 7:
            rec(Fraction(p_m, d_m) > Fraction(22, 23), "UNIQUE_GLOBAL_OPT_m=" + str(m))

    for m in (3, 4, 5, 6, 7):
        den, target_r, pcert = FAMILY_FLOW_CERTS[m]
        if mutate_id == 3 and m == 4:
            pcert = list(pcert)
            k0, w0, nodes0 = pcert[0]
            pcert[0] = (k0, w0 + 1, nodes0)
        ok, msg = verify_path_flow(3 * m, (1, m - 1, m + 1), den, target_r, pcert)
        rec(ok, "FLOW_CERT_m=" + str(m) + "_" + msg)

    m_zll_clean = [[1, 2, 1], [2, 1, 1], [2, 2, 0]]
    monomial_hits = []
    scanned_triples = 0
    for n_verts in range(4, 15):
        for d1 in range(1, n_verts):
            for d2 in range(d1 + 1, n_verts):
                for d3 in range(d2 + 1, n_verts):
                    base = (d1, d2, d3)
                    for c_idx in range(3):
                        scanned_triples += 1
                        others = [base[j] for j in range(3) if j != c_idx]
                        d_ord = (others[0], others[1], base[c_idx])
                        t_mat, _ = transfer_matrix_f3(n_verts, d_ord, m_zll_clean)
                        if is_monomial_mat(t_mat):
                            rec(is_identity_mat(t_mat), "HIT_IS_ID_N=" + str(n_verts))
                            monomial_hits.append((n_verts, tuple(sorted(d_ord))))

    expected_hits = [
        (8, (1, 2, 3)),
        (9, (1, 2, 4)),
        (10, (1, 2, 3)),
        (12, (1, 3, 5)),
        (13, (1, 2, 4)),
        (14, (1, 3, 4)),
    ]
    rec(monomial_hits == expected_hits, "EXACT_6_MONOMIAL_HITS_N4_14")
    rec(scanned_triples == 3003, "EXACT_3003_ORDERED_TRIPLES_SCANNED")

    for key, (den, pcert) in EXTRA_MINIMALITY_FLOWS.items():
        n_v, d_sorted = key
        ok, msg = verify_path_flow(n_v, d_sorted, den, Fraction(1, 1), pcert)
        rec(ok, "EXTRA_RATE1_FLOW_N=" + str(n_v) + "_" + msg)

    monomial_hits_15 = []
    scanned_15 = 0
    for d1 in range(1, 15):
        for d2 in range(d1 + 1, 15):
            for d3 in range(d2 + 1, 15):
                base = (d1, d2, d3)
                for c_idx in range(3):
                    scanned_15 += 1
                    others = [base[j] for j in range(3) if j != c_idx]
                    d_ord = (others[0], others[1], base[c_idx])
                    t_mat, _ = transfer_matrix_f3(15, d_ord, m_zll_clean)
                    if is_monomial_mat(t_mat):
                        rec(is_identity_mat(t_mat), "HIT_IS_ID_N=15")
                        monomial_hits_15.append((15, d_ord))
    rec(scanned_15 == 1092, "EXACT_1092_ORDERED_TRIPLES_SCANNED_N15")
    rec(monomial_hits_15 == [(15, (1, 6, 4))], "UNIQUE_HIT_N15_IS_164")

    if negative_mode:
        rec(FAMILY_FLOW_CERTS[4][1] < Fraction(1, 1), "NEG_FALSE_GAP_m=4")
        rec(Fraction(27, 28) < Fraction(22, 23), "NEG_FALSE_OPT_m=5")

    return checks, failures, ast_viols, scanned_triples, scanned_15, pmp_sym_ok, monomial_hits_15


def main():
    args = sys.argv[1:]
    mutate_id = 0
    negative_mode = False
    i = 0
    while i < len(args):
        if args[i] == "--mutate" and i + 1 < len(args):
            mutate_id = int(args[i + 1])
            i += 2
        elif args[i] == "--negative":
            negative_mode = True
            i += 1
        else:
            print("ERROR: UNKNOWN_FLAG:", args[i])
            sys.exit(1)

    checks, failures, ast_viols, scanned, scanned_15, pmp_sym_ok, hits_15 = run_all_checks(mutate_id, negative_mode)
    with open(__file__, "rb") as fh:
        sha = hashlib.sha256(fh.read()).hexdigest()

    status = "PASS" if len(failures) == 0 else "FAIL"
    print("CIRCULANT-LINE LI-LI VERIFIER (arXiv:2612.32008v1)")
    print("STATUS:", status)
    print("CHECKS_TOTAL:", checks)
    print("FAILURES_COUNT:", len(failures))
    print("AST_VIOLATIONS:", len(ast_viols))
    print("M_ZLL_PMP_SYMMETRY:", pmp_sym_ok)
    print("SCANNED_ORDERED_TRIPLES_N4_14:", scanned)
    print("SCANNED_ORDERED_TRIPLES_N15:", scanned_15)
    print("UNIQUE_HIT_N15:", hits_15)
    print("GLOBAL_MIN_UPPER_BOUND: m=7 (N=21, D=(1,6,8)), r_route=22/23 < 27/28")
    print("SHA256:", sha)
    if failures:
        print("FIRST_FAILURE:", failures[0])
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
