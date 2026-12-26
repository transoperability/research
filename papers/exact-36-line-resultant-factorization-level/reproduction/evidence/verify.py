#!/usr/bin/env python3
"""Pure-integer verifier for exact 36-line resultant factorization,
level-2 bridge obstruction, and infinite witness families in six-body triangle pairs."""


def poly_trim(p):
    i = len(p)
    while i > 1 and p[i - 1] == 0:
        i -= 1
    return p[:i]


def poly_add(a, b):
    n = max(len(a), len(b))
    res = [0] * n
    for i in range(len(a)):
        res[i] += a[i]
    for i in range(len(b)):
        res[i] += b[i]
    return poly_trim(res)


def poly_sub(a, b):
    n = max(len(a), len(b))
    res = [0] * n
    for i in range(len(a)):
        res[i] += a[i]
    for i in range(len(b)):
        res[i] -= b[i]
    return poly_trim(res)


def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        ai = a[i]
        if ai == 0:
            continue
        for j in range(len(b)):
            res[i + j] += ai * b[j]
    return poly_trim(res)


def poly_scale(a, c):
    return poly_trim([x * c for x in a])


def poly_pow(a, e):
    res = [1]
    for _ in range(e):
        res = poly_mul(res, a)
    return res


def poly_eval(p, t):
    acc = 0
    for c in reversed(p):
        acc = acc * t + c
    return acc


def poly_prem(a, b):
    """Division-free pseudo-remainder of a modulo b in Z[t]."""
    a = poly_trim(a)
    b = poly_trim(b)
    if len(a) < len(b):
        return a
    lc_b = b[-1]
    db = len(b) - 1
    while len(a) >= len(b) and any(x != 0 for x in a):
        da = len(a) - 1
        shift = da - db
        lc_a = a[-1]
        a_scaled = poly_scale(a, lc_b)
        b_shifted = [0] * shift + poly_scale(b, lc_a)
        a = poly_sub(a_scaled, b_shifted)
    return a


def poly_gcd_deg(a, b):
    a = poly_trim(a)
    b = poly_trim(b)
    while any(x != 0 for x in b):
        r = poly_prem(a, b)
        a, b = b, r
    return len(a) - 1


def p_hom_gauge(masses, td1, td2):
    """P_hom(m; t + 1 + td1 - td2, t + td1) in Z[t]."""
    mA, mB, mC = masses
    x = [1 + td1 - td2, 1]
    y = [td1, 1]
    d = poly_sub(x, y)
    L = poly_scale(poly_mul(x, d), mA * mA * mB * mB)
    M = poly_scale(poly_mul(y, poly_scale(d, -1)), mA * mA * mC * mC)
    N = poly_scale(poly_mul(x, y), mB * mB * mC * mC)
    s = poly_add(poly_add(L, M), N)
    s3 = poly_pow(s, 3)
    lmn27 = poly_scale(poly_mul(poly_mul(L, M), N), 27)
    return poly_sub(s3, lmn27)


def sylvester_12x12(f, g):
    """12x12 Sylvester matrix for degree-6 polynomials f, g in descending powers."""
    f_desc = [f[6 - j] if 6 - j < len(f) else 0 for j in range(7)]
    g_desc = [g[6 - j] if 6 - j < len(g) else 0 for j in range(7)]
    rows = []
    for k in range(6):
        rows.append([0] * k + f_desc + [0] * (5 - k))
    for k in range(6):
        rows.append([0] * k + g_desc + [0] * (5 - k))
    return rows


def bareiss_det_exact(mat):
    """Exact integer Bareiss determinant using divmod (zero division operators)."""
    n = len(mat)
    M = [row[:] for row in mat]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            swap_row = -1
            for r in range(k + 1, n):
                if M[r][k] != 0:
                    swap_row = r
                    break
            if swap_row == -1:
                return 0
            M[k], M[swap_row] = M[swap_row], M[k]
            sign = -sign
        piv = M[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = M[i][j] * piv - M[i][k] * M[k][j]
                q, rem = divmod(num, prev)
                if rem != 0:
                    return None
                M[i][j] = q
            M[i][k] = 0
        prev = piv
    return sign * M[n - 1][n - 1]


def pow_vec_12(t0):
    """Column vector [t0^11, t0^10, ..., 1] for Sylvester annihilation."""
    v = [1] * 12
    cur = 1
    for idx in range(11, -1, -1):
        v[idx] = cur
        cur *= t0
    return v


def dot(row, vec):
    acc = 0
    for a, b in zip(row, vec):
        acc += a * b
    return acc


def main():
    checks = 0
    fails = 0

    eq = (1, 1, 1)
    m1 = (140, 7, 20)
    m2 = (4, 1, 4)
    m2_79 = (4, 4, 1)

    G_eq = p_hom_gauge(eq, 0, 0)
    G_5 = p_hom_gauge(m2, 0, 0)
    G_79 = p_hom_gauge(m2_79, 0, 0)

    # 1. Exact 36-line Bareiss resultant on collapse hyperplane td2 = 1 for equal masses
    for td1 in (-2, 0, 2):
        F_col_eq = p_hom_gauge(eq, td1, 1)
        S_col = sylvester_12x12(F_col_eq, G_eq)
        det_val = bareiss_det_exact(S_col)
        expected = poly_eval(G_eq, -td1) ** 6
        checks += 1
        if det_val != expected:
            fails += 1

    # 2. Level-2 bridge obstruction asymptotics: det(S) ~ (m1B*m1C)^36 * td1^36
    F_asym = p_hom_gauge(eq, 1000, 0)
    S_asym = sylvester_12x12(F_asym, G_eq)
    det_asym = bareiss_det_exact(S_asym)
    scale_36 = 1000 ** 36
    checks += 1
    if det_asym is None or det_asym <= scale_36 or det_asym >= 2 * scale_36:
        fails += 1

    # 3. Collapse hyperplane witness (d1, d2, d3) = (2, 4, 3) => (td1, td2) = (-1, 1)
    F_243 = p_hom_gauge(m1, -1, 1)
    expected_243 = poly_scale(poly_pow([-1, 1], 6), 140 ** 6)
    S_243 = sylvester_12x12(F_243, G_5)
    v_one = pow_vec_12(1)
    ann_243 = sum(1 for r in S_243 if dot(r, v_one) == 0)
    checks += 3
    if F_243 != expected_243:
        fails += 1
    if ann_243 != 12:
        fails += 1
    if poly_gcd_deg(F_243, G_5) != 2:
        fails += 1

    # 4. Infinite integer witness line td1 = 48 - 49*td2 for Diagram 5 at t0 = 1
    line_ann_total = 0
    for td2 in (-2, -1, 0, 2, 3):
        td1 = 48 - 49 * td2
        F_w = p_hom_gauge(m1, td1, td2)
        S_w = sylvester_12x12(F_w, G_5)
        ann = sum(1 for r in S_w if dot(r, v_one) == 0)
        x2, y2 = 2, 1
        y1 = y2 + td1
        x1 = x2 + td1 - td2
        det2 = x1 * y2 - x2 * y1
        checks += 2
        if ann != 12:
            fails += 1
        if det2 != -48 * (1 - td2):
            fails += 1
        line_ann_total += ann

    # 5. Diagram 79 branch-0 mass permutation m2^sigma = (4, 4, 1) at t0 = -2
    v_m2 = pow_vec_12(-2)
    checks += 2
    if poly_eval(G_79, -2) != 0:
        fails += 1
    if poly_eval(G_79, 1) == 0:
        fails += 1

    for td2 in (-1, 0, 2):
        td1 = 51 - 49 * td2
        F_79 = p_hom_gauge(m1, td1, td2)
        S_79 = sylvester_12x12(F_79, G_79)
        ann_79 = sum(1 for r in S_79 if dot(r, v_m2) == 0)
        checks += 1
        if ann_79 != 12:
            fails += 1

    # 6. Negative controls
    neg_rejected = 0
    # NC1: Off-line perturbation td1 -> td1 + 1 at td2 = 2
    F_off = p_hom_gauge(m1, 48 - 49 * 2 + 1, 2)
    if sum(1 for r in sylvester_12x12(F_off, G_5) if dot(r, v_one) == 0) < 12:
        neg_rejected += 1
    # NC2: Collapse hyperplane (2,4,3) gcd degree is 2, not 6
    if poly_gcd_deg(F_243, G_5) != 6:
        neg_rejected += 1
    # NC3: Off-line perturbation (52, 0) for Diagram 79 does not annihilate 12 rows at t0 = -2
    F_79_off = p_hom_gauge(m1, 52, 0)
    if sum(1 for r in sylvester_12x12(F_79_off, G_79) if dot(r, v_m2) == 0) < 12:
        neg_rejected += 1

    total_fails = fails + (3 - neg_rejected)
    print(
        f"pos_checks={checks} pos_fails={fails} "
        f"neg_rejected={neg_rejected}/3 total_fails={total_fails} "
        f"line_ann={line_ann_total}/60 det_asym_gt_1e108={det_asym > scale_36}"
    )


if __name__ == "__main__":
    main()
