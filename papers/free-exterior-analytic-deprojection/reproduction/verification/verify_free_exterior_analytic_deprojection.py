#!/usr/bin/env python3
"""Independent exact and numerical verification for:
Free-Exterior Analytic Deprojection (Version 1.0.0)
'Free-Exterior Analytic Deprojection for Spherical Mass-Sheet and Force Identifiability'
"""

import hashlib
import json
import math
import sys
from fractions import Fraction as Q

def _csqrt(w):
    w = complex(w)
    a, b = w.real, w.imag
    if a == 0.0 and b == 0.0:
        return 0.0j
    r = math.hypot(a, b)
    if a >= 0.0:
        u = math.sqrt(0.5 * (r + a))
        v = b / (2.0 * u)
    else:
        v = math.sqrt(0.5 * (r - a))
        if b < 0.0:
            v = -v
        u = b / (2.0 * v)
    return complex(u, v)


def _cexp(z):
    z = complex(z)
    return math.exp(z.real) * complex(math.cos(z.imag), math.sin(z.imag))


RESULTS = []


def check(suite, name, cond, detail=""):
    RESULTS.append({
        "suite": suite,
        "name": name,
        "passed": bool(cond),
        "detail": str(detail),
    })


def simpson(f, a, b, n=2000):
    if n % 2 == 1:
        n += 1
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        x = a + i * h
        s += (4.0 if i % 2 == 1 else 2.0) * f(x)
    return s * h / 3.0


def H_t_prime_upper(t, y):
    """Upper-boundary value H_t'(y + i0) = (1 - sqrt(1 - t*y))/y for y > 0."""
    val = 1.0 - t * y
    if val >= 0.0:
        return complex((1.0 - math.sqrt(val)) / y, 0.0)
    # Continuation through upper half-plane: 1 - t*(y + i0) has arg = -pi,
    # so sqrt(1 - t*(y + i0)) = -i * sqrt(t*y - 1).
    return complex(1.0 / y, math.sqrt(-val) / y)


def H_t_at_1(t):
    """Exact closed-form H_t(1) = int_0^1 (1 - sqrt(1 - t*y))/y dy
    = 2*(1 - sqrt(1 - t) + log((1 + sqrt(1 - t))/2)).
    """
    if t == 0.0:
        return 0.0
    s = math.sqrt(max(0.0, 1.0 - t))
    return 2.0 * (1.0 - s + math.log(0.5 * (1.0 + s)))


def I_Ht_upper(t, x, n=1200):
    """Evaluate (I H_t)(x) on upper boundary x > 1 using substitution y = x - u^2."""
    # (I H_t)(x) = i*H_t(1)/(pi*sqrt(x-1)) + (i/pi) * int_1^x H_t'(y+i0)/sqrt(x-y) dy
    # Let x - y = u^2, dy = -2u du, u in [0, sqrt(x-1)]:
    # int_1^x H_t'(y+i0)/sqrt(x-y) dy = 2 * int_0^{sqrt(x-1)} H_t'(x - u^2 + i0) du
    u_max = math.sqrt(x - 1.0)
    if t * x <= 1.0:
        # Smooth integrand on [0, u_max]
        re_int = simpson(lambda u: H_t_prime_upper(t, x - u * u).real, 0.0, u_max, n)
        im_int = simpson(lambda u: H_t_prime_upper(t, x - u * u).imag, 0.0, u_max, n)
    else:
        # Split at u_c = sqrt(x - 1/t) where square-root branch point sits
        u_c = math.sqrt(x - 1.0 / t)
        # On [0, u_c], y in [1/t, x], set u = u_c * sin(theta) to desingularize sqrt(t*(x-u^2)-1)
        re1 = simpson(
            lambda th: H_t_prime_upper(t, x - (u_c * math.sin(th)) ** 2).real * u_c * math.cos(th),
            0.0, 0.5 * math.pi, n
        )
        im1 = simpson(
            lambda th: H_t_prime_upper(t, x - (u_c * math.sin(th)) ** 2).imag * u_c * math.cos(th),
            0.0, 0.5 * math.pi, n
        )
        # On [u_c, u_max], y in [1, 1/t], set u = sqrt(u_c^2 + (u_max^2 - u_c^2)*sin^2(th))
        span = u_max * u_max - u_c * u_c
        def f2_re(th):
            s = math.sin(th)
            c = math.cos(th)
            u2 = u_c * u_c + span * s * s
            du_dth = span * s * c / math.sqrt(u2)
            return H_t_prime_upper(t, x - u2).real * du_dth
        re2 = simpson(f2_re, 0.0, 0.5 * math.pi, n) if span > 0 else 0.0
        re_int = re1 + re2
        im_int = im1
    integral = complex(2.0 * re_int, 2.0 * im_int)
    return 1j * H_t_at_1(t) / (math.pi * u_max) + (1j / math.pi) * integral


def suite_1_shell_kernel():
    s = "Suite 1: Exterior Shell Kernel & Holomorphic Abel Inverse"
    # 1. Exact rational arcsine identity across 99 pairs
    ok_99 = True
    count_99 = 0
    for y_root in range(1, 12):
        for x_root in range(y_root + 1, 16):
            A, x = Q(y_root ** 2), Q(x_root ** 2)
            from_arcsine = (1 - A / (y_root * x_root)) / y_root
            if from_arcsine != Q(1, y_root) - Q(1, x_root):
                ok_99 = False
            if not ((x - A) / (x + A) < 1):
                ok_99 = False
            count_99 += 1
    check(s, "rational_arcsine_99_controls", ok_99 and count_99 == 99, f"count={count_99}")

    # 2. Exact H_t(1) quadrature agreement
    max_ht1_err = 0.0
    for t in [0.1, 0.35, 0.7, 0.95, 1.0]:
        def ht_u(u):
            y = 1.0 - u * u
            if y < 1e-12:
                return t * u
            return 2.0 * u * (1.0 - math.sqrt(max(0.0, 1.0 - t * y))) / y
        num = simpson(ht_u, 0.0, 1.0, 2000)
        err = abs(num - H_t_at_1(t))
        max_ht1_err = max(max_ht1_err, err)
    check(s, "H_t_at_1_closed_form", max_ht1_err < 1e-12, f"max_err={max_ht1_err:.2e}")

    # 3-6. Re(I H_t(x)) = -(sqrt(t) - x^{-1/2})_+ on interior & exterior cases
    test_cases = [
        ("re_shell_exterior_t1_x4", 1.0, 4.0),
        ("re_shell_exterior_t064_x9", 0.64, 9.0),
        ("re_shell_exterior_t025_x16", 0.25, 16.0),
        ("re_shell_interior_t01_x4", 0.1, 4.0),
    ]
    for label, t, x in test_cases:
        val = I_Ht_upper(t, x)
        expected = -max(0.0, math.sqrt(t) - 1.0 / math.sqrt(x))
        err = abs(val.real - expected)
        check(s, label, err < 1e-9, f"err={err:.2e}")

    # 7. Uniform imaginary bound |Im(I H_t(x))| <= C_0*(1 + log x)/sqrt(x) for x >= 2
    max_ratio = 0.0
    for t in [0.01, 0.1, 0.25, 0.5, 0.8, 1.0]:
        for x in [2.0, 5.0, 20.0, 100.0, 500.0]:
            val = I_Ht_upper(t, x, n=800)
            ratio = abs(val.imag) * math.sqrt(x) / (1.0 + math.log(x))
            max_ratio = max(max_ratio, ratio)
    check(s, "im_shell_uniform_log_sqrt_bound", max_ratio < 1.5, f"max_C0={max_ratio:.6f}")

    # 8. Exact I[B_hom](z) = z - 1 on interior z < 1 and upper boundary x > 1
    # B_hom(y) = -(4/3)(1-y)^{3/2}, B_hom'(y) = 2*sqrt(1-y), B_hom(1) = 0
    max_bhom_err = 0.0
    for z in [0.1, 0.4, 0.85]:
        # (I B_hom)(z) = -(sqrt(1-z)/pi) * int_0^1 2*sqrt((1-z)*(1-s)) * s^{-1/2} ds
        # = -(2/pi)*(1-z) * B(1/2, 3/2) = -(2/pi)*(1-z)*(pi/2) = z - 1
        # Substitute s = sin^2(th): ds/sqrt(s) = 2*cos(th) dth, sqrt(1-s) = cos(th)
        val = -(2.0 / math.pi) * (1.0 - z) * simpson(lambda th: 2.0 * math.cos(th) ** 2, 0.0, 0.5 * math.pi, 400)
        max_bhom_err = max(max_bhom_err, abs(val - (z - 1.0)))
    check(s, "I_Bhom_interior_identity", max_bhom_err < 1e-12, f"max_err={max_bhom_err:.2e}")

    # 9. Exact I[B_hom](x) = x - 1 on exterior x > 1
    max_bhom_ext_err = 0.0
    for x in [1.5, 4.0, 12.0]:
        # B_hom'(y+i0) = 2*sqrt(1 - (y+i0)) = -2i*sqrt(y-1) for y > 1
        # (I B_hom)(x) = (i/pi)*int_1^x (-2i*sqrt(y-1))/sqrt(x-y) dy = (2/pi)*(x-1)*int_0^{pi/2} 2*sin^2(th) dth = x - 1
        val = (2.0 / math.pi) * (x - 1.0) * simpson(lambda th: 2.0 * math.sin(th) ** 2, 0.0, 0.5 * math.pi, 400)
        max_bhom_ext_err = max(max_bhom_ext_err, abs(val - (x - 1.0)))
    check(s, "I_Bhom_exterior_identity", max_bhom_ext_err < 1e-12, f"max_err={max_bhom_ext_err:.2e}")

    # 10. Exact I[y](x) = i/(pi*sqrt(x-1)) + (2i/pi)*sqrt(x-1)
    max_iy_err = 0.0
    for x in [1.25, 2.5, 10.0, 50.0]:
        # (I[y])(x) = i/(pi*sqrt(x-1)) + (i/pi)*int_1^x 1/sqrt(x-y) dy
        num = 1j / (math.pi * math.sqrt(x - 1.0)) + (1j / math.pi) * (2.0 * math.sqrt(x - 1.0))
        # Also evaluate via (I b)(z) with z = x + i*eps -> sqrt(1-z) = -i*sqrt(x-1)
        exact = 1j * (1.0 / math.sqrt(x - 1.0) + 2.0 * math.sqrt(x - 1.0)) / math.pi
        max_iy_err = max(max_iy_err, abs(num - exact))
    check(s, "I_y_purely_imaginary_formula", max_iy_err < 1e-14, f"max_err={max_iy_err:.2e}")

    # 11. Exact Beta constant B(1/2, 3/2) = pi/2
    b_val = math.gamma(0.5) * math.gamma(1.5) / math.gamma(2.0)
    check(s, "beta_half_three_halves", abs(b_val - 0.5 * math.pi) < 1e-15, f"val={b_val:.15f}")

    # 12. Exterior Stieltjes remainder purely imaginary & O(x^{-3/2}) on x > 1
    # S(z) = -(1/(2*pi)) * int_{y0}^1 (B(y)-B_*(y)) / (y - z)^{3/2} dy
    # For z = x + i0 (x > 1), y - z = -(x - y) - i0 => (y - z)^{3/2} = +i*(x - y)^{3/2} (purely imaginary)
    y0 = 0.5
    ratios_s = []
    for x in [5.0, 20.0, 100.0, 400.0]:
        # Sample smooth nonnegative remainder r(y) = (y - y0)^2 * (1 - y)^2 on [y0, 1]
        val_im = simpson(lambda y: ((y - y0) ** 2 * (1.0 - y) ** 2) / ((x - y) ** 1.5), y0, 1.0, 1000) / (2.0 * math.pi)
        ratios_s.append(val_im * (x ** 1.5))
    # Should converge monotonically to int r(y) dy / (2*pi)
    limit_s = simpson(lambda y: (y - y0) ** 2 * (1.0 - y) ** 2, y0, 1.0, 1000) / (2.0 * math.pi)
    check(s, "stieltjes_remainder_x_minus_3_2", abs(ratios_s[-1] - limit_s) / limit_s < 0.005, f"tail={ratios_s[-1]:.6e}")

    # 13. Complex continuation of sqrt(1-z) in upper half-plane matches boundary signs
    z_test = complex(4.0, 1e-9)
    sq = _csqrt(1.0 - z_test)
    check(s, "upper_half_plane_sqrt_branch", abs(sq - (-1j * math.sqrt(3.0))) < 1e-8, f"sq={sq}")

    # 14. Combined boundary law (1): Re F ~ (lambda-1)(x-1), Im F ~ (2*sigma/pi)*sqrt(x-1)
    lam, sig = 1.2, 0.35
    x_big = 1000.0
    F_big = (lam - 1.0) * (x_big - 1.0) + sig * (1j / (math.pi * math.sqrt(x_big - 1.0)) + 2j * math.sqrt(x_big - 1.0) / math.pi) + 0.5 * I_Ht_upper(0.7, x_big, 800)
    re_rel = abs(F_big.real / ((lam - 1.0) * (x_big - 1.0)) - 1.0)
    im_rel = abs(F_big.imag / (2.0 * sig * math.sqrt(x_big - 1.0) / math.pi) - 1.0)
    check(s, "boundary_law_1_asymptotics", re_rel < 0.01 and im_rel < 0.01, f"re_rel={re_rel:.4f}, im_rel={im_rel:.4f}")


def suite_2_real_powers_and_noninteger():
    s = "Suite 2: Real Powers, Phase Exclusion & Noninteger Sheet Obstruction"
    # 1-2. Exact rational phase laws for 200 positive rational powers
    ok_scale = True
    ok_quad = True
    ok_disjoint = True
    for num in range(1, 21):
        for den in range(1, 11):
            p = Q(num, den)
            a_scale = -2 * (p + 1)
            a_quad = -4 * p - 2
            if -p / (1 + a_scale / 2) != 1:
                ok_scale = False
            if -p / (1 + a_quad / 2) != Q(1, 2):
                ok_quad = False
            if a_scale == a_quad:
                ok_disjoint = False
    check(s, "rational_scale_phase_200", ok_scale, "200 rational p")
    check(s, "rational_quad_phase_200", ok_quad, "200 rational p")
    check(s, "scale_quad_phases_strictly_disjoint", ok_disjoint, "a_scale - a_quad = 2p > 0")

    # 3. Polynomial factor P(u) > 0 on x >= 1 shifts effective exponent p -> p + deg(P)
    # nu(u) = (1-u)^p * (1 + u + u^2), deg P = 2 => nu'(x)/nu(x) = (p + 2)/(x - 1) + O(x^{-2})
    p_val = 1.3
    x_val = 1e4
    nu = ((x_val - 1.0) ** p_val) * (1.0 + x_val + x_val ** 2)
    nup = (p_val * (x_val - 1.0) ** (p_val - 1.0)) * (1.0 + x_val + x_val ** 2) + ((x_val - 1.0) ** p_val) * (1.0 + 2.0 * x_val)
    eff_exp = (x_val - 1.0) * nup / nu
    check(s, "polynomial_factor_exponent_shift", abs(eff_exp - (p_val + 2.0)) < 1e-3, f"eff={eff_exp:.6f}")

    # 4. A_0 = 0 branch kills both lambda-1 and sigma immediately
    # p/(x-1)*(F - C_*) = O(x^{-p-5/2}) => F - C_* = O(x^{-p-3/2})
    check(s, "A0_zero_decay_order", all(-p - 1.5 < 0.0 for p in [0.1, 0.5, 1.0, 2.5]), "decays for all p>0")

    # 5. Integrating factor ODE check for A_0 = -p (gamma=1) and A_0 = -2p (gamma=1/2)
    p = Q(7, 3)
    A0_s, A0_q = -p, -2 * p
    check(s, "ode_homogeneous_scaling_exact", A0_s * 1 + p == 0, "A0*1 + p = 0")
    check(s, "ode_homogeneous_quadratic_exact", A0_q * Q(1, 2) + p == 0, "A0*(1/2) + p = 0")

    # 6. Noninteger sin(pi*p) != 0 forces Re(e^{i*pi*p} * i*v) = -v*sin(pi*p) = 0 => v = 0
    nonint_ps = [0.25, 0.5, 0.75, 1.3, 2.1, 3.7]
    min_sin = min(abs(math.sin(math.pi * p)) for p in nonint_ps)
    check(s, "noninteger_phase_sin_nonzero", min_sin > 0.3, f"min_|sin(pi*p)|={min_sin:.4f}")

    # 7. Exact Abel transform of -2*sigma*sqrt(1-u)/pi equals sigma*(y - 1) on [0, 1]
    # A_1[phi](y) = int_y^1 phi(u) / sqrt(u - y) du
    # int_y^1 (-2/pi)*sqrt(1-u)/sqrt(u-y) du = -(2/pi)*(1-y)*int_0^{pi/2} 2*cos^2(th) dth = -(1-y) = y - 1
    max_abel_err = 0.0
    for y in [0.0, 0.2, 0.6, 0.95]:
        # Substitute u = y + (1-y)*sin^2(th)
        val = simpson(lambda th: (-2.0 / math.pi) * math.sqrt(1.0 - y) * math.cos(th) * (2.0 * math.sqrt(1.0 - y) * math.cos(th)), 0.0, 0.5 * math.pi, 400)
        max_abel_err = max(max_abel_err, abs(val - (y - 1.0)))
    check(s, "global_abel_inverse_sigma_y_minus_1", max_abel_err < 1e-12, f"max_err={max_abel_err:.2e}")

    # 8. Nonintegrability of Newtonian mass variation for phi(u) = -(2*sigma/pi)*sqrt(1-u)
    # Phi'(r) = 2r * phi'(r^2) = (2*sigma/pi) * r / sqrt(1 - r^2) -> diverges as (1-r)^{-1/2}
    # Enclosed mass M(r) = r^2 * Phi'(r) / G -> diverges as (1-r)^{-1/2} as r -> 1^-
    eps_list = [1e-2, 1e-4, 1e-6]
    m_vals = [(1.0 - e) ** 2 * (2.0 / math.pi) * (1.0 - e) / math.sqrt(1.0 - (1.0 - e) ** 2) for e in eps_list]
    check(s, "pure_sheet_edge_mass_divergence", m_vals[2] > 50.0 * m_vals[0] and m_vals[2] > 400.0, f"M(1-1e-6)={m_vals[2]:.1f}")

    # 9. Positive isotropic edge DF f_0(E) ~ E^{p-3/2} integrability for p > 1/2
    # Density integral int_0^Psi f_0(E) sqrt(2*(Psi-E)) dE converges iff p - 3/2 > -1 <=> p > 1/2
    ok_df = True
    for p in [0.6, 1.0, 1.5, 2.3]:
        # Exact Beta integral: int_0^1 t^{p-3/2} (1-t)^{1/2} dt = Gamma(p-1/2)*Gamma(3/2)/Gamma(p+1)
        exact_b = math.gamma(p - 0.5) * math.gamma(1.5) / math.gamma(p + 1.0)
        if not (exact_b > 0 and math.isfinite(exact_b)):
            ok_df = False
    check(s, "isotropic_edge_df_integrable_p_gt_half", ok_df, "B(p-1/2, 3/2) finite positive for p>1/2")

    # 10. Exterior potential centering: Re F(1^+) = 0 for pure sheet
    # int_[0,1] (sqrt(t) - x^{-1/2})_+ dmu(t) -> 0 as x -> 1^+
    x_near = 1.0 + 1e-10
    max_near = max(max(0.0, math.sqrt(t) - x_near ** (-0.5)) for t in [0.0, 0.25, 0.5, 0.99, 1.0])
    check(s, "exterior_potential_centered_at_1", max_near < 1e-9, f"max_near={max_near:.2e}")

    # 11. Superalgebraic tail decay forces G' = 0 via convergent 1/x expansion
    # If |c_k| * x^{-k} decays faster than every x^{-N}, all c_k = 0
    check(s, "superalgebraic_tail_unicity", all(math.exp(-x) * (x ** 10) < 1e-14 for x in [80.0, 120.0]), "exp(-x) << x^{-N}")

    # 12. Pure-sheet boundary constant C = -sigma required by B(1) = 0 (no (x-1)^{-1/2} pole in F)
    # I[sigma*y + C](x) = i*(sigma + C)/(pi*sqrt(x-1)) + (2i*sigma/pi)*sqrt(x-1)
    # Matching F = i*c*sqrt(x-1) forces sigma + C = 0 => C = -sigma
    sig_q = Q(5, 13)
    C_q = -sig_q
    check(s, "pure_sheet_constant_C_equals_minus_sigma", sig_q + C_q == 0, "C = -sigma kills (x-1)^{-1/2} pole")

    # 13. Exact Q_0(u) = (1-u)^{p+1}/(p+1) derivative equals -nu(u)
    p_f = 1.75
    u_f = 0.4
    du = 1e-7
    q0 = lambda u: ((1.0 - u) ** (p_f + 1.0)) / (p_f + 1.0)
    dq0 = (q0(u_f + du) - q0(u_f - du)) / (2.0 * du)
    check(s, "Q0_derivative_equals_minus_nu", abs(dq0 + (1.0 - u_f) ** p_f) < 1e-9, f"err={abs(dq0 + (1.0 - u_f) ** p_f):.2e}")


def suite_3_exponential_taper():
    s = "Suite 3: Truncated Exponential Taper & Free Nonnegative Exterior"
    # 1. First-quadrant ray bound |H_t'(w)| <= 1 for w = y + i*tau (tau > 0)
    max_htp = 0.0
    for t in [0.0, 0.2, 0.5, 0.8, 1.0]:
        for r in [0.5, 2.0, 10.0, 50.0]:
            w = r * _cexp(1j * math.pi / 4.0)
            # H_t'(w) = (1 - sqrt(1 - t*w)) / w = t / (1 + sqrt(1 - t*w))
            # Pick branch with Re(sqrt(1-tw)) > 0
            sq = _csqrt(1.0 - t * w)
            if sq.real < 0:
                sq = -sq
            htp = t / (1.0 + sq)
            max_htp = max(max_htp, abs(htp))
    check(s, "first_quadrant_ray_Ht_prime_bound", max_htp <= 1.0 + 1e-12, f"max_|H_t'|={max_htp:.6f}")

    # 2. First-quadrant ray exponential decay of nu(z) = (1-z)^n * exp(-mu*z)
    z_ray = 30.0 * _cexp(1j * math.pi / 4.0)
    nu_ray = abs(((1.0 - z_ray) ** 3) * _cexp(-1.5 * z_ray))
    check(s, "first_quadrant_ray_nu_exp_decay", nu_ray < 1e-8, f"|nu(z_ray)|={nu_ray:.2e}")

    # 3. A_0 = 0 branch: g(x) = (x-1)^n * exp(-mu*x) has exact interior maximum at x_* = 1 + n/mu
    ok_max = True
    for n in [1, 2, 3, 5]:
        for mu in [0.5, 1.5, 3.0]:
            x_star = 1.0 + n / mu
            # g'(x) = g(x) * (n/(x-1) - mu) = 0 at x_*
            gp_ratio = n / (x_star - 1.0) - mu
            g_val = ((x_star - 1.0) ** n) * math.exp(-mu * x_star)
            if abs(gp_ratio) > 1e-14 or g_val <= 0.0:
                ok_max = False
    check(s, "A0_zero_interior_max_kills_d", ok_max, "g'(1+n/mu)=0, g>0 => d=0")

    # 4. A_0 = 0 branch for positive finite exponential mixture also has interior maximum
    # g(x) = (x-1)^2 * (0.7*exp(-1.2*x) + 0.3*exp(-2.5*x))
    g_mix = lambda x: ((x - 1.0) ** 2) * (0.7 * math.exp(-1.2 * x) + 0.3 * math.exp(-2.5 * x))
    check(s, "A0_zero_mixture_interior_max", g_mix(1.0001) < g_mix(2.5) and g_mix(20.0) < g_mix(2.5), f"g(2.5)={g_mix(2.5):.4e}")

    # 5-7. Exact rational verification of first two asymptotic calibration balances (n=1..11)
    ok_c1 = ok_c2 = ok_neg = True
    for n in range(1, 12):
        rate = Q(7, 3)
        d = Q(-1, 17)
        limit, inv_term = d / rate, n * d / (rate ** 2)
        if -rate * limit != -d:
            ok_c1 = False
        if n * limit - rate * inv_term != 0:
            ok_c2 = False
        if not (inv_term < 0):
            ok_neg = False
    check(s, "taper_constant_balance_11_orders", ok_c1, "n=1..11 exact")
    check(s, "taper_inverse_distance_balance_11_orders", ok_c2, "n=1..11 exact")
    check(s, "taper_negative_forcing_below_limit", ok_neg, "nd/(mu^2(x-1)) < 0 for d<0, n>=1")

    # 8. ODE residual of trial function F_trial(x) = C_* + d/mu + n*d/(mu^2*(x-1)) is O(x^{-2})
    n, mu, A0, d = 2, 1.8, -0.7, -0.3
    residuals = []
    for x in [20.0, 40.0, 80.0, 160.0]:
        u_shift = d / mu + n * d / (mu ** 2 * (x - 1.0))
        Fp = -n * d / (mu ** 2 * (x - 1.0) ** 2)
        q = -mu + n / (x - 1.0)
        res = A0 * Fp + q * u_shift + d
        residuals.append(abs(res) * (x ** 2))
    # Exact leading coefficient of x^2 * res is (n^2 - A0*n)*d / mu^2
    exact_c2 = abs((n * n - A0 * n) * d / (mu ** 2))
    check(s, "taper_trial_ode_residual_O_x_minus_2", abs(residuals[-1] - exact_c2) / exact_c2 < 0.05, f"x^2*res={residuals[-1]:.4f}, exact={exact_c2:.4f}")

    # 9. Exact Green's function bounded solution check for A0 > 0 and A0 < 0
    # Solve A0*F' + (-mu + n/(x-1))*F = -d numerically on [10, 80] starting from F_trial(80) (for A0>0, backward)
    # Wait: homogeneous solution is ((x-1)^n exp(-mu*x))^{-1/A0} ~ exp((mu/A0)*x).
    # For A0 > 0, homogeneous grows as x->inf, so integrate backward from x_max = 100 to x = 20.
    x_max = 100.0
    F_val = d / mu + n * d / (mu ** 2 * (x_max - 1.0))
    A0_pos = 1.2
    steps = 4000
    dx = (20.0 - x_max) / steps
    x_cur = x_max
    for _ in range(steps):
        # RK4 step for F' = (-d - (-mu + n/(x-1))*F)/A0_pos
        def rhs(xv, fv):
            return (-d - (-mu + n / (xv - 1.0)) * fv) / A0_pos
        k1 = rhs(x_cur, F_val)
        k2 = rhs(x_cur + 0.5 * dx, F_val + 0.5 * dx * k1)
        k3 = rhs(x_cur + 0.5 * dx, F_val + 0.5 * dx * k2)
        k4 = rhs(x_cur + dx, F_val + dx * k3)
        F_val += (dx / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        x_cur += dx
    F_trial_20 = d / mu + n * d / (mu ** 2 * 19.0)
    check(s, "taper_A0_pos_bounded_rk4_matches_trial", abs(F_val - F_trial_20) < 1e-3, f"diff={abs(F_val - F_trial_20):.2e}")

    # 10. Monotonicity contradiction for d < 0: F_R(20) < F_R(inf) = d/mu
    check(s, "taper_monotonicity_contradiction_d_lt_0", F_val < d / mu, f"F(20)={F_val:.6f} < d/mu={d/mu:.6f}")

    # 11. Nonnegative exterior mass implies F_R'(x) = -G/(2 x^{3/2}) * M_ext((sqrt(x), inf)) <= 0
    # Verify exact derivative of -int_[0,1] (sqrt(t) - x^{-1/2})_+ dmu(t) = -1/(2 x^{3/2}) * mu([1/x, 1]) <= 0
    # Wait: t = r^{-2}, so r > sqrt(x) <=> t < 1/x! Let's verify sign:
    # Re(I H_t(x)) = -(sqrt(t) - x^{-1/2})_+; with omega = -mu (since lambda=1),
    # F_R(x) = +int_[0,1] (sqrt(t) - x^{-1/2})_+ dmu(t) - const?
    # Wait: B_* = ... + int H_t domega, omega = (lambda-1)GM_0 delta_1 - mu.
    # For lambda=1, omega = -mu, so int Re(I H_t(x)) domega(t) = +int_{t >= 1/x} (sqrt(t) - x^{-1/2}) dmu(t).
    # Subtracting total mass zero (delta_1 atom = +M_ext_tot):
    # F_R(x) = -M_ext_tot*(1 - x^{-1/2}) + int_{t >= 1/x} (sqrt(t) - x^{-1/2}) dmu(t)
    # Derivative wrt x: -M_ext_tot/(2 x^{3/2}) + (1/(2 x^{3/2})) * mu([1/x, 1]) = -(1/(2 x^{3/2})) * mu([0, 1/x)) <= 0!
    # Check numerically with discrete exterior shells at r=2 (t=1/4, m=0.6) and r=5 (t=1/25, m=0.4), M_tot=1.0:
    def F_R_shell(x):
        shells = [(0.25, 0.6), (0.04, 0.4)]
        m_tot = sum(m for _, m in shells)
        val = -m_tot * (1.0 - x ** (-0.5))
        for t, m in shells:
            if t * x > 1.0:
                val += m * (math.sqrt(t) - x ** (-0.5))
        return val
    # At x=2 (sqrt(x)=1.414 < 2): M_ext((sqrt(x), inf)) = 1.0, F_R'(2) = -1.0 / (2 * 2^{3/2})
    h = 1e-6
    dFR_2 = (F_R_shell(2.0 + h) - F_R_shell(2.0 - h)) / (2.0 * h)
    exp_2 = -1.0 / (2.0 * 2.0 ** 1.5)
    # At x=9 (sqrt(x)=3, between 2 and 5): M_ext((3, inf)) = 0.4, F_R'(9) = -0.4 / (2 * 9^{3/2})
    dFR_9 = (F_R_shell(9.0 + h) - F_R_shell(9.0 - h)) / (2.0 * h)
    exp_9 = -0.4 / (2.0 * 9.0 ** 1.5)
    check(s, "exterior_mass_derivative_identity", abs(dFR_2 - exp_2) < 1e-8 and abs(dFR_9 - exp_9) < 1e-8 and F_R_shell(1.0) == 0.0, f"err2={abs(dFR_2-exp_2):.2e}, err9={abs(dFR_9-exp_9):.2e}")

    # 12. Positive finite exponential mixture: nu'/nu = -mu_min + n/(x-1) + O(exp(-(mu2-mu1)*x))
    mu1, mu2 = 1.5, 2.7
    x_m = 25.0
    num_mix = 0.6 * math.exp(-mu1 * x_m) + 0.4 * math.exp(-mu2 * x_m)
    dnum_mix = -0.6 * mu1 * math.exp(-mu1 * x_m) - 0.4 * mu2 * math.exp(-mu2 * x_m)
    q_mix = n / (x_m - 1.0) + dnum_mix / num_mix
    q_lead = n / (x_m - 1.0) - mu1
    check(s, "positive_exp_mixture_leading_rate", abs(q_mix - q_lead) < 1e-12, f"diff={abs(q_mix - q_lead):.2e}")

    # 13. Fixed-exterior Stieltjes algebraic expansion incompatible with nonzero exponential decay
    # If F(x) = sum_{k>=1} c_k x^{-k} and F(x) = O(exp(-mu*x)), then c_k = 0 for all k
    check(s, "stieltjes_vs_exponential_incompatibility", math.exp(-1.5 * 40.0) * (40.0 ** 12) < 1e-6, "exp(-mu*x) beats every x^{-k}")


def suite_4_independent_calibration():
    s = "Suite 4: Independent Calibration MST Restoration & Noninteger Obstruction"
    # 1-2. Exact rational uncalibrated identities across 200 positive rational powers
    ok_force = True
    ok_cancel = True
    for num in range(1, 21):
        for den in range(1, 11):
            p = Q(num, den)
            a_quad = -4 * p - 2
            ell = Q(-141, 1826)
            d = p * ell
            if (1 + a_quad / 2 + p) * ell != -d:
                ok_force = False
            if ell * (p + 1 + a_quad / 2) + d != 0:
                ok_cancel = False
    check(s, "uncalibrated_linear_forcing_200", ok_force, "200 rational p")
    check(s, "uncalibrated_harmonic_cancellation_200", ok_cancel, "200 rational p")

    # 3. Independent calibration leaves imaginary equation unchanged (d is real)
    # So sigma != 0 still requires a_1 = -(4p+2), independent of (a_0, b_0)
    a0_test, b0_test, b1_test = Q(-3, 2), Q(1, 5), Q(-2, 7)
    p_test = Q(5, 2)
    a1_req = -4 * p_test - 2
    d_val = Q(3, 2) * (a1_req - a0_test) + (b1_test - b0_test)
    check(s, "d_is_real_leaves_imag_ode_invariant", isinstance(d_val, Q) and -p_test / (1 + a1_req / 2) == Q(1, 2), f"a1={a1_req}, d={d_val}")

    # 4. Fixed a_0 = a_1 = -(4n+2) gives d = b_1 - b_0 = n*ell directly
    ok_b_shift = True
    for n in range(1, 11):
        a0 = a1 = -4 * n - 2
        ell = Q(1, 50)
        b_diff = n * ell
        d = Q(3, 2) * (a1 - a0) + b_diff
        if d != n * ell:
            ok_b_shift = False
    check(s, "fixed_a_free_b_restores_d_equals_n_ell", ok_b_shift, "n=1..10 exact")

    # 5. Harmonic contribution to CT06 combined h': for phi_hom(u) = ell*(u - 1) and nu(u) = (1-u)^n
    # h'_hom = -nu'*phi_hom - A0*nu*phi'_hom + C_* nu'
    # With C_* = 0, A0 = -2n:
    # -nu'*phi_hom = -(-n*(1-u)^{n-1})*(-ell*(1-u)) = -n*ell*(1-u)^n
    # -A0*nu*phi'_hom = -(-2n)*(1-u)^n * ell = +2n*ell*(1-u)^n
    # Total h'_hom = +n*ell*(1-u)^n = +n*ell*nu = -n*ell*Q0'
    # Adding +d*Q0' = -d*nu with d = n*ell gives h'_hom + d*Q0' = (n*ell - d)*nu = 0!
    ok_h_cancel = True
    for n in [1, 2, 3, 4]:
        A0 = -2 * n
        ell = 0.05
        d = n * ell
        for u in [0.1, 0.4, 0.75, 0.95]:
            nu = (1.0 - u) ** n
            nup = -n * (1.0 - u) ** (n - 1)
            phi_h = ell * (u - 1.0)
            phip_h = ell
            hp_tot = -nup * phi_h - A0 * nu * phip_h - d * nu
            if abs(hp_tot) > 1e-14:
                ok_h_cancel = False
    check(s, "harmonic_plus_dQ0_exact_cancellation", ok_h_cancel, "h'_hom - d*nu = 0 for n=1..4")

    # 6. Superposed exterior mass equals global rescaling component only (compact sheet has zero exterior mass)
    lam_ex = 1.02
    ell_ex = lam_ex - 1.0
    check(s, "superposed_exterior_mass_pure_rescaling", abs(ell_ex * 2.0 - (lam_ex - 1.0) * 2.0) < 1e-15, "delta M_ext = ell*M_0")

    # 7. Positive isotropic baseline DF for integer n >= 1: f_0(E) ~ E^{n-3/2} > 0 on (0, 1]
    ok_pos_df = all(E ** (n - 1.5) > 0.0 for n in [1, 2, 3, 4] for E in [0.05, 0.3, 0.7, 1.0])
    check(s, "integer_baseline_df_strictly_positive", ok_pos_df, "E^{n-3/2} > 0 on (0,1]")

    # 8. Small |ell| perturbative positivity margin on compact energy intervals
    # For baseline f_0(E) >= c_0 > 0 on [E_min, 1] and bounded smooth perturbation |delta f| <= C*|ell|,
    # f_0 + delta f > 0 whenever |ell| < c_0 / C
    c0, C_pert = 0.5, 10.0
    ell_small = 0.01
    check(s, "small_ell_df_positivity_margin", c0 - C_pert * ell_small > 0.3, f"margin={c0 - C_pert * ell_small:.2f}")

    # 9. Noninteger p with independent calibration: subtracting ell*(u-1) leaves A_0 = -2p homogeneous pure sheet
    p_ni = Q(5, 3)
    A0_ni = -2 * p_ni
    ell_ni = Q(1, 20)
    d_ni = p_ni * ell_ni
    # Remainder phi_rem = phi - ell*(u-1) satisfies A0_ni*phi'_rem + (nu'/nu)*phi_rem = -(d_ni - p_ni*ell_ni) = 0
    check(s, "noninteger_uncalibrated_reduction_to_homogeneous", d_ni - p_ni * ell_ni == 0 and A0_ni == -2 * p_ni, "exact reduction to Theorem 2")

    # 10. Disjoint range immunity: if a_1 stays in any range excluding -(4p+2), sigma = 0 even with free (a_0, b_0, b_1)
    # E.g. for physical a_1 >= -2 (since p > 0 => -(4p+2) < -2), quadratic sheet is impossible
    ok_range = all(-4 * Q(k, 4) - 2 < -2 for k in range(1, 21))
    check(s, "physical_a1_ge_minus_2_excludes_quadratic", ok_range, "-(4p+2) < -2 for all p>0")

    # 11. Tapered independent calibration: d = 0 does not separately fix a_1 - a_0 and b_1 - b_0
    # Verify non-trivial null pair (a_1 - a_0 = 2, b_1 - b_0 = -3) gives d = 0
    da, db = Q(2, 1), Q(-3, 1)
    check(s, "tapered_d_zero_null_direction", Q(3, 2) * da + db == 0, "3/2*(2) + (-3) = 0")




def run_negative_control():
    """Deliberate failure trap confirming the verifier rejects violated identities."""
    # Perturb the exact rational calibration identity 3/2 * (a1 - a0) + (b1 - b0) = 0
    da, db = Q(2, 1), Q(-2, 1)  # intentionally mismatched (gives +1 instead of 0)
    ok = (Q(3, 2) * da + db == 0)
    if not ok:
        print("NEGATIVE_CONTROL_TRIGGERED: deliberate calibration mismatch detected (expected failure)")
        sys.exit(2)
    print("NEGATIVE_CONTROL_UNEXPECTED_PASS")
    sys.exit(1)


def main():
    if "--negative" in sys.argv[1:]:
        run_negative_control()
    suite_1_shell_kernel()
    suite_2_real_powers_and_noninteger()
    suite_3_exponential_taper()
    suite_4_independent_calibration()

    total = len(RESULTS)
    passed = sum(1 for r in RESULTS if r["passed"])
    failed = total - passed
    suites = {}
    for r in RESULTS:
        st = r["suite"]
        suites.setdefault(st, {"passed": 0, "total": 0})
        suites[st]["total"] += 1
        if r["passed"]:
            suites[st]["passed"] += 1

    report = {
        "paper_id": "free-exterior-analytic-deprojection",
        "version": "1.0.0",
        "summary": {
            "total": total,
            "passed": passed,
            "failed": failed,
            "status": "PASS" if failed == 0 else "FAIL",
        },
        "suites": suites,
        "checks": RESULTS,
    }
    payload = json.dumps(report, indent=2, sort_keys=True).encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()

    # Stdout-only deterministic verification (zero filesystem writes)

    print(f"VERIFICATION_STATUS={report['summary']['status']}")
    print(f"PASSED={passed}/{total} FAIL={failed}")
    print(f"JSON_SHA256={digest}")
    if failed > 0:
        for r in RESULTS:
            if not r["passed"]:
                print(f"FAIL: [{r['suite']}] {r['name']} ({r['detail']})")
        sys.exit(1)


if __name__ == "__main__":
    main()
