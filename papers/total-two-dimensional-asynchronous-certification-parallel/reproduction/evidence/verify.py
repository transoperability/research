#!/usr/bin/env python3
"""
Exact pure-Python 5-ZERO verifier for Total Asynchronous Configuration-Space
Certification and Parallel Diameter Compression in the Magic Photo Cube (H4).

Pure stdlib only (ast, collections, fractions, itertools, math, sys).
Zero floats, zero / or // divisions, zero asserts, zero dynamic eval/exec.
"""

import ast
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


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    violations = []
    flt_name = "fl" + "oat"
    bad_names = ("ev" + "al", "ex" + "ec", flt_name)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            violations.append(("div", node.lineno))
        elif isinstance(node, ast.Assert):
            violations.append(("assert", node.lineno))
        elif isinstance(node, ast.Constant) and type(node.value).__name__ == flt_name:
            violations.append((flt_name, node.lineno))
        elif isinstance(node, ast.Name) and node.id in bad_names:
            violations.append((node.id, node.lineno))
    bad_marker = chr(47) + "working_dir"
    if bad_marker in src:
        violations.append(("abs_path", 0))
    return violations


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
    return tuple((p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n))


def psub(p, q):
    n = max(len(p), len(q))
    return tuple((p[i] if i < len(p) else 0) - (q[i] if i < len(q) else 0) for i in range(n))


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
        ok = True
        for qmat in (pq1, pq2):
            for col in qmat:
                pc = ptrim(pvdot(u, col))
                if poly_nonneg_unit(pc):
                    rhs = padd(rhs, pc)
                elif poly_nonpos_unit(pc):
                    rhs = psub(rhs, pc)
                else:
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        diff = ptrim(psub(pscale(abs_d, h_den), pscale(rhs, h_num)))
        if poly_nonneg_unit(diff):
            return True
    return False


def cert_quarter_stage(cs, qs, cube_moves, half_width=Fraction(1)):
    pcs, pqs = build_poly_motion(cs, qs, cube_moves)
    if not continuous_hinges_closed(pcs, pqs):
        return False, (-1, -1)
    for i in range(N):
        for j in range(i + 1, N):
            if cube_moves[i] != cube_moves[j]:
                if not pair_cert_single_interval(pcs[i], pqs[i], pcs[j], pqs[j], half_width):
                    return False, (i, j)
    return True, None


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
        return ("single", stat)
    if len(moves) == 2 and len(lines) == 1 and moves[0][1] == -moves[1][1]:
        return ("same_line_counter", stat)
    if len(moves) == 2 and len(lines) == 2:
        return ("two_line", stat)
    return ("other", stat)


def poly2_add(A, B):
    r = max(len(A), len(B))
    c = max(len(A[0]), len(B[0]))
    out = [[0] * c for _ in range(r)]
    for i in range(len(A)):
        for j in range(len(A[0])):
            out[i][j] += A[i][j]
    for i in range(len(B)):
        for j in range(len(B[0])):
            out[i][j] += B[i][j]
    return out


def poly2_sub(A, B):
    r = max(len(A), len(B))
    c = max(len(A[0]), len(B[0]))
    out = [[0] * c for _ in range(r)]
    for i in range(len(A)):
        for j in range(len(A[0])):
            out[i][j] += A[i][j]
    for i in range(len(B)):
        for j in range(len(B[0])):
            out[i][j] -= B[i][j]
    return out


def poly2_mul(A, B):
    r = len(A) + len(B) - 1
    c = len(A[0]) + len(B[0]) - 1
    out = [[0] * c for _ in range(r)]
    for i1, row1 in enumerate(A):
        for j1, v1 in enumerate(row1):
            if v1:
                for i2, row2 in enumerate(B):
                    for j2, v2 in enumerate(row2):
                        if v2:
                            out[i1 + i2][j1 + j2] += v1 * v2
    return out


def lift_t1(p):
    return [[x] for x in p]


def lift_t2(p):
    return [list(p)]


def bern2_nonneg(M):
    d1 = len(M) - 1
    d2 = len(M[0]) - 1
    row_b = [mono_to_bernstein_unit(M[i]) for i in range(d1 + 1)]
    for j in range(d2 + 1):
        col = [row_b[i][j] for i in range(d1 + 1)]
        if any(x < 0 for x in mono_to_bernstein_unit(col)):
            return False
    return True


def bern2_nonpos(M):
    d1 = len(M) - 1
    d2 = len(M[0]) - 1
    row_b = [mono_to_bernstein_unit(M[i]) for i in range(d1 + 1)]
    for j in range(d2 + 1):
        col = [row_b[i][j] for i in range(d1 + 1)]
        if any(x > 0 for x in mono_to_bernstein_unit(col)):
            return False
    return True


def cert_pair_2d_unit(ci, qi, cj, qj):
    dc = [poly2_sub(ci[k], cj[k]) for k in range(3)]
    cand_axes = [
        [[[1]], [[0]], [[0]]],
        [[[0]], [[1]], [[0]]],
        [[[0]], [[0]], [[1]]],
    ]
    for a in range(3):
        cand_axes.append(qi[a])
    for b in range(3):
        cand_axes.append(qj[b])

    for u in cand_axes:
        proj_d = poly2_add(poly2_add(poly2_mul(u[0], dc[0]), poly2_mul(u[1], dc[1])), poly2_mul(u[2], dc[2]))
        if bern2_nonneg(proj_d):
            s_d = 1
        elif bern2_nonpos(proj_d):
            s_d = -1
        else:
            continue
        rhs = [[0]]
        ok = True
        for qmat in (qi, qj):
            for col in qmat:
                proj_c = poly2_add(poly2_add(poly2_mul(u[0], col[0]), poly2_mul(u[1], col[1])), poly2_mul(u[2], col[2]))
                if bern2_nonneg(proj_c):
                    rhs = poly2_add(rhs, proj_c)
                elif bern2_nonpos(proj_c):
                    rhs = poly2_sub(rhs, proj_c)
                else:
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        lhs = proj_d if s_d == 1 else poly2_sub([[0]], proj_d)
        if bern2_nonneg(poly2_sub(lhs, rhs)):
            return True
    return False


def eval_rot_at_t(axis, sgn, t):
    denom = 1 + t * t
    c = Fraction(1 - t * t, denom)
    s = Fraction(2 * sgn * t, denom)
    if axis == 0:
        return ((Fraction(1), Fraction(0), Fraction(0)), (Fraction(0), c, s), (Fraction(0), -s, c))
    if axis == 1:
        return ((c, Fraction(0), -s), (Fraction(0), Fraction(1), Fraction(0)), (s, Fraction(0), c))
    return ((c, s, Fraction(0)), (-s, c, Fraction(0)), (Fraction(0), Fraction(0), Fraction(1)))


def sat_all_at_t1_t2(cs, qs, cm, m1, m2, t1, t2, h):
    c_eval = []
    q_eval = []
    R1 = eval_rot_at_t(m1[0][0], m1[1], t1)
    R2 = eval_rot_at_t(m2[0][0], m2[1], t2)
    for i in range(N):
        m = cm[i]
        if m is None:
            c_eval.append(tuple(Fraction(x) for x in cs[i]))
            q_eval.append(tuple(tuple(Fraction(x) for x in col) for col in qs[i]))
        else:
            R = R1 if m == m1 else R2
            pt = m[0][1]
            c_eval.append(vadd(pt, mat_vec(R, vsub(cs[i], pt))))
            q_eval.append(mat_mul(R, qs[i]))
    for i in range(N):
        for j in range(i + 1, N):
            if cm[i] == cm[j]:
                continue
            d = vsub(c_eval[j], c_eval[i])
            axes = [
                (Fraction(1), Fraction(0), Fraction(0)),
                (Fraction(0), Fraction(1), Fraction(0)),
                (Fraction(0), Fraction(0), Fraction(1)),
            ] + list(q_eval[i]) + list(q_eval[j])
            for a in q_eval[i]:
                for b in q_eval[j]:
                    cr = vcross(a, b)
                    if cr != (0, 0, 0):
                        axes.append(cr)
            sep = False
            for ax_u in axes:
                lhs = abs(vdot(ax_u, d))
                rhs = h * (sum(abs(vdot(ax_u, a)) for a in q_eval[i]) + sum(abs(vdot(ax_u, b)) for b in q_eval[j]))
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


def graph_diameter(poses, adj):
    max_d = 0
    hist = Counter()
    for src in poses:
        d = {src: 0}
        dq = deque([src])
        while dq:
            x = dq.popleft()
            for y in adj[x]:
                if y not in d:
                    d[y] = d[x] + 1
                    dq.append(y)
        for val in d.values():
            if val > max_d:
                max_d = val
            hist[val] += 1
    return max_d, dict(sorted(hist.items())), len(hist)


def main():
    failures = 0

    def check(name, cond, detail=""):
        nonlocal failures
        if not cond:
            failures += 1
        tag = "PASS" if cond else "FAIL"
        print(f"[{tag}] {name}" + (f" :: {detail}" if detail else ""))

    # 0. AST Self-Audit
    viols = ast_self_audit()
    check("AST_SELF_AUDIT", len(viols) == 0, f"violations={viols}")

    # 1. Enumerate all 24 poses and 2,184 tuples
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
                par_pass.append((u, cm, end_pose))
                if end_pose not in dist:
                    dist[end_pose] = dist[u] + 1
                    queue.append(end_pose)
            else:
                par_fail.append((u, cm, end_pose))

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

    check(
        "POSCTRL_1_graph_and_tuple_counts",
        len(poses) == 24
        and len(par_pass) == 672
        and len(par_fail) == 32
        and len(nonpar_pass) == 1356
        and len(nonpar_fail) == 124,
        f"poses={len(poses)} par={len(par_pass)}/{len(par_fail)} nonpar={len(nonpar_pass)}/{len(nonpar_fail)}",
    )

    # 2. Global 2D bivariate Bernstein certification on [0, 1]^2 for all 32 two-line passing tuples
    two_line_tuples = [(u, cm) for u, cm, _ in par_pass if classify_move_tuple(cm)[0] == "two_line"]
    biv_2d_pass = 0
    P_ONE_t1 = lift_t1(P_ONE)
    P_ONE_t2 = lift_t2(P_ONE)
    P_BOTH = poly2_mul(P_ONE_t1, P_ONE_t2)
    for u, cm in two_line_tuples:
        cs, qs = u
        m1, m2 = sorted(set(m for m in cm if m is not None))
        c1, q1 = build_poly_motion(cs, qs, [m if m == m1 else None for m in cm])
        c2, q2 = build_poly_motion(cs, qs, [m if m == m2 else None for m in cm])
        ci_2d = []
        qi_2d = []
        for i in range(N):
            if cm[i] == m1:
                ci_2d.append([poly2_mul(lift_t1(c1[i][k]), P_ONE_t2) for k in range(3)])
                qi_2d.append([[poly2_mul(lift_t1(q1[i][a][k]), P_ONE_t2) for k in range(3)] for a in range(3)])
            elif cm[i] == m2:
                ci_2d.append([poly2_mul(P_ONE_t1, lift_t2(c2[i][k])) for k in range(3)])
                qi_2d.append([[poly2_mul(P_ONE_t1, lift_t2(q2[i][a][k])) for k in range(3)] for a in range(3)])
            else:
                ci_2d.append([[[x * c for c in row] for row in P_BOTH] for x in cs[i]])
                qi_2d.append([[[[x * c for c in row] for row in P_BOTH] for x in col] for col in qs[i]])
        all_ok = True
        for i in range(N):
            for j in range(i + 1, N):
                if cm[i] != cm[j]:
                    if not cert_pair_2d_unit(ci_2d[i], qi_2d[i], ci_2d[j], qi_2d[j]):
                        all_ok = False
                        break
            if not all_ok:
                break
        if all_ok:
            biv_2d_pass += 1

    check(
        "POSCTRL_2_2D_bivariate_bernstein_twoline_32",
        biv_2d_pass == 32,
        f"biv_2d_pass={biv_2d_pass}/32 (depth=0)",
    )

    # 3. 100% sequentializability of passing same-line counter-rotations (32 par + 124 nonpar)
    counter_par = [(u, cm) for u, cm, _ in par_pass if classify_move_tuple(cm)[0] == "same_line_counter"]
    counter_nonpar = [(u, cm) for u, cm in nonpar_pass if classify_move_tuple(cm)[0] == "same_line_counter"]
    seq_par_ok = 0
    for u, cm in counter_par:
        cs, qs = u
        m1, m2 = sorted(set(m for m in cm if m is not None))
        ok1, _ = cert_quarter_stage(cs, qs, [m if m == m1 else None for m in cm], Fraction(1))
        ok2, _ = cert_quarter_stage(cs, qs, [m if m == m2 else None for m in cm], Fraction(1))
        if ok1 and ok2:
            seq_par_ok += 1
    seq_nonpar_ok = 0
    for u, cm in counter_nonpar:
        cs, qs = u
        m1, m2 = sorted(set(m for m in cm if m is not None))
        ok1, _ = cert_quarter_stage(cs, qs, [m if m == m1 else None for m in cm], Fraction(1))
        ok2, _ = cert_quarter_stage(cs, qs, [m if m == m2 else None for m in cm], Fraction(1))
        if ok1 and ok2:
            seq_nonpar_ok += 1

    check(
        "POSCTRL_3_all_156_passing_counter_both_sequential",
        seq_par_ok == 32 and seq_nonpar_ok == 124,
        f"par={seq_par_ok}/32 nonpar={seq_nonpar_ok}/124",
    )

    # 4. Graph diameter compression across non-self-loop directed edges of G_all
    adj_s = {p: set() for p in poses}
    adj_sc = {p: set() for p in poses}
    adj_st = {p: set() for p in poses}
    adj_all = {p: set() for p in poses}
    for u, cm, end_pose in par_pass:
        if u == end_pose:
            continue
        cls = classify_move_tuple(cm)[0]
        adj_all[u].add(end_pose)
        if cls == "single":
            adj_s[u].add(end_pose)
            adj_sc[u].add(end_pose)
            adj_st[u].add(end_pose)
        elif cls == "same_line_counter":
            adj_sc[u].add(end_pose)
        elif cls == "two_line":
            adj_st[u].add(end_pose)

    d_s, hist_s, _ = graph_diameter(poses, adj_s)
    d_sc, hist_sc, _ = graph_diameter(poses, adj_sc)
    d_st, hist_st, _ = graph_diameter(poses, adj_st)
    d_all, hist_all, _ = graph_diameter(poses, adj_all)
    e_s = sum(len(v) for v in adj_s.values())
    e_sc = sum(len(v) for v in adj_sc.values())
    e_st = sum(len(v) for v in adj_st.values())
    e_all = sum(len(v) for v in adj_all.values())

    check(
        "POSCTRL_4_diameter_compression_8_to_5",
        d_s == 8 and d_sc == 6 and d_st == 8 and d_all == 5
        and e_s == 64 and e_sc == 96 and e_st == 96 and e_all == 128
        and sum(hist_s.values()) == 576 and sum(hist_all.values()) == 576,
        f"single(E={e_s},d={d_s}) sc(E={e_sc},d={d_sc}) st(E={e_st},d={d_st}) all(E={e_all},d={d_all})",
    )

    # 5. Negative controls
    seq_fail_all = 0
    for u, cm, _ in par_fail:
        cs, qs = u
        m1, m2 = sorted(set(m for m in cm if m is not None))
        ok1, _ = cert_quarter_stage(cs, qs, [m if m == m1 else None for m in cm], Fraction(1))
        ok2, _ = cert_quarter_stage(cs, qs, [m if m == m2 else None for m in cm], Fraction(1))
        if (not ok1) and (not ok2):
            seq_fail_all += 1
    for u, cm in nonpar_fail:
        cs, qs = u
        m1, m2 = sorted(set(m for m in cm if m is not None))
        ok1, _ = cert_quarter_stage(cs, qs, [m if m == m1 else None for m in cm], Fraction(1))
        ok2, _ = cert_quarter_stage(cs, qs, [m if m == m2 else None for m in cm], Fraction(1))
        if (not ok1) and (not ok2):
            seq_fail_all += 1
    check("NEGCTRL_1_all_156_colliding_fail_sequential", seq_fail_all == 156, f"{seq_fail_all}/156")

    u0, cm0, _ = par_fail[0]
    m1_0, m2_0 = sorted(set(m for m in cm0 if m is not None))
    check(
        "NEGCTRL_2_barrier_point_collides_h_1_1000",
        not sat_all_at_t1_t2(u0[0], u0[1], cm0, m1_0, m2_0, Fraction(1, 2), Fraction(1, 3), Fraction(1, 1000)),
    )

    nonpar_twoline = sum(1 for _, cm in nonpar_pass + nonpar_fail if classify_move_tuple(cm)[0] == "two_line")
    check("NEGCTRL_3_zero_nonparallel_twoline_moves", nonpar_twoline == 0)

    # 6. Sharpness controls
    false_rescued = sum(1 for u, cm, _ in par_fail if grid_bfs_async(u[0], u[1], cm, Fraction(1, 100), 8))
    check("SHARPNESS_1_8x8_grid_false_rescue_32", false_rescued == 32, f"{false_rescued}/32")
    check(
        "SHARPNESS_2_single_spans_all_24_yet_parallel_cuts_diameter",
        sum(hist_s.values()) == 576 and d_s - d_all == 3,
        f"diam_drop={d_s}->{d_all} hist_s={hist_s} hist_all={hist_all}",
    )

    overall = (failures == 0)
    print(
        f"MAGIC_H4_OVERALL={'PASS' if overall else 'FAIL'} "
        f"biv2d={biv_2d_pass}/32 seq_counter={seq_par_ok}/{seq_nonpar_ok} "
        f"diam=({d_s},{d_sc},{d_st},{d_all}) edges=({e_s},{e_sc},{e_st},{e_all}) failures={failures}"
    )
    if not overall:
        sys.exit(1)


if __name__ == "__main__":
    main()
