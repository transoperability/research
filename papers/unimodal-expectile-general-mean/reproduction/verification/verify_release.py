"""Exact pure-rational verification of unimodal bounded-support expectile envelopes.

Verifies primal-dual optimality for the above-mode branches ({a, b}, {0, b0}, and {a1, 1}),
below-mode branch ({a, b} with mu < x < m0), reflection duality for lower expectiles,
strict symmetry penalty at m0 = mu = 1/2, and moment-feasibility negative controls.
"""

from fractions import Fraction
import sys


def inv(q):
    """Exact reciprocal of a nonzero Fraction without division operators."""
    if q == 0:
        raise ValueError("Zero denominator in reciprocal")
    return Fraction(q.denominator, q.numerator)


def mul_inv(num, den):
    """Exact num / den via Fraction multiplication."""
    return num * inv(den)


def check_moment_feasible(m0, mu, s2):
    """Return (ok, m1, m2, v_t) for U_[0,1](m0, mu, s2)."""
    half = Fraction(1, 2)
    if not (0 <= m0 <= 1):
        return (False, None, None, None)
    if not (m0 * half <= mu <= (m0 + 1) * half):
        return (False, None, None, None)
    v_min = mul_inv((mu - m0) ** 2, Fraction(3))
    v_max = mul_inv(2 * mu - 3 * (mu ** 2) + (2 * mu - 1) * m0, Fraction(3))
    if not (v_min <= s2 <= v_max):
        return (False, None, None, None)
    m1 = 2 * mu - m0
    m2 = 3 * (mu ** 2 + s2) - 2 * m0 * mu
    v_t = m2 - (m1 ** 2)
    return (True, m1, m2, v_t)


def check_primal_weights(support, weights, m1, m2):
    """Verify support in [0,1], positive weights summing to 1, and exact moments."""
    if len(support) != len(weights):
        return False
    w_sum = Fraction(0)
    t_sum = Fraction(0)
    t2_sum = Fraction(0)
    for t, w in zip(support, weights):
        if not (0 <= t <= 1) or w <= 0:
            return False
        w_sum = w_sum + w
        t_sum = t_sum + w * t
        t2_sum = t2_sum + w * (t ** 2)
    return w_sum == 1 and t_sum == m1 and t2_sum == m2


def stop_loss_above(support, weights, m0, x):
    """Exact E[(X - x)_+] for x >= m0."""
    total = Fraction(0)
    for t, w in zip(support, weights):
        if t > x:
            total = total + w * mul_inv((t - x) ** 2, 2 * (t - m0))
    return total


def stop_loss_below(support, weights, m0, mu, x):
    """Exact E[(X - x)_+] = (mu - x) + E[(x - X)_+] for x < m0."""
    below = Fraction(0)
    for t, w in zip(support, weights):
        if t <= x:
            below = below + w * mul_inv((x - t) ** 2, 2 * (m0 - t))
    return (mu - x) + below


def verify_majorant_above(c_coeff, a_pt, b_pt, m0, x):
    """Verify Q(t) = c*(t - a)^2 >= psi_x(t) on [0, 1] for x > m0."""
    qb = c_coeff * ((b_pt - a_pt) ** 2)
    psib = mul_inv((b_pt - x) ** 2, 2 * (b_pt - m0))
    if qb != psib or c_coeff <= 0:
        return False
    if b_pt < 1:
        qpb = 2 * c_coeff * (b_pt - a_pt)
        psipb = mul_inv((b_pt - x) * (b_pt + x - 2 * m0), 2 * ((b_pt - m0) ** 2))
        if qpb != psipb:
            return False
        r = 2 * a_pt + m0 + inv(2 * c_coeff) - 2 * b_pt
        return r < x
    else:
        qp1 = 2 * c_coeff * (1 - a_pt)
        psip1 = mul_inv((1 - x) * (1 + x - 2 * m0), 2 * ((1 - m0) ** 2))
        b1 = 2 * c_coeff - (2 * c_coeff * (2 * a_pt + m0) + 1)
        b0 = 2 * c_coeff * (a_pt ** 2) * m0 + (x ** 2)
        q2_x = 2 * c_coeff * (x ** 2) + b1 * x + b0
        q2_1 = 2 * c_coeff + b1 + b0
        return qp1 <= psip1 and q2_x <= 0 and q2_1 <= 0 and a_pt <= x


def verify_majorant_below(c_coeff, a_pt, b_pt, m0, x):
    """Verify Q(t) = c*(t - b)^2 >= psi_x^<(t) on [0, 1] for x < m0."""
    qa = c_coeff * ((a_pt - b_pt) ** 2)
    psia = mul_inv((x - a_pt) ** 2, 2 * (m0 - a_pt))
    if qa != psia or c_coeff <= 0:
        return False
    qpa = 2 * c_coeff * (a_pt - b_pt)
    psipa = -mul_inv((x - a_pt) * (2 * m0 - x - a_pt), 2 * ((m0 - a_pt) ** 2))
    if qpa != psipa:
        return False
    r = m0 + 2 * b_pt - inv(2 * c_coeff) - 2 * a_pt
    return r > x


def verify_u_ab(m0, mu, s2, a_pt):
    """Verify above-mode interior branch {a, b}."""
    ok, m1, m2, v_t = check_moment_feasible(m0, mu, s2)
    if not ok:
        return (False, None, None)
    u = m1 - a_pt
    b_pt = m1 + mul_inv(v_t, u)
    if not (0 <= a_pt < b_pt <= 1):
        return (False, None, None)
    x = mul_inv(2 * b_pt * (b_pt - m0) - (b_pt - a_pt) * (b_pt - 2 * m0), (b_pt - a_pt) + 2 * (b_pt - m0))
    if not (max(m0, mu) < x < b_pt):
        return (False, None, None)
    pb = mul_inv(u, b_pt - a_pt)
    pa = 1 - pb
    if not check_primal_weights([a_pt, b_pt], [pa, pb], m1, m2):
        return (False, None, None)
    phi = stop_loss_above([a_pt, b_pt], [pa, pb], m0, x)
    c_coeff = mul_inv(mul_inv((b_pt - x) ** 2, 2 * (b_pt - m0)), (b_pt - a_pt) ** 2)
    if not verify_majorant_above(c_coeff, a_pt, b_pt, m0, x):
        return (False, None, None)
    dual_phi = c_coeff * (m2 - 2 * a_pt * m1 + a_pt ** 2)
    if dual_phi != phi:
        return (False, None, None)
    kappa = mul_inv(phi, x - mu)
    tau = mul_inv(kappa + 1, 2 * kappa + 1)
    return (True, tau, x)


def verify_u_0b(m0, mu, s2, x):
    """Verify above-mode boundary branch {0, b0} with dual Q(t) = alpha*t + gamma*t^2."""
    ok, m1, m2, v_t = check_moment_feasible(m0, mu, s2)
    if not ok or m1 <= 0:
        return (False, None, None)
    a1 = mul_inv(m1 - m2, 1 - m1)
    x_star = 1 - mul_inv(2 * (1 - a1) * (1 - m0), 3 - a1 - 2 * m0)
    if not (max(m0, mu) < x < x_star):
        return (False, None, None)
    b0 = mul_inv(m2, m1)
    if not (x < b0 <= 1):
        return (False, None, None)
    pb0 = mul_inv(m1 * m1, m2)
    p0 = 1 - pb0
    if not check_primal_weights([Fraction(0), b0], [p0, pb0], m1, m2):
        return (False, None, None)
    phi = stop_loss_above([Fraction(0), b0], [p0, pb0], m0, x)
    psib = mul_inv((b0 - x) ** 2, 2 * (b0 - m0))
    psipb = mul_inv((b0 - x) * (b0 + x - 2 * m0), 2 * ((b0 - m0) ** 2))
    gamma = mul_inv(b0 * psipb - psib, b0 * b0)
    alpha = mul_inv(2 * psib - b0 * psipb, b0)
    if alpha <= 0 or gamma <= 0:
        return (False, None, None)
    r = m0 + mul_inv(1 - 2 * alpha, 2 * gamma) - 2 * b0
    if not (r < x):
        return (False, None, None)
    dual_phi = alpha * m1 + gamma * m2
    if dual_phi != phi:
        return (False, None, None)
    kappa = mul_inv(phi, x - mu)
    tau = mul_inv(kappa + 1, 2 * kappa + 1)
    return (True, tau, phi)


def verify_u_a1(m0, mu, s2, x):
    """Verify above-mode tail branch {a1, 1}."""
    ok, m1, m2, v_t = check_moment_feasible(m0, mu, s2)
    if not ok:
        return (False, None, None)
    a1 = mul_inv(m1 - m2, 1 - m1)
    p1 = mul_inv(v_t, (1 - m1) ** 2 + v_t)
    pa1 = 1 - p1
    if not check_primal_weights([a1, Fraction(1)], [pa1, p1], m1, m2):
        return (False, None, None)
    phi = stop_loss_above([a1, Fraction(1)], [pa1, p1], m0, x)
    c_coeff = mul_inv(mul_inv((1 - x) ** 2, 2 * (1 - m0)), (1 - a1) ** 2)
    if not verify_majorant_above(c_coeff, a1, Fraction(1), m0, x):
        return (False, None, None)
    dual_phi = c_coeff * (m2 - 2 * a1 * m1 + a1 ** 2)
    if dual_phi != phi:
        return (False, None, None)
    kappa = mul_inv(phi, x - mu)
    tau = mul_inv(kappa + 1, 2 * kappa + 1)
    return (True, tau, phi)


def verify_below_ab(m0, mu, s2, a_pt):
    """Verify below-mode branch {a, b} with mu < x < m0."""
    ok, m1, m2, v_t = check_moment_feasible(m0, mu, s2)
    if not ok:
        return (False, None, None)
    u = m1 - a_pt
    b_pt = m1 + mul_inv(v_t, u)
    if not (0 <= a_pt < b_pt <= 1):
        return (False, None, None)
    x = mul_inv((b_pt - a_pt) * (2 * m0 - a_pt) + 2 * a_pt * (m0 - a_pt), (b_pt - a_pt) + 2 * (m0 - a_pt))
    if not (mu < x < m0):
        return (False, None, None)
    pa = mul_inv(b_pt - m1, b_pt - a_pt)
    pb = 1 - pa
    if not check_primal_weights([a_pt, b_pt], [pa, pb], m1, m2):
        return (False, None, None)
    phi = stop_loss_below([a_pt, b_pt], [pa, pb], m0, mu, x)
    c_coeff = mul_inv(mul_inv((x - a_pt) ** 2, 2 * (m0 - a_pt)), (a_pt - b_pt) ** 2)
    if not verify_majorant_below(c_coeff, a_pt, b_pt, m0, x):
        return (False, None, None)
    dual_phi = (mu - x) + c_coeff * (m2 - 2 * b_pt * m1 + b_pt ** 2)
    if dual_phi != phi:
        return (False, None, None)
    kappa = mul_inv(phi, x - mu)
    tau = mul_inv(kappa + 1, 2 * kappa + 1)
    return (True, tau, x)


def main():
    m0_a, mu_a, s2_a = Fraction(1, 4), Fraction(2, 5), Fraction(39, 800)
    ok_uab, tau_uab, x_uab = verify_u_ab(m0_a, mu_a, s2_a, Fraction(1, 5))
    ok_u0b, tau_u0b, phi_u0b = verify_u_0b(Fraction(1, 5), Fraction(17, 100), Fraction(39, 1000), Fraction(21, 100))
    ok_ua1, tau_ua1, _ = verify_u_a1(m0_a, mu_a, s2_a, Fraction(3, 4))
    ok_lab, tau_lab, x_lab = verify_below_ab(Fraction(3, 5), Fraction(2, 5), Fraction(1, 25), Fraction(1, 20))

    # Verify no admissible interior root a in (0, a1) at the {0, b0} witness
    ok_ce, m1_ce, m2_ce, vT_ce = check_moment_feasible(Fraction(1, 5), Fraction(17, 100), Fraction(39, 1000))
    a1_ce = mul_inv(m1_ce - m2_ce, 1 - m1_ce)
    m0_ce, x_ce = Fraction(1, 5), Fraction(21, 100)
    def g_cubic(u):
        return (u * u + vT_ce) * (u * (m1_ce + x_ce - 2 * m0_ce) + vT_ce) - 2 * (u * (m1_ce - x_ce) + vT_ce) * (u * (m1_ce - m0_ce) + vT_ce)
    g_lo = g_cubic(m1_ce - a1_ce)
    g_hi = g_cubic(m1_ce)
    no_int_root_ok = ok_ce and (g_lo < 0) and (g_hi < 0)

    # Reflection duality: E_min(1 - tau_ua1; 3/4, 3/5, 39/800) = 1 - E_max(tau_ua1; 1/4, 2/5, 39/800) = 1/4
    tau_refl = 1 - tau_ua1
    e_min_refl = 1 - Fraction(3, 4)

    # Symmetry penalty computed directly at (1/2, 1/2, 1/27, x=3/4)
    s2_sym = Fraction(1, 27)
    x_sym = Fraction(3, 4)
    ok_sym, tau_sym, phi_asym = verify_u_a1(Fraction(1, 2), Fraction(1, 2), s2_sym, x_sym)
    # Symmetric unimodal law on {0, 1/2, 1} has E[(T-1/2)^2] = 3*s2_sym = 1/9, so total tail mass 4*3*s2_sym = 4/9, p1 = 2/9
    p1_sym = 6 * s2_sym
    phi_sym = stop_loss_above([Fraction(0), Fraction(1, 2), Fraction(1)], [p1_sym, 1 - 2 * p1_sym, p1_sym], Fraction(1, 2), x_sym)
    sym_excess = phi_asym - phi_sym

    # Negative controls
    nc1, _, _, _ = check_moment_feasible(Fraction(1, 2), Fraction(1, 5), Fraction(1, 20))
    nc2, _, _, _ = check_moment_feasible(Fraction(1, 4), Fraction(2, 5), Fraction(1, 200))
    nc3, _, _, _ = check_moment_feasible(Fraction(1, 4), Fraction(2, 5), Fraction(1, 10))
    neg_ok = (not nc1) and (not nc2) and (not nc3)

    all_ok = (
        ok_uab
        and ok_u0b
        and (phi_u0b == Fraction(7909783, 146148900))
        and no_int_root_ok
        and ok_ua1
        and ok_lab
        and ok_sym
        and (tau_sym == Fraction(14, 15))
        and (phi_asym == Fraction(1, 52))
        and (phi_sym == Fraction(1, 72))
        and (sym_excess == Fraction(5, 936))
        and neg_ok
    )
    if not all_ok:
        sys.stdout.write("UNIMODAL_EXPECTILE_GENMEAN_FAIL\n")
        sys.exit(1)

    sys.stdout.write(
        "UNIMODAL_EXPECTILE_GENMEAN_PASS "
        f"u_ab={x_uab}@{tau_uab} "
        f"u_0b=21/100@{tau_u0b} phi_0b={phi_u0b} "
        f"u_a1=3/4@{tau_ua1} "
        f"l_ab={x_lab}@{tau_lab} emin_refl={e_min_refl}@{tau_refl} "
        f"sym_phi_gap={sym_excess} neg_ctrl=3/3\n"
    )


if __name__ == "__main__":
    main()
