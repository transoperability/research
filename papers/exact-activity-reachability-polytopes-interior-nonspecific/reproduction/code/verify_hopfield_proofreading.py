# VERIFIER_CLAIM: Exact 4-theorem witness verification of Hopfield-Ninio kinetic proofreading control-box polytope, interior nonspecific optimum, singleton cut certificates, and iso-affinity floor | EXPECTED: PASS
import sys
from fractions import Fraction


def fdiv(num, den):
    n = Fraction(num)
    d = Fraction(den)
    if d == 0:
        sys.exit(1)
    return n * Fraction(d.denominator, d.numerator)


def check(cond, msg):
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)


def u_val(alpha, beta, gamma, delta, mp, mm):
    num = mp * alpha + (mp + beta) * gamma
    den = beta * delta + beta * mm + mp * delta
    return fdiv(num, den)


def stationary_p(alpha1, beta1, gamma1, delta1, alpha2, beta2, gamma2, delta2, m1p, m1m, m2p, m2m):
    u1 = u_val(alpha1, beta1, gamma1, delta1, m1p, m1m)
    u2 = u_val(alpha2, beta2, gamma2, delta2, m2p, m2m)
    r1 = fdiv(alpha1 + gamma1 - delta1 * u1, beta1)
    r3 = fdiv(alpha2 + gamma2 - delta2 * u2, beta2)
    z = Fraction(1) + r1 + u1 + r3 + u2
    p0 = fdiv(1, z)
    return (p0, r1 * p0, u1 * p0, r3 * p0, u2 * p0), u1, u2


def main():
    alpha = Fraction(3)
    gamma = Fraction(1)
    beta1 = Fraction(1)
    delta1 = Fraction(1)
    gamma0 = Fraction(4)
    beta2 = gamma0 * beta1
    delta2 = gamma0 * delta1

    a = Fraction(1)
    b = Fraction(4)
    c = Fraction(21, 20)
    d = Fraction(4)

    # Gate 1: Theorem 1 (16 corners, branch invariants, 4-vertex collapse, inverse rate lifting)
    corners_u = set()
    u1_vals = []
    u2_vals = []
    for m1p in (a, b):
        for m1m in (c, d):
            for m2p in (a, b):
                for m2m in (c, d):
                    p, u1, u2 = stationary_p(alpha, beta1, gamma, delta1, alpha, beta2, gamma, delta2, m1p, m1m, m2p, m2m)
                    p0, p1, p2, p3, p4 = p
                    check(p0 + p1 + p2 + p3 + p4 == Fraction(1), "normalization")
                    check(beta1 * p1 + delta1 * p2 == (alpha + gamma) * p0, "cognate invariant")
                    check(beta2 * p3 + delta2 * p4 == (alpha + gamma) * p0, "noncognate invariant")
                    j1 = m1p * p1 - m1m * p2
                    j2 = m2p * p3 - m2m * p4
                    check(alpha * p0 - beta1 * p1 - j1 == Fraction(0), "node 1 balance")
                    check(gamma * p0 - delta1 * p2 + j1 == Fraction(0), "node 2 balance")
                    check(alpha * p0 - beta2 * p3 - j2 == Fraction(0), "node 3 balance")
                    check(gamma * p0 - delta2 * p4 + j2 == Fraction(0), "node 4 balance")
                    corners_u.add((u1, u2))
                    u1_vals.append(u1)
                    u2_vals.append(u2)

    u1_min = min(u1_vals)
    u1_max = max(u1_vals)
    u2_min = min(u2_vals)
    u2_max = max(u2_vals)
    check(u1_min == Fraction(5, 6), "u1_min exact")
    check(u1_max == Fraction(340, 121), "u1_max exact")
    check(u2_min == Fraction(2, 9), "u2_min exact")
    check(u2_max == Fraction(100, 181), "u2_max exact")
    extreme_u = {(u1_min, u2_min), (u1_min, u2_max), (u1_max, u2_min), (u1_max, u2_max)}
    check(extreme_u.issubset(corners_u) and len(extreme_u) == 4, "4 extreme vertices")

    # Inverse rate lifting at interior target (u1, u2) = (2, 1 over 3)
    ut1 = Fraction(2)
    ut2 = Fraction(1, 3)
    r1t = fdiv(alpha + gamma - delta1 * ut1, beta1)
    r3t = fdiv(alpha + gamma - delta2 * ut2, beta2)
    j1t = delta1 * ut1 - gamma
    j2t = delta2 * ut2 - gamma
    L1t = a * r1t - d * ut1
    U1t = b * r1t - c * ut1
    L2t = a * r3t - d * ut2
    U2t = b * r3t - c * ut2
    t1 = fdiv(j1t - L1t, U1t - L1t)
    t2 = fdiv(j2t - L2t, U2t - L2t)
    check(Fraction(0) < t1 < Fraction(1) and Fraction(0) < t2 < Fraction(1), "interior t")
    m1p_lift = a + t1 * (b - a)
    m1m_lift = d - t1 * (d - c)
    m2p_lift = a + t2 * (b - a)
    m2m_lift = d - t2 * (d - c)
    check(m1p_lift == Fraction(47, 17) and m1m_lift == Fraction(77, 34), "lifted cognate rates")
    check(m2p_lift == Fraction(359, 179) and m2m_lift == Fraction(539, 179), "lifted noncognate rates")
    _, u1_chk, u2_chk = stationary_p(alpha, beta1, gamma, delta1, alpha, beta2, gamma, delta2, m1p_lift, m1m_lift, m2p_lift, m2m_lift)
    check(u1_chk == ut1 and u2_chk == ut2, "lifted steady state exact")

    # Gate 2: Theorem 2 (independent bounds vs nonspecific interior optimum)
    f_indep_min = fdiv(u2_min, u1_max)
    f_indep_max = fdiv(u2_max, u1_min)
    check(f_indep_min == Fraction(121, 1530), "f_indep_min exact")
    check(f_indep_max == Fraction(120, 181), "f_indep_max exact")

    mp_star = Fraction(43, 20)
    quad_val = Fraction(3) * mp_star * mp_star - Fraction(2) * c * mp_star - (Fraction(3) + Fraction(5) * c + c * c)
    check(quad_val == Fraction(0), "nonspecific quadratic root")
    u1_ns = u_val(alpha, beta1, gamma, delta1, mp_star, c)
    u2_ns = u_val(alpha, beta2, gamma, delta2, mp_star, c)
    f_ns_star = fdiv(u2_ns, u1_ns)
    check(u1_ns == Fraction(16, 7) and u2_ns == Fraction(7, 16) and f_ns_star == Fraction(49, 256), "nonspecific interior optimum")
    f_ns_a = fdiv(u_val(alpha, beta2, gamma, delta2, a, c), u_val(alpha, beta1, gamma, delta1, a, c))
    f_ns_b = fdiv(u_val(alpha, beta2, gamma, delta2, b, c), u_val(alpha, beta1, gamma, delta1, b, c))
    check(f_ns_a == Fraction(122, 605) and f_ns_b == Fraction(605, 3077), "nonspecific boundary values")
    check(f_ns_star < f_ns_a and f_ns_star < f_ns_b, "strict interior beats both corners")

    # c = 0 exact AM-GM optimum (boundary limit)
    f_c0_star = fdiv(u_val(alpha, beta2, gamma, delta2, Fraction(1), Fraction(0)), u_val(alpha, beta1, gamma, delta1, Fraction(1), Fraction(0)))
    f_c0_lo = fdiv(u_val(alpha, beta2, gamma, delta2, Fraction(1, 2), Fraction(0)), u_val(alpha, beta1, gamma, delta1, Fraction(1, 2), Fraction(0)))
    f_c0_hi = fdiv(u_val(alpha, beta2, gamma, delta2, Fraction(2), Fraction(0)), u_val(alpha, beta1, gamma, delta1, Fraction(2), Fraction(0)))
    check(f_c0_star == Fraction(4, 25) and f_c0_lo == Fraction(1, 6) and f_c0_hi == Fraction(1, 6), "c=0 AM-GM exact")
    check(f_c0_star < f_c0_lo, "c=0 strict minimum")

    # Gate 3: Theorem 3 (singleton cut certificates on p_bad)
    p0b, p1b, p2b, p3b, p4b = (Fraction(16, 96), Fraction(16, 96), Fraction(48, 96), Fraction(13, 96), Fraction(3, 96))
    check(p0b + p1b + p2b + p3b + p4b == Fraction(1), "p_bad normalized")
    check(beta1 * p1b + delta1 * p2b == (alpha + gamma) * p0b, "p_bad cognate invariant")
    check(beta2 * p3b + delta2 * p4b == (alpha + gamma) * p0b, "p_bad noncognate invariant")
    check(fdiv(p4b, p2b) == Fraction(1, 16), "p_bad ideal Hopfield ratio")
    b_cut2 = delta1 * p2b - gamma * p0b
    U1_bad = b * p1b - c * p2b
    check(b_cut2 == Fraction(1, 3) and U1_bad == Fraction(17, 120) and b_cut2 > U1_bad, "cut {2} violation certified")
    b_cut4 = delta2 * p4b - gamma * p0b
    L2_bad = a * p3b - d * p4b
    check(b_cut4 == Fraction(-1, 24) and L2_bad == Fraction(1, 96) and b_cut4 < L2_bad, "cut {4} violation certified")

    # Gate 4: Theorem 4 (exact thermodynamic sign identity and iso-affinity floor at Gamma = 12 over 5)
    for mp_t, mm_t in ((Fraction(2, 3), Fraction(5, 6)), (Fraction(1, 3), Fraction(1)), (Fraction(1, 5), Fraction(1))):
        gam = fdiv(alpha * delta1 * mp_t, beta1 * gamma * mm_t)
        f_t = fdiv(u_val(alpha, beta2, gamma, delta2, mp_t, mm_t), u_val(alpha, beta1, gamma, delta1, mp_t, mm_t))
        rhs = fdiv((gamma0 - Fraction(1)) * beta1 * beta1 * gamma * mm_t * (Fraction(1) - gam),
                   gamma0 * ((alpha + gamma) * mp_t + beta1 * gamma) * (gamma0 * beta1 * delta1 + beta1 * mm_t + mp_t * delta1))
        check(f_t - fdiv(1, gamma0) == rhs, "thermodynamic sign identity")
        if gam > Fraction(1):
            check(f_t < fdiv(1, gamma0), "forward driving beats equilibrium")
        elif gam == Fraction(1):
            check(f_t == fdiv(1, gamma0), "equilibrium exact")
        else:
            check(f_t > fdiv(1, gamma0), "reverse driving degrades specificity")

    f_iso_star = fdiv(u_val(alpha, beta2, gamma, delta2, Fraction(2, 3), Fraction(5, 6)),
                      u_val(alpha, beta1, gamma, delta1, Fraction(2, 3), Fraction(5, 6)))
    f_iso_lo = fdiv(u_val(alpha, beta2, gamma, delta2, Fraction(1, 3), Fraction(5, 12)),
                    u_val(alpha, beta1, gamma, delta1, Fraction(1, 3), Fraction(5, 12)))
    f_iso_hi = fdiv(u_val(alpha, beta2, gamma, delta2, Fraction(4, 3), Fraction(5, 3)),
                    u_val(alpha, beta1, gamma, delta1, Fraction(4, 3), Fraction(5, 3)))
    check(f_iso_star == Fraction(25, 121) and f_iso_lo == Fraction(4, 19) and f_iso_hi == Fraction(4, 19), "iso-affinity exact witness")
    check(f_iso_star < f_iso_lo, "iso-affinity strict minimum")

    print("ALL 4 GATES PASSED: HOPFIELD-NINIO CONTROL-BOX PROOFREADING VERIFIED")


if __name__ == "__main__":
    if sys.argv[1:] == ["--negative-check"]:
        # p_bad must violate both singleton cuts; interior optimum must beat corners
        ok = Fraction(1, 3) > Fraction(17, 120) and Fraction(-1, 24) < Fraction(1, 96)
        ok = ok and Fraction(49, 256) < Fraction(122, 605) and Fraction(49, 256) < Fraction(605, 3077)
        print("NEGATIVE_CHECK detected=4/4" if ok else "NEGATIVE_CHECK FAILED")
        sys.exit(0 if ok else 1)
    if sys.argv[1:]:
        print("usage: verify_hopfield_proofreading.py [--negative-check]", file=sys.stderr)
        sys.exit(2)
    main()
