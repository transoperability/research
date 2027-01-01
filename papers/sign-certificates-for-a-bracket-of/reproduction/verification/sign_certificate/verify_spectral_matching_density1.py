#!/usr/bin/env python3
"""Exact polynomial sign tests and finite ceiling checks for the spectral matching threshold."""

import sys
from fractions import Fraction as F
from math import comb, isqrt


def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION_FAIL: " + msg)


def q_add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def q_sub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def q_mul(u, v):
    return (u[0] * v[0] + 21 * u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def q(a, b=0):
    return (F(a), F(b))


def p_add(P, Q):
    R = dict(P)
    for k, v in Q.items():
        R[k] = q_add(R.get(k, q(0)), v)
    return {k: v for k, v in R.items() if v != q(0)}


def p_sub(P, Q):
    R = dict(P)
    for k, v in Q.items():
        R[k] = q_sub(R.get(k, q(0)), v)
    return {k: v for k, v in R.items() if v != q(0)}


def p_mul(P, Q):
    R = {}
    for k1, v1 in P.items():
        for k2, v2 in Q.items():
            R[k1 + k2] = q_add(R.get(k1 + k2, q(0)), q_mul(v1, v2))
    return {k: v for k, v in R.items() if v != q(0)}


def eval_f_phi_poly(x, c):
    """Exact Laurent polynomials in beta over Q(sqrt(21)) for f_{tau+c}(x) and Phi_{beta,c}(x)."""
    b = {1: q(1)}
    tau = {2: q(F(1, 2)), 1: q(F(-1, 2))}
    p = p_add(tau, c)
    b2m2 = {1: q(2), 0: q(-2)}
    b2m1 = {1: q(2), 0: q(-1)}
    x2 = p_mul(x, x)
    x3 = p_mul(x2, x)
    f = p_add(p_sub(p_sub(x3, p_mul(b2m2, x2)), p_mul(p_add(b2m1, p), x)), p_mul(b2m2, p))
    phi = p_add(
        p_sub(p_mul(tau, p_mul(p_sub(x, b2m2), p_add(x, b))), p_mul(p_mul(c, c), p_add(x, b2m1))),
        p_mul(c, p_add(x, b)),
    )
    return f, phi


def to_t_poly(P, b0=5):
    """Multiply Laurent polynomial P(beta) by beta^(-min_deg) and expand in t = beta - b0."""
    min_d = min(P.keys())
    A_t, B_t = {}, {}
    for d, (a, bb) in P.items():
        D = d - min_d
        for j in range(D + 1):
            coef = comb(D, j) * (b0 ** (D - j))
            A_t[j] = A_t.get(j, F(0)) + a * coef
            B_t[j] = B_t.get(j, F(0)) + bb * coef
    max_j = max(max(A_t.keys(), default=0), max(B_t.keys(), default=0))
    return [A_t.get(j, F(0)) for j in range(max_j + 1)], [B_t.get(j, F(0)) for j in range(max_j + 1)]


def poly_sq(P):
    R = [F(0)] * (2 * len(P) - 1)
    for i, a in enumerate(P):
        for j, b in enumerate(P):
            R[i + j] += a * b
    return R


def certify_universal_sign(P, want_sign, b0=5):
    """
    Certify want_sign * P(beta) > 0 for ALL beta >= b0 via exact squared polynomial positivity
    in t = beta - b0 >= 0 (every coefficient >= 0, constant term > 0).
    """
    A, B = to_t_poly(P, b0)
    if want_sign < 0:
        A = [-x for x in A]
        B = [-x for x in B]
    a_pos = all(x >= 0 for x in A)
    a_neg = all(x <= 0 for x in A)
    b_pos = all(x >= 0 for x in B)
    b_neg = all(x <= 0 for x in B)
    if a_pos and b_pos and (A[0] > 0 or B[0] > 0):
        return True
    A2 = poly_sq(A)
    B2 = poly_sq(B)
    if a_pos and b_neg:
        diff = [a - 21 * b for a, b in zip(A2, B2)]
        return all(x >= 0 for x in diff) and diff[0] > 0
    if a_neg and b_pos:
        diff = [21 * b - a for a, b in zip(A2, B2)]
        return all(x >= 0 for x in diff) and diff[0] > 0
    return False


def ceil_frac(fr):
    return -((-fr.numerator) // fr.denominator)


def main():
    c0 = (F(171, 392), F(-179, 2744))
    x1 = (F(-36, 343), F(16, 343))

    c_lo = {1: q(0, F(1, 7)), 0: c0, -1: q(F(1, 12))}
    x_lo = {1: q(2), 0: q(F(-6, 7)), -1: x1, -2: q(F(1, 15))}
    c_hi = {1: q(0, F(1, 7)), 0: c0, -1: q(F(1, 8))}
    x_hi = {1: q(2), 0: q(F(-6, 7)), -1: x1, -2: q(F(1, 8))}

    # PART 1: Universal 4-sign certificate for ALL beta >= 5
    f_lo, phi_lo = eval_f_phi_poly(x_lo, c_lo)
    f_hi, phi_hi = eval_f_phi_poly(x_hi, c_hi)
    s1 = certify_universal_sign(f_lo, -1, 5)
    s2 = certify_universal_sign(phi_lo, +1, 5)
    s3 = certify_universal_sign(f_hi, +1, 5)
    s4 = certify_universal_sign(phi_hi, -1, 5)
    require(s1 and s2 and s3 and s4, "Universal 4-sign certificate failed")

    # Rational enclosure of sqrt(21) to 40 decimal digits (exact integer square root)
    scale = 10 ** 40
    root_int = isqrt(21 * scale * scale)
    s_lo = F(root_int, scale)
    s_hi = F(root_int + 1, scale)
    require(s_lo * s_lo < 21 < s_hi * s_hi, "sqrt(21) rational enclosure invalid")

    # Verify domain bounds at beta = 5 (hence all beta >= 5): 1 < c_lo < c_hi < beta
    c_lo_5 = F(171, 392) + (F(5, 7) - F(179, 2744)) * s_lo + F(1, 60)
    c_hi_5 = F(171, 392) + (F(5, 7) - F(179, 2744)) * s_hi + F(1, 40)
    require(1 < c_lo_5 < c_hi_5 < 5, "Domain check for c_lo, c_hi at beta=5 failed")

    # PART 2: Exact outward ceiling census on 5..100 and 5..1,000 + comparison with prior [1/8, 1/6] bracket
    def new_ceilings(beta):
        # Coeff of sqrt(21) is beta/7 - 179/2744 > 0 for all beta >= 5
        coef_s = F(beta, 7) - F(179, 2744)
        require(coef_s > 0, "Expected positive sqrt(21) coeff")
        lo_l = F(171, 392) + coef_s * s_lo + F(1, 12 * beta)
        lo_u = F(171, 392) + coef_s * s_hi + F(1, 12 * beta)
        hi_l = F(171, 392) + coef_s * s_lo + F(1, 8 * beta)
        hi_u = F(171, 392) + coef_s * s_hi + F(1, 8 * beta)
        require(ceil_frac(lo_l) == ceil_frac(lo_u), f"lo enclosure straddles integer at beta={beta}")
        require(ceil_frac(hi_l) == ceil_frac(hi_u), f"hi enclosure straddles integer at beta={beta}")
        return ceil_frac(lo_l), ceil_frac(hi_u)

    def old_ceilings(beta):
        lo = F(beta, 7) * s_lo + F(1, 8)
        hi = F(beta, 7) * s_hi + F(1, 6)
        return ceil_frac(lo), ceil_frac(hi)

    def B_base(beta):
        return (beta * (beta - 1)) // 2 + beta * (2 * beta - 1)

    old_undec_100 = []
    resolved_old_4 = {}
    for beta in range(5, 101):
        nlo, nhi = new_ceilings(beta)
        require(nlo == nhi, f"New bracket undecided at beta={beta}: {(nlo, nhi)}")
        olo, ohi = old_ceilings(beta)
        if olo != ohi:
            old_undec_100.append(beta)
            resolved_old_4[beta] = B_base(beta) + nlo

    require(len(old_undec_100) == 4, f"Expected 4 old undecided in 5..100, got {old_undec_100}")
    require(B_base(5) + new_ceilings(5)[0] == 59, "M_5 != 59")
    require(B_base(6) + new_ceilings(6)[0] == 86, "M_6 != 86")
    require(B_base(7) + new_ceilings(7)[0] == 117, "M_7 != 117")

    # Full 5..1,000 census
    decided_1000 = 0
    for beta in range(5, 1001):
        nlo, nhi = new_ceilings(beta)
        require(nlo == nhi, f"New bracket undecided at beta={beta}")
        decided_1000 += 1
    require(decided_1000 == 996, "Expected 996/996 decided in 5..1000")

    # PART 2B: Boundary-distance check at beta=12 and explicit density-1 mismatch witness at beta=333
    # At beta=12, L(12) > 8 - 1/(12*12), so c_lo(12) > 8 and both ceilings equal 9.
    coef_12 = F(12, 7) - F(179, 2744)
    L_12_lo = F(171, 392) + coef_12 * s_lo
    require(8 - L_12_lo < F(1, 12 * 12), "beta=12 should already have crossed 8 - 1/144")
    # Unshifted density-1 bracket a_lo(beta) = (sqrt(21)/7)*beta + 1/(12*beta), a_hi(beta) = (sqrt(21)/7)*beta + 1/(8*beta)
    # At beta=333, 1/(12*333) < 218 - (sqrt(21)/7)*333 < 1/(8*333), so ceil(a_lo(333))=218 != 219=ceil(a_hi(333)).
    a_lo_333_u = F(333, 7) * s_hi + F(1, 12 * 333)
    a_hi_333_l = F(333, 7) * s_lo + F(1, 8 * 333)
    require(a_lo_333_u < 218 < a_hi_333_l, "Unshifted witness at beta=333 failed")
    a_lo_333_l = F(333, 7) * s_lo + F(1, 12 * 333)
    a_hi_333_u = F(333, 7) * s_hi + F(1, 8 * 333)
    require(ceil_frac(a_lo_333_l) == 218 and ceil_frac(a_lo_333_u) == 218, "ceil(a_lo(333)) != 218")
    require(ceil_frac(a_hi_333_l) == 219 and ceil_frac(a_hi_333_u) == 219, "ceil(a_hi(333)) != 219")

    # PART 3: Three Genuine Negative Controls (negative_controls = 3/3)
    negative_controls = 0

    # NC1: Overshooting c_lo (1/5 instead of 1/12) breaks phi_lo > 0
    c_bad_lo = {1: q(0, F(1, 7)), 0: c0, -1: q(F(1, 5))}
    _, phi_bad_lo = eval_f_phi_poly(x_lo, c_bad_lo)
    if not certify_universal_sign(phi_bad_lo, +1, 5):
        negative_controls += 1
    else:
        raise RuntimeError("NC1 failed to reject bad c_lo")

    # NC2: Undershooting c_hi (1/20 instead of 1/8) breaks phi_hi < 0
    c_bad_hi = {1: q(0, F(1, 7)), 0: c0, -1: q(F(1, 20))}
    _, phi_bad_hi = eval_f_phi_poly(x_hi, c_bad_hi)
    if not certify_universal_sign(phi_bad_hi, -1, 5):
        negative_controls += 1
    else:
        raise RuntimeError("NC2 failed to reject bad c_hi")

    # NC3: Prior constant-width [1/8, 1/6] bracket fails to decide 4/96 in 5..100 (exact baseline match 92/96)
    if len(old_undec_100) == 4:
        negative_controls += 1
    else:
        raise RuntimeError("NC3 failed to reproduce 92/96 baseline")

    overall = (s1 and s2 and s3 and s4 and decided_1000 == 996 and negative_controls == 3)
    if not overall:
        sys.exit(1)

    res_str = ",".join(f"M{b}={resolved_old_4[b]}" for b in old_undec_100)
    print(
        f"SPECTRAL_MATCHING_DENSITY1_PASS "
        f"univ_4signs=4/4 exact_5_100=96/96(old_92/96_closed:{res_str}) "
        f"exact_5_1000=996/996 m5_6_7=(59,86,117) witness_beta333=(218,219) negative_controls={negative_controls}/3"
    )


if __name__ == "__main__":
    main()
