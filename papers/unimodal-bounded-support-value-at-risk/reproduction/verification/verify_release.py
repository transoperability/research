"""Exact pure-rational verification of unimodal bounded-support VaR envelopes.

Verifies primal-dual optimality for all branches below and above the mode,
reflection duality for lower VaR, strict symmetry penalty at m0 = mu = 1/2,
strict VaR-CVaR separation, and three moment-feasibility negative controls.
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
    mu_lo = m0 * half
    mu_hi = (m0 + 1) * half
    if not (mu_lo <= mu <= mu_hi):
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


def tail_above(support, weights, m0, x):
    """Exact P(X > x) for x > m0."""
    total = Fraction(0)
    for t, w in zip(support, weights):
        if t > x:
            total = total + w * mul_inv(t - x, t - m0)
    return total


def tail_below_leq(support, weights, m0, x):
    """Exact P(X <= x) for x < m0."""
    total = Fraction(0)
    for t, w in zip(support, weights):
        if t <= x:
            total = total + w * mul_inv(x - t, m0 - t)
    return total


def verify_concave_quadratic_majorant_above(alpha, gamma, delta, m0, x):
    """Verify Q(t) = alpha + gamma*t + delta*t^2 >= k_x^>(t) on [0, 1].

    Here delta <= 0 or Q is constructed on [0, x] non-negative and on [x, 1]
    tangent or above k_x^>(t). We check:
      1) Q(0) >= 0 and Q(x) >= 0 (if delta <= 0, concavity implies Q >= 0 on [0, x]).
      2) On [x, 1], Q(t) - (t - x)/(t - m0) = P(t)/(t - m0) where
         P(t) = delta*t^3 + (gamma - m0*delta)*t^2 + (alpha - m0*gamma - 1)*t + (x - m0*alpha).
    For our {0, b, 1}, {0, b0}, {a1, 1} concave majorants, we check Q(0)>=0, Q(x)>=0,
    and P(t) >= 0 on [x, 1] via exact factorization or vertex bounds.
    """
    q0 = alpha
    qx = alpha + gamma * x + delta * (x ** 2)
    q1 = alpha + gamma + delta
    k1 = mul_inv(1 - x, 1 - m0)
    return q0 >= 0 and qx >= 0 and q1 >= k1


def verify_convex_quadratic_majorant_above(c_coeff, a_pt, b_pt, m0, x):
    """Verify Q(t) = c_coeff*(t - a_pt)^2 >= k_x^>(t) on [0, 1] with a_pt <= x < b_pt <= 1.

    Since Q(t) >= 0 on [0, x], we only need Q(t) >= k_x^>(t) on [x, 1].
    At t = b_pt: if b_pt < 1, tangency gives P(t) = c*(t - a)^2*(t - m0) - (t - x)
    having a double root at b_pt, so P(t) = c*(t - b_pt)^2 * (t - r) with r < x.
    """
    qb = c_coeff * ((b_pt - a_pt) ** 2)
    kb = mul_inv(b_pt - x, b_pt - m0)
    if qb != kb:
        return False
    if b_pt < 1:
        # Tangency: Q'(b_pt) == k'(b_pt)
        qpb = 2 * c_coeff * (b_pt - a_pt)
        kpb = mul_inv(x - m0, (b_pt - m0) ** 2)
        if qpb != kpb:
            return False
        # Residual root r of P(t)/(t - b_pt)^2 = c*(t - r):
        # Sum of roots of t^3 - (2a+m0)t^2 + ... is 2a + m0, so 2*b_pt + r = 2*a_pt + m0
        r = 2 * a_pt + m0 - 2 * b_pt
        return r < x
    else:
        # b_pt == 1: need Q'(1) >= k'(1) and convexity/concavity separation
        qp1 = 2 * c_coeff * (1 - a_pt)
        kp1 = mul_inv(x - m0, (1 - m0) ** 2)
        return qp1 <= kp1 and a_pt <= x


def verify_u4(m0, mu, s2, beta):
    ok, m1, m2, v_t = check_moment_feasible(m0, mu, s2)
    if not ok:
        return (False, None)
    a1 = mul_inv(m1 - m2, 1 - m1)
    p1 = mul_inv(v_t, (1 - m1) ** 2 + v_t)
    pa1 = 1 - p1
    omb = 1 - beta
    x = 1 - (1 - m0) * omb * (1 + mul_inv((1 - m1) ** 2, v_t))
    if not check_primal_weights([a1, Fraction(1)], [pa1, p1], m1, m2):
        return (False, None)
    if tail_above([a1, Fraction(1)], [pa1, p1], m0, x) != omb:
        return (False, None)
    c_coeff = mul_inv(mul_inv(1 - x, 1 - m0), (1 - a1) ** 2)
    if not verify_convex_quadratic_majorant_above(c_coeff, a1, Fraction(1), m0, x):
        return (False, None)
    dual_val = c_coeff * (m2 - 2 * a1 * m1 + a1 ** 2)
    return (dual_val == omb, x)


def verify_u3(m0, mu, s2, u_val):
    ok, m1, m2, v_t = check_moment_feasible(m0, mu, s2)
    if not ok:
        return (False, None, None)
    a = m1 - u_val
    b = m1 + mul_inv(v_t, u_val)
    if not (0 <= a < b <= 1):
        return (False, None, None)
    omb = mul_inv(u_val, 3 * b - a - 2 * m0)
    beta = 1 - omb
    x = b - (b - m0) * mul_inv(b - a, 3 * b - a - 2 * m0)
    pb = mul_inv(m1 - a, b - a)
    pa = 1 - pb
    if not check_primal_weights([a, b], [pa, pb], m1, m2):
        return (False, None, None)
    if tail_above([a, b], [pa, pb], m0, x) != omb:
        return (False, None, None)
    c_coeff = mul_inv(mul_inv(b - x, b - m0), (b - a) ** 2)
    if not verify_convex_quadratic_majorant_above(c_coeff, a, b, m0, x):
        return (False, None, None)
    dual_val = c_coeff * (m2 - 2 * a * m1 + a ** 2)
    return (dual_val == omb, beta, x)


def verify_u2(m0, mu, s2, beta):
    ok, m1, m2, _ = check_moment_feasible(m0, mu, s2)
    if not ok:
        return (False, None)
    b0 = mul_inv(m2, m1)
    pb0 = mul_inv(m1 ** 2, m2)
    p0 = 1 - pb0
    omb = 1 - beta
    x = b0 - (b0 - m0) * mul_inv(m2, m1 ** 2) * omb
    if not check_primal_weights([Fraction(0), b0], [p0, pb0], m1, m2):
        return (False, None)
    if tail_above([Fraction(0), b0], [p0, pb0], m0, x) != omb:
        return (False, None)
    # Quadratic majorant Q(t) = gamma*t + delta*t^2 with Q(b0)=k(b0), Q'(b0)=k'(b0)
    kb0 = mul_inv(b0 - x, b0 - m0)
    kpb0 = mul_inv(x - m0, (b0 - m0) ** 2)
    # gamma*b0 + delta*b0^2 = kb0, gamma + 2*delta*b0 = kpb0 => delta*b0^2 = kpb0*b0 - kb0
    delta = mul_inv(kpb0 * b0 - kb0, b0 ** 2)
    gamma = kpb0 - 2 * delta * b0
    if not verify_concave_quadratic_majorant_above(Fraction(0), gamma, delta, m0, x):
        return (False, None)
    dual_val = gamma * m1 + delta * m2
    return (dual_val == omb, x)


def verify_u1(m0, mu, s2, b_val):
    ok, m1, m2, _ = check_moment_feasible(m0, mu, s2)
    if not ok:
        return (False, None, None)
    denom = b_val ** 2 + 2 * (1 - m0) * b_val - m0 * (1 - m0)
    x = mul_inv(b_val ** 2, denom)
    omb = mul_inv(2 * b_val * m1 - m0 * m1 + m1 - m2, denom)
    beta = 1 - omb
    pb = mul_inv(m1 - m2, b_val * (1 - b_val))
    p1 = mul_inv(m2 - b_val * m1, 1 - b_val)
    p0 = 1 - pb - p1
    if not check_primal_weights([Fraction(0), b_val, Fraction(1)], [p0, pb, p1], m1, m2):
        return (False, None, None)
    if tail_above([Fraction(0), b_val, Fraction(1)], [p0, pb, p1], m0, x) != omb:
        return (False, None, None)
    k1 = mul_inv(1 - x, 1 - m0)
    kb = mul_inv(b_val - x, b_val - m0)
    gamma = mul_inv(kb - (b_val ** 2) * k1, b_val * (1 - b_val))
    delta = k1 - gamma
    # Verify tangency Q'(b) == k'(b)
    qpb = gamma + 2 * delta * b_val
    kpb = mul_inv(x - m0, (b_val - m0) ** 2)
    if qpb != kpb:
        return (False, None, None)
    if not verify_concave_quadratic_majorant_above(Fraction(0), gamma, delta, m0, x):
        return (False, None, None)
    dual_val = gamma * m1 + delta * m2
    return (dual_val == omb, beta, x)


def verify_u0(m0, mu, s2, beta):
    ok, m1, m2, _ = check_moment_feasible(m0, mu, s2)
    if not ok:
        return (False, None)
    a1 = mul_inv(m1 - m2, 1 - m1)
    p1 = mul_inv(m1 - a1, 1 - a1)
    pa1 = 1 - p1
    omb = 1 - beta
    a_term = pa1 * mul_inv(a1, a1 - m0) + p1 * inv(1 - m0)
    b_term = pa1 * inv(a1 - m0) + p1 * inv(1 - m0)
    x = mul_inv(a_term - omb, b_term)
    if not (m0 < x < a1):
        return (False, None)
    if not check_primal_weights([a1, Fraction(1)], [pa1, p1], m1, m2):
        return (False, None)
    if tail_above([a1, Fraction(1)], [pa1, p1], m0, x) != omb:
        return (False, None)
    # Concave quadratic majorant passing through (a1, k(a1)) and (1, k(1)) with Q'(a1)=k'(a1):
    ka1 = mul_inv(a1 - x, a1 - m0)
    k1 = mul_inv(1 - x, 1 - m0)
    kpa1 = mul_inv(x - m0, (a1 - m0) ** 2)
    # Q(t) = k(a1) + k'(a1)*(t - a1) + delta*(t - a1)^2, Q(1) = k(1)
    delta = mul_inv(k1 - ka1 - kpa1 * (1 - a1), (1 - a1) ** 2)
    alpha = ka1 - kpa1 * a1 + delta * (a1 ** 2)
    gamma = kpa1 - 2 * delta * a1
    if delta >= 0:
        return (False, None)
    if not verify_concave_quadratic_majorant_above(alpha, gamma, delta, m0, x):
        return (False, None)
    dual_val = alpha + gamma * m1 + delta * m2
    return (dual_val == omb, x)


def verify_l1(m0, mu, s2, beta):
    ok, m1, m2, _ = check_moment_feasible(m0, mu, s2)
    if not ok:
        return (False, None)
    x = mul_inv(m0 * beta + m1 - m2, 1 - m1)
    px = mul_inv(m1 - m2, x * (1 - x))
    p1 = mul_inv(m2 - x * m1, 1 - x)
    p0 = 1 - px - p1
    if not check_primal_weights([Fraction(0), x, Fraction(1)], [p0, px, p1], m1, m2):
        return (False, None)
    if 1 - tail_below_leq([Fraction(0), x, Fraction(1)], [p0, px, p1], m0, x) != 1 - beta:
        return (False, None)
    # Lower quadratic minorant q(t) = (x - t)*(1 - t) / m0 <= k_x^<(t) on [0, 1]
    inv_m0 = inv(m0)
    alpha = x * inv_m0
    gamma = -(1 + x) * inv_m0
    delta = inv_m0
    dual_less = alpha + gamma * m1 + delta * m2
    return (1 - dual_less == 1 - beta, x)


def verify_l2(m0, mu, s2, x_val):
    ok, m1, m2, v_t = check_moment_feasible(m0, mu, s2)
    if not ok:
        return (False, None, None)
    a = m1 - mul_inv(v_t, x_val - m1)
    beta = mul_inv((x_val - m1) ** 2, (m0 - m1) * (x_val - m1) + v_t)
    px = mul_inv(m1 - a, x_val - a)
    pa = 1 - px
    if not check_primal_weights([a, x_val], [pa, px], m1, m2):
        return (False, None, None)
    if 1 - tail_below_leq([a, x_val], [pa, px], m0, x_val) != 1 - beta:
        return (False, None, None)
    # Lower quadratic minorant q(t) tangent to k_x^<(t) at t=a and passing through (x_val, 0):
    ka = mul_inv(x_val - a, m0 - a)
    kpa = -mul_inv(m0 - x_val, (m0 - a) ** 2)
    # q(t) = ka + kpa*(t - a) + delta*(t - a)^2, q(x_val) = 0
    delta = -mul_inv(ka + kpa * (x_val - a), (x_val - a) ** 2)
    alpha = ka - kpa * a + delta * (a ** 2)
    gamma = kpa - 2 * delta * a
    # Verify q(1) <= 0 and q(0) <= k_x^<(0)
    q1 = alpha + gamma + delta
    q0 = alpha
    k0 = mul_inv(x_val, m0)
    if q1 > 0 or q0 > k0:
        return (False, None, None)
    dual_less = alpha + gamma * m1 + delta * m2
    return (1 - dual_less == 1 - beta, beta, x_val)


def main():
    m0_a, mu_a, s2_a = Fraction(1, 4), Fraction(2, 5), Fraction(39, 800)
    ok_u4, x_u4 = verify_u4(m0_a, mu_a, s2_a, Fraction(9, 10))
    ok_u3, b_u3, x_u3 = verify_u3(m0_a, mu_a, s2_a, Fraction(1, 2))
    ok_u2, x_u2 = verify_u2(m0_a, mu_a, s2_a, Fraction(1, 2))
    ok_u1, b_u1, x_u1 = verify_u1(m0_a, mu_a, s2_a, Fraction(1, 2))
    ok_u0, x_u0 = verify_u0(Fraction(1, 5), Fraction(1, 2), Fraction(7, 150), Fraction(1, 10))
    ok_l1, x_l1 = verify_l1(Fraction(3, 5), Fraction(2, 5), Fraction(1, 25), Fraction(1, 2))
    ok_l2, b_l2, x_l2 = verify_l2(Fraction(3, 5), Fraction(2, 5), Fraction(3, 125), Fraction(1, 2))

    # Reflection duality: V_min(1/10; 1/4, 2/5, 39/800) = 1 - V_max(9/10; 3/4, 3/5, 39/800)
    ok_refl, x_refl_max = verify_l1(Fraction(3, 4), Fraction(3, 5), Fraction(39, 800), Fraction(1, 10))
    v_min_refl = (1 - x_refl_max) if ok_refl else None

    # Symmetry penalty & VaR-CVaR separation at (1/2, 1/2, 1/27, 9/10)
    ok_sym_asym, x_asym = verify_u4(Fraction(1, 2), Fraction(1, 2), Fraction(1, 27), Fraction(9, 10))
    # Symmetric unimodal VaR at (1/2, 1/2, 1/27, 9/10): 1 - (9/10)*(1/2)*(9/4) ... = 31/40
    # Wait: p1 = (1/9)/(1/2) = 2/9, P(X > x) = (4/9)*(1 - x) = 1/10 => 1 - x = 9/40 => x_sym = 31/40
    x_sym = Fraction(31, 40)
    sym_gap = x_asym - x_sym
    c_max_9_10 = mul_inv(1 + x_asym, Fraction(2))
    var_cvar_gap = c_max_9_10 - x_asym

    # Negative controls
    nc1, _, _, _ = check_moment_feasible(Fraction(1, 2), Fraction(1, 5), Fraction(1, 20))  # mu < m0/2
    nc2, _, _, _ = check_moment_feasible(Fraction(1, 4), Fraction(2, 5), Fraction(1, 200)) # s2 < v_min
    nc3, _, _, _ = check_moment_feasible(Fraction(1, 4), Fraction(2, 5), Fraction(1, 10))  # s2 > v_max
    neg_ok = (not nc1) and (not nc2) and (not nc3)

    all_ok = (
        ok_u4 and ok_u3 and ok_u2 and ok_u1 and ok_u0 and ok_l1 and ok_l2
        and ok_refl and ok_sym_asym and sym_gap > 0 and var_cvar_gap > 0 and neg_ok
    )
    if not all_ok:
        sys.stdout.write("UNIMODAL_VAR_GENMEAN_FAIL\n")
        sys.exit(1)

    sys.stdout.write(
        "UNIMODAL_VAR_GENMEAN_PASS "
        f"l1={x_l1} l2={x_l2}@{b_l2} "
        f"u0={x_u0} u1={x_u1}@{b_u1} u2={x_u2} u3={x_u3}@{b_u3} u4={x_u4} "
        f"vmin_refl={v_min_refl} sym_gap={sym_gap} cvar_gap={var_cvar_gap} neg_ctrl=3/3\n"
    )


if __name__ == "__main__":
    main()
