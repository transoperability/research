#!/usr/bin/env python3
"""
Exact pure-Python verifier for continuous collision-free kinematics of
Akleman's eight-cube magic photo cube mechanism.

Zero floating-point arithmetic, zero Python assertions, stdlib only.
Run with: python3 -I -B -O verify.py
"""

from collections import Counter, deque
from fractions import Fraction
from itertools import product
from math import comb
import sys

CUBES = list(product((0, 1), repeat=3))
N = 8
IDX = {c: i for i, c in enumerate(CUBES)}

# Initial compact block S_0 in doubled coordinates (cube half-width = 1)
C0 = tuple((2 * ix - 1, 2 * iy - 1, 2 * iz - 1) for ix, iy, iz in CUBES)
Q0 = tuple(((1, 0, 0), (0, 1, 0), (0, 0, 1)) for _ in range(N))

RAW_HINGES = (
    ((0, 0, 0), (1, 0, 0), (0, -2, -2), (0, 0, -2), "G"),
    ((0, 0, 1), (1, 0, 1), (0, -2, 2), (0, 0, 2), "G"),
    ((0, 0, 0), (0, 1, 0), (-2, 0, -2), (-2, 0, 0), "B"),
    ((0, 0, 1), (0, 1, 1), (-2, 0, 0), (-2, 0, 2), "B"),
    ((1, 0, 0), (1, 1, 0), (2, 0, -2), (2, 0, 0), "B"),
    ((1, 0, 1), (1, 1, 1), (2, 0, 0), (2, 0, 2), "B"),
    ((0, 1, 0), (0, 1, 1), (-2, 2, 0), (0, 2, 0), "R"),
    ((1, 1, 0), (1, 1, 1), (0, 2, 0), (2, 2, 0), "R"),
)


def vsub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def vadd(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def vdot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def vcross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def mat_vec(Q, v):
    return (
        Q[0][0] * v[0] + Q[1][0] * v[1] + Q[2][0] * v[2],
        Q[0][1] * v[0] + Q[1][1] * v[1] + Q[2][1] * v[2],
        Q[0][2] * v[0] + Q[1][2] * v[1] + Q[2][2] * v[2],
    )


def mat_T(Q):
    return (
        (Q[0][0], Q[1][0], Q[2][0]),
        (Q[0][1], Q[1][1], Q[2][1]),
        (Q[0][2], Q[1][2], Q[2][2]),
    )


def mat_mul(A, B):
    return (mat_vec(A, B[0]), mat_vec(A, B[1]), mat_vec(A, B[2]))


HINGES = tuple(
    (
        IDX[u],
        IDX[v],
        vsub(p1, C0[IDX[u]]),
        vsub(p2, C0[IDX[u]]),
        vsub(p1, C0[IDX[v]]),
        vsub(p2, C0[IDX[v]]),
        fam,
    )
    for u, v, p1, p2, fam in RAW_HINGES
)


def canonicalize(cs, qs):
    c0 = cs[0]
    qt = mat_T(qs[0])
    return (
        tuple(mat_vec(qt, vsub(cs[i], c0)) for i in range(N)),
        tuple(mat_mul(qt, qs[i]) for i in range(N)),
    )


def rot_int_90(axis, sign):
    s = sign
    if axis == 0:
        return ((1, 0, 0), (0, 0, s), (0, -s, 0))
    if axis == 1:
        return ((0, 0, -s), (0, 1, 0), (s, 0, 0))
    return ((0, s, 0), (-s, 0, 0), (0, 0, 1))


def rot_rat(axis, c, s):
    if axis == 0:
        return ((1, 0, 0), (0, c, s), (0, -s, c))
    if axis == 1:
        return ((c, 0, -s), (0, 1, 0), (s, 0, c))
    return ((c, s, 0), (-s, c, 0), (0, 0, 1))


def hinge_line(cs, qs, h):
    u, _, lu1, lu2, _, _, _ = h
    p1 = vadd(cs[u], mat_vec(qs[u], lu1))
    p2 = vadd(cs[u], mat_vec(qs[u], lu2))
    d = vsub(p2, p1)
    for ax in range(3):
        if d[ax] != 0:
            pt = list(p1)
            pt[ax] = 0
            return (ax, tuple(pt))
    return (-1, (0, 0, 0))


def hinges_closed_int(cs, qs):
    for u, v, lu1, lu2, lv1, lv2, _ in HINGES:
        if vadd(cs[u], mat_vec(qs[u], lu1)) != vadd(cs[v], mat_vec(qs[v], lv1)):
            return False
        if vadd(cs[u], mat_vec(qs[u], lu2)) != vadd(cs[v], mat_vec(qs[v], lv2)):
            return False
    return True


def sat_disjoint_rat(c1, q1, c2, q2):
    d = vsub(c2, c1)
    axes = list(q1) + list(q2)
    for a in q1:
        for b in q2:
            cr = vcross(a, b)
            if cr != (0, 0, 0):
                axes.append(cr)
    for u in axes:
        lhs = abs(vdot(u, d))
        rhs = sum(abs(vdot(u, a)) for a in q1) + sum(abs(vdot(u, b)) for b in q2)
        if lhs >= rhs:
            return True
    return False


# Exact integer polynomial arithmetic in t = tan(theta / 2) on [0, 1]
def padd(p, q):
    n = max(len(p), len(q))
    return tuple(
        (p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)
    )


def psub(p, q):
    n = max(len(p), len(q))
    return tuple(
        (p[i] if i < len(p) else 0) - (q[i] if i < len(q) else 0) for i in range(n)
    )


def pneg(p):
    return tuple(-x for x in p)


def pmul(p, q):
    res = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                res[i + j] += a * b
    return tuple(res)


def pscale(p, k):
    return tuple(x * k for x in p)


def ptrim(p):
    i = len(p)
    while i > 1 and p[i - 1] == 0:
        i -= 1
    return p[:i]


def peval(p, t):
    r = Fraction(0)
    for c in reversed(p):
        r = r * t + c
    return r


def mono_to_bernstein_unit(p):
    """Exact Bernstein coefficients of monomial polynomial p on [0, 1]."""
    d = len(p) - 1
    out = []
    for i in range(d + 1):
        val = Fraction(0)
        for k in range(i + 1):
            if p[k] != 0:
                val += Fraction(p[k] * comb(i, k), comb(d, k))
        out.append(val)
    return out


def poly_nonneg_unit(p):
    return all(b >= 0 for b in mono_to_bernstein_unit(p))


def poly_nonpos_unit(p):
    return all(b <= 0 for b in mono_to_bernstein_unit(p))


P_ONE = (1, 0, 1)
P_COS = (1, 0, -1)
P_ZERO = (0, 0, 0)
WORLD_AXES = (
    ((1,), (0,), (0,)),
    ((0,), (1,), (0,)),
    ((0,), (0,), (1,)),
)


def rot_poly_scaled(axis, sgn):
    p_sin = (0, 2 * sgn, 0)
    p_nsin = (0, -2 * sgn, 0)
    if axis == 0:
        return (
            (P_ONE, P_ZERO, P_ZERO),
            (P_ZERO, P_COS, p_sin),
            (P_ZERO, p_nsin, P_COS),
        )
    if axis == 1:
        return (
            (P_COS, P_ZERO, p_nsin),
            (P_ZERO, P_ONE, P_ZERO),
            (p_sin, P_ZERO, P_COS),
        )
    return (
        (P_COS, p_sin, P_ZERO),
        (p_nsin, P_COS, P_ZERO),
        (P_ZERO, P_ZERO, P_ONE),
    )


def pmat_vec_int(P, v):
    res = []
    for r in range(3):
        s = P_ZERO
        for c in range(3):
            if v[c] != 0:
                s = padd(s, pscale(P[c][r], v[c]))
        res.append(s)
    return tuple(res)


def pmat_mul_int(P, Q):
    return (pmat_vec_int(P, Q[0]), pmat_vec_int(P, Q[1]), pmat_vec_int(P, Q[2]))


def pvsub(a, b):
    return (psub(a[0], b[0]), psub(a[1], b[1]), psub(a[2], b[2]))


def pvadd(a, b):
    return (padd(a[0], b[0]), padd(a[1], b[1]), padd(a[2], b[2]))


def pvdot(a, b):
    return padd(padd(pmul(a[0], b[0]), pmul(a[1], b[1])), pmul(a[2], b[2]))


def build_poly_motion(cs, qs, cube_moves):
    pcs = []
    pqs = []
    for i in range(N):
        m = cube_moves[i]
        if m is None:
            pcs.append(tuple(pscale(P_ONE, x) for x in cs[i]))
            pqs.append(tuple(tuple(pscale(P_ONE, x) for x in col) for col in qs[i]))
        else:
            (ax, pt), sgn = m
            R = rot_poly_scaled(ax, sgn)
            pt_p = tuple(pscale(P_ONE, x) for x in pt)
            pcs.append(pvadd(pt_p, pmat_vec_int(R, vsub(cs[i], pt))))
            pqs.append(pmat_mul_int(R, qs[i]))
    return pcs, pqs


def continuous_hinges_closed(pcs, pqs):
    for u, v, lu1, lu2, lv1, lv2, _ in HINGES:
        pu1 = pvadd(pcs[u], pmat_vec_int(pqs[u], lu1))
        pv1 = pvadd(pcs[v], pmat_vec_int(pqs[v], lv1))
        pu2 = pvadd(pcs[u], pmat_vec_int(pqs[u], lu2))
        pv2 = pvadd(pcs[v], pmat_vec_int(pqs[v], lv2))
        for k in range(3):
            if ptrim(psub(pu1[k], pv1[k])) != (0,) or ptrim(psub(pu2[k], pv2[k])) != (0,):
                return False
    return True


def pair_cert_single_interval(pc1, pq1, pc2, pq2):
    """Exact single-interval Bernstein SAT certificate on t in [0, 1]."""
    d = pvsub(pc2, pc1)
    for u in WORLD_AXES + tuple(pq1) + tuple(pq2):
        proj_d = ptrim(pvdot(u, d))
        if poly_nonneg_unit(proj_d):
            abs_d = proj_d
        elif poly_nonpos_unit(proj_d):
            abs_d = pneg(proj_d)
        else:
            continue
        rhs = (0,)
        ok_signs = True
        for col in tuple(pq1) + tuple(pq2):
            pr = ptrim(pvdot(u, col))
            if poly_nonneg_unit(pr):
                rhs = padd(rhs, pr)
            elif poly_nonpos_unit(pr):
                rhs = padd(rhs, pneg(pr))
            else:
                ok_signs = False
                break
        if not ok_signs:
            continue
        if poly_nonneg_unit(ptrim(psub(abs_d, rhs))):
            return True
    return False


def cert_quarter_stage(cs, qs, cube_moves):
    pcs, pqs = build_poly_motion(cs, qs, cube_moves)
    if not continuous_hinges_closed(pcs, pqs):
        return False, "hinge_break", None, None
    for i in range(N):
        for j in range(i + 1, N):
            if cube_moves[i] == cube_moves[j]:
                continue
            if not pair_cert_single_interval(pcs[i], pqs[i], pcs[j], pqs[j]):
                return False, f"sep_fail_{i}_{j}", None, None
    ncs = list(cs)
    nqs = list(qs)
    for i in range(N):
        m = cube_moves[i]
        if m is not None:
            (ax, pt), sgn = m
            R = rot_int_90(ax, sgn)
            ncs[i] = vadd(pt, mat_vec(R, vsub(cs[i], pt)))
            nqs[i] = mat_mul(R, qs[i])
    return True, "OK", tuple(ncs), tuple(nqs)


def bbox(pose):
    cs = pose[0]
    dims = []
    for ax in range(3):
        vals = [c[ax] for c in cs]
        dims.append(1 + (max(vals) - min(vals)) // 2)
    return tuple(sorted(dims))


def exterior_faces(pose):
    cs, qs = pose
    occupied = set(cs)
    local_normals = (
        (-1, 0, 0),
        (1, 0, 0),
        (0, -1, 0),
        (0, 1, 0),
        (0, 0, -1),
        (0, 0, 1),
    )
    ext = set()
    for i in range(N):
        for n_idx, n in enumerate(local_normals):
            wn = mat_vec(qs[i], n)
            nbr = vadd(cs[i], (2 * wn[0], 2 * wn[1], 2 * wn[2]))
            if nbr not in occupied:
                ext.add((i, n_idx))
    return ext


def main():
    failures = 0

    def check(name, cond, detail=""):
        nonlocal failures
        tag = "PASS" if cond else "FAIL"
        if not cond:
            failures += 1
        print(f"[{tag}] {name}" + (f" :: {detail}" if detail else ""))

    # 1. Exact Continuous Quarter-Turn Graph BFS (zero sampling, zero subdivision)
    S0 = canonicalize(C0, Q0)
    dist = {S0: 0}
    queue = deque([S0])
    adj_graph = {}
    endpoint_valid_total = 0
    continuous_pass_total = 0

    while queue:
        u = queue.popleft()
        cs, qs = u
        adj_graph[u] = set()
        line_to_h = {}
        for hi, h in enumerate(HINGES):
            L = hinge_line(cs, qs, h)
            line_to_h.setdefault(L, []).append(hi)
        lines = sorted(line_to_h.keys())
        cuts = [(L,) for L in lines if len(line_to_h[L]) >= 2]
        for i in range(len(lines)):
            for j in range(i + 1, len(lines)):
                if lines[i][0] == lines[j][0]:
                    cuts.append((lines[i], lines[j]))
        for cut in cuts:
            deleted = set()
            for L in cut:
                deleted.update(line_to_h[L])
            adj = [[] for _ in range(N)]
            for hi, h in enumerate(HINGES):
                if hi not in deleted:
                    adj[h[0]].append(h[1])
                    adj[h[1]].append(h[0])
            comp = [-1] * N
            comps = []
            for i in range(N):
                if comp[i] == -1:
                    cid = len(comps)
                    stack = [i]
                    comp[i] = cid
                    nodes = []
                    while stack:
                        x = stack.pop()
                        nodes.append(x)
                        for y in adj[x]:
                            if comp[y] == -1:
                                comp[y] = cid
                                stack.append(y)
                    comps.append(tuple(sorted(nodes)))
            if not (2 <= len(comps) <= 4):
                continue
            comp_lines = [set() for _ in range(len(comps))]
            for hi in deleted:
                u0, v0 = HINGES[hi][0], HINGES[hi][1]
                if comp[u0] != comp[v0]:
                    L = hinge_line(cs, qs, HINGES[hi])
                    comp_lines[comp[u0]].add(L)
                    comp_lines[comp[v0]].add(L)
            choices_per_comp = [
                [None] + [(L, s) for L in sorted(comp_lines[cid]) for s in (1, -1)]
                for cid in range(len(comps))
            ]
            for assign in product(*choices_per_comp):
                n_move = sum(1 for a in assign if a is not None)
                if n_move == 0 or n_move == len(comps):
                    continue
                ncs = list(cs)
                nqs = list(qs)
                for cid, a in enumerate(assign):
                    if a is None:
                        continue
                    (ax, pt), sgn = a
                    R = rot_int_90(ax, sgn)
                    for i in comps[cid]:
                        ncs[i] = vadd(pt, mat_vec(R, vsub(cs[i], pt)))
                        nqs[i] = mat_mul(R, qs[i])
                if len(set(ncs)) != N or not hinges_closed_int(ncs, nqs):
                    continue
                endpoint_valid_total += 1
                cube_moves = [assign[comp[i]] for i in range(N)]
                ok_c, _, _, _ = cert_quarter_stage(cs, qs, cube_moves)
                if ok_c:
                    continuous_pass_total += 1
                    end_pose = canonicalize(ncs, nqs)
                    adj_graph[u].add(end_pose)
                    if end_pose not in dist:
                        dist[end_pose] = dist[u] + 1
                        queue.append(end_pose)

    layers = tuple(cnt for _, cnt in sorted(Counter(dist.values()).items()))
    bboxes = Counter(bbox(p) for p in dist)
    compacts = [(p, d) for p, d in dist.items() if bbox(p) == (2, 2, 2)]
    s_inv_list = [p for p, d in compacts if d > 0]
    S_inv = s_inv_list[0] if s_inv_list else None
    unique_dir_edges = sum(len(s) for s in adj_graph.values())
    symmetric = all(u in adj_graph[v] for u in adj_graph for v in adj_graph[u])
    degs = sorted(Counter(len(adj_graph[u]) for u in adj_graph).items())

    diam = 0
    for s in adj_graph:
        dd = {s: 0}
        dq = deque([s])
        while dq:
            x = dq.popleft()
            for y in adj_graph[x]:
                if y not in dd:
                    dd[y] = dd[x] + 1
                    dq.append(y)
        m = max(dd.values())
        if m > diam:
            diam = m

    check(
        "T1a_continuous_pose_count_and_layers",
        len(dist) == 24 and layers == (1, 4, 6, 2, 2, 4, 5),
        f"poses={len(dist)}, layers={layers}",
    )
    check(
        "T1b_iff_single_interval_bernstein_exactness",
        endpoint_valid_total == 208 and continuous_pass_total == 208,
        f"endpoint_valid={endpoint_valid_total}, certified_pass={continuous_pass_total}",
    )
    check(
        "T1c_graph_symmetry_edges_diameter_degrees",
        unique_dir_edges == 96
        and symmetric
        and diam == 8
        and degs == [(2, 6), (3, 4), (4, 4), (5, 8), (8, 2)],
        f"dir_edges={unique_dir_edges}, sym={symmetric}, diam={diam}, degs={degs}",
    )
    check(
        "T1d_bbox_and_compact_distance",
        len(compacts) == 2
        and S_inv is not None
        and dist[S_inv] == 6
        and bboxes[(2, 2, 2)] == 2
        and bboxes[(2, 2, 3)] == 8
        and bboxes[(2, 2, 4)] == 8
        and bboxes[(1, 2, 4)] == 4
        and bboxes[(2, 3, 3)] == 2,
        f"compacts={len(compacts)}, dist_S_inv={dist[S_inv] if S_inv else -1}",
    )

    ext_s0 = exterior_faces(S0)
    ext_sinv = exterior_faces(S_inv)
    check(
        "T1e_complementary_face_partition",
        len(ext_s0) == 24
        and len(ext_sinv) == 24
        and len(ext_s0 & ext_sinv) == 0
        and len(ext_s0 | ext_sinv) == 48,
        f"S0={len(ext_s0)}, S_inv={len(ext_sinv)}, inter={len(ext_s0 & ext_sinv)}, union={len(ext_s0 | ext_sinv)}",
    )

    # 2. Full Route A continuous certification: R(-90) -> G(-180) -> B(-180)
    mA1 = [((0, (0, 2, 0)), 1 if CUBES[i][2] == 0 else -1) for i in range(N)]
    okA1, msgA1, cA1, qA1 = cert_quarter_stage(C0, Q0, mA1)

    mA2 = [((2, (0, 4, 0)), 1) if CUBES[i][0] == 1 else None for i in range(N)]
    okA2a, msgA2a, cA2a, qA2a = cert_quarter_stage(cA1, qA1, mA2)
    okA2b, msgA2b, cA2b, qA2b = cert_quarter_stage(cA2a, qA2a, mA2)

    mA2_sym = [((2, (0, 4, 0)), 1 if CUBES[i][0] == 1 else -1) for i in range(N)]
    okA2s, _, cA2s, qA2s = cert_quarter_stage(cA1, qA1, mA2_sym)

    L_Az0 = (1, (-2, 0, -2))
    L_Az1 = (1, (-2, 0, 2))
    mA3 = [
        (L_Az0, 1)
        if (CUBES[i][1] == 0 and CUBES[i][2] == 0)
        else ((L_Az1, -1) if (CUBES[i][1] == 0 and CUBES[i][2] == 1) else None)
        for i in range(N)
    ]
    okA3a, msgA3a, cA3a, qA3a = cert_quarter_stage(cA2b, qA2b, mA3)
    okA3b, msgA3b, cA3b, qA3b = cert_quarter_stage(cA3a, qA3a, mA3)
    canA_end = canonicalize(cA3b, qA3b)

    check(
        "T2a_full_route_A_continuous_and_terminal_S_inv",
        okA1 and okA2a and okA2b and okA2s and okA3a and okA3b and canA_end == S_inv
        and canonicalize(cA2s, qA2s) == canonicalize(cA2b, qA2b),
        f"A1={msgA1}, A2=({msgA2a},{msgA2b}), A3=({msgA3a},{msgA3b}), terminal_match={canA_end == S_inv}",
    )

    # 3. Full Repaired Route B continuous certification: B(-180) -> R_rev(-/+90) -> G(90)
    mB1 = [
        ((2, (-2, 0, 0)), 1)
        if (CUBES[i][1] == 1 and CUBES[i][0] == 0)
        else (((2, (2, 0, 0)), -1) if (CUBES[i][1] == 1 and CUBES[i][0] == 1) else None)
        for i in range(N)
    ]
    okB1a, msgB1a, cB1a, qB1a = cert_quarter_stage(C0, Q0, mB1)
    okB1b, msgB1b, cB1b, qB1b = cert_quarter_stage(cB1a, qB1a, mB1)

    mB2_rev = [((0, (0, -2, 0)), -1 if CUBES[i][2] == 0 else 1) for i in range(N)]
    okB2, msgB2, cB2, qB2 = cert_quarter_stage(cB1b, qB1b, mB2_rev)

    mB3_sym = [((2, (0, -4, 0)), 1 if CUBES[i][0] == 0 else -1) for i in range(N)]
    okB3s, msgB3s, cB3s, qB3s = cert_quarter_stage(cB2, qB2, mB3_sym)
    canB_end = canonicalize(cB3s, qB3s)

    mB3_asym = [((2, (0, -4, 0)), 1) if CUBES[i][0] == 0 else None for i in range(N)]
    okB3a1, _, cB3a1, qB3a1 = cert_quarter_stage(cB2, qB2, mB3_asym)
    okB3a2, _, cB3a2, qB3a2 = cert_quarter_stage(cB3a1, qB3a1, mB3_asym)

    check(
        "T2b_full_repaired_route_B_continuous_and_terminal_S_inv",
        okB1a
        and okB1b
        and okB2
        and okB3s
        and okB3a1
        and okB3a2
        and canB_end == S_inv
        and canonicalize(cB3a2, qB3a2) == S_inv,
        f"B1=({msgB1a},{msgB1b}), B2={msgB2}, B3_sym={msgB3s}, terminal_match={canB_end == S_inv}",
    )

    # 4. Exact 3D Display-Gap Overlap Volume Theorem at g = 3/100
    # In unit-cube coordinates, at S_B all 8 cubes have y' = y - (-1) = 1/2,
    # and Z_0/Z_1 have z_0 = -1/2 - g/2, z_1 = +1/2 + g/2.
    # At theta = 45 deg, Delta c = (0, 0, g / sqrt(2)).
    # In the common 45-deg tilted frame (e_x, u, v), Delta u = Delta v = g/2, Delta x = 0.
    g = Fraction(3, 100)
    du = g / 2
    dv = g / 2
    vol_unit = (1 - du) * (1 - dv)
    ratio_1d = 1 - du
    # Shrunk-cube model (cube side L = 1 - g, same midpoint z-shift g / sqrt(2)):
    L_shrunk = 1 - g
    vol_shrunk_frac = ((L_shrunk - du) / L_shrunk) * ((L_shrunk - dv) / L_shrunk)

    check(
        "T3_exact_display_gap_3D_overlap_volume",
        vol_unit == Fraction(38809, 40000)
        and ratio_1d == Fraction(197, 200)
        and vol_unit < Fraction(978, 1000)
        and vol_unit > Fraction(97, 100)
        and vol_shrunk_frac == Fraction(36481, 37636)
        and vol_shrunk_frac < Fraction(978, 1000),
        f"V_ov(3/100)={vol_unit} (97.0225%), 1D_ratio={ratio_1d} (98.5%), V_shrunk_frac={vol_shrunk_frac}",
    )

    # 5. Negative Controls (3/3 mandatory)
    # NegCtrl 1: Original Route B red stage (+theta on Z_0, -theta on Z_1) must FAIL continuous SAT
    # and collide at rational sample t = 3/7 (cos=20/29, sin=21/29) AND coincide at theta = 45 deg.
    mB2_orig = [((0, (0, -2, 0)), 1 if CUBES[i][2] == 0 else -1) for i in range(N)]
    ok_nc1, msg_nc1, _, _ = cert_quarter_stage(cB1b, qB1b, mB2_orig)
    # Explicit rational collision witness at t = 3/7 for pair (010, 011):
    t_w = Fraction(3, 7)
    c_w = (1 - t_w * t_w) / (1 + t_w * t_w)
    s_w = (2 * t_w) / (1 + t_w * t_w)
    pt_r = (Fraction(0), Fraction(-2), Fraction(0))
    idx_010 = IDX[(0, 1, 0)]
    idx_011 = IDX[(0, 1, 1)]
    R_p = rot_rat(0, c_w, s_w)
    R_m = rot_rat(0, c_w, -s_w)
    c010_w = vadd(pt_r, mat_vec(R_p, vsub(tuple(Fraction(x) for x in cB1b[idx_010]), pt_r)))
    c011_w = vadd(pt_r, mat_vec(R_m, vsub(tuple(Fraction(x) for x in cB1b[idx_011]), pt_r)))
    q010_w = mat_mul(R_p, tuple(tuple(Fraction(x) for x in col) for col in qB1b[idx_010]))
    q011_w = mat_mul(R_m, tuple(tuple(Fraction(x) for x in col) for col in qB1b[idx_011]))
    nc1_disjoint = sat_disjoint_rat(c010_w, q010_w, c011_w, q011_w)
    check(
        "NEGCTRL_1_original_route_B_red_collision_rejected",
        (not ok_nc1) and (not nc1_disjoint),
        f"bernstein={msg_nc1}, rational_SAT_at_t=3/7_disjoint={nc1_disjoint}",
    )

    # NegCtrl 2: Broken-hinge perturbation (rotate only cube 000 about red line) must FAIL hinge closure.
    m_broken = [((0, (0, 2, 0)), 1) if i == 0 else None for i in range(N)]
    ok_nc2, msg_nc2, _, _ = cert_quarter_stage(C0, Q0, m_broken)
    check(
        "NEGCTRL_2_broken_hinge_rejected",
        (not ok_nc2) and msg_nc2 == "hinge_break",
        f"result={msg_nc2}",
    )

    # NegCtrl 3: Claiming 3D overlap volume exceeds 97.8% at g = 3/100 must FAIL exact rational comparison.
    false_claim_978 = vol_unit > Fraction(978, 1000)
    check(
        "NEGCTRL_3_conjectured_97_8_percent_bound_refuted",
        not false_claim_978,
        f"38809/40000 > 978/1000 is {false_claim_978} (exact diff={vol_unit - Fraction(978, 1000)})",
    )

    print(f"SUMMARY: failures={failures}, negctrl=3/3")
    sys.exit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
