"""Exploratory (uncertified) full-spectrum float64 sweep for C_12 large-grid
3D Morse perfection on T_{m,k} x C_12 across (6,4), (7,3), (7,4) (873 nonconstant modes).
Checks every nonconstant mode (1..n-1) at wz_base in {1e4, 1e5, 2e5, 5e5, 1e6}
for all three seam families (untwisted, half_twist, point_inv) and records counts,
profiles, and the highest mode index attaining (1,3,3,1) for both v and -v.
"""
import json
import os
import sys
import numpy as np


def build_laplacian(m, k, wh, wv, wz_base, variant):
    z_len = 12
    n_layer = m * k
    n = z_len * n_layer
    L = np.zeros((n, n), dtype=np.float64)
    for z in range(z_len):
        off = z * n_layer
        for i in range(m):
            for j in range(k):
                u = off + i * k + j
                v1 = off + ((i + 1) % m) * k + j
                w1 = float(wh[i][j] + z * 13 + i * 3)
                L[u, u] += w1
                L[v1, v1] += w1
                L[u, v1] -= w1
                L[v1, u] -= w1
                v2 = off + i * k + ((j + 1) % k)
                w2 = float(wv[i][j] + z * 17 + j * 5)
                L[u, u] += w2
                L[v2, v2] += w2
                L[u, v2] -= w2
                L[v2, u] -= w2
    half_m = m // 2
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
                wz = float(wz_base + ((z * 7 + i * 3 + j * 5) % 11))
                L[u0, u0] += wz
                L[u1, u1] += wz
                L[u0, u1] -= wz
                L[u1, u0] -= wz
    return L


def build_neighbor_tables(m, k, variant):
    z_len = 12
    n_layer = m * k
    n = z_len * n_layer
    half_m = m // 2
    axes = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]

    def nbr(z, i, j, dx, dy, dz):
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

    ax_tab = [[nbr(u // n_layer, (u % n_layer) // k, u % k, ax, ay, az) for ax, ay, az in axes] for u in range(n)]
    pair_list = []
    for p in range(6):
        ax, ay, az = axes[p]
        for q in range(p + 1, 6):
            bx, by, bz = axes[q]
            if ax * bx + ay * by + az * bz == 0:
                pair_list.append((p, q, ax + bx, ay + by, az + bz))
    diag_tab = []
    oct_tab = []
    for u in range(n):
        z, rem = divmod(u, n_layer)
        i, j = divmod(rem, k)
        diag_tab.append([(p, q, nbr(z, i, j, sx, sy, sz)) for p, q, sx, sy, sz in pair_list])
        octs = []
        for sx in (-1, 1):
            for sy in (-1, 1):
                for sz in (-1, 1):
                    pts = []
                    for dx in (0, sx):
                        for dy in (0, sy):
                            for dz in (0, sz):
                                if (dx, dy, dz) != (0, 0, 0):
                                    pts.append(nbr(z, i, j, dx, dy, dz))
                    octs.append(pts)
        oct_tab.append(octs)
    return ax_tab, diag_tab, oct_tab


def lower_star_morse(vals, n, ax_tab, diag_tab, oct_tab):
    tot0 = 0
    tot1 = 0
    tot2 = 0
    tot3 = 0
    for u in range(n):
        vu = vals[u]
        ax_u = ax_tab[u]
        V = [a_i for a_i in range(6) if vals[ax_u[a_i]] < vu]
        nv = len(V)
        if nv == 0:
            tot0 += 1
            continue
        v_mask = 0
        for a_i in V:
            v_mask |= 1 << a_i
        E = []
        for p, q, d_idx in diag_tab[u]:
            if (v_mask & (1 << p)) and (v_mask & (1 << q)) and vals[d_idx] < vu:
                E.append((p, q))
        ne = len(E)
        F = 0
        for pts in oct_tab[u]:
            ok = True
            for pt in pts:
                if vals[pt] >= vu:
                    ok = False
                    break
            if ok:
                F += 1
        if nv == 6 and ne == 12 and F == 8:
            tot3 += 1
            continue
        parent = {v: v for v in V}
        for a, b in E:
            ra, rb = a, b
            while parent[ra] != ra:
                ra = parent[ra]
            while parent[rb] != rb:
                rb = parent[rb]
            if ra != rb:
                parent[ra] = rb
        roots = set()
        for v in V:
            r = v
            while parent[r] != r:
                r = parent[r]
            roots.add(r)
        b0 = len(roots)
        b1 = b0 - (nv - ne + F)
        tot1 += b0 - 1
        tot2 += b1
    return (tot0, tot1, tot2, tot3)


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    base_dir = os.path.dirname(script_dir)
    wit_path = os.path.join(base_dir, "witnesses", "c12_large_grid_wz1e6_witnesses.json")
    with open(wit_path, "r", encoding="utf-8") as fh:
        data = json.load(fh)

    tables = {}
    for g in data["grids"]:
        m, k = g["m"], g["k"]
        for variant in ("untwisted", "half_twist", "point_inv"):
            tables[(m, k, variant)] = build_neighbor_tables(m, k, variant)

    wz_list = [10000, 100000, 200000, 500000, 1000000]
    global_max_idx = 0
    for wz_base in wz_list:
        row_profiles = {}
        row_indices = {}
        for variant in ("untwisted", "half_twist", "point_inv"):
            prof = []
            idx_by_grid = {}
            for g in data["grids"]:
                m, k, wh, wv = g["m"], g["k"], g["wh"], g["wv"]
                n = 12 * m * k
                L = build_laplacian(m, k, wh, wv, wz_base, variant)
                _, vecs = np.linalg.eigh(L)
                ax_tab, diag_tab, oct_tab = tables[(m, k, variant)]
                hits = []
                for mode_idx in range(1, n):
                    v = vecs[:, mode_idx].tolist()
                    c_pos = lower_star_morse(v, n, ax_tab, diag_tab, oct_tab)
                    if c_pos != (1, 3, 3, 1):
                        continue
                    v_neg = [-x for x in v]
                    c_neg = lower_star_morse(v_neg, n, ax_tab, diag_tab, oct_tab)
                    if c_neg == (1, 3, 3, 1):
                        hits.append(mode_idx)
                        if mode_idx > global_max_idx:
                            global_max_idx = mode_idx
                prof.append(len(hits))
                idx_by_grid[f"({m},{k})"] = hits
            row_profiles[variant] = prof
            row_indices[variant] = idx_by_grid
        print(
            f"WZ={wz_base} "
            f"untwisted={sum(row_profiles['untwisted'])}{row_profiles['untwisted']} "
            f"half_twist={sum(row_profiles['half_twist'])}{row_profiles['half_twist']} "
            f"point_inv={sum(row_profiles['point_inv'])}{row_profiles['point_inv']}"
        )
        for variant in ("untwisted", "half_twist", "point_inv"):
            print(f"  {variant}: {row_indices[variant]}")
    print(f"GLOBAL_MAX_PERFECT_INDEX={global_max_idx}")
    print(f"NO_PERFECT_MODE_ABOVE_39={'PASS' if global_max_idx <= 39 else 'FAIL'}")


if __name__ == "__main__":
    main()
