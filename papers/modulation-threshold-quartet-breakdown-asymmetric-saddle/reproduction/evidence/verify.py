"""Pure-stdlib exact integer verifier for C_12 Half-Twisted Quartet
Modulation-Threshold Breakdown and Asymmetric Saddle Creation at wz_base = 100000000.
Certifies 8 exact witnesses across (4,3) and (4,4) spanning both sides of the
first and second breakdown thresholds:
- (4,3): ms=2000 idx=8 (1,3,3,1)/(1,3,3,1); ms=2500 idx=8 (1,5,5,1)/(1,4,4,1);
         ms=4000 idx=6 (1,4,4,1)/(1,3,3,1); ms=4000 idx=7 (1,3,3,1)/(1,3,3,1)
- (4,4): ms=1000 idx=10 (1,3,3,1)/(1,3,3,1); ms=2000 idx=10 (1,5,5,1)/(1,5,5,1);
         ms=2500 idx=8 (1,5,5,1)/(1,5,5,1); ms=2500 idx=9 (1,3,3,1)/(1,3,3,1)
Also certifies the exact integer Davis-Kahan margin inequality linking each
witness vector v to the corresponding exact eigenmode:
  res < 1e-3:  res_scaled_sq * 1000000 < vv^3
  margin > 1:  8 * res_scaled_sq < dmin^2 * gap_num^2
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


def build_3d_laplacian_c12_mod(m, k, wz_base, ms):
    z_len = 12
    n_layer = m * k
    n = z_len * n_layer
    wh = [[10000 + ms * ((31 * i + 17 * j) % 19) for j in range(k)] for i in range(m)]
    wv = [[10000 + ms * ((23 * i + 29 * j) % 23) for j in range(k)] for i in range(m)]
    L = [[0] * n for _ in range(n)]
    for z in range(z_len):
        off = z * n_layer
        for i in range(m):
            for j in range(k):
                u = off + i * k + j
                v1 = off + ((i + 1) % m) * k + j
                w1 = wh[i][j] + ms * (z * 13 + i * 3)
                L[u][u] += w1
                L[v1][v1] += w1
                L[u][v1] -= w1
                L[v1][u] -= w1
                v2 = off + i * k + ((j + 1) % k)
                w2 = wv[i][j] + ms * (z * 17 + j * 5)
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
    S3 = S * S * S
    min_abs_d = min(abs(d) for d in D_hat)
    max_row_e = 0
    for r in range(n):
        hi_c = min(n, r + 2 * bw0 + 1)
        row_e = 0
        for c in range(max(0, r - 2 * bw0), hi_c):
            s_val = 0
            for kk in range(max(0, max(r, c) - 2 * bw0), min(r, c) + 1):
                if L_hat[r][kk] != 0 and L_hat[c][kk] != 0:
                    s_val += L_hat[r][kk] * D_hat[kk] * L_hat[c][kk]
            diff = s_val - A0[r][c] * S3
            if diff < 0:
                diff = -diff
            row_e += diff
        if row_e > max_row_e:
            max_row_e = row_e
    ok = (max_row_e * (1 << 40)) < (min_abs_d * S * S)
    neg = sum(1 for d in D_hat if d < 0)
    return neg, ok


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


def main():
    if len(sys.argv) > 1:
        print("usage: verify.py")
        sys.exit(2)

    script_path = Path(__file__).resolve()
    ok_ast, viols = self_audit_ast(script_path)
    print("AST_SELF_AUDIT=" + ("PASS" if ok_ast else "FAIL") + " viols=" + str(viols))
    if not ok_ast:
        sys.exit(1)

    wpath = script_path.parent.parent.joinpath("witnesses", "c12_quartet_threshold_1e8_witnesses.json")
    raw = wpath.read_bytes()
    sha16 = hashlib.sha256(raw).hexdigest()[:16]
    print("WITNESS_SHA16=" + sha16)
    data = json.loads(raw.decode("utf-8"))
    wz_base = data["wz_base"]
    witnesses = data["witnesses"]

    L_cache = {}
    passed = 0
    for w in witnesses:
        m, k = w["grid"]
        ms = w["mod_scale"]
        idx = w["idx"]
        lo = w["lo"]
        hi = w["hi"]
        exp_pos = tuple(w["expected_pos"])
        exp_neg = tuple(w["expected_neg"])
        v = w["v_int"]
        if (m, k, ms) not in L_cache:
            L_cache[(m, k, ms)] = build_3d_laplacian_c12_mod(m, k, wz_base, ms)
        L = L_cache[(m, k, ms)]

        neg_lo, ok_lo = certified_ldl_inertia(L, lo, m, k)
        neg_hi, ok_hi = certified_ldl_inertia(L, hi, m, k)
        ok_in = ok_lo and ok_hi and (neg_lo == idx) and (neg_hi == idx + 1)

        Lv = mat_vec_int(L, v)
        vv = sum(x * x for x in v)
        lam_num = sum(Lv[r] * v[r] for r in range(len(v)))
        res_scaled_sq = sum((vv * Lv[r] - lam_num * v[r]) * (vv * Lv[r] - lam_num * v[r]) for r in range(len(v)))
        res_ok = (res_scaled_sq * 1000000 < vv * vv * vv)

        gap_lo_num = lam_num - lo * vv
        gap_hi_num = hi * vv - lam_num
        gap_num = gap_lo_num if gap_lo_num < gap_hi_num else gap_hi_num
        gap_floor = divmod(gap_num, vv)[0] if gap_num > 0 else 0

        dmin = min_edge_diff_3d_c12(v, m, k)
        margin_lhs = 8 * res_scaled_sq
        margin_rhs = dmin * dmin * gap_num * gap_num
        dk_margin_ok = (gap_num > 0) and (dmin > 0) and (margin_lhs < margin_rhs)
        margin_sq_floor = divmod(margin_rhs, margin_lhs)[0] if (margin_lhs > 0 and dk_margin_ok) else 0

        c_pos = lower_star_morse_3d_c12(v, m, k)
        c_neg = lower_star_morse_3d_c12([-x for x in v], m, k)
        morse_ok = (dmin > 0) and (c_pos == exp_pos) and (c_neg == exp_neg)

        w_ok = ok_in and res_ok and dk_margin_ok and morse_ok
        if w_ok:
            passed += 1
        print(
            "W (" + str(m) + "," + str(k) + ") ms=" + str(ms)
            + " idx=" + str(idx)
            + " neg=(" + str(neg_lo) + "," + str(neg_hi) + ")"
            + " gap_floor=" + str(gap_floor)
            + " dmin=" + str(dmin)
            + " res_lt_1e-3=" + str(res_ok)
            + " dk_margin_ok=" + str(dk_margin_ok)
            + " margin_sq_floor=" + str(margin_sq_floor)
            + " morse=" + str(c_pos) + "/" + str(c_neg)
            + " asym=" + str(c_pos != c_neg)
            + " status=" + ("PASS" if w_ok else "FAIL")
        )

    const_vec = [1] * 144
    dmin_const = min_edge_diff_3d_c12(const_vec, 4, 3)
    bad_neg, ok_bad = certified_ldl_inertia(L_cache[(4, 3, 2000)], 7277559, 4, 3)
    neg_ctrl_ok = (dmin_const == 0) and ok_bad and (bad_neg != 8)
    print("NEGATIVE_CONTROLS=" + ("PASS" if neg_ctrl_ok else "FAIL") + " dmin_const=" + str(dmin_const) + " neg_at_7277559=" + str(bad_neg))

    overall = (passed == len(witnesses)) and (len(witnesses) == 8) and neg_ctrl_ok
    print("SUMMARY passed=" + str(passed) + " total=" + str(len(witnesses)))
    print("OVERALL=" + ("PASS" if overall else "FAIL"))
    if not overall:
        sys.exit(1)


if __name__ == "__main__":
    main()
