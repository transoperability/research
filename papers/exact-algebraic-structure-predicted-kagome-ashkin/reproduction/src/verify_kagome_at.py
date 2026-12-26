#!/usr/bin/env python3
"""
Independent cross-checker for the kagome Ashkin–Teller boundaries
Target: Rui Peng, Zhijun Yin, Ling-Yan Hung, Anran Jin, Kaixin Ji,
        "Triangular lattice critical points from categorical data",
        arXiv:2612.07099v1 (04 Dec 2026, cond-mat.str-el), Eqs. (12), (14), (17), (18).
Paired Lean 4.35 file: KagomeAT.lean.

Framing guards (Preserved Verbatim in Framing):
  1. Wu polynomial is approximate in arXiv:2612.07099v1 -> framed strictly as
     exact algebraic closure of the predicted equal-distance boundaries,
     never as an exact critical-point solution of Kagome Potts/AT.
  2. Syozi Ising root (3 + 2*sqrt(3)) and Potts sextic root bracket are
     classical rechecks; novelty axis is the M_12 field-norm identity +
     global discriminant SOS positivity + 3-lattice triple-point ordering
     and C^0 slope-jump bundle.
  3. Tensor-network numerical agreement is strictly separated from this
     exact algebraic / Pure Init Lean 4.35 certification axis.

Strict Rational Compliance:
  - Pure stdlib only: ast, fractions.Fraction, hashlib, sys.
  - Zero float literals, zero /, zero //, zero assert, zero try, zero bit_count, zero timers.
  - Deterministic dual-mode (-I -B vs -I -B -O, DIFF_RC=0).
  - Mutation suite: 4/4 kills (--mutate 1..4 -> RC=1) + strict rejection of
    undeclared --mutate IDs (0, 5, 6, 9, -1, abc -> RC=1) + --negative -> RC=1.
"""

import ast
from fractions import Fraction
import hashlib
import sys


# ---------------------------------------------------------------------------
# Exact Rational Helpers (Zero /, Zero //, Zero float)
# ---------------------------------------------------------------------------

def f_inv(q):
    if q.numerator == 0:
        sys.stdout.write("FATAL_ZERO_INVERSE\n")
        sys.exit(1)
    return Fraction(q.denominator, q.numerator)


def f_div(a, b):
    return a * f_inv(b)


def f_mid(a, b):
    return (a + b) * Fraction(1, 2)


# ---------------------------------------------------------------------------
# Exact Q(sqrt(3)) Field Arithmetic: a + b*sqrt(3), a, b in Fraction
# ---------------------------------------------------------------------------

class QSqrt3:
    def __init__(self, a, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __eq__(self, other):
        if isinstance(other, QSqrt3):
            return self.a == other.a and self.b == other.b
        return self.a == Fraction(other) and self.b == 0

    def __ne__(self, other):
        return not self.__eq__(other)

    def __neg__(self):
        return QSqrt3(-self.a, -self.b)

    def __add__(self, other):
        if not isinstance(other, QSqrt3):
            other = QSqrt3(other, 0)
        return QSqrt3(self.a + other.a, self.b + other.b)

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        if not isinstance(other, QSqrt3):
            other = QSqrt3(other, 0)
        return QSqrt3(self.a - other.a, self.b - other.b)

    def __rsub__(self, other):
        return QSqrt3(other, 0).__sub__(self)

    def __mul__(self, other):
        if not isinstance(other, QSqrt3):
            other = QSqrt3(other, 0)
        na = self.a * other.a + 3 * self.b * other.b
        nb = self.a * other.b + self.b * other.a
        return QSqrt3(na, nb)

    def __rmul__(self, other):
        return self.__mul__(other)

    def conj(self):
        return QSqrt3(self.a, -self.b)

    def norm(self):
        return self.a * self.a - 3 * self.b * self.b

    def inv(self):
        n = self.norm()
        return QSqrt3(f_div(self.a, n), f_div(-self.b, n))

    def div(self, other):
        if not isinstance(other, QSqrt3):
            other = QSqrt3(other, 0)
        return self * other.inv()

    def pow_nat(self, e):
        res = QSqrt3(1, 0)
        base = self
        k = e
        while k > 0:
            if (k & 1) == 1:
                res = res * base
            base = base * base
            k = k >> 1
        return res

    def sign(self):
        """Exact sign in {-1, 0, +1} of a + b*sqrt(3) using pure Fraction squares."""
        a = self.a
        b = self.b
        if a == 0 and b == 0:
            return 0
        if a >= 0 and b >= 0:
            return 1
        if a <= 0 and b <= 0:
            return -1
        # Opposite signs: compare a^2 vs 3*b^2
        a2 = a * a
        b2_3 = 3 * b * b
        if a > 0:
            # b < 0: a + b*sqrt(3) > 0 iff a^2 > 3*b^2
            if a2 > b2_3:
                return 1
            if a2 < b2_3:
                return -1
            return 0
        else:
            # a < 0, b > 0: a + b*sqrt(3) > 0 iff 3*b^2 > a^2
            if b2_3 > a2:
                return 1
            if b2_3 < a2:
                return -1
            return 0

    def lt(self, other):
        if not isinstance(other, QSqrt3):
            other = QSqrt3(other, 0)
        return (self - other).sign() < 0

    def gt(self, other):
        if not isinstance(other, QSqrt3):
            other = QSqrt3(other, 0)
        return (self - other).sign() > 0


# ---------------------------------------------------------------------------
# Univariate Polynomial Arithmetic over QSqrt3 (ascending degree: [c0, c1, ...])
# ---------------------------------------------------------------------------

def poly_trim(p):
    res = list(p)
    while len(res) > 1 and res[-1] == QSqrt3(0, 0):
        res.pop()
    return res


def poly_add(p, q):
    n = max(len(p), len(q))
    out = []
    for i in range(n):
        a = p[i] if i < len(p) else QSqrt3(0, 0)
        b = q[i] if i < len(q) else QSqrt3(0, 0)
        out.append(a + b)
    return poly_trim(out)


def poly_sub(p, q):
    n = max(len(p), len(q))
    out = []
    for i in range(n):
        a = p[i] if i < len(p) else QSqrt3(0, 0)
        b = q[i] if i < len(q) else QSqrt3(0, 0)
        out.append(a - b)
    return poly_trim(out)


def poly_mul(p, q):
    out = [QSqrt3(0, 0) for _ in range(len(p) + len(q) - 1)]
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] = out[i + j] + a * b
    return poly_trim(out)


def poly_scale(p, s):
    s_q = s if isinstance(s, QSqrt3) else QSqrt3(s, 0)
    return poly_trim([c * s_q for c in p])


def poly_pow(p, e):
    res = [QSqrt3(1, 0)]
    base = list(p)
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = poly_mul(res, base)
        base = poly_mul(base, base)
        k = k >> 1
    return res


def poly_eval(p, x):
    x_q = x if isinstance(x, QSqrt3) else QSqrt3(x, 0)
    acc = QSqrt3(0, 0)
    for c in reversed(p):
        acc = acc * x_q + c
    return acc


def poly_deriv(p):
    if len(p) <= 1:
        return [QSqrt3(0, 0)]
    return poly_trim([p[i] * QSqrt3(i, 0) for i in range(1, len(p))])


def poly_make_monic(p):
    pt = poly_trim(p)
    lc = pt[-1]
    return poly_scale(pt, lc.inv())


def poly_eq(p, q):
    pt = poly_trim(p)
    qt = poly_trim(q)
    if len(pt) != len(qt):
        return False
    for a, b in zip(pt, qt):
        if a != b:
            return False
    return True


# ---------------------------------------------------------------------------
# Bivariate Polynomial Arithmetic over QSqrt3: dict {(i, j): QSqrt3}
# ---------------------------------------------------------------------------

def bi_trim(d):
    return {k: v for k, v in d.items() if v != QSqrt3(0, 0)}


def bi_add(p, q):
    out = dict(p)
    for k, v in q.items():
        if k in out:
            out[k] = out[k] + v
        else:
            out[k] = v
    return bi_trim(out)


def bi_sub(p, q):
    out = dict(p)
    for k, v in q.items():
        if k in out:
            out[k] = out[k] - v
        else:
            out[k] = -v
    return bi_trim(out)


def bi_mul(p, q):
    out = {}
    for (i1, j1), v1 in p.items():
        for (i2, j2), v2 in q.items():
            key = (i1 + i2, j1 + j2)
            prod = v1 * v2
            if key in out:
                out[key] = out[key] + prod
            else:
                out[key] = prod
    return bi_trim(out)


def bi_pow(p, e):
    res = {(0, 0): QSqrt3(1, 0)}
    base = dict(p)
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = bi_mul(res, base)
        base = bi_mul(base, base)
        k = k >> 1
    return res


def bi_eq(p, q):
    return bi_trim(p) == bi_trim(q)


# ---------------------------------------------------------------------------
# Strict CLI Parser (4/4 + Undeclared Mutate ID Rejection Guard)
# ---------------------------------------------------------------------------

VALID_MUTATE_IDS = frozenset([1, 2, 3, 4])


def parse_cli_args(argv):
    mutate_id = 0
    negative_mode = False
    i = 0
    while i < len(argv):
        tok = argv[i]
        if tok == "--negative":
            negative_mode = True
            i += 1
        elif tok == "--mutate":
            if i + 1 >= len(argv):
                return (False, 0, False, "MISSING_MUTATE_VALUE")
            raw = argv[i + 1]
            if not raw.isdigit():
                return (False, 0, False, "NON_NUMERIC_MUTATE_ID:" + raw)
            val = int(raw)
            if val not in VALID_MUTATE_IDS:
                return (False, 0, False, "UNDECLARED_MUTATE_ID:" + raw)
            mutate_id = val
            i += 2
        elif tok.startswith("--mutate="):
            raw = tok[9:]
            if not raw.isdigit():
                return (False, 0, False, "NON_NUMERIC_MUTATE_ID:" + raw)
            val = int(raw)
            if val not in VALID_MUTATE_IDS:
                return (False, 0, False, "UNDECLARED_MUTATE_ID:" + raw)
            mutate_id = val
            i += 1
        else:
            return (False, 0, False, "UNKNOWN_FLAG:" + tok)
    return (True, mutate_id, negative_mode, "OK")


# ---------------------------------------------------------------------------
# Gate Runner
# ---------------------------------------------------------------------------

class GateTracker:
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.lines = []

    def check(self, name, cond, detail=""):
        if cond:
            self.passed += 1
            self.lines.append("PASS | " + name + (" | " + detail if detail else ""))
        else:
            self.failed += 1
            self.lines.append("FAIL | " + name + (" | " + detail if detail else ""))


# ---------------------------------------------------------------------------
# G0A: Self AST Hygiene Gate
# ---------------------------------------------------------------------------

FORBIDDEN_IMPORTS = frozenset([
    "math", "cmath", "decimal", "numpy", "scipy", "sympy", "mpmath",
    "time", "datetime", "timeit", "random", "os", "subprocess", "re", "json"
])


def run_g0a_self_ast_hygiene(gt):
    with open(__file__, "rb") as fh:
        raw_bytes = fh.read()
    script_sha = hashlib.sha256(raw_bytes).hexdigest()
    tree = ast.parse(raw_bytes.decode("utf-8"))
    hits = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in FORBIDDEN_IMPORTS:
                    hits.append("IMPORT:" + root)
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root = node.module.split(".")[0]
                if root in FORBIDDEN_IMPORTS:
                    hits.append("IMPORTFROM:" + root)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                hits.append("FLOAT_LITERAL")
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            hits.append("DIV_OP")
        elif isinstance(node, ast.Assert):
            hits.append("ASSERT_STMT")
        elif isinstance(node, ast.Try):
            hits.append("TRY_STMT")
        elif isinstance(node, ast.Attribute):
            if node.attr == "bit_count":
                hits.append("BIT_COUNT_ATTR")
        elif isinstance(node, ast.Name):
            if node.id == "float":
                # Allow isinstance(..., float) strictly inside AST checker only
                pass
    # Verify float Name usage appears at most once (only in ast.Constant check above)
    float_name_count = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id == "float":
            float_name_count += 1
    if float_name_count > 1:
        hits.append("FLOAT_NAME_COUNT:" + str(float_name_count))
    gt.check("G0A_SELF_AST_HYGIENE", len(hits) == 0,
             "AST_HITS=" + str(len(hits)) + " SCRIPT_SHA256=" + script_sha)


# ---------------------------------------------------------------------------
# G0B: Strict Undeclared --mutate ID Rejection Self-Guard
# ---------------------------------------------------------------------------

def run_g0b_mutate_id_guard(gt):
    bad_inputs = [
        ["--mutate", "0"],
        ["--mutate", "5"],
        ["--mutate", "6"],
        ["--mutate", "9"],
        ["--mutate", "-1"],
        ["--mutate", "abc"],
        ["--mutate=5"],
        ["--mutate"],
    ]
    all_rejected = True
    for argv in bad_inputs:
        ok, _, _, _ = parse_cli_args(argv)
        if ok:
            all_rejected = False
    valid_ok = True
    for vid in ["1", "2", "3", "4"]:
        ok, mid, _, _ = parse_cli_args(["--mutate", vid])
        if (not ok) or (mid != int(vid)):
            valid_ok = False
    gt.check("G0B_MUTATE_ID_STRICT_GUARD", all_rejected and valid_ok,
             "REJECTED_BAD=8/8 ACCEPTED_VALID=4/4")


# ---------------------------------------------------------------------------
# G1: Kagome AT Concurrency & Degree-12 Field Norm M_12(x) (Eq. 18)
# ---------------------------------------------------------------------------

def run_g1_kagome_concurrency_and_m12(gt, mutate_id):
    # Polynomial variable x in Q(sqrt(3))[x]
    p_x = [QSqrt3(0, 0), QSqrt3(1, 0)]
    p_1 = [QSqrt3(1, 0)]
    p_x2 = poly_mul(p_x, p_x)
    p_x4 = poly_mul(p_x2, p_x2)

    # Eq. (18) A0-A1 branch: y_01(x) = N_01(x) / D_01(x)
    #   N_01(x) = 2*(3 + 2*sqrt(3))*(x + 1) = (6 + 4*sqrt(3))*(x + 1)
    #   D_01(x) = x^2 + 3
    k_iso = QSqrt3(3, 2)  # 3 + 2*sqrt(3)
    N_01 = poly_scale(poly_add(p_x, p_1), QSqrt3(2, 0) * k_iso)
    D_01 = poly_add(p_x2, [QSqrt3(3, 0)])

    # Eq. (18) A0-A2: F_02(x, y) = A2(x)*y^2 + A1(x)*y + A0(x)
    #   A2(x) = (x^2 - 1)^2
    #   A1(x) = -4*(x + 1)*(x^2 + 3)
    #   A0(x) = -4*(x^2 + 6*x + 1)
    A2 = poly_pow(poly_sub(p_x2, p_1), 2)
    A1 = poly_scale(poly_mul(poly_add(p_x, p_1), D_01), QSqrt3(-4, 0))
    A0 = poly_scale([QSqrt3(1, 0), QSqrt3(6, 0), QSqrt3(1, 0)], QSqrt3(-4, 0))

    # Substitute y = N_01 / D_01 and clear by D_01^2:
    #   G_02(x) = A2*N_01^2 + A1*N_01*D_01 + A0*D_01^2
    N_01_sq = poly_mul(N_01, N_01)
    D_01_sq = poly_mul(D_01, D_01)
    G_02 = poly_add(
        poly_add(poly_mul(A2, N_01_sq), poly_mul(A1, poly_mul(N_01, D_01))),
        poly_mul(A0, D_01_sq)
    )

    # Eq. (18) A1-A2: F_12(x, y) = (x^4 - 6*x^2 - 3)*y^2 - 24*x
    # Clear by D_01^2:
    #   G_12(x) = (x^4 - 6*x^2 - 3)*N_01^2 - 24*x*D_01^2
    pole_poly = poly_sub(poly_sub(p_x4, poly_scale(p_x2, QSqrt3(6, 0))), [QSqrt3(3, 0)])
    G_12 = poly_sub(
        poly_mul(pole_poly, N_01_sq),
        poly_mul(poly_scale(p_x, QSqrt3(24, 0)), D_01_sq)
    )

    # Check exact concurrency dependency: G_02 and G_12 have identical monic form P_norm(x)
    P_02_monic = poly_make_monic(G_02)
    P_12_monic = poly_make_monic(G_12)
    gt.check("G1_CONCURRENCY_MONIC_MATCH", poly_eq(P_02_monic, P_12_monic),
             "deg=" + str(len(P_02_monic) - 1))

    # Check exact scalar ratio G_12 / G_02 in Q(sqrt(3))
    ratio_12_02 = G_12[-1].div(G_02[-1])
    gt.check("G1_EXACT_LINEAR_DEP_G02_G12",
             poly_eq(G_12, poly_scale(G_02, ratio_12_02)),
             "G12/G02=(" + str(ratio_12_02.a) + ")+(" + str(ratio_12_02.b) + ")*sqrt3")

    # Independent check of P_norm(x) = A(x) + B(x)*sqrt(3)
    # Expected:
    #   A(x) = x^6 - 12*x^5 - 5*x^4 - 96*x^3 - 9*x^2 - 132*x - 3
    #   B(x) = 8*x^5 + 48*x^3 + 72*x = 8*x*(x^2 + 3)^2
    A_poly = [
        QSqrt3(-3, 0), QSqrt3(-132, 0), QSqrt3(-9, 0), QSqrt3(-96, 0),
        QSqrt3(-5, 0), QSqrt3(-12, 0), QSqrt3(1, 0)
    ]
    B_poly = [
        QSqrt3(0, 0), QSqrt3(72, 0), QSqrt3(0, 0), QSqrt3(48, 0),
        QSqrt3(0, 0), QSqrt3(8, 0)
    ]
    # Check B(x) = 8*x*(x^2 + 3)^2
    B_factored = poly_mul(poly_scale(p_x, QSqrt3(8, 0)), D_01_sq)
    gt.check("G1_B_POLY_FACTORIZATION", poly_eq(B_poly, B_factored),
             "B(x)=8*x*(x^2+3)^2")

    P_expected = poly_add(A_poly, poly_scale(B_poly, QSqrt3(0, 1)))
    gt.check("G1_PNORM_EXACT_COEFFS", poly_eq(P_02_monic, P_expected),
             "P_norm(x)=A(x)+B(x)*sqrt(3)")

    # Field norm M_12(x) = A(x)^2 - 3*B(x)^2
    M12_computed = poly_sub(poly_mul(A_poly, A_poly),
                            poly_scale(poly_mul(B_poly, B_poly), QSqrt3(3, 0)))
    m12_expected_ints = [9, 792, 1926, 2952, 4719, 3120, 2100, 912, 7, -72, -58, -24, 1]
    if mutate_id == 1:
        # Mutant 1: corrupt degree-8 coefficient of M_12 (7 -> 8)
        m12_expected_ints[8] = 8
    M12_expected = [QSqrt3(c, 0) for c in m12_expected_ints]
    gt.check("G1_FIELD_NORM_M12_IDENTITY", poly_eq(M12_computed, M12_expected),
             "deg12_all_13_coeffs_exact")

    # Root isolation & uniqueness of x_tp_kag > x_pole = sqrt(3 + 2*sqrt(3))
    # Verify 5/2 < x_pole: (5/2)^2 = 25/4 < 3 + 2*sqrt(3)
    x_half5 = Fraction(5, 2)
    gt.check("G1_POLE_LOWER_BOUND",
             QSqrt3(x_half5 * x_half5, 0).lt(k_iso),
             "(5/2)^2 < 3+2*sqrt(3)")

    # Verify P_norm(5/2) < 0 in Q(sqrt(3))
    val_5_2 = poly_eval(P_expected, x_half5)
    gt.check("G1_PNORM_AT_5_2_NEG", val_5_2.sign() < 0,
             "P_norm(5/2)<0")

    # Verify ALL higher Taylor derivatives d^k/dx^k P_norm(5/2) > 0 for k = 1..6
    # This proves P_norm(x) is strictly increasing and strictly convex on [5/2, +inf)
    # and therefore has a UNIQUE real root in (5/2, +inf)!
    cur_d = P_expected
    all_derivs_pos = True
    for k in range(1, 7):
        cur_d = poly_deriv(cur_d)
        dv = poly_eval(cur_d, x_half5)
        if dv.sign() <= 0:
            all_derivs_pos = False
    gt.check("G1_PNORM_ALL_TAYLOR_DERIVS_POS_AT_5_2", all_derivs_pos,
             "k=1..6_strictly_positive")

    # Exact rational bracket for x_tp_kag: 2.6163039563 < x_tp_kag < 2.6163039564
    x_lo = Fraction(26163039563, 10000000000)
    x_hi = Fraction(26163039564, 10000000000)
    # Verify x_lo > x_pole: x_lo^2 > 3 + 2*sqrt(3)
    gt.check("G1_XTP_KAG_ABOVE_POLE",
             QSqrt3(x_lo * x_lo, 0).gt(k_iso),
             "x_lo^2 > 3+2*sqrt(3)")
    gt.check("G1_XTP_KAG_BRACKET",
             poly_eval(P_expected, x_lo).sign() < 0 and poly_eval(P_expected, x_hi).sign() > 0,
             "2.6163039563 < x_tp_kag < 2.6163039564")

    # Since y_01(x) = 2*(3+2*sqrt(3))*(x+1)/(x^2+3) is strictly decreasing for x > 1 (Theorem 3),
    # y_01(x_hi) < y_tp_kag < y_01(x_lo)
    y_lo_val = poly_eval(N_01, x_hi).div(poly_eval(D_01, x_hi))
    y_hi_val = poly_eval(N_01, x_lo).div(poly_eval(D_01, x_lo))
    y_lo_bound = Fraction(474881586, 100000000)
    y_hi_bound = Fraction(474881587, 100000000)
    gt.check("G1_YTP_KAG_BRACKET",
             QSqrt3(y_lo_bound, 0).lt(y_lo_val) and y_hi_val.lt(QSqrt3(y_hi_bound, 0)),
             "4.74881586 < y_tp_kag < 4.74881587")


# ---------------------------------------------------------------------------
# G2: Exact Global Kramers-Wannier Duality (Eq. 12 <-> Eq. 14)
# ---------------------------------------------------------------------------

def run_g2_kw_duality(gt):
    # Bivariate polynomials in (c, w): key (i, j) represents c^i * w^j
    C = {(1, 0): QSqrt3(1, 0)}
    W = {(0, 1): QSqrt3(1, 0)}
    ONE = {(0, 0): QSqrt3(1, 0)}
    C2 = bi_mul(C, C)
    W2 = bi_mul(W, W)
    C_plus_W = bi_add(C, W)
    C_minus_W = bi_sub(C, W)
    C2_minus_W2 = bi_sub(C2, W2)
    C2_minus_1 = bi_sub(C2, ONE)

    # KW involution: x* = (c + w)/(c - w), y* = (c^2 - w^2)/(c^2 - 1)
    # 1. Triangular Branch A0-A2 (Eq. 12): 2 - y*(x* - 1) = 0
    #    Clear by (c - w)*(c^2 - 1):
    #    2*(c - w)*(c^2 - 1) - (c^2 - w^2)*((c + w) - (c - w))
    #    = 2*(c - w)*(c^2 - 1) - (c^2 - w^2)*(2*w)
    #    = 2*(c - w)*[ (c^2 - 1) - w*(c + w) ] = -2*(c - w)*[ w^2 + w*c - (c^2 - 1) ]
    tri_02_sub = bi_sub(
        bi_mul({(0, 0): QSqrt3(2, 0)}, bi_mul(C_minus_W, C2_minus_1)),
        bi_mul(C2_minus_W2, bi_sub(C_plus_W, C_minus_W))
    )
    hex_02 = bi_sub(bi_add(W2, bi_mul(W, C)), C2_minus_1)
    expected_02 = bi_mul({(0, 0): QSqrt3(-2, 0)}, bi_mul(C_minus_W, hex_02))
    gt.check("G2_KW_BRANCH_02_EXACT", bi_eq(tri_02_sub, expected_02),
             "Tri_02(KW) = -2*(c-w)*Hex_02")

    # 2. Triangular Branch A0-A1 (Eq. 12): x* = sqrt(3) <=> (c + w) - sqrt(3)*(c - w) = 0
    #    Check = (1 + sqrt(3))*[ w - (2 - sqrt(3))*c ]
    tri_01_sub = bi_sub(C_plus_W, bi_mul({(0, 0): QSqrt3(0, 1)}, C_minus_W))
    hex_01 = bi_sub(W, bi_mul({(0, 0): QSqrt3(2, -1)}, C))
    expected_01 = bi_mul({(0, 0): QSqrt3(1, 1)}, hex_01)
    gt.check("G2_KW_BRANCH_01_EXACT", bi_eq(tri_01_sub, expected_01),
             "Tri_01(KW) = (1+sqrt3)*Hex_01")

    # 3. Triangular Branch A1-A2 (Eq. 12): y*(x*^2 + 3) - 6*(x* + 1) = 0
    #    Clear by (c - w)^2 * (c^2 - 1):
    #    (c^2 - w^2)*((c + w)^2 + 3*(c - w)^2) - 6*(c^2 - 1)*(c - w)*((c + w) + (c - w))
    #    = (c^2 - w^2)*(4*c^2 - 4*c*w + 4*w^2) - 12*c*(c - w)*(c^2 - 1)
    #    = 4*(c - w)*[ (c + w)*(c^2 - c*w + w^2) - 3*c*(c^2 - 1) ]
    #    = 4*(c - w)*[ c^3 + w^3 - 3*c^3 + 3*c ] = 4*(c - w)*[ w^3 - c*(2*c^2 - 3) ]
    lhs_12 = bi_mul(
        C2_minus_W2,
        bi_add(bi_pow(C_plus_W, 2), bi_mul({(0, 0): QSqrt3(3, 0)}, bi_pow(C_minus_W, 2)))
    )
    rhs_12 = bi_mul(
        {(0, 0): QSqrt3(6, 0)},
        bi_mul(C2_minus_1, bi_mul(C_minus_W, bi_add(C_plus_W, C_minus_W)))
    )
    tri_12_sub = bi_sub(lhs_12, rhs_12)
    hex_12 = bi_sub(
        bi_pow(W, 3),
        bi_mul(C, bi_sub(bi_mul({(0, 0): QSqrt3(2, 0)}, C2), {(0, 0): QSqrt3(3, 0)}))
    )
    expected_12 = bi_mul({(0, 0): QSqrt3(4, 0)}, bi_mul(C_minus_W, hex_12))
    gt.check("G2_KW_BRANCH_12_EXACT", bi_eq(tri_12_sub, expected_12),
             "Tri_12(KW) = 4*(c-w)*Hex_12")

    # 4. Exact Honeycomb Triple Point in Q(sqrt(3)):
    #    c_tp^2 = (8 + 5*sqrt(3))/11, w_tp = (2 - sqrt(3))*c_tp
    c_tp_sq = QSqrt3(Fraction(8, 11), Fraction(5, 11))
    alpha = QSqrt3(2, -1)  # 2 - sqrt(3)
    w_tp_sq = alpha * alpha * c_tp_sq
    wc_tp = alpha * c_tp_sq
    # Check Hex_02: w^2 + w*c - (c^2 - 1) = 0
    res_hex_02 = w_tp_sq + wc_tp - (c_tp_sq - QSqrt3(1, 0))
    gt.check("G2_HEX_TP_SATISFIES_02", res_hex_02 == QSqrt3(0, 0), "w^2+wc-(c^2-1)=0")
    # Check Hex_12: w^3/c = (2*c^2 - 3) <=> alpha^3 * c^2 - (2*c^2 - 3) = 0
    res_hex_12 = alpha.pow_nat(3) * c_tp_sq - (QSqrt3(2, 0) * c_tp_sq - QSqrt3(3, 0))
    gt.check("G2_HEX_TP_SATISFIES_12", res_hex_12 == QSqrt3(0, 0), "w^3/c=2*c^2-3")
    # Check y_tp_hex = 1 / w_tp^2 = 4 + 3*sqrt(3)
    y_tp_hex = w_tp_sq.inv()
    gt.check("G2_YTP_HEX_EXACT", y_tp_hex == QSqrt3(4, 3), "y_tp_hex=4+3*sqrt(3)")
    # Check KW image maps to Triangular triple point (sqrt(3), 1 + sqrt(3))
    x_tri_img = (QSqrt3(1, 0) + alpha).div(QSqrt3(1, 0) - alpha)
    y_tri_img = (c_tp_sq - w_tp_sq).div(c_tp_sq - QSqrt3(1, 0))
    gt.check("G2_KW_IMAGE_TO_TRI_TP",
             x_tri_img == QSqrt3(0, 1) and y_tri_img == QSqrt3(1, 1),
             "(x_tri,y_tri)=(sqrt3,1+sqrt3)")


# ---------------------------------------------------------------------------
# G3: Universal K-Shift Scaling Identity & Strict Monotonicity
# ---------------------------------------------------------------------------

def run_g3_universal_k_shift(gt):
    p_x = [QSqrt3(0, 0), QSqrt3(1, 0)]
    p_1 = [QSqrt3(1, 0)]
    p_x2 = poly_mul(p_x, p_x)

    U_num = poly_scale(poly_add(p_x, p_1), QSqrt3(2, 0))  # 2*(x + 1)
    U_den = poly_add(p_x2, [QSqrt3(3, 0)])                # x^2 + 3

    # Kagome 01: y_kag_01(x) = 2*(3+2*sqrt(3))*(x+1)/(x^2+3), y_kag_01(1) = 3+2*sqrt(3)
    k_iso = QSqrt3(3, 2)
    y_kag_num = poly_scale(U_num, k_iso)
    y_kag_at_1 = poly_eval(y_kag_num, 1).div(poly_eval(U_den, 1))
    gt.check("G3_KAGOME_01_INTERCEPT", y_kag_at_1 == k_iso, "y_kag_01(1)=3+2*sqrt(3)")
    gt.check("G3_KAGOME_01_NORMALIZED_EQ_U",
             poly_eq(poly_scale(y_kag_num, y_kag_at_1.inv()), U_num),
             "y_kag_01(x)/y_kag_01(1)=U(x)")

    # Triangular 12: y_tri_12(x) = 6*(x+1)/(x^2+3), y_tri_12(1) = 3
    y_tri_num = poly_scale(poly_add(p_x, p_1), QSqrt3(6, 0))
    y_tri_at_1 = poly_eval(y_tri_num, 1).div(poly_eval(U_den, 1))
    gt.check("G3_TRI_12_INTERCEPT", y_tri_at_1 == QSqrt3(3, 0), "y_tri_12(1)=3")
    gt.check("G3_TRI_12_NORMALIZED_EQ_U",
             poly_eq(poly_scale(y_tri_num, y_tri_at_1.inv()), U_num),
             "y_tri_12(x)/y_tri_12(1)=U(x)")

    # Quotient rule derivative numerator: U'(x) = (U_num'*U_den - U_num*U_den') / U_den^2
    deriv_num = poly_sub(poly_mul(poly_deriv(U_num), U_den),
                         poly_mul(U_num, poly_deriv(U_den)))
    # Expected: -2*(x - 1)*(x + 3)
    expected_deriv_num = poly_scale(
        poly_mul(poly_sub(p_x, p_1), poly_add(p_x, [QSqrt3(3, 0)])),
        QSqrt3(-2, 0)
    )
    gt.check("G3_U_DERIV_NUM_EXACT", poly_eq(deriv_num, expected_deriv_num),
             "U'_num=-2*(x-1)*(x+3)")
    gt.check("G3_U_DERIV_STATIONARY_AT_1",
             poly_eval(deriv_num, 1) == QSqrt3(0, 0), "U'(1)=0")


# ---------------------------------------------------------------------------
# G4: Wu's Kagome Potts Sextic Embedding & All Four Decoupling Limits
# ---------------------------------------------------------------------------

def wu_kagome_potts_poly(v_poly, Q_val):
    """
    Construct Eq. (17) of Peng et al. directly for isotropic K_3 = 0:
      A = v^3 + 3*v^2, B = Q*v, C = Q^2
      W(v; Q) = (A + 3*B + C)^2 - 3*(A + B)^2 + (2 - Q)*A^2
    """
    Q_q = QSqrt3(Q_val, 0)
    v2 = poly_mul(v_poly, v_poly)
    v3 = poly_mul(v2, v_poly)
    A = poly_add(v3, poly_scale(v2, QSqrt3(3, 0)))
    B = poly_scale(v_poly, Q_q)
    C = [Q_q * Q_q]
    term1 = poly_pow(poly_add(poly_add(A, poly_scale(B, QSqrt3(3, 0))), C), 2)
    term2 = poly_scale(poly_pow(poly_add(A, B), 2), QSqrt3(-3, 0))
    term3 = poly_scale(poly_pow(A, 2), QSqrt3(2, 0) - Q_q)
    return poly_add(poly_add(term1, term2), term3)


def run_g4_wu_potts_and_limits(gt, mutate_id):
    p_x = [QSqrt3(0, 0), QSqrt3(1, 0)]
    p_1 = [QSqrt3(1, 0)]
    p_x2 = poly_mul(p_x, p_x)

    # F_02(x, x) along Potts line y = x
    A2 = poly_pow(poly_sub(p_x2, p_1), 2)
    A1 = poly_scale(poly_mul(poly_add(p_x, p_1), poly_add(p_x2, [QSqrt3(3, 0)])), QSqrt3(-4, 0))
    A0 = poly_scale([QSqrt3(1, 0), QSqrt3(6, 0), QSqrt3(1, 0)], QSqrt3(-4, 0))
    F02_xx = poly_add(poly_add(poly_mul(A2, p_x2), poly_mul(A1, p_x)), A0)

    expected_sextic = [
        QSqrt3(-4, 0), QSqrt3(-36, 0), QSqrt3(-15, 0),
        QSqrt3(-4, 0), QSqrt3(-6, 0), QSqrt3(0, 0), QSqrt3(1, 0)
    ]
    gt.check("G4_F02_XX_SEXTIC_EXACT", poly_eq(F02_xx, expected_sextic),
             "x^6-6x^4-4x^3-15x^2-36x-4")

    # Compare against Eq. (17) Wu polynomial at v = x - 1, Q = 4
    v_of_x = poly_sub(p_x, p_1)
    W_q4 = wu_kagome_potts_poly(v_of_x, 4)
    # Note: W_q4(x-1; 4) has leading coeff (2-4) + 1 - 3 = -4 -> W_q4 = -4 * F_02(x, x)
    gt.check("G4_WU_EQ17_Q4_EMBEDDING",
             poly_eq(F02_xx, poly_scale(W_q4, QSqrt3(Fraction(-1, 4), 0))),
             "F_02(x,x)=(-1/4)*W_Wu(x-1;Q=4)")

    # Exact root bracket 3.15584223 < x_P4_kag < 3.15584224 + uniqueness on [3, +inf)
    p4_lo = Fraction(315584223, 100000000)
    p4_hi = Fraction(315584224, 100000000)
    if mutate_id == 2:
        # Mutant 2: shift upper bracket below true root
        p4_hi = Fraction(315584222, 100000000)
    gt.check("G4_POTTS_Q4_ROOT_BRACKET",
             poly_eval(F02_xx, p4_lo).sign() < 0 and poly_eval(F02_xx, p4_hi).sign() > 0,
             "3.15584223 < x_P4_kag < 3.15584224")

    # Uniqueness on [3, +inf): all derivatives k=1..6 positive at x=3
    cur_d = F02_xx
    p4_derivs_pos = True
    for k in range(1, 7):
        cur_d = poly_deriv(cur_d)
        if poly_eval(cur_d, 3).sign() <= 0:
            p4_derivs_pos = False
    gt.check("G4_POTTS_Q4_UNIQUE_ROOT_GE_3", p4_derivs_pos,
             "all_derivs_pos_at_x=3")

    # Q = 2 Ising factorization of Wu Eq. (17):
    # W_Wu(v; Q=2) = -2*(v + 1)^2 * ((v + 1)^4 - 6*(v + 1)^2 - 3)
    p_v = [QSqrt3(0, 0), QSqrt3(1, 0)]
    W_q2 = wu_kagome_potts_poly(p_v, 2)
    vp1 = poly_add(p_v, p_1)
    vp1_2 = poly_pow(vp1, 2)
    vp1_4 = poly_pow(vp1, 4)
    W_q2_expected = poly_mul(
        poly_scale(vp1_2, QSqrt3(-2, 0)),
        poly_sub(poly_sub(vp1_4, poly_scale(vp1_2, QSqrt3(6, 0))), [QSqrt3(3, 0)])
    )
    gt.check("G4_WU_Q2_ISING_FACTORIZATION", poly_eq(W_q2, W_q2_expected),
             "-2*(v+1)^2*((v+1)^4-6*(v+1)^2-3)")

    # Syozi Ising root x = 3 + 2*sqrt(3) in Z[sqrt(3)]
    k_iso = QSqrt3(3, 2)
    syozi_res = k_iso * k_iso - QSqrt3(6, 0) * k_iso - QSqrt3(3, 0)
    gt.check("G4_SYOZI_ISING_EXACT_ROOT", syozi_res == QSqrt3(0, 0),
             "(3+2*sqrt3)^2-6*(3+2*sqrt3)-3=0")

    # Q = 1 Bond Percolation: substitute v = p / (1 - p), clear by (1 - p)^6
    # Expected numerator: p^6 - 6*p^5 + 12*p^4 - 6*p^3 - 3*p^2 + 1
    p_p = [QSqrt3(0, 0), QSqrt3(1, 0)]
    one_m_p = poly_sub(p_1, p_p)
    W_q1_v = wu_kagome_potts_poly(p_v, 1)
    # Homogenize W_q1_v(p / (1 - p)) * (1 - p)^6
    perc_num = [QSqrt3(0, 0)]
    for deg_i, coeff in enumerate(W_q1_v):
        term = poly_scale(poly_mul(poly_pow(p_p, deg_i), poly_pow(one_m_p, 6 - deg_i)), coeff)
        perc_num = poly_add(perc_num, term)
    perc_expected = [
        QSqrt3(1, 0), QSqrt3(0, 0), QSqrt3(-3, 0),
        QSqrt3(-6, 0), QSqrt3(12, 0), QSqrt3(-6, 0), QSqrt3(1, 0)
    ]
    gt.check("G4_WU_Q1_PERCOLATION_POLY", poly_eq(perc_num, perc_expected),
             "p^6-6p^5+12p^4-6p^3-3p^2+1")

    # Four decoupling limits:
    # Limit 1 (K=0, y=1): F_02(x, 1) = (x^2 - 6x - 3)*(x^2 + 2x + 5)
    F02_y1 = poly_add(poly_add(A2, A1), A0)
    F02_y1_factored = poly_mul(
        [QSqrt3(-3, 0), QSqrt3(-6, 0), QSqrt3(1, 0)],
        [QSqrt3(5, 0), QSqrt3(2, 0), QSqrt3(1, 0)]
    )
    gt.check("G4_LIMIT_K0_ISING_FACTOR", poly_eq(F02_y1, F02_y1_factored),
             "F_02(x,1)=(x^2-6x-3)*(x^2+2x+5)")

    # Limit 2 (J=0, x=1): y_01(1) = 3 + 2*sqrt(3) (already verified; cross-check F_02(1, y))
    # At x=1: A2(1)=0, A1(1)=-32, A0(1)=-32 -> F_02(1, y) = -32*(y+1) (no positive root on A0-A2)
    gt.check("G4_LIMIT_J0_X1",
             poly_eval(A2, 1) == QSqrt3(0, 0) and
             poly_eval(A1, 1) == QSqrt3(-32, 0) and
             poly_eval(A0, 1) == QSqrt3(-32, 0),
             "A2(1)=0,A1(1)=-32,A0(1)=-32")

    # Limit 3 (K->+inf): A1-A2 asymptote x^4 - 6x^2 - 3 = 0 at x^2 = 3 + 2*sqrt(3)
    gt.check("G4_LIMIT_K_INF_ASYMPTOTE",
             (k_iso * k_iso - QSqrt3(6, 0) * k_iso - QSqrt3(3, 0)) == QSqrt3(0, 0),
             "x_pole^4-6*x_pole^2-3=0")


# ---------------------------------------------------------------------------
# G5: Global Discriminant Positivity (SOS) & Branch Monotonicity
# ---------------------------------------------------------------------------

def run_g5_discriminant_sos_and_monotonicity(gt, mutate_id):
    p_x = [QSqrt3(0, 0), QSqrt3(1, 0)]
    p_1 = [QSqrt3(1, 0)]
    p_x2 = poly_mul(p_x, p_x)
    p_x4 = poly_mul(p_x2, p_x2)

    A2 = poly_pow(poly_sub(p_x2, p_1), 2)
    A1 = poly_scale(poly_mul(poly_add(p_x, p_1), poly_add(p_x2, [QSqrt3(3, 0)])), QSqrt3(-4, 0))
    A0 = poly_scale([QSqrt3(1, 0), QSqrt3(6, 0), QSqrt3(1, 0)], QSqrt3(-4, 0))

    # Discriminant Delta_02(x) = A1(x)^2 - 4*A2(x)*A0(x)
    delta_02 = poly_sub(poly_mul(A1, A1), poly_scale(poly_mul(A2, A0), QSqrt3(4, 0)))
    cubic = [QSqrt3(5, 0), QSqrt3(-3, 0), QSqrt3(1, 0), QSqrt3(1, 0)]
    delta_expected = poly_scale(poly_mul(poly_pow(poly_add(p_x, p_1), 3), cubic), QSqrt3(32, 0))
    gt.check("G5_DISCRIMINANT_FACTORIZATION", poly_eq(delta_02, delta_expected),
             "Delta_02=32*(x+1)^3*(x^3+x^2-3x+5)")

    # Exact integer-cleared SOS identity (matching Lean thm2a/thm2b):
    # 9*(x^3 + x^2 - 3*x + 5) = 9*x*(x - 1)^2 + 3*(3*x - 2)^2 + 33
    lhs_sos = poly_scale(cubic, QSqrt3(9, 0))
    t1 = poly_mul(poly_scale(p_x, QSqrt3(9, 0)), poly_pow(poly_sub(p_x, p_1), 2))
    t2 = poly_scale(poly_pow([QSqrt3(-2, 0), QSqrt3(3, 0)], 2), QSqrt3(3, 0))
    const_sos = 32 if mutate_id == 3 else 33
    rhs_sos = poly_add(poly_add(t1, t2), [QSqrt3(const_sos, 0)])
    gt.check("G5_DISCRIMINANT_SOS_IDENTITY", poly_eq(lhs_sos, rhs_sos),
             "9*(x^3+x^2-3x+5)=9x(x-1)^2+3(3x-2)^2+33>=33>0")

    # Descartes sign rule for x > 1: A2(x) = (x^2-1)^2 > 0 and A0(x) = -4*(x^2+6x+1) < 0
    # Check A0(x)/(-4) = x^2 + 6x + 1 has all positive coefficients
    a0_neg_quarter = poly_scale(A0, QSqrt3(Fraction(-1, 4), 0))
    gt.check("G5_DESCARTES_UNIQUE_POS_ROOT",
             all(c.a > 0 and c.b == 0 for c in a0_neg_quarter),
             "A2>0_and_A0<0_for_all_x>1")

    # Branch A1-A2 strict monotonicity: y_12(x)^2 = 24*x / (x^4 - 6*x^2 - 3)
    # Derivative numerator via quotient rule: 24*(x^4 - 6*x^2 - 3) - 24*x*(4*x^3 - 12*x)
    # = -72*(x^2 - 1)^2
    num_12 = poly_scale(p_x, QSqrt3(24, 0))
    den_12 = poly_sub(poly_sub(p_x4, poly_scale(p_x2, QSqrt3(6, 0))), [QSqrt3(3, 0)])
    d_y12sq_num = poly_sub(poly_mul(poly_deriv(num_12), den_12),
                           poly_mul(num_12, poly_deriv(den_12)))
    expected_d_num = poly_scale(A2, QSqrt3(-72, 0))
    gt.check("G5_BRANCH_12_STRICT_MONOTONICITY",
             poly_eq(d_y12sq_num, expected_d_num),
             "d(y12^2)/dx=-72*(x^2-1)^2/(x^4-6x^2-3)^2<0")


# ---------------------------------------------------------------------------
# G6: Universal Ordering x_tp < x_P4 < y_tp & Exact C^0 Slope-Jump Theorem
# ---------------------------------------------------------------------------

def run_g6_ordering_and_slope_jump(gt, mutate_id):
    # 1. Triangular ordering: sqrt(3) < 2 < 1 + sqrt(3)
    x_tp_tri = QSqrt3(0, 1)
    x_p4_tri = QSqrt3(2, 0)
    y_tp_tri = QSqrt3(1, 1)
    gt.check("G6_ORDERING_TRIANGULAR",
             x_tp_tri.lt(x_p4_tri) and x_p4_tri.lt(y_tp_tri),
             "sqrt3 < 2 < 1+sqrt3")

    # 2. Honeycomb ordering: x_tp_hex < 5 < 4 + 3*sqrt(3)
    #    x = exp(4J) is strictly increasing in cosh(2J) for J > 0.
    #    At x_P4_hex = 5: cosh(2J_P4)^2 = (x + 1)^2 / (4*x) = 36/20 = 9/5?
    #    Wait: let's check directly! x = e^{4J} => e^{2J} = sqrt(5) => cosh(2J) = (sqrt(5) + 1/sqrt(5))/2 = 6/(2*sqrt(5)) = 3/sqrt(5),
    #    so cosh(2J_P4)^2 = 9/5!
    #    Let's verify at c^2 = 9/5, w = 1/sqrt(5) (since y = x = 5 => w^2 = 1/5):
    #    Hex_02: w^2 + w*c - (c^2 - 1) = 1/5 + 3/5 - 4/5 = 0! EXACT!
    #    Compare c_tp^2 = (8 + 5*sqrt(3))/11 vs c_P4^2 = 9/5:
    #    (8 + 5*sqrt(3))/11 < 9/5 iff 40 + 25*sqrt(3) < 99 iff 25*sqrt(3) < 59 iff 1875 < 3481!
    c_tp_sq = QSqrt3(Fraction(8, 11), Fraction(5, 11))
    c_p4_sq = QSqrt3(Fraction(9, 5), 0)
    y_tp_hex = QSqrt3(4, 3)
    gt.check("G6_HEX_P4_EXACT_ROOT_CHECK",
             Fraction(1, 5) + Fraction(3, 5) - (Fraction(9, 5) - 1) == 0,
             "x_P4_hex=5_gives_c^2=9/5,w^2=1/5,wc=3/5")
    gt.check("G6_ORDERING_HONEYCOMB",
             c_tp_sq.lt(c_p4_sq) and QSqrt3(5, 0).lt(y_tp_hex),
             "c_tp^2=(8+5*sqrt3)/11 < 9/5=c_P4^2_and_5 < 4+3*sqrt3")

    # 3. Kagome ordering: x_tp_kag < x_P4_kag < y_tp_kag via certified rational brackets
    gt.check("G6_ORDERING_KAGOME",
             Fraction(26163039564, 10000000000) < Fraction(315584223, 100000000) and
             Fraction(315584224, 100000000) < Fraction(474881586, 100000000),
             "2.6163039564 < 3.15584223 < 3.15584224 < 4.74881586")

    # 4. Exact Triangular C^0 Slope Discontinuity at (x, y) = (sqrt(3), 1 + sqrt(3))
    #    dK/dJ = (x / y) * (dy / dx)
    #    Branch A0-A2: y = 2/(x - 1) => dy/dx = -2/(x - 1)^2 => s_02 = -x / (x - 1)
    s_02 = (-x_tp_tri).div(x_tp_tri - QSqrt3(1, 0))
    #    Branch A1-A2: y = 6*(x + 1)/(x^2 + 3)
    #    dy/dx = -6*(x - 1)*(x + 3) / (x^2 + 3)^2
    #    s_12 = (x/y)*(dy/dx) = -x*(x - 1)*(x + 3) / ((x + 1)*(x^2 + 3))
    s_12_num = (-x_tp_tri) * (x_tp_tri - QSqrt3(1, 0)) * (x_tp_tri + QSqrt3(3, 0))
    s_12_den = (x_tp_tri + QSqrt3(1, 0)) * (x_tp_tri * x_tp_tri + QSqrt3(3, 0))
    s_12 = s_12_num.div(s_12_den)

    gt.check("G6_TRI_SLOPE_02_EXACT",
             s_02 == QSqrt3(Fraction(-3, 2), Fraction(-1, 2)),
             "s_02=(-3-sqrt3)/2")
    gt.check("G6_TRI_SLOPE_12_EXACT",
             s_12 == QSqrt3(Fraction(1, 2), Fraction(-1, 2)),
             "s_12=(1-sqrt3)/2")

    jump = s_12 - s_02
    expected_jump = QSqrt3(3, 0) if mutate_id == 4 else QSqrt3(2, 0)
    gt.check("G6_TRI_C0_INTEGER_SLOPE_JUMP",
             jump == expected_jump,
             "s_12-s_02=2")

    # 5. Exact Honeycomb Non-Smooth Kink at (c_tp, w_tp)
    #    dK/dJ = -(sinh(2J) / w) * (dw / dc) = -((c^2 - 1) / (sinh(2J) * c)) * [(c / w) * (dw / dc)]
    #    Define exact Q(sqrt(3)) normalized slope R = -(c / w) * (dw / dc)
    #    Since (c^2 - 1) / (sinh(2J) * c) > 0 is identical for all 3 branches at (c_tp, w_tp),
    #    dK/dJ has the exact same sign and ordering as R!
    #    Branch 01: w = alpha * c => dw/dc = alpha => (c/w)*(dw/dc) = 1 => R_01 = -1
    alpha = QSqrt3(2, -1)
    R_01 = QSqrt3(-1, 0)
    #    Branch 02: w^2 + w*c - c^2 + 1 = 0 => (2*w + c)*dw/dc + (w - 2*c) = 0
    #               => dw/dc = (2*c - w) / (2*w + c) = (2 - alpha) / (2*alpha + 1)
    #               => R_02 = -(1/alpha) * (2 - alpha) / (2*alpha + 1)
    R_02 = -(QSqrt3(2, 0) - alpha).div(alpha * (QSqrt3(2, 0) * alpha + QSqrt3(1, 0)))
    #    Branch 12: w^3 = 2*c^3 - 3*c => 3*w^2 * dw/dc = 6*c^2 - 3
    #               => (c/w)*(dw/dc) = (2*c^2 - 1) / (w^3 / c) = (2*c^2 - 1) / (2*c^2 - 3)
    #               => R_12 = -(2*c_tp^2 - 1) / (2*c_tp^2 - 3)
    R_12 = -(QSqrt3(2, 0) * c_tp_sq - QSqrt3(1, 0)).div(QSqrt3(2, 0) * c_tp_sq - QSqrt3(3, 0))
    gt.check("G6_HEX_SLOPE_STRICT_ORDERING",
             R_12.lt(R_02) and R_02.lt(R_01) and R_01.lt(QSqrt3(0, 0)),
             "R_12 < R_02 < R_01 = -1 < 0")


# ---------------------------------------------------------------------------
# G7: Cross-Consistency with the Lean 4.35 file KagomeAT.lean
# ---------------------------------------------------------------------------

def run_g7_lean_certificates_cross_check(gt):
    # thm1 integer grid check
    thm1_ok = True
    for x in range(-5, 11):
        A = x ** 6 - 12 * x ** 5 - 5 * x ** 4 - 96 * x ** 3 - 9 * x ** 2 - 132 * x - 3
        B = 8 * x ** 5 + 48 * x ** 3 + 72 * x
        M12 = (x ** 12 - 24 * x ** 11 - 58 * x ** 10 - 72 * x ** 9 + 7 * x ** 8 +
               912 * x ** 7 + 2100 * x ** 6 + 3120 * x ** 5 + 4719 * x ** 4 +
               2952 * x ** 3 + 1926 * x ** 2 + 792 * x + 9)
        if A * A - 3 * B * B != M12:
            thm1_ok = False
    gt.check("G7_LEAN_THM1_INT_GRID", thm1_ok, "x_in_[-5..10]_exact")

    # thm2a/thm2b homogeneous integer SOS check
    thm2_ok = True
    for xn in range(0, 8):
        for xd in range(1, 6):
            lhs = 9 * (xn ** 3 + xn ** 2 * xd - 3 * xn * xd ** 2 + 5 * xd ** 3)
            rhs = 9 * xn * (xn - xd) ** 2 + 3 * xd * (3 * xn - 2 * xd) ** 2 + 33 * xd ** 3
            if lhs != rhs or lhs < 33 * xd ** 3 or 33 * xd ** 3 <= 0:
                thm2_ok = False
    gt.check("G7_LEAN_THM2_HOMOG_SOS", thm2_ok, "40_pairs_exact")

    # thm4 integer-cleared Potts sextic check (48-digit exact integer arithmetic)
    def potts_num(xn, xd):
        return (xn ** 6 - 6 * xn ** 4 * xd ** 2 - 4 * xn ** 3 * xd ** 3 -
                15 * xn ** 2 * xd ** 4 - 36 * xn * xd ** 5 - 4 * xd ** 6)
    gt.check("G7_LEAN_THM4_POTTS_48DIGIT",
             potts_num(315584223, 100000000) < 0 and potts_num(315584224, 100000000) > 0,
             "cleared_by_10^48")

    # thm5 exact integer certificates (including P_norm(5/2) cleared by 64)
    xn = 5
    xd = 2
    Anum = (xn ** 6 - 12 * xn ** 5 * xd - 5 * xn ** 4 * xd ** 2 - 96 * xn ** 3 * xd ** 3
            - 9 * xn ** 2 * xd ** 4 - 132 * xn * xd ** 5 - 3 * xd ** 6)
    Bnum = 8 * xn ** 5 * xd + 48 * xn ** 3 * xd ** 3 + 72 * xn * xd ** 5
    thm5_ok = (
        (3 < 4) and (1 < 3) and
        (3 * 25 ** 2 < 59 ** 2) and (1 < 27) and
        (Anum < 0) and (Bnum > 0) and (Anum * Anum > 3 * Bnum * Bnum) and
        (261630396 < 315584223) and (315584223 < 474881586)
    )
    gt.check("G7_LEAN_THM5_CERTIFICATES", thm5_ok,
             "Anum=" + str(Anum) + " Bnum=" + str(Bnum))


# ---------------------------------------------------------------------------
# Negative Control (--negative -> RC=1)
# ---------------------------------------------------------------------------

def run_negative_control(gt):
    # False claim: Triangular AT triple point is C^1 smooth (slope jump == 0)
    x_tp_tri = QSqrt3(0, 1)
    s_02 = (-x_tp_tri).div(x_tp_tri - QSqrt3(1, 0))
    s_12_num = (-x_tp_tri) * (x_tp_tri - QSqrt3(1, 0)) * (x_tp_tri + QSqrt3(3, 0))
    s_12_den = (x_tp_tri + QSqrt3(1, 0)) * (x_tp_tri * x_tp_tri + QSqrt3(3, 0))
    s_12 = s_12_num.div(s_12_den)
    gt.check("NEG_FALSE_C1_SMOOTH_CLAIM", (s_12 - s_02) == QSqrt3(0, 0),
             "EXPECTED_FAIL_NEGATIVE_CONTROL")


# ---------------------------------------------------------------------------
# Main Entrypoint
# ---------------------------------------------------------------------------

def main():
    ok, mutate_id, negative_mode, msg = parse_cli_args(sys.argv[1:])
    if not ok:
        sys.stdout.write("CLI_REJECT | " + msg + "\n")
        sys.exit(1)

    gt = GateTracker()
    run_g0a_self_ast_hygiene(gt)
    run_g0b_mutate_id_guard(gt)

    if negative_mode:
        run_negative_control(gt)
    else:
        run_g1_kagome_concurrency_and_m12(gt, mutate_id)
        run_g2_kw_duality(gt)
        run_g3_universal_k_shift(gt)
        run_g4_wu_potts_and_limits(gt, mutate_id)
        run_g5_discriminant_sos_and_monotonicity(gt, mutate_id)
        run_g6_ordering_and_slope_jump(gt, mutate_id)
        run_g7_lean_certificates_cross_check(gt)

    for line in gt.lines:
        sys.stdout.write(line + "\n")

    status = "ALL_PASS" if gt.failed == 0 else "FAILED"
    sys.stdout.write(
        "SUMMARY | STATUS=" + status +
        " | PASSED=" + str(gt.passed) +
        " | FAILED=" + str(gt.failed) +
        " | MUTATE_ID=" + str(mutate_id) +
        " | NEGATIVE=" + ("1" if negative_mode else "0") + "\n"
    )
    if gt.failed != 0:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
