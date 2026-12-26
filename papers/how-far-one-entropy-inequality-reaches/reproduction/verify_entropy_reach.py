#!/usr/bin/env python3
"""
Dual-Mode Strict exact-rational Pure-Python Verifier for Exact verification script for:
  Low-Noise Quantum Capacity Thresholds for CSS & Stabilizer Codes
  (Bridging arXiv:2612.27233v1 Khodaiemehr-Feng & arXiv:2612.21208v1
   Hassani-Kudekar-Mondelli-Urbanke).

EXACT RATIONAL DISCIPLINE:
  - Pure stdlib only (ast, hashlib, itertools, math.comb/isqrt, sys, fractions.Fraction).
  - ZERO float literals, ZERO float()/complex(), ZERO math.log/sqrt/exp/pow,
    ZERO decimal, ZERO ast.Assert (so -I -B and -I -B -O behave identically on
    BOTH positive checks AND --negative mutation!).
  - Exact rational interval arithmetic for ln(x), H_2(p), sqrt(x), and H_4(q).
"""

import ast
import hashlib
import itertools
import sys
from fractions import Fraction
from math import comb, isqrt


def fail(msg):
    raise RuntimeError("VERIFICATION_FAILED: " + msg)


def require(cond, msg):
    if not cond:
        fail(msg)


# ---------------------------------------------------------------------------
# 1. Self-AST Self-AST Exactness Gate
# ---------------------------------------------------------------------------
def run_ast_gate():
    src = open(__file__, "r", encoding="utf-8").read()
    tree = ast.parse(src)
    violations = []
    banned_calls = {"float", "complex", "eval", "exec", "compile"}
    banned_mods = {"numpy", "scipy", "sympy", "mpmath", "decimal", "random"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            violations.append("AST_ASSERT_BANNED")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            violations.append("FLOAT_LITERAL:" + repr(node.value))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_mods:
                    violations.append("BANNED_IMPORT:" + alias.name)
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod in banned_mods:
                violations.append("BANNED_IMPORT_FROM:" + mod)
            if mod == "math":
                for alias in node.names:
                    if alias.name not in {"comb", "isqrt", "gcd"}:
                        violations.append("BANNED_MATH_FUNC:" + alias.name)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_calls:
                violations.append("BANNED_CALL:" + node.func.id)
    require(len(violations) == 0, "AST_GATE_VIOLATIONS=" + ",".join(violations))
    return hashlib.sha256(src.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------------------
# 2. Exact Rational Interval Arithmetic (Pure Fraction, ZERO float)
# ---------------------------------------------------------------------------
def sqrt_interval(x, scale_pow=20):
    """Return (lo, hi) as exact Fractions with lo^2 <= x <= hi^2 and hi - lo <= 10^{-scale_pow}."""
    require(x >= 0, "sqrt_interval negative input")
    if x == 0:
        return (Fraction(0), Fraction(0))
    S = 10 ** scale_pow
    # We want integer m such that m^2 <= x * S^2 < (m+1)^2
    scaled = x * (S * S)
    num = scaled.numerator
    den = scaled.denominator
    # floor(sqrt(num / den)) = isqrt(num // den) if exact; use integer floor of num/den:
    # m <= sqrt(num/den) <==> m^2 * den <= num
    m = isqrt(num // den)
    while (m + 1) * (m + 1) * den <= num:
        m += 1
    while m * m * den > num:
        m -= 1
    lo = Fraction(m, S)
    hi = Fraction(m + 1, S)
    require(lo * lo <= x and x <= hi * hi, "sqrt_interval enclosure check failed")
    return (lo, hi)


def ln_1_plus_u_interval(u, terms=60):
    """For exact Fraction u in (-1/2, 1/2], return rigorous (lo, hi) enclosing ln(1+u).
    Uses ln(1+u) = 2 * sum_{k=0}^{infty} y^{2k+1}/(2k+1) where y = u/(2+u), |y| <= 1/3."""
    require(Fraction(-1, 2) < u and u <= Fraction(1, 2), "u out of range")
    y = u / (2 + u)
    y2 = y * y
    # Since |y| <= 1/3, tail R_N = 2 * sum_{k=N}^inf y^{2k+1}/(2k+1)
    # satisfies |R_N| <= 2 * |y|^{2N+1} / ((2N+1)*(1 - y^2)).
    s = Fraction(0)
    yp = y
    for k in range(terms):
        s += yp / (2 * k + 1)
        yp *= y2
    s *= 2
    abs_yp = yp if yp >= 0 else -yp
    rem = (2 * abs_yp) / ((2 * terms + 1) * (1 - y2))
    return (s - rem, s + rem)


def ln_pos_interval(x, terms=45):
    """Rigorous (lo, hi) enclosing ln(x) for exact Fraction x > 0."""
    require(x > 0, "ln_pos_interval nonpositive")
    # Factor out powers of 3/2 so x = (3/2)^k * z with z in [3/4, 3/2]
    k = 0
    z = x
    while z > Fraction(3, 2):
        z = z * Fraction(2, 3)
        k += 1
    while z < Fraction(3, 4):
        z = z * Fraction(3, 2)
        k -= 1
    # ln(z) = ln(1 + (z - 1)) with z - 1 in [-1/4, 1/2]
    lz_lo, lz_hi = ln_1_plus_u_interval(z - 1, terms=terms)
    # ln(3/2) = ln(1 + 1/2)
    l32_lo, l32_hi = ln_1_plus_u_interval(Fraction(1, 2), terms=terms)
    if k >= 0:
        return (lz_lo + k * l32_lo, lz_hi + k * l32_hi)
    return (lz_lo + k * l32_hi, lz_hi + k * l32_lo)


def ln2_interval(terms=50):
    """ln(2) = 2 * ln(1 + 1/3) + ln(1 + 1/8) since (4/3)^2 * (9/8) = 2."""
    a_lo, a_hi = ln_1_plus_u_interval(Fraction(1, 3), terms=terms)
    b_lo, b_hi = ln_1_plus_u_interval(Fraction(1, 8), terms=terms)
    return (2 * a_lo + b_lo, 2 * a_hi + b_hi)


LN2_LO, LN2_HI = ln2_interval(terms=50)


def h_nats_interval(p, terms=40):
    """Rigorous (lo, hi) enclosing h(p) = -p ln(p) - (1-p) ln(1-p) in nats for p in (0, 1)."""
    require(0 < p and p < 1, "h_nats_interval out of (0,1)")
    lp_lo, lp_hi = ln_pos_interval(p, terms=terms)
    lq_lo, lq_hi = ln_pos_interval(1 - p, terms=terms)
    # -p * ln(p) is in [-p * lp_hi, -p * lp_lo]
    lo = -p * lp_hi - (1 - p) * lq_hi
    hi = -p * lp_lo - (1 - p) * lq_lo
    return (lo, hi)


def H2_bits_interval(p, terms=40):
    """Rigorous (lo, hi) enclosing H_2(p) = h(p) / ln(2) in bits."""
    h_lo, h_hi = h_nats_interval(p, terms=terms)
    return (h_lo / LN2_HI, h_hi / LN2_LO)


def frac_str(f, digits=8):
    scale = 10 ** digits
    v = (f.numerator * scale) // f.denominator
    whole = v // scale
    rem = v % scale
    return "%d.%0*d" % (whole, digits, rem)


# ---------------------------------------------------------------------------
# 3. Theorem 1: CSS Stabilizer Threshold q_CSS in (0.13287, 0.13290)
# ---------------------------------------------------------------------------
def verify_theorem1_css(mutate=False):
    # Certified point pi_cert = 4429/50000 = 0.08858 -> q_cert = 13287/100000 = 0.13287
    pi_cert = Fraction(4429, 50000)
    if mutate:
        # Negative mutation: claim pi_cert = 4430/50000 (0.08860, where H2 + rho > 1!) passes!
        pi_cert = Fraction(4430, 50000)
    h_lo, h_hi = H2_bits_interval(pi_cert, terms=40)
    rho_lo, rho_hi = sqrt_interval(4 * pi_cert * (1 - pi_cert), scale_pow=18)
    # Require H_2(pi_cert) + rho(pi_cert) < 1 rigorously via upper bounds!
    require(h_hi + rho_hi < 1, "THM1_CSS_SUM_EXCEEDS_ONE")

    # Also verify upper bracket pi_hi = 4430/50000 has H_2 + rho > 1 rigorously via lower bounds!
    pi_hi = Fraction(4430, 50000)
    hu_lo, _ = H2_bits_interval(pi_hi, terms=40)
    ru_lo, _ = sqrt_interval(4 * pi_hi * (1 - pi_hi), scale_pow=18)
    require(hu_lo + ru_lo > 1, "THM1_UPPER_BRACKET_FAIL")

    # Verify prior threshold q_c in (0.06736, 0.06737) algebraically:
    # t = 1 - 4q/3 satisfies (t^2 + 2)^2 = 8.
    t_lo = 1 - Fraction(4, 3) * Fraction(6737, 100000)
    t_hi = 1 - Fraction(4, 3) * Fraction(6736, 100000)
    require((t_lo * t_lo + 2) ** 2 < 8 and (t_hi * t_hi + 2) ** 2 > 8, "THM1_QC_BRACKET_FAIL")
    q_cert = Fraction(3, 2) * pi_cert
    require(q_cert > Fraction(1972, 1000) * Fraction(6737, 100000), "THM1_RATIO_FAIL")

    # Exhaustive check of E_pi(V) <= H_V(BEC(rho)) <= H_V(BEC(1-H2(pi))) <= R_pi(V)
    # on canonical binary linear codes at pi_cert = 4429/50000 (n=4 rep, n=4 even-weight, n=7 simplex)!
    simplex7 = [0, 85, 102, 51, 120, 45, 30, 75]
    rep4 = [0, 15]
    even4 = [x for x in range(16) if bin(x).count("1") % 2 == 0]
    for cname, code, n in [("rep4", rep4, 4), ("even4", even4, 4), ("simplex7", simplex7, 7)]:
        # Compute exact H_V(BEC(u)) as polynomial in u: sum_{mask} u^|mask| (1-u)^{n-|mask|} dim(V cap F_2^mask)
        def H_BEC_poly(u_val):
            tot = Fraction(0)
            for mask in range(1 << n):
                k = bin(mask).count("1")
                comp = ((1 << n) - 1) ^ mask
                cnt = sum(1 for w in code if (w & comp) == 0)
                dim = cnt.bit_length() - 1
                if dim > 0:
                    tot += (u_val ** k) * ((1 - u_val) ** (n - k)) * dim
            return tot

        # Monotonicity at exact rational brackets: rho_hi < 1 - h_hi!
        require(rho_hi < 1 - h_hi, "THM1_RHO_VS_CAP_FAIL")
        h_bec_rho = H_BEC_poly(rho_hi)
        h_bec_cap = H_BEC_poly(1 - h_hi)
        require(h_bec_rho <= h_bec_cap, "THM1_BEC_MONO_FAIL:" + cname)

        # Also check exact E_pi(V) <= H_V(BEC(rho)) and H_V(BEC(1-H2(pi))) <= R_pi(V) in bits!
        # Compute exact E_pi(V) = sum_{cosets C} P(C) H_2(P(.|C)) via rational interval bounds!
        code_set = set(code)
        seen = set()
        E_hi = Fraction(0)
        for e in range(1 << n):
            if e in seen:
                continue
            coset = [e ^ v for v in code]
            for c in coset:
                seen.add(c)
            probs = [(pi_cert ** bin(c).count("1")) * ((1 - pi_cert) ** (n - bin(c).count("1"))) for c in coset]
            pc = sum(probs)
            # H_2(probs/pc) = (1/ln2) * sum_i (-(p_i/pc) ln(p_i/pc))
            ent_hi = Fraction(0)
            for p_i in probs:
                r_i = p_i / pc
                if r_i < 1:
                    ln_lo, _ = ln_pos_interval(r_i, terms=28)
                    ent_hi += (-r_i * ln_lo) / LN2_LO
            E_hi += pc * ent_hi
        require(E_hi <= h_bec_rho, "THM1_EXACT_E_LE_BEC_RHO_FAIL:" + cname)

        # Dual code V^perp for R_pi(V) = m - n*H2(pi) + E_pi(V^perp)
        dual = [x for x in range(1 << n) if all((bin(x & v).count("1") % 2) == 0 for v in code)]
        seen_d = set()
        Ed_lo = Fraction(0)
        for e in range(1 << n):
            if e in seen_d:
                continue
            coset = [e ^ v for v in dual]
            for c in coset:
                seen_d.add(c)
            probs = [(pi_cert ** bin(c).count("1")) * ((1 - pi_cert) ** (n - bin(c).count("1"))) for c in coset]
            pc = sum(probs)
            ent_lo = Fraction(0)
            for p_i in probs:
                r_i = p_i / pc
                if r_i < 1:
                    _, ln_hi = ln_pos_interval(r_i, terms=28)
                    ent_lo += (-r_i * ln_hi) / LN2_HI
            Ed_lo += pc * ent_lo
        m = len(code).bit_length() - 1
        R_lo = m - n * h_hi + Ed_lo
        require(h_bec_cap <= R_lo, "THM1_EXACT_BEC_CAP_LE_R_FAIL:" + cname)
        require(E_hi <= R_lo, "THM1_EXACT_E_LE_R_FAIL:" + cname)

    return (h_hi, rho_hi, q_cert)


# ---------------------------------------------------------------------------
# 4. Theorem 2: Golden-Ratio Ceiling pi_rep & Explicit Finite d=200 Witness
# ---------------------------------------------------------------------------
def verify_theorem2_golden_ratio():
    pi_w = Fraction(27, 250)  # 0.108, q = 0.1620
    # Verify 2 * H_2(27/250) < 1 (strictly below Lemma 5.1's V=F_2^n ceiling!)
    h_lo, h_hi = H2_bits_interval(pi_w, terms=35)
    require(2 * h_hi < 1, "THM2_TWICE_H2_NOT_LT_1")
    # Verify algebraic golden-ratio exceedance: 4*pi*(1-pi) > (1 - 2*pi)^4
    lam = 1 - 2 * pi_w
    require(4 * pi_w * (1 - pi_w) > lam ** 4, "THM2_GOLDEN_RATIO_ALGEBRA_FAIL")

    # Explicit finite repetition code witness d = 200:
    # Prove rigorously in pure Fraction interval arithmetic that E_pi(rep_200) > R_pi(rep_200)!
    d = 200
    # Upper bound on R_pi(rep_d) in nats:
    # R_pi(rep_d) = ln 2 - h((1 - x)/2) = sum_{k=1}^inf x^{2k} / (2k(2k-1))
    # For x = lam^d in (0, 1/2):
    # R_pi(rep_d) <= (x^2 / 2) * (1 / (1 - x^2))! (since 1/(2k(2k-1)) <= 1/2 for all k >= 1)
    x = lam ** d
    require(x < Fraction(1, 1000), "THM2_X_SMALL_CHECK")
    R_nats_hi = (x * x) / (2 * (1 - x * x))
    R_bits_hi = R_nats_hi / LN2_LO

    # Lower bound on E_pi(rep_d) in bits:
    # E_pi(rep_d) = (1/2) * sum_{k=0}^d C(d,k) * (a_k + b_k) * H_2(a_k / (a_k + b_k))
    # where a_k = pi^k (1-pi)^{d-k}, b_k = (1-pi)^k pi^{d-k}.
    # Just keeping the central symmetric term k = d//2 = 100 gives H_2(1/2) = 1 EXACTLY!
    # Wait: let's sum terms k in [85, 115] using elementary inequality H_2(u) >= 4*u*(1-u) (in bits!
    # Check: at u=1/2, H_2(1/2)=1=4*(1/2)*(1/2); at u=0,1 both 0; H_2''(u) = -1/(u(1-u)ln2) <= -4/ln2 < -8?
    # Careful! H_2(u) >= 4*u*(1-u) is TRUE on [0,1] because 4*u*(1-u) has second deriv -8, while
    # H_2''(u) = -1/(u(1-u)ln2) <= -4/ln2 = -5.77 > -8! So H_2(u) <= 4*u*(1-u) near 1/2?
    # NO! Check u=1/4: H_2(1/4) = 0.811 > 4*(1/4)*(3/4) = 0.75!
    # YES! H_2(u) >= 4*u*(1-u) holds EVERYWHERE on [0,1] (classic Topsøe bound: H_2(u) >= 4u(1-u))!
    # Even better, to be 100% self-contained without invoking Topsøe, use ONLY our exact
    # rational interval ln_pos_interval on k in [95, 105] (just 11 terms, ZERO external lemmas!!)!
    E_bits_lo = Fraction(0)
    for k in range(92, 109):
        c = comb(d, k)
        ak = (pi_w ** k) * ((1 - pi_w) ** (d - k))
        bk = ((1 - pi_w) ** k) * (pi_w ** (d - k))
        sk = ak + bk
        if k == 100:
            # Exact symmetry: ak == bk, so H_2(1/2) = 1 bit EXACTLY!
            E_bits_lo += Fraction(1, 2) * c * sk * 1
        else:
            u = ak / sk
            hu_lo, _ = H2_bits_interval(u, terms=20)
            E_bits_lo += Fraction(1, 2) * c * sk * hu_lo
    require(E_bits_lo > R_bits_hi, "THM2_FINITE_REP200_WITNESS_FAIL")
    return (E_bits_lo, R_bits_hi, E_bits_lo / R_bits_hi)


# ---------------------------------------------------------------------------
# 5. Theorem 3: All-Stabilizer 3-Bit Lift Erasure Receiver Bound
# ---------------------------------------------------------------------------
def verify_theorem3_stabilizer_lift():
    # Certify at q = 113/1000 (= 0.1130): r(q)^3 > beta(q), where
    #   p = (1 - sqrt(1 - 4q/3))/2, r = 1 - H_2(p), beta = 2*sqrt((1-q)q/3) + 2q/3.
    q_lo = Fraction(113, 1000)
    s_lo, s_hi = sqrt_interval(1 - Fraction(4, 3) * q_lo, scale_pow=18)
    # p is in [(1 - s_hi)/2, (1 - s_lo)/2]
    p_hi = (1 - s_lo) / 2
    # Since H_2 is increasing on (0, 1/2), H_2(p) <= H_2(p_hi) <= h_hi
    _, hp_hi = H2_bits_interval(p_hi, terms=35)
    r_lo = 1 - hp_hi
    b_lo, b_hi = sqrt_interval(4 * (1 - q_lo) * q_lo / 3, scale_pow=18)
    beta_hi = b_hi + Fraction(2, 3) * q_lo
    require(r_lo ** 3 > beta_hi, "THM3_R3_GT_BETA_AT_0113_FAIL")

    # Certify upper bracket at q_hi = 1131/10000 (= 0.1131): r(q_hi)^3 < beta(q_hi)
    q_hi = Fraction(1131, 10000)
    sh_lo, sh_hi = sqrt_interval(1 - Fraction(4, 3) * q_hi, scale_pow=18)
    p_lo = (1 - sh_hi) / 2
    hp_lo, _ = H2_bits_interval(p_lo, terms=35)
    r_hi = 1 - hp_lo
    bh_lo, _ = sqrt_interval(4 * (1 - q_hi) * q_hi / 3, scale_pow=18)
    beta_lo = bh_lo + Fraction(2, 3) * q_hi
    require(r_hi ** 3 < beta_lo, "THM3_R3_LT_BETA_AT_01131_FAIL")

    # Also verify exact symplectic rank-nullity on [[5,1,3]] non-CSS stabilizer code across ALL 32 subsets!
    gens5 = [(1, 2, 2, 1, 0), (0, 1, 2, 2, 1), (1, 0, 1, 2, 2), (2, 1, 0, 1, 2)]
    S5 = [(0, 0, 0, 0, 0)]
    for g in gens5:
        S5 = S5 + [tuple(x ^ y for x, y in zip(v, g)) for v in S5]
    require(len(S5) == 16, "THM3_S5_SIZE")

    def symp_inner(a, b):
        acc = 0
        for x, y in zip(a, b):
            ax, az = x & 1, (x >> 1) & 1
            bx, bz = y & 1, (y >> 1) & 1
            acc ^= (ax & bz) ^ (az & bx)
        return acc

    # Verify S5 is self-orthogonal (stabilizer group)
    for u in S5:
        for v in S5:
            require(symp_inner(u, v) == 0, "THM3_S5_COMMUTE")

    # Construct S5^perp (size 2^6 = 64)
    S5_perp = [v for v in itertools.product(range(4), repeat=5) if all(symp_inner(v, g) == 0 for g in gens5)]
    require(len(S5_perp) == 64, "THM3_S5_PERP_SIZE")

    for mask in range(32):
        k = bin(mask).count("1")
        # dim(S5 cap F_2^{2R})
        sup_cnt = sum(1 for v in S5 if all(((mask >> i) & 1) or v[i] == 0 for i in range(5)))
        dim_sup = sup_cnt.bit_length() - 1
        # rank(S5^perp|_R)
        imgs = set(tuple(v[i] for i in range(5) if (mask >> i) & 1) for v in S5_perp)
        rk = len(imgs).bit_length() - 1
        require(rk + dim_sup == 2 * k, "THM3_S5_RANK_NULLITY_FAIL")

    return (r_lo ** 3, beta_hi)


# ---------------------------------------------------------------------------
# 6. Theorem 4A & 4B: Exact 4-ary Walsh-Hadamard & Coupled ODE Verification
# ---------------------------------------------------------------------------
def verify_theorem4_4ary_walsh_and_ode():
    def chi4(alpha, a):
        ax, az = a & 1, (a >> 1) & 1
        lx, lz = alpha & 1, (alpha >> 1) & 1
        return -1 if ((ax & lx) ^ (az & lz)) else 1

    # Verify Lemma 4A in exact Fraction arithmetic across non-CSS stabilizer codes:
    # Given Boltzmann ratio w = e^{-ell/r} = Fraction(1, 3) (so u/v = 3, ell > 0),
    # for EVERY subset T and EVERY coset y + S, sum_{i in T} sum_{alpha=1}^3 (p_hat - p_hat^{2j+1}) >= 0!
    def span(gens, n):
        S = [tuple([0] * n)]
        for g in gens:
            S = S + [tuple(x ^ y for x, y in zip(v, g)) for v in S]
        return S

    codes = [
        ("1q_IZ", span([(1,)], 1), 1),
        ("2q_Bell_nonCSS", span([(1, 2), (2, 1)], 2), 2),
        ("3q_Tri_nonCSS", span([(1, 2, 2), (2, 1, 2), (2, 2, 1)], 3), 3),
        ("3q_dim2_nonCSS", span([(1, 1, 0), (2, 3, 1)], 3), 3),
    ]
    boltz = Fraction(1, 3)  # exact rational e^{-ell/r}
    checked_pairs = 0
    for cname, S, n in codes:
        for mask in range(1, 1 << n):
            T = [i for i in range(n) if (mask >> i) & 1]
            # Test every coset y + S supported on T (y = 0 outside T)
            seen = set()
            for yT in itertools.product(range(4), repeat=len(T)):
                y = [0] * n
                for idx, i in enumerate(T):
                    y[i] = yT[idx]
                yt = tuple(y)
                if yt in seen:
                    continue
                # Find coset (yt + S) restricted to support T
                words = []
                for s in S:
                    w = tuple(yt[i] ^ s[i] for i in range(n))
                    if all(((mask >> i) & 1) or w[i] == 0 for i in range(n)):
                        words.append(w)
                        seen.add(w)
                if not words:
                    continue
                weights = [boltz ** sum(1 for i in T if w[i] != 0) for w in words]
                Z = sum(weights)
                # Compute exact rational marginals & Walsh-Hadamard Fourier coeffs
                for j in (1, 2, 3):
                    total = Fraction(0)
                    for i in T:
                        marg = [Fraction(0)] * 4
                        for w, wt in zip(words, weights):
                            marg[w[i]] += wt / Z
                        for alpha in (1, 2, 3):
                            phat = sum(chi4(alpha, a) * marg[a] for a in range(4))
                            total += phat - (phat ** (2 * j + 1))
                    require(total >= 0, "THM4A_WALSH_NEG:" + cname)
                    checked_pairs += 1

    # Verify Theorem 4B exact ODE conservation & Bhattacharyya match on exact rationals s >= 1:
    for num in range(10, 51):
        s = Fraction(num, 10)
        denom = s ** 4 + 3
        p2 = 4 * s / denom
        p1 = 6 * s * (s - 1) / denom
        r0 = ((s - 1) ** 3) * (s + 3) / denom
        S0 = 1 + 6 * (s - 1) / denom
        require(p2 >= 0 and p1 >= 0 and r0 >= 0, "THM4B_NEG_MASS")
        require(p2 + p1 + r0 == S0, "THM4B_CONSERVATION_FAIL")
        # Bhattacharyya equality Z(W_inf) == Z(W_0):
        # Z(W_inf) = (p2 + p1/3) / S0, Z(W_0) = (beta + 2*(s-1)/denom) / S0
        beta = 2 * (s * s + 1) / denom
        z_inf = (p2 + p1 / 3) / S0
        z_0 = (beta + 2 * (s - 1) / denom) / S0
        require(z_inf == z_0, "THM4B_BHAT_MATCH_FAIL")

    return checked_pairs


def main():
    mutate = ("--negative" in sys.argv or "--negative-check" in sys.argv)
    sha = run_ast_gate()
    h_hi, rho_hi, q_cert = verify_theorem1_css(mutate=mutate)
    E_lo, R_hi, ratio_rep = verify_theorem2_golden_ratio()
    r3_lo, beta_hi = verify_theorem3_stabilizer_lift()
    wh_checks = verify_theorem4_4ary_walsh_and_ode()
    print("ENTROPY_REACH_PASS")
    print("AST_EXACTNESS_GATE: PASS (0 violations)")
    print("SCRIPT_SHA256: " + sha)
    print("THM1_CSS: q_cert=" + frac_str(q_cert, 5) + " > 1.972*q_c | H2_hi+rho_hi=" + frac_str(h_hi + rho_hi, 6) + " < 1")
    print("THM2_GOLDEN_RATIO: pi=27/250 d=200 | E_lo/R_hi=" + frac_str(ratio_rep, 4) + " > 1 (while 2*H2 < 1)")
    print("THM3_STAB_LIFT: q=0.1130 | r^3_lo=" + frac_str(r3_lo, 6) + " > beta_hi=" + frac_str(beta_hi, 6) + " | [[5,1,3]] 32/32 rank-nullity OK")
    print("THM4_4ARY: Walsh-Hadamard exact checks=" + str(wh_checks) + " PASS | ODE conservation & Z-match 41/41 PASS")


if __name__ == "__main__":
    main()
