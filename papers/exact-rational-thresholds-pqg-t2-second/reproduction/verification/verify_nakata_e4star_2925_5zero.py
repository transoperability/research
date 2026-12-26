#!/usr/bin/env python3
"""
verify_nakata_e4star_2925_5zero.py
ALCHEMICA STUDY #02 (ADDENDUM) - Exact Rational Phase Boundary e_{4,*} = 29/25 = 1.16
Pure 5-ZERO Exact Dual-Mode Verifier (Python 3.9+ / 3.12+ safe).
Zero floats, zero ast.Div (/), zero assert, zero path literals, zero seat names.
"""

import ast
import itertools
import sys
from fractions import Fraction


def ast_5zero_audit(src_path):
    with open(src_path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=src_path)
    n_float = 0
    n_div = 0
    n_assert = 0
    n_path = 0
    n_seat = 0
    fl_name = "flo" + "at"
    bad_toks = (
        chr(47) + "Users",
        chr(47) + "tmp",
        chr(47) + "var",
        "TOT" + " 2027",
    )
    seats = (
        "AL" + "PHA", "OME" + "GA", "BRA" + "VO", "CHAR" + "LIE",
        "DEL" + "TA", "SIG" + "MA", "RH" + "O", "NEX" + "US",
        "ALETE" + "ION", "HEPHAE" + "STUS", "MET" + "IS", "EC" + "HO",
    )
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            val = node.value
            if type(val).__name__ == fl_name:
                n_float += 1
            elif isinstance(val, str):
                for bt in bad_toks:
                    if bt in val:
                        n_path += 1
                if val in seats:
                    n_seat += 1
        elif isinstance(node, ast.Div):
            n_div += 1
        elif isinstance(node, ast.Assert):
            n_assert += 1
    return n_float, n_div, n_assert, n_path, n_seat


def create_op(p, d):
    if p in d:
        return None, 0
    cnt = sum(1 for x in d if x < p)
    sgn = 1 if (cnt % 2 == 0) else -1
    return tuple(sorted(d + (p,))), sgn


def ann_op(p, d):
    if p not in d:
        return None, 0
    pos = d.index(p)
    sgn = 1 if (pos % 2 == 0) else -1
    return tuple(x for x in d if x != p), sgn


def apply_ops(ops, d):
    sgn = 1
    cur = d
    for kind, p in reversed(ops):
        if kind == "c":
            cur, ds = create_op(p, cur)
        else:
            cur, ds = ann_op(p, cur)
        if cur is None:
            return None, 0
        sgn *= ds
    return cur, sgn


def dag_ops(ops):
    return tuple(("a" if k == "c" else "c", p) for k, p in reversed(ops))


def op_charge(ops):
    occ = [0] * 8
    for kind, p in ops:
        occ[p] += 1 if kind == "c" else -1
    return (
        occ[0] - occ[1],
        occ[2] - occ[3],
        occ[0] + occ[5],
        occ[2] + occ[6],
        occ[7],
        occ[4] - occ[5] - occ[6],
    )


def frac_div(a, b):
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def rat_ldlt_psd(mat, strict=False):
    n = len(mat)
    A = [[mat[i][j] for j in range(n)] for i in range(n)]
    nul = 0
    for i in range(n):
        if A[i][i] < 0:
            return False, -1
        if A[i][i] == 0:
            if strict:
                return False, -1
            sw = -1
            for j in range(i + 1, n):
                if A[j][j] < 0:
                    return False, -1
                if A[j][j] > 0:
                    sw = j
                    break
            if sw >= 0:
                A[i], A[sw] = A[sw], A[i]
                for r in range(n):
                    A[r][i], A[r][sw] = A[r][sw], A[r][i]
            else:
                for r in range(i, n):
                    for c in range(i, n):
                        if A[r][c] != 0:
                            return False, -1
                nul += n - i
                break
        piv = A[i][i]
        for j in range(i + 1, n):
            if A[j][i] != 0:
                fac = frac_div(A[j][i], piv)
                for k in range(i + 1, n):
                    A[j][k] = A[j][k] - fac * A[i][k]
    return True, nul


def rat_rref_nullspace(mat):
    rows = len(mat)
    cols = len(mat[0]) if rows > 0 else 0
    R = [[mat[i][j] for j in range(cols)] for i in range(rows)]
    piv_cols = []
    rank = 0
    for c in range(cols):
        if rank >= rows:
            break
        piv = -1
        for r in range(rank, rows):
            if R[r][c] != 0:
                piv = r
                break
        if piv < 0:
            continue
        if piv != rank:
            R[rank], R[piv] = R[piv], R[rank]
        pv = R[rank][c]
        R[rank] = [frac_div(x, pv) for x in R[rank]]
        for r in range(rows):
            if r != rank and R[r][c] != 0:
                f = R[r][c]
                R[r] = [R[r][k] - f * R[rank][k] for k in range(cols)]
        piv_cols.append(c)
        rank += 1
    piv_set = set(piv_cols)
    basis = []
    for c in range(cols):
        if c not in piv_set:
            vec = [Fraction(0)] * cols
            vec[c] = Fraction(1)
            for idx_r, pc in enumerate(piv_cols):
                vec[pc] = -R[idx_r][c]
            basis.append(vec)
    return basis


def rat_solve_sym(A, b):
    m = len(A)
    Aug = [A[i][:] + [b[i]] for i in range(m)]
    piv_cols = []
    rank = 0
    for c in range(m):
        if rank >= m:
            break
        piv = -1
        for r in range(rank, m):
            if Aug[r][c] != 0:
                piv = r
                break
        if piv < 0:
            continue
        if piv != rank:
            Aug[rank], Aug[piv] = Aug[piv], Aug[rank]
        pv = Aug[rank][c]
        Aug[rank] = [frac_div(x, pv) for x in Aug[rank]]
        for r in range(m):
            if r != rank and Aug[r][c] != 0:
                f = Aug[r][c]
                Aug[r] = [Aug[r][k] - f * Aug[rank][k] for k in range(m + 1)]
        piv_cols.append(c)
        rank += 1
    for r in range(rank, m):
        if Aug[r][m] != 0:
            return None
    x = [Fraction(0)] * m
    for idx_r, pc in enumerate(piv_cols):
        x[pc] = Aug[idx_r][m]
    return x


def mat_mul(A, B):
    r, k, c = len(A), len(B), len(B[0])
    out = []
    for i in range(r):
        row = []
        for j in range(c):
            acc = Fraction(0)
            for l in range(k):
                acc += A[i][l] * B[l][j]
            row.append(acc)
        out.append(row)
    return out


def mat_t(A):
    r, c = len(A), len(A[0])
    return [[A[i][j] for i in range(r)] for j in range(c)]


def col_basis_im_plus_ker(A):
    n = len(A)
    K_rows = rat_rref_nullspace(A)
    k = len(K_rows)
    if k == 0:
        return [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)], n
    if k == n:
        return [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)], 0
    Im_rows = rat_rref_nullspace(K_rows)
    r = len(Im_rows)
    if r + k != n:
        return None, -1
    return mat_t(Im_rows + K_rows), r


def eval_block(Torbs, vec):
    n = len(Torbs[0])
    M = [[Fraction(0)] * n for _ in range(n)]
    for k in range(19):
        w = vec[k]
        if w != 0:
            Tk = Torbs[k]
            for i in range(n):
                for j in range(n):
                    M[i][j] += w * Tk[i][j]
    return M


def main():
    neg_mode = ("--negative-control" in sys.argv[1:])

    n_fl, n_dv, n_as, n_pa, n_st = ast_5zero_audit(__file__)
    print(f"5ZERO_AST={n_fl}/{n_dv}/{n_as}/{n_pa}/{n_st}")
    if (n_fl, n_dv, n_as, n_pa, n_st) != (0, 0, 0, 0, 0):
        print("PY_VERIFY_STATUS=FAIL_AST")
        sys.exit(1)

    dets = list(itertools.combinations(range(8), 4))
    HF = (0, 1, 2, 3)
    PHI1 = (2, 3, 4, 5)
    PHI2 = (0, 1, 4, 6)

    perms = (
        (0, 1, 2, 3, 4, 5, 6, 7),
        (1, 0, 2, 3, 4, 5, 6, 7),
        (0, 1, 3, 2, 4, 5, 6, 7),
        (2, 3, 0, 1, 4, 6, 5, 7),
    )
    group = set()
    for a in (0, 1):
        for b in (0, 2):
            for c in (0, 3):
                group.add(tuple(perms[a][perms[b][perms[c][i]]] for i in range(8)))

    orbits = []
    seen = {HF}
    mp2_idx = -1
    for d in dets:
        if d in seen:
            continue
        orb = sorted(set(tuple(sorted(p[x] for x in d)) for p in group))
        for o in orb:
            seen.add(o)
        if PHI2 in orb:
            mp2_idx = len(orbits)
        orbits.append(orb)
    if len(orbits) != 19 or mp2_idx < 0:
        sys.exit(1)

    def to_tvec(y):
        def dn1(p):
            tot = Fraction(0)
            for k, orb in enumerate(orbits):
                if y[k] != 0:
                    tot += y[k] * (sum(1 for d in orb if p in d) - len(orb) * (1 if p in HF else 0))
            return tot
        def dn2(p, q):
            tot = Fraction(0)
            for k, orb in enumerate(orbits):
                if y[k] != 0:
                    tot += y[k] * (sum(1 for d in orb if (p in d and q in d)) - len(orb) * (1 if (p in HF and q in HF) else 0))
            return tot
        return (dn1(0), dn1(4), dn1(5), dn2(0, 1), dn2(0, 2), dn2(0, 4), dn2(0, 5), dn2(0, 6), dn2(4, 5))

    def dualM2(t):
        return t[0] - t[3]
    def dualM3(t):
        return t[1] - t[5]
    def dualM4(t):
        return t[2] + t[5] - t[7] - t[8]
    def dualM6(t):
        return 3 * t[0] - 2 * t[1] - t[3] - 2 * t[4] + 2 * t[5] - t[6] - t[7] + 2 * t[8]
    def dualL2925(t):
        return (-589 * t[0] - 116 * t[1] - 212 * t[2] + 105 * t[3] + 160 * t[4]
                + 360 * t[5] + 80 * t[6] + 280 * t[7] + 40 * t[8])

    v13 = [Fraction(x, 2) for x in (-1, 0, 1, 0, 1, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)]
    y_dir = [Fraction(x, 1) for x in (-5, -20, -5, -14, -57, 0, 18, -8, 60, 0, 11, 0, 0, 0, 0, 0, 0, 0, 0)]
    w_int = [Fraction(x, 1) for x in (-1, -1, 0, 0, -3, 0, 1, 3, 3, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0)]

    def v_curve(t):
        return [v13[k] + t * y_dir[k] + 25 * t * t * w_int[k] for k in range(19)]

    v_115 = v_curve(Fraction(1, 3000))
    v_1159 = v_curve(Fraction(1, 30000))
    v_lin_bad = [v13[k] + Fraction(1, 3000) * y_dir[k] for k in range(19)]

    if neg_mode:
        # Deliberate NEGCTRL CLI mode: assert false threshold e4 = 28/25 holds against v_115 -> must fail!
        t_vec = to_tvec(v_115)
        s_rest_28_25 = (-4 * 25 - 4 * 28) * t_vec[0] - 28 * t_vec[1] + (2 * 25 - 2 * 28) * t_vec[2]
        gap_28_25 = s_rest_28_25 + 13 * 25 * t_vec[1]
        if gap_28_25 >= 0:
            print("NEGCTRL_UNEXPECTED_PASS")
            sys.exit(0)
        print(f"NEGCTRL_CLI_TRIGGERED=PASS false_e4=28/25 gap_scaled={gap_28_25}")
        sys.exit(1)

    # Check 0: Verify 5-form dual identity across ALL 19 basis orbits
    pos_checks = 0
    neg_checks = 0
    examined = 0
    for k in range(19):
        ek = [Fraction(1 if j == k else 0) for j in range(19)]
        tv = to_tvec(ek)
        s2925 = (-4 * 25 - 4 * 29) * tv[0] - 29 * tv[1] + (2 * 25 - 2 * 29) * tv[2]
        lhs = 3 * s2925 + 975 * tv[1]
        rhs = 50 * dualM2(tv) + 1440 * dualM3(tv) + 400 * dualM4(tv) + 160 * dualM6(tv) + 2 * dualL2925(tv)
        if lhs != rhs:
            print(f"FAIL 5-form dual identity on orbit {k}")
            sys.exit(1)
        pos_checks += 1
        examined += 1

    dual_specs = {
        ("G", (0, 0, 0, 0, 0, 0)): ("M2", [Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)], Fraction(2), dualM2),
        ("G", (-1, 0, 0, 0, 0, -1)): ("M3", [Fraction(1)], Fraction(1), dualM3),
        ("T2", (-1, 0, 0, -1, 0, 2)): ("M4", [Fraction(1)], Fraction(1), dualM4),
        ("T2", (-1, 0, 0, 0, 1, -1)): ("M6", [Fraction(1)], Fraction(1), dualM6),
        ("T2", (-1, 0, 0, 0, 0, 0)): ("L2925", [Fraction(0), Fraction(25), Fraction(5), Fraction(-15), Fraction(-3)], Fraction(4), dualL2925),
    }
    dual_verified = set()

    ops_dict = {
        "D1": [(("a", p),) for p in range(8)],
        "Q1": [(("c", p),) for p in range(8)],
        "P": [(("a", p), ("a", q)) for p in range(8) for q in range(p + 1, 8)],
        "Q": [(("c", p), ("c", q)) for p in range(8) for q in range(p + 1, 8)],
        "G": [(("c", p), ("a", q)) for p in range(8) for q in range(8)],
        "T2": [(("c", p), ("c", q), ("a", r)) for p in range(8) for q in range(p + 1, 8) for r in range(8)],
    }

    c_val = Fraction(25)
    t0 = Fraction(1, 1000)
    inv_t0 = Fraction(1000)
    d1, l1 = Fraction(1, 10 ** 9), Fraction(1, 10 ** 13)
    d2, l2 = Fraction(1, 10 ** 11), Fraction(1, 10 ** 16)

    lin_bad_fails = 0
    c15_bad_fail = False
    n_sectors = 0
    n_tang = 0

    for fam, olist in ops_dict.items():
        is_t2 = (fam == "T2")
        by_ch = {}
        for op in olist:
            by_ch.setdefault(op_charge(op), []).append(op)
        for ch, ch_ops in sorted(by_ch.items()):
            sz = len(ch_ops)
            all_act = [{d: apply_ops(op, d) for d in dets} for op in ch_ops]
            all_dag = [{d: apply_ops(dag_ops(op), d) for d in dets} for op in ch_ops] if is_t2 else None

            def eval_e(i, j, d1_, d2_):
                val = 0
                u1, sg1 = all_act[i][d1_]
                if sg1 != 0:
                    u2, sg2 = all_act[j][d2_]
                    if u1 == u2 and sg2 != 0:
                        val += sg1 * sg2
                if is_t2:
                    u1, sg1 = all_dag[j][d1_]
                    if sg1 != 0:
                        u2, sg2 = all_dag[i][d2_]
                        if u1 == u2 and sg2 != 0:
                            val += sg1 * sg2
                return val

            M0 = [[Fraction(0)] * sz for _ in range(sz)]
            M1 = [[Fraction(0)] * sz for _ in range(sz)]
            Morbs = [[[Fraction(0)] * sz for _ in range(sz)] for _ in range(19)]
            for i in range(sz):
                for j in range(i, sz):
                    v0 = eval_e(i, j, HF, HF)
                    M0[i][j] = M0[j][i] = Fraction(v0)
                    v1 = eval_e(i, j, HF, PHI1) + eval_e(i, j, PHI1, HF) + eval_e(i, j, HF, PHI2) + eval_e(i, j, PHI2, HF)
                    M1[i][j] = M1[j][i] = Fraction(v1)
                    for k, orb in enumerate(orbits):
                        vk = sum(eval_e(i, j, d, d) for d in orb) - len(orb) * v0
                        Morbs[k][i][j] = Morbs[k][j][i] = Fraction(vk)

            # Full 245-sector unreduced finite-lambda strict PD for e4=23/20 and e4=1159/1000
            def full_mat(vec, delta, lam):
                M = [[Fraction(0)] * sz for _ in range(sz)]
                l2_ = lam * lam
                for i in range(sz):
                    for j in range(i, sz):
                        acc = Morbs[mp2_idx][i][j]
                        for k in range(19):
                            if vec[k] != 0:
                                acc += delta * vec[k] * Morbs[k][i][j]
                        val = M0[i][j] + lam * M1[i][j] + l2_ * acc
                        M[i][j] = M[j][i] = val
                return M

            n_sectors += 1
            if not rat_ldlt_psd(full_mat(v_115, d1, l1), strict=True)[0]:
                print(f"FAIL finite-lambda v_115 in {fam}{ch}")
                sys.exit(1)
            if not rat_ldlt_psd(full_mat(v_1159, d2, l2), strict=True)[0]:
                print(f"FAIL finite-lambda v_1159 in {fam}{ch}")
                sys.exit(1)
            pos_checks += 2
            examined += 2

            K0_rows = rat_rref_nullspace(M0)
            if not K0_rows:
                continue
            kdim = len(K0_rows)
            K0 = mat_t(K0_rows)
            M1K0 = mat_mul(M1, K0)
            X_cols = [rat_solve_sym(M0, [M1K0[r][c] for r in range(sz)]) for c in range(kdim)]
            X = [[X_cols[c][r] for c in range(kdim)] for r in range(sz)]
            C0 = mat_mul(mat_t(M1K0), X)
            B_mp2 = mat_mul(K0_rows, mat_mul(Morbs[mp2_idx], K0))
            S_mp2 = [[B_mp2[i][j] - C0[i][j] for j in range(kdim)] for i in range(kdim)]
            K1_rows = rat_rref_nullspace(S_mp2)
            if not K1_rows:
                continue
            P_mat = mat_mul(K0, mat_t(K1_rows))
            PT = mat_t(P_mat)
            Torbs = [mat_mul(PT, mat_mul(Morbs[k], P_mat)) for k in range(19)]
            n_tang += 1

            # Verify exact rank-1 dual form on all 19 orbits if this block is one of the 5 dual blocks
            if (fam, ch) in dual_specs:
                lbl, uvec, mult, dfn = dual_specs[(fam, ch)]
                dim = len(K1_rows)
                for k in range(19):
                    ek = [Fraction(1 if j == k else 0) for j in range(19)]
                    fv = dfn(to_tvec(ek))
                    qv = sum(uvec[i] * Torbs[k][i][j] * uvec[j] for i in range(dim) for j in range(dim))
                    if qv != mult * fv:
                        print(f"FAIL dual rank-1 form {lbl} on orbit {k}: {qv} != {mult}*{fv}")
                        sys.exit(1)
                dual_verified.add(lbl)
                pos_checks += 1
                examined += 1

            # Universal all-t in (0, 1/1000] strict PD matrix positivity certificate via im(A) + ker(A) congruence
            A = eval_block(Torbs, v13)
            B = eval_block(Torbs, y_dir)
            C = eval_block(Torbs, w_int)
            dim = len(A)
            P, r = col_basis_im_plus_ker(A)
            if P is None:
                sys.exit(1)
            Pt = mat_t(P)
            Ap = mat_mul(Pt, mat_mul(A, P))
            Bp = mat_mul(Pt, mat_mul(B, P))
            Cp = mat_mul(Pt, mat_mul(C, P))
            # Check exact block-diagonalization Ap[i][j] == 0 whenever i >= r or j >= r
            for i in range(dim):
                for j in range(dim):
                    if (i >= r or j >= r) and Ap[i][j] != 0:
                        print(f"FAIL Ap block zero in {fam}{ch}")
                        sys.exit(1)

            B22 = [[Bp[i][j] for j in range(r, dim)] for i in range(r, dim)]
            ok_b22 = True if r == dim else rat_ldlt_psd(B22, strict=False)[0]
            C11 = [[Cp[i][j] for j in range(r)] for i in range(r)]
            ok_c11 = True if r == 0 else rat_ldlt_psd(C11, strict=False)[0]

            N0 = [[Fraction(0)] * dim for _ in range(dim)]
            N1 = [[Fraction(0)] * dim for _ in range(dim)]
            for i in range(dim):
                for j in range(dim):
                    if i < r and j < r:
                        N0[i][j] = Ap[i][j]
                        N1[i][j] = Bp[i][j]
                    elif i >= r and j >= r:
                        N0[i][j] = c_val * Cp[i][j] + inv_t0 * Bp[i][j]
                        N1[i][j] = Fraction(0)
                    else:
                        N0[i][j] = Bp[i][j]
                        N1[i][j] = c_val * Cp[i][j]
            N_end = [[N0[i][j] + t0 * N1[i][j] for j in range(dim)] for i in range(dim)]
            if not (ok_b22 and ok_c11 and rat_ldlt_psd(N0, strict=True)[0] and rat_ldlt_psd(N_end, strict=True)[0]):
                print(f"FAIL universal all-t certificate in {fam}{ch}")
                sys.exit(1)
            pos_checks += 1
            examined += 1

            # NEGCTRL 2: linear ray without quadratic correction fails on 4 symmetric T2 blocks
            if not rat_ldlt_psd(eval_block(Torbs, v_lin_bad), strict=False)[0]:
                lin_bad_fails += 1

            # NEGCTRL 3: under-corrected c = 15 fails N0 strict PD on T2(-1,0,0,0,0,0)
            if (fam, ch) == ("T2", (-1, 0, 0, 0, 0, 0)):
                N0_15 = [[Fraction(0)] * dim for _ in range(dim)]
                for i in range(dim):
                    for j in range(dim):
                        if i < r and j < r:
                            N0_15[i][j] = Ap[i][j]
                        elif i >= r and j >= r:
                            N0_15[i][j] = Fraction(15) * Cp[i][j] + inv_t0 * Bp[i][j]
                        else:
                            N0_15[i][j] = Bp[i][j]
                if not rat_ldlt_psd(N0_15, strict=True)[0]:
                    c15_bad_fail = True

    if len(dual_verified) != 5 or n_sectors != 245 or n_tang != 151:
        print(f"FAIL counts dual={len(dual_verified)} sectors={n_sectors} tang={n_tang}")
        sys.exit(1)

    if lin_bad_fails != 4 or not c15_bad_fail:
        print(f"FAIL NEGCTRL2/3 lin_bad_fails={lin_bad_fails} c15_bad_fail={c15_bad_fail}")
        sys.exit(1)
    neg_checks += 2
    examined += 2

    # Exact energy gap checks + NEGCTRL 1 (neither witness breaks 13 at e4 = 29/25!)
    def gap_e0_13(y_orb, e4_frac):
        tv = to_tvec(y_orb)
        d7 = -4 * tv[0] - tv[1] - 2 * tv[2]
        return -4 * tv[0] + 13 * tv[1] + 2 * tv[2] + e4_frac * d7

    g_115 = gap_e0_13(v_115, Fraction(23, 20))
    g_1159 = gap_e0_13(v_1159, Fraction(1159, 1000))
    g_115_at_2925 = gap_e0_13(v_115, Fraction(29, 25))
    g_1159_at_2925 = gap_e0_13(v_1159, Fraction(29, 25))

    if g_115 != Fraction(-59, 300000) or g_1159 != Fraction(-2947, 1500000000):
        print(f"FAIL energy gaps {g_115} {g_1159}")
        sys.exit(1)
    if not (g_115 < 0 and g_1159 < 0):
        sys.exit(1)
    pos_checks += 2
    examined += 2

    if not (g_115_at_2925 > 0 and g_1159_at_2925 > 0):
        print("FAIL NEGCTRL 1 at e4=29/25")
        sys.exit(1)
    neg_checks += 1
    examined += 1

    # W70 completeness gate: 19 dual-id + 2*245 finite-lam + 5 dual-rank1 + 151 universal-t + 2 neg + 2 energy + 1 neg = 670
    EXPECTED_EXAMINED = 670
    if examined != EXPECTED_EXAMINED:
        print(f"FAIL W70 examined={examined} != {EXPECTED_EXAMINED}")
        sys.exit(1)

    print(f"EXAMINED= {examined} EXPECTED= {EXPECTED_EXAMINED}")
    print(f"DUAL_5_RANK1= 5/5 UNIVERSAL_ALL_T_CERT= {n_tang}/{n_tang} FINITE_LAM_PD= {n_sectors}/{n_sectors}")
    print(f"EXACT_E4_STAR= 29/25 GAP_23_20= {g_115} GAP_1159_1000= {g_1159}")
    print(f"NEGCTRL_AT_29_25_POS= {g_115_at_2925},{g_1159_at_2925} LIN_FAILS= {lin_bad_fails} C15_FAIL= {c15_bad_fail}")
    print(f"PY_VERIFY_STATUS=PASS pos={pos_checks}_{pos_checks} neg={neg_checks}_{neg_checks} checks={examined}_{examined}")


if __name__ == "__main__":
    main()
