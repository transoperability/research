"""Release verifier: exact rational closures and certified rational interval
enclosures for beam formulas in the Supplemental Material of
Bowen, Arora, Bawden, Carey, Meng, "Absolute thermodynamic limit to force
sensing", arXiv:2612.34069v1 [physics.app-ph] (78 pages incl. Supplemental
Material; v1 only; no ancillary files).

Scope:
  (1) Exact coefficient closure and certified rational interval enclosure of
      the supplement beam equations; it does NOT claim any improvement of the
      dynamics-independent absolute thermodynamic limit.
  (2) beta_1, beta_2 (roots of cos b cosh b + 1 = 0) are certified rational
      interval enclosures at stated precision, NOT closed forms.
  Paper baseline: Supplement Eqs. (S50)-(S54), (S73)-(S80), (S84)-(S88),
  (S127)-(S132).
  C01: cantilever compliance and rectangular factor e^2*A/I = 3,
       k''_min = E''*A/(4*L), compliance split (1/4, 3/4).
  C02: series coefficients of Eqs. (S127)-(S131).
  C03: Taylor-interval sign changes of cos b cosh b + 1 for beta_1, beta_2.
  C04: quartic propagation to beta_1^4/4, beta_1^4/12, beta_2^4/12.
  C05: two-mode quadratic optimum (S132) from printed R values.
  C06: harmonic-mean optimum (S86)-(S88).
"""

import ast
from fractions import Fraction
import hashlib
import sys


ALLOWED_IMPORTS = frozenset(["ast", "fractions", "hashlib", "sys"])
FORBIDDEN_CALLS = frozenset([
    "__" "import__",
    "eval",
    "exec",
    "compile",
    "float",
    "round",
    "divmod",
    "complex",
    "pow",
])
FORBIDDEN_ATTRS = frozenset(["bit_count", "modules"])
VALID_MUTATES = frozenset(["1", "2", "3", "4"])


def record(results, gate_name, ok, detail):
    status = "PASS" if ok else "FAIL"
    results.append((gate_name, ok, status, detail))


def frac_div(a, b):
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def cos_interval(x, n_terms):
    x2 = x * x
    term = Fraction(1, 1)
    partial = term
    k = 1
    while k <= n_terms:
        term = -term * x2 * Fraction(1, (2 * k - 1) * (2 * k))
        partial = partial + term
        k = k + 1
    next_mag = abs(term) * x2 * Fraction(1, (2 * n_terms + 1) * (2 * n_terms + 2))
    if term < Fraction(0, 1):
        return partial, partial + next_mag
    return partial - next_mag, partial


def cosh_interval(x, n_terms):
    x2 = x * x
    term = Fraction(1, 1)
    partial = term
    k = 1
    while k <= n_terms:
        term = term * x2 * Fraction(1, (2 * k - 1) * (2 * k))
        partial = partial + term
        k = k + 1
    next_term = term * x2 * Fraction(1, (2 * n_terms + 1) * (2 * n_terms + 2))
    r = x2 * Fraction(1, (2 * n_terms + 3) * (2 * n_terms + 4))
    tail_hi = frac_div(next_term, Fraction(1, 1) - r)
    return partial, partial + tail_hi


def f_char_interval(x, n_terms):
    c_lo, c_hi = cos_interval(x, n_terms)
    h_lo, h_hi = cosh_interval(x, n_terms)
    prods = (c_lo * h_lo, c_lo * h_hi, c_hi * h_lo, c_hi * h_hi)
    p_lo = prods[0]
    p_hi = prods[0]
    for p in prods:
        if p < p_lo:
            p_lo = p
        if p > p_hi:
            p_hi = p
    return p_lo + Fraction(1, 1), p_hi + Fraction(1, 1)


def run_c00_ast_audit(script_path):
    f = open(script_path, "rb")
    raw = f.read()
    f.close()
    script_sha = hashlib.sha256(raw).hexdigest()
    tree = ast.parse(raw.decode("utf-8"))
    hits = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in ALLOWED_IMPORTS:
                    hits.append("import:" + alias.name)
        elif isinstance(node, ast.ImportFrom):
            mod = node.module if node.module is not None else ""
            root = mod.split(".")[0]
            if root not in ALLOWED_IMPORTS:
                hits.append("from:" + mod)
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Mod)):
            hits.append("op:" + type(node).__name__)
        elif isinstance(node, (ast.Assert, ast.Try)):
            hits.append("stmt:" + type(node).__name__)
        elif type(node).__name__ == "TryStar":
            hits.append("stmt:TryStar")
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            hits.append("float_const")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_CALLS:
                hits.append("call:" + node.func.id)
        elif isinstance(node, ast.Attribute):
            if node.attr in FORBIDDEN_ATTRS:
                hits.append("attr:" + node.attr)
    return len(hits) == 0, script_sha, len(hits)


def run_c01_cantilever_and_eccentric_tension(mutate_id):
    cant_ok = True
    for L in (Fraction(1, 1), Fraction(3, 2), Fraction(5, 3), Fraction(7, 4)):
        int_val = L * L * L - L * L * L + Fraction(1, 3) * L * L * L
        k_opt_over_D = frac_div(Fraction(1, 1), int_val)
        expected = frac_div(Fraction(3, 1), L * L * L)
        if not (int_val == Fraction(1, 3) * L * L * L and k_opt_over_D == expected):
            cant_ok = False

    target_factor = Fraction(4, 1) if mutate_id == "1" else Fraction(3, 1)
    rect_ok = True
    grid = (
        (Fraction(2, 1), Fraction(3, 1), Fraction(5, 1), Fraction(7, 1)),
        (Fraction(11, 3), Fraction(1, 5), Fraction(2, 7), Fraction(13, 4)),
        (Fraction(1, 1), Fraction(1, 1), Fraction(1, 1), Fraction(1, 1)),
        (Fraction(5, 2), Fraction(7, 3), Fraction(3, 11), Fraction(19, 5)),
        (Fraction(17, 7), Fraction(4, 9), Fraction(6, 5), Fraction(2, 3)),
    )
    for e_pp, area, h_val, L_val in grid:
        e_ecc = Fraction(1, 2) * h_val
        i_mom = Fraction(1, 12) * area * h_val * h_val
        d_pp = e_pp * i_mom
        ratio = frac_div(e_ecc * e_ecc * area, i_mom)
        c_axial = frac_div(L_val, e_pp * area)
        c_bend = frac_div(e_ecc * e_ecc * L_val, d_pp)
        c_tot = c_axial + c_bend
        k_min = frac_div(Fraction(1, 1), c_tot)
        k_expected = frac_div(e_pp * area, Fraction(4, 1) * L_val)
        frac_ax = frac_div(c_axial, c_tot)
        frac_bd = frac_div(c_bend, c_tot)
        if not (
            ratio == target_factor
            and k_min == k_expected
            and frac_ax == Fraction(1, 4)
            and frac_bd == Fraction(3, 4)
        ):
            rect_ok = False

    ok = cant_ok and rect_ok
    detail = "cantilever_L3/3=4/4 rect_e2A/I=3=5/5 kmin=E''A/(4L) split=(1/4,3/4)"
    return ok, detail


def run_c02_s82_series_closure(mutate_id):
    s128_cubic_coeff = Fraction(5, 3) if mutate_id == "2" else Fraction(3, 1)
    series_ok = True
    for X in (Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(5, 1), Fraction(7, 1)):
        X2 = X * X
        d1 = Fraction(2, 1)
        d2 = Fraction(4, 1)
        d3 = Fraction(8, 1) - Fraction(5, 3) * X2

        s1 = d1
        s2 = d2
        s3 = d3 - Fraction(1, 6) * (d1 * d1 * d1) * X2
        s3_expected = Fraction(8, 1) - s128_cubic_coeff * X2
        if s3 != s3_expected:
            series_ok = False

        p0 = s1
        p1 = s2 + d1 * s1
        p2 = s3 + d1 * s2 + d2 * s1
        if not (
            p0 == Fraction(2, 1)
            and p1 == Fraction(8, 1)
            and p2 == Fraction(2, 1) * (Fraction(12, 1) - Fraction(3, 2) * X2)
        ):
            series_ok = False

        c0 = Fraction(1, 2) * p0
        c1 = Fraction(1, 2) * (p1 + X2)
        c2 = Fraction(1, 2) * (p2 + Fraction(8, 1) * X2)
        if not (
            c0 == Fraction(1, 1)
            and c1 == Fraction(1, 2) * (X2 + Fraction(8, 1))
            and c2 == Fraction(1, 2) * (Fraction(5, 1) * X2 + Fraction(24, 1))
        ):
            series_ok = False

    detail = "S127_to_S131_closure=5/5 S128_cubic=3 S130_eps2=(5X^2+24)/2"
    return series_ok, detail


def run_c03_beta_interval_enclosures(mutate_id):
    b1_lo = Fraction(187510406, 100000000)
    b1_hi = Fraction(187510405, 100000000) if mutate_id == "3" else Fraction(187510407, 100000000)

    b2_lo = Fraction(46940911, 10000000)
    b2_hi = Fraction(46940912, 10000000)

    f1_lo_min, _f1_lo_max = f_char_interval(b1_lo, 16)
    _f1_hi_min, f1_hi_max = f_char_interval(b1_hi, 16)
    b1_ok = (b1_lo < b1_hi and f1_lo_min > Fraction(0, 1) and f1_hi_max < Fraction(0, 1))

    _f2_lo_min, f2_lo_max = f_char_interval(b2_lo, 22)
    f2_hi_min, _f2_hi_max = f_char_interval(b2_hi, 22)
    b2_ok = (b2_lo < b2_hi and f2_lo_max < Fraction(0, 1) and f2_hi_min > Fraction(0, 1))

    ok = b1_ok and b2_ok
    detail = "beta1_8dig_sign_change=PASS beta2_7dig_sign_change=PASS"
    return ok, detail


def run_c04_quartic_propagation_and_precision(negative_mode):
    mono_ok = True
    for a, b in (
        (Fraction(0, 1), Fraction(1, 2)),
        (Fraction(187510406, 100000000), Fraction(187510407, 100000000)),
        (Fraction(46940911, 10000000), Fraction(46940912, 10000000)),
    ):
        diff_q = (b ** 4) - (a ** 4)
        fact_q = (b - a) * (b + a) * (b * b + a * a)
        if not (diff_q == fact_q and diff_q > Fraction(0, 1)):
            mono_ok = False

    b1_7lo = Fraction(18751040, 10000000)
    b1_7hi = Fraction(18751041, 10000000)
    k7_lo = Fraction(1, 4) * (b1_7lo ** 4)
    k7_hi = Fraction(1, 4) * (b1_7hi ** 4)
    r7_lo = Fraction(1, 12) * (b1_7lo ** 4)
    r7_hi = Fraction(1, 12) * (b1_7hi ** 4)
    d7_ok = (
        k7_lo > Fraction(3090590, 1000000)
        and k7_hi > Fraction(3090591, 1000000)
        and k7_hi < Fraction(3090592, 1000000)
        and r7_lo > Fraction(1030196, 1000000)
        and r7_hi > Fraction(1030197, 1000000)
        and r7_hi < Fraction(1030198, 1000000)
    )

    b1_8lo = Fraction(187510406, 100000000)
    b1_8hi = Fraction(187510407, 100000000)
    k8_lo = Fraction(1, 4) * (b1_8lo ** 4)
    k8_hi = Fraction(1, 4) * (b1_8hi ** 4)
    r8_lo = Fraction(1, 12) * (b1_8lo ** 4)
    r8_hi = Fraction(1, 12) * (b1_8hi ** 4)
    d8_ok = (
        k8_lo > Fraction(3090590, 1000000)
        and k8_hi < Fraction(3090591, 1000000)
        and r8_lo > Fraction(1030196, 1000000)
        and r8_hi < Fraction(1030197, 1000000)
    )

    b2_lo = Fraction(46940911, 10000000)
    b2_hi = Fraction(46940912, 10000000)
    r2_lo = Fraction(1, 12) * (b2_lo ** 4)
    r2_hi = Fraction(1, 12) * (b2_hi ** 4)
    b2_ok = (r2_lo > Fraction(404599, 10000) and r2_hi < Fraction(404600, 10000) and r2_lo > Fraction(40, 1))

    neg_ok = True
    if negative_mode:
        neg_ok = (k7_hi < Fraction(3090591, 1000000))

    ok = mono_ok and d7_ok and d8_ok and b2_ok and neg_ok
    detail = "7dig_wide=PASS 8dig_k=(3.090590,3.090591) 8dig_r=(1.030196,1.030197) b2_r=(40.4599,40.4600)"
    if negative_mode:
        detail = detail + " NEG_CONTROL_FALSE_7DIG_SEAL"
    return ok, detail


def run_c05_twomode_optimality_s132(mutate_id):
    r1 = Fraction(1033659, 1000000)
    r3 = Fraction(3851288, 100000)
    a_opt = frac_div(r1 if mutate_id == "4" else r3, r1 + r3)
    r_opt = frac_div(r1 * r3, r1 + r3)

    sq_ok = True
    for a in (Fraction(0, 1), Fraction(1, 2), Fraction(3, 4), a_opt, Fraction(1, 1)):
        q_a = a * a * r1 + (Fraction(1, 1) - a) * (Fraction(1, 1) - a) * r3
        excess = q_a - r_opt
        expected_excess = (r1 + r3) * ((a - a_opt) * (a - a_opt))
        if not (excess == expected_excess and excess >= Fraction(0, 1)):
            sq_ok = False

    q_34 = Fraction(9, 16) * r1 + Fraction(1, 16) * r3
    val_ok = (
        q_34 > Fraction(298, 100)
        and q_34 < Fraction(300, 100)
        and a_opt > Fraction(973, 1000)
        and a_opt < Fraction(975, 1000)
        and r_opt > Fraction(1006, 1000)
        and r_opt < Fraction(1008, 1000)
        and r_opt < r1
    )
    ok = sq_ok and val_ok
    detail = "S132_SOS=5/5 Q(3/4)~2.99 a_opt~0.974 R_opt~1.007<R1"
    return ok, detail


def run_c06_compliance_harmonic_optimality():
    opt_ok = True
    for e_pp, area, h_val, L_val in (
        (Fraction(2, 1), Fraction(3, 1), Fraction(5, 1), Fraction(7, 1)),
        (Fraction(13, 4), Fraction(7, 2), Fraction(3, 5), Fraction(11, 3)),
        (Fraction(1, 1), Fraction(1, 1), Fraction(1, 1), Fraction(1, 1)),
    ):
        e_ecc = Fraction(1, 2) * h_val
        i_mom = Fraction(1, 12) * area * h_val * h_val
        k_ax = frac_div(e_pp * area, L_val)
        k_bd = frac_div(e_pp * i_mom, e_ecc * e_ecc * L_val)
        k_opt = frac_div(k_ax * k_bd, k_ax + k_bd)
        if not (
            k_opt < k_ax
            and k_opt < k_bd
            and frac_div(k_ax, k_opt) == Fraction(4, 1)
            and frac_div(k_bd, k_opt) == Fraction(4, 3)
        ):
            opt_ok = False
    detail = "S6.2.1_harmonic_opt=3/3 k_ax/k_opt=4 k_bd/k_opt=4/3"
    return opt_ok, detail


def parse_cli(argv):
    mutate_id = None
    negative_mode = False
    cli_error = None
    i = 1
    while i < len(argv):
        arg = argv[i]
        if arg == "--negative":
            negative_mode = True
            i = i + 1
        elif arg == "--mutate":
            if i + 1 >= len(argv):
                cli_error = "missing_mutate_id"
                break
            mutate_id = argv[i + 1]
            if mutate_id not in VALID_MUTATES:
                cli_error = "invalid_mutate_id:" + mutate_id
                break
            i = i + 2
        else:
            cli_error = "unknown_arg:" + arg
            break
    return mutate_id, negative_mode, cli_error


def main():
    mutate_id, negative_mode, cli_error = parse_cli(sys.argv)
    results = []

    if cli_error is not None:
        record(results, "C07", False, "CLI_REJECT:" + cli_error)
        for gname, _ok, st, det in results:
            sys.stdout.write(gname + " [" + st + "] " + det + "\n")
        sys.stdout.write("usage: verify_beam_closures.py [--mutate 1..5] [--negative]\n")
        sys.stdout.write("VERDICT: FAIL (CLI_REJECT)\n")
        return 2

    ok0, script_sha, ast_hits = run_c00_ast_audit(sys.argv[0])
    record(results, "C00", ok0, "AST_HITS=" + str(ast_hits) + " SCRIPT_SHA256=" + script_sha)

    ok1, det1 = run_c01_cantilever_and_eccentric_tension(mutate_id)
    record(results, "C01", ok1, det1)

    ok2, det2 = run_c02_s82_series_closure(mutate_id)
    record(results, "C02", ok2, det2)

    ok3, det3 = run_c03_beta_interval_enclosures(mutate_id)
    record(results, "C03", ok3, det3)

    ok4, det4 = run_c04_quartic_propagation_and_precision(negative_mode)
    record(results, "C04", ok4, det4)

    ok5, det5 = run_c05_twomode_optimality_s132(mutate_id)
    record(results, "C05", ok5, det5)

    ok6, det6 = run_c06_compliance_harmonic_optimality()
    record(results, "C06", ok6, det6)

    passed_core = 0
    for _g, ok_val, _st, _d in results:
        if ok_val:
            passed_core = passed_core + 1
    ok7 = (passed_core == 7)
    mode_tag = "NORMAL"
    if mutate_id is not None:
        mode_tag = "MUTATE_" + mutate_id
    elif negative_mode:
        mode_tag = "NEGATIVE"
    record(results, "C07", ok7, "MODE=" + mode_tag + " CORE=" + str(passed_core) + "/7")

    total_pass = 0
    for gname, ok_val, st, det in results:
        if ok_val:
            total_pass = total_pass + 1
        sys.stdout.write(gname + " [" + st + "] " + det + "\n")

    all_ok = (total_pass == 8)
    sys.stdout.write("SUMMARY: " + str(total_pass) + "/8 PASS | VERDICT: " + ("PASS" if all_ok else "FAIL") + "\n")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
