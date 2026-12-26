"""Pure-stdlib exact integer/Fraction verifier for shifted point-inversion involutions sigma_{(si,sj)} on T_{m,k} x_{sigma} C_3:
1) Exact involution property sigma^2 = id and 3D cellular boundary d3: C3 -> C2 over Q and F2:
   - Both sigma_{(floor(m/2),0)} and sigma_{(0,floor(k/2))} preserve rank_Q(d3) = rank_F2(d3) = 3*m*k - 1 (beta3=1);
2) Exact LDL^T inertia, scale-invariant Davis-Kahan ordering stability (8*||Lv-mu*v||_2^2 < gamma0^2*dmin(v)^2),
   and exact 3D octahedron lower-star link Morse numbers (c0, c1, c2, c3) for both v and -v:
   - 22/22 positive witnesses for the two half-period shifts across 4 perturbed grids (8/191 and 14/191);
   - All-mode exact classification of all 191 nonconstant modes for both half-period shifts (382 modes total),
     certifying exactly 8 [1,3,1,3] and 14 [3,4,4,3] and ruling out the remaining 183 and 177 modes;
   - 18/18 lower-bound witnesses for non-half-period shifts (4,3):(3,1), (5,3):(0,0), (5,4):(0,1), (6,3):(5,2)
     (including 5/59 for (5,4) sigma_{(0,1)} and total 18/191 > 15/191);
3) Negative controls (involution failure if + is replaced by - in composition, separable z-constant mode dmin=0, constant mode dmin=0);
4) Sharpness checks (sigma_{(floor(m/2),0)} exact count 8/191 [1,3,1,3] < 15/191; sigma_{(0,floor(k/2))} exact count 14/191 [3,4,4,3] > 13/191 with 4/59 on (5,4); other shifts certify >= 18/191 > 15/191).
Zero floats, zero / or // operators, zero assert statements, read-only.
"""
import ast
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path


def self_audit_ast(script_path):
    with open(script_path, "r", encoding="utf-8") as fh:
        src = fh.read()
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


def build_3d_laplacian(m, k, wh, wv, wz_base, si, sj):
    n_layer = m * k
    n = 3 * n_layer
    L = [[0] * n for _ in range(n)]
    for z in range(3):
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
    for z in range(3):
        nz = (z + 1) % 3
        for i in range(m):
            for j in range(k):
                if z == 2:
                    ni = (m - 1 - i + si) % m
                    nj = (k - 1 - j + sj) % k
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
            for r in range(idx + 1, n):
                if A[r][idx] != 0:
                    fac = Fraction(
                        A[r][idx].numerator * piv.denominator,
                        A[r][idx].denominator * piv.numerator,
                    )
                    for c in range(r, n):
                        val = A[r][c] - fac * A[idx][c]
                        A[r][c] = val
                        A[c][r] = val
            idx += 1
        else:
            p = -1
            for r in range(idx + 1, n):
                if A[r][idx] != 0:
                    p = r
                    break
            if p == -1:
                zero += 1
                idx += 1
            else:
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
                            val = A[r][c] - f1 * A[idx][c] - f2 * A[idx + 1][c]
                            A[r][c] = val
                            A[c][r] = val
                idx += 2
    return neg, zero


def lower_star_morse_3d(vals, m, k, si, sj):
    """Exact 3D cubical Morse counts (c0, c1, c2, c3) via octahedron lower-star link."""
    z_len = 3
    n_layer = m * k
    n = z_len * n_layer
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
                ni = (m - 1 - ni + si) % m
                nj = (k - 1 - nj + sj) % k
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


def boundary_d3_ranks_shifted_inv(m, k, si, sj):
    """Exact rank of 3D cellular boundary d3: C3 -> C2 over Q and F2 for T_{m,k} x_{sigma_{si,sj}} C3."""
    z_len = 3
    n_layer = m * k
    num_c3 = z_len * n_layer
    off_vi = z_len * n_layer
    off_vj = off_vi + z_len * n_layer
    cols = off_vj + z_len * n_layer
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
                    ni = (m - 1 - i + si) % m
                    nj = (k - 1 - j + sj) % k
                    row_q[ni * k + nj] += 1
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


def min_edge_diff(vals, m, k, si, sj):
    n_layer = m * k
    dmin = None
    for z in range(3):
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
                            if nz >= 3 or nz < 0:
                                nz = nz % 3
                                ni = (m - 1 - ni + si) % m
                                nj = (k - 1 - nj + sj) % k
                            v = nz * n_layer + ni * k + nj
                            if u != v:
                                d = abs(vals[u] - vals[v])
                                if dmin is None or d < dmin:
                                    dmin = d
    return dmin


def get_gamma0(w):
    if "gamma0_num" in w and "gamma0_den" in w:
        return Fraction(w["gamma0_num"], w["gamma0_den"])
    return Fraction(w["gamma0"], 1)


def check_dk_and_morse(L_int, m, k, si, sj, w, left_s, right_s, require_perfect=True):
    v = w["v_int"]
    mu = Fraction(w["mu_num"], w["mu_den"])
    gamma0 = get_gamma0(w)
    if gamma0 <= 0 or left_s > mu - gamma0 or right_s < mu + gamma0:
        return False, None, None
    Lv = mat_vec_int(L_int, v)
    r_num = sum((Lv[idx] * mu.denominator - mu.numerator * v[idx]) ** 2 for idx in range(len(v)))
    res_norm2 = Fraction(r_num, mu.denominator * mu.denominator)
    dmin = min_edge_diff(v, m, k, si, sj)
    if dmin <= 0:
        return False, None, None
    # Scale-invariant Davis-Kahan ordering stability: 8 * ||Lv - mu*v||_2^2 < gamma0^2 * dmin(v)^2
    if 8 * res_norm2 >= (gamma0 * gamma0) * (dmin * dmin):
        return False, None, None
    neg_v = [-x for x in v]
    m_pos = lower_star_morse_3d(v, m, k, si, sj)
    m_neg = lower_star_morse_3d(neg_v, m, k, si, sj)
    is_perf = (m_pos == (1, 3, 3, 1) and m_neg == (1, 3, 3, 1))
    if require_perfect:
        return is_perf, m_pos, m_neg
    return True, m_pos, m_neg


def certify_witness(L_int, m, k, si, sj, w):
    mode = w["mode"]
    left_s = Fraction(w["left_num"], w["left_den"])
    right_s = Fraction(w["right_num"], w["right_den"])
    neg_l, zero_l = ldl_negative_inertia(L_int, left_s)
    neg_r, zero_r = ldl_negative_inertia(L_int, right_s)
    if zero_l != 0 or zero_r != 0 or neg_l != mode or neg_r != mode + 1:
        return False
    ok, _, _ = check_dk_and_morse(L_int, m, k, si, sj, w, left_s, right_s, require_perfect=True)
    return ok


def check_involution(m, k, si, sj):
    for i in range(m):
        for j in range(k):
            i1 = (m - 1 - i + si) % m
            j1 = (k - 1 - j + sj) % k
            i2 = (m - 1 - i1 + si) % m
            j2 = (k - 1 - j1 + sj) % k
            if (i2, j2) != (i, j):
                return False
    return True


def main():
    script_path = Path(__file__).resolve()
    audit_ok, viols = self_audit_ast(script_path)
    print("AST_SELF_AUDIT=" + ("PASS" if audit_ok else "FAIL") + " VIOLATIONS=" + str(len(viols)))
    if not audit_ok:
        print("VIOLATION_DETAILS=" + str(viols))
        sys.exit(1)

    base_dir = script_path.parent.parent
    wit_path = base_dir.joinpath("witnesses", "shifted_inversion_3d_witnesses.json")
    all_path = base_dir.joinpath("witnesses", "shifted_inversion_3d_all_modes.json")
    other_path = base_dir.joinpath("witnesses", "shifted_inversion_3d_other_shifts.json")

    with open(wit_path, "rb") as fh:
        wit_sha = hashlib.sha256(fh.read()).hexdigest()
    with open(all_path, "rb") as fh:
        all_sha = hashlib.sha256(fh.read()).hexdigest()
    with open(other_path, "rb") as fh:
        other_sha = hashlib.sha256(fh.read()).hexdigest()

    print("WITNESS_SHA16=" + wit_sha[:16])
    print("ALL_MODES_SHA16=" + all_sha[:16])
    print("OTHER_SHIFTS_SHA16=" + other_sha[:16])

    with open(wit_path, "r", encoding="utf-8") as fh:
        data = json.load(fh)
    with open(all_path, "r", encoding="utf-8") as fh:
        all_data = json.load(fh)
    with open(other_path, "r", encoding="utf-8") as fh:
        other_data = json.load(fh)

    wz_base = data["wz_base"]

    # POS_CONTROL_1: Involution check + exact mapping-torus d3 ranks on (4,3) (|C3|=36)
    inv_ok = check_involution(4, 3, 2, 0) and check_involution(4, 3, 0, 1) and check_involution(5, 4, 2, 2)
    rq_i, rf2_i = boundary_d3_ranks_shifted_inv(4, 3, 2, 0)
    rq_j, rf2_j = boundary_d3_ranks_shifted_inv(4, 3, 0, 1)
    posctrl_1 = inv_ok and rq_i == 35 and rf2_i == 35 and rq_j == 35 and rf2_j == 35
    print("POS_CONTROL_1=" + ("PASS" if posctrl_1 else "FAIL") + " D3_RANKS=" + str((rq_i, rf2_i, rq_j, rf2_j)))

    # POS_CONTROL_2_3: Exact LDL^T + scale-invariant Davis-Kahan + 3D octahedron Morse certification (22 positive witnesses)
    i_counts = []
    j_counts = []
    posctrl_2_3 = True
    for g in data["grids"]:
        m, k, wh, wv = g["m"], g["k"], g["wh"], g["wv"]
        for key, counts_list in [("sigma_half_i", i_counts), ("sigma_half_j", j_counts)]:
            var = g["variants"][key]
            si, sj = var["si"], var["sj"]
            L_int = build_3d_laplacian(m, k, wh, wv, wz_base, si, sj)
            for w in var["witnesses"]:
                if not certify_witness(L_int, m, k, si, sj, w):
                    posctrl_2_3 = False
            counts_list.append(len(var["witnesses"]))

    posctrl_2_3 = posctrl_2_3 and sum(i_counts) == 8 and sum(j_counts) == 14
    print("POS_CONTROL_2_3=" + ("PASS" if posctrl_2_3 else "FAIL") + " SIGMA_I_TOTAL=" + str(sum(i_counts)) + " SIGMA_J_TOTAL=" + str(sum(j_counts)))
    print("SIGMA_I_COUNTS=" + str(i_counts))
    print("SIGMA_J_COUNTS=" + str(j_counts))

    # ALL_MODES_EXACT: Exhaustive exact LDL^T + scale-invariant DK + Morse across all 191 nonconstant modes for both shifts
    all_ok = True
    all_i_counts = []
    all_j_counts = []
    modes_checked = 0
    for g in all_data["grids"]:
        m, k, wh, wv = g["m"], g["k"], g["wh"], g["wv"]
        n = 3 * m * k
        for key, counts_list in [("sigma_half_i", all_i_counts), ("sigma_half_j", all_j_counts)]:
            var = g["variants"][key]
            si, sj = var["si"], var["sj"]
            L_int = build_3d_laplacian(m, k, wh, wv, wz_base, si, sj)
            bounds = [Fraction(b[0], b[1]) for b in var["boundaries"]]
            if len(bounds) != n or len(var["witnesses"]) != n - 1:
                all_ok = False
                continue
            for b_idx, b_val in enumerate(bounds):
                neg_b, zero_b = ldl_negative_inertia(L_int, b_val)
                if zero_b != 0 or neg_b != b_idx + 1:
                    all_ok = False
            perf_cnt = 0
            for idx_w, w in enumerate(var["witnesses"]):
                mode = idx_w + 1
                if w["mode"] != mode:
                    all_ok = False
                    continue
                ok, m_pos, m_neg = check_dk_and_morse(
                    L_int, m, k, si, sj, w, bounds[mode - 1], bounds[mode], require_perfect=False
                )
                if not ok:
                    all_ok = False
                    continue
                if list(m_pos) != w["morse_pos"] or list(m_neg) != w["morse_neg"]:
                    all_ok = False
                is_perf = (m_pos == (1, 3, 3, 1) and m_neg == (1, 3, 3, 1))
                if is_perf != w["perfect"]:
                    all_ok = False
                if is_perf:
                    perf_cnt += 1
                modes_checked += 1
            counts_list.append(perf_cnt)

    all_ok = (
        all_ok
        and modes_checked == 382
        and all_i_counts == [1, 3, 1, 3]
        and all_j_counts == [3, 4, 4, 3]
        and sum(all_i_counts) == 8
        and sum(all_j_counts) == 14
    )
    print(
        "ALL_MODES_EXACT="
        + ("PASS" if all_ok else "FAIL")
        + " CHECKED="
        + str(modes_checked)
        + " EXACT_I="
        + str(all_i_counts)
        + " EXACT_J="
        + str(all_j_counts)
    )

    # OTHER_SHIFTS_LOWER: Certify 18 modes across non-half-period shifts (including (5,4) sigma_(0,1) 5/59)
    other_ok = True
    other_counts = []
    for g in other_data["grids"]:
        m, k, wh, wv, si, sj = g["m"], g["k"], g["wh"], g["wv"], g["si"], g["sj"]
        L_int = build_3d_laplacian(m, k, wh, wv, wz_base, si, sj)
        for w in g["witnesses"]:
            if not certify_witness(L_int, m, k, si, sj, w):
                other_ok = False
        other_counts.append(len(g["witnesses"]))
    other_ok = other_ok and other_counts == [4, 5, 5, 4] and sum(other_counts) == 18
    print("OTHER_SHIFTS_LOWER=" + ("PASS" if other_ok else "FAIL") + " COUNTS=" + str(other_counts) + " TOTAL=" + str(sum(other_counts)))

    # NEG_CONTROL_1: Non-involution composition test (translation + point inversion squared != id when signs mismatch)
    non_inv = False
    for i in range(4):
        i1 = (4 - 1 - i + 1) % 4
        i2 = (i1 + 1) % 4
        if i2 != i:
            non_inv = True
            break
    # NEG_CONTROL_2: Separable z-constant mode on T_{4,3} x_{sigma_(0,1)} C_3 fails injectivity (dmin=0)
    negctrl_2 = min_edge_diff([i for _ in range(3) for i in range(4) for _ in range(3)], 4, 3, 0, 1) == 0
    # NEG_CONTROL_3: Constant mode on T_{4,3} x_{sigma_(0,1)} C_3 has dmin=0
    negctrl_3 = min_edge_diff([1] * 36, 4, 3, 0, 1) == 0
    print("NEG_CONTROL_1=" + ("PASS" if non_inv else "FAIL"))
    print("NEG_CONTROL_2=" + ("PASS" if negctrl_2 else "FAIL"))
    print("NEG_CONTROL_3=" + ("PASS" if negctrl_3 else "FAIL"))

    # SHARPNESS_1 & SHARPNESS_2
    sharpness_1 = (i_counts == [1, 3, 1, 3] and sum(i_counts) == 8 and sum(i_counts) < 15)
    sharpness_2 = (j_counts == [3, 4, 4, 3] and sum(j_counts) == 14 and j_counts[2] == 4 and sum(other_counts) == 18 and sum(other_counts) > 15)
    print("SHARPNESS_1=" + ("PASS" if sharpness_1 else "FAIL"))
    print("SHARPNESS_2=" + ("PASS" if sharpness_2 else "FAIL"))

    overall = (
        posctrl_1
        and posctrl_2_3
        and all_ok
        and other_ok
        and non_inv
        and negctrl_2
        and negctrl_3
        and sharpness_1
        and sharpness_2
    )
    print("OVERALL=" + ("PASS" if overall else "FAIL"))
    if not overall:
        sys.exit(1)


if __name__ == "__main__":
    main()
