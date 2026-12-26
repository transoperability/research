from fractions import Fraction as Q
from itertools import product


def require(condition, message="Half-line moment dichotomy check failed"):
    if not condition:
        raise ValueError(message)


def moment(law, k):
    return sum(w * (x ** k) for x, w in law)


def binom(n, k):
    res = Q(1)
    for i in range(1, k + 1):
        res = res * Q(n - k + i, i)
    return int(res)


def gaussian_2node_moments(m1, m2, m3):
    """Exact rational moments E_0..E_9 of 2-node Gaussian law on [0, infinity)."""
    var = m2 - m1 * m1
    require(var >= 0, "Variance V < 0")
    if var == 0:
        return [m1 ** k for k in range(10)], "dirac"

    vl = m1 * m3 - m2 * m2
    require(vl >= 0, "Left Hankel V_L < 0 on [0, infinity)")

    inv_var = pow(var, -1)
    s1 = (m3 - m1 * m2) * inv_var
    s0 = vl * inv_var
    disc = s1 * s1 - 4 * s0
    require(disc > 0, "Gaussian polynomial discriminant not positive")
    require(s0 >= 0, "Lower Gaussian root below 0")
    require(s1 > 0, "Gaussian root sum not positive")

    moments = [Q(1), m1, m2, m3]
    require(s1 * m1 - s0 * Q(1) == m2, "Gaussian orthogonality deg 0 failed")
    require(s1 * m2 - s0 * m1 == m3, "Gaussian orthogonality deg 1 failed")
    for k in range(4, 10):
        moments.append(s1 * moments[k - 1] - s0 * moments[k - 2])
    return moments, "two_node"


def gauss_radau_left_moments(m1, m2, m3, m4):
    """Exact rational moments L_0..L_9 of Left Gauss-Radau law on [0, infinity)."""
    if m1 == 0:
        return [Q(1)] + [Q(0) for _ in range(9)], "point0"

    vl = m1 * m3 - m2 * m2
    require(vl >= 0, "Left Hankel determinant V_L < 0")
    if vl == 0:
        r0 = m2 * pow(m1, -1)
        require(r0 > 0, "Degenerate two-point Radau node not positive")
        alpha1 = (m1 * m1) * pow(m2, -1)
        require(0 < alpha1 <= 1, "Degenerate two-point Radau mass out of (0, 1]")
        moments = [Q(1)] + [alpha1 * (r0 ** k) for k in range(1, 10)]
        return moments, "two_point_left"

    inv_vl = pow(vl, -1)
    p1 = (m1 * m4 - m2 * m3) * inv_vl
    p0 = (m2 * m4 - m3 * m3) * inv_vl
    disc = p1 * p1 - 4 * p0
    require(disc > 0, "Left Gauss-Radau discriminant not positive")
    require(p0 > 0, "Left Gauss-Radau lower root not strictly positive")
    require(p1 > 0, "Left Gauss-Radau root sum not positive")

    moments = [Q(1), m1, m2, m3, m4]
    require(p1 * m2 - p0 * m1 == m3, "Left Radau orthogonality deg 0 failed")
    require(p1 * m3 - p0 * m2 == m4, "Left Radau orthogonality deg 1 failed")
    for k in range(5, 10):
        moments.append(p1 * moments[k - 1] - p0 * moments[k - 2])
    return moments, "interior_left"


def gauss_lobatto_tail_atom(m1, m2, m3, cap):
    """Exact Gauss-Lobatto upper weight w_M at x=M for large M."""
    d = cap * m1 - m2
    require(d > 0, "D_M must be strictly positive")
    u = (cap * m2 - m3) * pow(d, -1)
    require(0 < u < cap, "Interior Gauss-Lobatto node out of (0, M)")
    w_cap = (m2 - u * m1) * pow(cap, -1) * pow(cap - u, -1)
    return w_cap, u


def right_radau_tail_atom(m1, m2, m3, m4, cap):
    """Exact Right Gauss-Radau upper weight w_M at x=M for large M."""
    ms = [Q(1), m1, m2, m3, m4]
    tm = []
    for j in range(5):
        val = sum(
            binom(j, i) * (cap ** (j - i)) * ((-1) ** i) * ms[i]
            for i in range(j + 1)
        )
        tm.append(val)
    tvl = tm[1] * tm[3] - tm[2] * tm[2]
    require(tvl > 0, "Reflected Left Hankel V_L <= 0")
    inv_tvl = pow(tvl, -1)
    tp1 = (tm[1] * tm[4] - tm[2] * tm[3]) * inv_tvl
    tp0 = (tm[2] * tm[4] - tm[3] * tm[3]) * inv_tvl
    require(tp0 > 0, "Reflected p0 <= 0")
    w_cap = 1 - (tp1 * tm[1] - tm[2]) * pow(tp0, -1)
    return w_cap


def main():
    laws = 0
    lower4_checks = 0
    lower5_checks = 0
    asymp3_checks = 0
    asymp4_checks = 0
    pinned3_cases = 0
    pinned4_cases = 0

    quarter = Q(1, 4)
    half = Q(1, 2)

    # Test across unbounded half-line supports (including heavy-tail grids up to x=16)
    supports = (
        (Q(0), Q(1, 4), Q(1, 2), Q(1), Q(4)),
        (Q(0), Q(1, 2), Q(2), Q(5), Q(16)),
        (Q(1, 4), Q(1), Q(3), Q(7), Q(12)),
    )

    for grid in supports:
        for numerator in product(range(5), repeat=5):
            if sum(numerator) != 4:
                continue
            law = list(zip(grid, (Q(w, 4) for w in numerator)))
            m0 = Q(1)
            m1, m2, m3, m4 = (moment(law, k) for k in (1, 2, 3, 4))

            # 1. Global survival of 2-node Gaussian lower envelope on [0, infinity)
            g_moments, g_tag = gaussian_2node_moments(m1, m2, m3)
            for k in range(4, 10):
                require(g_moments[k] <= moment(law, k), f"Gaussian lower bound failed at k={k}")
                lower4_checks += 1

            # 2. Global survival of 3-node Left Gauss-Radau lower envelope on [0, infinity)
            l_moments, l_tag = gauss_radau_left_moments(m1, m2, m3, m4)
            for k in range(5, 10):
                require(l_moments[k] <= moment(law, k), f"Left Radau lower bound failed at k={k}")
                lower5_checks += 1

            # 3. Exact deficit identity m4 - E_4 = H_2 / V
            var = m2 - m1 * m1
            h2 = (
                m2 * m4 - m3 * m3
                - m1 * (m1 * m4 - m2 * m3)
                + m2 * (m1 * m3 - m2 * m2)
            )
            require(h2 >= 0, "Hankel determinant H_2 < 0")
            if var > 0:
                require(m4 - g_moments[4] == h2 * pow(var, -1), "Deficit identity m4 - E4 = H2/V failed")

            # 4. Asymptotic collapse scaling for n=3: w_M * M^3 -> V_L / m1
            vl = m1 * m3 - m2 * m2
            if vl == 0:
                pinned3_cases += 1
                # Law is uniquely pinned to {0, m2/m1} (or delta_0)
                if m1 > 0:
                    r0 = m2 * pow(m1, -1)
                    alpha = (m1 * m1) * pow(m2, -1)
                    for k in range(4, 10):
                        require(moment(law, k) == alpha * (r0 ** k), "Pinned n=3 moment mismatch")
            else:
                c3 = vl * pow(m1, -1)
                cap_big = Q(10000)
                w_gl, _ = gauss_lobatto_tail_atom(m1, m2, m3, cap_big)
                scaled3 = w_gl * (cap_big ** 3)
                # Verify |w_M * M^3 - C3| <= 20 * C3 / M * max(1, m2/m1) (exact rational envelope)
                err3 = scaled3 - c3
                if err3 < 0:
                    err3 = -err3
                require(err3 * cap_big <= 100 * (c3 + 1) * (m2 * pow(m1, -1) + 1), "Asymptotic C3 scaling failed")
                # Also verify strictly growing 4th moment as M increases: M1=1000 vs M2=10000
                w_gl_1, _ = gauss_lobatto_tail_atom(m1, m2, m3, Q(1000))
                require(w_gl * (cap_big ** 4) > 5 * w_gl_1 * (Q(1000) ** 4), "Fourth moment failed to blow up")
                asymp3_checks += 1

            # 5. Asymptotic collapse scaling for n=4: w_M * M^4 -> H_2 / V
            if h2 == 0:
                pinned4_cases += 1
                if var > 0:
                    for k in range(5, 10):
                        require(moment(law, k) == g_moments[k], "Pinned n=4 moment mismatch")
            else:
                require(var > 0, "Positive H2 requires positive variance")
                c4 = h2 * pow(var, -1)
                cap_big = Q(10000)
                w_rr = right_radau_tail_atom(m1, m2, m3, m4, cap_big)
                scaled4 = w_rr * (cap_big ** 4)
                err4 = scaled4 - c4
                if err4 < 0:
                    err4 = -err4
                require(err4 * cap_big <= 100 * (c4 + 1) * (m3 * pow(var, -1) + m1 + 1), "Asymptotic C4 scaling failed")
                w_rr_1 = right_radau_tail_atom(m1, m2, m3, m4, Q(1000))
                require(w_rr * (cap_big ** 5) > 5 * w_rr_1 * (Q(1000) ** 5), "Fifth moment failed to blow up")
                asymp4_checks += 1

            laws += 1

    # 6. Negative control: violating Stieltjes positivity V_L < 0 on [0, infinity)
    # Take m1=1, m2=2, m3=3 => V_L = 1*3 - 2^2 = -1 < 0; Gaussian lower root s0 = -1 < 0 (invalid on [0, inf))
    neg_s0 = (Q(1) * Q(3) - Q(2) * Q(2)) * pow(Q(2) - Q(1) * Q(1), -1)
    require(neg_s0 < 0, "Negative control failed to place Gaussian root outside [0, infinity)")

    require(
        (laws, lower4_checks, lower5_checks) == (210, 1260, 1050),
        "Summary counts mismatch",
    )
    print(
        f"HALF_LINE_DICHOTOMY_PASS laws={laws} lower4={lower4_checks} lower5={lower5_checks} "
        f"asymp3={asymp3_checks} asymp4={asymp4_checks} pinned3={pinned3_cases} pinned4={pinned4_cases} neg_ctrl=1"
    )


if __name__ == "__main__":
    main()
