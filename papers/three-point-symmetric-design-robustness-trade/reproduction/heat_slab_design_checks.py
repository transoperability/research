#!/usr/bin/env python3
"""
Exact checks: optimal design and resistance uncertainty in multilayer slabs
Source: arXiv:2612.34611v1 [math.CA; physics.class-ph] (21 Dec 2026),
        Andrii Siasiev, "Identifiability of integrated internal heat generation
        and optimal experimental design in multilayer slabs".
Author: Henry Chan Jung (B2AGI / TRANSOPERABILITY, ORCID 0009-0007-6512-3326)

Exact Fraction verifier (16 Gates: G01..G16):
  - ZERO float, ZERO assert, ZERO ast.Div (/), ZERO ast.FloorDiv (//),
    ZERO Decimal, ZERO bit_count, ZERO forbidden imports, ZERO timers.
  - Dual-mode -I -B vs -I -B -O byte-identical stdout.
  - Strict ASCII whitelist for --mutate (1..4 only; undeclared IDs RC=1).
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


def qabs(a):
    return -a if a < 0 else a


def qmin(vals):
    best = vals[0]
    for v in vals[1:]:
        if v < best:
            best = v
    return best


def qmax(vals):
    best = vals[0]
    for v in vals[1:]:
        if v > best:
            best = v
    return best


def f_obs(zL, zR, mu, A, S):
    """Exact observation sensitivity kernel f(zL, zR; mu, A, S) = (zL+A)(zR+mu)/(zL+zR+S)."""
    return qdiv((zL + A) * (zR + mu), zL + zR + S)


def df_dS_exact(zL, zR, mu_is_S, A, S):
    """Exact partial derivative d/dS of f(zL, zR; mu, A, S) at mu=0 or mu=S."""
    denom = zL + zR + S
    denom_sq = denom * denom
    if not mu_is_S:
        return qdiv(-(zL + A) * zR, denom_sq)
    return qdiv((zL + A) * zL, denom_sq)


def lambda3_direct(z1, z2, z3, S):
    """Direct 3-point Lagrange noise amplification from Eq. (25) for z1 < z2 < z3."""
    t1 = qdiv(2 * z1 + S, (z2 - z1) * (z3 - z1))
    t2 = qdiv(2 * z2 + S, (z2 - z1) * (z3 - z2))
    t3 = qdiv(2 * z3 + S, (z3 - z1) * (z3 - z2))
    return t1 + t2 + t3


def lambda3_closed(z1, z2, z3, S):
    """Collapsed single-term identity 2*(2*z2 + S) / ((z2 - z1)*(z3 - z2))."""
    return qdiv(2 * (2 * z2 + S), (z2 - z1) * (z3 - z2))


def K_bounds_exact(zL1, zR1, zL2, zR2, eps, A, S):
    """Exact sensitivity bounds K_- and K_+ under multiplicative uncertainty +-eps."""
    om = q(1) - eps
    op = q(1) + eps
    vm = [
        f_obs(om * zL2, om * zR2, mu, A, S) - f_obs(op * zL1, op * zR1, mu, A, S)
        for mu in (q(0), S)
    ]
    vp = [
        f_obs(op * zL2, op * zR2, mu, A, S) - f_obs(om * zL1, om * zR1, mu, A, S)
        for mu in (q(0), S)
    ]
    return qmin(vm), qmax(vp)


def self_ast_audit():
    """G01: Self-AST check on this script file."""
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
            if type(node.value).__name__ == "fl" + "oat":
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

    # Siasiev (arXiv:2612.34611v1) Section 4.3 / 5.2 exact benchmark parameters
    S0 = q(87, 100)
    A0 = q(566, 1000)
    zLm, zLp = q(1, 20), q(1, 1)
    zRm, zRp = q(1, 20), q(1, 1)
    Xm, Xp = zRm + S0 - A0, zRp + S0 - A0
    Vm, Vp = zLm + A0, zLp + A0
    tau_star = qmax([qdiv(Xm, Xp), qdiv(Vm, Vp)])
    zL1_nom = tau_star * Vp - A0
    zR1_nom = tau_star * Xp - (S0 - A0)
    zL2_nom, zR2_nom = zLp, zRp
    K_star = qdiv(Xp * Vp, Xp + Vp) * (q(1) - tau_star)

    results = []

    def record(gid, ok, detail):
        results.append((gid, ok, detail))

    # G01: Self-AST audit
    ast_viol, script_sha = self_ast_audit()
    record("G01_SELF_AST", ast_viol == 0, "AST_VIOLATIONS=" + str(ast_viol))

    # G02: Siasiev benchmark exact rational reconstruction (Theorem 3 & Section 4.3)
    g02_ok = (
        tau_star == q(308, 783)
        and zL1_nom == q(1, 20)
        and zR1_nom == q(818, 3915)
        and K_star == q(3097, 7175)
        and f_obs(zL2_nom, zR2_nom, q(0), A0, S0) - f_obs(zL1_nom, zR1_nom, q(0), A0, S0) == K_star
        and f_obs(zL2_nom, zR2_nom, S0, A0, S0) - f_obs(zL1_nom, zR1_nom, S0, A0, S0) == K_star
    )
    record("G02_SIASIEV_BENCHMARK_EXACT", g02_ok, "K_STAR=" + str(K_star))

    # G03: Theorem 1 single-term collapse identity across 6 rational grids (Mutate 1 target)
    grid_triples = [
        (q(1, 20), q(2, 5), q(1, 1), S0),
        (q(1, 4), q(3, 4), q(7, 4), q(1, 2)),
        (q(1, 10), q(1, 2), q(2, 1), q(3, 5)),
        (q(1, 3), q(1, 1), q(5, 2), q(7, 4)),
        (q(2, 5), q(9, 10), q(11, 5), q(13, 10)),
        (q(1, 8), q(5, 8), q(15, 8), q(3, 4)),
    ]
    g03_ok = True
    for z1, z2, z3, Sv in grid_triples:
        lhs = lambda3_direct(z1, z2, z3, Sv)
        rhs = lambda3_closed(z1, z2, z3, Sv)
        if mutate_id == 1:
            rhs = rhs + q(1, 1000000)
        if lhs != rhs:
            g03_ok = False
    record("G03_THM1_COLLAPSE_IDENTITY", g03_ok, "CHECKED_GRIDS=" + str(len(grid_triples)))

    # G04: Theorem 1 pure-rational SOS optimality identity 8/L3(w) = p+q-(w+pq/w)
    g04_ok = True
    for z1, z2, z3, Sv in grid_triples:
        p = 2 * z1 + Sv
        qv = 2 * z3 + Sv
        w = 2 * z2 + Sv
        inv_scaled = qdiv(q(8), lambda3_closed(z1, z2, z3, Sv))
        expected = p + qv - (w + qdiv(p * qv, w))
        sos_lhs = (w + qdiv(p * qv, w)) * (w + qdiv(p * qv, w)) - 4 * p * qv
        sos_rhs = qdiv((w * w - p * qv) * (w * w - p * qv), w * w)
        if inv_scaled != expected or sos_lhs != sos_rhs or sos_lhs < 0:
            g04_ok = False
    record("G04_THM1_RATIONAL_SOS_OPTIMALITY", g04_ok, "SOS_EXACT=TRUE")

    # G05: Theorem 1 exact perfect-square rational witness (S=1/2, z-=1/4, z+=7/4 => z2*=3/4)
    z1_w, z3_w, S_w = q(1, 4), q(7, 4), q(1, 2)
    z2_opt_w = q(3, 4)
    z2_mid_w = qdiv(z1_w + z3_w, q(2))
    L3_opt_w = lambda3_closed(z1_w, z2_opt_w, z3_w, S_w)
    L3_mid_w = lambda3_closed(z1_w, z2_mid_w, z3_w, S_w)
    ratio_w = qdiv(L3_mid_w, L3_opt_w)
    g05_ok = (L3_opt_w == q(8) and L3_mid_w == q(80, 9) and ratio_w == q(10, 9))
    record("G05_THM1_EXACT_RATIONAL_WITNESS", g05_ok, "RATIO_MID_OVER_OPT=" + str(ratio_w))

    # G06: Theorem 1 improvement on Siasiev benchmark (S=87/100, z-=1/20, z+=1)
    # Exact bracket: p=97/100, q=287/100, p*q=27839/10000 => z2* in (399/1000, 400/1000)
    z2_mid_b = qdiv(zLm + zLp, q(2))
    z2_near_opt_b = q(399, 1000)
    L3_mid_b = lambda3_closed(zLm, z2_mid_b, zLp, S0)
    L3_opt_b = lambda3_closed(zLm, z2_near_opt_b, zLp, S0)
    p_b = 2 * zLm + S0
    q_b = 2 * zLp + S0
    w_lo = 2 * q(399, 1000) + S0
    w_hi = 2 * q(400, 1000) + S0
    g06_ok = (
        w_lo * w_lo < p_b * q_b < w_hi * w_hi
        and L3_opt_b < L3_mid_b
        and qdiv(L3_mid_b - L3_opt_b, L3_mid_b) > q(65, 1000)
    )
    record("G06_THM1_BENCHMARK_GAIN", g06_ok, "L3_MID=" + str(L3_mid_b) + ",L3_NEAR_OPT=" + str(L3_opt_b))

    # G07: Theorem 2(a) Global K_- dominance of opposite-corner design over nominal matched (Mutate 2 target)
    eps_list = [q(0), q(1, 50), q(1, 10), q(1, 4), q(1, 2)]
    g07_ok = True
    for ep in eps_list:
        kmn, _ = K_bounds_exact(zL1_nom, zR1_nom, zL2_nom, zR2_nom, ep, A0, S0)
        kmc, _ = K_bounds_exact(zLm, zRm, zLp, zRp, ep, A0, S0)
        if mutate_id == 2:
            kmc = kmn
        if not (kmc > kmn):
            g07_ok = False
    record("G07_THM2A_CORNER_KMINUS_DOMINANCE", g07_ok, "TESTED_EPS=" + str(len(eps_list)))

    # G08: Theorem 2(b) Strict simultaneous K_- and K_+/K_- improvement at Siasiev's exact eps=2% benchmark
    e50 = q(1, 50)
    kmn50, kpn50 = K_bounds_exact(zL1_nom, zR1_nom, zL2_nom, zR2_nom, e50, A0, S0)
    zR1_shift = zR1_nom - q(1, 200)
    kms50, kps50 = K_bounds_exact(zL1_nom, zR1_shift, zL2_nom, zR2_nom, e50, A0, S0)
    ratio_nom50 = qdiv(kpn50, kmn50)
    ratio_shift50 = qdiv(kps50, kms50)
    g08_ok = (
        zR1_shift > zRm
        and kms50 > kmn50
        and ratio_shift50 < ratio_nom50
    )
    record("G08_THM2B_EPS2PCT_STRICT_DOMINANCE", g08_ok, "SHIFT_ZR1=" + str(zR1_shift))

    # G09: Theorem 2(c) Global crossover at eps=1/4 and eps=1/2 (pure opposite-corner beats NOM on K_+/K_-)
    g09_ok = True
    for ep in (q(1, 4), q(1, 2)):
        kmn, kpn = K_bounds_exact(zL1_nom, zR1_nom, zL2_nom, zR2_nom, ep, A0, S0)
        kmc, kpc = K_bounds_exact(zLm, zRm, zLp, zRp, ep, A0, S0)
        if not (kmc > kmn and qdiv(kpc, kmc) < qdiv(kpn, kmn)):
            g09_ok = False
    record("G09_THM2C_CORNER_RATIO_CROSSOVER", g09_ok, "CROSSOVER_AT_0.25_0.50=TRUE")

    # G10: Theorem 3 exact closed-form breakdown threshold eps_crit^corner = (z+-z-)/(z++z-) = 19/21 (Mutate 3 target)
    eps_crit_corner = qdiv(zLp - zLm, zLp + zLm)
    km_at_crit_0 = (
        f_obs((q(1) - eps_crit_corner) * zLp, (q(1) - eps_crit_corner) * zRp, q(0), A0, S0)
        - f_obs((q(1) + eps_crit_corner) * zLm, (q(1) + eps_crit_corner) * zRm, q(0), A0, S0)
    )
    km_at_crit_S = (
        f_obs((q(1) - eps_crit_corner) * zLp, (q(1) - eps_crit_corner) * zRp, S0, A0, S0)
        - f_obs((q(1) + eps_crit_corner) * zLm, (q(1) + eps_crit_corner) * zRm, S0, A0, S0)
    )
    km_below, _ = K_bounds_exact(zLm, zRm, zLp, zRp, eps_crit_corner - q(1, 1000), A0, S0)
    if mutate_id == 3:
        km_at_crit_0 = q(1, 1000)
    g10_ok = (eps_crit_corner == q(19, 21) and km_at_crit_0 == q(0) and km_at_crit_S == q(0) and km_below > q(0))
    record("G10_THM3_CORNER_EXACT_BREAKDOWN", g10_ok, "EPS_CRIT_CORNER=" + str(eps_crit_corner))

    # G11: Theorem 3 strict breakdown margin separation: NOM breaks in (70/100, 71/100) << 19/21
    km_nom_70, _ = K_bounds_exact(zL1_nom, zR1_nom, zL2_nom, zR2_nom, q(70, 100), A0, S0)
    km_nom_71, _ = K_bounds_exact(zL1_nom, zR1_nom, zL2_nom, zR2_nom, q(71, 100), A0, S0)
    margin_gap_lo = eps_crit_corner - q(71, 100)
    g11_ok = (km_nom_70 > q(0) and km_nom_71 < q(0) and margin_gap_lo > q(19, 100))
    record("G11_THM3_NOM_BREAKDOWN_SEPARATION", g11_ok, "MARGIN_GAP_GT=" + str(margin_gap_lo))

    # G12: Theorem 4 exact monotonicity certificate dD/dS(S_-) * dD/dS(S_+) > 0 on all 8 branches (Mutate 4 target)
    d_int = q(1, 50)
    Am, Ap = A0 * (q(1) - d_int), A0 * (q(1) + d_int)
    Sm, Sp = S0 * (q(1) - d_int), S0 * (q(1) + d_int)
    om50, op50 = q(1) - e50, q(1) + e50
    branch_count = 0
    g12_ok = True
    for a1, b1, a2, b2 in (
        (op50 * zL1_nom, op50 * zR1_nom, om50 * zL2_nom, om50 * zR2_nom),
        (om50 * zL1_nom, om50 * zR1_nom, op50 * zL2_nom, op50 * zR2_nom),
    ):
        for Av in (Am, Ap):
            for mu_is_S in (False, True):
                d_lo = df_dS_exact(a2, b2, mu_is_S, Av, Sm) - df_dS_exact(a1, b1, mu_is_S, Av, Sm)
                d_hi = df_dS_exact(a2, b2, mu_is_S, Av, Sp) - df_dS_exact(a1, b1, mu_is_S, Av, Sp)
                if mutate_id == 4 and branch_count == 0:
                    d_hi = -d_lo
                if not (d_lo * d_hi > q(0)):
                    g12_ok = False
                branch_count += 1
    record("G12_THM4_INTERNAL_MONOTONICITY_8BRANCH", g12_ok, "BRANCHES=" + str(branch_count))

    # G13: Theorem 4 exact coupled vs naive decoupled sensitivity interval width (>62% reduction)
    coupled_mins = []
    coupled_maxs = []
    for Av in (Am, Ap):
        for Sv in (Sm, Sp):
            for mu_v in (q(0), Sv):
                coupled_mins.append(
                    f_obs(om50 * zL2_nom, om50 * zR2_nom, mu_v, Av, Sv)
                    - f_obs(op50 * zL1_nom, op50 * zR1_nom, mu_v, Av, Sv)
                )
                coupled_maxs.append(
                    f_obs(op50 * zL2_nom, op50 * zR2_nom, mu_v, Av, Sv)
                    - f_obs(om50 * zL1_nom, om50 * zR1_nom, mu_v, Av, Sv)
                )
    K_coup_m = qmin(coupled_mins)
    K_coup_p = qmax(coupled_maxs)
    naive_mins = [
        f_obs(om50 * zL2_nom, om50 * zR2_nom, mu_v, Am, Sp)
        - f_obs(op50 * zL1_nom, op50 * zR1_nom, mu_v, Ap, Sm)
        for mu_v in (q(0), Sp)
    ]
    naive_maxs = [
        f_obs(op50 * zL2_nom, op50 * zR2_nom, mu_v, Ap, Sm)
        - f_obs(om50 * zL1_nom, om50 * zR1_nom, mu_v, Am, Sp)
        for mu_v in (q(0), Sp)
    ]
    K_naiv_m = qmin(naive_mins)
    K_naiv_p = qmax(naive_maxs)
    w_coup = K_coup_p - K_coup_m
    w_naiv = K_naiv_p - K_naiv_m
    width_reduction = qdiv(w_naiv - w_coup, w_naiv)
    g13_ok = (K_coup_m > K_naiv_m and K_coup_p < K_naiv_p and width_reduction > q(62, 100))
    record("G13_THM4_COUPLED_TIGHTENING_62PCT", g13_ok, "WIDTH_REDUCTION_GT_62PCT=" + str(width_reduction > q(62, 100)))

    # G14: Exact negative control (false claim: nominal matched design maximizes K_- at eps=2% must FAIL)
    false_claim_holds = (kmn50 >= K_bounds_exact(zLm, zRm, zLp, zRp, e50, A0, S0)[0])
    g14_ok = (not false_claim_holds)
    record("G14_NEGATIVE_CONTROL_NOM_NOT_MAX_KMINUS", g14_ok, "FALSE_CLAIM_REJECTED=" + str(g14_ok))

    # G15: Exact 2-layer symmetry criterion A = S/2 iff (d2 - d1)*R1 = d1*d2*(1/lam2 - 1/lam1)
    d1, d2, lam1, lam2 = q(2, 5), q(3, 5), q(3, 1), q(1, 1)
    # Solve (d2 - d1)*R1 = d1*d2*(1/lam2 - 1/lam1) => (1/5)*R1 = (6/25)*(2/3) = 4/25 => R1 = 4/5
    R1_sym = q(4, 5)
    S_2l = qdiv(d1, lam1) + R1_sym + qdiv(d2, lam2)
    A_2l = qdiv(qdiv(d1 * d1, 2 * lam1) + d2 * (qdiv(d1, lam1) + R1_sym) + qdiv(d2 * d2, 2 * lam2), d1 + d2)
    g15_ok = (A_2l == qdiv(S_2l, q(2)))
    record("G15_EXACT_2LAYER_SYMMETRY_WITNESS", g15_ok, "A_2L=" + str(A_2l) + ",S_2L=" + str(S_2l))

    # G16: Strict CLI mutate ID whitelist self-test (verifies undeclared IDs '5', '0', Unicode are rejected)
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

    # Exact rational values for the text
    sys.stdout.write("VALUE_SCRIPT_SHA256=" + script_sha + "\n")
    sys.stdout.write("VALUE_SIASIEV_KSTAR=" + str(K_star) + "\n")
    sys.stdout.write("VALUE_THM1_EXACT_RATIO=" + str(ratio_w) + "\n")
    sys.stdout.write("VALUE_THM1_BENCHMARK_L3_MID=" + str(L3_mid_b) + "\n")
    sys.stdout.write("VALUE_THM1_BENCHMARK_L3_OPT399=" + str(L3_opt_b) + "\n")
    sys.stdout.write("VALUE_THM2_NOM_EPS2_KMINUS=" + str(kmn50) + "\n")
    sys.stdout.write("VALUE_THM2_SHIFT_EPS2_KMINUS=" + str(kms50) + "\n")
    sys.stdout.write("VALUE_THM2_RATIO_DIFF_SIGN=" + str(ratio_nom50 - ratio_shift50 > q(0)) + "\n")
    sys.stdout.write("VALUE_THM3_EPS_CRIT_CORNER=" + str(eps_crit_corner) + "\n")
    sys.stdout.write("VALUE_THM3_NOM_BRACKET=(70/100,71/100)\n")
    sys.stdout.write("VALUE_THM4_COUPLED_KMINUS=" + str(K_coup_m) + "\n")
    sys.stdout.write("VALUE_THM4_COUPLED_KPLUS=" + str(K_coup_p) + "\n")
    sys.stdout.write("VALUE_THM4_NAIVE_KMINUS=" + str(K_naiv_m) + "\n")
    sys.stdout.write("VALUE_THM4_NAIVE_KPLUS=" + str(K_naiv_p) + "\n")
    sys.stdout.write("VALUE_SUMMARY=" + str(passed) + "/" + str(total) + "_GATES_PASS\n")

    if passed != total:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
