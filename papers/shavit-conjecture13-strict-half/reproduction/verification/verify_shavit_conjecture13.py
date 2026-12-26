#!/usr/bin/env python3
"""
Exact-rational verifier for:
  "The Strict Half of Shavit's Conjecture 13 at All Rational Weights"
  (addressing Adam Y. Shavit, arXiv:2612.31835v1, Appendix H).

Standard library only (ast, fractions, sys).
Zero floating-point arithmetic, zero assert statements, Python 3.9+ compatible.
Run:
  python3 -I -S -B -W error verify_shavit_conjecture13.py
  python3 -O -I -S -B -W error verify_shavit_conjecture13.py
  python3 -I -S -B -W error verify_shavit_conjecture13.py --negative
"""

import ast
import sys
from fractions import Fraction


def fdiv(a, b):
    """Exact rational division using integer cross-multiplication."""
    fa = Fraction(a)
    fb = Fraction(b)
    if fb == 0:
        raise ZeroDivisionError("division by zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def igcd(a, b):
    """Euclidean greatest common divisor using divmod only."""
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y != 0:
        _, r = divmod(x, y)
        x, y = y, r
    return x


def ipow(base, exp):
    """Exact integer or Fraction power for nonnegative integer exponent."""
    res = Fraction(1, 1) if isinstance(base, Fraction) else 1
    b = base
    e = exp
    while e > 0:
        q, r = divmod(e, 2)
        if r == 1:
            res = res * b
        b = b * b
        e = q
    return res


def self_ast_check():
    """Confirm zero floats, zero asserts, and zero non-stdlib imports."""
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    viols = []
    allowed_imports = {"ast", "sys", "fractions"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            viols.append(("Assert", node.lineno))
        elif isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            viols.append(("FloatConst", node.lineno))
        elif isinstance(node, ast.Name) and node.id in {"float", "eval", "exec"}:
            viols.append(("Name:" + node.id, node.lineno))
        elif isinstance(node, ast.Attribute) and node.attr == "bit_count":
            viols.append(("bit_count", node.lineno))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in allowed_imports:
                    viols.append(("Import:" + alias.name, node.lineno))
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] not in allowed_imports:
                viols.append(("ImportFrom:" + node.module, node.lineno))
    return viols


# ----------------------------------------------------------------------------
# Exact-rational geometry of S_j, m_g(t), gap set J, and return maps
# ----------------------------------------------------------------------------

def compute_S(t, j):
    """Sorted list of 2^j closed intervals forming S_j."""
    ivs = [(Fraction(0, 1), Fraction(1, 1))]
    q = Fraction(1, 1) - t
    for _ in range(j):
        nxt = []
        for a, b in ivs:
            nxt.append((t * a, t * b))
            nxt.append((q + t * a, q + t * b))
        nxt.sort()
        ivs = nxt
    return ivs


def complement_open(ivs, lo, hi):
    """Open complement of closed intervals ivs inside [lo, hi]."""
    res = []
    cur = lo
    for a, b in ivs:
        if b <= lo:
            continue
        if a >= hi:
            break
        if a > cur:
            res.append((cur, a if a < hi else hi))
        if b > cur:
            cur = b if b < hi else hi
    if cur < hi:
        res.append((cur, hi))
    return res


def preimage_affine(ivs, shift, scale):
    """Return {shift + scale * u : u in ivs}."""
    return [(shift + scale * a, shift + scale * b) for a, b in ivs]


def intersect_open_lists(L1, L2):
    """Intersection of two lists of open intervals."""
    res = []
    for a1, b1 in L1:
        for a2, b2 in L2:
            lo = a1 if a1 > a2 else a2
            hi = b1 if b1 < b2 else b2
            if lo < hi:
                res.append((lo, hi))
    res.sort()
    return res


def cheap_orbit(t, u, max_steps):
    """Follow the unique cheap map (A on [0, t], D on [1-t, 1])."""
    q = Fraction(1, 1) - t
    word = []
    cur = u
    for _ in range(max_steps):
        if cur <= t:
            word.append("A")
            cur = fdiv(cur, t)
        elif cur >= q:
            word.append("D")
            cur = fdiv(cur - q, t)
        else:
            break
    return len(word), "".join(word), cur


def compute_mg_and_J(t):
    """Compute exact m_g(t) and gap set J in (t, 1/2]."""
    half = Fraction(1, 2)
    q = Fraction(1, 1) - t
    j = 0
    while True:
        Sj1 = compute_S(t, j + 1)
        preC = preimage_affine(Sj1, t, q)
        preB = preimage_affine(Sj1, Fraction(0, 1), q)
        compC = complement_open(preC, t, half)
        compB = complement_open(preB, t, half)
        gap = intersect_open_lists(compC, compB)
        if gap:
            return j, gap
        j += 1


def eval_inner_map(t, z, branch, word):
    """Evaluate y_L(z) = phi^m(L z) exactly."""
    q = Fraction(1, 1) - t
    u = fdiv(z - t, q) if branch == "C" else fdiv(z, q)
    for ch in word:
        if ch == "A":
            u = fdiv(u, t)
        else:
            u = fdiv(u - q, t)
    return u


def fold_val(y):
    """Exact fold(y) = min(y, 1 - y)."""
    oy = Fraction(1, 1) - y
    return y if y <= oy else oy


def P_m(m, t):
    """Evaluate P_m(t) = (1 - t) * t^m + 2*t - 1."""
    return (Fraction(1, 1) - t) * ipow(t, m) + Fraction(2, 1) * t - Fraction(1, 1)


def N_m(a, d, m):
    """Cleared integer numerator d^(m+1) * P_m(a/d)."""
    return (d - a) * ipow(a, m) + 2 * a * ipow(d, m) - ipow(d, m + 1)


# ----------------------------------------------------------------------------
# Exact Z[(1 + sqrt(5))/2] arithmetic: (a, b) represents (a + b*sqrt(5))/2
# ----------------------------------------------------------------------------

def q5_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def q5_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def q5_mul(x, y):
    ac5bd = x[0] * y[0] + 5 * x[1] * y[1]
    adbc = x[0] * y[1] + x[1] * y[0]
    q0, r0 = divmod(ac5bd, 2)
    q1, r1 = divmod(adbc, 2)
    if r0 != 0 or r1 != 0:
        raise ValueError("non-integral element in Z[(1+sqrt(5))/2]")
    return (q0, q1)


def q5_is_pos(x):
    a, b = x
    if a == 0 and b == 0:
        return False
    if a >= 0 and b >= 0:
        return True
    if a <= 0 and b <= 0:
        return False
    if a > 0 and b < 0:
        return a * a > 5 * b * b
    return 5 * b * b > a * a


# ----------------------------------------------------------------------------
# Exact closed escape-set iteration (Shavit Proposition 15)
# ----------------------------------------------------------------------------

def merge_closed(ivs):
    if not ivs:
        return []
    s = sorted(ivs)
    out = [s[0]]
    for a, b in s[1:]:
        pa, pb = out[-1]
        if a <= pb:
            out[-1] = (pa, b if b > pb else pb)
        else:
            out.append((a, b))
    return out


def intersect_closed(L1, L2):
    res = []
    for a1, b1 in L1:
        for a2, b2 in L2:
            lo = a1 if a1 > a2 else a2
            hi = b1 if b1 < b2 else b2
            if lo <= hi:
                res.append((lo, hi))
    return merge_closed(res)


def preimage_fold_affine(a, b, y_lo, y_hi, targets):
    """Exact preimage in [a, b] of closed targets under fold(y(z))."""
    half = Fraction(1, 2)
    span_z = b - a
    span_y = y_hi - y_lo
    res = []
    for t_lo, t_hi in targets:
        u1_lo = t_lo if t_lo > Fraction(0, 1) else Fraction(0, 1)
        u1_hi = t_hi if t_hi < half else half
        if u1_lo <= u1_hi:
            v_lo = u1_lo if u1_lo > y_lo else y_lo
            v_hi = u1_hi if u1_hi < y_hi else y_hi
            if v_lo <= v_hi:
                z1 = a + fdiv((v_lo - y_lo) * span_z, span_y)
                z2 = a + fdiv((v_hi - y_lo) * span_z, span_y)
                res.append((z1, z2))
        u2_lo = Fraction(1, 1) - t_hi
        if u2_lo < half:
            u2_lo = half
        u2_hi = Fraction(1, 1) - t_lo
        if u2_hi > Fraction(1, 1):
            u2_hi = Fraction(1, 1)
        if u2_lo <= u2_hi:
            v_lo = u2_lo if u2_lo > y_lo else y_lo
            v_hi = u2_hi if u2_hi < y_hi else y_hi
            if v_lo <= v_hi:
                z1 = a + fdiv((v_lo - y_lo) * span_z, span_y)
                z2 = a + fdiv((v_hi - y_lo) * span_z, span_y)
                res.append((z1, z2))
    return merge_closed(res)


def run_closed_escape(t, max_steps=15):
    """Iterate closed escape sets N_k; return (emptied, steps)."""
    m, J = compute_mg_and_J(t)
    q = Fraction(1, 1) - t
    comp_data = []
    for a, b in J:
        mid = fdiv(a + b, 2)
        nC, wC, _ = cheap_orbit(t, fdiv(mid - t, q), m + 2)
        nB, wB, _ = cheap_orbit(t, fdiv(mid, q), m + 2)
        branches = []
        if nC == m:
            branches.append((eval_inner_map(t, a, "C", wC), eval_inner_map(t, b, "C", wC)))
        if nB == m:
            branches.append((eval_inner_map(t, a, "B", wB), eval_inner_map(t, b, "B", wB)))
        comp_data.append((a, b, branches))
    Nk = merge_closed(list(J))
    for step in range(1, max_steps + 1):
        nxt = []
        for a, b, branches in comp_data:
            surv = [(a, b)]
            for ylo, yhi in branches:
                pre = preimage_fold_affine(a, b, ylo, yhi, Nk)
                surv = intersect_closed(surv, pre)
            nxt.extend(surv)
        Nk = merge_closed(nxt)
        if not Nk:
            return True, step
    return False, max_steps


def format_decimal_bracket(frac, digits=10):
    """Exact decimal truncation of a Fraction in [0, 1) without float."""
    scale = ipow(10, digits)
    q, _ = divmod(frac.numerator * scale, frac.denominator)
    s = str(q)
    if len(s) < digits:
        s = ("0" * (digits - len(s))) + s
    return "0." + s


def run_negative_control():
    """Demonstrate that the rational non-vanishing gate fails at t_1^* = (3 - sqrt(5))/2."""
    t1 = (3, -1)
    one = (2, 0)
    two = (4, 0)
    val = q5_sub(q5_add(q5_mul(q5_sub(one, t1), t1), q5_mul(two, t1)), one)
    if val == (0, 0):
        print("NEGATIVE_REJECTED: P_1((3-sqrt(5))/2) = 0 in Z[(1+sqrt(5))/2], forcing R_C(1/2) = R_B(1/2) = 1/2")
        sys.exit(2)
    print("NEGATIVE_CONTROL_FAILED_TO_REJECT")
    sys.exit(1)


def main():
    if "--negative" in sys.argv[1:]:
        run_negative_control()

    failures = []

    # 0. Self AST check
    viols = self_ast_check()
    if viols:
        failures.append("AST:" + str(viols))

    # 1. Theorem 1: Exhaustive rational rigidity for 3 <= d <= 36 (197 weights)
    half = Fraction(1, 2)
    g1_weights = 0
    g1_sym = 0
    sym_records = []
    for d in range(3, 37):
        lim, _ = divmod(d + 1, 2)
        for a in range(1, lim):
            if igcd(a, d) != 1:
                continue
            t = Fraction(a, d)
            g1_weights += 1
            m, J = compute_mg_and_J(t)
            q = Fraction(1, 1) - t
            u_half = fdiv(half - t, q)
            tm = ipow(t, m)
            tm1 = ipow(t, m + 1)
            crit = (tm1 < u_half) and (u_half < q * tm)

            local_sym = 0
            for lo, hi in J:
                mid = fdiv(lo + hi, 2)
                nC, wC, _ = cheap_orbit(t, fdiv(mid - t, q), m + 2)
                nB, wB, _ = cheap_orbit(t, fdiv(mid, q), m + 2)
                if nC == m and nB == m:
                    local_sym += 1
                    g1_sym += 1
                    lC = t + q * tm1
                    lB = q * (Fraction(1, 1) - tm + tm1)
                    exp_lo = lC if lC >= lB else lB
                    if hi != half or wC != ("A" * m) or wB != ("D" * m):
                        failures.append("THM1_RIGIDITY:" + str(t))
                    if (lC - lB) != P_m(m, t) or lo != exp_lo:
                        failures.append("THM1_ENDPOINT:" + str(t))
                    sym_records.append((t, m, lo, hi))
            if local_sym > 1 or (local_sym == 1) != crit:
                failures.append("THM1_COUNT:" + str(t))

    # 2. Theorem 1: Non-extremal gap separation on benchmark weights
    g2_pairs = 0
    for t in (Fraction(1, 3), Fraction(2, 5), Fraction(3, 7), Fraction(4, 9), Fraction(5, 11)):
        m, _ = compute_mg_and_J(t)
        q = Fraction(1, 1) - t
        delta0 = fdiv(t, q)
        Sm = compute_S(t, m)
        tm = ipow(t, m)
        gap_len = (Fraction(1, 1) - Fraction(2, 1) * t) * tm
        min_gap = None
        for k in range(len(Sm) - 1):
            g = Sm[k + 1][0] - Sm[k][1]
            if min_gap is None or g < min_gap:
                min_gap = g
        exp_min = (Fraction(1, 1) - Fraction(2, 1) * t) * ipow(t, m - 1)
        if min_gap != exp_min or not (min_gap > gap_len):
            failures.append("THM1_MINGAP:" + str(t))
        for c1, _ in Sm:
            for c2, r2 in Sm:
                if c1 == Fraction(0, 1) and r2 == Fraction(1, 1):
                    continue
                delta = (c1 + delta0) - c2
                abs_d = -delta if delta < 0 else delta
                if abs_d < gap_len:
                    failures.append("THM1_OVERLAP:" + str(t))
                else:
                    g2_pairs += 1

    # 3. Theorem 2: Exact dichotomy and quantitative lower-branch separation
    g3_ok = 0
    for t, m, lo, hi in sym_records:
        q = Fraction(1, 1) - t
        tm = ipow(t, m)
        s = fdiv(Fraction(1, 1), q * tm)
        pm_val = P_m(m, t)
        abs_pm = -pm_val if pm_val < 0 else pm_val
        yC_half = fdiv(half - t, q * tm)
        yB_half = Fraction(1, 1) - yC_half
        if yB_half - yC_half != fdiv(pm_val, q * tm):
            failures.append("THM2_DIFF:" + str(t))
        if yC_half <= yB_half:
            y0, low_br, low_w = yC_half, "C", "A" * m
        else:
            y0, low_br, low_w = yB_half, "B", "D" * m
        expected_gap = fdiv(abs_pm, Fraction(2, 1) * q * tm)
        if (half - y0) != expected_gap or not (expected_gap > Fraction(0, 1)):
            failures.append("THM2_GAP:" + str(t))
        mid = fdiv(lo + hi, 2)
        for z in (lo, mid, hi):
            y_val = eval_inner_map(t, z, low_br, low_w)
            R_val = fold_val(y_val)
            lhs = z - R_val
            rhs = expected_gap + (s - Fraction(1, 1)) * (half - z)
            if y_val > half or R_val != y_val or lhs != rhs or lhs < expected_gap:
                failures.append("THM2_SEP:" + str(t))
        g3_ok += 1

    # 4. Theorem 3: Modular obstruction for 3 <= d <= 50, 0 <= m <= 15
    g4_cases = 0
    for d in range(3, 51):
        lim, _ = divmod(d + 1, 2)
        for a in range(1, lim):
            if igcd(a, d) != 1:
                continue
            for m in range(0, 16):
                num = N_m(a, d, m)
                if m == 0:
                    if num != a or num <= 0:
                        failures.append("THM3_M0:" + str((a, d)))
                else:
                    _, rem = divmod(num, d)
                    _, exp_rem = divmod(-ipow(a, m + 1), d)
                    if num == 0 or rem != exp_rem or rem == 0:
                        failures.append("THM3_MOD:" + str((a, d, m)))
                g4_cases += 1

    # 5. Theorem 4: Exact Q(sqrt(5)) for m=1 and Bolzano brackets for m=1..7
    t1 = (3, -1)
    one_q5 = (2, 0)
    two_q5 = (4, 0)
    one_m_t1 = q5_sub(one_q5, t1)
    if q5_sub(q5_add(q5_mul(one_m_t1, t1), q5_mul(two_q5, t1)), one_q5) != (0, 0):
        failures.append("THM4_Q5_ROOT")
    if q5_sub(one_q5, q5_mul(two_q5, t1)) != q5_mul(one_m_t1, t1):
        failures.append("THM4_Q5_UHALF")
    t1_sq = q5_mul(t1, t1)
    if not q5_is_pos(q5_sub(t1, q5_mul(two_q5, t1_sq))):
        failures.append("THM4_Q5_LO")
    if not q5_is_pos(q5_sub(q5_mul(two_q5, q5_mul(one_m_t1, t1)), t1)):
        failures.append("THM4_Q5_HI")

    eps = Fraction(1, ipow(10, 10))
    brackets = []
    for m in range(1, 8):
        lo_b = Fraction(0, 1)
        hi_b = half
        if P_m(m, lo_b) != Fraction(-1, 1) or P_m(m, hi_b) != Fraction(1, ipow(2, m + 1)):
            failures.append("THM4_SIGN:" + str(m))
        for _ in range(34):
            mid_b = fdiv(lo_b + hi_b, 2)
            if P_m(m, mid_b) < 0:
                lo_b = mid_b
            else:
                hi_b = mid_b
        if not (hi_b - lo_b < eps and P_m(m, lo_b) < 0 and P_m(m, hi_b) > 0):
            failures.append("THM4_BRACKET:" + str(m))
        brackets.append((m, lo_b, hi_b))

    # 6. Proposition 15 escape controls + t = 1/5 higher-branch fixed point
    for t_esc in (Fraction(1, 4), Fraction(2, 5), Fraction(4, 9)):
        emptied, _ = run_closed_escape(t_esc, max_steps=12)
        if not emptied:
            failures.append("ESC_FAIL:" + str(t_esc))
    for t_stay in (Fraction(1, 3), Fraction(3, 7)):
        emptied, _ = run_closed_escape(t_stay, max_steps=8)
        if emptied:
            failures.append("STAY_FAIL:" + str(t_stay))
    # At t = 1/5 (m = 0), higher branch R_{I, B} fixes 4/9 in (9/25, 1/2],
    # while lower branch R_{I, C} has y_C(1/2) = 3/8 < 1/2 and no fixed point.
    t5 = Fraction(1, 5)
    z_fp = Fraction(4, 9)
    if not (Fraction(9, 25) < z_fp < half and fold_val(eval_inner_map(t5, z_fp, "B", "")) == z_fp):
        failures.append("ONEFIFTH_HIGH_FP")
    if eval_inner_map(t5, half, "C", "") != Fraction(3, 8):
        failures.append("ONEFIFTH_LOW")

    if failures:
        print("SHAVIT_CONJ13_VERIFIER_FAIL " + ";".join(failures))
        sys.exit(1)

    t1_dec = format_decimal_bracket(brackets[0][1], 10)
    t7_dec = format_decimal_bracket(brackets[6][1], 10)
    print(
        "SHAVIT_CONJ13_VERIFIER_PASS "
        "weights=" + str(g1_weights)
        + " sym=" + str(g1_sym)
        + " pairs=" + str(g2_pairs)
        + " sep=" + str(g3_ok)
        + " mod=" + str(g4_cases)
        + " brackets=7(" + t1_dec + ".." + t7_dec + ")"
    )


if __name__ == "__main__":
    main()
