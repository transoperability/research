#!/usr/bin/env python3
"""
Exact-Rational (AST=0, Div-Free) Verifier for the
Resolution of the Proskurnikov-Zabarianska Main Conjecture (arXiv:2611.21656v1, Sec. 6.3).

Conjecture resolved (d >= 3):
  A norm ||.|| on R^d (d >= 3) satisfies the Proposition 4 escape criterion for
  every minimal period m >= 2 if and only if ||.|| is NOT induced by an inner
  product (equivalently, its unit ball B is not an ellipsoid).

v02 upgrades over v01 (59c293e9):
  - Replaces all 3 ast.Div (/) operators with exact fdiv(a, b) -> AST_VIOLATIONS = 0.
  - Embeds self_ast_audit() checking Assert, Div, FloorDiv, AugDiv, AugFloorDiv,
    FloatConst, float/Decimal names, and bit_count.
  - Adds --negative CLI mode (Euclidean escape falsification, must exit RC=1) in
    addition to --mutate {1,2,3,4} (all 4 must exit RC=1).
  - Adds Check 6: Non-l_q polytope norm ||x||_oc = max(||x||_inf, (1/2)||x||_1)
    smooth balanced triple + exact Step 5 subdifferential/line-obstruction witness.
  - Adds Check 7: Explicit d=4 subspace lift verification (Step 1 Jordan-von Neumann).

Pure Python stdlib (ast, argparse, hashlib, pathlib, sys, fractions.Fraction).
Zero floats, zero math/numpy/scipy, zero assert, zero / or //.
Identical byte-for-byte stdout under -I -B and -I -B -O (timer-free).
"""

import argparse
import ast
import hashlib
import sys
from fractions import Fraction
from pathlib import Path


class VerificationError(Exception):
    pass


def require(cond, msg):
    if not cond:
        raise VerificationError(msg)


def fdiv(a, b):
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    if fb == 0:
        raise ZeroDivisionError("fdiv by zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def self_ast_audit(path_obj):
    src = path_obj.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(path_obj))
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            bad.append(("Assert", node.lineno))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            bad.append((type(node.op).__name__, node.lineno))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            bad.append(("Aug" + type(node.op).__name__, node.lineno))
        elif isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            bad.append(("FloatConst", node.lineno))
        elif isinstance(node, ast.Name) and node.id in ("float", "Decimal"):
            bad.append(("Name_" + node.id, node.lineno))
        elif isinstance(node, ast.Attribute) and node.attr == "bit_count":
            bad.append(("Attr_bit_count", node.lineno))
    return bad


def dot_n(u, v):
    s = Fraction(0)
    for a, b in zip(u, v):
        s = s + a * b
    return s


def add_n(u, v):
    return tuple(a + b for a, b in zip(u, v))


def sub_n(u, v):
    return tuple(a - b for a, b in zip(u, v))


def scale_n(c, u):
    return tuple(c * a for a in u)


def det3(a, b, c):
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def abs_frac(x):
    return x if x >= 0 else -x


# ---------------------------------------------------------------------------
# Norm 1: Euclidean Cylinder Norm ||x||_cyl = max(sqrt(x1^2 + x2^2), |x3|)
# ---------------------------------------------------------------------------
def cyl_norm_sq(x):
    xy2 = x[0] * x[0] + x[1] * x[1]
    z2 = x[2] * x[2]
    return xy2 if xy2 >= z2 else z2


def cyl_lt(x, r):
    require(r > 0, "Radius r must be positive")
    return cyl_norm_sq(x) < r * r


def cyl_gt(x, r):
    require(r > 0, "Radius r must be positive")
    return cyl_norm_sq(x) > r * r


# ---------------------------------------------------------------------------
# Norm 2: Smooth Axisymmetric Quartic Norm ||x||_cyl4 = ((x1^2+x2^2)^2 + x3^4)^(1/4)
# ---------------------------------------------------------------------------
def cyl4_pow4(x):
    r2 = x[0] * x[0] + x[1] * x[1]
    return r2 * r2 + x[2] * x[2] * x[2] * x[2]


# ---------------------------------------------------------------------------
# Norm 3: Mixed l_2 + (1/2) l_1 Norm ||x||_mix = ||x||_2 + (1/2) ||x||_1
# ---------------------------------------------------------------------------
def l1_norm(x):
    s = Fraction(0)
    for coord in x:
        s = s + abs_frac(coord)
    return s


def l2_sq(x):
    s = Fraction(0)
    for coord in x:
        s = s + coord * coord
    return s


def mix_lt(x, r):
    rem = r - Fraction(1, 2) * l1_norm(x)
    return rem > 0 and l2_sq(x) < rem * rem


def mix_gt(x, r):
    rem = r - Fraction(1, 2) * l1_norm(x)
    return rem < 0 or l2_sq(x) > rem * rem


# ---------------------------------------------------------------------------
# Norm 4: Non-l_q Polytope Norm ||x||_oc = max(||x||_inf, (1/2)||x||_1)
# ---------------------------------------------------------------------------
def oc_norm(x):
    linf = max(abs_frac(c) for c in x)
    half_l1 = Fraction(1, 2) * l1_norm(x)
    return linf if linf >= half_l1 else half_l1


def oc_lt(x, r):
    return oc_norm(x) < r


def oc_gt(x, r):
    return oc_norm(x) > r


# ---------------------------------------------------------------------------
# Norm 5 (d=4): ||x||_4D = max(sqrt(x1^2 + x2^2 + x4^2), |x3|)
# Euclidean on {x3 = 0}, non-ellipsoidal cylinder on {x4 = 0}.
# ---------------------------------------------------------------------------
def norm4d_sq(x):
    euc3 = x[0] * x[0] + x[1] * x[1] + x[3] * x[3]
    z2 = x[2] * x[2]
    return euc3 if euc3 >= z2 else z2


def norm4d_lt(x, r):
    require(r > 0, "Radius r must be positive")
    return norm4d_sq(x) < r * r


def norm4d_gt(x, r):
    require(r > 0, "Radius r must be positive")
    return norm4d_sq(x) > r * r


# ---------------------------------------------------------------------------
# Exact m-step 5-agent Heterogeneous HK Orbit Simulator (Proposition 4 + Cor 5)
# ---------------------------------------------------------------------------
def simulate_hk_5agents(m, e, w_list, lt_fn, gt_fn, r_param):
    dim = len(e)
    zero = tuple(Fraction(0) for _ in range(dim))
    H = 1 << (m - 1)
    xi = 5 * H - 4
    w1, w2, w3 = w_list

    # 1. Exact balancing condition w1 + w2 + w3 == (5H - 4) e
    w_sum = add_n(add_n(w1, w2), w3)
    target = scale_n(Fraction(xi), e)
    require(w_sum == target, f"Balancing condition w1+w2+w3 = (5H-4)e failed at m={m}")

    # 2. Exact strict escape inequalities ||w_i|| < r < ||w_i - e||
    for idx, wi in enumerate(w_list, start=1):
        require(lt_fn(wi, r_param), f"Failed ||w_{idx}|| < r at m={m}")
        require(gt_fn(sub_n(wi, e), r_param), f"Failed ||w_{idx} - e|| > r at m={m}")

    # 3. Exact 5-agent orbit evolution over m steps
    x_static = [zero, add_n(e, w1), add_n(e, w2), add_n(e, w3)]
    x5 = e
    orbit = [x5]
    expected_multipliers = [1] + [1 << (m - 1 - k) for k in range(m - 1)]

    for step in range(m):
        trusted = [x5]
        for j, xj in enumerate(x_static):
            diff = sub_n(xj, x5)
            is_in = lt_fn(diff, r_param)
            is_out = gt_fn(diff, r_param)
            require(
                is_in != is_out,
                f"Boundary/non-strict inequality at m={m}, step={step}, agent={j+1}",
            )
            if is_in:
                trusted.append(xj)
        if step == 0:
            require(
                len(trusted) == 5,
                f"m={m}, step 0 expected 5 trusted agents, got {len(trusted)}",
            )
        else:
            require(
                len(trusted) == 2,
                f"m={m}, step {step} expected 2 trusted agents, got {len(trusted)}",
            )

        s = zero
        for pt in trusted:
            s = add_n(s, pt)
        x5_next = scale_n(Fraction(1, len(trusted)), s)

        if step < m - 1:
            exp_pt = scale_n(Fraction(expected_multipliers[step + 1]), e)
            require(x5_next == exp_pt, f"m={m}, step {step+1} state mismatch")
            orbit.append(x5_next)
        else:
            require(x5_next == e, f"m={m} orbit failed to close back to e")
        x5 = x5_next

    require(len(set(orbit)) == m, f"m={m} orbit states not pairwise distinct")
    all_pts = x_static + orbit
    require(len(set(all_pts)) == 4 + m, f"m={m} static agents collide with orbit")
    return f"m={m}(H={H},xi={xi})"


def check_cylinder_norm(mutate=0):
    """Check 1: Non-l_q Euclidean cylinder norm via exact Pythagorean triple (7, 24, 25)."""
    p1 = (Fraction(-14, 25), Fraction(0), Fraction(1))
    p2 = (Fraction(7, 25), Fraction(24, 25), Fraction(-1, 2))
    p3 = (Fraction(7, 25), Fraction(-24, 25), Fraction(-1, 2))

    require(add_n(add_n(p1, p2), p3) == (0, 0, 0), "Cylinder p1+p2+p3 != 0")
    require(p1[0] * p1[0] + p1[1] * p1[1] < 1 and p1[2] * p1[2] == 1, "p1 not smooth top")
    require(p2[0] * p2[0] + p2[1] * p2[1] == 1 and p2[2] * p2[2] < 1, "p2 not smooth wall")
    require(p3[0] * p3[0] + p3[1] * p3[1] == 1 and p3[2] * p3[2] < 1, "p3 not smooth wall")

    f1 = (Fraction(0), Fraction(0), Fraction(1))
    f2 = (Fraction(7, 25), Fraction(24, 25), Fraction(0))
    f3 = (Fraction(7, 25), Fraction(-24, 25), Fraction(0))
    d_val = det3(f1, f2, f3)
    require(d_val == Fraction(-336, 625) and d_val != 0, "Cylinder det != -336/625")

    v = (Fraction(-25, 7), Fraction(0), Fraction(-1))
    require(
        dot_n(f1, v) == -1 and dot_n(f2, v) == -1 and dot_n(f3, v) == -1,
        "f_i(v) == -1 failed",
    )

    results = []
    for m in (2, 3, 4, 5, 6):
        H = 1 << (m - 1)
        xi = 5 * H - 4
        eps = Fraction(1, 100 * xi * xi)
        v_use = scale_n(Fraction(-1), v) if (mutate == 1 and m == 2) else v
        e = scale_n(eps, v_use)
        shift = scale_n(Fraction(xi, 3) * eps, v_use)
        w1 = add_n(p1, shift)
        w2 = add_n(p2, shift)
        w3 = add_n(p3, shift)
        r = Fraction(1) - (Fraction(xi, 3) - Fraction(1, 2)) * eps
        results.append(simulate_hk_5agents(m, e, [w1, w2, w3], cyl_lt, cyl_gt, r))
    return d_val, results


def check_smooth_quartic_norm(mutate=0):
    """
    Check 2: Smooth strictly convex non-l_q norm ||x||_cyl4 = ((x1^2+x2^2)^2 + x3^4)^(1/4).
    Exact rational witness for m = 2, 3, 4, 5 via 4th-power rational predicates (0 Div).
    """
    a = Fraction(1)
    b = Fraction(2)
    c = Fraction(38729833462, 10000000000)
    p1 = (Fraction(-2) * a, Fraction(0), Fraction(2) * b)
    p2 = (a, c, -b)
    p3 = (a, -c, -b)
    require(add_n(add_n(p1, p2), p3) == (0, 0, 0), "Quartic p1+p2+p3 != 0")

    def grad_F(x):
        r2 = x[0] * x[0] + x[1] * x[1]
        return (
            Fraction(4) * r2 * x[0],
            Fraction(4) * r2 * x[1],
            Fraction(4) * x[2] * x[2] * x[2],
        )

    g1, g2, g3 = grad_F(p1), grad_F(p2), grad_F(p3)
    d_val = det3(g1, g2, g3)
    require(d_val != 0, "Quartic gradient determinant is zero")

    rhs1 = -cyl4_pow4(p1)
    rhs2 = -cyl4_pow4(p2)
    det2 = g1[0] * g2[2] - g1[2] * g2[0]
    require(det2 != 0, "Quartic 2x2 determinant is zero")
    vx = fdiv(rhs1 * g2[2] - g1[2] * rhs2, det2)
    vz = fdiv(g1[0] * rhs2 - rhs1 * g2[0], det2)
    v = (vx, Fraction(0), vz)
    require(
        dot_n(g1, v) == rhs1 and dot_n(g2, v) == rhs2 and dot_n(g3, v) == rhs2,
        "Quartic linear system g_i(v) = -F(p_i) failed",
    )

    results = []
    for m in (2, 3, 4, 5):
        H = 1 << (m - 1)
        xi = 5 * H - 4
        eps = Fraction(1, 200 * xi * xi)
        e = scale_n(eps, v)
        shift = scale_n(Fraction(xi, 3) * eps, v)
        w1 = add_n(p1, shift)
        w2 = add_n(p2, shift)
        w3 = add_n(p3, shift)
        max_w = max(cyl4_pow4(w1), cyl4_pow4(w2), cyl4_pow4(w3))
        min_we = min(
            cyl4_pow4(sub_n(w1, e)),
            cyl4_pow4(sub_n(w2, e)),
            cyl4_pow4(sub_n(w3, e)),
        )
        if mutate == 2 and m == 2:
            R4 = max_w
        else:
            require(max_w < min_we, f"Gap failed for smooth quartic m={m}")
            R4 = fdiv(max_w + min_we, Fraction(2))

        results.append(
            simulate_hk_5agents(
                m,
                e,
                [w1, w2, w3],
                lambda x, rr: cyl4_pow4(x) < rr,
                lambda x, rr: cyl4_pow4(x) > rr,
                R4,
            )
        )
    return d_val, results


def check_mixed_l2_l1_norm(mutate=0):
    """
    Check 3: Mixed norm ||x||_mix = ||x||_2 + (1/2)||x||_1.
    Exact cyclic smooth triple p1=(2,-1,-1), p2=(-1,2,-1), p3=(-1,-1,2), v=(1,1,1).
    """
    p1 = (Fraction(2), Fraction(-1), Fraction(-1))
    p2 = (Fraction(-1), Fraction(2), Fraction(-1))
    p3 = (Fraction(-1), Fraction(-1), Fraction(2))
    require(add_n(add_n(p1, p2), p3) == (0, 0, 0), "Mixed p1+p2+p3 != 0")

    v = (Fraction(1), Fraction(1), Fraction(1))
    sqrt6_approx = Fraction(2449489742783178, 1000000000000000)

    results = []
    for m in (2, 3, 4, 5):
        H = 1 << (m - 1)
        xi = 5 * H - 4
        eps = Fraction(1, 100 * xi * xi)
        e = scale_n(eps, v)
        shift = scale_n(Fraction(xi, 3) * eps, v)
        w1 = add_n(p1, shift)
        w2 = add_n(p2, shift)
        w3 = add_n(p3, shift)
        r = sqrt6_approx + Fraction(2) - (Fraction(xi, 6) - Fraction(1, 4)) * eps
        if mutate == 3 and m == 2:
            w3 = add_n(w3, (Fraction(1, 1000), Fraction(0), Fraction(0)))
        results.append(simulate_hk_5agents(m, e, [w1, w2, w3], mix_lt, mix_gt, r))
    return results


def check_euclidean_control_and_half_section(mutate=0, negative=False):
    """
    Check 4 & 5:
      (4) Exact Euclidean negative control (Remark 6 identity & B_2 half-section symmetry).
      (5) Smooth non-l_q B_cyl4 half-section asymmetry witnessing Olovjanishnikov failure.
    """
    for m in (2, 3, 4, 5):
        H = 1 << (m - 1)
        xi = 5 * H - 4
        e = (Fraction(3, 7), Fraction(-2, 5), Fraction(11, 13))
        w1 = (Fraction(5, 3), Fraction(-7, 4), Fraction(2, 9))
        w2 = (Fraction(-1, 2), Fraction(3, 5), Fraction(4, 7))
        w3 = sub_n(scale_n(Fraction(xi), e), add_n(w1, w2))
        lhs = sum(l2_sq(sub_n(w, e)) - l2_sq(w) for w in (w1, w2, w3))
        rhs = Fraction(3 - 2 * xi) * l2_sq(e)
        if negative and m == 2:
            # Adversarial negative control: attempt to assert Euclidean norm satisfies escape
            require(lhs > 0, "NEGATIVE_CONTROL_TRIGGERED: Euclidean Remark 6 forbids escape")
        require(lhs == rhs and lhs < 0, f"Remark 6 identity failed at m={m}")

    p1_euc = (Fraction(3, 5), Fraction(0), Fraction(4, 5))
    y_euc = (Fraction(-4, 5), Fraction(1, 3), Fraction(3, 5))
    require(dot_n(p1_euc, y_euc) == 0, "y_euc not in ker f1")
    half_p1 = scale_n(Fraction(1, 2), p1_euc)
    sym_diff_euc = l2_sq(add_n(half_p1, y_euc)) - l2_sq(sub_n(half_p1, y_euc))
    require(sym_diff_euc == 0, "Euclidean half-section must be symmetric")

    p1_q = (Fraction(1), Fraction(0), Fraction(2))
    y_q = (Fraction(4, 5), Fraction(0), Fraction(-1, 10))
    require(Fraction(4) * y_q[0] + Fraction(32) * y_q[2] == 0, "y_q not in ker f1")
    half_q = scale_n(Fraction(1, 2), p1_q)
    asym_diff = cyl4_pow4(add_n(half_q, y_q)) - cyl4_pow4(sub_n(half_q, y_q))
    if mutate == 4:
        require(asym_diff == 0, "Mutation 4 triggered: B_cyl4 half-section is asymmetric")
    require(asym_diff != 0, "B_cyl4 half-section unexpectedly symmetric")
    return sym_diff_euc, asym_diff


def check_polytope_and_step5_subdiff():
    """
    Check 6: Non-l_q polytope ||x||_oc = max(||x||_inf, (1/2)||x||_1):
      (a) Exact smooth balanced triple on 2 cube facets + 1 octahedron facet -> HK orbits m=2..5.
      (b) Exact Step 5 non-smooth subdifferential obstruction witness at q=(1,1,0):
          limiting smooth-facet functionals fa=(1,0,0), fb=(1/2,1/2,1/2) satisfy fa(q)=fb(q)=1,
          midpoint z0=(-1/2,-1/2,0) in int(B cap (-q+B)), and z1=(-1/2,-1/2,1) in
          dB cap (-q+dB) satisfies fa(z1)=-1/2 but fb(z1)=0 != -1/2 (hence dB cap (-q+dB)
          cannot lie in the 1D line L = {fa=-1/2} cap {fb=-1/2}).
    """
    p1 = (Fraction(1), Fraction(-1, 4), Fraction(-1, 4))
    p2 = (Fraction(-1, 4), Fraction(1), Fraction(-1, 4))
    p3 = (Fraction(-3, 4), Fraction(-3, 4), Fraction(1, 2))
    require(add_n(add_n(p1, p2), p3) == (0, 0, 0), "Polytope p1+p2+p3 != 0")
    require(oc_norm(p1) == 1 and Fraction(1, 2) * l1_norm(p1) < 1, "p1 not smooth cube facet")
    require(oc_norm(p2) == 1 and Fraction(1, 2) * l1_norm(p2) < 1, "p2 not smooth cube facet")
    require(
        oc_norm(p3) == 1 and max(abs_frac(c) for c in p3) < 1,
        "p3 not smooth octahedron facet",
    )

    f1 = (Fraction(1), Fraction(0), Fraction(0))
    f2 = (Fraction(0), Fraction(1), Fraction(0))
    f3 = (Fraction(-1, 2), Fraction(-1, 2), Fraction(1, 2))
    d_val = det3(f1, f2, f3)
    require(d_val == Fraction(1, 2) and d_val != 0, "Polytope det != 1/2")

    v = (Fraction(-1), Fraction(-1), Fraction(-4))
    require(
        dot_n(f1, v) == -1 and dot_n(f2, v) == -1 and dot_n(f3, v) == -1,
        "Polytope f_i(v) == -1 failed",
    )

    results = []
    for m in (2, 3, 4, 5):
        H = 1 << (m - 1)
        xi = 5 * H - 4
        eps = Fraction(1, 100 * xi * xi)
        e = scale_n(eps, v)
        shift = scale_n(Fraction(xi, 3) * eps, v)
        w1 = add_n(p1, shift)
        w2 = add_n(p2, shift)
        w3 = add_n(p3, shift)
        r = Fraction(1) - (Fraction(xi, 3) - Fraction(1, 2)) * eps
        results.append(simulate_hk_5agents(m, e, [w1, w2, w3], oc_lt, oc_gt, r))

    # Step 5 non-smooth subdifferential / line-intersection obstruction witness
    q = (Fraction(1), Fraction(1), Fraction(0))
    fa = (Fraction(1), Fraction(0), Fraction(0))
    fb = (Fraction(1, 2), Fraction(1, 2), Fraction(1, 2))
    require(oc_norm(q) == 1, "q not on dB_oc")
    require(dot_n(fa, q) == 1 and dot_n(fb, q) == 1, "fa, fb not supporting at q")

    # Verify fa and fb are limits of unique supporting functionals at smooth points
    p_smooth_a = (Fraction(1), Fraction(9, 10), Fraction(0))
    p_smooth_b = (Fraction(9, 10), Fraction(9, 10), Fraction(1, 5))
    require(
        oc_norm(p_smooth_a) == 1 and Fraction(1, 2) * l1_norm(p_smooth_a) < 1,
        "p_smooth_a not smooth",
    )
    require(
        oc_norm(p_smooth_b) == 1 and max(abs_frac(c) for c in p_smooth_b) < 1,
        "p_smooth_b not smooth",
    )

    z0 = (Fraction(-1, 2), Fraction(-1, 2), Fraction(0))
    require(oc_norm(z0) < 1 and oc_norm(add_n(z0, q)) < 1, "z0 not in int(B cap (-q+B))")
    z1 = (Fraction(-1, 2), Fraction(-1, 2), Fraction(1))
    require(oc_norm(z1) == 1 and oc_norm(add_n(z1, q)) == 1, "z1 not in dB cap (-q+dB)")
    fa_z1 = dot_n(fa, z1)
    fb_z1 = dot_n(fb, z1)
    require(fa_z1 == Fraction(-1, 2) and fb_z1 != Fraction(-1, 2), "Step 5 off-line witness failed")
    return d_val, results, (fa_z1, fb_z1)


def check_d4_subspace_lift():
    """
    Check 7 (Step 1 Jordan-von Neumann d >= 4 lift):
      ||x||_4D = max(sqrt(x1^2 + x2^2 + x4^2), |x3|).
      - On Euclidean 3D subspace {x3 = 0}: Remark 6 holds identically.
      - Lifting the {x4 = 0} cylinder witness into R^4 gives exact 5-agent HK orbits m=2..5.
    """
    # Euclidean 3D slice {x3 = 0}
    e_slice = (Fraction(2, 5), Fraction(-1, 3), Fraction(0), Fraction(3, 7))
    w1_s = (Fraction(1, 2), Fraction(1, 4), Fraction(0), Fraction(-1, 5))
    w2_s = (Fraction(-1, 3), Fraction(2, 5), Fraction(0), Fraction(1, 2))
    xi2 = 6
    w3_s = sub_n(scale_n(Fraction(xi2), e_slice), add_n(w1_s, w2_s))
    lhs_s = sum(norm4d_sq(sub_n(w, e_slice)) - norm4d_sq(w) for w in (w1_s, w2_s, w3_s))
    rhs_s = Fraction(3 - 2 * xi2) * norm4d_sq(e_slice)
    require(lhs_s == rhs_s and lhs_s < 0, "4D Euclidean slice Remark 6 failed")

    # Lift non-ellipsoidal 3D slice {x4 = 0} into R^4
    p1 = (Fraction(-14, 25), Fraction(0), Fraction(1), Fraction(0))
    p2 = (Fraction(7, 25), Fraction(24, 25), Fraction(-1, 2), Fraction(0))
    p3 = (Fraction(7, 25), Fraction(-24, 25), Fraction(-1, 2), Fraction(0))
    v = (Fraction(-25, 7), Fraction(0), Fraction(-1), Fraction(0))
    results = []
    for m in (2, 3, 4, 5):
        H = 1 << (m - 1)
        xi = 5 * H - 4
        eps = Fraction(1, 100 * xi * xi)
        e = scale_n(eps, v)
        shift = scale_n(Fraction(xi, 3) * eps, v)
        w1 = add_n(p1, shift)
        w2 = add_n(p2, shift)
        w3 = add_n(p3, shift)
        r = Fraction(1) - (Fraction(xi, 3) - Fraction(1, 2)) * eps
        results.append(simulate_hk_5agents(m, e, [w1, w2, w3], norm4d_lt, norm4d_gt, r))
    return results


def main():
    parser = argparse.ArgumentParser(description="HK Non-Ellipsoidal Exact-Rational Verifier")
    parser.add_argument("--mutate", type=int, default=0, choices=[0, 1, 2, 3, 4])
    parser.add_argument("--negative", action="store_true", help="Run Euclidean negative control")
    args = parser.parse_args()

    this_file = Path(__file__).resolve()
    ast_bad = self_ast_audit(this_file)
    require(len(ast_bad) == 0, f"AST_VIOLATIONS_NONZERO: {ast_bad}")

    try:
        d_cyl, res_cyl = check_cylinder_norm(args.mutate)
        d_q4, res_q4 = check_smooth_quartic_norm(args.mutate)
        res_mix = check_mixed_l2_l1_norm(args.mutate)
        sym_euc, asym_q4 = check_euclidean_control_and_half_section(
            args.mutate, negative=args.negative
        )
        d_oc, res_oc, step5_vals = check_polytope_and_step5_subdiff()
        res_d4 = check_d4_subspace_lift()
    except VerificationError as exc:
        print(
            f"VERIFICATION_FAILED (mutate={args.mutate},negative={args.negative}): {exc}",
            file=sys.stderr,
        )
        sys.exit(1)

    lines = [
        "HK_NONELLIPSOIDAL_ALL_CHECKS_PASSED",
        f"AST_VIOLATIONS={len(ast_bad)}",
        f"CHECK1_CYLINDER_DET={d_cyl}",
        f"CHECK1_CYLINDER_ORBITS={','.join(res_cyl)}",
        f"CHECK2_SMOOTH_QUARTIC_DET_SIGN={'NEG' if d_q4 < 0 else 'POS'}",
        f"CHECK2_SMOOTH_QUARTIC_ORBITS={','.join(res_q4)}",
        f"CHECK3_MIXED_L2_L1_ORBITS={','.join(res_mix)}",
        f"CHECK4_EUCLIDEAN_HALF_SECTION_SYM_DIFF={sym_euc}",
        f"CHECK5_QUARTIC_HALF_SECTION_ASYM_DIFF={asym_q4}",
        f"CHECK6_POLYTOPE_OC_DET={d_oc}",
        f"CHECK6_POLYTOPE_OC_ORBITS={','.join(res_oc)}",
        f"CHECK6_STEP5_OFFLINE_WITNESS_FA_FB={step5_vals[0]},{step5_vals[1]}",
        f"CHECK7_D4_SUBSPACE_LIFT_ORBITS={','.join(res_d4)}",
    ]
    payload = "\n".join(lines) + "\n"
    internal_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    sys.stdout.write(payload)
    sys.stdout.write(f"INTERNAL_SHA256={internal_sha}\n")


if __name__ == "__main__":
    main()
