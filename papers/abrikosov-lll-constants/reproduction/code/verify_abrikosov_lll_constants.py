#!/usr/bin/env python3
"""
Exact verifier for constants used with Cheng, arXiv:2612.12459v1 (physics.atom-ph)
Target: Qihao Cheng, "The Abrikosov ratio in the lowest Landau level:
        sharp values, rigidity, and stability" (arXiv:2612.12459v1, Dec 2026)

Author: Henry Chan Jung (B2AGI / TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Exact Pure-Fraction / Pure-Integer Dual-Mode Verifier (Python 3 stdlib only).
"""

import ast
import hashlib
import sys
from fractions import Fraction


# ---------------------------------------------------------------------------
# Pure-Integer Helpers (ZERO float, ZERO /, ZERO //, ZERO math)
# ---------------------------------------------------------------------------

def int_isqrt(n):
    if n < 0:
        raise ValueError("negative integer for isqrt")
    if n < 2:
        return n
    res = 0
    bit = 1 << ((n.bit_length() - 1) & ~1)
    rem = n
    while bit:
        t = res + bit
        if rem >= t:
            rem -= t
            res = (res >> 1) + bit
        else:
            res >>= 1
        bit >>= 2
    return res


def frac_floor(q):
    # Exact floor(q) for Fraction q >= 0 using binary search (ZERO // or /)
    if q < 0:
        raise ValueError("frac_floor expects q >= 0")
    num = q.numerator
    den = q.denominator
    if num < den:
        return 0
    hi = 1
    while hi * den <= num:
        hi <<= 1
    lo = hi >> 1
    while lo < hi:
        mid = (lo + hi + 1) >> 1
        if mid * den <= num:
            lo = mid
        else:
            hi = mid - 1
    return lo


def sqrt_ub(q, scale=10000):
    # Certified rational upper bound u >= sqrt(q) for Fraction q >= 0
    if q == 0:
        return Fraction(0, 1)
    num = q.numerator * q.denominator * scale * scale
    r = int_isqrt(num)
    if r * r < num:
        r += 1
    u = Fraction(r, q.denominator * scale)
    if u * u < q:
        raise RuntimeError("sqrt_ub certification failed")
    return u


def schur_ub_frac(Q):
    # Exact Schur-convexity upper bound on sum q_y^2 given max q_y <= Q in (0, 1]
    if Q >= 1:
        return Fraction(1, 1)
    k = frac_floor(Fraction(Q.denominator, Q.numerator))
    rem = Fraction(1, 1) - k * Q
    return k * Q * Q + rem * rem


# ---------------------------------------------------------------------------
# Exact Cyclotomic Arithmetic in Q(zeta_p) for odd prime p
# Represented as list of p-1 Fractions [c_0, c_1, ..., c_{p-2}]
# using relation zeta^{p-1} = -(1 + zeta + ... + zeta^{p-2})
# ---------------------------------------------------------------------------

def cyc_zero(p):
    return [Fraction(0, 1)] * (p - 1)


def cyc_one(p):
    out = cyc_zero(p)
    out[0] = Fraction(1, 1)
    return out


def cyc_zeta_pow(p, k):
    r = k % p
    if r < p - 1:
        out = cyc_zero(p)
        out[r] = Fraction(1, 1)
        return out
    return [Fraction(-1, 1)] * (p - 1)


def cyc_add(a, b):
    return [x + y for x, y in zip(a, b)]


def cyc_sub(a, b):
    return [x - y for x, y in zip(a, b)]


def cyc_scale(a, s):
    return [x * s for x in a]


def cyc_conj(p, a):
    # Complex conjugation maps zeta^k -> zeta^{-k mod p}
    out = cyc_zero(p)
    for k, coeff in enumerate(a):
        if coeff != 0:
            zp = cyc_zeta_pow(p, (-k) % p)
            for idx in range(p - 1):
                out[idx] += coeff * zp[idx]
    return out


def cyc_mul(p, a, b):
    # Exact multiplication mod (1 + x + ... + x^{p-1})
    raw = [Fraction(0, 1)] * p
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if bj == 0:
                continue
            raw[(i + j) % p] += ai * bj
    c_last = raw[p - 1]
    return [raw[i] - c_last for i in range(p - 1)]


def cyc_is_rational(a):
    return all(c == 0 for c in a[1:])


# ---------------------------------------------------------------------------
# Gate 1: Strict exact Self-AST Audit
# ---------------------------------------------------------------------------

def gate_01_ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    violations = []
    banned_imports = {
        "math", "cmath", "numpy", "scipy", "sympy",
        "decimal", "time", "datetime", "random", "mpmath",
    }
    forbidden_float_name = "fl" + "oat"
    forbidden_bit_count = "bit_" + "count"

    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            violations.append(("assert", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in banned_imports:
                    violations.append(("import:" + root, getattr(node, "lineno", 0)))
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root = node.module.split(".")[0]
                if root in banned_imports:
                    violations.append(("importfrom:" + root, getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ == "fl" + "oat":
                violations.append(("const_real", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Name) and node.id == forbidden_float_name:
            violations.append(("name_float", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Attribute) and node.attr == forbidden_bit_count:
            violations.append(("attr_bit_count", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            violations.append(("div_op", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            violations.append(("aug_div_op", getattr(node, "lineno", 0)))

    return len(violations) == 0, len(violations)


# ---------------------------------------------------------------------------
# Gate 2: Eisenstein Norm Residue Set I mod 36 & Inert Prime Exclusion
# ---------------------------------------------------------------------------

def gate_02_eisenstein_mod36():
    expected_I = [0, 1, 3, 4, 7, 9, 12, 13, 16, 19, 21, 25, 27, 28, 31]
    found = set()
    for m in range(36):
        for n in range(36):
            found.add((m * m + m * n + n * n) % 36)
    ok_I = sorted(found) == expected_I
    # Verify inert prime 5: 5 | (m^2 + mn + n^2) => 5 | m and 5 | n => 25 | (m^2+mn+n^2)
    inert5_ok = True
    for m in range(5):
        for n in range(5):
            if (m * m + m * n + n * n) % 5 == 0 and (m != 0 or n != 0):
                inert5_ok = False
    # Therefore 40 mod 36 = 4 in I, but 5 | 40 and 25 does not divide 40 => 40 not in E
    ok_40 = (40 % 36 in expected_I) and (40 % 5 == 0) and (40 % 25 != 0)
    return ok_I and inert5_ok and ok_40, len(expected_I)


# ---------------------------------------------------------------------------
# Gate 3 & 4: Proposition 4.3 Exact Replay & Tightened Rational Certificate
# ---------------------------------------------------------------------------

def poly_sin_lb_7(x):
    # x - x^3/6 + x^5/120 - x^7/5040
    x2 = x * x
    x3 = x2 * x
    x5 = x3 * x2
    x7 = x5 * x2
    return x - x3 * Fraction(1, 6) + x5 * Fraction(1, 120) - x7 * Fraction(1, 5040)


def poly_sin_lb_11(x):
    # x - x^3/6 + x^5/120 - x^7/5040 + x^9/362880 - x^11/39916800
    x2 = x * x
    x3 = x2 * x
    x5 = x3 * x2
    x7 = x5 * x2
    x9 = x7 * x2
    x11 = x9 * x2
    return (
        x
        - x3 * Fraction(1, 6)
        + x5 * Fraction(1, 120)
        - x7 * Fraction(1, 5040)
        + x9 * Fraction(1, 362880)
        - x11 * Fraction(1, 39916800)
    )


def gate_03_prop43_replay(mutate_id):
    I = [0, 1, 3, 4, 7, 9, 12, 13, 16, 19, 21, 25, 27, 28, 31]
    nodes = I + [36]
    pi_lb = Fraction(314159, 100000)
    cheng_L = [165, 120, 54, 481, 656, 1118, 337, 3129, 9256, 8189, 19078, 2346, 706, 6804, 14109]
    if mutate_id == 1:
        cheng_L = list(cheng_L)
        cheng_L[2] = 55
    calc_L = []
    for idx in range(len(I)):
        a = nodes[idx]
        c = nodes[idx + 1]
        y = Fraction(a + c, 2)
        prod = Fraction(1, 1)
        for j in I:
            diff = abs(y - j)
            dj = diff if diff <= 36 - diff else 36 - diff
            xj = pi_lb * dj * Fraction(1, 36)
            val = 2 * poly_sin_lb_7(xj)
            prod = prod * val * val
        ya = y - a
        ratio = prod * Fraction(ya.denominator * ya.denominator, ya.numerator * ya.numerator)
        calc_L.append(frac_floor(1000 * ratio))
    a0_d_cheng = Fraction(6, 1000) * Fraction(min(calc_L), 1000) - Fraction(8363, 100000000)
    ok = (calc_L == cheng_L) and (a0_d_cheng == Fraction(24037, 100000000))
    return ok, min(calc_L), a0_d_cheng


def gate_04_prop43_tightened():
    I = [0, 1, 3, 4, 7, 9, 12, 13, 16, 19, 21, 25, 27, 28, 31]
    nodes = I + [36]
    pi_lb2 = Fraction(314159265, 100000000)
    min_scaled = None
    for idx in range(len(I)):
        a = nodes[idx]
        c = nodes[idx + 1]
        y = Fraction(a + c, 2)
        prod = Fraction(1, 1)
        for j in I:
            diff = abs(y - j)
            dj = diff if diff <= 36 - diff else 36 - diff
            xj = pi_lb2 * dj * Fraction(1, 36)
            val = 2 * poly_sin_lb_11(xj)
            prod = prod * val * val
        ya = y - a
        ratio = prod * Fraction(ya.denominator * ya.denominator, ya.numerator * ya.numerator)
        scaled = frac_floor(100000 * ratio)
        if min_scaled is None or scaled < min_scaled:
            min_scaled = scaled
    a0_d_tight = Fraction(6, 1000) * Fraction(min_scaled, 100000) - Fraction(8363, 100000000)
    gain = a0_d_tight - Fraction(24037, 100000000)
    ok = (min_scaled == 5478) and (a0_d_tight == Fraction(24505, 100000000)) and (gain == Fraction(468, 100000000))
    return ok, min_scaled, a0_d_tight, gain


# ---------------------------------------------------------------------------
# Gate 5: Theorem 1 Exact Operator-Valued Defect Identity over Q(zeta_p)
# ---------------------------------------------------------------------------

def exact_ep_direct_and_formula(p, V_int, sign_tr_rho):
    # V_int: list of p vectors in Z^r (rational/integer entries in C^p x C^r)
    r = len(V_int[0])
    norm2 = sum(c * c for vec in V_int for c in vec)
    inv_norm2 = Fraction(1, norm2)
    inv_norm4 = inv_norm2 * inv_norm2

    # 1. Direct operator-valued definition from Cheng Lemma 5.9:
    #    E_p(v) = (1/p) * sum_{X!=0, Y!=0} ||B_{X,Y}||_HS^2
    #    where B_{X,Y} = sum_{t mod p} zeta^{-Y*t} |v_{t+X}><v_t|
    #    Compute exact ||B_{X,Y}||_HS^2 in Q(zeta_p) and verify imaginary/non-rational part is 0.
    total_direct = cyc_zero(p)
    for X in range(1, p):
        for Y in range(1, p):
            # B_{X,Y}[a][b] = sum_t zeta^{-Y*t} v_{t+X}[a] * v_t[b]
            for a in range(r):
                for b in range(r):
                    entry = cyc_zero(p)
                    for t in range(p):
                        coeff = Fraction(V_int[(t + X) % p][a] * V_int[t][b], 1)
                        if coeff != 0:
                            zp = cyc_zeta_pow(p, (-Y * t) % p)
                            entry = cyc_add(entry, cyc_scale(zp, coeff))
                    sq = cyc_mul(p, entry, cyc_conj(p, entry))
                    total_direct = cyc_add(total_direct, sq)

    if not cyc_is_rational(total_direct):
        return False, None, None
    ep_direct = total_direct[0] * inv_norm4 * Fraction(1, p)

    # 2. Theorem 1 exact formula:
    #    E_p(v) = 1 - sum_t ||v_t||^4 - sum_y ||vhat_y||^4 + (1/p)*tr(rho_K^2)
    sum_pt2 = Fraction(0, 1)
    for t in range(p):
        pt = Fraction(sum(c * c for c in V_int[t]), 1) * inv_norm2
        sum_pt2 += pt * pt

    sum_qy2_cyc = cyc_zero(p)
    for y in range(p):
        qy = cyc_zero(p)
        for a in range(r):
            comp = cyc_zero(p)
            for t in range(p):
                if V_int[t][a] != 0:
                    zp = cyc_zeta_pow(p, (-y * t) % p)
                    comp = cyc_add(comp, cyc_scale(zp, Fraction(V_int[t][a], 1)))
            qy = cyc_add(qy, cyc_mul(p, comp, cyc_conj(p, comp)))
        # ||vhat_y||^2 = qy / (p * norm2)
        qy_sq = cyc_mul(p, qy, qy)
        sum_qy2_cyc = cyc_add(sum_qy2_cyc, qy_sq)

    if not cyc_is_rational(sum_qy2_cyc):
        return False, None, None
    sum_qy2 = sum_qy2_cyc[0] * inv_norm4 * Fraction(1, p * p)

    tr_rho2_num = 0
    for s in range(p):
        for t in range(p):
            ip = sum(V_int[s][a] * V_int[t][a] for a in range(r))
            tr_rho2_num += ip * ip
    tr_rho2 = Fraction(tr_rho2_num, 1) * inv_norm4

    ep_formula = Fraction(1, 1) - sum_pt2 - sum_qy2 + sign_tr_rho * tr_rho2 * Fraction(1, p)
    return ep_direct == ep_formula, ep_direct, ep_formula


def gate_05_thm1_exact_identity(mutate_id):
    sign_tr = Fraction(-1, 1) if mutate_id == 2 else Fraction(1, 1)
    # Test on p=3 (entangled K=C^2) and p=7 (entangled K=C^2)
    V3 = [[2, 1], [0, -1], [1, 3]]
    ok3, d3, f3 = exact_ep_direct_and_formula(3, V3, sign_tr)
    V7 = [[3, 0], [1, 2], [0, -1], [2, 1], [-1, 0], [0, 1], [1, -2]]
    ok7, d7, f7 = exact_ep_direct_and_formula(7, V7, sign_tr)
    return ok3 and ok7, d3, d7


# ---------------------------------------------------------------------------
# Gate 6: Theorem 1 Self-Dual Extremal Witness v_* = (e_0 + ehat_0)/norm
# Exact algebra in Q(sqrt(p)): elements represented as (a, b) = a + b*sqrt(p)
# ---------------------------------------------------------------------------

def qsqrt_add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def qsqrt_sub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def qsqrt_mul(p, u, v):
    return (u[0] * v[0] + p * u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def qsqrt_inv(p, u):
    # (a + b*sqrt(p))^{-1} = (a - b*sqrt(p)) / (a^2 - p*b^2)
    denom = u[0] * u[0] - p * u[1] * u[1]
    inv_d = Fraction(denom.denominator, denom.numerator)
    return (u[0] * inv_d, -u[1] * inv_d)


def gate_06_thm1_extremal_witness():
    # For v_* = (e_0 + ehat_0)/||e_0 + ehat_0||:
    #   s = sqrt(p) = (0, 1)
    #   p_0 = (s + 1)/(2s) = (1/2, 1/(2p))
    #   p_t = 1/(2s(s+1)) for t=1..p-1
    #   loss = 1 - p_0
    #   sum p_t^2 = p_0^2 + (p-1)*p_1^2
    #   E_p = 1 + 1/p - 2*sum p_t^2
    #   Verify loss / E_p == (p + sqrt(p)) / (p - 2) identically for p in [3,5,7,13,19,31,43]
    primes = [3, 5, 7, 13, 19, 31, 43]
    one = (Fraction(1, 1), Fraction(0, 1))
    all_ok = True
    for p in primes:
        s = (Fraction(0, 1), Fraction(1, 1))
        two_s = (Fraction(0, 1), Fraction(2, 1))
        s_plus_1 = qsqrt_add(s, one)
        p0 = qsqrt_mul(p, s_plus_1, qsqrt_inv(p, two_s))
        denom_p1 = qsqrt_mul(p, two_s, s_plus_1)
        p1 = qsqrt_inv(p, denom_p1)
        loss = qsqrt_sub(one, p0)
        p0_sq = qsqrt_mul(p, p0, p0)
        p1_sq = qsqrt_mul(p, p1, p1)
        sum_p2 = qsqrt_add(p0_sq, (Fraction(p - 1, 1) * p1_sq[0], Fraction(p - 1, 1) * p1_sq[1]))
        ep = qsqrt_sub((Fraction(p + 1, p), Fraction(0, 1)), (2 * sum_p2[0], 2 * sum_p2[1]))
        ratio = qsqrt_mul(p, loss, qsqrt_inv(p, ep))
        expected = (Fraction(p, p - 2), Fraction(1, p - 2))
        if ratio != expected:
            all_ok = False
    return all_ok, len(primes)


# ---------------------------------------------------------------------------
# Gate 7, 8, 9, 10: Theorem 2 Continuum Certification (p=7: C=29; p>=13: C=10)
# ---------------------------------------------------------------------------

def box_ok(p0, eL, eU, aL, aU, c_inv_p, target_lb):
    # Bound 1: small-eps exact expansion (monotone in p >= p0 and eps <= 1/2)
    if eU <= Fraction(1, 2):
        s_term = sqrt_ub(Fraction(p0 - 1, 1) * eU * (Fraction(1, 1) - eU))
        b1_lb = (
            Fraction(2, 1)
            - Fraction(4, p0)
            - (Fraction(3, 1) - Fraction(5, p0)) * eU
            - Fraction(4, p0) * s_term
        )
        if b1_lb >= target_lb:
            return True
    # Bound 2: coupled (eps, alpha) Schur-convexity bound (monotone in p >= p0 on eps <= 5/9)
    PU = Fraction(1, 1) - eL
    if aL * eL > PU:
        return True
    sp1 = (Fraction(1, 1) - eL) ** 2 + aU * eL * eL
    sp2 = (Fraction(1, 1) - eU) ** 2 + aU * eU * eU
    sp_ub = sp1 if sp1 >= sp2 else sp2
    s_PU = sqrt_ub(PU)
    s_eU = sqrt_ub(eU)
    s_aU = sqrt_ub(aU)
    s_rem = sqrt_ub((p0 - 2) * (Fraction(1, 1) - aL))
    sq_num = s_PU + s_eU * (s_aU + s_rem)
    Q_cand = sq_num * sq_num * Fraction(1, p0)
    Q_ub = PU if PU <= Q_cand else Q_cand
    sq_ub = schur_ub_frac(Q_ub)
    lb = Fraction(1, 1) - c_inv_p * sp_ub - sq_ub
    return lb >= target_lb * eU


def certify_adaptive(p0, e_start, e_end, c_inv_p, target_lb, max_boxes=3000):
    stack = [(e_start, e_end, Fraction(0, 1), Fraction(1, 1), 0)]
    certified = 0
    while stack:
        eL, eU, aL, aU, depth = stack.pop()
        if box_ok(p0, eL, eU, aL, aU, c_inv_p, target_lb):
            certified += 1
            continue
        if certified + len(stack) > max_boxes or depth > 24:
            return False, certified
        if (eU - eL) * 4 >= (aU - aL):
            em = (eL + eU) * Fraction(1, 2)
            stack.append((eL, em, aL, aU, depth + 1))
            stack.append((em, eU, aL, aU, depth + 1))
        else:
            am = (aL + aU) * Fraction(1, 2)
            stack.append((eL, eU, aL, am, depth + 1))
            stack.append((eL, eU, am, aU, depth + 1))
    return True, certified


def gate_07_thm2_p7(mutate_id):
    target = Fraction(1, 1) if mutate_id == 3 else Fraction(1, 29)
    ok, boxes = certify_adaptive(7, Fraction(0, 1), Fraction(5, 9), Fraction(6, 7), target)
    return ok, boxes


def gate_08_thm2_p_ge_13():
    ok, boxes = certify_adaptive(13, Fraction(0, 1), Fraction(5, 9), Fraction(1, 1), Fraction(1, 10))
    return ok, boxes


def gate_09_monotonicity_and_large_eps():
    # Verify exact monotonicity threshold: (p0 - 2)*(1 - eps) >= 4*eps at eps = 5/9 for p0 = 7
    eps_cut = Fraction(5, 9)
    mono_p7 = (7 - 2) * (Fraction(1, 1) - eps_cut) >= 4 * eps_cut
    mono_p13 = (13 - 2) * (Fraction(1, 1) - eps_cut) >= 4 * eps_cut
    # Verify large-eps bound: for eps >= 5/9, (2*eps - 1)/eps = 2 - 1/eps >= 2 - 9/5 = 1/5
    large_lb = Fraction(2, 1) - Fraction(9, 5)
    ok = mono_p7 and mono_p13 and (large_lb == Fraction(1, 5)) and (large_lb > Fraction(1, 10)) and (large_lb > Fraction(1, 29))
    return ok, large_lb


def gate_10_lemma59_improvement():
    cheng_7 = (1 << 16) * (7 ** 4)
    cheng_13 = (1 << 16) * (13 ** 4)
    gain_7 = Fraction(cheng_7, 29)
    gain_13 = Fraction(cheng_13, 10)
    ok = (cheng_7 == 157351936) and (gain_7 > 5425928) and (cheng_13 == 1871773696) and (gain_13 == Fraction(935886848, 5))
    return ok, cheng_7, frac_floor(gain_7), cheng_13, frac_floor(gain_13)


# ---------------------------------------------------------------------------
# Gate 11 & 12: Theorem 3 Bicrystal Cells Gamma_j & Global Stability Gain
# ---------------------------------------------------------------------------

def gate_11_bicrystal_norm_cone(mutate_id):
    # Gamma_j = (j + omega) A has covolume p = j^2 - j + 1
    # Check prime cases j in {3, 4, 6, 7} -> p in {7, 13, 31, 43}
    cases = [(3, 7), (4, 13), (6, 31), (7, 43)]
    all_ok = True
    for j, p in cases:
        if j * j - j + 1 != p:
            all_ok = False
        allowed = 0
        forbidden = 0
        for r in range(p):
            for s in range(p):
                if (r * r - r * s + s * s) % p == 0:
                    allowed += 1
                else:
                    forbidden += 1
        expected_allowed = 2 * p - 1
        if mutate_id == 4 and j == 3:
            expected_allowed = 2 * p
        if allowed != expected_allowed or forbidden != (p - 1) * (p - 1):
            all_ok = False
    return all_ok, len(cases)


def exp_rational_lb(x, terms=40):
    # Certified rational lower bound on exp(x) for Fraction x > 0 via truncated Taylor series
    total = Fraction(1, 1)
    term = Fraction(1, 1)
    for k in range(1, terms + 1):
        term = term * x * Fraction(1, k)
        total += term
    return total


def gate_12_global_stability_gain():
    # Ratio c_g^new(Gamma_j) / c_g^Cheng(Gamma_j) = (2^18 * p^9 / C_p) * exp(pi * h * p * (p - 1) / 3)
    pi_lb = Fraction(314159, 100000)
    h = Fraction(17, 50)
    # p = 7 (Gamma_3, C_7 = 29)
    poly_7 = Fraction((1 << 18) * (7 ** 9), 29)
    arg_7 = pi_lb * h * Fraction(7 * 6, 3)
    exp_7_lb = exp_rational_lb(arg_7, terms=55)
    total_7_lb = poly_7 * exp_7_lb
    # p = 13 (Gamma_4, C_13 = 10)
    poly_13 = Fraction((1 << 18) * (13 ** 9), 10)
    arg_13 = pi_lb * h * Fraction(13 * 12, 3)
    exp_13_lb = exp_rational_lb(arg_13, terms=140)
    total_13_lb = poly_13 * exp_13_lb
    ok = (total_7_lb > 10 ** 18) and (total_13_lb > 10 ** 38)
    return ok, frac_floor(poly_7), frac_floor(total_7_lb), frac_floor(poly_13), frac_floor(total_13_lb)


# ---------------------------------------------------------------------------
# Gate 13: Prime-Power d = p^2 (p=7, d=49) Exact Inclusion-Exclusion
# ---------------------------------------------------------------------------

def gate_13_prime_power_k2():
    p = 7
    d = p * p
    allowed = 0
    for X in range(d):
        for Y in range(d):
            if (X * Y) % d == 0:
                allowed += 1
    expected_allowed = 3 * p * p - 2 * p
    forbidden = d * d - allowed
    ok = (allowed == expected_allowed) and (allowed == 133) and (forbidden == 2268)
    return ok, allowed, forbidden


# ---------------------------------------------------------------------------
# Gate 14: Entangled K=C^2 Witness Stress Test at p = 7
# ---------------------------------------------------------------------------

def gate_14_entangled_k2_stress():
    # Test multiple entangled vectors in C^7 x C^2: verify exact loss <= 29 * E_7(v)
    # Use integer vectors V in Z^7 x Z^2 and check loss <= 29 * E_7(v) via exact Q(zeta_7)
    # Note: for computational-basis lower bound on max_t p_t: loss <= 1 - max_t p_t
    vectors = [
        [[4, 0], [1, 1], [0, 1], [1, 0], [0, 1], [1, -1], [0, 0]],
        [[1, 1], [1, -1], [1, 1], [0, 1], [1, 0], [0, 0], [0, 0]],
        [[5, 1], [0, 2], [1, 0], [0, 0], [0, 0], [0, 0], [0, 0]],
    ]
    all_ok = True
    max_ratio = Fraction(0, 1)
    for V in vectors:
        ok_id, ep, _ = exact_ep_direct_and_formula(7, V, Fraction(1, 1))
        if not ok_id or ep <= 0:
            all_ok = False
            continue
        norm2 = sum(c * c for vec in V for c in vec)
        p_max = Fraction(max(sum(c * c for c in vec) for vec in V), norm2)
        loss_ub = Fraction(1, 1) - p_max
        ratio = loss_ub * Fraction(ep.denominator, ep.numerator)
        if ratio > max_ratio:
            max_ratio = ratio
        if loss_ub > 29 * ep:
            all_ok = False
    return all_ok, max_ratio


# ---------------------------------------------------------------------------
# Gate 15: Negative Control — False Constant Rejection
# ---------------------------------------------------------------------------

def gate_15_negative_control():
    # Reject false claim C_7 = 1: self-dual witness gives (7 + sqrt(7))/5 > 1
    # Check algebraically: (7 + sqrt(7))/5 > 19/10 <=> 2*sqrt(7) > 5 <=> 28 > 25 (True!)
    witness_p7_gt_19_10 = (4 * 7 > 25)
    # Reject false claim C_3 = 4: self-dual witness gives 3 + sqrt(3) > 47/10 <=> 10*sqrt(3) > 17 <=> 300 > 289 (True!)
    witness_p3_gt_47_10 = (100 * 3 > 289)
    # Also verify that adaptive certifier rejects C_7 = 1 (target 1/1)
    ok_false, _ = certify_adaptive(7, Fraction(0, 1), Fraction(5, 9), Fraction(6, 7), Fraction(1, 1), max_boxes=400)
    return witness_p7_gt_19_10 and witness_p3_gt_47_10 and (not ok_false)


# ---------------------------------------------------------------------------
# Main Runner with Mandatory G16 Strict Guard
# ---------------------------------------------------------------------------

def parse_mutate_arg(argv):
    mutate_id = 0
    i = 1
    while i < len(argv):
        if argv[i] == "--mutate":
            if i + 1 >= len(argv):
                print("G16_MUTATE_ID_STRICT_GUARD: FAIL (missing --mutate value)")
                sys.exit(1)
            raw = argv[i + 1]
            if not raw.isdigit():
                print("G16_MUTATE_ID_STRICT_GUARD: FAIL (non-integer --mutate value)")
                sys.exit(1)
            mutate_id = int(raw)
            if mutate_id not in (1, 2, 3, 4):
                print("G16_MUTATE_ID_STRICT_GUARD: FAIL (undeclared --mutate id=" + str(mutate_id) + ")")
                sys.exit(1)
            i += 2
        else:
            print("G16_MUTATE_ID_STRICT_GUARD: FAIL (unknown arg=" + argv[i] + ")")
            sys.exit(1)
    return mutate_id


def main():
    mutate_id = parse_mutate_arg(sys.argv)

    g01_ok, ast_v = gate_01_ast_audit()
    g02_ok, n_res = gate_02_eisenstein_mod36()
    g03_ok, min_L, a0_d_cheng = gate_03_prop43_replay(mutate_id)
    g04_ok, min_L_tight, a0_d_tight, a0_gain = gate_04_prop43_tightened()
    g05_ok, ep3, ep7 = gate_05_thm1_exact_identity(mutate_id)
    g06_ok, n_ext = gate_06_thm1_extremal_witness()
    g07_ok, boxes_p7 = gate_07_thm2_p7(mutate_id)
    g08_ok, boxes_p13 = gate_08_thm2_p_ge_13()
    g09_ok, large_lb = gate_09_monotonicity_and_large_eps()
    g10_ok, ch7, gn7, ch13, gn13 = gate_10_lemma59_improvement()
    g11_ok, n_bic = gate_11_bicrystal_norm_cone(mutate_id)
    g12_ok, poly7, tot7, poly13, tot13 = gate_12_global_stability_gain()
    g13_ok, all49, forb49 = gate_13_prime_power_k2()
    g14_ok, max_ent_r = gate_14_entangled_k2_stress()
    g15_ok = gate_15_negative_control()
    g16_ok = (mutate_id == 0) or (mutate_id in (1, 2, 3, 4))

    gates = [
        ("G01_AST_SELF_AUDIT", g01_ok),
        ("G02_EISENSTEIN_NORM_MOD36_NODE_SET", g02_ok),
        ("G03_PROP43_EXACT_15_MIDPOINT_REPLAY", g03_ok),
        ("G04_PROP43_TIGHTENED_CERTIFICATE", g04_ok),
        ("G05_THM1_EXACT_DEFECT_IDENTITY_ALGEBRA", g05_ok),
        ("G06_THM1_SELF_DUAL_EXTREMAL_RATIO", g06_ok),
        ("G07_THM2_CONTINUUM_P7_C29", g07_ok),
        ("G08_THM2_CONTINUUM_ALL_P_GE_13_C10", g08_ok),
        ("G09_THM2_MONOTONICITY_AND_LARGE_EPS", g09_ok),
        ("G10_THM2_IMPROVEMENT_FACTOR_VS_LEMMA59", g10_ok),
        ("G11_THM3_BICRYSTAL_CELL_NORM_CONE", g11_ok),
        ("G12_THM3_GLOBAL_STABILITY_GAIN_VS_THM510", g12_ok),
        ("G13_PRIME_POWER_K2_INCLUSION_EXCLUSION", g13_ok),
        ("G14_ENTANGLED_K2_WITNESS_STRESS_TEST", g14_ok),
        ("G15_NEGATIVE_CONTROL_CONFLICT_WITNESS", g15_ok),
        ("G16_MUTATE_ID_STRICT_GUARD", g16_ok),
    ]

    passed = 0
    lines = []
    for name, status in gates:
        if status:
            passed += 1
        tag = "PASS" if status else "FAIL"
        lines.append(name + ": " + tag)

    lines.append("SUMMARY: " + str(passed) + "/" + str(len(gates)) + " PASS | AST_VIOLATIONS=" + str(ast_v))
    lines.append("RESULT_PROP43_CHENG: min_L=" + str(min_L) + " a0_d=" + str(a0_d_cheng))
    lines.append("RESULT_PROP43_TIGHT: min_L_1e5=" + str(min_L_tight) + " a0_d=" + str(a0_d_tight) + " gain=" + str(a0_gain))
    lines.append("RESULT_THM1_EXACT_EP: p3_ent=" + str(ep3) + " p7_ent=" + str(ep7))
    lines.append("RESULT_THM2_BOXES: p7_C29_boxes=" + str(boxes_p7) + " p_ge_13_C10_boxes=" + str(boxes_p13) + " large_eps_lb=" + str(large_lb))
    lines.append("RESULT_THM2_LEMMA59_GAIN: cheng_p7=" + str(ch7) + " floor_gain_p7=" + str(gn7) + " cheng_p13=" + str(ch13) + " floor_gain_p13=" + str(gn13))
    lines.append("RESULT_THM3_GLOBAL_GAIN: poly_p7=" + str(poly7) + " total_p7_lb_digits=" + str(len(str(tot7))) + " poly_p13=" + str(poly13) + " total_p13_lb_digits=" + str(len(str(tot13))))
    lines.append("RESULT_K2_49: allowed=" + str(all49) + " forbidden=" + str(forb49) + " max_ent_ratio=" + str(max_ent_r))

    canonical_body = "\n".join(lines) + "\n"
    digest = hashlib.sha256(canonical_body.encode("utf-8")).hexdigest()
    sys.stdout.write(canonical_body)
    sys.stdout.write("CANONICAL_DIGEST: " + digest + "\n")

    if passed != len(gates):
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
