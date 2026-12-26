import fractions
import math
import sys

F = fractions.Fraction


def fdiv(a, b):
    return F(a.numerator * b.denominator, a.denominator * b.numerator)


def verify_moments(dist, mu, d, v):
    total_p = F(0, 1)
    mean = F(0, 1)
    mad = F(0, 1)
    var = F(0, 1)
    cub_plus = F(0, 1)
    for y, p in dist:
        if not (F(0, 1) <= y <= F(1, 1)) or p < F(0, 1):
            return None
        total_p += p
        diff = y - mu
        mean += p * y
        if diff >= 0:
            mad += p * diff
            cub_plus += p * diff * diff * diff
        else:
            mad += p * (-diff)
        var += p * diff * diff
    if total_p != F(1, 1) or mean != mu or mad != d or var != v:
        return None
    return cub_plus


def eval_quad_branches(y, mu, c0, a_plus, a_minus, c3):
    t = y - mu
    if t >= 0:
        return c0 + a_plus * t + c3 * t * t
    s = -t
    return c0 + a_minus * s + c3 * s * s


def check_lower_cub_cert(mu, c0, a_plus, a_minus, c3, n_grid=200):
    for k in range(n_grid + 1):
        y = F(k, n_grid)
        val = eval_quad_branches(y, mu, c0, a_plus, a_minus, c3)
        t = y - mu
        target = t * t * t if t >= 0 else F(0, 1)
        if val > target:
            return False
    return True


def check_upper_cub_cert(mu, c0, a_plus, a_minus, c3, n_grid=200):
    for k in range(n_grid + 1):
        y = F(k, n_grid)
        val = eval_quad_branches(y, mu, c0, a_plus, a_minus, c3)
        t = y - mu
        target = t * t * t if t >= 0 else F(0, 1)
        if val < target:
            return False
    return True


def fmt_dec(x, digits=5):
    scale = 10 ** digits
    q, r = divmod(x.numerator * scale, x.denominator)
    if 2 * r >= x.denominator:
        q += 1
    ip, fp = divmod(q, scale)
    return f"{ip}.{fp:0{digits}d}"


def sqrt_lo(x, den=10 ** 10):
    val = (x.numerator * den * den) // x.denominator
    return F(math.isqrt(val), den)


def eval_g_witness(mu, d, v, s_val):
    r_val = F(1, 1) - mu
    p_s = F(1, 1) - fdiv(d * d, F(4, 1) * (v - s_val))
    denom = r_val * p_s - d / 2
    if denom <= 0:
        return None
    b = fdiv(r_val * d / 2 - s_val, denom)
    val = r_val * s_val - fdiv((r_val * d / 2 - s_val) ** 2, denom)
    p_left = F(1, 1) - p_s
    s_left = fdiv(F(2, 1) * (v - s_val), d)
    if r_val - b <= 0:
        return None
    p_1 = fdiv(d / 2 - b * p_s, r_val - b)
    p_b = p_s - p_1
    law = [(mu - s_left, p_left), (mu + b, p_b), (F(1, 1), p_1)]
    mom = verify_moments(law, mu, d, v)
    if mom is None or mom != val:
        return None
    return val


def run_all(negative=False):
    # Case 1: Benchmark (1/2, 1/4, 1/12)
    mu1, d1, v1 = F(1, 2), F(1, 4), F(1, 12)
    r1 = F(1, 1) - mu1
    inf1 = fdiv(F(2, 1) * F(1, 48) * F(1, 48), d1)
    # Explicit q_SV with a=s_-=1/2, b=t_R=1/6, c=-b^2/(a^2-b^2)=-1/8
    a1, b1 = F(1, 2), F(1, 6)
    c1_sv = -fdiv(b1 * b1, a1 * a1 - b1 * b1)
    q1_c0 = F(2, 1) * b1 * c1_sv * a1 * a1
    q1_ap = F(2, 1) * b1 * (F(2, 1) * (F(1, 1) - c1_sv) * b1) - b1 * b1
    q1_am = F(2, 1) * b1 * (-F(2, 1) * c1_sv * a1)
    q1_c3 = F(2, 1) * b1 * c1_sv
    q1_lo_ok = (
        (q1_c0, q1_ap, q1_am, q1_c3) == (F(-1, 96), F(7, 72), F(1, 24), F(-1, 24))
        and check_lower_cub_cert(mu1, q1_c0, q1_ap, q1_am, q1_c3)
    )
    cub1_inf = verify_moments([(F(0, 1), F(1, 4)), (F(2, 3), F(3, 4))], mu1, d1, v1)
    q1_hi_ok = check_upper_cub_cert(mu1, F(1, 64), F(-1, 16), F(-3, 16), F(9, 16))
    cub1_sup = verify_moments([(F(1, 3), F(3, 4)), (F(1, 1), F(1, 4))], mu1, d1, v1)
    thresh1 = fdiv(r1 * r1 * d1, F(2, 1) * r1 - d1)
    uni1 = F(1, 64)
    c1_ok = (
        inf1 == F(1, 288) and cub1_inf == F(1, 288) and q1_lo_ok
        and cub1_sup == F(1, 32) and q1_hi_ok and thresh1 == v1
        and fdiv(cub1_sup, uni1) == F(2, 1)
        and fdiv(uni1, cub1_inf) == F(9, 2)
        and fdiv(cub1_sup, cub1_inf) == F(9, 1)
    )
    print(f"CASE1 inf={cub1_inf} sup={cub1_sup} thresh={thresh1} q_sv_exact={q1_lo_ok} ok={c1_ok}")

    # Case 2: (1/3, 1/5, 1/15) -> clipped lower 1/90; upper R*U_SV = (5+sqrt(10))/225 < 2/45
    mu2, d2, v2 = F(1, 3), F(1, 5), F(1, 15)
    r2 = F(1, 1) - mu2
    t_r2 = fdiv(F(2, 1) * v2 - mu2 * d2, d2)
    q2_lo_ok = check_lower_cub_cert(mu2, F(0, 1), F(-1, 9), F(-2, 9), F(2, 3))
    cub2_inf = verify_moments([(F(0, 1), F(3, 10)), (mu2, F(2, 5)), (mu2 + t_r2, F(3, 10))], mu2, d2, v2)
    ub2_lin = fdiv(r2 * r2 * d2, F(2, 1))
    disc2 = v2 * (v2 - d2 * d2)
    ru2 = r2 * (v2 + sqrt_lo(disc2)) / 2
    thresh2 = fdiv(r2 * r2 * d2, F(2, 1) * r2 - d2)
    wit2 = verify_moments([(F(1, 5), F(3, 4)), (F(8, 15), F(1, 7)), (F(1, 1), F(3, 28))], mu2, d2, v2)
    c2_ok = (
        t_r2 == F(1, 3) and q2_lo_ok and cub2_inf == F(1, 90)
        and ub2_lin == F(2, 45) and v2 < thresh2 and ru2 < ub2_lin
        and wit2 == F(37, 1125) and wit2 < ru2
    )
    print(f"CASE2 inf={cub2_inf} R*U_SV={fmt_dec(ru2)} ub_lin={ub2_lin} thresh={thresh2} wit={wit2} ok={c2_ok}")

    # Case 3: (1/4, 1/5, 3/40) -> clipped lower 1/40; upper R*U_SV = 3(15+sqrt(105))/1600 < 9/160
    mu3, d3, v3 = F(1, 4), F(1, 5), F(3, 40)
    r3 = F(1, 1) - mu3
    t_r3 = fdiv(F(2, 1) * v3 - mu3 * d3, d3)
    q3_lo_ok = check_lower_cub_cert(mu3, F(0, 1), F(-1, 4), F(-1, 4), F(1, 1))
    cub3_inf = verify_moments([(F(0, 1), F(2, 5)), (mu3, F(2, 5)), (mu3 + t_r3, F(1, 5))], mu3, d3, v3)
    ub3_lin = fdiv(r3 * r3 * d3, F(2, 1))
    disc3 = v3 * (v3 - d3 * d3)
    ru3 = r3 * (v3 + sqrt_lo(disc3)) / 2
    thresh3 = fdiv(r3 * r3 * d3, F(2, 1) * r3 - d3)
    c3_ok = (
        t_r3 == F(1, 2) and q3_lo_ok and cub3_inf == F(1, 40)
        and ub3_lin == F(9, 160) and v3 < thresh3 and ru3 < ub3_lin
    )
    print(f"CASE3 inf={cub3_inf} R*U_SV={fmt_dec(ru3)} ub_lin={ub3_lin} thresh={thresh3} ok={c3_ok}")

    # Case 4: (3/10, 1/4, 3/25) -> clipped lower 1089/20000; clipped upper 49/800 (v >= thresh)
    mu4, d4, v4 = F(3, 10), F(1, 4), F(3, 25)
    r4 = F(1, 1) - mu4
    t_r4 = fdiv(F(2, 1) * v4 - mu4 * d4, d4)
    q4_lo_ok = check_lower_cub_cert(mu4, F(0, 1), -(t_r4 * t_r4), -F(2, 1) * t_r4 * mu4, F(2, 1) * t_r4)
    cub4_inf = verify_moments(
        [(F(0, 1), F(5, 12)), (mu4, F(13, 33)), (mu4 + t_r4, F(25, 132))], mu4, d4, v4
    )
    q4_hi_ok = check_upper_cub_cert(mu4, F(0, 1), r4 * r4, F(0, 1), F(0, 1))
    cub4_sup = verify_moments(
        [(mu4 - F(13, 50), F(25, 52)), (mu4, F(31, 91)), (F(1, 1), F(5, 28))], mu4, d4, v4
    )
    thresh4 = fdiv(r4 * r4 * d4, F(2, 1) * r4 - d4)
    c4_ok = (
        t_r4 == F(33, 50) and q4_lo_ok and cub4_inf == F(1089, 20000)
        and q4_hi_ok and cub4_sup == F(49, 800) and thresh4 <= v4
    )
    print(f"CASE4 inf={cub4_inf} sup={cub4_sup} thresh={thresh4} v={v4} ok={c4_ok}")

    # Post-release review checks:
    # (a) Theorem 2 old side-condition counterexample: (1/2, 1/4, 7/100)
    mu_ce, d_ce, v_ce = F(1, 2), F(1, 4), F(7, 100)
    r_ce = F(1, 1) - mu_ce
    p1_ce = fdiv(d_ce, F(2, 1) * r_ce)
    p_l_ce = fdiv(d_ce * d_ce, F(2, 1) * (F(2, 1) * v_ce - r_ce * d_ce))
    mid_ce = F(1, 1) - p1_ce - p_l_ce
    thresh_ce = fdiv(r_ce * r_ce * d_ce, F(2, 1) * r_ce - d_ce)
    g_witness_ce = eval_g_witness(mu_ce, d_ce, v_ce, F(45254, 1000000))
    mf1_ok = (mid_ce == F(-4, 3) and v_ce < thresh_ce and g_witness_ce is not None and g_witness_ce < r_ce * r_ce * d_ce / 2)
    print(f"THM2_SIDE_COND_CE mid_weight={mid_ce} thresh={thresh_ce} g_wit={fmt_dec(g_witness_ce)} ok={mf1_ok}")

    # (b) v = d^2 boundary: (1/2, 1/4, 1/16) -> kappa_+^3 = d^3/2 = 1/128
    mu_bd, d_bd, v_bd = F(1, 2), F(1, 4), F(1, 16)
    cub_bd = verify_moments([(mu_bd - d_bd, F(1, 2)), (mu_bd + d_bd, F(1, 2))], mu_bd, d_bd, v_bd)
    mf4_ok = (cub_bd == fdiv(d_bd * d_bd * d_bd, F(2, 1)) and cub_bd == F(1, 128))
    print(f"BOUNDARY_V_EQ_D2 cub={cub_bd} ok={mf4_ok}")

    # (c) Reflection counterexample for mu > 1/2: Y in {0,1} with P(1)=3/4
    k_orig = F(3, 4) * (F(1, 4) ** 3)
    k_refl = F(1, 4) * (F(3, 4) ** 3)
    mf5_ok = (k_orig == F(3, 256) and k_refl == F(27, 256) and k_orig != k_refl)
    print(f"REFLECTION_CE orig={k_orig} refl={k_refl} ok={mf5_ok}")

    if negative:
        print(f"NEGATIVE_CONTROL_OLD_MID_WEIGHT_NONNEG={mid_ce >= 0}")
        return 1

    total_ok = int(c1_ok) + int(c2_ok) + int(c3_ok) + int(c4_ok) + int(mf1_ok) + int(mf4_ok) + int(mf5_ok)
    print(f"CASE_CHECKS={int(c1_ok)+int(c2_ok)+int(c3_ok)+int(c4_ok)}/4")
    print(f"REVIEW_CONTROLS={int(mf1_ok)+int(mf4_ok)+int(mf5_ok)}/3")
    print(f"SUMMARY={total_ok}/7")
    return 0 if total_ok == 7 else 1


if __name__ == "__main__":
    neg = "--negative" in sys.argv[1:]
    sys.exit(run_all(negative=neg))
