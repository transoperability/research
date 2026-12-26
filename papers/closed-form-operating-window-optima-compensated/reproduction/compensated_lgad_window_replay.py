"""
Independent exact-rational replay of the compensated-LGAD window results (physics.ins-det)
Primary Source: S. Galletto et al., "How to operate a compensated LGAD",
arXiv:2612.36960v1 (22 Dec 2026) / JINST 21 (2026) C08012.
Scope:
  Strictly Sec. 3 uniform gain-layer exponential removal model (Eq. 3.3);
  2D TCAD & bulk depletion outside scope; cites Sola et al. (2022) lineage.

Pure-stdlib contract:
  - Imports ONLY: ast, fractions.Fraction, hashlib, sys
  - ZERO /, //, %, /=, //=, %=, assert, try, float, round, math, Decimal,
    divmod, timers, int.bit_count, float literals
  - Dual-mode deterministic: python3 -I -B vs python3 -I -B -O (DIFF_RC=0)
  - Mutation suite: --mutate 1..4 (RC=1) + undeclared --mutate IDs (RC=1)
  - Semantic negative control: --negative (RC=1 at mathematical gate C01)
"""

import ast
from fractions import Fraction
import hashlib
import sys


def frac_div(num, den):
    """Exact rational quotient without using the / operator."""
    if isinstance(num, Fraction) and isinstance(den, Fraction):
        return Fraction(num.numerator * den.denominator, num.denominator * den.numerator)
    if isinstance(num, Fraction):
        return Fraction(num.numerator, num.denominator * den)
    if isinstance(den, Fraction):
        return Fraction(num * den.denominator, den.numerator)
    return Fraction(num, den)


def pow_frac(base, exp):
    """Exact non-negative integer power of a Fraction or int."""
    acc = Fraction(1, 1)
    b = Fraction(base) if not isinstance(base, Fraction) else base
    for _ in range(exp):
        acc = acc * b
    return acc


def pow_int(base, exp):
    """Exact non-negative integer power via binary exponentiation (no // or %)."""
    return base ** exp


def parse_cli_args(argv):
    """Parse --mutate <id> and --negative strictly without try/except."""
    mutate_id = None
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
                return ("ERROR_MISSING_MUTATE_ARG", False)
            val = argv[i + 1]
            if val not in ("1", "2", "3", "4"):
                return ("ERROR_UNDECLARED_MUTATE:" + val, False)
            mutate_id = int(val)
            i = i + 2
        else:
            return ("ERROR_UNKNOWN_ARG:" + tok, False)
    return (mutate_id, negative_mode)


def gate_c00_ast_self_audit(script_path):
    """C00: AST self-audit of this verifier source file."""
    f = open(script_path, "r", encoding="utf-8")
    source = f.read()
    f.close()
    tree = ast.parse(source)

    banned_imports = (
        "math",
        "cmath",
        "decimal",
        "random",
        "time",
        "datetime",
        "timeit",
        "numpy",
        "scipy",
        "sympy",
        "mpmath",
    )
    banned_names = (
        "fl" + "oat",
        "ro" + "und",
        "div" + "mod",
        "Dec" + "imal",
    )
    banned_attrs = (
        "bit_" + "count",
    )
    banned_binops = (ast.Div, ast.FloorDiv, ast.Mod)

    hits = 0
    for node in ast.walk(tree):
        if isinstance(node, (ast.Assert, ast.Try)):
            hits = hits + 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_binops):
            hits = hits + 1
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_binops):
            hits = hits + 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in banned_imports:
                    hits = hits + 1
        elif isinstance(node, ast.ImportFrom):
            if node.module is not None:
                root = node.module.split(".")[0]
                if root in banned_imports:
                    hits = hits + 1
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                hits = hits + 1
        elif isinstance(node, ast.Attribute):
            if node.attr in banned_attrs:
                hits = hits + 1
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ == "fl" + "oat":
                hits = hits + 1

    ok = hits == 0
    detail = "ast_hits=" + str(hits)
    return (ok, detail)


def gate_c01_four_scenarios_and_fig1_boundary(mutate_id, negative_mode):
    """
    C01: Exact Eq. (3.3) four-scenario trichotomy for N_eff(u) = A*u - D*u^k
    with A=3, D=2 (Galletto et al. Fig. 1) and detuned Scenario 4 (r=3/4).
    W122 --negative control is semantically attached here.
    """
    A = Fraction(3, 1)
    D = Fraction(2, 1)
    ok = True

    # Scenario 1 (k < 1): faster decay than standard LGAD & type inversion.
    # k = 1/2: u = v^2, N(v^2) = 3*v^2 - 2*v.
    v_inv = frac_div(D, A)  # 2/3
    u_inv_half = pow_frac(v_inv, 2)  # 4/9
    if u_inv_half != Fraction(4, 9):
        ok = False
    n_at_inv = A * u_inv_half - D * v_inv
    if n_at_inv != Fraction(0, 1):
        ok = False
    # Below inversion (v = 1/3 => u = 1/9): strictly negative (n-type inverted).
    n_below = A * Fraction(1, 9) - D * Fraction(1, 3)
    if n_below != Fraction(-1, 3) or not (n_below < Fraction(0, 1)):
        ok = False
    # Fig. 1 k = 7/10: u_inv^(3/10) = 2/3 => u_inv^3 = (2/3)^10 = 1024/59049.
    rhs_07 = pow_frac(Fraction(2, 3), 10)
    if rhs_07 != Fraction(1024, 59049):
        ok = False
    lo_07 = Fraction(258, 1000)
    hi_07 = Fraction(259, 1000)
    if not (pow_frac(lo_07, 3) < rhs_07 and rhs_07 < pow_frac(hi_07, 3)):
        ok = False

    # Scenario 2 (k = 1): N(u) = (A - D)*u = u identically.
    for num in (1, 2, 3, 5, 7, 9):
        u = Fraction(num, 10)
        if A * u - D * u != u:
            ok = False

    # Scenario 3 (1 < k <= A/D): critical boundary k = A/D = 3/2 (Fig. 1).
    # Derivative at u=1: N'(1) = A - k*D = 3 - (3/2)*2 = 0.
    k_crit = frac_div(A, D)
    if k_crit != Fraction(3, 2):
        ok = False
    if A - k_crit * D != Fraction(0, 1):
        ok = False
    # For u = z^2 in (0, 1), N_{3/2}(z^2) = 3*z^2 - 2*z^3 > z^2 = u (strictly slower decay).
    for num in (1, 2, 3, 4, 5, 6, 7, 8, 9):
        z = Fraction(num, 10)
        u = pow_frac(z, 2)
        n_s3 = A * u - D * pow_frac(z, 3)
        if not (u < n_s3 and n_s3 < Fraction(1, 1)):
            ok = False

    # Scenario 4 (k > A/D): Fig. 1 un-detuned k=2, A=3, D=2 overshoots above 1.
    # Peak at u = A / (2*D) = 3/4, N(3/4) = 9/8 > 1.
    u_peak_un = frac_div(A, 2 * D)
    n_peak_un = A * u_peak_un - D * pow_frac(u_peak_un, 2)
    if u_peak_un != Fraction(3, 4) or n_peak_un != Fraction(9, 8):
        ok = False
    overshoot_target = Fraction(1, 1)
    if negative_mode:
        # Semantic negative control: falsely claim un-detuned Scenario 4 stays <= 1.
        if not (n_peak_un <= overshoot_target):
            ok = False
    else:
        if not (n_peak_un > overshoot_target):
            ok = False

    # Detuned Fig. 1 k=2, r=3/4: A=3, D=9/4 => peak N(2/3)=1, exit N(1/3)=3/4.
    D_det = Fraction(9, 4)
    if mutate_id == 1:
        D_det = Fraction(8, 4)  # Corrupted donor dose breaks peak=1 & exit=3/4
    n_init_det = A - D_det
    n_peak_det = A * Fraction(2, 3) - D_det * pow_frac(Fraction(2, 3), 2)
    n_exit_det = A * Fraction(1, 3) - D_det * pow_frac(Fraction(1, 3), 2)
    if n_init_det != Fraction(3, 4) or n_peak_det != Fraction(1, 1) or n_exit_det != Fraction(3, 4):
        ok = False

    detail = "S1_uinv=4/9+k07_in_(0.258,0.259)+S3_kcrit=3/2+S4_peak=9/8_detuned_exit=1/3"
    return (ok, detail)


def gate_c02_universal_k2_family_vieta_and_ceiling_gap(mutate_id):
    """
    C02: Universal closed-form k=2 optimal family over 15 rational s in (0, 1):
      r = 1 - s^2, t* = 1/(1+s), A* = 2(1+s), D* = (1+s)^2, u_end* = (1-s)/(1+s),
      Vieta law: u_end* * D* = r,
      Doping-ceiling gap: u_end* - r/A* = (1 - s)^2 / (2*(1 + s)) > 0.
    """
    s_values = (
        Fraction(1, 10),
        Fraction(1, 8),
        Fraction(1, 6),
        Fraction(1, 5),
        Fraction(1, 4),
        Fraction(1, 3),
        Fraction(2, 5),
        Fraction(1, 2),
        Fraction(3, 5),
        Fraction(2, 3),
        Fraction(3, 4),
        Fraction(4, 5),
        Fraction(5, 6),
        Fraction(7, 8),
        Fraction(9, 10),
    )
    ok = True
    for s in s_values:
        r = Fraction(1, 1) - pow_frac(s, 2)
        t_star = frac_div(Fraction(1, 1), Fraction(1, 1) + s)
        A_star = Fraction(2, 1) * (Fraction(1, 1) + s)
        D_star = pow_frac(Fraction(1, 1) + s, 2)
        u_end = frac_div(Fraction(1, 1) - s, Fraction(1, 1) + s)

        if mutate_id == 2 and s == Fraction(1, 2):
            u_end = u_end + Fraction(1, 100)  # Perturb optimal exit survival

        # Boundary & peak checks
        n_at_1 = A_star - D_star
        n_at_t = A_star * t_star - D_star * pow_frac(t_star, 2)
        n_at_end = A_star * u_end - D_star * pow_frac(u_end, 2)
        if n_at_1 != r or n_at_t != Fraction(1, 1) or n_at_end != r:
            ok = False

        # Vieta survival-compression law: u_end* * D* = r
        if u_end * D_star != r:
            ok = False

        # Exact doping-ceiling gap: u_end* - r/A* = (1-s)^2 / (2(1+s)) > 0
        u_uncomp = frac_div(r, A_star)
        gap_lhs = u_end - u_uncomp
        gap_rhs = frac_div(pow_frac(Fraction(1, 1) - s, 2), Fraction(2, 1) * (Fraction(1, 1) + s))
        if gap_lhs != gap_rhs or not (gap_lhs > Fraction(0, 1)):
            ok = False

        # Specific Galletto Fig. 1 check at s = 1/2
        if s == Fraction(1, 2):
            compression = frac_div(u_end, r)
            if compression != Fraction(4, 9) or gap_lhs != Fraction(1, 12):
                ok = False

    detail = "universal_k2_15s_exact+vieta_uend_D_eq_r+gap_s12=1/12+comp_s12=4/9"
    return (ok, detail)


def gate_c03_pure_integer_fluence_amplification_brackets(mutate_id):
    """
    C03: Pure-integer power proofs of k=2 fluence amplification A(s) = ln((1+s)/(1-s)) / ln(1/(1-s^2)):
      - s = 1/2 (r = 3/4):   3^481 > 4^381 and 3^482 < 4^382  => A(1/2) in (3.81, 3.82)
      - s = 1/4 (r = 15/16): 5^100*15^791 > 3^100*16^791 and < at 792 => A(1/4) in (7.91, 7.92)
      - s = 1/5 (r = 24/25): 3^100*24^993 > 2^100*25^993 and < at 994 => A(1/5) in (9.93, 9.94)
      - Asymptotic upper envelope A(s) < 2/s strictly verified in pure integers.
    """
    ok = True

    # s = 1/2: ln(3)/ln(4/3) in (381/100, 382/100)
    lo_exp_half = 481
    if mutate_id == 3:
        lo_exp_half = 480  # weakened lower exponent must make the gate fail
        if not (pow_int(3, 481) > pow_int(4, 382)):
            ok = False
    if not (pow_int(3, lo_exp_half) > pow_int(4, 381)):
        ok = False
    if not (pow_int(3, 482) < pow_int(4, 382)):
        ok = False
    # Asymptotic bound A(1/2) < 2/(1/2) = 4 <=> 3^5 < 4^4 (243 < 256)
    if not (pow_int(3, 5) < pow_int(4, 4)):
        ok = False

    # s = 1/4: ln(5/3)/ln(16/15) in (791/100, 792/100)
    if not (pow_int(5, 100) * pow_int(15, 791) > pow_int(3, 100) * pow_int(16, 791)):
        ok = False
    if not (pow_int(5, 100) * pow_int(15, 792) < pow_int(3, 100) * pow_int(16, 792)):
        ok = False
    # Asymptotic bound A(1/4) < 8 <=> 5 * 15^8 < 3 * 16^8
    if not (5 * pow_int(15, 8) < 3 * pow_int(16, 8)):
        ok = False

    # s = 1/5: ln(3/2)/ln(25/24) in (993/100, 994/100)
    if not (pow_int(3, 100) * pow_int(24, 993) > pow_int(2, 100) * pow_int(25, 993)):
        ok = False
    if not (pow_int(3, 100) * pow_int(24, 994) < pow_int(2, 100) * pow_int(25, 994)):
        ok = False
    # Asymptotic bound A(1/5) < 10 <=> 3 * 24^10 < 2 * 25^10
    if not (3 * pow_int(24, 10) < 2 * pow_int(25, 10)):
        ok = False

    detail = "A(1/2)_in_(381/100,382/100)+A(1/4)_in_(791/100,792/100)+A(1/5)_in_(993/100,994/100)"
    return (ok, detail)


def gate_c04_general_fk_peak_identities():
    """
    C04: Exact algebraic peak identities for f_k(w) = (k*w - w^k)/(k - 1):
      - k = 2:   1 - f_2(w) = (w - 1)^2
      - k = 3:   2 - 2*f_3(w) = (w - 1)^2 * (w + 2)
      - k = 4:   3 - 3*f_4(w) = (w - 1)^2 * (w^2 + 2*w + 3)
      - k = 5:   4 - 4*f_5(w) = (w - 1)^2 * (w^3 + 2*w^2 + 3*w + 4)
      - k = 3/2 (w = z^2): 1 - f_{3/2}(z^2) = (z - 1)^2 * (2*z + 1)
      - k = 5/4 (w = z^4): 1 - f_{5/4}(z^4) = (z - 1)^2 * (4*z^3 + 3*z^2 + 2*z + 1)
    """
    grid = (
        Fraction(1, 5),
        Fraction(1, 3),
        Fraction(1, 2),
        Fraction(2, 3),
        Fraction(4, 5),
        Fraction(1, 1),
        Fraction(6, 5),
        Fraction(5, 4),
        Fraction(4, 3),
        Fraction(3, 2),
        Fraction(2, 1),
        Fraction(5, 2),
    )
    ok = True
    for w in grid:
        w1_sq = pow_frac(w - Fraction(1, 1), 2)

        # k = 2
        f2 = Fraction(2, 1) * w - pow_frac(w, 2)
        if Fraction(1, 1) - f2 != w1_sq:
            ok = False

        # k = 3
        lhs3 = Fraction(2, 1) - (Fraction(3, 1) * w - pow_frac(w, 3))
        rhs3 = w1_sq * (w + Fraction(2, 1))
        if lhs3 != rhs3 or lhs3 < Fraction(0, 1):
            ok = False

        # k = 4
        lhs4 = Fraction(3, 1) - (Fraction(4, 1) * w - pow_frac(w, 4))
        rhs4 = w1_sq * (pow_frac(w, 2) + Fraction(2, 1) * w + Fraction(3, 1))
        if lhs4 != rhs4 or lhs4 < Fraction(0, 1):
            ok = False

        # k = 5
        lhs5 = Fraction(4, 1) - (Fraction(5, 1) * w - pow_frac(w, 5))
        rhs5 = w1_sq * (
            pow_frac(w, 3) + Fraction(2, 1) * pow_frac(w, 2) + Fraction(3, 1) * w + Fraction(4, 1)
        )
        if lhs5 != rhs5 or lhs5 < Fraction(0, 1):
            ok = False

        # k = 3/2 (z = w)
        f32 = Fraction(3, 1) * pow_frac(w, 2) - Fraction(2, 1) * pow_frac(w, 3)
        rhs32 = w1_sq * (Fraction(2, 1) * w + Fraction(1, 1))
        if Fraction(1, 1) - f32 != rhs32 or rhs32 < Fraction(0, 1):
            ok = False

        # k = 5/4 (z = w)
        f54 = Fraction(5, 1) * pow_frac(w, 4) - Fraction(4, 1) * pow_frac(w, 5)
        rhs54 = w1_sq * (
            Fraction(4, 1) * pow_frac(w, 3)
            + Fraction(3, 1) * pow_frac(w, 2)
            + Fraction(2, 1) * w
            + Fraction(1, 1)
        )
        if Fraction(1, 1) - f54 != rhs54 or rhs54 < Fraction(0, 1):
            ok = False

    detail = "exact_peak_identities_k_in_{2,3,4,5,3/2,5/4}_12pts"
    return (ok, detail)


def eval_f54(z):
    return Fraction(5, 1) * pow_frac(z, 4) - Fraction(4, 1) * pow_frac(z, 5)


def eval_f32(z):
    return Fraction(3, 1) * pow_frac(z, 2) - Fraction(2, 1) * pow_frac(z, 3)


def eval_f3(w):
    return Fraction(1, 2) * (Fraction(3, 1) * w - pow_frac(w, 3))


def gate_c05_k54_witness_and_brackets(mutate_id):
    """
    C05: Exact k = 5/4 (r = 3/4) witness and certified rational brackets:
      - Exact witness: f_{5/4}((4/5)^4) = 2304/3125 < 3/4
      - z_- in (806/1000, 807/1000), z_+ in (1138/1000, 1139/1000)
      - u_end*(5/4) = (z_-/z_+)^4 in (250/1000, 253/1000)
      - A*(5/4) = 5*z_+^4 in (838/100, 842/100), D*(5/4) = A* - 3/4 in (763/100, 767/100)
    """
    r = Fraction(3, 4)
    ok = True

    # Exact witness at z = 4/5
    w_exact = eval_f54(Fraction(4, 5))
    if w_exact != Fraction(2304, 3125) or not (w_exact < r):
        ok = False

    # Certified root brackets on strictly monotone branches (0, 1) and (1, 5/4)
    zm_lo = Fraction(806, 1000)
    zm_hi = Fraction(807, 1000)
    zp_lo = Fraction(1138, 1000)
    zp_hi = Fraction(1139, 1000)

    if mutate_id == 4:
        zp_lo = Fraction(1140, 1000)  # Falsely shifts z_+ above root

    if not (eval_f54(zm_lo) < r and eval_f54(zm_hi) > r):
        ok = False
    if not (eval_f54(zp_lo) > r and eval_f54(zp_hi) < r):
        ok = False

    # Propagated interval for u_end*(5/4) = (z_-/z_+)^4
    u54_lo = pow_frac(frac_div(zm_lo, zp_hi), 4)
    u54_hi = pow_frac(frac_div(zm_hi, zp_lo), 4)
    if not (Fraction(250, 1000) < u54_lo and u54_hi < Fraction(253, 1000)):
        ok = False

    # Propagated interval for A*(5/4) = 5*z_+^4 and D*(5/4) = A* - 3/4
    A54_lo = Fraction(5, 1) * pow_frac(zp_lo, 4)
    A54_hi = Fraction(5, 1) * pow_frac(zp_hi, 4)
    if not (Fraction(838, 100) < A54_lo and A54_hi < Fraction(842, 100)):
        ok = False
    D54_lo = A54_lo - r
    D54_hi = A54_hi - r
    if not (Fraction(763, 100) < D54_lo and D54_hi < Fraction(767, 100)):
        ok = False

    detail = "f54(4/5)=2304/3125+u54_in_(250/1000,253/1000)+A54_in_(838/100,842/100)"
    return (ok, detail)


def gate_c06_strict_k_monotonicity_chain():
    """
    C06: Strict k-ordering chain at r = 3/4 via disjoint certified brackets:
      u_end*(5/4) < u_end*(3/2) < u_end*(2) = 1/3 < u_end*(3) < 3/4,
      plus pure-integer proof that k=5/4 beats k=2 in fluence by > 25% (5/4x).
    """
    r = Fraction(3, 4)
    ok = True

    # k = 5/4 bracket
    zm54_lo = Fraction(806, 1000)
    zm54_hi = Fraction(807, 1000)
    zp54_lo = Fraction(1138, 1000)
    zp54_hi = Fraction(1139, 1000)
    if not (eval_f54(zm54_lo) < r < eval_f54(zm54_hi)):
        ok = False
    if not (eval_f54(zp54_lo) > r > eval_f54(zp54_hi)):
        ok = False
    u54_hi = pow_frac(frac_div(zm54_hi, zp54_lo), 4)

    # k = 3/2 bracket: f_{3/2}(z^2) = 3*z^2 - 2*z^3 = 3/4
    zm32_lo = Fraction(673, 1000)
    zm32_hi = Fraction(674, 1000)
    zp32_lo = Fraction(1266, 1000)
    zp32_hi = Fraction(1267, 1000)
    if not (eval_f32(zm32_lo) < r < eval_f32(zm32_hi)):
        ok = False
    if not (eval_f32(zp32_lo) > r > eval_f32(zp32_hi)):
        ok = False
    u32_lo = pow_frac(frac_div(zm32_lo, zp32_hi), 2)
    u32_hi = pow_frac(frac_div(zm32_hi, zp32_lo), 2)

    # k = 2 exact value
    u2_exact = Fraction(1, 3)

    # k = 3 bracket: f_3(w) = (3*w - w^3)/2 = 3/4
    wm3_lo = Fraction(557, 1000)
    wm3_hi = Fraction(558, 1000)
    wp3_lo = Fraction(1384, 1000)
    wp3_hi = Fraction(1385, 1000)
    if not (eval_f3(wm3_lo) < r < eval_f3(wm3_hi)):
        ok = False
    if not (eval_f3(wp3_lo) > r > eval_f3(wp3_hi)):
        ok = False
    u3_lo = frac_div(wm3_lo, wp3_hi)
    u3_hi = frac_div(wm3_hi, wp3_lo)

    # Strict disjoint chain check
    if not (u54_hi < u32_lo and u32_hi < u2_exact and u2_exact < u3_lo and u3_hi < r):
        ok = False

    # Pure-integer fluence gain proof: k=5/4 beats k=2 by > 5/4x
    # Since u_end*(5/4) < 253/1000 and u_end*(2) = 1/3:
    # ln(1000/253) / ln(3) > 5/4 <=> 1000^4 > 3^5 * 253^4
    if not (u54_hi < Fraction(253, 1000)):
        ok = False
    if not (pow_int(1000, 4) > pow_int(3, 5) * pow_int(253, 4)):
        ok = False

    detail = "chain_u54<u32<1/3<u3<3/4+k54_beats_k2_by_gt_5/4x"
    return (ok, detail)


def gate_c07_s3_to_s4_transition_and_s1_deficit():
    """
    C07:
      (a) Exact Scenario 3 -> Scenario 4 transition threshold A_trans(k) = k/(k - 1)
          for A - D = 1 (Galletto Sec. 3: increasing A turns Scenario 3 into Scenario 4).
      (b) Scenario 1 (k < 1) exact inversion witnesses (4/9, 8/27, 512/19683) and
          universal k = 1/2 deficit u - N_{1/2}(u) = D*v*(1 - v) peaking at D/4.
    """
    ok = True

    # (a) Scenario 3 -> Scenario 4 transition for 8 rational k > 1
    k_list = (
        Fraction(6, 5),
        Fraction(5, 4),
        Fraction(4, 3),
        Fraction(3, 2),
        Fraction(5, 3),
        Fraction(2, 1),
        Fraction(5, 2),
        Fraction(3, 1),
    )
    for k in k_list:
        A_trans = frac_div(k, k - Fraction(1, 1))
        D_trans = A_trans - Fraction(1, 1)
        # Exactly on boundary: A_trans / D_trans == k and N'(1) == 0
        if frac_div(A_trans, D_trans) != k or A_trans - k * D_trans != Fraction(0, 1):
            ok = False
        # Strictly above threshold (A = A_trans + 1/10): enters Scenario 4 (N'(1) < 0)
        A_above = A_trans + Fraction(1, 10)
        D_above = A_above - Fraction(1, 1)
        if not (A_above - k * D_above < Fraction(0, 1)):
            ok = False

    # (b) Scenario 1 exact inversion witnesses for A=3, D=2 (D/A = 2/3):
    # k = 1/2 => (2/3)^2 = 4/9; k = 2/3 => (2/3)^3 = 8/27; k = 8/9 => (2/3)^9 = 512/19683 (same value as A=27/8, D=1, k=2/3)
    if pow_frac(Fraction(2, 3), 2) != Fraction(4, 9):
        ok = False
    if pow_frac(Fraction(2, 3), 3) != Fraction(8, 27):
        ok = False
    if pow_frac(Fraction(2, 3), 9) != Fraction(512, 19683):
        ok = False

    # Universal k=1/2 deficit identity u - N(u) = D*v*(1 - v) <= D/4 with equality at v=1/2
    for D_int in (1, 2, 3, 5):
        D = Fraction(D_int, 1)
        A = D + Fraction(1, 1)
        max_def = frac_div(D, Fraction(4, 1))
        for num in (1, 2, 3, 4, 5, 6, 7, 8, 9):
            v = Fraction(num, 10)
            u = pow_frac(v, 2)
            n_val = A * u - D * v
            deficit = u - n_val
            if deficit != D * v * (Fraction(1, 1) - v):
                ok = False
            if not (deficit > Fraction(0, 1) and deficit <= max_def):
                ok = False
        # Exact peak at v = 1/2 (u = 1/4)
        v_half = Fraction(1, 2)
        u_q = Fraction(1, 4)
        if (u_q - (A * u_q - D * v_half)) != max_def:
            ok = False

    detail = "A_trans=k/(k-1)_8k+S1_inv_4/9_8/27_512/19683+k12_deficit_peak_D/4"
    return (ok, detail)


def main():
    parsed_mut, negative_mode = parse_cli_args(sys.argv)
    if isinstance(parsed_mut, str):
        sys.stdout.write("CLI_REJECT: " + parsed_mut + "\n")
        sys.exit(1)

    mutate_id = parsed_mut
    results = []

    def record(name, ok, detail):
        status = "PASS" if ok else "FAIL"
        results.append((name, ok, status, detail))

    c00_ok, c00_det = gate_c00_ast_self_audit(__file__)
    record("C00_AST_SELF_AUDIT", c00_ok, c00_det)

    c01_ok, c01_det = gate_c01_four_scenarios_and_fig1_boundary(mutate_id, negative_mode)
    record("C01_FOUR_SCENARIOS_AND_FIG1_BOUNDARY", c01_ok, c01_det)

    c02_ok, c02_det = gate_c02_universal_k2_family_vieta_and_ceiling_gap(mutate_id)
    record("C02_UNIVERSAL_K2_FAMILY_VIETA_AND_CEILING_GAP", c02_ok, c02_det)

    c03_ok, c03_det = gate_c03_pure_integer_fluence_amplification_brackets(mutate_id)
    record("C03_PURE_INTEGER_FLUENCE_AMPLIFICATION_BRACKETS", c03_ok, c03_det)

    c04_ok, c04_det = gate_c04_general_fk_peak_identities()
    record("C04_GENERAL_FK_PEAK_IDENTITIES", c04_ok, c04_det)

    c05_ok, c05_det = gate_c05_k54_witness_and_brackets(mutate_id)
    record("C05_K54_WITNESS_AND_BRACKETS", c05_ok, c05_det)

    c06_ok, c06_det = gate_c06_strict_k_monotonicity_chain()
    record("C06_STRICT_K_MONOTONICITY_CHAIN", c06_ok, c06_det)

    c07_ok, c07_det = gate_c07_s3_to_s4_transition_and_s1_deficit()
    record("C07_S3_TO_S4_TRANSITION_AND_S1_DEFICIT", c07_ok, c07_det)

    lines = [
        "VERIFIER: COMPENSATED_LGAD_WINDOW_REPLAY",
        "SOURCE: arXiv:2612.36960v1 / JINST 21 (2026) C08012 (Galletto et al., 22 Dec 2026, physics.ins-det)",
        "GUARD: Sec. 3 uniform gain-layer exponential removal model (Eq. 3.3) only; no 2D TCAD/bulk depletion; Sola et al. 2022 lineage",
    ]
    passed = 0
    for name, ok, status, detail in results:
        if ok:
            passed = passed + 1
        lines.append(name + ": " + status + " (" + detail + ")")

    total = len(results)
    summary = str(passed) + "/" + str(total) + (" ALL_PASS" if passed == total else " HAS_FAIL")
    lines.append("SUMMARY: " + summary)

    payload = "\n".join(lines) + "\n"
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    sys.stdout.write(payload)
    sys.stdout.write("CANONICAL_DIGEST: " + digest + "\n")

    if passed != total:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
