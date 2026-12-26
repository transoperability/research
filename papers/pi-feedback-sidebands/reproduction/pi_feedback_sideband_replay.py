#!/usr/bin/env python3
"""
Second exact rational replay of the sideband identities (written separately).

Source model: W. Liang, T. He, Q. Luo, W. Li, Z. Bai, G. Feng, "Mode-zero instability driven by
  the main cavity with PI feedback in double-rf systems", arXiv:2612.34019v1
  (physics.acc-ph, 21 Dec 2026; v2 22 Dec 2026, same equation numbers).
Scope: the reduced baseband form of the paper's closed-loop main-cavity
  impedance, Eqs. (7), (10), (12), (13), with averaging and loop delay dropped,
  and the HALF parameters of Table I. Not a statement about machine data.

Fraction arithmetic only; -I -B and -I -B -O give the same stdout.
--mutate N (N = 1..4) must exit 1; --negative flips the sign of the closed
form in C01 and must exit 1.
"""

import ast
from fractions import Fraction
import hashlib
import sys


# ---------------------------------------------------------------------------
# Pure-Fraction arithmetic helpers (zero /, //, %, float, divmod)
# ---------------------------------------------------------------------------
def fdiv(a, b):
    if b == 0:
        sys.stdout.write("FATAL_ZERO_DENOM\n")
        sys.exit(1)
    fa = Fraction(a)
    fb = Fraction(b)
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def fpow(x, n):
    res = Fraction(1, 1)
    base = Fraction(x)
    i = 0
    while i < n:
        res = res * base
        i = i + 1
    return res


def cadd(z1, z2):
    return (z1[0] + z2[0], z1[1] + z2[1])


def csub(z1, z2):
    return (z1[0] - z2[0], z1[1] - z2[1])


def cmul(z1, z2):
    return (z1[0] * z2[0] - z1[1] * z2[1], z1[0] * z2[1] + z1[1] * z2[0])


def cconj(z):
    return (z[0], -z[1])


def cdiv(z1, z2):
    norm2 = z2[0] * z2[0] + z2[1] * z2[1]
    num = cmul(z1, cconj(z2))
    return (fdiv(num[0], norm2), fdiv(num[1], norm2))


# ---------------------------------------------------------------------------
# CLI parser with strict mutation-ID rejection
# ---------------------------------------------------------------------------
def parse_cli(argv):
    mutate_id = 0
    negative_mode = False
    i = 1
    n = len(argv)
    while i < n:
        tok = argv[i]
        if tok == "--negative":
            negative_mode = True
            i = i + 1
        elif tok == "--mutate":
            if i + 1 >= n:
                sys.stdout.write("CLI_ERROR: --mutate requires an integer ID in {1,2,3,4}\n")
                sys.exit(1)
            raw = argv[i + 1]
            if raw not in ("1", "2", "3", "4"):
                sys.stdout.write("CLI_ERROR: undeclared --mutate ID rejected: " + raw + "\n")
                sys.exit(1)
            mutate_id = int(raw)
            i = i + 2
        else:
            sys.stdout.write("CLI_ERROR: unrecognized argument rejected: " + tok + "\n")
            sys.exit(1)
    return mutate_id, negative_mode


# ---------------------------------------------------------------------------
# C00: Strict exact AST self-audit
# ---------------------------------------------------------------------------
def gate_c00_ast_self_audit(script_path):
    with open(script_path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=script_path)
    allowed_imports = {"ast", "fractions", "hashlib", "sys"}
    banned_names = {
        "float", "round", "divmod", "math", "cmath", "decimal", "Decimal",
        "time", "perf_counter", "monotonic", "bit_count", "eval", "exec",
    }
    hits = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    hits.append("import:" + alias.name)
        elif isinstance(node, ast.ImportFrom):
            mod = node.module if node.module is not None else ""
            if mod not in allowed_imports:
                hits.append("from:" + mod)
        elif isinstance(node, ast.Assert):
            hits.append("assert")
        elif isinstance(node, ast.Try):
            hits.append("try")
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Mod)):
            hits.append("op:" + type(node).__name__)
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ == "fl" + "oat":
                hits.append("float_literal")
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                hits.append("name:" + node.id)
        elif isinstance(node, ast.Attribute):
            if node.attr in banned_names:
                hits.append("attr:" + node.attr)
    ok = len(hits) == 0
    detail = "ast_hits=" + str(len(hits))
    return ok, detail


# ---------------------------------------------------------------------------
# Baseband closed-loop MC impedance model (arXiv:2612.34019v1 Eqs. 7, 10, 12, 13)
# ---------------------------------------------------------------------------
def re_z_cl_zero_phase(R_L, Kp, Ki, dr, sc, Ts, dw):
    """
    Re[Z_mc^cl(w_rf + dw)] at phi = 0 in the baseband continuous-time limit:
        R_L / Z_mc^cl = (1 + Kp) - i * ( (dw + dr)/sc - Ki/(dw * Ts) ).
    """
    G = Fraction(1, 1) + Fraction(Kp)
    D = fdiv(Fraction(dw) + Fraction(dr), Fraction(sc)) - fdiv(Fraction(Ki), Fraction(dw) * Fraction(Ts))
    return fdiv(Fraction(R_L) * G, G * G + D * D)


def re_z_cl_with_phase(R_L, Kp, Ki, dr, sc, Ts, dw, cos_p, sin_p):
    """
    Re[Z_mc^cl(w_rf + dw)] with static residual loop-phase offset e^{-i*phi} = cos_p - i*sin_p:
        G_PI(dw)*e^{-i*phi} = (Kp + i*Ki/(dw*Ts)) * (cos_p - i*sin_p)
                            = (Kp*cos_p + Ki*sin_p/(dw*Ts)) + i*(Ki*cos_p/(dw*Ts) - Kp*sin_p).
        R_L / Z_mc^cl = (1 + Kp*cos_p + Ki*sin_p/(dw*Ts))
                        - i * ( (dw + dr)/sc + Kp*sin_p - Ki*cos_p/(dw*Ts) ).
    """
    G_eff = Fraction(1, 1) + Fraction(Kp) * Fraction(cos_p) + fdiv(Fraction(Ki) * Fraction(sin_p), Fraction(dw) * Fraction(Ts))
    D_eff = fdiv(Fraction(dw) + Fraction(dr), Fraction(sc)) + Fraction(Kp) * Fraction(sin_p) - fdiv(Fraction(Ki) * Fraction(cos_p), Fraction(dw) * Fraction(Ts))
    return fdiv(Fraction(R_L) * G_eff, G_eff * G_eff + D_eff * D_eff)


# ---------------------------------------------------------------------------
# C01: Robinson sideband asymmetry identity & reduced-model critical Ki (--negative)
# ---------------------------------------------------------------------------
def gate_c01_robinson_asymmetry_and_kicrit(mutate_id, negative_mode):
    ok = True
    # Grid of exact rational parameter tuples: (R_L, Kp, Ki, dr, sc, ws, Ts)
    grid = [
        (Fraction(4950000, 1), Fraction(0, 1), Fraction(1, 100), Fraction(7000, 1), Fraction(24990, 11), Fraction(1000, 1), Fraction(2, 5000000)),
        (Fraction(4950000, 1), Fraction(2, 1), Fraction(15, 1000), Fraction(7000, 1), Fraction(24990, 11), Fraction(1200, 1), Fraction(2, 5000000)),
        (Fraction(4950000, 1), Fraction(16, 1), Fraction(5, 1000), Fraction(7000, 1), Fraction(24990, 11), Fraction(900, 1), Fraction(2, 5000000)),
        (Fraction(3216000, 1), Fraction(1, 2), Fraction(4, 100), Fraction(76900, 1), Fraction(2499000, 67), Fraction(1500, 1), Fraction(2, 5000000)),
        (Fraction(3216000, 1), Fraction(3, 1), Fraction(1, 1000), Fraction(76900, 1), Fraction(2499000, 67), Fraction(1100, 1), Fraction(2, 5000000)),
        (Fraction(100, 1), Fraction(5, 2), Fraction(7, 13), Fraction(11, 3), Fraction(5, 7), Fraction(3, 4), Fraction(2, 9)),
    ]
    # Exact identity check on all grid points
    sign_factor = Fraction(-4, 1) if negative_mode else Fraction(4, 1)
    if mutate_id == 1:
        sign_factor = Fraction(2, 1)

    for R_L, Kp, Ki, dr, sc, ws, Ts in grid:
        re_plus = re_z_cl_zero_phase(R_L, Kp, Ki, dr, sc, Ts, ws)
        re_minus = re_z_cl_zero_phase(R_L, Kp, Ki, dr, sc, Ts, -ws)
        diff_direct = re_plus - re_minus

        G = Fraction(1, 1) + Kp
        Dp = fdiv(ws + dr, sc) - fdiv(Ki, ws * Ts)
        Dm = fdiv(-ws + dr, sc) - fdiv(Ki, -ws * Ts)
        num = sign_factor * R_L * G * fdiv(dr, sc) * (fdiv(Ki, ws * Ts) - fdiv(ws, sc))
        den = (G * G + Dp * Dp) * (G * G + Dm * Dm)
        diff_formula = fdiv(num, den)
        if diff_direct != diff_formula:
            ok = False

    # Reduced-model critical integral gain Ki_crit = ws^2 * Ts / sc (no Kp, R_L dependence without loop delay)
    dr_t = Fraction(7000, 1)
    sc_t = Fraction(24990, 11)
    ws_t = Fraction(1200, 1)
    Ts_t = Fraction(2, 5000000)
    Ki_crit = fdiv(ws_t * ws_t * Ts_t, sc_t)
    # Verify exact relation Ki_crit * sc_t == ws_t^2 * Ts_t
    if Ki_crit * sc_t != ws_t * ws_t * Ts_t:
        ok = False
    for R_L_t in (Fraction(1, 1), Fraction(3216000, 1), Fraction(4950000, 1)):
        for Kp_t in (Fraction(0, 1), Fraction(1, 2), Fraction(5, 1), Fraction(20, 1), Fraction(42, 1)):
            at_crit = re_z_cl_zero_phase(R_L_t, Kp_t, Ki_crit, dr_t, sc_t, Ts_t, ws_t) - re_z_cl_zero_phase(R_L_t, Kp_t, Ki_crit, dr_t, sc_t, Ts_t, -ws_t)
            if at_crit != 0:
                ok = False
            below = re_z_cl_zero_phase(R_L_t, Kp_t, Ki_crit * Fraction(9, 10), dr_t, sc_t, Ts_t, ws_t) - re_z_cl_zero_phase(R_L_t, Kp_t, Ki_crit * Fraction(9, 10), dr_t, sc_t, Ts_t, -ws_t)
            above = re_z_cl_zero_phase(R_L_t, Kp_t, Ki_crit * Fraction(11, 10), dr_t, sc_t, Ts_t, ws_t) - re_z_cl_zero_phase(R_L_t, Kp_t, Ki_crit * Fraction(11, 10), dr_t, sc_t, Ts_t, -ws_t)
            if not (below < 0 and above > 0):
                ok = False

    return ok, "DeltaR_exact_4RLG_dr_sc_and_Ki_crit_invariance_15pairs"


# ---------------------------------------------------------------------------
# C02: Resonant integral gain & quartic destabilization derivative P_destab
# ---------------------------------------------------------------------------
def gate_c02_resonant_ki_and_quartic_destab(mutate_id):
    ok = True
    # Part A: Resonant integral gain Ki_res = ws*(dr + ws)*Ts / sc zeroes D(+ws)
    cases = [
        (Fraction(4950000, 1), Fraction(2, 1), Fraction(7000, 1), Fraction(24990, 11), Fraction(1000, 1), Fraction(2, 5000000)),
        (Fraction(3216000, 1), Fraction(1, 1), Fraction(76900, 1), Fraction(2499000, 67), Fraction(1200, 1), Fraction(2, 5000000)),
        (Fraction(17, 3), Fraction(7, 4), Fraction(13, 5), Fraction(11, 7), Fraction(3, 2), Fraction(5, 19)),
    ]
    for R_L, Kp, dr, sc, ws, Ts in cases:
        Ki_res = fdiv(ws * (dr + ws) * Ts, sc)
        Dp = fdiv(ws + dr, sc) - fdiv(Ki_res, ws * Ts)
        Dm = fdiv(-ws + dr, sc) - fdiv(Ki_res, -ws * Ts)
        if Dp != 0:
            ok = False
        if Dm != Fraction(2, 1) * fdiv(dr, sc):
            ok = False
        G = Fraction(1, 1) + Kp
        re_p = re_z_cl_zero_phase(R_L, Kp, Ki_res, dr, sc, Ts, ws)
        re_m = re_z_cl_zero_phase(R_L, Kp, Ki_res, dr, sc, Ts, -ws)
        if re_p != fdiv(R_L, G):
            ok = False
        expected_asym = fdiv(Fraction(4, 1) * R_L * fpow(fdiv(dr, sc), 2), G * (G * G + Fraction(4, 1) * fpow(fdiv(dr, sc), 2)))
        if (re_p - re_m) != expected_asym or expected_asym <= 0:
            ok = False

    # Part B: Exact algebraic derivative of F(G) = G / ((G^2 + a^2)*(G^2 + b^2))
    # Numerator of dF/dG is P_destab(G, a, b) = a^2*b^2 - (a^2 + b^2)*G^2 - 3*G^4.
    def F_val(G, a, b):
        return fdiv(G, (G * G + a * a) * (G * G + b * b))

    def P_destab(G, a, b):
        c3 = Fraction(2, 1) if mutate_id == 2 else Fraction(3, 1)
        return a * a * b * b - (a * a + b * b) * G * G - c3 * fpow(G, 4)

    # Exact difference quotient identity:
    # (F(G+h) - F(G))/h * (G^2+a^2)*((G+h)^2+a^2)*(G^2+b^2)*((G+h)^2+b^2)
    # = P_destab(G,a,b) + h * Q(G, h, a, b), where Q is an explicit polynomial in (G, h, a, b).
    # Specifically, letting A = a^2 + b^2, B = a^2 * b^2:
    # F(G+h) - F(G) = h * [ B - A*G*(G+h) - G*(G+h)*(G^2 + (G+h)^2 + G*(G+h)) ] / denom
    # Check exact expansion of (G+h)*(G^4 + A*G^2 + B) - G*((G+h)^4 + A*(G+h)^2 + B):
    # = h*B - A*G*(G+h)*h - G*(G+h)*((G+h)^3 - G^3)
    # = h * [ B - A*G*(G+h) - G*(G+h)*(3*G^2 + 3*G*h + h^2) ]!
    # At h -> 0, the bracket evaluates identically to B - A*G^2 - 3*G^4 = P_destab(G, a, b)!
    test_tuples = [
        (Fraction(1, 1), Fraction(1, 5), Fraction(5, 1), Fraction(11, 1)),
        (Fraction(3, 2), Fraction(1, 7), Fraction(4, 1), Fraction(9, 1)),
        (Fraction(5, 1), Fraction(1, 11), Fraction(1100, 357), Fraction(20, 1)),
        (Fraction(10, 1), Fraction(1, 13), Fraction(3, 2), Fraction(7, 3)),
    ]
    for G, h, a, b in test_tuples:
        A = a * a + b * b
        B = a * a * b * b
        lhs = F_val(G + h, a, b) - F_val(G, a, b)
        # Bracket = P_destab(G,a,b) - h*(A*G + G*(6*G^2 + 6*G*h + h^2) + ...)
        # Exact factorization:
        bracket_exact = B - A * G * (G + h) - G * (G + h) * (Fraction(3, 1) * G * G + Fraction(3, 1) * G * h + h * h)
        # Verify bracket_exact equals P_destab(G,a,b) + h * rem(G,h,a,b)
        rem = -A * G - Fraction(6, 1) * fpow(G, 3) - Fraction(4, 1) * G * G * h - G * h * h
        if bracket_exact != P_destab(G, a, b) + h * rem:
            ok = False
        denom = (G * G + a * a) * ((G + h) * (G + h) + a * a) * (G * G + b * b) * ((G + h) * (G + h) + b * b)
        if lhs != fdiv(h * bracket_exact, denom):
            ok = False

    # Part C: Explicit non-monotonic destabilization-then-restabilization witness
    # Take a = 12, b = 24 (high-Ki regime where |D(+ws)|, |D(-ws)| are large):
    # At G = 1 (Kp = 0): P_destab(1, 12, 24) = 82944 - 720 - 3 = 82221 > 0 -> F(2) > F(1) (destabilizing!)
    # At G = 10 (Kp = 9): P_destab(10, 12, 24) = 82944 - 72000 - 30000 = -19056 < 0 -> F(11) < F(10) (restabilizing!)
    a_w = Fraction(12, 1)
    b_w = Fraction(24, 1)
    p_lo = P_destab(Fraction(1, 1), a_w, b_w)
    p_hi = P_destab(Fraction(10, 1), a_w, b_w)
    if not (p_lo == Fraction(82221, 1) and p_lo > 0 and p_hi == Fraction(-19056, 1) and p_hi < 0):
        ok = False
    if not (F_val(Fraction(2, 1), a_w, b_w) > F_val(Fraction(1, 1), a_w, b_w)):
        ok = False
    if not (F_val(Fraction(11, 1), a_w, b_w) < F_val(Fraction(10, 1), a_w, b_w)):
        ok = False

    # Also verify exact non-monotonic witness in HALF SC parameters at Ki = 7/100 (0.07, Sec. III.A.1):
    # With f_s = 1 kHz, ws = 2*pi*1000 ~ 6283 rad/s, Ts = 0.40 us -> Ki/(ws*Ts) ~ 27.85 >> dr/sc ~ 3.08
    # Using exact rational proxy u_Ki = 28, dr/sc = 1100/357, ws/sc = 1100/2499:
    # a = 1100/357 + 1100/2499 - 28, b = 1100/357 - 1100/2499 + 28
    dr_sc_half = Fraction(1100, 357)
    ws_sc_half = Fraction(1100, 2499)
    a_half = dr_sc_half + ws_sc_half - Fraction(28, 1)
    b_half = dr_sc_half - ws_sc_half + Fraction(28, 1)
    if not (P_destab(Fraction(1, 1), a_half, b_half) > 0 and P_destab(Fraction(20, 1), a_half, b_half) < 0):
        ok = False

    return ok, "Ki_res_zeroes_Dp+P_destab_exact_quartic+HALF_Ki007_nonmonotonic"


# ---------------------------------------------------------------------------
# C03: HALF Table I SC/NC invariants & delay-limited K_p estimate
# ---------------------------------------------------------------------------
def gate_c03_half_table1_and_delay_estimates(mutate_id):
    ok = True
    f_rf = Fraction(499800000, 1)      # 499.8 MHz
    Q_sc = Fraction(110000, 1)         # 1.1e5
    Q_nc = Fraction(6700, 1)           # 6.7e3
    df_sc = Fraction(7000, 1)          # 7 kHz
    df_nc = Fraction(76900, 1)         # 76.9 kHz
    U0 = Fraction(380, 1)              # 380 keV
    Vrf = Fraction(1200, 1)            # 1.2 MV = 1200 keV
    tau_tot = Fraction(2, 1000000)     # 2 us

    # Synchronous phase cos^2(phi_s) = 1 - (U0/Vrf)^2 = 3239/3600
    sin_phis = fdiv(U0, Vrf)
    cos2_phis = Fraction(1, 1) - sin_phis * sin_phis
    if sin_phis != Fraction(19, 60) or cos2_phis != Fraction(3239, 3600):
        ok = False
    if not (fpow(Fraction(5691, 6000), 2) < cos2_phis < fpow(Fraction(5692, 6000), 2)):
        ok = False

    # Loaded half-bandwidths f_{1/2} = f_rf / (2 * Q_L)
    f_half_sc = fdiv(f_rf, Fraction(2, 1) * Q_sc)
    f_half_nc = fdiv(f_rf, Fraction(2, 1) * Q_nc)
    if f_half_sc != Fraction(24990, 11) or f_half_nc != Fraction(2499000, 67):
        ok = False

    # Normalized detunings dr / sc = |Delta f_r| / f_{1/2}
    dr_sc = fdiv(df_sc, f_half_sc)
    dr_nc = fdiv(df_nc, f_half_nc)
    if dr_sc != Fraction(1100, 357) or dr_nc != Fraction(51523, 24990):
        ok = False

    # SC / NC bandwidth & Q_L ratio
    ratio_sc_nc = fdiv(Q_sc, Q_nc)
    if ratio_sc_nc != Fraction(1100, 67) or fdiv(f_half_nc, f_half_sc) != Fraction(1100, 67):
        ok = False

    # zero-phase-margin delay-limited estimate: Kp_max = 1 / (4 * f_{1/2} * tau_tot)
    nyq_num = Fraction(1, 2) if mutate_id == 3 else Fraction(1, 4)
    Kp_max_sc = fdiv(nyq_num, f_half_sc * tau_tot)
    Kp_max_nc = fdiv(nyq_num, f_half_nc * tau_tot)
    if Kp_max_nc != Fraction(8375, 2499) or Kp_max_sc != Fraction(137500, 2499):
        ok = False
    if not (Fraction(335, 100) < Kp_max_nc < Fraction(4, 1)):
        ok = False
    if not (Fraction(42, 1) < Fraction(55, 1) < Kp_max_sc < Fraction(56, 1)):
        ok = False
    if fdiv(Kp_max_sc, Kp_max_nc) != Fraction(1100, 67):
        ok = False

    return ok, "cos2=3239/3600+dr_sc=1100/357+dr_nc=51523/24990+KpMax_NC=8375/2499<4+SC=137500/2499>42"


# ---------------------------------------------------------------------------
# C04: Residual loop-phase offset flip at Ki=0 & Pythagorean angle bracket
# ---------------------------------------------------------------------------
def gate_c04_residual_phase_flip_and_pythagorean(mutate_id):
    ok = True
    # At Ki = 0, residual phase e^{-i*phi} = c - i*s (c^2 + s^2 = 1):
    # Delta R = Re Z_cl(+ws) - Re Z_cl(-ws)
    #         = -4 * R_L * (1 + Kp*c) * (ws/sc) * (dr/sc + Kp*s) / (denom_+ * denom_-)
    # Exact sign-flip threshold: s_flip = -dr / (Kp * sc).
    R_L = Fraction(4950000, 1)
    Kp = Fraction(10, 1)
    dr = Fraction(7000, 1)
    sc = Fraction(24990, 11)
    ws = Fraction(1000, 1)
    Ts = Fraction(2, 5000000)

    s_flip = -fdiv(dr, Kp * sc)
    if s_flip != Fraction(-110, 357):
        ok = False

    # Pythagorean triple 1: (5, 12, 13) -> cos = 12/13, sin = -5/13 (phi ~ -22.62 deg)
    c1, s1 = Fraction(12, 13), Fraction(-5, 13)
    # Pythagorean triple 2: (20, 99, 101) -> cos = 99/101, sin = -20/101 (phi ~ -11.42 deg)
    c2, s2 = Fraction(99, 101), Fraction(-20, 101)
    if c1 * c1 + s1 * s1 != 1 or c2 * c2 + s2 * s2 != 1:
        ok = False
    if not (s1 < s_flip < s2):
        ok = False

    # Verify exact closed-form identity for both triples AND at exact flip point
    u = fdiv(ws, sc)
    r_det = fdiv(dr, sc)
    for c_val, s_val, expect_sign in ((c1, s1, 1), (c2, s2, -1), (Fraction(1, 1), Fraction(0, 1), -1), (Fraction(99, 101), Fraction(20, 101), -1)):
        re_p = re_z_cl_with_phase(R_L, Kp, Fraction(0, 1), dr, sc, Ts, ws, c_val, s_val)
        re_m = re_z_cl_with_phase(R_L, Kp, Fraction(0, 1), dr, sc, Ts, -ws, c_val, s_val)
        diff_direct = re_p - re_m

        G_phi = Fraction(1, 1) + Kp * c_val
        d_eff = r_det + Kp * s_val
        den_p = G_phi * G_phi + (d_eff + u) * (d_eff + u)
        den_m = G_phi * G_phi + (d_eff - u) * (d_eff - u)
        coeff = Fraction(4, 1) if mutate_id == 4 else Fraction(-4, 1)
        diff_formula = fdiv(coeff * R_L * G_phi * u * d_eff, den_p * den_m)
        if diff_direct != diff_formula:
            ok = False
        if expect_sign > 0 and not (diff_direct > 0):
            ok = False
        if expect_sign < 0 and not (diff_direct < 0):
            ok = False

    # Exact zero crossing at any rational pair (c_zero, s_flip) — even without unit norm,
    # the algebraic identity vanishes identically when d_eff = dr/sc + Kp*s = 0:
    re_p_zero = re_z_cl_with_phase(R_L, Kp, Fraction(0, 1), dr, sc, Ts, ws, Fraction(1, 1), s_flip)
    re_m_zero = re_z_cl_with_phase(R_L, Kp, Fraction(0, 1), dr, sc, Ts, -ws, Fraction(1, 1), s_flip)
    if re_p_zero != re_m_zero:
        ok = False

    return ok, "Ki0_phase_flip_exact+bracket_-5/13<-110/357<-20/101"


# ---------------------------------------------------------------------------
# C05: General (Ki > 0, phi != 0) coupling & opposite sign effect (Sec. III.A.4)
# ---------------------------------------------------------------------------
def gate_c05_general_phase_ki_coupling():
    ok = True
    # Verify Sec. III.A.4 mechanism: with Ki > 0, G_-(phi) = 1 + Kp*cos(phi) - Ki*sin(phi)/(ws*Ts)
    # Positive phi (sin > 0) lowers G_- (driving small-Kp loop instability and larger Delta R at moderate Kp);
    # Negative phi (sin < 0) raises G_- and contracts the unstable region toward the origin.
    R_L = Fraction(4950000, 1)
    dr = Fraction(7000, 1)
    sc = Fraction(24990, 11)
    ws = Fraction(1000, 1)
    Ts = Fraction(2, 5000000)

    # Exact rational Pythagorean angle ~11.42 deg: cos = 99/101, sin = +-20/101
    c_ang = Fraction(99, 101)
    s_pos = Fraction(20, 101)
    s_neg = Fraction(-20, 101)

    # Test at moderate Kp = 16, Ki = 1/100 (near SC boundary in Fig. 9):
    Kp = Fraction(16, 1)
    Ki = Fraction(1, 100)
    dr_zero = re_z_cl_with_phase(R_L, Kp, Ki, dr, sc, Ts, ws, Fraction(1, 1), Fraction(0, 1)) - re_z_cl_with_phase(R_L, Kp, Ki, dr, sc, Ts, -ws, Fraction(1, 1), Fraction(0, 1))
    dr_pos = re_z_cl_with_phase(R_L, Kp, Ki, dr, sc, Ts, ws, c_ang, s_pos) - re_z_cl_with_phase(R_L, Kp, Ki, dr, sc, Ts, -ws, c_ang, s_pos)
    dr_neg = re_z_cl_with_phase(R_L, Kp, Ki, dr, sc, Ts, ws, c_ang, s_neg) - re_z_cl_with_phase(R_L, Kp, Ki, dr, sc, Ts, -ws, c_ang, s_neg)

    # Positive phase increases antidamping asymmetry; negative phase reduces it (can even flip to damping!)
    if not (dr_neg < dr_zero < dr_pos):
        ok = False
    if not (dr_zero > 0 and dr_pos > dr_zero):
        ok = False

    # Small-Kp destabilization of G_-(phi) for positive phi:
    # At Kp = 1, Ki = 1/100, ws*Ts = 1/2500 -> Ki/(ws*Ts) = 25; G_-(+11.42 deg) = 1 + 99/101 - 25*20/101 = -300/101 < 0!
    G_minus_pos = Fraction(1, 1) + Fraction(1, 1) * c_ang - fdiv(Ki * s_pos, ws * Ts)
    G_minus_neg = Fraction(1, 1) + Fraction(1, 1) * c_ang - fdiv(Ki * s_neg, ws * Ts)
    if G_minus_pos != Fraction(-300, 101) or not (G_minus_pos < 0 < G_minus_neg):
        ok = False

    return ok, "SecIIIA4_phi_order_dr_neg<dr_0<dr_pos+G_minus_pos=-300/101<0"


# ---------------------------------------------------------------------------
# C06: Sec. III.C.2 pole-zero matching & fixed normalized integral gain
# ---------------------------------------------------------------------------
def gate_c06_sec332_pi_tuning_paths():
    ok = True
    # Exact rational pi bracket: 314159/100000 < pi < 314160/100000
    pi_lo = Fraction(314159, 100000)
    pi_hi = Fraction(314160, 100000)

    # Exact omega_{1/2} * T_s = pi * N_avg / Q_L (since T_s = N_avg / f_rf, f_{1/2} = f_rf / (2*Q_L))
    N_avg = Fraction(200, 1)
    Q_sc = Fraction(110000, 1)
    Q_nc = Fraction(6700, 1)

    coeff_sc = fdiv(N_avg, Q_sc)  # 1/550
    coeff_nc = fdiv(N_avg, Q_nc)  # 2/67
    if coeff_sc != Fraction(1, 550) or coeff_nc != Fraction(2, 67):
        ok = False

    # SC: omega_{1/2}*T_s in (5.711e-3, 5.713e-3) matching paper's 5.712e-3
    sc_lo = coeff_sc * pi_lo
    sc_hi = coeff_sc * pi_hi
    if not (Fraction(5711, 1000000) < sc_lo and sc_hi < Fraction(5713, 1000000)):
        ok = False
    # SC fixed integral gain 0.5 * omega_{1/2}*T_s in (2.855e-3, 2.857e-3) matching 2.856e-3
    if not (Fraction(2855, 1000000) < Fraction(1, 2) * sc_lo and Fraction(1, 2) * sc_hi < Fraction(2857, 1000000)):
        ok = False

    # NC using paper's Ts = 0.40 us (4/10^7 s): 2*pi*f_{1/2,NC}*Ts = 2499*pi/83750 in (9.374e-2, 9.377e-2) matching 9.376e-2
    f_half_nc = Fraction(2499000, 67)
    Ts_nom = Fraction(4, 10000000)
    nc_nom_coeff = Fraction(2, 1) * f_half_nc * Ts_nom
    if nc_nom_coeff != Fraction(2499, 83750):
        ok = False
    nc_lo = nc_nom_coeff * pi_lo
    nc_hi = nc_nom_coeff * pi_hi
    if not (Fraction(9374, 100000) < nc_lo and nc_hi < Fraction(9377, 100000)):
        ok = False
    # Half value matching 4.688e-2
    if not (Fraction(4687, 100000) < Fraction(1, 2) * nc_lo and Fraction(1, 2) * nc_hi < Fraction(4689, 100000)):
        ok = False

    # Exact algebraic pole-zero cancellation for undetuned cavity (dr = 0):
    # G_PI(s) = Kp + Ki/(s*Ts) = Kp*(s + Ki/(Kp*Ts))/s.
    # Cavity transfer function H_c(s) = w_half / (s + w_half).
    # When Ki = Kp * w_half * Ts, G_PI(s)*H_c(s) == Kp * w_half / s identically for all s != 0, -w_half.
    for Kp_v in (Fraction(1, 2), Fraction(7, 1), Fraction(14, 1)):
        for wh_v in (Fraction(3, 5), Fraction(11, 7)):
            for Ts_v in (Fraction(2, 5), Fraction(1, 13)):
                Ki_pz = Kp_v * wh_v * Ts_v
                for s_v in (Fraction(1, 3), Fraction(5, 2), Fraction(-2, 7)):
                    g_pi = Kp_v + fdiv(Ki_pz, s_v * Ts_v)
                    h_c = fdiv(wh_v, s_v + wh_v)
                    if g_pi * h_c != fdiv(Kp_v * wh_v, s_v):
                        ok = False

    return ok, "SecIIIC2_SC_5.712e-3+NC_9.376e-2+exact_pole_zero_cancel"


# ---------------------------------------------------------------------------
# C07: Table I shunt impedances, HC bandwidth, discrete averaging & conj symmetry
# ---------------------------------------------------------------------------
def gate_c07_shunt_impedances_and_symmetry():
    ok = True
    # Total loaded shunt impedances R_L = N_cav * (R/Q) * Q_L
    R_L_sc = Fraction(1, 1) * Fraction(45, 1) * Fraction(110000, 1)
    R_L_nc = Fraction(4, 1) * Fraction(120, 1) * Fraction(6700, 1)
    R_L_hc = Fraction(1, 1) * Fraction(81, 2) * Fraction(400000000, 1)
    if R_L_sc != Fraction(4950000, 1) or R_L_nc != Fraction(3216000, 1) or R_L_hc != Fraction(16200000000, 1):
        ok = False
    if fdiv(R_L_sc, R_L_nc) != Fraction(825, 536):
        ok = False

    # Passive HC half-bandwidth: f_{1/2,hc} = (3 * 499.8 MHz) / (2 * 4.0e8) = 7497 / 4000 Hz
    f_half_hc = fdiv(Fraction(3, 1) * Fraction(499800000, 1), Fraction(2, 1) * Fraction(400000000, 1))
    if f_half_hc != Fraction(7497, 4000):
        ok = False

    # Discrete-time averaging Eq. (9): H_avg(w_rf) = (1/N_avg) * sum_{j=0}^{N_avg-1} 1 = 1
    N_avg = 200
    s_avg = Fraction(0, 1)
    j = 0
    while j < N_avg:
        s_avg = s_avg + Fraction(1, 1)
        j = j + 1
    if fdiv(s_avg, Fraction(N_avg, 1)) != Fraction(1, 1):
        ok = False

    # Conjugate symmetry of Z_mc^cl(w) in complex rational arithmetic:
    # Z_cl(w) = Z_ol(w) / (1 + T_eff(w) * Z_ol(w))
    # Verify conj(Z_cl(w)) == Z_cl_from_conj(conj(Z_ol), conj(T_eff))
    test_z = [
        ((Fraction(5, 1), Fraction(3, 2)), (Fraction(1, 4), Fraction(-2, 7))),
        ((Fraction(11, 3), Fraction(-7, 5)), (Fraction(3, 8), Fraction(5, 11))),
    ]
    for z_ol, t_eff in test_z:
        one = (Fraction(1, 1), Fraction(0, 1))
        z_cl = cdiv(z_ol, cadd(one, cmul(t_eff, z_ol)))
        z_cl_conj_direct = cconj(z_cl)
        z_ol_c = cconj(z_ol)
        t_eff_c = cconj(t_eff)
        z_cl_from_conj = cdiv(z_ol_c, cadd(one, cmul(t_eff_c, z_ol_c)))
        if z_cl_conj_direct != z_cl_from_conj:
            ok = False

    return ok, "RL_SC=4950000+RL_NC=3216000+ratio=825/536+f_hc=7497/4000+conj_sym"


# ---------------------------------------------------------------------------
# Main runner
# ---------------------------------------------------------------------------
def main():
    mutate_id, negative_mode = parse_cli(sys.argv)
    script_path = sys.argv[0]

    gates = [
        ("C00_AST_EXACT_SELF_AUDIT", gate_c00_ast_self_audit(script_path)),
        ("C01_ROBINSON_ASYMMETRY_AND_KICRIT_INVARIANCE", gate_c01_robinson_asymmetry_and_kicrit(mutate_id, negative_mode)),
        ("C02_RESONANT_KI_AND_QUARTIC_DESTAB_DERIVATIVE", gate_c02_resonant_ki_and_quartic_destab(mutate_id)),
        ("C03_HALF_TABLE1_SC_NC_AND_DELAY_KP_ESTIMATE", gate_c03_half_table1_and_delay_estimates(mutate_id)),
        ("C04_RESIDUAL_PHASE_FLIP_AND_PYTHAGOREAN_BRACKET", gate_c04_residual_phase_flip_and_pythagorean(mutate_id)),
        ("C05_GENERAL_PHASE_KI_COUPLING_AND_ASYMMETRY", gate_c05_general_phase_ki_coupling()),
        ("C06_SEC332_POLE_ZERO_AND_FIXED_KI_TUNING_PATHS", gate_c06_sec332_pi_tuning_paths()),
        ("C07_SHUNT_IMPEDANCES_AND_CONJUGATE_SYMMETRY", gate_c07_shunt_impedances_and_symmetry()),
    ]

    passed = 0
    total = len(gates)
    lines = []
    lines.append("VERIFIER: PI_FEEDBACK_SIDEBAND_REPLAY")
    lines.append("SOURCE: arXiv:2612.34019v1 (Liang et al., 21 Dec 2026, physics.acc-ph)")
    lines.append("SCOPE: HALF case and reduced PI-feedback model of arXiv:2612.34019 only")
    for name, (ok, detail) in gates:
        tag = "PASS" if ok else "FAIL"
        if ok:
            passed = passed + 1
        lines.append(name + ": " + tag + " (" + detail + ")")

    status = "ALL_PASS" if passed == total else "FAIL"
    lines.append("SUMMARY: " + str(passed) + "/" + str(total) + " " + status)

    canonical_payload = "\n".join(lines) + "\n"
    digest = hashlib.sha256(canonical_payload.encode("utf-8")).hexdigest()
    lines.append("CANONICAL_DIGEST: " + digest)

    sys.stdout.write("\n".join(lines) + "\n")
    if passed != total:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
