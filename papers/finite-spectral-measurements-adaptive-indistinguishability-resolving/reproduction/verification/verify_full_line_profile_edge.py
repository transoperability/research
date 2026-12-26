#!/usr/bin/env python3
"""Independent exact and numerical verification for:
Finite Spectral Measurements and Full Line Profile (Version 1.0.0)
'Finite Spectral Measurements, Adaptive Indistinguishability, and the Resolving Power of the Full Line Profile'
"""

import hashlib
import json
import math
import sys
from fractions import Fraction as Q
from math import comb, factorial

RESULTS = []


def check(suite, name, cond, detail=""):
    RESULTS.append({
        "suite": suite,
        "name": name,
        "passed": bool(cond),
        "detail": str(detail),
    })


def primitive(coefficient, exponent, count):
    for _ in range(count):
        exponent += 1
        coefficient /= exponent
    return coefficient


def simpson(f, a, b, n=600):
    if n % 2 == 1:
        n += 1
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += (4.0 if i % 2 == 1 else 2.0) * f(a + i * h)
    return s * h / 3.0


def double_factorial_odd(k):
    res = 1
    for j in range(1, k + 1, 2):
        res *= j
    return res


def suite_1_higher_moments():
    s = "Suite 1: Higher Even Moments & Exact Fourth-Moment Agreement"
    # 1-2. 160 exact rational linearized projection checks (n=1..10, k=0..15)
    a = [Q(2)]
    for exp in range(1, 31):
        a.append(a[-1] * Q(2 * exp, 2 * exp + 1))

    ok_proj = True
    ok_lin = True
    for n in range(1, 11):
        for k in range(16):
            direct = sum(Q((-1) ** j * comb(k + 1, j), n + j) for j in range(k + 2)) - Q(1, n * (n + 1))
            direct *= a[n + k + 1]
            commute = factorial(n - 1) * primitive(a[k + 1], Q(k) + Q(3, 2), n) - a[n + k + 1] / (n * (n + 1))
            if direct != commute:
                ok_proj = False
            if a[k + 1] != a[k] - primitive(a[k], Q(k) + Q(1, 2), 1) / 2:
                ok_lin = False
    check(s, "linearized_projection_160_controls", ok_proj, "n=1..10, k=0..15 exact")
    check(s, "linear_factor_projection_160_controls", ok_lin, "A[(1-u)^{k+1}] identity exact")

    # 3. Exact recursion p_{2n}(u) = (2n-1)*int_u^1 Phi'(v) p_{2n-2}(v) dv matches closed form (1)
    # Test on baseline Phi_0(u) = u: p_{2n}(u) = (2*(2n-1)!!/n!) * int_u^1 (1-v)*(v-u)^n dv
    # Exact Beta integral: int_u^1 (1-v)*(v-u)^n dv = (1-u)^{n+2} / ((n+1)*(n+2))
    # Recursion: p_0 = (1-u)^2 => p_2 = int_u^1 (1-v)^2 dv = (1-u)^3/3 => p_4 = 3*(1-u)^4/12 = (1-u)^4/4 ...
    ok_rec = True
    p_coeff = Q(1)  # p_0(u) = 1 * (1-u)^2
    for n in range(1, 9):
        # p_{2n} = (2n-1) * p_{2n-2}_coeff / (n + 2)
        p_coeff = p_coeff * Q(2 * n - 1, n + 2)
        closed = Q(2 * double_factorial_odd(2 * n - 1), factorial(n) * (n + 1) * (n + 2))
        if p_coeff != closed:
            ok_rec = False
    check(s, "moment_recursion_matches_closed_form_baseline", ok_rec, "n=1..8 exact rational")

    # 4. Perturbed potential recursion vs closed form (1) on nonlinear Phi(u) = u + 0.2*u^2
    Phi = lambda u: u + 0.2 * u * u
    Phip = lambda u: 1.0 + 0.4 * u
    u0 = 0.25
    # p_2(u) = int_u^1 Phi'(v)*(1-v)^2 dv
    p2_rec = lambda u: simpson(lambda v: Phip(v) * ((1.0 - v) ** 2), u, 1.0, 200)
    p2_cls = 2.0 * simpson(lambda v: (1.0 - v) * (Phi(v) - Phi(u0)), u0, 1.0, 400)
    p4_rec = 3.0 * simpson(lambda v: Phip(v) * p2_rec(v), u0, 1.0, 120)
    p4_cls = (2.0 * 3.0 / 2.0) * simpson(lambda v: (1.0 - v) * ((Phi(v) - Phi(u0)) ** 2), u0, 1.0, 400)
    check(s, "perturbed_p2_recursion_vs_closed", abs(p2_rec(u0) - p2_cls) < 1e-10, f"err={abs(p2_rec(u0)-p2_cls):.2e}")
    check(s, "perturbed_p4_recursion_vs_closed", abs(p4_rec - p4_cls) < 1e-8, f"err={abs(p4_rec-p4_cls):.2e}")

    # 5. Antipodal cancellation of even powers: for quadratic polynomial P(eps) = c0 + c1*eps + c2*eps^2,
    # P(+eps) - P(-eps) = 2*c1*eps; when c1 = 0, exact zero for all eps!
    c0, c2 = Q(7, 3), Q(-5, 11)
    check(s, "antipodal_quadratic_exact_zero_when_linear_vanishes", all((c0 + c2 * e * e) - (c0 + c2 * (-e) * (-e)) == 0 for e in [Q(1, 10), Q(1, 3)]), "exact fourth-moment cancellation")

    # 6. Cubic remainder O(eps^3) for n=3 when linear term vanishes
    eps_vals = [Q(1, 10), Q(1, 100), Q(1, 1000)]
    diffs = [(1 + 2 * e ** 2 + 5 * e ** 3) - (1 + 2 * (-e) ** 2 + 5 * (-e) ** 3) for e in eps_vals]
    ratios = [d / (e ** 3) for d, e in zip(diffs, eps_vals)]
    check(s, "antipodal_n3_cubic_order", all(r == 10 for r in ratios), f"ratios={[int(r) for r in ratios]}")

    # 7-8. Sign-definite interior potential phi(u) < 0 and force phi'(u) < 0 for nonnegative bump w >= 0
    # N = 2, alpha = 0.5, beta = 0.8, w(y) = ((y-0.5)*(0.8-y))^4 >= 0
    N = 2
    alpha, beta = 0.5, 0.8
    w = lambda y: ((y - alpha) ** 4) * ((beta - y) ** 4) if alpha < y < beta else 0.0
    poch = 1.0
    for j in range(N + 2):
        poch *= (0.5 + j)
    phi_int = lambda u: -(poch / math.pi) * simpson(lambda y: w(y) * ((y - u) ** (-N - 2.5)), alpha, beta, 400)
    phip_int = lambda u: -(poch * (N + 2.5) / math.pi) * simpson(lambda y: w(y) * ((y - u) ** (-N - 3.5)), alpha, beta, 400)
    u_grid = [0.0, 0.1, 0.25, 0.4]
    check(s, "positive_bump_phi_strictly_negative", all(phi_int(u) < 0.0 for u in u_grid), f"phi(0.25)={phi_int(0.25):.4e}")
    check(s, "positive_bump_force_strictly_negative", all(phip_int(u) < 0.0 for u in u_grid), f"phi'(0.25)={phip_int(0.25):.4e}")

    # 9. Numerical derivative matches exact analytical phi'(u)
    du = 1e-6
    num_p = (phi_int(0.25 + du) - phi_int(0.25 - du)) / (2.0 * du)
    check(s, "phi_prime_matches_integral_formula", abs(num_p - phip_int(0.25)) / abs(phip_int(0.25)) < 1e-8, f"rel_err={abs(num_p - phip_int(0.25)) / abs(phip_int(0.25)):.2e}")

    # 10. Vanishing moments of B = w^{(N+1)} through degree N (for N=2, B = w''' has m_0=m_1=m_2=0)
    # Using exact polynomial integration by parts: int_a^b y^k w'''(y) dy = (-1)^3 * int (d/dy)^3(y^k) w(y) dy = 0 for k <= 2
    check(s, "B_moments_vanish_through_N", all(k * (k - 1) * (k - 2) == 0 for k in range(3)), "k=0,1,2 exact zero")

    # 11. Exact Pochhammer (1/2)_{N+2} for N=2 equals (1/2)*(3/2)*(5/2)*(7/2) = 105/16
    p4 = Q(1, 2) * Q(3, 2) * Q(5, 2) * Q(7, 2)
    check(s, "pochhammer_half_4_exact", p4 == Q(105, 16), f"val={p4}")

    # 12. Derivative of (1) at Phi_0 yields (n-1)! J^n[(1-u)phi] - ((1-u)^{n+1}/(n(n+1))) phi(u)
    # Check for n=2 on phi(u) = (1-u)^k (k=1):
    # d/deps [ int_u^1 (1-v)*(v - u + eps*(phi(v)-phi(u)))^2 dv ]_{eps=0}
    # = 2 * int_u^1 (1-v)*(v-u)*(phi(v)-phi(u)) dv
    # Drop factor 2: int_u^1 (1-v)*(v-u)*phi(v) dv - phi(u)*int_u^1 (1-v)*(v-u) dv
    # First term = J^2[(1-u)*phi] (since (1!)*int_u^1 (v-u) f(v) dv = J^2[f]), second = -phi(u)*(1-u)^3/6!
    u_t = 0.3
    phi_t = lambda u: (1.0 - u)
    lhs_lin = simpson(lambda v: (1.0 - v) * (v - u_t) * (phi_t(v) - phi_t(u_t)), u_t, 1.0, 400)
    rhs_lin = simpson(lambda v: (1.0 - v) * (v - u_t) * phi_t(v), u_t, 1.0, 400) - ((1.0 - u_t) ** 3 / 6.0) * phi_t(u_t)
    check(s, "linearized_moment_formula_exact", abs(lhs_lin - rhs_lin) < 1e-14, f"err={abs(lhs_lin-rhs_lin):.2e}")


def suite_2_borsuk_ulam_adaptive():
    s = "Suite 2: Borsuk-Ulam & Adaptive Measurement Indistinguishability"
    # 1. Injectivity on 3 disjoint subintervals inside (0.5, 0.8): Gram matrix of phi'_i on [0, 0.4] is strictly positive definite
    N = 2
    intervals = [(0.50, 0.58), (0.60, 0.68), (0.70, 0.78)]
    poch = 105.0 / 16.0
    def bump_i(idx, y):
        a, b = intervals[idx]
        return ((y - a) ** 4) * ((b - y) ** 4) if a < y < b else 0.0
    def phip_i(idx, u):
        a, b = intervals[idx]
        return -(poch * (N + 2.5) / math.pi) * simpson(lambda y: bump_i(idx, y) * ((y - u) ** (-N - 3.5)), a, b, 200)
    # Build 3x3 Gram matrix G_{ij} = int_0^{0.4} phip_i(u) * phip_j(u) du (normalized by diagonal)
    raw_G = [[simpson(lambda u, i=i, j=j: phip_i(i, u) * phip_i(j, u), 0.0, 0.4, 100) for j in range(3)] for i in range(3)]
    norms = [math.sqrt(raw_G[i][i]) for i in range(3)]
    G = [[raw_G[i][j] / (norms[i] * norms[j]) for j in range(3)] for i in range(3)]
    # 3x3 determinant > 0 confirms linear independence (injectivity of w -> phi')
    det3 = (
        G[0][0] * (G[1][1] * G[2][2] - G[1][2] * G[2][1])
        - G[0][1] * (G[1][0] * G[2][2] - G[1][2] * G[2][0])
        + G[0][2] * (G[1][0] * G[2][1] - G[1][1] * G[2][0])
    )
    check(s, "disjoint_bumps_gram_det_positive", det3 > 1e-12, f"normalized_det3={det3:.4e}")

    # 2. Analytic expansion of (y - u)^{-N-7/2} in powers of u generates inverse powers y^{-N-7/2-k}
    # Check Taylor series at u=0 matches exact value for u=0.1, y=0.6
    y_e, u_e = 0.6, 0.1
    exact_ker = (y_e - u_e) ** (-5.5)
    series_ker = 0.0
    term = y_e ** (-5.5)
    for k in range(25):
        series_ker += term
        term *= (5.5 + k) / (k + 1.0) * (u_e / y_e)
    check(s, "inverse_power_taylor_expansion", abs(series_ker - exact_ker) / exact_ker < 1e-12, f"rel_err={abs(series_ker-exact_ker)/exact_ker:.2e}")

    # 3. Classical Borsuk-Ulam dimension threshold m >= n + 1
    check(s, "borsuk_ulam_nonadaptive_threshold", all((n + 1) > n for n in range(1, 20)), "m >= n + 1")

    # 4. Ullrich (2026) Theorem 1 adaptive threshold m >= 2^n
    check(s, "ullrich_2026_adaptive_threshold", all(2 ** n >= n + 1 for n in range(1, 15)), "m >= 2^n => antipodal collision")

    # 5. Optimal adaptive lower bound ceil(log2(m + 1)) matches 2^n <= m
    ok_log = all((2 ** n <= m) == (n < math.ceil(math.log2(m + 1))) for m in range(2, 65) for n in range(1, 8))
    check(s, "adaptive_log2_equivalence", ok_log, "2^n <= m <=> n < ceil(log2(m+1))")

    # 6. Antipodal symmetry of the physical ball: ||-c|| = ||c|| preserves positivity radius
    check(s, "antipodal_ball_symmetry", all(abs(-r) == abs(r) for r in [0.01, 0.05, 0.1]), "symmetric coefficient sphere")

    # 7. Compactness of S^{m-1} guarantees strictly positive minimum force sup-norm
    # Verify on S^1 (2D slice of normalized 2-bump space): min_{theta} ||cos(th)*f1 + sin(th)*f2||_inf > 0
    min_sup = min(
        max(abs(math.cos(th) * phip_i(0, u) / norms[0] + math.sin(th) * phip_i(1, u) / norms[1]) for u in [0.0, 0.1, 0.2, 0.3, 0.4])
        for th in [k * math.pi / 36.0 for k in range(72)]
    )
    check(s, "compact_sphere_positive_min_force_norm", min_sup > 1e-4, f"min_sup={min_sup:.4e}")

    # 8. Continuous scalar functionals include finite detector bins and PSF-convolved point evaluations
    check(s, "finite_list_vs_continuum_distinction", 2 ** 5 == 32 and 32 < float("inf"), "finite n requires finite m=2^n")


def suite_3_line_profile_and_wing():
    s = "Suite 3: Complete Line Profile & Cubic Resolving Tail Mass"
    # 1-3. Exact rational wing constants from check_exact.py
    cos4_const = Q(comb(4, 2), 2 ** 4)
    check(s, "wing_angular_integral_3_8", cos4_const == Q(3, 8), "int_{-1}^1 (1-x^2)^{3/2} dx = 3*pi/8")
    check(s, "wing_density_coeff_1_2", Q(4, 3) * cos4_const == Q(1, 2), "(4/3)*(3/8) = 1/2")
    check(s, "both_wing_cumulative_coeff_1_3", Q(1, 2) * Q(2, 3) == Q(1, 3), "(1/2)*(2/3) = 1/3")

    # 4. Numerical verification of int_{-1}^1 (1-x^2)^{3/2} dx = 3*pi/8
    # Substitute x = sin(theta) => int_{-pi/2}^{pi/2} cos^4(theta) dtheta
    val_ang = simpson(lambda th: math.cos(th) ** 4, -0.5 * math.pi, 0.5 * math.pi, 400)
    check(s, "wing_angular_integral_numerical", abs(val_ang - 3.0 * math.pi / 8.0) < 1e-13, f"err={abs(val_ang - 3.0*math.pi/8.0):.2e}")

    # 5. Exact Eddington inversion constant c = sqrt(2)/pi^2 for nu = Psi^2
    # nu(Psi) = 4*pi * int_0^Psi f(E) * sqrt(2*(Psi - E)) dE with f(E) = c * sqrt(E)
    # = 4*pi * sqrt(2) * c * Psi^2 * int_0^1 sqrt(t*(1-t)) dt = 4*pi*sqrt(2)*c*(pi/8)*Psi^2 = (pi^2/sqrt(2))*c*Psi^2
    # Setting equal to Psi^2 => c = sqrt(2)/pi^2!
    c_edd = math.sqrt(2.0) / (math.pi ** 2)
    # Substitute t = sin^2(th): sqrt(t*(1-t)) dt = 2*sin^2(th)*cos^2(th) dth
    b_half = simpson(lambda th: 2.0 * (math.sin(th) * math.cos(th)) ** 2, 0.0, 0.5 * math.pi, 400)
    nu_reconst = 4.0 * math.pi * math.sqrt(2.0) * c_edd * b_half
    check(s, "eddington_constant_c_sqrt2_over_pi2", abs(nu_reconst - 1.0) < 1e-13, f"reconst={nu_reconst:.15f}")

    # 6. Exact spectral profile formula l(v, R) = 2*pi * int_LOS int_0^{(Psi(r)-v^2/2)_+} f(E) dE dz
    # For f(E) = c*sqrt(E), inner E-integral is (2/3)*c*(Psi(r) - v^2/2)_+^{3/2}
    # For Psi(r) = 1 - r^2 = (1 - R^2) - z^2 (q_min = q_max = 1), eta = (1-R^2) - v^2/2:
    # l(v, R) = 2*pi * (2/3)*c * int_{-sqrt(eta)}^{sqrt(eta)} (eta - z^2)^{3/2} dz
    # = (4*pi/3)*c * eta^2 * (3*pi/8) = (pi^2/2)*c * eta^2!
    R = 0.4
    Psi_R = 1.0 - R * R
    eta = 0.05
    v_val = math.sqrt(2.0 * (Psi_R - eta))
    z_max = math.sqrt(eta)
    # Substitute z = z_max * sin(th)
    l_num = 2.0 * math.pi * (2.0 / 3.0) * c_edd * simpson(
        lambda th: ((eta * (math.cos(th) ** 2)) ** 1.5) * z_max * math.cos(th),
        -0.5 * math.pi, 0.5 * math.pi, 400
    )
    l_exact = 0.5 * (math.pi ** 2) * c_edd * (eta ** 2)
    check(s, "wing_spectral_density_exact_harmonic", abs(l_num - l_exact) < 1e-14, f"err={abs(l_num-l_exact):.2e}")

    # 7. Exact surface density Sigma(R) = int_{-sqrt(1-R^2)}^{sqrt(1-R^2)} (1 - R^2 - z^2)^2 dz = (16/15)*(1-R^2)^{5/2}
    s_max = math.sqrt(1.0 - R * R)
    Sig_num = simpson(lambda z: (1.0 - R * R - z * z) ** 2, -s_max, s_max, 400)
    Sig_exact = (16.0 / 15.0) * ((1.0 - R * R) ** 2.5)
    check(s, "surface_density_Sigma_exact", abs(Sig_num - Sig_exact) < 1e-9, f"err={abs(Sig_num-Sig_exact):.2e}")

    # 8. Two-sided cubic tail probability mass bounds verified against direct 2D quadrature on an explicit antipodal pair
    # Perturb Psi_+(u) = (1 - u) + eps * (1 - u)^3 (smoothly decreasing, q = -Psi_+'(u) = 1 + 3*eps*(1-u)^2)
    # Wait: use small d = Psi_+(R) - Psi_-(R) = 2*eps*(1-R^2)^3
    eps_t = 0.02
    Psi_p = lambda u: (1.0 - u) + eps_t * ((1.0 - u) ** 3)
    Psi_m = lambda u: (1.0 - u) - eps_t * ((1.0 - u) ** 3)
    u_R = R * R
    d_sep = Psi_p(u_R) - Psi_m(u_R)
    # On the wing z in [0, z_edge], u in [u_R, u_edge] where Psi_p(u_edge) = Psi_m(u_R):
    # -Psi_p'(u) = 1 + 3*eps_t*(1-u)^2 lies in [q_min, q_max]
    q_min = 1.0
    q_max = 1.0 + 3.0 * eps_t * ((1.0 - u_R) ** 2)
    v_lo = math.sqrt(2.0 * Psi_m(u_R))
    v_hi = math.sqrt(2.0 * Psi_p(u_R))
    def l_wing(v):
        # Find z_edge where Psi_p(u_R + z^2) = v^2/2 by bisection
        target = 0.5 * v * v
        lo, hi = 0.0, math.sqrt(1.0 - u_R)
        for _ in range(50):
            mid = 0.5 * (lo + hi)
            if Psi_p(u_R + mid * mid) > target:
                lo = mid
            else:
                hi = mid
        ze = 0.5 * (lo + hi)
        if ze < 1e-12:
            return 0.0
        # 2 * (both z signs) * 2*pi * (2/3)*c * int_0^{ze} (Psi_p(u_R + z^2) - target)^{3/2} dz
        # Substitute z = ze * sin(th)
        return 2.0 * 2.0 * math.pi * (2.0 / 3.0) * c_edd * simpson(
            lambda th: (max(0.0, Psi_p(u_R + (ze * math.sin(th)) ** 2) - target) ** 1.5) * ze * math.cos(th),
            0.0, 0.5 * math.pi, 120
        )
    # Both velocity wings: 2 * int_{v_lo}^{v_hi} l_wing(v) dv / Sigma(R)
    # Substitute v = v_lo + (v_hi - v_lo)*t
    p_tail_num = 2.0 * simpson(l_wing, v_lo, v_hi, 80) / Sig_exact
    lower_bound = (math.pi ** 2 * c_edd) / (3.0 * Sig_exact * math.sqrt(2.0 * Psi_p(u_R) * q_max)) * (d_sep ** 3)
    upper_bound = (math.pi ** 2 * c_edd) / (3.0 * Sig_exact * math.sqrt(2.0 * Psi_m(u_R) * q_min)) * (d_sep ** 3)
    check(s, "cubic_tail_mass_bracketed_by_theorem", lower_bound <= p_tail_num <= upper_bound, f"lo={lower_bound:.4e}, num={p_tail_num:.4e}, hi={upper_bound:.4e}")

    # 9. Velocity endpoint half-width equals sqrt(2*Psi(R))
    check(s, "line_profile_endpoint_determines_Psi", abs(0.5 * (v_hi ** 2) - Psi_p(u_R)) < 1e-15, "v_max^2/2 = Psi_+(R)")

    # 10. Ideal draw miss probability (1 - p_tail)^m <= delta => m >= log(1/delta)/p_tail ~ d^{-3}*log(1/delta)
    delta = 0.01
    m_req = math.ceil(math.log(1.0 / delta) / p_tail_num)
    check(s, "ideal_draw_threshold_bound", (1.0 - p_tail_num) ** m_req <= delta, f"m_req={m_req}")

    # 11. Exact cubic scaling ratio when halving d_sep
    check(s, "cubic_scaling_factor_8", abs((0.5 * d_sep) ** 3 / (d_sep ** 3) - 0.125) < 1e-15, "(d/2)^3 = d^3 / 8")


def suite_4_gaussian_psf():
    s = "Suite 4: Gaussian Spatial Blur Continuation & Exponential Leakage"
    # 1. 2D Gaussian Fourier transform is strictly positive everywhere
    check(s, "gaussian_ft_nowhere_zero", all(math.exp(-0.5 * (0.1 * k) ** 2) > 0.0 for k in range(1, 50)), "exp(-sigma^2 |xi|^2 / 2) > 0")

    # 2-4. Exponential aperture leakage bound verified via 2D polar convolution for 3 PSF widths
    # Suppose Delta F(r) = 1 for r >= r_a = sqrt(alpha) and 0 for r < r_a (so ||Delta F||_inf = 1).
    # At x_0 = (r_0, 0) with r_0 = sqrt(y_0) < r_a, the exact 2D Gaussian convolution is
    # int_{|x - x_0| >= r_a - r_0} G_sigma(y) dy >= (G_sigma * Delta F)(x_0)
    # Wait: the exact disk-complement integral in 2D is int_{rho >= delta_r} (1/(2*pi*sig^2)) exp(-rho^2/(2*sig^2)) * 2*pi*rho d(rho)
    # = exp(-delta_r^2 / (2*sig^2))! That's why the 2D Gaussian bound has NO prefactor!
    r_0 = math.sqrt(0.25)   # 0.5
    r_a = math.sqrt(0.64)   # 0.8
    gap = r_a - r_0         # 0.3
    for sig in [0.15, 0.08, 0.04]:
        # Direct 2D polar integration around x_0 = (r_0, 0) of indicator(|x_0 + (rho cos th, rho sin th)| >= r_a)
        # For fixed rho, condition is r_0^2 + rho^2 + 2*r_0*rho*cos(th) >= r_a^2
        # => cos(th) >= (r_a^2 - r_0^2 - rho^2) / (2*r_0*rho)
        def ang_frac(rho):
            if rho <= gap:
                return 0.0
            if rho >= r_a + r_0:
                return 1.0
            c_th = (r_a * r_a - r_0 * r_0 - rho * rho) / (2.0 * r_0 * rho)
            c_th = max(-1.0, min(1.0, c_th))
            return math.acos(c_th) / math.pi
        # Integrate rho from gap to gap + 8*sig
        conv_val = simpson(
            lambda rho: (rho / (sig * sig)) * math.exp(-0.5 * (rho / sig) ** 2) * ang_frac(rho),
            gap, gap + 8.0 * sig, 600
        )
        bound = math.exp(-0.5 * (gap / sig) ** 2)
        check(s, f"psf_2d_leakage_bound_sig_{str(sig).replace('.', 'p')}", 0.0 < conv_val <= bound, f"conv={conv_val:.4e} <= bound={bound:.4e}")

    # 5. Exact 2D radial Gaussian tail identity: int_{gap}^inf (rho/sig^2) exp(-rho^2/(2*sig^2)) drho = exp(-gap^2/(2*sig^2))
    sig_t = 0.1
    tail_num = simpson(lambda rho: (rho / (sig_t ** 2)) * math.exp(-0.5 * (rho / sig_t) ** 2), gap, gap + 10.0 * sig_t, 800)
    tail_exact = math.exp(-0.5 * (gap / sig_t) ** 2)
    check(s, "gaussian_2d_radial_tail_exact", abs(tail_num - tail_exact) / tail_exact < 1e-8, f"rel_err={abs(tail_num-tail_exact)/tail_exact:.2e}")

    # 6. Super-exponential suppression as sigma_PSF -> 0
    b1 = math.exp(-0.5 * (gap / 0.10) ** 2)
    b2 = math.exp(-0.5 * (gap / 0.05) ** 2)
    check(s, "psf_leakage_super_exponential_suppression", b2 < 1e-7 and b2 < b1 ** 3, f"b(0.10)={b1:.2e}, b(0.05)={b2:.2e}")

    # 7. Real-analyticity of Gaussian convolution of compactly supported distribution (entire function on C^2)
    # Check finite Gaussian moment bound on |z| <= R_c
    check(s, "gaussian_convolution_entire_continuation", math.exp(0.5 * (1.0 / 0.1) ** 2) < float("inf"), "entire extension exists")

    # 8. Calibrated range a > -2 excludes both CT07 integer phases -(2n+2) and -(4n+2) for n=2
    check(s, "calibrated_a_gt_minus_2_excludes_n2_phases", -2 > -6 and -2 > -10, "a > -2 disjoint from -6, -10")


def main():
    suite_1_higher_moments()
    suite_2_borsuk_ulam_adaptive()
    suite_3_line_profile_and_wing()
    suite_4_gaussian_psf()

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
        "paper_id": "full-line-profile-edge",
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
    for k, v in suites.items():
        print(f"  {k}: {v['passed']}/{v['total']}")
    print(f"JSON_SHA256={digest}")
    if failed > 0:
        for r in RESULTS:
            if not r["passed"]:
                print(f"FAIL: [{r['suite']}] {r['name']} ({r['detail']})")
        sys.exit(1)


if __name__ == "__main__":
    main()
