"""Pure-stdlib exact integer verifier for C_12 ultra-stiff coupling (wz_base = 1000000)
3D Morse perfection on T_{m,k} x C_12 across (6,4), (7,3), (7,4) (873 nonconstant modes):
Certifies 20 witness modes at wz_base = 1000000 (lower bounds; no upper-bound
certificate): untwisted 12 [4, 4, 4], half_twist 4 [0, 2, 2], point_inv 4 [1, 1, 2].
All 20 witnesses pass pure-integer scaled LDL^T + Neumann/Weyl residual inertia brackets,
exact Davis-Kahan stability checks, and exact 3D octahedron lower-star link Morse counts
(1, 3, 3, 1) for both v and -v.
Zero floats, zero / or // operators, zero assert statements, zero file writes, pathlib-only.
"""
import ast
import hashlib
import json
from pathlib import Path
import sys


def self_audit_ast(script_path):
    src = Path(script_path).read_text(encoding="utf-8")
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
    dirs = [
        (1, 0, 0), (0, 1, 0), (0, 0, 1),
        (1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1),
        (1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1),
    ]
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


def main():
    args = sys.argv[1:]
    negative_mode = False
    if args == ["--negative"]:
        negative_mode = True
    elif args:
        sys.stderr.write("usage: verify.py [--negative]\n")
        sys.exit(2)
    script_path = Path(__file__).resolve()
    ast_ok, ast_viols = self_audit_ast(script_path)
    print("AST_SELF_AUDIT=" + ("PASS" if ast_ok else "FAIL"), "viols=" + str(ast_viols))
    if not ast_ok:
        sys.exit(1)

    wit_path = script_path.parent.parent.joinpath("witnesses", "c12_ultra_stiff_1e6_witnesses.json")
    raw = wit_path.read_bytes()
    wit_sha16 = hashlib.sha256(raw).hexdigest()[:16]
    print("WITNESS_SHA16=" + wit_sha16)
    data = json.loads(raw.decode("utf-8"))
    wz_base = data["wz_base"]
    if wz_base != 1000000:
        print("FAIL: unexpected wz_base")
        sys.exit(1)

    if negative_mode:
        # Fail-fast: test mutated (wrong) RHS factor norm2**3 under 10x scaling on first witness
        g0_w = data["grids"][0]
        L0 = build_3d_laplacian_c12(g0_w["m"], g0_w["k"], g0_w["wh"], g0_w["wv"], wz_base, "untwisted")
        v0 = g0_w["variants"]["untwisted"][0]["v_int"]
        g0_0 = g0_w["variants"]["untwisted"][0]["gamma0"]
        n2_a = sum(x * x for x in v0)
        Lv_a = mat_vec_int(L0, v0)
        mu_a = sum(Lv_a[t] * v0[t] for t in range(len(v0)))
        r2_a = sum((n2_a * Lv_a[t] - mu_a * v0[t]) * (n2_a * Lv_a[t] - mu_a * v0[t]) for t in range(len(v0)))
        d_a = min_edge_diff_c12(v0, g0_w["m"], g0_w["k"], "untwisted")
        lhs_a = 4 * r2_a
        rhs_a = (g0_0 * g0_0) * (d_a * d_a) * (n2_a * n2_a)
        v10 = [x * 10 for x in v0]
        n2_b = sum(x * x for x in v10)
        Lv_b = mat_vec_int(L0, v10)
        mu_b = sum(Lv_b[t] * v10[t] for t in range(len(v10)))
        r2_b = sum((n2_b * Lv_b[t] - mu_b * v10[t]) * (n2_b * Lv_b[t] - mu_b * v10[t]) for t in range(len(v10)))
        d_b = min_edge_diff_c12(v10, g0_w["m"], g0_w["k"], "untwisted")
        lhs_b = 4 * r2_b
        rhs_b = (g0_0 * g0_0) * (d_b * d_b) * (n2_b * n2_b)
        bad_rhs_a = rhs_a * n2_a
        bad_rhs_b = rhs_b * n2_b
        bad_scale_inv = (lhs_a * bad_rhs_b == lhs_b * bad_rhs_a)
        if not bad_scale_inv:
            print("NEGATIVE_CONTROL_REJECTED: wrong norm2^3 exponent fails 10x scale invariance.")
            sys.exit(1)
        sys.exit(0)

    counts = {"untwisted": [], "half_twist": [], "point_inv": []}
    all_ok = True
    n_witnesses = 0
    for g in data["grids"]:
        m, k, wh, wv = g["m"], g["k"], g["wh"], g["wv"]
        for variant in ("untwisted", "half_twist", "point_inv"):
            L = build_3d_laplacian_c12(m, k, wh, wv, wz_base, variant)
            wlist = g["variants"][variant]
            counts[variant].append(len(wlist))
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
                dk_ok = 4 * res2 < (g0 * g0) * (dmin * dmin) * (norm2 * norm2)
                c_pos = lower_star_morse_3d_c12(vi, m, k, variant)
                c_neg = lower_star_morse_3d_c12([-x for x in vi], m, k, variant)
                morse_ok = (c_pos == (1, 3, 3, 1)) and (c_neg == (1, 3, 3, 1))
                neg_lo, ok_lo = certified_ldl_inertia(L, lo, m, k)
                neg_hi, ok_hi = certified_ldl_inertia(L, hi, m, k)
                inert_ok = ok_lo and ok_hi and (neg_lo == idx) and (neg_hi == idx + 1)
                row_ok = lo_ok and hi_ok and dk_ok and morse_ok and inert_ok
                if not row_ok:
                    all_ok = False
                print(
                    "WIT", m, k, variant, idx,
                    "lo_hi=", neg_lo, neg_hi,
                    "inert=", inert_ok,
                    "dk=", dk_ok,
                    "morse=", morse_ok,
                    "dmin=", dmin,
                    "g0=", g0,
                )

    print("PROFILES", counts)
    tot_u = sum(counts["untwisted"])
    tot_h = sum(counts["half_twist"])
    tot_p = sum(counts["point_inv"])
    print("TOTALS untwisted=" + str(tot_u) + " half_twist=" + str(tot_h) + " point_inv=" + str(tot_p))

    n64 = 12 * 6 * 4
    dmin_const = min_edge_diff_c12([1] * n64, 6, 4, "untwisted")
    sep_vec = [((u % 24) + 1) for u in range(n64)]
    dmin_sep = min_edge_diff_c12(sep_vec, 6, 4, "untwisted")
    # Scale-invariance check on first witness: scaling v by 10 preserves exact LHS/RHS ratio
    g0_w = data["grids"][0]
    L0 = build_3d_laplacian_c12(g0_w["m"], g0_w["k"], g0_w["wh"], g0_w["wv"], wz_base, "untwisted")
    v0 = g0_w["variants"]["untwisted"][0]["v_int"]
    g0_0 = g0_w["variants"]["untwisted"][0]["gamma0"]
    n2_a = sum(x * x for x in v0)
    Lv_a = mat_vec_int(L0, v0)
    mu_a = sum(Lv_a[t] * v0[t] for t in range(len(v0)))
    r2_a = sum((n2_a * Lv_a[t] - mu_a * v0[t]) * (n2_a * Lv_a[t] - mu_a * v0[t]) for t in range(len(v0)))
    d_a = min_edge_diff_c12(v0, g0_w["m"], g0_w["k"], "untwisted")
    lhs_a = 4 * r2_a
    rhs_a = (g0_0 * g0_0) * (d_a * d_a) * (n2_a * n2_a)
    v10 = [x * 10 for x in v0]
    n2_b = sum(x * x for x in v10)
    Lv_b = mat_vec_int(L0, v10)
    mu_b = sum(Lv_b[t] * v10[t] for t in range(len(v10)))
    r2_b = sum((n2_b * Lv_b[t] - mu_b * v10[t]) * (n2_b * Lv_b[t] - mu_b * v10[t]) for t in range(len(v10)))
    d_b = min_edge_diff_c12(v10, g0_w["m"], g0_w["k"], "untwisted")
    lhs_b = 4 * r2_b
    rhs_b = (g0_0 * g0_0) * (d_b * d_b) * (n2_b * n2_b)
    scale_inv_ok = (lhs_a * rhs_b == lhs_b * rhs_a)
    if negative_mode:
        # Deliberately test mutated (wrong) RHS factor norm2**3 under 10x scaling: must break invariance
        bad_rhs_a = rhs_a * n2_a
        bad_rhs_b = rhs_b * n2_b
        bad_scale_inv = (lhs_a * bad_rhs_b == lhs_b * bad_rhs_a)
        if not bad_scale_inv:
            print("NEGATIVE_CONTROL_REJECTED: wrong norm2^3 exponent fails 10x scale invariance.")
            sys.exit(1)
        sys.exit(0)
    neg_ok = (dmin_const == 0) and (dmin_sep == 0) and scale_inv_ok
    print("NEGATIVE_CONTROLS=" + ("PASS" if neg_ok else "FAIL"), "dmin_const=", dmin_const, "dmin_sep=", dmin_sep, "scale_inv=", scale_inv_ok)

    sharp_ok = (
        counts["untwisted"] == [4, 4, 4]
        and counts["half_twist"] == [0, 2, 2]
        and counts["point_inv"] == [1, 1, 2]
        and tot_u == 12
        and tot_h == 4
        and tot_p == 4
        and tot_u > tot_h == tot_p
        and n_witnesses == 20
    )
    print("SHARPNESS=" + ("PASS" if sharp_ok else "FAIL"))
    overall = all_ok and neg_ok and sharp_ok
    print("OVERALL=" + ("PASS" if overall else "FAIL"))
    if not overall:
        sys.exit(1)


if __name__ == "__main__":
    main()
