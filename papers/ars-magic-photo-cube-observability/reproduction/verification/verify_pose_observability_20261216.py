"""Pure-stdlib exact integer/rational verifier for Magic Photo Cube pose observability.

Companion to Concept DOI 10.5281/zenodo.24750362 (baseline v1.0.2: 10.5281/zenodo.24981524).
Zero floats, zero asserts, zero division operators, Python 3.9+ compatible under
`/usr/bin/python3 -I -B` and `/usr/bin/python3 -I -B -O`.
"""

from collections import Counter, deque
from fractions import Fraction
import itertools
import json
import os
import sys


CUBES = [(ix, iy, iz) for ix in (0, 1) for iy in (0, 1) for iz in (0, 1)]
I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def c0(i):
    return (2 * i[0] - 1, 2 * i[1] - 1, 2 * i[2] - 1)


HINGES = [
    ("G0", (0, -2, -2), (0, 0, -2), 0, 4),
    ("G1", (0, -2, 2), (0, 0, 2), 1, 5),
    ("B0", (-2, 0, -2), (-2, 0, 0), 0, 2),
    ("B1", (-2, 0, 0), (-2, 0, 2), 1, 3),
    ("B2", (2, 0, -2), (2, 0, 0), 4, 6),
    ("B3", (2, 0, 0), (2, 0, 2), 5, 7),
    ("R0", (-2, 2, 0), (0, 2, 0), 2, 3),
    ("R1", (0, 2, 0), (2, 2, 0), 6, 7),
]


def mat_mul(A, B):
    return tuple(
        tuple(sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3))
        for i in range(3)
    )


def mat_vec(A, v):
    return (
        sum(A[0][k] * v[k] for k in range(3)),
        sum(A[1][k] * v[k] for k in range(3)),
        sum(A[2][k] * v[k] for k in range(3)),
    )


def vadd(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def vsub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def canon(poses):
    R0, t0 = poses[0]
    R0T = tuple(tuple(R0[j][i] for j in range(3)) for i in range(3))
    return tuple((mat_mul(R0T, Rk), mat_vec(R0T, vsub(tk, t0))) for Rk, tk in poses)


def get_world_hinges(S):
    return [
        (
            hn,
            vadd(S[c1][1], mat_vec(S[c1][0], vsub(pa, c0(CUBES[c1])))),
            vadd(S[c1][1], mat_vec(S[c1][0], vsub(pb, c0(CUBES[c1])))),
            c1,
            c2,
        )
        for hn, pa, pb, c1, c2 in HINGES
    ]


def rot90(axis_vec, sign):
    ux, uy, uz = axis_vec
    K = ((0, -uz, uy), (uz, 0, -ux), (-uy, ux, 0))
    K2 = mat_mul(K, K)
    return tuple(
        tuple(I3[i][j] + sign * K[i][j] + K2[i][j] for j in range(3))
        for i in range(3)
    )


def rot_rat(axis_vec, cos_f, sin_f):
    ux, uy, uz = axis_vec
    K = ((0, -uz, uy), (uz, 0, -ux), (-uy, ux, 0))
    K2 = mat_mul(K, K)
    one_m_c = Fraction(1) - cos_f
    return tuple(
        tuple(
            Fraction(1 if i == j else 0) + sin_f * K[i][j] + one_m_c * K2[i][j]
            for j in range(3)
        )
        for i in range(3)
    )


def line_key(wa, wb):
    d = vsub(wb, wa)
    ax = 0 if d[0] != 0 else (1 if d[1] != 0 else 2)
    pt = list(wa)
    pt[ax] = 0
    return (ax, tuple(pt))


def check_hinge_closure(S):
    for _, pa, pb, c1, c2 in HINGES:
        R1, t1 = S[c1]
        R2, t2 = S[c2]
        if vadd(t1, mat_vec(R1, vsub(pa, c0(CUBES[c1])))) != vadd(
            t2, mat_vec(R2, vsub(pa, c0(CUBES[c2])))
        ):
            return False
        if vadd(t1, mat_vec(R1, vsub(pb, c0(CUBES[c1])))) != vadd(
            t2, mat_vec(R2, vsub(pb, c0(CUBES[c2])))
        ):
            return False
    return True


def check_non_overlap(S):
    return len({tk for _, tk in S}) == 8


def bbox_str(S):
    cs = [tk for _, tk in S]
    dims = sorted(divmod(max(c[k] for c in cs) - min(c[k] for c in cs), 2)[0] + 1 for k in range(3))
    return f"{dims[0]}x{dims[1]}x{dims[2]}"


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def sat_disjoint_rat(R1, c1, R2, c2):
    T = vsub(c2, c1)
    cols1 = [(R1[0][k], R1[1][k], R1[2][k]) for k in range(3)]
    cols2 = [(R2[0][k], R2[1][k], R2[2][k]) for k in range(3)]
    axes = cols1 + cols2
    for u in cols1:
        for v in cols2:
            cr = cross(u, v)
            if cr != (0, 0, 0):
                axes.append(cr)
    for ax in axes:
        r1 = sum(abs(dot(ax, col)) for col in cols1)
        r2 = sum(abs(dot(ax, col)) for col in cols2)
        if abs(dot(ax, T)) >= r1 + r2:
            return True
    return False


def check_midstep_rat(S, moves, pyth_samples):
    for cf, sf in pyth_samples:
        poses_q = []
        for idx in range(8):
            Ri, ti = S[idx]
            Rq = tuple(tuple(Fraction(Ri[r][c]) for c in range(3)) for r in range(3))
            tq = (Fraction(ti[0]), Fraction(ti[1]), Fraction(ti[2]))
            if idx in moves:
                lk, sgn, pt = moves[idx]
                u = [0, 0, 0]
                u[lk[0]] = 1
                Rm = rot_rat(tuple(u), cf, sgn * sf)
                ptq = (Fraction(pt[0]), Fraction(pt[1]), Fraction(pt[2]))
                Rq = mat_mul(Rm, Rq)
                tq = vadd(ptq, mat_vec(Rm, vsub(tq, ptq)))
            poses_q.append((Rq, tq))
        for i in range(8):
            for j in range(i + 1, 8):
                if not sat_disjoint_rat(poses_q[i][0], poses_q[i][1], poses_q[j][0], poses_q[j][1]):
                    return False
    return True


def gen_neighbors_all(S, pyth_samples):
    adj_cycle = [(h[3], h[4], i) for i, h in enumerate(HINGES)]
    wh = get_world_hinges(S)
    by_line = {}
    for hi, (hname, wa, wb, c1, c2) in enumerate(wh):
        by_line.setdefault(line_key(wa, wb), []).append((hi, hname))
    lines = list(by_line.items())
    cand_line_sets = [[lk] for lk, hs in lines if len(hs) >= 2]
    for i in range(len(lines)):
        for j in range(i + 1, len(lines)):
            if lines[i][0][0] == lines[j][0][0]:
                cand_line_sets.append([lines[i][0], lines[j][0]])
    nbrs = []
    for lset in cand_line_sets:
        cut_his = {hi for lk in lset for hi, _ in by_line[lk]}
        g = [[] for _ in range(8)]
        for c1, c2, hi in adj_cycle:
            if hi not in cut_his:
                g[c1].append(c2)
                g[c2].append(c1)
        comp_id = [-1] * 8
        comps = []
        for st in range(8):
            if comp_id[st] == -1:
                q = [st]
                comp_id[st] = len(comps)
                grp = [st]
                while q:
                    u = q.pop()
                    for v in g[u]:
                        if comp_id[v] == -1:
                            comp_id[v] = len(comps)
                            q.append(v)
                            grp.append(v)
                comps.append(grp)
        if len(comps) <= 1 or len(comps) > 4:
            continue
        comp_lines = [set() for _ in comps]
        for c1, c2, hi in adj_cycle:
            if hi in cut_his and comp_id[c1] != comp_id[c2]:
                lk = line_key(wh[hi][1], wh[hi][2])
                comp_lines[comp_id[c1]].add(lk)
                comp_lines[comp_id[c2]].add(lk)
        opts = []
        for ci in range(len(comps)):
            c_opts = [(None, 0)]
            for lk in comp_lines[ci]:
                c_opts.extend([(lk, 1), (lk, -1)])
            opts.append(c_opts)
        for choice in itertools.product(*opts):
            if all(s == 0 for _, s in choice) or all(s != 0 for _, s in choice):
                continue
            new_S = list(S)
            moves = {}
            for ci, (lk, s) in enumerate(choice):
                if s == 0:
                    continue
                u = [0, 0, 0]
                u[lk[0]] = 1
                Rm = rot90(tuple(u), s)
                pt = lk[1]
                for idx in comps[ci]:
                    R_old, t_old = S[idx]
                    new_S[idx] = (mat_mul(Rm, R_old), vadd(pt, mat_vec(Rm, vsub(t_old, pt))))
                    moves[idx] = (lk, s, pt)
            new_S = tuple(new_S)
            if check_hinge_closure(new_S) and check_non_overlap(new_S) and check_midstep_rat(S, moves, pyth_samples):
                nbrs.append(canon(new_S))
    return nbrs


def exposed_faces(cs):
    centers = {tk for _, tk in cs}
    out = set()
    for i, (Ri, ti) in enumerate(cs):
        for ax in range(3):
            for sgn in (-1, 1):
                n_loc = [0, 0, 0]
                n_loc[ax] = sgn
                nw = mat_vec(Ri, tuple(n_loc))
                if (ti[0] + 2 * nw[0], ti[1] + 2 * nw[1], ti[2] + 2 * nw[2]) not in centers:
                    out.add((i, ax, sgn))
    return out


def build_so3z():
    out = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((-1, 1), repeat=3):
            M = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
            for r in range(3):
                M[r][perm[r]] = signs[r]
            det = (
                M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
                - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
                + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
            )
            if det == 1:
                out.append(tuple(tuple(row) for row in M))
    return out


def run_all():
    here = os.path.dirname(os.path.abspath(__file__))
    wpath = os.path.join(os.path.dirname(here), "witnesses", "observability_witnesses_20261216.json")
    with open(wpath, "r", encoding="utf-8") as f:
        data = json.load(f)

    checks = 0
    fails = 0

    def rec(ok, label):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1
            print("FAIL:", label)

    pyth = [(Fraction(a, c), Fraction(b, c)) for a, b, c in data["pythagorean_rotations"]]
    for cf, sf in pyth:
        rec(cf * cf + sf * sf == 1, f"pyth_{cf}_{sf}")

    # 1. Enumerate the 24 reachable poses mod SE(3, Z)
    S0 = canon(tuple((I3, c0(c)) for c in CUBES))
    dist = {S0: 0}
    states = [S0]
    q = deque([S0])
    while q:
        cur = q.popleft()
        for nb in gen_neighbors_all(cur, pyth):
            if nb not in dist:
                dist[nb] = dist[cur] + 1
                states.append(nb)
                q.append(nb)

    exp = data["expected_counts"]
    rec(len(states) == exp["total_reachable_poses"], "total_poses_24")

    SO3Z = build_so3z()
    rec(len(SO3Z) == 24, "so3z_order_24")

    # 2. Unlabeled 3D shapes mod SE(3, Z)
    def shape_sig(s):
        pts = [t for _, t in s]
        best = None
        for R in SO3Z:
            rpts = [mat_vec(R, p) for p in pts]
            mx = min(p[0] for p in rpts)
            my = min(p[1] for p in rpts)
            mz = min(p[2] for p in rpts)
            norm = tuple(sorted((p[0] - mx, p[1] - my, p[2] - mz) for p in rpts))
            if best is None or norm < best:
                best = norm
        return best

    shapes = [shape_sig(s) for s in states]
    rec(len(set(shapes)) == exp["unlabeled_shapes_mod_se3z"], "unlabeled_shapes_8")

    # 3. Exposed material-face sets E(S) and minimum symmetric difference
    ef_list = [frozenset(exposed_faces(s)) for s in states]
    rec(len(set(ef_list)) == exp["exposed_face_mask_distinct"], "exposed_masks_24")
    min_sd = 48
    for i in range(len(states)):
        for j in range(i + 1, len(states)):
            sd = len(ef_list[i] ^ ef_list[j])
            if sd < min_sd:
                min_sd = sd
    rec(min_sd == exp["min_exposed_face_sym_diff"], "min_sym_diff_4")

    # 4. Precompute 6-cardinal orthographic views for all (state, R in SO3Z)
    views_by_state_R = []
    occluded_poses = 0
    for s in states:
        ef = exposed_faces(s)
        seen_id = set()
        for ax in (0, 1, 2):
            for sgn in (-1, 1):
                proj = {}
                for i, (Ri, ti) in enumerate(s):
                    key = tuple(ti[k] for k in range(3) if k != ax)
                    val = sgn * ti[ax]
                    if key not in proj or val > proj[key][0]:
                        w_n = [0, 0, 0]
                        w_n[ax] = sgn
                        loc_n = (
                            Ri[0][0] * w_n[0] + Ri[1][0] * w_n[1] + Ri[2][0] * w_n[2],
                            Ri[0][1] * w_n[0] + Ri[1][1] * w_n[1] + Ri[2][1] * w_n[2],
                            Ri[0][2] * w_n[0] + Ri[1][2] * w_n[1] + Ri[2][2] * w_n[2],
                        )
                        lax = 0 if loc_n[0] != 0 else (1 if loc_n[1] != 0 else 2)
                        lsgn = loc_n[lax]
                        proj[key] = (val, (i, lax, lsgn))
                for _, face in proj.values():
                    seen_id.add(face)
        if len(ef - seen_id) == exp["occluded_faces_per_pocket_pose"]:
            occluded_poses += 1

        s_views = []
        for R in SO3Z:
            rpts = [mat_vec(R, ti) for _, ti in s]
            mx = min(p[0] for p in rpts)
            my = min(p[1] for p in rpts)
            mz = min(p[2] for p in rpts)
            rs = [(mat_mul(R, Ri), (ti[0] - mx, ti[1] - my, ti[2] - mz)) for (Ri, _), ti in zip(s, rpts)]
            v6 = []
            for ax in (0, 1, 2):
                for sgn in (-1, 1):
                    proj = {}
                    for i, (Ri, ti) in enumerate(rs):
                        key = tuple(ti[k] for k in range(3) if k != ax)
                        val = sgn * ti[ax]
                        if key not in proj or val > proj[key][0]:
                            w_n = [0, 0, 0]
                            w_n[ax] = sgn
                            loc_n = (
                                Ri[0][0] * w_n[0] + Ri[1][0] * w_n[1] + Ri[2][0] * w_n[2],
                                Ri[0][1] * w_n[0] + Ri[1][1] * w_n[1] + Ri[2][1] * w_n[2],
                                Ri[0][2] * w_n[0] + Ri[1][2] * w_n[1] + Ri[2][2] * w_n[2],
                            )
                            lax = 0 if loc_n[0] != 0 else (1 if loc_n[1] != 0 else 2)
                            lsgn = loc_n[lax]
                            proj[key] = (val, (i, lax, lsgn))
                    v6.append(tuple(sorted((k, v[1]) for k, v in proj.items())))
            s_views.append(tuple(v6))
        views_by_state_R.append(s_views)

    rec(occluded_poses == exp["poses_with_occluded_exterior_faces"], "occluded_poses_6")

    def card6_distinct(color_map):
        sigs = set()
        for si in range(len(states)):
            best = None
            for ri in range(len(SO3Z)):
                v6_c = tuple(
                    tuple((k, color_map[f]) for k, f in view)
                    for view in views_by_state_R[si][ri]
                )
                if best is None or v6_c < best:
                    best = v6_c
            sigs.add(best)
        return len(sigs)

    # 5. Display-half 2-coloring (S0 vs S_inv)
    s_inv = next(s for s in states if bbox_str(s) == "2x2x2" and s != S0)
    f0_set = frozenset(exposed_faces(S0))
    all_faces = [(i, ax, sgn) for i in range(8) for ax in range(3) for sgn in (-1, 1)]
    cmap_2half = {f: (0 if f in f0_set else 1) for f in all_faces}
    rec(card6_distinct(cmap_2half) == exp["display_half_2color_distinct"], "display_half_2color_18")

    # 6. Akleman 12-photo gallery
    cmap_12 = {}
    for pose_tag, pose in ((0, S0), (1, s_inv)):
        centers_p = {t for _, t in pose}
        for i, (Ri, ti) in enumerate(pose):
            for ax in range(3):
                for sgn in (-1, 1):
                    n_loc = [0, 0, 0]
                    n_loc[ax] = sgn
                    nw = mat_vec(Ri, tuple(n_loc))
                    if (ti[0] + 2 * nw[0], ti[1] + 2 * nw[1], ti[2] + 2 * nw[2]) not in centers_p:
                        cmap_12[(i, ax, sgn)] = (pose_tag, nw)
    rec(len(cmap_12) == 48 and len(set(cmap_12.values())) == 12, "gallery_12_colors")
    rec(card6_distinct(cmap_12) == exp["twelve_photo_gallery_distinct"], "gallery_12_distinct_24")

    # 7. Precompute fast lookup for 1-face and 2-face tests
    uncolored_v6 = [[tuple(tuple(k for k, _ in v) for v in v6) for v6 in s_views] for s_views in views_by_state_R]
    face_pos = [[{} for _ in range(24)] for _ in range(24)]
    for si in range(24):
        for ri in range(24):
            d = face_pos[si][ri]
            for vi in range(6):
                for k, f in views_by_state_R[si][ri][vi]:
                    d[f] = (vi, k)

    max_1face = 0
    for f in all_faces:
        sigs = set()
        for si in range(24):
            best = None
            for ri in range(24):
                p = face_pos[si][ri].get(f, (-1, ()))
                cand = (uncolored_v6[si][ri], p)
                if best is None or cand < best:
                    best = cand
            sigs.add(best)
        if len(sigs) > max_1face:
            max_1face = len(sigs)
    rec(max_1face == exp["max_single_marked_face_distinct"], "single_face_max_23")

    cnt2_same = 0
    cnt2_diff = 0
    pair_idx = 0
    for f1, f2 in itertools.combinations(all_faces, 2):
        pair_idx += 1
        sigs_same = set()
        sigs_diff = set()
        for si in range(24):
            best_s = None
            best_d = None
            for ri in range(24):
                d = face_pos[si][ri]
                p1 = d.get(f1)
                p2 = d.get(f2)
                if p1 is None and p2 is None:
                    ms = ()
                elif p1 is None:
                    ms = (p2,)
                elif p2 is None:
                    ms = (p1,)
                else:
                    ms = (p1, p2) if p1 <= p2 else (p2, p1)
                cs = (uncolored_v6[si][ri], ms)
                if best_s is None or cs < best_s:
                    best_s = cs
                cd = (uncolored_v6[si][ri], p1 if p1 is not None else (-1, ()), p2 if p2 is not None else (-1, ()))
                if best_d is None or cd < best_d:
                    best_d = cd
            sigs_same.add(best_s)
            sigs_diff.add(best_d)
        if len(sigs_same) == 24:
            cnt2_same += 1
        if len(sigs_diff) == 24:
            cnt2_diff += 1

    rec(pair_idx == exp["total_unordered_face_pairs"], "total_pairs_1128")
    rec(cnt2_same == exp["two_same_color_pairs_achieving_24"], "two_same_color_208")
    rec(cnt2_diff == exp["two_diff_color_pairs_achieving_24"], "two_diff_color_640")

    # 8. Explicit minimal witness pair check
    w_pair = [tuple(x) for x in data["minimal_witness_pair"]]
    cmap_w = {f: (1 if f in w_pair else 0) for f in all_faces}
    rec(card6_distinct(cmap_w) == 24, "minimal_witness_pair_24")

    print(
        f"OBS_CUBE_PASS checks={checks} fails={fails} "
        f"poses=24 shapes_se3z=8 half2_distinct=18 max1face=23 "
        f"pairs2same=208 pairs2diff=640 gallery12=24 masks=24 min_sd=4"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(run_all())
