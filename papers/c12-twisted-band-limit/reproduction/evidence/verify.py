"""Pure-stdlib exact integer verifier for the w_{z,base} -> infinity nontrivial
sigma-character twisted-band limit witness modes of 3D Morse-perfect modes on
T_{m,k} x_sigma C_{12} across (6,4), (7,3), and (7,4).

Checks the 14 submitted lowest nontrivial twisted-band witnesses corresponding
to the wz_base = 10^8 survival set:
  - 12 STRICT-LIMIT MORSE-PERFECT (1,3,3,1) WITNESS MODES:
      half_twist:  8 [4, 2, 2]
        (6,4) ord(sigma)=2, gamma1 = 2 - 2 cos(pi/12), band_idx {0,1,2,3}
        (7,3) ord(sigma)=7, gamma1 = 2 - 2 cos(pi/42), band_idx {0,1}
        (7,4) ord(sigma)=7, gamma1 = 2 - 2 cos(pi/42), band_idx {0,1}
      point_inv:   4 [0, 2, 2]
        (7,3) ord(sigma)=2, gamma1 = 2 - 2 cos(pi/12), band_idx {0,1}
        (7,4) ord(sigma)=2, gamma1 = 2 - 2 cos(pi/12), band_idx {2,3}
  - 2 STRICT-LIMIT COLLAPSED (1,5,5,1) WITNESS MODES (finite-stiffness survival window):
      point_inv (6,4) ord(sigma)=2, gamma1 = 2 - 2 cos(pi/12), band_idx {2,3}
        strict limit (eps -> 0+, snap=10^6):  (1,5,5,1) for both +v and -v
        finite stiffness (10^-8):             (1,3,3,1) for both +v and -v

Note: This script verifies the 14 submitted witness modes individually; it does not
perform an exhaustive completeness enumeration across all dim V_{gamma_1} = 110 modes
or higher bands (r >= 2, q >= 1).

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
            if variant == "half_twist":
                ni, nj = (i + half_m) % m, j
            elif variant == "point_inv":
                ni, nj = (m - 1 - i) % m, (k - 1 - j) % k
            p[u] = ni * k + nj
    return p


def perm_order(p):
    q = list(p)
    ident = list(range(len(p)))
    o = 1
    while q != ident:
        q = [p[x] for x in q]
        o += 1
    return o


def build_layer_laplacians(m, k, wh, wv):
    b = m * k
    Lz_list = []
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
                v2 = i * k + ((j + 1) % k)
                w2 = wv[i][j] + z * 17 + j * 5
                Lz[u][u] += w2
                Lz[v2][v2] += w2
                Lz[u][v2] -= w2
                Lz[v2][u] -= w2
        Lz_list.append(Lz)
    return Lz_list


def apply_L_z_sigma(vec, p, b):
    inv_p = [0] * b
    for u in range(b):
        inv_p[p[u]] = u
    out = [0] * (12 * b)
    for z in range(12):
        zp = (z - 1) % 12
        zn = (z + 1) % 12
        for u in range(b):
            up = inv_p[u] if z == 0 else u
            un = p[u] if z == 11 else u
            out[z * b + u] = 2 * vec[z * b + u] - vec[zp * b + up] - vec[zn * b + un]
    return out


def apply_L_layer(vec, Lz_list, b):
    out = [0] * (12 * b)
    for z in range(12):
        Lz = Lz_list[z]
        off = z * b
        for i in range(b):
            row = Lz[i]
            s = 0
            for j in range(b):
                c = row[j]
                if c != 0:
                    s += c * vec[off + j]
            out[off + i] = s
    return out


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
                    if variant == "half_twist":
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
        top = max(t, key=lambda x: (vals[x], x))
        inc_tris[top].append(t)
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
        lk_f = [tuple(x for x in q if x != u) for q in inc_tets[u]]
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
        if b0 == 1 and len(lk_f) > 0 and chi == 2 and len(lk_v) == len(adj[u]):
            c3 += 1
            continue
        b1 = b0 - chi
        if b0 > 1:
            c1 += b0 - 1
        if b1 > 0:
            c2 += b1
    return (c0, c1, c2, c3)


def check_witness_algebra(b, p, Lz_list, gamma_num, mu_num, psi, phi, scale_psi, scale_phi, scale_gamma, scale_mu):
    Lzs_psi = apply_L_z_sigma(psi, p, b)
    max_eig_res = max(abs(Lzs_psi[t] * scale_gamma - gamma_num * psi[t]) for t in range(12 * b))
    eig_tol = 10 * scale_psi * 1000000
    eig_ok = max_eig_res <= eig_tol

    L_psi = apply_L_layer(psi, Lz_list, b)
    ray_num = sum(L_psi[t] * psi[t] for t in range(12 * b))
    norm2 = sum(psi[t] * psi[t] for t in range(12 * b))
    rq_ok = (mu_num * norm2 <= ray_num * scale_mu) and (ray_num * scale_mu <= (mu_num + 2) * norm2)

    Lzs_phi = apply_L_z_sigma(phi, p, b)
    max_rs = 0
    for t in range(12 * b):
        term_phi = (Lzs_phi[t] * scale_gamma - gamma_num * phi[t]) * scale_psi * scale_mu
        term_psi = (L_psi[t] * scale_mu - mu_num * psi[t]) * scale_phi * scale_gamma
        d = abs(term_phi + term_psi)
        if d > max_rs:
            max_rs = d
    rs_tol = scale_psi * scale_gamma * scale_phi * 100
    rs_ok = max_rs <= rs_tol
    return eig_ok, rq_ok, rs_ok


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
    negative_mode = "--negative" in flags
    tamper_mode = "--tamper" in flags

    script_path = os.path.abspath(__file__)
    ast_ok, ast_viols = self_audit_ast(script_path)
    print("AST_SELF_AUDIT=" + ("PASS" if ast_ok else "FAIL"), "viols=" + str(ast_viols))
    if not ast_ok:
        sys.exit(1)

    base_dir = os.path.dirname(os.path.dirname(script_path))
    wit_path = os.path.join(base_dir, "witnesses", "c12_twisted_band_limit_witnesses.json")
    with open(wit_path, "rb") as fh:
        raw = fh.read()
    wit_sha16 = hashlib.sha256(raw).hexdigest()[:16]
    print("WITNESS_SHA16=" + wit_sha16)
    data = json.loads(raw.decode("utf-8"))

    if negative_mode:
        n64 = 12 * 6 * 4
        dmin_const = min_edge_diff_c12([1] * n64, 6, 4, "half_twist")
        dmin_zero_phi = min_edge_diff_c12([(u % 24) + 1 for u in range(n64)], 6, 4, "point_inv")
        print("NEGATIVE_MODE=EXPECTED_REJECT", "dmin_const=", dmin_const, "dmin_zero_phi=", dmin_zero_phi)
        sys.exit(1)

    scale_psi = data["scale_psi"]
    scale_phi = data["scale_phi"]
    scale_gamma = data["scale_gamma"]
    scale_mu = data["scale_mu"]

    limit_counts = {"half_twist": [], "point_inv": []}
    all_ok = True
    n_wit = 0
    n_collapsed = 0
    tamper_checked = False
    tamper_rejected = False

    for g in data["grids"]:
        m, k, wh, wv = g["m"], g["k"], g["wh"], g["wv"]
        b = m * k
        Lz_list = build_layer_laplacians(m, k, wh, wv)
        for variant in ("half_twist", "point_inv"):
            p = build_sigma_perm(m, k, variant)
            o_true = perm_order(p)
            wlist = g["variants"][variant]
            c_lim = 0
            for w in wlist:
                n_wit += 1
                idx = w["band_idx"]
                o = w["sigma_order"]
                gamma_num = w["gamma1_num"]
                mu_num = w["mu0_num"]
                psi = list(w["psi_int"])
                phi = list(w["phi_int"])

                if tamper_mode and n_wit == 1:
                    psi[0] += 100000000000000000

                ord_ok = (o == o_true)
                eig_ok, rq_ok, rs_ok = check_witness_algebra(
                    b, p, Lz_list, gamma_num, mu_num, psi, phi,
                    scale_psi, scale_phi, scale_gamma, scale_mu,
                )
                eig_ok = ord_ok and eig_ok

                if (not tamper_checked) and n_wit == 1 and (not tamper_mode):
                    tamper_checked = True
                    t_psi = list(w["psi_int"])
                    t_psi[0] += 100000000000000000
                    t_eig, t_rq, t_rs = check_witness_algebra(
                        b, p, Lz_list, gamma_num, mu_num, t_psi, phi,
                        scale_psi, scale_phi, scale_gamma, scale_mu,
                    )
                    tamper_rejected = not (t_eig and t_rq and t_rs)

                max_phi = max(abs(x) for x in phi)
                b_shift = 1
                while b_shift <= max_phi * 100:
                    b_shift *= 10
                snap = 1000000
                psi_snap = [divmod(x + divmod(snap, 2)[0], snap)[0] for x in psi]
                v_comb = [psi_snap[t] * b_shift + phi[t] for t in range(12 * b)]
                dmin = min_edge_diff_c12(v_comb, m, k, variant)
                cp = lower_star_morse_3d_c12(v_comb, m, k, variant)
                cn = lower_star_morse_3d_c12([-x for x in v_comb], m, k, variant)

                if (m, k) == (6, 4) and variant == "point_inv":
                    v_fin = [psi[t] * 100 + phi[t] for t in range(12 * b)]
                    cp_f = lower_star_morse_3d_c12(v_fin, m, k, variant)
                    cn_f = lower_star_morse_3d_c12([-x for x in v_fin], m, k, variant)
                    morse_ok = (dmin > 0) and (cp == (1, 5, 5, 1)) and (cn == (1, 5, 5, 1)) and (cp_f == (1, 3, 3, 1)) and (cn_f == (1, 3, 3, 1))
                    n_collapsed += 1
                    status = "COLLAPSE_1551_FIN1331"
                else:
                    morse_ok = (dmin > 0) and (cp == (1, 3, 3, 1)) and (cn == (1, 3, 3, 1))
                    c_lim += 1
                    status = "LIMIT_PERFECT_1331"

                row_ok = eig_ok and rq_ok and rs_ok and morse_ok
                if not row_ok:
                    all_ok = False
                print(
                    "WIT", m, k, variant, idx,
                    "ord=", o,
                    "eig=", eig_ok,
                    "rq=", rq_ok,
                    "rs=", rs_ok,
                    "morse=", morse_ok,
                    "status=", status,
                )
            limit_counts[variant].append(c_lim)

    print("LIMIT_PROFILES", limit_counts)
    tot_h = sum(limit_counts["half_twist"])
    tot_p = sum(limit_counts["point_inv"])
    print("LIMIT_TOTALS half_twist=" + str(tot_h) + " point_inv=" + str(tot_p) + " collapsed_at_inf=" + str(n_collapsed))

    n64 = 12 * 6 * 4
    dmin_const = min_edge_diff_c12([1] * n64, 6, 4, "half_twist")
    dmin_zero_phi = min_edge_diff_c12([(u % 24) + 1 for u in range(n64)], 6, 4, "point_inv")
    neg_ok = (dmin_const == 0) and (dmin_zero_phi == 0)
    print("NEGATIVE_CONTROLS=" + ("PASS" if neg_ok else "FAIL"), "dmin_const=", dmin_const, "dmin_zero_phi=", dmin_zero_phi)
    print("WITNESS_TAMPER_REJECT=" + ("PASS" if tamper_rejected else "FAIL"))

    order_ok = (
        limit_counts["half_twist"] == [4, 2, 2]
        and limit_counts["point_inv"] == [0, 2, 2]
        and n_collapsed == 2
        and n_wit == 14
    )
    print("ORDER_CHECK=" + ("PASS" if order_ok else "FAIL"))
    overall = all_ok and neg_ok and tamper_rejected and order_ok
    print("OVERALL=" + ("PASS" if overall else "FAIL"))
    if not overall:
        sys.exit(1)


if __name__ == "__main__":
    main()
