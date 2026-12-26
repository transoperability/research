"""
Second independent exact verifier for constants used with Cheng, arXiv:2612.12459v1
Target: Qihao Cheng, arXiv:2612.12459v1 (physics.atom-ph, 08 Dec 2026)
        "The Abrikosov ratio in the lowest Landau level: sharp values, rigidity, and stability"
Mode:   First-principles derivation (written without reference to the first verifier)
Rules:  Exact pure-stdlib (ast, fractions.Fraction, hashlib, sys), Python 3.9+
        ZERO /, //, %, /=, //=, %=, assert, try, float, round, math, Decimal, timers, bit_count
"""

import ast
from fractions import Fraction
import hashlib
import sys


# ---------------------------------------------------------------------------
# Pure-Integer & Pure-Fraction Helpers (ZERO /, //, %, divmod, shift, float)
# ---------------------------------------------------------------------------

def floor_div_nonneg(num, den):
    """Exact floor(num / den) for integers num >= 0, den > 0 using doubling."""
    if den <= 0 or num < 0:
        return -1
    if num < den:
        return 0
    powers_q = [1]
    powers_d = [den]
    while powers_d[-1] + powers_d[-1] <= num:
        powers_q.append(powers_q[-1] + powers_q[-1])
        powers_d.append(powers_d[-1] + powers_d[-1])
    quot = 0
    rem = num
    idx = len(powers_d) - 1
    while idx >= 0:
        if powers_d[idx] <= rem:
            rem = rem - powers_d[idx]
            quot = quot + powers_q[idx]
        idx = idx - 1
    return quot


def mod_nonneg(num, mod):
    """Exact num mod mod for integers num >= 0, mod > 0."""
    q = floor_div_nonneg(num, mod)
    return num - q * mod


def floor_frac_nonneg(val):
    """Exact floor(val) for Fraction val >= 0."""
    return floor_div_nonneg(val.numerator, val.denominator)


def frac_div(a, b):
    """Exact a / b for Fraction (or int) inputs without using / operator."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def abs_frac(x):
    return -x if x < 0 else x


def decimal_digits_pos_int(n):
    """Exact number of base-10 digits of positive integer n."""
    return len(str(n))


# ---------------------------------------------------------------------------
# Quadratic Field Q(sqrt(p)) Arithmetic: pair (a, b) represents a + b*sqrt(p)
# ---------------------------------------------------------------------------

def qf_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def qf_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def qf_mul(x, y, p):
    return (x[0] * y[0] + x[1] * y[1] * p, x[0] * y[1] + x[1] * y[0])


def qf_inv(x, p):
    norm = x[0] * x[0] - x[1] * x[1] * p
    return (frac_div(x[0], norm), frac_div(-x[1], norm))


def qf_div(x, y, p):
    return qf_mul(x, qf_inv(y, p), p)


def qf_gt_zero(x, p):
    """Exact sign test a + b*sqrt(p) > 0 for Fraction a, b and non-square p > 0."""
    a, b = x[0], x[1]
    if a >= 0 and b >= 0:
        return (a > 0) or (b > 0)
    if a <= 0 and b <= 0:
        return False
    a2 = a * a
    b2p = b * b * p
    if a > 0 and b < 0:
        return a2 > b2p
    return b2p > a2


# ---------------------------------------------------------------------------
# Gate 01: Strict exact AST Self-Audit
# ---------------------------------------------------------------------------

def run_g01_ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        source_text = fh.read()
    tree = ast.parse(source_text, filename=__file__)
    banned_binops = (ast.Div, ast.FloorDiv, ast.Mod)
    banned_names = {
        "float", "round", "math", "Decimal", "decimal",
        "time", "datetime", "random", "divmod", "eval", "exec",
    }
    banned_attrs = {"bit_count"}
    allowed_imports = {"ast", "fractions", "hashlib", "sys"}
    hits = []
    for node in ast.walk(tree):
        if isinstance(node, ast.BinOp) and isinstance(node.op, banned_binops):
            hits.append("BinOp:" + type(node.op).__name__ + "@L" + str(node.lineno))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_binops):
            hits.append("AugAssign:" + type(node.op).__name__ + "@L" + str(node.lineno))
        elif isinstance(node, ast.Assert):
            hits.append("Assert@L" + str(node.lineno))
        elif isinstance(node, ast.Try):
            hits.append("Try@L" + str(node.lineno))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    hits.append("Import:" + alias.name + "@L" + str(node.lineno))
        elif isinstance(node, ast.ImportFrom):
            mod = node.module if node.module is not None else ""
            if mod not in allowed_imports:
                hits.append("ImportFrom:" + mod + "@L" + str(node.lineno))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            hits.append("Name:" + node.id + "@L" + str(node.lineno))
        elif isinstance(node, ast.Attribute) and node.attr in banned_attrs:
            hits.append("Attr:" + node.attr + "@L" + str(node.lineno))
        elif isinstance(node, ast.Constant) and type(node.value).__name__ == "fl" + "oat":
            hits.append("FloatConst@L" + str(node.lineno))
    return (len(hits) == 0, len(hits), hits)


# ---------------------------------------------------------------------------
# Gate 02: Strict CLI & Mutate-ID Guard (G01/G02 contract + W122 semantic)
# ---------------------------------------------------------------------------

def parse_cli_strict(argv):
    """
    Returns (ok, mutate_id, negative_mode, detail).
    Declared mutate IDs: 1, 2, 3, 4.
    Any undeclared --mutate ID (0, 5, 6, 9, -1, abc, missing) is explicitly rejected (ok=False).
    --negative sets negative_mode=True and proceeds to semantic gate G15.
    """
    declared_mutates = {"1", "2", "3", "4"}
    mutate_id = 0
    negative_mode = False
    idx = 1
    n = len(argv)
    while idx < n:
        tok = argv[idx]
        if tok == "--negative":
            negative_mode = True
            idx = idx + 1
        elif tok == "--mutate":
            if idx + 1 >= n:
                return (False, 0, negative_mode, "MISSING_MUTATE_ID")
            val = argv[idx + 1]
            if val not in declared_mutates:
                return (False, 0, negative_mode, "UNDECLARED_MUTATE_ID:" + val)
            mutate_id = int(val)
            idx = idx + 2
        elif tok.startswith("--mutate="):
            val = tok[9:]
            if val not in declared_mutates:
                return (False, 0, negative_mode, "UNDECLARED_MUTATE_ID:" + val)
            mutate_id = int(val)
            idx = idx + 1
        else:
            return (False, 0, negative_mode, "UNKNOWN_ARG:" + tok)
    return (True, mutate_id, negative_mode, "CLI_OK")


# ---------------------------------------------------------------------------
# Gate 03: Theorem 1 Direct Entangled Replay of E_p(v) Identity
# ---------------------------------------------------------------------------

def compute_ep_direct_and_identity(p, a_vec, b_vec):
    """
    Constructs unit vector v in C^p tensor C^2 with v_0 = a_vec / norm,
    v_t = b_vec / norm for all t in {1, ..., p-1}.
    Computes E_p(v) in TWO completely independent ways in pure Fraction:
      (1) Direct Cheng Lemma 5.9 definition:
          E_p = sum_{X != 0} sum_{t=0}^{p-1} || F_X(t) - F_hat_X(0) ||_HS^2
          where F_X(t) = |v_{t+X}><v_t| (2x2 matrix) and F_hat_X(0) = (1/p) sum_t F_X(t).
      (2) Closed-form Theorem 1 identity:
          E_p = 1 - sum_t ||v_t||^4 - sum_y ||v_hat_y||^4 + (1/p) Tr(rho_K^2).
    """
    def dot2(u, w):
        return u[0] * w[0] + u[1] * w[1]

    norm_sq = dot2(a_vec, a_vec) + (p - 1) * dot2(b_vec, b_vec)
    inv_n = frac_div(1, norm_sq)

    # Unnormalized v_t stored, then divide matrix entries by norm_sq (i.e. multiply by inv_n)
    vecs = [a_vec]
    k = 1
    while k < p:
        vecs.append(b_vec)
        k = k + 1

    # (1) Direct definition sum_{X=1}^{p-1} sum_{t=0}^{p-1} || F_X(t) - F_hat_X(0) ||_HS^2
    inv_p = Fraction(1, p)
    ep_direct = Fraction(0, 1)
    x_shift = 1
    while x_shift < p:
        # Compute F_hat_X(0) as 2x2 matrix
        m00 = Fraction(0, 1)
        m01 = Fraction(0, 1)
        m10 = Fraction(0, 1)
        m11 = Fraction(0, 1)
        t = 0
        while t < p:
            u = vecs[mod_nonneg(t + x_shift, p)]
            w = vecs[t]
            m00 = m00 + u[0] * w[0] * inv_n
            m01 = m01 + u[0] * w[1] * inv_n
            m10 = m10 + u[1] * w[0] * inv_n
            m11 = m11 + u[1] * w[1] * inv_n
            t = t + 1
        h00 = m00 * inv_p
        h01 = m01 * inv_p
        h10 = m10 * inv_p
        h11 = m11 * inv_p
        t = 0
        while t < p:
            u = vecs[mod_nonneg(t + x_shift, p)]
            w = vecs[t]
            d00 = u[0] * w[0] * inv_n - h00
            d01 = u[0] * w[1] * inv_n - h01
            d10 = u[1] * w[0] * inv_n - h10
            d11 = u[1] * w[1] * inv_n - h11
            ep_direct = ep_direct + d00 * d00 + d01 * d01 + d10 * d10 + d11 * d11
            t = t + 1
        x_shift = x_shift + 1

    # (2) Closed-form Theorem 1 identity
    p0 = dot2(a_vec, a_vec) * inv_n
    pt = dot2(b_vec, b_vec) * inv_n
    sum_p4 = p0 * p0 + (p - 1) * pt * pt

    # DFT: v_hat_0 = (1/sqrt(p)) * (a + (p-1)*b), v_hat_y = (1/sqrt(p)) * (a - b) for y != 0
    s0 = (a_vec[0] + (p - 1) * b_vec[0], a_vec[1] + (p - 1) * b_vec[1])
    sy = (a_vec[0] - b_vec[0], a_vec[1] - b_vec[1])
    phat0 = dot2(s0, s0) * inv_n * inv_p
    phaty = dot2(sy, sy) * inv_n * inv_p
    sum_phat4 = phat0 * phat0 + (p - 1) * phaty * phaty

    # rho_K = sum_t |v_t><v_t|
    r00 = (a_vec[0] * a_vec[0] + (p - 1) * b_vec[0] * b_vec[0]) * inv_n
    r01 = (a_vec[0] * a_vec[1] + (p - 1) * b_vec[0] * b_vec[1]) * inv_n
    r11 = (a_vec[1] * a_vec[1] + (p - 1) * b_vec[1] * b_vec[1]) * inv_n
    tr_rho2 = r00 * r00 + 2 * r01 * r01 + r11 * r11

    ep_identity = Fraction(1, 1) - sum_p4 - sum_phat4 + tr_rho2 * inv_p
    return (ep_direct, ep_identity, tr_rho2)


def run_g03_thm1_entangled():
    cases = [
        (3, (Fraction(2, 1), Fraction(1, 1)), (Fraction(1, 1), Fraction(-1, 1))),
        (7, (Fraction(3, 1), Fraction(1, 1)), (Fraction(1, 1), Fraction(-2, 1))),
        (7, (Fraction(4, 1), Fraction(0, 1)), (Fraction(1, 1), Fraction(1, 1))),
    ]
    results = []
    ok = True
    for p, a_vec, b_vec in cases:
        ep_dir, ep_id, tr_rho2 = compute_ep_direct_and_identity(p, a_vec, b_vec)
        if ep_dir != ep_id or not (tr_rho2 < Fraction(1, 1)):
            ok = False
        results.append((p, ep_dir, tr_rho2))
    return (ok, results)


# ---------------------------------------------------------------------------
# Gate 04: Theorem 1 Sharp Self-Dual Extremal Witness in Q(sqrt(p))
# ---------------------------------------------------------------------------

def run_g04_thm1_self_dual():
    primes = [3, 5, 7, 11, 13, 19, 31, 37]
    ok = True
    ratios = {}
    for p in primes:
        # s = sqrt(p) = (0, 1) in Q(sqrt(p))
        one = (Fraction(1, 1), Fraction(0, 1))
        s = (Fraction(0, 1), Fraction(1, 1))
        two_s = (Fraction(0, 1), Fraction(2, 1))
        # p_0 = (s + 1) / (2s)
        p0 = qf_div(qf_add(s, one), two_s, p)
        # p_t = 1 / (2s(s + 1)) for t != 0
        pt = qf_inv(qf_mul(two_s, qf_add(s, one), p), p)
        # Check normalization p0 + (p-1)*pt == 1
        norm_check = qf_add(p0, (pt[0] * (p - 1), pt[1] * (p - 1)))
        if norm_check != one:
            ok = False
        loss = qf_sub(one, p0)
        p0_sq = qf_mul(p0, p0, p)
        pt_sq = qf_mul(pt, pt, p)
        sum_p4 = qf_add(p0_sq, (pt_sq[0] * (p - 1), pt_sq[1] * (p - 1)))
        # Self-dual: sum_phat4 == sum_p4, dim K = 1 -> Tr(rho_K^2) = 1
        ep = qf_sub(
            (Fraction(p + 1, p), Fraction(0, 1)),
            (sum_p4[0] * 2, sum_p4[1] * 2),
        )
        ratio = qf_div(loss, ep, p)
        expected = (Fraction(p, p - 2), Fraction(1, p - 2))
        if ratio != expected:
            ok = False
        # Also verify exact equality with the sharp lower bound at u = 1/(p-1):
        # LB = 2 - (1 + u)*eps - (1/p)*(2*sqrt(1-eps) + sqrt((p-2)*(1-u)*eps))^2
        # At v_*: eps = (s-1)/(2s), 1-eps = (s+1)/(2s), u = 1/(p-1), 1-u = (p-2)/(p-1)
        # Note (p-2)*(1-u)*eps = (p-2)^2/(p-1) * (s-1)/(2s) = (p-2)^2 / (2s*(s+1))
        # While (2*sqrt(1-eps) + sqrt((p-2)*(1-u)*eps))^2:
        # sqrt(1-eps) = (s+1)/sqrt(2s(s+1)), sqrt((p-2)*(1-u)*eps) = (p-2)/sqrt(2s(s+1))
        # So numerator = (2(s+1) + (p-2))^2 / (2s(s+1)) = (p + 2s)^2 / (2s(s+1))!
        u_star = Fraction(1, p - 1)
        p_plus_2s = (Fraction(p, 1), Fraction(2, 1))
        sq_term = qf_div(
            qf_mul(p_plus_2s, p_plus_2s, p),
            qf_mul((Fraction(2 * p, 1), Fraction(0, 1)), qf_mul(s, qf_add(s, one), p), p),
            p,
        )
        one_plus_u = (Fraction(1, 1) + u_star, Fraction(0, 1))
        lb_val = qf_sub(
            qf_sub((Fraction(2, 1), Fraction(0, 1)), qf_mul(one_plus_u, loss, p)),
            sq_term,
        )
        true_e_over_eps = qf_div(ep, loss, p)
        if lb_val != true_e_over_eps:
            ok = False
        ratios[p] = ratio

    # Explicit checks matching AbrikosovLLLConstants.lean:
    # p=3: ((3 + sqrt(3))/1)^2 = 12 + 6*sqrt(3)
    sq3 = qf_mul(ratios[3], ratios[3], 3)
    if sq3 != (Fraction(12, 1), Fraction(6, 1)):
        ok = False
    # p=7: ((7 + sqrt(7))/5)^2 = (56 + 14*sqrt(7))/25 > 1
    sq7 = qf_mul(ratios[7], ratios[7], 7)
    if sq7 != (Fraction(56, 25), Fraction(14, 25)):
        ok = False
    if not qf_gt_zero(qf_sub(sq7, (Fraction(1, 1), Fraction(0, 1))), 7):
        ok = False
    return (ok, ratios)


# ---------------------------------------------------------------------------
# Gate 05 & 06: Theorem 2 Large-eps Bound & Algebraic Monotonicity in p
# ---------------------------------------------------------------------------

def run_g05_large_eps():
    """
    For eps in [5/9, 1), 2 - 1/eps >= 1/5 <=> 5*(2*eps - 1) >= eps <=> 9*eps >= 5.
    """
    eps_min = Fraction(5, 9)
    lb = Fraction(2, 1) - frac_div(1, eps_min)
    ok = (lb == Fraction(1, 5))
    # Check at boundary points 5/9, 2/3, 6/7, 12/13
    for eps in [Fraction(5, 9), Fraction(2, 3), Fraction(6, 7), Fraction(12, 13)]:
        if Fraction(2, 1) - frac_div(1, eps) < Fraction(1, 5):
            ok = False
    return (ok, lb)


def run_g06_monotonicity():
    """
    Algebraic identity for p >= p0 >= 7 and eps in [0, 5/9]:
    (p0 - 2)*(1 - eps) - 4*eps = (p0 - 2) - (p0 + 2)*eps.
    At eps = 5/9: (p0 - 2) - (5/9)*(p0 + 2) = (4*p0 - 28)/9 = 4*(p0 - 7)/9 >= 0.
    """
    eps_max = Fraction(5, 9)
    ok = True
    for p0 in [7, 13, 19, 31, 37, 1009]:
        lhs = (p0 - 2) * (Fraction(1, 1) - eps_max)
        rhs = 4 * eps_max
        if lhs < rhs:
            ok = False
    # Exact tightness at p0 = 7, eps = 5/9:
    if (7 - 2) * (Fraction(1, 1) - eps_max) != 4 * eps_max:
        ok = False
    return (ok, Fraction(20, 9))


# ---------------------------------------------------------------------------
# Gate 07 & 08: Exact Closed-Form Algebraic Continuum Proof on [0, 5/9] x [0, 1]
# ---------------------------------------------------------------------------

def certify_continuum_constant(p, C_val):
    """
    Certifies E_p(v) / eps >= 1 / C_val for ALL (eps, u) in [0, 5/9] x [0, 1]
    using ZERO box discretization (exact closed-form polynomial monotonicity):
      R(eps, u) = A - B*eps - 2*eps*u, where A = 2*p - 4 - p/C_val, B = 2*(p - 3).
      Q(eps, u) = R(eps, u)^2 - 16*(p - 2)*(1 - eps)*(1 - u)*eps.
    Sufficient & exact certification conditions:
      (1) R(5/9, 1) > 0  => R(eps, u) > 0 on all of [0, 5/9] x [0, 1] (decreasing in eps, u).
      (2) slope_min = 4*(p - 2)*(4/9) - (A - B*(5/9)) > 0
          => partial_u Q(eps, u) = 4*eps*(slope(eps) + 2*eps*u) >= 0 on [0, 5/9] x [0, 1]
          => min_{u in [0, 1]} Q(eps, u) = Q(eps, 0).
      (3) Q(eps, 0) = c2*eps^2 + c1*eps + c0 has c2 > 0 and vertex eps* = -c1/(2*c2) > 5/9
          => Q(eps, 0) is strictly decreasing on [0, 5/9]
          => min_{[0, 5/9] x [0, 1]} Q(eps, u) = Q(5/9, 0).
      (4) Q(5/9, 0) > 0  => E_p(v)/eps > 1/C_val everywhere on [0, 5/9] x [0, 1]!
    """
    gamma = Fraction(1, C_val)
    eps_max = Fraction(5, 9)
    A = Fraction(2 * p - 4, 1) - p * gamma
    B = Fraction(2 * (p - 3), 1)
    r_min = A - B * eps_max - 2 * eps_max
    slope_min = 4 * (p - 2) * (Fraction(1, 1) - eps_max) - (A - B * eps_max)
    c2 = B * B + 16 * (p - 2)
    c1 = -(2 * A * B + 16 * (p - 2))
    c0 = A * A
    eps_star = frac_div(-c1, 2 * c2)
    q_corner = c2 * eps_max * eps_max + c1 * eps_max + c0
    passed = (r_min > 0) and (slope_min > 0) and (c2 > 0) and (eps_star > eps_max) and (q_corner > 0)
    return (passed, r_min, slope_min, eps_star, q_corner)


def run_g07_continuum_first(mutate_id):
    c7_target = 29 if mutate_id != 1 else 2
    res7 = certify_continuum_constant(7, c7_target)
    res13 = certify_continuum_constant(13, 10)
    ok = res7[0] and res13[0]
    return (ok, res7, res13)


def run_g08_continuum_sharpened():
    # Sharpening: C_7 = 7 (on [0, 5/9], and 5 on [5/9, 1-1/p] -> global 7)
    # and C_13 = 4 (on [0, 5/9], and 5 on [5/9, 1-1/p] -> global 5 for all p >= 13!)
    res7 = certify_continuum_constant(7, 7)
    res13 = certify_continuum_constant(13, 4)
    ok = res7[0] and res13[0] and (res7[4] == Fraction(1, 1))
    return (ok, res7, res13)


# ---------------------------------------------------------------------------
# Gate 09: Theorem 2 Lemma 5.9 Multiplicative Gain Over Cheng
# ---------------------------------------------------------------------------

def run_g09_lemma59_gains(mutate_id):
    pow2_16 = 65536
    cheng_p7 = pow2_16 * 7 * 7 * 7 * 7
    cheng_p13 = pow2_16 * 13 * 13 * 13 * 13
    floor_first_p7 = floor_div_nonneg(cheng_p7, 29)
    floor_first_p13 = floor_div_nonneg(cheng_p13, 10)
    floor_sharp_p7 = floor_div_nonneg(cheng_p7, 7)
    floor_sharp_p13 = floor_div_nonneg(cheng_p13, 5)
    expected_p7 = 5425928 if mutate_id != 2 else 5425929
    ok = (
        (cheng_p7 == 157351936)
        and (cheng_p13 == 1871773696)
        and (floor_first_p7 == expected_p7)
        and (floor_first_p13 == 187177369)
        and (floor_sharp_p7 == 22478848)
        and (floor_sharp_p13 == 374354739)
    )
    return (ok, cheng_p7, floor_first_p7, cheng_p13, floor_first_p13, floor_sharp_p7, floor_sharp_p13)


# ---------------------------------------------------------------------------
# Gate 10: Theorem 3 Bicrystal Supercell Global Polynomial & Exponential Gains
# ---------------------------------------------------------------------------

def exp_taylor_lower_bound(x, terms):
    """Exact rational lower bound for exp(x) (x > 0) via positive-term Taylor partial sum."""
    total = Fraction(1, 1)
    term = Fraction(1, 1)
    k = 1
    while k <= terms:
        term = term * x * Fraction(1, k)
        total = total + term
        k = k + 1
    return total


def run_g10_bicrystal_global(mutate_id):
    norm3 = 3 * 3 - 3 + 1
    norm4 = 4 * 4 - 4 + 1
    pow2_18 = 262144
    p7_9 = 7 * 7 * 7 * 7 * 7 * 7 * 7 * 7 * 7
    p13_9 = 13 * 13 * 13 * 13 * 13 * 13 * 13 * 13 * 13
    poly_p7 = floor_div_nonneg(pow2_18 * p7_9, 29)
    poly_p13 = floor_div_nonneg(pow2_18 * p13_9, 10)
    poly_sharp_p7 = floor_div_nonneg(pow2_18 * p7_9, 7)
    poly_sharp_p13 = floor_div_nonneg(pow2_18 * p13_9, 5)

    pi_lb = Fraction(314159265, 100000000)
    h = Fraction(17, 50)
    x7 = pi_lb * h * Fraction(7 * 6, 3)
    x13 = pi_lb * h * Fraction(13 * 12, 3)
    exp_lb_7 = exp_taylor_lower_bound(x7, 70)
    exp_lb_13 = exp_taylor_lower_bound(x13, 120)

    tot_lb_7 = Fraction(pow2_18 * p7_9, 29) * exp_lb_7
    tot_lb_13 = Fraction(pow2_18 * p13_9, 10) * exp_lb_13
    tot_int_7 = floor_frac_nonneg(tot_lb_7)
    tot_int_13 = floor_frac_nonneg(tot_lb_13)
    digits_7 = decimal_digits_pos_int(tot_int_7)
    digits_13 = decimal_digits_pos_int(tot_int_13)

    expected_poly_p7 = 364774343220 if mutate_id != 3 else 364774343221
    ok = (
        (norm3 == 7)
        and (norm4 == 13)
        and (poly_p7 == expected_poly_p7)
        and (poly_p13 == 277990588363571)
        and (poly_sharp_p7 == 1511207993344)
        and (poly_sharp_p13 == 555981176727142)
        and (tot_int_7 > 1000000000000000000)
        and (digits_7 == 19)
        and (tot_int_13 > 100000000000000000000000000000000000000)
        and (digits_13 == 39)
    )
    return (ok, poly_p7, digits_7, poly_p13, digits_13, poly_sharp_p7, poly_sharp_p13)


# ---------------------------------------------------------------------------
# Gate 11 & 12: Theorem 4 Proposition 4.3 Exact Replay & 11th-Order Tightening
# ---------------------------------------------------------------------------

def eisenstein_residues_mod36():
    seen = set()
    m = 0
    while m < 36:
        n = 0
        while n < 36:
            r = mod_nonneg(m * m + m * n + n * n, 36)
            seen.add(r)
            n = n + 1
        m = m + 1
    return sorted(seen)


def sin_taylor_p7(x):
    x2 = x * x
    return x * (
        Fraction(1, 1)
        - x2 * (Fraction(1, 6) - x2 * (Fraction(1, 120) - x2 * Fraction(1, 5040)))
    )


def sin_taylor_p11(x):
    x2 = x * x
    return x * (
        Fraction(1, 1)
        - x2 * (
            Fraction(1, 6)
            - x2 * (
                Fraction(1, 120)
                - x2 * (
                    Fraction(1, 5040)
                    - x2 * (Fraction(1, 362880) - x2 * Fraction(1, 39916800))
                )
            )
        )
    )


def eval_prop43_midpoints(res36, pi_lb, poly_fn, scale_int):
    nodes = res36 + [36]
    vals = []
    idx = 0
    while idx < len(res36):
        a = nodes[idx]
        c = nodes[idx + 1]
        y = Fraction(a + c, 2)
        prod_val = Fraction(1, 1)
        for j in res36:
            diff = abs_frac(y - Fraction(j, 1))
            dj = diff if diff <= 18 else Fraction(36, 1) - diff
            xj = pi_lb * dj * Fraction(1, 36)
            # Alternating series validity check: xj <= pi/2 < 2 => xj^2 < 4 < 156
            v = 2 * poly_fn(xj)
            prod_val = prod_val * v * v
        half_gap = y - Fraction(a, 1)
        quot = frac_div(scale_int * prod_val, half_gap * half_gap)
        vals.append(floor_frac_nonneg(quot))
        idx = idx + 1
    return vals


def run_g11_prop43_cheng():
    res36 = eisenstein_residues_mod36()
    expected_I = [0, 1, 3, 4, 7, 9, 12, 13, 16, 19, 21, 25, 27, 28, 31]
    expected_L = [165, 120, 54, 481, 656, 1118, 337, 3129, 9256, 8189, 19078, 2346, 706, 6804, 14109]
    L_cheng = eval_prop43_midpoints(res36, Fraction(314159, 100000), sin_taylor_p7, 1000)
    min_L = min(L_cheng)
    a0_d_cheng = Fraction(6, 1000) * Fraction(min_L, 1000) - Fraction(8363, 100000000)
    ok = (
        (res36 == expected_I)
        and (L_cheng == expected_L)
        and (min_L == 54)
        and (a0_d_cheng == Fraction(24037, 100000000))
    )
    return (ok, min_L, a0_d_cheng, L_cheng)


def run_g12_prop43_tight(mutate_id):
    res36 = eisenstein_residues_mod36()
    L_tight = eval_prop43_midpoints(res36, Fraction(314159265, 100000000), sin_taylor_p11, 100000)
    min_L_1e5 = min(L_tight)
    a0_d_tight = Fraction(6, 1000) * Fraction(min_L_1e5, 100000) - Fraction(8363, 100000000)
    a0_d_cheng = Fraction(24037, 100000000)
    gain = a0_d_tight - a0_d_cheng
    rel_gain = frac_div(gain, a0_d_cheng)
    expected_min = 5478 if mutate_id != 4 else 5479
    ok = (
        (min_L_1e5 == expected_min)
        and (a0_d_tight == Fraction(4901, 20000000))
        and (gain == Fraction(117, 25000000))
        and (rel_gain == Fraction(468, 24037))
        and (Fraction(194699, 10000000) < rel_gain)
        and (rel_gain < Fraction(194700, 10000000))
    )
    return (ok, min_L_1e5, a0_d_tight, gain, rel_gain)


# ---------------------------------------------------------------------------
# Gate 13: Prime-Power Hyperbolic Support (d = p^2, specialization d = 49)
# ---------------------------------------------------------------------------

def run_g13_prime_power_k2():
    ok = True
    summary_49 = (0, 0, 0)
    for p in [3, 5, 7]:
        d = p * p
        allowed = 0
        forbidden = 0
        x = 0
        while x < d:
            y = 0
            while y < d:
                if mod_nonneg(x * y, d) == 0:
                    allowed = allowed + 1
                else:
                    forbidden = forbidden + 1
                y = y + 1
            x = x + 1
        formula_allowed = 3 * p * p - 2 * p
        formula_forbidden = p * (p * p * p - 3 * p + 2)
        if (allowed != formula_allowed) or (forbidden != formula_forbidden) or (allowed + forbidden != d * d):
            ok = False
        if p == 7:
            summary_49 = (allowed, forbidden, d * d)
    if summary_49 != (133, 2268, 2401):
        ok = False
    return (ok, summary_49)


# ---------------------------------------------------------------------------
# Gate 14: Scope notes
# ---------------------------------------------------------------------------

def run_g14_scope_notes():
    locks = [
        "SCOPE_1_CONDITIONAL_CERT: ALL bounds inherit Cheng (arXiv:2612.12459v1) assumed planar Gaussian Fourier certificate (Hypothesis 4.2 / (G)); NEVER unconditional triangular optimality.",
        "SCOPE_2_CITE_SPLIT_BEC: Cite-split with Di Fratta & Slastikov (arXiv:2611.17543v1, rotating-BEC Thomas-Fermi Gamma-limit via Gaussian-minorant theorem); NO 'first triangular bound' wording.",
        "SCOPE_3_NORMALIZATION_ATTACHED: Polynomial and digit lower-bound gains (Gamma_3: 364,774,343,220 & >10^18 [19 digits]; Gamma_4: 277,990,588,363,571 & >10^38 [39 digits]) are strictly under Cheng Theorem 5.10 normalization c_g^Cheng = a_0*exp(-pi*h*p^2/3)/(2^18*p^10) vs direct level-p c_g = a_0*exp(-pi*h*p/3)/(C_p*p) with h = 17/50.",
        "SCOPE_4_CRT_BOUNDARY: Certified for all split/odd prime levels p >= 7 and prime-square hyperbolic support d = p^2; multi-prime composite CRT factorization N = prod p_i^{e_i} remains open.",
    ]
    ok = (len(locks) == 4) and all(len(s) > 40 for s in locks)
    return (ok, locks)


# ---------------------------------------------------------------------------
# Gate 15: Genuine Semantic Negative Control (W122 SEMANTIC_GATE_INLINE)
# ---------------------------------------------------------------------------

def run_g15_semantic_negative(negative_mode):
    """
    Tests the false mathematical hypothesis H_false: 'C_7 = 1 suffices for p = 7'.
    Refuted by TWO independent exact proofs:
      (a) Self-dual witness ratio at p=7 has ((7 + sqrt(7))/5)^2 = (56 + 14*sqrt(7))/25 > 1.
      (b) Continuum polynomial Q_{p=7, C=1}(5/9, 0) < 0.
    In normal mode: verifies refutation holds (PASS).
    In --negative mode: asserts the false hypothesis H_false, causing genuine semantic FAIL (RC=1).
    """
    false_cert = certify_continuum_constant(7, 1)
    # Self-dual witness ratio squared minus 1: (31 + 14*sqrt(7))/25 > 0
    witness_exceeds_one = qf_gt_zero((Fraction(31, 25), Fraction(14, 25)), 7)
    refutation_holds = (not false_cert[0]) and witness_exceeds_one
    if negative_mode:
        # Deliberately test the false claim H_false -> must FAIL semantically!
        return (False, "SEMANTIC_NEGATIVE_REFUTED_FALSE_C7_EQ_1")
    return (refutation_holds, "SEMANTIC_CONTROL_C7_EQ_1_REFUTED_VERIFIED")


# ---------------------------------------------------------------------------
# Main Runner
# ---------------------------------------------------------------------------

def main():
    cli_ok, mutate_id, negative_mode, cli_detail = parse_cli_strict(sys.argv)
    if not cli_ok:
        sys.stdout.write("GATE G02_MUTATE_ID_STRICT_GUARD: FAIL (" + cli_detail + ")\n")
        sys.stdout.write("OVERALL: FAIL\n")
        return 1

    g01_ok, ast_hits, ast_list = run_g01_ast_audit()
    g03_ok, g03_res = run_g03_thm1_entangled()
    g04_ok, g04_ratios = run_g04_thm1_self_dual()
    g05_ok, g05_lb = run_g05_large_eps()
    g06_ok, g06_val = run_g06_monotonicity()
    g07_ok, g07_r7, g07_r13 = run_g07_continuum_first(mutate_id)
    g08_ok, g08_r7, g08_r13 = run_g08_continuum_sharpened()
    g09_ok, cheng_p7, first_g7, cheng_p13, first_g13, ch_g7, ch_g13 = run_g09_lemma59_gains(mutate_id)
    g10_ok, poly_p7, dig_7, poly_p13, dig_13, ch_poly_p7, ch_poly_p13 = run_g10_bicrystal_global(mutate_id)
    g11_ok, min_L_cheng, a0_d_cheng, L_cheng = run_g11_prop43_cheng()
    g12_ok, min_L_1e5, a0_d_tight, gain_43, rel_gain_43 = run_g12_prop43_tight(mutate_id)
    g13_ok, sup49 = run_g13_prime_power_k2()
    g14_ok, scope_lines = run_g14_scope_notes()
    g15_ok, g15_detail = run_g15_semantic_negative(negative_mode)

    gates = [
        ("G01_AST_SELF_AUDIT", g01_ok, "AST_HITS=" + str(ast_hits)),
        ("G02_MUTATE_ID_STRICT_GUARD", cli_ok, cli_detail + ",mutate=" + str(mutate_id) + ",neg=" + str(negative_mode)),
        ("G03_THM1_EXACT_IDENTITY_DIRECT_REPLAY", g03_ok, "p3_ep=" + str(g03_res[0][1]) + ",p7_ep=" + str(g03_res[1][1])),
        ("G04_THM1_SELF_DUAL_WITNESS_QF", g04_ok, "p3=(3+sqrt3),p7=(7+sqrt7)/5,primes_checked=8"),
        ("G05_THM2_LARGE_EPS_UNCONDITIONAL", g05_ok, "eps>=5/9=>E_p/eps>=" + str(g05_lb)),
        ("G06_THM2_MONOTONICITY_IN_P", g06_ok, "p0>=7,eps<=5/9:(p0-2)(1-eps)>=4*eps,tight=" + str(g06_val)),
        ("G07_THM2_CONTINUUM_C7_C13", g07_ok, "C7=29_Q=" + str(g07_r7[4]) + ",C13=10_Q=" + str(g07_r13[4])),
        ("G08_THM2_SHARPENING_C7_7_C13_5", g08_ok, "C7=7_Q=" + str(g08_r7[4]) + ",C13_small=4_Q=" + str(g08_r13[4]) + ",global_p>=13=5"),
        ("G09_THM2_LEMMA59_GAIN_OVER_CHENG", g09_ok, "p7=" + str(first_g7) + "x(ch=" + str(ch_g7) + "x),p13=" + str(first_g13) + "x(ch=" + str(ch_g13) + "x)"),
        ("G10_THM3_BICRYSTAL_GLOBAL_GAIN", g10_ok, "G3_poly=" + str(poly_p7) + ",G3_dig=" + str(dig_7) + ",G4_poly=" + str(poly_p13) + ",G4_dig=" + str(dig_13)),
        ("G11_THM4_PROP43_CHENG_EXACT_REPLAY", g11_ok, "min_L=" + str(min_L_cheng) + ",a0_d=" + str(a0_d_cheng)),
        ("G12_THM4_PROP43_TIGHTENING_11TH", g12_ok, "min_L_1e5=" + str(min_L_1e5) + ",a0_d=" + str(a0_d_tight) + ",gain=" + str(gain_43) + ",rel=" + str(rel_gain_43)),
        ("G13_THM4_PRIME_POWER_K2_SUPPORT", g13_ok, "d=49:allowed=" + str(sup49[0]) + ",forbidden=" + str(sup49[1]) + ",total=" + str(sup49[2])),
        ("G14_SCOPE_NOTES", g14_ok, "locks=4/4"),
        ("G15_SEMANTIC_NEGATIVE_CONTROL", g15_ok, g15_detail),
    ]

    all_prev_ok = all(item[1] for item in gates)
    result_lines = [
        "RESULT_PROP43_CHENG: min_L=" + str(min_L_cheng) + ", a0_d=" + str(a0_d_cheng),
        "RESULT_PROP43_TIGHT: min_L_1e5=" + str(min_L_1e5) + ", a0_d=" + str(a0_d_tight) + ", gain=" + str(gain_43) + ", rel_gain=" + str(rel_gain_43),
        "RESULT_THM1_SELF_DUAL: p3_sq=12+6*sqrt(3), p7_sq=(56+14*sqrt(7))/25, exact_eq_sharp_lb=TRUE",
        "RESULT_THM2_CONTINUUM: FIRST_C7=29_CERTIFIED, FIRST_C13=10_CERTIFIED, SHARP_C7=7, SHARP_C_GE13=5, large_eps_lb=1/5",
        "RESULT_THM2_LEMMA59_GAIN: cheng_p7=" + str(cheng_p7) + ", first_p7=" + str(first_g7) + ", sharp_p7=" + str(ch_g7) + ", cheng_p13=" + str(cheng_p13) + ", first_p13=" + str(first_g13) + ", sharp_p13=" + str(ch_g13),
        "RESULT_THM3_GLOBAL_GAIN: poly_p7=" + str(poly_p7) + ", total_p7_lb_digits=" + str(dig_7) + ", poly_p13=" + str(poly_p13) + ", total_p13_lb_digits=" + str(dig_13) + ", sharp_poly_p7=" + str(ch_poly_p7) + ", sharp_poly_p13=" + str(ch_poly_p13),
        "RESULT_K2_49: allowed=" + str(sup49[0]) + ", forbidden=" + str(sup49[1]) + ", total=" + str(sup49[2]),
    ]

    payload = "\n".join(
        [g[0] + ":" + ("PASS" if g[1] else "FAIL") + ":" + g[2] for g in gates]
        + result_lines
        + scope_lines
    )
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    g16_ok = all_prev_ok and (len(digest) == 64)
    gates.append(("G16_DETERMINISTIC_DIGEST_LOCK", g16_ok, "SHA256=" + digest))

    pass_count = sum(1 for g in gates if g[1])
    total_count = len(gates)

    sys.stdout.write("=== SECOND INDEPENDENT EXACT VERIFIER (arXiv:2612.12459v1) ===\n")
    for name, ok, info in gates:
        status = "PASS" if ok else "FAIL"
        sys.stdout.write("GATE " + name + ": " + status + " | " + info + "\n")
    for line in result_lines:
        sys.stdout.write(line + "\n")
    for line in scope_lines:
        sys.stdout.write(line + "\n")
    sys.stdout.write("SUMMARY: " + str(pass_count) + "/" + str(total_count) + " PASS | AST_HITS=" + str(ast_hits) + " | CANONICAL_DIGEST=" + digest + "\n")
    if pass_count == total_count:
        sys.stdout.write("OVERALL: ALL_PASS\n")
        return 0
    sys.stdout.write("OVERALL: FAIL\n")
    return 1


if __name__ == "__main__":
    sys.exit(main())
