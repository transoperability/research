from fractions import Fraction
import sys


def frac_div(a, b):
    return Fraction(a, b) if isinstance(a, int) and isinstance(b, int) else a * Fraction(b.denominator, b.numerator)


def pedal_2d(px, py, ux, uy, vx, vy):
    dx = vx - ux
    dy = vy - uy
    num = (px - ux) * dx + (py - uy) * dy
    den = dx * dx + dy * dy
    t = frac_div(num, den)
    return (ux + t * dx, uy + t * dy)


def pedal_poly_2d(verts, px, py):
    n = len(verts)
    res = []
    for i in range(n):
        j = (i + 1) % n
        res.append(pedal_2d(px, py, verts[i][0], verts[i][1], verts[j][0], verts[j][1]))
    return res


def dist2(u, v):
    return sum((a - b) * (a - b) for a, b in zip(u, v))


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def sub(u, v):
    return tuple(a - b for a, b in zip(u, v))


def cross3(u, v):
    return (
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    )


def c_mul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def c_inv(u):
    n2 = u[0] * u[0] + u[1] * u[1]
    return (frac_div(u[0], n2), frac_div(-u[1], n2))


def q_ab_val(a, b, x, y):
    # Q_{a,b}(z) = z^4 - 2(a^2 - b^2)z^2 + (a^2 + b^2)^2, z = x + i y
    x2 = x * x
    y2 = y * y
    a2 = a * a
    b2 = b * b
    re_q = (x2 * x2 - 6 * x2 * y2 + y2 * y2) - 2 * (a2 - b2) * (x2 - y2) + (a2 + b2) * (a2 + b2)
    im_q = 4 * x * y * (x2 - y2 - (a2 - b2))
    return (re_q, im_q)


def check_2d_rectangle(a, b, x, y):
    rect = [(a, b), (-a, b), (-a, -b), (a, -b)]
    d1 = pedal_poly_2d(rect, x, y)
    d2 = pedal_poly_2d(d1, x, y)
    d3 = pedal_poly_2d(d2, x, y)
    d4 = pedal_poly_2d(d3, x, y)

    # 1. Exact rectangle check (all 4 right angles, opposite edges equal, aspect ratio a^2/b^2)
    edges = [sub(d4[(i + 1) % 4], d4[i]) for i in range(4)]
    lens = [dot(e, e) for e in edges]
    right_angles = all(dot(edges[i], edges[(i + 1) % 4]) == 0 for i in range(4))
    opp_equal = (lens[0] == lens[2]) and (lens[1] == lens[3])
    aspect_ok = (lens[0] * b * b == lens[1] * a * a)

    # 1b. Exact complex step-2 (q_0..q_3) and step-3 (r_0..r_3) vertex formulas
    w0 = (a - x, b - y)
    w1 = (-a - x, b - y)
    w2 = (-a - x, -b - y)
    w3 = (a - x, -b - y)
    w0i, w1i, w2i, w3i = c_inv(w0), c_inv(w1), c_inv(w2), c_inv(w3)
    q0 = c_mul((Fraction(0), (a - x) * (b - y)), w0i)
    q1 = c_mul((Fraction(0), -(a + x) * (b - y)), w1i)
    q2 = c_mul((Fraction(0), (a + x) * (b + y)), w2i)
    q3 = c_mul((Fraction(0), -(a - x) * (b + y)), w3i)
    d2_actual = [(u[0] - x, u[1] - y) for u in d2]
    step2_ok = ([q1, q2, q3, q0] == d2_actual)

    r0 = c_mul((Fraction(0), -(a * a - x * x) * (b - y)), c_mul(w0i, w1i))
    r1 = c_mul((-(a + x) * (b * b - y * y), Fraction(0)), c_mul(w1i, w2i))
    r2 = c_mul((Fraction(0), (a * a - x * x) * (b + y)), c_mul(w2i, w3i))
    r3 = c_mul(((a - x) * (b * b - y * y), Fraction(0)), c_mul(w3i, w0i))
    d3_actual = [(u[0] - x, u[1] - y) for u in d3]
    step3_ok = ([r1, r2, r3, r0] == d3_actual)

    # 2. Exact complex vertex law: D_P^4(R) - P = ((a^2-x^2)(b^2-y^2) / Q_{a,b}(z)) * (R + P)
    scale = (a * a - x * x) * (b * b - y * y)
    q_inv = c_inv(q_ab_val(a, b, x, y))
    pref = (scale * q_inv[0], scale * q_inv[1])
    pred_set = set()
    for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        w = (x + sx * a, y + sy * b)
        pw = c_mul(pref, w)
        pred_set.add((pw[0], pw[1]))
    actual_set = set((u[0] - x, u[1] - y) for u in d4)
    vertex_law_ok = (pred_set == actual_set)

    # 3. Rotation check: axis-aligned iff Im(Q_{a,b}(z)) == 0
    re_q, im_q = q_ab_val(a, b, x, y)
    axis_aligned_actual = (edges[0][1] == 0 and edges[1][0] == 0) or (edges[0][0] == 0 and edges[1][1] == 0)
    axis_aligned_pred = (im_q == 0)
    rot_ok = (axis_aligned_actual == axis_aligned_pred)
    if im_q != 0:
        # tan(theta) = e0_y / e0_x = -im_q / re_q (or re_q / im_q mod pi/2)
        rot_ok = rot_ok and (edges[0][1] * re_q + edges[0][0] * im_q == 0)

    return right_angles and opp_equal and aspect_ok and step2_ok and step3_ok and vertex_law_ok and rot_ok


def check_center_orthotope_d(axes):
    d = len(axes)
    s_a = sum(frac_div(Fraction(1), a * a) for a in axes)
    t_a = sum(a * a for a in axes)

    # D_0^1 vertices: +- a_i e_i
    # Facets of D_0^1: sum_i (s_i / a_i) x_i = 1, s in {+-1}^d
    # D_0^2 vertices: v(s) = (1 / (sum_j a_j^{-2})) * (s_1/a_1, ..., s_d/a_d)
    # Check all 2^d vertices of D_0^2 match formula:
    d2_half_widths = [frac_div(Fraction(1), s_a * a) for a in axes]
    # Check D_0^2 facet normals: sum_i a_i s_i x_i = 1/S(a)? Wait:
    # For D_0^2 = prod [-b_i, b_i] with b_i = 1/(S(a)*a_i), its facets are x_i = +- b_i,
    # so D_0^3 vertices are +- b_i e_i, and D_0^4 vertices are (1/S(b)) * (+- 1/b_i).
    s_b = sum(frac_div(Fraction(1), b * b) for b in d2_half_widths)
    d4_half_widths = [frac_div(Fraction(1), s_b * b) for b in d2_half_widths]
    expected_d4 = [frac_div(a, s_a * t_a) for a in axes]
    d4_ok = (d4_half_widths == expected_d4)

    # Check log-palindromic similarity criterion for D_0^2
    sorted_a = sorted(axes)
    sorted_b = sorted(d2_half_widths)
    # D_0^2 similar to R iff sorted_b[i] / sorted_a[i] is constant
    ratios = [frac_div(sorted_b[i], sorted_a[i]) for i in range(d)]
    sim_actual = all(r == ratios[0] for r in ratios)
    pal_prod = sorted_a[0] * sorted_a[d - 1]
    sim_pred = all(sorted_a[i] * sorted_a[d - 1 - i] == pal_prod for i in range(d))
    return d4_ok and (sim_actual == sim_pred)


def check_off_center_3d(a1, a2, a3, t):
    p_pos = a1 - t
    p_neg = a1 + t
    d2 = {}
    for s1 in (1, -1):
        p1 = p_pos if s1 == 1 else p_neg
        for s2 in (1, -1):
            for s3 in (1, -1):
                n = (frac_div(Fraction(s1), p1), frac_div(Fraction(s2), a2), frac_div(Fraction(s3), a3))
                n2 = dot(n, n)
                d2[(s1, s2, s3)] = tuple(frac_div(c, n2) for c in n)

    # Verify coplanarity of all 6 faces of D_P^2 - P
    def plane_pedal(u, v, w, fourth):
        n = cross3(sub(v, u), sub(w, u))
        h = dot(n, u)
        if dot(n, fourth) != h:
            return None
        n2 = dot(n, n)
        return tuple(frac_div(c * h, n2) for c in n)

    faces = {
        "+1": plane_pedal(d2[(1, 1, 1)], d2[(1, -1, 1)], d2[(1, 1, -1)], d2[(1, -1, -1)]),
        "-1": plane_pedal(d2[(-1, 1, 1)], d2[(-1, -1, 1)], d2[(-1, 1, -1)], d2[(-1, -1, -1)]),
        "+2": plane_pedal(d2[(1, 1, 1)], d2[(-1, 1, 1)], d2[(1, 1, -1)], d2[(-1, 1, -1)]),
        "-2": plane_pedal(d2[(1, -1, 1)], d2[(-1, -1, 1)], d2[(1, -1, -1)], d2[(-1, -1, -1)]),
        "+3": plane_pedal(d2[(1, 1, 1)], d2[(-1, 1, 1)], d2[(1, -1, 1)], d2[(-1, -1, 1)]),
        "-3": plane_pedal(d2[(1, 1, -1)], d2[(-1, 1, -1)], d2[(1, -1, -1)], d2[(-1, -1, -1)]),
    }
    if any(v is None for v in faces.values()):
        return (False, False)

    # Check step-2 frustum asymmetry w_+(t) vs w_-(t)
    s_prime = frac_div(Fraction(1), a2 * a2) + frac_div(Fraction(1), a3 * a3)
    w_pos = frac_div(Fraction(1), frac_div(Fraction(1), p_pos * p_pos) + s_prime)
    w_neg = frac_div(Fraction(1), frac_div(Fraction(1), p_neg * p_neg) + s_prime)
    asym_ok = (w_pos != w_neg) if t != 0 else (w_pos == w_neg)

    # Compute D_P^4 vertices
    d4 = {}
    for s1 in (1, -1):
        for s2 in (1, -1):
            for s3 in (1, -1):
                u = faces["+1" if s1 == 1 else "-1"]
                v = faces["+2" if s2 == 1 else "-2"]
                w = faces["+3" if s3 == 1 else "-3"]
                n = cross3(sub(v, u), sub(w, u))
                h = dot(n, u)
                n2 = dot(n, n)
                d4[(s1, s2, s3)] = tuple(frac_div(c * h, n2) for c in n)

    e_pos = dist2(d4[(1, 1, 1)], d4[(1, -1, 1)])
    e_neg = dist2(d4[(-1, 1, 1)], d4[(-1, -1, 1)])
    split_ok = (e_pos != e_neg) if t != 0 else (e_pos == e_neg)
    return (asym_ok, split_ok)


def main():
    # 1. 2D Universal Rectangle Similarity Grid
    rect_cases = [
        (Fraction(1), Fraction(1)),
        (Fraction(2), Fraction(1)),
        (Fraction(3), Fraction(1)),
        (Fraction(5), Fraction(4)),
        (Fraction(5, 2), Fraction(7, 3)),
        (Fraction(4), Fraction(3)),
    ]
    pt_fracs = [
        (Fraction(0), Fraction(0)),
        (Fraction(1, 3), Fraction(0)),
        (Fraction(0), Fraction(1, 5)),
        (Fraction(1, 3), Fraction(1, 5)),
        (Fraction(1, 2), Fraction(1, 3)),
        (Fraction(2, 3), Fraction(-1, 4)),
    ]
    c2_total = 0
    c2_pass = 0
    for a, b in rect_cases:
        for fx, fy in pt_fracs:
            x = a * fx
            y = b * fy
            c2_total += 1
            if check_2d_rectangle(a, b, x, y):
                c2_pass += 1

    # Focal hyperbola exact interior witness: a=5, b=4, x=15/4, y=9/4
    c2_total += 1
    focal_ok = check_2d_rectangle(Fraction(5), Fraction(4), Fraction(15, 4), Fraction(9, 4))
    if focal_ok:
        c2_pass += 1

    # 2. Arbitrary-dimension P=0 anisotropic orthotopes (d = 2..5)
    orth_cases = [
        (Fraction(2), Fraction(1)),
        (Fraction(5), Fraction(4)),
        (Fraction(2), Fraction(4), Fraction(8)),
        (Fraction(2), Fraction(3), Fraction(5)),
        (Fraction(1), Fraction(2), Fraction(4), Fraction(8)),
        (Fraction(1), Fraction(2), Fraction(3), Fraction(7)),
        (Fraction(1), Fraction(2), Fraction(3), Fraction(6), Fraction(12)),
    ]
    orth_pass = sum(1 for ax in orth_cases if check_center_orthotope_d(ax))

    # 3. 3D off-center anisotropic orthotope
    d3_cases = [
        (Fraction(2), Fraction(3), Fraction(5), Fraction(1, 2)),
        (Fraction(2), Fraction(3), Fraction(5), Fraction(1, 3)),
        (Fraction(2), Fraction(4), Fraction(8), Fraction(1, 4)),
        (Fraction(2), Fraction(3), Fraction(5), Fraction(0)),
    ]
    d3_pass = 0
    for a1, a2, a3, t in d3_cases:
        asym_ok, split_ok = check_off_center_3d(a1, a2, a3, t)
        if asym_ok and split_ok:
            d3_pass += 1

    # Positive controls (>= 3)
    pos_ctrl_1 = check_2d_rectangle(Fraction(2), Fraction(1), Fraction(1, 2), Fraction(1, 3))
    pos_ctrl_2 = check_2d_rectangle(Fraction(5), Fraction(4), Fraction(15, 4), Fraction(9, 4))
    pos_ctrl_3 = check_center_orthotope_d((Fraction(2), Fraction(4), Fraction(8)))
    pos_ctrl = pos_ctrl_1 and pos_ctrl_2 and pos_ctrl_3

    # Negative controls (>= 3): genuine non-similarity / symmetry-breaking witnesses
    # NC1: d=3 non-log-palindromic (2,3,5) fails D_0^2 similarity
    s_235 = frac_div(Fraction(1), 4) + frac_div(Fraction(1), 9) + frac_div(Fraction(1), 25)
    b_235 = [frac_div(Fraction(1), s_235 * a) for a in (Fraction(2), Fraction(3), Fraction(5))]
    nc1 = (frac_div(sorted(b_235)[0], 2) != frac_div(sorted(b_235)[1], 3))
    # NC2: d=3 off-center R(2,3,5) at t=1/2 breaks D_P^4 opposite-edge equality
    _, nc2 = check_off_center_3d(Fraction(2), Fraction(3), Fraction(5), Fraction(1, 2))
    # NC3: d=2 generic P=(1/2, 1/3) on R(2,1) is NOT axis-aligned (Im Q != 0)
    _, im_q_gen = q_ab_val(Fraction(2), Fraction(1), Fraction(1, 2), Fraction(1, 3))
    nc3 = (im_q_gen != 0)
    neg_ctrl = nc1 and nc2 and nc3

    # Sharpness checks (>= 2)
    # Sharpness 1: focal hyperbola (15/4, 9/4) has Im Q == 0, perturbed (15/4, 2) has Im Q != 0
    _, im_on = q_ab_val(Fraction(5), Fraction(4), Fraction(15, 4), Fraction(9, 4))
    _, im_off = q_ab_val(Fraction(5), Fraction(4), Fraction(15, 4), Fraction(2))
    sharp1 = (im_on == 0) and (im_off != 0)
    # Sharpness 2: log-palindromic (2,4,8) preserves D_0^2 similarity; (2,4,9) breaks it
    s_248 = frac_div(Fraction(1), 4) + frac_div(Fraction(1), 16) + frac_div(Fraction(1), 64)
    b_248 = sorted([frac_div(Fraction(1), s_248 * a) for a in (Fraction(2), Fraction(4), Fraction(8))])
    s_249 = frac_div(Fraction(1), 4) + frac_div(Fraction(1), 16) + frac_div(Fraction(1), 81)
    b_249 = sorted([frac_div(Fraction(1), s_249 * a) for a in (Fraction(2), Fraction(4), Fraction(9))])
    sharp2 = (frac_div(b_248[0], 2) == frac_div(b_248[1], 4)) and (frac_div(b_249[0], 2) != frac_div(b_249[1], 4))
    sharpness = sharp1 and sharp2

    overall = (
        (c2_pass == c2_total)
        and (orth_pass == len(orth_cases))
        and (d3_pass == len(d3_cases))
        and pos_ctrl
        and neg_ctrl
        and sharpness
    )

    print(
        f"ORTHOTOPE_PEDAL_PASS c2_rect={c2_pass}/{c2_total} "
        f"orth_d={orth_pass}/{len(orth_cases)} d3_off={d3_pass}/{len(d3_cases)} "
        f"pos_ctrl={pos_ctrl} neg_ctrl={neg_ctrl} sharpness={sharpness}"
    )
    if not overall:
        sys.exit(1)


if __name__ == "__main__":
    main()
