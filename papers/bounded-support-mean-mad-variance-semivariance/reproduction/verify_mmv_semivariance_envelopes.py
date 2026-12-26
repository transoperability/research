from fractions import Fraction


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def fdiv(a, b):
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def verify_moments(dist, mu, d, v):
    total_p = Fraction(0, 1)
    mean = Fraction(0, 1)
    mad = Fraction(0, 1)
    var = Fraction(0, 1)
    sv_plus = Fraction(0, 1)
    sv_minus = Fraction(0, 1)
    for y, p in dist:
        check(Fraction(0, 1) <= y <= Fraction(1, 1), f"y out of [0,1]: {y}")
        check(p >= Fraction(0, 1), f"negative prob: {p}")
        total_p += p
        diff = y - mu
        mean += p * y
        if diff >= 0:
            mad += p * diff
            sv_plus += p * diff * diff
        else:
            mad += p * (-diff)
            sv_minus += p * diff * diff
        var += p * diff * diff
    check(total_p == Fraction(1, 1), f"sum p != 1: {total_p}")
    check(mean == mu, f"mean != mu: {mean} vs {mu}")
    check(mad == d, f"mad != d: {mad} vs {d}")
    check(var == v, f"var != v: {var} vs {v}")
    asym = sv_plus - sv_minus
    check(asym * asym <= v * (v - d * d), "Universal asymmetry bound violated")
    check(v - fdiv(mu * d, Fraction(2, 1)) <= sv_plus <= fdiv((Fraction(1, 1) - mu) * d, Fraction(2, 1)),
          "Support clipping bound violated")
    return sv_plus, sv_minus


def eval_quad_branches(y, mu, c0, a_plus, a_minus, c3):
    t = y - mu
    if t >= 0:
        return c0 + a_plus * t + c3 * t * t
    s = -t
    return c0 + a_minus * s + c3 * s * s


def check_upper_sv_cert(mu, c0, a_plus, a_minus, c3, n_grid=200):
    for k in range(n_grid + 1):
        y = Fraction(k, n_grid)
        val = eval_quad_branches(y, mu, c0, a_plus, a_minus, c3)
        t = y - mu
        target = t * t if t >= 0 else Fraction(0, 1)
        check(val >= target, f"Upper cert failed at y={y}: {val} < {target}")


def check_lower_sv_cert(mu, c0, a_plus, a_minus, c3, n_grid=200):
    for k in range(n_grid + 1):
        y = Fraction(k, n_grid)
        val = eval_quad_branches(y, mu, c0, a_plus, a_minus, c3)
        t = y - mu
        target = t * t if t >= 0 else Fraction(0, 1)
        check(val <= target, f"Lower cert failed at y={y}: {val} > {target}")


def run_all():
    # Case 1: Benchmark (mu, d, v) = (1/2, 1/4, 1/12) where 1 - d^2/v = 1 - 3/4 = 1/4 = (1/2)^2
    mu1 = Fraction(1, 2)
    d1 = Fraction(1, 4)
    v1 = Fraction(1, 12)
    r1 = Fraction(1, 2)  # sqrt(1 - d^2/v)
    sup1 = fdiv(v1 * (Fraction(1, 1) + r1), Fraction(2, 1))
    inf1 = fdiv(v1 * (Fraction(1, 1) - r1), Fraction(2, 1))
    check(sup1 == Fraction(1, 16) and inf1 == Fraction(1, 48), "Case 1 bounds mismatch")
    # Dual upper certificate:
    # c3 = (1 + 1/r1)/2 = 3/2; 1 - c3 = -1/2; c3 - 1 = 1/2.
    # For Q_+(t) - t^2 = c0 + a_+ t + (c3 - 1) t^2 >= 0 tangent at t_+ = 1/2:
    # Wait: t_+ = 2*sup1 / d1 = (1/8)/(1/4) = 1/2, s_- = 2*inf1 / d1 = (1/24)/(1/4) = 1/6.
    # Q_+(t) - t^2 = (1/2)*(t - 1/2)^2 => c0 = 1/8, a_+ = -1/2, c3 - 1 = 1/2 (c3 = 3/2).
    # Q_-(s) = (3/2)*(s - 1/6)^2 => c0 = (3/2)*(1/36) = 1/24? Wait: c0 must match!
    # Let's check exact c0, a_+, a_-, c3:
    # At s_- = 1/6, t_+ = 1/2: p_- = s_? No, p_- = d1/(2*s_-)... wait: 1/6 + 1/2 = 2/3, p_- = 3/4, p_+ = 1/4.
    # c0 + a_+ t_+ + (c3 - 1) t_+^2 = 0, a_+ + 2(c3 - 1) t_+ = 0 => c0 = (c3 - 1) t_+^2 = c3 s_-^2!
    # So (c3 - 1)/c3 = (s_- / t_+)^2 = (1/3)^2 = 1/9 => 1 - 1/c3 = 1/9 => c3 = 9/8!!
    # Check: c0 = (9/8)*(1/36) = 1/32, a_+ = -2*(1/8)*(1/2) = -1/8, a_- = -2*(9/8)*(1/6) = -3/8, c3 = 9/8!
    # Expectation: 1/32 + (1/8)*(-1/8 - 3/8) + (9/8)*(1/12) = 1/32 - 1/16 + 3/32 = 2/32 = 1/16!!
    check_upper_sv_cert(mu1, Fraction(1, 32), Fraction(-1, 8), Fraction(-3, 8), Fraction(9, 8))
    dist1_sup = [
        (Fraction(1, 3), Fraction(3, 4)),
        (Fraction(1, 1), Fraction(1, 4)),
    ]
    sv_p1, sv_m1 = verify_moments(dist1_sup, mu1, d1, v1)
    check(sv_p1 == Fraction(1, 16) and sv_m1 == Fraction(1, 48), "Case 1 sup attainment failed")
    check(fdiv(sv_p1, sv_m1) == Fraction(3, 1), "Case 1 ratio != 3")

    # Lower certificate for Case 1 (by reflection: c3' = 1 - 9/8 = -1/8, c0' = -1/32, a_+' = 3/8, a_-' = 1/8)
    check_lower_sv_cert(mu1, Fraction(-1, 32), Fraction(3, 8), Fraction(1, 8), Fraction(-1, 8))
    dist1_inf = [
        (Fraction(0, 1), Fraction(1, 4)),
        (Fraction(2, 3), Fraction(3, 4)),
    ]
    sv_p1i, sv_m1i = verify_moments(dist1_inf, mu1, d1, v1)
    check(sv_p1i == Fraction(1, 48) and sv_m1i == Fraction(1, 16), "Case 1 inf attainment failed")

    # Case 2: Interior 2-point asymmetric (mu, d, v) = (1/3, 1/5, 1/16)
    # 1 - d^2/v = 1 - (1/25)/(1/16) = 9/25 = (3/5)^2
    mu2 = Fraction(1, 3)
    d2 = Fraction(1, 5)
    v2 = Fraction(1, 16)
    r2 = Fraction(3, 5)
    sup2 = fdiv(v2 * (Fraction(1, 1) + r2), Fraction(2, 1))
    inf2 = fdiv(v2 * (Fraction(1, 1) - r2), Fraction(2, 1))
    check(sup2 == Fraction(1, 20) and inf2 == Fraction(1, 80), "Case 2 bounds mismatch")
    # Support clipping: R*d/2 = (2/3)*(1/10) = 1/15 > 1/20; v - L*d/2 = 1/16 - 1/30 = 7/240 > 1/80!!
    # LOOK! On Case 2, inf_unc = 1/80 < v - L*d/2 = 7/240! So LOWER bound is support-clipped at 7/240!
    clip_inf2 = v2 - fdiv(mu2 * d2, Fraction(2, 1))
    check(clip_inf2 == Fraction(7, 240) and clip_inf2 > inf2, "Case 2 lower clipping check failed")
    # Upper certificate: t_+ = 2*sup2/d2 = (1/10)/(1/5) = 1/2 <= R = 2/3; s_- = (1/40)/(1/5) = 1/8 <= L = 1/3.
    # (s_-/t_+)^2 = (1/4)^2 = 1/16 => 1 - 1/c3 = 1/16 => c3 = 16/15.
    # c0 = (16/15)*(1/64) = 1/60; a_+ = -2*(1/15)*(1/2) = -1/15; a_- = -2*(16/15)*(1/8) = -4/15.
    check_upper_sv_cert(mu2, Fraction(1, 60), Fraction(-1, 15), Fraction(-4, 15), Fraction(16, 15))
    dist2_sup = [
        (mu2 - Fraction(1, 8), Fraction(4, 5)),
        (mu2 + Fraction(1, 2), Fraction(1, 5)),
    ]
    sv_p2, _ = verify_moments(dist2_sup, mu2, d2, v2)
    check(sv_p2 == Fraction(1, 20), "Case 2 sup attainment failed")
    # Lower clipped certificate: q(y) = (y - mu)^2 - L*(mu - y)_+ => c0=0, a_+=0, a_-=-1/3, c3=1
    check_lower_sv_cert(mu2, Fraction(0, 1), Fraction(0, 1), Fraction(-1, 3), Fraction(1, 1))
    # Attained on {0, mu + t1, mu + t2} with p0 = (d/2)/L = (1/10)/(1/3) = 3/10, p_R = 7/10:
    # Right side: E[t_+] = 1/10, E[t_+^2] = 7/240 => mean on R is (1/10)/(7/10) = 1/7, second moment is (7/240)/(7/10) = 1/24.
    # Since (1/7)^2 = 1/49 < 1/24 < (2/3)*(1/7) = 2/21, 2-point on [0, 2/3] attains 7/240!
    # E.g. support {0, mu + 1/14, mu + 1/2}? Let's check exact 3-point on {0, 1/3 + t1, 1/3 + 2/3=1}:
    # p1*R*(R - t1) = ... better: put mass at 0 (3/10), mu (p_mu), and t_R!
    # Wait: if mass is at {0, mu, mu + t_R}, then p_R * t_R = 1/10, p_R * t_R^2 = 7/240 => t_R = (7/240)/(1/10) = 7/24 <= 2/3, p_R = 12/35!
    # Check total mass: 3/10 + 12/35 = (21 + 24)/70 = 45/70 = 9/14 <= 1!
    dist2_inf = [
        (Fraction(0, 1), Fraction(3, 10)),
        (mu2, Fraction(5, 14)),
        (mu2 + Fraction(7, 24), Fraction(12, 35)),
    ]
    sv_p2i, _ = verify_moments(dist2_inf, mu2, d2, v2)
    check(sv_p2i == Fraction(7, 240), "Case 2 inf attainment failed")

    # Case 3: Upper support-clipped example (mu, d, v) = (3/10, 1/4, 3/25)
    # R*d/2 = (7/10)*(1/8) = 7/80 = 0.0875.
    # Check (7/80 - v/2)^2 vs v*(v - d^2)/4:
    # 7/80 - 3/50 = (35 - 24)/400 = 11/400 => sq = 121/160000.
    # v*(v - d^2)/4 = (3/25)*(3/25 - 1/16)/4 = (3/25)*(23/400)/4 = 69/40000 = 276/160000 > 121/160000!
    # So R*d/2 = 7/80 is strictly tighter than (v + sqrt(v(v-d^2)))/2!
    mu3 = Fraction(3, 10)
    d3 = Fraction(1, 4)
    v3 = Fraction(3, 25)
    clip_sup3 = fdiv((Fraction(1, 1) - mu3) * d3, Fraction(2, 1))
    check(clip_sup3 == Fraction(7, 80), "Case 3 clip_sup mismatch")
    # Certificate: Q(y) = R*(y - mu)_+ => c0=0, a_+=7/10, a_-=0, c3=0
    check_upper_sv_cert(mu3, Fraction(0, 1), Fraction(7, 10), Fraction(0, 1), Fraction(0, 1))
    # Attained on {0, mu - s_L, mu, 1}: p_1 = (d/2)/R = (1/8)/(7/10) = 5/28;
    # On left: E[t_-] = 1/8, E[t_-^2] = 3/25 - 7/80 = (48 - 35)/400 = 13/400.
    # Put mass at {0, mu, 1}? Check t_L = (13/400)/(1/8) = 13/50 <= 3/10! p_L = (1/8)/(13/50) = 25/52!
    # Total mass: 25/52 + 5/28 = (175 + 65)/364 = 240/364 = 60/91 <= 1!
    dist3_sup = [
        (mu3 - Fraction(13, 50), Fraction(25, 52)),
        (mu3, Fraction(31, 91)),
        (Fraction(1, 1), Fraction(5, 28)),
    ]
    sv_p3, _ = verify_moments(dist3_sup, mu3, d3, v3)
    check(sv_p3 == Fraction(7, 80), "Case 3 sup attainment failed")

    # Case 4: Unimodal 3/2 separation at (1/2, 1/4, 1/12)
    # For any mode-mu unimodal law: (sv_+ - sv_-)^2 <= v * (v - 4*d^2/3) = (1/12)*(1/12 - 1/12) = 0!
    uni_rad_sq = v1 * (v1 - fdiv(Fraction(4, 1) * d1 * d1, Fraction(3, 1)))
    check(uni_rad_sq == Fraction(0, 1), "Unimodal zero asymmetry check failed")
    sv_uni = fdiv(v1, Fraction(2, 1))
    check(sv_uni == Fraction(1, 24), "Unimodal sv != 1/24")
    sep_ratio = fdiv(sv_p1, sv_uni)
    check(sep_ratio == Fraction(3, 2), f"Separation ratio != 3/2: {sep_ratio}")

    print("ALL_CHECKS_PASSED")
    print("CASE1_SUP_1_16 CASE1_INF_1_48 CASE1_RATIO_3")
    print("CASE2_SUP_1_20 CASE2_CLIP_INF_7_240")
    print("CASE3_CLIP_SUP_7_80 CASE4_UNIMODAL_SEP_3_2")


if __name__ == "__main__":
    run_all()
