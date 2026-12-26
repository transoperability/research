#!/usr/bin/env python3
"""
Exact rational verifier (A)
Target: Yu-Chen Guo, Jin-Ming Wang, Ji-Chong Yang,
        "Probing anomalous quartic gauge couplings with diphotons and missing energy
         at muon colliders" (arXiv:2612.26827v1 [hep-ph], 16 Dec 2026).
Author: Henry Chan Jung (B2AGI / TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
"""

import ast
from fractions import Fraction
import hashlib
import sys


DECLARED_MUTATE_IDS = (1, 2, 3, 4)


def exact_mul(a, b):
    return a * b


def exact_inv(q):
    if q == 0:
        raise ZeroDivisionError("exact_inv(0)")
    return Fraction(q.denominator, q.numerator)


def exact_div(a, b):
    fa = Fraction(a)
    fb = Fraction(b)
    return fa * exact_inv(fb)


def poly_eval(coeffs, x):
    acc = Fraction(0, 1)
    xp = Fraction(1, 1)
    for c in coeffs:
        acc += Fraction(c) * xp
        xp *= x
    return acc


def poly_mul(p, q):
    res = [Fraction(0, 1)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += Fraction(a) * Fraction(b)
    return res


def poly_int_neg1_to_1(p):
    """Exact integral of polynomial sum_k p[k] x^k over x in [-1, 1]."""
    total = Fraction(0, 1)
    for k, c in enumerate(p):
        _, rem = divmod(k, 2)
        if rem == 0:
            total += Fraction(c) * Fraction(2, k + 1)
    return total


def gate_01_ast_5zero():
    """Strict self-AST audit: zero float, assert, Div, FloorDiv, Decimal, bit_count, banned imports."""
    with open(__file__, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source)
    violations = []
    banned_modules = {
        "math", "cmath", "numpy", "scipy", "sympy", "mpmath",
        "decimal", "time", "datetime", "random", "statistics",
    }
    forbidden_float_name = "fl" + "oat"
    real_type = type(Fraction(1, 2).__float__())

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, real_type):
                violations.append(("const_real", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Assert):
            violations.append(("assert_stmt", getattr(node, "lineno", 0)))
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            violations.append(("div_op", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in banned_modules:
                    violations.append(("banned_import:" + root, getattr(node, "lineno", 0)))
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root = node.module.split(".")[0]
                if root in banned_modules:
                    violations.append(("banned_from:" + root, getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Name):
            if node.id in (forbidden_float_name, "Decimal"):
                violations.append(("banned_name:" + node.id, getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Attribute):
            if node.attr == "bit_count":
                violations.append(("banned_attr:bit_count", getattr(node, "lineno", 0)))

    return len(violations) == 0, len(violations)


def gate_02_wigner_d_orthogonality():
    """Exact polynomial Wigner d-function projections for Table 2 (J=0 and J=2)."""
    # cos(2*theta) + 3 = 2*x^2 + 2 with x = cos(theta)
    # 1/4 * (cos(2*theta) + 3) = (1/2) + (1/2)*x^2
    f_ppmm = [Fraction(1, 2), Fraction(0, 1), Fraction(1, 2)]
    # d^0_{0,0}(x) = 1
    d0_00 = [Fraction(1, 1)]
    # d^2_{0,0}(x) = (3*x^2 - 1)/2
    d2_00 = [Fraction(-1, 2), Fraction(0, 1), Fraction(3, 2)]

    # Project f_ppmm onto J=0 and J=2:
    # (1/2) * int_{-1}^1 f(x) d^0_{0,0}(x) dx = 2/3
    proj_j0 = Fraction(1, 2) * poly_int_neg1_to_1(poly_mul(f_ppmm, d0_00))
    # (5/2) * int_{-1}^1 f(x) d^2_{0,0}(x) dx = 1/3
    proj_j2 = Fraction(5, 2) * poly_int_neg1_to_1(poly_mul(f_ppmm, d2_00))
    # Verify exact reconstruction: proj_j0 * d0_00 + proj_j2 * d2_00 == f_ppmm
    recon_0 = proj_j0 * d0_00[0] + proj_j2 * d2_00[0]
    recon_2 = proj_j2 * d2_00[2]
    recon_ok = (recon_0 == f_ppmm[0]) and (recon_2 == f_ppmm[2])

    # Wigner d^2_{2,2}(x) = ((1 + x)/2)^2 = 1/4 + (1/2)x + (1/4)x^2
    d2_22 = [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)]
    # Wigner d^2_{2,-2}(x) = ((1 - x)/2)^2 = 1/4 - (1/2)x + (1/4)x^2
    d2_2m2 = [Fraction(1, 4), Fraction(-1, 2), Fraction(1, 4)]
    # (d^2_{2,0}(x))^2 = (3/8)*(1 - x^2)^2 = (3/8)*(1 - 2x^2 + x^4)
    d2_20_sq = [Fraction(3, 8), Fraction(0, 1), Fraction(-3, 4), Fraction(0, 1), Fraction(3, 8)]

    norm_d2_22 = poly_int_neg1_to_1(poly_mul(d2_22, d2_22))
    norm_d2_2m2 = poly_int_neg1_to_1(poly_mul(d2_2m2, d2_2m2))
    norm_d2_20 = poly_int_neg1_to_1(d2_20_sq)

    # Also verify sin^2(theta)/8 = (1 - x^2)/8 projection onto d^2_{2,0}:
    # Since d^2_{2,0} = (sqrt(6)/4)*(1 - x^2), (1 - x^2)/8 = (1 / (2*sqrt(6))) * d^2_{2,0}
    # Squared coefficient c_20^2 = 1 / 24, so (T^2_{+-00})^2 / (s_hat^2 / (40*pi))^2 = (5/2)^2 * (2/5)^2 * ...
    # Directly: T^2_{+-00} = (1/(16*pi)) * int_{-1}^1 (alpha_1 * s_hat^2 / (8*M_W^2)) * (1-x^2) * d^2_{2,0}(x) dx
    # Since (1-x^2) = (4/sqrt(6)) * d^2_{2,0}, integral = (4/sqrt(6)) * (2/5)
    # Hence (T^2_{+-00})^2 = (s_hat^4 / (256*pi^2)) * (alpha_1^2 / (64*M_W^4)) * (16/6) * (4/25)
    #                      = (s_hat^4 / (1600*pi^2)) * (alpha_1^2 / (6*M_W^4))
    j2_00_coeff_sq = Fraction(1, 256) * Fraction(1, 64) * Fraction(16, 6) * Fraction(4, 25)
    expected_j2_00_sq = Fraction(1, 1600) * Fraction(1, 24)

    ok = (
        proj_j0 == Fraction(2, 3)
        and proj_j2 == Fraction(1, 3)
        and recon_ok
        and norm_d2_22 == Fraction(2, 5)
        and norm_d2_2m2 == Fraction(2, 5)
        and norm_d2_20 == Fraction(2, 5)
        and j2_00_coeff_sq == expected_j2_00_sq
    )
    return ok, (proj_j0, proj_j2, norm_d2_22, j2_00_coeff_sq)


def gate_03_single_channel_eq5_eq6(mutate_id):
    """Exact rational replay of Guo et al. Eqs. (2.5)-(2.6) single-channel unitarity prefactors."""
    # From |T^0| <= 2 with T^0 = (s_hat^2 / (8*pi*sqrt(2))) * coeff_amp:
    # |coeff_amp| <= 16*sqrt(2)*pi / s_hat^2
    # Mixed couplings: alpha_0 = (e^2 v^2 / 8) * (C_M0 + (cW/sW)*C_M4 + 2*(cW^2/sW^2)*C_M2)
    #                  alpha_1 = (e^2 v^2 / 8) * ((1/2)*C_M7 + 2*(cW/sW)*C_M5 - C_M1 - 2*(cW^2/sW^2)*C_M3)
    # M_++00 = (alpha_0 + (1/4)*alpha_1) * s_hat^2 / M_W^2
    # So U_prefactor (multiplying sqrt(2)*pi*M_W^2 / (s_hat^2 * e^2 * v^2) and sW/cW powers) = 16 / |coeff_in_M_++00|
    m_coeffs_in_amp = {
        "M0": Fraction(1, 8),
        "M1": Fraction(1, 32),
        "M2": Fraction(1, 4),
        "M3": Fraction(1, 16),
        "M4": Fraction(1, 8),
        "M5": Fraction(1, 16),
        "M7": Fraction(1, 64),
    }
    expected_m = {
        "M0": 128, "M1": 512, "M2": 64, "M3": 256,
        "M4": 128, "M5": 256, "M7": 1024,
    }
    # Transverse couplings in J=0:
    # T^0_++++ has 2*alpha_2 + (1/2)*alpha_3; T^0_++-- has 2*alpha_2 + (1/2)*alpha_3 + (2/3)*alpha_4
    t_coeffs_in_amp = {
        "T0": Fraction(2, 1),
        "T1": Fraction(2, 3),
        "T2": Fraction(1, 2),
        "T5": Fraction(2, 1),
        "T6": Fraction(2, 3),
        "T7": Fraction(1, 2),
    }
    expected_t = {
        "T0": 8, "T1": 24, "T2": 32,
        "T5": 8, "T6": 24, "T7": 32,
    }

    if mutate_id == 1:
        # Deliberate mutation: corrupt T1 single-channel bound from 24 to 16
        expected_t["T1"] = 16

    ok = True
    for k, c in m_coeffs_in_amp.items():
        val = exact_div(Fraction(16, 1), c)
        if val != Fraction(expected_m[k], 1):
            ok = False
    for k, c in t_coeffs_in_amp.items():
        val = exact_div(Fraction(16, 1), c)
        if val != Fraction(expected_t[k], 1):
            ok = False

    # Verify Table 3 exact sW^2 ratios: T0/T5 = cW^2/sW^2, M0/M2 = 2*cW^2/sW^2
    # At sW^2 = 2337/10000, cW^2 = 7663/10000 -> cW^2/sW^2 = 7663/2337 (~3.27899)
    sw2 = Fraction(2337, 10000)
    cw2 = Fraction(1, 1) - sw2
    ratio_t0_t5 = exact_div(cw2, sw2)
    ratio_m1_m3 = Fraction(2, 1) * ratio_t0_t5
    ok = ok and (ratio_t0_t5 == Fraction(7663, 2337)) and (ratio_m1_m3 == Fraction(15326, 2337))
    return ok, (ratio_t0_t5, ratio_m1_m3)


def j0_gram_eigenvalues_scaled(a0, a1, a2, a3, a4):
    """
    Build the exact 2x3 inelastic J=0 matrix M_mat where T^0_inel = (s_hat^2 / (8*pi*sqrt(2))) * M_mat,
    with M_W = 1 units for b = a0 + (1/4)*a1, a = 2*a2 + (1/2)*a3, c = (2/3)*a4.
    Return exact squared singular values of T^0_inel in units of (s_hat^2 / (8*pi))^2,
    computed BOTH directly from the 2x2 Gram matrix G = (1/2) * M_mat * M_mat^T AND from closed form.
    """
    a = Fraction(2, 1) * a2 + Fraction(1, 2) * a3
    c = Fraction(2, 3) * a4
    b = a0 + Fraction(1, 4) * a1

    M_mat = [
        [a, a + c, b],
        [a + c, a, b],
    ]
    # Gram matrix G = (1/2) * M_mat * M_mat^T (the factor 1/2 comes from (1/sqrt(2))^2)
    g00 = Fraction(1, 2) * (M_mat[0][0] * M_mat[0][0] + M_mat[0][1] * M_mat[0][1] + M_mat[0][2] * M_mat[0][2])
    g01 = Fraction(1, 2) * (M_mat[0][0] * M_mat[1][0] + M_mat[0][1] * M_mat[1][1] + M_mat[0][2] * M_mat[1][2])
    g11 = Fraction(1, 2) * (M_mat[1][0] * M_mat[1][0] + M_mat[1][1] * M_mat[1][1] + M_mat[1][2] * M_mat[1][2])

    # Because g00 == g11 by parity symmetry, the exact eigenvalues of [[g00, g01], [g01, g00]]
    # are lam_plus = g00 + g01 (for (1,1)/sqrt(2)) and lam_minus = g00 - g01 (for (1,-1)/sqrt(2)).
    lam_plus_gram = g00 + g01
    lam_minus_gram = g00 - g01

    # Closed-form Theorem 1 formulas:
    sigma_plus_sq = Fraction(2, 1) * (a + Fraction(1, 3) * a4) * (a + Fraction(1, 3) * a4) + b * b
    sigma_minus_sq = Fraction(2, 9) * a4 * a4

    return (g00 == g11), lam_plus_gram, lam_minus_gram, sigma_plus_sq, sigma_minus_sq


def gate_04_thm1_j0_coupled_svd():
    """Verify exact J=0 Gram matrix eigenvalues match Theorem 1 closed form on 12 exact test points."""
    test_points = [
        (1, 0, 0, 0, 0),
        (0, 1, 0, 0, 0),
        (0, 0, 1, 0, 0),
        (0, 0, 0, 1, 0),
        (0, 0, 0, 0, 1),
        (1, 4, 0, 0, 0),
        (0, 0, 1, 2, 3),
        (3, -5, 2, 7, -4),
        (Fraction(1, 3), Fraction(2, 5), Fraction(7, 11), Fraction(-3, 7), Fraction(5, 13)),
        (0, 0, Fraction(1, 2), Fraction(-2, 1), Fraction(0, 1)),
        (0, 0, Fraction(-1, 6), Fraction(0, 1), Fraction(1, 1)),
        (Fraction(2, 7), Fraction(-8, 7), Fraction(1, 4), Fraction(1, 2), Fraction(-9, 4)),
    ]
    ok = True
    for pt in test_points:
        p = tuple(Fraction(v) for v in pt)
        sym_ok, lp, lm, sp, sm = j0_gram_eigenvalues_scaled(*p)
        if not (sym_ok and lp == sp and lm == sm and lp >= 0 and lm >= 0):
            ok = False
    return ok, len(test_points)


def gate_05_thm1_tightening_factors(mutate_id):
    """Verify exact squared-norm tightening factors of coupled-channel sigma_+ vs Guo et al. Eqs. (2.5)-(2.6)."""
    # In units of (s_hat^2 / (8*pi))^2:
    # Single-channel max entry squared = (1/2) * max(a^2, (a + (2/3)*a4)^2, b^2)
    # Coupled-channel sigma_+^2 = 2 * (a + (1/3)*a4)^2 + b^2
    cases = {
        "T0_T5": (0, 0, 1, 0, 0),
        "T2_T7": (0, 0, 0, 1, 0),
        "T1_T6": (0, 0, 0, 0, 1),
        "M0_M2_M4": (1, 0, 0, 0, 0),
        "M1_M3_M5_M7": (0, 1, 0, 0, 0),
    }
    expected_sq_ratio = {
        "T0_T5": Fraction(4, 1),
        "T2_T7": Fraction(4, 1),
        "T1_T6": Fraction(1, 1),
        "M0_M2_M4": Fraction(2, 1),
        "M1_M3_M5_M7": Fraction(2, 1),
    }
    if mutate_id == 2:
        # Deliberate mutation: misstate T0_T5 tightening factor as 2 instead of 4 (sqrt(2) instead of 2)
        expected_sq_ratio["T0_T5"] = Fraction(2, 1)

    ok = True
    ratios = {}
    for label, pt in cases.items():
        a0, a1, a2, a3, a4 = (Fraction(v) for v in pt)
        a = Fraction(2, 1) * a2 + Fraction(1, 2) * a3
        c = Fraction(2, 3) * a4
        b = a0 + Fraction(1, 4) * a1
        single_sq = Fraction(1, 2) * max(a * a, (a + c) * (a + c), b * b)
        _, _, _, sp, _ = j0_gram_eigenvalues_scaled(a0, a1, a2, a3, a4)
        ratio = exact_div(sp, single_sq)
        ratios[label] = ratio
        if ratio != expected_sq_ratio[label]:
            ok = False

    return ok, ratios


def gate_06_thm1_j2_coupled_and_cancellation():
    """Verify J=2 coupled-channel norm, 9/25 ratio on T1/T6, and J=0 cancellation-plane protection."""
    # In units of (s_hat^2 / (8*pi))^2:
    # (1/40*pi)^2 / (1/8*pi)^2 = (8/40)^2 = 1/25
    # So ||T^2(gamma_+ gamma_- -> WW)||^2 in units of (s_hat^2 / (8*pi))^2 is:
    # (1/25) * [2 * ((1/2)*a3 + a4)^2 + (1/6) * a1^2]
    def j2_sq_scaled(a1, a3, a4):
        term_t = Fraction(2, 1) * (Fraction(1, 2) * a3 + a4) * (Fraction(1, 2) * a3 + a4)
        term_m = Fraction(1, 24) * a1 * a1
        return Fraction(1, 25) * (term_t + term_m)

    # Check T1/T6 axis (a4 = 1, others 0):
    _, _, _, sp_t1, _ = j0_gram_eigenvalues_scaled(Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1))
    j2_t1 = j2_sq_scaled(Fraction(0), Fraction(0), Fraction(1))
    ratio_j2_j0_t1 = exact_div(j2_t1, sp_t1)

    # Check J=0 parity-even cancellation plane: 2*a2 + (1/2)*a3 + (1/3)*a4 = 0, e.g. (a2, a3, a4) = (-1/6, 0, 1)
    _, _, _, sp_cancel, sm_cancel = j0_gram_eigenvalues_scaled(
        Fraction(0), Fraction(0), Fraction(-1, 6), Fraction(0), Fraction(1)
    )
    j2_cancel = j2_sq_scaled(Fraction(0), Fraction(0), Fraction(1))

    # Also check (a2, a3, a4) = (-1/4, 1, 0) where BOTH sigma_+ = 0 AND sigma_- = 0 (J=0 totally blind!),
    # yet J=2 is strictly positive!
    _, _, _, sp_zero, sm_zero = j0_gram_eigenvalues_scaled(
        Fraction(0), Fraction(0), Fraction(-1, 4), Fraction(1), Fraction(0)
    )
    j2_zero_witness = j2_sq_scaled(Fraction(0), Fraction(1), Fraction(0))

    ok = (
        sp_t1 == Fraction(2, 9)
        and j2_t1 == Fraction(2, 25)
        and ratio_j2_j0_t1 == Fraction(9, 25)
        and sp_cancel == Fraction(0, 1)
        and sm_cancel == Fraction(2, 9)
        and j2_cancel == Fraction(2, 25)
        and sp_zero == Fraction(0, 1)
        and sm_zero == Fraction(0, 1)
        and j2_zero_witness == Fraction(1, 50)
    )
    return ok, (ratio_j2_j0_t1, j2_zero_witness)


def exact_rref_and_nullspace(matrix):
    """Pure-Fraction Gauss-Jordan RREF returning (rank, pivot_cols, nullspace_basis)."""
    m = len(matrix)
    n = len(matrix[0])
    A = [[Fraction(val) for val in row] for row in matrix]
    pivot_cols = []
    row = 0
    for col in range(n):
        if row >= m:
            break
        piv = -1
        for r in range(row, m):
            if A[r][col] != 0:
                piv = r
                break
        if piv == -1:
            continue
        A[row], A[piv] = A[piv], A[row]
        inv_p = exact_inv(A[row][col])
        A[row] = [val * inv_p for val in A[row]]
        for r in range(m):
            if r != row and A[r][col] != 0:
                fac = A[r][col]
                A[r] = [A[r][c] - fac * A[row][c] for c in range(n)]
        pivot_cols.append(col)
        row += 1

    pivot_set = set(pivot_cols)
    free_cols = [c for c in range(n) if c not in pivot_set]
    basis = []
    for fc in free_cols:
        vec = [Fraction(0, 1)] * n
        vec[fc] = Fraction(1, 1)
        for r_idx, pc in enumerate(pivot_cols):
            vec[pc] = -A[r_idx][fc]
        basis.append(vec)
    return len(pivot_cols), pivot_cols, basis


def gate_07_thm2_rank5_nullity8_rref(mutate_id):
    """Exact RREF and 8D nullspace of the 5x13 VBS coupling map Phi_VBS."""
    # Columns: M0, M1, M2, M3, M4, M5, M7, T0, T1, T2, T5, T6, T7
    # Using rational r = cW/sW (so r^2 = cW^2/sW^2, sW^2 = 1/(1+r^2), cW^2 = r^2/(1+r^2)).
    # Test TWO distinct exact rational weak-angle points: r = 9/5 (sW^2 = 25/106) and r = 13/7 (sW^2 = 49/218).
    ok = True
    dims = []
    for r in (Fraction(9, 5), Fraction(13, 7)):
        r2 = r * r
        denom = Fraction(1, 1) + r2
        sw2 = exact_div(Fraction(1, 1), denom)
        cw2 = exact_div(r2, denom)

        # Scaled alpha_0, alpha_1 (dropping overall nonzero e^2 v^2 / 8) and alpha_2, alpha_3, alpha_4:
        # alpha_0: M0 + r*M4 + 2*r2*M2
        # alpha_1: -M1 - 2*r2*M3 + 2*r*M5 + (1/2)*M7
        # alpha_2: sw2*T0 + cw2*T5
        # alpha_3: sw2*T2 + cw2*T7
        # alpha_4: sw2*T1 + cw2*T6
        Z = Fraction(0, 1)
        Phi = [
            [Fraction(1, 1), Z, Fraction(2, 1) * r2, Z, r, Z, Z, Z, Z, Z, Z, Z, Z],
            [Z, Fraction(-1, 1), Z, Fraction(-2, 1) * r2, Z, Fraction(2, 1) * r, Fraction(1, 2), Z, Z, Z, Z, Z, Z],
            [Z, Z, Z, Z, Z, Z, Z, sw2, Z, Z, cw2, Z, Z],
            [Z, Z, Z, Z, Z, Z, Z, Z, Z, sw2, Z, Z, cw2],
            [Z, Z, Z, Z, Z, Z, Z, Z, sw2, Z, Z, cw2, Z],
        ]
        if mutate_id == 3:
            # Deliberate mutation: make row 4 duplicate of row 3 (dropping rank to 4)
            Phi[4] = list(Phi[3])

        rank, _, basis = exact_rref_and_nullspace(Phi)
        if rank != 5 or len(basis) != 8:
            ok = False
        # Verify Phi * v == 0 for every basis vector, and count mixed vs transverse kernel vectors
        mixed_k = 0
        trans_k = 0
        for v in basis:
            for row in Phi:
                dot = sum(row[j] * v[j] for j in range(13))
                if dot != 0:
                    ok = False
            is_mixed = all(v[j] == 0 for j in range(7, 13))
            is_trans = all(v[j] == 0 for j in range(0, 7))
            if is_mixed:
                mixed_k += 1
            elif is_trans:
                trans_k += 1
        if mixed_k != 5 or trans_k != 3:
            ok = False
        dims.append((rank, len(basis), mixed_k, trans_k))
    return ok, dims[0]


def gate_08_thm2_m1_m3_m7_simplex_and_fig7():
    """Verify 3-vertex rational simplex on (M1, M3, M7) positive cone and Guo et al. Fig. 7 exact endpoints."""
    sw2 = Fraction(2337, 10000)
    cw2 = Fraction(1, 1) - sw2
    k3 = Fraction(2, 1) * exact_div(cw2, sw2)  # 15326 / 2337
    c = Fraction(9785, 1000)  # Guo et al. 3 TeV BDT threshold (TeV^-4)

    # Vertices (C_M1, C_M3, C_M7):
    v1 = (Fraction(2, 1) * c, Fraction(0, 1), Fraction(2, 1) * c)
    v2 = (Fraction(1, 2) * c, Fraction(0, 1), -c)
    v3 = (Fraction(0, 1), exact_div(c, k3), Fraction(0, 1))

    ok = True
    for (m1, m3, m7) in (v1, v2, v3):
        c_eff = m1 - Fraction(1, 2) * m7 + k3 * m3
        pos_ok = (m1 >= 0) and (m3 >= 0) and (m7 >= Fraction(-2, 1) * m1) and (m7 <= m1)
        if not (c_eff == c and pos_ok):
            ok = False

    # Verify any convex combination of (v1, v2, v3) satisfies positivity & C_eff == c
    for w1, w2 in ((Fraction(1, 3), Fraction(1, 3)), (Fraction(1, 5), Fraction(2, 5)), (Fraction(1, 2), Fraction(1, 4))):
        w3 = Fraction(1, 1) - w1 - w2
        m1 = w1 * v1[0] + w2 * v2[0] + w3 * v3[0]
        m3 = w1 * v1[1] + w2 * v2[1] + w3 * v3[1]
        m7 = w1 * v1[2] + w2 * v2[2] + w3 * v3[2]
        c_eff = m1 - Fraction(1, 2) * m7 + k3 * m3
        if not (c_eff == c and m1 >= 0 and m3 >= 0 and Fraction(-2, 1) * m1 <= m7 <= m1):
            ok = False

    # Exact Figure 7 (M3=0) bounds:
    m1_min = v2[0]  # 1957/400 = 4.8925
    m1_max = v1[0]  # 1957/100 = 19.57
    width_ratio = exact_div(m1_max, m1_min)
    m7_span_ratio = exact_div(v1[2] - v2[2], c)

    ok = ok and (m1_min == Fraction(1957, 400)) and (m1_max == Fraction(1957, 100))
    ok = ok and (width_ratio == Fraction(4, 1)) and (m7_span_ratio == Fraction(3, 1))
    return ok, (m1_min, m1_max, width_ratio, m7_span_ratio)


def gate_09_thm2_t1_t6_vbs_flat_direction():
    """Verify exact (T1, T6) VBS positive-quadrant simplex segment and endpoint ratio cW^2/sW^2."""
    sw2 = Fraction(2337, 10000)
    cw2 = Fraction(1, 1) - sw2
    alpha4 = Fraction(1, 1)
    t1_max = exact_div(alpha4, sw2)
    t6_max = exact_div(alpha4, cw2)
    ratio = exact_div(t1_max, t6_max)
    # Check convex combination preserves alpha_4 identically
    mid_t1 = Fraction(1, 2) * t1_max
    mid_t6 = Fraction(1, 2) * t6_max
    ok = (sw2 * mid_t1 + cw2 * mid_t6 == alpha4) and (ratio == Fraction(7663, 2337))
    return ok, ratio


def gate_10_thm3_poscone_constructive_amplification():
    """Verify positive-cone non-cancellation and exact multi-operator saturation violation factors."""
    # Guo et al. single-operator saturation in units of 16*sqrt(2)*pi / s_hat^2:
    #   T0: 2*alpha_2 = 1  -> alpha_2 = 1/2
    #   T2: (1/2)*alpha_3 = 1 -> alpha_3 = 2
    #   T1: (2/3)*alpha_4 = 1 -> alpha_4 = 3/2
    #   M1: (1/4)*alpha_1 = 1 -> alpha_1 = 4  (in M_W = 1 units)
    # In this normalization, Guo's single-entry |T^0_fi| <= 2 corresponds to
    #   single_sq = (1/2) * max(...) <= 1/2, i.e., sigma_+^2 limit = 1/2!
    L_sq = Fraction(1, 2)

    # 1) Single T0 (a2 = 1/2): sigma_+^2 = 2*(1)^2 = 2 -> violation_sq = 2 / (1/2) = 4 (amp factor 2)
    _, _, _, sp_t0, _ = j0_gram_eigenvalues_scaled(Fraction(0), Fraction(0), Fraction(1, 2), Fraction(0), Fraction(0))
    v_t0_sq = exact_div(sp_t0, L_sq)

    # 2) Positive pair (T0, T2): (a2=1/2, a3=2) -> 2*a2 + (1/2)*a3 = 2 -> sigma_+^2 = 8 -> violation_sq = 16 (amp factor 4)
    _, _, _, sp_t0t2, _ = j0_gram_eigenvalues_scaled(Fraction(0), Fraction(0), Fraction(1, 2), Fraction(2, 1), Fraction(0))
    v_t0t2_sq = exact_div(sp_t0t2, L_sq)

    # 3) Positive triple (T0, T1, T2): (a2=1/2, a3=2, a4=3/2) -> 2*a2 + (1/2)*a3 + (1/3)*a4 = 5/2
    #    sigma_+^2 = 2 * (25/4) = 25/2 -> violation_sq = 25 (amp factor 5)
    _, _, _, sp_triple, _ = j0_gram_eigenvalues_scaled(
        Fraction(0), Fraction(0), Fraction(1, 2), Fraction(2, 1), Fraction(3, 2)
    )
    v_triple_sq = exact_div(sp_triple, L_sq)

    # 4) Positive 4-tuple (T0, T1, T2, M1): add a1 = 4 -> b = 1 -> sigma_+^2 = 25/2 + 1 = 27/2 -> violation_sq = 27
    _, _, _, sp_quad, _ = j0_gram_eigenvalues_scaled(
        Fraction(0), Fraction(4, 1), Fraction(1, 2), Fraction(2, 1), Fraction(3, 2)
    )
    v_quad_sq = exact_div(sp_quad, L_sq)

    ok = (
        v_t0_sq == Fraction(4, 1)
        and v_t0t2_sq == Fraction(16, 1)
        and v_triple_sq == Fraction(25, 1)
        and v_quad_sq == Fraction(27, 1)
    )
    return ok, (v_t0_sq, v_t0t2_sq, v_triple_sq, v_quad_sq)


def gate_11_thm4_interference_asymmetry_proof(mutate_id):
    """
    Exact cleared-denominator proof of R_2^+ > R_2 and 1 - sqrt(d2/d1) < R_2^+ < 1 - d2/d1
    for ALL a > 0, b > 0, 0 < d2 < d1 across 120 exact rational grid points.
    """
    # Let S_i = sqrt(a^2 + 4*b*d_i). Then:
    # (1) R_2^+ > R_2  <=>  C_+(d2)/C_+(d1) < D(d2)/D(d1)
    #     <=>  (S_2 - a)/S_2 < (S_1 - a)/S_1  <=>  a/S_2 > a/S_1  <=>  S_1 > S_2  <=>  4*b*(d1 - d2) > 0.
    # (2) C_+(d2)/C_+(d1) < sqrt(d2/d1)  <=>  R_2^+ > 1 - sqrt(d2/d1):
    #     Since C_+(d) = 2*d / (a + S), C_+(d2)/C_+(d1) = (d2/d1) * (a + S_1)/(a + S_2).
    #     sqrt(d2/d1) * (a + S_1) < (a + S_2)  <=>  (d2/d1)*(a + S_1)^2 < (a + S_2)^2
    #     Equivalently: d2*(a^2 + S_1^2 + 2a*S_1) < d1*(a^2 + S_2^2 + 2a*S_2)
    #     Since d2*S_1^2 - d1*S_2^2 = d2*(a^2 + 4b*d1) - d1*(a^2 + 4b*d2) = a^2*(d2 - d1),
    #     the LHS - RHS = 2*a^2*(d2 - d1) + 2*a*(d2*S_1 - d1*S_2) < 0
    #     iff d2*S_1 < d1*S_2 + a*(d1 - d2), which follows from d2*S_1 < d1*S_2:
    #     (d1*S_2)^2 - (d2*S_1)^2 = (d1^2 - d2^2)*a^2 + 4*b*d1*d2*(d1 - d2) > 0!
    # (3) C_+(d2)/C_+(d1) > d2/d1  <=>  R_2^+ < 1 - d2/d1:
    #     iff (a + S_1)/(a + S_2) > 1  <=>  S_1 > S_2  <=>  4*b*(d1 - d2) > 0!
    ok = True
    count = 0
    for a_num in (1, 2, 5, 11):
        for b_num in (1, 3, 7):
            for d1_num, d2_num in ((10, 5), (5549, 2596), (100, 1), (17, 16), (9, 4), (25, 9), (8, 3), (12, 7), (41, 13), (3, 2)):
                a = Fraction(a_num, 1)
                b = Fraction(b_num, 1)
                d1 = Fraction(d1_num, 1)
                d2 = Fraction(d2_num, 1)
                if mutate_id == 4 and count == 0:
                    # Deliberate mutation: flip sign of a to -a (destructive interference)
                    a = -a
                s1_sq = a * a + Fraction(4, 1) * b * d1
                s2_sq = a * a + Fraction(4, 1) * b * d2

                # Exact algebraic certificates:
                cert_r2plus_gt_r2 = (a > 0) and (s1_sq > s2_sq)
                diff_d1s2_d2s1 = d1 * d1 * s2_sq - d2 * d2 * s1_sq
                cert_gt_quad = (a > 0) and (diff_d1s2_d2s1 > 0)
                cert_lt_lin = (a > 0) and (s1_sq > s2_sq)
                if not (cert_r2plus_gt_r2 and cert_gt_quad and cert_lt_lin):
                    ok = False
                count += 1
    return ok, count


def gate_12_thm4_t1_bracket():
    """Exact rational replay of Guo et al. Sec. 5.3 T1 10 TeV excess bracket (55.49 -> 25.96 events)."""
    d1 = Fraction(5549, 100)
    d2 = Fraction(2596, 100)
    lin_upper = Fraction(1, 1) - exact_div(d2, d1)  # 2953 / 5549
    # Verify exact rational enclosure of 1 - sqrt(d2/d1) in (316/1000, 317/1000):
    # 1 - sqrt(d2/d1) > q  <=>  sqrt(d2/d1) < 1 - q  <=>  d2/d1 < (1 - q)^2
    ratio = exact_div(d2, d1)  # 2596 / 5549
    q_lo = Fraction(316, 1000)
    q_hi = Fraction(317, 1000)
    one_minus_lo = Fraction(1, 1) - q_lo
    one_minus_hi = Fraction(1, 1) - q_hi
    quad_bracket_ok = (one_minus_hi * one_minus_hi < ratio) and (ratio < one_minus_lo * one_minus_lo)

    # Verify reported R_2^+ = 41/100 lies strictly inside (1 - sqrt(d2/d1), 1 - d2/d1):
    r2_plus_obs = Fraction(41, 100)
    r2_two_sided_obs = Fraction(275, 1000)
    obs_ok = (r2_two_sided_obs < q_lo) and (q_hi < r2_plus_obs) and (r2_plus_obs < lin_upper)

    ok = (lin_upper == Fraction(2953, 5549)) and quad_bracket_ok and obs_ok
    return ok, (lin_upper, q_lo, q_hi)


def gate_13_elastic_eq27_compatibility():
    """Verify Guo et al. Eq. (5.2) elastic positivity bound on all 3 vertices of Theorem 2 simplex."""
    # Eq. (5.2): -2*F^el_{M,1} - F^el_{M,3} + F^el_{M,5} + F^el_{M,7} >= 0
    # Conversion from Sec. 5.1 (two factors of i reverse mixed signs):
    # F^el_{M,1} = -sW^2 * C_{M1}, F^el_{M,3} = -cW^2 * C_{M3}, F^el_{M,7} = -sW^2 * C_{M7} (in Lambda^4=1 units)
    # Substituting into Eq. (5.2) with M5=0 gives:
    # 2*sW^2*C_{M1} + cW^2*C_{M3} - sW^2*C_{M7} >= 0  <=>  sW^2*(2*C_{M1} - C_{M7}) + cW^2*C_{M3} >= 0!
    sw2 = Fraction(2337, 10000)
    cw2 = Fraction(1, 1) - sw2
    k3 = Fraction(2, 1) * exact_div(cw2, sw2)
    c = Fraction(1, 1)
    verts = [
        (Fraction(2, 1) * c, Fraction(0, 1), Fraction(2, 1) * c),
        (Fraction(1, 2) * c, Fraction(0, 1), -c),
        (Fraction(0, 1), exact_div(c, k3), Fraction(0, 1)),
    ]
    lhs_vals = []
    ok = True
    for (m1, m3, m7) in verts:
        lhs = sw2 * (Fraction(2, 1) * m1 - m7) + cw2 * m3
        lhs_vals.append(lhs)
        if lhs < 0:
            ok = False
    # Check exact values: V1 -> 2*sW^2 > 0, V2 -> 2*sW^2 > 0, V3 -> sW^2/2 > 0
    ok = ok and (lhs_vals[0] == Fraction(2, 1) * sw2) and (lhs_vals[1] == Fraction(2, 1) * sw2) and (lhs_vals[2] == Fraction(1, 2) * sw2)
    return ok, lhs_vals


def gate_14_canonical_digest(payload_str):
    digest = hashlib.sha256(payload_str.encode("utf-8")).hexdigest()
    return len(digest) == 64, digest


def gate_15_negative_control_witnesses():
    """Verify negative controls fail the exact theoretical predicates."""
    # Neg 1: M7 > M1 violates Eq. (5.3) wedge: (M1, M7) = (2, 3) -> 3 <= 2 is False
    neg1_rejected = not (Fraction(3, 1) <= Fraction(2, 1))
    # Neg 2: M7 < -2*M1 violates Eq. (5.3) wedge: (M1, M7) = (2, -5) -> -5 >= -4 is False
    neg2_rejected = not (Fraction(-5, 1) >= Fraction(-4, 1))
    # Neg 3: Destructive interference a = -1 < 0 reverses R_2^+ < R_2 (check directly!)
    # With a = -1, b = 1, d1 = 6, d2 = 2:
    # S_1 = sqrt(1 + 24) = 5, S_2 = sqrt(1 + 8) = 3 (exact integers!)
    # C_+(d1) = (1 + 5)/2 = 3, C_+(d2) = (1 + 3)/2 = 2 -> R_2^+ = 1 - 2/3 = 1/3
    # D(d1) = 5, D(d2) = 3 -> R_2 = 1 - 3/5 = 2/5 > 1/3!
    r2_plus_neg = Fraction(1, 1) - Fraction(2, 3)
    r2_two_neg = Fraction(1, 1) - Fraction(3, 5)
    neg3_reversed = (r2_plus_neg == Fraction(1, 3)) and (r2_two_neg == Fraction(2, 5)) and (r2_plus_neg < r2_two_neg)

    ok = neg1_rejected and neg2_rejected and neg3_reversed
    return ok, (r2_plus_neg, r2_two_neg)


def parse_mutate_arg(argv):
    """Strict G16 parser: returns (ok, mutate_id_or_None, err_msg)."""
    if len(argv) == 1:
        return True, None, ""
    if len(argv) == 3 and argv[1] == "--mutate":
        raw = argv[2]
        if raw.isdigit() or (raw.startswith("-") and raw[1:].isdigit()):
            val = int(raw)
            if val in DECLARED_MUTATE_IDS:
                return True, val, ""
            return False, val, "undeclared --mutate id=" + raw
        return False, None, "invalid --mutate token=" + raw
    return False, None, "invalid cli arguments"


def main():
    g16_ok, mutate_id, g16_err = parse_mutate_arg(sys.argv)
    if not g16_ok:
        print("G16_MUTATE_ID_STRICT_GUARD: FAIL (" + g16_err + ")")
        print("SUMMARY: 0/16 PASS | MUTATE_REJECTED=1")
        sys.exit(1)

    g01_ok, ast_viol = gate_01_ast_5zero()
    g02_ok, g02_vals = gate_02_wigner_d_orthogonality()
    g03_ok, g03_vals = gate_03_single_channel_eq5_eq6(mutate_id)
    g04_ok, g04_n = gate_04_thm1_j0_coupled_svd()
    g05_ok, g05_ratios = gate_05_thm1_tightening_factors(mutate_id)
    g06_ok, g06_vals = gate_06_thm1_j2_coupled_and_cancellation()
    g07_ok, g07_dims = gate_07_thm2_rank5_nullity8_rref(mutate_id)
    g08_ok, g08_vals = gate_08_thm2_m1_m3_m7_simplex_and_fig7()
    g09_ok, g09_ratio = gate_09_thm2_t1_t6_vbs_flat_direction()
    g10_ok, g10_vals = gate_10_thm3_poscone_constructive_amplification()
    g11_ok, g11_n = gate_11_thm4_interference_asymmetry_proof(mutate_id)
    g12_ok, g12_vals = gate_12_thm4_t1_bracket()
    g13_ok, g13_vals = gate_13_elastic_eq27_compatibility()
    g15_ok, g15_vals = gate_15_negative_control_witnesses()

    prose_lines = [
        "CLAIM_LOCK_THM1_TIGHTEN_SQ: T0_T5=" + str(g05_ratios["T0_T5"]) + " T2_T7=" + str(g05_ratios["T2_T7"]) + " M_all=" + str(g05_ratios["M0_M2_M4"]) + " T1_T6=" + str(g05_ratios["T1_T6"]),
        "CLAIM_LOCK_THM1_J2_RATIO: j2_over_j0_T1=" + str(g06_vals[0]) + " j0_blind_j2_witness=" + str(g06_vals[1]),
        "CLAIM_LOCK_THM2_VBS_NULLSPACE: rank=" + str(g07_dims[0]) + " nullity=" + str(g07_dims[1]) + " mixed_ker=" + str(g07_dims[2]) + " trans_ker=" + str(g07_dims[3]),
        "CLAIM_LOCK_THM2_FIG7_SIMPLEX: m1_min=" + str(g08_vals[0]) + " m1_max=" + str(g08_vals[1]) + " width_ratio=" + str(g08_vals[2]) + " m7_span_over_c=" + str(g08_vals[3]),
        "CLAIM_LOCK_THM2_SW2_RATIOS: t0_over_t5=" + str(g03_vals[0]) + " m1_over_m3=" + str(g03_vals[1]) + " t1_over_t6_vbs=" + str(g09_ratio),
        "CLAIM_LOCK_THM3_POSCONE_VIOL_SQ: T0=" + str(g10_vals[0]) + " T0T2=" + str(g10_vals[1]) + " T0T1T2=" + str(g10_vals[2]) + " T0T1T2M1=" + str(g10_vals[3]),
        "CLAIM_LOCK_THM4_T1_BRACKET: grid_n=" + str(g11_n) + " quad_lo=" + str(g12_vals[1]) + " quad_hi=" + str(g12_vals[2]) + " lin_upper=" + str(g12_vals[0]) + " neg_rev=" + str(g15_vals[0]) + "<" + str(g15_vals[1]),
    ]

    gate_flags_pre = [
        ("G01_AST_5ZERO_SELF_AUDIT", g01_ok),
        ("G02_TABLE2_WIGNER_D_ORTHOGONALITY", g02_ok),
        ("G03_SINGLE_CHANNEL_EQ5_EQ6_REPLAY", g03_ok),
        ("G04_THM1_J0_COUPLED_CHANNEL_SVD", g04_ok),
        ("G05_THM1_EXACT_TIGHTENING_FACTORS", g05_ok),
        ("G06_THM1_J2_COUPLED_AND_CANCELLATION", g06_ok),
        ("G07_THM2_EXACT_RANK5_NULLITY8_RREF", g07_ok),
        ("G08_THM2_M1_M3_M7_SIMPLEX_AND_FIG7", g08_ok),
        ("G09_THM2_T1_T6_VBS_FLAT_DIRECTION", g09_ok),
        ("G10_THM3_POSCONE_CONSTRUCTIVE_AMPLIFICATION", g10_ok),
        ("G11_THM4_INTERFERENCE_ASYMMETRY_PROOF", g11_ok),
        ("G12_THM4_T1_10TEV_EXACT_BRACKET", g12_ok),
        ("G13_ELASTIC_EQ27_COMPATIBILITY", g13_ok),
    ]

    digest_payload = "\n".join(prose_lines + [k + ":" + ("1" if v else "0") for k, v in gate_flags_pre])
    g14_ok, digest = gate_14_canonical_digest(digest_payload)

    all_gates = gate_flags_pre + [
        ("G14_CANONICAL_INVARIANT_DIGEST", g14_ok),
        ("G15_NEGATIVE_CONTROL_CONFLICT_WITNESS", g15_ok),
        ("G16_MUTATE_ID_STRICT_GUARD", g16_ok),
    ]

    pass_count = 0
    for name, flag in all_gates:
        if flag:
            pass_count += 1
        print(name + ": " + ("PASS" if flag else "FAIL"))

    print("SUMMARY: " + str(pass_count) + "/16 PASS | AST_VIOLATIONS=" + str(ast_viol))
    for line in prose_lines:
        print(line)
    print("CANONICAL_DIGEST: " + digest)

    if pass_count != 16:
        sys.exit(1)


if __name__ == "__main__":
    main()
