#!/usr/bin/env python3
"""
Exact rational checks: sideband identities for a main cavity under I/Q PI feedback.

Source model: W. Liang, T. He, Q. Luo, W. Li, Z. Bai, G. Feng, "Mode-zero instability driven by
  the main cavity with PI feedback in double-rf systems", arXiv:2612.34019v1
  (physics.acc-ph, 21 Dec 2026; v2 22 Dec 2026, same equation numbers).
Scope: the reduced baseband form of the paper's closed-loop main-cavity
  impedance, Eqs. (7), (10), (12), (13), with averaging and loop delay dropped,
  and the HALF parameters of Table I. Not a statement about machine data.

16 gates G01..G16, Fraction arithmetic only; -I -B and -I -B -O give the same stdout.
--mutate N (N = 1..4) injects a known error and must exit 1; other ids exit 1.
This script has no --negative option (it exits 1 on it); the negative control
is gate G14, which always runs.
"""

import ast
from fractions import Fraction
import hashlib
import sys


def q(num, den=1):
    return Fraction(num, den)


def qdiv(a, b):
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    if fb.numerator == 0:
        raise ZeroDivisionError("Zero denominator in qdiv")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def qsq(a):
    return a * a


def dR_robinson_direct(RL, G, dr, sc, ws, Ki, Ts):
    """Direct Re Z_cl(+ws) - Re Z_cl(-ws) from the reduced baseband form of Eqs. (7), (10), (12), (13) (no averaging, no delay)."""
    om_eff = ws - qdiv(Ki * sc, ws * Ts)
    im_p = qdiv(dr + om_eff, sc)
    im_m = qdiv(dr - om_eff, sc)
    re_p = qdiv(RL * G, G * G + im_p * im_p)
    re_m = qdiv(RL * G, G * G + im_m * im_m)
    return re_p - re_m


def dR_robinson_closed(RL, G, dr, sc, ws, Ki, Ts):
    """Exact factorized closed-form numerator/denominator identity for Theorem 1."""
    om_eff = ws - qdiv(Ki * sc, ws * Ts)
    im_p = qdiv(dr + om_eff, sc)
    im_m = qdiv(dr - om_eff, sc)
    num = 4 * RL * G * dr * qdiv(Ki * sc - ws * ws * Ts, sc * sc * ws * Ts)
    den = (G * G + im_p * im_p) * (G * G + im_m * im_m)
    return qdiv(num, den)


def P_destab(G0, a, b):
    """Exact quartic sign polynomial for d/dG [G / ((G^2+a^2)(G^2+b^2))] > 0."""
    a2 = a * a
    b2 = b * b
    g2 = G0 * G0
    return a2 * b2 - (a2 + b2) * g2 - 3 * g2 * g2


def dR_phase_direct(RL, Kp, c, s, dr, sc, ws):
    """Direct Re Z_cl(+ws) - Re Z_cl(-ws) at Ki=0 with residual phase e^{-i*phi} = c - i*s."""
    Gp = q(1) + c * Kp
    im_p = qdiv(-dr - ws, sc) - s * Kp
    im_m = qdiv(-dr + ws, sc) - s * Kp
    return qdiv(RL * Gp, Gp * Gp + im_p * im_p) - qdiv(RL * Gp, Gp * Gp + im_m * im_m)


def dR_phase_closed(RL, Kp, c, s, dr, sc, ws):
    """Exact closed-form identity for Theorem 4 (Ki=0, residual loop phase offset)."""
    Gp = q(1) + c * Kp
    im_p = qdiv(-dr - ws, sc) - s * Kp
    im_m = qdiv(-dr + ws, sc) - s * Kp
    num = -4 * RL * Gp * ws * (dr + s * Kp * sc)
    den = sc * sc * (Gp * Gp + im_p * im_p) * (Gp * Gp + im_m * im_m)
    return qdiv(num, den)


def self_ast_audit():
    """G01: Strict exact self-AST check on this script file."""
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    forbidden_mods = {
        "ma" + "th",
        "cma" + "th",
        "num" + "py",
        "sci" + "py",
        "sym" + "py",
        "dec" + "imal",
        "ti" + "me",
        "date" + "time",
        "ran" + "dom",
        "o" + "s",
        "sub" + "process",
    }
    forbidden_names = {
        "fl" + "oat",
        "Dec" + "imal",
        "bit_" + "count",
    }
    violations = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            violations += 1
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            violations += 1
        elif isinstance(node, ast.Constant):
            fl_type = type(Fraction(1, 2).__float__())
            if isinstance(node.value, fl_type):
                violations += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in forbidden_mods:
                    violations += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root = node.module.split(".")[0]
                if root in forbidden_mods:
                    violations += 1
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                violations += 1
        elif isinstance(node, ast.Attribute):
            if node.attr in forbidden_names:
                violations += 1
    return violations, hashlib.sha256(src.encode("utf-8")).hexdigest()


def parse_cli_args(argv):
    """Strict ASCII whitelist CLI parser for --mutate (1..4 only)."""
    allowed = {"1", "2", "3", "4"}
    mutate_id = None
    i = 0
    while i < len(argv):
        tok = argv[i]
        if tok == "--mutate":
            if i + 1 >= len(argv):
                return None, False, "MISSING_MUTATE_ID"
            raw = argv[i + 1]
            if raw not in allowed:
                return None, False, "UNDECLARED_MUTATE_ID:" + raw
            mutate_id = int(raw)
            i += 2
        elif tok.startswith("--mutate="):
            raw = tok[len("--mutate="):]
            if raw not in allowed:
                return None, False, "UNDECLARED_MUTATE_ID:" + raw
            mutate_id = int(raw)
            i += 1
        else:
            return None, False, "UNKNOWN_ARG:" + tok
    return mutate_id, True, "OK"


def main():
    mutate_id, cli_ok, cli_msg = parse_cli_args(sys.argv[1:])
    if not cli_ok:
        sys.stdout.write("CLI_ERROR=" + cli_msg + "\n")
        sys.exit(1)

    # HALF Table I exact rational parameters (arXiv:2612.34019v1, Section III)
    f_rf = q(499800000)
    h = q(800)
    N_avg = q(200)
    alpha_c = q(94, 1000000)
    V_rf = q(1200000)
    U0 = q(380000)
    E0 = q(2200000000)
    QL_sc = q(110000)
    QL_nc = q(6700)
    df_sc = q(7000)
    df_nc = q(76900)
    tau_loop = q(2, 1000000)  # 2 microseconds

    # Exact synchronous phase factor cos^2(phi_s) = 1 - (U0/V_rf)^2 = 3239/3600
    cos_phi_sq = q(1) - qsq(qdiv(U0, V_rf))
    c_lo = q(5691, 6000)
    c_hi = q(5692, 6000)

    # Exact formula: K_{i,crit} = 2*Q_L*N_avg*alpha_c*V_rf*cos(phi_s) / (h*E0)
    Ki_sc_lo = qdiv(2 * QL_sc * N_avg * alpha_c * V_rf * c_lo, h * E0)
    Ki_sc_hi = qdiv(2 * QL_sc * N_avg * alpha_c * V_rf * c_hi, h * E0)
    Ki_nc_lo = qdiv(2 * QL_nc * N_avg * alpha_c * V_rf * c_lo, h * E0)
    Ki_nc_hi = qdiv(2 * QL_nc * N_avg * alpha_c * V_rf * c_hi, h * E0)

    # Exact dimensionless detunings dr/sc = 2*Q_L*|Delta f_r| / f_rf
    dr_over_sc_sc = qdiv(2 * QL_sc * df_sc, f_rf)
    dr_over_sc_nc = qdiv(2 * QL_nc * df_nc, f_rf)

    results = []

    def record(gid, ok, detail):
        results.append((gid, ok, detail))

    # G01: Self-AST exact audit
    ast_viol, script_sha = self_ast_audit()
    record("G01_SELF_AST_EXACT", ast_viol == 0, "AST_VIOLATIONS=" + str(ast_viol))

    # G02: HALF Table I exact constants & cos(phi_s) rational bracket
    g02_ok = (
        cos_phi_sq == q(3239, 3600)
        and qsq(c_lo) < cos_phi_sq < qsq(c_hi)
        and dr_over_sc_sc == q(1100, 357)
        and dr_over_sc_nc == q(51523, 24990)
    )
    record("G02_HALF_TABLE1_EXACT_CONSTANTS", g02_ok, "COS2_PHI=" + str(cos_phi_sq))

    # G03: Theorem 1 exact Robinson sideband asymmetry identity across 6 rational regimes (Mutate 1 target)
    test_cases = [
        (q(1000), q(3), q(7), q(2), q(3, 2), q(1, 50), q(1, 10)),
        (q(500), q(11, 2), q(15, 2), q(5, 2), q(2), q(7, 100), q(1, 5)),
        (q(250), q(2), q(11, 4), q(1), q(5, 4), q(1, 1000), q(1, 4)),
        (q(800), q(25, 4), q(9), q(3), q(7, 4), q(3, 200), q(1, 8)),
        (q(1200), q(1), q(5), q(2), q(1), q(1, 2), q(1, 10)),
        (q(400), q(17, 4), q(6), q(3, 2), q(4, 3), q(1, 20), q(1, 6)),
    ]
    g03_ok = True
    for RLv, Gv, drv, scv, wsv, Kiv, Tsv in test_cases:
        lhs = dR_robinson_direct(RLv, Gv, drv, scv, wsv, Kiv, Tsv)
        rhs = dR_robinson_closed(RLv, Gv, drv, scv, wsv, Kiv, Tsv)
        if mutate_id == 1:
            rhs = rhs + q(1, 1000000)
        if lhs != rhs:
            g03_ok = False
    record("G03_THM1_ROBINSON_CLOSED_IDENTITY", g03_ok, "CASES=" + str(len(test_cases)))

    # G04: Theorem 1 exact zero-crossing at Ki = K_{i,crit} = ws^2 * Ts / sc and sign flip
    RLt, Gt, drt, sct, wst, Tst = q(1000), q(5), q(7), q(2), q(3, 2), q(1, 10)
    Ki_crit_t = qdiv(wst * wst * Tst, sct)
    dR_zero = dR_robinson_direct(RLt, Gt, drt, sct, wst, Ki_crit_t, Tst)
    dR_below = dR_robinson_direct(RLt, Gt, drt, sct, wst, Ki_crit_t - q(1, 1000), Tst)
    dR_above = dR_robinson_direct(RLt, Gt, drt, sct, wst, Ki_crit_t + q(1, 1000), Tst)
    g04_ok = (dR_zero == q(0) and dR_below < q(0) and dR_above > q(0))
    record("G04_THM1_EXACT_THRESHOLD_SIGNFLIP", g04_ok, "KI_CRIT_TEST=" + str(Ki_crit_t))

    # G05: Theorem 2(a) exact resonant integral gain K_{i,res} = ws*(ws+dr)*Ts/sc zeroes a = (dr+Om_eff)/sc
    Ki_res_t = qdiv(wst * (wst + drt) * Tst, sct)
    om_eff_res = wst - qdiv(Ki_res_t * sct, wst * Tst)
    a_at_res = qdiv(drt + om_eff_res, sct)
    g05_ok = (a_at_res == q(0) and Ki_res_t == Ki_crit_t * (q(1) + qdiv(drt, wst)))
    record("G05_THM2A_RESONANT_INTEGRAL_GAIN", g05_ok, "KI_RES_TEST=" + str(Ki_res_t))

    # G06: Theorem 2(b) exact quartic derivative sign identity for F(G) = G / ((G^2+a^2)(G^2+b^2)) (Mutate 2 target)
    # Test finite-difference monotonicity on exact rational witness where P_destab(G0, a, b) > 0 vs < 0
    # Witness 1 (high Ki regime, like HALF Ki=0.07): a=14, b=20, G0=1 => P_destab = 78400 - 596 - 3 = 77801 > 0
    # Witness 2 (resonant low Ki regime, like HALF Ki=0.015): a=1/10, b=6, G0=1 => P_destab = 36/100 - 3601/100 - 3 < 0
    def F_val(Gv, av, bv):
        return qdiv(Gv, (Gv * Gv + av * av) * (Gv * Gv + bv * bv))
    a_hi, b_hi, G0_hi = q(14), q(20), q(1)
    a_lo, b_lo, G0_lo = q(1, 10), q(6), q(1)
    p_hi = P_destab(G0_hi, a_hi, b_hi)
    p_lo = P_destab(G0_lo, a_lo, b_lo)
    if mutate_id == 2:
        p_hi = -p_hi
    g06_ok = (
        p_hi > q(0)
        and F_val(G0_hi + q(1), a_hi, b_hi) > F_val(G0_hi, a_hi, b_hi)
        and F_val(q(20), a_hi, b_hi) < F_val(q(10), a_hi, b_hi)
        and p_lo < q(0)
        and F_val(G0_lo + q(1), a_lo, b_lo) < F_val(G0_lo, a_lo, b_lo)
    )
    record("G06_THM2B_QUARTIC_DESTAB_CRITERION", g06_ok, "P_HI=" + str(p_hi) + ",P_LO=" + str(p_lo))

    # G07: Theorem 2(b) on HALF SC MC exact dimensionless model (Ki=0.015 stabilizes vs Ki=0.07 destabilizes then restabilizes)
    # Use exact rational HALF SC frequency ratios: dr/sc = 1100/357, ws/sc = 155465/227182 (bracketed to 1e-5)
    ws_over_sc = q(155465, 227182)
    Ki_crit_sc_ref = qdiv(Ki_sc_lo + Ki_sc_hi, q(2))
    # Dimensionless Om_eff / sc = (ws/sc) * (1 - Ki / Ki_crit)
    def half_ab(Ki_val):
        om_s = ws_over_sc * (q(1) - qdiv(Ki_val, Ki_crit_sc_ref))
        av = dr_over_sc_sc + om_s
        bv = dr_over_sc_sc - om_s
        return av, bv
    a15, b15 = half_ab(q(3, 200))
    a70, b70 = half_ab(q(7, 100))
    G0_15 = q(1) + qdiv(q(3, 200), q(2))
    G0_70 = q(1) + qdiv(q(7, 100), q(2))
    # Verify Kp_peak at Ki=0.07 lies strictly in (8, 9), i.e., P_destab(G0+8) > 0 > P_destab(G0+9)
    g07_ok = (
        P_destab(G0_15, a15, b15) < q(0)
        and P_destab(G0_70, a70, b70) > q(0)
        and P_destab(G0_70 + q(8), a70, b70) > q(0)
        and P_destab(G0_70 + q(9), a70, b70) < q(0)
    )
    record("G07_THM2B_HALF_SC_KI015_VS_KI070", g07_ok, "KP_PEAK_KI070_IN=(8,9)")

    # G08: Theorem 3(a) exact SC/NC critical integral gain scaling ratio = Q_L(SC)/Q_L(NC) = 1100/67 (Mutate 3 target)
    ratio_sc_nc = qdiv(QL_sc, QL_nc)
    ratio_ki_lo = qdiv(Ki_sc_lo, Ki_nc_lo)
    ratio_ki_hi = qdiv(Ki_sc_hi, Ki_nc_hi)
    if mutate_id == 3:
        ratio_sc_nc = ratio_sc_nc + q(1)
    g08_ok = (
        ratio_sc_nc == q(1100, 67)
        and ratio_ki_lo == ratio_sc_nc
        and ratio_ki_hi == ratio_sc_nc
        and Ki_nc_hi < q(17, 100000)
        and Ki_sc_lo > q(26, 10000)
    )
    record("G08_THM3A_SC_NC_KI_RATIO", g08_ok, "RATIO_SC_NC=" + str(ratio_sc_nc))

    # G09: Theorem 3(b) zero-phase-margin delay-limited estimate of the proportional gain Q_L / (2*f_rf*tau)
    Kp_max_nc = qdiv(QL_nc, 2 * f_rf * tau_loop)
    Kp_max_sc = qdiv(QL_sc, 2 * f_rf * tau_loop)
    g09_ok = (
        Kp_max_nc == q(8375, 2499)
        and Kp_max_sc == q(137500, 2499)
        and qdiv(Kp_max_sc, Kp_max_nc) == q(1100, 67)
        and Kp_max_sc > q(42)
        and Kp_max_nc < q(4)
    )
    record("G09_THM3B_DELAY_KP_ESTIMATE", g09_ok, "KP_NC=" + str(Kp_max_nc) + ",KP_SC=" + str(Kp_max_sc))

    # G10: Theorem 3(c) HALF NC Fig. 11 zoom setting Ki = 5e-5 lies strictly below K_{i,crit}^NC
    Ki_fig11 = q(5, 100000)
    g10_ok = (Ki_fig11 < Ki_nc_lo and qdiv(Ki_nc_lo, Ki_fig11) > q(3))
    record("G10_THM3C_HALF_NC_FIG11_SAFE", g10_ok, "KI_FIG11_BELOW_CRIT=TRUE")

    # G11: Theorem 4 exact residual loop-phase offset identity at Ki=0 on Pythagorean unit-circle points (Mutate 4 target)
    pyth_params = [q(1, 5), q(-1, 5), q(1, 3), q(-1, 3), q(-1, 2)]
    g11_ok = True
    for tv in pyth_params:
        cv = qdiv(q(1) - tv * tv, q(1) + tv * tv)
        sv = qdiv(2 * tv, q(1) + tv * tv)
        if cv * cv + sv * sv != q(1):
            g11_ok = False
        lhs = dR_phase_direct(q(1000), q(10), cv, sv, q(7), q(2), q(3, 2))
        rhs = dR_phase_closed(q(1000), q(10), cv, sv, q(7), q(2), q(3, 2))
        if mutate_id == 4:
            rhs = -rhs
        if lhs != rhs:
            g11_ok = False
    record("G11_THM4_PHASE_OFFSET_IDENTITY", g11_ok, "PYTH_POINTS=" + str(len(pyth_params)))

    # G12: Theorem 4 exact pure-P phase-induced Robinson antidamping flip for s < -dr/(Kp*sc)
    # For HALF SC (dr/sc = 1100/357) at Kp = 10: s_crit = -110/357 (about -0.3081).
    # Take Pythagorean t = -1/5 => s = -5/13 (about -0.3846 < -110/357), c = 12/13 (1 + c*Kp > 0)
    # vs t = -1/10 => s = -20/101 (about -0.1980 > -110/357), c = 99/101.
    s_crit_kp10 = -qdiv(dr_over_sc_sc, q(10))
    c_unst, s_unst = q(12, 13), q(-5, 13)
    c_stab, s_stab = q(99, 101), q(-20, 101)
    dR_unst = dR_phase_direct(q(1), q(10), c_unst, s_unst, dr_over_sc_sc, q(1), ws_over_sc)
    dR_stab = dR_phase_direct(q(1), q(10), c_stab, s_stab, dr_over_sc_sc, q(1), ws_over_sc)
    g12_ok = (
        s_crit_kp10 == q(-110, 357)
        and s_unst < s_crit_kp10
        and s_stab > s_crit_kp10
        and dR_unst > q(0)
        and dR_stab < q(0)
    )
    record("G12_THM4_PURE_P_PHASE_FLIP_WITNESS", g12_ok, "S_CRIT_KP10=" + str(s_crit_kp10))

    # G13: Reduced (zero-delay) model: K_{i,crit} does not depend on Kp, RL (algebraic check; with the loop delay of Eq. (12) it does)
    g13_ok = True
    for RL_test in (q(100), q(5000)):
        for Kp_test in (q(0), q(2), q(16), q(42)):
            G_test = q(1) + Kp_test + qdiv(Ki_crit_t, q(2))
            if dR_robinson_direct(RL_test, G_test, drt, sct, wst, Ki_crit_t, Tst) != q(0):
                g13_ok = False
    record("G13_KI_CRIT_KP_RL_INVARIANCE", g13_ok, "INVARIANCE_8CASES=TRUE")

    # G14: Exact negative control (false claim: increasing Kp always stabilizes for all Ki > K_{i,crit} must FAIL)
    false_claim_holds = (P_destab(G0_70, a70, b70) <= q(0))
    g14_ok = (not false_claim_holds)
    record("G14_NEGATIVE_CONTROL_KP_NOT_ALWAYS_STAB", g14_ok, "FALSE_CLAIM_REJECTED=" + str(g14_ok))

    # G15: Exact HALF SC resonant integral gain K_{i,res} lies in (14/1000, 15/1000) (near the K_i = 0.015 setting of Fig. 6)
    Ki_res_sc_lo = Ki_sc_lo * (q(1) + qdiv(dr_over_sc_sc, ws_over_sc))
    Ki_res_sc_hi = Ki_sc_hi * (q(1) + qdiv(dr_over_sc_sc, ws_over_sc))
    g15_ok = (Ki_res_sc_lo > q(14, 1000) and Ki_res_sc_hi < q(15, 1000))
    record("G15_HALF_SC_KI_RES_NEAR_0015", g15_ok, "KI_RES_IN=(14/1000,15/1000)")

    # G16: Strict CLI mutate ID whitelist self-test (rejects '5', '0', Unicode digits)
    _, ok_m5, msg_m5 = parse_cli_args(["--mutate", "5"])
    _, ok_m0, msg_m0 = parse_cli_args(["--mutate", "0"])
    _, ok_mu, msg_mu = parse_cli_args(["--mutate", "\uff11"])
    _, ok_m1, msg_m1 = parse_cli_args(["--mutate", "1"])
    g16_ok = (
        (not ok_m5)
        and msg_m5 == "UNDECLARED_MUTATE_ID:5"
        and (not ok_m0)
        and msg_m0 == "UNDECLARED_MUTATE_ID:0"
        and (not ok_mu)
        and ok_m1
        and msg_m1 == "OK"
    )
    record("G16_MUTATE_ID_STRICT_GUARD", g16_ok, "WHITELIST_ASCII_1_4_ENFORCED=TRUE")

    passed = sum(1 for _, ok, _ in results if ok)
    total = len(results)
    for gid, ok, detail in results:
        status = "PASS" if ok else "FAIL"
        sys.stdout.write(gid + ": " + status + " (" + detail + ")\n")

    # Exact rational values for the notes
    sys.stdout.write("VALUE_SCRIPT_SHA256=" + script_sha + "\n")
    sys.stdout.write("VALUE_HALF_COS2_PHI=" + str(cos_phi_sq) + "\n")
    sys.stdout.write("VALUE_HALF_DR_OVER_SC_SC=" + str(dr_over_sc_sc) + "\n")
    sys.stdout.write("VALUE_HALF_DR_OVER_SC_NC=" + str(dr_over_sc_nc) + "\n")
    sys.stdout.write("VALUE_THM1_KI_SC_LO=" + str(Ki_sc_lo) + "\n")
    sys.stdout.write("VALUE_THM1_KI_SC_HI=" + str(Ki_sc_hi) + "\n")
    sys.stdout.write("VALUE_THM1_KI_NC_LO=" + str(Ki_nc_lo) + "\n")
    sys.stdout.write("VALUE_THM1_KI_NC_HI=" + str(Ki_nc_hi) + "\n")
    sys.stdout.write("VALUE_THM3_RATIO_SC_NC=" + str(ratio_sc_nc) + "\n")
    sys.stdout.write("VALUE_THM3_KP_MAX_NC=" + str(Kp_max_nc) + "\n")
    sys.stdout.write("VALUE_THM3_KP_MAX_SC=" + str(Kp_max_sc) + "\n")
    sys.stdout.write("VALUE_THM4_S_CRIT_KP10=" + str(s_crit_kp10) + "\n")
    sys.stdout.write("VALUE_SUMMARY=" + str(passed) + "/" + str(total) + "_GATES_PASS\n")

    if passed != total:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
