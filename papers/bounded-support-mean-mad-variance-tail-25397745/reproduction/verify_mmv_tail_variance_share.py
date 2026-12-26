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


def tail_var_open(dist, mu, delta):
    tot = Fraction(0, 1)
    for y, p in dist:
        diff = y - mu
        adiff = diff if diff >= 0 else -diff
        if adiff > delta:
            tot += p * diff * diff
    return tot


def tail_var_closed(dist, mu, delta):
    tot = Fraction(0, 1)
    for y, p in dist:
        diff = y - mu
        adiff = diff if diff >= 0 else -diff
        if adiff >= delta:
            tot += p * diff * diff
    return tot


def eval_quad_branches(y, mu, c0, a_plus, a_minus, c3):
    t = y - mu
    if t >= 0:
        return c0 + a_plus * t + c3 * t * t
    s = -t
    return c0 + a_minus * s + c3 * s * s


def check_lower_tv_cert(mu, delta, c0, a_plus, a_minus, c3, n_grid=200):
    for k in range(n_grid + 1):
        y = Fraction(k, n_grid)
        val = eval_quad_branches(y, mu, c0, a_plus, a_minus, c3)
        t = y - mu
        adiff = t if t >= 0 else -t
        target = t * t if adiff >= delta else Fraction(0, 1)
        check(val <= target, f"Lower TV cert failed at y={y}: {val} > {target}")
    for y_sp in [Fraction(0, 1), mu - delta, mu, mu + delta, Fraction(1, 1)]:
        if Fraction(0, 1) <= y_sp <= Fraction(1, 1):
            val = eval_quad_branches(y_sp, mu, c0, a_plus, a_minus, c3)
            t = y_sp - mu
            adiff = t if t >= 0 else -t
            target = t * t if adiff >= delta else Fraction(0, 1)
            check(val <= target, f"Lower TV cert failed at special y={y_sp}")


def lower_tv_bound(mu, d, v, delta):
    L = mu
    R = Fraction(1, 1) - mu
    cands = [("zero", Fraction(0, 1))]
    var_z = v - d * d
    if d > delta:
        rev_c = fdiv(delta * delta * (d - delta) * (d - delta), var_z + (d - delta) * (d - delta))
        cands.append(("rev_cantelli", rev_c))
    if delta <= L:
        cands.append(("conv_R", fdiv(R * (v - d * delta), R - delta)))
        if delta < L:
            cands.append(("conv_L", fdiv(Fraction(2, 1) * L * v - d * delta, Fraction(2, 1) * (L - delta))))
    elif delta < R:
        cands.append(("conv_asym", fdiv(R * (Fraction(2, 1) * v - d * (L + delta)), Fraction(2, 1) * (R - delta))))
    best_name, best_val = cands[0]
    for name, val in cands[1:]:
        if val > best_val:
            best_name, best_val = name, val
    return best_name, best_val


def run_all():
    # Case 1: delta < L, conv_R active: (mu, d, v, delta) = (1/3, 1/5, 1/15, 1/4)
    mu1 = Fraction(1, 3)
    d1 = Fraction(1, 5)
    v1 = Fraction(1, 15)
    delta1 = Fraction(1, 4)
    name1, lo1 = lower_tv_bound(mu1, d1, v1, delta1)
    check(name1 == "conv_R" and lo1 == Fraction(2, 75), f"Case 1 mismatch: {name1} {lo1}")
    # Certificate: c0=0, c3=R/(R-delta)=8/5, a_+=a_-=-c3*delta=-2/5
    check_lower_tv_cert(mu1, delta1, Fraction(0, 1), Fraction(-2, 5), Fraction(-2, 5), Fraction(8, 5))
    dist1 = [
        (mu1 - delta1, Fraction(2, 5)),
        (mu1, Fraction(3, 10)),
        (mu1 + delta1, Fraction(6, 25)),
        (Fraction(1, 1), Fraction(3, 50)),
    ]
    verify_moments(dist1, mu1, d1, v1)
    check(tail_var_open(dist1, mu1, delta1) == Fraction(2, 75), "Case 1 attainment failed")

    # Case 2: L < delta < R, conv_asym active: (mu, d, v, delta) = (1/4, 1/5, 3/40, 1/3)
    mu2 = Fraction(1, 4)
    d2 = Fraction(1, 5)
    v2 = Fraction(3, 40)
    delta2 = Fraction(1, 3)
    name2, lo2 = lower_tv_bound(mu2, d2, v2, delta2)
    check(name2 == "conv_asym" and lo2 == Fraction(3, 100), f"Case 2 mismatch: {name2} {lo2}")
    # Certificate: c0=0, c3=R/(R-delta)=9/5, a_+=-c3*delta=-3/5, a_-=-c3*L=-9/20
    check_lower_tv_cert(mu2, delta2, Fraction(0, 1), Fraction(-3, 5), Fraction(-9, 20), Fraction(9, 5))
    dist2 = [
        (Fraction(0, 1), Fraction(2, 5)),
        (mu2, Fraction(11, 30)),
        (mu2 + delta2, Fraction(9, 50)),
        (Fraction(1, 1), Fraction(4, 75)),
    ]
    verify_moments(dist2, mu2, d2, v2)
    check(tail_var_open(dist2, mu2, delta2) == Fraction(3, 100), "Case 2 attainment failed")

    # Case 3: delta < L, conv_L active: (mu, d, v, delta) = (3/10, 1/4, 3/25, 1/5)
    mu3 = Fraction(3, 10)
    d3 = Fraction(1, 4)
    v3 = Fraction(3, 25)
    delta3 = Fraction(1, 5)
    name3, lo3 = lower_tv_bound(mu3, d3, v3, delta3)
    check(name3 == "conv_L" and lo3 == Fraction(11, 100), f"Case 3 mismatch: {name3} {lo3}")
    # Certificate: c0=0, c3=L/(L-delta)=3, a_-=-c3*delta=-3/5, a_+=(1-c3)*R=-7/5
    check_lower_tv_cert(mu3, delta3, Fraction(0, 1), Fraction(-7, 5), Fraction(-3, 5), Fraction(3, 1))
    dist3 = [
        (Fraction(0, 1), Fraction(1, 4)),
        (mu3 - delta3, Fraction(1, 4)),
        (mu3, Fraction(9, 28)),
        (Fraction(1, 1), Fraction(5, 28)),
    ]
    verify_moments(dist3, mu3, d3, v3)
    check(tail_var_open(dist3, mu3, delta3) == Fraction(11, 100), "Case 3 attainment failed")

    # Case 4: Unimodal 27/19 separation at (mu, d, v, delta) = (1/2, 1/4, 1/12, 1/3)
    mu4 = Fraction(1, 2)
    d4 = Fraction(1, 4)
    v4 = Fraction(1, 12)
    delta4 = Fraction(1, 3)
    dist4_sup = [
        (Fraction(1, 6), Fraction(3, 8)),
        (Fraction(1, 2), Fraction(1, 4)),
        (Fraction(5, 6), Fraction(3, 8)),
    ]
    verify_moments(dist4_sup, mu4, d4, v4)
    mmv_sup4 = tail_var_closed(dist4_sup, mu4, delta4)
    check(mmv_sup4 == v4 and mmv_sup4 == Fraction(1, 12), "Case 4 MMV sup != 1/12")
    # Uniform[0, 1] tail variance: (2/3) * ((1/2)^3 - (1/3)^3) = (2/3)*(1/8 - 1/27) = 19/324
    uni_tv4 = fdiv(Fraction(2, 1), Fraction(3, 1)) * (Fraction(1, 8) - Fraction(1, 27))
    check(uni_tv4 == Fraction(19, 324), f"Uniform TV mismatch: {uni_tv4}")
    sep4 = fdiv(mmv_sup4, uni_tv4)
    check(sep4 == Fraction(27, 19), f"Separation ratio != 27/19: {sep4}")

    print("ALL_CHECKS_PASSED")
    print("CASE1_INF_2_75 CASE2_INF_3_100 CASE3_INF_11_100 CASE4_UNIMODAL_SEP_27_19")


if __name__ == "__main__":
    run_all()
