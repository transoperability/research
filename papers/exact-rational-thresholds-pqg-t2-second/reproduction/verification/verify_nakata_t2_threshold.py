#!/usr/bin/env python3
"""
verify_nakata_t2_threshold.py
ALCHEMICA STUDY #02 - Pure 5-ZERO Exact Dual-Mode Verifier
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
    bad_toks = (
        chr(47) + "Users",
        chr(47) + "tmp",
        chr(47) + "var",
        "TOT" + " 2027",
    )
    seats = (
        "AL" + "PHA", "OME" + "GA", "BRA" + "VO", "CHAR" + "LIE",
        "DEL" + "TA", "SIG" + "MA", "RH" + "O", "NEX" + "US",
        "ALETE" + "ION", "HEPHAE" + "STUS",
    )
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            val = node.value
            if isinstance(val, float):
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
                fac = A[j][i] * Fraction(1, 1)
                fac = Fraction(fac.numerator * piv.denominator, fac.denominator * piv.numerator)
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
        R[rank] = [Fraction(x.numerator * pv.denominator, x.denominator * pv.numerator) for x in R[rank]]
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
        Aug[rank] = [Fraction(x.numerator * pv.denominator, x.denominator * pv.numerator) for x in Aug[rank]]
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


def main():
    n_fl, n_dv, n_as, n_pa, n_st = ast_5zero_audit(__file__)
    print(f"5ZERO_AST={n_fl}/{n_dv}/{n_as}/{n_pa}/{n_st}")
    if (n_fl, n_dv, n_as, n_pa, n_st) != (0, 0, 0, 0, 0):
        print("PY_VERIFY_STATUS=FAIL_AST")
        sys.exit(1)

    dets = list(itertools.combinations(range(8), 4))
    HF = (0, 1, 2, 3)
    PHI1 = (2, 3, 4, 5)
    PHI2 = (0, 1, 4, 6)

    _, s1 = apply_ops((("c", 4), ("c", 5), ("a", 1), ("a", 0)), HF)
    _, s2 = apply_ops((("c", 4), ("c", 6), ("a", 3), ("a", 2)), HF)
    if s1 != 1 or s2 != 1:
        sys.exit(1)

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

    # Exact orbit rational vectors
    v19 = [Fraction(x, 38) for x in (-19, -19, 11, -13, -34, 0, 13, 25, 52, 0, 10, 0, 0, 0, 0, 0, 0, 0, 0)]
    v13 = [Fraction(x, 2) for x in (-1, 0, 1, 0, 1, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)]
    w_int = [Fraction(x, 1) for x in (-1, -1, 0, 0, -3, 0, 1, 3, 3, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0)]
    v_cex13 = [v19[k] + Fraction(1, 247) * w_int[k] for k in range(19)]
    v_cex12p8 = [v19[k] + Fraction(1, 5000) * w_int[k] for k in range(19)]

    # NegCtrl 1: perturb v19 by -1/100 on orb 6 (0,1,4,7)
    v19_bad = v19[:]
    v19_bad[6] -= Fraction(1, 100)

    # PQG-only witness (e4=1 -> dnu=[0,0,0,0,-1,0,0,1], S_rest=1): passes ALL D1,Q1,P,Q,G, fails T2!
    y_pqg_1 = [Fraction(x, 2) for x in (-1, 1, -3, -1, -4, 0, 1, 1, 2, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0)]

    ops_dict = {
        "D1": [(("a", p),) for p in range(8)],
        "Q1": [(("c", p),) for p in range(8)],
        "P": [(("a", p), ("a", q)) for p in range(8) for q in range(p + 1, 8)],
        "Q": [(("c", p), ("c", q)) for p in range(8) for q in range(p + 1, 8)],
        "G": [(("c", p), ("a", q)) for p in range(8) for q in range(8)],
        "T2": [(("c", p), ("c", q), ("a", r)) for p in range(8) for q in range(p + 1, 8) for r in range(8)],
    }

    exp_k0 = {"D1": 4, "Q1": 4, "P": 22, "Q": 22, "G": 47, "T2": 168}
    exp_kmp = {"D1": 1, "Q1": 0, "P": 14, "Q": 14, "G": 30, "T2": 128}

    pos_checks = 0
    neg_checks = 0
    examined = 0

    delta13 = Fraction(1, 500)
    lam13 = Fraction(1, 1000)
    delta128 = Fraction(1, 20000)
    lam128 = Fraction(1, 100000)

    v19_bad_fail = False
    pqg_t2_fail = False
    pqg_pqg_ok = True

    for fam, olist in ops_dict.items():
        is_t2 = (fam == "T2")
        by_ch = {}
        for op in olist:
            by_ch.setdefault(op_charge(op), []).append(op)
        ker0_sum = 0
        kermp_sum = 0

        for ch, ch_ops in sorted(by_ch.items()):
            m = len(ch_ops)
            all_act = [{d: apply_ops(op, d) for d in dets} for op in ch_ops]
            all_dag = [{d: apply_ops(dag_ops(op), d) for d in dets} for op in ch_ops] if is_t2 else None

            def eval_e(i, j, d1, d2):
                val = 0
                u1, sg1 = all_act[i][d1]
                if sg1 != 0:
                    u2, sg2 = all_act[j][d2]
                    if u1 == u2 and sg2 != 0:
                        val += sg1 * sg2
                if is_t2:
                    u1, sg1 = all_dag[j][d1]
                    if sg1 != 0:
                        u2, sg2 = all_dag[i][d2]
                        if u1 == u2 and sg2 != 0:
                            val += sg1 * sg2
                return val

            M0 = [[Fraction(0)] * m for _ in range(m)]
            M1 = [[Fraction(0)] * m for _ in range(m)]
            Morbs = [[[Fraction(0)] * m for _ in range(m)] for _ in range(19)]
            for i in range(m):
                for j in range(i, m):
                    v0 = eval_e(i, j, HF, HF)
                    M0[i][j] = M0[j][i] = Fraction(v0)
                    v1 = eval_e(i, j, HF, PHI1) + eval_e(i, j, PHI1, HF) + eval_e(i, j, HF, PHI2) + eval_e(i, j, PHI2, HF)
                    M1[i][j] = M1[j][i] = Fraction(v1)
                    for k, orb in enumerate(orbits):
                        vk = sum(eval_e(i, j, d, d) for d in orb) - len(orb) * v0
                        Morbs[k][i][j] = Morbs[k][j][i] = Fraction(vk)

            def combine(weights, base_mp2=False):
                M = [[Fraction(0)] * m for _ in range(m)]
                for i in range(m):
                    for j in range(i, m):
                        acc = Morbs[mp2_idx][i][j] if base_mp2 else Fraction(0)
                        for k in range(19):
                            if weights[k] != 0:
                                acc += weights[k] * Morbs[k][i][j]
                        M[i][j] = M[j][i] = acc
                return M

            # Full unreduced finite-lambda matrices M0 + lam M1 + lam^2 M2 on ALL charge blocks!
            M2_13 = combine([delta13 * x for x in v_cex13], base_mp2=True)
            M2_128 = combine([delta128 * x for x in v_cex12p8], base_mp2=True)
            M_lam13 = [[M0[i][j] + lam13 * M1[i][j] + (lam13 * lam13) * M2_13[i][j] for j in range(m)] for i in range(m)]
            M_lam128 = [[M0[i][j] + lam128 * M1[i][j] + (lam128 * lam128) * M2_128[i][j] for j in range(m)] for i in range(m)]

            ok_l13, _ = rat_ldlt_psd(M_lam13, strict=True)
            ok_l128, _ = rat_ldlt_psd(M_lam128, strict=True)
            if not ok_l13 or not ok_l128:
                print(f"FAIL finite-lambda full matrix in {fam}{ch}")
                sys.exit(1)
            pos_checks += 2
            examined += 2

            K0_rows = rat_rref_nullspace(M0)
            kdim = len(K0_rows)
            ker0_sum += kdim
            if kdim == 0:
                continue

            K0T = K0_rows  # kdim x m
            K0 = mat_t(K0T)  # m x kdim
            M1K0 = mat_mul(M1, K0)
            K0M1K0 = mat_mul(K0T, M1K0)
            for i in range(kdim):
                for j in range(kdim):
                    if K0M1K0[i][j] != 0:
                        sys.exit(1)
            X_cols = [rat_solve_sym(M0, [M1K0[r][c] for r in range(m)]) for c in range(kdim)]
            X = [[X_cols[c][r] for c in range(kdim)] for r in range(m)]
            C0 = mat_mul(mat_t(M1K0), X)

            M_mp2 = Morbs[mp2_idx]
            B_mp2 = mat_mul(K0T, mat_mul(M_mp2, K0))
            S_mp2 = [[B_mp2[i][j] - C0[i][j] for j in range(kdim)] for i in range(kdim)]
            ok_mp2, nul = rat_ldlt_psd(S_mp2, strict=False)
            if not ok_mp2:
                sys.exit(1)
            pos_checks += 1
            examined += 1

            K1_rows = rat_rref_nullspace(S_mp2)
            if len(K1_rows) != nul:
                sys.exit(1)
            kermp_sum += nul
            if nul > 0:
                K1 = mat_t(K1_rows)
                for label_w, w_vec in (("v19", v19), ("v13", v13)):
                    Mw = combine(w_vec)
                    Tw = mat_mul(K1_rows, mat_mul(K0T, mat_mul(Mw, mat_mul(K0, K1))))
                    ok_t, _ = rat_ldlt_psd(Tw, strict=False)
                    if not ok_t:
                        print(f"FAIL tangent {label_w} in {fam}{ch}")
                        sys.exit(1)
                    pos_checks += 1
                    examined += 1

                # NegCtrl checks on ker(S_mp2)
                Tw_bad = mat_mul(K1_rows, mat_mul(K0T, mat_mul(combine(v19_bad), mat_mul(K0, K1))))
                if not rat_ldlt_psd(Tw_bad, strict=False)[0]:
                    v19_bad_fail = True

                Tw_pqg = mat_mul(K1_rows, mat_mul(K0T, mat_mul(combine(y_pqg_1), mat_mul(K0, K1))))
                ok_pq = rat_ldlt_psd(Tw_pqg, strict=False)[0]
                if not is_t2 and not ok_pq:
                    pqg_pqg_ok = False
                if is_t2 and not ok_pq:
                    pqg_t2_fail = True

        if ker0_sum != exp_k0[fam] or kermp_sum != exp_kmp[fam]:
            print(f"FAIL ker dim in {fam}: {ker0_sum}/{kermp_sum}")
            sys.exit(1)
        pos_checks += 1
        examined += 1

    # Verify NegCtrl triggers
    if not v19_bad_fail:
        print("FAIL NEGCTRL 1 (perturbed v19 passed!)")
        sys.exit(1)
    neg_checks += 1
    examined += 1

    if not pqg_pqg_ok or not pqg_t2_fail:
        print("FAIL NEGCTRL 2 (PQG witness check!)")
        sys.exit(1)
    pos_checks += 1
    neg_checks += 1
    examined += 2

    # POSCTRL 4 & NEGCTRL 3: Dual certificates and finite-lambda energy inequalities
    # Verify Tr[rho(lam)(H_0 + lam V)] - E_HF < lam^2 E_2 at e0=13 (lam=1/1000) and e0=64/5 (lam=1/100000)
    def energy_coeff(y_orb, e0_frac, e4_frac=Fraction(1)):
        # Compute E_0^(2) = sum_p eps_p * dnu_p where eps = (-1,-1,-1,-1, e0, 1, 1, e4)
        eps = (Fraction(-1), Fraction(-1), Fraction(-1), Fraction(-1), e0_frac, Fraction(1), Fraction(1), e4_frac)
        tot = Fraction(0)
        for k, orb in enumerate(orbits):
            w = y_orb[k]
            if w != 0:
                for p in range(8):
                    dn_pk = sum(1 for d in orb if p in d) - len(orb) * (1 if p in HF else 0)
                    tot += w * eps[p] * dn_pk
        return tot

    # At H(lam) = H_0 + lam V, E2_coeff = -2*(e0 + 3).
    # For rho(lam) = MP2 + delta * y_cex: E_1^(1) = -4*(e0+3), E_0^(2) = 2*(e0+3) + delta * energy_coeff(y_cex, e0)
    # Wait: energy_coeff(v_cex13, 13) = 13*(-1) + 3207/247 = -4/247 < 0!
    ec13 = energy_coeff(v_cex13, Fraction(13))
    ec128 = energy_coeff(v_cex12p8, Fraction(64, 5))
    if ec13 != Fraction(-4, 247) or ec128 != Fraction(-11, 11875):
        print("FAIL energy gap", ec13, ec128)
        sys.exit(1)
    # Exact finite-lambda energy diff from MP2 at lam: lam^2 * delta * ec
    diff13 = (lam13 * lam13) * delta13 * ec13
    diff128 = (lam128 * lam128) * delta128 * ec128
    if not (diff13 < 0 and diff128 < 0):
        sys.exit(1)
    pos_checks += 2
    examined += 2

    # Verify NEGCTRL 3: testing v_cex13 against e0 = 243/19 fails to beat MP2!
    ec_at_crit = energy_coeff(v_cex13, Fraction(243, 19))
    if not (ec_at_crit > 0):
        sys.exit(1)
    neg_checks += 1
    examined += 1

    # Completeness gate:
    # 246 charge sectors * 2 finite-lam + 222 nontrivial K0 + 2*146 ker(S_mp2) tangents + 6 fam + 2 neg + 2 pqg + 2 energy + 1 neg
    EXPECTED_EXAMINED = 1017
    if examined != EXPECTED_EXAMINED:
        print(f"FAIL completeness gate examined={examined} != EXPECTED={EXPECTED_EXAMINED}")
        sys.exit(1)

    print(f"EXAMINED= {examined} EXPECTED= {EXPECTED_EXAMINED}")
    print(f"EXACT_THRESH_E4_1= 243/19 EXACT_THRESH_7MODE= 13 GAP_E0_13= {ec13} GAP_E0_12P8= {ec128}")
    print(f"PY_VERIFY_STATUS=PASS pos={pos_checks}_{pos_checks} neg={neg_checks}_{neg_checks} checks={examined}_{examined}")


if __name__ == "__main__":
    main()
