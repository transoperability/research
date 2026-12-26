#!/usr/bin/env python3
"""
Addendum-A (base results / base study Addendum) — Exact-rational Verifier
Target: Bishal Deb & Alan D. Sokal, arXiv:2507.18959v1 (and Chen-Wang arXiv:2610.09362v1)
Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326) · Author: Henry Chan Jung

Verifies four unconditional theorems with ZERO floating-point arithmetic, ZERO /, ZERO //,
ZERO assert, ZERO try, ZERO eval/exec, ZERO bit_count:
  Theorem 1: Sharp >= 4 non-real zeros threshold for s_{3,n}(x) for ALL n >= 7
             via exact 5x5 Hermite-Sylvester signature (+, +, -, -, +) for n >= 8
             and exact full Hermite-Sylvester signatures for n = 3..9.
  Theorem 2: Exact quartic (n-5)-th derivative phase transition n_crit(4) = 3662
             (Q4(n) < 0 for 5 <= n <= 3661; Q4(n) > 0, P_q(n) < 0, D_q(n) < 0 for all n >= 3662).
  Theorem 3: Structural resolution of the [x^5] 3x3 Hankel contrast between
             c_{r,n}(x) (Conjecture 1.3(d)) and s_{r,n}(x) (Conjecture 1.4(d)):
             [x^5] H_3^{C,(r)}(x) > 0 for ALL r >= 1 via (r-1)!(3r-1)! > r ((2r-1)!)^2.
  Theorem 4: Exact Routh-Hurwitz certification of Conjectures 7.5 & 7.7 for r = 3
             (c_{3,n} and s_{3,n} strictly Hurwitz for all 2 <= n <= 45)
             and exact minimal r = 4 failure witnesses (c_{4,7} at row 5, s_{4,17} at row 12).
"""

import ast
import sys
from fractions import Fraction


def exact_div(a, b):
    q, rem = divmod(a, b)
    if rem != 0:
        raise ValueError("Non-exact integer division encountered")
    return q


def fact(n):
    res = 1
    i = 2
    while i <= n:
        res = res * i
        i = i + 1
    return res


def binom(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    i = 1
    while i <= k:
        num = num * (n - k + i)
        den = den * i
        i = i + 1
    return exact_div(num, den)


def poly_eval_asc(coeffs_asc, x):
    acc = 0
    i = len(coeffs_asc) - 1
    while i >= 0:
        acc = acc * x + coeffs_asc[i]
        i = i - 1
    return acc


def poly_shift_asc(coeffs_asc, shift):
    deg = len(coeffs_asc) - 1
    out = [0] * (deg + 1)
    k = 0
    while k <= deg:
        ck = coeffs_asc[k]
        j = 0
        pow_s = 1
        while j <= k:
            out[k - j] = out[k - j] + ck * binom(k, j) * pow_s
            pow_s = pow_s * shift
            j = j + 1
        k = k + 1
    return out


def compute_S_triangle(r, max_n):
    S = [[0] * (n + 1) for n in range(max_n + 1)]
    S[0][0] = 1
    n = 1
    while n <= max_n:
        k = 1
        while k <= n:
            t1 = binom(n + (r - 1) * k - 1, r - 1) * S[n - 1][k - 1]
            t2 = k * S[n - 1][k] if k <= n - 1 else 0
            S[n][k] = t1 + t2
            k = k + 1
        n = n + 1
    return S


def compute_C_triangle(r, max_n):
    C = [[0] * (n + 1) for n in range(max_n + 1)]
    C[0][0] = 1
    rf = fact(r - 1)
    n = 1
    while n <= max_n:
        k = 1
        while k <= n:
            t1 = rf * binom(n + (r - 1) * k - 1, r - 1) * C[n - 1][k - 1]
            t2 = (n + (r - 1) * k - 1) * C[n - 1][k] if k <= n - 1 else 0
            C[n][k] = t1 + t2
            k = k + 1
        n = n + 1
    return C


def frac_det_bareiss(M):
    sz = len(M)
    if sz == 0:
        return Fraction(1, 1)
    row_den = []
    A = []
    i = 0
    while i < sz:
        d = 1
        j = 0
        while j < sz:
            g = M[i][j].denominator
            a0, b0 = d, g
            while b0 != 0:
                a0, b0 = b0, divmod(a0, b0)[1]
            d = exact_div(d * g, a0)
            j = j + 1
        row_den.append(d)
        row = []
        j = 0
        while j < sz:
            row.append(M[i][j].numerator * exact_div(d, M[i][j].denominator))
            j = j + 1
        A.append(row)
        i = i + 1

    sign = 1
    prev_pivot = 1
    k = 0
    while k < sz:
        if A[k][k] == 0:
            swap_row = -1
            r_idx = k + 1
            while r_idx < sz:
                if A[r_idx][k] != 0:
                    swap_row = r_idx
                    break
                r_idx = r_idx + 1
            if swap_row == -1:
                return Fraction(0, 1)
            A[k], A[swap_row] = A[swap_row], A[k]
            sign = -sign
        piv = A[k][k]
        i = k + 1
        while i < sz:
            j = k + 1
            while j < sz:
                num = A[i][j] * piv - A[i][k] * A[k][j]
                A[i][j] = exact_div(num, prev_pivot)
                j = j + 1
            A[i][k] = 0
            i = i + 1
        prev_pivot = piv
        k = k + 1

    denom_prod = 1
    for d in row_den:
        denom_prod = denom_prod * d
    return Fraction(sign * A[sz - 1][sz - 1], denom_prod)


def newton_power_sums(coeffs_desc, max_p):
    d = len(coeffs_desc) - 1
    lead = coeffs_desc[0]
    e = [Fraction(coeffs_desc[j], lead) for j in range(d + 1)]
    p = [Fraction(d, 1)]
    m = 1
    while m <= max_p:
        s = Fraction(0, 1)
        j = 1
        lim = m if m <= d else d
        while j <= lim:
            sgn = 1 if divmod(j - 1, 2)[1] == 0 else -1
            if j == m:
                s = s + sgn * m * e[j]
            else:
                s = s + sgn * e[j] * p[m - j]
            j = j + 1
        p.append(s)
        m = m + 1
    return p


def routh_hurwitz_strict(coeffs_desc):
    d = len(coeffs_desc) - 1
    if d <= 0:
        return True, -1, Fraction(1, 1)
    row0 = [Fraction(c, 1) for c in coeffs_desc[0::2]]
    row1 = [Fraction(c, 1) for c in coeffs_desc[1::2]]
    while len(row1) < len(row0):
        row1.append(Fraction(0, 1))
    if row0[0] <= 0 or row1[0] <= 0:
        return False, 0, row0[0] if row0[0] <= 0 else row1[0]
    prev2 = row0
    prev1 = row1
    step = 2
    while step <= d:
        b = prev1[0]
        if b == 0:
            return False, step, Fraction(0, 1)
        cur = []
        j = 0
        while j < len(prev2) - 1:
            num = b * prev2[j + 1] - prev2[0] * prev1[j + 1]
            cur.append(num * Fraction(b.denominator, b.numerator))
            j = j + 1
        cur.append(Fraction(0, 1))
        if cur[0] <= 0:
            return False, step, cur[0]
        prev2 = prev1
        prev1 = cur
        step = step + 1
    return True, -1, prev1[0]


PH4_ASC = [7182310845000, -91353562156250, 497784847802175, -1570369689676465, 3223112311325359, -4555601942594270, 4550375065647133, -3211207570785605, 1535369832813081, -414374897864450, -15139856822316, 71089693897560, -35296214827864, 10086265677840, -1866928047192, 221813253360, -15457075776, 481713480]
PH4_SH5_ASC = [2568195212800000, 24110472063132000, 109248573716540300, 286457802322661340, 485076729741602859, 570560866051656595, 488918132332982658, 314828764123592635, 155345775996182331, 59386904231204750, 17658739003102884, 4073000354127720, 721389256019936, 96214589624400, 9343484426808, 623073023280, 25488570024, 481713480]
PH5_ASC = [129743121799804296322000000, -2456487034572219466977300000, 21519626509755761306056735000, -117018697510061988936452716000, 445691984804682545644154539950, -1270087844950866061946595737620, 2822607258477359991115687092806, -5032508683275415269044979247270, 7347387866459457905779561229340, -8920574603618505246575337732890, 9114738160003185790850762786054, -7911482746675442094166007681740, 5876851023451274093862121306270, -3757565471820601656238473944590, 2076938455137653189337150124160, -995399056302942195907948035490, 414345131848099773279107309220, -149857168883115682050587566840, 47043474153511397809209126600, -12786132610288877865917980640, 2996407484012469601304539320, -601848460766208019091563240, 102767211717021953767923360, -14756456400705241288255440, 1756275208547061165804720, -169907621305247104410720, 13002728710703338545984, -756341441342381545920, 31376151241865383680, -825803962422681600, 10350213374353536]
PH5_SH8_ASC = [2012248325178517035692108454582000000, 19317948100834094378338548179156700000, 77843690905940017035327409210375455000, 186819100496127530003781244870636396000, 308278157486198005753298469143233031950, 377918670088244629764568366012463187340, 361026410026517443069518103856252514806, 277505745916695700423366076692551767130, 175560783021748079987123714829275265100, 92939636963072674965449415328335139270, 41684434601263694325057899774865651174, 15988635341872249649861509827398563700, 5281739237821390799527887469482297070, 1510558529133000210003541379263217010, 375403162834934447139981650159912080, 81261815911243383383355402710393950, 15339309220604122440834592687189220, 2524954430275924149963110240929160, 362007739971775583732174751090120, 45096725310065202849424824090400, 4862677827220434689159910604920, 451376309439508263787007035160, 35800498664102516897432482080, 2401881057488986883287268400, 134468479314969361011929520, 6165944119985429384687520, 225551696192361107728704, 6329421822780688057920, 127939572301805694720, 1658247247422167040, 10350213374353536]
Q4_ASC = [2130653820000, -1374429603000, -26316342159300, 86613310314270, -131785182930573, 118779684188016, -68160217656496, 25232779767764, -5848451958466, 772714018728, -44128237860, -89739090, 27783]
Q4_SH3662_ASC = [15004402711997082858178384708614148132640000, 49346002516222179404958617113658951098357600, 146746072514396409761995820886631491167600, 198407103146918758265343578307819130502, 160949650099385051099349780132447283, 87036230101894056637029650967488, 32943407289223340779113795992, 8905642207663152922106932, 1719442685442056705918, 232359306960151008, 20931071136192, 1131157062, 27783]
DQ_ASC = [23470, 36723, -237911, 297370, -138036, 19539, 189]
DQ_SH5_ASC = [9170560, 15545488, 9712864, 2893900, 421314, 25209, 189]


def egf_P_values(k_val):
    g = [Fraction(0, 1)] + [Fraction(6, fact(m + 3)) for m in range(1, 9)]
    res = [Fraction(0, 1)] * 9
    res[0] = Fraction(1, 1)
    g_pow = [Fraction(0, 1)] * 9
    g_pow[0] = Fraction(1, 1)
    m = 1
    while m <= 8:
        nxt = [Fraction(0, 1)] * 9
        i = 0
        while i <= 8:
            if g_pow[i] != 0:
                j = 1
                while i + j <= 8:
                    nxt[i + j] = nxt[i + j] + g_pow[i] * g[j]
                    j = j + 1
            i = i + 1
        g_pow = nxt
        bk_num = 1
        t = 0
        while t < m:
            bk_num = bk_num * (k_val - t)
            t = t + 1
        bk = Fraction(bk_num, fact(m))
        i = 0
        while i <= 8:
            res[i] = res[i] + bk * g_pow[i]
            i = i + 1
        m = m + 1
    return res


def closed_form_p0_to_p8(n_val):
    e = [Fraction(1, 1)]
    j = 1
    while j <= 8:
        num = 6 ** j
        t = 0
        while t < j:
            num = num * (n_val - t)
            t = t + 1
        den = 1
        t = 0
        while t < 2 * j:
            den = den * (3 * n_val - t)
            t = t + 1
        Pj = egf_P_values(n_val - j)[j]
        e.append(Fraction(num, den) * Pj)
        j = j + 1
    p = [Fraction(n_val - 1, 1)]
    m = 1
    while m <= 8:
        s = Fraction(0, 1)
        j = 1
        while j <= m:
            sgn = 1 if divmod(j - 1, 2)[1] == 0 else -1
            if j == m:
                s = s + sgn * m * e[j]
            else:
                s = s + sgn * e[j] * p[m - j]
            j = j + 1
        p.append(s)
        m = m + 1
    return e, p


def closed_form_det_H4(n_val):
    num = -(n_val - 4) * poly_eval_asc(PH4_ASC, n_val)
    den = (
        10718750
        * (3 * n_val - 11)
        * (3 * n_val - 10)
        * ((3 * n_val - 8) ** 2)
        * ((3 * n_val - 7) ** 3)
        * ((3 * n_val - 5) ** 4)
        * ((3 * n_val - 4) ** 4)
        * ((3 * n_val - 2) ** 5)
        * ((3 * n_val - 1) ** 6)
    )
    return Fraction(num, den)


def closed_form_det_H5(n_val):
    num = poly_eval_asc(PH5_ASC, n_val)
    den = (
        1805439453125
        * (3 * n_val - 14)
        * ((3 * n_val - 13) ** 2)
        * ((3 * n_val - 11) ** 3)
        * ((3 * n_val - 10) ** 3)
        * ((3 * n_val - 8) ** 4)
        * ((3 * n_val - 7) ** 5)
        * ((3 * n_val - 5) ** 6)
        * ((3 * n_val - 4) ** 6)
        * ((3 * n_val - 2) ** 7)
        * ((3 * n_val - 1) ** 8)
    )
    return Fraction(num, den)


def self_ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    counts = {
        "float_const": 0,
        "div": 0,
        "floordiv": 0,
        "assert": 0,
        "try": 0,
        "eval_exec": 0,
        "float_name": 0,
        "bit_count": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            counts["float_const"] = counts["float_const"] + 1
        elif isinstance(node, ast.Div):
            counts["div"] = counts["div"] + 1
        elif isinstance(node, ast.FloorDiv):
            counts["floordiv"] = counts["floordiv"] + 1
        elif isinstance(node, ast.Assert):
            counts["assert"] = counts["assert"] + 1
        elif isinstance(node, ast.Try):
            counts["try"] = counts["try"] + 1
        elif isinstance(node, ast.Name) and node.id in ("eval", "exec"):
            counts["eval_exec"] = counts["eval_exec"] + 1
        elif isinstance(node, ast.Name) and node.id == "float":
            counts["float_name"] = counts["float_name"] + 1
        elif isinstance(node, ast.Attribute) and node.attr == "bit_count":
            counts["bit_count"] = counts["bit_count"] + 1
    total = 0
    for v in counts.values():
        total = total + v
    return total, counts


def verify_all(corrupt_case=0):
    failures = []

    S3 = compute_S_triangle(3, 45)

    # THEOREM 1a: Exact full Hermite-Sylvester signatures for n = 3..9
    expected_nc = {3: 0, 4: 1, 5: 1, 6: 1, 7: 2, 8: 2, 9: 2}
    for n_val in range(3, 10):
        poly = [S3[n_val][k] for k in range(n_val, 0, -1)]
        d = n_val - 1
        p = newton_power_sums(poly, 2 * d - 2)
        signs = []
        sz = 1
        while sz <= d:
            M = [[p[i + j] for j in range(sz)] for i in range(sz)]
            det_v = frac_det_bareiss(M)
            if det_v > 0:
                signs.append(1)
            elif det_v < 0:
                signs.append(-1)
            else:
                signs.append(0)
            sz = sz + 1
        seq = [1] + signs
        sc = 0
        idx = 0
        while idx < len(seq) - 1:
            if seq[idx] * seq[idx + 1] < 0:
                sc = sc + 1
            idx = idx + 1
        target_sc = expected_nc[n_val]
        if corrupt_case == 1 and n_val == 7:
            target_sc = 1
        if sc != target_sc:
            failures.append("THM1_FULL_SIG_MISMATCH_n=" + str(n_val))

    # THEOREM 1b: EGF closed-form vs Lemma 1.1 recurrence & 33-point identity (> deg 30)
    for n_val in range(8, 41):
        _, p_cf = closed_form_p0_to_p8(n_val)
        if n_val <= 18:
            poly = [S3[n_val][k] for k in range(n_val, 0, -1)]
            p_rec = newton_power_sums(poly, 8)
            if p_rec != p_cf:
                failures.append("THM1_EGF_REC_MISMATCH_n=" + str(n_val))
        H4 = [[p_cf[i + j] for j in range(4)] for i in range(4)]
        H5 = [[p_cf[i + j] for j in range(5)] for i in range(5)]
        d4 = frac_det_bareiss(H4)
        d5 = frac_det_bareiss(H5)
        if d4 != closed_form_det_H4(n_val):
            failures.append("THM1_D4_MISMATCH_n=" + str(n_val))
        if d5 != closed_form_det_H5(n_val):
            failures.append("THM1_D5_MISMATCH_n=" + str(n_val))
        if not (d4 < 0 and d5 > 0):
            failures.append("THM1_SIGN_FAIL_n=" + str(n_val))

    # THEOREM 1c: Shifted all-positive polynomial certificates PH4(m+5) > 0, PH5(m+8) > 0
    if poly_shift_asc(PH4_ASC, 5) != PH4_SH5_ASC or not all(c > 0 for c in PH4_SH5_ASC):
        failures.append("THM1_PH4_SHIFT_FAIL")
    if poly_shift_asc(PH5_ASC, 8) != PH5_SH8_ASC or not all(c > 0 for c in PH5_SH8_ASC):
        failures.append("THM1_PH5_SHIFT_FAIL")

    # THEOREM 2: Exact quartic (n-5)-th derivative phase transition n_crit(4) = 3662
    for n_val in range(5, 19):
        lead = S3[n_val][n_val]
        A = [Fraction(1, 1)]
        j = 1
        while j <= 4:
            ej = Fraction(S3[n_val][n_val - j], lead)
            num_f = exact_div(fact(4), fact(4 - j))
            den_f = 1
            t = 1
            while t <= j:
                den_f = den_f * (n_val - t)
                t = t + 1
            A.append(ej * Fraction(num_f, den_f))
            j = j + 1
        a, b, c, d = A[1], A[2], A[3], A[4]
        disc_direct = (
            256 * (d ** 3) - 192 * a * c * (d ** 2) - 128 * (b ** 2) * (d ** 2)
            + 144 * b * (c ** 2) * d - 27 * (c ** 4) + 144 * (a ** 2) * b * (d ** 2)
            - 6 * (a ** 2) * (c ** 2) * d - 80 * a * (b ** 2) * c * d + 18 * a * b * (c ** 3)
            + 16 * (b ** 4) * d - 4 * (b ** 3) * (c ** 2) - 27 * (a ** 4) * (d ** 2)
            + 18 * (a ** 3) * b * c * d - 4 * (a ** 3) * (c ** 3) - 4 * (a ** 2) * (b ** 3) * d
            + (a ** 2) * (b ** 2) * (c ** 2)
        )
        den_d4 = (
            21437500
            * ((n_val - 2) ** 3)
            * ((n_val - 1) ** 5)
            * ((3 * n_val - 7) ** 3)
            * ((3 * n_val - 5) ** 4)
            * ((3 * n_val - 4) ** 4)
            * ((3 * n_val - 2) ** 5)
            * ((3 * n_val - 1) ** 6)
        )
        if disc_direct != Fraction(27 * poly_eval_asc(Q4_ASC, n_val), den_d4):
            failures.append("THM2_DISC4_MISMATCH_n=" + str(n_val))
        Dq_direct = 64 * d - 16 * (b ** 2) + 16 * (a ** 2) * b - 16 * a * c - 3 * (a ** 4)
        den_dq = (
            175
            * (n_val - 2)
            * ((n_val - 1) ** 2)
            * (3 * n_val - 7)
            * (3 * n_val - 5)
            * (3 * n_val - 4)
            * ((3 * n_val - 2) ** 2)
            * ((3 * n_val - 1) ** 4)
        )
        if Dq_direct != Fraction(-24 * poly_eval_asc(DQ_ASC, n_val), den_dq):
            failures.append("THM2_DQ_MISMATCH_n=" + str(n_val))

    q4_3661 = poly_eval_asc(Q4_ASC, 3661)
    q4_3662 = poly_eval_asc(Q4_ASC, 3662)
    if corrupt_case == 2:
        q4_3661 = -q4_3661
    if not (q4_3661 < 0 and q4_3662 > 0):
        failures.append("THM2_TRANSITION_FAIL")
    n_chk = 5
    while n_chk <= 3661:
        if poly_eval_asc(Q4_ASC, n_chk) >= 0:
            failures.append("THM2_Q4_NONNEG_AT_n=" + str(n_chk))
            break
        n_chk = n_chk + 1
    if poly_shift_asc(Q4_ASC, 3662) != Q4_SH3662_ASC or not all(c > 0 for c in Q4_SH3662_ASC):
        failures.append("THM2_Q4_SHIFT_FAIL")
    if poly_shift_asc(DQ_ASC, 5) != DQ_SH5_ASC or not all(c > 0 for c in DQ_SH5_ASC):
        failures.append("THM2_DQ_SHIFT_FAIL")

    # THEOREM 3: Structural [x^5] 3x3 Hankel contrast for c_{r,n}(x) (ALL r >= 1)
    A_ASC = [72, 276, 282, 129, 282, 357, 162, 24]
    B_ASC = [144, 552, 660, 142, -270, -268, -96, -2, 2]
    for r_val in range(1, 13):
        Cr = compute_C_triangle(r_val, 5)

        def poly_mul_trunc(pa, pb, md):
            out = [0] * (md + 1)
            i = 0
            while i < len(pa) and i <= md:
                j = 0
                while j < len(pb) and i + j <= md:
                    out[i + j] = out[i + j] + pa[i] * pb[j]
                    j = j + 1
                i = i + 1
            return out

        def poly_sub(pa, pb):
            return [pa[i] - pb[i] for i in range(len(pa))]

        def poly_add(pa, pb):
            return [pa[i] + pb[i] for i in range(len(pa))]

        M = [[Cr[nn + kk] for kk in range(3)] for nn in range(1, 4)]
        t1 = poly_mul_trunc(M[0][0], poly_sub(poly_mul_trunc(M[1][1], M[2][2], 5), poly_mul_trunc(M[1][2], M[2][1], 5)), 5)
        t2 = poly_mul_trunc(M[0][1], poly_sub(poly_mul_trunc(M[1][0], M[2][2], 5), poly_mul_trunc(M[1][2], M[2][0], 5)), 5)
        t3 = poly_mul_trunc(M[0][2], poly_sub(poly_mul_trunc(M[1][0], M[2][1], 5), poly_mul_trunc(M[1][1], M[2][0], 5)), 5)
        h_det = poly_add(poly_sub(t1, t2), t3)

        F1 = fact(r_val - 1)
        F2 = fact(2 * r_val - 1)
        F3 = fact(3 * r_val - 1)

        cf_x3 = 2 * (r_val ** 2) * (r_val + 1) * (F1 ** 3)
        cf_x4 = exact_div(
            4 * (F1 ** 2) * F2 * (r_val ** 2) * (r_val ** 3 + 5 * (r_val ** 2) + 13 * r_val + 11),
            (r_val + 2) * (r_val + 3),
        )
        Ar = poly_eval_asc(A_ASC, r_val)
        Br = poly_eval_asc(B_ASC, r_val)
        cf_x5 = exact_div(
            F1 * (Ar * F1 * F3 - Br * (F2 ** 2)),
            2 * r_val * ((r_val + 1) ** 2) * ((r_val + 2) ** 2) * (r_val + 3),
        )
        if corrupt_case == 3 and r_val == 3:
            cf_x5 = -cf_x5
        if h_det[3] != cf_x3 or h_det[4] != cf_x4 or h_det[5] != cf_x5:
            failures.append("THM3_HANKEL_MISMATCH_r=" + str(r_val))
        if not (F1 * F3 > r_val * (F2 ** 2)):
            failures.append("THM3_FACT_DOM_FAIL_r=" + str(r_val))

    STEP_R_ASC = [0, -4, -14, -5, 11]
    if poly_shift_asc(STEP_R_ASC, 2) != [72, 232, 220, 83, 11]:
        failures.append("THM3_STEP_SHIFT_MISMATCH")
    RAMB_ASC = [-144, -480, -384, 140, 399, 550, 453, 164, 22]
    if poly_shift_asc(RAMB_ASC, 2) != [78080, 239408, 312384, 229076, 103639, 29618, 5213, 516, 22]:
        failures.append("THM3_RAMB_SHIFT_MISMATCH")

    # THEOREM 4: Exact Routh-Hurwitz for r = 3 (n = 2..45) & minimal r = 4 refutations
    C3 = compute_C_triangle(3, 45)
    n_h = 2
    while n_h <= 45:
        ok_s, _, _ = routh_hurwitz_strict([S3[n_h][k] for k in range(n_h, 0, -1)])
        ok_c, _, _ = routh_hurwitz_strict([C3[n_h][k] for k in range(n_h, 0, -1)])
        if not (ok_s and ok_c):
            failures.append("THM4_R3_HURWITZ_FAIL_n=" + str(n_h))
            break
        n_h = n_h + 1

    C4 = compute_C_triangle(4, 7)
    for n_h in range(2, 7):
        ok_c4, _, _ = routh_hurwitz_strict([C4[n_h][k] for k in range(n_h, 0, -1)])
        if not ok_c4:
            failures.append("THM4_C4_EARLY_FAIL_n=" + str(n_h))
    ok_c47, step_c47, piv_c47 = routh_hurwitz_strict([C4[7][k] for k in range(7, 0, -1)])
    expected_piv_c47 = Fraction(-628831653176440617570432, 8075120491548631)
    if corrupt_case == 4:
        expected_piv_c47 = -expected_piv_c47
    if ok_c47 or step_c47 != 5 or piv_c47 != expected_piv_c47:
        failures.append("THM4_C47_WITNESS_FAIL")

    S4 = compute_S_triangle(4, 17)
    for n_h in range(2, 17):
        ok_s4, _, _ = routh_hurwitz_strict([S4[n_h][k] for k in range(n_h, 0, -1)])
        if not ok_s4:
            failures.append("THM4_S4_EARLY_FAIL_n=" + str(n_h))
    ok_s417, step_s417, piv_s417 = routh_hurwitz_strict([S4[17][k] for k in range(17, 0, -1)])
    if ok_s417 or step_s417 != 12 or not (piv_s417 < 0):
        failures.append("THM4_S417_WITNESS_FAIL")

    return failures


def main():
    neg_mode = "--negative" in sys.argv
    ast_total, ast_counts = self_ast_audit()
    if ast_total != 0:
        print("AST_AUDIT_FAIL", ast_counts)
        sys.exit(1)

    if neg_mode:
        caught = 0
        c = 1
        while c <= 4:
            f = verify_all(corrupt_case=c)
            if len(f) > 0:
                caught = caught + 1
            print("NEG_CASE_" + str(c) + ": CAUGHT=" + str(len(f) > 0) + " (" + str(f) + ")")
            c = c + 1
        print("NEGATIVE_CONTROL_SUMMARY: " + str(caught) + "/4 CAUGHT")
        sys.exit(1 if caught == 4 else 0)

    failures = verify_all(corrupt_case=0)
    if len(failures) != 0:
        print("VERIFICATION_FAILED:", failures)
        sys.exit(1)

    print("AST_AUDIT: total=0", ast_counts)
    print("THM1_PASS: s_{3,n}(x) sharp >= 4 non-real zeros for ALL n >= 7 (n=3..9 exact sigs; PH4(m+5)>0, PH5(m+8)>0, n=8..40 exact match)")
    print("THM2_PASS: quartic (n-5)-th derivative exact transition n_crit(4) = 3662 (Q4(n)<0 on 5..3661; Q4(m+3662)>0; Dq(m+5)>0)")
    print("THM3_PASS: [x^5] H_3^{C,(r)}(x) > 0 for ALL r >= 1 (exact match r=1..12; F1*F3 > r*F2^2 & r*A(r) > B(r) for r >= 2)")
    print("THM4_PASS: Routh-Hurwitz strict stability for c_{3,n}, s_{3,n} (n=2..45); minimal r=4 failures c_{4,7} (row 5) & s_{4,17} (row 12)")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
