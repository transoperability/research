import itertools
import sys


def gi_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def gi_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def gi_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gi_conj(a):
    return (a[0], -a[1])


def gi_norm2(a):
    return a[0] * a[0] + a[1] * a[1]


def build_group(n):
    perms = list(itertools.permutations(range(n)))
    p2i = {p: i for i, p in enumerate(perms)}
    tot = len(perms)
    mul = [[0] * tot for _ in range(tot)]
    inv = [0] * tot
    for i, p in enumerate(perms):
        ip = [0] * n
        for k, v in enumerate(p):
            ip[v] = k
        inv[i] = p2i[tuple(ip)]
        for j, q in enumerate(perms):
            mul[i][j] = p2i[tuple(p[q[k]] for k in range(n))]
    return perms, p2i, mul, inv


def parity_of(n, p):
    vis = [False] * n
    swaps = 0
    for i in range(n):
        if not vis[i]:
            cur = i
            ln = 0
            while not vis[cur]:
                vis[cur] = True
                cur = p[cur]
                ln += 1
            swaps += ln - 1
    return swaps % 2


def perm_prod_gi(n, mat, perms):
    res = []
    for p in perms:
        val = (1, 0)
        for i in range(n):
            val = gi_mul(val, mat[i][p[i]])
        res.append(val)
    return res


def scaled_subgroup_c(a_vec, mul, inv, elems, chi_vals):
    """Return |H| * C_{H,chi}(A) as exact Gaussian coefficients."""
    tot = (0, 0)
    h_len = len(elems)
    n_tot = len(a_vec)
    # Two-stage exact sum: L[t] = sum_u conj(chi(u)) * a[u * t], R[t] = sum_v conj(chi(v)) * L[t * v]
    l_vec = []
    for t in range(n_tot):
        acc = (0, 0)
        for ui in range(h_len):
            acc = gi_add(acc, gi_mul(gi_conj(chi_vals[ui]), a_vec[mul[elems[ui]][t]]))
        l_vec.append(acc)
    r_vec = []
    for t in range(n_tot):
        acc = (0, 0)
        for vi in range(h_len):
            acc = gi_add(acc, gi_mul(gi_conj(chi_vals[vi]), l_vec[mul[t][elems[vi]]]))
        r_vec.append(acc)
    for s in range(n_tot):
        tot = gi_add(tot, gi_mul(a_vec[s], r_vec[inv[s]]))
    return tot


def check_1_n5_rank2_pot_obstruction():
    perms5, _, mul5, inv5 = build_group(5)
    x_mat = [
        [(-5, -1), (-2, 1)],
        [(-4, 1), (3, 3)],
        [(-2, 2), (0, 6)],
        [(-3, 0), (4, -2)],
        [(1, -5), (4, 0)],
    ]
    a_mat = []
    for i in range(5):
        row = []
        for j in range(5):
            s = (0, 0)
            for r in range(2):
                s = gi_add(s, gi_mul(x_mat[i][r], gi_conj(x_mat[j][r])))
            row.append(s)
        a_mat.append(row)
    a_vec = perm_prod_gi(5, a_mat, perms5)
    per_a = (0, 0)
    for v in a_vec:
        per_a = gi_add(per_a, v)

    vr_re = [
        0, 0, 1, -3, 1, -3, 1, -1, 2, -4, 0, -3, -1, 0, -1, 1, 0, 1, -1, 3,
        0, 2, 3, 1, 1, 0, 2, -3, 0, -3, 0, 1, 1, -3, 2, -3, -1, 3, -1, 1,
        3, 1, -2, 1, -2, 2, 1, 1, 1, 0, 2, -3, 0, -3, -1, 3, 0, -2, 3, -3,
        -2, 3, -2, 1, 3, 0, -2, 0, -2, 2, 0, 2, 0, 0, 0, 0, -1, 0, -1, 3,
        0, 1, 2, 0, 0, 2, 0, 0, 2, 0, -1, -3, -1, -1, -2, -1, 1, 2, 1, 2,
        1, 2, 0, 0, 0, 1, -1, 1, -1, 1, -1, 1, -1, 1, -2, -1, -3, -1, -2, -1,
    ]
    vr_im = [
        0, 1, 0, -1, 1, -1, 1, -1, 1, -2, -1, -1, 1, -2, 1, 0, 0, 1, 1, 0,
        1, -1, 1, 0, -1, 2, -1, 0, 1, -1, 1, 0, 0, -1, 0, -1, 1, -1, 1, 1,
        0, 2, 0, -1, 1, -2, 1, -1, 0, 0, -1, -1, -1, -1, 1, 0, 0, -1, 0, 0,
        1, -1, 1, -2, 0, 0, 1, 0, 2, 0, 2, 1, -1, 1, -2, 3, -1, 2, -1, 1,
        -1, 2, 0, 2, -1, 1, -1, 0, 0, -1, -1, -1, 0, -2, -1, -2, -1, 2, -1, 1,
        1, 0, -2, 1, -2, 1, 0, 0, 0, 2, -1, 3, 0, 2, -1, -1, -1, -1, -2, 0,
    ]
    vr = [(vr_re[i], vr_im[i]) for i in range(120)]
    v_norm2 = sum(gi_norm2(z) for z in vr)
    rq = (0, 0)
    for i in range(120):
        row = (0, 0)
        for j in range(120):
            row = gi_add(row, gi_mul(a_vec[mul5[i][inv5[j]]], vr[j]))
        rq = gi_add(rq, gi_mul(gi_conj(vr[i]), row))
    rhs = v_norm2 * per_a[0]
    pos_ok = (per_a[1] == 0 and per_a[0] == 399667104 and v_norm2 == 510 and
              rq[1] == 0 and rq[0] == 203974392992 and rq[0] > rhs)

    # Negative test: real part only (drop imaginary parts of X -> real rank 2 obeys POT!)
    x_real = [[(c[0], 0) for c in row] for row in x_mat]
    a_real = []
    for i in range(5):
        r_row = []
        for j in range(5):
            s = (0, 0)
            for r in range(2):
                s = gi_add(s, gi_mul(x_real[i][r], gi_conj(x_real[j][r])))
            r_row.append(s)
        a_real.append(r_row)
    a_vec_r = perm_prod_gi(5, a_real, perms5)
    per_r = sum(v[0] for v in a_vec_r)
    rq_r = 0
    for i in range(120):
        row_val = (0, 0)
        for j in range(120):
            row_val = gi_add(row_val, gi_mul(a_vec_r[mul5[i][inv5[j]]], vr[j]))
        rq_r = rq_r + gi_mul(gi_conj(vr[i]), row_val)[0]
    neg_ok = (rq_r <= v_norm2 * per_r)
    return pos_ok and neg_ok


def check_2_n6_pinching_and_c4_aut():
    perms6, p2i6, mul6, inv6 = build_group(6)
    c4_elems = [
        p2i6[(0, 1, 2, 3, 4, 5)],
        p2i6[(1, 2, 3, 0, 4, 5)],
        p2i6[(2, 3, 0, 1, 4, 5)],
        p2i6[(3, 0, 1, 2, 4, 5)],
    ]
    pow_i = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    c4_chars = [[pow_i[(k * m) % 4] for m in range(4)] for k in range(4)]

    # Positive test: C4-invariant PSD matrix (exact equality: sum (1/4) C = per(A o Abar))
    a_inv = [[(0, 0) for _ in range(6)] for _ in range(6)]
    c4row = [3, 1, 0, 1]
    for i in range(4):
        for j in range(4):
            a_inv[i][j] = (c4row[(j - i) % 4], 0)
    a_inv[4][4] = (2, 0)
    a_inv[4][5] = (1, 0)
    a_inv[5][4] = (1, 0)
    a_inv[5][5] = (2, 0)

    av_inv = perm_prod_gi(6, a_inv, perms6)
    chol_inv = sum(gi_norm2(z) for z in av_inv)
    tot_inv = 0
    for chi in c4_chars:
        val = scaled_subgroup_c(av_inv, mul6, inv6, c4_elems, chi)
        if val[1] != 0:
            return False
        tot_inv += val[0]
    eq_ok = (tot_inv == 16 * chol_inv)

    # Negative test: break C4-invariance -> strict off-diagonal gap > 0
    x_gen = [
        [(2, 0), (0, 1)],
        [(1, 1), (1, 0)],
        [(0, 2), (1, -1)],
        [(1, 0), (2, 0)],
        [(1, -1), (0, 1)],
        [(2, 1), (1, 1)],
    ]
    a_gen = []
    for i in range(6):
        row = []
        for j in range(6):
            s = (0, 0)
            for r in range(2):
                s = gi_add(s, gi_mul(x_gen[i][r], gi_conj(x_gen[j][r])))
            row.append(s)
        a_gen.append(row)
    av_gen = perm_prod_gi(6, a_gen, perms6)
    chol_gen = sum(gi_norm2(z) for z in av_gen)
    tot_gen = 0
    for chi in c4_chars:
        val = scaled_subgroup_c(av_gen, mul6, inv6, c4_elems, chi)
        if val[1] != 0:
            return False
        tot_gen += val[0]
    neg_ok = (tot_gen < 16 * chol_gen and tot_gen > 0)
    return eq_ok and neg_ok


def check_3_rank1_nonneg_and_direct_sum():
    perms6, _, mul6, inv6 = build_group(6)
    # S_3 x S_3 subgroup
    h36 = []
    for idx, p in enumerate(perms6):
        if all(p[i] < 3 for i in range(3)) and all(p[i] >= 3 for i in range(3, 6)):
            h36.append(idx)
    if len(h36) != 36:
        return False
    triv_chi = [(1, 0)] * 36
    sgn_chi = [(-1 if parity_of(6, perms6[e]) else 1, 0) for e in h36]

    # Rank-1 exact law on S_3 x S_3
    v1 = [(1, 0), (1, 1), (1, 0), (1, -1), (1, 0), (1, 0)]
    a1 = [[gi_mul(v1[i], gi_conj(v1[j])) for j in range(6)] for i in range(6)]
    av1 = perm_prod_gi(6, a1, perms6)
    per1 = sum(z[0] for z in av1)
    c_triv = scaled_subgroup_c(av1, mul6, inv6, h36, triv_chi)
    c_sgn = scaled_subgroup_c(av1, mul6, inv6, h36, sgn_chi)
    r1_ok = (c_triv[1] == 0 and c_triv[0] * 720 == 36 * 36 * per1 * per1 and
             c_sgn[0] == 0 and c_sgn[1] == 0)

    # Nonnegative PSD matrix on S_3 x S_3
    y_nn = [[2, 1], [1, 2], [1, 1], [2, 0], [0, 2], [1, 3]]
    a_nn = [[(y_nn[i][0] * y_nn[j][0] + y_nn[i][1] * y_nn[j][1], 0) for j in range(6)] for i in range(6)]
    av_nn = perm_prod_gi(6, a_nn, perms6)
    per_nn = sum(z[0] for z in av_nn)
    nn_triv = scaled_subgroup_c(av_nn, mul6, inv6, h36, triv_chi)[0]
    nn_sgn = scaled_subgroup_c(av_nn, mul6, inv6, h36, sgn_chi)[0]
    nn_ok = (0 <= nn_triv <= 36 * per_nn * per_nn and 0 <= nn_sgn <= 36 * per_nn * per_nn)

    # Direct-sum multiplicativity (3 + 3 blocks on S_3 x S_3)
    perms3, _, mul3, inv3 = build_group(3)
    s3_elems = list(range(6))
    s3_triv = [(1, 0)] * 6
    s3_sgn = [(-1 if parity_of(3, perms3[e]) else 1, 0) for e in s3_elems]
    b1 = [[(2 if i == j else 1, 0) for j in range(3)] for i in range(3)]
    b2 = [[(3 if i == j else 1, (j - i) if i != j else 0) for j in range(3)] for i in range(3)]
    ab1 = perm_prod_gi(3, b1, perms3)
    ab2 = perm_prod_gi(3, b2, perms3)
    c_b1_t = scaled_subgroup_c(ab1, mul3, inv3, s3_elems, s3_triv)[0]
    c_b2_s = scaled_subgroup_c(ab2, mul3, inv3, s3_elems, s3_sgn)[0]
    # Mixed character on S_3 x S_3: triv on [0..2], sgn on [3..5]
    mix_chi = [(-1 if parity_of(3, tuple(perms6[e][i] - 3 for i in range(3, 6))) else 1, 0) for e in h36]
    a_ds = [[(0, 0) for _ in range(6)] for _ in range(6)]
    for i in range(3):
        for j in range(3):
            a_ds[i][j] = b1[i][j]
            a_ds[i + 3][j + 3] = b2[i][j]
    av_ds = perm_prod_gi(6, a_ds, perms6)
    c_ds_mix = scaled_subgroup_c(av_ds, mul6, inv6, h36, mix_chi)[0]
    ds_ok = (c_ds_mix == c_b1_t * c_b2_s)

    # Negative test: flip one block entry off-diagonal non-zero -> breaks multiplicativity cleanly
    a_ds_mut = [row[:] for row in a_ds]
    a_ds_mut[0][3] = (1, 0)
    a_ds_mut[3][0] = (1, 0)
    av_mut = perm_prod_gi(6, a_ds_mut, perms6)
    c_mut = scaled_subgroup_c(av_mut, mul6, inv6, h36, mix_chi)[0]
    neg_ds_ok = (c_mut != c_b1_t * c_b2_s)
    return r1_ok and nn_ok and ds_ok and neg_ds_ok


def check_4_n4_alternating_exact():
    perms4, _, mul4, inv4 = build_group(4)
    a4_elems = [idx for idx, p in enumerate(perms4) if parity_of(4, p) == 0]
    s4_elems = list(range(24))
    a4_mat = [[(2 if i == j else 1, 0) for j in range(4)] for i in range(4)]
    av4 = perm_prod_gi(4, a4_mat, perms4)
    c_a4_t = scaled_subgroup_c(av4, mul4, inv4, a4_elems, [(1, 0)] * 12)[0]
    c_s4_t = scaled_subgroup_c(av4, mul4, inv4, s4_elems, [(1, 0)] * 24)[0]
    s4_sgn_chi = [(-1 if parity_of(4, perms4[e]) else 1, 0) for e in s4_elems]
    c_s4_s = scaled_subgroup_c(av4, mul4, inv4, s4_elems, s4_sgn_chi)[0]
    # Exact: 2 * (c_a4_t / 12) == (c_s4_t + c_s4_s) / 24 <=> 4 * c_a4_t == c_s4_t + c_s4_s
    pos_ok = (4 * c_a4_t == c_s4_t + c_s4_s)

    # Instead verify V_4 (size 4) <= D_4 (size 8) inside S_4: [D_4 : V_4] = 2!
    # Omitting the sign-character term makes the equality fail.
    neg_ok = (4 * c_a4_t != c_s4_t)
    return pos_ok and neg_ok


def cyclotomic_sum(terms):
    """Represent the sum by two Gaussian coefficients of 1 and omega."""
    coefficients = [(0, 0)] * 3
    for exponent, coefficient in terms:
        index = exponent % 3
        coefficients[index] = gi_add(coefficients[index], coefficient)
    # omega^2 = -1 - omega.
    return (gi_sub(coefficients[0], coefficients[2]),
            gi_sub(coefficients[1], coefficients[2]))


def check_5_nonreal_c3_character():
    perms, by_tuple, mul, inv = build_group(3)
    subgroup = [by_tuple[(0, 1, 2)], by_tuple[(1, 2, 0)], by_tuple[(2, 0, 1)]]
    matrix_a = [[(3, 0), (0, 1), (0, -1)],
                [(0, -1), (3, 0), (0, 1)],
                [(0, 1), (0, -1), (3, 0)]]
    matrix_b = [[(4, 0), (0, 2), (0, 0)],
                [(0, -2), (5, 0), (0, 1)],
                [(0, 0), (0, -1), (6, 0)]]
    monomials_a = perm_prod_gi(3, matrix_a, perms)

    # If chi(g) = omega for g = (012), sqrt(3) = -i(1 + 2 omega).
    # Both computations return 3 * C, clearing the group-order denominator.
    def scaled_expected(real, radical):
        return ((3 * real, -3 * radical), (0, -6 * radical))

    for matrix, real, radical in ((matrix_a, 732, 54), (matrix_b, 3240, 120)):
        monomials_b = perm_prod_gi(3, matrix, perms)
        for character in (1, 2):
            defining_sum = cyclotomic_sum(
                (-character * (u_power + v_power),
                 gi_mul(a_s, monomials_b[mul[mul[u][inv[s]]][v]]))
                for s, a_s in enumerate(monomials_a)
                for u_power, u in enumerate(subgroup)
                for v_power, v in enumerate(subgroup)
            )

            # Multiply u sigma v in the group algebra. Only its inverse
            # from T_B contributes to the identity coefficient.
            def projected_trace(character_power):
                return cyclotomic_sum(
                    (character_power * (u_power + v_power),
                     gi_mul(a_s, monomials_b[inv[mul[mul[u][s]][v]]]))
                    for u_power, u in enumerate(subgroup)
                    for s, a_s in enumerate(monomials_a)
                    for v_power, v in enumerate(subgroup)
                )

            sign = -1 if character == 1 else 1
            expected = scaled_expected(real, sign * radical)
            if defining_sum != expected or projected_trace(character) != expected:
                return False
            if projected_trace(-character) != scaled_expected(real, -sign * radical):
                return False
    return True


def main():
    c1 = check_1_n5_rank2_pot_obstruction()
    c2 = check_2_n6_pinching_and_c4_aut()
    c3 = check_3_rank1_nonneg_and_direct_sum()
    c4 = check_4_n4_alternating_exact()
    c5 = check_5_nonreal_c3_character()
    results = [
        ("n5_rank2_pot_obstruction", c1),
        ("n6_pinching_and_c4_aut", c2),
        ("n6_rank1_nonneg_direct_sum", c3),
        ("n4_alternating_exact", c4),
        ("c3_nonreal_character_trace", c5),
    ]
    passed = sum(1 for _, ok in results if ok)
    for name, ok in results:
        print(f"CHECK_{name}={'PASS' if ok else 'FAIL'}")
    print(f"PY_VERIFY_STATUS={'PASS' if passed == len(results) else 'FAIL'} checks={passed}_{len(results)}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
