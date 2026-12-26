"""Pure-stdlib exact integer verifier for the w_{z,base} -> infinity even-parity limit
witness modes of 3D Morse-perfect modes on T_{m,k} x_sigma C_{12} across (6,4), (7,3), and (7,4).

Checks the 13 submitted lexicographic-limit witnesses (scale_psi=10^18, scale_phi=10^12):
  - untwisted:  12 [4, 4, 4] (indices {1,2,3,4}, {1,2,5,6}, {1,2,3,4})
  - half_twist:  0 [0, 0, 0] (zero even-parity limit witness modes)
  - point_inv:   1 [0, 0, 1] (only (7,4) even_idx=2)

For each witness:
  1) Exact quotient symmetry (psi constant on every sigma-orbit) and layer-averaged
     Rayleigh quotient mu_int = 12 * lambda_0 matching the integer bracket [lam0_num, lam0_num+2].
  2) Exact integer cycle-Laplacian residual check for the O(1/w_{z,base}) tie-breaker phi
     (L_{z,sigma} phi + (L_z - lambda_0 I) psi close to 0 at scale 10^12).
  3) Exact 3D octahedron lower-star link Morse counts (1, 3, 3, 1) for both +v and -v
     under the lexicographic order (psi_int, phi_int) with strict nonzero edge differences.
  4) Negative controls (constant psi -> dmin=0; zero phi tie-breaker -> dmin=0;
     witness-tamper psi[0]+1 rejected).

Note: This script certifies each of the 13 submitted witnesses individually; it does not
perform an exhaustive completeness enumeration across all 129 quotient modes.

CLI usage:
  python3 -I -S -B -W error evidence/verify.py
  python3 -I -S -B -W error evidence/verify.py --negative
  python3 -I -S -B -W error evidence/verify.py --tamper
Unknown flags are rejected with exit code 2.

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


def build_sigma_perm(m, k, variant):
    b = m * k
    half_m = divmod(m, 2)[0]
    p = [0] * b
    for i in range(m):
        for j in range(k):
            u = i * k + j
            if variant == "untwisted":
                ni, nj = i, j
            elif variant == "half_twist":
                ni, nj = (i + half_m) % m, j
            elif variant == "point_inv":
                ni, nj = (m - 1 - i) % m, (k - 1 - j) % k
            p[u] = ni * k + nj
    return p


def build_layer_laplacians(m, k, wh, wv):
    b = m * k
    Lz_list = []
    Lsum = [[0] * b for _ in range(b)]
    for z in range(12):
        Lz = [[0] * b for _ in range(b)]
        for i in range(m):
            for j in range(k):
                u = i * k + j
                v1 = ((i + 1) % m) * k + j
                w1 = wh[i][j] + z * 13 + i * 3
                Lz[u][u] += w1
                Lz[v1][v1] += w1
                Lz[u][v1] -= w1
                Lz[v1][u] -= w1
                Lsum[u][u] += w1
                Lsum[v1][v1] += w1
                Lsum[u][v1] -= w1
                Lsum[v1][u] -= w1
                v2 = i * k + ((j + 1) % k)
                w2 = wv[i][j] + z * 17 + j * 5
                Lz[u][u] += w2
                Lz[v2][v2] += w2
                Lz[u][v2] -= w2
                Lz[v2][u] -= w2
                Lsum[u][u] += w2
                Lsum[v2][v2] += w2
                Lsum[u][v2] -= w2
                Lsum[v2][u] -= w2
        Lz_list.append(Lz)
    return Lz_list, Lsum


def mat_vec_int(A, v):
    return [sum(A[i][j] * v[j] for j in range(len(v)) if A[i][j] != 0) for i in range(len(A))]


def min_edge_diff_c12(vals, m, k, variant):
    z_len = 12
    n_layer = m * k
    half_m = divmod(m, 2)[0]
    dmin = None
    for z in range(z_len):
        off = z * n_layer
        for i in range(m):
            for j in range(k):
                u = off + i * k + j
                nbrs = [
                    off + ((i + 1) % m) * k + j,
                    off + i * k + ((j + 1) % k),
                ]
                nz = (z + 1) % z_len
                if z == z_len - 1:
                    if variant == "untwisted":
                        ni, nj = i, j
                    elif variant == "half_twist":
                        ni, nj = (i + half_m) % m, j
                    elif variant == "point_inv":
                        ni, nj = (m - 1 - i) % m, (k - 1 - j) % k
                else:
                    ni, nj = i, j
                nbrs.append(nz * n_layer + ni * k + nj)
                for w in nbrs:
                    d = abs(vals[u] - vals[w])
                    if dmin is None or d < dmin:
                        dmin = d
    return dmin


def lower_star_morse_3d_c12(vals, m, k, variant):
    z_len = 12
    n_layer = m * k
    n = z_len * n_layer
    half_m = divmod(m, 2)[0]

    def v_id(z, i, j):
        zz = z % z_len
        if z >= z_len:
            if variant == "half_twist":
                i = (i + half_m) % m
            elif variant == "point_inv":
                i = (m - 1 - i) % m
                j = (k - 1 - j) % k
        return zz * n_layer + (i % m) * k + (j % k)

    adj = [set() for _ in range(n)]
    tris = set()
    tets = set()
    for z in range(z_len):
        for i in range(m):
            for j in range(k):
                c000 = v_id(z, i, j)
                c100 = v_id(z, i + 1, j)
                c010 = v_id(z, i, j + 1)
                c110 = v_id(z, i + 1, j + 1)
                c001 = v_id(z + 1, i, j)
                c101 = v_id(z + 1, i + 1, j)
                c011 = v_id(z + 1, i, j + 1)
                c111 = v_id(z + 1, i + 1, j + 1)
                cube_tets = (
                    (c000, c100, c110, c111),
                    (c000, c100, c101, c111),
                    (c000, c010, c110, c111),
                    (c000, c010, c011, c111),
                    (c000, c001, c101, c111),
                    (c000, c001, c011, c111),
                )
                for t in cube_tets:
                    st = tuple(sorted(t))
                    tets.add(st)
                    a, b, c, d = st
                    tris.add((a, b, c))
                    tris.add((a, b, d))
                    tris.add((a, c, d))
                    tris.add((b, c, d))
                    for x, y in ((a, b), (a, c), (a, d), (b, c), (b, d), (c, d)):
                        adj[x].add(y)
                        adj[y].add(x)

    inc_tris = [[] for _ in range(n)]
    for t in tris:
        a, b, c = t
        top = max(t, key=lambda x: (vals[x], x))
        inc_tris[top].append((a, b, c))
    inc_tets = [[] for _ in range(n)]
    for q in tets:
        top = max(q, key=lambda x: (vals[x], x))
        inc_tets[top].append(q)

    c0 = c1 = c2 = c3 = 0
    for u in range(n):
        key_u = (vals[u], u)
        lk_v = [w for w in adj[u] if (vals[w], w) < key_u]
        if not lk_v:
            c0 += 1
            continue
        lk_set = set(lk_v)
        lk_e = []
        for t in inc_tris[u]:
            pair = tuple(x for x in t if x != u)
            if len(pair) == 2 and pair[0] in lk_set and pair[1] in lk_set:
                lk_e.append(pair)
        lk_f = []
        for q in inc_tets[u]:
            tri = tuple(x for x in q if x != u)
            if len(tri) == 3:
                lk_f.append(tri)
        parent = {x: x for x in lk_v}

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in lk_e:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb
        b0 = len({find(x) for x in lk_v})
        chi = len(lk_v) - len(lk_e) + len(lk_f)
        if b0 == 1 and len(lk_f) > 0 and chi == 2:
            if len(lk_v) == len(adj[u]):
                c3 += 1
                continue
        b2 = 0
        b1 = b0 + b2 - chi
        if b0 > 1:
            c1 += b0 - 1
        if b1 > 0:
            c2 += b1
    return (c0, c1, c2, c3)


def check_witness_algebra(m, k, p, Lz_list, Lsum, mu_num, psi, phi):
    b = m * k
    scale_psi = 1000000000000000000
    scale_phi = 1000000000000
    sym_ok = all(psi[u] == psi[p[u]] for u in range(b))
    Lpsi = mat_vec_int(Lsum, psi)
    norm_psi2 = sum(x * x for x in psi)
    ray_num = sum(Lpsi[u] * psi[u] for u in range(b))
    rq_ok = (mu_num * norm_psi2 <= ray_num) and (ray_num <= (mu_num + 2) * norm_psi2)
    max_res = 0
    for z in range(12):
        Lz_psi = mat_vec_int(Lz_list[z], psi)
        zp = (z - 1) % 12
        zn = (z + 1) % 12
        for u in range(b):
            up = p.index(u) if z == 0 else u
            un = p[u] if z == 11 else u
            lphi = 2 * phi[z * b + u] - phi[zp * b + up] - phi[zn * b + un]
            rhs_scaled = -(12 * Lz_psi[u] - mu_num * psi[u])
            diff = abs(12 * lphi * scale_psi - rhs_scaled * scale_phi)
            if diff > max_res:
                max_res = diff
    tie_ok = max_res <= 2 * max(abs(x) for x in psi) * scale_phi + 24 * scale_psi
    return sym_ok, rq_ok, tie_ok


def check_single_witness(m, k, variant, p, Lz_list, Lsum, mu_num, psi, phi):
    b = m * k
    sym_ok, rq_ok, tie_ok = check_witness_algebra(m, k, p, Lz_list, Lsum, mu_num, psi, phi)
    max_phi = max(abs(x) for x in phi)
    b_shift = 1
    while b_shift <= max_phi * 100:
        b_shift *= 10
    v_comb = [psi[u] * b_shift + phi[z * b + u] for z in range(12) for u in range(b)]
    dmin = min_edge_diff_c12(v_comb, m, k, variant)
    cp = lower_star_morse_3d_c12(v_comb, m, k, variant)
    cn = lower_star_morse_3d_c12([-x for x in v_comb], m, k, variant)
    morse_ok = (dmin > 0) and (cp == (1, 3, 3, 1)) and (cn == (1, 3, 3, 1))
    return sym_ok, rq_ok, tie_ok, morse_ok, dmin


def parse_args(argv):
    allowed = {"--negative", "--tamper"}
    if len(argv) > 1:
        for arg in argv[1:]:
            if arg not in allowed:
                sys.stderr.write("ERROR: unknown CLI argument: " + arg + "\n")
                sys.exit(2)
    return set(argv[1:])


def main():
    flags = parse_args(sys.argv)
    tamper_mode = "--tamper" in flags
    negative_mode = "--negative" in flags

    script_path = os.path.abspath(__file__)
    ast_ok, ast_viols = self_audit_ast(script_path)
    print("AST_SELF_AUDIT=" + ("PASS" if ast_ok else "FAIL"), "viols=" + str(ast_viols))
    if not ast_ok:
        sys.exit(1)

    base_dir = os.path.dirname(os.path.dirname(script_path))
    wit_path = os.path.join(base_dir, "witnesses", "c12_quotient_limit_witnesses.json")
    with open(wit_path, "rb") as fh:
        raw = fh.read()
    wit_sha16 = hashlib.sha256(raw).hexdigest()[:16]
    print("WITNESS_SHA16=" + wit_sha16)
    data = json.loads(raw.decode("utf-8"))

    if negative_mode:
        n64 = 12 * 6 * 4
        dmin_const = min_edge_diff_c12([1] * n64, 6, 4, "untwisted")
        dmin_zero_phi = min_edge_diff_c12([(u % 24) + 1 for u in range(n64)], 6, 4, "untwisted")
        print("NEGATIVE_MODE=EXPECTED_REJECT", "dmin_const=", dmin_const, "dmin_zero_phi=", dmin_zero_phi)
        sys.exit(1)

    counts = {"untwisted": [], "half_twist": [], "point_inv": []}
    all_ok = True
    n_wit = 0
    tamper_rejected = False
    tamper_checked = False

    for g in data["grids"]:
        m, k, wh, wv = g["m"], g["k"], g["wh"], g["wv"]
        Lz_list, Lsum = build_layer_laplacians(m, k, wh, wv)
        for variant in ("untwisted", "half_twist", "point_inv"):
            p = build_sigma_perm(m, k, variant)
            wlist = g["variants"][variant]
            counts[variant].append(len(wlist))
            for w in wlist:
                n_wit += 1
                idx = w["even_idx"]
                mu_num = w["lam0_num"]
                psi = list(w["psi_int"])
                phi = list(w["phi_int"])
                if tamper_mode and n_wit == 1:
                    psi[0] += 10000000000000000
                sym_ok, rq_ok, tie_ok, morse_ok, dmin = check_single_witness(
                    m, k, variant, p, Lz_list, Lsum, mu_num, psi, phi
                )
                row_ok = sym_ok and rq_ok and tie_ok and morse_ok
                if not row_ok:
                    all_ok = False
                if (not tamper_checked) and variant == "point_inv":
                    tamper_checked = True
                    t_psi = list(w["psi_int"])
                    t_psi[0] += 1
                    t_sym, t_rq, t_tie = check_witness_algebra(m, k, p, Lz_list, Lsum, mu_num, t_psi, phi)
                    tamper_rejected = not (t_sym and t_rq and t_tie)
                print(
                    "WIT", m, k, variant, idx,
                    "sym=", sym_ok,
                    "rq=", rq_ok,
                    "tie=", tie_ok,
                    "morse=", morse_ok,
                    "dmin_gt0=", (dmin > 0),
                )

    print("PROFILES", counts)
    tot_u = sum(counts["untwisted"])
    tot_h = sum(counts["half_twist"])
    tot_p = sum(counts["point_inv"])
    print("TOTALS untwisted=" + str(tot_u) + " half_twist=" + str(tot_h) + " point_inv=" + str(tot_p))

    n64 = 12 * 6 * 4
    dmin_const = min_edge_diff_c12([1] * n64, 6, 4, "untwisted")
    dmin_zero_phi = min_edge_diff_c12([(u % 24) + 1 for u in range(n64)], 6, 4, "untwisted")
    neg_ok = (dmin_const == 0) and (dmin_zero_phi == 0)
    print("NEGATIVE_CONTROLS=" + ("PASS" if neg_ok else "FAIL"), "dmin_const=", dmin_const, "dmin_zero_phi=", dmin_zero_phi)
    print("WITNESS_TAMPER_REJECT=" + ("PASS" if tamper_rejected else "FAIL"))

    order_ok = (
        counts["untwisted"] == [4, 4, 4]
        and counts["half_twist"] == [0, 0, 0]
        and counts["point_inv"] == [0, 0, 1]
        and n_wit == 13
    )
    print("ORDER_CHECK=" + ("PASS" if order_ok else "FAIL"))
    overall = all_ok and neg_ok and tamper_rejected and order_ok
    print("OVERALL=" + ("PASS" if overall else "FAIL"))
    if not overall:
        sys.exit(1)


if __name__ == "__main__":
    main()
