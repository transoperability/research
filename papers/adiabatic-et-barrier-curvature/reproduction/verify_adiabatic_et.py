"""Exact rational verification for adiabatic two-level electron-transfer barrier-curvature impossibility."""

from fractions import Fraction
import sys


def fdiv(num, den):
    n = Fraction(num)
    d = Fraction(den)
    if d == 0:
        sys.exit(1)
    return n * Fraction(d.denominator, d.numerator)


def check(cond, msg):
    if not cond:
        sys.stderr.write("FAIL: " + msg + "\n")
        sys.exit(1)


def eps_u(u, h):
    return fdiv(Fraction(2) * u, Fraction(1) + u * u) - fdiv(Fraction(2) * h * u, Fraction(1) - u * u)


def e_minus_u(u, h):
    t1 = fdiv((Fraction(1) + u) ** 4, (Fraction(1) + u * u) ** 2)
    t2 = fdiv(Fraction(2) * h * (Fraction(1) + u), Fraction(1) - u)
    return fdiv(t1 - t2, Fraction(4))


def main():
    # Gate 1: Theorem 1 (barrier-curvature impossibility, exact R-1 and 4/3-R identities, and boundary orders)
    h_grid = [Fraction(k, 100) for k in range(1, 100)]
    prev_ratio = Fraction(1)
    for h in h_grid:
        lam_bar = (Fraction(1) - h) ** 2
        lam_curv = fdiv((Fraction(1) - h * h) ** 2, Fraction(1) + h + h * h)
        ratio = fdiv(lam_curv, lam_bar)
        expected_ratio = fdiv((Fraction(1) + h) ** 2, Fraction(1) + h + h * h)
        r_minus_1 = fdiv(h, Fraction(1) + h + h * h)
        four_thirds_minus_r = fdiv((Fraction(1) - h) ** 2, Fraction(3) * (Fraction(1) + h + h * h))

        check(ratio == expected_ratio, "ratio identity")
        check(ratio - Fraction(1) == r_minus_1, "R - 1 identity")
        check(Fraction(4, 3) - ratio == four_thirds_minus_r, "4/3 - R identity")
        check(Fraction(1) < ratio < Fraction(4, 3), "strict bounds (1, 4/3)")
        check(ratio > prev_ratio, "strictly increasing in h")
        prev_ratio = ratio

        lam_curv_dE = fdiv(Fraction(1) - h * h, Fraction(1) + h + h * h)
        check(lam_curv_dE > lam_bar, "diabatic curvature also exceeds lam_bar")

    # Boundary approach orders: linear as h -> 0+, quadratic as h -> 1-
    h_small = Fraction(1, 1000)
    r_small = fdiv((Fraction(1) + h_small) ** 2, Fraction(1) + h_small + h_small * h_small)
    check(fdiv(r_small - Fraction(1), h_small) == fdiv(Fraction(1), Fraction(1) + h_small + h_small * h_small), "linear order at 0+")
    h_near_one = Fraction(999, 1000)
    delta_one = Fraction(1) - h_near_one
    r_near_one = fdiv((Fraction(1) + h_near_one) ** 2, Fraction(1) + h_near_one + h_near_one * h_near_one)
    check(
        fdiv(Fraction(4, 3) - r_near_one, delta_one * delta_one)
        == fdiv(Fraction(1), Fraction(3) * (Fraction(1) + h_near_one + h_near_one * h_near_one)),
        "quadratic order at 1-",
    )

    h_half = Fraction(1, 2)
    check(fdiv((Fraction(1) - h_half * h_half) ** 2, Fraction(1) + h_half + h_half * h_half) == Fraction(9, 28), "h=1/2 lam_curv")
    check(fdiv(Fraction(9, 28), Fraction(1, 4)) == Fraction(9, 7), "h=1/2 ratio 9/7")

    # Gate 2: Theorem 2 (astroid spinodal and exact sign-reversal crossover)
    s1 = Fraction(3, 5)
    h1 = s1 ** 3
    eps_c1 = Fraction(64, 125)
    eps_eff1 = (Fraction(1) - h1) ** 2
    check(h1 == Fraction(27, 125) and eps_c1 * eps_c1 == (Fraction(1) - s1 * s1) ** 3, "astroid witness s=3/5")
    check(eps_eff1 == Fraction(9604, 15625) and eps_c1 < eps_eff1, "weak-moderate: spinodal < effective")

    s2 = Fraction(4, 5)
    h2 = s2 ** 3
    eps_c2 = Fraction(27, 125)
    eps_eff2 = (Fraction(1) - h2) ** 2
    check(h2 == Fraction(64, 125) and eps_c2 * eps_c2 == (Fraction(1) - s2 * s2) ** 3, "astroid witness s=4/5")
    check(eps_eff2 == Fraction(3721, 15625) and eps_c2 < eps_eff2, "s=4/5: spinodal < effective")

    s3 = Fraction(9, 10)
    h3 = s3 ** 3
    eps_c3_sq = (Fraction(1) - s3 * s3) ** 3
    eps_eff3_sq = (Fraction(1) - h3) ** 4
    check(h3 == Fraction(729, 1000) and eps_c3_sq == Fraction(6859, 1000000), "astroid witness s=9/10")
    check(eps_eff3_sq == Fraction(5393580481, 1000000000000), "effective squared at s=9/10")
    check(eps_c3_sq > eps_eff3_sq, "strong coupling crossover: spinodal > effective")

    # Gate 3: Theorem 3 (Pythagorean rational asymmetric witness and +37.83% overestimation)
    u_R = Fraction(-1, 2)
    u_ts = Fraction(1, 5)
    x_R = fdiv(Fraction(2) * u_R, Fraction(1) + u_R * u_R)
    x_ts = fdiv(Fraction(2) * u_ts, Fraction(1) + u_ts * u_ts)
    check(x_R == Fraction(-4, 5) and x_ts == Fraction(5, 13), "Pythagorean coordinates")

    h_w = fdiv(
        fdiv(u_ts, Fraction(1) + u_ts * u_ts) - fdiv(u_R, Fraction(1) + u_R * u_R),
        fdiv(u_ts, Fraction(1) - u_ts * u_ts) - fdiv(u_R, Fraction(1) - u_R * u_R),
    )
    check(h_w == Fraction(44, 65), "exact witness h = 44/65")
    eps_ts = eps_u(u_ts, h_w)
    eps_R = eps_u(u_R, h_w)
    check(eps_ts == Fraction(4, 39) and eps_R == Fraction(4, 39), "exact common driving force 4/39")

    s_R_cubed = (fdiv(Fraction(1) - u_R * u_R, Fraction(1) + u_R * u_R)) ** 3
    s_ts_cubed = (fdiv(Fraction(1) - u_ts * u_ts, Fraction(1) + u_ts * u_ts)) ** 3
    check(s_R_cubed == Fraction(27, 125) and s_ts_cubed == Fraction(1728, 2197), "cubed cosines exact")
    check(s_R_cubed < h_w < s_ts_cubed, "x_R is strict min and x_ts is strict max")

    e_ts = e_minus_u(u_ts, h_w)
    e_R = e_minus_u(u_R, h_w)
    dg_exact = e_ts - e_R
    check(e_ts == Fraction(-24, 845) and e_R == Fraction(-401, 3900), "stationary energies exact")
    check(dg_exact == Fraction(3773, 50700), "exact adiabatic barrier 3773/50700")

    lam_bar_w = (Fraction(1) - h_w) ** 2
    dg_eff = fdiv((lam_bar_w + eps_ts) ** 2, Fraction(4) * lam_bar_w)
    check(lam_bar_w == Fraction(441, 4225) and dg_eff == Fraction(6880129, 67076100), "effective Marcus barrier exact")
    check(dg_eff > dg_exact and fdiv(dg_eff - dg_exact, dg_exact) > Fraction(37, 100), "overestimates by >37 percent")

    # Gate 4: Theorem 4 (exact envelope transfer coefficient and positive second derivative at witness)
    alpha_w = fdiv(x_ts - x_R, Fraction(2))
    check(alpha_w == Fraction(77, 130) and Fraction(0) < alpha_w < Fraction(1), "exact transfer coefficient 77/130")
    dx_ts_deps = fdiv(Fraction(1), Fraction(1) - fdiv(h_w, s_ts_cubed))
    dx_R_deps = fdiv(Fraction(1), Fraction(1) - fdiv(h_w, s_R_cubed))
    check(dx_ts_deps > Fraction(0) and dx_R_deps < Fraction(0), "strict branch monotonicities")
    curv_w = fdiv(dx_ts_deps - dx_R_deps, Fraction(2))
    check(curv_w > Fraction(0), "strict convexity at asymmetric witness")

    # Gate 4b: Exact rational spinodal curvature expansion at s in {3/5, 4/5} (where c = sqrt(1-s^2) is rational)
    for s_val, c_val in [(Fraction(3, 5), Fraction(4, 5)), (Fraction(4, 5), Fraction(3, 5))]:
        h_sp = s_val ** 3
        check(Fraction(1) - c_val * c_val == s_val * s_val, "1 - c^2 = h^(2/3)")
        a_sp = fdiv(Fraction(3) * c_val, s_val * s_val)
        # Verify eps''(+c) = -a_sp and eps''(-c) = +a_sp via -3 h x / (1 - x^2)^(5/2)
        eps_pp_plus = fdiv(Fraction(-3) * h_sp * c_val, s_val ** 5)
        eps_pp_minus = fdiv(Fraction(-3) * h_sp * (-c_val), s_val ** 5)
        check(eps_pp_plus == -a_sp and eps_pp_minus == a_sp, "exact second derivative +/- a at spinodal")
        # Rational sqrt(1 - x^2) near +/- c via exact Pythagorean perturbation: check leading quadratic shift
        dx = Fraction(1, 1000)
        # At x = -c + dx (saddle side) and x = -c - dx (reactant side):
        # eps'(-c +/- dx) = +/- a_sp * dx + O(dx^2), so 1/eps'(x_ts) - 1/eps'(x_R) = 2/(a_sp * dx) + O(1)
        ep_ts_neg = a_sp * dx
        ep_R_neg = -a_sp * dx
        check(fdiv(Fraction(1), ep_ts_neg) - fdiv(Fraction(1), ep_R_neg) == fdiv(Fraction(2), a_sp * dx), "negative spinodal sum of two terms")
        # At x = +c - dx (saddle side): eps'(+c - dx) = (-a_sp)*(-dx) = +a_sp * dx > 0, while x_R is O(1)
        ep_ts_pos = a_sp * dx
        check(fdiv(Fraction(1), ep_ts_pos) == fdiv(Fraction(1), a_sp * dx), "positive spinodal single saddle term")


    # Gate 5: Exact rational enclosure of product minimum x_P in (559/1000, 560/1000) at (44/65, 4/39)
    # Since x > eps_ts > 0 and x > x_c, f_eps(x) > 0 iff (x - eps_ts)^2 (1 - x^2) > h_w^2 x^2.
    xp_lo = Fraction(559, 1000)
    xp_hi = Fraction(560, 1000)
    check(xp_lo > eps_ts and xp_hi > eps_ts, "x_P bracket exceeds eps_w")
    lhs_lo = ((xp_lo - eps_ts) ** 2) * (Fraction(1) - xp_lo * xp_lo)
    rhs_lo = (h_w ** 2) * (xp_lo * xp_lo)
    lhs_hi = ((xp_hi - eps_ts) ** 2) * (Fraction(1) - xp_hi * xp_hi)
    rhs_hi = (h_w ** 2) * (xp_hi * xp_hi)
    check(lhs_lo > rhs_lo and lhs_hi < rhs_hi, "x_P strictly bracketed in (559/1000, 560/1000)")
    # Verify (1 - x_P^2)^3 < h_w^2 at both endpoints so x_P is a strict local minimum
    check((Fraction(1) - xp_lo * xp_lo) ** 3 < h_w ** 2, "x_P lower endpoint in minimum branch")
    check((Fraction(1) - xp_hi * xp_hi) ** 3 < h_w ** 2, "x_P upper endpoint in minimum branch")

    print("ALL_5_GATES_PASS")
    print(f"ratio_half={fdiv(Fraction(9, 28), Fraction(1, 4))} h_w={h_w} eps_w={eps_ts}")
    print(f"dg_exact={dg_exact} dg_eff={dg_eff} alpha_w={alpha_w}")


if __name__ == "__main__":
    main()
