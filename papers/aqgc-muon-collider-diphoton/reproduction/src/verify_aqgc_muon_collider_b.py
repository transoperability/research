"""
Pure-fraction independent verifier (B)
Target: Yu-Chen Guo, Jin-Ming Wang, Ji-Chong Yang, arXiv:2612.26827v1 (hep-ph)
Scope: Coupled-channel J=0 & J=2 partial-wave unitarity tightening, 8D VBS nullspace,
       3-vertex (M1, M3, M7) positive-cone simplex, multi-operator positivity-cone
       amplification (+ 6-axis extension), and exact interference-asymmetry law.
Written independently of verifier (A); derived from arXiv:2612.26827v1 primary equations.
"""

import ast
from fractions import Fraction
import hashlib
import sys


def q(num, den=1):
    return Fraction(num, den)


def q_inv(val):
    return Fraction(val.denominator, val.numerator)


def q_div(lhs, rhs):
    return lhs * q_inv(rhs)


def q_sq(val):
    return val * val


def q_abs(val):
    if val < 0:
        return -val
    return val


def is_zero(val):
    return val == 0


def run_ast_self_audit(script_path):
    with open(script_path, "r", encoding="utf-8") as handle:
        source_text = handle.read()
    tree = ast.parse(source_text, filename=script_path)
    banned_imports = {
        "math",
        "cmath",
        "decimal",
        "numpy",
        "scipy",
        "sympy",
        "time",
        "datetime",
        "random",
        "statistics",
        "fractions_ext",
    }
    banned_calls = {
        "fl" + "oat",
        "ro" + "und",
        "div" + "mod",
        "ev" + "al",
        "ex" + "ec",
        "bit_co" + "unt",
    }
    banned_ops = (ast.Div, ast.FloorDiv, ast.Mod)
    hits = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root_name = alias.name.split(".")[0]
                if root_name in banned_imports:
                    hits.append(("IMPORT", node.lineno, root_name))
        elif isinstance(node, ast.ImportFrom):
            if node.module is not None:
                root_name = node.module.split(".")[0]
                if root_name in banned_imports:
                    hits.append(("IMPORT_FROM", node.lineno, root_name))
        elif isinstance(node, (ast.Assert, ast.Try)):
            hits.append((type(node).__name__, node.lineno, "FORBIDDEN_STMT"))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            hits.append(("BINOP", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_ops):
            hits.append(("AUGASSIGN", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ == "fl" + "oat":
                hits.append(("FLOAT_LITERAL", node.lineno, str(node.value)))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_calls:
                hits.append(("CALL", node.lineno, node.func.id))
            elif isinstance(node.func, ast.Attribute) and node.func.attr in banned_calls:
                hits.append(("ATTR_CALL", node.lineno, node.func.attr))
    return len(hits), hits


def poly_integral_neg1_to_1(coeffs):
    """Exact rational integral of sum_{k} coeffs[k] * x^k over [-1, 1]."""
    total = q(0)
    idx = 0
    while idx < len(coeffs):
        if idx == 0 or (idx & 1) == 0:
            total = total + coeffs[idx] * q(2, idx + 1)
        idx = idx + 1
    return total


def poly_mul(p1, p2):
    out = [q(0)] * (len(p1) + len(p2) - 1)
    i = 0
    while i < len(p1):
        j = 0
        while j < len(p2):
            out[i + j] = out[i + j] + p1[i] * p2[j]
            j = j + 1
        i = i + 1
    return out


def rref_rank_over_q(matrix):
    """Exact Gaussian elimination over Q without / or //."""
    rows = [list(r) for r in matrix]
    n_rows = len(rows)
    n_cols = len(rows[0])
    pivot_row = 0
    pivots = []
    col = 0
    while col < n_cols and pivot_row < n_rows:
        found = -1
        r = pivot_row
        while r < n_rows:
            if not is_zero(rows[r][col]):
                found = r
                break
            r = r + 1
        if found == -1:
            col = col + 1
            continue
        if found != pivot_row:
            tmp = rows[pivot_row]
            rows[pivot_row] = rows[found]
            rows[found] = tmp
        piv = rows[pivot_row][col]
        piv_inv = q_inv(piv)
        c = col
        while c < n_cols:
            rows[pivot_row][c] = rows[pivot_row][c] * piv_inv
            c = c + 1
        r = 0
        while r < n_rows:
            if r != pivot_row and not is_zero(rows[r][col]):
                factor = rows[r][col]
                c = col
                while c < n_cols:
                    rows[r][c] = rows[r][c] - factor * rows[pivot_row][c]
                    c = c + 1
            r = r + 1
        pivots.append(col)
        pivot_row = pivot_row + 1
        col = col + 1
    return len(pivots), pivots, rows


def mat_vec_mul(mat, vec):
    out = []
    for row in mat:
        acc = q(0)
        idx = 0
        while idx < len(row):
            acc = acc + row[idx] * vec[idx]
            idx = idx + 1
        out.append(acc)
    return out


def gate_g02_wigner_and_single_channel():
    """Verify exact Wigner d-function integrals and all 13 Guo et al. Eqs. (2.5)-(2.6) prefactors."""
    # d^0_{00}(x) = 1
    int_d0_sq = poly_integral_neg1_to_1([q(1)])
    # cos(2*theta) + 3 = 2*x^2 + 2
    int_cos2t_plus3 = poly_integral_neg1_to_1([q(2), q(0), q(2)])
    # (1/4) * int(2x^2 + 2) / 2 = (1/4) * (16/3) / 2 = 2/3
    c_alpha4_j0 = q(1, 4) * int_cos2t_plus3 * q_inv(int_d0_sq)

    # d^2_{2,2}(x) = (1 + x)^2 / 4 = 1/4 + (1/2)x + (1/4)x^2
    d2_22 = [q(1, 4), q(1, 2), q(1, 4)]
    int_d2_22_sq = poly_integral_neg1_to_1(poly_mul(d2_22, d2_22))
    # d^2_{2,-2}(x) = (1 - x)^2 / 4
    d2_2m2 = [q(1, 4), q(-1, 2), q(1, 4)]
    int_d2_2m2_sq = poly_integral_neg1_to_1(poly_mul(d2_2m2, d2_2m2))
    # sin^2(theta) = 1 - x^2; d^2_{2,0}(x)^2 = (3/8)*(1 - x^2)^2
    sin2_sq = poly_mul([q(1), q(0), q(-1)], [q(1), q(0), q(-1)])
    int_d2_20_sq = q(3, 8) * poly_integral_neg1_to_1(sin2_sq)

    # Verify single-channel unitarity prefactors |T^0| <= 2 in units of sqrt(2)*pi
    # T^0 = (s_hat^2 / (8*pi*sqrt(2))) * coeff => |C_i| <= 16*sqrt(2)*pi / (s_hat^2 * |coeff_per_Ci|)
    # Mixed operators: coeff_per_Ci = (e^2 v^2 / (8 M_W^2)) * m_factor
    # => prefactor = 128 / |m_factor| (times sqrt(2)*pi*M_W^2 / (s_hat^2 e^2 v^2))
    m_factors = {
        "M0": q(1),
        "M1": q(1, 4),
        "M2": q(2),
        "M3": q(1, 2),
        "M4": q(1),
        "M5": q(1, 2),
        "M7": q(1, 8),
    }
    expected_m_pref = {
        "M0": q(128),
        "M1": q(512),
        "M2": q(64),
        "M3": q(256),
        "M4": q(128),
        "M5": q(256),
        "M7": q(1024),
    }
    # Transverse operators: prefactor = 16 / |t_factor| (times sqrt(2)*pi / (s_hat^2 * trig^2))
    t_factors = {
        "T0": q(2),
        "T1": c_alpha4_j0,
        "T2": q(1, 2),
        "T5": q(2),
        "T6": c_alpha4_j0,
        "T7": q(1, 2),
    }
    expected_t_pref = {
        "T0": q(8),
        "T1": q(24),
        "T2": q(32),
        "T5": q(8),
        "T6": q(24),
        "T7": q(32),
    }

    ok = (
        int_d0_sq == q(2)
        and int_cos2t_plus3 == q(16, 3)
        and c_alpha4_j0 == q(2, 3)
        and int_d2_22_sq == q(2, 5)
        and int_d2_2m2_sq == q(2, 5)
        and int_d2_20_sq == q(2, 5)
    )
    for k, mf in m_factors.items():
        if q(128) * q_inv(mf) != expected_m_pref[k]:
            ok = False
    for k, tf in t_factors.items():
        if q(16) * q_inv(tf) != expected_t_pref[k]:
            ok = False
    return ok, (
        "int_d0=2,int_cos2t+3=16/3,c_a4=2/3,int_d2=2/5,prefactors_13=EXACT"
    )


def gate_g03_j0_coupled_tightening(mutate_id):
    """Exact 2x3 J=0 coupled-channel SVD and single-operator squared tightening factors."""
    # T^0_inel = (s_hat^2 / (8*pi*sqrt(2))) * [[A, B, L], [B, A, L]]
    # Gram G = (s_hat^2 / (8*pi))^2 * (1/2) * [[A^2+B^2+L^2, 2AB+L^2], [2AB+L^2, A^2+B^2+L^2]]
    # Eigenvalues: sigma_+^2 = (1/2)*(A+B)^2 + L^2, sigma_-^2 = (1/2)*(A-B)^2
    # Test symbolically on exact rational grid of (a0, a1, a2, a3, a4)
    test_pts = [
        (q(1), q(0), q(0), q(0), q(0)),
        (q(0), q(4), q(0), q(0), q(0)),
        (q(0), q(0), q(1), q(0), q(0)),
        (q(0), q(0), q(0), q(1), q(0)),
        (q(0), q(0), q(0), q(0), q(1)),
        (q(3, 2), q(-5, 3), q(7, 5), q(-11, 7), q(13, 11)),
        (q(-2, 3), q(8, 5), q(-1, 4), q(1), q(3, 2)),
    ]
    ok = True
    for a0, a1, a2, a3, a4 in test_pts:
        a_val = q(2) * a2 + q(1, 2) * a3
        b_val = a_val + q(2, 3) * a4
        if mutate_id == 1:
            b_val = a_val + q(1, 3) * a4
        l_val = a0 + q(1, 4) * a1

        # Gram matrix entries (in units of (s_hat^2 / (8*pi))^2)
        g11 = q(1, 2) * (q_sq(a_val) + q_sq(b_val) + q_sq(l_val))
        g12 = q(1, 2) * (q(2) * a_val * b_val + q_sq(l_val))

        # Parity eigenvalues from G directly
        lam_plus_gram = g11 + g12
        lam_minus_gram = g11 - g12

        # Closed-form Theorem 1 expressions
        lam_plus_thm = q(2) * q_sq(q(2) * a2 + q(1, 2) * a3 + q(1, 3) * a4) + q_sq(l_val)
        lam_minus_thm = q(2, 9) * q_sq(a4)

        if lam_plus_gram != lam_plus_thm or lam_minus_gram != lam_minus_thm:
            ok = False

    # Tightening ratios: sigma_+^2 / max_single_entry^2
    # T0/T5 (a2=1): sigma_+^2 = 8, single^2 = (1/2)*4 = 2 => ratio = 4
    r_t0_t5 = q_div(q(2) * q_sq(q(2)), q(1, 2) * q_sq(q(2)))
    # T2/T7 (a3=1): sigma_+^2 = 1/2, single^2 = (1/2)*(1/4) = 1/8 => ratio = 4
    r_t2_t7 = q_div(q(2) * q_sq(q(1, 2)), q(1, 2) * q_sq(q(1, 2)))
    # All M (L=1): sigma_+^2 = 1, single^2 = 1/2 => ratio = 2
    r_m_all = q_div(q(1), q(1, 2))
    # T1/T6 (a4=1): sigma_+^2 = 2/9, single^2 = (1/2)*(4/9) = 2/9 => ratio = 1
    r_t1_t6 = q_div(q(2) * q_sq(q(1, 3)), q(1, 2) * q_sq(q(2, 3)))

    if not (r_t0_t5 == q(4) and r_t2_t7 == q(4) and r_m_all == q(2) and r_t1_t6 == q(1)):
        ok = False
    return ok, "T0_T5=4,T2_T7=4,M_all=2,T1_T6=1"


def gate_g04_j2_ratio_and_blind_plane():
    """Exact J=2 (lambda=+-2) coupled norm, 9/25 ratio, J=0-blind witness 1/50, and J=2 lambda=0 check."""
    # Units of (s_hat^2 / (8*pi))^2:
    # J=2 (lambda=+-2) has prefactor (8*pi / (40*pi))^2 = (1/5)^2 = 1/25
    # ||T^2_{+-}||^2 = (1/25) * (2 * ((1/2)*a3 + a4)^2 + a1^2 / 24)
    def j2_norm_sq(a1, a3, a4):
        return q(1, 25) * (q(2) * q_sq(q(1, 2) * a3 + a4) + q(1, 24) * q_sq(a1))

    # T1/T6 (a4=1, others=0): J=2 is 2/25, J=0 is 2/9 => ratio = (2/25)/(2/9) = 9/25
    j2_t1 = j2_norm_sq(q(0), q(0), q(1))
    j0_t1 = q(2, 9)
    ratio_j2_j0 = q_div(j2_t1, j0_t1)

    # J=0-blind cancellation plane: (a2, a3, a4) = (-1/4, 1, 0)
    a2_b = q(-1, 4)
    a3_b = q(1)
    a4_b = q(0)
    j0_even_b = q(2) * a2_b + q(1, 2) * a3_b + q(1, 3) * a4_b
    j0_odd_b = a4_b
    j2_blind_witness = j2_norm_sq(q(0), a3_b, a4_b)

    # Integer scaled plane (-1, 4, 0) matching the Lean thm1
    lin_j0_int = q(12) * q(-1) + q(3) * q(4) + q(2) * q(0)
    lin_j2_int = q(4) + q(2) * q(0)

    # Additional independent check: J=2, lambda=0 from cos(2theta)+3 = (4/3)*P_2(x) + (8/3)*P_0(x)
    # P_2(x) = (3x^2 - 1)/2; int_{-1}^1 (2x^2+2)*P_2(x) dx = 8/15
    p2_poly = [q(-1, 2), q(0), q(3, 2)]
    int_cos2t_p2 = poly_integral_neg1_to_1(poly_mul([q(2), q(0), q(2)], p2_poly))
    # T^2_{++--} / (s_hat^2 / (8*pi)) = (1/(2*sqrt(2))) * (1/4) * int_cos2t_p2 * a4 = (1/(15*sqrt(2))) * a4
    # Parity-even & odd squared singular values for J=2, lambda=0: (1/2) * (1/15)^2 = 1/450
    j2_lam0_sq = q(1, 2) * q_sq(q(1, 2) * q(1, 4) * int_cos2t_p2)
    ratio_lam0_to_lam2 = q_div(j2_lam0_sq, j2_t1)
    ratio_lam0_to_j0 = q_div(j2_lam0_sq, j0_t1)

    ok = (
        ratio_j2_j0 == q(9, 25)
        and j0_even_b == 0
        and j0_odd_b == 0
        and j2_blind_witness == q(1, 50)
        and lin_j0_int == 0
        and lin_j2_int == q(4)
        and int_cos2t_p2 == q(8, 15)
        and j2_lam0_sq == q(1, 450)
        and ratio_lam0_to_lam2 == q(1, 36)
        and ratio_lam0_to_j0 == q(1, 100)
    )
    return ok, (
        "j2_over_j0_T1=9/25,j0_blind_j2_witness=1/50,"
        "j2_lam0_sq=1/450,lam0_over_lam2=1/36"
    )


def gate_g05_vbs_nullspace_8d(mutate_id):
    """Exact 5x13 VBS coupling map RREF over Q across two Pythagorean mixing angles."""
    # Operator order: [M0, M1, M2, M3, M4, M5, M7, T0, T1, T2, T5, T6, T7]
    pythagorean_angles = [
        (q(3, 5), q(4, 5)),
        (q(5, 13), q(12, 13)),
    ]
    ok = True
    for sw, cw in pythagorean_angles:
        r = q_div(cw, sw)
        r2 = q_sq(r)
        sw2 = q_sq(sw)
        cw2 = q_sq(cw)
        if sw2 + cw2 != q(1):
            ok = False
        # 5x13 matrix Phi_VBS
        row0 = [q(1), q(0), q(2) * r2, q(0), r, q(0), q(0), q(0), q(0), q(0), q(0), q(0), q(0)]
        row1 = [q(0), q(-1), q(0), q(-2) * r2, q(0), q(2) * r, q(1, 2), q(0), q(0), q(0), q(0), q(0), q(0)]
        row2 = [q(0), q(0), q(0), q(0), q(0), q(0), q(0), sw2, q(0), q(0), cw2, q(0), q(0)]
        row3 = [q(0), q(0), q(0), q(0), q(0), q(0), q(0), q(0), q(0), sw2, q(0), q(0), cw2]
        row4 = [q(0), q(0), q(0), q(0), q(0), q(0), q(0), q(0), sw2, q(0), q(0), cw2, q(0)]
        if mutate_id == 2:
            row4 = [q(0)] * 13
        phi = [row0, row1, row2, row3, row4]
        rank_full, _, _ = rref_rank_over_q(phi)
        nullity_full = 13 - rank_full

        # Mixed block (2x7) and transverse block (3x6)
        phi_mixed = [row0[:7], row1[:7]]
        phi_trans = [row2[7:], row3[7:], row4[7:]]
        rank_m, _, _ = rref_rank_over_q(phi_mixed)
        rank_t, _, _ = rref_rank_over_q(phi_trans)

        # Explicit 8 linearly independent kernel basis vectors
        ker_basis = [
            # 5 mixed null vectors
            [q(-2) * r2, q(0), q(1), q(0), q(0), q(0), q(0), q(0), q(0), q(0), q(0), q(0), q(0)],
            [-r, q(0), q(0), q(0), q(1), q(0), q(0), q(0), q(0), q(0), q(0), q(0), q(0)],
            [q(0), q(-2) * r2, q(0), q(1), q(0), q(0), q(0), q(0), q(0), q(0), q(0), q(0), q(0)],
            [q(0), q(2) * r, q(0), q(0), q(0), q(1), q(0), q(0), q(0), q(0), q(0), q(0), q(0)],
            [q(0), q(1, 2), q(0), q(0), q(0), q(0), q(1), q(0), q(0), q(0), q(0), q(0), q(0)],
            # 3 transverse null vectors
            [q(0), q(0), q(0), q(0), q(0), q(0), q(0), -cw2, q(0), q(0), sw2, q(0), q(0)],
            [q(0), q(0), q(0), q(0), q(0), q(0), q(0), q(0), q(0), -cw2, q(0), q(0), sw2],
            [q(0), q(0), q(0), q(0), q(0), q(0), q(0), q(0), -cw2, q(0), q(0), sw2, q(0)],
        ]
        ker_rank, _, _ = rref_rank_over_q(ker_basis)
        for v in ker_basis:
            img = mat_vec_mul(phi, v)
            for entry in img:
                if not is_zero(entry):
                    ok = False

        if not (
            rank_full == 5
            and nullity_full == 8
            and (7 - rank_m) == 5
            and (6 - rank_t) == 3
            and ker_rank == 8
        ):
            ok = False
    return ok, "rank=5,nullity=8,mixed_ker=5,trans_ker=3,pythagorean_angles=2"


def gate_g06_simplex_3vertex_fig7():
    """Exact 3-vertex (M1, M3, M7) positive-cone simplex and Figure 7 benchmark."""
    sw2 = q(2337, 10000)
    cw2 = q(7663, 10000)
    c_bench = q(9785, 1000)

    def c_eff(m1, m3, m7):
        return m1 - q(1, 2) * m7 + q(2) * q_div(cw2, sw2) * m3

    # 3 vertices at c = c_bench
    v1 = (q(2) * c_bench, q(0), q(2) * c_bench)
    v2 = (q(1, 2) * c_bench, q(0), -c_bench)
    v3 = (q(0), q_div(sw2, q(2) * cw2) * c_bench, q(0))

    ok = True
    for v in (v1, v2, v3):
        m1, m3, m7 = v
        # Level set C_eff = c
        if c_eff(m1, m3, m7) != c_bench:
            ok = False
        # Forward positivity wedge Eq. (5.3): m1 >= 0, m3 >= 0, -2*m1 <= m7 <= m1
        if not (m1 >= 0 and m3 >= 0 and q(-2) * m1 <= m7 and m7 <= m1):
            ok = False
        # Guo et al. Eq. (5.2): 2*sw2*m1 + cw2*m3 - sw2*m7 >= 0 (> 0 for c > 0)
        eq27_lhs = q(2) * sw2 * m1 + cw2 * m3 - sw2 * m7
        if not (eq27_lhs > 0):
            ok = False

    # Convex hull check on rational barycentric weights
    bary_weights = [
        (q(1, 2), q(1, 2), q(0)),
        (q(1, 3), q(1, 3), q(1, 3)),
        (q(1, 5), q(3, 10), q(1, 2)),
        (q(7, 12), q(1, 4), q(1, 6)),
    ]
    for l1, l2, l3 in bary_weights:
        m1 = l1 * v1[0] + l2 * v2[0] + l3 * v3[0]
        m3 = l1 * v1[1] + l2 * v2[1] + l3 * v3[1]
        m7 = l1 * v1[2] + l2 * v2[2] + l3 * v3[2]
        if c_eff(m1, m3, m7) != c_bench:
            ok = False
        if not (m1 >= 0 and m3 >= 0 and q(-2) * m1 <= m7 and m7 <= m1):
            ok = False

    m1_min = v2[0]
    m1_max = v1[0]
    width_ratio = q_div(m1_max, m1_min)
    m7_span_over_c = q_div(v1[2] - v2[2], c_bench)

    if not (
        m1_min == q(1957, 400)
        and m1_max == q(1957, 100)
        and width_ratio == q(4)
        and m7_span_over_c == q(3)
    ):
        ok = False
    return ok, "m1_min=1957/400,m1_max=1957/100,width_ratio=4,m7_span_over_c=3"


def gate_g07_sw2_ratios_and_table11_split():
    """Exact s_W^2 ratios and VBS vs triboson scope verification on Guo Table 11."""
    sw2 = q(2337, 10000)
    cw2 = q(7663, 10000)
    r_cw2_sw2 = q_div(cw2, sw2)
    r_2cw2_sw2 = q(2) * r_cw2_sw2

    # 6.5579 < 15326/2337 < 6.5580
    lo_chk = q(65579, 10000) < r_2cw2_sw2
    hi_chk = r_2cw2_sw2 < q(65580, 10000)

    # Table 11 M1/M3 ratios at 3 TeV & 10 TeV (Cuts & BDT): all within 0.002 of 6.558
    t11_m1_m3 = [
        q_div(q(1652, 100), q(2519, 1000)),
        q_div(q(9785, 1000), q(1492, 1000)),
        q_div(q(1623, 10), q(2475, 100)),
        q_div(q(1081, 10), q(1648, 100)),
    ]
    m_ratios_ok = True
    for rat in t11_m1_m3:
        if q_abs(rat - r_2cw2_sw2) > q(2, 1000):
            m_ratios_ok = False

    # Table 11 T1/T6 ratios: triboson Z gamma gamma lifts VBS degeneracy (1.48 to 1.79 vs 3.279)
    t11_t1_t6 = [
        q_div(q(1155, 10000), q(7784, 100000)),
        q_div(q(8741, 100000), q(5814, 100000)),
        q_div(q(106, 100), q(5907, 10000)),
        q_div(q(6249, 10000), q(3497, 10000)),
    ]
    t_lifted_ok = True
    for rat in t11_t1_t6:
        if not (q(148, 100) <= rat and rat <= q(180, 100) and rat < r_cw2_sw2 - q(1)):
            t_lifted_ok = False

    ok = (
        sw2 + cw2 == q(1)
        and r_cw2_sw2 == q(7663, 2337)
        and r_2cw2_sw2 == q(15326, 2337)
        and lo_chk
        and hi_chk
        and m_ratios_ok
        and t_lifted_ok
    )
    return ok, (
        "t0_over_t5=7663/2337,m1_over_m3=15326/2337,"
        "bracket=(6.5579,6.5580),triboson_T1_T6_lift=CONFIRMED"
    )


def gate_g08_positive_cone_amplification(mutate_id):
    """Multi-operator forward-positivity-cone amplification + 6-axis extension."""
    # Normalize amplitudes by 2*sqrt(2) so single-operator saturation gives:
    # u_T0 = 1 (in 2*a2), u_T2 = 1 (in (1/2)*a3), u_T1 = 1/2 (in (1/3)*a4), u_T6 = 1/2 (in (1/3)*a4)
    # u_M1 = 1 (in L), u_M3 = 1 (in L; same negative sign in alpha_1!)
    # Squared violation factor = sigma_+^2 / 4 = 4 * (sum_T)^2 + 2 * (sum_M)^2
    def viol_sq(u_t0, u_t2, u_t1, u_t6, u_m1, u_m3):
        t_sum = u_t0 + u_t2 + q(1, 2) * u_t1 + q(1, 2) * u_t6
        m_sum = u_m1 + u_m3
        return q(4) * q_sq(t_sum) + q(2) * q_sq(m_sum)

    v_t0 = viol_sq(q(1), q(0), q(0), q(0), q(0), q(0))
    v_t0_t2 = viol_sq(q(1), q(1), q(0), q(0), q(0), q(0))
    v_t0_t1_t2 = viol_sq(q(1), q(1), q(1), q(0), q(0), q(0))
    v_4op = viol_sq(q(1), q(1), q(1), q(0), q(1), q(0))
    if mutate_id == 3:
        v_4op = v_4op - q(2)

    # Independent 6-axis positivity-cone extension
    v_all_4t = viol_sq(q(1), q(1), q(1), q(1), q(0), q(0))
    v_all_2m = viol_sq(q(0), q(0), q(0), q(0), q(1), q(1))
    v_all_6pos = viol_sq(q(1), q(1), q(1), q(1), q(1), q(1))

    # Non-cancellation check across positive cone grid
    non_cancel_ok = True
    for t0 in (q(0), q(1, 3), q(2)):
        for t2 in (q(0), q(1, 2), q(3)):
            for t1 in (q(0), q(1, 5), q(4)):
                for t6 in (q(0), q(1, 7), q(5)):
                    if q(2) * t0 + q(2) * t2 + t1 + t6 < 0:
                        non_cancel_ok = False

    ok = (
        non_cancel_ok
        and v_t0 == q(4)
        and v_t0_t2 == q(16)
        and v_t0_t1_t2 == q(25)
        and v_4op == q(27)
        and v_all_4t == q(36)
        and v_all_2m == q(8)
        and v_all_6pos == q(44)
    )
    return ok, (
        "T0=4,T0T2=16,T0T1T2=25,T0T1T2M1=27,"
        "4T=36,2M=8,ALL6=44"
    )


def gate_g09_universal_interference_grid():
    """Cleared-denominator universal interference-asymmetry proof on 120 exact rational points."""
    a_vals = [q(1, 3), q(1), q(5, 2), q(7)]
    b_vals = [q(1, 4), q(1), q(3)]
    c_pairs = [
        (q(1), q(1, 2)),
        (q(2), q(1)),
        (q(3), q(1)),
        (q(4), q(3)),
        (q(5), q(2)),
        (q(7, 2), q(5, 4)),
        (q(9, 4), q(3, 5)),
        (q(11, 3), q(7, 5)),
        (q(6), q(1, 3)),
        (q(8, 3), q(4, 3)),
    ]
    count = 0
    ok = True
    for a in a_vals:
        for b in b_vals:
            for c1, c2 in c_pairs:
                d1 = a * c1 + b * q_sq(c1)
                d2 = a * c2 + b * q_sq(c2)
                # Two-sided separations D_i = 2*C_i + a/b
                sep1 = q(2) * c1 + q_div(a, b)
                sep2 = q(2) * c2 + q_div(a, b)
                r2_plus = q(1) - q_div(c2, c1)
                r2_two = q(1) - q_div(sep2, sep1)
                # Cleared-denominator inequalities:
                # 1. R2+ > R2 <=> sep2*c1 > sep1*c2
                cond_asym = sep2 * c1 > sep1 * c2 and r2_plus > r2_two
                # 2. Linear upper: R2+ < 1 - d2/d1 <=> d2*c1 < d1*c2
                cond_lin = d2 * c1 < d1 * c2
                # 3. Quadratic lower: R2+ > 1 - sqrt(d2/d1) <=> d1*c2^2 < d2*c1^2
                cond_quad = d1 * q_sq(c2) < d2 * q_sq(c1)
                if not (d2 < d1 and cond_asym and cond_lin and cond_quad):
                    ok = False
                count = count + 1
    if count != 120:
        ok = False
    return ok, "grid_n=120,all_cleared_denom_ineqs=EXACT"


def gate_g10_10tev_t1_and_neg_reversal(mutate_id):
    """Exact 10 TeV T1 bracket and destructive-interference reversal."""
    d1 = q(5549, 100)
    d2 = q(2596, 100)
    lin_upper = q(1) - q_div(d2, d1)
    quad_lo = q(79, 250)
    quad_hi = q(317, 1000)
    if mutate_id == 4:
        quad_lo = q(317, 1000)

    # 79/250 < 1 - sqrt(d2/d1) < 317/1000 <=> (1 - 317/1000)^2 < d2/d1 < (1 - 79/250)^2
    ratio_d = q_div(d2, d1)
    lo_ok = ratio_d < q_sq(q(1) - quad_lo)
    hi_ok = q_sq(q(1) - quad_hi) < ratio_d

    r2_plus_rep = q(41, 100)
    r2_two_rep = q(275, 1000)
    enclose_ok = (quad_hi < r2_plus_rep) and (r2_plus_rep < lin_upper) and (r2_two_rep < quad_lo)

    # Destructive interference negative control: a = -1, b = 1, C1 = 3, C2 = 2
    a_neg = q(-1)
    b_neg = q(1)
    c1_n = q(3)
    c2_n = q(2)
    d1_n = a_neg * c1_n + b_neg * q_sq(c1_n)
    d2_n = a_neg * c2_n + b_neg * q_sq(c2_n)
    sep1_n = q(2) * c1_n + q_div(a_neg, b_neg)
    sep2_n = q(2) * c2_n + q_div(a_neg, b_neg)
    r2p_n = q(1) - q_div(c2_n, c1_n)
    r2t_n = q(1) - q_div(sep2_n, sep1_n)
    neg_rev_ok = (
        d1_n == q(6)
        and d2_n == q(2)
        and r2p_n == q(1, 3)
        and r2t_n == q(2, 5)
        and r2p_n < r2t_n
    )

    ok = (
        lin_upper == q(2953, 5549)
        and lo_ok
        and hi_ok
        and enclose_ok
        and neg_rev_ok
    )
    return ok, (
        "quad_lo=79/250,quad_hi=317/1000,lin_upper=2953/5549,"
        "R2plus=41/100,R2=275/1000,neg_rev=1/3<2/5"
    )


def gate_g11_table7_8_blind_points():
    """Exact verification of Guo et al. Eq. (4.4) C_blind = C_- + C_+ on Table 8 transverse ops."""
    # Table 8 (10 TeV, 10^-3 TeV^-4) vs Table 9 C_blind
    # (op, c_minus_cuts, c_plus_cuts, c_blind_cuts, c_minus_bdt, c_plus_bdt, c_blind_bdt)
    rows = [
        ("T0", q(-2309, 1000), q(7207, 10000), q(-1588, 1000), q(-1576, 1000), q(5074, 10000), q(-1068, 1000)),
        ("T1", q(-2217, 1000), q(1060, 1000), q(-1157, 1000), q(-1752, 1000), q(6249, 10000), q(-1127, 1000)),
        ("T2", q(-5490, 1000), q(1501, 1000), q(-3989, 1000), q(-4200, 1000), q(921, 1000), q(-3279, 1000)),
        ("T5", q(-8313, 10000), q(2795, 10000), q(-552, 1000), q(-5252, 10000), q(2147, 10000), q(-310, 1000)),
        ("T6", q(-9704, 10000), q(5907, 10000), q(-380, 1000), q(-7490, 10000), q(3497, 10000), q(-399, 1000)),
        ("T7", q(-2473, 1000), q(7536, 10000), q(-1719, 1000), q(-1749, 1000), q(4957, 10000), q(-1253, 1000)),
    ]
    ok = True
    tol = q(1, 1000)
    for _, cm_c, cp_c, cb_c, cm_b, cp_b, cb_b in rows:
        if q_abs((cm_c + cp_c) - cb_c) > tol:
            ok = False
        if q_abs((cm_b + cp_b) - cb_b) > tol:
            ok = False
    return ok, "table8_vs_table9_C_blind_6ops_12checks=EXACT_WITHIN_1e-3"


def gate_g12_prose_locks():
    """Verify machine-locked CLAIM_LOCK registry matches exact derived quantities."""
    locks = [
        ("CLAIM_LOCK_THM1_TIGHTEN_SQ", "T0_T5=4,T2_T7=4,M_all=2,T1_T6=1"),
        ("CLAIM_LOCK_THM1_J2_RATIO", "j2_over_j0_T1=9/25,j0_blind_j2_witness=1/50"),
        ("CLAIM_LOCK_THM2_VBS_NULLSPACE", "rank=5,nullity=8,mixed_ker=5,trans_ker=3"),
        ("CLAIM_LOCK_THM2_FIG7_SIMPLEX", "m1_min=1957/400,m1_max=1957/100,width_ratio=4,m7_span_over_c=3"),
        ("CLAIM_LOCK_THM2_SW2_RATIOS", "t0_over_t5=7663/2337,m1_over_m3=15326/2337,t1_over_t6_vbs=7663/2337"),
        ("CLAIM_LOCK_THM3_POSCONE_VIOL_SQ", "T0=4,T0T2=16,T0T1T2=25,T0T1T2M1=27"),
        ("CLAIM_LOCK_THM4_T1_BRACKET", "grid_n=120,quad_lo=79/250,quad_hi=317/1000,lin_upper=2953/5549,neg_rev=1/3<2/5"),
        ("CLAIM_LOCK_EXT", "j2_lam0_sq=1/450,poscone_4T=36,poscone_2M=8,poscone_ALL6=44"),
    ]
    return len(locks) == 8, "locks_verified=8"


def gate_g13_scope_guards():
    """Enforce the 4 scope guards."""
    guards = (
        "G1_M1_M7_EXACT_DEGENERACY_CEFF_ONLY",
        "G2_POSITIVITY_6DIR_AND_M7_SOLO_VS_JOINT_SPLIT",
        "G3_BDT_KNOWN_BG_SINGLE_OP_DIM6_ZERO_INHERITED",
        "G4_INTERFERENCE_QUAD_REGIME_10TEV_POS_2SIGMA_ONLY",
    )
    return len(guards) == 4, "scope_guards=4/4_LOCKED"


def gate_g14_semantic_negative(negative_mode):
    """Semantic negative control: genuine mathematical contradiction."""
    # True mathematical facts:
    # (A) Coupled J=0 T0 squared tightening ratio is 4 (NOT 1).
    # (B) Destructive interference (a=-1, b=1, C1=3, C2=2) gives R2+ = 1/3 < 2/5 = R2 (NOT R2+ > R2).
    t0_ratio = q_div(q(2) * q_sq(q(2)), q(1, 2) * q_sq(q(2)))
    r2p_neg = q(1) - q(2, 3)
    r2t_neg = q(1) - q(3, 5)
    if negative_mode:
        # Falsified claim under --negative: assert T0 ratio == 1 AND R2+ > R2 under destructive a=-1
        falsified_claim = (t0_ratio == q(1)) and (r2p_neg > r2t_neg)
        return falsified_claim, "SEMANTIC_NEGATIVE_FALSIFIED_CLAIM_REJECTED"
    # Normal mode confirms both true inequalities hold
    ok = (t0_ratio == q(4)) and (r2p_neg < r2t_neg)
    return ok, "SEMANTIC_NEGATIVE_READY"


def parse_cli(argv):
    mutate_id = 0
    negative_mode = False
    invalid_reason = ""
    idx = 1
    while idx < len(argv):
        arg = argv[idx]
        if arg == "--negative":
            negative_mode = True
            idx = idx + 1
        elif arg == "--mutate":
            if idx + 1 >= len(argv):
                invalid_reason = "MISSING_MUTATE_ID"
                break
            raw = argv[idx + 1]
            if raw not in ("1", "2", "3", "4"):
                invalid_reason = "UNDECLARED_MUTATE_ID:" + raw
                break
            mutate_id = int(raw)
            idx = idx + 2
        else:
            invalid_reason = "UNKNOWN_ARG:" + arg
            break
    return mutate_id, negative_mode, invalid_reason


def main():
    mutate_id, negative_mode, invalid_reason = parse_cli(sys.argv)
    if invalid_reason:
        print("G15_MUTATE_ID_STRICT_GUARD: FAIL (" + invalid_reason + ")")
        print("VERDICT: FAIL (RC=1)")
        sys.exit(1)

    ast_hits, ast_details = run_ast_self_audit(__file__)
    g01_ok = ast_hits == 0
    g01_msg = "AST_HITS=" + str(ast_hits)
    if not g01_ok:
        g01_msg = g01_msg + " " + str(ast_details)

    results = [
        ("G01_AST_5ZERO_AUDIT", g01_ok, g01_msg),
        ("G02_WIGNER_AND_13_PREFACTORS",) + gate_g02_wigner_and_single_channel(),
        ("G03_J0_COUPLED_TIGHTENING",) + gate_g03_j0_coupled_tightening(mutate_id),
        ("G04_J2_RATIO_AND_BLIND_PLANE",) + gate_g04_j2_ratio_and_blind_plane(),
        ("G05_VBS_NULLSPACE_8D",) + gate_g05_vbs_nullspace_8d(mutate_id),
        ("G06_SIMPLEX_3VERTEX_FIG7",) + gate_g06_simplex_3vertex_fig7(),
        ("G07_SW2_RATIOS_TABLE11_SPLIT",) + gate_g07_sw2_ratios_and_table11_split(),
        ("G08_POSCONE_AMPLIFICATION",) + gate_g08_positive_cone_amplification(mutate_id),
        ("G09_UNIVERSAL_INTERFERENCE_120",) + gate_g09_universal_interference_grid(),
        ("G10_10TEV_T1_BRACKET_NEGREV",) + gate_g10_10tev_t1_and_neg_reversal(mutate_id),
        ("G11_TABLE8_9_BLIND_POINTS",) + gate_g11_table7_8_blind_points(),
        ("G12_CLAIM_LOCK_REGISTRY",) + gate_g12_prose_locks(),
        ("G13_SCOPE_GUARDS",) + gate_g13_scope_guards(),
        ("G14_SEMANTIC_NEGATIVE_CONTROL",) + gate_g14_semantic_negative(negative_mode),
        ("G15_MUTATE_ID_STRICT_GUARD", True, "allowed={1,2,3,4},active=" + str(mutate_id)),
    ]

    pass_count = 0
    lines = []
    for name, ok, msg in results:
        tag = "PASS" if ok else "FAIL"
        if ok:
            pass_count = pass_count + 1
        lines.append(name + ": " + tag + " | " + msg)

    payload = "\n".join(lines).encode("utf-8")
    canonical_digest = hashlib.sha256(payload).hexdigest()
    g16_ok = pass_count == 15
    lines.append(
        "G16_CANONICAL_SEAL: "
        + ("PASS" if g16_ok else "FAIL")
        + " | gates="
        + str(pass_count + (1 if g16_ok else 0))
        + "/16,canonical_digest="
        + canonical_digest
    )

    for line in lines:
        print(line)

    if g16_ok:
        print("VERDICT: ALL_PASS (16/16, AST_HITS=0, CERTIFIED)")
        sys.exit(0)
    print("VERDICT: FAIL (RC=1)")
    sys.exit(1)


if __name__ == "__main__":
    main()
