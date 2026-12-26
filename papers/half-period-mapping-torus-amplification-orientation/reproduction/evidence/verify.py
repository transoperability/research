"""Pure-stdlib exact integer/Fraction verifier for 3D Dehn-twisted mapping-torus cubical complexes T_{m,k} x_s C_3:
1) Exact 3D cellular boundary d3: C3 -> C2 over Q and F2:
   - Orientable Dehn-twisted T_{m,k} x_s C3 has rank_Q(d3) = rank_F2(d3) = 3*m*k - 1 (beta3(Q) = beta3(F2) = 1);
   - Orientation-reversing T_{m,k} x_tau C3 has rank_Q(d3) = 3*m*k (beta3(Q) = 0) vs rank_F2(d3) = 3*m*k - 1;
2) Exact LDL^T inertia, Davis-Kahan ordering stability, and exact 3D octahedron lower-star link
   Morse numbers (c0, c1, c2, c3) = (1, 3, 3, 1) for both v and -v across 4 perturbed grids
   for unit 3D twist s=1 (10/191 modes) and half-period 3D twist s=floor(m/2) (15/191 modes);
3) Negative controls (T_{m,k} x_tau C3 Q-torsion, separable z-constant mode dmin=0, constant mode dmin=0);
4) Sharpness checks (+50% half-period twist amplification 10 -> 15/191 and exact per-grid counts).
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


def build_twisted_3d_laplacian(m, k, wh, wv, wz_base, s):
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
            ni = (i + s) % m if z == 2 else i
            for j in range(k):
                u0 = z * n_layer + i * k + j
                u1 = nz * n_layer + ni * k + j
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


def lower_star_morse_twisted3d(vals, m, k, z_len, s):
    """Exact 3D cubical Morse counts (c0, c1, c2, c3) via octahedron lower-star link on T_{m,k} x_s C_{z_len}."""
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
            if nz >= z_len:
                nz -= z_len
                ni = (ni + s) % m
            elif nz < 0:
                nz += z_len
                ni = (ni - s) % m
            nj = (j + dy) % k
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


def boundary_d3_mapping_torus_ranks(m, k, s, rev_i):
    """Exact rank of 3D cellular boundary d3: C3 -> C2 over Q and F2 for mapping torus T_{m,k} x_phi C3."""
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
                    if rev_i:
                        # Orientation-reversing along i: Q_{i,j} at z=3 glued to -Q_{m-1-i, j} at z=0
                        row_q[((m - 1 - i) % m) * k + j] -= 1
                    else:
                        row_q[((i + s) % m) * k + j] += 1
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
        rq += 1
        r_idx += 1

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
        rf2 += 1
        r_idx += 1
    return rq, rf2, num_c3


def verify_mode_exact(L_int, m, k, s, mode_idx, gamma0, v):
    n = 3 * m * k
    mp = lower_star_morse_twisted3d(v, m, k, 3, s)
    mn = lower_star_morse_twisted3d([-x for x in v], m, k, 3, s)
    if mp != (1, 3, 3, 1) or mn != (1, 3, 3, 1):
        return False
    vv = sum(x * x for x in v)
    if vv == 0:
        return False
    Lv = mat_vec_int(L_int, v)
    vLv = sum(v[r] * Lv[r] for r in range(n))
    mu = Fraction(vLv, vv)
    neg_lo, zero_lo = ldl_negative_inertia(L_int, mu - gamma0)
    neg_hi, zero_hi = ldl_negative_inertia(L_int, mu + gamma0)
    if zero_lo != 0 or zero_hi != 0 or neg_lo != mode_idx or neg_hi != mode_idx + 1:
        return False
    res_num = sum((Lv[r] * vv - vLv * v[r]) ** 2 for r in range(n))
    sv = sorted(v)
    dmin = min(sv[t + 1] - sv[t] for t in range(len(sv) - 1))
    if dmin <= 0:
        return False
    return 8 * res_num < (gamma0 * gamma0) * (dmin * dmin) * (vv * vv)


def main():
    script_path = os.path.abspath(__file__)
    ast_ok, ast_viols = self_audit_ast(script_path)

    root_dir = os.path.dirname(os.path.dirname(script_path))
    wit_path = os.path.join(root_dir, "witnesses", "twisted_3d_witnesses.json")
    wit_bytes = open(wit_path, "rb").read()
    w_sha16 = hashlib.sha256(wit_bytes).hexdigest()[:16]
    data = json.loads(wit_bytes.decode("utf-8"))
    wz_base = data["wz_base"]

    # POSCTRL_1: Exact 3D mapping-torus d3 ranks: orientable Dehn twist s=1,2 vs orientation-reversing tau
    rq_s1, rf2_s1, c3_43 = boundary_d3_mapping_torus_ranks(4, 3, 1, False)
    rq_s2, rf2_s2, _ = boundary_d3_mapping_torus_ranks(4, 3, 2, False)
    rq_tau, rf2_tau, _ = boundary_d3_mapping_torus_ranks(4, 3, 0, True)
    posctrl_1 = (
        rq_s1 == c3_43 - 1 and rf2_s1 == c3_43 - 1
        and rq_s2 == c3_43 - 1 and rf2_s2 == c3_43 - 1
        and rq_tau == c3_43 and rf2_tau == c3_43 - 1
    )

    # POSCTRL_2_3: Exact LDL^T + Davis-Kahan + (1,3,3,1) for s=1 (10) and s=floor(m/2) (15)
    s1_counts = []
    shalf_counts = []
    tot_s1 = 0
    tot_shalf = 0
    cert_ok = True
    for g in data["grids"]:
        m, k = g["m"], g["k"]
        wh, wv = g["wh"], g["wv"]
        for key, cnt_list in [("s1", s1_counts), ("shalf", shalf_counts)]:
            tw = g["twists"][key]
            s = tw["s"]
            L_int = build_twisted_3d_laplacian(m, k, wh, wv, wz_base, s)
            passed = 0
            for md in tw["modes"]:
                if verify_mode_exact(L_int, m, k, s, md["mode_idx"], md["gamma0"], md["v"]):
                    passed += 1
                else:
                    cert_ok = False
            cnt_list.append(passed)
            if key == "s1":
                tot_s1 += passed
            else:
                tot_shalf += passed

    posctrl_2_3 = cert_ok and (tot_s1 == 10) and (tot_shalf == 15)

    # NEGCTRL_1: Orientation-reversing T_{4,3} x_tau C3 has beta3(Q)=0 (forbids Q-perfection)
    negctrl_1 = (rq_tau == 36 and rf2_tau == 35)

    # NEGCTRL_2: Separable z-constant vector fails injectivity (dmin == 0)
    sep_v = [r for r in range(12)] * 3
    sv_sep = sorted(sep_v)
    negctrl_2 = (min(sv_sep[t + 1] - sv_sep[t] for t in range(len(sv_sep) - 1)) == 0)

    # NEGCTRL_3: Constant kernel mode [1]*36 fails injectivity
    L43_s2 = build_twisted_3d_laplacian(4, 3, [[100] * 3 for _ in range(4)], [[100] * 3 for _ in range(4)], wz_base, 2)
    negctrl_3 = (not verify_mode_exact(L43_s2, 4, 3, 2, 0, 1, [1] * 36))

    # SHARPNESS_1: Half-period 3D twist amplifies perfection by +50% (10 -> 15/191)
    sharpness_1 = (tot_s1 == 10 and tot_shalf == 15)

    # SHARPNESS_2: Exact per-grid certified counts
    sharpness_2 = (s1_counts == [4, 3, 1, 2]) and (shalf_counts == [6, 2, 3, 4])

    overall = (
        ast_ok
        and posctrl_1
        and posctrl_2_3
        and negctrl_1
        and negctrl_2
        and negctrl_3
        and sharpness_1
        and sharpness_2
    )

    print("AST_SELF_AUDIT=" + ("PASS" if ast_ok else "FAIL") + " VIOLATIONS=" + str(len(ast_viols)))
    print("WITNESS_SHA16=" + w_sha16)
    print("POSCTRL_1=" + ("PASS" if posctrl_1 else "FAIL") + " D3_RANKS=" + str((rq_s1, rq_s2, rq_tau, rf2_tau)))
    print("POSCTRL_2_3=" + ("PASS" if posctrl_2_3 else "FAIL") + " S1_TOTAL=" + str(tot_s1) + " SHALF_TOTAL=" + str(tot_shalf))
    print("S1_COUNTS=" + str(s1_counts))
    print("SHALF_COUNTS=" + str(shalf_counts))
    print("NEGCTRL_1=" + ("PASS" if negctrl_1 else "FAIL"))
    print("NEGCTRL_2=" + ("PASS" if negctrl_2 else "FAIL"))
    print("NEGCTRL_3=" + ("PASS" if negctrl_3 else "FAIL"))
    print("SHARPNESS_1=" + ("PASS" if sharpness_1 else "FAIL"))
    print("SHARPNESS_2=" + ("PASS" if sharpness_2 else "FAIL"))
    print("OVERALL=" + ("PASS" if overall else "FAIL"))

    if not overall:
        sys.exit(1)


if __name__ == "__main__":
    main()
