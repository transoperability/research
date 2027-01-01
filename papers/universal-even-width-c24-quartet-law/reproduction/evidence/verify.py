"""Pure-stdlib exact integer verifier for the Even-Width C_24 Quartet Law
in C_12 twisted-fiber 3D discrete Morse theory at wz_base = 100000000.
Certifies all 12 witnesses across three fresh even-width grids (4,3), (4,4), and (6,3)
at shifted quartet indices {mk/2, mk/2+1, mk/2+2, mk/2+3}:
- (4,3): n=144, idx0=6,  quartet {6,7,8,9}
- (4,4): n=192, idx0=8,  quartet {8,9,10,11}
- (6,3): n=216, idx0=9,  quartet {9,10,11,12}
Each witness passes pure-integer scaled LDL^T + Neumann residual inertia brackets,
exact Rayleigh residual and scale-invariant Davis-Kahan transfer checks, pure-integer
horizontal-dominance ratios, Euler identity checks, and exact 3D cubical lower-star
link Morse counts (1, 3, 3, 1) (Robins-Wood-Sheppard 2011) for both v and -v.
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


def build_3d_laplacian_c12_half_twist(m, k, wz_base):
    z_len = 12
    n_layer = m * k
    n = z_len * n_layer
    wh = [[10000 + ((31 * i + 17 * j) % 19) for j in range(k)] for i in range(m)]
    wv = [[10000 + ((23 * i + 29 * j) % 23) for j in range(k)] for i in range(m)]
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
                ni = (i + half_m) % m if z == z_len - 1 else i
                u0 = z * n_layer + i * k + j
                u1 = nz * n_layer + ni * k + j
                wz = wz_base + ((z * 7 + i * 3 + j * 5) % 11)
                L[u0][u0] += wz
                L[u1][u1] += wz
                L[u0][u1] -= wz
                L[u1][u0] -= wz
    return L


def mat_vec_int(A, v):
    n = len(v)
    return [sum(row[j] * v[j] for j in range(n)) for row in A]


def certified_ldl_inertia(L_int, shift_int, m, k):
    """Exact pure-integer scaled LDL^T inertia with rigorous Neumann residual bound."""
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
    S = 1 << 120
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


def min_edge_diff_3d_c12(vals, m, k):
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
                ni = (ni + half_m) % m if (z + dz >= z_len) else (ni - half_m) % m
            d = abs(vu - vals[nz * n_layer + ni * k + nj])
            if dmin is None or d < dmin:
                dmin = d
    return dmin


def lower_star_morse_3d_c12(vals, m, k):
    """Robins-Wood-Sheppard (2011) 3D cubical lower-star link Morse counts (c0, c1, c2, c3)."""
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
                ni = (ni + half_m) % m if (z + dz >= z_len) else (ni - half_m) % m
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


def xy_variation_int(v, m, k):
    z_len = 12
    n_layer = m * k
    xv = 0
    yv = 0
    for z in range(z_len):
        off = z * n_layer
        for i in range(m):
            for j in range(k):
                val = v[off + i * k + j]
                dx = v[off + ((i + 1) % m) * k + j] - val
                dy = v[off + i * k + ((j + 1) % k)] - val
                xv += dx * dx
                yv += dy * dy
    return xv, yv


def main():
    args = sys.argv[1:]
    neg_mode = False
    for a in args:
        if a == "--negative":
            neg_mode = True
        else:
            sys.stderr.write("ERROR: unknown argument: " + a + "\n")
            sys.exit(2)

    script_path = Path(__file__).resolve()
    ok_ast, viols = self_audit_ast(script_path)
    print("AST_SELF_AUDIT=" + ("PASS" if ok_ast else "FAIL") + " viols=" + str(viols))
    if not ok_ast:
        sys.exit(1)

    wpath = script_path.parent.parent.joinpath("witnesses", "c12_even_quartet_1e8_witnesses.json")
    raw = wpath.read_bytes()
    sha16 = hashlib.sha256(raw).hexdigest()[:16]
    print("WITNESS_SHA16=" + sha16)
    data = json.loads(raw.decode("utf-8"))
    wz_base = data["wz_base"]
    if wz_base != 100000000:
        print("FAIL: unexpected wz_base")
        sys.exit(1)

    if neg_mode:
        w0 = data["witnesses"][0]
        m0, k0 = w0["grid"]
        L0 = build_3d_laplacian_c12_half_twist(m0, k0, wz_base)
        mut_idx = w0["idx"] + 1
        neg_lo0, ok_lo0 = certified_ldl_inertia(L0, w0["lo"], m0, k0)
        neg_hi0, ok_hi0 = certified_ldl_inertia(L0, w0["hi"], m0, k0)
        mut_ok = ok_lo0 and ok_hi0 and (neg_lo0 == mut_idx) and (neg_hi0 == mut_idx + 1)
        print(
            "NEGATIVE_MUTATION_CHECK=" + ("FAIL_REJECTED" if not mut_ok else "UNEXPECTED_PASS")
            + " expected=" + str(mut_idx)
            + " got_lo=" + str(neg_lo0)
        )
        sys.exit(1 if not mut_ok else 0)

    L_cache = {}
    inertia_cache = {}
    passed = 0
    euler_ok_all = True
    mut_rejected = 0
    for w in data["witnesses"]:
        m, k = w["grid"]
        idx0 = w["idx0"]
        idx = w["idx"]
        lo = w["lo"]
        hi = w["hi"]
        v = w["v_int"]
        if (m, k) not in L_cache:
            L_cache[(m, k)] = build_3d_laplacian_c12_half_twist(m, k, wz_base)
        L = L_cache[(m, k)]

        key_lo = (m, k, lo)
        if key_lo not in inertia_cache:
            inertia_cache[key_lo] = certified_ldl_inertia(L, lo, m, k)
        neg_lo, ok_lo = inertia_cache[key_lo]

        key_hi = (m, k, hi)
        if key_hi not in inertia_cache:
            inertia_cache[key_hi] = certified_ldl_inertia(L, hi, m, k)
        neg_hi, ok_hi = inertia_cache[key_hi]

        ok_idx0 = (idx0 == divmod(m * k, 2)[0])
        ok_in = ok_lo and ok_hi and (neg_lo == idx) and (neg_hi == idx + 1)
        if ok_lo and ok_hi and (neg_lo != idx + 1):
            mut_rejected += 1

        Lv = mat_vec_int(L, v)
        vv = sum(x * x for x in v)
        lam_num = sum(Lv[r] * v[r] for r in range(len(v)))
        res_scaled_sq = sum((vv * Lv[r] - lam_num * v[r]) * (vv * Lv[r] - lam_num * v[r]) for r in range(len(v)))
        res_ok = (res_scaled_sq * 10000 < vv * vv * vv)

        dmin = min_edge_diff_3d_c12(v, m, k)
        gap_num = min(lam_num - lo * vv, hi * vv - lam_num)
        dk_ok = (gap_num > 0) and (dmin > 0) and (8 * res_scaled_sq < (gap_num * gap_num) * (dmin * dmin))

        c_pos = lower_star_morse_3d_c12(v, m, k)
        c_neg = lower_star_morse_3d_c12([-x for x in v], m, k)
        euler_pos = (c_pos[2] == c_pos[1] + c_pos[3] - c_pos[0])
        euler_neg = (c_neg[2] == c_neg[1] + c_neg[3] - c_neg[0])
        if not (euler_pos and euler_neg):
            euler_ok_all = False
        morse_ok = (dmin > 0) and (c_pos == (1, 3, 3, 1)) and (c_neg == (1, 3, 3, 1)) and euler_pos and euler_neg

        xv, yv = xy_variation_int(v, m, k)
        dom_ok = (xv > 0) and (yv * 1000000 < xv)

        w_ok = ok_idx0 and ok_in and res_ok and dk_ok and morse_ok and dom_ok
        if w_ok:
            passed += 1
        print(
            "W (" + str(m) + "," + str(k) + ") idx=" + str(idx)
            + " neg=(" + str(neg_lo) + "," + str(neg_hi) + ")"
            + " dmin=" + str(dmin)
            + " res_ok=" + str(res_ok)
            + " dk=" + str(dk_ok)
            + " y_over_x_lt_1e-6=" + str(dom_ok)
            + " morse=" + str(c_pos) + "/" + str(c_neg)
            + " euler=" + str(euler_pos and euler_neg)
            + " status=" + ("PASS" if w_ok else "FAIL")
        )

    # Negative controls on (4,3)
    const_vec = [1] * 144
    dmin_const = min_edge_diff_3d_c12(const_vec, 4, 3)
    bad_sep_lo, ok_bad = certified_ldl_inertia(L_cache[(4, 3)], 6834956, 4, 3)
    neg_ctrl_ok = (
        (dmin_const == 0)
        and ok_bad
        and (bad_sep_lo != 6)
        and (mut_rejected == len(data["witnesses"]))
        and euler_ok_all
    )
    print(
        "NEGATIVE_CONTROLS=" + ("PASS" if neg_ctrl_ok else "FAIL")
        + " dmin_const=" + str(dmin_const)
        + " neg_at_6834956=" + str(bad_sep_lo)
        + " mut_rejected=" + str(mut_rejected)
        + " euler_all=" + str(euler_ok_all)
    )

    overall = (passed == len(data["witnesses"])) and (len(data["witnesses"]) == 12) and neg_ctrl_ok
    print("SUMMARY passed=" + str(passed) + " total=" + str(len(data["witnesses"])))
    print("OVERALL=" + ("PASS" if overall else "FAIL"))
    if not overall:
        sys.exit(1)


if __name__ == "__main__":
    main()
