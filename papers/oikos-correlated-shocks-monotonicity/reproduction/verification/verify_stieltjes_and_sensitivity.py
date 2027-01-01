#!/usr/bin/env python3
"""Independent stdlib-only (-O immune, Fraction-only, zero-float/zero-div) verifier for:
1) Exact fixed-free-set sensitivity derivatives on the three-node path at b1 and b2,
   certifying (z_1*)'(b1) > 0 and (z_1*)'(b2) < 0 (interior turning point on A = {1,3});
2) Global budget monotonicity witnesses for Stieltjes volatility matrices (Omega > 0,
   Omega_ij <= 0 for i != j) with exact KKT optimality, monotone budget multipliers
   lam1 > lam2 > 0, inverse positivity H_A^{-1} >= 0, and H_A^{-1} g_A > 0;
3) Exact lattice submodularity identity f(u)+f(v) <= f(y1)+f(y2) on Stieltjes Omega
   and its strict violation on the mixed-sign three-node path matrix.
"""

from fractions import Fraction


def fail(msg):
    """Raise RuntimeError regardless of -O."""
    raise RuntimeError("VERIFICATION_FAIL: " + msg)


def fdiv(a, b):
    """Exact Fraction division without using the / operator."""
    fa = Fraction(a)
    fb = Fraction(b)
    if fb == 0:
        fail("division by zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def mat_vec(M, v):
    n = len(M)
    return [sum(M[i][j] * v[j] for j in range(n)) for i in range(n)]


def quad_form(M, v):
    mv = mat_vec(M, v)
    return sum(v[i] * mv[i] for i in range(len(v)))


def inv_2(M):
    a, b = M[0]
    c, d = M[1]
    det = a * d - b * c
    if det == 0:
        fail("singular 2x2 matrix")
    return [
        [fdiv(d, det), fdiv(-b, det)],
        [fdiv(-c, det), fdiv(a, det)],
    ]


def inv_3(M):
    a, b, c = M[0]
    d, e, f = M[1]
    g, h, i = M[2]
    det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    if det == 0:
        fail("singular 3x3 matrix")
    return [
        [fdiv(e * i - f * h, det), fdiv(c * h - b * i, det), fdiv(b * f - c * e, det)],
        [fdiv(f * g - d * i, det), fdiv(a * i - c * g, det), fdiv(c * d - a * f, det)],
        [fdiv(d * h - e * g, det), fdiv(b * g - a * h, det), fdiv(a * e - b * d, det)],
    ]


def sylvester_minors_3(M):
    m1 = M[0][0]
    m2 = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    m3 = (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    )
    return (m1, m2, m3)


def check_kkt(Om, z, alpha):
    n = len(z)
    y = [fdiv(1, zi) for zi in z]
    om_y = mat_vec(Om, y)
    active = [i for i in range(n) if z[i] > 1]
    if not active:
        fail("empty active set")
    lams = [fdiv((y[i] ** 3) * om_y[i], alpha[i] ** 2) for i in range(n)]
    lam = lams[active[0]]
    if lam <= 0:
        fail("non-positive budget multiplier")
    for i in active:
        if lams[i] != lam:
            fail(f"stationarity mismatch at {i}")
    mus = []
    for i in range(n):
        if z[i] == 1:
            mu_i = 2 * (lam * (alpha[i] ** 2) - om_y[i])
            if mu_i < 0:
                fail(f"negative floor multiplier at {i}")
            mus.append(mu_i)
        else:
            mus.append(Fraction(0))
    return y, lam, mus, active


def sensitivity(Om, z, alpha):
    y, lam, mus, active = check_kkt(Om, z, alpha)
    k = len(active)
    H = [[Fraction(0) for _ in range(k)] for _ in range(k)]
    g = []
    for a_idx, i in enumerate(active):
        g.append(fdiv(2 * (alpha[i] ** 2), y[i] ** 3))
        for b_idx, j in enumerate(active):
            val = 2 * Om[i][j]
            if i == j:
                val += fdiv(6 * lam * (alpha[i] ** 2), y[i] ** 4)
            H[a_idx][b_idx] = val
    if k == 2:
        det_h = H[0][0] * H[1][1] - H[0][1] * H[1][0]
        if H[0][0] <= 0 or det_h <= 0:
            fail("2x2 H_A not PD")
        H_inv = inv_2(H)
    elif k == 3:
        if not all(m > 0 for m in sylvester_minors_3(H)):
            fail("3x3 H_A not PD")
        H_inv = inv_3(H)
    else:
        fail(f"unsupported free set size {k}")
    hg = mat_vec(H_inv, g)
    denom = sum(g[r] * hg[r] for r in range(k))
    if denom <= 0:
        fail("non-positive denominator g^T H^{-1} g")
    dy = [fdiv(-hg[r], denom) for r in range(k)]
    dz = [fdiv(-dy[r], y[active[r]] ** 2) for r in range(k)]
    return lam, mus, active, H_inv, hg, dz


def main():
    checks = 0

    def require(cond, msg):
        nonlocal checks
        checks += 1
        if not cond:
            fail(msg)

    # 1. Exact sensitivity turning-point check on Proposition 2 (3-node path)
    Om_path = [
        [Fraction(6923, 1250), Fraction(-22771, 5000), Fraction(284270999449, 61723875000)],
        [Fraction(-22771, 5000), Fraction(38159, 10000), Fraction(-39931, 10000)],
        [Fraction(284270999449, 61723875000), Fraction(-39931, 10000), Fraction(378275804347, 74068650000)],
    ]
    alpha_1 = [Fraction(1), Fraction(1), Fraction(1)]
    z1 = [Fraction(19, 10), Fraction(1), Fraction(7, 3)]
    z2 = [Fraction(9, 5), Fraction(1), Fraction(3)]

    lam1, mu1, act1, _, hg1, dz1 = sensitivity(Om_path, z1, alpha_1)
    lam2, mu2, act2, _, hg2, dz2 = sensitivity(Om_path, z2, alpha_1)
    require(act1 == [0, 2] and act2 == [0, 2], "path free sets must be {0,2}")
    require(mu1[1] > 0 and mu2[1] > 0, "path middle floor multipliers must be strictly positive")
    require(lam1 > lam2 > 0, "path budget multipliers must satisfy lam1 > lam2 > 0")
    require(hg1[0] > 0 and dz1[0] > 0, "at b1, (z_1*)'(b1) must be strictly positive")
    require(hg1[1] > 0 and dz1[1] > 0, "at b1, (z_3*)'(b1) must be strictly positive")
    require(hg2[0] < 0 and dz2[0] < 0, "at b2, (z_1*)'(b2) must be strictly negative")
    require(hg2[1] > 0 and dz2[1] > 0, "at b2, (z_3*)'(b2) must be strictly positive")

    # 2. Stieltjes 3x3 full-free-set witness: Omega_ij <= 0 (i != j), Omega > 0
    Om_st = [
        [Fraction(5), Fraction(-1), Fraction(-1)],
        [Fraction(-1), Fraction(5), Fraction(-1)],
        [Fraction(-1), Fraction(-1), Fraction(5)],
    ]
    require(all(m > 0 for m in sylvester_minors_3(Om_st)), "Om_st must be PD")
    require(
        all(Om_st[i][j] <= 0 for i in range(3) for j in range(3) if i != j),
        "Om_st must be Stieltjes",
    )
    zs1 = [Fraction(2), Fraction(2), Fraction(2)]
    zs2 = [Fraction(3), Fraction(3), Fraction(3)]
    lams1, _, acts1, Hinv_s1, hgs1, dzs1 = sensitivity(Om_st, zs1, alpha_1)
    lams2, _, acts2, Hinv_s2, hgs2, dzs2 = sensitivity(Om_st, zs2, alpha_1)
    require(acts1 == [0, 1, 2] and acts2 == [0, 1, 2], "Om_st active sets")
    require(lams1 > lams2 > 0, "Om_st budget multipliers must decrease")
    require(all(Hinv_s1[i][j] >= 0 for i in range(3) for j in range(3)), "H_A^{-1} >= 0 at b1")
    require(all(Hinv_s2[i][j] >= 0 for i in range(3) for j in range(3)), "H_A^{-1} >= 0 at b2")
    require(all(v > 0 for v in hgs1) and all(v > 0 for v in dzs1), "Om_st dz > 0 at b1")
    require(all(v > 0 for v in hgs2) and all(v > 0 for v in dzs2), "Om_st dz > 0 at b2")

    # 3. Stieltjes 3x3 pinned-floor witness (node 2 pinned at z_2=1, A={0,2})
    # With alpha = (1, 2, 1), check z=(2, 1, 2) and z=(3, 1, 3) on Om_st:
    # At y=(1/2, 1, 1/2): (Om y)_0 = 5/2 - 1 - 1/2 = 1, lam = (1/8)*1 = 1/8;
    # (Om y)_1 = -1/2 + 5 - 1/2 = 4; mu_1 = 2*(lam*alpha_1^2 - 4) -> need lam*alpha_1^2 >= 4 -> alpha_1 = 6!
    alpha_pin = [Fraction(1), Fraction(6), Fraction(1)]
    zp1 = [Fraction(2), Fraction(1), Fraction(2)]
    zp2 = [Fraction(3), Fraction(1), Fraction(3)]
    # Wait: at y=(1/3, 1, 1/3): (Om y)_0 = 5/3 - 1 - 1/3 = 1/3 > 0, lam = (1/27)*(1/3) = 1/81,
    # (Om y)_1 = 13/3, need lam*alpha_1^2 >= 13/3 => alpha_1^2 >= 351 => alpha_1 = 20!
    alpha_pin = [Fraction(1), Fraction(20), Fraction(1)]
    lamp1, mup1, actp1, Hinv_p1, hgp1, dzp1 = sensitivity(Om_st, zp1, alpha_pin)
    lamp2, mup2, actp2, Hinv_p2, hgp2, dzp2 = sensitivity(Om_st, zp2, alpha_pin)
    require(actp1 == [0, 2] and actp2 == [0, 2], "pinned Stieltjes active set {0,2}")
    require(mup1[1] > 0 and mup2[1] > 0, "pinned Stieltjes floor multiplier > 0")
    require(lamp1 > lamp2 > 0, "pinned Stieltjes multipliers decrease")
    require(all(Hinv_p1[i][j] >= 0 for i in range(2) for j in range(2)), "pinned H_A^{-1} >= 0 at b1")
    require(all(Hinv_p2[i][j] >= 0 for i in range(2) for j in range(2)), "pinned H_A^{-1} >= 0 at b2")
    require(all(v > 0 for v in dzp1) and all(v > 0 for v in dzp2), "pinned Stieltjes dz > 0")

    # 4. Submodularity lattice check on incomparable y_a, y_b in (0, 1]^3:
    # Stieltjes Om_st satisfies f(u) + f(v) < f(y_a) + f(y_b), while mixed-sign Om_path violates it!
    ya = [Fraction(1, 2), Fraction(1, 2), Fraction(1, 3)]
    yb = [Fraction(1, 3), Fraction(1, 2), Fraction(1, 2)]
    u = [min(ya[i], yb[i]) for i in range(3)]
    v = [max(ya[i], yb[i]) for i in range(3)]
    B = lambda vec: sum(fdiv(1, x * x) for x in vec)
    require(B(u) + B(v) == B(ya) + B(yb), "budget conservation identity B(u)+B(v)=B(ya)+B(yb)")
    require(quad_form(Om_st, u) + quad_form(Om_st, v) < quad_form(Om_st, ya) + quad_form(Om_st, yb), "Stieltjes strict submodularity")
    require(quad_form(Om_path, u) + quad_form(Om_path, v) > quad_form(Om_path, ya) + quad_form(Om_path, yb), "mixed-sign path violates submodularity")

    print(
        f"VERIFIED_STIELTJES_AND_SENSITIVITY (-O IMMUNE): checks={checks}/24 "
        f"path_dz1_b1_pos={dz1[0] > 0} path_dz1_b2_neg={dz2[0] < 0} "
        f"stieltjes_full_monotone=True stieltjes_pinned_monotone=True"
    )


if __name__ == "__main__":
    main()
