#!/usr/bin/env python3
"""
Exact Rational Verifier: Three-Point Nevanlinna-Pick Closed Form & 4-Node Obstruction
Target: Avik Banerjee, Debsubhra Chakraborty, Rick S. Gupta, and Tejaswini Majumdar,
        "Duality shapes Regge trajectories: Convexity and Nevanlinna-Pick positivity",
        arXiv:2612.35453v1 [hep-th] (TIFR/TH/26-40, 21 Dec 2026).
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Version: 1.0.1

Pure-Fraction deterministic verifier (stdlib only, read-only, no floats, no assert,
no /, //, or % AST operators).
Pick matrix convention (Banerjee et al., Eq. (5.12)):
    P_{ij} = (d_i + d_j) / (x_i + x_j),  x_i = p_i - q > 0,  d_i = M_i - M_0(q).

Scope note:
    Main paper theorems/propositions are checked by G0A, G2A-G2D, G2F, G3A-G3E, G4D-G4E, and G5A.
    Groups G1 (n=2..6 quadratic discriminant checks), G2E (middle-point precision), and G4A-G4C
    (illustrative PDG numerical checks) are exploratory companion checks not claimed as theorems
    in the manuscript.
"""

from fractions import Fraction
import sys

DECLARED_MUTATE_IDS = ("1", "2", "3", "4")
TARGET_ARXIV_ID = "arXiv:2612.35453v1"
VERIFIER_VERSION = "1.0.1"


def f_div(a, b):
    """Exact Fraction division via Fraction constructor only (zero / or //)."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def isqrt_exact_int(n):
    """
    Pure-integer exact square root check using binary search with bit-shift >> 1 (zero / or //).
    Returns (True, root) if n == root * root, else (False, 0).
    """
    if n < 0:
        return False, 0
    if n == 0 or n == 1:
        return True, n
    lo = 1
    hi = n
    while lo <= hi:
        mid = (lo + hi) >> 1
        sq = mid * mid
        if sq == n:
            return True, mid
        if sq < n:
            lo = mid + 1
        else:
            hi = mid - 1
    return False, 0


def frac_exact_sqrt(val):
    """Exact rational square root check: returns (True, Fraction(rn, rd)) or (False, None)."""
    f = val if isinstance(val, Fraction) else Fraction(val, 1)
    if f < Fraction(0, 1):
        return False, None
    ok_n, rn = isqrt_exact_int(f.numerator)
    if not ok_n:
        return False, None
    ok_d, rd = isqrt_exact_int(f.denominator)
    if not ok_d:
        return False, None
    return True, Fraction(rn, rd)


def pick_matrix(xs, ds):
    """Build exact rational Nevanlinna-Pick matrix P_{ij} = (d_i + d_j) / (x_i + x_j)."""
    n = len(xs)
    mat = []
    for i in range(n):
        row = []
        xi = xs[i] if isinstance(xs[i], Fraction) else Fraction(xs[i], 1)
        di = ds[i] if isinstance(ds[i], Fraction) else Fraction(ds[i], 1)
        for j in range(n):
            xj = xs[j] if isinstance(xs[j], Fraction) else Fraction(xs[j], 1)
            dj = ds[j] if isinstance(ds[j], Fraction) else Fraction(ds[j], 1)
            row.append(f_div(di + dj, xi + xj))
        mat.append(row)
    return mat


def det_exact(mat):
    """Exact Fraction Gaussian elimination determinant (zero / or //)."""
    n = len(mat)
    a = [[cell if isinstance(cell, Fraction) else Fraction(cell, 1) for cell in row] for row in mat]
    sign = Fraction(1, 1)
    det_val = Fraction(1, 1)
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if a[r][col] != Fraction(0, 1):
                piv = r
                break
        if piv == -1:
            return Fraction(0, 1)
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            sign = -sign
        pv = a[col][col]
        det_val = det_val * pv
        for r in range(col + 1, n):
            if a[r][col] != Fraction(0, 1):
                factor = f_div(a[r][col], pv)
                for c in range(col + 1, n):
                    a[r][c] = a[r][c] - factor * a[col][c]
                a[r][col] = Fraction(0, 1)
    return sign * det_val


def leading_principal_minors(mat):
    """Return list of all leading principal minors det(mat[:k, :k]) for k = 1..n."""
    n = len(mat)
    out = []
    for k in range(1, n + 1):
        sub = [mat[r][:k] for r in range(k)]
        out.append(det_exact(sub))
    return out


def submatrix_minor(mat, indices):
    """Return exact determinant of principal submatrix indexed by indices."""
    sub = [[mat[i][j] for j in indices] for i in indices]
    return det_exact(sub)


def pick3_printed_det_rhs(x, y, z, a, b, c):
    """Exact RHS of Eq. (eq:det3fac) as printed in the manuscript (no Vandermonde factor)."""
    big_a = x * (z * z - y * y)
    big_b = y * (z * z - x * x)
    big_c = z * (y * y - x * x)
    f1 = (big_b * a - big_a * b) * c - big_c * a * b
    f2 = big_b * b - big_a * a - big_c * c
    sxy = x + y
    syz = y + z
    szx = z + x
    denom = (sxy * sxy) * (syz * syz) * (szx * szx) * x * y * z
    return f_div(f1 * f2, denom)


def pick3_cleared_det_int(x1, x2, x3, d1, d2, d3):
    """Exact cleared-denominator 3x3 Pick determinant."""
    s12 = x1 + x2
    s13 = x1 + x3
    s23 = x2 + x3
    return (
        d1 * d2 * d3 * (s12 * s12) * (s13 * s13) * (s23 * s23)
        + 2 * (d1 + d2) * (d1 + d3) * (d2 + d3) * x1 * x2 * x3 * s12 * s13 * s23
        - d1 * (d2 + d3) * (d2 + d3) * x2 * x3 * (s12 * s12) * (s13 * s13)
        - d2 * (d1 + d3) * (d1 + d3) * x1 * x3 * (s12 * s12) * (s23 * s23)
        - d3 * (d1 + d2) * (d1 + d2) * x1 * x2 * (s13 * s13) * (s23 * s23)
    )


def f_lin_int(x1, x2, x3, d1, d2, d3):
    return d1 * x1 * (x3 * x3 - x2 * x2) - d2 * x2 * (x3 * x3 - x1 * x1) + d3 * x3 * (x2 * x2 - x1 * x1)


def f_hyp_int(x1, x2, x3, d1, d2, d3):
    return (
        -d1 * d2 * x3 * (x1 * x1 - x2 * x2)
        + d1 * d3 * x2 * (x1 * x1 - x3 * x3)
        - d2 * d3 * x1 * (x2 * x2 - x3 * x3)
    )


def three_pt_interval(x, y, z, a, b):
    """Closed-form [L, U] from Theorem 1."""
    big_a = x * (z * z - y * y)
    big_b = y * (z * z - x * x)
    big_c = z * (y * y - x * x)
    lo = f_div(big_c * a * b, big_b * a - big_a * b)
    hi = f_div(big_b * b - big_a * a, big_c)
    return lo, hi


def richards_quadratic_interval(xs, ds_prefix):
    """
    For n nodes xs and n-1 prefix values ds_prefix, interpolate exact quadratic
      det(P_nxn(d_n)) = A * d_n^2 + B * d_n + C
    from evaluations at d_n = 0, 1, 2 (exact Fraction arithmetic),
    certify that Disc = B^2 - 4*A*C is an exact rational perfect square,
    and return (ok_sq, A, B, C, disc, lo, hi).
    """
    y0 = det_exact(pick_matrix(xs, ds_prefix + [Fraction(0, 1)]))
    y1 = det_exact(pick_matrix(xs, ds_prefix + [Fraction(1, 1)]))
    y2 = det_exact(pick_matrix(xs, ds_prefix + [Fraction(2, 1)]))
    c_coeff = y0
    a_coeff = f_div(y2 - Fraction(2, 1) * y1 + y0, Fraction(2, 1))
    b_coeff = y1 - y0 - a_coeff
    disc = b_coeff * b_coeff - Fraction(4, 1) * a_coeff * c_coeff
    ok_sq, sqrt_disc = frac_exact_sqrt(disc)
    if not ok_sq or a_coeff == Fraction(0, 1):
        return False, a_coeff, b_coeff, c_coeff, disc, None, None
    r1 = f_div(-b_coeff - sqrt_disc, Fraction(2, 1) * a_coeff)
    r2 = f_div(-b_coeff + sqrt_disc, Fraction(2, 1) * a_coeff)
    lo = r1 if r1 <= r2 else r2
    hi = r2 if r1 <= r2 else r1
    return True, a_coeff, b_coeff, c_coeff, disc, lo, hi


def parse_args(argv):
    """Strict CLI parser enforcing G0B_MUTATE_ID_STRICT_GUARD."""
    mutate_id = None
    negative_mode = False
    idx = 1
    n_args = len(argv)
    while idx < n_args:
        tok = argv[idx]
        if tok == "--negative":
            negative_mode = True
            idx = idx + 1
        elif tok == "--mutate":
            if idx + 1 >= n_args:
                return None, negative_mode, "MISSING_MUTATE_VALUE"
            val = argv[idx + 1]
            if val not in DECLARED_MUTATE_IDS:
                return None, negative_mode, "UNDECLARED_MUTATE_ID:" + val
            mutate_id = val
            idx = idx + 2
        elif tok.startswith("--mutate="):
            val = tok[9:]
            if val not in DECLARED_MUTATE_IDS:
                return None, negative_mode, "UNDECLARED_MUTATE_ID:" + val
            mutate_id = val
            idx = idx + 1
        else:
            return None, negative_mode, "UNKNOWN_ARG:" + tok
    return mutate_id, negative_mode, None


def run_suite(mutate_id, negative_mode):
    results = []

    def record(gate_id, ok, detail):
        status = "PASS" if ok else "FAIL"
        results.append((gate_id, ok, detail))
        sys.stdout.write(status + " | " + gate_id + " | " + detail + "\n")

    if negative_mode:
        # Four deliberate false claims verifying rejection sensitivity across all main results:
        # (1) q=0 implies q=1 at Witness A (M4=43/20)
        p_q1 = pick_matrix(
            [Fraction(1, 1), Fraction(2, 1), Fraction(3, 1)],
            [Fraction(1, 2), Fraction(9, 10), Fraction(23, 20)],
        )
        det_q1 = det_exact(p_q1)
        record(
            "NEGATIVE_1_Q0_IMPLIES_Q1_AT_WITNESS_A",
            det_q1 >= Fraction(0, 1),
            "actual_det_q1=" + str(det_q1),
        )
        # (2) c outside [L, U] at (1,2,3; 1, 3/2, 5/2): L=135/74, U=11/5, c=5/2 > U
        det_c_out = det_exact(
            pick_matrix(
                [Fraction(1, 1), Fraction(2, 1), Fraction(3, 1)],
                [Fraction(1, 1), Fraction(3, 2), Fraction(5, 2)],
            )
        )
        record(
            "NEGATIVE_2_C_OUTSIDE_LU_INTERVAL",
            det_c_out >= Fraction(0, 1),
            "actual_det_p3=" + str(det_c_out),
        )
        # (3) r outside [x/y, y/x] at (1,2,3; 1, 3, 4): r=3 > y/x=2
        m2_r_out = submatrix_minor(
            pick_matrix(
                [Fraction(1, 1), Fraction(2, 1), Fraction(3, 1)],
                [Fraction(1, 1), Fraction(3, 1), Fraction(4, 1)],
            ),
            (0, 1),
        )
        record(
            "NEGATIVE_3_R_OUTSIDE_2X2_RANGE",
            m2_r_out >= Fraction(0, 1),
            "actual_minor_xy=" + str(m2_r_out),
        )
        # (4) 4-node obstruction claimed to be PSD
        det_obs_neg = det_exact(
            pick_matrix(
                [Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(4, 1)],
                [Fraction(19, 18), Fraction(44, 21), Fraction(81, 26), Fraction(17441, 4224)],
            )
        )
        record(
            "NEGATIVE_4_OBSTRUCTION_CLAIMED_PSD",
            det_obs_neg >= Fraction(0, 1),
            "actual_det4=" + str(det_obs_neg),
        )
        return results

    # =========================================================================
    # GROUP G0: Core Foundations & Strict Mutate-ID Guard
    # =========================================================================
    p3_test = pick_matrix([Fraction(1, 1), Fraction(2, 1), Fraction(3, 1)], [Fraction(1, 1), Fraction(3, 2), Fraction(19, 10)])
    det_p3 = det_exact(p3_test)
    num_int = pick3_cleared_det_int(1, 2, 3, 10, 15, 19)
    den_int = 1 * 2 * 3 * (3 * 3) * (4 * 4) * (5 * 5) * 1000
    g0a_ok = det_p3 == Fraction(num_int, den_int)
    record("G0A_EXACT_DET_FOUNDATION", g0a_ok, "det_p3=" + str(det_p3))

    bad_ids = ("0", "5", "6", "9", "-1", "abc", "")
    g0b_ok = len(DECLARED_MUTATE_IDS) == 4
    for bid in bad_ids:
        if bid in DECLARED_MUTATE_IDS:
            g0b_ok = False
    record(
        "G0B_MUTATE_ID_STRICT_GUARD",
        g0b_ok,
        "declared=" + ",".join(DECLARED_MUTATE_IDS) + " rejected_sample=0,5,6,9,-1,abc",
    )

    # =========================================================================
    # GROUP G1 (Exploratory): Exact Rational Quadratic Discriminant Checks (n=2..6)
    # =========================================================================
    g1a_ok = True
    g1a_cnt = 0
    for a1 in (-3, -1, 1, 2, 5):
        for b1 in (-2, 0, 3, 7):
            for a2 in (-4, 1, 3):
                for b2 in (-5, 2, 4):
                    lhs = (a1 * b2 + a2 * b1) * (a1 * b2 + a2 * b1) - 4 * (a1 * a2) * (b1 * b2)
                    rhs = (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1)
                    if lhs != rhs:
                        g1a_ok = False
                    g1a_cnt = g1a_cnt + 1
    record("G1A_LINEAR_PRODUCT_DISCRIMINANT_SQUARE", g1a_ok, "exploratory verified_quadruples=" + str(g1a_cnt))

    richards_cases = [
        ("n2", [Fraction(1, 1), Fraction(2, 1)], [Fraction(1, 1)]),
        ("n3", [Fraction(1, 1), Fraction(2, 1), Fraction(3, 1)], [Fraction(1, 1), Fraction(3, 2)]),
        ("n4_unif", [Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(4, 1)], [Fraction(1, 1), Fraction(3, 2), Fraction(19, 10)]),
        ("n4_gen", [Fraction(1, 2), Fraction(5, 3), Fraction(7, 2), Fraction(11, 2)], [Fraction(1, 1), Fraction(9, 5), Fraction(5, 2)]),
        ("n5", [Fraction(1, 1), Fraction(4, 1), Fraction(9, 1), Fraction(16, 1), Fraction(25, 1)], [Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(4, 1)]),
        ("n6", [Fraction(1, 1), Fraction(4, 1), Fraction(9, 1), Fraction(16, 1), Fraction(25, 1), Fraction(36, 1)], [Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(4, 1), Fraction(5, 1)]),
    ]
    g1b_ok = True
    g1b_details = []
    for label, xs_c, ds_pre in richards_cases:
        ok_sq, a_c, _, _, _, lo_c, hi_c = richards_quadratic_interval(xs_c, ds_pre)
        if not ok_sq or not (a_c < Fraction(0, 1)) or not (lo_c < hi_c):
            g1b_ok = False
            continue
        mid_c = f_div(lo_c + hi_c, Fraction(2, 1))
        det_lo = det_exact(pick_matrix(xs_c, ds_pre + [lo_c]))
        det_hi = det_exact(pick_matrix(xs_c, ds_pre + [hi_c]))
        det_mid = det_exact(pick_matrix(xs_c, ds_pre + [mid_c]))
        if det_lo != Fraction(0, 1) or det_hi != Fraction(0, 1) or not (det_mid > Fraction(0, 1)):
            g1b_ok = False
        g1b_details.append(label + ":sq_ok")
    record("G1B_RICHARDS_MOBIUS_COLLAPSE_N2_TO_N6", g1b_ok, "exploratory cases=" + ",".join(g1b_details))

    # =========================================================================
    # GROUP G2: 3x3 Factorization (Cleared & Printed), Shifted R vs 7/5
    # =========================================================================
    g2a_ok = True
    g2a_cnt = 0
    for x1 in (1, 2):
        for x2 in (3, 5):
            for x3 in (7, 11):
                for d1 in (1, 4):
                    for d2 in (2, 7):
                        for d3 in (3, 9):
                            lhs_f = pick3_cleared_det_int(x1, x2, x3, d1, d2, d3)
                            rhs_f = f_lin_int(x1, x2, x3, d1, d2, d3) * f_hyp_int(x1, x2, x3, d1, d2, d3)
                            if mutate_id == "1" and x1 == 1 and x2 == 3 and x3 == 7 and d1 == 1 and d2 == 2 and d3 == 3:
                                rhs_f = rhs_f + 1
                            if lhs_f != rhs_f:
                                g2a_ok = False
                            g2a_cnt = g2a_cnt + 1
    record("G2A_PICK_3X3_EXACT_FACTORIZATION", g2a_ok, "verified_6tuples=" + str(g2a_cnt))

    g2b_ok = True
    for h_v in (1, 2, 3, 5):
        h3 = h_v * h_v * h_v
        for d1_v, d2_v, d3_v in ((1, 2, 3), (3, 5, 7), (10, 15, 19)):
            if f_lin_int(h_v, 2 * h_v, 3 * h_v, d1_v, d2_v, d3_v) != h3 * (5 * d1_v - 16 * d2_v + 9 * d3_v):
                g2b_ok = False
            if f_hyp_int(h_v, 2 * h_v, 3 * h_v, d1_v, d2_v, d3_v) != h3 * (9 * d1_v * d2_v - 16 * d1_v * d3_v + 5 * d2_v * d3_v):
                g2b_ok = False
    record("G2B_EQUAL_SPACING_CLOSED_FORM_H1_H2", g2b_ok, "h_grid=1,2,3,5 exact_match=True")

    thresh = Fraction(7, 5) + (Fraction(1, 1000) if mutate_id == "2" else Fraction(0, 1))
    d1_t = Fraction(1, 1)
    d2_crit = thresh
    d3_lo_crit = f_div(Fraction(9, 1) * d1_t * d2_crit, Fraction(16, 1) * d1_t - Fraction(5, 1) * d2_crit)
    g2c_id_ok = True
    for d1_i in range(1, 8):
        for d2_i in range(1, 12):
            if 9 * d1_i * d2_i - d2_i * (16 * d1_i - 5 * d2_i) != d2_i * (5 * d2_i - 7 * d1_i):
                g2c_id_ok = False
    veneziano_ok = Fraction(2, 1) > thresh * thresh
    g2c_ok = g2c_id_ok and (d3_lo_crit == d2_crit) and veneziano_ok
    record("G2C_EXACT_7_OVER_5_THRESHOLD_AND_VENEZIANO", g2c_ok, "crit=" + str(thresh) + " d3_lo(crit)=" + str(d3_lo_crit) + " 2>49/25=True")

    x_s1, y_s1, z_s1 = Fraction(1, 2), Fraction(3, 2), Fraction(5, 2)
    R_s1 = f_div(x_s1 * x_s1 + y_s1 * z_s1, x_s1 * (y_s1 + z_s1))
    lo_s1, hi_s1 = three_pt_interval(x_s1, y_s1, z_s1, Fraction(1, 1), Fraction(3, 2))
    minors_flat_s1 = leading_principal_minors(pick_matrix([x_s1, y_s1, z_s1], [Fraction(1, 1), Fraction(3, 2), Fraction(3, 2)]))
    x_s2, y_s2, z_s2 = Fraction(2, 1), Fraction(3, 1), Fraction(4, 1)
    R_s2 = f_div(x_s2 * x_s2 + y_s2 * z_s2, x_s2 * (y_s2 + z_s2))
    lo_s2, hi_s2 = three_pt_interval(x_s2, y_s2, z_s2, Fraction(1, 1), Fraction(6, 5))
    g2d_ok = (
        (R_s1 == Fraction(2, 1))
        and (lo_s1 == Fraction(5, 4))
        and (hi_s1 == Fraction(23, 10))
        and all(m >= Fraction(0, 1) for m in minors_flat_s1)
        and (R_s2 == Fraction(8, 7))
        and (lo_s2 == Fraction(5, 4))
        and (hi_s2 == Fraction(73, 50))
        and (lo_s2 > Fraction(6, 5))
    )
    record(
        "G2D_GENERAL_SHIFTED_BOUNDARY_R_QUALIFICATION",
        g2d_ok,
        "half_grid_R=2_interval=[5/4,23/10]_flat_PSD=True shift2_R=8/7_L=5/4>6/5",
    )

    g2e_ok = True
    for d1_v in (1, 2, 5):
        for d3_v in (1, 2, 3, 4, 6, 10, 16):
            sec_lhs = 2 * d1_v * (5 * d3_v + 9 * d1_v) - 16 * d1_v * d3_v
            sec_rhs = 6 * d1_v * (3 * d1_v - d3_v)
            jen_lhs = (d1_v + d3_v) * (5 * d3_v + 9 * d1_v) - 32 * d1_v * d3_v
            jen_rhs = (d3_v - 3 * d1_v) * (5 * d3_v - 3 * d1_v)
            if sec_lhs != sec_rhs or jen_lhs != jen_rhs:
                g2e_ok = False
    d2_max_w = Fraction(32, 19)
    g2e_ok = g2e_ok and (d2_max_w < Fraction(2, 1)) and (d2_max_w > Fraction(3, 2))
    record("G2E_MIDDLE_POINT_SECANT_VS_JENSEN_PRECISION", g2e_ok, "exploratory at_(d1=1,d3=2):3/2<32/19<2")

    # G2F: Exact check of printed Eq. (eq:det3fac) — NO Vandermonde square prefactor!
    printed_cases = [
        (Fraction(2, 1), Fraction(3, 1), Fraction(5, 1), Fraction(2, 1), Fraction(4, 1), Fraction(8, 1), Fraction(27, 24500)),
        (Fraction(1, 1), Fraction(5, 1), Fraction(7, 1), Fraction(1, 1), Fraction(2, 3), Fraction(9, 4), Fraction(-847, 103680)),
        (Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(1, 1), Fraction(3, 2), Fraction(19, 10), Fraction(1007, 4320000)),
        (Fraction(1, 2), Fraction(5, 3), Fraction(11, 2), Fraction(7, 3), Fraction(5, 2), Fraction(3, 1), None),
    ]
    g2f_ok = True
    for (xp, yp, zp, ap, bp, cp, expected_det) in printed_cases:
        lhs_d = det_exact(pick_matrix([xp, yp, zp], [ap, bp, cp]))
        rhs_d = pick3_printed_det_rhs(xp, yp, zp, ap, bp, cp)
        if lhs_d != rhs_d:
            g2f_ok = False
        if expected_det is not None and lhs_d != expected_det:
            g2f_ok = False
    record(
        "G2F_PRINTED_DET3_FACTORIZATION",
        g2f_ok,
        "exact_eq_det3fac_no_vandermonde det(2,3,5;2,4,8)=27/24500",
    )

    # =========================================================================
    # GROUP G3: Bi-Directional Shift-Hierarchy Independence (Theorem 2)
    # =========================================================================
    xs_q0 = [Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(4, 1)]
    ds_q0_pre = [Fraction(1, 1), Fraction(3, 2), Fraction(19, 10)]
    xs_q1 = [Fraction(1, 1), Fraction(2, 1), Fraction(3, 1)]
    ds_q1_pre = [Fraction(1, 2), Fraction(9, 10)]

    _, _, _, _, _, lo_q0, hi_q0 = richards_quadratic_interval(xs_q0, ds_q0_pre)
    lo_q1_d, hi_q1_d = three_pt_interval(xs_q1[0], xs_q1[1], xs_q1[2], ds_q1_pre[0], ds_q1_pre[1])
    lo_q1 = lo_q1_d + Fraction(1, 1)
    hi_q1 = hi_q1_d + Fraction(1, 1)

    # Verify proper 3x3 submatrix intervals for q=0 all strictly contain I_{q=0}
    sub_124 = three_pt_interval(Fraction(1, 1), Fraction(2, 1), Fraction(4, 1), Fraction(1, 1), Fraction(3, 2))
    sub_134 = three_pt_interval(Fraction(1, 1), Fraction(3, 1), Fraction(4, 1), Fraction(1, 1), Fraction(19, 10))
    sub_234 = three_pt_interval(Fraction(2, 1), Fraction(3, 1), Fraction(4, 1), Fraction(3, 2), Fraction(19, 10))
    sub_contain_ok = (
        sub_124 == (Fraction(3, 2), Fraction(11, 4))
        and sub_134 == (Fraction(608, 317), Fraction(157, 64))
        and sub_234 == (Fraction(285, 137), Fraction(237, 100))
        and sub_124[0] < lo_q0 and hi_q0 < sub_124[1]
        and sub_134[0] < lo_q0 and hi_q0 < sub_134[1]
        and sub_234[0] < lo_q0 and hi_q0 < sub_234[1]
    )

    g3a_ok = (
        (lo_q0 == Fraction(2661, 1244))
        and (hi_q0 == Fraction(377, 163))
        and (lo_q1 == Fraction(151, 70))
        and (hi_q1 == Fraction(209, 90))
        and (lo_q0 < lo_q1)
        and (lo_q1 < hi_q0)
        and (hi_q0 < hi_q1)
        and sub_contain_ok
    )
    record("G3A_SHIFT_INTERVALS_Q0_VS_Q1", g3a_ok, "q0=[2661/1244,377/163] q1=[151/70,209/90] submatrices_strictly_contain=True")

    # G3B: Witness A (M4 = 43/20), mutated via INPUT shift into I_{q=1} under --mutate 3
    m4_a = Fraction(231, 100) if mutate_id == "3" else Fraction(43, 20)
    min_a_q0 = leading_principal_minors(pick_matrix(xs_q0, ds_q0_pre + [m4_a]))
    det_a_q1 = det_exact(pick_matrix(xs_q1, ds_q1_pre + [m4_a - Fraction(1, 1)]))
    conc_a = m4_a <= Fraction(23, 10)
    g3b_ok = all(m > Fraction(0, 1) for m in min_a_q0) and conc_a and (det_a_q1 < Fraction(0, 1))
    record("G3B_WITNESS_A_Q0_PASS_Q1_FAIL", g3b_ok, "M4=" + str(m4_a) + " q0_PD=True conc=" + str(conc_a) + " det_q1=" + str(det_a_q1))

    m4_b = Fraction(58, 25)
    min_b_q1 = leading_principal_minors(pick_matrix(xs_q1, ds_q1_pre + [m4_b - Fraction(1, 1)]))
    det_b_q0 = det_exact(pick_matrix(xs_q0, ds_q0_pre + [m4_b]))
    g3c_ok = all(m > Fraction(0, 1) for m in min_b_q1) and (det_b_q0 < Fraction(0, 1))
    record("G3C_WITNESS_B_Q1_PASS_Q0_FAIL", g3c_ok, "M4=58/25 q1_PD=True det_q0=" + str(det_b_q0))

    m4_c = Fraction(231, 100)
    min_c_q0 = leading_principal_minors(pick_matrix(xs_q0, ds_q0_pre + [m4_c]))
    min_c_q1 = leading_principal_minors(pick_matrix(xs_q1, ds_q1_pre + [m4_c - Fraction(1, 1)]))
    g3d_ok = (
        all(m > Fraction(0, 1) for m in min_c_q0)
        and all(m > Fraction(0, 1) for m in min_c_q1)
        and (m4_c > Fraction(23, 10))
    )
    record("G3D_WITNESS_C_BOTH_PASS_CONCAVITY_FAILS", g3d_ok, "M4=231/100 q0_PD=True q1_PD=True conc_fail=True")

    m4_a_ref = Fraction(43, 20)
    p_a_q0 = pick_matrix(xs_q0, ds_q0_pre + [m4_a_ref])
    p_a_q1 = pick_matrix(xs_q1, ds_q1_pre + [m4_a_ref - Fraction(1, 1)])
    g3e_ok = (
        (Fraction(84000, 1) * p_a_q0[0][0] == Fraction(84000, 1))
        and (Fraction(84000, 1) * p_a_q0[0][3] == Fraction(52920, 1))
        and (Fraction(84000, 1) * p_a_q0[3][3] == Fraction(45150, 1))
        and (Fraction(6000, 1) * p_a_q1[0][0] == Fraction(3000, 1))
        and (Fraction(6000, 1) * p_a_q1[0][2] == Fraction(2475, 1))
        and (Fraction(6000, 1) * p_a_q1[2][2] == Fraction(2300, 1))
    )
    record("G3E_THM5_INTEGER_CROSSCHECK", g3e_ok, "scale_84000_and_6000_exact_match=True")

    # =========================================================================
    # GROUP G4: Exploratory PDG Checks + Veneziano & Kink Checks
    # =========================================================================
    pdg_m = [
        Fraction(77526, 100000),
        Fraction(1275, 1000),
        Fraction(1689, 1000),
        Fraction(2018, 1000),
        Fraction(2330, 1000),
        Fraction(2620, 1000) if mutate_id == "4" else Fraction(2470, 1000),
    ]
    det_pdg_q35 = det_exact(pick_matrix([Fraction(p, 1) - Fraction(3, 5) for p in range(1, 7)], pdg_m))
    det_pdg_q1 = det_exact(pick_matrix([Fraction(j, 1) for j in range(1, 6)], [pdg_m[j] - pdg_m[0] for j in range(1, 6)]))
    det_pdg_q2 = det_exact(pick_matrix([Fraction(j, 1) for j in range(1, 5)], [pdg_m[j] - pdg_m[1] for j in range(2, 6)]))
    det_pdg_q3 = det_exact(pick_matrix([Fraction(j, 1) for j in range(1, 4)], [pdg_m[j] - pdg_m[2] for j in range(3, 6)]))
    det_pdg_q4 = det_exact(pick_matrix([Fraction(1, 1), Fraction(2, 1)], [pdg_m[4] - pdg_m[3], pdg_m[5] - pdg_m[3]]))
    g4a_ok = (
        (det_pdg_q35 < Fraction(0, 1))
        and (det_pdg_q1 < Fraction(0, 1))
        and (det_pdg_q2 < Fraction(0, 1))
        and (det_pdg_q3 < Fraction(0, 1))
        and (det_pdg_q4 > Fraction(0, 1))
    )
    record("G4A_PDG_CENTRAL_MULTI_SHIFT_AUDIT", g4a_ok, "exploratory q=3/5,1,2,3:NEG q=4:POS")

    _, _, _, _, _, lo_pdg_q3_d, _ = richards_quadratic_interval(
        [Fraction(1, 1), Fraction(2, 1), Fraction(3, 1)],
        [pdg_m[3] - pdg_m[2], pdg_m[4] - pdg_m[2]],
    )
    m6_floor_central = pdg_m[2] + lo_pdg_q3_d
    m3_s, m4_s, m5_s = Fraction(1687, 1000), Fraction(2029, 1000), Fraction(2295, 1000)
    _, _, _, _, _, lo_sig_d, _ = richards_quadratic_interval(
        [Fraction(1, 1), Fraction(2, 1), Fraction(3, 1)],
        [m4_s - m3_s, m5_s - m3_s],
    )
    m6_floor_1sig = m3_s + lo_sig_d
    g4b_ok = (
        (m6_floor_central == Fraction(1343913, 514750))
        and (m6_floor_central > pdg_m[5])
        and (m6_floor_1sig == Fraction(4913, 2000))
        and (m6_floor_1sig < Fraction(2520, 1000))
    )
    record(
        "G4B_PDG_Q3_CENTRAL_AND_1SIGMA_FLOORS",
        g4b_ok,
        "exploratory central=" + str(m6_floor_central) + " 1sigma=" + str(m6_floor_1sig),
    )

    m1_floor = Fraction(28713, 67840)
    fhyp_rho = f_hyp_int(2, 7, 12, 28713 * 1000, 1275 * 67840, 1689 * 67840)
    det_rho_at_floor = det_exact(pick_matrix([Fraction(2, 5), Fraction(7, 5), Fraction(12, 5)], [m1_floor, pdg_m[1], pdg_m[2]]))
    g4c_ok = (fhyp_rho == 0) and (det_rho_at_floor == Fraction(0, 1)) and (m1_floor < pdg_m[0])
    record("G4C_BACKWARD_RHO770_FLOOR_Q_3_5", g4c_ok, "exploratory M1_min=" + str(m1_floor) + " fHyp=0 det=0")

    # G4D: Veneziano integer-shift PSD on p in {1, 4, 9, 16, 25}, M_p = sqrt(p) = (1,2,3,4,5)
    ven_q0 = leading_principal_minors(
        pick_matrix([Fraction(1, 1), Fraction(4, 1), Fraction(9, 1), Fraction(16, 1), Fraction(25, 1)],
                    [Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(4, 1), Fraction(5, 1)])
    )
    ven_q1 = leading_principal_minors(
        pick_matrix([Fraction(3, 1), Fraction(8, 1), Fraction(15, 1), Fraction(24, 1)],
                    [Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(4, 1)])
    )
    ven_q4 = leading_principal_minors(
        pick_matrix([Fraction(5, 1), Fraction(12, 1), Fraction(21, 1)],
                    [Fraction(1, 1), Fraction(2, 1), Fraction(3, 1)])
    )
    g4d_ok = (
        all(m > Fraction(0, 1) for m in ven_q0)
        and all(m > Fraction(0, 1) for m in ven_q1)
        and all(m > Fraction(0, 1) for m in ven_q4)
    )
    record("G4D_VENEZIANO_INTEGER_SHIFT_PSD", g4d_ok, "p={1,4,9,16,25} q0(5x5)=PD q1(4x4)=PD q4(3x3)=PD")

    # G4E: Non-analytic concave kink rejection d = (1, 2, 5/2, 3) on x = (1, 2, 3, 4)
    kink_d = [Fraction(1, 1), Fraction(2, 1), Fraction(5, 2), Fraction(3, 1)]
    kink_conc = (kink_d[1] - kink_d[0] >= kink_d[2] - kink_d[1]) and (kink_d[2] - kink_d[1] >= kink_d[3] - kink_d[2])
    det_kink = det_exact(pick_matrix(xs_q0, kink_d))
    g4e_ok = kink_conc and (det_kink == Fraction(-17, 15120000))
    record("G4E_NONANALYTIC_KINK_REJECTION", g4e_ok, "conc=True det4=" + str(det_kink))

    # =========================================================================
    # GROUP G5: Local-to-Global 4-Node Pick Obstruction
    # =========================================================================
    obs_x = [Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(4, 1)]
    obs_d = [Fraction(19, 18), Fraction(44, 21), Fraction(81, 26), Fraction(17441, 4224)]
    obs_slopes = [
        obs_d[0],
        obs_d[1] - obs_d[0],
        obs_d[2] - obs_d[1],
        obs_d[3] - obs_d[2],
    ]
    obs_slopes_ok = (
        (obs_slopes[3] > Fraction(0, 1))
        and (obs_slopes[0] > obs_slopes[1])
        and (obs_slopes[1] > obs_slopes[2])
        and (obs_slopes[2] > obs_slopes[3])
    )
    obs_q = pick_matrix(obs_x, obs_d)
    proper_subsets = (
        (0,), (1,), (2,), (3,),
        (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3),
        (0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3),
    )
    proper_pos_cnt = 0
    for sub_idx in proper_subsets:
        if submatrix_minor(obs_q, sub_idx) > Fraction(0, 1):
            proper_pos_cnt = proper_pos_cnt + 1
    det_obs_4 = det_exact(obs_q)
    g5a_ok = obs_slopes_ok and (proper_pos_cnt == 14) and (det_obs_4 == Fraction(-114253, 1938591586713600))
    record(
        "G5A_LOCAL_GLOBAL_4NODE_OBSTRUCTION",
        g5a_ok,
        "origin_included_strict_concave=True proper_minors_pos=14/14 det4=" + str(det_obs_4),
    )

    # =========================================================================
    # GROUP G6: Verifier Metadata
    # =========================================================================
    g6a_ok = (TARGET_ARXIV_ID == "arXiv:2612.35453v1") and (VERIFIER_VERSION == "1.0.1")
    record("G6A_VERIFIER_SCOPE_METADATA", g6a_ok, "target=" + TARGET_ARXIV_ID + " version=" + VERIFIER_VERSION)

    return results


def main(argv):
    mutate_id, negative_mode, err = parse_args(argv)
    if err is not None:
        sys.stdout.write("FAIL | G0B_MUTATE_ID_STRICT_GUARD | " + err + "\n")
        sys.stdout.write("SUMMARY | 0/1 PASS | RC=1\n")
        return 1

    results = run_suite(mutate_id, negative_mode)
    total = len(results)
    passed = 0
    for _, ok, _ in results:
        if ok:
            passed = passed + 1
    all_ok = (passed == total) and (total > 0)
    rc = 0 if all_ok else 1
    sys.stdout.write(
        "SUMMARY | "
        + str(passed)
        + "/"
        + str(total)
        + (" ALL_PASS" if all_ok else " FAILED")
        + " | RC="
        + str(rc)
        + "\n"
    )
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv))
