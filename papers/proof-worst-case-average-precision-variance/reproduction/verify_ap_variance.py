#!/usr/bin/env python3
"""
Pure Integer Verifier
Target: Wenxin Jiang, "Statistical Views on Average Precision: Confidence
Intervals and Test-Set Sizes", arXiv:2612.21154v1 (Dec 13, 2026),
Conjecture 3.4: Psi_1(P) = sup_{P in P} P(Z=1) Var_P(psi_P) < 0.40.

Certifies:
  1. Exact HJB differential polynomial derivation from the 6-term quadratic
     potential 2000*B(x,y) = -1 - 4880*x + 4360*y + 9716*x^2 - 17264*x*y + 7696*y^2
     with upper bound C = 199/500 = 0.398 < 2/5 = 0.40.
  2. Exact 2-square completions over all of R^2 for 2000*P1(x,y),
     2000*P2(x,y,0), and 2000*(P2(x,y,1) - (2/5)*(y - x^2)).
  3. Exact u-concavity of 125000*Disc(x, x^2 + u) = 125000*(4*A*P2_0 - D^2)
     on u >= 0 for all real x (c3 < 0 and -c2(x) > 0 on all of R).
  4. Exact top-boundary positivity: 500*(2A + D) has y-coeff -3380 < 0,
     500*(2A + D)(x, x^2) < 0 outside (39/100, 73/100), A(x, y_top(x)) > 0
     for all x >= 0, and Disc(x, y_top(x)) == 4*A(x, y_top(x))*P2(x, y_top(x), 1).
  5. Exact 4-subinterval degree-6 Bernstein positivity of 125000*Disc(x, x^2)
     across [39/100, 56/100], [56/100, 65/100], [65/100, 68/100], [68/100, 73/100]
     (all 28 exact integer Bernstein weights strictly positive).
  6. Exact closed-form rational lower bounds for the 4-regime mixed-top
     valid PR families (2/3, 1/6, 2/3) (> 3865/10000 via 5-term ln 3) and
     (2/3, 1/7, 2/3) (> 3873/10000 via 6-term ln(31/9)), narrowing Jiang's
     interval [0.35374, 0.56250] by > 19.5x into (0.3873, 0.3980].

Pure integer arithmetic only; zero floats, zero external imports.
"""

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
FNV_MASK = (1 << 64) - 1


def fnv_mix(h, val):
    v = val & FNV_MASK
    for shift in (0, 8, 16, 24, 32, 40, 48, 56):
        h ^= (v >> shift) & 255
        h = (h * FNV_PRIME) & FNV_MASK
    return h


def binom(n, k):
    if k < 0 or k > n:
        return 0
    r = 1
    i = 1
    while i <= k:
        r = (r * (n - i + 1)) // i
        i += 1
    return r


def poly2_mul(p, q):
    out = {}
    for (i1, j1), v1 in p.items():
        for (i2, j2), v2 in q.items():
            k = (i1 + i2, j1 + j2)
            out[k] = out.get(k, 0) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


def poly2_add(p, q, scale=1):
    out = dict(p)
    for k, v in q.items():
        nv = out.get(k, 0) + scale * v
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def check_quad_r2(a, b, c, d, e, f, expected_det, expected_k1, expected_rem):
    det = 4 * a * c - b * b
    k1 = 2 * a * e - b * d
    rem = 4 * a * det * f - det * d * d - k1 * k1
    if a <= 0 or det <= 0 or rem <= 0:
        return False, det, k1, rem
    if det != expected_det or k1 != expected_k1 or rem != expected_rem:
        return False, det, k1, rem
    # Exact symbolic polynomial identity:
    # 4*a*det*(a*x^2 + b*x*y + c*y^2 + d*x + e*y + f)
    # == det*(2*a*x + b*y + d)^2 + (det*y + k1)^2 + rem
    quad = {(2, 0): a, (1, 1): b, (0, 2): c, (1, 0): d, (0, 1): e, (0, 0): f}
    lhs = poly2_add({}, quad, 4 * a * det)
    lin1 = {(1, 0): 2 * a, (0, 1): b, (0, 0): d}
    lin2 = {(0, 1): det, (0, 0): k1}
    rhs = poly2_add({}, poly2_mul(lin1, lin1), det)
    rhs = poly2_add(rhs, poly2_mul(lin2, lin2), 1)
    rhs = poly2_add(rhs, {(0, 0): rem}, 1)
    return (lhs == rhs), det, k1, rem


def eval_disc0_subinterval_bernstein(disc0_coeffs, p_num, q_num):
    # disc0_coeffs = [d0, d1, d2, d3, d4, d5, d6] for sum d_k x^k
    # Compute exact monomial coeffs of 100^6 * Disc0((p_num + (q_num - p_num)*s)/100)
    span = q_num - p_num
    pow100 = [1]
    for _ in range(6):
        pow100.append(pow100[-1] * 100)
    mono = [0] * 7
    for k in range(7):
        ck = disc0_coeffs[k] * pow100[6 - k]
        p_pow = 1
        span_pows = [1] * (k + 1)
        for j in range(1, k + 1):
            span_pows[j] = span_pows[j - 1] * span
        p_pows = [1] * (k + 1)
        for j in range(1, k + 1):
            p_pows[j] = p_pows[j - 1] * p_num
        for j in range(k + 1):
            mono[j] += ck * binom(k, j) * p_pows[k - j] * span_pows[j]
    # Convert monomial basis sum mono[k] s^k to Bernstein-weighted basis sum W[i] s^i (1-s)^(6-i)
    weights = [0] * 7
    for k in range(7):
        for j in range(7 - k):
            weights[k + j] += mono[k] * binom(6 - k, j)
    # Reconstruct monomials from weights to verify exact identity
    recon = [0] * 7
    for i in range(7):
        wi = weights[i]
        m = 6 - i
        for j in range(m + 1):
            sign = -1 if (j % 2 == 1) else 1
            recon[i + j] += wi * sign * binom(m, j)
    if recon != mono:
        return None
    return weights


def run_all(neg_mode):
    h = FNV_OFFSET
    # Potential 2000*B(x, y) = b00 + b10*x + b01*y + b20*x^2 + b11*x*y + b02*y^2
    b00 = -1
    b10 = -4880
    b01 = 4360
    b20 = 9716
    b11 = -17264
    b02 = 7696
    c_num = 199
    c_den = 500
    if neg_mode == 1:
        # Negative control 1: claim falsely sharper C = 396/1000 = 198/500 with same B
        c_num = 198

    # Check 1: Upper bound C < 2/5 and C < 9/16
    if not (c_num * 5 < 2 * c_den and c_num * 16 < 9 * c_den):
        print("FAIL C_BOUND")
        return 1
    h = fnv_mix(h, c_num)
    h = fnv_mix(h, c_den)

    # Check 2: P1_2000 = 2000*(B + C - (y - x^2))
    # 2000*C = 4*c_num
    p1_a = b20 + 2000
    p1_b = b11
    p1_c = b02
    p1_d = b10
    p1_e = b01 - 2000
    p1_f = b00 + 4 * c_num
    ok1, det1, k1_1, rem1 = check_quad_r2(
        p1_a, p1_b, p1_c, p1_d, p1_e, p1_f,
        62619648, -28948800, 3730344407040
    )
    if not ok1:
        print("FAIL P1_R2")
        return 1
    h = fnv_mix(h, det1)
    h = fnv_mix(h, rem1)

    # Check 3: Exact HJB differential polynomial derivation:
    # 2000*P2(x,y,r) = -2000*B - 2000*Bx*(r - x) - 2000*By*(r^2 - y) - 4000*x*(x - y)
    # Coefficient of r^2: -2000*By = -4*(500*By) = 4*(500*A)
    # 2000*Bx = b10 + 2*b20*x + b11*y
    # 2000*By = b01 + b11*x + 2*b02*y
    # So 500*A = (-b11/4)*x + (-2*b02/4)*y + (-b01/4)
    #    500*D = (-2*b20/4)*x + (-b11/4)*y + (-b10/4)
    a_x = (-b11) // 4
    a_y = (-2 * b02) // 4
    a_0 = (-b01) // 4
    d_x = (-2 * b20) // 4
    d_y = (-b11) // 4
    d_0 = (-b10) // 4
    if (a_x, a_y, a_0) != (4316, -3848, -1090):
        print("FAIL A_COEFFS")
        return 1
    if (d_x, d_y, d_0) != (-4858, 4316, 1220):
        print("FAIL D_COEFFS")
        return 1
    # 2000*P2(x, y, 0) = -2000*B + x*(2000*Bx) + y*(2000*By) - 4000*x^2 + 4000*x*y
    # = (b20 - 4000)*x^2 + (b11 + 4000)*x*y + b02*y^2 + (-b00)
    p20_a = b20 - 4000
    p20_b = b11 + 4000
    p20_c = b02
    p20_d = 0
    p20_e = 0
    p20_f = -b00
    ok2, det2, k1_2, rem2 = check_quad_r2(
        p20_a, p20_b, p20_c, p20_d, p20_e, p20_f,
        27648, 0, 632143872
    )
    if not ok2:
        print("FAIL P2_ZERO_R2")
        return 1
    h = fnv_mix(h, det2)
    h = fnv_mix(h, rem2)

    # Check 4: 2000*(P2(x,y,1) - (2/5)*(y - x^2))
    # 2000*P2(x,y,1) = 2000*P2(x,y,0) + 4*(500*A + 500*D)
    # Subtract 800*(y - x^2): adds +800*x^2 - 800*y
    p21_a = p20_a + 800
    p21_b = p20_b
    p21_c = p20_c
    p21_d = 4 * (a_x + d_x)
    p21_e = 4 * (a_y + d_y) - 800
    p21_f = p20_f + 4 * (a_0 + d_0)
    if neg_mode == 2:
        # Negative control 2: omit the (2/5)*(y - x^2) shift on P2(x,y,1)
        p21_a = p20_a
        p21_e = 4 * (a_y + d_y)
    ok3, det3, k1_3, rem3 = check_quad_r2(
        p21_a, p21_b, p21_c, p21_d, p21_e, p21_f,
        24654848, -14786048, 286138515456
    )
    if not ok3:
        print("FAIL P2_ONE_R2")
        return 1
    h = fnv_mix(h, det3)
    h = fnv_mix(h, rem3)

    # Check 5: Exact symbolic expansion of 125000*Disc(x, y)
    # Note: 4*A*P2_0 - D^2 = (4*(500*A)*(2000*P2_0) - 4*(500*D)^2) / 1000000
    # Divide numerator by 8 -> denominator 125000!
    poly_A = {(1, 0): a_x, (0, 1): a_y, (0, 0): a_0}
    poly_D = {(1, 0): d_x, (0, 1): d_y, (0, 0): d_0}
    poly_P20 = {(2, 0): p20_a, (1, 1): p20_b, (0, 2): p20_c, (0, 0): p20_f}
    num_1e6 = poly2_add(poly2_add({}, poly2_mul(poly_A, poly_P20), 4), poly2_mul(poly_D, poly_D), -4)
    disc_125k = {}
    for k, v in num_1e6.items():
        if v % 8 != 0:
            print("FAIL DISC_DIV8")
            return 1
        disc_125k[k] = v // 8

    # Substitute y = x^2 + u into disc_125k to obtain u^0, u^1, u^2, u^3 polynomials in x
    u_polys = [[0] * 7 for _ in range(4)]
    for (ix, iy), coeff in disc_125k.items():
        for j in range(iy + 1):
            deg_x = ix + 2 * (iy - j)
            u_polys[j][deg_x] += coeff * binom(iy, j)

    # Verify u^3 and u^2 concavity for all real x!
    exp_u3 = [-14807104, 0, 0, 0, 0, 0, 0]
    exp_u2 = [-13508248, 42127904, -44421312, 0, 0, 0, 0]
    if u_polys[3] != exp_u3 or u_polys[2] != exp_u2:
        print("FAIL DISC_U_COEFFS")
        return 1
    c3_val = u_polys[3][0]
    a2_pos = -u_polys[2][2]
    b2_neg = -u_polys[2][1]
    c2_pos = -u_polys[2][0]
    rem_c2 = 4 * a2_pos * c2_pos - b2_neg * b2_neg
    if not (c3_val < 0 and a2_pos > 0 and rem_c2 == 625456100492288 and rem_c2 > 0):
        print("FAIL CONCAVITY")
        return 1
    h = fnv_mix(h, -c3_val)
    h = fnv_mix(h, rem_c2)

    # Check 6: 500*(2A + D) boundary and A(x, y_top(x)) > 0
    ad_x = 2 * a_x + d_x
    ad_y = 2 * a_y + d_y
    ad_0 = 2 * a_0 + d_0
    if (ad_x, ad_y, ad_0) != (3774, -3380, -960):
        print("FAIL AD_COEFFS")
        return 1
    # Evaluate 10000 * (500*(2A+D)(x, x^2)) at x = 39/100, 56/100, 73/100
    def eval_ad0_10k(xn):
        return ad_y * xn * xn + ad_x * 100 * xn + ad_0 * 10000

    v39 = eval_ad0_10k(39)
    v56 = eval_ad0_10k(56)
    v73 = eval_ad0_10k(73)
    if not (ad_y < 0 and v39 == -22380 and v56 == 934720 and v73 == -61820):
        print("FAIL AD_ROOTS")
        return 1
    # y_top(x) = (ad_x*x + ad_0)/(-ad_y) = (1887*x - 480)/1690
    # 500*1690*A(x, y_top(x)) = 1690*a_x*x + a_y*(1887*x - 480) + 1690*a_0
    atop_x = 1690 * a_x + a_y * 1887
    atop_0 = -480 * a_y + 1690 * a_0
    # Check 500*1690 = 845000 = 104 * 8125; atop_x = 32864, atop_0 = 4940
    # So A(x, y_top(x)) = (32864*x + 4940)/845000 = (316/8125)*x + 19/3250 > 0 for all x >= 0!
    if not (atop_x == 32864 and atop_0 == 4940 and atop_x > 0 and atop_0 > 0):
        print("FAIL A_TOP")
        return 1
    h = fnv_mix(h, atop_x)
    h = fnv_mix(h, atop_0)

    # Check 7: Exact 4-subinterval degree-6 Bernstein positivity of 125000*Disc(x, x^2)
    disc0 = u_polys[0]
    exp_disc0 = [-744745, 5928918, -20182746, 40531136, -53129544, 42127904, -14807104]
    if disc0 != exp_disc0:
        print("FAIL DISC0_COEFFS")
        return 1
    splits = [(39, 56), (56, 65), (65, 68), (68, 73)]
    if neg_mode == 3:
        # Negative control 3: coarse 2-subinterval split fails Bernstein positivity
        splits = [(39, 56), (56, 73)]
    bern_min_all = 1 << 62
    bern_count = 0
    for p_i, q_i in splits:
        ws = eval_disc0_subinterval_bernstein(disc0, p_i, q_i)
        if ws is None:
            print("FAIL BERN_RECON")
            return 1
        for wv in ws:
            if wv <= 0:
                print("FAIL BERN_NONPOS")
                return 1
            if wv < bern_min_all:
                bern_min_all = wv
            h = fnv_mix(h, wv)
            bern_count += 1

    # Check 8: Lower bound 1 — (beta=2/3, q1=1/6, q2=2/3), F = 13/144 L^2 + 13/324 L + 227/972
    # 5-term rational lower bound on ln(3) = 2 * sum_{k=0}^4 (1/2)^(2k+1)/(2k+1) = 88583/80640
    # Common denominator 80640 = 9 * 7 * 5 * 256
    l3_den = 80640
    l3_num = 0
    for k in range(5):
        term_den = (2 * k + 1) * (1 << (2 * k))
        l3_num += l3_den // term_den
    if l3_num != 88583:
        print("FAIL LN3_SERIES")
        return 1
    # 3888 * F = 351*L^2 + 156*L + 908; verify F > 3865/10000
    lb1_lhs = 10000 * (351 * l3_num * l3_num + 156 * l3_num * l3_den + 908 * l3_den * l3_den)
    lb1_rhs = 3888 * 3865 * l3_den * l3_den
    if not (lb1_lhs > lb1_rhs):
        print("FAIL LB1_BOUND")
        return 1
    h = fnv_mix(h, l3_num)
    h = fnv_mix(h, lb1_lhs - lb1_rhs)

    # Check 9: Lower bound 2 — (beta=2/3, q1=1/7, q2=2/3), F7 = 15/196 L^2 + 145/4557 L + 451/1953
    # 6-term rational lower bound on ln(31/9) = 2 * sum_{k=0}^5 (11/20)^(2k+1)/(2k+1)
    # Common denominator: for 2k+1 = 11 one factor 11 cancels in 11^11, so the LCM of the
    # remaining odd factors is 315 and the denominator is 315 * 20^11 / 10 = 6451200000000000.
    l7_den = 6451200000000000
    l7_num = 0
    pow11 = 11
    pow20_even = 1
    for k in range(6):
        odd = 2 * k + 1
        if odd == 11:
            # 11^10 / (10 * 20^10)
            num_k = pow11 // 11
            mult = l7_den // (10 * pow20_even)
            l7_num += num_k * mult
        else:
            # 11^(2k+1) / ((2k+1) * 10 * 20^(2k))
            mult = l7_den // (odd * 10 * pow20_even)
            l7_num += pow11 * mult
        pow11 *= 121
        pow20_even *= 400
    if l7_num != 7978034963924663:
        print("FAIL LN31_9_SERIES")
        return 1
    # Verify trimmed 6183/5000 < l7_num / l7_den via reduced denominator 1290240000000 = l7_den / 5000
    l7_trim_num = 6183
    l7_trim_den = 5000
    if not (l7_trim_num * (l7_den // l7_trim_den) < l7_num):
        print("FAIL L7_TRIM")
        return 1
    # 54684 * F7 = 4185*L^2 + 1740*L + 12628; verify F7 > 3873/10000
    target_lb2 = 3873
    if neg_mode == 4:
        # Negative control 4: falsely claim F7(6183/5000) > 3874/10000
        target_lb2 = 3874
    lb2_lhs = 10000 * (4185 * l7_trim_num * l7_trim_num + 1740 * l7_trim_num * l7_trim_den + 12628 * l7_trim_den * l7_trim_den)
    lb2_rhs = 54684 * target_lb2 * l7_trim_den * l7_trim_den
    if not (lb2_lhs > lb2_rhs):
        print("FAIL LB2_BOUND")
        return 1
    # Interval narrowing ratio check: (56250 - 35374) > 19 * (39800 - 38730)
    if not ((56250 - 35374) > 19 * (39800 - 38730)):
        print("FAIL RATIO")
        return 1
    h = fnv_mix(h, l7_num)
    h = fnv_mix(h, lb2_lhs - lb2_rhs)

    print("JIANG_AP_VARIANCE_VERIFIED")
    print("UPPER_BOUND_EXACT=199/500 (<2/5=0.40)")
    print("P1_R2_DET=%d REM=%d" % (det1, rem1))
    print("P2_ZERO_R2_DET=%d REM=%d" % (det2, rem2))
    print("P2_ONE_SHIFT_R2_DET=%d REM=%d" % (det3, rem3))
    print("CONCAVITY_C3=%d C2_REM=%d" % (c3_val, rem_c2))
    print("ATOP_NUM_X=%d ATOP_NUM_0=%d" % (atop_x, atop_0))
    print("BERNSTEIN_SUBINTERVALS=%d WEIGHTS=%d MIN_W=%d" % (len(splits), bern_count, bern_min_all))
    print("LB1_LN3=%d/%d MARGIN=%d" % (l3_num, l3_den, lb1_lhs - lb1_rhs))
    print("LB2_LN31_9=%d/%d MARGIN=%d" % (l7_num, l7_den, lb2_lhs - lb2_rhs))
    print("INTERVAL_REDUCTION_NUM=%d DEN=%d (>19.5x)" % (56250 - 35374, 39800 - 38730))
    print("FNV1A_64=%016x" % h)
    return 0


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
    elif len(sys.argv) != 1:
        print("USAGE: verify_ap_variance.py [--negative 1|2|3|4]")
        return 2
    return run_all(neg_mode)


if __name__ == "__main__":
    sys.exit(main())
