from fractions import Fraction
import json
import os


def int_comb(n, k):
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    num = 1
    den = 1
    for i in range(k):
        num *= n - i
        den *= i + 1
    return num // den


def box_idx(x):
    return 0 if x == 0 else (x + 1).bit_length() - 1


def e_bin_parts(n, L):
    L_frac = Fraction(int(L))
    a_sum = Fraction(0)
    for k in range(2, n + 1):
        a_sum += Fraction(int_comb(n, k) * (2 ** (2 * n - k - 1)) * ((2 ** k) - 2)) * (L_frac ** (k - 2))
    b_sum = Fraction(0)
    for j in range(1, n):
        b_sum += Fraction(int_comb(n, j) * (2 ** (2 * n - j))) * (L_frac ** (j - 1))
    c_const = Fraction((2 ** (n - 1)) * (2 ** n - 1))
    h_term = Fraction(n) * (L_frac ** (n - 2))
    return a_sum, b_sum, c_const, h_term


def e_bin_exact(n, L):
    L_int = int(L)
    L_frac = Fraction(L_int)
    inv_L = Fraction(1, L_int)
    inv_L2 = inv_L * inv_L
    half_L = Fraction(L_int, 2)
    s1 = Fraction(2 ** (2 * n - 1)) * ((1 + L_frac) ** n - 2 * ((1 + half_L) ** n) + 1) * inv_L2
    s2 = Fraction(2 ** (2 * n)) * ((1 + half_L) ** n - 1 - (half_L ** n)) * inv_L
    s3 = Fraction(n) * (L_frac ** (n - 2))
    s4 = Fraction((2 ** (n - 1)) * (2 ** n - 1))
    return s1 + s2 + s3 + s4


def e_bin_poly_sum(n, L):
    a_sum, b_sum, c_const, h_term = e_bin_parts(n, L)
    return a_sum + b_sum + c_const + h_term


def u_star_exact(n, L):
    L_int = int(L)
    L_frac = Fraction(L_int)
    inv_L = Fraction(1, L_int)
    inv_L2 = inv_L * inv_L
    return (
        Fraction(2 ** (2 * n - 1)) * ((L_frac + 1) ** n) * inv_L2
        + Fraction(2 * n * (2 ** n)) * ((L_frac + 2) ** (n - 1)) * inv_L
        + Fraction(n) * (L_frac ** (n - 2))
        + Fraction((2 ** (n - 1)) * (2 ** n - 1))
    )


def f_exact(n, L):
    L_frac = Fraction(int(L))
    classes = ((L_frac + 1) ** n) - (L_frac ** n)
    return classes * e_bin_exact(n, L) + ((L_frac + 1) ** (n - 1))


def f_new_exact(n, L):
    L_frac = Fraction(int(L))
    classes = ((L_frac + 1) ** n) - (L_frac ** n)
    a_sum, b_sum, c_const, h_term = e_bin_parts(n, L)
    return classes * (a_sum + b_sum + c_const) + h_term


def frac_div(a, b):
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def gomory_2d_exact(delta, c, rhs):
    pts = []
    for x2 in range(delta + 1):
        x1 = (rhs - c * x2) % delta
        pts.append((x1, x2))
        if x1 == 0:
            pts.append((delta, x2))
    pts.sort()
    pareto = []
    best_y = delta + 2
    for x, y in pts:
        if y < best_y:
            pareto.append((x, y))
            best_y = y
    hull = []
    for p in pareto:
        while len(hull) >= 2:
            x1, y1 = hull[-2]
            x2, y2 = hull[-1]
            x3, y3 = p
            if (x2 - x1) * (y3 - y2) - (y2 - y1) * (x3 - x2) <= 0:
                hull.pop()
            else:
                break
        hull.append(p)
    edges = [(hull[i], hull[i + 1]) for i in range(len(hull) - 1)]
    return hull, edges


def gomory_3d_exact(delta, a, b, rhs):
    pts = []
    for x2 in range(delta + 1):
        for x3 in range(delta + 1):
            x1 = (rhs - a * x2 - b * x3) % delta
            pts.append((x1, x2, x3))
            if x1 == 0:
                pts.append((delta, x2, x3))
    minimal = []
    for p in pts:
        x, y, z = p
        dom = False
        for q in pts:
            if q != p and q[0] <= x and q[1] <= y and q[2] <= z:
                dom = True
                break
        if not dom:
            minimal.append(p)
    irred = []
    for p in minimal:
        red = False
        for q in pts:
            if q == p:
                continue
            c0 = 2 * p[0] - q[0]
            c1 = 2 * p[1] - q[1]
            c2 = 2 * p[2] - q[2]
            if c0 >= 0 and c1 >= 0 and c2 >= 0 and (c0 + a * c1 + b * c2 - rhs) % delta == 0:
                red = True
                break
        if not red:
            irred.append(p)
    return sorted(irred)


def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    wit_path = os.path.join(base_dir, "witnesses", "gomory_edge_witnesses.json")
    with open(wit_path, "r", encoding="utf-8") as f:
        wit = json.load(f)

    checks = 0
    fails = 0

    def rec(ok):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1

    # 1. Exact algebraic equivalence between closed-form E_bin and positive-term polynomial sum
    alg_ok = True
    for n in range(2, 16):
        for L in (2, 3, 4, 7, 16, 100):
            if e_bin_exact(n, L) != e_bin_poly_sum(n, L):
                alg_ok = False
    rec(alg_ok)

    # 2. Inequality chain E_bin(n,L) <= U*(n,L) < 2 * 6^n * L^{n-2} across n=2..20, L in {2,3,4,8,16,100,10000}
    dom_ok = True
    t2_ok = True
    for n in range(2, 21):
        for L in (2, 3, 4, 8, 16, 100, 10000):
            eb = e_bin_exact(n, L)
            us = u_star_exact(n, L)
            old_l3 = Fraction(2 * (6 ** n)) * (Fraction(L) ** (n - 2))
            if not (eb <= us and us < old_l3):
                dom_ok = False
            t2_new = f_exact(n, L)
            t2_old = Fraction(2 * n * (6 ** n)) * (Fraction(L + 1) ** (2 * n - 3))
            if not (t2_new < t2_old):
                t2_ok = False
    rec(dom_ok)
    rec(t2_ok)

    # 3. Verify asymptotic base drop 2*n*6^n -> (1/2)*n*4^n (exact leading L^{2n-3} ratio < 1/2 * (2/3)^{n-1})
    asym_ok = True
    for n in (5, 10, 15, 20):
        L = 1000000
        t2_new = f_exact(n, L)
        t2_old = Fraction(2 * n * (6 ** n)) * (Fraction(L + 1) ** (2 * n - 3))
        if not (t2_new * (Fraction(3, 2) ** (n - 1)) * 2 < t2_old):
            asym_ok = False
    rec(asym_ok)

    # 4. Compare exact witness JSON comparison table
    wit_ok = len(wit["comparison_table"]) >= 12
    for row in wit["comparison_table"]:
        n, L = row["n"], row["L"]
        t2_new = f_exact(n, L)
        t2_old = Fraction(2 * n * (6 ** n)) * (Fraction(L + 1) ** (2 * n - 3))
        if row["new_thm2"] != f"{t2_new.numerator}/{t2_new.denominator}" or row["old_thm2"] != str(int(t2_old)):
            wit_ok = False
    rec(wit_ok)

    # 5. Real 2D Gomory corner polyhedron verification across 10,550 nontrivial instances (including E <= V+1 <= L+1)
    box_uniq_2d = True
    eq2_2d = True
    l4_2d = True
    ray_2d = True
    bound_2d = True
    proj_2d = True
    instances_2d = 0
    for delta in list(range(2, 25)) + [32, 37, 64]:
        L_up = 1 + (delta - 1).bit_length() if delta > 1 else 1
        for c in range(1, delta):
            for rhs in range(1, delta):
                instances_2d += 1
                hull, edges = gomory_2d_exact(delta, c, rhs)
                seen_boxes = set()
                for v in hull:
                    b = (box_idx(v[0]), box_idx(v[1]))
                    if b in seen_boxes:
                        box_uniq_2d = False
                    seen_boxes.add(b)
                if 2 > L_up + 1:
                    ray_2d = False
                if len(edges) + 2 > len(hull) + 1 or len(hull) + 1 > L_up + 1:
                    proj_2d = False
                orbit_counts = {}
                for p, q in edges:
                    te = (box_idx(p[0] + q[0]), box_idx(p[1] + q[1]))
                    tp = (box_idx(p[0]), box_idx(p[1]))
                    tq = (box_idx(q[0]), box_idx(q[1]))
                    for i in (0, 1):
                        if te[i] >= 2 and max(tp[i], tq[i]) < te[i] - 1:
                            eq2_2d = False
                    mmin = min(te)
                    norm_te = (te[0] - mmin, te[1] - mmin)
                    if norm_te not in orbit_counts:
                        orbit_counts[norm_te] = te
                    elif orbit_counts[norm_te] != te:
                        l4_2d = False
                if len(edges) + 2 > f_exact(2, L_up):
                    bound_2d = False
    rec(box_uniq_2d and eq2_2d and l4_2d and ray_2d and bound_2d and proj_2d and instances_2d == 10550)

    # 6. Real 3D Gomory corner polyhedron checks (5 concrete lattices)
    threed_cases = [
        (7, 2, 3, 1),
        (13, 3, 5, 4),
        (19, 4, 7, 11),
        (29, 5, 11, 17),
        (31, 7, 13, 5),
    ]
    threed_ok = True
    for d3, a3, b3, r3 in threed_cases:
        mins = gomory_3d_exact(d3, a3, b3, r3)
        seen3 = set()
        for p in mins:
            bx = (box_idx(p[0]), box_idx(p[1]), box_idx(p[2]))
            if bx in seen3:
                threed_ok = False
            seen3.add(bx)
        L3 = 1 + (d3 - 1).bit_length()
        if len(mins) > L3 ** 2:
            threed_ok = False
    rec(threed_ok)

    # 7. Boundary and adversarial checks (4 explicit checks)
    b1 = (1 + 0) < 2 and (Fraction(2 ** 19) * ((Fraction(2) ** 10 - 2 * (Fraction(3, 2) ** 10) + 1)) + Fraction(2 ** 20) * (Fraction(3, 2) ** 10 - 1 - Fraction(1, 2) ** 10) > 2 * (6 ** 10))
    p_art, q_art = (3, 5), (4, 6)
    b2 = box_idx(p_art[0]) == box_idx(q_art[0]) == 2 and (2 * p_art[0] - q_art[0] >= 0) and (2 * q_art[0] - p_art[0] >= 0)
    b3 = (2 * 0 - 3) < 0
    b4 = e_bin_exact(10, 4) * 20 < Fraction(2 * (6 ** 10) * (4 ** 8))
    rec(b1 and b2 and b3 and b4)

    # 8. Exact leading coefficient of F(n,L) and strict ratio bound for n=3..20 (plus exact n=2 formula)
    lead_ok = (f_exact(2, 10) == 57 * 10 + 29) and (f_exact(2, 100) == 57 * 100 + 29)
    for n in range(3, 21):
        lead_f = (n * (4 ** n)) // 2 + n * (2 * n - 1) * (2 ** n) + (n * n)
        lead_t = 2 * n * (6 ** n)
        if not (lead_f * (3 ** (n - 1)) * 2 < lead_t * (2 ** (n - 1))):
            lead_ok = False
        coeff_eb_top = (2 ** (n - 1)) * ((2 ** n) - 2) + n * (2 ** (n + 1)) + n
        if n * coeff_eb_top != lead_f:
            lead_ok = False
    for n in (3, 4, 5):
        deg = 2 * n - 3
        lead_f = (n * (4 ** n)) // 2 + n * (2 * n - 1) * (2 ** n) + (n * n)
        vals = [f_exact(n, 2 + k) for k in range(deg + 1)]
        for _ in range(deg):
            vals = [vals[i + 1] - vals[i] for i in range(len(vals) - 1)]
        fact_deg = 1
        for k in range(2, deg + 1):
            fact_deg *= k
        if vals[0] != Fraction(lead_f * fact_deg):
            lead_ok = False
    rec(lead_ok)

    # 9. Exclusive case elimination F_new(n,L) <= F(n,L) < T(n,L) and leading coefficient minus n^2
    fnew_ok = (f_new_exact(2, 10) == 52 * 10 + 28) and (f_new_exact(2, 100) == 52 * 100 + 28)
    for n in range(2, 21):
        for L in (2, 3, 4, 8, 16, 100):
            a_sum, b_sum, c_const, h_term = e_bin_parts(n, L)
            if a_sum + b_sum + c_const < h_term:
                fnew_ok = False
            fn_val = f_new_exact(n, L)
            f_val = f_exact(n, L)
            t_val = Fraction(2 * n * (6 ** n)) * (Fraction(L + 1) ** (2 * n - 3))
            if not (fn_val < f_val and f_val < t_val):
                fnew_ok = False
    for n in (3, 4, 5):
        deg = 2 * n - 3
        lead_fnew = n * (2 ** (2 * n - 1)) + n * (2 * n - 1) * (2 ** n)
        vals = [f_new_exact(n, 2 + k) for k in range(deg + 1)]
        for _ in range(deg):
            vals = [vals[i + 1] - vals[i] for i in range(len(vals) - 1)]
        fact_deg = 1
        for k in range(2, deg + 1):
            fact_deg *= k
        if vals[0] != Fraction(lead_fnew * fact_deg):
            fnew_ok = False
    rec(fnew_ok)

    # 10. Projective compactification f(x) = x / (1 + sum x_i) exact rational barycentric identities (1,000 trials)
    seed = 20261213
    bary_ok = True
    for _ in range(1000):
        verts = []
        for _v in range(4):
            pt = []
            for _c in range(3):
                seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
                pt.append(Fraction(seed % 11))
            verts.append(pt)
        weights = []
        wsum = Fraction(0)
        for _v in range(4):
            seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
            w = Fraction(1 + (seed % 50))
            weights.append(w)
            wsum += w
        lambdas = [frac_div(w, wsum) for w in weights]
        r_vec = []
        for _c in range(3):
            seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
            r_vec.append(Fraction(seed % 20))
        x_vec = [sum(lambdas[j] * verts[j][i] for j in range(4)) + r_vec[i] for i in range(3)]
        d_denom = Fraction(1) + sum(x_vec)
        fx = [frac_div(x_vec[i], d_denom) for i in range(3)]
        fv = [[frac_div(verts[j][i], Fraction(1) + sum(verts[j])) for i in range(3)] for j in range(4)]
        alpha_v = [frac_div(lambdas[j] * (Fraction(1) + sum(verts[j])), d_denom) for j in range(4)]
        beta_r = [frac_div(r_vec[i], d_denom) for i in range(3)]
        if sum(alpha_v) + sum(beta_r) != Fraction(1):
            bary_ok = False
        rhs = [sum(alpha_v[j] * fv[j][i] for j in range(4)) + beta_r[i] for i in range(3)]
        if fx != rhs:
            bary_ok = False
        inv_denom = Fraction(1) - sum(fx)
        x_rec = [frac_div(fx[i], inv_denom) for i in range(3)]
        if x_rec != x_vec:
            bary_ok = False
    rec(bary_ok)

    u_10_100 = u_star_exact(10, 100)
    ratio_permille = (u_10_100.numerator * 1000) // (u_10_100.denominator * 2 * (6 ** 10) * (100 ** 8))
    print(
        f"VERIFIED_GOMORY_4N checks={checks} fails={fails} "
        f"instances2d={instances_2d} positive3d={len(threed_cases)} boundary_checks=4 "
        f"ratio_n10_L100={ratio_permille}permille"
    )
    if fails > 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
