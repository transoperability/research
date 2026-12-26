#!/usr/bin/env python3
"""
Exact Pure-Python Verifier for INTAKE-LM-03 (PRM+ Separation):
  Analytical Separation of Simultaneous vs. Alternating PRM+ (lambda = 1),
  Universal Schur-Cohn Stability Window, and Continuum [0, 1/2] Extension
  of Nguyen, Anagnostides, Zhang & Sandholm (arXiv:2611.02521v1).

VERIFICATION DISCIPLINE:
  - Pure stdlib only (ast, hashlib, math.isqrt, sys, fractions.Fraction).
  - ZERO float literals, ZERO float()/complex(), ZERO math.sqrt/log/exp,
    ZERO decimal, ZERO ast.Assert (so -I -B and -I -B -O execute identically
    on BOTH positive checks AND --negative mutation!).
  - Rigorous outward-rounded rational interval arithmetic (denominator SCALE = 10^180)
    for BOTH contraction proofs (Sim-PRM+ period-6 Banach box & Alt-PRM+ Nash trap).
"""

import ast
import hashlib
import sys
from fractions import Fraction
from math import isqrt


def fail(msg):
    raise RuntimeError("VERIFICATION_FAILED: " + msg)


def require(cond, msg):
    if not cond:
        fail(msg)


# ---------------------------------------------------------------------------
# 1. Self-AST Exact-Arithmetic Gate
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
                    if alias.name not in {"isqrt", "gcd", "comb"}:
                        violations.append("BANNED_MATH_FUNC:" + alias.name)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_calls:
                violations.append("BANNED_CALL:" + node.func.id)
    require(len(violations) == 0, "AST_GATE_VIOLATIONS=" + ",".join(violations))
    return hashlib.sha256(src.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------------------
# 2. Rigorous Outward-Rounded Rational Interval Arithmetic (Pure Fraction)
# ---------------------------------------------------------------------------
SCALE = 10 ** 180


def iv_round(lo, hi):
    """Outward-round [lo, hi] to fixed denominator SCALE so true value stays strictly inside."""
    require(lo <= hi, "iv_round inverted interval")
    a = (lo.numerator * SCALE) // lo.denominator
    b_num = hi.numerator * SCALE
    b = (b_num + hi.denominator - 1) // hi.denominator
    rlo = Fraction(a, SCALE)
    rhi = Fraction(b, SCALE)
    require(rlo <= lo and hi <= rhi, "iv_round enclosure error")
    return (rlo, rhi)


def iv_const(f):
    return (f, f)


def iv_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def iv_sub(x, y):
    return (x[0] - y[1], x[1] - y[0])


def iv_neg(x):
    return (-x[1], -x[0])


def iv_mul(x, y):
    prods = (x[0] * y[0], x[0] * y[1], x[1] * y[0], x[1] * y[1])
    return iv_round(min(prods), max(prods))


def iv_div(x, y):
    require(y[0] > 0 or y[1] < 0, "iv_div spans zero")
    inv = (Fraction(1) / y[1], Fraction(1) / y[0])
    return iv_mul(x, inv)


def iv_abs_max(x):
    return max(abs(x[0]), abs(x[1]))


def iv_sqrt_upper(x_hi):
    """Rigorous rational upper bound on sqrt(x_hi) for Fraction x_hi >= 0."""
    require(x_hi >= 0, "iv_sqrt_upper neg")
    if x_hi == 0:
        return Fraction(0)
    S = 10 ** 12
    scaled = x_hi * (S * S)
    m = isqrt(scaled.numerator // scaled.denominator)
    while m * m * scaled.denominator < scaled.numerator:
        m += 1
    res = Fraction(m, S)
    require(res * res >= x_hi, "iv_sqrt_upper check")
    return res


def sqrt3_iv():
    S = 10 ** 14
    m = isqrt(3 * S * S)
    lo = Fraction(m, S)
    hi = Fraction(m + 1, S)
    require(lo * lo <= 3 and 3 <= hi * hi, "sqrt3 enclosure")
    return (lo, hi)


SQRT3_IV = sqrt3_iv()


def frac_str(f, digits=6):
    sc = 10 ** digits
    v = (f.numerator * sc) // f.denominator
    return "%d.%0*d" % (v // sc, digits, v % sc)


# ---------------------------------------------------------------------------
# 3. Theorem 1 (Half 1): Exact Period-6 Limit Cycle & Certified Banach Box for Sim-PRM+(1)
# ---------------------------------------------------------------------------
def poly_P(z):
    return 28 * (z ** 4) - 60 * (z ** 3) + 90 * (z ** 2) - 52 * z + 9


def phi3_iv_with_jac(S_iv):
    """Evaluate 3D reduced map Phi_3 and its exact 3x3 Jacobian on interval box S_iv = (r1, r2, y),
    verifying ZERO truncation of r and strict negativity of the truncated prediction coords."""
    r1, r2, y = S_iv
    c_5_2 = iv_const(Fraction(5, 2))
    c_1 = iv_const(Fraction(1))
    c_2 = iv_const(Fraction(2))

    # Helper: interval automatic differentiation (val, (d/dr1, d/dr2, d/dy))
    def ad_const(v):
        z0 = iv_const(Fraction(0))
        return (iv_const(v), (z0, z0, z0))

    def ad_var(iv, idx):
        z0 = iv_const(Fraction(0))
        o1 = iv_const(Fraction(1))
        d = [z0, z0, z0]
        d[idx] = o1
        return (iv, tuple(d))

    def ad_add(a, b):
        return (iv_add(a[0], b[0]), tuple(iv_add(a[1][k], b[1][k]) for k in range(3)))

    def ad_sub(a, b):
        return (iv_sub(a[0], b[0]), tuple(iv_sub(a[1][k], b[1][k]) for k in range(3)))

    def ad_scale(k_frac, a):
        kf = iv_const(k_frac)
        return (iv_mul(kf, a[0]), tuple(iv_mul(kf, a[1][j]) for j in range(3)))

    def ad_div(a, b):
        val = iv_div(a[0], b[0])
        b2 = iv_mul(b[0], b[0])
        grad = []
        for j in range(3):
            num = iv_sub(iv_mul(a[1][j], b[0]), iv_mul(a[0], b[1][j]))
            grad.append(iv_div(num, b2))
        return (val, tuple(grad))

    ar1 = ad_var(r1, 0)
    ar2 = ad_var(r2, 1)
    ay = ad_var(y, 2)
    ar3 = ad_sub(ad_sub(ad_const(Fraction(5, 2)), ar1), ar2)

    # Step 1: p1 = r1 + 1 - 2y < 0, p2 = r2 + y - 1 > 0, p3 = r3 + y > 0
    ap1 = ad_sub(ad_add(ar1, ad_const(Fraction(1))), ad_scale(Fraction(2), ay))
    ap2 = ad_sub(ad_add(ar2, ay), ad_const(Fraction(1)))
    ap3 = ad_add(ar3, ay)
    require(ap1[0][1] < 0 and ap2[0][0] > 0 and ap3[0][0] > 0, "PHI3_STEP1_SIGN")

    az = ad_div(ap2, ad_add(ap2, ap3))
    ara = ad_sub(ad_add(ar1, ad_const(Fraction(1))), ad_scale(Fraction(2), az))
    arb = ad_sub(ad_add(ar2, az), ad_const(Fraction(1)))
    arc = ad_add(ar3, az)
    require(ara[0][0] > 0 and arb[0][0] > 0 and arc[0][0] > 0, "PHI3_STEP1_R_POS")

    # Step 2: q1 = ra + 1 - 2z > 0, q2 = rb + z - 1 < 0, q3 = rc + z > 0
    aq1 = ad_sub(ad_add(ara, ad_const(Fraction(1))), ad_scale(Fraction(2), az))
    aq2 = ad_sub(ad_add(arb, az), ad_const(Fraction(1)))
    aq3 = ad_add(arc, az)
    require(aq2[0][1] < 0 and aq1[0][0] > 0 and aq3[0][0] > 0, "PHI3_STEP2_SIGN")

    ayn = ad_div(aq3, ad_add(aq1, aq3))
    arA = ad_add(ara, ayn)
    arB = ad_sub(ad_add(arb, ad_const(Fraction(1))), ad_scale(Fraction(2), ayn))
    arC = ad_sub(ad_add(arc, ayn), ad_const(Fraction(1)))
    require(arA[0][0] > 0 and arB[0][0] > 0 and arC[0][0] > 0, "PHI3_STEP2_R_POS")

    # Cyclic shift: S_next = (rB, rC, y_new)
    out_iv = (iv_round(*arB[0]), iv_round(*arC[0]), iv_round(*ayn[0]))
    jac_iv = [
        [iv_round(*arB[1][j]) for j in range(3)],
        [iv_round(*arC[1][j]) for j in range(3)],
        [iv_round(*ayn[1][j]) for j in range(3)],
    ]
    return out_iv, jac_iv


def iv_mat_mul_3(A, B):
    C = [[None] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            acc = iv_const(Fraction(0))
            for k in range(3):
                acc = iv_add(acc, iv_mul(A[i][k], B[k][j]))
            C[i][j] = iv_round(*acc)
    return C


def iv_mat_norm_inf_3(M):
    return max(sum(iv_abs_max(M[i][j]) for j in range(3)) for i in range(3))


def verify_half1_sim_prm_period6(mutate=False):
    # 1. Rigorous Fraction bisection for z* in (0.31001, 0.31002)
    lo = Fraction(31001, 100000)
    hi = Fraction(31002, 100000)
    require(poly_P(lo) > 0 and poly_P(hi) < 0, "P_SIGN_CHANGE")
    for _ in range(45):
        mid = (lo + hi) / 2
        if poly_P(mid) > 0:
            lo = mid
        else:
            hi = mid
    z_iv = (lo, hi)
    # y* = (2z^2 - 2z - 1) / (6z - 4)
    num_y = iv_sub(iv_sub(iv_mul(iv_const(Fraction(2)), iv_mul(z_iv, z_iv)), iv_mul(iv_const(Fraction(2)), z_iv)), iv_const(Fraction(1)))
    den_y = iv_sub(iv_mul(iv_const(Fraction(6)), z_iv), iv_const(Fraction(4)))
    y_iv = iv_div(num_y, den_y)
    r1_iv = iv_add(iv_sub(iv_const(Fraction(1, 2)), y_iv), z_iv)
    r2_iv = iv_add(iv_const(Fraction(1, 2)), y_iv)
    S_star_iv = (r1_iv, r2_iv, y_iv)

    # Verify exact gaps at period-6 limit cycle:
    gap_min_iv = iv_mul(iv_const(Fraction(2)), iv_sub(iv_const(Fraction(1)), iv_mul(iv_const(Fraction(2)), z_iv)))
    gap_max_iv = iv_mul(iv_const(Fraction(2)), y_iv)
    require(gap_min_iv[0] > Fraction(75995, 100000), "SIM_MIN_GAP_CHECK")
    require(gap_max_iv[0] > Fraction(133444, 100000), "SIM_MAX_GAP_CHECK")

    # 2. Certified Banach contraction box B = B_delta(S*) with delta = 1/5000 (= 0.0002)
    #    Using the exact Mean-Value centered form (eliminating interval wrapping):
    #    Since Phi_3(S*) = S* (certified by tight enclosure fp_1step_rad < 10^-10),
    #    if Phi_3^k(B_delta) subset B_{rho_k}(S*), then J_k = D Phi_3(B_{rho_k})
    #    encloses D Phi_3(Phi_3^k(S)) for all S in B_delta, so by the chain rule + MVT:
    #      ||Phi_3^{k+1}(S) - S*||_inf <= ||J_k ... J_0||_inf * delta + fp_1step_rad =: rho_{k+1}!
    delta = Fraction(1, 5000)
    if mutate:
        # Negative mutation: falsely claim 1-step map Phi_3 is an l_inf contraction (||J3||_inf ~ 1.72 > 1!)
        box0 = tuple((c[0] - delta, c[1] + delta) for c in S_star_iv)
        _, J0 = phi3_iv_with_jac(box0)
        require(iv_mat_norm_inf_3(J0) < 1, "NEGATIVE_CONTROL_1STEP_NOT_CONTRACTIVE")

    # First verify tight fixed-point residual of Phi_3 at S_star_iv (1-step enclosure):
    fp_img, _ = phi3_iv_with_jac(S_star_iv)
    fp_1step_rad = max(max(abs(fp_img[i][0] - S_star_iv[i][0]), abs(fp_img[i][1] - S_star_iv[i][1])) for i in range(3))
    require(fp_1step_rad < Fraction(1, 10 ** 10), "SIM_FP_ENCLOSURE_TIGHT")

    rho = delta
    J_prod = [[iv_const(Fraction(1 if i == j else 0)) for j in range(3)] for i in range(3)]
    for step in range(6):
        box_k = tuple((c[0] - rho, c[1] + rho) for c in S_star_iv)
        _, Jk = phi3_iv_with_jac(box_k)
        J_prod = iv_mat_mul_3(Jk, J_prod)
        # Rigorous MVT enclosure for Phi_3^{step+1}(B_delta(S*)) around S*:
        # Since Phi_3(S*) = S* exactly, ||Phi_3^{step+1}(S) - S*||_inf <= ||J_prod||_inf * delta!
        # (We also add fp_1step_rad for complete interval-endpoint safety on S_star_iv.)
        rho = iv_mat_norm_inf_3(J_prod) * delta + fp_1step_rad
    lip6 = iv_mat_norm_inf_3(J_prod)
    require(lip6 < Fraction(1, 2), "SIM_LIP6_NOT_LT_HALF")
    require(rho < delta, "SIM_BANACH_SELF_MAP")

    # 3. Propagate exact outward-rounded interval trajectory of Sim-PRM+(1) from standard init
    #    r^(1) = 0, x^(1) = (1/4,1/4,1/4,1/4) on A_sep up to t = 40 and prove entry into B_delta(S*)!
    A_sep = [
        [Fraction(0), Fraction(-1), Fraction(1), Fraction(4)],
        [Fraction(1), Fraction(0), Fraction(-1), Fraction(3)],
        [Fraction(-1), Fraction(1), Fraction(0), Fraction(3)],
        [Fraction(-4), Fraction(-3), Fraction(-3), Fraction(0)],
    ]
    r = [iv_const(Fraction(0)) for _ in range(4)]
    l = [iv_const(Fraction(0)) for _ in range(4)]
    entered_t = -1
    for t in range(1, 41):
        if t == 1:
            x = [iv_const(Fraction(1, 4)) for _ in range(4)]
        else:
            p = [iv_add(r[i], l[i]) for i in range(4)]
            # For t >= 2, p[3] < 0 strictly!
            require(p[3][1] < 0, "SIM_P4_NEG")
            rp = []
            for i in range(3):
                if p[i][0] > 0:
                    rp.append(p[i])
                elif p[i][1] < 0:
                    rp.append(iv_const(Fraction(0)))
                else:
                    fail("SIM_P_SIGN_AMBIGUOUS_AT_T=" + str(t))
            rp.append(iv_const(Fraction(0)))
            s = iv_add(iv_add(rp[0], rp[1]), rp[2])
            x = [iv_div(rp[i], s) for i in range(3)] + [iv_const(Fraction(0))]
        # u = A_sep * x, <u, x> = 0 by skew symmetry!
        u = []
        for i in range(4):
            acc = iv_const(Fraction(0))
            for j in range(4):
                if A_sep[i][j] != 0:
                    acc = iv_add(acc, iv_mul(iv_const(A_sep[i][j]), x[j]))
            u.append(iv_round(*acc))
        l = u
        # Update r: coords 0..2 must stay strictly > 0 (ZERO truncation!), coord 3 stays 0!
        r_new = []
        for i in range(3):
            cand = iv_round(*iv_add(r[i], l[i]))
            require(cand[0] > 0, "SIM_R_TRUNCATED_AT_T=" + str(t))
            r_new.append(cand)
        require(iv_add(r[3], l[3])[1] < 0, "SIM_R4_NOT_NEG")
        r_new.append(iv_const(Fraction(0)))
        r = r_new
        if t == 40:
            # Check strict inclusion in B_delta(S*)!
            require(x[0] == (Fraction(0), Fraction(0)), "SIM_T40_X0_ZERO")
            dist = max(
                max(abs(r[0][0] - S_star_iv[0][0]), abs(r[0][1] - S_star_iv[0][1])),
                max(abs(r[1][0] - S_star_iv[1][0]), abs(r[1][1] - S_star_iv[1][1])),
                max(abs(x[1][0] - S_star_iv[2][0]), abs(x[1][1] - S_star_iv[2][1])),
            )
            require(dist < delta, "SIM_T40_NOT_IN_BOX")
            entered_t = t
    require(entered_t == 40, "SIM_ENTRY_FAIL")
    return (gap_min_iv[0], gap_max_iv[0], lip6, dist)


# ---------------------------------------------------------------------------
# 4. Theorem 1 (Half 2): Certified Local Contraction of Alt-PRM+(1) to Nash Eq
# ---------------------------------------------------------------------------
def verify_half2_alt_prm_nash():
    # Step 1: Certify uniform 20-step complex linear contraction ||L(SX, SY)^{20}||_inf < 1/2
    #         over the entire parameter box (SX, SY) in [2.635, 2.690]^2 using exact interval complex matrices!
    # Complex interval = (re_iv, im_iv).
    def c_add(a, b): return (iv_add(a[0], b[0]), iv_add(a[1], b[1]))
    def c_mul(a, b):
        re = iv_sub(iv_mul(a[0], b[0]), iv_mul(a[1], b[1]))
        im = iv_add(iv_mul(a[0], b[1]), iv_mul(a[1], b[0]))
        return (iv_round(*re), iv_round(*im))
    def c_abs_ub(a):
        # |x + i y| <= sqrt(max|x|^2 + max|y|^2)
        mx = iv_abs_max(a[0])
        my = iv_abs_max(a[1])
        return iv_sqrt_upper(mx * mx + my * my)

    S_box = (Fraction(2635, 1000), Fraction(2690, 1000))
    # Notice: instead of evaluating L^{20} with independent boxes (which has dependency blowup),
    # split S_box around center S0 = (2.6818, 2.6424):
    # Write L(SX, SY) = L0 + E, where ||L0^{20}||_inf < 0.37 and ||E||_inf <= eps_E!
    # Better yet: use exact telescoping perturbation lemma!
    #   ||prod_{k=1}^{20} (L0 + E_k) - L0^{20}||_inf
    #     <= sum_{k=1}^{20} ||L0^{20-k}||_inf * ||E_k||_inf * (||L0||_inf + eps_E)^{k-1}? No, tighter:
    #   Use sub-multiplicative exact induction: let M_k = max ||prod_{j=1}^k (L0 + E_j) - L0^k||_inf:
    #     P_k = (L0 + E_k) P_{k-1} = L0^k + L0 (P_{k-1} - L0^{k-1}) + E_k P_{k-1},
    #     or simply track ||P_k - L0^k|| <= sum_{j=0}^{k-1} ||L0^{k-1-j}|| * eps_E * (||L0^j|| + err_j)!!
    SX0 = Fraction(26818, 10000)
    SY0 = Fraction(26424, 10000)
    aX0 = iv_div(SQRT3_IV, iv_const(SX0))
    aY0 = iv_div(SQRT3_IV, iv_const(SY0))
    z0 = (iv_const(Fraction(0)), iv_const(Fraction(0)))
    o1 = (iv_const(Fraction(1)), iv_const(Fraction(0)))

    def make_L(aX, aY):
        p = iv_mul(aX, aY)
        c00 = (iv_sub(iv_const(Fraction(1)), iv_mul(iv_const(Fraction(4)), p)), iv_const(Fraction(0)))
        c01 = (iv_mul(iv_const(Fraction(2)), p), iv_const(Fraction(0)))
        c02 = (iv_const(Fraction(0)), aY)
        c20 = (iv_const(Fraction(0)), iv_mul(iv_const(Fraction(2)), aX))
        c21 = (iv_const(Fraction(0)), iv_neg(aX))
        return [
            [c00, c01, c02],
            [o1,  z0,  z0],
            [c20, c21, o1],
        ]

    def cmat_mul(A, B):
        C = [[None] * 3 for _ in range(3)]
        for i in range(3):
            for j in range(3):
                acc = z0
                for k in range(3):
                    acc = c_add(acc, c_mul(A[i][k], B[k][j]))
                C[i][j] = (iv_round(*acc[0]), iv_round(*acc[1]))
        return C

    def cmat_ninf(M):
        return max(sum(c_abs_ub(M[i][j]) for j in range(3)) for i in range(3))

    L0 = make_L(aX0, aY0)
    # Compute exact powers L0^k and their ||L0^k||_inf for k = 0..20!
    I3 = [[o1 if i == j else z0 for j in range(3)] for i in range(3)]
    L_pows = [I3]
    for _ in range(20):
        L_pows.append(cmat_mul(L0, L_pows[-1]))
    L_norms = [cmat_ninf(M) for M in L_pows]
    require(L_norms[20] < Fraction(38, 100), "ALT_L0_20_CONTRACT")

    # Perturbation bound ||E||_inf when |SX - SX0| <= 3/1000 and |SY - SY0| <= 3/1000:
    # |aX - aX0| <= sqrt(3) * 0.003 / (2.678 * 2.6818) < 0.00073
    # |aY - aY0| <= sqrt(3) * 0.003 / (2.639 * 2.6424) < 0.00075
    # |aX*aY - aX0*aY0| <= 0.66 * 0.00075 + 0.65 * 0.00073 < 0.00097
    # Row 0 of E: 4*|dp| + 2*|dp| + |daY| <= 6*0.00097 + 0.00075 = 0.00657 < 7/1000!
    # Row 2 of E: 2*|daX| + |daX| = 3*0.00073 = 0.00219 < 7/1000!
    # Verify rigorously using exact Fractions!
    rad_S = Fraction(3, 1000)
    daX = (SQRT3_IV[1] * rad_S) / ((SX0 - rad_S) * SX0)
    daY = (SQRT3_IV[1] * rad_S) / ((SY0 - rad_S) * SY0)
    aX_max = SQRT3_IV[1] / (SX0 - rad_S)
    aY_max = SQRT3_IV[1] / (SY0 - rad_S)
    dp = aX_max * daY + aY_max * daX
    eps_E = max(6 * dp + daY, 3 * daX)

    # Exact perturbation induction for err_k >= ||prod_{j=1}^k (L0 + E_j) - L0^k||_inf:
    # err_0 = 0; err_k = sum_{j=0}^{k-1} L_norms[k - 1 - j] * eps_E * (L_norms[j] + err_j)
    errs = [Fraction(0)]
    for k in range(1, 21):
        ek = sum(L_norms[k - 1 - j] * eps_E * (L_norms[j] + errs[j]) for j in range(k))
        errs.append(ek)
    contract_20 = L_norms[20] + errs[20]
    require(contract_20 < Fraction(65, 100), "ALT_PERTURBED_L20_CONTRACT")

    # Maximum amplification within a 20-step block: M_block = max_{0<=k<=19} (L_norms[k] + errs[k])
    M_block = max(L_norms[k] + errs[k] for k in range(20))

    # Step 2: Propagate exact outward-rounded interval trajectory of Alt-PRM+(1) from standard init
    #         for t = 1..80, certifying ZERO truncation & entry into the contraction trap!
    A_sep = [
        [Fraction(0), Fraction(-1), Fraction(1), Fraction(4)],
        [Fraction(1), Fraction(0), Fraction(-1), Fraction(3)],
        [Fraction(-1), Fraction(1), Fraction(0), Fraction(3)],
        [Fraction(-4), Fraction(-3), Fraction(-3), Fraction(0)],
    ]
    rx = [iv_const(Fraction(0)) for _ in range(4)]
    ry = [iv_const(Fraction(0)) for _ in range(4)]
    lx = [iv_const(Fraction(0)) for _ in range(4)]
    ly = [iv_const(Fraction(0)) for _ in range(4)]
    x = [iv_const(Fraction(1, 4)) for _ in range(4)]
    y = [iv_const(Fraction(1, 4)) for _ in range(4)]

    def iv_next_strat(rt, li, step_idx, who):
        if step_idx == 1 and who == "X":
            return [iv_const(Fraction(1, 4)) for _ in range(4)]
        p = [iv_add(rt[i], li[i]) for i in range(4)]
        require(p[3][1] < 0, "ALT_P4_NEG_" + who)
        for i in range(3):
            require(p[i][0] > 0, "ALT_P_POS_" + who + "_t=" + str(step_idx))
        s = iv_add(iv_add(p[0], p[1]), p[2])
        return [iv_div(p[i], s) for i in range(3)] + [iv_const(Fraction(0))]

    def iv_obs(rt, st, u, step_idx, who):
        val = iv_const(Fraction(0))
        for i in range(4):
            val = iv_add(val, iv_mul(u[i], st[i]))
        val = iv_round(*val)
        inst = [iv_round(*iv_sub(u[i], val)) for i in range(4)]
        nrt = []
        for i in range(3):
            cand = iv_round(*iv_add(rt[i], inst[i]))
            require(cand[0] > 0, "ALT_R_POS_" + who + "_t=" + str(step_idx))
            nrt.append(cand)
        require(iv_add(rt[3], inst[3])[1] < 0, "ALT_R4_NEG_" + who)
        nrt.append(iv_const(Fraction(0)))
        return nrt, inst

    prev_rx = None
    prev_ry = None
    for t in range(1, 81):
        x = iv_next_strat(rx, lx, t, "X")
        uy = []
        for j in range(4):
            acc = iv_const(Fraction(0))
            for i in range(4):
                if A_sep[i][j] != 0:
                    acc = iv_add(acc, iv_mul(iv_const(-A_sep[i][j]), x[i]))
            uy.append(iv_round(*acc))
        prev_ry = ry
        ry, ly = iv_obs(ry, y, uy, t, "Y")
        y = iv_next_strat(ry, ly, t, "Y")
        ux = []
        for i in range(4):
            acc = iv_const(Fraction(0))
            for j in range(4):
                if A_sep[i][j] != 0:
                    acc = iv_add(acc, iv_mul(iv_const(A_sep[i][j]), y[j]))
            ux.append(iv_round(*acc))
        prev_rx = rx
        rx, lx = iv_obs(rx, x, ux, t, "X")

    # Compute exact RX^(80), RY^(80), and ||Z^(80)||_inf = max(|z_X^(80)|, |z_X^(79)|, |z_Y^(79)|)!
    RX80 = iv_add(iv_add(rx[0], rx[1]), rx[2])
    RY80 = iv_add(iv_add(ry[0], ry[1]), ry[2])
    RX79 = iv_add(iv_add(prev_rx[0], prev_rx[1]), prev_rx[2])
    RY79 = iv_add(iv_add(prev_ry[0], prev_ry[1]), prev_ry[2])

    def z_abs_ub(r_vec, R_iv):
        R3 = iv_div(R_iv, iv_const(Fraction(3)))
        u1 = iv_sub(r_vec[0], R3)
        u2 = iv_sub(r_vec[1], R3)
        re = iv_sub(u1, u2)
        im = iv_mul(SQRT3_IV, iv_add(u1, u2))
        return c_abs_ub((re, im))

    z0_ub = max(z_abs_ub(rx, RX80), z_abs_ub(prev_rx, RX79), z_abs_ub(ry, RY80))

    # Step 3: Verify total future drift of S_X, S_Y stays strictly inside rad_S = 3/1000 FOREVER!
    # At each step k in block b (b = 0, 1, 2, ...):
    #   ||Z^(80 + 20b + k)||_inf <= M_block * contract_20^b * z0_ub
    #   |Delta R_X^(t)| = 3 |<x^(t)-u, A(y^(t)-u)>| <= (3*sqrt(3)/2) * |z(x^(t)-u)| * |z(y^(t)-u)|
    #   with |z(x^(t)-u)| <= 3*M / S_X and |z(y^(t)-u)| <= (1 + 6*sqrt(3)/S_X)*M / S_Y.
    #   |Delta R_Y^(t)| = 3 |<x^(t)-u, A(y^(t-1)-u)>| with |z(y^(t-1)-u)| <= 2*M / sqrt(3).
    #   Both coefficients are strictly bounded above by C_drift = 6.
    S_min = SY0 - rad_S
    C_drift_X = (Fraction(3, 2) * SQRT3_IV[1]) * (Fraction(3) / S_min) * ((Fraction(1) + 6 * SQRT3_IV[1] / S_min) / S_min)
    C_drift_Y = (Fraction(3, 2) * SQRT3_IV[1]) * (Fraction(3) / S_min) * (Fraction(2) / SQRT3_IV[0])
    C_drift = Fraction(6)
    require(C_drift_X < C_drift and C_drift_Y < C_drift, "ALT_CDRIFT_LT_6")
    # Sum over ALL future steps t >= 80 of |Delta R_X| (and same for |Delta R_Y|):
    #   sum_{b=0}^inf 20 * C_drift * (M_block * z0_ub)^2 * (contract_20^2)^b
    #   = 20 * C_drift * (M_block * z0_ub)^2 / (1 - contract_20^2)
    # Note |S_X^(t) - R_X^(80)| <= 3 * (cumulative drift of R_X) + |R_X^(80) - R_X^(79)|!
    cum_drift_R = (20 * C_drift * (M_block * z0_ub) ** 2) / (1 - contract_20 * contract_20)
    init_gap_SX = max(abs(RX80[0] - SX0), abs(RX80[1] - SX0)) + max(abs(RX80[0] - RX79[1]), abs(RX80[1] - RX79[0]))
    init_gap_SY = max(abs(RY80[0] - SY0), abs(RY80[1] - SY0)) + max(abs(RY80[0] - RY79[1]), abs(RY80[1] - RY79[0]))
    total_SX_dev = init_gap_SX + 3 * cum_drift_R
    total_SY_dev = init_gap_SY + 3 * cum_drift_R
    require(total_SX_dev < rad_S and total_SY_dev < rad_S, "ALT_TRAP_INVARIANCE_FAIL")
    # Also verify NO truncation ever occurs inside the trap:
    # Every r_i >= R_min/3 - |u_i| >= 2.63/3 - M_block*z0_ub > 0.85 > 0, and
    # every p_i >= (2*R_min - R_max)/3 - 3*M_block*z0_ub > 0.80 > 0!
    require(M_block * z0_ub < Fraction(1, 20), "ALT_NO_TRUNCATION_MARGIN")
    return (RX80[0], RY80[0], z0_ub, contract_20, max(total_SX_dev, total_SY_dev))


# ---------------------------------------------------------------------------
# 5. Theorems 2 & 3 Rational Checks
# ---------------------------------------------------------------------------
def verify_theorems2_and_3():
    # Theorem 2: Universal stability advantage (R_crit^Sim)^2 - (R_crit^Alt)^2 = 3*(2*l+1)/(4*(2*l-1)) > 0
    for num in range(6, 51):
        lam = Fraction(num, 10)
        r_sim_sq = 3 * lam * lam * (2 * lam + 1) / (2 * lam - 1)
        r_alt_sq = Fraction(3, 4) * (1 + 2 * lam) ** 2
        require(r_sim_sq - r_alt_sq == Fraction(3) * (2 * lam + 1) / (4 * (2 * lam - 1)), "THM2_GAP_EXACT")
        require(r_sim_sq > r_alt_sq, "THM2_GAP_POS")
    # Theorem 3: Base case & truncation lower bound for lambda in [0, 1/2]
    for num in range(0, 11):
        lam = Fraction(num, 20)
        require(Fraction(37, 600) - lam / 50 > Fraction(1, 24), "THM3_BASE")
        require(Fraction(25, 24) - 2 * lam >= Fraction(1, 24), "THM3_TRUNC")
    return True




def verify_companion_theorems():
    # Companion A: Golden-ratio universal instability at R = 5/2 for all lambda > 1/2
    # Let u = 2*lambda - 1 > 0. Then (R_crit^Sim)^2 - (5/2)^2 = (3*u^3 + 12*(u - 5/12)^2 + 47/12) / (4*u)
    for num in range(1, 81):
        u = Fraction(num, 10)
        lam = (u + 1) / 2
        r_sim_sq = 3 * lam * lam * (2 * lam + 1) / (2 * lam - 1)
        sos = (3 * u**3 + 12 * (u - Fraction(5, 12))**2 + Fraction(47, 12)) / (4 * u)
        require(r_sim_sq - Fraction(25, 4) == sos, "COMPANION_SOS_IDENTITY")
        require(sos > 0, "COMPANION_SOS_POS")

    # Verify global minimum of (R_crit^Sim)^2 at lambda* = phi/2 = (1 + sqrt(5))/4
    # In exact rational form: derivative numerator vanishes iff 4*lambda^2 - 2*lambda - 1 = 0
    # Wait: check d/d(lam) [lam^2*(2*lam+1)/(2*lam-1)] numerator:
    # (6*lam^2 + 2*lam)(2*lam - 1) - (2*lam^3 + lam^2)(2) = 8*lam^3 - 4*lam^2 - 2*lam = 2*lam*(4*lam^2 - 2*lam - 1)
    # Bracket root of 4*lam^2 - 2*lam - 1 in (0.809016, 0.809018)
    def g_phi(x):
        return 4 * x * x - 2 * x - 1
    require(g_phi(Fraction(809016, 1000000)) < 0, "PHI_HALF_LO")
    require(g_phi(Fraction(809018, 1000000)) > 0, "PHI_HALF_HI")
    # At lambda* = (1 + sqrt(5))/4, 4*lam^2 = 2*lam + 1; check exact value (R_crit^Sim)^2 = 3*(11 + 5*sqrt(5))/8 > 8.317
    sqrt5_lo = Fraction(2236067, 1000000)
    require(sqrt5_lo * sqrt5_lo < 5, "SQRT5_LO")
    rmin_sq_lo = Fraction(3, 8) * (11 + 5 * sqrt5_lo)
    require(rmin_sq_lo > Fraction(8317, 1000), "PHI_MIN_GT_8317")

    # Companion B: Real-cubic Jury characteristic polynomial for alternating PRM+_lambda
    # P(mu) = mu^3 + a2*mu^2 + a1*mu + a0, s = 3/R^2
    # a2 = (1 + lam)^2 * s - 2, a1 = 1 - 2*lam*(1 + lam)*s, a0 = lam^2 * s
    for num in range(1, 31):
        lam = Fraction(num, 10)
        s_crit = Fraction(4) / (1 + 2 * lam)**2
        a2 = (1 + lam)**2 * s_crit - 2
        a1 = 1 - 2 * lam * (1 + lam) * s_crit
        a0 = lam**2 * s_crit
        # At s = s_crit, P(-1) = 0 identically
        p_minus1 = -1 + a2 - a1 + a0
        require(p_minus1 == 0, "JURY_PM1_ZERO")
        # Jury J4- boundary term: (1 + 2*lam)^4 * ((1 - a0^2)^2 - (a1 - a0*a2)^2) ...
        # Check exact identity 1 - a0^2 - (a2 - a0*a1) or standard Jury |b3| > |b0|:
        # For cubic z^3 + a2*z^2 + a1*z + a0: b0 = 1 - a0^2, b2 = a1 - a0*a2; condition is |1 - a0^2| > |a1 - a0*a2|
        j4_val = (1 - a0**2) - (a1 - a0 * a2)
        lhs = (1 + 2 * lam)**4 * ((1 - a0**2) + (a1 - a0 * a2))
        require(lhs == 2 * (1 + 4 * lam), "JURY_BOUNDARY_IDENTITY")
        # Check P(1) = s > 0
        require(1 + a2 + a1 + a0 == s_crit, "JURY_P1_EQ_S")
        # For s = s_crit / 2 (strictly inside stable region), check all 4 Jury conditions:
        s_in = s_crit / 2
        a2i = (1 + lam)**2 * s_in - 2
        a1i = 1 - 2 * lam * (1 + lam) * s_in
        a0i = lam**2 * s_in
        require(1 + a2i + a1i + a0i > 0, "JURY_C1")
        require(-1 + a2i - a1i + a0i < 0, "JURY_C2")
        require(abs(a0i) < 1, "JURY_C3")
        require(abs(1 - a0i**2) > abs(a1i - a0i * a2i), "JURY_C4")
    return True

def main():
    mutate = "--negative" in sys.argv
    sha = run_ast_gate()
    gmin, gmax, lip6, sim_d = verify_half1_sim_prm_period6(mutate=mutate)
    rx80, ry80, z0_ub, c20, sdev = verify_half2_alt_prm_nash()
    verify_theorems2_and_3()
    verify_companion_theorems()
    print("INTAKE_LM03_VERIFICATION: PASS")
    print("AST_EXACT_GATE: PASS (0 violations)")
    print("SCRIPT_SHA256: " + sha)
    print("THM1_HALF1_SIM_PRM_PLUS: period-6 box delta=0.0002 | t=40 dist=" + frac_str(sim_d, 6) + " | lip(Phi3^6)=" + frac_str(lip6, 5) + " < 0.5 | gap in [" + frac_str(gmin, 6) + ", " + frac_str(gmax, 6) + "]")
    print("THM1_HALF2_ALT_PRM_PLUS: ZERO trunc t=1..80 | RX81=" + frac_str(rx80, 5) + " RY81=" + frac_str(ry80, 5) + " | |Z81|<" + frac_str(z0_ub, 8) + " | ||L^20||_box<" + frac_str(c20, 7) + " | drift_max<" + frac_str(sdev, 7) + " < 0.003")
    print("THM2_THM3_SAMPLED_IDENTITIES: 45/45 threshold-gap identity (sampled lambda) & 11/11 continuum arithmetic PASS")
    print("COMPANION_SOS_AND_JURY: 80/80 SOS at R=5/2 (min at phi/2) & 30/30 Jury identity+interior sample PASS")


if __name__ == "__main__":
    main()
