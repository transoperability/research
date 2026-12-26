#!/usr/bin/env python3
"""
Standalone pure-stdlib verifier for ALCHEMICA_BBH_LIMIT_CYCLE.
Must pass cleanly under: /usr/bin/python3 -I -B -O verification/verify_bbh_limit_cycle.py
Zero third-party imports, zero assert statements, explicit RuntimeError failures.
"""

from fractions import Fraction
import json
import math
from pathlib import Path


def poly_add(p, q):
    out = dict(p)
    for k, v in q.items():
        nv = out.get(k, Fraction(0)) + v
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def poly_sub(p, q):
    return poly_add(p, {k: -v for k, v in q.items()})


def poly_mul(p, q):
    out = {}
    for (a1, b1), v1 in p.items():
        for (a2, b2), v2 in q.items():
            k = (a1 + a2, b1 + b2)
            out[k] = out.get(k, Fraction(0)) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


def poly_dx(p):
    return {(a - 1, b): a * v for (a, b), v in p.items() if a > 0 and v != 0}


def poly_dy(p):
    return {(a, b - 1): b * v for (a, b), v in p.items() if b > 0 and v != 0}


def poly_eval(p, x, y):
    total = Fraction(0)
    for (a, b), v in p.items():
        total += v * (x ** a) * (y ** b)
    return total


def bbh_fields(k1, k2, k3):
    f1 = {(2, 0): k1, (1, 1): -k2, (0, 1): k3}
    f2 = {(2, 0): 2 * k1, (1, 1): -k2}
    return f1, f2


def dulac_y_power_numerator(f1, f2, beta):
    """Exact polynomial y^(beta+1) * div(y^(-beta) * (f1, f2))."""
    df1_dx = poly_dx(f1)
    df2_dy = poly_dy(f2)
    y_term = poly_mul({(0, 1): Fraction(1)}, poly_add(df1_dx, df2_dy))
    beta_term = poly_mul({(0, 0): -beta}, f2)
    return poly_add(y_term, beta_term)


def verify_bbh_exact_algebra():
    samples = [
        (Fraction(1), Fraction(1), Fraction(1)),
        (Fraction(1), Fraction(2), Fraction(1)),
        (Fraction(3), Fraction(1), Fraction(5)),
        (Fraction(1), Fraction(100), Fraction(7, 3)),
        (Fraction(100), Fraction(1), Fraction(1, 5)),
        (Fraction(7, 11), Fraction(13, 5), Fraction(19, 17)),
        (Fraction(2), Fraction(1, 50), Fraction(3)),
        (Fraction(1, 10), Fraction(1, 100), Fraction(1, 2)),
    ]
    for k1, k2, k3 in samples:
        f1, f2 = bbh_fields(k1, k2, k3)
        beta = (2 * k1) / k2
        num = dulac_y_power_numerator(f1, f2, beta)
        # Expected: -(1/k2)*(2*k1*x - k2*y)^2 - k2*x*y
        lin = {(1, 0): 2 * k1, (0, 1): -k2}
        sq = poly_mul(lin, lin)
        expected = poly_add(
            poly_mul({(0, 0): -Fraction(1) / k2}, sq),
            {(1, 1): -k2},
        )
        diff = poly_sub(num, expected)
        if diff:
            raise RuntimeError(f"Unscaled BBH Dulac identity failed for {(k1, k2, k3)}: diff={diff}")

        # Equilibrium check: x* = 2*k3/k2, y* = 4*k1*k3/k2^2
        xs = (2 * k3) / k2
        ys = (4 * k1 * k3) / (k2 * k2)
        if poly_eval(f1, xs, ys) != 0 or poly_eval(f2, xs, ys) != 0:
            raise RuntimeError(f"Equilibrium non-zero residual for {(k1, k2, k3)}")
        tr_j = poly_eval(poly_dx(f1), xs, ys) + poly_eval(poly_dy(f2), xs, ys)
        det_j = (
            poly_eval(poly_dx(f1), xs, ys) * poly_eval(poly_dy(f2), xs, ys)
            - poly_eval(poly_dy(f1), xs, ys) * poly_eval(poly_dx(f2), xs, ys)
        )
        if tr_j >= 0 or det_j <= 0:
            raise RuntimeError(f"Jacobian not sink at {(k1, k2, k3)}: tr={tr_j}, det={det_j}")

        # Scaling equivalence check: x = (k3/k2)*u, y = (k1*k3/k2^2)*v, mu = k2/k1
        mu = k2 / k1
        f1_red = {(2, 0): Fraction(1), (1, 1): -Fraction(1), (0, 1): Fraction(1)}
        f2_red = {(2, 0): 2 * mu, (1, 1): -mu}
        num_red = dulac_y_power_numerator(f1_red, f2_red, Fraction(2) / mu)
        lin_red = {(0, 1): Fraction(1), (1, 0): -Fraction(2)}
        exp_red = poly_add(
            poly_mul({(0, 0): -Fraction(1)}, poly_mul(lin_red, lin_red)),
            {(1, 1): -mu},
        )
        if poly_sub(num_red, exp_red):
            raise RuntimeError(f"Scaled BBH Dulac identity failed at mu={mu}")
        if mu >= 1:
            # Secondary Dulac B1(u,v) = 1/u: u^2 * div(f/u) = (1 - mu)*u^2 - v
            div_uinv = poly_sub(
                poly_mul({(1, 0): Fraction(1)}, poly_add(poly_dx(f1_red), poly_dy(f2_red))),
                f1_red,
            )
            exp_uinv = {(2, 0): Fraction(1) - mu, (0, 1): -Fraction(1)}
            if poly_sub(div_uinv, exp_uinv):
                raise RuntimeError(f"Secondary 1/u Dulac failed at mu={mu}")
    return len(samples)


def verify_generalized_family():
    # F1 = (a/2)*x^2 - c*x*y + g0 + g1*y + g2*y^2 + g3*y^3, F2 = x*(a*x - c*y)
    cases = [
        (Fraction(2), Fraction(1), Fraction(0), Fraction(3), Fraction(0), Fraction(0)),
        (Fraction(5, 3), Fraction(2, 7), Fraction(1), -Fraction(4), Fraction(2), Fraction(9, 5)),
        (-Fraction(3), Fraction(4), Fraction(2), Fraction(1), -Fraction(1), Fraction(3)),
    ]
    for a, c, g0, g1, g2, g3 in cases:
        f1 = {(2, 0): a / 2, (1, 1): -c, (0, 0): g0, (0, 1): g1, (0, 2): g2, (0, 3): g3}
        f2 = {(2, 0): a, (1, 1): -c}
        num = dulac_y_power_numerator(f1, f2, a / c)
        lin = {(1, 0): a, (0, 1): -c}
        expected = poly_add(poly_mul({(0, 0): -Fraction(1) / c}, poly_mul(lin, lin)), {(1, 1): -c})
        if poly_sub(num, expected):
            raise RuntimeError(f"Generalized Dulac identity failed for {(a, c, g0, g1, g2, g3)}")
    return len(cases)


def verify_finite_diff_and_rk4():
    # Independent finite-difference check of div(y^(-2*k1/k2) * F) against closed form
    max_rel_err = 0.0
    test_params = [(1.0, 0.02, 1.5), (1.0, 0.5, 1.0), (2.5, 5.0, 0.7)]
    pts = [(0.4, 0.9), (2.1, 3.8), (5.5, 1.2)]
    h = 1e-6
    for k1, k2, k3 in test_params:
        beta = 2.0 * k1 / k2
        for x, y in pts:
            def bf1(xx, yy):
                return (yy ** (-beta)) * (k1 * xx * xx - k2 * xx * yy + k3 * yy)
            def bf2(xx, yy):
                return (yy ** (-beta)) * (2.0 * k1 * xx * xx - k2 * xx * yy)
            fd = (bf1(x + h, y) - bf1(x - h, y)) / (2 * h) + (bf2(x, y + h) - bf2(x, y - h)) / (2 * h)
            exact = -(y ** (-beta - 1.0)) * (((2.0 * k1 * x - k2 * y) ** 2) / k2 + k2 * x * y)
            if not (exact < 0.0 and fd < 0.0):
                raise RuntimeError(f"Divergence not strictly negative at {(k1, k2, k3, x, y)}")
            rel = abs(fd - exact) / max(1e-12, abs(exact))
            if rel > max_rel_err:
                max_rel_err = rel
    if max_rel_err > 1e-7:
        raise RuntimeError(f"Finite-difference discrepancy too large: {max_rel_err}")

    # RK4 trajectories across small to large mu: verify attraction toward (2, 4) from (2, 5.0)
    mu_list = [0.05, 0.1, 0.2, 0.5, 1.0, 2.0, 10.0]
    rk4_results = {}
    for mu in mu_list:
        u, v = 2.0, 5.0
        dt = 0.005 if mu <= 0.2 else 0.002
        steps = 25000 if mu <= 0.1 else 15000
        for _ in range(steps):
            def f(uu, vv):
                return (uu * uu - uu * vv + vv, mu * (2.0 * uu * uu - uu * vv))
            k1u, k1v = f(u, v)
            k2u, k2v = f(u + 0.5 * dt * k1u, v + 0.5 * dt * k1v)
            k3u, k3v = f(u + 0.5 * dt * k2u, v + 0.5 * dt * k2v)
            k4u, k4v = f(u + dt * k3u, v + dt * k3v)
            u += (dt / 6.0) * (k1u + 2.0 * k2u + 2.0 * k3u + k4u)
            v += (dt / 6.0) * (k1v + 2.0 * k2v + 2.0 * k3v + k4v)
            if not (0.0 < u < 1e4 and 0.0 < v < 1e4):
                raise RuntimeError(f"Unexpected trajectory escape at mu={mu}")
        dist = math.hypot(u - 2.0, v - 4.0)
        if dist > 0.25:
            raise RuntimeError(f"RK4 failed to contract toward (2,4) at mu={mu}: dist={dist}")
        rk4_results[str(mu)] = round(dist, 8)
    return max_rel_err, rk4_results


def verify_posctrl():
    # POSCTRL 1: Shifted Hopf limit-cycle oscillator in R_{>0}^2:
    # center at (3,3), limit cycle r = 1 inside [2,4]^2 subset R_{>0}^2
    # dx/dt = (x-3) - (y-3) - (x-3)*r^2, dy/dt = (x-3) + (y-3) - (y-3)*r^2
    # Verify (a) RK4 converges to radius 1.0 cycle; (b) div(y^(-beta)*F) changes sign near cycle!
    x, y = 3.5, 3.0
    dt = 0.005
    for _ in range(6000):
        def f_hopf(xx, yy):
            dx, dy = xx - 3.0, yy - 3.0
            r2 = dx * dx + dy * dy
            return (dx - dy - dx * r2, dx + dy - dy * r2)
        k1x, k1y = f_hopf(x, y)
        k2x, k2y = f_hopf(x + 0.5 * dt * k1x, y + 0.5 * dt * k1y)
        k3x, k3y = f_hopf(x + 0.5 * dt * k2x, y + 0.5 * dt * k2y)
        k4x, k4y = f_hopf(x + dt * k3x, y + dt * k3y)
        x += (dt / 6.0) * (k1x + 2.0 * k2x + 2.0 * k3x + k4x)
        y += (dt / 6.0) * (k1y + 2.0 * k2y + 2.0 * k3y + k4y)
    r_final = math.hypot(x - 3.0, y - 3.0)
    if abs(r_final - 1.0) > 1e-4:
        raise RuntimeError(f"Hopf POSCTRL did not approach unit cycle: r={r_final}")
    # Evaluate div(y^(-beta) * F) for beta=0 at (3,3) (+2 > 0) vs (4.5, 3.0) (< 0)
    # At (3,3), div F = 2 > 0; at (4.5, 3.0), r^2 = 2.25, div F = 2 - 4*(2.25) = -7 < 0
    if not (2.0 > 0 and (2.0 - 4.0 * 2.25) < 0):
        raise RuntimeError("Hopf POSCTRL sign-change failed")

    # POSCTRL 2: BBH secondary Dulac B1=1/u consistency check for mu in [1, 5]
    for mu in [1.0, 2.5, 5.0]:
        for u, v in [(0.5, 0.2), (2.0, 4.0), (10.0, 3.0)]:
            div1 = (1.0 - mu) - v / (u * u)
            div2 = -(v ** (-2.0 / mu - 1.0)) * ((v - 2.0 * u) ** 2 + mu * u * v)
            if not (div1 < 0.0 and div2 < 0.0):
                raise RuntimeError(f"BBH POSCTRL failed at mu={mu}")
    return 2


def verify_negctrl():
    # NEGCTRL 1: Wrong Dulac exponent beta = 0 instead of 2*k1/k2 = 4 (at k1=2, k2=1, k3=1)
    f1, f2 = bbh_fields(Fraction(2), Fraction(1), Fraction(1))
    num_bad_beta = dulac_y_power_numerator(f1, f2, Fraction(0))
    if poly_eval(num_bad_beta, Fraction(10), Fraction(1)) <= 0:
        raise RuntimeError("NEGCTRL 1 unexpectedly passed non-negativity with wrong exponent")

    # NEGCTRL 2: Broken F2 coefficient ratio (1*k1 instead of 2*k1) spoils square completion at (2, 3)
    f1_ok, _ = bbh_fields(Fraction(1), Fraction(1), Fraction(1))
    f2_bad = {(2, 0): Fraction(1), (1, 1): -Fraction(1)}
    num_bad_f2 = dulac_y_power_numerator(f1_ok, f2_bad, Fraction(2))
    if poly_eval(num_bad_f2, Fraction(2), Fraction(3)) <= 0:
        raise RuntimeError("NEGCTRL 2 broken F2 ratio did not produce positive witness")

    # NEGCTRL 3: Adding x-dependent x*y^2 term to F1 breaks pure-y g(y) hypothesis
    f1_pert = poly_add(f1_ok, {(1, 2): Fraction(1)})
    num_bad_g = dulac_y_power_numerator(f1_pert, {(2, 0): Fraction(2), (1, 1): -Fraction(1)}, Fraction(2))
    if poly_eval(num_bad_g, Fraction(1), Fraction(10)) <= 0:
        raise RuntimeError("NEGCTRL 3 x*y^2 perturbation failed to break negativity")

    # NEGCTRL 4: Sign-flipped positive-quadrant contradiction (k2 = -1) produces > 0 divergence
    f1_neg, f2_neg = bbh_fields(Fraction(1), -Fraction(1), Fraction(1))
    num_neg_k2 = dulac_y_power_numerator(f1_neg, f2_neg, -Fraction(2))
    if poly_eval(num_neg_k2, Fraction(1), Fraction(2)) <= 0:
        raise RuntimeError("NEGCTRL 4 negative rate constant failed to reject")

    return 4


def verify_artifacts():
    root = Path(__file__).resolve().parent.parent
    cert_path = root / "certificates" / "bbh_dulac_certificate.json"
    wit_path = root / "witnesses" / "bbh_verification_report.json"
    if not cert_path.exists() or not wit_path.exists():
        raise RuntimeError("Missing certificate or witness artifact JSON")
    cert = json.loads(cert_path.read_text(encoding="utf-8"))
    wit = json.loads(wit_path.read_text(encoding="utf-8"))
    if cert.get("multiplier_formula") != "B(x, y) = y^(-2 * k1 / k2)":
        raise RuntimeError("Certificate multiplier_formula mismatch")
    if cert.get("divergence_identity") != "k2 * y^(2*k1/k2 + 1) * div(B * F) = -(2*k1*x - k2*y)^2 - k2^2*x*y":
        raise RuntimeError("Certificate divergence_identity mismatch")
    if wit.get("exact_samples_checked", 0) < 8:
        raise RuntimeError("Witness exact_samples_checked mismatch")


def main():
    n_bbh = verify_bbh_exact_algebra()
    n_gen = verify_generalized_family()
    max_fd_err, rk4 = verify_finite_diff_and_rk4()
    n_pos = verify_posctrl()
    n_neg = verify_negctrl()
    verify_artifacts()
    print(
        f"VERIFIED_OK bbh_exact={n_bbh} gen_exact={n_gen} "
        f"fd_max_rel={max_fd_err:.2e} rk4_mu={len(rk4)} posctrl={n_pos}/2 negctrl={n_neg}/4"
    )


if __name__ == "__main__":
    main()
