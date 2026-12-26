#!/usr/bin/env python3
"""Check exact examples and controls for the restricted minimax model."""

from fractions import Fraction
import sys


# ------------------------------------------------------------------
# Exact Q(sqrt(2)) arithmetic: (a, b) represents a + b*sqrt(2)
# ------------------------------------------------------------------
def q2_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def q2_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def q2_mul(x, y):
    return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def q2_div(x, y):
    denom = y[0] * y[0] - 2 * y[1] * y[1]
    return q2_mul(x, (y[0] / denom, -y[1] / denom))


def q2_gt(x, y):
    """Exact comparison x > y in Q(sqrt(2)) using norm signs."""
    a = x[0] - y[0]
    b = x[1] - y[1]
    if a == 0 and b == 0:
        return False
    if a >= 0 and b >= 0:
        return True
    if a <= 0 and b <= 0:
        return False
    if a > 0 and b < 0:
        return a * a > 2 * b * b
    return 2 * b * b > a * a


def q2_ge(x, y):
    return x == y or q2_gt(x, y)


def verify_theorem1_concave():
    """
    Verify Theorem 1 in exact Q(sqrt(2)) arithmetic:
    1. Core variational identity: for any u in (0, 1],
         (2*u - 2 + 1/u) - 2*(sqrt(2) - 1) = (sqrt(2)*u - 1)^2 / u >= 0
       with equality iff u = 1/sqrt(2).
    2. Optimal linear concave witness g_1*(s) = (1 - (sqrt(2)-1)*eta) + (sqrt(2)*eta - 1)*s:
       - strictly positive at s=0 and s=1 (hence on all of [0, 1]) for all rational eps in (0, 1],
       - g_1*(1) = eta = eps/4,
       - exact crossing point s* = 1 - 1/sqrt(2),
       - exact L^1 cost = (1/2)*(1 - g_1*(0))*s* + (1/2)*eta*(1 - s*) = (sqrt(2) - 1)*eta = (sqrt(2) - 1)*eps*opt.
    """
    sqrt2 = (Fraction(0), Fraction(1))
    one = (Fraction(1), Fraction(0))
    two = (Fraction(2), Fraction(0))
    half = (Fraction(1, 2), Fraction(0))
    c_star = (Fraction(-1), Fraction(1))  # sqrt(2) - 1
    u_star = (Fraction(0), Fraction(1, 2))  # 1/sqrt(2) = sqrt(2)/2
    s_star = q2_sub(one, u_star)  # 1 - 1/sqrt(2)

    # 1. Verify exact algebraic square identity over 50 rational u in (0, 1]
    u_checks = 0
    for k in range(1, 51):
        u = (Fraction(k, 50), Fraction(0))
        lhs = q2_sub(q2_add(q2_sub(q2_mul(two, u), two), q2_div(one, u)), q2_mul(two, c_star))
        num = q2_sub(q2_mul(sqrt2, u), one)
        rhs = q2_div(q2_mul(num, num), u)
        if lhs != rhs or not q2_gt(lhs, (Fraction(0), Fraction(0))):
            return False, 0
        u_checks += 1

    # Also check exact equality at u = u_star = 1/sqrt(2)
    lhs_eq = q2_sub(q2_add(q2_sub(q2_mul(two, u_star), two), q2_div(one, u_star)), q2_mul(two, c_star))
    if lhs_eq != (Fraction(0), Fraction(0)):
        return False, 0

    # 2. Verify optimal concave witness across 20 rational eps in (0, 1]
    eps_checks = 0
    for m in range(1, 21):
        eps = Fraction(m, 20)
        eta = (eps / 4, Fraction(0))
        g0 = q2_sub(one, q2_mul(c_star, eta))
        slope = q2_sub(q2_mul(sqrt2, eta), one)
        g1_at_1 = q2_add(g0, slope)
        g1_at_sstar = q2_add(g0, q2_mul(slope, s_star))
        f1_at_sstar = q2_sub(one, s_star)  # = u_star
        # Check positivity, endpoint, crossing, and exact two-triangle L^1 integral
        if not q2_gt(g0, (Fraction(0), Fraction(0))):
            return False, 0
        if g1_at_1 != eta:
            return False, 0
        if g1_at_sstar != f1_at_sstar:
            return False, 0
        area1 = q2_mul(half, q2_mul(q2_sub(one, g0), s_star))
        area2 = q2_mul(half, q2_mul(eta, u_star))
        total_cost = q2_add(area1, area2)
        expected_cost = q2_mul(c_star, eta)
        if total_cost != expected_cost:
            return False, 0
        eps_checks += 1

    return True, u_checks + eps_checks


def verify_theorem2_lipschitz():
    """
    Verify Theorem 2 in exact Fraction arithmetic across L in {1, 2, 3, 5, 10, 50, 100}
    and eps in {1/100, 1/10, 1/4, 1/2, 1}:
    - g_1^{(L)}(s) = max(1 - s, eta - L*(1 - s)), join at s_L = 1 - eta/(L+1),
    - exact join value = delta* = eta/(L+1) > 0,
    - exact endpoint value = eta = eps/4,
    - exact slope magnitudes: |-1| = 1 <= L and |+L| = L <= L,
    - exact L^1 cost = eta^2 / (2*(L+1)) = (1/(8*(L+1))) * eps^2 * opt.
    """
    checks = 0
    opt = Fraction(1, 4)
    L_vals = [Fraction(1), Fraction(3, 2), Fraction(2), Fraction(3), Fraction(5), Fraction(10), Fraction(50), Fraction(100)]
    eps_vals = [Fraction(1, 100), Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(4, 5), Fraction(1)]
    for L in L_vals:
        for eps in eps_vals:
            eta = eps * opt
            delta = eta / (L + 1)
            s_join = Fraction(1) - delta
            # Check join continuity & positivity
            left_val = Fraction(1) - s_join
            right_val = eta - L * (Fraction(1) - s_join)
            if left_val != delta or right_val != delta or delta <= 0:
                return False, checks
            # Check endpoint & slope
            end_val = eta - L * Fraction(0)
            slope_right = (end_val - delta) / delta
            if end_val != eta or slope_right != L:
                return False, checks
            # Exact L^1 cost = integral_{s_join}^1 (eta - (L+1)*(1-s)) ds = (1/2) * delta * eta
            cost = delta * eta / 2
            expected = Fraction(1, 8) * (eps * eps * opt) / (L + 1)
            if cost != expected:
                return False, checks
            checks += 1
    return True, checks


def main():
    t1_ok, t1_cnt = verify_theorem1_concave()
    t2_ok, t2_cnt = verify_theorem2_lipschitz()

    # Negative Controls (3/3)
    negative_control = 0
    # NC1: At L = 1, optimal 1-Lipschitz cost (1/16)*eps^2*opt is strictly HALF of GVZ plateau (1/8)*eps^2*opt
    eps = Fraction(1, 10)
    opt = Fraction(1, 4)
    if Fraction(1, 16) * eps * eps * opt == (Fraction(1, 8) * eps * eps * opt) / 2:
        negative_control += 1
    # NC2: At eps = 1/10, concave cost (sqrt(2)-1)*eps*opt strictly exceeds plateau cost (1/8)*eps^2*opt
    #      Compare (sqrt(2)-1) * (1/40) vs 1/3200 <=> 80*(sqrt(2)-1) > 1
    c_star = (Fraction(-1), Fraction(1))
    if q2_gt(q2_mul((Fraction(80), Fraction(0)), c_star), (Fraction(1), Fraction(0))):
        negative_control += 1
    # NC3: Non-concave ramp of width delta = 10^-6 at eps = 1/10 has slope (eta - delta)/delta = 24999 > 1 (violates 1-Lipschitz!)
    eta_nc = Fraction(1, 40)
    delta_nc = Fraction(1, 1000000)
    if (eta_nc - delta_nc) / delta_nc == Fraction(24999) > 1:
        negative_control += 1

    if t1_ok and t2_ok and negative_control == 3:
        print(
            "RESURRECTION_SCHELLING_MINIMAX_PASS "
            f"thm1_concave_Qsqrt2={t1_cnt}/70 "
            f"thm2_lipschitz_exact={t2_cnt}/48 "
            f"L1_coeff=1/16(half_GVZ_1/8) "
            f"negative_control={negative_control}/3"
        )
        return 0
    else:
        print(f"RESURRECTION_SCHELLING_MINIMAX_FAIL t1={t1_ok} t2={t2_ok} negative_control={negative_control}/3")
        return 1


if __name__ == "__main__":
    sys.exit(main())
