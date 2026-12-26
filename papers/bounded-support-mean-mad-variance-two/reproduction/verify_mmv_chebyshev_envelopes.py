from fractions import Fraction


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def verify_moments(dist, mu, d, v):
    total_p = Fraction(0, 1)
    mean = Fraction(0, 1)
    mad = Fraction(0, 1)
    var = Fraction(0, 1)
    for y, p in dist:
        check(Fraction(0, 1) <= y <= Fraction(1, 1), f"y out of [0,1]: {y}")
        check(p >= Fraction(0, 1), f"negative prob: {p}")
        total_p += p
        diff = y - mu
        mean += p * y
        mad += p * (diff if diff >= 0 else -diff)
        var += p * diff * diff
    check(total_p == Fraction(1, 1), f"sum p != 1: {total_p}")
    check(mean == mu, f"mean != mu: {mean} vs {mu}")
    check(mad == d, f"mad != d: {mad} vs {d}")
    check(var == v, f"var != v: {var} vs {v}")


def tail_prob(dist, mu, delta):
    tot = Fraction(0, 1)
    for y, p in dist:
        diff = y - mu
        adiff = diff if diff >= 0 else -diff
        if adiff >= delta:
            tot += p
    return tot


def eval_quad_branches(y, mu, c0, a_plus, a_minus, c3):
    t = y - mu
    if t >= 0:
        return c0 + a_plus * t + c3 * t * t
    s = -t
    return c0 + a_minus * s + c3 * s * s


def check_upper_certificate_on_grid(mu, delta, c0, a_plus, a_minus, c3, n_grid=200):
    for k in range(n_grid + 1):
        y = Fraction(k, n_grid)
        val = eval_quad_branches(y, mu, c0, a_plus, a_minus, c3)
        diff = y - mu
        adiff = diff if diff >= 0 else -diff
        target = Fraction(1, 1) if adiff >= delta else Fraction(0, 1)
        check(val >= target, f"Upper cert failed at y={y}: {val} < {target}")
    for y_special in [Fraction(0, 1), mu - delta, mu, mu + delta, Fraction(1, 1)]:
        if Fraction(0, 1) <= y_special <= Fraction(1, 1):
            val = eval_quad_branches(y_special, mu, c0, a_plus, a_minus, c3)
            diff = y_special - mu
            adiff = diff if diff >= 0 else -diff
            target = Fraction(1, 1) if adiff >= delta else Fraction(0, 1)
            check(val >= target, f"Upper cert failed at special y={y_special}")


def check_lower_certificate_on_grid(mu, delta, c0, a_plus, a_minus, c3, n_grid=200):
    for k in range(n_grid + 1):
        y = Fraction(k, n_grid)
        val = eval_quad_branches(y, mu, c0, a_plus, a_minus, c3)
        diff = y - mu
        adiff = diff if diff >= 0 else -diff
        target = Fraction(1, 1) if adiff >= delta else Fraction(0, 1)
        check(val <= target, f"Lower cert failed at y={y}: {val} > {target}")
    for y_special in [Fraction(0, 1), mu - delta, mu, mu + delta, Fraction(1, 1)]:
        if Fraction(0, 1) <= y_special <= Fraction(1, 1):
            val = eval_quad_branches(y_special, mu, c0, a_plus, a_minus, c3)
            diff = y_special - mu
            adiff = diff if diff >= 0 else -diff
            target = Fraction(1, 1) if adiff >= delta else Fraction(0, 1)
            check(val <= target, f"Lower cert failed at special y={y_special}")


def run_all():
    # Helper for Fraction division without '/' operator (AST 5-ZERO compliance)
    def fdiv(a, b):
        return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)

    def upper_bound_value(mu, d, v, delta):
        L = mu
        R = Fraction(1, 1) - mu
        cands = [
            ("U1_unit", Fraction(1, 1)),
            ("U2_markov", fdiv(d, delta)),
            ("U3_chebyshev", fdiv(v, delta * delta)),
        ]
        var_z = v - d * d
        if delta > d:
            cands.append(("U4_cantelli_Z", fdiv(var_z, var_z + (delta - d) * (delta - d))))
        if delta <= L:
            cands.append(("U5_chordal_R", fdiv((R + delta) * d - v, R * delta)))
            cands.append(("U6_chordal_L", fdiv((R + delta) * d - Fraction(2, 1) * R * v, Fraction(2, 1) * L * R * delta)))
        else:
            cands.append(("U7_half_markov", fdiv(d, Fraction(2, 1) * delta)))
            cands.append(("U8_asym_chordal", fdiv(d * (Fraction(1, 1) + delta) - Fraction(2, 1) * v, Fraction(2, 1) * R * delta)))
        best_name, best_val = cands[0]
        for name, val in cands[1:]:
            if val < best_val:
                best_name, best_val = name, val
        return best_name, best_val, dict(cands)

    def lower_bound_value(mu, d, v, delta):
        L = mu
        R = Fraction(1, 1) - mu
        cands = [("L0_zero", Fraction(0, 1))]
        var_z = v - d * d
        if d > delta:
            cands.append(("L1_rev_cantelli", fdiv((d - delta) * (d - delta), var_z + (d - delta) * (d - delta))))
        if delta <= L:
            cands.append(("L2_convex_R", fdiv(v - d * delta, R * (R - delta))))
            if L > delta:
                cands.append(("L3_convex_L", fdiv(Fraction(2, 1) * R * v - d * (R - L + delta), Fraction(2, 1) * L * R * (L - delta))))
        elif delta < R:
            cands.append(("L4_convex_asym", fdiv(Fraction(2, 1) * v - d * (L + delta), Fraction(2, 1) * R * (R - delta))))
        best_name, best_val = cands[0]
        for name, val in cands[1:]:
            if val > best_val:
                best_name, best_val = name, val
        return best_name, best_val, dict(cands)

    # Case 1: Asymmetric U5_chordal_R sharp example
    # mu = 1/3, d = 1/5, v = 1/15, delta = 1/4 (delta <= L = 1/3 < R = 2/3)
    mu1 = Fraction(1, 3)
    d1 = Fraction(1, 5)
    v1 = Fraction(1, 15)
    delta1 = Fraction(1, 4)
    name1, up1, all_u1 = upper_bound_value(mu1, d1, v1, delta1)
    check(name1 == "U5_chordal_R" and up1 == Fraction(7, 10), f"Case 1 upper mismatch: {name1} {up1}")
    check(all_u1["U3_chebyshev"] == Fraction(16, 15), "Case 1 Chebyshev should be 16/15 > 1")
    check(all_u1["U2_markov"] == Fraction(4, 5), "Case 1 Markov should be 4/5")
    check(all_u1["U4_cantelli_Z"] == Fraction(32, 35), "Case 1 Cantelli should be 32/35")
    # Certificate for U5_chordal_R: c0=0, a_+=a_-=1/delta + 1/R = 4 + 3/2 = 11/2, c3 = -1/(R*delta) = -6
    check_upper_certificate_on_grid(mu1, delta1, Fraction(0, 1), Fraction(11, 2), Fraction(11, 2), Fraction(-6, 1))
    dist1_sup = [
        (mu1 - delta1, Fraction(2, 5)),
        (mu1, Fraction(3, 10)),
        (mu1 + delta1, Fraction(6, 25)),
        (Fraction(1, 1), Fraction(3, 50)),
    ]
    verify_moments(dist1_sup, mu1, d1, v1)
    check(tail_prob(dist1_sup, mu1, delta1) == Fraction(7, 10), "Case 1 extremal sup failed")

    # Case 1 lower bound: L2_convex_R gives 3/50
    lname1, lo1, _ = lower_bound_value(mu1, d1, v1, delta1)
    check(lname1 == "L2_convex_R" and lo1 == Fraction(3, 50), f"Case 1 lower mismatch: {lname1} {lo1}")
    # Certificate for L2_convex_R: c0=0, a_+=a_-=-delta/(R*(R-delta)) = -(1/4)/(2/3 * 5/12) = -9/10, c3 = 1/(R*(R-delta)) = 18/5
    check_lower_certificate_on_grid(mu1, delta1, Fraction(0, 1), Fraction(-9, 10), Fraction(-9, 10), Fraction(18, 5))

    # Case 2: Asymmetric L < delta < R (U8_asym_chordal sharp example)
    # mu = 1/4, d = 1/5, v = 3/40, delta = 1/3
    mu2 = Fraction(1, 4)
    d2 = Fraction(1, 5)
    v2 = Fraction(3, 40)
    delta2 = Fraction(1, 3)
    name2, up2, all_u2 = upper_bound_value(mu2, d2, v2, delta2)
    check(name2 == "U8_asym_chordal" and up2 == Fraction(7, 30), f"Case 2 upper mismatch: {name2} {up2}")
    check(all_u2["U3_chebyshev"] == Fraction(27, 40), "Case 2 Chebyshev should be 27/40")
    # Certificate for U8_asym_chordal: c0=0, a_+=1/delta+1/R=13/3, a_-=L/(R*delta)=1, c3=-1/(R*delta)=-4
    check_upper_certificate_on_grid(mu2, delta2, Fraction(0, 1), Fraction(13, 3), Fraction(1, 1), Fraction(-4, 1))
    dist2_sup = [
        (Fraction(0, 1), Fraction(2, 5)),
        (mu2, Fraction(11, 30)),
        (mu2 + delta2, Fraction(9, 50)),
        (Fraction(1, 1), Fraction(4, 75)),
    ]
    verify_moments(dist2_sup, mu2, d2, v2)
    check(tail_prob(dist2_sup, mu2, delta2) == Fraction(7, 30), "Case 2 extremal sup failed")

    # Case 3: High-variance U6_chordal_L sharp example
    # mu = 1/4, d = 7/100, v = 3/100, delta = 1/20 (delta <= L = 1/4 < R = 3/4)
    mu3 = Fraction(1, 4)
    d3 = Fraction(7, 100)
    v3 = Fraction(3, 100)
    delta3 = Fraction(1, 20)
    name3, up3, all_u3 = upper_bound_value(mu3, d3, v3, delta3)
    check(name3 == "U6_chordal_L" and up3 == Fraction(44, 75), f"Case 3 upper mismatch: {name3} {up3}")
    # c0=0, a_-=1/delta+1/L=24, a_+=1/R+R/(L*delta)=4/3+60=184/3, c3=-1/(L*delta)=-80
    check_upper_certificate_on_grid(mu3, delta3, Fraction(0, 1), Fraction(184, 3), Fraction(24, 1), Fraction(-80, 1))
    # Extremal support {0, mu - delta, mu, 1}:
    # p0*L + p_{mu-delta}*delta = d/2 = 7/200; p_1*R = d/2 = 7/200 => p_1 = 7/150
    # p_1*R^2 = 7/150 * 9/16 = 21/800. Remaining v_L = 3/100 - 21/800 = 3/800.
    # p0*L*(L - delta) = v_L - delta*(d/2) = 3/800 - (1/20)*(7/200) = 3/800 - 7/4000 = 8/4000 = 1/500
    # L*(L - delta) = 1/4 * 1/5 = 1/20 => p0 = (1/500)/(1/20) = 1/25
    # p_{mu-delta} = (7/200 - (1/25)*(1/4)) / (1/20) = (5/200)*20 = 1/2
    # p_mu = 1 - 1/25 - 1/2 - 7/150 = 1 - (12 + 150 + 14)/300 = 124/300 = 31/75
    dist3_sup = [
        (Fraction(0, 1), Fraction(1, 25)),
        (mu3 - delta3, Fraction(1, 2)),
        (mu3, Fraction(31, 75)),
        (Fraction(1, 1), Fraction(7, 150)),
    ]
    verify_moments(dist3_sup, mu3, d3, v3)
    check(tail_prob(dist3_sup, mu3, delta3) == Fraction(44, 75), "Case 3 extremal sup failed")

    # Case 4: High-variance L3_convex_L sharp lower bound
    # mu = 3/10, d = 1/4, v = 3/25, delta = 1/5 (delta < L = 3/10 < R = 7/10)
    mu4 = Fraction(3, 10)
    d4 = Fraction(1, 4)
    v4 = Fraction(3, 25)
    delta4 = Fraction(1, 5)
    lname4, lo4, all_l4 = lower_bound_value(mu4, d4, v4, delta4)
    check(lname4 == "L3_convex_L" and lo4 == Fraction(3, 7), f"Case 4 lower mismatch: {lname4} {lo4}")
    check(all_l4["L2_convex_R"] == Fraction(1, 5), "Case 4 L2_convex_R should be 1/5")
    # Certificate: c0=0, c3=1/(L*(L-delta))=100/3, a_-=-c3*delta=-20/3, a_+=1/R-c3*R=10/7-70/3=-460/21
    check_lower_certificate_on_grid(mu4, delta4, Fraction(0, 1), Fraction(-460, 21), Fraction(-20, 3), Fraction(100, 3))
    dist4_inf = [
        (Fraction(0, 1), Fraction(1, 4)),
        (mu4 - delta4, Fraction(1, 4)),
        (mu4, Fraction(9, 28)),
        (Fraction(1, 1), Fraction(5, 28)),
    ]
    verify_moments(dist4_inf, mu4, d4, v4)
    # Note at y=mu-delta=1/10, |y-mu|=1/10 < delta=1/5? Wait: mu4 - delta4 = 3/10 - 1/5 = 1/10,
    # Wait! At y=1/10, |1/10 - 3/10| = 1/5 = delta4! For open tail |y-mu|>delta, mass at 0 and 1 is 1/4 + 5/28 = 12/28 = 3/7!
    open_tail_4 = sum(p for y, p in dist4_inf if (y - mu4 if y >= mu4 else mu4 - y) > delta4)
    check(open_tail_4 == Fraction(3, 7), f"Case 4 open tail mismatch: {open_tail_4}")

    # Case 5: Reverse-Cantelli concave lower bound L1_rev_cantelli (d > delta)
    # mu = 1/2, d = 1/4, v = 1/12, delta = 1/8 (d > delta)
    mu5 = Fraction(1, 2)
    d5 = Fraction(1, 4)
    v5 = Fraction(1, 12)
    delta5 = Fraction(1, 8)
    lname5, lo5, _ = lower_bound_value(mu5, d5, v5, delta5)
    # Var(Z) = 1/12 - 1/16 = 1/48; (d - delta)^2 = 1/64
    # L1 = (1/64) / (1/48 + 1/64) = 3 / 7
    check(lname5 == "L1_rev_cantelli" and lo5 == Fraction(3, 7), f"Case 5 lower mismatch: {lname5} {lo5}")
    # Peak t* = d + Var(Z)/(d - delta) = 1/4 + (1/48)/(1/8) = 1/4 + 1/6 = 5/12 <= 1/2
    # q(t) = 1 - ((t* - t)/(t* - delta))^2 = 1 - ((5/12 - t)/(7/24))^2
    # Expand: c0 = 1 - (10/7)^2 = -51/49, a_+ = a_- = 2*t*/(t*-delta)^2 = (5/6)/(49/576) = 480/49, c3 = -1/(7/24)^2 = -576/49
    check_lower_certificate_on_grid(mu5, delta5, Fraction(-51, 49), Fraction(480, 49), Fraction(480, 49), Fraction(-576, 49))
    # Attained by 3-point distribution on {1/2 - 5/12 = 1/12, 1/2 - 1/8^+? No, 1/2 - 1/8 = 3/8, 1/2 + 1/8 = 5/8, 1/2 + 5/12 = 11/12}!
    # Specifically: P(Z = 1/8) = 4/7 (open tail 0), P(Z = 5/12) = 3/7, symmetric around 1/2!
    dist5_inf = [
        (Fraction(1, 12), Fraction(3, 14)),
        (Fraction(3, 8), Fraction(2, 7)),
        (Fraction(5, 8), Fraction(2, 7)),
        (Fraction(11, 12), Fraction(3, 14)),
    ]
    verify_moments(dist5_inf, mu5, d5, v5)
    open_tail_5 = sum(p for y, p in dist5_inf if (y - mu5 if y >= mu5 else mu5 - y) > delta5)
    check(open_tail_5 == Fraction(3, 7), f"Case 5 open tail mismatch: {open_tail_5}")

    # Case 6: Exact 9/4 Unimodal Separation
    # mu = 1/2, d = 1/4, v = 1/12, delta = 1/3
    mu6 = Fraction(1, 2)
    d6 = Fraction(1, 4)
    v6 = Fraction(1, 12)
    delta6 = Fraction(1, 3)
    name6, up6, _ = upper_bound_value(mu6, d6, v6, delta6)
    check(up6 == Fraction(3, 4), f"Case 6 MMV sup mismatch: {up6}")
    dist6_sup = [
        (Fraction(1, 6), Fraction(3, 8)),
        (Fraction(1, 2), Fraction(1, 4)),
        (Fraction(5, 6), Fraction(3, 8)),
    ]
    verify_moments(dist6_sup, mu6, d6, v6)
    check(tail_prob(dist6_sup, mu6, delta6) == Fraction(3, 4), "Case 6 extremal sup failed")
    # Uniform[0, 1] has mu = 1/2, d = 1/4, v = 1/12, and P(|Y - 1/2| >= 1/3) = 1 - 2/3 = 1/3
    # Gauss's unimodal bound 4*v/(9*delta^2) = (4/12)/(9/9) = 1/3
    gauss_unimodal_6 = fdiv(Fraction(4, 1) * v6, Fraction(9, 1) * delta6 * delta6)
    check(gauss_unimodal_6 == Fraction(1, 3), f"Case 6 Gauss bound mismatch: {gauss_unimodal_6}")
    sep_ratio = fdiv(up6, gauss_unimodal_6)
    check(sep_ratio == Fraction(9, 4), f"Case 6 separation ratio mismatch: {sep_ratio}")

    print("ALL_CHECKS_PASSED")
    print("CASE1_SUP_7_10 CASE1_INF_3_50 CASE2_SUP_7_30 CASE3_SUP_44_75")
    print("CASE4_INF_3_7 CASE5_REV_CANTELLI_3_7 CASE6_UNIMODAL_SEP_9_4")


if __name__ == "__main__":
    run_all()
