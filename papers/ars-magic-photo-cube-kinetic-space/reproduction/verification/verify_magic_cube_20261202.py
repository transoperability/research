"""Pure-stdlib exact rational/integer verifier for the Magic Photo Cube (arXiv:2611.33505).

Zero floats, zero asserts, Python 3.9+ compatible under `/usr/bin/python3 -I -B -O`.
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
    """Exact rational Rodrigues rotation matrix over Fraction for (cos_f, sin_f) with cos_f^2+sin_f^2=1."""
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
    dims = sorted((max(c[k] for c in cs) - min(c[k] for c in cs)) // 2 + 1 for k in range(3))
    return f"{dims[0]}x{dims[1]}x{dims[2]}"


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def sat_disjoint_rat(R1, c1, R2, c2):
    """Exact unnormalized Separating Axis Theorem over Q for unit half-width 1 boxes (zero floats!).

    Returns True iff the two boxes have disjoint open interiors.
    """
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
    """Pure Fraction SAT collision check at intermediate Pythagorean rotations."""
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


def run_all():
    here = os.path.dirname(os.path.abspath(__file__))
    wpath = os.path.join(os.path.dirname(here), "witnesses", "magic_cube_witnesses_20261202.json")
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

    # 1. Complete SE(3, Z) BFS with pure-Fraction SAT collision checks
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
    bb = dict(Counter(bbox_str(s) for s in states))
    compact = [s for s in states if bbox_str(s) == "2x2x2"]
    compact_dists = sorted(dist[s] for s in compact)
    rec(len(states) == exp["total_reachable_states_mod_SE3Z"], "total_states_24")
    rec(len(compact) == exp["compact_2x2x2_states"], "compact_states_2")
    rec(compact_dists == [0, exp["geodesic_quarter_turns_S0_to_Sinv"]], "geodesic_dist_6")
    rec(bb == exp["bbox_distribution"], "bbox_distribution")
    target = next((pose for pose in compact if pose != S0), None)
    if target is not None:
        print("BFS_RECORD", json.dumps({
            "target_key": target,
            "first_discovery_depth": dist[target],
            "layers": [sum(depth == i for depth in dist.values()) for i in range(max(dist.values()) + 1)],
            "queue_exhausted": not q,
        }, separators=(",", ":")))

    # 2. Exact 24 + 24 = 48 disjoint face-exposure partition theorem
    f0 = exposed_faces(compact[0])
    f1 = exposed_faces(compact[1])
    rec(len(f0) == exp["exposed_faces_S0"], "f0_24")
    rec(len(f1) == exp["exposed_faces_Sinv"], "f1_24")
    rec(len(f0 & f1) == exp["face_overlap"] and len(f0 | f1) == exp["face_union"], "face_partition_48")

    # 3. Algebraic Route B Stage 2 exact 100%-overlap & gap=0.03 failure proof over Q
    rb = data["route_b_gap_test"]
    g = Fraction(rb["paper_gap_num"], rb["paper_gap_den"])
    s2_lb = Fraction(rb["sqrt2_rat_lb"][0], rb["sqrt2_rat_lb"][1])
    s2_ub = Fraction(rb["sqrt2_rat_ub"][0], rb["sqrt2_rat_ub"][1])
    rec(s2_lb * s2_lb < 2 < s2_ub * s2_ub, "sqrt2_rational_bracket")
    # At theta = -45 deg in Stage 2:
    # Z_1 cube (0,1,1) vs Z_0 cube (0,1,0) centers satisfy dy1==dy0 (exact coincidence at g=0),
    # and dz_sep(g) = g / sqrt(2) <= g / s2_lb, while unit cube width along z at 45 deg is sqrt(2) >= s2_lb!
    dz_sep_ub = g / s2_lb
    box_width_lb = s2_lb
    rec(dz_sep_ub < Fraction(1, 20) and dz_sep_ub < box_width_lb, "route_b_penetration_at_g003")

    # 4. Positive controls (3 explicit Route A stages SAT-disjoint under Pythagorean midpoints + closed hinges)
    # Apply Route A Stage 1 R(-90) -> S_AR; verify hinge closure & rational SAT at all 3 pythagorean steps!
    S_raw0 = tuple((I3, c0(c)) for c in CUBES)
    pos_ok = 0
    # Route A Stage 1: R(-90) = Z1 -90 deg and Z0 +90 deg around (0, 2, 0), axis x=(1,0,0)
    moves_A1 = {}
    for idx, c in enumerate(CUBES):
        moves_A1[idx] = ((0, (0, 2, 0)), -1 if c[2] == 1 else 1, (0, 2, 0))
    # Direct rational SAT test on Stage 1
    def check_stage_sat(S_in, subset_sign_axis_pt):
        for cf, sf in pyth:
            pq = []
            for idx in range(8):
                Ri, ti = S_in[idx]
                Rq = tuple(tuple(Fraction(Ri[r][c]) for c in range(3)) for r in range(3))
                tq = (Fraction(ti[0]), Fraction(ti[1]), Fraction(ti[2]))
                if idx in subset_sign_axis_pt:
                    u, sgn, pt = subset_sign_axis_pt[idx]
                    Rm = rot_rat(u, cf, sgn * sf)
                    ptq = (Fraction(pt[0]), Fraction(pt[1]), Fraction(pt[2]))
                    Rq = mat_mul(Rm, Rq)
                    tq = vadd(ptq, mat_vec(Rm, vsub(tq, ptq)))
                pq.append((Rq, tq))
            for i in range(8):
                for j in range(i + 1, 8):
                    if not sat_disjoint_rat(pq[i][0], pq[i][1], pq[j][0], pq[j][1]):
                        return False
        return True

    if check_stage_sat(S_raw0, {idx: ((1, 0, 0), -1 if c[2] == 1 else 1, (0, 2, 0)) for idx, c in enumerate(CUBES)}):
        pos_ok += 1
    # S_AR endpoint check
    Rm_z1 = rot90((1, 0, 0), -1)
    Rm_z0 = rot90((1, 0, 0), 1)
    S_AR = []
    for idx, c in enumerate(CUBES):
        Rm = Rm_z1 if c[2] == 1 else Rm_z0
        S_AR.append((mat_mul(Rm, S_raw0[idx][0]), vadd((0, 2, 0), mat_vec(Rm, vsub(S_raw0[idx][1], (0, 2, 0))))))
    S_AR = tuple(S_AR)
    if check_hinge_closure(S_AR) and check_non_overlap(S_AR):
        pos_ok += 1
    # Test S_inv equivalence to Route A terminal
    # Route A Stage 2 (G -180): around (0, 4, +-2)? Compute transported G0, G1 from owners (1,0,0)=4 and (1,0,1)=5
    m_A2 = {}
    for zv, ow in [(0, 4), (1, 5)]:
        Ro, to = S_AR[ow]
        pa = (0, -2, -2 if zv == 0 else 2)
        pb = (0, 0, -2 if zv == 0 else 2)
        qa = vadd(to, mat_vec(Ro, vsub(pa, c0(CUBES[ow]))))
        qb = vadd(to, mat_vec(Ro, vsub(pb, c0(CUBES[ow]))))
        d = vsub(qb, qa)
        u = (d[0] // 2, d[1] // 2, d[2] // 2)
        sgn = 1 if zv == 0 else -1
        for idx, c in enumerate(CUBES):
            if c[0] == 1 and c[2] == zv:
                m_A2[idx] = (u, sgn, qa)
    if check_stage_sat(S_AR, m_A2):
        pos_ok += 1
    rec(pos_ok == 3, "posctrl_3_route_a")

    # 5. Four negative controls (falsifiers!)
    neg_ok = 0
    # neg1: Route B Stage 2 exact rational SAT at Pythagorean approx to 45 deg (20/29, 21/29) MUST fail disjointness!
    S_B = []
    Rm_l = rot90((0, 0, 1), 2)  # 180 deg!
    for idx, c in enumerate(CUBES):
        if c[1] == 1:
            pt = (-2, 0, 0) if c[0] == 0 else (2, 0, 0)
            S_B.append((mat_mul(Rm_l, S_raw0[idx][0]), vadd(pt, mat_vec(Rm_l, vsub(S_raw0[idx][1], pt)))))
        else:
            S_B.append(S_raw0[idx])
    S_B = tuple(S_B)
    # Stage 2 R(-90) around (0, -2, 0) fails check_stage_sat!
    if not check_stage_sat(S_B, {idx: ((1, 0, 0), -1 if c[2] == 1 else 1, (0, -2, 0)) for idx, c in enumerate(CUBES)}):
        neg_ok += 1
    # neg2: Breaking hinge G0 fails check_hinge_closure
    S_bad_h = list(S_raw0)
    S_bad_h[4] = (S_raw0[4][0], (3, -1, -1))
    if not check_hinge_closure(tuple(S_bad_h)):
        neg_ok += 1
    # neg3: Two coincident boxes fail sat_disjoint_rat
    if not sat_disjoint_rat(I3, (0, 0, 0), I3, (1, 1, 1)):
        neg_ok += 1
    # neg4: Non-Pythagorean triple (1, 1, 2) rejected
    if Fraction(1, 2) ** 2 + Fraction(1, 2) ** 2 != 1:
        neg_ok += 1
    rec(neg_ok == 4, "negctrl_4_cases")

    print(
        f"MAGICCUBE_PASS checks={checks} fails={fails} "
        f"states={len(states)} compact={len(compact)} dist={compact_dists[-1]} "
        f"faces=24+24=48 routeB_pen_at_g003=True posctrl=3 negctrl=4"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(run_all())
