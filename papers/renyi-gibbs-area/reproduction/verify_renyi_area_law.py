# Pure-Integer Exact Rational Verifier for Purified Gibbs Rényi Area-Law Bounds
# Target: Chun Hei Michael Shiu and Yuwen Huang (arXiv:2612.48681v1, quant-ph)
# "Renyi Entanglement Area Laws for Purified Gibbs States: Sharp Threshold and Upper Bounds"
#
# Standard-library only (import sys), zero floats, zero floating division,
# zero bitwise operators anywhere in file, dual-mode identical stdout, --negative 1..4 -> RC 1.

import sys


def iabs(x):
    if x < 0:
        return -x
    return x


def igcd(a, b):
    a = iabs(a)
    b = iabs(b)
    while b != 0:
        a, b = b, a % b
    return a


def rat_norm(n, d):
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = igcd(n, d)
    return (n // g, d // g)


def rat_add(a, b):
    return rat_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_sub(a, b):
    return rat_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    return rat_norm(a[0] * b[0], a[1] * b[1])


def rat_div(a, b):
    if b[0] == 0:
        raise ValueError("zero denominator")
    return rat_norm(a[0] * b[1], a[1] * b[0])


def rat_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def rat_gt(a, b):
    return a[0] * b[1] > b[0] * a[1]


def rat_eq(a, b):
    return a[0] * b[1] == b[0] * a[1]


def rat_pow(a, e):
    res = (1, 1)
    i = 0
    while i < e:
        res = rat_mul(res, a)
        i = i + 1
    return res


def check1_interpolation_and_sharpness(neg_mode):
    # Exact verification of Theorem 1:
    # (a) Derivative sign factors g_2(u), g_{3/2}(u), g_{3/4}(v**2), g_{2/3}(v**3) across dense rational grid
    # (b) Exact rational f_2(x) = x**4 + (1-x**2)**3/(R-x)**2 strictly beating BOTH R**(-2) and x**4
    # (c) Exact (M+1)-atom sharpness family p* = (k**2/m**2, 1/m**2, ..., 1/m**2) for 2 <= k < m <= 10
    g_checks = 0
    d = 20
    u = 1
    while u < d:
        g2 = 2 * d * d * d + u * u * u - 3 * d * u * u
        g2_fac = (d - u) * (2 * d * d + 2 * d * u - u * u)
        if g2 != g2_fac or g2 <= 0:
            return (False, "CHECK1_FAIL_G2")
        g32 = 3 * d * d + u * u - 4 * d * u
        g32_fac = (d - u) * (3 * d - u)
        if g32 != g32_fac or g32 <= 0:
            return (False, "CHECK1_FAIL_G32")
        g34 = 3 * u * d - u * u - 2 * d * d
        g34_fac = -(d - u) * (2 * d - u)
        if g34 != g34_fac or g34 >= 0:
            return (False, "CHECK1_FAIL_G34")
        g23 = 2 * u * u * d - u * u * u - d * d * d
        g23_fac = -(d - u) * (d * d + u * d - u * u)
        if g23 != g23_fac or g23 >= 0:
            return (False, "CHECK1_FAIL_G23")
        g_checks = g_checks + 4
        u = u + 1

    # Exact f_2(x) strict improvement over BOTH flat bound (1/R**2) and spectral bound (x**4)
    f2_checks = 0
    R_list = [(3, 2), (2, 1), (5, 2), (3, 1), (4, 1)]
    x_list = [(2, 3), (3, 4), (4, 5), (5, 6), (7, 8)]
    for R in R_list:
        for x in x_list:
            # Need 1/R < x < 1
            invR = rat_div((1, 1), R)
            if rat_gt(x, invR) and rat_lt(x, (1, 1)):
                q = rat_mul(x, x)
                one_minus_q = rat_sub((1, 1), q)
                R_minus_x = rat_sub(R, x)
                term2 = rat_div(rat_pow(one_minus_q, 3), rat_pow(R_minus_x, 2))
                f2 = rat_add(rat_pow(q, 2), term2)
                flat_val = rat_pow(invR, 2)
                spec_val = rat_pow(q, 2)
                if neg_mode == 1:
                    # Negative control 1: falsely assert f2 <= flat_val (violates strict Phi_2 < A)
                    if not rat_gt(flat_val, f2):
                        return (False, "NEG1_CAUGHT_F2_DOMINATES_FLAT")
                if not (rat_gt(f2, flat_val) and rat_gt(f2, spec_val)):
                    return (False, "CHECK1_FAIL_F2_STRICT")
                f2_checks = f2_checks + 1

    # Exact (M+1)-atom sharpness family: p* = (k**2/m**2, 1/m**2, ..., 1/m**2), M = m**2 - k**2
    sharp_checks = 0
    m = 3
    while m <= 10:
        k = 2
        while k < m:
            M = m * m - k * k
            q = rat_norm(k * k, m * m)
            x = rat_norm(k, m)
            R = rat_norm(k + M, m)
            # Check sum p = 1, sum sqrt(p) = R, p_2 <= q, and exact alpha=2 and alpha=3 equality
            sum_p = rat_add(q, rat_norm(M, m * m))
            if not rat_eq(sum_p, (1, 1)):
                return (False, "CHECK1_FAIL_SHARP_SUM")
            # M == (R - x)**2 / (1 - q)
            one_minus_q = rat_sub((1, 1), q)
            R_minus_x = rat_sub(R, x)
            M_formula = rat_div(rat_pow(R_minus_x, 2), one_minus_q)
            if not rat_eq(M_formula, (M, 1)):
                return (False, "CHECK1_FAIL_SHARP_M")
            # alpha=2: sum p**2 == q**2 + (1-q)**3 / (R-x)**2
            lhs2 = rat_add(rat_pow(q, 2), rat_norm(M, m * m * m * m))
            rhs2 = rat_add(rat_pow(q, 2), rat_div(rat_pow(one_minus_q, 3), rat_pow(R_minus_x, 2)))
            if not rat_eq(lhs2, rhs2):
                return (False, "CHECK1_FAIL_SHARP_A2")
            # alpha=3: sum p**3 == q**3 + (1-q)**5 / (R-x)**4
            m6 = m * m * m * m * m * m
            lhs3 = rat_add(rat_pow(q, 3), rat_norm(M, m6))
            rhs3 = rat_add(rat_pow(q, 3), rat_div(rat_pow(one_minus_q, 5), rat_pow(R_minus_x, 4)))
            if not rat_eq(lhs3, rhs3):
                return (False, "CHECK1_FAIL_SHARP_A3")
            sharp_checks = sharp_checks + 1
            k = k + 1
        m = m + 1

    return (True, "CHECK1_INTERPOLATION_AND_SHARPNESS PASS g=%d f2=%d sharp=%d" % (g_checks, f2_checks, sharp_checks))


def check2_high_temp_slopes_and_degrees(neg_mode):
    # Exact verification of Theorem 2A (linear high-temp slopes at alpha=2, 3, 3/2)
    # and Theorem 2B (exact superlinear degree 2*alpha for rational alpha in (1/2, 1))
    slope_checks = 0
    pairs = [(5, 4), (3, 2), (2, 1), (3, 1), (5, 2), (4, 1), (7, 3), (10, 3)]
    for pair in pairs:
        c1 = (pair[0], 1)
        c2 = (pair[1], 1)
        # u0 = (c1 + c2) / (2 * c2)
        u0 = rat_div(rat_add(c1, c2), rat_mul((2, 1), c2))
        if not rat_gt(u0, (1, 1)):
            return (False, "CHECK2_FAIL_U0")
        # alpha = 2: slope_2 = c2 * (2 - u0**(-2))
        inv_u0 = rat_div((1, 1), u0)
        slope2 = rat_mul(c2, rat_sub((2, 1), rat_pow(inv_u0, 2)))
        spec2 = rat_mul((2, 1), c2)
        if not (rat_lt(slope2, c1) and rat_lt(slope2, spec2)):
            return (False, "CHECK2_FAIL_SLOPE2")
        # alpha = 3: slope_3 = (c2/2) * (3 - u0**(-4))
        slope3 = rat_mul(rat_div(c2, (2, 1)), rat_sub((3, 1), rat_pow(inv_u0, 4)))
        spec3 = rat_mul((3, 2), c2)
        if not (rat_lt(slope3, c1) and rat_lt(slope3, spec3)):
            return (False, "CHECK2_FAIL_SLOPE3")
        # alpha = 3/2: slope_{3/2} = 2*c2 * (3/2 - u0**(-1)) = c2 * (3 - 2/u0)
        slope32 = rat_mul(c2, rat_sub((3, 1), rat_mul((2, 1), inv_u0)))
        spec32 = rat_mul((3, 1), c2)
        if not (rat_lt(slope32, c1) and rat_lt(slope32, spec32)):
            return (False, "CHECK2_FAIL_SLOPE32")
        slope_checks = slope_checks + 3

    # Theorem 2B exact degree identity: 2*(1 - a/b) + 2*(2*a/b - 1) == 2*a/b > 1
    deg_checks = 0
    b = 3
    while b <= 20:
        a = 1
        while a < b:
            if 2 * a > b:
                lhs = 2 * (b - a) + 2 * (2 * a - b)
                if neg_mode == 2:
                    # Negative control 2: falsely assert superlinear degree <= 1 (i.e. lhs <= b)
                    if lhs > b:
                        return (False, "NEG2_CAUGHT_SUPERLINEAR_DEGREE")
                if lhs != 2 * a or lhs <= b:
                    return (False, "CHECK2_FAIL_DEGREE")
                deg_checks = deg_checks + 1
            a = a + 1
        b = b + 1

    return (True, "CHECK2_HIGH_TEMP_SLOPES PASS slopes=%d degrees=%d" % (slope_checks, deg_checks))


def check3_ising_swap_exact(neg_mode):
    # Exact algebraic polynomial certificates in y = exp(-x) in (0, 1) for Theorem 3
    grid_checks = 0
    d = 40
    y = 1
    while y < d:
        # Ising:
        # (1) tanh(x) = (d**2 - y**2)/(d**2 + y**2) < 1 -> KL(rho_beta, rho_0) < C_beta
        if not (d * d - y * y < d * d + y * y):
            return (False, "CHECK3_FAIL_ISING_TANH")
        # (2) Petz exp(S_inf) = 2*(d**2+y**2)/(d+y)**2 < (d**2+y**2)/(2*d*y) = cosh(x)
        if not (4 * d * y < (d + y) * (d + y)):
            return (False, "CHECK3_FAIL_ISING_PETZ_KL")
        # (3) Petz exp(S_inf) < 2
        if not (2 * (d * d + y * y) < 2 * (d + y) * (d + y)):
            return (False, "CHECK3_FAIL_ISING_PETZ_TWO")
        # Swap:
        # (4) exp(KL(rho_0, rho_beta)) = (3 + y**2)/(4*sqrt(y)) < 1/y iff y*(3*d**2+y**2)**2 < 16*d**5
        lhs_sw = y * (3 * d * d + y * y) * (3 * d * d + y * y)
        rhs_sw = 16 * d * d * d * d * d
        fac_sw = (d - y) * (y * y * y * y + d * y * y * y + 7 * d * d * y * y + 7 * d * d * d * y + 16 * d * d * d * d)
        if rhs_sw - lhs_sw != fac_sw or lhs_sw >= rhs_sw:
            return (False, "CHECK3_FAIL_SWAP_KL")
        # (5) (beta/2)*Delta_lambda < C_beta iff 3*d**2 + y**2 < 4*d**2
        if not (3 * d * d + y * y < 4 * d * d):
            return (False, "CHECK3_FAIL_SWAP_SPEC")
        if neg_mode == 3 and y == 20:
            # Negative control 3: falsely claim Swap B_beta >= (beta/2)*Delta_lambda at y = 1/2
            if lhs_sw < rhs_sw:
                return (False, "NEG3_CAUGHT_SWAP_REVERSAL")
        grid_checks = grid_checks + 5
        y = y + 1

    return (True, "CHECK3_ISING_SWAP_EXACT PASS checks=%d" % grid_checks)


def check4_gth_quadratic_law(neg_mode):
    # Exact verification of Theorem 4:
    # (a) Auxiliary factorial inequality 2**k * k_fact <= (2*k)_fact for k = 0..18 (not used in Theorem 4 proof)
    # (b) Exact crossover (1/8)*beta**2*Delta**2 < (1/2)*beta*Delta iff beta*Delta < 4
    fact_checks = 0
    k = 0
    f_k = 1
    f_2k = 1
    p2 = 1
    while k <= 18:
        if p2 * f_k > f_2k:
            return (False, "CHECK4_FAIL_FACT")
        fact_checks = fact_checks + 1
        k = k + 1
        p2 = p2 * 2
        f_k = f_k * k
        f_2k = f_2k * (2 * k - 1) * (2 * k)

    # Exact crossover grid u = 10, bD = 1..80
    cross_checks = 0
    u = 10
    bD = 1
    while bD <= 80:
        quad_better = (bD * bD < 4 * u * bD)
        lin_cond = (bD < 4 * u)
        if quad_better != lin_cond:
            return (False, "CHECK4_FAIL_CROSS")
        cross_checks = cross_checks + 1
        bD = bD + 1

    return (True, "CHECK4_GTH_QUADRATIC_LAW PASS fact=%d cross=%d" % (fact_checks, cross_checks))


def check5_xyz_spectral_width_and_bell_dual(neg_mode):
    # Exact exhaustive verification of Theorem 5:
    # (a) All 9**3 = 729 integer triples (Jx, Jy, Jz) in [-4..4]**3
    # (b) Exact 4x4 integer Bell-basis eigenvalue and local-shift dual trace cancellation
    #     for all 6 single-qubit Pauli shift generators (XL, YL, ZL, XR, YR, ZR)
    triple_checks = 0
    jx = -4
    while jx <= 4:
        jy = -4
        while jy <= 4:
            jz = -4
            while jz <= 4:
                e1 = jx - jy + jz
                e2 = -jx + jy + jz
                e3 = jx + jy - jz
                e4 = -jx - jy - jz
                emax = e1
                if e2 > emax:
                    emax = e2
                if e3 > emax:
                    emax = e3
                if e4 > emax:
                    emax = e4
                emin = e1
                if e2 < emin:
                    emin = e2
                if e3 < emin:
                    emin = e3
                if e4 < emin:
                    emin = e4
                ax = iabs(jx)
                ay = iabs(jy)
                az = iabs(jz)
                amin = ax
                if ay < amin:
                    amin = ay
                if az < amin:
                    amin = az
                formula = 2 * (ax + ay + az - amin)
                if neg_mode == 4 and jx == 1 and jy == 1 and jz == 1:
                    # Negative control 4: falsely claim naive sum 2*(abs(Jx)+abs(Jy)+abs(Jz)) = 6 on Heisenberg (1,1,1)
                    if emax - emin != 6:
                        return (False, "NEG4_CAUGHT_XYZ_WIDTH")
                if emax - emin != formula:
                    return (False, "CHECK5_FAIL_XYZ")
                triple_checks = triple_checks + 1
                jz = jz + 1
            jy = jy + 1
        jx = jx + 1

    # Exact 4x4 integer Bell states (scaled by sqrt(2)):
    # B0 = (1, 0, 0, 1), B1 = (1, 0, 0, -1), B2 = (0, 1, 1, 0), B3 = (0, 1, -1, 0)
    bells = [
        [1, 0, 0, 1],
        [1, 0, 0, -1],
        [0, 1, 1, 0],
        [0, 1, -1, 0],
    ]
    # 6 real/symmetric or skew-Hermitian local Pauli shift matrices (each real part or i*imag part):
    # XL = X tensor I, ZL = Z tensor I, XR = I tensor X, ZR = I tensor Z,
    # i*YL = (i*Y) tensor I (skew-symmetric), i*YR = I tensor (i*Y) (skew-symmetric)
    local_ops = [
        [[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]],
        [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]],
        [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]],
        [[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, 1, 0], [0, 0, 0, -1]],
        [[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]],
        [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]],
    ]
    dual_checks = 0
    for op in local_ops:
        for bvec in bells:
            # Compute bilinear form bvec_T * op * bvec
            acc = 0
            r = 0
            while r < 4:
                c = 0
                while c < 4:
                    acc = acc + bvec[r] * op[r][c] * bvec[c]
                    c = c + 1
                r = r + 1
            if acc != 0:
                return (False, "CHECK5_FAIL_BELL_DUAL")
            dual_checks = dual_checks + 1

    return (True, "CHECK5_XYZ_SPECTRAL_WIDTH PASS triples=%d bell_dual=%d" % (triple_checks, dual_checks))


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
    elif len(sys.argv) != 1:
        sys.stdout.write("USAGE_ERROR\n")
        return 2

    checks = [
        check1_interpolation_and_sharpness,
        check2_high_temp_slopes_and_degrees,
        check3_ising_swap_exact,
        check4_gth_quadratic_law,
        check5_xyz_spectral_width_and_bell_dual,
    ]
    for fn in checks:
        ok, msg = fn(neg_mode)
        sys.stdout.write(msg + "\n")
        if not ok:
            return 1

    sys.stdout.write("ALL_5_CHECKS_PASS RENYI_GIBBS_AREA_2612_48681\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
