#!/usr/bin/env python3
"""
KS Condition (C) verifier: Constructive Condition (C) Certification on Full 66-Element Family F,
5-Parameter Open Rational Family for Theorem 2 (with Exact Parallelogram-SOS Positivity),
Sign Flip Under Linear Decay (Theorem 3), and Non-Unimodular n=4, s=3
Cauchy-Binet Sign-Collapse Engine (Theorem 1).

Author: Henry Chan Jung (B2AGI / TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
"""

from fractions import Fraction
import itertools
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(2)


def require(cond, msg):
    if not cond:
        fail(msg)


def frac_div(a, b):
    require(b != 0, "Zero denominator in frac_div")
    return a * Fraction(b.denominator, b.numerator)


# ---------------------------------------------------------------------------
# Exact rational bivariate polynomial engine: dict {(dx, dy): Fraction}
# ---------------------------------------------------------------------------
def poly_clean(p):
    return {k: v for k, v in p.items() if v != 0}


def poly_add(a, b):
    res = dict(a)
    for k, v in b.items():
        res[k] = res.get(k, Fraction(0)) + v
    return poly_clean(res)


def poly_sub(a, b):
    res = dict(a)
    for k, v in b.items():
        res[k] = res.get(k, Fraction(0)) - v
    return poly_clean(res)


def poly_mul(a, b):
    res = {}
    for (ax, ay), av in a.items():
        for (bx, by), bv in b.items():
            k = (ax + bx, ay + by)
            res[k] = res.get(k, Fraction(0)) + av * bv
    return poly_clean(res)


def poly_scale(a, c):
    if c == 0:
        return {}
    return {k: v * c for k, v in a.items()}


def poly_diff_x(a):
    res = {}
    for (dx, dy), v in a.items():
        if dx > 0:
            res[(dx - 1, dy)] = v * dx
    return poly_clean(res)


def poly_diff_y(a):
    res = {}
    for (dx, dy), v in a.items():
        if dy > 0:
            res[(dx, dy - 1)] = v * dy
    return poly_clean(res)


def poly_const(c):
    return {} if c == 0 else {(0, 0): Fraction(c)}


def poly_x():
    return {(1, 0): Fraction(1)}


def poly_y():
    return {(0, 1): Fraction(1)}


# ---------------------------------------------------------------------------
# Exact rational holomorphic rational map w(z) = ((z - (a + i y0))^2 - h^2) / (z + 1)^2
# ---------------------------------------------------------------------------
def build_rational_w_polys(a, h, y0):
    """Return (Nu, Nv, D, s_poly, dist2_poly) for u = Nu/D, v = Nv/D, D = s^2."""
    px = poly_sub(poly_x(), poly_const(a))
    py = poly_sub(poly_y(), poly_const(y0))
    dist2_poly = poly_add(poly_mul(px, px), poly_mul(py, py))

    # P(z) = (px + i py)^2 - h^2 = (px^2 - py^2 - h^2) + i (2 px py)
    Pr = poly_sub(poly_sub(poly_mul(px, px), poly_mul(py, py)), poly_const(h * h))
    Pi = poly_scale(poly_mul(px, py), Fraction(2))

    # Q(z) = (x+1 + i y)^2 = ((x+1)^2 - y^2) + i (2 (x+1) y)
    xp1 = poly_add(poly_x(), poly_const(1))
    s_poly = poly_add(poly_mul(xp1, xp1), poly_mul(poly_y(), poly_y()))
    Qr = poly_sub(poly_mul(xp1, xp1), poly_mul(poly_y(), poly_y()))
    Qi = poly_scale(poly_mul(xp1, poly_y()), Fraction(2))

    # Nu = Pr*Qr + Pi*Qi, Nv = Pi*Qr - Pr*Qi, D = Qr^2 + Qi^2 = s^2
    Nu = poly_add(poly_mul(Pr, Qr), poly_mul(Pi, Qi))
    Nv = poly_sub(poly_mul(Pi, Qr), poly_mul(Pr, Qi))
    D = poly_add(poly_mul(Qr, Qr), poly_mul(Qi, Qi))
    require(D == poly_mul(s_poly, s_poly), "Denominator identity D == s^2 failed")
    return Nu, Nv, D, s_poly, dist2_poly


def eval_w_and_partials(x, y, a, h, y0):
    """Exact Fraction evaluation of (u, v, u_x, u_y, v_x, v_y) at (x, y)."""
    dx = x - a
    dy = y - y0
    Pr = dx * dx - dy * dy - h * h
    Pi = Fraction(2) * dx * dy

    xp1 = x + Fraction(1)
    Qr = xp1 * xp1 - y * y
    Qi = Fraction(2) * xp1 * y
    D = Qr * Qr + Qi * Qi

    u = frac_div(Pr * Qr + Pi * Qi, D)
    v = frac_div(Pi * Qr - Pr * Qi, D)

    # Exact complex derivative w'(z) = 2 * ((z - a - i y0)*(a + 1 + i y0) + h^2) / (z + 1)^3
    Nr = Fraction(2) * (dx * (a + Fraction(1)) - dy * y0 + h * h)
    Ni = Fraction(2) * (dx * y0 + dy * (a + Fraction(1)))

    # (z + 1)^3 = Q(z) * (z + 1)
    D3r = Qr * xp1 - Qi * y
    D3i = Qr * y + Qi * xp1
    D3norm2 = D3r * D3r + D3i * D3i

    ux = frac_div(Nr * D3r + Ni * D3i, D3norm2)
    vx = frac_div(Ni * D3r - Nr * D3i, D3norm2)
    # Holomorphic Cauchy-Riemann: u_y = -v_x, v_y = u_x
    uy = -vx
    vy = ux
    return u, v, ux, uy, vx, vy


# ---------------------------------------------------------------------------
# Full 66-element Jacobian product family F for n = 3
# ---------------------------------------------------------------------------
def build_n3_jacobian_family():
    unsigned_specs = []
    for k in (1, 2, 3):
        for rows in itertools.combinations(range(3), k):
            for cols in itertools.combinations(range(3), k):
                for perm in itertools.permutations(cols):
                    unsigned_specs.append(tuple(zip(rows, perm)))
    require(len(unsigned_specs) == 33, "Expected 33 unsigned Jacobian products for n=3")
    signed_specs = [(spec, sgn) for spec in unsigned_specs for sgn in (1, -1)]
    require(len(signed_specs) == 66, "Expected 66 signed Jacobian products for n=3")
    return unsigned_specs, signed_specs


def eval_spec(J, spec, sgn):
    val = Fraction(sgn)
    for r, c in spec:
        val *= J[r][c]
    return val


def symbolic_zero_mask(J_nonzero_flags, signed_specs):
    """A monomial product is identically zero iff any factor entry is identically zero."""
    zero_indices = set()
    for idx, (spec, _) in enumerate(signed_specs):
        if any(not J_nonzero_flags[r][c] for r, c in spec):
            zero_indices.add(idx)
    return zero_indices


# ---------------------------------------------------------------------------
# PART A: Constructive Condition (C) on Full 66-Element Family F
#         for Theorem 2 and Proposition 1 (closing Condition (C) Section 4.1)
# ---------------------------------------------------------------------------
def verify_part_a_condition_c(mutate=None):
    _, signed_specs = build_n3_jacobian_family()

    # --- Theorem 2: a=2, h=1, y0=2, C=10, T=10 ---
    def J_thm2(x, y, z):
        require(x > 0 and y > 0 and z > 0 and x + y + z == Fraction(10), "Point outside Thm2 simplex")
        _, _, ux, uy, vx, vy = eval_w_and_partials(x, y, Fraction(2), Fraction(1), Fraction(2))
        return [
            [ux, uy, Fraction(0)],
            [vx, vy, Fraction(0)],
            [-(ux + vx), -(uy + vy), Fraction(0)],
        ]

    thm2_flags = [
        [True, True, False],
        [True, True, False],
        [True, True, False],
    ]
    thm2_sym_zero = symbolic_zero_mask(thm2_flags, signed_specs)
    require(len(thm2_sym_zero) == 42, "Expected 42 identically zero specs for Thm2")

    # Minimal 4-point exact rational interior witness set on x+y+z = 10
    pts_thm2 = [
        (Fraction(1, 2), Fraction(1, 2), Fraction(9, 1)),
        (Fraction(1, 2), Fraction(3, 2), Fraction(8, 1)),
        (Fraction(1, 2), Fraction(2, 1), Fraction(15, 2)),
        (Fraction(1, 2), Fraction(3, 1), Fraction(13, 2)),
    ]
    J_cache_2 = [J_thm2(*p) for p in pts_thm2]

    thm2_nonzero = []
    thm2_pos = []
    for idx, (spec, sgn) in enumerate(signed_specs):
        vals = [eval_spec(J, spec, sgn) for J in J_cache_2]
        if idx in thm2_sym_zero:
            require(all(v == 0 for v in vals), "Symbolic zero evaluated nonzero in Thm2")
        else:
            require(any(v != 0 for v in vals), "Nonzero Thm2 spec vanished on all witness points")
            thm2_nonzero.append(idx)
            if any(v > 0 for v in vals):
                thm2_pos.append(idx)

    require(len(thm2_nonzero) == 24, "Expected 24 nonzero specs for Thm2")
    require(len(thm2_pos) == 22, "Expected 22 somewhere-positive specs for Thm2")

    # Verify the exact 2 nonzero specs in Thm2 that are NEVER positive:
    # By Cauchy-Riemann: J_11*J_22 = u_x*v_y = u_x^2 >= 0 -> -J_11*J_22 <= 0 everywhere;
    # and J_12*J_21 = u_y*v_x = -v_x^2 <= 0 -> +J_12*J_21 <= 0 everywhere!
    thm2_nonpos = [idx for idx in thm2_nonzero if idx not in thm2_pos]
    require(len(thm2_nonpos) == 2, "Expected exactly 2 globally non-positive nonzero specs in Thm2")
    if mutate == "M1_WITNESS_FAIL":
        pts_thm2 = [pts_thm2[0]]
        J_cache_2 = [J_thm2(*p) for p in pts_thm2]
        thm2_nonzero = []
        thm2_pos = []
        for idx, (spec, sgn) in enumerate(signed_specs):
            vals = [eval_spec(J, spec, sgn) for J in J_cache_2]
            if idx not in thm2_sym_zero:
                require(any(v != 0 for v in vals), "M1_WITNESS_FAIL: missing nonzero witness")
                thm2_nonzero.append(idx)
                if any(v > 0 for v in vals):
                    thm2_pos.append(idx)
        require(len(thm2_pos) == 22, "M1_WITNESS_FAIL: missing positive witness")
    expected_nonpos_2 = {
        (((0, 0), (1, 1)), -1),
        (((0, 1), (1, 0)), 1),
    }
    if mutate == "M2_NONPOS_SPEC":
        expected_nonpos_2 = {(((0, 0), (1, 1)), -1)}
    actual_nonpos_2 = {signed_specs[idx] for idx in thm2_nonpos}
    require(actual_nonpos_2 == expected_nonpos_2, "Unexpected non-positive specs in Thm2")

    # Constructively witness ALL 24 * 22 = 528 qualifying (f, g) pairs
    thm2_witnessed = 0
    for fi in thm2_nonzero:
        sf, sgf = signed_specs[fi]
        for gi in thm2_pos:
            sg, sgg = signed_specs[gi]
            found = False
            for J in J_cache_2:
                if eval_spec(J, sf, sgf) != 0 and eval_spec(J, sg, sgg) > 0:
                    found = True
                    break
            require(found, "Missing Condition (C) witness in Thm2")
            thm2_witnessed += 1
    require(thm2_witnessed == 528, "Expected 528 witnessed pairs in Thm2")

    # --- Proposition 1: K1 = 4 + (x-2)^2 + (y-1)^2, K2 = 5, K3 = y, K4 = 1 on x+y+z = 5 ---
    def J_thm3(x, y, z):
        require(x > 0 and y > 0 and z > 0 and x + y + z == Fraction(5), "Point outside Thm3 simplex")
        return [
            [Fraction(2) * (x - Fraction(2)), Fraction(2) * (y - Fraction(1)), Fraction(0)],
            [Fraction(0), Fraction(1), Fraction(0)],
            [Fraction(-2) * (x - Fraction(2)), Fraction(1) - Fraction(2) * y, Fraction(0)],
        ]

    thm3_flags = [
        [True, True, False],
        [False, True, False],
        [True, True, False],
    ]
    thm3_sym_zero = symbolic_zero_mask(thm3_flags, signed_specs)
    require(len(thm3_sym_zero) == 48, "Expected 48 identically zero specs for Thm3")

    pts_thm3 = [
        (Fraction(1, 2), Fraction(1, 4), Fraction(17, 4)),
        (Fraction(1, 2), Fraction(3, 4), Fraction(15, 4)),
        (Fraction(1, 2), Fraction(3, 2), Fraction(3, 1)),
        (Fraction(5, 2), Fraction(1, 4), Fraction(9, 4)),
        (Fraction(5, 2), Fraction(3, 4), Fraction(7, 4)),
        (Fraction(5, 2), Fraction(3, 2), Fraction(1, 1)),
    ]
    J_cache_3 = [J_thm3(*p) for p in pts_thm3]

    thm3_nonzero = []
    thm3_pos = []
    for idx, (spec, sgn) in enumerate(signed_specs):
        vals = [eval_spec(J, spec, sgn) for J in J_cache_3]
        if idx in thm3_sym_zero:
            require(all(v == 0 for v in vals), "Symbolic zero evaluated nonzero in Thm3")
        else:
            require(any(v != 0 for v in vals), "Nonzero Thm3 spec vanished on all witness points")
            thm3_nonzero.append(idx)
            if any(v > 0 for v in vals):
                thm3_pos.append(idx)

    require(len(thm3_nonzero) == 18, "Expected 18 nonzero specs for Thm3")
    require(len(thm3_pos) == 17, "Expected 17 somewhere-positive specs for Thm3")

    # Verify the exact 1 nonzero spec in Thm3 that is NEVER positive: -J_22 = -1 < 0 everywhere
    thm3_nonpos = [idx for idx in thm3_nonzero if idx not in thm3_pos]
    require(len(thm3_nonpos) == 1, "Expected exactly 1 globally non-positive nonzero spec in Thm3")
    require(signed_specs[thm3_nonpos[0]] == (((1, 1),), -1), "Unexpected non-positive spec in Thm3")

    # Constructively witness ALL 18 * 17 = 306 qualifying (f, g) pairs
    thm3_witnessed = 0
    for fi in thm3_nonzero:
        sf, sgf = signed_specs[fi]
        for gi in thm3_pos:
            sg, sgg = signed_specs[gi]
            found = False
            for J in J_cache_3:
                if eval_spec(J, sf, sgf) != 0 and eval_spec(J, sg, sgg) > 0:
                    found = True
                    break
            require(found, "Missing Condition (C) witness in Thm3")
            thm3_witnessed += 1
    require(thm3_witnessed == 306, "Expected 306 witnessed pairs in Thm3")

    return {
        "family_size_signed": 66,
        "thm2_pts": len(pts_thm2),
        "thm2_nonzero": 24,
        "thm2_pos": 22,
        "thm2_pairs": thm2_witnessed,
        "thm3_pts": len(pts_thm3),
        "thm3_nonzero": 18,
        "thm3_pos": 17,
        "thm3_pairs": thm3_witnessed,
    }


# ---------------------------------------------------------------------------
# PART B: 5-Parameter Open Rational Family for Theorem 2
#         with Exact Symbolic Parallelogram-SOS Global Positivity
# ---------------------------------------------------------------------------
def verify_part_b_open_family():
    # Universal algebraic bound:
    #   On x >= 0, y >= 0: s = (x+1)^2 + y^2 = 1 + 2x + x^2 + y^2 >= 1.
    #   Exact parallelogram identity in Q[x, y]:
    #     2*s + 2*((a+1)^2 + y0^2) - ((x-a)^2 + (y-y0)^2) == (x + a + 2)^2 + (y + y0)^2 >= 0.
    #   Hence |P(z)| <= |z - (a+iy0)|^2 + h^2 <= 2*s + 2*d0^2 + h^2 <= (2 + 2*d0^2 + h^2)*s,
    #   so |w(z)| = |P(z)| / s <= 2 + 2*((a+1)^2 + y0^2) + h^2 everywhere on x >= 0, y >= 0.
    #   Thus ANY C > 2 + 2*((a+1)^2 + y0^2) + h^2 certifies K1 = C + u > 0 and K3 = C + v > 0
    #   globally on R_{>0}^3 with zero gaps!
    members = [
        (Fraction(2), Fraction(1), Fraction(2), Fraction(30), Fraction(10)),
        (Fraction(3), Fraction(1), Fraction(1), Fraction(38), Fraction(10)),
        (Fraction(5, 2), Fraction(1, 2), Fraction(3, 2), Fraction(32), Fraction(8)),
        (Fraction(4), Fraction(2), Fraction(1), Fraction(59), Fraction(12)),
        (Fraction(3, 2), Fraction(1, 2), Fraction(1, 2), Fraction(16), Fraction(5)),
    ]

    certified = []
    for a, h, y0, C, T in members:
        require(a > h > 0 and y0 > 0, "Invalid parameter domain")
        require(T > a + h + y0, "Simplex total T too small for both steady states")
        d0_sq = (a + Fraction(1)) ** 2 + y0 * y0
        c_bound = Fraction(2) + Fraction(2) * d0_sq + h * h
        require(C > c_bound, "C does not exceed exact parallelogram-SOS bound")

        # 1. Exact symbolic Cauchy-Riemann for u = Nu/D, v = Nv/D
        Nu, Nv, D, s_poly, dist2_poly = build_rational_w_polys(a, h, y0)
        ux_num = poly_sub(poly_mul(poly_diff_x(Nu), D), poly_mul(Nu, poly_diff_x(D)))
        vy_num = poly_sub(poly_mul(poly_diff_y(Nv), D), poly_mul(Nv, poly_diff_y(D)))
        uy_num = poly_sub(poly_mul(poly_diff_y(Nu), D), poly_mul(Nu, poly_diff_y(D)))
        vx_num = poly_sub(poly_mul(poly_diff_x(Nv), D), poly_mul(Nv, poly_diff_x(D)))
        require(ux_num == vy_num, "Symbolic Cauchy-Riemann u_x == v_y failed")
        require(poly_add(uy_num, vx_num) == {}, "Symbolic Cauchy-Riemann u_y == -v_x failed")

        # 2. Exact symbolic Parallelogram-SOS identity:
        #    2*s + 2*d0^2 - dist2 == (x + a + 2)^2 + (y + y0)^2
        lhs_para = poly_sub(poly_add(poly_scale(s_poly, Fraction(2)), poly_const(Fraction(2) * d0_sq)), dist2_poly)
        xa2 = poly_add(poly_x(), poly_const(a + Fraction(2)))
        yy0 = poly_add(poly_y(), poly_const(y0))
        rhs_para = poly_add(poly_mul(xa2, xa2), poly_mul(yy0, yy0))
        require(lhs_para == rhs_para, "Symbolic parallelogram-SOS identity failed")

        # Verify s - 1 has strictly non-negative coefficients (so s >= 1 on x >= 0, y >= 0)
        s_minus_1 = poly_sub(s_poly, poly_const(1))
        require(all(v > 0 for v in s_minus_1.values()) and (0, 0) not in s_minus_1,
                "s - 1 non-negativity on quadrant failed")

        # 3. Exact steady states x_- = (a-h, y0, T-a+h-y0) and x_+ = (a+h, y0, T-a-h-y0)
        #    and closed-form determinants d_+- = 4*h^2 / ((a +- h + 1)^2 + y0^2)^2
        dets = []
        for sgn_h in (-1, 1):
            xs = a + Fraction(sgn_h) * h
            ys = y0
            zs = T - xs - ys
            require(xs > 0 and ys > 0 and zs > 0, "Steady state not strictly positive")
            u, v, ux, uy, vx, vy = eval_w_and_partials(xs, ys, a, h, y0)
            require(u == 0 and v == 0, "Steady state residual nonzero")
            det_exact = ux * vy - uy * vx
            denom_sq = ((xs + Fraction(1)) ** 2 + ys * ys) ** 2
            det_formula = frac_div(Fraction(4) * h * h, denom_sq)
            require(det_exact == det_formula and det_exact > 0, "Closed-form determinant mismatch")
            dets.append(det_exact)

        certified.append((a, h, y0, C, T, c_bound, dets[0], dets[1]))

    require(len(certified) == 5, "Expected 5 certified open-family members")
    return certified


# ---------------------------------------------------------------------------
# PART C1: Theorem 3 — Sign Flip Under Linear Decay on Theorem 2
# ---------------------------------------------------------------------------
def verify_part_c1_decay_obstruction():
    p_neg = (Fraction(1, 2), Fraction(1, 2), Fraction(9, 1))
    p_pos = (Fraction(3, 1), Fraction(2, 1), Fraction(5, 1))
    _, _, ux_neg, _, _, _ = eval_w_and_partials(p_neg[0], p_neg[1], Fraction(2), Fraction(1), Fraction(2))
    _, _, ux_pos, _, _, _ = eval_w_and_partials(p_pos[0], p_pos[1], Fraction(2), Fraction(1), Fraction(2))
    require(ux_neg == Fraction(-408, 125) and ux_neg < 0, "Expected u_x(1/2,1/2) = -408/125 < 0")
    require(ux_pos == Fraction(3, 50) and ux_pos > 0, "Expected u_x(3,2) = 3/50 > 0")

    eps_list = [Fraction(1, 1000), Fraction(1, 10), Fraction(1, 1)]
    flips = []
    for eps in eps_list:
        require(eps > 0, "eps must be positive")
        w_at_p_neg = -eps * ux_neg
        w_at_p_pos = -eps * ux_pos
        require(w_at_p_neg > 0 and w_at_p_pos < 0, "H_14 failed to flip sign under positive decay")
        flips.append((eps, w_at_p_neg, w_at_p_pos))
    return flips


# ---------------------------------------------------------------------------
# PART C2: Non-Unimodular n=4, s=3 Cauchy-Binet Sign-Collapse Engine (Theorem 1)
# ---------------------------------------------------------------------------
def det3(M):
    return (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    )


def verify_part_c2_non_unimodular_n4_s3():
    S = [
        [Fraction(1),  Fraction(0),  Fraction(0), Fraction(-1), Fraction(0)],
        [Fraction(-2), Fraction(1),  Fraction(0), Fraction(1),  Fraction(0)],
        [Fraction(0),  Fraction(-1), Fraction(1), Fraction(1),  Fraction(-1)],
        [Fraction(0),  Fraction(0),  Fraction(-1),Fraction(0),  Fraction(1)],
    ]
    cons = [Fraction(2), Fraction(1), Fraction(1), Fraction(1)]
    for j in range(5):
        require(sum(cons[i] * S[i][j] for i in range(4)) == 0, "Conservation law failed on S")

    B = [[S[i][j] for j in range(3)] for i in range(4)]
    minors = []
    for r_idx in itertools.combinations(range(4), 3):
        for c_idx in itertools.combinations(range(5), 3):
            sub = [[S[r][c] for c in c_idx] for r in r_idx]
            minors.append(det3(sub))
    max_abs_minor = max(abs(m) for m in minors)
    require(max_abs_minor == Fraction(2), "Expected non-unimodular S with max |3x3 minor| == 2")

    P = [
        [Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(2), Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(2), Fraction(1), Fraction(1), Fraction(0)],
    ]
    for i in range(3):
        for j in range(3):
            val = sum(P[i][k] * B[k][j] for k in range(4))
            require(val == (Fraction(1) if i == j else Fraction(0)), "Left inverse P*B == I_3 failed")

    A = [[sum(P[i][k] * S[k][j] for k in range(4)) for j in range(5)] for i in range(3)]

    a_pt = [Fraction(1), Fraction(3), Fraction(2), Fraction(2)]
    b_pt = [Fraction(2), Fraction(1), Fraction(2), Fraction(2)]
    delta = [b_pt[i] - a_pt[i] for i in range(4)]
    for i in range(4):
        require(delta[i] == B[i][0], "b - a not equal to B*e1")
    require(sum(cons[i] * a_pt[i] for i in range(4)) == sum(cons[i] * b_pt[i] for i in range(4)),
            "a and b not in same compatibility class")

    def eval_K(x):
        x1, x2, x3, x4 = x
        return [
            Fraction(10) + x1 * x2 + x1 * x1,
            Fraction(12) + Fraction(2) * x1,
            Fraction(5) + x3 + x1,
            Fraction(10) + Fraction(2) * x1 + x4,
            Fraction(5) + x4 + x1,
        ]

    Ka = eval_K(a_pt)
    Kb = eval_K(b_pt)
    require(all(v > 0 for v in Ka) and all(v > 0 for v in Kb), "K not strictly positive at a or b")
    for i in range(4):
        require(sum(S[i][j] * Ka[j] for j in range(5)) == 0, "S*K(a) != 0")
        require(sum(S[i][j] * Kb[j] for j in range(5)) == 0, "S*K(b) != 0")

    M_bar = [
        [Fraction(5), Fraction(3, 2), Fraction(0), Fraction(0)],
        [Fraction(2), Fraction(0),    Fraction(0), Fraction(0)],
        [Fraction(1), Fraction(0),    Fraction(1), Fraction(0)],
        [Fraction(2), Fraction(0),    Fraction(0), Fraction(1)],
        [Fraction(1), Fraction(0),    Fraction(0), Fraction(1)],
    ]
    for r in range(5):
        lhs = sum(M_bar[r][c] * delta[c] for c in range(4))
        require(lhs == Kb[r] - Ka[r], "FTC identity M_bar*(b-a) == K(b)-K(a) failed")

    MB = [[sum(M_bar[r][k] * B[k][c] for k in range(4)) for c in range(3)] for r in range(5)]
    J_red = [[sum(A[i][r] * MB[r][j] for r in range(5)) for j in range(3)] for i in range(3)]
    require(det3(J_red) == 0, "det(J_red) must vanish by Theorem 1")

    cb_terms = []
    for I in itertools.combinations(range(5), 3):
        A_I = [[A[i][r] for r in I] for i in range(3)]
        MB_I = [[MB[r][j] for j in range(3)] for r in I]
        cb_terms.append((I, det3(A_I), det3(MB_I), det3(A_I) * det3(MB_I)))

    cb_sum = sum(t[3] for t in cb_terms)
    pos_terms = [t for t in cb_terms if t[3] > 0]
    neg_terms = [t for t in cb_terms if t[3] < 0]
    require(cb_sum == 0, "Cauchy-Binet sum must equal 0")
    require(len(pos_terms) >= 1 and len(neg_terms) >= 1,
            "Expected strictly opposing Cauchy-Binet terms (non-trivial sign collapse)")

    return {
        "max_abs_minor": max_abs_minor,
        "cb_total_triples": len(cb_terms),
        "cb_pos_count": len(pos_terms),
        "cb_neg_count": len(neg_terms),
        "cb_sum": cb_sum,
    }


def main():
    mutate = None
    args = sys.argv[1:]
    if args:
        if len(args) == 2 and args[0] == "--mutate" and args[1] in ("M1_WITNESS_FAIL", "M2_NONPOS_SPEC"):
            mutate = args[1]
        else:
            fail(f"Unknown or invalid arguments: {args!r}")
    res_a = verify_part_a_condition_c(mutate=mutate)
    res_b = verify_part_b_open_family()
    res_c1 = verify_part_c1_decay_obstruction()
    res_c2 = verify_part_c2_non_unimodular_n4_s3()

    print("KS_CONDITION_C_FAMILY_PASS")
    print("PART A (Condition C on full 66-element family F):")
    print(f"  Theorem 2 ({res_a['thm2_pts']} pts): {res_a['thm2_nonzero']} nonzero f, {res_a['thm2_pos']} positive g, {res_a['thm2_pairs']}/528 pairs witnessed (0 missing)")
    print(f"  Proposition 1 ({res_a['thm3_pts']} pts): {res_a['thm3_nonzero']} nonzero f, {res_a['thm3_pos']} positive g, {res_a['thm3_pairs']}/306 pairs witnessed (0 missing)")
    print("PART B (5-Parameter Open Rational Family for Theorem 2, Exact Parallelogram-SOS):")
    for idx, (a, h, y0, C, T, c_bound, d_minus, d_plus) in enumerate(res_b, 1):
        print(f"  Member {idx}: (a={a}, h={h}, y0={y0}, C={C}>{c_bound}, T={T}) -> d-={d_minus}, d+={d_plus} [CR=0, SOS=EXACT]")
    print("PART C1 (Theorem 3 - sign flip under linear decay):")
    for eps, wp_neg, wp_pos in res_c1:
        print(f"  eps={eps}: H_14(1/2,1/2,9)={wp_neg} (>0), H_14(3,2,5)={wp_pos} (<0) -> SIGN_FLIP CERTIFIED")
    print("PART C2 (Theorem 1 - Non-Unimodular n=4, s=3 Cauchy-Binet Sign Collapse):")
    print(f"  max|3x3 minor|={res_c2['max_abs_minor']}, triples={res_c2['cb_total_triples']}, pos={res_c2['cb_pos_count']}, neg={res_c2['cb_neg_count']}, sum={res_c2['cb_sum']}")


if __name__ == "__main__":
    main()
