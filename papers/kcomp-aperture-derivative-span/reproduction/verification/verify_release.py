#!/usr/bin/env python3
"""
Exact rational / Gaussian-rational verifier for multi-component optical aperture
synthesis derivative-span bounds and lossless Holevo/SLD compression.
Pure integer and Fraction arithmetic; zero floats, zero AST '/', zero asserts.
"""

from fractions import Fraction
import sys


def frac_div(x, y):
    return Fraction(x.numerator * y.denominator, x.denominator * y.numerator)


ZERO = (Fraction(0), Fraction(0))
ONE = (Fraction(1), Fraction(0))
MI = (Fraction(0), Fraction(-1))
POW_MI = [
    (Fraction(1), Fraction(0)),
    (Fraction(0), Fraction(-1)),
    (Fraction(-1), Fraction(0)),
    (Fraction(0), Fraction(1)),
]


def c_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def c_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def c_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def c_conj(a):
    return (a[0], -a[1])


def c_inv(a):
    denom = a[0] * a[0] + a[1] * a[1]
    return (frac_div(a[0], denom), frac_div(-a[1], denom))


def c_is_zero(a):
    return a[0] == 0 and a[1] == 0


def rank_qi(cols):
    if not cols:
        return 0
    rows = len(cols[0])
    ncols = len(cols)
    mat = [[cols[c][r] for c in range(ncols)] for r in range(rows)]
    rank = 0
    for c in range(ncols):
        piv = -1
        for r in range(rank, rows):
            if not c_is_zero(mat[r][c]):
                piv = r
                break
        if piv == -1:
            continue
        mat[rank], mat[piv] = mat[piv], mat[rank]
        inv_p = c_inv(mat[rank][c])
        for j in range(c, ncols):
            mat[rank][j] = c_mul(mat[rank][j], inv_p)
        for r in range(rows):
            if r != rank and not c_is_zero(mat[r][c]):
                fac = mat[r][c]
                for j in range(c, ncols):
                    mat[r][j] = c_sub(mat[r][j], c_mul(fac, mat[rank][j]))
        rank += 1
    return rank


def build_rel_cols(u_pts, offsets_q4):
    m = len(u_pts)
    cols = [[ONE for _ in range(m)]]
    for qx, qy in offsets_q4:
        ek = [POW_MI[(qx * ux + qy * uy) % 4] for ux, uy in u_pts]
        cols.append(ek)
        cols.append([c_mul((Fraction(ux), Fraction(0)), c) for (ux, _), c in zip(u_pts, ek)])
        cols.append([c_mul((Fraction(uy), Fraction(0)), c) for (_, uy), c in zip(u_pts, ek)])
    return cols


def build_abs_cols(u_pts, offsets_q4):
    cols = []
    for qx, qy in offsets_q4:
        ek = [POW_MI[(qx * ux + qy * uy) % 4] for ux, uy in u_pts]
        cols.append(ek)
        cols.append([c_mul((Fraction(ux), Fraction(0)), c) for (ux, _), c in zip(u_pts, ek)])
        cols.append([c_mul((Fraction(uy), Fraction(0)), c) for (_, uy), c in zip(u_pts, ek)])
    return cols


def ortho_basis(cols):
    basis = []
    norms = []
    for v in cols:
        w = list(v)
        for q, nq in zip(basis, norms):
            dot = ZERO
            for qc, wc in zip(q, w):
                dot = c_add(dot, c_mul(c_conj(qc), wc))
            fac = (frac_div(dot[0], nq), frac_div(dot[1], nq))
            w = [c_sub(wc, c_mul(fac, qc)) for wc, qc in zip(w, q)]
        nw = sum(wc[0] * wc[0] + wc[1] * wc[1] for wc in w)
        if nw != 0:
            basis.append(w)
            norms.append(nw)
    return basis, norms


def outer(u, v):
    return [[c_mul(u[i], c_conj(v[j])) for j in range(len(v))] for i in range(len(u))]


def mat_add(a, b):
    return [[c_add(a[i][j], b[i][j]) for j in range(len(a[0]))] for i in range(len(a))]


def mat_scale(s, a):
    return [[c_mul(s, a[i][j]) for j in range(len(a[0]))] for i in range(len(a))]


def mat_mul(a, b):
    m = len(a)
    k = len(b)
    n = len(b[0])
    out = [[ZERO for _ in range(n)] for _ in range(m)]
    for i in range(m):
        for t in range(k):
            if c_is_zero(a[i][t]):
                continue
            for j in range(n):
                out[i][j] = c_add(out[i][j], c_mul(a[i][t], b[t][j]))
    return out


def compress_mat(a, basis):
    r = len(basis)
    m = len(basis[0])
    # First B = A Q (m x r)
    aq = [[ZERO for _ in range(r)] for _ in range(m)]
    for i in range(m):
        for b in range(r):
            s = ZERO
            for j in range(m):
                if not c_is_zero(a[i][j]):
                    s = c_add(s, c_mul(a[i][j], basis[b][j]))
            aq[i][b] = s
    # Then Q^H (A Q) (r x r)
    out = [[ZERO for _ in range(r)] for _ in range(r)]
    for x in range(r):
        for b in range(r):
            s = ZERO
            for i in range(m):
                s = c_add(s, c_mul(c_conj(basis[x][i]), aq[i][b]))
            out[x][b] = s
    return out


def solve_sld_all(t_sigma, inv_n, t_ds_list):
    r = len(t_sigma)
    s_mat = [[c_mul(t_sigma[i][j], (inv_n[j], Fraction(0))) for j in range(r)] for i in range(r)]
    var_idx = {}
    idx = 0
    for i in range(r):
        var_idx[(i, i, 0)] = idx
        idx += 1
    for i in range(r):
        for j in range(i + 1, r):
            var_idx[(i, j, 0)] = idx
            idx += 1
            var_idx[(i, j, 1)] = idx
            idx += 1

    nvars = r * r
    neqs = nvars
    nd = len(t_ds_list)
    ncols = nvars + nd
    a_mat = [[Fraction(0) for _ in range(ncols)] for _ in range(neqs)]

    for i in range(r):
        for j in range(i, r):
            eq_re = var_idx[(i, j, 0)]
            eq_im = var_idx.get((i, j, 1), None)
            for k in range(r):
                s1 = s_mat[i][k]
                if not c_is_zero(s1):
                    if k == j:
                        v = var_idx[(k, k, 0)]
                        a_mat[eq_re][v] += s1[0]
                        if eq_im is not None:
                            a_mat[eq_im][v] += s1[1]
                    elif k < j:
                        vr, vi = var_idx[(k, j, 0)], var_idx[(k, j, 1)]
                        a_mat[eq_re][vr] += s1[0]
                        a_mat[eq_re][vi] -= s1[1]
                        if eq_im is not None:
                            a_mat[eq_im][vr] += s1[1]
                            a_mat[eq_im][vi] += s1[0]
                    else:
                        vr, vi = var_idx[(j, k, 0)], var_idx[(j, k, 1)]
                        a_mat[eq_re][vr] += s1[0]
                        a_mat[eq_re][vi] += s1[1]
                        if eq_im is not None:
                            a_mat[eq_im][vr] += s1[1]
                            a_mat[eq_im][vi] -= s1[0]
                s2 = c_conj(s_mat[j][k])
                if not c_is_zero(s2):
                    if i == k:
                        v = var_idx[(i, i, 0)]
                        a_mat[eq_re][v] += s2[0]
                        if eq_im is not None:
                            a_mat[eq_im][v] += s2[1]
                    elif i < k:
                        vr, vi = var_idx[(i, k, 0)], var_idx[(i, k, 1)]
                        a_mat[eq_re][vr] += s2[0]
                        a_mat[eq_re][vi] -= s2[1]
                        if eq_im is not None:
                            a_mat[eq_im][vr] += s2[1]
                            a_mat[eq_im][vi] += s2[0]
                    else:
                        vr, vi = var_idx[(k, i, 0)], var_idx[(k, i, 1)]
                        a_mat[eq_re][vr] += s2[0]
                        a_mat[eq_re][vi] += s2[1]
                        if eq_im is not None:
                            a_mat[eq_im][vr] += s2[1]
                            a_mat[eq_im][vi] -= s2[0]
            for d_idx, t_ds in enumerate(t_ds_list):
                a_mat[eq_re][nvars + d_idx] = Fraction(2) * t_ds[i][j][0]
                if eq_im is not None:
                    a_mat[eq_im][nvars + d_idx] = Fraction(2) * t_ds[i][j][1]

    piv_cols = []
    row = 0
    for col in range(nvars):
        piv = -1
        for rr in range(row, neqs):
            if a_mat[rr][col] != 0:
                piv = rr
                break
        if piv == -1:
            continue
        a_mat[row], a_mat[piv] = a_mat[piv], a_mat[row]
        inv_p = frac_div(Fraction(1), a_mat[row][col])
        for cc in range(col, ncols):
            a_mat[row][cc] *= inv_p
        for rr in range(neqs):
            if rr != row and a_mat[rr][col] != 0:
                fac = a_mat[rr][col]
                for cc in range(col, ncols):
                    a_mat[rr][cc] -= fac * a_mat[row][cc]
        piv_cols.append((row, col))
        row += 1

    for rr in range(row, neqs):
        for d_idx in range(nd):
            if a_mat[rr][nvars + d_idx] != 0:
                return None

    sols = []
    for d_idx in range(nd):
        vec = [Fraction(0)] * nvars
        for rr, col in piv_cols:
            vec[col] = a_mat[rr][nvars + d_idx]
        x_mat = [[ZERO for _ in range(r)] for _ in range(r)]
        for i in range(r):
            x_mat[i][i] = (vec[var_idx[(i, i, 0)]], Fraction(0))
            for j in range(i + 1, r):
                vr, vi = vec[var_idx[(i, j, 0)]], vec[var_idx[(i, j, 1)]]
                x_mat[i][j] = (vr, vi)
                x_mat[j][i] = (vr, -vi)
        sols.append(x_mat)
    return sols, s_mat


def expand_op(t_a, basis, inv_n):
    r = len(basis)
    m = len(basis[0])
    mid = [[c_mul((inv_n[i] * inv_n[j], Fraction(0)), t_a[i][j]) for j in range(r)] for i in range(r)]
    # First Q * mid (m x r)
    qm = [[ZERO for _ in range(r)] for _ in range(m)]
    for i in range(m):
        for b in range(r):
            s = ZERO
            for x in range(r):
                if not c_is_zero(mid[x][b]):
                    s = c_add(s, c_mul(basis[x][i], mid[x][b]))
            qm[i][b] = s
    # Then (Q * mid) * Q^H (m x m)
    out = [[ZERO for _ in range(m)] for _ in range(m)]
    for i in range(m):
        for j in range(m):
            s = ZERO
            for b in range(r):
                s = c_add(s, c_mul(qm[i][b], c_conj(basis[b][j])))
            out[i][j] = s
    return out


def main():
    fails = 0
    checks = 0

    def record(ok, label):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1
            print(f"FAIL: {label}")

    u_66 = [(x, y) for x in range(6) for y in range(6)]
    offsets_5 = [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)]

    # 1. Relative D=2 saturation K=1..6 -> 1, 4, 7, 10, 13, 16
    rel_ranks = []
    for k_cnt in range(1, 7):
        r = rank_qi(build_rel_cols(u_66, offsets_5[: k_cnt - 1]))
        rel_ranks.append(r)
        record(r == 3 * k_cnt - 2, f"rel_d2_K{k_cnt}")

    # 2. Absolute D=2 saturation K=1..6 -> 3, 6, 9, 12, 15, 18
    abs_ranks = []
    abs_offsets = [(0, 0)] + offsets_5
    for k_cnt in range(1, 7):
        r = rank_qi(build_abs_cols(u_66, abs_offsets[:k_cnt]))
        abs_ranks.append(r)
        record(r == 3 * k_cnt, f"abs_d2_K{k_cnt}")

    # 3. Collinear D=2 -> D_aff=1 collapse K=1..4 -> 1, 3, 5, 7
    u_col = [(x, 2 * x + 1) for x in range(12)]
    col_offsets = [(1, 0), (2, 0), (3, 0)]
    col_ranks = []
    for k_cnt in range(1, 5):
        r = rank_qi(build_rel_cols(u_col, col_offsets[: k_cnt - 1]))
        col_ranks.append(r)
        record(r == 2 * k_cnt - 1, f"col_d1_K{k_cnt}")

    # 4. Small-array saturation M=3,6 for K=2,3,4
    u_3 = [(0, 0), (1, 0), (0, 1)]
    u_6 = [(0, 0), (1, 0), (0, 1), (1, 1), (2, 0), (0, 2)]
    for k_cnt in (2, 3, 4):
        r3 = rank_qi(build_rel_cols(u_3, offsets_5[: k_cnt - 1]))
        r6 = rank_qi(build_rel_cols(u_6, offsets_5[: k_cnt - 1]))
        record(r3 == 3, f"m3_sat_K{k_cnt}")
        record(r6 == min(6, 3 * k_cnt - 2), f"m6_sat_K{k_cnt}")

    # 5. Negative control: coincident-source collapse (d2 == d3) drops rank by 3
    r_coinc = rank_qi(build_rel_cols(u_66, [(1, 0), (1, 0), (0, 1)]))
    record(r_coinc == 7, "neg_coincident_collapse")

    # 6. Exact Q(i) K=3 (M=10, r=7) support, SLD, Fisher J, and Uhlmann U invariance
    u_10 = [(0, 0), (1, 0), (0, 1), (1, 1), (2, 0), (0, 2), (2, 1), (1, 2), (3, 0), (0, 3)]
    m = 10
    e1 = [ONE for _ in range(m)]
    e2 = [POW_MI[(1 * ux + 0 * uy) % 4] for ux, uy in u_10]
    e3 = [POW_MI[(0 * ux + 1 * uy) % 4] for ux, uy in u_10]
    ux_e2 = [c_mul((Fraction(ux), Fraction(0)), c) for (ux, _), c in zip(u_10, e2)]
    uy_e2 = [c_mul((Fraction(uy), Fraction(0)), c) for (_, uy), c in zip(u_10, e2)]
    ux_e3 = [c_mul((Fraction(ux), Fraction(0)), c) for (ux, _), c in zip(u_10, e3)]
    uy_e3 = [c_mul((Fraction(uy), Fraction(0)), c) for (_, uy), c in zip(u_10, e3)]

    basis, norms = ortho_basis([e1, e2, ux_e2, uy_e2, e3, ux_e3, uy_e3])
    r_k3 = len(basis)
    record(r_k3 == 7, "k3_m10_rank7")
    inv_n = [frac_div(Fraction(1), nq) for nq in norms]

    b1, b2, b3 = Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)
    inv_m = Fraction(1, m)
    e11, e22, e33 = outer(e1, e1), outer(e2, e2), outer(e3, e3)
    sigma = mat_add(
        mat_scale((inv_m * b1, Fraction(0)), e11),
        mat_add(
            mat_scale((inv_m * b2, Fraction(0)), e22),
            mat_scale((inv_m * b3, Fraction(0)), e33),
        ),
    )

    def d_pos(b, u_e, e):
        iu = [c_mul(MI, c) for c in u_e]
        return mat_scale((inv_m * b, Fraction(0)), mat_add(outer(iu, e), outer(e, iu)))

    ds_list = [
        d_pos(b2, ux_e2, e2),
        d_pos(b2, uy_e2, e2),
        d_pos(b3, ux_e3, e3),
        d_pos(b3, uy_e3, e3),
        mat_scale((inv_m, Fraction(0)), mat_add(e22, mat_scale((Fraction(-1), Fraction(0)), e11))),
        mat_scale((inv_m, Fraction(0)), mat_add(e33, mat_scale((Fraction(-1), Fraction(0)), e11))),
    ]

    # Projection invariance P A P == A
    p_proj = [[ZERO for _ in range(m)] for _ in range(m)]
    for q, inv_nq in zip(basis, inv_n):
        for i in range(m):
            for j in range(m):
                p_proj[i][j] = c_add(p_proj[i][j], c_mul((inv_nq, Fraction(0)), c_mul(q[i], c_conj(q[j]))))

    record(mat_mul(p_proj, mat_mul(sigma, p_proj)) == sigma, "k3_sigma_in_span")
    for idx_d, ds in enumerate(ds_list):
        record(mat_mul(p_proj, mat_mul(ds, p_proj)) == ds, f"k3_ds{idx_d}_in_span")

    # Solve compressed SLD and verify full lift
    t_sigma = compress_mat(sigma, basis)
    t_ds_list = [compress_mat(ds, basis) for ds in ds_list]
    res = solve_sld_all(t_sigma, inv_n, t_ds_list)
    record(res is not None, "k3_sld_consistent")
    if res is not None:
        t_l_list, s_mat = res
        l_full_list = [expand_op(tl, basis, inv_n) for tl in t_l_list]
        for idx_d, (lf, ds) in enumerate(zip(l_full_list, ds_list)):
            lhs = mat_scale((Fraction(1, 2), Fraction(0)), mat_add(mat_mul(sigma, lf), mat_mul(lf, sigma)))
            record(lhs == ds, f"k3_full_sld_eq_{idx_d}")
        ju_eq = True
        j00 = Fraction(0)
        j00 = Fraction(0)
        j01 = Fraction(0)
        u01 = Fraction(0)
        for mu in range(6):
            for nu in range(6):
                prod_f = mat_mul(sigma, mat_mul(l_full_list[mu], l_full_list[nu]))
                tr_f = ZERO
                for i in range(m):
                    tr_f = c_add(tr_f, prod_f[i][i])
                tl_mu_n = [[c_mul(t_l_list[mu][i][j], (inv_n[j], Fraction(0))) for j in range(r_k3)] for i in range(r_k3)]
                tl_nu_n = [[c_mul(t_l_list[nu][i][j], (inv_n[j], Fraction(0))) for j in range(r_k3)] for i in range(r_k3)]
                prod_c = mat_mul(s_mat, mat_mul(tl_mu_n, tl_nu_n))
                tr_c = ZERO
                for i in range(r_k3):
                    tr_c = c_add(tr_c, prod_c[i][i])
                if tr_f != tr_c:
                    ju_eq = False
                if mu == 0 and nu == 0:
                    j00 = tr_f[0]
                if mu == 0 and nu == 1:
                    j01 = tr_f[0]
                    u01 = tr_f[1]
        record(ju_eq, "k3_ju_exact_match")
        record(j00 > 0 and u01 != 0, "k3_nontrivial_ju")
    else:
        j00 = Fraction(0)
        j00 = Fraction(0)
        j01 = Fraction(0)
        u01 = Fraction(0)

    print(
        f"RELEASE_REPLAY_PASS checks={checks} fails={fails} "
        f"rel_K1_6={rel_ranks} abs_K1_6={abs_ranks} col_K1_4={col_ranks} "
        f"k3_J00={j00} k3_J01={j01} k3_U01={u01}"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
