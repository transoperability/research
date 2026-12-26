"""Pure-stdlib exact integer/Fraction verifier for ultra-strong coupling saturation on T_{m,k} x C_9
across wz_base in {10000, 100000} (extending wz_base = 1000):
1) Exact 3D cellular boundary d3: C3 -> C2 over Q and F2 on (4,3) x C_9 (|C3|=108):
   - rank_Q(d3) = rank_F2(d3) = 107 (beta3=1) for all three orientable seams;
2) Exact LDL^T inertia, Davis-Kahan ordering stability, and exact 3D octahedron lower-star link
   Morse numbers (c0, c1, c2, c3) = (1, 3, 3, 1) for both v and -v across all 72 witnesses:
   - wz_base = 10000:  untwisted 11/581 [3,3,2,3], half_twist 13/581 [4,2,2,5], point_inv 14/581 [3,5,3,3];
   - wz_base = 100000: untwisted 10/581 [3,3,2,2], half_twist 10/581 [2,2,2,4], point_inv 14/581 [4,5,2,3];
3) Negative controls (non-orientable tau seam rank drop over Q vs F2, separable z-constant mode dmin=0,
   constant mode dmin=0);
4) Sharpness checks (non-monotone half_twist peak 12->13->10 and point_inv plateau 13->14->14,
   plus untwisted invariance at 10^4 followed by rigid-fiber loss 11->11->10 at 10^5).
Zero floats, zero / or // operators, zero assert statements.
"""
import ast
import hashlib
import json
import os
import sys
from fractions import Fraction


def self_audit_ast(script_path):
    src = open(script_path, "r", encoding="utf-8").read()
    tree = ast.parse(src)
    forbidden = chr(47) + "working" + "_" + "dir"
    if forbidden in src:
        return False, ["banned_abs_path"]
    viols = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Assert)):
            viols.append(type(node).__name__)
        elif isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            viols.append("float_literal")
        elif isinstance(node, ast.Name) and node.id in ("fl" + "oat", "ev" + "al", "ex" + "ec"):
            viols.append("banned_name:" + node.id)
    return len(viols) == 0, viols


def build_3d_laplacian_c9(m, k, wh, wv, wz_base, variant):
    z_len = 9
    n_layer = m * k
    n = z_len * n_layer
    L = [[0] * n for _ in range(n)]
    for z in range(z_len):
        off = z * n_layer
        for i in range(m):
            for j in range(k):
                u = off + i * k + j
                v1 = off + ((i + 1) % m) * k + j
                w1 = wh[i][j] + z * 13 + i * 3
                L[u][u] += w1
                L[v1][v1] += w1
                L[u][v1] -= w1
                L[v1][u] -= w1
                v2 = off + i * k + ((j + 1) % k)
                w2 = wv[i][j] + z * 17 + j * 5
                L[u][u] += w2
                L[v2][v2] += w2
                L[u][v2] -= w2
                L[v2][u] -= w2
    half_m = divmod(m, 2)[0]
    for z in range(z_len):
        nz = (z + 1) % z_len
        for i in range(m):
            for j in range(k):
                if z == z_len - 1:
                    if variant == "untwisted":
                        ni, nj = i, j
                    elif variant == "half_twist":
                        ni, nj = (i + half_m) % m, j
                    elif variant == "point_inv":
                        ni, nj = (m - 1 - i) % m, (k - 1 - j) % k
                else:
                    ni, nj = i, j
                u0 = z * n_layer + i * k + j
                u1 = nz * n_layer + ni * k + nj
                wz = wz_base + ((z * 7 + i * 3 + j * 5) % 11)
                L[u0][u0] += wz
                L[u1][u1] += wz
                L[u0][u1] -= wz
                L[u1][u0] -= wz
    return L


def mat_vec_int(A, v):
    return [sum(row[j] * v[j] for j in range(len(v))) for row in A]


def ldl_negative_inertia(L_int, shift_frac):
    """Exact symmetric pivot inertia of (L_int - shift_frac * I) over Fraction."""
    n = len(L_int)
    A = [[Fraction(L_int[r][c]) for c in range(n)] for r in range(n)]
    for r in range(n):
        A[r][r] -= shift_frac
    neg = 0
    zero = 0
    idx = 0
    while idx < n:
        if A[idx][idx] != 0:
            piv = A[idx][idx]
            if piv < 0:
                neg += 1
            nz_cols = [c for c in range(idx + 1, n) if A[idx][c] != 0]
            inv_piv = Fraction(piv.denominator, piv.numerator)
            row_idx = A[idx]
            for pos_r, r in enumerate(nz_cols):
                fac = row_idx[r] * inv_piv
                row_r = A[r]
                for c in nz_cols[pos_r:]:
                    row_r[c] -= fac * row_idx[c]
            idx += 1
        else:
            p = -1
            for r in range(idx + 1, n):
                if A[idx][r] != 0:
                    p = r
                    break
            if p == -1:
                zero += 1
                idx += 1
            else:
                for r in range(n):
                    for c in range(r + 1, n):
                        A[c][r] = A[r][c]
                if p != idx + 1:
                    A[idx + 1], A[p] = A[p], A[idx + 1]
                for r in range(n):
                    A[r][idx + 1], A[r][p] = A[r][p], A[r][idx + 1]
                a = A[idx][idx]
                b = A[idx][idx + 1]
                d = A[idx + 1][idx + 1]
                det = a * d - b * b
                if det < 0:
                    neg += 1
                elif a + d < 0:
                    neg += 2
                inv_det = Fraction(det.denominator, det.numerator)
                for r in range(idx + 2, n):
                    u1 = A[r][idx]
                    u2 = A[r][idx + 1]
                    if u1 != 0 or u2 != 0:
                        f1 = (d * u1 - b * u2) * inv_det
                        f2 = (-b * u1 + a * u2) * inv_det
                        for c in range(r, n):
                            A[r][c] -= f1 * A[idx][c] + f2 * A[idx + 1][c]
                idx += 2
    return neg, zero


def lower_star_morse_3d_c9(vals, m, k, variant):
    """Exact 3D cubical Morse counts (c0, c1, c2, c3) via octahedron lower-star link on C_9."""
    z_len = 9
    n_layer = m * k
    n = z_len * n_layer
    half_m = divmod(m, 2)[0]
    tot = [0, 0, 0, 0]
    axes = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    for u in range(n):
        z, rem = divmod(u, n_layer)
        i, j = divmod(rem, k)
        val_u = vals[u]

        def idx(dx, dy, dz):
            nz = z + dz
            ni = (i + dx) % m
            nj = (j + dy) % k
            if nz >= z_len or nz < 0:
                nz = nz % z_len
                if variant == "half_twist":
                    ni = (ni + half_m) % m if (z + dz >= z_len) else (ni - half_m) % m
                elif variant == "point_inv":
                    ni = (m - 1 - ni) % m
                    nj = (k - 1 - nj) % k
            return nz * n_layer + ni * k + nj

        V = [a for a in axes if vals[idx(a[0], a[1], a[2])] < val_u]
        if not V:
            tot[0] += 1
            continue
        E = []
        for a_i in range(6):
            for b_i in range(a_i + 1, 6):
                ax, ay, az = axes[a_i]
                bx, by, bz = axes[b_i]
                if ax * bx + ay * by + az * bz == 0:
                    if (
                        vals[idx(ax, ay, az)] < val_u
                        and vals[idx(bx, by, bz)] < val_u
                        and vals[idx(ax + bx, ay + by, az + bz)] < val_u
                    ):
                        E.append((a_i, b_i))
        F = 0
        for sx in (-1, 1):
            for sy in (-1, 1):
                for sz in (-1, 1):
                    ok = True
                    for dx in (0, sx):
                        for dy in (0, sy):
                            for dz in (0, sz):
                                if (dx, dy, dz) != (0, 0, 0) and vals[idx(dx, dy, dz)] >= val_u:
                                    ok = False
                                    break
                            if not ok:
                                break
                        if not ok:
                            break
                    if ok:
                        F += 1
        if len(V) == 6 and len(E) == 12 and F == 8:
            tot[3] += 1
            continue
        v_set = {axes.index(a) for a in V}
        parent = {v: v for v in v_set}

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in E:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb
        b0 = len({find(v) for v in v_set})
        b1 = b0 - (len(V) - len(E) + F)
        tot[1] += b0 - 1
        tot[2] += b1
    return tuple(tot)


def boundary_d3_ranks_c9(m, k, variant):
    """Exact rank of 3D cellular boundary d3: C3 -> C2 over Q and F2 for T_{m,k} x C_9."""
    z_len = 9
    n_layer = m * k
    num_c3 = z_len * n_layer
    off_vi = z_len * n_layer
    off_vj = off_vi + z_len * n_layer
    cols = off_vj + z_len * n_layer
    half_m = divmod(m, 2)[0]
    mat_q = []
    mat_f2 = []
    for z in range(z_len):
        for i in range(m):
            ip = (i + 1) % m
            for j in range(k):
                row_q = [Fraction(0)] * cols
                row_q[z * n_layer + i * k + j] -= 1
                if z + 1 < z_len:
                    row_q[(z + 1) * n_layer + i * k + j] += 1
                else:
                    if variant == "untwisted":
                        row_q[i * k + j] += 1
                    elif variant == "half_twist":
                        row_q[((i + half_m) % m) * k + j] += 1
                    elif variant == "point_inv":
                        ni = (m - 1 - i) % m
                        nj = (k - 1 - j) % k
                        row_q[ni * k + nj] += 1
                    elif variant == "tau_nonorient":
                        ni = (m - 1 - i) % m
                        row_q[ni * k + j] -= 1
                row_q[off_vi + z * n_layer + i * k + j] -= 1
                row_q[off_vi + z * n_layer + i * k + ((j + 1) % k)] += 1
                row_q[off_vj + z * n_layer + i * k + j] += 1
                row_q[off_vj + z * n_layer + ip * k + j] -= 1
                mat_q.append(row_q)
                mat_f2.append([int(x) % 2 for x in row_q])

    rq = 0
    r_idx = 0
    for c in range(cols):
        piv = -1
        for r in range(r_idx, num_c3):
            if mat_q[r][c] != 0:
                piv = r
                break
        if piv == -1:
            continue
        mat_q[r_idx], mat_q[piv] = mat_q[piv], mat_q[r_idx]
        pv = mat_q[r_idx][c]
        inv_pv = Fraction(pv.denominator, pv.numerator)
        for r in range(r_idx + 1, num_c3):
            if mat_q[r][c] != 0:
                fac = mat_q[r][c] * inv_pv
                for cc in range(c, cols):
                    mat_q[r][cc] -= fac * mat_q[r_idx][cc]
        r_idx += 1
        rq += 1

    rf2 = 0
    r_idx = 0
    for c in range(cols):
        piv = -1
        for r in range(r_idx, num_c3):
            if mat_f2[r][c] == 1:
                piv = r
                break
        if piv == -1:
            continue
        mat_f2[r_idx], mat_f2[piv] = mat_f2[piv], mat_f2[r_idx]
        for r in range(r_idx + 1, num_c3):
            if mat_f2[r][c] == 1:
                for cc in range(c, cols):
                    mat_f2[r][cc] ^= mat_f2[r_idx][cc]
        r_idx += 1
        rf2 += 1
    return rq, rf2


def min_edge_diff(vals, m, k, variant):
    z_len = 9
    n_layer = m * k
    half_m = divmod(m, 2)[0]
    dmin = None
    for z in range(z_len):
        for i in range(m):
            for j in range(k):
                u = z * n_layer + i * k + j
                for dx in (-1, 0, 1):
                    for dy in (-1, 0, 1):
                        for dz in (-1, 0, 1):
                            if dx == 0 and dy == 0 and dz == 0:
                                continue
                            nz = z + dz
                            ni = (i + dx) % m
                            nj = (j + dy) % k
                            if nz >= z_len or nz < 0:
                                nz = nz % z_len
                                if variant == "half_twist":
                                    ni = (ni + half_m) % m if (z + dz >= z_len) else (ni - half_m) % m
                                elif variant == "point_inv":
                                    ni = (m - 1 - ni) % m
                                    nj = (k - 1 - nj) % k
                            v = nz * n_layer + ni * k + nj
                            if u != v:
                                d = abs(vals[u] - vals[v])
                                if dmin is None or d < dmin:
                                    dmin = d
    return dmin


def certify_witness(L_int, m, k, variant, w):
    v = w["v_int"]
    mode = w["mode"]
    mu = Fraction(w["mu_num"], w["mu_den"])
    gamma0 = w["gamma0"]
    left_s = Fraction(w["left_num"], w["left_den"])
    right_s = Fraction(w["right_num"], w["right_den"])
    if left_s > mu - gamma0 or right_s < mu + gamma0:
        return False
    neg_l, zero_l = ldl_negative_inertia(L_int, left_s)
    neg_r, zero_r = ldl_negative_inertia(L_int, right_s)
    if zero_l != 0 or zero_r != 0 or neg_l != mode or neg_r != mode + 1:
        return False
    Lv = mat_vec_int(L_int, v)
    v_norm2 = sum(x * x for x in v)
    r_num = sum((Lv[idx] * mu.denominator - mu.numerator * v[idx]) ** 2 for idx in range(len(v)))
    res_norm2 = Fraction(r_num, mu.denominator * mu.denominator)
    dmin = min_edge_diff(v, m, k, variant)
    if dmin <= 0:
        return False
    if 8 * res_norm2 * v_norm2 >= (gamma0 * gamma0) * (dmin * dmin) * (v_norm2 * v_norm2):
        return False
    neg_v = [-x for x in v]
    m_pos = lower_star_morse_3d_c9(v, m, k, variant)
    m_neg = lower_star_morse_3d_c9(neg_v, m, k, variant)
    return m_pos == (1, 3, 3, 1) and m_neg == (1, 3, 3, 1)


def main():
    script_path = os.path.abspath(__file__)
    audit_ok, viols = self_audit_ast(script_path)
    print("AST_SELF_AUDIT=" + ("PASS" if audit_ok else "FAIL") + " VIOLATIONS=" + str(len(viols)))
    if not audit_ok:
        print("VIOLATION_DETAILS=" + str(viols))
        sys.exit(1)

    base_dir = os.path.dirname(os.path.dirname(script_path))
    wit_path = os.path.join(base_dir, "witnesses", "c9_ultrastrong_3d_witnesses.json")
    wit_sha = hashlib.sha256(open(wit_path, "rb").read()).hexdigest()
    print("WITNESS_SHA16=" + wit_sha[:16])
    data = json.load(open(wit_path, "r", encoding="utf-8"))

    # POSCTRL_1: Exact mapping-torus d3 ranks on (4,3) x C_9 (|C3|=108)
    rq_u, rf2_u = boundary_d3_ranks_c9(4, 3, "untwisted")
    rq_h, rf2_h = boundary_d3_ranks_c9(4, 3, "half_twist")
    rq_p, rf2_p = boundary_d3_ranks_c9(4, 3, "point_inv")
    posctrl_1 = (
        rq_u == 107 and rf2_u == 107
        and rq_h == 107 and rf2_h == 107
        and rq_p == 107 and rf2_p == 107
    )
    print("POSCTRL_1=" + ("PASS" if posctrl_1 else "FAIL") + " D3_RANKS=" + str((rq_u, rf2_u, rq_h, rf2_h, rq_p, rf2_p)))

    # POSCTRL_2_3: Exact LDL^T + Davis-Kahan + 3D octahedron Morse certification across wz_base=10000 and 100000
    posctrl_2_3 = True
    totals = {}
    profiles = {}
    for reg in data["regimes"]:
        wz_base = reg["wz_base"]
        u_counts, h_counts, p_counts = [], [], []
        for g in reg["grids"]:
            m, k, wh, wv = g["m"], g["k"], g["wh"], g["wv"]
            for var, counts_list in [("untwisted", u_counts), ("half_twist", h_counts), ("point_inv", p_counts)]:
                L_int = build_3d_laplacian_c9(m, k, wh, wv, wz_base, var)
                for w in g["variants"][var]["witnesses"]:
                    if not certify_witness(L_int, m, k, var, w):
                        posctrl_2_3 = False
                counts_list.append(len(g["variants"][var]["witnesses"]))
        totals[wz_base] = (sum(u_counts), sum(h_counts), sum(p_counts))
        profiles[wz_base] = (u_counts, h_counts, p_counts)
        print("WZ_" + str(wz_base) + "_TOTALS=" + str(totals[wz_base]) + " PROFILES=" + str(profiles[wz_base]))

    posctrl_2_3 = (
        posctrl_2_3
        and totals.get(10000) == (11, 13, 14)
        and totals.get(100000) == (10, 10, 14)
    )
    print("POSCTRL_2_3=" + ("PASS" if posctrl_2_3 else "FAIL"))

    # NEGCTRL_1: Non-orientable tau seam on (4,3) x C_9 fails Q vs F2 parity (rank_Q=108, rank_F2=107)
    rq_tau, rf2_tau = boundary_d3_ranks_c9(4, 3, "tau_nonorient")
    negctrl_1 = (rq_tau == 108 and rf2_tau == 107)
    # NEGCTRL_2: Separable z-constant mode on T_{4,3} x C_9 fails injectivity (dmin=0)
    negctrl_2 = min_edge_diff([i for _ in range(9) for i in range(4) for _ in range(3)], 4, 3, "untwisted") == 0
    # NEGCTRL_3: Constant mode on T_{4,3} x_{sigma} C_9 has dmin=0
    negctrl_3 = min_edge_diff([1] * 108, 4, 3, "point_inv") == 0
    print("NEGCTRL_1=" + ("PASS" if negctrl_1 else "FAIL") + " TAU_RANKS=" + str((rq_tau, rf2_tau)))
    print("NEGCTRL_2=" + ("PASS" if negctrl_2 else "FAIL"))
    print("NEGCTRL_3=" + ("PASS" if negctrl_3 else "FAIL"))

    # SHARPNESS_1 & SHARPNESS_2
    t10k = totals[10000]
    t100k = totals[100000]
    sharpness_1 = (
        12 < t10k[1] and t10k[1] > t100k[1]
        and 13 < t10k[2] and t10k[2] == t100k[2]
    )
    sharpness_2 = (t10k[0] == 11 and t100k[0] == 10)
    print("SHARPNESS_1=" + ("PASS" if sharpness_1 else "FAIL"))
    print("SHARPNESS_2=" + ("PASS" if sharpness_2 else "FAIL"))

    overall = posctrl_1 and posctrl_2_3 and negctrl_1 and negctrl_2 and negctrl_3 and sharpness_1 and sharpness_2
    print("OVERALL=" + ("PASS" if overall else "FAIL"))
    if not overall:
        sys.exit(1)


if __name__ == "__main__":
    main()
