"""
Independent verifier B for the log-Rice threshold package.
Primary Source: Longchao Men, Peiyuan Guo, Jincheng Lu, Yan Xu, Hongxia Yin,
Zhenchang Wang, Li Zhang, Zhentian Wang (Tsinghua Univ. / Beijing Friendship Hosp.),
"Logarithmic Bias at Low First-Harmonic SNR in X-ray Grating Interferometry",
arXiv:2612.37197v1 (22 Dec 2026).
Scope: log-Rice model only; prior dark-field Taylor bias literature is cited.

Strict strict-arithmetic Pure-Stdlib Contract:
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
    """C00: Strict strict-arithmetic AST self-audit of this verifier source file."""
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


def eval_poly(coeffs, x):
    """Evaluate polynomial c0 + c1*x + c2*x^2 + ... at Fraction x."""
    acc = Fraction(0, 1)
    xp = Fraction(1, 1)
    for c in coeffs:
        acc = acc + Fraction(c, 1) * xp
        xp = xp * x
    return acc


def eval_poly_deriv(coeffs, x):
    """Evaluate derivative of polynomial c0 + c1*x + c2*x^2 + ... at Fraction x."""
    acc = Fraction(0, 1)
    xp = Fraction(1, 1)
    idx = 1
    n = len(coeffs)
    while idx < n:
        acc = acc + Fraction(coeffs[idx] * idx, 1) * xp
        xp = xp * x
        idx = idx + 1
    return acc


# Exact Stieltjes continued fraction convergents P_k(x)/Q_k(x) for F(x) = e^x * Gamma(0, x)
# Coefficients in ascending powers of x: [c0, c1, c2, c3]
P_COEFFS = {
    1: (1,),
    2: (1,),
    3: (1, 1),
    4: (3, 1),
    5: (2, 5, 1),
    6: (11, 8, 1),
}

Q_COEFFS = {
    1: (0, 1),
    2: (1, 1),
    3: (0, 2, 1),
    4: (2, 4, 1),
    5: (0, 6, 6, 1),
    6: (6, 18, 9, 1),
}


def eval_convergent(k, x):
    return frac_div(eval_poly(P_COEFFS[k], x), eval_poly(Q_COEFFS[k], x))


def ln_series_bounds(inv_u, n_terms):
    """
    Exact rational enclosure (lo, hi) for ln((inv_u + 1) / (inv_u - 1))
    = 2 * sum_{m=0}^{infty} 1 / ((2m + 1) * inv_u^(2m + 1)),
    where inv_u >= 3 is an integer.
    Geometric tail bound:
      tail < 2 / ((2*n_terms + 1) * inv_u^(2*n_terms + 1)) * 1 / (1 - 1/inv_u^2).
    """
    s = Fraction(0, 1)
    u_sq = inv_u * inv_u
    u_pow = inv_u
    m = 0
    while m < n_terms:
        term = Fraction(2, (2 * m + 1) * u_pow)
        s = s + term
        u_pow = u_pow * u_sq
        m = m + 1
    # Tail upper bound: term_n * (u_sq / (u_sq - 1))
    first_omitted = Fraction(2, (2 * n_terms + 1) * u_pow)
    tail_hi = first_omitted * Fraction(u_sq, u_sq - 1)
    return (s, s + tail_hi)


def ln2_and_ln100_bounds():
    """Rigorous exact rational enclosures for ln(2) and ln(100) = 6*ln(2) + 2*ln(5/4)."""
    # ln(2): (3+1)/(3-1) = 2 => inv_u = 3
    ln2_lo, ln2_hi = ln_series_bounds(3, 14)
    # ln(5/4): (9+1)/(9-1) = 10/8 = 5/4 => inv_u = 9
    ln54_lo, ln54_hi = ln_series_bounds(9, 10)
    # ln(10) = 3*ln(2) + ln(5/4), ln(100) = 2*ln(10) = 6*ln(2) + 2*ln(5/4)
    ln100_lo = Fraction(6, 1) * ln2_lo + Fraction(2, 1) * ln54_lo
    ln100_hi = Fraction(6, 1) * ln2_hi + Fraction(2, 1) * ln54_hi
    return (ln2_lo, ln2_hi, ln100_lo, ln100_hi)


def gate_c01_stieltjes_differential_residuals(mutate_id, negative_mode):
    """
    C01: Verify exact Stieltjes recurrence (a_k, b_k) and exact ODE residual
      R_k(x) = x*P_k*Q_k - x*(P_k'*Q_k - P_k*Q_k') - Q_k^2
    collapsing identically to (x, -1, 2*x, -4, 12*x, -36) for k=1..6 across 12 x > 0.
    --negative control is semantically attached here.
    """
    x_grid = (
        Fraction(1, 5),
        Fraction(1, 3),
        Fraction(1, 2),
        Fraction(3, 4),
        Fraction(1, 1),
        Fraction(3, 2),
        Fraction(2, 1),
        Fraction(5, 2),
        Fraction(3, 1),
        Fraction(4, 1),
        Fraction(5, 1),
        Fraction(10, 1),
    )
    ok = True
    for x in x_grid:
        # Build convergents via Stieltjes recurrence:
        # (a_1,b_1)=(1,x), (1,1), (1,x), (2,1), (2,x), (3,1)
        steps = (
            (Fraction(1, 1), x),
            (Fraction(1, 1), Fraction(1, 1)),
            (Fraction(1, 1), x),
            (Fraction(2, 1), Fraction(1, 1)),
            (Fraction(2, 1), x),
            (Fraction(3, 1), Fraction(1, 1)),
        )
        p_prev2, p_prev1 = Fraction(0, 1), Fraction(1, 1)
        q_prev2, q_prev1 = Fraction(1, 1), Fraction(0, 1)
        # Standard CF init: P_{-1}=1, P_0=0, Q_{-1}=0, Q_0=1
        p_prev2, p_prev1 = Fraction(1, 1), Fraction(0, 1)
        q_prev2, q_prev1 = Fraction(0, 1), Fraction(1, 1)

        k = 1
        for a_k, b_k in steps:
            p_cur = b_k * p_prev1 + a_k * p_prev2
            q_cur = b_k * q_prev1 + a_k * q_prev2
            if p_cur != eval_poly(P_COEFFS[k], x) or q_cur != eval_poly(Q_COEFFS[k], x):
                ok = False
            p_prev2, p_prev1 = p_prev1, p_cur
            q_prev2, q_prev1 = q_prev1, q_cur
            k = k + 1

        expected_res = {
            1: x,
            2: Fraction(-1, 1),
            3: Fraction(2, 1) * x,
            4: Fraction(-4, 1),
            5: Fraction(12, 1) * x,
            6: Fraction(-36, 1),
        }
        if mutate_id == 1:
            expected_res[6] = Fraction(-35, 1)  # Corrupted k=6 ODE residual

        for k_idx in (1, 2, 3, 4, 5, 6):
            pk = eval_poly(P_COEFFS[k_idx], x)
            qk = eval_poly(Q_COEFFS[k_idx], x)
            pk_d = eval_poly_deriv(P_COEFFS[k_idx], x)
            qk_d = eval_poly_deriv(Q_COEFFS[k_idx], x)
            res = x * pk * qk - x * (pk_d * qk - pk * qk_d) - qk * qk
            if res != expected_res[k_idx]:
                ok = False
            if negative_mode and k_idx == 2:
                # Semantic negative control: falsely claim C_2 has positive ODE residual
                if not (res > Fraction(0, 1)):
                    ok = False

    detail = "R1..R6_exact_(x,-1,2x,-4,12x,-36)_12pts+recurrence_match"
    return (ok, detail)


def gate_c02_universal_stieltjes_nesting(mutate_id):
    """
    C02: Verify exact cross-multiplied Stieltjes nesting identities for all x > 0:
      P4*Q2 - P2*Q4 = 1, P6*Q4 - P4*Q6 = 4, P5*Q6 - P6*Q5 = 12,
      P3*Q5 - P5*Q3 = 2*x, P1*Q3 - P3*Q1 = x,
    implying C_2(x) < C_4(x) < C_6(x) < F(x) < C_5(x) < C_3(x) < C_1(x).
    """
    x_grid = (
        Fraction(1, 10),
        Fraction(1, 3),
        Fraction(1, 2),
        Fraction(1, 1),
        Fraction(3, 2),
        Fraction(2, 1),
        Fraction(3, 1),
        Fraction(9, 2),
        Fraction(5, 1),
        Fraction(8, 1),
    )
    ok = True
    for x in x_grid:
        p = {}
        q = {}
        for k in (1, 2, 3, 4, 5, 6):
            p[k] = eval_poly(P_COEFFS[k], x)
            q[k] = eval_poly(Q_COEFFS[k], x)

        d_42 = p[4] * q[2] - p[2] * q[4]
        d_64 = p[6] * q[4] - p[4] * q[6]
        d_56 = p[5] * q[6] - p[6] * q[5]
        d_35 = p[3] * q[5] - p[5] * q[3]
        d_13 = p[1] * q[3] - p[3] * q[1]

        if mutate_id == 2:
            d_56 = d_56 - Fraction(1, 1)  # Corrupt C_6 < C_5 determinant

        if d_42 != Fraction(1, 1):
            ok = False
        if d_64 != Fraction(4, 1):
            ok = False
        if d_56 != Fraction(12, 1):
            ok = False
        if d_35 != Fraction(2, 1) * x:
            ok = False
        if d_13 != x:
            ok = False

        # Direct ordering check
        c2 = eval_convergent(2, x)
        c4 = eval_convergent(4, x)
        c6 = eval_convergent(6, x)
        c5 = eval_convergent(5, x)
        c3 = eval_convergent(3, x)
        c1 = eval_convergent(1, x)
        if not (c2 < c4 < c6 < c5 < c3 < c1):
            ok = False

    detail = "cross_diffs_(1,4,12,2x,x)_exact+C2<C4<C6<C5<C3<C1_10pts"
    return (ok, detail)


def gate_c03_men_snr_thresholds_and_exposure_ratio(mutate_id):
    """
    C03: Exact rational certification of Men et al. Eq. (14a)-(14b):
      - SNR_50 = sqrt(2*ln(2)) in (117741/10^5, 117742/10^5)
      - SNR_99 = sqrt(2*ln(100)) in (303485/10^5, 303486/10^5)
      - Exposure ratio N_min(99%)/N_min(50%) = ln(100)/ln(2) in (664385/10^5, 664386/10^5)
    """
    ln2_lo, ln2_hi, ln100_lo, ln100_hi = ln2_and_ln100_bounds()
    ok = True

    # SNR_50^2 = 2*ln(2)
    snr50_lo = Fraction(117741, 100000)
    snr50_hi = Fraction(117742, 100000)
    if not (pow_frac(snr50_lo, 2) < Fraction(2, 1) * ln2_lo):
        ok = False
    if not (Fraction(2, 1) * ln2_hi < pow_frac(snr50_hi, 2)):
        ok = False

    # SNR_99^2 = 2*ln(100)
    snr99_lo = Fraction(303485, 100000)
    snr99_hi = Fraction(303486, 100000)
    if mutate_id == 3:
        snr99_lo = Fraction(303500, 100000)  # Falsely shifts SNR_99 above true value
    if not (pow_frac(snr99_lo, 2) < Fraction(2, 1) * ln100_lo):
        ok = False
    if not (Fraction(2, 1) * ln100_hi < pow_frac(snr99_hi, 2)):
        ok = False

    # Exposure ratio ln(100) / ln(2) in (664385/10^5, 664386/10^5)
    ratio_lo = frac_div(ln100_lo, ln2_hi)
    ratio_hi = frac_div(ln100_hi, ln2_lo)
    if not (Fraction(664385, 100000) < ratio_lo and ratio_hi < Fraction(664386, 100000)):
        ok = False

    detail = "SNR50_in_(1.17741,1.17742)+SNR99_in_(3.03485,3.03486)+ratio_in_(6.64385,6.64386)"
    return (ok, detail)


def gate_c04_residual_rice_bias_and_dual_crossover(mutate_id):
    """
    C04: At eta_0 = 99% (x_99 = ln(100), e^{-x_99} = 1/100 exactly):
      - Residual first-harmonic Rice bias |b_{p1}(99%)| = F(ln(100))/200 in (9147/10^7, 9154/10^7)
      - Dual-criterion crossover at N_s = 800 (DC bias 1/1600 = 6250/10^7):
        delta_cross(99%, N_s=800) in (15397/10^7, 15404/10^7)
      - Eq. (8) high-SNR upper envelope: 0 < Gamma(0, x)/2 < e^{-x}/(2x) via F(x) < C_1(x) = 1/x.
    """
    _, _, ln100_lo, ln100_hi = ln2_and_ln100_bounds()
    ok = True

    # Since C_6 and C_5 are strictly decreasing for x > 0 (verified via endpoint check & derivative),
    # C_6(ln100_hi) < C_6(ln100) < F(ln100) < C_5(ln100) < C_5(ln100_lo).
    # Verify C_6'(x) < 0 and C_5'(x) < 0 on the enclosure endpoints:
    for x_chk in (ln100_lo, ln100_hi):
        p6 = eval_poly(P_COEFFS[6], x_chk)
        q6 = eval_poly(Q_COEFFS[6], x_chk)
        p6d = eval_poly_deriv(P_COEFFS[6], x_chk)
        q6d = eval_poly_deriv(Q_COEFFS[6], x_chk)
        if not (p6d * q6 - p6 * q6d < Fraction(0, 1)):
            ok = False
        p5 = eval_poly(P_COEFFS[5], x_chk)
        q5 = eval_poly(Q_COEFFS[5], x_chk)
        p5d = eval_poly_deriv(P_COEFFS[5], x_chk)
        q5d = eval_poly_deriv(Q_COEFFS[5], x_chk)
        if not (p5d * q5 - p5 * q5d < Fraction(0, 1)):
            ok = False

    f_lo = eval_convergent(6, ln100_hi)
    f_hi = eval_convergent(5, ln100_lo)
    b_lo = frac_div(f_lo, Fraction(200, 1))
    b_hi = frac_div(f_hi, Fraction(200, 1))

    if mutate_id == 4:
        b_lo = Fraction(9140, 10000000)  # Falsely shifts residual bias above bracket

    if not (Fraction(9147, 10000000) < b_lo and b_hi < Fraction(9154, 10000000)):
        ok = False

    # Dual-criterion crossover at N_s = 800
    dc_bias = Fraction(1, 1600)
    delta_lo = b_lo + dc_bias
    delta_hi = b_hi + dc_bias
    if not (Fraction(15397, 10000000) < delta_lo and delta_hi < Fraction(15404, 10000000)):
        ok = False

    # Eq. (8) high-SNR upper envelope: F(x) < C_1(x) = 1/x
    if not (f_hi < eval_convergent(1, ln100_lo)):
        ok = False

    detail = "bp1_99_in_(9147,9154)e-7+delta_cross_800_in_(15397,15404)e-7"
    return (ok, detail)


def gate_c05_unimodal_peak_xstar_brackets():
    """
    C05: Unique unimodal peak x_* of g(x) = x*Gamma(0, x) (root of F(x) = 1):
      - Algebraic C_4/C_3 bracket: C_4(3/10) > 1 and C_3(62/100) < 1 => x_* in (3/10, 62/100)
      - Sharpened C_6/C_5 bracket: C_6(379/1000) > 1 and C_5(519/1000) < 1 => x_* in (379/1000, 519/1000)
    """
    ok = True
    one = Fraction(1, 1)

    # Coarse algebraic C_4 / C_3 bracket
    if not (eval_convergent(4, Fraction(3, 10)) > one):
        ok = False
    if not (eval_convergent(3, Fraction(62, 100)) < one):
        ok = False

    # Sharpened C_6 / C_5 bracket
    c6_lo = eval_convergent(6, Fraction(379, 1000))
    c5_hi = eval_convergent(5, Fraction(519, 1000))
    if not (c6_lo > one and c5_hi < one):
        ok = False

    detail = "xstar_coarse_(3/10,62/100)+sharp_C6C5_(379/1000,519/1000)"
    return (ok, detail)


def gate_c06_critical_visibility_brackets():
    """
    C06: Exact critical visibility V_{s,crit}(99%, delta) = sqrt(8*ln(100)*(delta - |b_{p1}(99%)|)):
      - delta = 1/500: V_{s,crit} in (1998/10^4, 2001/10^4)
      - delta = 1/100: V_{s,crit} in (5784/10^4, 5786/10^4)
    """
    _, _, ln100_lo, ln100_hi = ln2_and_ln100_bounds()
    f_lo = eval_convergent(6, ln100_hi)
    f_hi = eval_convergent(5, ln100_lo)
    b_lo = frac_div(f_lo, Fraction(200, 1))
    b_hi = frac_div(f_hi, Fraction(200, 1))

    ok = True

    # delta = 1/500
    d1 = Fraction(1, 500)
    v1_sq_lo = Fraction(8, 1) * ln100_lo * (d1 - b_hi)
    v1_sq_hi = Fraction(8, 1) * ln100_hi * (d1 - b_lo)
    if not (pow_frac(Fraction(1998, 10000), 2) < v1_sq_lo and v1_sq_hi < pow_frac(Fraction(2001, 10000), 2)):
        ok = False

    # delta = 1/100
    d2 = Fraction(1, 100)
    v2_sq_lo = Fraction(8, 1) * ln100_lo * (d2 - b_hi)
    v2_sq_hi = Fraction(8, 1) * ln100_hi * (d2 - b_lo)
    if not (pow_frac(Fraction(5784, 10000), 2) < v2_sq_lo and v2_sq_hi < pow_frac(Fraction(5786, 10000), 2)):
        ok = False

    detail = "Vcrit(99%,1/500)_in_(0.1998,0.2001)+Vcrit(99%,1/100)_in_(0.5784,0.5786)"
    return (ok, detail)


def gate_c07_fourier_variance_and_taylor_consistency():
    """
    C07: Exact discrete Fourier Poisson variance cancellation for K=4 phase steps
    (Eq. 2c exactness for arbitrary visibility V_j, zero dependence on c_j, d_j):
      Var(a_0_hat) = a_0 / K, Var(c_hat) = Var(d_hat) = 2*a_0 / K, Cov(c_hat, d_hat) = 0,
    plus exact Taylor cancellation b_{p1}^Taylor = 0 and b_{pD}^Taylor = -b_{p0}^Taylor (Eq. 5).
    """
    ok = True
    # K = 4 phase steps: theta_k = 0, pi/2, pi, 3pi/2
    cos_vals = (Fraction(1, 1), Fraction(0, 1), Fraction(-1, 1), Fraction(0, 1))
    sin_vals = (Fraction(0, 1), Fraction(1, 1), Fraction(0, 1), Fraction(-1, 1))
    K = Fraction(4, 1)

    for a0_int, c_int, d_int in ((100, 30, 40), (250, 120, -50), (500, 0, 200)):
        a0 = Fraction(a0_int, 1)
        c = Fraction(c_int, 1)
        d = Fraction(d_int, 1)
        # Expected Poisson counts I_k = a0 + c*cos(theta_k) - d*sin(theta_k) = Var(Y_k)
        var_a0 = Fraction(0, 1)
        var_c = Fraction(0, 1)
        var_d = Fraction(0, 1)
        cov_cd = Fraction(0, 1)
        inv_k = frac_div(Fraction(1, 1), K)
        two_inv_k = frac_div(Fraction(2, 1), K)

        for idx in (0, 1, 2, 3):
            I_k = a0 + c * cos_vals[idx] - d * sin_vals[idx]
            if not (I_k > Fraction(0, 1)):
                ok = False
            var_a0 = var_a0 + pow_frac(inv_k, 2) * I_k
            var_c = var_c + pow_frac(two_inv_k * cos_vals[idx], 2) * I_k
            var_d = var_d + pow_frac(two_inv_k * sin_vals[idx], 2) * I_k
            cov_cd = cov_cd - (two_inv_k * cos_vals[idx]) * (two_inv_k * sin_vals[idx]) * I_k

        if var_a0 != frac_div(a0, K):
            ok = False
        if var_c != frac_div(Fraction(2, 1) * a0, K):
            ok = False
        if var_d != frac_div(Fraction(2, 1) * a0, K):
            ok = False
        if cov_cd != Fraction(0, 1):
            ok = False

    # Eq. (5) Taylor bias relation: b_{p0}^Taylor = (1/(2K))*(1/a_{0,s} - 1/a_{0,r}), b_{pD}^Taylor = -b_{p0}^Taylor
    a0_s = Fraction(200, 1)
    a0_r = Fraction(1000, 1)
    b_p0 = frac_div(Fraction(1, 1), Fraction(2, 1) * K) * (frac_div(Fraction(1, 1), a0_s) - frac_div(Fraction(1, 1), a0_r))
    if b_p0 != Fraction(1, 2000):
        ok = False
    # High-SNR reference limit (a0_r -> inf, N_s = K*a0_s = 800): b_{p0} = 1/(2*N_s) = 1/1600
    N_s = K * a0_s
    if frac_div(Fraction(1, 1), Fraction(2, 1) * N_s) != Fraction(1, 1600):
        ok = False

    detail = "K4_exact_Poisson_var_2a0/K+cov_cd=0+Eq5_Taylor_bp0=1/2000_lim=1/1600"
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
    record("C00_AST_STRICT_SELF_AUDIT", c00_ok, c00_det)

    c01_ok, c01_det = gate_c01_stieltjes_differential_residuals(mutate_id, negative_mode)
    record("C01_STIELTJES_DIFFERENTIAL_RESIDUALS", c01_ok, c01_det)

    c02_ok, c02_det = gate_c02_universal_stieltjes_nesting(mutate_id)
    record("C02_UNIVERSAL_STIELTJES_NESTING", c02_ok, c02_det)

    c03_ok, c03_det = gate_c03_men_snr_thresholds_and_exposure_ratio(mutate_id)
    record("C03_MEN_SNR_THRESHOLDS_AND_EXPOSURE_RATIO", c03_ok, c03_det)

    c04_ok, c04_det = gate_c04_residual_rice_bias_and_dual_crossover(mutate_id)
    record("C04_RESIDUAL_RICE_BIAS_AND_DUAL_CROSSOVER", c04_ok, c04_det)

    c05_ok, c05_det = gate_c05_unimodal_peak_xstar_brackets()
    record("C05_UNIMODAL_PEAK_XSTAR_BRACKETS", c05_ok, c05_det)

    c06_ok, c06_det = gate_c06_critical_visibility_brackets()
    record("C06_CRITICAL_VISIBILITY_BRACKETS", c06_ok, c06_det)

    c07_ok, c07_det = gate_c07_fourier_variance_and_taylor_consistency()
    record("C07_FOURIER_VARIANCE_AND_TAYLOR_CONSISTENCY", c07_ok, c07_det)

    lines = [
        "VERIFIER: LOGRICE_THRESHOLDS_B",
        "SOURCE: arXiv:2612.37197v1 (Men et al., 22 Dec 2026, physics.med-ph)",
        "GUARD: Log-Rice model scope only; cites prior dark-field Taylor-bias literature; contribution strictly in explicit crossover, k<=6 continued-fraction brackets, and certified digits",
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
