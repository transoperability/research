"""Pure-stdlib exact rational verifier for seven-vertex closed-twin CTLN lifts."""

from fractions import Fraction


def make_n_matrix(rows, size):
    mat = [[0] * size for _ in range(size)]
    for i, cols in enumerate(rows):
        for j in cols:
            mat[i][j] = 1
    return mat


def closed_twin_lift(mat, idx):
    lifted = [row[:] + [row[idx]] for row in mat]
    lifted.append(mat[idx][:] + [0])
    return lifted


def open_twin_lift(mat, idx):
    size = len(mat)
    lifted = [row[:] + [row[idx]] for row in mat]
    lifted.append(mat[idx][:] + [0])
    lifted[idx][size] = 1
    lifted[size][idx] = 1
    return lifted


def frac_div(num, den):
    return num * Fraction(den.denominator, den.numerator)


def bareiss_det(mat):
    n = len(mat)
    a = [[Fraction(val) for val in row] for row in mat]
    sign = 1
    prev = Fraction(1)
    for k in range(n - 1):
        if a[k][k] == 0:
            swap_row = -1
            for r in range(k + 1, n):
                if a[r][k] != 0:
                    swap_row = r
                    break
            if swap_row == -1:
                return Fraction(0)
            a[k], a[swap_row] = a[swap_row], a[k]
            sign = -sign
        piv = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = frac_div(a[i][j] * piv - a[i][k] * a[k][j], prev)
        prev = piv
    return sign * a[n - 1][n - 1]


def solve_linear(mat, rhs):
    n = len(mat)
    aug = [[Fraction(mat[i][j]) for j in range(n)] + [Fraction(rhs[i])] for i in range(n)]
    for k in range(n):
        piv = -1
        for r in range(k, n):
            if aug[r][k] != 0:
                piv = r
                break
        if piv == -1:
            return None
        aug[k], aug[piv] = aug[piv], aug[k]
        pv = aug[k][k]
        for j in range(k, n + 1):
            aug[k][j] = frac_div(aug[k][j], pv)
        for i in range(n):
            if i != k and aug[i][k] != 0:
                factor = aug[i][k]
                for j in range(k, n + 1):
                    aug[i][j] = aug[i][j] - factor * aug[k][j]
    return [aug[i][n] for i in range(n)]


def charpoly_coeffs(mat):
    n = len(mat)
    powers = [[[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]]
    for _ in range(1, n + 1):
        prev = powers[-1]
        nxt = [
            [sum(prev[i][m] * mat[m][j] for m in range(n)) for j in range(n)]
            for i in range(n)
        ]
        powers.append(nxt)
    traces = [sum(powers[k][i][i] for i in range(n)) for k in range(n + 1)]
    coeffs = [Fraction(1)]
    for k in range(1, n + 1):
        total = Fraction(0)
        for j in range(1, k + 1):
            sign = 1 if (j - 1) % 2 == 0 else -1
            total += sign * coeffs[k - j] * traces[j]
        coeffs.append(total * Fraction(1, k))
    return coeffs


def hurwitz_dets(coeffs):
    deg = len(coeffs) - 1
    dets = []
    for k in range(1, deg):
        hmat = [
            [
                coeffs[2 * j - i] if 0 <= 2 * j - i <= deg else Fraction(0)
                for j in range(1, k + 1)
            ]
            for i in range(1, k + 1)
        ]
        dets.append(bareiss_det(hmat))
    return dets


def build_a_matrix(n_mat, u, t):
    size = len(n_mat)
    beta = Fraction(2) + u
    return [
        [Fraction(1 if i == j else 0) + beta * n_mat[i][j] + t for j in range(size)]
        for i in range(size)
    ]


def eval_charpoly_at(coeffs, z):
    acc = Fraction(0)
    for c in coeffs:
        acc = acc * z + c
    return acc


def div_by_z_plus_1(coeffs):
    quot = [coeffs[0]]
    for k in range(1, len(coeffs) - 1):
        quot.append(coeffs[k] - quot[-1])
    rem = coeffs[-1] - quot[-1]
    return quot, rem


def check_stable(n_mat, u, t):
    size = len(n_mat)
    a_mat = build_a_matrix(n_mat, u, t)
    eq = solve_linear(a_mat, [Fraction(1)] * size)
    if eq is None or any(v <= 0 for v in eq):
        return False, "equilibrium_nonpositive", eq, None, None
    coeffs = charpoly_coeffs(a_mat)
    if any(v <= 0 for v in coeffs):
        return False, "charpoly_nonpositive", eq, coeffs, None
    hd = hurwitz_dets(coeffs)
    if any(v <= 0 for v in hd):
        return False, "hurwitz_nonpositive", eq, coeffs, hd
    return True, "STABLE", eq, coeffs, hd


def eval_poly(coeffs, x):
    acc = Fraction(0)
    for c in reversed(coeffs):
        acc = acc * x + c
    return acc


def main():
    m1_rows = [{4}, {4}, {3, 4}, {1, 5}, {3, 5}, {0, 2, 3}]
    m2_rows = [{4}, {4}, {3, 4}, {1, 5}, {3, 5}, {1, 2, 3}]
    m3_rows = [{4}, {2, 4}, {3, 4}, {0, 5}, {3, 5}, {0, 2, 3}]

    n1 = make_n_matrix(m1_rows, 6)
    n2 = make_n_matrix(m2_rows, 6)
    n3 = make_n_matrix(m3_rows, 6)

    n1_c0 = closed_twin_lift(n1, 0)
    n2_c0 = closed_twin_lift(n2, 0)
    n3_c1 = closed_twin_lift(n3, 1)
    n2_o0 = open_twin_lift(n2, 0)

    failures = 0

    # 1. Verify (z + 1) factor for closed-twin lifts and (z - 1 - u) factor for open-twin lift
    for mat in (n1_c0, n2_c0, n3_c1):
        c7 = charpoly_coeffs(build_a_matrix(mat, Fraction(1, 10), Fraction(20)))
        if eval_charpoly_at(c7, Fraction(-1)) != 0:
            failures += 1
    c7_open = charpoly_coeffs(build_a_matrix(n2_o0, Fraction(1, 10), Fraction(20)))
    if eval_charpoly_at(c7_open, Fraction(11, 10)) != 0:
        failures += 1

    # 2. Verify M2_closed(0) preserves all 6 Cramer numerators of M2 identically for u in 0..6
    for u_int in range(7):
        u = Fraction(u_int)
        beta = Fraction(2) + u
        c_mat = [[Fraction(1 if i == j else 0) + beta * n2[i][j] for j in range(6)] for i in range(6)]
        c_red = [[Fraction(1 if i == j else 0) + (2 if j == 0 else 1) * beta * n2[i][j] for j in range(6)] for i in range(6)]
        if c_mat != c_red:
            failures += 1

    # 3. Verify M1_closed(0) polynomial identities for b2, b3, c5_0, c5_1 across u = 0..6
    b2_poly = [Fraction(-7), Fraction(-6), Fraction(3), Fraction(4), Fraction(1)]
    b3_poly = [Fraction(5), Fraction(2), Fraction(-2), Fraction(-1)]
    c5_0_poly = [Fraction(61), Fraction(16), Fraction(-38), Fraction(-26), Fraction(-2), Fraction(1)]
    c5_1_poly = [Fraction(61), Fraction(-22), Fraction(-42), Fraction(-15), Fraction(3)]
    for u_int in range(7):
        u = Fraction(u_int)
        beta = Fraction(2) + u
        c_red = [[Fraction(1 if i == j else 0) + (2 if j == 0 else 1) * beta * n1[i][j] for j in range(6)] for i in range(6)]
        m_b2 = [row[:] for row in c_red]
        m_b3 = [row[:] for row in c_red]
        for r in range(6):
            m_b2[r][2] = Fraction(1)
            m_b3[r][3] = Fraction(1)
        if bareiss_det(m_b2) != eval_poly(b2_poly, u):
            failures += 1
        if bareiss_det(m_b3) != eval_poly(b3_poly, u):
            failures += 1
        c7_t0 = charpoly_coeffs(build_a_matrix(n1_c0, u, Fraction(0)))
        c7_t1 = charpoly_coeffs(build_a_matrix(n1_c0, u, Fraction(1)))
        if c7_t0[5] != eval_poly(c5_0_poly, u):
            failures += 1
        if c7_t1[5] - c7_t0[5] != eval_poly(c5_1_poly, u):
            failures += 1

    # 4. Positive controls (3): M2_closed(0) breaking 7/6 and M3_closed(1) stable island
    pos_controls = 0
    ok1, _, _, c7_1, _ = check_stable(n2_c0, Fraction(13, 50), Fraction(100000))
    q1 = (Fraction(1) + Fraction(13, 50)) * frac_div(Fraction(100000), Fraction(100001))
    if ok1 and q1 > Fraction(7, 6):
        pos_controls += 1
    else:
        failures += 1

    ok2, _, _, c7_2, _ = check_stable(n2_c0, Fraction(137, 500), Fraction(100000))
    q2 = (Fraction(1) + Fraction(137, 500)) * frac_div(Fraction(100000), Fraction(100001))
    q6_2, rem_2 = div_by_z_plus_1(c7_2)
    hd6_2 = hurwitz_dets(q6_2)
    if ok2 and rem_2 == 0 and all(v > 0 for v in hd6_2) and q2 > Fraction(127, 100):
        pos_controls += 1
    else:
        failures += 1

    ok3, _, _, _, _ = check_stable(n3_c1, Fraction(1, 100), Fraction(200))
    if ok3:
        pos_controls += 1
    else:
        failures += 1

    # Check M2_closed(0) upper bracket u = 11/40 at t = 100000 fails Delta_5(P6)
    ok_ub, _, _, c7_ub, _ = check_stable(n2_c0, Fraction(11, 40), Fraction(100000))
    q6_ub, rem_ub = div_by_z_plus_1(c7_ub)
    hd6_ub = hurwitz_dets(q6_ub)
    if (not ok_ub) and rem_ub == 0 and hd6_ub[4] < 0:
        pass
    else:
        failures += 1

    # 5. Negative controls (3)
    neg_controls = 0
    ok_n1, msg_n1, _, _, _ = check_stable(n2_o0, Fraction(1, 50), Fraction(100))
    if not ok_n1:
        neg_controls += 1
    else:
        failures += 1

    ok_n2, msg_n2, _, _, _ = check_stable(n1_c0, Fraction(1, 50), Fraction(100))
    if not ok_n2:
        neg_controls += 1
    else:
        failures += 1

    ok_n3, msg_n3, _, _, hd_n3 = check_stable(n3_c1, Fraction(1, 100), Fraction(500))
    if (not ok_n3) and msg_n3 == "hurwitz_nonpositive" and hd_n3[5] < 0:
        neg_controls += 1
    else:
        failures += 1

    # Verify full Theorem 3 witnesses and t_max(1/100) bracket
    for u_m3, t_m3 in (
        (Fraction(1, 20), Fraction(40)),
        (Fraction(1, 100), Fraction(100)),
        (Fraction(1, 100), Fraction(2019135, 10000)),
    ):
        ok_m3, _, _, _, _ = check_stable(n3_c1, u_m3, t_m3)
        if not ok_m3:
            failures += 1
    for t_fail in (Fraction(2019226, 10000), Fraction(202), Fraction(10000)):
        ok_tf, _, _, _, hd_tf = check_stable(n3_c1, Fraction(1, 100), t_fail)
        if ok_tf or hd_tf[5] >= 0:
            failures += 1

    if failures != 0:
        raise SystemExit(f"VERIFICATION_FAILED failures={failures}")

    print(
        f"CTLN_CLOSED_TWIN_PASS pos_controls={pos_controls} neg_controls={neg_controls} "
        f"q_26={q1} q_274={q2} failures={failures}"
    )


if __name__ == "__main__":
    main()
