"""Pure-stdlib exact integer verifier for C_12 ultrastiff-coupling survival (wz_base = 100000000)
3D Morse perfection on T_{m,k} x C_12 across (6,4), (7,3), (7,4) (873 nonconstant modes):
Tests whether twisted-seam perfection collapses to 0 beyond wz_base = 10^6:
1) Exact pure-integer scaled LDL^T + Neumann/Weyl residual inertia brackets,
   exact homogeneous Davis-Kahan ordering stability (8*res2 < g0^2 * dmin^2 * norm2^2),
   and exact 3D octahedron cubical lower-link Morse counts (1, 3, 3, 1) for both v and -v
   across all 27 certified witnesses at wz_base = 100000000 (scale 10^20):
   - untwisted:  12/873 (1.37%) [4, 4, 4] (invariant at lowest modes; (7,3) at {1,2,5,6}),
   - half_twist:  8/873 (0.92%) [4, 2, 2] (rebounds from 4 at 10^6; odd-parity modes survive),
   - point_inv:   7/873 (0.80%) [2, 2, 3] (rebounds from 4 at 10^6 and 3 at 10^7).
2) Axis-neighbour induced octahedron counts (definition sensitivity):
   (1, 3, 3, 1) for all 12 untwisted witnesses, (1, 1, 1, 1) for all 15 twisted witnesses.
3) Negative controls (constant mode dmin=0, separable z-constant mode dmin=0).
4) Sharpness check (untwisted 12 > half_twist 8 > point_inv 7 across 27 witnesses).
Zero floats, zero / or // operators, zero assert statements, zero file writes.
"""
import ast
import hashlib
import json
import os
import sys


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


def build_3d_laplacian_c12(m, k, wh, wv, wz_base, variant):
    z_len = 12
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


def certified_ldl_inertia(L_int, shift_int, m, k):
    """Exact pure-integer scaled LDL^T inertia with rigorous Neumann/Weyl residual bound."""
    z_len = 12
    n_layer = m * k
    n = z_len * n_layer
    z_fold = []
    lo, hi = 0, z_len - 1
    while lo <= hi:
        z_fold.append(lo)
        if lo != hi:
            z_fold.append(hi)
        lo += 1
        hi -= 1
    perm = [z * n_layer + r for z in z_fold for r in range(n_layer)]
    S = 1 << 100
    A0 = [[0] * n for _ in range(n)]
    bw0 = 0
    for r in range(n):
        row_old = L_int[perm[r]]
        for c in range(r, n):
            val = row_old[perm[c]]
            if c == r:
                val -= shift_int
            if val != 0:
                A0[r][c] = val
                A0[c][r] = val
                if c - r > bw0:
                    bw0 = c - r
    A = [[A0[r][c] * S for c in range(n)] for r in range(n)]
    L_hat = [[0] * n for _ in range(n)]
    D_hat = [0] * n
    for i in range(n):
        L_hat[i][i] = S
        piv = A[i][i]
        if piv == 0:
            return None, False
        D_hat[i] = piv
        hi_c = min(n, i + bw0 + 1)
        cols = [c for c in range(i + 1, hi_c) if A[i][c] != 0]
        for r in cols:
            L_hat[r][i] = divmod(A[i][r] * S, piv)[0]
        for pos_r, r in enumerate(cols):
            l_ri = L_hat[r][i]
            for c in cols[pos_r:]:
                A[r][c] -= divmod(l_ri * A[i][c], S)[0]
    e_sq = 0
    S3 = S * S * S
    for r in range(n):
        lo_k = max(0, r - bw0)
        for c in range(r, min(n, r + 2 * bw0 + 1)):
            s_val = 0
            for kk in range(lo_k, r + 1):
                if L_hat[r][kk] != 0 and L_hat[c][kk] != 0:
                    s_val += L_hat[r][kk] * D_hat[kk] * L_hat[c][kk]
            diff = (A0[r][c] * S3) - s_val
            if diff != 0:
                e_sq += diff * diff if r == c else 2 * diff * diff
    y_sq = 0
    rl_sq = 0
    S2 = S * S
    for j in range(n):
        y_col = [0] * n
        y_col[j] = S
        for r in range(j + 1, n):
            s_val = 0
            lo_k = max(j, r - bw0)
            for kk in range(lo_k, r):
                if L_hat[r][kk] != 0:
                    s_val += L_hat[r][kk] * y_col[kk]
            y_col[r] = divmod(-s_val, S)[0]
        for r in range(j, n):
            y_sq += y_col[r] * y_col[r]
            s_val = 0
            lo_k = max(j, r - bw0)
            for kk in range(lo_k, r + 1):
                if L_hat[r][kk] != 0:
                    s_val += L_hat[r][kk] * y_col[kk]
            target = S2 if r == j else 0
            d_rl = s_val - target
            if d_rl != 0:
                rl_sq += d_rl * d_rl
    rl_ok = 4 * rl_sq < S2 * S2
    min_d = min(abs(d) for d in D_hat)
    lhs = 16 * (y_sq * y_sq) * e_sq
    rhs = (S2 * S2 * min_d) * (S2 * S2 * min_d)
    neumann_ok = rl_ok and (lhs < rhs)
    neg = sum(1 for d in D_hat if d < 0)
    return neg, neumann_ok


def min_edge_diff_c12(vals, m, k, variant):
    z_len = 12
    n_layer = m * k
    n = z_len * n_layer
    half_m = divmod(m, 2)[0]
    dirs = [(dx, dy, dz) for dx in (-1, 0, 1) for dy in (-1, 0, 1) for dz in (-1, 0, 1)
            if (dx, dy, dz) != (0, 0, 0)]
    dmin = None
    for u in range(n):
        z, rem = divmod(u, n_layer)
        i, j = divmod(rem, k)
        vu = vals[u]
        for dx, dy, dz in dirs:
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
            d = abs(vu - vals[nz * n_layer + ni * k + nj])
            if dmin is None or d < dmin:
                dmin = d
    return dmin


def lower_star_morse_3d_c12(vals, m, k, variant):
    z_len = 12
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

        V = [a_i for a_i, a in enumerate(axes) if vals[idx(a[0], a[1], a[2])] < val_u]
        if not V:
            tot[0] += 1
            continue
        E = []
        v_set = set(V)
        for p in range(len(V)):
            a_i = V[p]
            ax, ay, az = axes[a_i]
            for q in range(p + 1, len(V)):
                b_i = V[q]
                bx, by, bz = axes[b_i]
                if ax * bx + ay * by + az * bz == 0:
                    if vals[idx(ax + bx, ay + by, az + bz)] < val_u:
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


def axis_induced_morse_3d_c12(vals, m, k, variant):
    """Induced subcomplex of the 6-vertex octahedron boundary using only the 6 axis neighbours."""
    z_len = 12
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

        V = [a_i for a_i, a in enumerate(axes) if vals[idx(a[0], a[1], a[2])] < val_u]
        if not V:
            tot[0] += 1
            continue
        v_set = set(V)
        E = []
        for p in range(len(V)):
            a_i = V[p]
            ax, ay, az = axes[a_i]
            for q in range(p + 1, len(V)):
                b_i = V[q]
                bx, by, bz = axes[b_i]
                if ax * bx + ay * by + az * bz == 0:
                    E.append((a_i, b_i))
        F = 0
        for sx_i in (0, 1):
            for sy_i in (2, 3):
                for sz_i in (4, 5):
                    if sx_i in v_set and sy_i in v_set and sz_i in v_set:
                        F += 1
        if len(V) == 6 and len(E) == 12 and F == 8:
            tot[3] += 1
            continue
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


def main():
    args = sys.argv[1:]
    neg_mode = False
    if args:
        if args == ["--negative"]:
            neg_mode = True
        else:
            sys.stderr.write("Usage: python3 -I -S -B -W error evidence/verify.py [--negative]\n")
            sys.exit(2)
    script_path = os.path.abspath(__file__)
    ast_ok, ast_viols = self_audit_ast(script_path)
    print("AST_SELF_AUDIT=" + ("PASS" if ast_ok else "FAIL"), "viols=" + str(ast_viols))
    if not ast_ok:
        sys.exit(1)

    base_dir = os.path.dirname(os.path.dirname(script_path))
    wit_path = os.path.join(base_dir, "witnesses", "c12_asymptotic_wz1e8_witnesses.json")
    with open(wit_path, "rb") as fh:
        raw = fh.read()
    wit_sha16 = hashlib.sha256(raw).hexdigest()[:16]
    print("WITNESS_SHA16=" + wit_sha16)
    data = json.loads(raw.decode("utf-8"))
    wz_base = data["wz_base"]
    if wz_base != 100000000:
        print("FAIL: unexpected wz_base")
        sys.exit(1)

    counts = {"untwisted": [], "half_twist": [], "point_inv": []}
    axis_ok = True
    all_ok = True
    n_witnesses = 0
    for g in data["grids"]:
        m, k, wh, wv = g["m"], g["k"], g["wh"], g["wv"]
        for variant in ("untwisted", "half_twist", "point_inv"):
            L = build_3d_laplacian_c12(m, k, wh, wv, wz_base, variant)
            wlist = g["variants"][variant]
            counts[variant].append(len(wlist))
            exp_axis = (1, 3, 3, 1) if variant == "untwisted" else (1, 1, 1, 1)
            for w in wlist:
                n_witnesses += 1
                idx = w["mode_idx"]
                lo = w["lo"]
                hi = w["hi"]
                g0 = w["gamma0"]
                vi = w["v_int"]
                norm2 = sum(x * x for x in vi)
                Lv = mat_vec_int(L, vi)
                mu_num = sum(Lv[t] * vi[t] for t in range(len(vi)))
                res = [norm2 * Lv[t] - mu_num * vi[t] for t in range(len(vi))]
                res2 = sum(x * x for x in res)
                dmin = min_edge_diff_c12(vi, m, k, variant)
                lo_ok = (lo + g0) * norm2 <= mu_num
                hi_ok = mu_num <= (hi - g0) * norm2
                dk_ok = 8 * res2 < (g0 * g0) * (dmin * dmin) * (norm2 * norm2)
                c_pos = lower_star_morse_3d_c12(vi, m, k, variant)
                c_neg = lower_star_morse_3d_c12([-x for x in vi], m, k, variant)
                ax_pos = axis_induced_morse_3d_c12(vi, m, k, variant)
                ax_neg = axis_induced_morse_3d_c12([-x for x in vi], m, k, variant)
                if neg_mode and n_witnesses == 1:
                    vi_mut = list(vi)
                    vi_mut[0] = vi_mut[0] + 100000000000000000000
                    c_pos = lower_star_morse_3d_c12(vi_mut, m, k, variant)
                morse_ok = (c_pos == (1, 3, 3, 1)) and (c_neg == (1, 3, 3, 1))
                ax_row_ok = (ax_pos == exp_axis) and (ax_neg == exp_axis)
                if not ax_row_ok:
                    axis_ok = False
                neg_lo, ok_lo = certified_ldl_inertia(L, lo, m, k)
                neg_hi, ok_hi = certified_ldl_inertia(L, hi, m, k)
                inert_ok = ok_lo and ok_hi and (neg_lo == idx) and (neg_hi == idx + 1)
                row_ok = lo_ok and hi_ok and dk_ok and morse_ok and inert_ok and ax_row_ok
                if not row_ok:
                    all_ok = False
                print(
                    "WIT", m, k, variant, idx,
                    "lo_hi=", neg_lo, neg_hi,
                    "inert=", inert_ok,
                    "dk=", dk_ok,
                    "morse=", morse_ok,
                    "axis=", ax_row_ok,
                    "dmin=", dmin,
                    "g0=", g0,
                )

    print("PROFILES", counts)
    tot_u = sum(counts["untwisted"])
    tot_h = sum(counts["half_twist"])
    tot_p = sum(counts["point_inv"])
    print("TOTALS untwisted=" + str(tot_u) + " half_twist=" + str(tot_h) + " point_inv=" + str(tot_p))
    print("AXIS_SENSITIVITY=" + ("PASS" if axis_ok else "FAIL"), "untwisted=1,3,3,1 twisted=1,1,1,1")

    n64 = 12 * 6 * 4
    dmin_const = min_edge_diff_c12([1] * n64, 6, 4, "untwisted")
    sep_vec = [((u % 24) + 1) for u in range(n64)]
    dmin_sep = min_edge_diff_c12(sep_vec, 6, 4, "untwisted")
    neg_ok = (dmin_const == 0) and (dmin_sep == 0)
    print("NEGATIVE_CONTROLS=" + ("PASS" if neg_ok else "FAIL"), "dmin_const=", dmin_const, "dmin_sep=", dmin_sep)

    sharp_ok = (
        counts["untwisted"] == [4, 4, 4]
        and counts["half_twist"] == [4, 2, 2]
        and counts["point_inv"] == [2, 2, 3]
        and tot_u > tot_h
        and tot_h > tot_p
        and n_witnesses == 27
    )
    print("ORDER_CHECK=" + ("PASS" if sharp_ok else "FAIL"))
    overall = all_ok and neg_ok and sharp_ok and axis_ok
    print("OVERALL=" + ("PASS" if overall else "FAIL"))
    if not overall:
        sys.exit(1)


if __name__ == "__main__":
    main()
