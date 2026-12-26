"""Pure-rational verification suite for Debye semicircle interiority and loss-tangent equality separation."""

import ast
import sys
from fractions import Fraction as F
from pathlib import Path


def qdiv(num, den):
    n = F(num)
    d = F(den)
    if d == 0:
        sys.exit(1)
    return n * F(d.denominator, d.numerator)


def require(cond, label):
    if not cond:
        sys.stdout.write(f"FAIL: {label}\n")
        sys.exit(1)


def z_components(x):
    denom = F(1) + x * x
    return qdiv(F(1), denom), qdiv(x, denom)


def gate1_rational_single_point_4096():
    e_vals = [F(1), F(2), F(3), F(4), F(5), F(6), F(7), F(8)]
    d_vals = [F(1), F(2), F(4), F(6), F(8), F(12), F(16), F(32)]
    x_vals = [qdiv(F(k), F(4)) for k in range(1, 65)]
    count = 0
    for e in e_vals:
        for d in d_vals:
            for x in x_vals:
                a, b = z_components(x)
                semi = a - a * a - b * b
                require(semi == F(0), "Single-point semicircle identity")
                lhs = (e + d * a) * (e + d * a) - F(4) * e * (e + d) * b * b
                detune = (F(2) * e + d) * a - e
                rhs = detune * detune + F(4) * e * (e + d) * semi
                require(lhs == rhs and lhs >= F(0), "Decomposition identity")
                count += 1
    require(count == 4096, "Gate 1 count must be 4096")

    # Exact witness: e=4, d=32 (e_s=36)
    e, d = F(4), F(32)
    a2, b2 = z_components(F(2))
    require(e + d * a2 == F(52, 5) and d * b2 == F(64, 5), "Witness x=2 permittivity")
    a3, b3 = z_components(F(3))
    tan3 = qdiv(d * b3, e + d * a3)
    a1, b1 = z_components(F(1))
    tan1 = qdiv(d * b1, e + d * a1)
    require(tan3 == F(4, 3) and tan1 == F(4, 5) and qdiv(tan3, tan1) == F(5, 3), "Witness blue-shift")
    return count


def gate2_two_point_mixtures_1792():
    e_vals = [F(1), F(2), F(4), F(8)]
    d_vals = [F(2), F(4), F(8), F(16)]
    w_vals = [qdiv(F(k), F(8)) for k in range(1, 8)]
    x_pairs = [
        (F(1, 4), F(1, 2)), (F(1, 4), F(1)), (F(1, 4), F(2)), (F(1, 4), F(3)),
        (F(1, 2), F(1)), (F(1, 2), F(2)), (F(1, 2), F(3)), (F(1, 2), F(4)),
        (F(1), F(2)), (F(1), F(3)), (F(1), F(4)), (F(3, 2), F(3)),
        (F(2), F(3)), (F(2), F(4)), (F(3), F(4)), (F(1, 3), F(5, 2)),
    ]
    count = 0
    for e in e_vals:
        for d in d_vals:
            for w in w_vals:
                for x1, x2 in x_pairs:
                    a1, b1 = z_components(x1)
                    a2, b2 = z_components(x2)
                    a = w * a1 + (F(1) - w) * a2
                    b = w * b1 + (F(1) - w) * b2
                    semi = a - a * a - b * b
                    expected_semi = qdiv(
                        w * (F(1) - w) * (x1 - x2) * (x1 - x2),
                        (F(1) + x1 * x1) * (F(1) + x2 * x2),
                    )
                    require(semi == expected_semi and semi > F(0), "Two-point interiority identity")
                    lhs = (e + d * a) * (e + d * a) - F(4) * e * (e + d) * b * b
                    detune = (F(2) * e + d) * a - e
                    rhs = detune * detune + F(4) * e * (e + d) * semi
                    require(lhs == rhs and lhs > F(0), "Strict loss-tangent gap for non-degenerate mixture")
                    count += 1
    require(count == 1792, "Gate 2 count must be 1792")
    return count


def gate3_equality_separation_controls():
    # Control A: zero frequency detuning ((2e+d)a - e == 0) but non-degenerate mixture
    e, d = F(4), F(32)
    x1, x2 = F(1), F(4)
    a1, b1 = z_components(x1)
    a2, b2 = z_components(x2)
    w = qdiv(F(1, 10) - a2, a1 - a2)
    require(w == F(7, 75) and F(0) < w < F(1), "Control A weight")
    a = w * a1 + (F(1) - w) * a2
    b = w * b1 + (F(1) - w) * b2
    require((F(2) * e + d) * a - e == F(0), "Control A zero detuning")
    semi = a - a * a - b * b
    gap = (e + d * a) * (e + d * a) - F(4) * e * (e + d) * b * b
    require(semi > F(0) and gap == F(4) * e * (e + d) * semi and gap > F(0), "Control A pure dispersion gap")

    # Control B: single relaxation time (semi == 0) away from x_tan = 3 (take x = 1)
    a_s, b_s = z_components(F(1))
    semi_s = a_s - a_s * a_s - b_s * b_s
    detune_s = (F(2) * e + d) * a_s - e
    gap_s = (e + d * a_s) * (e + d * a_s) - F(4) * e * (e + d) * b_s * b_s
    require(semi_s == F(0) and gap_s == detune_s * detune_s and gap_s == F(256), "Control B pure detuning gap")

    # Control C: Figure 1(a) geometric radial gap (R - r = 1/10) vs squared radial deficit (R^2 - r^2 = 9/100)
    af1, bf1 = z_components(F(1, 2))
    af2, bf2 = z_components(F(2))
    af = qdiv(af1 + af2, F(2))
    bf = qdiv(bf1 + bf2, F(2))
    R = F(1, 2)
    r = bf
    require(af == F(1, 2) and bf == F(2, 5), "Figure 1(a) mixture coordinates")
    require(R - r == F(1, 10) and R * R - r * r == F(9, 100), "Figure 1(a) radial gap vs squared deficit")
    require(af - af * af - bf * bf == R * R - r * r, "Figure 1(a) squared radial deficit identity")


def gate4_source_checks():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            require(False, "Division operator forbidden")
        if isinstance(node, ast.Assert):
            require(False, "Assert statement forbidden")
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            require(False, "Float literal forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in {"float", "eval", "exec"}:
            require(False, f"Forbidden identifier: {node.func.id}")


def main():
    n_rat = gate1_rational_single_point_4096()
    n_mix = gate2_two_point_mixtures_1792()
    gate3_equality_separation_controls()
    gate4_source_checks()
    sys.stdout.write(f"ALL 4 GATES PASSED (rational={n_rat} mixtures={n_mix} exact rational arithmetic)\n")


if __name__ == "__main__":
    main()
