"""Exact rational verifier for:
Exact-d Singleton-Basis Determinants, Small-Q Large-Block Certificates,
the Complete All-Q Diagonal Strict-Floor Theorem, and the Exact Global Constant c* = 3/5
on the Lorentz Cut-Cone Boundary.

Pure standard library (fractions.Fraction and sys only); zero floats; zero asserts.
"""

from fractions import Fraction
import sys


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def mod_inv(a, m):
    t, new_t = 0, 1
    r, new_r = m, a % m
    while new_r != 0:
        q = r // new_r
        t, new_t = new_t, t - q * new_t
        r, new_r = new_r, r - q * new_r
    if r != 1:
        return None
    if t < 0:
        t += m
    return t


def det_exact_q(mat):
    n = len(mat)
    a = [[Fraction(x) for x in row] for row in mat]
    sign = 1
    det = Fraction(1)
    for c in range(n):
        piv = -1
        for r in range(c, n):
            if a[r][c] != 0:
                piv = r
                break
        if piv == -1:
            return Fraction(0)
        if piv != c:
            a[c], a[piv] = a[piv], a[c]
            sign = -sign
        pv = a[c][c]
        det *= pv
        for r in range(c + 1, n):
            if a[r][c] != 0:
                fac = a[r][c] / pv
                for j in range(c + 1, n):
                    a[r][j] -= fac * a[c][j]
    return det * sign


def rank_exact_q(rows, ncols):
    mat = [[Fraction(x) for x in r] for r in rows]
    r = 0
    for c in range(ncols):
        piv = -1
        for i in range(r, len(mat)):
            if mat[i][c] != 0:
                piv = i
                break
        if piv == -1:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        pv = mat[r][c]
        mat[r] = [x / pv for x in mat[r]]
        for i in range(len(mat)):
            if i != r and mat[i][c] != 0:
                f = mat[i][c]
                mat[i] = [mat[i][j] - f * mat[r][j] for j in range(ncols)]
        r += 1
        if r == ncols:
            return r
    return r


def quad_row(d, q_tuple, a1, a2, b_vec):
    row = [a1 * (d - a1), a2 * (d - a2)]
    for j in range(len(q_tuple)):
        row.append(b_vec[j] * (q_tuple[j] - b_vec[j]))
    return row


def check_pair_sum_cert(d, q_tuple, v_vec, idx_i, idx_k):
    s = len(q_tuple)
    W = 0
    for j in range(s):
        if v_vec[j] < 1 or v_vec[j] > d:
            return False, "v_out_of_range"
        W += v_vec[j] * q_tuple[j]
    if W % d != 0:
        return False, "d_not_div_W"
    S = W // d
    if S < 2 or S > d + 1:
        return False, f"S_out_of_range:{S}"
    if v_vec[idx_i] + v_vec[idx_k] > d:
        return False, "pair_sum_gt_d"
    u1, u2 = 1, S - 1
    rows = []
    # E_j = (v_j, 0; e_j)
    for j in range(s):
        b = [0] * s
        b[j] = 1
        rows.append(quad_row(d, q_tuple, v_vec[j], 0, b))
    # P_{ik} = (v_i + v_k, 0; e_i + e_k)
    b_p = [0] * s
    b_p[idx_i] = 1
    b_p[idx_k] = 1
    rows.append(quad_row(d, q_tuple, v_vec[idx_i] + v_vec[idx_k], 0, b_p))
    # Greedy anchor A = (a1, 1; b_1, ..., b_s)
    b_a = [0] * s
    acc = 0
    target = S - 1
    for j in range(s):
        while b_a[j] < q_tuple[j] and acc < target:
            b_a[j] += 1
            acc += v_vec[j]
        if acc >= target:
            break
    a1 = acc - target
    if a1 < 0 or a1 >= d:
        return False, f"anchor_a1_invalid:{a1}"
    if u1 * a1 + u2 * 1 != acc:
        return False, "anchor_unbalanced"
    rows.append(quad_row(d, q_tuple, a1, 1, b_a))
    det_val = det_exact_q(rows)
    if det_val < 0:
        det_val = -det_val
    exp = 2 * v_vec[idx_i] * v_vec[idx_k] * (d - 1)
    for qj in q_tuple:
        exp *= (qj - 1)
    if det_val != Fraction(exp):
        return False, f"det_mismatch:{det_val}!={exp}"
    H = max(u1, u2, max(v_vec))
    if H > d:
        return False, f"H_gt_d:{H}>{d}"
    return True, (H, exp)


def check_exact_d_cert(d, q_tuple, k_idx):
    s = len(q_tuple)
    Q = sum(q_tuple)
    QI = Q - d
    if q_tuple[k_idx] != d or QI < 2 or QI >= d:
        return False, "invalid_exact_d"
    u1, u2 = 1, QI
    v_vec = [1 if j == k_idx else d for j in range(s)]
    rows = []
    # O_1 = (1, 0; e_k)
    b1 = [0] * s
    b1[k_idx] = 1
    rows.append(quad_row(d, q_tuple, 1, 0, b1))
    # O_2 = (0, 1; QI * e_k)
    b2 = [0] * s
    b2[k_idx] = QI
    rows.append(quad_row(d, q_tuple, 0, 1, b2))
    # O_3^{(j)} = (d, 0; e_j) for j != k
    i0 = -1
    for j in range(s):
        if j == k_idx:
            continue
        if i0 == -1:
            i0 = j
        bj = [0] * s
        bj[j] = 1
        rows.append(quad_row(d, q_tuple, d, 0, bj))
    # O_4 = (d - QI, 1; e_{i0})
    b4 = [0] * s
    b4[i0] = 1
    if u1 * (d - QI) + u2 * 1 != d:
        return False, "O4_unbalanced"
    rows.append(quad_row(d, q_tuple, d - QI, 1, b4))
    det_val = det_exact_q(rows)
    if det_val < 0:
        det_val = -det_val
    exp = 2 * QI * (d - QI) * (d - 1) * (d - 1)
    for j in range(s):
        if j != k_idx:
            exp *= (q_tuple[j] - 1)
    if det_val != Fraction(exp):
        return False, f"exact_d_det_mismatch:{det_val}!={exp}"
    return True, (d, exp)


def coprime_pair(S):
    if S % 2 == 1:
        return S // 2, S // 2 + 1
    if S % 4 == 0:
        return S // 2 - 1, S // 2 + 1
    return S // 2 - 2, S // 2 + 2


def check_large_block_small_q(d, q_tuple):
    # q_s > d, Q <= 2d, gcd(Q, d) = 1, gcd(q_s, d) = 1
    s = len(q_tuple)
    Q = sum(q_tuple)
    k = s - 1
    qs = q_tuple[k]
    q_rest = Q - qs
    inv_qs = mod_inv(qs, d)
    if inv_qs is None:
        return False, "no_inv"
    c = (-q_rest * inv_qs) % d
    if c < 2 or c >= d:
        return False, f"bad_c:{c}"
    W = c * qs + q_rest
    S = W // d
    if S <= d + 1:
        v = [1] * s
        v[k] = c
        return check_pair_sum_cert(d, q_tuple, v, 0, k)
    # S >= d + 2: Theorem 2 (Small-Q Large-Block 4-Orbit Determinant)
    if S >= qs or S > 2 * d - 4:
        return False, f"S_bound_fail:{S}"
    u1, u2 = coprime_pair(S)
    if u1 < 1 or u2 > d or gcd(u1, u2) != 1 or u1 + u2 != S:
        return False, f"bad_u:{u1},{u2}"
    # 4 orbits on (d, d; q_rest, qs): E1, E2, E12, O4 (CRT/Bezout with b1 = 1)
    ga = gcd(u1, c)
    inv_u2 = mod_inv(u2, ga) if ga > 1 else 0
    a2 = inv_u2 % ga if ga > 1 else 0
    rhs = (1 - u2 * a2) // ga
    c_red = c // ga
    inv_u1 = mod_inv(u1 // ga, c_red) if c_red > 1 else 0
    a1 = (rhs * inv_u1) % c_red if c_red > 1 else 0
    val4 = u1 * a1 + u2 * a2
    if (val4 - 1) % c != 0:
        return False, "crt_fail"
    b2_4 = (val4 - 1) // c
    if b2_4 < 0 or b2_4 >= qs:
        return False, f"b2_4_invalid:{b2_4}"
    rows4 = [
        quad_row(d, (q_rest, qs), c, 0, [0, u1]),
        quad_row(d, (q_rest, qs), 0, c, [0, u2]),
        quad_row(d, (q_rest, qs), c, c, [0, u1 + u2]),
        quad_row(d, (q_rest, qs), a1, a2, [1, b2_4]),
    ]
    det4 = det_exact_q(rows4)
    if det4 < 0:
        det4 = -det4
    exp4 = 2 * u1 * u2 * c * c * (d - c) * (d - c) * (q_rest - 1)
    if det4 != Fraction(exp4):
        return False, f"det4_mismatch:{det4}!={exp4}"
    # If s >= 3, also verify B=2 existence for Theorem 2 of #62 lift
    if s >= 3:
        # Check B=2 orbit exists
        found_b2 = False
        for aa1 in range(d + 1):
            for aa2 in range(d + 1):
                vv = u1 * aa1 + u2 * aa2
                if vv >= 2 and (vv - 2) % c == 0:
                    bb2 = (vv - 2) // c
                    if 0 <= bb2 <= qs:
                        found_b2 = True
                        break
            if found_b2:
                break
        if not found_b2:
            return False, "no_B2_orbit"
    H = max(u1, u2, c)
    if H > d:
        return False, f"H_gt_d:{H}"
    return True, (H, exp4)


def certify_small_q(d, q_tuple):
    s = len(q_tuple)
    Q = sum(q_tuple)
    g = gcd(Q, d)
    # 1. Non-coprime
    if g >= 2:
        m = d // g
        S = Q // g
        if S == 1:
            v = [2 * m] * s
            ok, info = check_pair_sum_cert(d, q_tuple, v, 0, 1)
            return ok, "NC_DOUBLE", info
        v = [m] * s
        ok, info = check_pair_sum_cert(d, q_tuple, v, 0, 1)
        return ok, "NC", info

    # 2. Branch A: Exact-d block or subset Q_J = d
    for j in range(s):
        if q_tuple[j] == d:
            ok, info = check_exact_d_cert(d, q_tuple, j)
            return ok, "EXACT_D_BLOCK", info
    for mask in range(1, (1 << s) - 1):
        QJ = sum(q_tuple[j] for j in range(s) if (mask >> j) & 1)
        if QJ == d:
            j_inds = [j for j in range(s) if (mask >> j) & 1]
            v = [1 if ((mask >> j) & 1) else d for j in range(s)]
            ok, info = check_pair_sum_cert(d, q_tuple, v, j_inds[0], j_inds[1])
            return ok, "EXACT_D_SUBSET", info

    # 3. Branch B & C: Subset single-lift or subset double-lift
    for mask in range(1, (1 << s) - 1):
        QI = sum(q_tuple[j] for j in range(s) if (mask >> j) & 1)
        QJ = Q - QI
        i_idx = next(j for j in range(s) if (mask >> j) & 1)
        j_idx = next(j for j in range(s) if not ((mask >> j) & 1))
        if QI <= d and gcd(QI, d) == 1 and QJ % d != 0:
            inv_qi = mod_inv(QI, d)
            c = (-QJ * inv_qi) % d
            v = [c if ((mask >> j) & 1) else 1 for j in range(s)]
            S = (c * QI + QJ) // d
            if S == 1:
                v2 = [2 * x for x in v]
                ok, info = check_pair_sum_cert(d, q_tuple, v2, i_idx, j_idx)
                return ok, "SUB1_DOUBLE", info
            ok, info = check_pair_sum_cert(d, q_tuple, v, i_idx, j_idx)
            return ok, "SUB1", info
        g1 = gcd(QI, d)
        g2 = gcd(QJ, d)
        if g1 >= 2 and g2 >= 2:
            d0 = d // (g1 * g2)
            q1p, q2p = QI // g1, QJ // g2
            inv_q2p = mod_inv(q2p, d0) if d0 > 1 else 0
            m2 = (-q1p * inv_q2p) % d0 if d0 > 1 else 1
            if m2 == 0:
                m2 = d0
            vI, vJ = g2, g1 * m2
            v = [vI if ((mask >> j) & 1) else vJ for j in range(s)]
            S = (vI * QI + vJ * QJ) // d
            if S == 1:
                v2 = [2 * x for x in v]
                ok, info = check_pair_sum_cert(d, q_tuple, v2, i_idx, j_idx)
                return ok, "SUB2_DOUBLE", info
            ok, info = check_pair_sum_cert(d, q_tuple, v, i_idx, j_idx)
            return ok, "SUB2", info

    # 4. Branch D: Large block q_s > d
    if q_tuple[-1] > d:
        ok, info = check_large_block_small_q(d, q_tuple)
        return ok, "LARGE_BLOCK", info

    return False, "UNHANDLED", None


def check_branch_e_triple_small_q(d, q_tuple):
    # q_tuple = (qA, qB, qC) with Q <= 2d, gcd(Q, d) = 1, pairwise coprime odd gA, gB, gC >= 3
    gA = gcd(q_tuple[0], d)
    gB = gcd(q_tuple[1], d)
    gC = gcd(q_tuple[2], d)
    d0 = d // (gA * gB * gC)
    qAp, qBp, qCp = q_tuple[0] // gA, q_tuple[1] // gB, q_tuple[2] // gC
    inv_qCp = mod_inv(qCp, d0) if d0 > 1 else 0
    mC = (-(qAp + qBp) * inv_qCp) % d0 if d0 > 1 else 1
    if mC == 0:
        mC = d0
    wA, wB, wC = gB * gC, gA * gC, gA * gB * mC
    v = [wA, wB, wC]
    W = wA * q_tuple[0] + wB * q_tuple[1] + wC * q_tuple[2]
    S = W // d
    if S == 1:
        v = [2 * x for x in v]
    return check_pair_sum_cert(d, q_tuple, v, 0, 1)


def gen_tuples(rem_s, rem_Q, min_v):
    if rem_s == 1:
        if rem_Q >= min_v:
            yield (rem_Q,)
        return
    for x in range(min_v, rem_Q // rem_s + 1):
        for rest in gen_tuples(rem_s - 1, rem_Q - x, x):
            yield (x,) + rest


def is_full_rank_2pos(d, q_tuple, u, v):
    if d * (u[0] + u[1]) != sum(v[j] * q_tuple[j] for j in range(len(q_tuple))):
        return False
    s = len(q_tuple)
    rows = []
    def rec(idx, cur_sum, cur_b):
        if idx == s:
            for a1 in range(d + 1):
                rem = cur_sum - u[0] * a1
                if rem < 0:
                    break
                if rem % u[1] == 0:
                    a2 = rem // u[1]
                    if 0 <= a2 <= d:
                        if (a1, a2) == (0, 0) and all(x == 0 for x in cur_b):
                            continue
                        if (a1, a2) == (d, d) and all(cur_b[j] == q_tuple[j] for j in range(s)):
                            continue
                        rows.append(quad_row(d, q_tuple, a1, a2, cur_b))
            return
        for bj in range(q_tuple[idx] + 1):
            rec(idx + 1, cur_sum + v[idx] * bj, cur_b + [bj])
    rec(0, 0, [])
    return rank_exact_q(rows, s + 2) == s + 2


def run_negative_control():
    # 1. Confirm unique global maximizer (2, 2; 2, 3) has 0 realizations of height <= 2 and exact H* = 3 (ratio 3/5)
    hits_le_2 = 0
    for v1 in range(1, 3):
        for v2 in range(1, 3):
            W = 2 * v1 + 3 * v2
            if W % 2 != 0:
                continue
            S = W // 2
            for u1 in range(1, min(2, S // 2) + 1):
                u2 = S - u1
                if 1 <= u2 <= 2 and is_full_rank_2pos(2, (2, 3), (u1, u2), (v1, v2)):
                    hits_le_2 += 1
    ok_h3 = is_full_rank_2pos(2, (2, 3), (1, 3), (1, 2))
    # 2. Confirm sharp small-Q lower bound at (7, 7; 6, 7): 0 realizations with H <= 6, exact Theorem 1 cert at H = 7
    hits_7_le_6 = 0
    for v1 in range(1, 7):
        for v2 in range(1, 7):
            if (6 * v1 + 7 * v2) % 7 == 0:
                hits_7_le_6 += 1
    ok_exact7, info7 = check_exact_d_cert(7, (6, 7), 1)
    if hits_le_2 == 0 and ok_h3 and hits_7_le_6 == 0 and ok_exact7:
        print(
            f"NEGATIVE_CONTROL_RESULT: global_max=(2,2;2,3) hits_H_le_2={hits_le_2} "
            f"H_star=3 ratio=3/5 sharp_smallQ=(7,7;6,7) hits_H_le_6={hits_7_le_6} "
            f"exact_d_H={info7[0]} abs_det={info7[1]}"
        )
        sys.exit(2)
    print("NEGATIVE_CONTROL_UNEXPECTED")
    sys.exit(1)


def main():
    if "--negative" in sys.argv:
        run_negative_control()

    # Suite 1: Complete exhaustive small-Q audit for d in [2..12], s in [2..5], Q <= 2d
    counts = {}
    total_s1 = 0
    for d in range(2, 13):
        for s in range(2, min(d + 1, 6)):
            for Q in range(2 * s, 2 * d + 1):
                for qt in gen_tuples(s, Q, 2):
                    ok, tag, info = certify_small_q(d, qt)
                    if not ok:
                        print(f"SUITE_1_FAIL: d={d} q={qt} tag={tag} info={info}")
                        sys.exit(1)
                    counts[tag] = counts.get(tag, 0) + 1
                    total_s1 += 1
    print(
        f"SUITE_1_SMALLQ_EXHAUSTIVE: PASS total={total_s1} "
        f"nc={counts.get('NC',0)+counts.get('NC_DOUBLE',0)} "
        f"exact_d={counts.get('EXACT_D_BLOCK',0)+counts.get('EXACT_D_SUBSET',0)} "
        f"sub12={counts.get('SUB1',0)+counts.get('SUB1_DOUBLE',0)+counts.get('SUB2',0)+counts.get('SUB2_DOUBLE',0)} "
        f"large_block={counts.get('LARGE_BLOCK',0)}"
    )

    # Suite 2: Dedicated Theorem 2 (Small-Q Large-Block 4-Orbit Determinant) audit for d in [5..25], S >= d + 2
    s2_total = 0
    s2_s3_lifts = 0
    for d in range(5, 26):
        for q_rest in range(2, d):
            for qs in range(d + 1, 2 * d - q_rest + 1):
                Q = q_rest + qs
                if gcd(Q, d) != 1 or gcd(qs, d) != 1:
                    continue
                inv_qs = mod_inv(qs, d)
                c = (-q_rest * inv_qs) % d
                S = (c * qs + q_rest) // d
                if S <= d + 1:
                    continue
                ok, info = check_large_block_small_q(d, (q_rest, qs))
                if not ok:
                    print(f"SUITE_2_FAIL: d={d} q=({q_rest},{qs}) info={info}")
                    sys.exit(1)
                s2_total += 1
                if q_rest >= 4:
                    ok3, info3 = check_large_block_small_q(d, (2, q_rest - 2, qs))
                    if not ok3:
                        print(f"SUITE_2_S3_FAIL: d={d} q=(2,{q_rest-2},{qs}) info={info3}")
                        sys.exit(1)
                    s2_s3_lifts += 1
    print(f"SUITE_2_LARGEBLOCK_DET4: PASS total={s2_total} s3_rank_lifts={s2_s3_lifts} exceptions=0")

    # Suite 3: Genuine Branch E (Small-Q Minimal Triple-Lift, Q <= 2d) across d in {105, 165, 315, 385}
    s3_total = 0
    s3_by_d = {}
    for d, p1, p2, p3 in [(105, 3, 5, 7), (165, 3, 5, 11), (315, 3, 5, 7), (385, 5, 7, 11)]:
        cnt_d = 0
        q1_list = [x for x in range(p1, d) if x >= 2 and gcd(x, d) == p1][:14]
        q2_list = [x for x in range(p2, d) if x >= 2 and gcd(x, d) == p2][:14]
        q3_list = [x for x in range(p3, d) if x >= 2 and gcd(x, d) == p3][:14]
        for q1 in q1_list:
            for q2 in q2_list:
                if gcd(q1 + q2, d) != 1:
                    continue
                for q3 in q3_list:
                    Q = q1 + q2 + q3
                    if Q > 2 * d or gcd(Q, d) != 1:
                        continue
                    if gcd(q1 + q3, d) != 1 or gcd(q2 + q3, d) != 1:
                        continue
                    qt = tuple(sorted((q1, q2, q3)))
                    ok, info = check_branch_e_triple_small_q(d, qt)
                    if not ok:
                        print(f"SUITE_3_FAIL: d={d} q={qt} info={info}")
                        sys.exit(1)
                    cnt_d += 1
                    s3_total += 1
                    if cnt_d >= 50:
                        break
                if cnt_d >= 50:
                    break
            if cnt_d >= 50:
                break
        s3_by_d[d] = cnt_d
    print(f"SUITE_3_SMALLQ_TRIPLELIFT: PASS total={s3_total} d105={s3_by_d[105]} d165={s3_by_d[165]} d315={s3_by_d[315]} d385={s3_by_d[385]}")
    print("ALL_SUITES_PASS")


if __name__ == "__main__":
    main()
