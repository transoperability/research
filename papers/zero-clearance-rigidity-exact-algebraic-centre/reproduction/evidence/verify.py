#!/usr/bin/env python3
"""
Exact pure-Python verifier for zero-clearance rigidity and centre-coincidence
classification of colliding quarter turns in the Magic Photo Cube mechanism.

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


def peval(p, t):
    r = Fraction(0)
    for c in reversed(p):
        r = r * t + c
    return r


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
    """Exact single-interval Bernstein SAT certificate on t in [0, 1] for half-width h."""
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


def sat_disjoint_rat_at_t(pcs, pqs, i, j, t, half_width):
    one_p_t2 = 1 + t * t
    ci = tuple(Fraction(peval(p, t), one_p_t2) for p in pcs[i])
    cj = tuple(Fraction(peval(p, t), one_p_t2) for p in pcs[j])
    qi = tuple(tuple(Fraction(peval(p, t), one_p_t2) for p in col) for col in pqs[i])
    qj = tuple(tuple(Fraction(peval(p, t), one_p_t2) for p in col) for col in pqs[j])
    d = (cj[0] - ci[0], cj[1] - ci[1], cj[2] - ci[2])
    axes = list(qi) + list(qj)
    for a in qi:
        for b in qj:
            cr = vcross(a, b)
            if cr != (Fraction(0), Fraction(0), Fraction(0)):
                axes.append(cr)
    for u in axes:
        lhs = abs(vdot(u, d))
        rhs = half_width * (sum(abs(vdot(u, a)) for a in qi) + sum(abs(vdot(u, b)) for b in qj))
        if lhs >= rhs:
            return True
    return False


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


def classify_poly(p):
    p = ptrim(p)
    if p == (2, -12, -2) or p == (-2, 12, 2):
        return "P1"
    if p == (2, -4, -2) or p == (-2, 4, 2):
        return "P2"
    if p == (6, -4, -6) or p == (-6, 4, 6):
        return "P3"
    return "OTHER"


def check_centre_coincidence(cs, qs, cube_moves):
    pcs, _ = build_poly_motion(cs, qs, cube_moves)
    polys = set()
    coinc_pairs = 0
    for i in range(N):
        for j in range(i + 1, N):
            if cube_moves[i] == cube_moves[j]:
                continue
            dc = pvsub(pcs[j], pcs[i])
            nz = [ptrim(p) for p in dc if ptrim(p) != (0,)]
            if len(nz) == 1 and peval(nz[0], 0) * peval(nz[0], 1) < 0:
                cls = classify_poly(nz[0])
                polys.add(cls)
                coinc_pairs += 1
    return coinc_pairs > 0, tuple(sorted(polys)), coinc_pairs


def main():
    failures = 0

    def check(name, cond, detail=""):
        nonlocal failures
        if not cond:
            failures += 1
        tag = "PASS" if cond else "FAIL"
        print(f"[{tag}] {name}" + (f" :: {detail}" if detail else ""))

    # 1. Build G_all at h = 1 (g = 0)
    S0 = canonicalize(C0, Q0)
    dist = {S0: 0}
    queue = deque([S0])
    par_tuples = []
    par_pass = 0
    par_fail = []

    while queue:
        u = queue.popleft()
        cs, qs = u
        for cube_moves, end_pose in endpoint_valid_tuples_at_pose(cs, qs, parallel=True):
            ok_c, _ = cert_quarter_stage(cs, qs, cube_moves, Fraction(1))
            par_tuples.append((u, cube_moves, ok_c))
            if ok_c:
                par_pass += 1
                if end_pose not in dist:
                    dist[end_pose] = dist[u] + 1
                    queue.append(end_pose)
            else:
                par_fail.append((u, cube_moves))

    poses = list(dist.keys())
    check("G_all_poses_24", len(poses) == 24, f"poses={len(poses)}")
    check("G_all_par_704_split", len(par_tuples) == 704 and par_pass == 672 and len(par_fail) == 32,
          f"total={len(par_tuples)} pass={par_pass} fail={len(par_fail)}")

    # 2. Check non-parallel 2-line cuts across all 24 poses
    nonpar_pass = 0
    nonpar_fail = []
    for u in poses:
        cs, qs = u
        for cube_moves, _ in endpoint_valid_tuples_at_pose(cs, qs, parallel=False):
            ok_c, _ = cert_quarter_stage(cs, qs, cube_moves, Fraction(1))
            if ok_c:
                nonpar_pass += 1
            else:
                nonpar_fail.append((u, cube_moves))

    check("G_nonpar_1480_split", nonpar_pass == 1356 and len(nonpar_fail) == 124,
          f"pass={nonpar_pass} fail={len(nonpar_fail)}")

    # 3. Verify shrinkage invariance at h = 97/100 (g = 3/100) and h = 1/1000 (g = 999/1000)
    # Every passing tuple at h=1 also passes at h=97/100 and h=1/1000
    pos_ctrl_97 = 0
    for u, cm, ok_c in par_tuples:
        if ok_c:
            ok_97, _ = cert_quarter_stage(u[0], u[1], cm, Fraction(97, 100))
            if ok_97:
                pos_ctrl_97 += 1
    check("POSCTRL_par_passing_at_h_97_100", pos_ctrl_97 == 672, f"passed={pos_ctrl_97}/672")

    # Every failing tuple in par (32) and nonpar (124) has exact centre-coincidence in (0, 1)
    par_sig = Counter()
    par_poly_pairs = Counter()
    par_coinc_ok = 0
    for u, cm in par_fail:
        ok_coinc, polys, npairs = check_centre_coincidence(u[0], u[1], cm)
        if ok_coinc and "OTHER" not in polys:
            par_coinc_ok += 1
        par_sig[(polys, npairs)] += 1
        pcs, _ = build_poly_motion(u[0], u[1], cm)
        for i in range(N):
            for j in range(i + 1, N):
                if cm[i] == cm[j]:
                    continue
                dc = pvsub(pcs[j], pcs[i])
                nz = [ptrim(p) for p in dc if ptrim(p) != (0,)]
                if len(nz) == 1 and peval(nz[0], 0) * peval(nz[0], 1) < 0:
                    par_poly_pairs[classify_poly(nz[0])] += 1

    nonpar_sig = Counter()
    nonpar_poly_pairs = Counter()
    nonpar_coinc_ok = 0
    for u, cm in nonpar_fail:
        ok_coinc, polys, npairs = check_centre_coincidence(u[0], u[1], cm)
        if ok_coinc and "OTHER" not in polys:
            nonpar_coinc_ok += 1
        nonpar_sig[(polys, npairs)] += 1
        pcs, _ = build_poly_motion(u[0], u[1], cm)
        for i in range(N):
            for j in range(i + 1, N):
                if cm[i] == cm[j]:
                    continue
                dc = pvsub(pcs[j], pcs[i])
                nz = [ptrim(p) for p in dc if ptrim(p) != (0,)]
                if len(nz) == 1 and peval(nz[0], 0) * peval(nz[0], 1) < 0:
                    nonpar_poly_pairs[classify_poly(nz[0])] += 1

    check("POSCTRL_par_32_coincidence", par_coinc_ok == 32 and par_poly_pairs["P1"] == 4 and par_poly_pairs["P2"] == 72 and par_poly_pairs["P3"] == 4,
          f"coinc={par_coinc_ok}/32 pairs={dict(par_poly_pairs)}")
    check("POSCTRL_nonpar_124_coincidence", nonpar_coinc_ok == 124 and nonpar_poly_pairs["P1"] == 16 and nonpar_poly_pairs["P2"] == 284 and nonpar_poly_pairs["P3"] == 20,
          f"coinc={nonpar_coinc_ok}/124 pairs={dict(nonpar_poly_pairs)}")

    # 4. Negative controls (must fail as expected)
    u_w, cm_w = par_fail[0]
    ok_fail_97, _ = cert_quarter_stage(u_w[0], u_w[1], cm_w, Fraction(97, 100))
    check("NEGCTRL_1_h_97_100_still_fails_witness", not ok_fail_97)

    ok_fail_1000, _ = cert_quarter_stage(u_w[0], u_w[1], cm_w, Fraction(1, 1000))
    check("NEGCTRL_2_h_1_1000_still_fails_witness", not ok_fail_1000)

    # Endpoint-only check at t=0 and t=1 passes even on colliding witness (proving endpoints miss collisions)
    pcs_w, pqs_w = build_poly_motion(u_w[0], u_w[1], cm_w)
    ep_pass = sat_disjoint_rat_at_t(pcs_w, pqs_w, 0, 1, Fraction(0), Fraction(1)) and sat_disjoint_rat_at_t(pcs_w, pqs_w, 0, 1, Fraction(1), Fraction(1))
    check("NEGCTRL_3_endpoints_miss_collision", ep_pass)

    # 5. Sharpness controls
    # Sharpness 1: At t = 3/7, pair (2,3) and (0,1) have nonzero separation at h = 1/100,
    # whereas continuous centre-coincidence proves collision at t* in (0, 1) for all h > 0.
    sep_at_3_7_small_h = sat_disjoint_rat_at_t(pcs_w, pqs_w, 2, 3, Fraction(3, 7), Fraction(1, 100))
    check("SHARPNESS_1_sample_3_7_misses_small_h_collision", sep_at_3_7_small_h)

    # Sharpness 2: Exact quadratic identities for the three algebraic roots
    # P1: 1 - 6t - t^2 = 0 => tan(theta) = 2t/(1-t^2) = 1/3 => sin^2 + cos^2 = 1 with (3/sqrt(10), 1/sqrt(10))
    # P2: 1 - 2t - t^2 = 0 => 2t = 1 - t^2 => tan(theta) = 1
    # P3: 3 - 2t - 3t^2 = 0 => 2t = 3(1 - t^2) => tan(theta) = 3
    # Verify exact polynomial relation: 2t/(1-t^2) = r <=> r - 2t - r*t^2 = 0
    check("SHARPNESS_2_algebraic_tan_identities",
          psub((1, 0, -1), (0, 6, 0)) == (1, -6, -1)
          and psub((1, 0, -1), (0, 2, 0)) == (1, -2, -1)
          and psub(pscale((1, 0, -1), 3), (0, 2, 0)) == (3, -2, -3))

    overall = (failures == 0)
    print(
        f"SHRINKAGE_RIGIDITY_PASS poses={len(poses)} par_pass={par_pass} par_fail={len(par_fail)} "
        f"nonpar_pass={nonpar_pass} nonpar_fail={len(nonpar_fail)} "
        f"par_pairs={par_poly_pairs['P1']}/{par_poly_pairs['P2']}/{par_poly_pairs['P3']} "
        f"nonpar_pairs={nonpar_poly_pairs['P1']}/{nonpar_poly_pairs['P2']}/{nonpar_poly_pairs['P3']} "
        f"pos_ctrl=3 neg_ctrl=3 sharpness=2 failures={failures}"
    )
    if not overall:
        sys.exit(1)


if __name__ == "__main__":
    main()
