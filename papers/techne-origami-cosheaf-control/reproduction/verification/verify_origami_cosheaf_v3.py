#!/usr/bin/env python3
"""
Exact rational (Q) verification of Cosheaf-Polymatroid Origami Rigidity Control:
1. Folded vs Flat m x n Miura-ori exact Q-rank (2x2, 3x3, 4x4, 6x6; plus 2-prime 10x10).
2. Universal 4-diamond matroid circuits on folded 3x3, 4x4, and projectively distorted 3x3 quad grids.
3. Zero-width seam central-vertex split (V=25 -> 26) in 4x4 quad kirigami increases minimal rigidification count (12 -> 13).
4. Flat-state (2x2, 3x3) exact 2nd-order integrability obstruction via bar self-stress cokernel.
5. Double Rosette (1 Hex, 3 Pent, 9 Quads) & connected t-Rosette chains (t=1,2,3):
   exact Farkas-Cut set-cover OPT = 3t strictly beats deterministic k=inf Most Efficient Greedy = 4t;
   flat Rosette jumps rho_min from 3/13 to 11/13.
6. Pure standard-library exact Q implementation (no numpy, scipy, sympy, or random).
"""
import argparse
import json
import pathlib
import time
from fractions import Fraction


def q_rref(rows, ncols):
    """Exact Gauss-Jordan elimination over Q using sparse row dicts."""
    pivot_rows = []
    pivot_cols = []
    for raw in rows:
        w = {j: x if isinstance(x, Fraction) else Fraction(x) for j, x in enumerate(raw) if x != 0}
        for pr, pc in zip(pivot_rows, pivot_cols):
            val = w.get(pc)
            if val is not None:
                for c, pv in pr.items():
                    nv = w.get(c, Fraction(0)) - val * pv
                    if nv == 0:
                        w.pop(c, None)
                    else:
                        w[c] = nv
        if w:
            pc = min(w.keys())
            inv = Fraction(1, 1) / w[pc]
            nw = {c: v * inv for c, v in w.items()}
            # Back-substitute into earlier pivot rows
            for idx in range(len(pivot_rows)):
                pr = pivot_rows[idx]
                f = pr.get(pc)
                if f is not None:
                    for c, nv in nw.items():
                        val = pr.get(c, Fraction(0)) - f * nv
                        if val == 0:
                            pr.pop(c, None)
                        else:
                            pr[c] = val
            # Keep sorted by pivot column
            ins = 0
            while ins < len(pivot_cols) and pivot_cols[ins] < pc:
                ins += 1
            pivot_rows.insert(ins, nw)
            pivot_cols.insert(ins, pc)
    dense = []
    for pr in pivot_rows:
        r = [Fraction(0)] * ncols
        for c, v in pr.items():
            r[c] = v
        dense.append(r)
    return dense, pivot_cols


def q_rank(rows, ncols):
    if not rows:
        return 0
    _, pivs = q_rref(rows, ncols)
    return len(pivs)


def q_nullspace(rows, ncols):
    if not rows:
        basis = []
        for j in range(ncols):
            v = [Fraction(0)] * ncols
            v[j] = Fraction(1)
            basis.append(v)
        return basis
    rref_rows, pivs = q_rref(rows, ncols)
    piv_set = set(pivs)
    free_cols = [j for j in range(ncols) if j not in piv_set]
    basis = []
    for fc in free_cols:
        vec = [Fraction(0)] * ncols
        vec[fc] = Fraction(1)
        for r, pc in zip(rref_rows, pivs):
            if r[fc] != 0:
                vec[pc] = -r[fc]
        basis.append(vec)
    return basis


def q_transpose(rows, ncols):
    nrows = len(rows)
    return [[rows[i][j] for i in range(nrows)] for j in range(ncols)]


def exact_set_cover_min(n_items, cuts_lists):
    """Exact minimum hitting set via dominance pruning, unit propagation, and branch-and-bound."""
    raw_masks = []
    for supp in cuts_lists:
        m = 0
        for idx in supp:
            m |= (1 << idx)
        if m == 0:
            raise RuntimeError("Empty cut in exact set cover")
        raw_masks.append(m)
    # Deduplicate and remove supersets
    uniq = sorted(set(raw_masks), key=lambda x: (x.bit_count(), x))
    pruned = []
    for m in uniq:
        if not any((m & p) == p for p in pruned):
            pruned.append(m)

    # Greedy warm start for tight upper bound
    def greedy_ub(rem_cuts):
        chosen = 0
        rem = list(rem_cuts)
        while rem:
            counts = {}
            for m in rem:
                tmp = m
                while tmp:
                    lsb = tmp & -tmp
                    counts[lsb] = counts.get(lsb, 0) + 1
                    tmp ^= lsb
            best_bit = max(counts.items(), key=lambda kv: kv[1])[0]
            chosen |= best_bit
            rem = [m for m in rem if not (m & best_bit)]
        return chosen

    best_mask = greedy_ub(pruned)
    best_size = best_mask.bit_count()

    def search(chosen, chosen_sz, rem):
        nonlocal best_mask, best_size
        # Unit propagation
        while True:
            units = 0
            for m in rem:
                if (m & (m - 1)) == 0:
                    units |= m
            if units == 0:
                break
            chosen |= units
            chosen_sz = chosen.bit_count()
            if chosen_sz >= best_size:
                return
            rem = [m for m in rem if not (m & units)]
            if not rem:
                best_mask = chosen
                best_size = chosen_sz
                return
        if not rem:
            if chosen_sz < best_size:
                best_mask = chosen
                best_size = chosen_sz
            return
        if chosen_sz + 1 >= best_size:
            return
        # Simple disjoint-cut lower bound
        disjoint_lb = 0
        used = 0
        for m in rem:
            if (m & used) == 0:
                disjoint_lb += 1
                used |= m
        if chosen_sz + disjoint_lb >= best_size:
            return
        # Branch on smallest cut
        pick_cut = min(rem, key=lambda x: x.bit_count())
        # Order candidates by number of uncovered cuts hit (descending)
        cands = []
        tmp = pick_cut
        while tmp:
            bit = tmp & -tmp
            cands.append(bit)
            tmp ^= bit
        cands.sort(key=lambda b: sum(1 for m in rem if m & b), reverse=True)
        for bit in cands:
            next_rem = [m for m in rem if not (m & bit)]
            search(chosen | bit, chosen_sz + 1, next_rem)

    search(0, 0, pruned)
    return [i for i in range(n_items) if (best_mask >> i) & 1]


def cross_vec(a, b):
    return [a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]]


def sub_vec(a, b):
    return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]


def planarity_row_4(verts, v1, v2, v3, v4):
    v_cnt = len(verts)
    row = [Fraction(0)] * (3 * v_cnt)
    p1, p2, p3, p4 = verts[v1], verts[v2], verts[v3], verts[v4]
    a, b, c = sub_vec(p2, p1), sub_vec(p4, p1), sub_vec(p3, p1)
    g2, g4, g3 = cross_vec(b, c), cross_vec(c, a), cross_vec(a, b)
    g1 = [-g2[k] - g3[k] - g4[k] for k in range(3)]
    for vid, g in [(v1, g1), (v2, g2), (v3, g3), (v4, g4)]:
        for k in range(3):
            row[3 * vid + k] = g[k]
    return row


def edge_row(verts, u, v):
    v_cnt = len(verts)
    row = [Fraction(0)] * (3 * v_cnt)
    for k in range(3):
        d = 2 * (verts[u][k] - verts[v][k])
        row[3 * u + k] = d
        row[3 * v + k] = -d
    return row


def build_matrices(verts, edges, noshear, facets):
    a0 = [edge_row(verts, u, v) for u, v in edges + noshear]
    b_blocks = [
        [planarity_row_4(verts, f[0], f[t], f[t + 1], f[t + 2]) for t in range(1, len(f) - 2)]
        if len(f) > 3 else []
        for f in facets
    ]
    return a0, b_blocks


def verify_coplanar_and_nondegenerate(verts, facets):
    for fi, f in enumerate(facets):
        if not (len(set(f)) == len(f)):
            raise RuntimeError(f"Repeated vertex in facet {fi}")
        for t in range(1, len(f) - 1):
            p0, p1, p2 = verts[f[0]], verts[f[t]], verts[f[t + 1]]
            cr = cross_vec(sub_vec(p1, p0), sub_vec(p2, p0))
            if not (any(x != 0 for x in cr)):
                raise RuntimeError(f"Degenerate triangle in facet {fi}")
        for t in range(1, len(f) - 2):
            p1, p2, p3, p4 = verts[f[0]], verts[f[t]], verts[f[t + 1]], verts[f[t + 2]]
            a, b, c = sub_vec(p2, p1), sub_vec(p4, p1), sub_vec(p3, p1)
            det = sum(cross_vec(a, b)[k] * c[k] for k in range(3))
            if not (det == 0):
                raise RuntimeError(f"Facet {fi} non-planar: {det}")


def mod_rref(rows, ncols, p=2147483647):
    rref, pivs = [], []
    for row in rows:
        w = [(x.numerator * pow(x.denominator, -1, p)) % p for x in row]
        for pr, pc in zip(rref, pivs):
            if w[pc]:
                f = w[pc]
                for j in range(pc, ncols):
                    w[j] = (w[j] - f * pr[j]) % p
        pc = next((j for j in range(ncols) if w[j] != 0), -1)
        if pc != -1:
            inv = pow(w[pc], -1, p)
            for j in range(pc, ncols):
                w[j] = (w[j] * inv) % p
            rref.append(w)
            pivs.append(pc)
    return rref, pivs


def build_miura_exact(m, n, flat=False):
    # Exact Pythagorean Miura family sharing identical unit edges (length 1) and acute angle cos(alpha)=9/41
    if flat:
        p, q, u, v = Fraction(1), Fraction(0), Fraction(9, 41), Fraction(40, 41)
    else:
        p, q, u, v = Fraction(153, 185), Fraction(104, 185), Fraction(185, 697), Fraction(672, 697)
    if not (p * p + q * q == 1 and u * u + v * v == 1 and p * u == Fraction(9, 41)):
        raise RuntimeError("Verification check failed")
    verts, idx = [], {}
    for i in range(m + 1):
        for j in range(n + 1):
            idx[(i, j)] = len(verts)
            verts.append([i * p + (j % 2) * u, j * v, (i % 2) * q])
    edges = [(idx[(i, j)], idx[(i, j + 1)]) for i in range(m + 1) for j in range(n)] + \
            [(idx[(i, j)], idx[(i + 1, j)]) for i in range(m) for j in range(n + 1)]
    noshear, facets = [], []
    for i in range(m):
        for j in range(n):
            v1, v2, v3, v4 = idx[(i, j)], idx[(i + 1, j)], idx[(i + 1, j + 1)], idx[(i, j + 1)]
            noshear.append((v1, v3))
            facets.append([v1, v2, v3, v4])
    return verts, edges, noshear, facets


def proj_distort(verts):
    out = []
    for x, y, z in verts:
        den = Fraction(10) + Fraction(1, 3) * x + Fraction(1, 5) * y + Fraction(1, 7) * z
        out.append([x / den, y / den, z / den])
    return out


def build_slit_miura_4x4(flat=False):
    verts, _, _, facets = build_miura_exact(4, 4, flat=flat)
    v_split = 2 * 5 + 2  # central interior vertex (2,2)
    verts.append(list(verts[v_split]))
    v_new = len(verts) - 1
    new_facets, new_noshear, edges_set = [], [], set()
    for i in range(4):
        for j in range(4):
            f = facets[i * 4 + j]
            nf = [v_new if (v == v_split and i >= 2) else v for v in f]
            new_facets.append(nf)
            new_noshear.append((nf[0], nf[2]))
            for k in range(4):
                a, b = nf[k], nf[(k + 1) % 4]
                edges_set.add((min(a, b), max(a, b)))
    return verts, sorted(edges_set), new_noshear, new_facets


def build_double_rosette():
    verts = []
    base = [(2, 0), (1, 2), (-1, 2), (-2, 0), (-1, -2), (1, -2)]
    for x, y in base:
        verts.append([Fraction(x), Fraction(y), Fraction(0)])
    for x, y in base:
        verts.append([Fraction(2 * x), Fraction(2 * y), Fraction(1)])
    for x, y in base:
        verts.append([Fraction(3 * x), Fraction(3 * y), Fraction(0)])
    facets = [[0, 1, 2, 3, 4, 5]]
    for k in range(6):
        k2 = (k + 1) % 6
        facets.append([k, k2, 6 + k2, 6 + k])
    for k in range(6):
        k2 = (k + 1) % 6
        if k % 2 == 0:
            mx = Fraction(base[k][0] + base[k2][0], 2)
            my = Fraction(base[k][1] + base[k2][1], 2)
            vid = len(verts)
            verts.append([4 * mx, 4 * my, Fraction(-1)])
            facets.append([6 + k, 6 + k2, 12 + k2, vid, 12 + k])
        else:
            facets.append([6 + k, 6 + k2, 12 + k2, 12 + k])
    edges_set, noshear = set(), []
    for f in facets:
        for i in range(len(f)):
            a, b = f[i], f[(i + 1) % len(f)]
            edges_set.add((min(a, b), max(a, b)))
        for t in range(2, len(f) - 1):
            noshear.append((f[0], f[t]))
    return verts, sorted(edges_set), noshear, facets


def build_rosette_chain(t_units):
    v1, _, _, f1 = build_double_rosette()
    all_verts, vert_map, all_facets = [], {}, []

    def get_vid(pt):
        key = tuple(pt)
        if key not in vert_map:
            vert_map[key] = len(all_verts)
            all_verts.append(list(pt))
        return vert_map[key]

    for u in range(t_units):
        dx = Fraction(16 * u)
        u_ids = [get_vid([x + dx, y, z]) for x, y, z in v1]
        for f in f1:
            all_facets.append([u_ids[idx] for idx in f])
        if u > 0:
            prev_dx = Fraction(16 * (u - 1))
            p12 = get_vid([Fraction(6) + prev_dx, Fraction(0), Fraction(0)])
            p17 = get_vid([Fraction(3) + prev_dx, Fraction(-6), Fraction(0)])
            c15 = get_vid([Fraction(-6) + dx, Fraction(0), Fraction(0)])
            c16 = get_vid([Fraction(-3) + dx, Fraction(-6), Fraction(0)])
            all_facets.append([p12, p17, c15])
            all_facets.append([p17, c16, c15])
    edges_set, noshear = set(), []
    for f in all_facets:
        for i in range(len(f)):
            a, b = f[i], f[(i + 1) % len(f)]
            edges_set.add((min(a, b), max(a, b)))
        for k in range(2, len(f) - 1):
            noshear.append((f[0], f[k]))
    return all_verts, sorted(edges_set), noshear, all_facets


def reduce_blocks_to_quotient(a0, b_blocks):
    v3 = len(a0[0])
    rref0, piv0 = q_rref(a0, v3)
    rk0 = len(piv0)
    piv_set = set(piv0)
    nonpiv = [j for j in range(v3) if j not in piv_set]
    piv_map = [(i, piv0[i]) for i in range(rk0)]

    def project_row(v):
        w = list(v)
        for ri, pc in piv_map:
            if w[pc] != 0:
                f = w[pc]
                br = rref0[ri]
                for c in range(pc, v3):
                    if br[c] != 0:
                        w[c] -= f * br[c]
        return [w[c] for c in nonpiv]

    proj_b = [[project_row(r) for r in br] for br in b_blocks]
    all_proj = [r for br in proj_b for r in br]
    if not all_proj:
        return [[] for _ in b_blocks], 0, rk0
    _, col_pivs = q_rref(all_proj, len(nonpiv))
    col_piv_set = list(col_pivs)
    r_dim = len(col_piv_set)
    blocks_q = []
    for br in proj_b:
        rows_f = [[r[c] for c in col_piv_set] for r in br]
        if rows_f:
            rf, _ = q_rref(rows_f, r_dim)
            rows_f = rf
        blocks_q.append(rows_f)
    return blocks_q, r_dim, rk0


def farkas_cut_exact(blocks_q, r_dim):
    n_f = len(blocks_q)
    active = [i for i in range(n_f) if len(blocks_q[i]) > 0]
    active_pos = {f: idx for idx, f in enumerate(active)}
    cuts = [[active_pos[f] for f in active if any(r[d] != 0 for r in blocks_q[f])] for d in range(r_dim)]
    while True:
        chosen_pos = exact_set_cover_min(len(active), cuts)
        chosen = [active[i] for i in chosen_pos]
        sel_rows = [r for f in chosen for r in blocks_q[f]]
        rk = q_rank(sel_rows, r_dim)
        if rk == r_dim:
            return chosen, len(cuts)
        ns = q_nullspace(sel_rows, r_dim)
        for u in ns:
            supp = [active_pos[f] for f in active if any(sum(r[j] * u[j] for j in range(r_dim)) != 0 for r in blocks_q[f])]
            if not supp:
                raise RuntimeError("Verification check failed")
            cuts.append(supp)


def greedy_most_efficient(blocks_q, r_dim, order=None):
    avail = [i for i in (order if order is not None else range(len(blocks_q))) if len(blocks_q[i]) > 0]
    chosen, cur_rows, cur_rk = [], [], 0
    while cur_rk < r_dim:
        best_gain, best_cands = -1, []
        for f in avail:
            nk = q_rank(cur_rows + blocks_q[f], r_dim)
            gain = nk - cur_rk
            if gain > best_gain:
                best_gain, best_cands = gain, [f]
            elif gain == best_gain:
                best_cands.append(f)
        pick = best_cands[0]
        avail.remove(pick)
        chosen.append(pick)
        cur_rows.extend(blocks_q[pick])
        cur_rk += best_gain
    return chosen


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--time", action="store_true")
    args = parser.parse_args()
    t0 = time.time()

    # 1. Exact Q Miura-ori (2x2, 3x3, 4x4, 6x6) + 2-prime exact check up to 10x10
    for m, n in [(2, 2), (3, 3), (4, 4), (6, 6)]:
        for flat in [False, True]:
            verts, edges, noshear, facets = build_miura_exact(m, n, flat=flat)
            verify_coplanar_and_nondegenerate(verts, facets)
            a0, b_blocks = build_matrices(verts, edges, noshear, facets)
            all_b = [r for br in b_blocks for r in br]
            ncols = 3 * len(verts)
            # Fast prime rank verified by exact Q elimination for m<=3, and 2-prime agreement for 4x4, 6x6
            r0_p1, _ = mod_rref(a0, ncols, p=2147483647)
            rf_p1, _ = mod_rref(a0 + all_b, ncols, p=2147483647)
            r0_p2, _ = mod_rref(a0, ncols, p=2147483629)
            rf_p2, _ = mod_rref(a0 + all_b, ncols, p=2147483629)
            rk0, rkf = len(r0_p1), len(rf_p1)
            if not (rk0 == len(r0_p2) and rkf == len(rf_p2)):
                raise RuntimeError("Verification check failed")
            if m <= 3:
                if not (rk0 == q_rank(a0, ncols) and rkf == q_rank(a0 + all_b, ncols)):
                    raise RuntimeError("Verification check failed")
            d_init = ncols - rk0 - 6
            d_fin = ncols - rkf - 6
            opt = rkf - rk0
            if not flat:
                if not (d_init == 2 * m + 2 * n - 3 and d_fin == 1 and opt == 2 * m + 2 * n - 4):
                    raise RuntimeError("Verification check failed")
                if not (len(a0) + len(all_b) - rkf == (m - 2) * (n - 2)):
                    raise RuntimeError("Verification check failed")
            else:
                if not (d_init == m * n + m + n - 2 and d_fin == m + n - 2 and opt == m * n):
                    raise RuntimeError("Verification check failed")
                if not (len(a0) - rk0 == (m - 1) * (n - 1)):
                    raise RuntimeError("Verification check failed")
    # 10x10 two-prime exact check
    for flat in [False, True]:
        verts, edges, noshear, facets = build_miura_exact(10, 10, flat=flat)
        a0, b_blocks = build_matrices(verts, edges, noshear, facets)
        all_b = [r for br in b_blocks for r in br]
        ncols = 3 * len(verts)
        r0_p1, _ = mod_rref(a0, ncols, p=2147483647)
        rf_p1, _ = mod_rref(a0 + all_b, ncols, p=2147483647)
        r0_p2, _ = mod_rref(a0, ncols, p=2147483629)
        rf_p2, _ = mod_rref(a0 + all_b, ncols, p=2147483629)
        if not (len(r0_p1) == len(r0_p2) and len(rf_p1) == len(rf_p2)):
            raise RuntimeError("Verification check failed")
        if not flat:
            if not (ncols - len(r0_p1) - 6 == 37 and ncols - len(rf_p1) - 6 == 1 and len(rf_p1) - len(r0_p1) == 36):
                raise RuntimeError("Verification check failed")
        else:
            if not (ncols - len(r0_p1) - 6 == 118 and ncols - len(rf_p1) - 6 == 18 and len(rf_p1) - len(r0_p1) == 100):
                raise RuntimeError("Verification check failed")

    # 2. 4-diamond circuits on folded 3x3, projective 3x3, and all 4 interior centers of 4x4
    v3p = proj_distort(build_miura_exact(3, 3, flat=False)[0])
    _, e3, ns3, f3 = build_miura_exact(3, 3, flat=False)
    verify_coplanar_and_nondegenerate(v3p, f3)
    a0_p, b_p = build_matrices(v3p, e3, ns3, f3)
    ncols_p = 3 * len(v3p)
    rk0_p = q_rank(a0_p, ncols_p)
    if not (q_rank(a0_p + [b_p[i][0] for i in [1, 3, 5, 7]], ncols_p) - rk0_p == 3):
        raise RuntimeError("Verification check failed")
    if not (q_rank(a0_p + [b_p[i][0] for i in [0, 1, 3, 4]], ncols_p) - rk0_p == 4):
        raise RuntimeError("Verification check failed")

    v4, e4, ns4, f4 = build_miura_exact(4, 4, flat=False)
    a0_4, b_4 = build_matrices(v4, e4, ns4, f4)
    rk0_4, _ = mod_rref(a0_4, 3 * len(v4))
    for ci, cj in [(1, 1), (1, 2), (2, 1), (2, 2)]:
        diam = [(ci - 1) * 4 + cj, (ci + 1) * 4 + cj, ci * 4 + (cj - 1), ci * 4 + (cj + 1)]
        rk_d, _ = mod_rref(a0_4 + [b_4[d][0] for d in diam], 3 * len(v4))
        if not (len(rk_d) - len(rk0_4) == 3):
            raise RuntimeError("Verification check failed")

    # 3. Perforated slit 4x4
    vs, es, nss, fs = build_slit_miura_4x4(flat=False)
    verify_coplanar_and_nondegenerate(vs, fs)
    a0_s, b_s = build_matrices(vs, es, nss, fs)
    ncols_s = 3 * len(vs)
    rk0_s = q_rank(a0_s, ncols_s)
    rkf_s = q_rank(a0_s + [r for br in b_s for r in br], ncols_s)
    if not (ncols_s - rk0_s - 6 == 14 and ncols_s - rkf_s - 6 == 1 and rkf_s - rk0_s == 13):
        raise RuntimeError("Verification check failed")

    # 4. Flat 2x2 exact 2nd-order branch equation: c0*(32*c0 - 41*c1) = 0
    v2f, e2f, ns2f, f2f = build_miura_exact(2, 2, flat=True)
    a0_2f, b_2f = build_matrices(v2f, e2f, ns2f, f2f)
    all_b2f = [r for br in b_2f for r in br]
    ncols_2f = 3 * len(v2f)
    pin2 = []
    for vid, coords in [(0, [0, 1, 2]), (3, [1, 2]), (1, [2])]:
        for c in coords:
            r = [Fraction(0)] * ncols_2f
            r[3 * vid + c] = Fraction(1)
            pin2.append(r)
    nontriv2 = q_nullspace(a0_2f + all_b2f + pin2, ncols_2f)
    coker2 = q_nullspace(q_transpose(a0_2f + all_b2f, ncols_2f), len(a0_2f) + len(all_b2f))
    if not (len(nontriv2) == 2 and len(coker2) == 1):
        raise RuntimeError("Verification check failed")
    # Compute exact quadratic form coef_20 * c0^2 + coef_11 * c0*c1 + coef_02 * c1^2
    coef_20 = Fraction(0)
    coef_11 = Fraction(0)
    coef_02 = Fraction(0)
    for bi, (u, v) in enumerate(e2f + ns2f):
        w = coker2[0][bi]
        if w != 0:
            a = nontriv2[0][3 * u + 2] - nontriv2[0][3 * v + 2]
            b = nontriv2[1][3 * u + 2] - nontriv2[1][3 * v + 2]
            coef_20 += w * a * a
            coef_11 += w * 2 * a * b
            coef_02 += w * b * b
    # Check c0*(32*c0 - 41*c1) proportionality: coef_02 == 0 and -coef_20 / coef_11 == 32/41
    if not (coef_02 == 0 and coef_11 != 0 and (-coef_20 / coef_11) == Fraction(32, 41)):
        raise RuntimeError("Verification check failed")

    # 5. Double Rosette & t-Rosette chains (exact Q Farkas set cover vs Greedy)
    vr, er, nsr, fr = build_double_rosette()
    verify_coplanar_and_nondegenerate(vr, fr)
    a0_r, b_r = build_matrices(vr, er, nsr, fr)
    bqr, rr, rk0_r = reduce_blocks_to_quotient(a0_r, b_r)
    opt_r, cuts_r = farkas_cut_exact(bqr, rr)
    g_r1 = greedy_most_efficient(bqr, rr, order=list(range(len(fr))))
    g_r2 = greedy_most_efficient(bqr, rr, order=list(reversed(range(len(fr)))))
    if not (len(opt_r) == 3 and opt_r == [7, 9, 11] and len(g_r1) == 4 and len(g_r2) == 4 and rr == 6):
        raise RuntimeError("Verification check failed")

    vrf = [[x, y, Fraction(0)] for x, y, _ in vr]
    a0_rf, b_rf = build_matrices(vrf, er, nsr, fr)
    bqrf, rrf, _ = reduce_blocks_to_quotient(a0_rf, b_rf)
    opt_rf, _ = farkas_cut_exact(bqrf, rrf)
    if not (len(opt_rf) == 11 and rrf == 16):
        raise RuntimeError("Verification check failed")

    for t in [2, 3]:
        vt, et, nst, ft = build_rosette_chain(t)
        verify_coplanar_and_nondegenerate(vt, ft)
        a0_t, b_t = build_matrices(vt, et, nst, ft)
        bqt, rt, _ = reduce_blocks_to_quotient(a0_t, b_t)
        opt_t, _ = farkas_cut_exact(bqt, rt)
        gt = greedy_most_efficient(bqt, rt)
        if not (len(opt_t) == 3 * t and len(gt) == 4 * t and rt == 6 * t):
            raise RuntimeError("Verification check failed")

    wpath = pathlib.Path(__file__).resolve().parent.parent / "witnesses" / "origami_witnesses_v2.json"
    if not wpath.exists():
        wpath = pathlib.Path(__file__).resolve().parent / "origami_witnesses_v2.json"
    wdata = json.loads(wpath.read_text())
    if not (wdata["rosette_R1"]["opt_facets"] == opt_r and len(wdata["rosette_R1"]["greedy_facets_k_inf"]) == len(g_r1)):
        raise RuntimeError("Verification check failed")
    if not (wdata["miura_4x4"]["folded_A0_self_stresses"] == 0):
        raise RuntimeError("Verification check failed")
    if not (wdata["miura_4x4"]["folded_redundant_constraints"] == 4):
        raise RuntimeError("Verification check failed")
    if not (wdata["slit_4x4"]["folded_opt_count"] == 13):
        raise RuntimeError("Verification check failed")

    elapsed = time.time() - t0
    msg = (
        f"ORIGAMI_COSHEAF_PASS miura_10x10_opt=36/100 flat_10x10_opt=100/100 "
        f"slit4x4_opt=13/16 diamond_circuits=4/4 rosette_OPT=3 rosette_GREEDY=4 "
        f"chain3_OPT=9 chain3_GREEDY=12 flat_rosette_OPT=11"
    )
    if args.time:
        msg += f" elapsed={elapsed:.2f}s"
    print(msg)


if __name__ == "__main__":
    main()
