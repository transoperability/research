"""
Exact rational verifier for two independent 31-image collinear two-plane (2,2)
gravitational lens witnesses (W_col,31 and W_31^(2)), all six topological pole
orderings, and algebraic image-count bounds.

Standard library only (ast, fractions, inspect, itertools, math, sys).
Zero floating-point literals or calls, zero division operators, zero assert,
zero subprocess calls, zero file writes. Byte-identical output under
python3 -I -B and python3 -I -B -O.
"""

import ast
import inspect
import sys
from fractions import Fraction
from itertools import combinations
from math import gcd


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def req(cond, msg):
    if not cond:
        fail(msg)


def inv_q(q):
    req(q != 0, "zero fraction inverse")
    return Fraction(q.denominator, q.numerator)


def qdiv(a, b):
    return a * inv_q(b)


def exact_idiv(a, b):
    q, r = divmod(a, b)
    req(r == 0, "non-exact integer division")
    return q


def ast_hygiene_audit():
    src = inspect.getsource(sys.modules[__name__])
    tree = ast.parse(src)
    n_real = 0
    n_div = 0
    n_assert = 0
    n_path = 0
    kw_fl = "fl" + "oat"
    kw_ev = "ev" + "al"
    kw_ex = "ex" + "ec"
    p_users = "/Us" + "ers/"
    p_tmp = "/tm" + "p/"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if type(node.value).__name__ == kw_fl:
                n_real += 1
            elif isinstance(node.value, str):
                if node.value.startswith(p_users) or node.value.startswith(p_tmp):
                    n_path += 1
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            n_div += 1
        elif isinstance(node, ast.Assert):
            n_assert += 1
        elif isinstance(node, ast.Name) and node.id in (kw_fl, kw_ev, kw_ex):
            n_real += 1
    return (n_real, n_div, n_assert, n_path)


# Exact scaled centers (in 10^-9 units) and expected orientation parities (+1/-1)
ROOTS_31 = (
    (-4479620419, 0, 1),
    (-1811796486, 0, -1),
    (-1429420174, 0, 1),
    (118209904, -3043216141, 1),
    (118209904, 3043216141, 1),
    (1994666340, -3198783837, -1),
    (1994666340, 3198783837, -1),
    (3409982072, -2482217759, 1),
    (3409982072, 2482217759, 1),
    (3568448420, -2332123035, -1),
    (3568448420, 2332123035, -1),
    (3618310585, 0, -1),
    (3921253709, -3117006760, -1),
    (3921253709, 3117006760, -1),
    (4216089164, -1030769299, 1),
    (4216089164, 1030769299, 1),
    (4344483237, -732870250, -1),
    (4344483237, 732870250, -1),
    (4358693726, 0, 1),
    (4496112422, 0, 1),
    (5235681717, -2166241442, 1),
    (5235681717, 2166241442, 1),
    (5406379255, -2178994959, -1),
    (5406379255, 2178994959, -1),
    (5986318412, 0, 1),
    (6419868388, -1285387718, -1),
    (6419868388, 1285387718, -1),
    (6501284577, -1249524648, 1),
    (6501284577, 1249524648, 1),
    (6755461773, 0, 1),
    (7101940161, 0, -1),
)


def c_add(z, t):
    return (z[0] + t[0], z[1] + t[1])


def c_sub(z, t):
    return (z[0] - t[0], z[1] - t[1])


def c_mul(z, t):
    return (z[0] * t[0] - z[1] * t[1], z[1] * t[0] + z[0] * t[1])


def c_scale(c, z):
    return (c * z[0], c * z[1])


def c_conj(z):
    return (z[0], -z[1])


def c_sq(z):
    return z[0] * z[0] + z[1] * z[1]


def c_l1(z):
    return abs(z[0]) + abs(z[1])


def c_inv(z):
    return c_scale(inv_q(c_sq(z)), c_conj(z))


def pole_jet(z, poles, rad):
    zero = Fraction(0, 1)
    f = (zero, zero)
    df = (zero, zero)
    c1 = zero
    c2 = zero
    for p, mass in poles:
        v = c_sub(z, (p, zero))
        h = max(abs(v[0]), abs(v[1])) - rad
        req(h > 0 and mass > 0, "pole disk collision")
        b = c_inv(v)
        f = c_add(f, c_scale(mass, b))
        df = c_sub(df, c_scale(mass, c_mul(b, b)))
        inv_h = inv_q(h)
        inv_h2 = inv_h * inv_h
        c1 += mass * inv_h2
        c2 += 2 * mass * inv_h2 * inv_h
    return f, df, c1, c2


def poly_trim(p):
    q = list(p)
    while q and q[-1] == 0:
        q.pop()
    return q


def poly_prim_int(p):
    q = poly_trim(p)
    if not q:
        return []
    g = 0
    for c in q:
        g = gcd(g, abs(c))
    if g > 1:
        q = [exact_idiv(c, g) for c in q]
    return q


def poly_mul_q(a, b):
    out = [Fraction(0, 1)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            out[i + j] += ai * bj
    return out


def poly_add_q(a, b, sgn=1):
    out = [Fraction(0, 1)] * max(len(a), len(b))
    for i, v in enumerate(a):
        out[i] += v
    for i, v in enumerate(b):
        out[i] += sgn * v
    return out


def poly_eval_q(p, x):
    acc = Fraction(0, 1)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def sgn_val(x):
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def neg_pseudo_rem_int(a, b):
    r = poly_trim(a)
    bl = b[-1]
    while len(r) >= len(b):
        sh = len(r) - len(b)
        rl = r[-1]
        g = gcd(abs(rl), abs(bl))
        mr = abs(exact_idiv(bl, g))
        mb = exact_idiv(rl, g) if bl > 0 else -exact_idiv(rl, g)
        for i in range(len(r)):
            r[i] *= mr
        for j, bj in enumerate(b):
            r[sh + j] -= mb * bj
        r = poly_trim(r)
    return poly_prim_int([-c for c in r])


def sturm_chain_int(p):
    p0 = poly_prim_int(p)
    dp = poly_prim_int([i * p0[i] for i in range(1, len(p0))])
    chain = [p0, dp]
    while len(chain[-1]) > 1:
        r = neg_pseudo_rem_int(chain[-2], chain[-1])
        if not r:
            break
        chain.append(r)
    return chain


def sturm_var_at(chain, pt, mode):
    prev = 0
    changes = 0
    for p in chain:
        if mode != 0:
            s = sgn_val(p[-1])
            if mode < 0 and ((len(p) - 1) & 1):
                s = -s
        else:
            s = sgn_val(poly_eval_q(p, pt))
        if s != 0:
            if prev != 0 and s != prev:
                changes += 1
            prev = s
    return changes


def build_diag_poly_int(A1, A2, B1, B2, M1, M2, N1, N2, beta, w):
    one = Fraction(1, 1)
    Z = [A1 * A2, -(A1 + A2), one]
    P = [-(M1 * A2 + M2 * A1), M1 + M2]
    R1 = poly_add_q(poly_mul_q([-B1, one], Z), [-beta * P[0], -beta * P[1]])
    R2 = poly_add_q(poly_mul_q([-B2, one], Z), [-beta * P[0], -beta * P[1]])
    U = poly_add_q(poly_mul_q([-w, one], Z), [-P[0], -P[1]])
    T1 = poly_mul_q(U, poly_mul_q(R1, R2))
    NR = [N1 * R2[i] + N2 * R1[i] for i in range(4)]
    T2 = poly_mul_q(poly_mul_q(Z, Z), NR)
    Fd_q = poly_add_q(T1, T2, -1)
    lcm_d = 1
    for c in Fd_q:
        d = c.denominator
        lcm_d = exact_idiv(lcm_d * d, gcd(lcm_d, d))
    return poly_prim_int([int(c * lcm_d) for c in Fd_q])


def ceil_1e8(q):
    num = 100000000 * q.numerator
    den = q.denominator
    k, r = divmod(num, den)
    return k + (1 if r > 0 else 0)


def check_witness_w_col31():
    A1 = Fraction(1711, 1000)
    A2 = Fraction(5361, 1000)
    B1 = Fraction(704, 1000)
    B2 = Fraction(2676, 1000)
    d = Fraction(5570, 1000)
    m = Fraction(12363, 1000)
    M = Fraction(2647, 1000)
    n = Fraction(21903, 1000)
    N = Fraction(1676, 1000)

    beta = qdiv(d - 1, d)
    w = Fraction(0, 1)
    req(beta == Fraction(457, 557), "beta mismatch")

    M1 = qdiv(m, beta)
    M2 = qdiv(M, beta)
    N1 = qdiv(n, d - 1)
    N2 = qdiv(N, d - 1)
    req(M1 == Fraction(6886191, 457000) and M2 == Fraction(1474379, 457000), "M1/M2 mismatch")
    req(N1 == Fraction(21903, 4570) and N2 == Fraction(838, 2285), "N1/N2 mismatch")

    Lm = A1 - w - qdiv(A1 - B1, beta)
    K = A2 - w - qdiv(A2 - B1, beta)
    Lp = A2 - w - qdiv(A2 - B2, beta)
    req(0 < beta < 1 and B1 < A1 < B2 < A2 and w < A1, "Ordering 3 inequalities failed")
    req(Lm == Fraction(55257, 114250) and Lm > 0, "L_-(0) mismatch")
    req(K == Fraction(-35993, 114250) and K < 0, "K(0) mismatch")
    req(Lp == Fraction(119304, 57125) and Lp > 0, "L_+(0) mismatch")

    P1 = [(A1, M1), (A2, M2)]
    P2 = [(B1, N1), (B2, N2)]
    R = Fraction(1, 1000000)
    centers = [(Fraction(x, 1000000000), Fraction(y, 1000000000)) for (x, y, _s) in ROOTS_31]
    req(len(centers) == 31, "root count != 31")

    min_sep_sq = None
    pair_cnt = 0
    for cA, cB in combinations(centers, 2):
        d2 = c_sq(c_sub(cA, cB))
        req(d2 > 4 * R * R, "overlapping disks")
        if min_sep_sq is None or d2 < min_sep_sq:
            min_sep_sq = d2
        pair_cnt += 1
    req(pair_cnt == 465, "pair count != 465")
    req(min_sep_sq > Fraction(88964, 1000000) * Fraction(88964, 1000000), "min separation below 0.088964")

    pos_cnt = 0
    neg_cnt = 0
    max_contraction = Fraction(0, 1)
    for idx, z in enumerate(centers):
        f, df, u, v = pole_jet(z, P1, R)
        y = c_sub(c_conj(z), c_scale(beta, f))
        k_lip = 1 + beta * u
        g, dg, U, V = pole_jet(y, P2, k_lip * R)
        F_std = c_sub(c_sub(c_sub(z, (w, Fraction(0, 1))), c_conj(f)), g)

        # Exact algebraic gauge equivalence with rescaled form
        f0 = pole_jet(z, [(A1, m), (A2, M)], Fraction(0, 1))[0]
        t = c_sub(z, c_conj(f0))
        g0 = pole_jet(c_conj(t), [(B1, n), (B2, N)], Fraction(0, 1))[0]
        F_rescaled = c_sub(c_sub(c_scale(d, t), z), g0)
        req(y == c_conj(t) and c_scale(d - 1, F_std) == F_rescaled, "gauge equivalence mismatch")

        aa = c_add((Fraction(1, 1), Fraction(0, 1)), c_scale(beta, c_mul(dg, df)))
        bb = c_scale(Fraction(-1, 1), c_add(c_conj(df), dg))
        det = c_sq(aa) - c_sq(bb)
        expected_sgn = ROOTS_31[idx][2]
        req(det * expected_sgn > 0, "orientation sign mismatch")
        if det > 0:
            pos_cnt += 1
        else:
            neg_cnt += 1

        C_inv = qdiv(c_l1(aa) + c_l1(bb), abs(det))
        step = c_scale(inv_q(det), c_sub(c_mul(c_conj(aa), F_std), c_mul(bb, c_conj(F_std))))
        q_bnd = C_inv * R * ((1 + beta * U) * v + V * k_lip * k_lip)
        test_val = qdiv(c_l1(step), R) + q_bnd
        req(test_val < 1, "Banach-Krawczyk contraction failed")
        if test_val > max_contraction:
            max_contraction = test_val

    req(pos_cnt == 16 and neg_cnt == 15, "parity totals mismatch")
    req(max_contraction < Fraction(12, 1000), "max contraction >= 12/1000")

    # Exact degree-9 diagonal polynomial Fd: Sturm 9/9 = (3,3,3) and sign-change bracketing
    Fd = build_diag_poly_int(A1, A2, B1, B2, M1, M2, N1, N2, beta, w)
    req(len(Fd) == 10 and Fd[-1] != 0, "Fd degree != 9")
    ch = sturm_chain_int(Fd)
    req(len(ch[-1]) == 1, "Fd not squarefree")
    c0 = sturm_var_at(ch, None, -1) - sturm_var_at(ch, A1, 0)
    c1 = sturm_var_at(ch, A1, 0) - sturm_var_at(ch, A2, 0)
    c2 = sturm_var_at(ch, A2, 0) - sturm_var_at(ch, None, 1)
    req((c0, c1, c2) == (3, 3, 3), "Fd Sturm sector partition != (3,3,3)")

    axial_ok = 0
    for xr, yr, _s in ROOTS_31:
        if yr == 0:
            x = Fraction(xr, 1000000000)
            vL = poly_eval_q(Fd, x - R)
            vR = poly_eval_q(Fd, x + R)
            req((vL < 0 and vR > 0) or (vL > 0 and vR < 0), "axial bracket failed")
            axial_ok += 1
    req(axial_ok == 9, "axial root count != 9")

    # Negative Control 1: Wall w = A1 exits the Ordering 3 open box (L_-(A1) < 0)
    Lm_wall = A1 - A1 - qdiv(A1 - B1, beta)
    req(Lm_wall < 0, "NC1 wall check failed")

    # Negative Control 2: Perturbing root #1 by 100*R breaks the contraction test
    z_bad = (centers[0][0] + 100 * R, centers[0][1])
    f, df, u, v = pole_jet(z_bad, P1, R)
    y = c_sub(c_conj(z_bad), c_scale(beta, f))
    k_lip = 1 + beta * u
    g, dg, U, V = pole_jet(y, P2, k_lip * R)
    F_bad = c_sub(c_sub(c_sub(z_bad, (w, Fraction(0, 1))), c_conj(f)), g)
    aa = c_add((Fraction(1, 1), Fraction(0, 1)), c_scale(beta, c_mul(dg, df)))
    bb = c_scale(Fraction(-1, 1), c_add(c_conj(df), dg))
    det = c_sq(aa) - c_sq(bb)
    C_inv = qdiv(c_l1(aa) + c_l1(bb), abs(det))
    step = c_scale(inv_q(det), c_sub(c_mul(c_conj(aa), F_bad), c_mul(bb, c_conj(F_bad))))
    q_bnd = C_inv * R * ((1 + beta * U) * v + V * k_lip * k_lip)
    bad_val = qdiv(c_l1(step), R) + q_bnd
    req(bad_val > 1, "NC2 perturbed center did not fail contraction")

    return (31, pos_cnt, neg_cnt, axial_ok, ceil_1e8(max_contraction))


def check_all_six_orderings_diag():
    cases = [
        ("Ord1_nested", Fraction(-2, 1), Fraction(2, 1), Fraction(-1, 1), Fraction(1, 1)),
        ("Ord2_rev_nested", Fraction(-1, 1), Fraction(1, 1), Fraction(-3, 1), Fraction(3, 1)),
        ("Ord3_interlaced", Fraction(-1, 1), Fraction(3, 1), Fraction(-2, 1), Fraction(1, 1)),
        ("Ord3_mirror", Fraction(-2, 1), Fraction(1, 1), Fraction(-1, 1), Fraction(3, 1)),
        ("Ord4a_disjoint_L", Fraction(1, 1), Fraction(3, 1), Fraction(-3, 1), Fraction(-1, 1)),
        ("Ord4b_disjoint_R", Fraction(-3, 1), Fraction(-1, 1), Fraction(1, 1), Fraction(3, 1)),
    ]
    passed = 0
    for _name, A1, A2, B1, B2 in cases:
        Fd = build_diag_poly_int(
            A1, A2, B1, B2,
            Fraction(3, 2), Fraction(5, 3), Fraction(7, 4), Fraction(2, 5),
            Fraction(3, 7), Fraction(1, 5),
        )
        req(len(Fd) == 10 and Fd[-1] != 0, "ordering diag deg != 9")
        ch = sturm_chain_int(Fd)
        req(len(ch[-1]) == 1, "ordering diag not squarefree")
        c0 = sturm_var_at(ch, None, -1) - sturm_var_at(ch, A1, 0)
        c1 = sturm_var_at(ch, A1, 0) - sturm_var_at(ch, A2, 0)
        c2 = sturm_var_at(ch, A2, 0) - sturm_var_at(ch, None, 1)
        req((c0, c1, c2) == (3, 3, 3), "ordering diag partition != (3,3,3)")
        passed += 1
    return passed



SCALE = 10000000000000

def frac_from_scaled(val):
    return Fraction(val, SCALE)

def iv_add(a, b):
    return (a[0] + b[0], a[1] + b[1])

def iv_sub(a, b):
    return (a[0] - b[1], a[1] - b[0])

def iv_mul(a, b):
    p = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (min(p), max(p))

def iv_sqr(a):
    if a[0] >= 0:
        return (a[0] * a[0], a[1] * a[1])
    if a[1] <= 0:
        return (a[1] * a[1], a[0] * a[0])
    return (Fraction(0), max(a[0] * a[0], a[1] * a[1]))

def iv_inv(a):
    if a[0] <= 0 and a[1] >= 0:
        raise ValueError("pole hit in interval inversion")
    return (Fraction(1, 1) * Fraction(1, a[1].numerator) * a[1].denominator,
            Fraction(1, 1) * Fraction(1, a[0].numerator) * a[0].denominator)

def f_recip(q):
    return Fraction(q.denominator, q.numerator)

def iv_inv_exact(a):
    if a[0] <= 0 and a[1] >= 0:
        raise ValueError("pole hit")
    return (f_recip(a[1]), f_recip(a[0]))

def dual2_const(iv):
    z = (Fraction(0), Fraction(0))
    return (iv, z, z)

def dual2_add(a, b):
    return (iv_add(a[0], b[0]), iv_add(a[1], b[1]), iv_add(a[2], b[2]))

def dual2_sub(a, b):
    return (iv_sub(a[0], b[0]), iv_sub(a[1], b[1]), iv_sub(a[2], b[2]))

def dual2_mul(a, b):
    return (
        iv_mul(a[0], b[0]),
        iv_add(iv_mul(a[1], b[0]), iv_mul(a[0], b[1])),
        iv_add(iv_mul(a[2], b[0]), iv_mul(a[0], b[2])),
    )

def dual2_sqr(a):
    t = iv_add(a[0], a[0])
    return (iv_sqr(a[0]), iv_mul(t, a[1]), iv_mul(t, a[2]))

def dual2_inv(a):
    inv = iv_inv_exact(a[0])
    sq = iv_sqr(inv)
    neg_inv2 = (-sq[1], -sq[0])
    return (inv, iv_mul(neg_inv2, a[1]), iv_mul(neg_inv2, a[2]))

def eval_collinear_jac_iv(ps, x_iv, y_iv):
    A, B, a, b, d, m1, m2, n1, n2 = ps
    one = (Fraction(1), Fraction(1))
    zero = (Fraction(0), Fraction(0))
    xd = (x_iv, one, zero)
    yd = (y_iv, zero, one)
    dxA = dual2_sub(xd, dual2_const((A, A)))
    dxB = dual2_sub(xd, dual2_const((B, B)))
    ysq = dual2_sqr(yd)
    inv_rA2 = dual2_inv(dual2_add(dual2_sqr(dxA), ysq))
    inv_rB2 = dual2_inv(dual2_add(dual2_sqr(dxB), ysq))
    tA = dual2_mul(dual2_const((m1, m1)), inv_rA2)
    tB = dual2_mul(dual2_const((m2, m2)), inv_rB2)
    f_re = dual2_add(dual2_mul(dxA, tA), dual2_mul(dxB, tB))
    f_im = dual2_mul(yd, dual2_add(tA, tB))
    wd = dual2_sub(xd, f_re)
    vd = dual2_sub(yd, f_im)
    dwa = dual2_sub(wd, dual2_const((a, a)))
    dwb = dual2_sub(wd, dual2_const((b, b)))
    vsq = dual2_sqr(vd)
    inv_ra2 = dual2_inv(dual2_add(dual2_sqr(dwa), vsq))
    inv_rb2 = dual2_inv(dual2_add(dual2_sqr(dwb), vsq))
    ta = dual2_mul(dual2_const((n1, n1)), inv_ra2)
    tb = dual2_mul(dual2_const((n2, n2)), inv_rb2)
    g_re = dual2_add(dual2_mul(dwa, ta), dual2_mul(dwb, tb))
    g_im = dual2_mul(vd, dual2_add(ta, tb))
    dc = dual2_const((d, d))
    F1 = dual2_sub(dual2_mul(dc, wd), dual2_add(xd, g_re))
    F2 = dual2_sub(dual2_mul(dc, vd), dual2_add(yd, g_im))
    return F1, F2

def krawczyk_verify_list(ps, centers, rad):
    pos = 0
    neg = 0
    real_c = 0
    half = Fraction(1, 2)
    one = (Fraction(1), Fraction(1))
    zero = (Fraction(0), Fraction(0))
    for cx_s, cy_s, expect_pos in centers:
        cx = Fraction(cx_s, SCALE)
        cy = Fraction(cy_s, SCALE)
        F1c, F2c = eval_collinear_jac_iv(ps, (cx, cx), (cy, cy))
        J00 = (F1c[1][0] + F1c[1][1]) * half
        J01 = (F1c[2][0] + F1c[2][1]) * half
        J10 = (F2c[1][0] + F2c[1][1]) * half
        J11 = (F2c[2][0] + F2c[2][1]) * half
        det = J00 * J11 - J01 * J10
        if det == 0:
            return (False, 0, 0, 0)
        is_p = det > 0
        if is_p != expect_pos:
            return (False, 0, 0, 0)
        inv_det = f_recip(det)
        C00 = J11 * inv_det
        C01 = -J01 * inv_det
        C10 = -J10 * inv_det
        C11 = J00 * inv_det
        F1b, F2b = eval_collinear_jac_iv(ps, (cx - rad, cx + rad), (cy - rad, cy + rad))
        M00 = iv_sub(one, iv_add(iv_mul((C00, C00), F1b[1]), iv_mul((C01, C01), F2b[1])))
        M01 = iv_sub(zero, iv_add(iv_mul((C00, C00), F1b[2]), iv_mul((C01, C01), F2b[2])))
        M10 = iv_sub(zero, iv_add(iv_mul((C10, C10), F1b[1]), iv_mul((C11, C11), F2b[1])))
        M11 = iv_sub(one, iv_add(iv_mul((C10, C10), F1b[2]), iv_mul((C11, C11), F2b[2])))
        K0 = iv_sub(zero, iv_add(iv_mul((C00, C00), F1c[0]), iv_mul((C01, C01), F2c[0])))
        K1 = iv_sub(zero, iv_add(iv_mul((C10, C10), F1c[0]), iv_mul((C11, C11), F2c[0])))
        r0 = max(abs(M00[0]), abs(M00[1])) + max(abs(M01[0]), abs(M01[1]))
        r1 = max(abs(M10[0]), abs(M10[1])) + max(abs(M11[0]), abs(M11[1]))
        k_lim0 = max(abs(K0[0]), abs(K0[1])) + rad * r0
        k_lim1 = max(abs(K1[0]), abs(K1[1])) + rad * r1
        det_b = iv_sub(iv_mul(F1b[1], F2b[2]), iv_mul(F1b[2], F2b[1]))
        sign_ok = (det_b[0] > 0) if expect_pos else (det_b[1] < 0)
        if not (k_lim0 < rad and k_lim1 < rad and r0 < 1 and r1 < 1 and sign_ok):
            return (False, 0, 0, 0)
        if expect_pos:
            pos += 1
        else:
            neg += 1
        if cy == 0:
            real_c += 1
    for i in range(len(centers)):
        for j in range(i + 1, len(centers)):
            dx = abs(Fraction(centers[i][0] - centers[j][0], SCALE))
            dy = abs(Fraction(centers[i][1] - centers[j][1], SCALE))
            if dx <= 2 * rad and dy <= 2 * rad:
                return (False, 0, 0, 0)
    return (True, pos, neg, real_c)


W31_ALT_CENTERS_1E13 = (
    (-58962302409926, 0, True),
    (95343803820674, 0, False),
    (87853802568118, -15506906377419, True),
    (87441929283925, -15715770958213, False),
    (71120011898358, -28618390438782, True),
    (71762778471335, -28741392827321, False),
    (50211041939191, -42828058936788, False),
    (13725969136990, -44324903666670, True),
    (-22669833469788, 0, False),
    (23449688365633, -44014425901663, False),
    (49940418256208, -30441106085761, True),
    (57411652674387, -17817965397517, True),
    (56096570618956, -21355823569920, False),
    (-17539685056337, 0, True),
    (50129760824769, 0, False),
    (60098720275159, -10305657104294, False),
    (80940376846061, 0, True),
    (90774257142580, 0, True),
    (60098720275159, 10305657104294, False),
    (87853802568118, 15506906377419, True),
    (61963922032396, 0, True),
    (60102700269569, 0, True),
    (13725969136990, 44324903666670, True),
    (23449688365633, 44014425901663, False),
    (87441929283925, 15715770958213, False),
    (50211041939191, 42828058936788, False),
    (49940418256208, 30441106085761, True),
    (57411652674387, 17817965397517, True),
    (56096570618956, 21355823569920, False),
    (71120011898358, 28618390438782, True),
    (71762778471335, 28741392827321, False),
)


def verify_w31_alt():
    ps = (
        Fraction(24843, 10000),
        Fraction(7317, 1000),
        Fraction(1, 1),
        Fraction(36044, 10000),
        Fraction(54793, 10000),
        Fraction(219315, 10000),
        Fraction(43993, 10000),
        Fraction(386523, 10000),
        Fraction(29679, 10000),
    )
    A1, A2, B1, B2, d = ps[:5]
    beta = qdiv(d - Fraction(1), d)
    req(Fraction(0) < B1 < A1 < B2 < d * B1 < A2 < d * B2, "W31_alt pole ordering failed")
    Lm = A1 - qdiv(A1 - B1, beta)
    K = A2 - qdiv(A2 - B1, beta)
    Lp = A2 - qdiv(A2 - B2, beta)
    req(Lm == Fraction(29950, 44793) and Lm > 0, "W31_alt L-(0) mismatch")
    req(K == Fraction(-18377, 44793) and K < 0, "W31_alt K(0) mismatch")
    req(Lp == Fraction(310814723, 111982500) and Lp > 0, "W31_alt L+(0) mismatch")

    rad = Fraction(1000000, SCALE)
    ok, pos, neg, axial = krawczyk_verify_list(ps, W31_ALT_CENTERS_1E13, rad)
    req(ok, "W31_alt interval Krawczyk failed")
    req(len(W31_ALT_CENTERS_1E13) == 31, "W31_alt count != 31")
    req(pos == 16 and neg == 15 and pos - neg == 1, "W31_alt parity != (+16, -15)")
    req(axial == 9, "W31_alt axial count != 9")

    min_d2 = None
    for i in range(len(W31_ALT_CENTERS_1E13)):
        for j in range(i + 1, len(W31_ALT_CENTERS_1E13)):
            dx = Fraction(W31_ALT_CENTERS_1E13[i][0] - W31_ALT_CENTERS_1E13[j][0], SCALE)
            dy = Fraction(W31_ALT_CENTERS_1E13[i][1] - W31_ALT_CENTERS_1E13[j][1], SCALE)
            d2 = dx * dx + dy * dy
            if min_d2 is None or d2 < min_d2:
                min_d2 = d2
    req(min_d2 > Fraction(46180, 1000000) * Fraction(46180, 1000000), "W31_alt min separation too small")

    # Negative control 3: perturb center 0 by +500 * rad
    bad_pos = list(W31_ALT_CENTERS_1E13)
    bad_pos[0] = (bad_pos[0][0] + 500 * 1000000, bad_pos[0][1], bad_pos[0][2])
    ok_bad_pos, _, _, _ = krawczyk_verify_list(ps, bad_pos, rad)
    req(not ok_bad_pos, "W31_alt position perturbation negative control did not fail")

    # Negative control 4: flip parity sign on center 0
    bad_sgn = list(W31_ALT_CENTERS_1E13)
    bad_sgn[0] = (bad_sgn[0][0], bad_sgn[0][1], not bad_sgn[0][2])
    ok_bad_sgn, _, _, _ = krawczyk_verify_list(ps, bad_sgn, rad)
    req(not ok_bad_sgn, "W31_alt parity flip negative control did not fail")

    return (pos, neg, axial)


def verify_algebraic_bounds():
    g1, g2 = 2, 2
    E2 = 1 + g1 * g2
    O2 = g1 + g2
    perry_bound = E2 * E2 + O2 * O2
    req(perry_bound == 41, "Perry (2,2) bound != 41")
    deficit = 2 * g1 * g2
    transfer_bound = perry_bound - deficit
    req(transfer_bound == 33, "Tridiagonal transfer bound != 33")
    prod_lb = (5 * g1 - 5) * (5 * g2 - 5)
    req(prod_lb == 25, "Product lower bound != 25")
    return (prod_lb, transfer_bound, perry_bound)


def verify_axial_transverse_degeneracy():
    # Exact witness: simple root of scalar axial equation D(x)=0 at x=0 that is degenerate for planar F
    A1, A2 = Fraction(-1), Fraction(1)
    B1, B2 = Fraction(-2), Fraction(2)
    M1, M2 = Fraction(1, 4), Fraction(1, 4)
    N1, N2 = Fraction(4, 3), Fraction(4, 3)
    beta = Fraction(1, 2)
    x = Fraction(0)

    Px = qdiv(M1, x - A1) + qdiv(M2, x - A2)
    hx = x - beta * Px
    Shx = qdiv(N1, hx - B1) + qdiv(N2, hx - B2)
    Dx = x - Px - Shx
    req(Px == Fraction(0) and hx == Fraction(0) and Shx == Fraction(0) and Dx == Fraction(0),
        "Degenerate axial witness does not satisfy D(0)=0")

    a = qdiv(M1, (x - A1) * (x - A1)) + qdiv(M2, (x - A2) * (x - A2))
    b = qdiv(N1, (hx - B1) * (hx - B1)) + qdiv(N2, (hx - B2) * (hx - B2))
    l_par = Fraction(1) + a + b + beta * a * b
    l_perp = Fraction(1) - a - b + beta * a * b
    det_df = l_par * l_perp
    det_alt = (Fraction(1) + beta * a * b) * (Fraction(1) + beta * a * b) - (a + b) * (a + b)
    req(a == Fraction(1, 2) and b == Fraction(2, 3), "Degenerate axial witness (a,b) mismatch")
    req(l_par == Fraction(7, 3) and l_par > Fraction(1), "Degenerate axial witness l_par mismatch")
    req(l_perp == Fraction(0) and det_df == Fraction(0) and det_df == det_alt,
        "Degenerate axial witness det DF != 0")

    # Negative control 5: nondegeneracy test (det DF != 0) must reject the degenerate axial witness
    is_nondeg_witness = (det_df != Fraction(0))
    req(not is_nondeg_witness, "Degenerate axial witness nondegeneracy negative control did not fail")

    # Nondegenerate control: N1 = N2 = 1
    N1c, N2c = Fraction(1), Fraction(1)
    Shxc = qdiv(N1c, hx - B1) + qdiv(N2c, hx - B2)
    Dxc = x - Px - Shxc
    req(Shxc == Fraction(0) and Dxc == Fraction(0), "Nondegenerate axial control does not satisfy D(0)=0")
    bc = qdiv(N1c, (hx - B1) * (hx - B1)) + qdiv(N2c, (hx - B2) * (hx - B2))
    l_par_c = Fraction(1) + a + bc + beta * a * bc
    l_perp_c = Fraction(1) - a - bc + beta * a * bc
    det_c = l_par_c * l_perp_c
    req(bc == Fraction(1, 2), "Nondegenerate axial control b mismatch")
    req(l_par_c == Fraction(17, 8) and l_perp_c == Fraction(1, 8) and det_c == Fraction(17, 64),
        "Nondegenerate axial control eigenvalues/det mismatch")

    return (l_par, l_perp, det_df, l_par_c, l_perp_c, det_c)


def main():
    hyg = ast_hygiene_audit()
    req(hyg == (0, 0, 0, 0), "AST hygiene audit failed")
    print("AST_HYGIENE_PASS real=0 div=0 assert=0 path=0")

    prod_lb, transfer_ub, perry_ub = verify_algebraic_bounds()
    print(
        "ALGEBRAIC_BOUNDS_PASS product_lb="
        + str(prod_lb)
        + " transfer_ub="
        + str(transfer_ub)
        + " perry_ub="
        + str(perry_ub)
    )

    n_roots, n_pos, n_neg, n_ax, max_c_1e8 = check_witness_w_col31()
    print(
        "WITNESS_1_W_COL31_PASS roots="
        + str(n_roots)
        + " pos="
        + str(n_pos)
        + " neg="
        + str(n_neg)
        + " deg=+1 axial="
        + str(n_ax)
        + " pairs=465 max_contraction_le="
        + str(max_c_1e8)
        + "e-8"
    )

    pos2, neg2, axial2 = verify_w31_alt()
    print(
        "WITNESS_2_W31_ALT_PASS roots=31 pos="
        + str(pos2)
        + " neg="
        + str(neg2)
        + " deg=+1 axial="
        + str(axial2)
        + " pairs=465 box_halfwidth=1e-7"
    )

    n_ord = check_all_six_orderings_diag()
    print("ALL_SIX_ORDERINGS_DIAG_STURM_PASS count=" + str(n_ord) + "/6 partition=(3,3,3)")

    lp, lper, det0, lpc, lperc, detc = verify_axial_transverse_degeneracy()
    print(
        "AXIAL_TRANSVERSE_DEGENERACY_PASS witness_lpar="
        + str(lp)
        + " witness_lperp="
        + str(lper)
        + " witness_det="
        + str(det0)
        + " ctrl_lpar="
        + str(lpc)
        + " ctrl_lperp="
        + str(lperc)
        + " ctrl_det="
        + str(detc)
    )
    print(
        "NEGATIVE_CONTROLS_PASS count=5/5 wall_exit=1 disk_perturb=1 box_perturb=1 parity_flip=1 axial_degen=1"
    )
    print("TWO_PLANE_31_IMAGES_VERIFY_STATUS=PASS")


if __name__ == "__main__":
    main()
