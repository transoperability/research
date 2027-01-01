"""Exploratory float64 full-spectrum reproduction script for Table 2.

Separated from the exact integer verifier (evidence/verify.py).
Builds the C_12 half-twisted 3D weighted graph Laplacian with the exact same
weight formulas and Robins-Wood-Sheppard (2011) 3D cubical lower-star link
Morse rule as evidence/verify.py, computes ||L_xy||_2, quartet Morse counts
(v and -v), mode idx_0+4 Morse count, measured quartet-to-next-mode gap,
and uniform-weight competitor gap prediction Delta.
"""
import math
import numpy as np


def build_laplacians(m, k, wz_base=100000000):
    z_len = 12
    n_layer = m * k
    n = z_len * n_layer
    wh = [[10000 + ((31 * i + 17 * j) % 19) for j in range(k)] for i in range(m)]
    wv = [[10000 + ((23 * i + 29 * j) % 23) for j in range(k)] for i in range(m)]
    L_xy = np.zeros((n, n), dtype=np.float64)
    L_z = np.zeros((n, n), dtype=np.float64)
    wh_sum = 0.0
    wv_sum = 0.0
    for z in range(z_len):
        off = z * n_layer
        for i in range(m):
            for j in range(k):
                u = off + i * k + j
                v1 = off + ((i + 1) % m) * k + j
                w1 = wh[i][j] + z * 13 + i * 3
                L_xy[u, u] += w1
                L_xy[v1, v1] += w1
                L_xy[u, v1] -= w1
                L_xy[v1, u] -= w1
                wh_sum += w1
                v2 = off + i * k + ((j + 1) % k)
                w2 = wv[i][j] + z * 17 + j * 5
                L_xy[u, u] += w2
                L_xy[v2, v2] += w2
                L_xy[u, v2] -= w2
                L_xy[v2, u] -= w2
                wv_sum += w2
    half_m = m // 2
    for z in range(z_len):
        nz = (z + 1) % z_len
        for i in range(m):
            for j in range(k):
                ni = (i + half_m) % m if z == z_len - 1 else i
                u0 = z * n_layer + i * k + j
                u1 = nz * n_layer + ni * k + j
                wz = wz_base + ((z * 7 + i * 3 + j * 5) % 11)
                L_z[u0, u0] += wz
                L_z[u1, u1] += wz
                L_z[u0, u1] -= wz
                L_z[u1, u0] -= wz
    return L_xy + L_z, L_xy, wh_sum / n, wv_sum / n


def lower_star_morse_3d_c12(vals, m, k):
    """Robins-Wood-Sheppard (2011) 3D cubical lower-star link Morse counts."""
    z_len = 12
    n_layer = m * k
    n = z_len * n_layer
    half_m = m // 2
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


def delta_pred(m, k, wbar_h, wbar_v):
    dy = wbar_v * 4.0 * math.sin(math.pi / k) ** 2
    if m == 4:
        return dy
    dx = wbar_h * (4.0 * math.sin(3.0 * math.pi / m) ** 2 - 4.0 * math.sin(math.pi / m) ** 2)
    return min(dy, dx)


def main():
    certified_grids = [(4, 3), (4, 4), (6, 3)]
    table2_grids = [
        (6, 4), (6, 5), (8, 3), (8, 4), (10, 3), (12, 3), (8, 5), (10, 4),
        (12, 4), (10, 5), (14, 4), (16, 3),
    ]
    print("grid   n   idx0  ||Lxy||_2   gap_meas  delta_pred  quartet_counts(v)                      mode_idx0+4")
    for m, k in certified_grids + table2_grids:
        L, L_xy, wh_bar, wv_bar = build_laplacians(m, k)
        n = 12 * m * k
        idx0 = (m * k) // 2
        lxy_norm = float(np.linalg.eigvalsh(L_xy)[-1])
        evals, evecs = np.linalg.eigh(L)
        gap_meas = float(evals[idx0 + 4] - evals[idx0 + 3])
        dp = delta_pred(m, k, wh_bar, wv_bar)
        q_counts = []
        for idx in range(idx0, idx0 + 4):
            v = evecs[:, idx]
            c_pos = lower_star_morse_3d_c12(v, m, k)
            c_neg = lower_star_morse_3d_c12(-v, m, k)
            if c_pos != c_neg:
                q_counts.append(f"{idx}:{c_pos}/{c_neg}")
            else:
                q_counts.append(str(c_pos))
        c4 = lower_star_morse_3d_c12(evecs[:, idx0 + 4], m, k)
        print(f"({m:2d},{k}) {n:3d} {idx0:3d}  {lxy_norm:9.1f}  {gap_meas:9.1f}  {dp:10.1f}  {','.join(q_counts):38s} {c4}")


if __name__ == "__main__":
    main()
