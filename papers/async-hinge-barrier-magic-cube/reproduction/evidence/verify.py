#!/usr/bin/env python3
"""
Exact pure-Python verifier for asynchronous timing invariance and
codimension-one topological collision barriers in the Magic Photo Cube.

Pure stdlib only (int, Fraction, math.comb, collections, itertools, sys).
Zero floats, zero / or // divisions, zero asserts, zero dynamic eval/exec.
"""

from collections import Counter, deque
from fractions import Fraction
from itertools import product
from math import comb
import sys

CUBES = list(product((0, 1), repeat=3))
N = 8
IDX = {c: i for i, c in enumerate(CUBES)}

# Initial compact block S_0 in doubled coordinates (cube half-width h = 1)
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


def mono_to_bernstein_unit(p):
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


def rot_poly_comp_90_minus_theta(axis, sgn):
    """Scaled by (1 + t1^2): cos(pi/2 - theta1) = 2*t1, sin(pi/2 - theta1) = 1 - t1^2."""
    p_c = (0, 2, 0)
    p_s = (sgn, 0, -sgn)
    p_ns = (-sgn, 0, sgn)
    if axis == 0:
        return (
            (P_ONE, P_ZERO, P_ZERO),
            (P_ZERO, p_c, p_s),
            (P_ZERO, p_ns, p_c),
        )
    if axis == 1:
        return (
            (p_c, P_ZERO, p_ns),
            (P_ZERO, P_ONE, P_ZERO),
            (p_s, P_ZERO, p_c),
        )
    return (
        (p_c, p_s, P_ZERO),
        (p_ns, p_c, P_ZERO),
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


def pair_cert_single_interval(pc1, pq1, pc2, pq2, half_width=Fraction(1)):
    d = pvsub(pc2, pc1)
    h_num = half_width.numerator
    h_den = half_width.denominator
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
        diff_poly = ptrim(psub(pscale(abs_d, h_den), pscale(rhs, h_num)))
        if poly_nonneg_unit(diff_poly):
            return True
    return False


def cert_quarter_stage(cs, qs, cube_moves, half_width=Fraction(1)):
    pcs, pqs = build_poly_motion(cs, qs, cube_moves)
    if not continuous_hinges_closed(pcs, pqs):
        return False, "hinge_break"
    for i in range(N):
        for j in range(i + 1, N):
            if cube_moves[i] == cube_moves[j]:
                continue
            if not pair_cert_single_interval(pcs[i], pqs[i], pcs[j], pqs[j], half_width):
                return False, "sep_fail"
    return True, "OK"


def enumerate_cuts(cs, qs, parallel=True):
    line_to_h = {}
    for hi, h in enumerate(HINGES):
        L = hinge_line(cs, qs, h)
        line_to_h.setdefault(L, []).append(hi)
    lines = sorted(line_to_h.keys())
    cuts = []
    if parallel:
        cuts = [(L,) for L in lines if len(line_to_h[L]) >= 2]
        for i in range(len(lines)):
            for j in range(i + 1, len(lines)):
                if lines[i][0] == lines[j][0]:
                    cuts.append((lines[i], lines[j]))
    else:
        for i in range(len(lines)):
            for j in range(i + 1, len(lines)):
                if lines[i][0] != lines[j][0]:
                    cuts.append((lines[i], lines[j]))
    return line_to_h, cuts


def endpoint_valid_tuples_at_pose(cs, qs, parallel=True):
    line_to_h, cuts = enumerate_cuts(cs, qs, parallel=parallel)
    out = []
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
            if n_move == 0:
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
            cube_moves = [assign[comp[i]] for i in range(N)]
            out.append((cube_moves, canonicalize(ncs, nqs)))
    return out


def classify_move_tuple(cm):
    moves = sorted(set(m for m in cm if m is not None))
    lines = set(m[0] for m in moves)
    stat = sum(1 for m in cm if m is None)
    if len(moves) == 1:
        return "single", stat
    if len(moves) == 2 and len(lines) == 1 and moves[0][1] == -moves[1][1]:
        return "same_line_counter", stat
    if len(moves) == 2 and len(lines) == 2:
        return "two_line", stat
    return "other", stat


def barrier_zero_pairs_on_diagonal(cs, qs, cm):
    """Count cube pairs with Delta c_{i,j}(t1, (1-t1)/(1+t1)) == (0,0,0) identically in Z[t1]."""
    moves = sorted(set(m for m in cm if m is not None))
    m1 = moves[0]
    pcs = []
    for i in range(N):
        m = cm[i]
        (ax, pt), sgn = m
        R = rot_poly_scaled(ax, sgn) if m == m1 else rot_poly_comp_90_minus_theta(ax, sgn)
        pt_p = tuple(pscale(P_ONE, x) for x in pt)
        pcs.append(pvadd(pt_p, pmat_vec_int(R, vsub(cs[i], pt))))
    zp = 0
    for i in range(N):
        for j in range(i + 1, N):
            if cm[i] == cm[j]:
                continue
            dc = pvsub(pcs[j], pcs[i])
            if all(ptrim(p) == (0,) for p in dc):
                zp += 1
    return zp


def eval_rot_at_t(axis, sgn, t):
    den = 1 + t * t
    den_inv = Fraction(den.denominator, den.numerator)
    c = (1 - t * t) * den_inv
    s = (2 * sgn * t) * den_inv
    if axis == 0:
        return ((Fraction(1), Fraction(0), Fraction(0)), (Fraction(0), c, s), (Fraction(0), -s, c))
    if axis == 1:
        return ((c, Fraction(0), -s), (Fraction(0), Fraction(1), Fraction(0)), (s, Fraction(0), c))
    return ((c, s, Fraction(0)), (-s, c, Fraction(0)), (Fraction(0), Fraction(0), Fraction(1)))


def sat_all_at_t1_t2(cs, qs, cm, m1, m2, t1, t2, h):
    c_pos = []
    q_ori = []
    for i in range(N):
        m = cm[i]
        if m is None:
            c_pos.append(tuple(Fraction(x) for x in cs[i]))
            q_ori.append(tuple(tuple(Fraction(x) for x in col) for col in qs[i]))
        else:
            t = t1 if m == m1 else t2
            (ax, pt), sgn = m
            R = eval_rot_at_t(ax, sgn, t)
            c_pos.append(vadd(tuple(Fraction(x) for x in pt), mat_vec(R, vsub(cs[i], pt))))
            q_ori.append(mat_mul(R, qs[i]))
    for i in range(N):
        for j in range(i + 1, N):
            if cm[i] == cm[j]:
                continue
            d = vsub(c_pos[j], c_pos[i])
            qi = q_ori[i]
            qj = q_ori[j]
            axes = list(qi) + list(qj)
            for a in qi:
                for b in qj:
                    cr = vcross(a, b)
                    if cr != (Fraction(0), Fraction(0), Fraction(0)):
                        axes.append(cr)
            sep = False
            for ax_u in axes:
                lhs = abs(vdot(ax_u, d))
                rhs = h * (sum(abs(vdot(ax_u, a)) for a in qi) + sum(abs(vdot(ax_u, b)) for b in qj))
                if lhs >= rhs:
                    sep = True
                    break
            if not sep:
                return False
    return True


def grid_bfs_async(cs, qs, cm, h, grid_n):
    m1, m2 = sorted(set(m for m in cm if m is not None))
    q = deque([(0, 0)])
    seen = {(0, 0)}
    while q:
        r, c = q.popleft()
        if (r, c) == (grid_n, grid_n):
            return True
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr <= grid_n and 0 <= nc <= grid_n and (nr, nc) not in seen:
                if sat_all_at_t1_t2(cs, qs, cm, m1, m2, Fraction(nr, grid_n), Fraction(nc, grid_n), h):
                    seen.add((nr, nc))
                    q.append((nr, nc))
    return False


def main():
    failures = 0

    def check(name, cond, detail=""):
        nonlocal failures
        if not cond:
            failures += 1
        tag = "PASS" if cond else "FAIL"
        print(f"[{tag}] {name}" + (f" :: {detail}" if detail else ""))

    S0 = canonicalize(C0, Q0)
    dist = {S0: 0}
    queue = deque([S0])
    par_pass = []
    par_fail = []

    while queue:
        u = queue.popleft()
        cs, qs = u
        for cm, end_pose in endpoint_valid_tuples_at_pose(cs, qs, parallel=True):
            ok_c, _ = cert_quarter_stage(cs, qs, cm, Fraction(1))
            if ok_c:
                par_pass.append((u, cm))
                if end_pose not in dist:
                    dist[end_pose] = dist[u] + 1
                    queue.append(end_pose)
            else:
                par_fail.append((u, cm))

    poses = list(dist.keys())
    nonpar_pass = []
    nonpar_fail = []
    for u in poses:
        cs, qs = u
        for cm, _ in endpoint_valid_tuples_at_pose(cs, qs, parallel=False):
            ok_c, _ = cert_quarter_stage(cs, qs, cm, Fraction(1))
            if ok_c:
                nonpar_pass.append((u, cm))
            else:
                nonpar_fail.append((u, cm))

    check("POSCTRL_1_graph_counts",
          len(poses) == 24 and len(par_pass) == 672 and len(par_fail) == 32
          and len(nonpar_pass) == 1356 and len(nonpar_fail) == 124,
          f"poses={len(poses)} par={len(par_pass)}/{len(par_fail)} nonpar={len(nonpar_pass)}/{len(nonpar_fail)}")

    # 1. Structure classification across all 2,184 tuples
    par_pass_cls = Counter(classify_move_tuple(cm) for _, cm in par_pass)
    par_fail_cls = Counter(classify_move_tuple(cm) for _, cm in par_fail)
    nonpar_pass_cls = Counter(classify_move_tuple(cm) for _, cm in nonpar_pass)
    nonpar_fail_cls = Counter(classify_move_tuple(cm) for _, cm in nonpar_fail)

    check("THM1_all_156_failures_same_line_counter_partition_complete",
          par_fail_cls == Counter({("same_line_counter", 0): 32})
          and nonpar_fail_cls == Counter({("same_line_counter", 0): 124}),
          f"par_fail={dict(par_fail_cls)} nonpar_fail={dict(nonpar_fail_cls)}")

    par_single = sum(v for (k, _), v in par_pass_cls.items() if k == "single")
    nonpar_single = sum(v for (k, _), v in nonpar_pass_cls.items() if k == "single")
    check("THM2_all_passing_counter_and_twoline_structure",
          par_single == 608
          and par_pass_cls[("same_line_counter", 0)] == 32
          and par_pass_cls[("two_line", 4)] == 32
          and nonpar_single == 1232
          and nonpar_pass_cls[("same_line_counter", 0)] == 124
          and sum(par_pass_cls.values()) == 672
          and sum(nonpar_pass_cls.values()) == 1356,
          f"par_single={par_single} nonpar_single={nonpar_single}")

    # 2. Exact symbolic diagonal barrier theta1 + theta2 = pi/2 across all 156 failures
    par_zp = Counter(barrier_zero_pairs_on_diagonal(u[0], u[1], cm) for u, cm in par_fail)
    nonpar_zp = Counter(barrier_zero_pairs_on_diagonal(u[0], u[1], cm) for u, cm in nonpar_fail)
    check("THM1_symbolic_diagonal_barrier_156",
          par_zp == Counter({2: 28, 4: 4}) and nonpar_zp == Counter({2: 106, 4: 18}),
          f"par_zp={dict(par_zp)} nonpar_zp={dict(nonpar_zp)}")

    # 3. Sequential two-stage verification of all 32 two-line passing tuples (both orders)
    two_line_tuples = [(u, cm) for u, cm in par_pass if classify_move_tuple(cm)[0] == "two_line"]
    seq_both_ok = 0
    for u, cm in two_line_tuples:
        cs, qs = u
        m1, m2 = sorted(set(m for m in cm if m is not None))
        ok_a1, _ = cert_quarter_stage(cs, qs, [m if m == m1 else None for m in cm], Fraction(1))
        ncs_a = list(cs)
        nqs_a = list(qs)
        for i in range(N):
            if cm[i] == m1:
                (ax, pt), sgn = m1
                R = rot_int_90(ax, sgn)
                ncs_a[i] = vadd(pt, mat_vec(R, vsub(cs[i], pt)))
                nqs_a[i] = mat_mul(R, qs[i])
        ok_a2, _ = cert_quarter_stage(tuple(ncs_a), tuple(nqs_a), [m if m == m2 else None for m in cm], Fraction(1))
        ok_b1, _ = cert_quarter_stage(cs, qs, [m if m == m2 else None for m in cm], Fraction(1))
        ncs_b = list(cs)
        nqs_b = list(qs)
        for i in range(N):
            if cm[i] == m2:
                (ax, pt), sgn = m2
                R = rot_int_90(ax, sgn)
                ncs_b[i] = vadd(pt, mat_vec(R, vsub(cs[i], pt)))
                nqs_b[i] = mat_mul(R, qs[i])
        ok_b2, _ = cert_quarter_stage(tuple(ncs_b), tuple(nqs_b), [m if m == m1 else None for m in cm], Fraction(1))
        if ok_a1 and ok_a2 and ok_b1 and ok_b2:
            seq_both_ok += 1

    check("THM2_twoline_32_both_sequential_orders_pass",
          seq_both_ok == 32, f"seq_both_ok={seq_both_ok}/32")

    # 4. Negative controls: sequential endpoints (1,0) and (0,1) fail for ALL 156 colliding tuples
    seq_fail_all = 0
    for u, cm in par_fail + nonpar_fail:
        cs, qs = u
        m1, m2 = sorted(set(m for m in cm if m is not None))
        ok1, _ = cert_quarter_stage(cs, qs, [m if m == m1 else None for m in cm], Fraction(1))
        ok2, _ = cert_quarter_stage(cs, qs, [m if m == m2 else None for m in cm], Fraction(1))
        if (not ok1) and (not ok2):
            seq_fail_all += 1
    check("NEGCTRL_1_all_156_fail_both_sequential_single_stages",
          seq_fail_all == 156, f"seq_fail={seq_fail_all}/156")

    # 5. Negative control 2: On the barrier line theta1 + theta2 = pi/2, exact rational point
    # (t1, t2) = (1/2, 1/3) (since (1 - 1/2)/(1 + 1/2) = 1/3) collides for all h > 0 on par_fail[0]
    u0, cm0 = par_fail[0]
    m1_0, m2_0 = sorted(set(m for m in cm0 if m is not None))
    barrier_pt_fails_small_h = not sat_all_at_t1_t2(
        u0[0], u0[1], cm0, m1_0, m2_0, Fraction(1, 2), Fraction(1, 3), Fraction(1, 1000)
    )
    check("NEGCTRL_2_rational_barrier_point_collides_at_h_1_1000", barrier_pt_fails_small_h)

    # 6. Sharpness control: 8x8 discrete grid at h = 1/100 falsely rescues all 32 parallel failures
    # by stepping across theta1 + theta2 = pi/2 without sampling it
    false_rescued = sum(1 for u, cm in par_fail if grid_bfs_async(u[0], u[1], cm, Fraction(1, 100), 8))
    check("SHARPNESS_1_discrete_8x8_grid_false_rescue_32", false_rescued == 32, f"false_rescued={false_rescued}/32")

    overall = (failures == 0)
    print(
        f"ASYNC_BARRIER_PASS poses={len(poses)} par_fail={len(par_fail)} nonpar_fail={len(nonpar_fail)} "
        f"diag_par_2_4={par_zp[2]}/{par_zp[4]} diag_nonpar_2_4={nonpar_zp[2]}/{nonpar_zp[4]} "
        f"twoline_seq={seq_both_ok}/32 false_grid={false_rescued}/32 failures={failures}"
    )
    if not overall:
        sys.exit(1)


if __name__ == "__main__":
    main()
