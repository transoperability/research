#!/usr/bin/env python3
"""
Exact Rational Pure-Python Verifier for Multiphase Chiral Deracemization,
Discrete Wet-Dry Odds Law, and Open-Flow 6-State Uniqueness
(Jia, Gong, and Wu, arXiv:2611.10725v2, Sections V.1, S6.1, S6.2).

Pure integer/Fraction arithmetic (zero floats, zero ast.Div, zero asserts).
Supports standard certification mode and `--negative` adversarial rejection mode.
"""

from fractions import Fraction
import sys


def fdiv(a, b):
    """Exact Fraction division without floating-point or `/` operator."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    if fb.numerator == 0:
        raise ZeroDivisionError("Zero denominator in fdiv")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def isqrt_floor_int(n):
    """Exact integer floor square root of non-negative integer n."""
    if n < 0:
        raise ValueError("Negative integer in isqrt_floor_int")
    if n == 0:
        return 0
    lo = 0
    hi = 1
    while hi * hi <= n:
        hi = hi * 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid * mid <= n:
            lo = mid
        else:
            hi = mid
    return lo


def sqrt_interval(q, scale):
    """Return exact rational (lo, hi) with lo <= sqrt(q) <= hi and hi - lo <= 1/scale."""
    target = (q.numerator * scale * scale) // q.denominator
    r = isqrt_floor_int(target)
    lo = Fraction(r, scale)
    if lo * lo == q:
        return lo, lo
    hi = Fraction(r + 1, scale)
    return lo, hi


def exp_pos_interval(x, terms):
    """
    Rigorous rational interval (lo, hi) containing exp(x) for 0 <= x < terms.
    Lower bound: partial sum up to `terms`.
    Upper bound: partial sum + next term * 1 / (1 - x / (terms + 1)).
    """
    if x < 0:
        raise ValueError("exp_pos_interval requires x >= 0")
    s = Fraction(1, 1)
    term = Fraction(1, 1)
    for k in range(1, terms + 1):
        term = fdiv(term * x, k)
        s = s + term
    next_term = fdiv(term * x, terms + 1)
    ratio = fdiv(x, terms + 2)
    if ratio >= 1:
        raise ValueError("Insufficient terms for geometric remainder bound")
    rem = fdiv(next_term, 1 - ratio)
    return s, s + rem


def fail(msg):
    sys.stderr.write("VERIFY_FAIL: " + msg + "\n")
    sys.exit(1)


def check(cond, msg, counter):
    if not cond:
        fail(msg)
    counter[0] = counter[0] + 1


def verify_part1_regime2(counter):
    """Part I: Regime II 4-state nonlinear reduction, 3D invariant prism, and spectral laws."""
    # 1. Nonlinear reduction identities across 120 rational states
    kex_list = [Fraction(9, 20), Fraction(1, 1), Fraction(3, 2)]
    krac_list = [Fraction(5, 2), Fraction(1, 4)]
    ceq_list = [Fraction(7, 400), Fraction(1, 10)]
    beta_list = [Fraction(286, 625), Fraction(4, 5)]
    states = [
        (Fraction(17, 1000), Fraction(18, 1000), Fraction(6, 10), Fraction(3, 10)),
        (Fraction(15, 1000), Fraction(21, 1000), Fraction(8, 10), Fraction(1, 10)),
        (Fraction(1, 50), Fraction(1, 50), Fraction(5, 10), Fraction(4, 10)),
        (Fraction(12, 1000), Fraction(25, 1000), Fraction(9, 10), Fraction(5, 100)),
        (Fraction(3, 100), Fraction(2, 100), Fraction(4, 10), Fraction(5, 10)),
    ]
    for kex in kex_list:
        for krac in krac_list:
            for ceq in ceq_list:
                for beta in beta_list:
                    for cL, cD, nL, nD in states:
                        S = nL + nD
                        fL = fdiv(nL, S)
                        fD = fdiv(nD, S)
                        phi = fL - fD
                        cplus = fdiv(cL + cD, 2)
                        dc = cL - cD
                        JL = kex * (fL * fdiv(cL, ceq) - fL * (1 - beta * fD * (fL - fD)))
                        JD = kex * (fD * fdiv(cD, ceq) - fD * (1 - beta * fL * (fD - fL)))
                        dS = JL + JD
                        dS_expected = kex * (fdiv(cplus + fdiv(phi * dc, 2), ceq) - 1)
                        S_dphi = (JL - JD) - phi * (JL + JD)
                        S_dphi_expected = fdiv(kex, 2) * (1 - phi * phi) * (fdiv(dc, ceq) + beta * phi)
                        dDelta = (-JL - krac * (cL - cD) + JL) - (-JD - krac * (cD - cL) + JD)
                        check(
                            dS == dS_expected and S_dphi == S_dphi_expected and dDelta == -2 * krac * dc,
                            "Regime II exact nonlinear reduction mismatch",
                            counter,
                        )

    # 2. 3D Trapping Prism P_+ boundary inward-normal certificates across 80 configurations
    for kex in [Fraction(9, 20), Fraction(2, 1)]:
        for krac in [Fraction(5, 2), Fraction(1, 5)]:
            for ceq in [Fraction(7, 400), Fraction(1, 20)]:
                for beta in [Fraction(286, 625), Fraction(9, 10)]:
                    for phi in [Fraction(1, 10), Fraction(1, 3), Fraction(1, 2), Fraction(3, 4), Fraction(9, 10)]:
                        # Face 1: z = 0, dc = -ceq*beta*phi/2 < 0 => dz > 0
                        dc1 = -fdiv(ceq * beta * phi, 2)
                        dz1 = -fdiv(kex, 2 * ceq) * (Fraction(0, 1) + fdiv(phi * dc1, 2))
                        # Face 2: z = ceq*beta*phi^2/2, dc = -ceq*beta*phi/2 => dz <= 0 and dphi >= 0
                        z2 = fdiv(ceq * beta * phi * phi, 2)
                        dz2 = -fdiv(kex, 2 * ceq) * (z2 + fdiv(phi * dc1, 2))
                        dphi2 = fdiv(dc1, ceq) + beta * phi
                        # Face 3: dc = 0, z = ceq*beta*phi^2/4 >= 0 => ddc < 0
                        z3 = fdiv(ceq * beta * phi * phi, 4)
                        ddc3 = -kex * (phi * fdiv(z3, ceq) + fdiv(beta * phi * (1 - phi * phi), 2))
                        # Face 4: dc = -ceq*beta*phi, z = ceq*beta*phi^2/4 => ddc >= 2*krac*ceq*beta*phi > 0
                        dc4 = -ceq * beta * phi
                        ddc4 = -2 * krac * dc4 - kex * (
                            phi * fdiv(z3, ceq) + fdiv(dc4, 2 * ceq) + fdiv(beta * phi * (1 - phi * phi), 2)
                        )
                        floor4 = 2 * krac * ceq * beta * phi
                        check(
                            dz1 > 0 and dz2 <= 0 and dphi2 >= 0 and ddc3 < 0 and ddc4 >= floor4 and floor4 > 0,
                            "Regime II 3D prism boundary certificate failed",
                            counter,
                        )

    # 3. Exact rational Euler trajectory check from 4 eutectic starts (5 exact unrounded steps each = 20 checks)
    M0 = Fraction(1, 1)
    ceq = Fraction(7, 400)
    S0 = M0 - 2 * ceq
    kex = Fraction(9, 20)
    krac = Fraction(5, 2)
    beta = Fraction(286, 625)
    dt = Fraction(1, 100)
    for ee0 in [Fraction(1, 10), Fraction(1, 5), Fraction(1, 2), Fraction(4, 5)]:
        cL = ceq
        cD = ceq
        nL = fdiv((1 + ee0) * M0, 2) - ceq
        nD = fdiv((1 - ee0) * M0, 2) - ceq
        prev_phi = fdiv(nL - nD, nL + nD)
        prev_Delta = (cL - cD) + (nL - nD)
        for step in range(1, 6):
            S = nL + nD
            fL = fdiv(nL, S)
            fD = fdiv(nD, S)
            JL = kex * (fL * fdiv(cL, ceq) - fL * (1 - beta * fD * (fL - fD)))
            JD = kex * (fD * fdiv(cD, ceq) - fD * (1 - beta * fL * (fD - fL)))
            cL_n = cL + dt * (-JL - krac * (cL - cD))
            cD_n = cD + dt * (-JD - krac * (cD - cL))
            nL_n = nL + dt * JL
            nD_n = nD + dt * JD
            cL, cD, nL, nD = cL_n, cD_n, nL_n, nD_n
            S_new = nL + nD
            phi_new = fdiv(nL - nD, S_new)
            z_new = fdiv(cL + cD, 2) - ceq
            dc_new = cL - cD
            Delta_new = dc_new + (nL - nD)
            in_prism = (
                cL + cD + nL + nD == M0
                and 0 < phi_new < 1
                and -ceq * beta * phi_new < dc_new < 0
                and 0 <= z_new <= fdiv(ceq * beta * phi_new * phi_new, 2)
                and phi_new > prev_phi
                and (step == 1 or Delta_new > prev_Delta)
            )
            check(in_prism, "Regime II exact rational Euler trajectory violated prism", counter)
            prev_phi = phi_new
            prev_Delta = Delta_new

    # 4. Racemic Jacobian spectral brackets & 4x4 homochiral spectrum (60 configs + paper benchmark)
    def det4x4(mat):
        # Exact Bareiss/cofactor determinant of 4x4 Fraction matrix
        def det3(m):
            return (
                m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
                - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
            )
        total = Fraction(0, 1)
        for col in range(4):
            sub = [[mat[r][c] for c in range(4) if c != col] for r in range(1, 4)]
            sign = 1 if (col % 2 == 0) else -1
            total = total + sign * mat[0][col] * det3(sub)
        return total

    # 50 physical (B > C) + 10 supercritical (C > B) configurations
    phys_params = [
        (Fraction(9, 20), Fraction(5, 2), Fraction(7, 400), Fraction(193, 200), Fraction(286, 625)),
        (Fraction(1, 1), Fraction(1, 2), Fraction(1, 20), Fraction(9, 10), Fraction(1, 2)),
        (Fraction(5, 1), Fraction(1, 10), Fraction(1, 50), Fraction(24, 25), Fraction(3, 5)),
        (Fraction(1, 10), Fraction(10, 1), Fraction(1, 10), Fraction(4, 5), Fraction(1, 4)),
        (Fraction(2, 1), Fraction(3, 1), Fraction(1, 40), Fraction(19, 20), Fraction(7, 10)),
    ]
    lam_probes = [Fraction(-5, 1), Fraction(-1, 1), Fraction(-1, 10), Fraction(0, 1), Fraction(1, 3), Fraction(2, 1), Fraction(7, 2), Fraction(11, 3), Fraction(-3, 7), Fraction(4, 5)]
    for kex_p, krac_p, ceq_p, S0_p, beta_p in phys_params:
        A = 2 * krac_p
        B = fdiv(kex_p, 2 * ceq_p)
        C = fdiv(kex_p * beta_p, 2 * S0_p)
        K = fdiv(kex_p, ceq_p)
        H = fdiv(kex_p * beta_p, S0_p)
        def chi(x):
            return x * x + (A + B - C) * x - A * C
        l_lo = fdiv(A * C, A + B)
        l_hi = fdiv(A * C, A + B - C)
        l_ceil = fdiv(A * C, B - C)
        for lam in lam_probes:
            M_hom = [
                [lam + K + krac_p, -krac_p, Fraction(0, 1), H],
                [-krac_p, lam + krac_p, Fraction(0, 1), -H],
                [-K, Fraction(0, 1), lam, -H],
                [Fraction(0, 1), Fraction(0, 1), Fraction(0, 1), lam + H],
            ]
            d4 = det4x4(M_hom)
            d4_exp = lam * (lam + H) * (lam * lam + (2 * krac_p + K) * lam + krac_p * K)
            check(
                B > C
                and chi(l_lo) < 0
                and chi(l_hi) > 0
                and chi(C) > 0
                and chi(l_ceil) > 0
                and l_lo < l_hi < C
                and l_hi < l_ceil
                and d4 == d4_exp,
                "Regime II physical spectral check failed",
                counter,
            )

    # 10 supercritical (C > B, i.e., beta > S0 / ceq) configurations
    for idx in range(1, 11):
        kex_s = Fraction(idx, 2)
        krac_s = Fraction(1, idx + 1)
        ceq_s = Fraction(1, 10)
        S0_s = Fraction(4, 5)
        beta_s = Fraction(9 + idx, 1)  # > S0/ceq = 8
        A_s = 2 * krac_s
        B_s = fdiv(kex_s, 2 * ceq_s)
        C_s = fdiv(kex_s * beta_s, 2 * S0_s)
        chi_cb = (C_s - B_s) * (C_s - B_s) + (A_s + B_s - C_s) * (C_s - B_s) - A_s * C_s
        check(C_s > B_s and chi_cb == -A_s * B_s and chi_cb < 0, "Supercritical C > B check failed", counter)

    # Exact benchmark certificate for arXiv:2611.10725v2 S6.2
    A0 = 2 * krac
    B0 = fdiv(kex, 2 * ceq)
    C0 = fdiv(kex * beta, 2 * S0)
    l_qssa = fdiv(A0 * C0, A0 + B0)
    l_up = fdiv(A0 * C0, A0 + B0 - C0)
    l_hom_abs = 2 * C0
    check(
        fdiv(B0, A0) == Fraction(18, 7)
        and fdiv(S0, ceq) == Fraction(386, 7)
        and Fraction(29874, 1000000) < l_qssa < l_up < Fraction(30054, 1000000)
        and l_hom_abs == Fraction(5148, 24125)
        and l_hom_abs > 7 * l_up,
        "Regime II S6.2 benchmark exact numbers failed",
        counter,
    )


def verify_part2_wetdry(counter):
    """Part II: Exact discrete wet-dry odds law, all-N sandwich, and continuum sign-reversal."""
    # 1. Exact single-step odds multiplier and invariance/overshoot iff (80 pairs)
    rhos_good = [Fraction(1, 100), Fraction(1696, 101696), Fraction(1, 10), Fraction(1, 4), Fraction(2, 5), Fraction(1, 2)]
    rhos_bad = [Fraction(3, 5), Fraction(3, 4), Fraction(9, 10), Fraction(11, 20)]
    us = [Fraction(1, 20), Fraction(1, 5), Fraction(1, 2), Fraction(7, 10), Fraction(4, 5), Fraction(9, 10), Fraction(19, 20), Fraction(99, 100)]
    for rho in rhos_good:
        for u in us:
            u1 = fdiv(u, 1 - rho * (1 - u * u))
            O0 = fdiv(u * u, 1 - u * u)
            O1 = fdiv(u1 * u1, 1 - u1 * u1)
            mult = fdiv(O1, O0)
            mult_exp = fdiv(1, (1 - rho) * (1 - rho) - rho * rho * u * u)
            check(0 < u1 < 1 and mult == mult_exp, "Discrete wet-dry good-rho odds check failed", counter)
    for rho in rhos_bad:
        u_crit = fdiv(1 - rho, rho)
        for u in us:
            u1 = fdiv(u, 1 - rho * (1 - u * u))
            check((u1 > 1) == (u > u_crit), "Discrete wet-dry overshoot iff failed", counter)

    # 2. All-N geometric odds sandwich across 6 values of rho in (0, 1/2) and N = 1..6 (36 exact checks)
    for rho in [Fraction(1, 100), Fraction(1696, 101696), Fraction(1, 10), Fraction(1, 4), Fraction(2, 5), Fraction(49, 100)]:
        u = Fraction(1, 10)
        O0 = fdiv(u * u, 1 - u * u)
        lo_den = Fraction(1, 1)
        hi_den = Fraction(1, 1)
        for _ in range(1, 7):
            u = fdiv(u, 1 - rho * (1 - u * u))
            lo_den = lo_den * (1 - rho) * (1 - rho)
            hi_den = hi_den * (1 - 2 * rho)
            ON = fdiv(u * u, 1 - u * u)
            check(0 < u < 1 and fdiv(O0, lo_den) <= ON <= fdiv(O0, hi_den), "All-N wet-dry sandwich failed", counter)

    # 3. Exact rational certification of continuum sign-reversal 1 - 2*rho < exp(-2*rho/(1-rho)) < (1-rho)^2
    #    plus explicit witnesses u_over (Eq. 16 overestimates) and u_under (Eq. 16 underestimates) (10 rhos)
    rho_test_list = [
        Fraction(1, 100),
        Fraction(1696, 101696),
        Fraction(1, 20),
        Fraction(1, 10),
        Fraction(3, 20),
        Fraction(1, 5),
        Fraction(1, 4),
        Fraction(3, 10),
        Fraction(2, 5),
        Fraction(9, 20),
    ]
    for rho in rho_test_list:
        x = fdiv(2 * rho, 1 - rho)  # 2*t in (0, 2)
        e_lo, e_hi = exp_pos_interval(x, 24)
        # exp(-x) lies in (1/e_hi, 1/e_lo)
        inv_lo = fdiv(1, e_hi)
        inv_hi = fdiv(1, e_lo)
        # Strict double inequality: 1 - 2*rho < exp(-2*rho/(1-rho)) < (1 - rho)^2
        # Explicit witnesses: u_over = 1/10 (overestimation) and u_under = 999/1000 (underestimation)
        u_over = Fraction(1, 10)
        u_under = Fraction(999, 1000)
        den_over = (1 - rho) * (1 - rho) - rho * rho * u_over * u_over
        den_under = (1 - rho) * (1 - rho) - rho * rho * u_under * u_under
        # Smaller denominator => larger odds multiplier => larger u'
        # Overestimation at u_over: continuum multiplier > discrete multiplier <=> exp(-x) < den_over <=> inv_hi < den_over
        # Underestimation at u_under: continuum multiplier < discrete multiplier <=> exp(-x) > den_under <=> inv_lo > den_under
        check(
            1 - 2 * rho < inv_lo and inv_hi < (1 - rho) * (1 - rho) and inv_hi < den_over and den_under < inv_lo,
            "Continuum sign-reversal witness failed",
            counter,
        )


def verify_part3_regime3(counter):
    """Part III: Regime III denominator miracle, monotonicity, and zero-float yield-collapse proof."""
    f_ex = Fraction(45, 1000)
    k_B = Fraction(14, 1000)
    K_sat = Fraction(15, 1000)
    k_hr = Fraction(11, 10)
    k_pr = Fraction(105, 100)
    r_sel = Fraction(3, 1)

    # 1. Exact denominator factorization miracle & monotonicity across 60 test points
    for ee in [Fraction(1, 2), Fraction(3, 4), Fraction(9, 10), Fraction(19, 20), Fraction(97, 100)]:
        xL = fdiv(1 + ee, 2)
        xD = fdiv(1 - ee, 2)
        Gamma = fdiv(f_ex, 1 - ee * ee)
        rB = 2 * Gamma
        k_hf = Fraction(33, 100)
        kf_tot = k_hr + f_ex
        A11 = kf_tot + rB * xD * xD
        A22 = kf_tot + rB * xL * xL
        det = kf_tot * (kf_tot + rB * (xL * xL + xD * xD))
        B_val = Fraction(12, 1)
        u_min = fdiv(xD, xL)
        upole_sq = fdiv(2 * xD * k_hr + f_ex, 2 * xL * k_hr + f_ex)
        upole_lo, _ = sqrt_interval(upole_sq, 100000)
        span = upole_lo - u_min
        prev_cL = Fraction(0, 1)
        prev_Mtot = Fraction(0, 1)
        for j in range(1, 13):
            u = u_min + fdiv(j * span, 14)
            u2 = u * u
            aL = fdiv(k_hf * (A22 + rB * xL * xL * u2), det)
            aD = fdiv(k_hf * (rB * xD * xD + A11 * u2), det)
            lhs = 2 * det * (xD * aL - xL * aD)
            rhs = k_hf * ((2 * xD * k_hr + f_ex) - (2 * xL * k_hr + f_ex) * u2)
            cL = fdiv(xL * u - xD, 2 * (xD * aL - xL * aD))
            Mch = (1 + u) * cL + 2 * (aL + aD) * cL * cL
            Mtot = Mch + B_val * u * cL * cL
            ratio = fdiv(Mch, Mtot)
            dimer_floor = fdiv(2 * (aL + aD), 2 * (aL + aD) + B_val * u)
            check(
                lhs == rhs and cL > prev_cL and Mtot > prev_Mtot and ratio > dimer_floor,
                "Regime III factorization/monotonicity check failed",
                counter,
            )
            prev_cL = cL
            prev_Mtot = Mtot

    # 2. Zero-float rigorous interval-arithmetic proof of non-monotone yield peak & collapse
    #    at alpha = 6, 11, 50 and alpha -> inf (including exact ee irrationality interval!)
    def eval_regime3_at(alpha_int, ee_val, u_val):
        a2 = Fraction(alpha_int * alpha_int, 1)
        Gamma = fdiv(k_B * a2, 1 + K_sat * a2)
        xL = fdiv(1 + ee_val, 2)
        xD = fdiv(1 - ee_val, 2)
        rB = 2 * Gamma
        k_hf = Fraction(22, 100) * (1 + fdiv(alpha_int - 1, 10))
        k_pf = Fraction(9, 10) * fdiv(alpha_int - 1, 5)
        kf_tot = k_hr + f_ex
        A11 = kf_tot + rB * xD * xD
        A22 = kf_tot + rB * xL * xL
        det = kf_tot * (kf_tot + rB * (xL * xL + xD * xD))
        etaP = 1 + fdiv(k_pf, k_pr + f_ex)
        B_coeff = fdiv(4 * r_sel * k_hf * etaP, k_hr + f_ex * etaP)
        u2 = u_val * u_val
        aL = fdiv(k_hf * (A22 + rB * xL * xL * u2), det)
        aD = fdiv(k_hf * (rB * xD * xD + A11 * u2), det)
        denom = 2 * (xD * aL - xL * aD)
        cL = fdiv(xL * u_val - xD, denom)
        Mch = (1 + u_val) * cL + 2 * (aL + aD) * cL * cL
        Mtot = Mch + B_coeff * u_val * cL * cL
        # Steady-state residual check if Mtot == 1
        cD = u_val * cL
        PLL = aL * cL * cL
        PDD = aD * cL * cL
        PLD = fdiv(2 * r_sel * k_hf * cL * cD, k_hr + f_ex * etaP)
        Srac = fdiv(k_pf * PLD, k_pr + f_ex)
        xL_c = fdiv(cL + 2 * PLL, Mch)
        xD_c = fdiv(cD + 2 * PDD, Mch)
        JLL = k_hf * cL * cL - k_hr * PLL
        JDD = k_hf * cD * cD - k_hr * PDD
        JLD = 2 * r_sel * k_hf * cL * cD - k_hr * PLD
        Jp = k_pf * PLD - k_pr * Srac
        Jam = rB * (cD * xL_c * xL_c - cL * xD_c * xD_c)
        Jad = rB * (PDD * xL_c * xL_c - PLL * xD_c * xD_c)
        res = [
            fdiv(f_ex, 2) - f_ex * cL - 2 * JLL - JLD + Jam,
            fdiv(f_ex, 2) - f_ex * cD - 2 * JDD - JLD - Jam,
            JLL - f_ex * PLL + Jad,
            JDD - f_ex * PDD - Jad,
            JLD - Jp - f_ex * PLD,
            Jp - f_ex * Srac,
        ]
        return Mtot, Mch, ee_val * Mch, max(abs(r) for r in res)

    def certify_alpha_yield_bracket(alpha_int, y_min_req, y_max_req):
        a2 = Fraction(alpha_int * alpha_int, 1)
        Gamma = fdiv(k_B * a2, 1 + K_sat * a2)
        ee_sq = 1 - fdiv(f_ex, Gamma)
        ee_lo, ee_hi = sqrt_interval(ee_sq, 10 ** 14)
        # Bisect u* at both ee_lo and ee_hi to get conservative certified box
        u_lo_box = None
        u_hi_box = None
        y_lo_all = None
        y_hi_all = None
        for ee_end in (ee_lo, ee_hi):
            xL = fdiv(1 + ee_end, 2)
            xD = fdiv(1 - ee_end, 2)
            upole_sq = fdiv(2 * xD * k_hr + f_ex, 2 * xL * k_hr + f_ex)
            upole_lo, _ = sqrt_interval(upole_sq, 10 ** 14)
            lo = fdiv(xD, xL) + Fraction(1, 10 ** 12)
            hi = upole_lo - Fraction(1, 10 ** 12)
            for _ in range(65):
                mid = fdiv(lo + hi, 2)
                mt, _, _, _ = eval_regime3_at(alpha_int, ee_end, mid)
                if mt < 1:
                    lo = mid
                else:
                    hi = mid
            mt_lo, mch_lo, yh_lo, _ = eval_regime3_at(alpha_int, ee_end, lo)
            mt_hi, mch_hi, yh_hi, _ = eval_regime3_at(alpha_int, ee_end, hi)
            mid_u = fdiv(lo + hi, 2)
            _, _, _, max_res = eval_regime3_at(alpha_int, ee_end, mid_u)
            check(mt_lo < 1 < mt_hi and max_res < Fraction(1, 10 ** 11), "Root/ODE residual check failed", counter)
            # Since Mch(u) is strictly increasing with u on (u_min, u_pole) and u* in (lo, hi),
            # Mch(lo) < Mch(u*) < Mch(hi) at fixed ee_end.
            yl = ee_lo * mch_lo
            yh = ee_hi * mch_hi
            y_lo_all = yl if y_lo_all is None else min(y_lo_all, yl)
            y_hi_all = yh if y_hi_all is None else max(y_hi_all, yh)
            u_lo_box = lo if u_lo_box is None else min(u_lo_box, lo)
            u_hi_box = hi if u_hi_box is None else max(u_hi_box, hi)
        check(
            y_min_req < y_lo_all and y_hi_all < y_max_req,
            "Yield bracket certification failed for alpha=" + str(alpha_int),
            counter,
        )
        return y_lo_all, y_hi_all

    y6_lo, y6_hi = certify_alpha_yield_bracket(6, Fraction(818, 1000), Fraction(820, 1000))
    y11_lo, y11_hi = certify_alpha_yield_bracket(11, Fraction(851, 1000), Fraction(853, 1000))
    y50_lo, y50_hi = certify_alpha_yield_bracket(50, Fraction(680, 1000), Fraction(682, 1000))

    # Exact asymptotic floor at alpha -> infinity
    Gamma_inf = fdiv(k_B, K_sat)  # 14/15
    ee_inf_sq = 1 - fdiv(f_ex, Gamma_inf)  # 533/560
    ee_inf_lo, ee_inf_hi = sqrt_interval(ee_inf_sq, 10 ** 10)
    y_inf_bounds = []
    for ee_end in (ee_inf_lo, ee_inf_hi):
        xL = fdiv(1 + ee_end, 2)
        xD = fdiv(1 - ee_end, 2)
        rB = 2 * Gamma_inf
        kf_tot = k_hr + f_ex
        A11 = kf_tot + rB * xD * xD
        A22 = kf_tot + rB * xL * xL
        det = kf_tot * (kf_tot + rB * (xL * xL + xD * xD))
        upole_sq = fdiv(2 * xD * k_hr + f_ex, 2 * xL * k_hr + f_ex)
        u_lo, u_hi = sqrt_interval(upole_sq, 10 ** 10)
        for u_end in (u_lo, u_hi):
            aL_hat = fdiv(A22 + rB * xL * xL * u_end * u_end, det)
            aD_hat = fdiv(rB * xD * xD + A11 * u_end * u_end, det)
            Mch_inf = fdiv(2 * (aL_hat + aD_hat), 2 * (aL_hat + aD_hat) + fdiv(4 * r_sel, f_ex) * u_end)
            y_inf_bounds.append(ee_end * Mch_inf)
    y_inf_lo = min(y_inf_bounds)
    y_inf_hi = max(y_inf_bounds)

    # Certified strict non-monotone ordering: Y*(11) > Y*(6) > Y*(50) > Y*(inf)
    check(
        y_inf_lo > Fraction(35, 1000)
        and y_inf_hi < Fraction(36, 1000)
        and y_inf_hi < y50_lo
        and y50_hi < y6_lo
        and y6_hi < y11_lo,
        "Non-monotone evaporation yield collapse chain failed",
        counter,
    )


def run_negative_mode():
    """Adversarial counterexample rejection mode (must exit with RC=1 after rejecting all 3)."""
    rejected = 0

    # Negative 1: Supercritical Regime II beta > S0 / ceq violates physical stability B > C
    kex = Fraction(9, 20)
    ceq = Fraction(7, 400)
    S0 = Fraction(193, 200)
    beta_bad = Fraction(60, 1)  # > 386/7 = 55.1428...
    B = fdiv(kex, 2 * ceq)
    C_bad = fdiv(kex * beta_bad, 2 * S0)
    if not (B > C_bad):
        rejected = rejected + 1

    # Negative 2: Discrete wet-dry overshoot rho = 3/5 > 1/2 at u = 3/4 > (1-rho)/rho = 2/3
    rho_bad = Fraction(3, 5)
    u_bad = Fraction(3, 4)
    u_next = fdiv(u_bad, 1 - rho_bad * (1 - u_bad * u_bad))
    if not (u_next <= 1):
        rejected = rejected + 1

    # Negative 3: False claim that integrated continuum Eq. (16) overestimates EVERY discrete step
    # Falsified at rho = 1/4, u = 95/100: discrete multiplier strictly exceeds exp(2*rho/(1-rho))
    rho_c = Fraction(1, 4)
    u_c = Fraction(95, 100)
    e_lo, e_hi = exp_pos_interval(fdiv(2 * rho_c, 1 - rho_c), 20)
    disc_mult = fdiv(1, (1 - rho_c) * (1 - rho_c) - rho_c * rho_c * u_c * u_c)
    if not (disc_mult < e_lo):
        rejected = rejected + 1

    if rejected == 3:
        sys.stderr.write("NEGATIVE_MODE_EXPECTED_REJECTION: 3/3 adversarial counterexamples rejected.\n")
        sys.exit(1)
    sys.stderr.write("UNEXPECTED: negative mode failed to reject all 3 counterexamples.\n")
    sys.exit(0)


def main():
    neg = False
    for arg in sys.argv[1:]:
        if arg == "--negative":
            neg = True
        else:
            fail("Unknown argument: " + arg)
    if neg:
        run_negative_mode()

    counter = [0]
    verify_part1_regime2(counter)
    verify_part2_wetdry(counter)
    verify_part3_regime3(counter)
    expected = 120 + 80 + 20 + 50 + 10 + 1 + 48 + 32 + 36 + 10 + 60 + 10
    if counter[0] != expected:
        fail("Check count mismatch: got " + str(counter[0]) + " expected " + str(expected))
    sys.stdout.write("VERIFICATION_STATUS=PASS checks=" + str(counter[0]) + " expected=" + str(expected) + "\n")


if __name__ == "__main__":
    main()
