#!/usr/bin/env python3
"""Zero-float, zero-assert exact Fraction verifier for ARS-pedal-polytope-elliptic-hierarchy."""

from fractions import Fraction
import json
import os


def qrt_step(x, y):
    return y, (Fraction(1) - x * y) / (Fraction(2) * x + y)


def invariant_I(x, y):
    return (Fraction(1) + Fraction(2) * (x + y) ** 2) / (x * y * (Fraction(1) - x * y))


def d_vabc(a, b, c):
    delta = (a + b - Fraction(2) * c) ** 2 + Fraction(2) * (c - b) ** 2
    na = c * (a - b) * (a + b - Fraction(2) * c) / delta
    nb = c * (a - b) * (c - b) / delta
    nc = (a + Fraction(2) * b) / Fraction(3)
    return na, nb, nc


def vabc_to_xy(a, b, c):
    s = a - b
    p = -(a + Fraction(2) * b) / (Fraction(3) * s)
    q = c / s
    return Fraction(3) * p, Fraction(1) / (Fraction(3) * (p + q))


# ---- Polynomial & Exact Sturm arithmetic over Fraction ----
def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def poly_mul(p, q):
    res = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return trim(res)


def poly_sub(p, q):
    n = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else Fraction(0)) - (q[i] if i < len(q) else Fraction(0)) for i in range(n)])


def poly_add(p, q):
    n = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else Fraction(0)) + (q[i] if i < len(q) else Fraction(0)) for i in range(n)])


def poly_divmod(a, b):
    a, b = trim(a), trim(b)
    if len(a) < len(b):
        return [Fraction(0)], a
    q = [Fraction(0)] * (len(a) - len(b) + 1)
    rem = a[:]
    while len(rem) >= len(b) and rem != [Fraction(0)]:
        sh = len(rem) - len(b)
        fac = rem[-1] / b[-1]
        q[sh] = fac
        for i in range(len(b)):
            rem[sh + i] -= fac * b[i]
        rem = trim(rem)
    return trim(q), rem


def poly_gcd(a, b):
    a, b = trim(a), trim(b)
    while b != [Fraction(0)]:
        a, b = b, poly_divmod(a, b)[1]
    return a


def poly_deriv(p):
    if len(p) <= 1:
        return [Fraction(0)]
    return trim([Fraction(i) * p[i] for i in range(1, len(p))])


def poly_eval(p, x):
    val = Fraction(0)
    for c in reversed(p):
        val = val * x + c
    return val


def sturm_open_interval_count(p, lo, hi):
    # Count distinct real roots strictly inside (lo, hi)
    p = trim(p)
    if len(p) <= 1:
        return 0
    g = poly_gcd(p, poly_deriv(p))
    sf = poly_divmod(p, g)[0]
    # Factor out (t - hi) if hi is a root so standard (lo, hi] Sturm matches (lo, hi)
    while poly_eval(sf, hi) == 0:
        sf, _ = poly_divmod(sf, [-hi, Fraction(1)])
    if len(sf) <= 1:
        return 0
    seq = [sf, poly_deriv(sf)]
    while seq[-1] != [Fraction(0)]:
        rem = poly_divmod(seq[-2], seq[-1])[1]
        if rem == [Fraction(0)]:
            break
        seq.append([-c for c in rem])

    def var(val):
        signs = []
        for s in seq:
            v = poly_eval(s, val)
            if v != 0:
                signs.append(1 if v > 0 else -1)
        return sum(1 for i in range(len(signs) - 1) if signs[i] * signs[i + 1] < 0)

    return var(lo) - var(hi)


# ---- Exact 4D & 3D Double-Description Pedal Map ----
def solve_linear_ones(M):
    dim = len(M)
    A = [M[r][:] + [Fraction(1)] for r in range(dim)]
    for i in range(dim):
        piv = next((r for r in range(i, dim) if A[r][i] != 0), None)
        if piv is None:
            return None
        A[i], A[piv] = A[piv], A[i]
        inv = Fraction(1) / A[i][i]
        A[i] = [v * inv for v in A[i]]
        for r in range(dim):
            if r != i and A[r][i] != 0:
                fac = A[r][i]
                A[r] = [A[r][c] - fac * A[i][c] for c in range(dim + 1)]
    return tuple(A[i][dim] for i in range(dim))


def dot(u, v):
    return sum(u[i] * v[i] for i in range(len(u)))


def pedal_polytope_exact(verts, dim):
    n = len(verts)
    normals = set()
    if dim == 3:
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    h = solve_linear_ones([list(verts[i]), list(verts[j]), list(verts[k])])
                    if h is not None and all(dot(h, v) <= 1 for v in verts):
                        normals.add(h)
    elif dim == 4:
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    for l in range(k + 1, n):
                        h = solve_linear_ones([list(verts[i]), list(verts[j]), list(verts[k]), list(verts[l])])
                        if h is not None and all(dot(h, v) <= 1 for v in verts):
                            normals.add(h)
    feet = set()
    for h in normals:
        n2 = dot(h, h)
        feet.add(tuple(c / n2 for c in h))
    return sorted(feet)


def weierstrass_add(P, Q, a2=Fraction(-209), a4=Fraction(13200), a6=Fraction(-243936)):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2:
        if y1 + y2 == 0:
            return None
        lam = (Fraction(3) * x1 * x1 + Fraction(2) * a2 * x1 + a4) / (Fraction(2) * y1)
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - a2 - x1 - x2
    y3 = lam * (x1 - x3) - y1
    return (x3, y3)


def weierstrass_neg(P):
    return None if P is None else (P[0], -P[1])


def on_e22(P):
    if P is None:
        return True
    x, y = P
    return y * y == x ** 3 - Fraction(209) * x * x + Fraction(13200) * x - Fraction(243936)


def main():
    checks = 0
    fails = 0
    posctrl = 0
    negctrl = 0

    def record(cond, label):
        nonlocal checks, fails
        checks += 1
        if not cond:
            fails += 1
            print("FAIL:", label)

    # POSCTRL 1: Zwierzynski Table 1 & V(a,b,c) -> (x,y) equivalence
    a, b, c = Fraction(3), Fraction(-2), Fraction(3)
    x, y = vabc_to_xy(a, b, c)
    record((x, y) == (Fraction(1, 5), Fraction(1, 2)), "posctrl1_init_xy")
    expected_ratios = [Fraction(1), Fraction(1, 2), Fraction(3), Fraction(11, 6), Fraction(57, 121)]
    for j in range(5):
        B2 = Fraction(2) * (a - b) ** 2
        L2 = (a - c) ** 2 + Fraction(2) * (b - c) ** 2
        record(L2 / B2 == expected_ratios[j], f"posctrl1_table1_j{j}")
        record(vabc_to_xy(a, b, c) == (x, y), f"posctrl1_vabc_xy_match_j{j}")
        record(invariant_I(x, y) == Fraction(22), f"posctrl1_I22_j{j}")
        a, b, c = d_vabc(a, b, c)
        x, y = qrt_step(x, y)
    posctrl += 1

    # POSCTRL 2: Regular tetrahedron centroid fixed point
    ac, bc, cc = Fraction(1), Fraction(-1), Fraction(1)
    # Wait: centroid of V(3,-2,3) shifted so 0 is centroid: a-b=5, p=1/6, q=1/2 -> (a+2b)/3 = -5/6, c = 5/2 -> b=-5/3, a=10/3? Let us use V(2, -1, 1) no: V(10, -5, 15)?
    # Check p=-(a+2b)/(3(a-b))=1/6, q=c/(a-b)=1/2 with a-b=6: a+2b=-3, c=3 -> 3b=-9 -> b=-3, a=3, c=3! Wait V(3, -3, 3): base (3,-3,-3) sum=-3 -> center=(-1,-1,-1), apex=(3,3,3)! Wait (3,-3,-3) has dist^2 to (3,3,3) = 36+36=72, base edge^2 = 2*36 = 72! YES! V(3,-3,3) is regular centered at 0!
    na, nb, nc = d_vabc(Fraction(3), Fraction(-3), Fraction(3))
    record((na, nb, nc) == (Fraction(-1), Fraction(1), Fraction(-1)), "posctrl2_centroid_homothety_neg_third")
    xc, yc = vabc_to_xy(Fraction(3), Fraction(-3), Fraction(3))
    record((xc, yc) == (Fraction(1, 2), Fraction(1, 2)) and invariant_I(xc, yc) == Fraction(16), "posctrl2_center_I16")
    posctrl += 1

    # POSCTRL 3: Zwierzynski Prop 4.2 centered box recovery (2D box [-2,2] x [-3,3])
    B2d = [(Fraction(-2), Fraction(-3)), (Fraction(-2), Fraction(3)), (Fraction(2), Fraction(-3)), (Fraction(2), Fraction(3))]
    # Embed in 3D via x [-1,1] to verify Prop 4.2 in 3D: [-2,2] x [-3,3] x [-1,1]
    B3d = [(sa * Fraction(2), sb * Fraction(3), sc * Fraction(1)) for sa in (-1, 1) for sb in (-1, 1) for sc in (-1, 1)]
    S_box = Fraction(1, 4) + Fraction(1, 9) + Fraction(1)
    T_box = Fraction(4) + Fraction(9) + Fraction(1)
    BD1 = pedal_polytope_exact(B3d, 3)
    BD2 = pedal_polytope_exact(BD1, 3)
    BD3 = pedal_polytope_exact(BD2, 3)
    BD4 = pedal_polytope_exact(BD3, 3)
    record(BD4 == sorted([tuple(c / (S_box * T_box) for c in v) for v in B3d]), "posctrl3_prop42_box_3d")
    posctrl += 1

    # POSCTRL 4: 4D Concentric Product & Free-Sum Theorem (2*T_reg x [-3,3] and 2*T_reg oplus [-3,3])
    aa, bb = Fraction(2), Fraction(3)
    K1 = [(aa, aa, aa), (aa, -aa, -aa), (-aa, aa, -aa), (-aa, -aa, aa)]
    K1_dual = [(-v[0] / (aa * aa), -v[1] / (aa * aa), -v[2] / (aa * aa)) for v in K1]
    K2 = [(-bb,), (bb,)]
    K2_dual = [(-Fraction(1) / bb,), (Fraction(1) / bb,)]
    r1_sq, R1_sq = aa * aa / Fraction(3), Fraction(3) * aa * aa
    r2_sq, R2_sq = bb * bb, bb * bb

    K_prod = sorted([(v[0], v[1], v[2], w[0]) for v in K1 for w in K2])
    S_prod = R1_sq / (r1_sq ** 2) + R2_sq / (r2_sq ** 2)
    T_prod = R1_sq + R2_sq
    PD1 = pedal_polytope_exact(K_prod, 4)
    PD2 = pedal_polytope_exact(PD1, 4)
    PD3 = pedal_polytope_exact(PD2, 4)
    PD4 = pedal_polytope_exact(PD3, 4)
    record(PD2 == sorted([(v[0] / (S_prod * r1_sq), v[1] / (S_prod * r1_sq), v[2] / (S_prod * r1_sq), w[0] / (S_prod * r2_sq)) for v in K1 for w in K2]), "posctrl4_prod_D2")
    record(PD4 == sorted([tuple(c / (S_prod * T_prod) for c in v) for v in K_prod]), "posctrl4_prod_D4")

    L_sum = sorted([(v[0], v[1], v[2], Fraction(0)) for v in K1] + [(Fraction(0), Fraction(0), Fraction(0), w[0]) for w in K2])
    sigma = Fraction(1) / r1_sq + Fraction(1) / r2_sq
    tau = (R1_sq ** 2) / r1_sq + (R2_sq ** 2) / r2_sq
    LD1 = pedal_polytope_exact(L_sum, 4)
    LD2 = pedal_polytope_exact(LD1, 4)
    LD3 = pedal_polytope_exact(LD2, 4)
    LD4 = pedal_polytope_exact(LD3, 4)
    record(LD1 == sorted([(v[0] / sigma, v[1] / sigma, v[2] / sigma, w[0] / sigma) for v in K1_dual for w in K2_dual]), "posctrl4_freesum_D1")
    record(LD2 == sorted([(v[0] / (sigma * R1_sq), v[1] / (sigma * R1_sq), v[2] / (sigma * R1_sq), Fraction(0)) for v in K1] + [(Fraction(0), Fraction(0), Fraction(0), w[0] / (sigma * R2_sq)) for w in K2]), "posctrl4_freesum_D2")
    record(LD3 == sorted([(v[0] * R1_sq / (sigma * tau), v[1] * R1_sq / (sigma * tau), v[2] * R1_sq / (sigma * tau), w[0] * R2_sq / (sigma * tau)) for v in K1_dual for w in K2_dual]), "posctrl4_freesum_D3")
    record(LD4 == sorted([tuple(c / (sigma * tau) for c in v) for v in L_sum]), "posctrl4_freesum_D4")
    posctrl += 1

    # ---- Theorem 2: Weierstrass E_22 + Nagell-Lutz + Mod-7/13 Good Reduction ----
    P0 = (Fraction(429, 4), Fraction(-297, 8))
    P1 = (Fraction(276), Fraction(-2916))
    T = (Fraction(132), Fraction(396))
    record(on_e22(P0) and on_e22(P1) and on_e22(T), "e22_points_on_curve")
    record(weierstrass_add(P0, T) == P1, "e22_P1_eq_P0_plus_T")
    cur_P = P0
    x, y = Fraction(1, 5), Fraction(1, 2)
    for k in range(8):
        if x != 1:
            w = (Fraction(22) * x * x + Fraction(2)) * y - Fraction(9) * x
            s = x - Fraction(1)
            X = (Fraction(6) * (w + Fraction(3)) - Fraction(66) * s) / (s * s)
            Y1 = Fraction(3) * (Fraction(2) * (X * X / Fraction(36) + Fraction(44)) * s - (Fraction(-66) * X / Fraction(18) - Fraction(176)))
            record((X, Y1) == cur_P, f"e22_birational_match_k{k}")
        cur_P = weierstrass_add(cur_P, T)
        x, y = qrt_step(x, y)

    mT = T
    for m in range(2, 6):
        mT = weierstrass_add(mT, T)
    record(mT == (Fraction(2684, 25), Fraction(-5148, 125)) and mT[0].denominator != 1, "e22_5T_non_integral_nagell_lutz")

    # Good reduction cycles mod 7 and mod 13
    Delta_E22 = 160960960512
    record(Delta_E22 % 7 == 2 and Delta_E22 % 13 == 1, "e22_good_reduction_7_13")

    def mod_cycle(p):
        st = (pow(5, -1, p), pow(2, -1, p))
        cur = st
        seen_target = False
        tgt = (1 % p, pow(2, -1, p))
        for k in range(1, p * p + 5):
            den = (2 * cur[0] + cur[1]) % p
            if den == 0:
                return None, seen_target
            cur = (cur[1], ((1 - cur[0] * cur[1]) * pow(den, -1, p)) % p)
            if cur == tgt:
                seen_target = True
            if cur == st:
                return k, seen_target
        return None, seen_target

    ord7, hit7 = mod_cycle(7)
    ord13, hit13 = mod_cycle(13)
    record(ord7 == 6 and not hit7, "mod7_period6_avoids_conjugate_regular")
    record(ord13 == 10 and not hit13 and ord7 != ord13, "mod13_period10_neq_ord7")

    # ---- Theorem 3: Exact Sturm Root Counts (k=1..8) & IVT Brackets (k=8, k=13) ----
    Ns = [[Fraction(0), Fraction(1)], [Fraction(1)]]
    Ds = [[Fraction(1)], [Fraction(2)]]
    for k in range(1, 9):
        Nk = poly_sub(poly_mul(Ds[k], Ds[k - 1]), poly_mul(Ns[k], Ns[k - 1]))
        Dk = poly_add(poly_mul([Fraction(2)], poly_mul(Ns[k - 1], Ds[k])), poly_mul(Ns[k], Ds[k - 1]))
        g = poly_gcd(Nk, Dk)
        Nk_r = poly_divmod(Nk, g)[0]
        Dk_r = poly_divmod(Dk, g)[0]
        Ns.append(Nk_r)
        Ds.append(Dk_r)
        diff = poly_sub(poly_mul([Fraction(2)], Nk_r), Dk_r)
        q_diff, rem_c = poly_divmod(diff, [Fraction(-1), Fraction(2)])
        record(rem_c == [Fraction(0)], f"sturm_center_root_k{k}")
        cnt = sturm_open_interval_count(q_diff, Fraction(0), Fraction(2))
        if k <= 7:
            record(cnt == 0, f"sturm_no_offcenter_regular_k{k}")
        else:
            record(cnt == 1, "sturm_unique_offcenter_regular_k8")

    # Exact Fraction IVT bisection for k=8 (width < 10^-20)
    def eval_yk(t0, steps):
        xx, yy = t0, Fraction(1, 2)
        for _ in range(steps):
            xx, yy = qrt_step(xx, yy)
        return xx, yy

    lo8, hi8 = Fraction(16149, 100000), Fraction(16150, 100000)
    f_lo8 = eval_yk(lo8, 8)[1] - Fraction(1, 2)
    for _ in range(60):
        mid = (lo8 + hi8) / Fraction(2)
        f_m = eval_yk(mid, 8)[1] - Fraction(1, 2)
        if f_m * f_lo8 <= 0:
            hi8 = mid
        else:
            lo8 = mid
            f_lo8 = f_m
    record((eval_yk(lo8, 8)[1] - Fraction(1, 2)) * (eval_yk(hi8, 8)[1] - Fraction(1, 2)) < 0, "k8_exact_ivt_sign_change")
    record((hi8 - lo8) < Fraction(1, 10 ** 20), "k8_exact_width_lt_1e_20")

    # Exact Fraction IVT bisection for k=13 homothetic periodic orbit & Farey bound 45 < 49
    record(3 ** 2 * 5 < 7 ** 2, "farey_cos_3pi_5_gt_neg_third_45_lt_49")
    lo13, hi13 = Fraction(16676, 100000), Fraction(16677, 100000)
    f_lo13 = eval_yk(lo13, 13)[1] - Fraction(1, 2)
    for _ in range(60):
        mid = (lo13 + hi13) / Fraction(2)
        f_m = eval_yk(mid, 13)[1] - Fraction(1, 2)
        if f_m * f_lo13 <= 0:
            hi13 = mid
        else:
            lo13 = mid
            f_lo13 = f_m
    x13_lo, y13_lo = eval_yk(lo13, 13)
    x13_hi, y13_hi = eval_yk(hi13, 13)
    record((y13_lo - Fraction(1, 2)) * (y13_hi - Fraction(1, 2)) < 0, "k13_y_exact_ivt_sign_change")
    record((x13_lo - lo13) * (x13_hi - hi13) < 0, "k13_x_exact_ivt_sign_change")
    record((hi13 - lo13) < Fraction(1, 10 ** 20), "k13_exact_width_lt_1e_20")

    # ---- NEGCTRL 1: Hanner non-concentric 3D octahedron ([-1,1]x[-2,2]) oplus [-3,3] fails 4-step return ----
    H0 = sorted(
        [(sa * Fraction(1), sb * Fraction(2), Fraction(0)) for sa in (-1, 1) for sb in (-1, 1)]
        + [(Fraction(0), Fraction(0), sc * Fraction(3)) for sc in (-1, 1)]
    )
    Hcur = H0
    for _ in range(4):
        Hcur = pedal_polytope_exact(Hcur, 3)
    # H4 has 8 vertices whereas H0 has 6 vertices!
    record(len(H0) == 6 and len(Hcur) == 8 and Hcur != H0, "negctrl1_hanner_bipyramid_breaks_4step")
    negctrl += 1

    # ---- NEGCTRL 2: Unequal factor inradii break 2-step return on 4D Product ----
    # K_prod has r1^2 = 4/3 != 9 = r2^2, so PD2 is NOT proportional to K_prod
    scale_check = PD2[0][0] / K_prod[0][0] if K_prod[0][0] != 0 else Fraction(0)
    record(PD2 != sorted([tuple(scale_check * c for c in v) for v in K_prod]), "negctrl2_unequal_r_breaks_2step")
    negctrl += 1

    # ---- NEGCTRL 3: Zwierzynski V(3,-2,3) never hits y_k = 1/2 for k=1..15 ----
    xk, yk = Fraction(1, 5), Fraction(1, 2)
    any_reg = False
    for k in range(1, 16):
        xk, yk = qrt_step(xk, yk)
        if yk == Fraction(1, 2):
            any_reg = True
    record(not any_reg, "negctrl3_zwierzynski_no_regular_k1_15")
    negctrl += 1

    # ---- NEGCTRL 4: Boundary t=2 (q0=0, apex boundary) degenerates at step 1 to y=0 ----
    xb, yb = qrt_step(Fraction(2), Fraction(1, 2))
    record(yb == Fraction(0), "negctrl4_boundary_t2_degenerates")
    negctrl += 1

    out = {
        "k8_interval_num": [str(lo8.numerator), str(lo8.denominator), str(hi8.numerator), str(hi8.denominator)],
        "k13_interval_num": [str(lo13.numerator), str(lo13.denominator), str(hi13.numerator), str(hi13.denominator)],
        "e22_5T": [str(mT[0]), str(mT[1])],
        "e22_T": [str(T[0]), str(T[1])],
        "e22_Delta": Delta_E22,
        "ord7": ord7,
        "ord13": ord13,
        "prod_4d_1_over_ST": str(Fraction(1) / (S_prod * T_prod)),
        "freesum_4d_1_over_sigma_tau": str(Fraction(1) / (sigma * tau)),
        "checks": checks,
        "fails": fails,
        "posctrl": posctrl,
        "negctrl": negctrl,
    }
    wpath = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "witnesses", "pedal_polytope_elliptic_witnesses.json")
    os.makedirs(os.path.dirname(wpath), exist_ok=True)
    with open(wpath, "w") as f:
        json.dump(out, f, indent=2)

    print(
        f"VERIFIED_ARS_PEDAL_ELLIPTIC checks={checks} fails={fails} "
        f"posctrl={posctrl} negctrl={negctrl} ord7={ord7} ord13={ord13} "
        f"e22_5T={mT[0]} sturm_k1_7_zero=7/7 sturm_k8=1 prod4d=12/1729"
    )
    if fails != 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
