import sys

# Pure-integer Python verifier for dispersion bounds on the unit square (arXiv:2612.48008v1)
# Target: Tianyu Huang (arXiv:2612.48008v1, MIT CSAIL)
# Zero floats, zero true-division, zero bitwise operators, imports=['sys'].

S = 10000000


def die_check(msg):
    sys.stderr.write("CHECK_FAILED: " + msg + "\n")
    sys.exit(1)


def div_floor(a, b):
    if b <= 0:
        die_check("non-positive denominator in div_floor")
    return a // b


def div_ceil(a, b):
    if b <= 0:
        die_check("non-positive denominator in div_ceil")
    return -((-a) // b)


def mul_lo(a, b):
    return div_floor(a * b, S)


def mul_hi(a, b):
    return div_ceil(a * b, S)


def isqrt_floor(n):
    if n < 0:
        die_check("negative input to isqrt_floor")
    if n == 0:
        return 0
    x = n
    while True:
        nx = (x + n // x) // 2
        if nx >= x:
            break
        x = nx
    while (x + 1) * (x + 1) <= n:
        x += 1
    while x * x > n:
        x -= 1
    return x


def ln_rat_bounds(p, q, terms):
    # Computes strict integer brackets [lo, hi] for S * ln(p / q) where p > q > 0.
    # Uses ln(p / q) = 2 * sum x**(2j+1) / (2j+1) with x = (p - q) / (p + q).
    num = p - q
    den = p + q
    r_lo = div_floor(S * num, den)
    r_hi = div_ceil(S * num, den)
    r2_lo = mul_lo(r_lo, r_lo)
    r2_hi = mul_hi(r_hi, r_hi)
    x_lo = r_lo
    x_hi = r_hi
    sum_lo = 0
    sum_hi = 0
    j = 0
    while j < terms:
        d = 2 * j + 1
        sum_lo += div_floor(2 * x_lo, d)
        sum_hi += div_ceil(2 * x_hi, d)
        x_lo = mul_lo(x_lo, r2_lo)
        x_hi = mul_hi(x_hi, r2_hi)
        j += 1
    tail_hi = div_ceil(2 * x_hi * S, (2 * terms + 1) * (S - r2_hi))
    return sum_lo, sum_hi + tail_hi


def ln_from_scaled_rho(rho_lo, rho_hi, terms):
    # Computes strict integer brackets for S * ln((1 + rho)/(1 - rho)) = 2 * sum rho**(2j+1)/(2j+1).
    x_lo = rho_lo
    x_hi = rho_hi
    r2_lo = mul_lo(rho_lo, rho_lo)
    r2_hi = mul_hi(rho_hi, rho_hi)
    sum_lo = 0
    sum_hi = 0
    j = 0
    while j < terms:
        d = 2 * j + 1
        sum_lo += div_floor(2 * x_lo, d)
        sum_hi += div_ceil(2 * x_hi, d)
        x_lo = mul_lo(x_lo, r2_lo)
        x_hi = mul_hi(x_hi, r2_hi)
        j += 1
    tail_hi = div_ceil(2 * x_hi * S, (2 * terms + 1) * (S - r2_hi))
    return sum_lo, sum_hi + tail_hi


def z5_sign(u, v):
    # Exact sign of u + v * sqrt(5) for integers u, v: returns -1, 0, or +1.
    if u == 0 and v == 0:
        return 0
    if u >= 0 and v >= 0:
        return 1
    if u <= 0 and v <= 0:
        return -1
    lhs = u * u
    rhs = 5 * v * v
    if u > 0:
        if lhs > rhs:
            return 1
        if lhs < rhs:
            return -1
        return 0
    else:
        if rhs > lhs:
            return 1
        if rhs < lhs:
            return -1
        return 0


def exact_floor_z5_half(u, v):
    # Exact floor((u + v * sqrt(5)) / 2) for integers u, v.
    # Start from approximate integer estimate via s5_lo and refine by exact z5_sign.
    # Since (u + v*sqrt(5))/2 >= k iff (u - 2k) + v*sqrt(5) >= 0.
    s5_est = 22360679
    k = div_floor(u * S + v * s5_est, 2 * S)
    while z5_sign(u - 2 * (k + 1), v) >= 0:
        k += 1
    while z5_sign(u - 2 * k, v) < 0:
        k -= 1
    return k


def fib_lucas_list(max_m):
    F = [0, 1]
    L = [2, 1]
    i = 2
    while i <= max_m:
        F.append(F[i - 1] + F[i - 2])
        L.append(L[i - 1] + L[i - 2])
        i += 1
    return F, L


def exact_fib_block_count(ms, F, L):
    # Exact count of 0 <= n < M = sum F[m] such that {n * invphi} in (alpha, alpha + 1/2),
    # where alpha = sum phi**(-m) and all m in ms are odd (>= 5).
    # For odd m: 2 * phi**(-m) = (F[m]*sqrt(5) - L[m]).
    # phi**m = (L[m] + F[m]*sqrt(5))/2, and for odd m, phi**(-m) = -psi**m = (F[m]*sqrt(5) - L[m])/2.
    # Check m=1: F_1=1, L_1=1 => (sqrt(5)-1)/2 = phi**(-1).
    # Check m=3: F_3=2, L_3=4 => (2*sqrt(5)-4)/2 = sqrt(5)-2 = phi**(-3).
    # Check m=5: F_5=5, L_5=11 => (5*sqrt(5)-11)/2 = 0.09017 = phi**(-5).
    # So 2 * alpha = (-sum L[m]) + (sum F[m]) * sqrt(5).
    A_u = 0
    A_v = 0
    M = 0
    for m in ms:
        A_u -= L[m]
        A_v += F[m]
        M += F[m]
    # Also verify exact lattice count in R = (0, M*sqrt(5) + 1/2) x (tau, tau + 1/2)
    # where tau = 3/2 - alpha, i.e., 2*tau = (3 - A_u) + (-A_v)*sqrt(5).
    # Verify 1/2 <= tau <= sqrt(5) - 1/2, i.e., 2*tau - 1 >= 0 and 2*sqrt(5) - 1 - 2*tau >= 0.
    tau_u = 3 - A_u
    tau_v = -A_v
    if z5_sign(tau_u - 1, tau_v) < 0:
        die_check("tau < 1/2")
    if z5_sign(-1 - tau_u, 2 - tau_v) < 0:
        die_check("tau > sqrt(5) - 1/2")
    # Count exact 1D Kronecker points: {n * invphi} = (n * (-1 + sqrt(5))/2) - floor(...)
    # Since 2 * {n * invphi} = (-n - 2*k_n) + n*sqrt(5),
    # {n * invphi} > alpha  iff  (-n - 2*k_n - A_u) + (n - A_v)*sqrt(5) > 0,
    # {n * invphi} < alpha + 1/2 iff (A_u + 1 + n + 2*k_n) + (A_v - n)*sqrt(5) > 0.
    cnt_1d = 0
    n = 0
    while n < M:
        kn = exact_floor_z5_half(-n, n)
        xu = -n - 2 * kn
        xv = n
        if z5_sign(xu - A_u, xv - A_v) > 0 and z5_sign(A_u + 1 - xu, A_v - xv) > 0:
            cnt_1d += 1
        n += 1
    # Independently count exact 2D lattice points (m + n*phi, m - n*invphi) in R for n in [-2, M+2]!
    cnt_2d = 0
    n = -2
    while n <= M + 2:
        # tau < m - n*invphi < tau + 1/2  iff  2*tau + 2*n*invphi < 2*m < 2*tau + 1 + 2*n*invphi
        lo_u = tau_u - n
        lo_v = tau_v + n
        m_min = exact_floor_z5_half(lo_u, lo_v) + 1
        m_max = exact_floor_z5_half(lo_u + 1, lo_v)
        m_idx = m_min
        while m_idx <= m_max:
            # Check strict y inequality: 2*m > lo and 2*m < lo + 1
            if z5_sign(2 * m_idx - lo_u, -lo_v) > 0 and z5_sign(lo_u + 1 - 2 * m_idx, lo_v) > 0:
                # Check strict x inequality: 0 < 2*(m + n*phi) < 2*M*sqrt(5) + 1
                # 2*(m + n*phi) = (2*m + n) + n*sqrt(5)
                x2_u = 2 * m_idx + n
                x2_v = n
                if z5_sign(x2_u, x2_v) > 0 and z5_sign(1 - x2_u, 2 * M - x2_v) > 0:
                    cnt_2d += 1
            m_idx += 1
        n += 1
    if cnt_1d != cnt_2d:
        die_check("1D Kronecker count != 2D golden-ratio lattice count")
    return M, cnt_1d


def exact_lattice_es_check():
    # Generate all golden-ratio lattice points in (0, 12)x(0, 12) using exact Z[sqrt(5)] arithmetic.
    # x = (2m + n + n*sqrt(5))/2 in (0, 12) => 0 < 2m + n + n*sqrt(5) < 24
    # y = (2m + n - n*sqrt(5))/2 in (0, 12) => 0 < 2m + n - n*sqrt(5) < 24
    pts = []
    n = -12
    while n <= 12:
        m = -15
        while m <= 25:
            xu = 2 * m + n
            xv = n
            yu = 2 * m + n
            yv = -n
            if (z5_sign(xu, xv) > 0 and z5_sign(24 - xu, -xv) > 0 and
                    z5_sign(yu, yv) > 0 and z5_sign(24 - yu, -yv) > 0):
                pts.append((xu, xv, yu, yv))
            m += 1
        n += 1
    # Bubble/insertion sort by exact x coordinate (small N = 63).
    N = len(pts)
    i = 1
    while i < N:
        key = pts[i]
        j = i - 1
        while j >= 0 and z5_sign(pts[j][0] - key[0], pts[j][1] - key[1]) > 0:
            pts[j + 1] = pts[j]
            j -= 1
        pts[j + 1] = key
        i += 1
    # Compute all admissible pairs and count card(E_s) at s = 2 (i.e. 2*s = 4).
    es_s2 = 0
    i = 0
    while i < N:
        j = i + 1
        while j < N:
            if z5_sign(pts[i][2] - pts[j][2], pts[i][3] - pts[j][3]) < 0:
                y1u, y1v = pts[i][2], pts[i][3]
                y2u, y2v = pts[j][2], pts[j][3]
            else:
                y1u, y1v = pts[j][2], pts[j][3]
                y2u, y2v = pts[i][2], pts[i][3]
            ok = True
            bu, bv = 0, 0
            tu, tv = 24, 0
            k = i + 1
            while k < j:
                yku, ykv = pts[k][2], pts[k][3]
                if z5_sign(yku - y1u, ykv - y1v) > 0 and z5_sign(y2u - yku, y2v - ykv) > 0:
                    ok = False
                    break
                if z5_sign(y1u - yku, y1v - ykv) > 0:
                    if z5_sign(yku - bu, ykv - bv) > 0:
                        bu, bv = yku, ykv
                elif z5_sign(yku - y2u, ykv - y2v) > 0:
                    if z5_sign(tu - yku, tv - ykv) > 0:
                        tu, tv = yku, ykv
                k += 1
            if ok:
                # v = (y2 - y1)/2 < 2  iff  y2 - y1 < 4
                # H = (t - b)/2 > 2    iff  t - b > 4
                if z5_sign(4 - (y2u - y1u), -(y2v - y1v)) > 0 and z5_sign((tu - bu) - 4, tv - bv) > 0:
                    es_s2 += 1
            j += 1
        i += 1
    return N, es_s2


def main():
    neg = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        if sys.argv[2] not in ("1", "2", "3", "4"):
            sys.stderr.write("ERROR: --negative expects 1..4\n"); sys.exit(2)
        neg = int(sys.argv[2])
    elif len(sys.argv) != 1:
        sys.stderr.write("ERROR: invalid CLI arguments\n"); sys.exit(2)

    # 1. Exact integer square root brackets for sqrt(5) at scale S = 10**7
    s5_lo = isqrt_floor(5 * S * S)
    s5_hi = s5_lo + 1
    if not (s5_lo * s5_lo < 5 * S * S and 5 * S * S < s5_hi * s5_hi):
        die_check("sqrt(5) bracket failed")

    phi_lo = div_floor(S + s5_lo, 2)
    phi_hi = div_ceil(S + s5_hi, 2)
    gamma_lo = S + div_floor(2 * S * S, s5_hi)
    gamma_hi = S + div_ceil(2 * S * S, s5_lo)
    kappa_lo = 5 * S - 2 * s5_hi
    kappa_hi = 5 * S - 2 * s5_lo
    rho_lo = s5_lo - 2 * S
    rho_hi = s5_hi - 2 * S

    # 2. Exact integer-series logarithm brackets
    l2_lo, l2_hi = ln_rat_bounds(2, 1, 12)
    lphi_lo, lphi_hi = ln_from_scaled_rho(rho_lo, rho_hi, 9)
    l54_lo, l54_hi = ln_rat_bounds(5, 4, 10)
    l5_lo = l54_lo + 2 * l2_lo
    l5_hi = l54_hi + 2 * l2_hi
    l74_lo, l74_hi = ln_rat_bounds(7, 4, 12)
    l14_lo = l74_lo + 3 * l2_lo
    l14_hi = l74_hi + 3 * l2_hi
    ml1mt0_lo, ml1mt0_hi = ln_rat_bounds(1000, 717, 12)

    # 3. Exact brackets for alpha, beta, alpha+beta, J_max, C_asymp
    alpha_lo = div_floor((12 * lphi_lo - 2 * s5_hi) * S, 5 * S + s5_hi)
    alpha_hi = div_ceil((12 * lphi_hi - 2 * s5_lo) * S, 5 * S + s5_lo)
    beta_lo = div_floor(kappa_lo - alpha_hi, 3)
    beta_hi = div_ceil(kappa_hi - alpha_lo, 3)
    ab_lo = alpha_lo + beta_lo
    ab_hi = alpha_hi + beta_hi

    # -ln(2*(alpha+beta)) = ln(S / (2*ab))
    ml2ab_lo, _ = ln_rat_bounds(S, 2 * ab_hi, 12)
    _, ml2ab_hi = ln_rat_bounds(S, 2 * ab_lo, 12)

    # J_max = (1 + alpha - beta)*ln(2) - 2*alpha - beta - (alpha + beta)*(-ln(2*(alpha+beta)))
    j_lo = mul_lo(S + alpha_lo - beta_hi, l2_lo) - 2 * alpha_hi - beta_hi - mul_hi(ab_hi, ml2ab_hi)
    j_hi = mul_hi(S + alpha_hi - beta_lo, l2_hi) - 2 * alpha_lo - beta_lo - mul_lo(ab_lo, ml2ab_lo)

    if neg == 1:
        # Adversarial negative control 1: claim 6.51 * J_max >= ln 2 (Huang's bound not beaten by 6.51x)
        if 651 * j_hi < 100 * l2_lo:
            die_check("NEG1 rejected: 6.51 * J_max < ln 2 holds strictly")

    if not (651 * j_hi < 100 * l2_lo):
        die_check("6.51x J_max sharpness failed")

    # C_asymp = gamma * (2 - alpha/2 + 3*gamma*J_max)
    three_gj_lo = 3 * mul_lo(gamma_lo, j_lo)
    three_gj_hi = 3 * mul_hi(gamma_hi, j_hi)
    ca_lo = mul_lo(gamma_lo, 2 * S - div_ceil(alpha_hi, 2) + three_gj_lo)
    ca_hi = mul_hi(gamma_hi, 2 * S - div_floor(alpha_lo, 2) + three_gj_hi)
    if not (ca_hi < 47700000):
        die_check("C_asymp < 4.77 failed")

    # 4. 1-point convexity tangent certificate for C = 5 (all N >= 15) and small-N closure (2 <= N <= 14)
    l2g_lo = l2_lo + 3 * lphi_lo - div_ceil(l5_hi, 2)
    l2g_hi = l2_hi + 3 * lphi_hi - div_floor(l5_lo, 2)
    a0_lo = 5 * kappa_lo - (2 * S - div_floor(alpha_lo, 2) + three_gj_hi)
    a0_hi = 5 * kappa_hi - (2 * S - div_ceil(alpha_hi, 2) + three_gj_lo)
    b0_lo = three_gj_lo - l2g_hi
    b0_hi = three_gj_hi - l2g_lo

    phi_t0_lo = a0_lo + div_floor(283 * (b0_lo + ml1mt0_lo), 1000)
    phi_t0_hi = a0_hi + div_ceil(283 * (b0_hi + ml1mt0_hi), 1000)
    phip_t0_lo = b0_lo + ml1mt0_lo + div_floor(283 * S, 717)
    phip_t0_hi = b0_hi + ml1mt0_hi + div_ceil(283 * S, 717)

    # Global minimum of tangent line on [0, 1]
    at0_lo = phi_t0_lo - div_ceil(283 * phip_t0_hi, 1000)
    at1_lo = phi_t0_lo + div_floor(717 * phip_t0_lo, 1000)
    glob_lo = at0_lo if at0_lo < at1_lo else at1_lo

    if neg == 2:
        # Adversarial negative control 2: claim tangent lower bound fails (glob_lo <= 0)
        if glob_lo > 128000:
            die_check("NEG2 rejected: global convex tangent lower bound > 0.0128 > 0")

    if not (glob_lo > 128000):
        die_check("convex tangent positivity failed")
    if not (mul_hi(gamma_hi, l14_hi) < 5 * S):
        die_check("small-N closure gamma*ln(14) < 5 failed")

    # 5. Hessian strict negative-definiteness at (1/phi, 1/phi, rho)
    phi2_hi = mul_hi(phi_hi, phi_hi)
    gpp_hi = 2 * mul_hi(alpha_hi, phi2_hi) - 2 * phi_lo
    rho2_hi = mul_hi(rho_hi, rho_hi)
    mrho_hi = mul_hi(S + alpha_hi - beta_lo, rho2_hi) + mul_hi(S - 2 * alpha_lo - 2 * beta_lo, rho_hi) - ab_lo
    if not (gpp_hi < -22900000 and mrho_hi < -1400000):
        die_check("Hessian negative-definiteness failed")

    # 6. Exact Fibonacci-block zero-endcap rectangle verification (M_k = sum F_{6j-1} and M_k' = sum F_{6j+1})
    F, L = fib_lucas_list(25)
    seq_a = []
    for k in [1, 2, 3]:
        ms = [6 * j - 1 for j in range(1, k + 1)]
        Mk, Nk = exact_fib_block_count(ms, F, L)
        if 2 * Nk != Mk - k:
            die_check("exact Fibonacci-block deficit mismatch on 6j-1")
        seq_a.append((k, Mk, Nk))

    seq_b = []
    for k in [1, 2, 3]:
        ms = [6 * j + 1 for j in range(1, k + 1)]
        Mk, Nk = exact_fib_block_count(ms, F, L)
        if 2 * Nk != Mk - k:
            die_check("exact Fibonacci-block deficit mismatch on 6j+1")
        seq_b.append((k, Mk, Nk))

    if neg == 3:
        # Adversarial negative control 3: claim k=3 block count exceeds (M_3 - 3)/2
        if 2 * seq_a[2][2] == seq_a[2][1] - 3:
            die_check("NEG3 rejected: exact k=3 count equals (M_3 - 3)/2 with deficit 3/2")

    # 7. Exact 4-corner octagon vs Huang (R+3)**2 across R in [1, 2, 5, 10, 50, 100]
    oct_diffs = []
    for R in [1, 2, 5, 10, 50, 100]:
        # Scaled by S: oct_hi = R*R*S + (2*S + s5_hi)*R + s5_hi, huang = (R+3)*(R+3)*S
        oct_hi = R * R * S + (2 * S + s5_hi) * R + s5_hi
        huang = (R + 3) * (R + 3) * S
        if not (oct_hi < huang):
            die_check("octagon bound failed to beat Huang")
        oct_diffs.append((R, huang - oct_hi))

    if neg == 4:
        # Adversarial negative control 4: claim octagon fails to beat (R+3)**2 at R=10
        if oct_diffs[3][1] > 0:
            die_check("NEG4 rejected: octagon strictly beats (R+3)**2 by exact margin")

    # 8. Exact Z[sqrt(5)] golden-ratio lattice card(E_s) check in (0, 12)x(0, 12)
    lat_N, lat_es = exact_lattice_es_check()
    if not (lat_es > 2 * lat_N - 3 and lat_es <= 3 * lat_N - 5):
        die_check("lattice card(E_s) bracket failed")

    # Deterministic unified output
    print("PAPER=dispersion-unit-square-1.0.5-rc1 TARGET=arXiv:2612.48008v1 SCALE=10000000")
    print("S5=[%d,%d] GAMMA=[%d,%d] KAPPA=[%d,%d] RHO=[%d,%d]" % (
        s5_lo, s5_hi, gamma_lo, gamma_hi, kappa_lo, kappa_hi, rho_lo, rho_hi))
    print("LN2=[%d,%d] LNPHI=[%d,%d] LN14=[%d,%d]" % (
        l2_lo, l2_hi, lphi_lo, lphi_hi, l14_lo, l14_hi))
    print("ALPHA=[%d,%d] BETA=[%d,%d] JMAX=[%d,%d] CASYMP=[%d,%d]" % (
        alpha_lo, alpha_hi, beta_lo, beta_hi, j_lo, j_hi, ca_lo, ca_hi))
    print("TANGENT_T0_283: PHI=[%d,%d] PHIP=[%d,%d] GLOB_LO=%d GAMMA_LN14_HI=%d" % (
        phi_t0_lo, phi_t0_hi, phip_t0_lo, phip_t0_hi, glob_lo, mul_hi(gamma_hi, l14_hi)))
    print("HESSIAN_HI: GPP=%d MRHO=%d" % (gpp_hi, mrho_hi))
    for k, Mk, Nk in seq_a:
        print("FIB_6J_MINUS_1 k=%d M=%d N=%d 2N_EQ_M_MINUS_K=1" % (k, Mk, Nk))
    for k, Mk, Nk in seq_b:
        print("FIB_6J_PLUS_1 k=%d M=%d N=%d 2N_EQ_M_MINUS_K=1" % (k, Mk, Nk))
    for R, diff in oct_diffs:
        print("OCTAGON_SAVING R=%d HUANG_MINUS_OCT_SCALED=%d" % (R, diff))
    print("LATTICE_12X12 N=%d ES_S2=%d TWO_N_MINUS_3=%d THREE_N_MINUS_5=%d" % (
        lat_N, lat_es, 2 * lat_N - 3, 3 * lat_N - 5))
    print("VERDICT=PASS_ALL_EXACT_PURE_INTEGER")


if __name__ == "__main__":
    main()
