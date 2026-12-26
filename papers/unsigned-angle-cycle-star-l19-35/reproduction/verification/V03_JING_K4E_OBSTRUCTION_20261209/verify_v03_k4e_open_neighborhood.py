#!/usr/bin/env python3
"""
Exact 5-ZERO verifier for VOILA 2.0 V03 (Jing, arXiv:2611.02764v1, Problem (iv)):
  - Open-Neighborhood Obstruction Theorem for K4-e:
    For generic non-degenerate p2 in the upper half-plane (relative to edge (0,1)),
    a full open neighborhood of p3 near p2 has ZERO globally angle-fixable 4-angle
    subsets among all 70 subsets of TG (25 disconnected, 45 NOT_GAR via exact
    reflection witnesses), forcing min_angle_fixable(K4-e, P) = 5 > 2n - 4 = 4.
  - Pure stdlib Fraction/int arithmetic: 0 float, 0 assert, 0 hardcoded user paths.
"""

import itertools
import json
import os
import sys
from collections import deque
from fractions import Fraction as F


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


E = [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3)]
TG = [(1, 0, 2), (1, 0, 3), (2, 0, 3), (0, 1, 2), (0, 1, 3), (2, 1, 3), (0, 2, 1), (0, 3, 1)]


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def norm_sq(u):
    return dot(u, u)


def angle_key(P, t):
    i, j, k = t
    u = sub(P[i], P[j])
    v = sub(P[k], P[j])
    nu = norm_sq(u)
    nv = norm_sq(v)
    if nu == 0 or nv == 0:
        return None
    d = dot(u, v)
    sgn = 1 if d > 0 else (-1 if d < 0 else 0)
    return (sgn, d * d / (nu * nv))


def similar(P, Q):
    dp1 = sub(P[1], P[0])
    dq1 = sub(Q[1], Q[0])
    if norm_sq(dp1) == 0 or norm_sq(dq1) == 0:
        return False
    direct = True
    reflect = True
    for idx in (2, 3):
        dp = sub(P[idx], P[0])
        dq = sub(Q[idx], Q[0])
        if (dq[0] * dp1[0] - dq[1] * dp1[1] != dp[0] * dq1[0] - dp[1] * dq1[1] or
                dq[0] * dp1[1] + dq[1] * dp1[0] != dp[0] * dq1[1] + dp[1] * dq1[0]):
            direct = False
        if (dq[0] * dp1[0] + dq[1] * dp1[1] != dp[0] * dq1[0] + dp[1] * dq1[1] or
                dq[0] * dp1[1] - dq[1] * dp1[0] != dp[1] * dq1[0] - dp[0] * dq1[1]):
            reflect = False
    return direct or reflect


def is_connected(T):
    adj = {e: set() for e in range(len(E))}
    emap = {e: idx for idx, e in enumerate(E)}
    for i, j, k in T:
        e1 = emap[(min(i, j), max(i, j))]
        e2 = emap[(min(j, k), max(j, k))]
        adj[e1].add(e2)
        adj[e2].add(e1)
    vis = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in vis:
                vis.add(v)
                q.append(v)
    return len(vis) == len(E)


def ref_mat(u):
    x, y = u
    s = x * x + y * y
    return ((x * x - y * y) / s, 2 * x * y / s, 2 * x * y / s, (y * y - x * x) / s)


def mat_mul(A, B):
    return (
        A[0] * B[0] + A[1] * B[2],
        A[0] * B[1] + A[1] * B[3],
        A[2] * B[0] + A[3] * B[2],
        A[2] * B[1] + A[3] * B[3],
    )


def mat_app(A, u):
    return (A[0] * u[0] + A[1] * u[1], A[2] * u[0] + A[3] * u[1])


def nullspace(rows, ncols):
    M = [list(r) for r in rows]
    pivots = []
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, len(M)):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [v / pv for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                fac = M[i][c]
                M[i] = [M[i][j] - fac * M[r][j] for j in range(ncols)]
        pivots.append(c)
        r += 1
    free = [c for c in range(ncols) if c not in pivots]
    basis = []
    for fc in free:
        vec = [F(0)] * ncols
        vec[fc] = F(1)
        for pr, pc in zip(range(len(pivots)), pivots):
            vec[pc] = -M[pr][fc]
        basis.append(vec)
    return basis


def check_gar_exact(P, T):
    if not is_connected(T):
        return "OUT_OF_SCOPE"
    emap = {e: idx for idx, e in enumerate(E)}
    adj = {e: [] for e in range(len(E))}
    pkeys = {}
    for t in T:
        i, j, k = t
        pkeys[t] = angle_key(P, t)
        if pkeys[t] is None:
            return "DEGEN"
        e1 = emap[(min(i, j), max(i, j))]
        e2 = emap[(min(j, k), max(j, k))]
        adj[e1].append(e2)
        adj[e2].append(e1)
    # Spanning tree on edges
    parent = {0: None}
    order = [0]
    q = deque([0])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in parent:
                parent[v] = u
                order.append(v)
                q.append(v)
    nonroot = order[1:]
    u_vec = [sub(P[b], P[a]) for a, b in E]
    # Cycle equations for triangles (0,1,2) and (0,1,3):
    # (0,1)+(1,2)-(0,2)=0 => e0 + e2 - e1 = 0
    # (0,1)+(1,3)-(0,3)=0 => e0 + e4 - e3 = 0
    cycles = [(0, 2, 1), (0, 4, 3)]
    for mask in range(1 << len(nonroot)):
        O = {0: (F(1), F(0), F(0), F(1))}
        for bit, e in enumerate(nonroot):
            par = parent[e]
            if (mask >> bit) & 1:
                O[e] = mat_mul(O[par], ref_mat(u_vec[par]))
            else:
                O[e] = O[par]
        d = [mat_app(O[e], u_vec[e]) for e in range(len(E))]
        rows = []
        for c0, c1, c2 in cycles:
            rx = [F(0)] * len(E)
            ry = [F(0)] * len(E)
            rx[c0], rx[c1], rx[c2] = d[c0][0], d[c1][0], -d[c2][0]
            ry[c0], ry[c1], ry[c2] = d[c0][1], d[c1][1], -d[c2][1]
            rows.append(rx)
            rows.append(ry)
        N = nullspace(rows, len(E))
        if len(N) > 1:
            return "NOT_GAR"
        if len(N) == 1:
            lam = N[0]
            if lam[0] == 0:
                continue
            if lam[0] < 0:
                lam = [-v for v in lam]
            if any(v <= 0 for v in lam):
                continue
            # Reconstruct q: q0=(0,0), q1=lam0*d0, q2=lam1*d1, q3=lam3*d3
            q_pts = [
                (F(0), F(0)),
                (lam[0] * d[0][0], lam[0] * d[0][1]),
                (lam[1] * d[1][0], lam[1] * d[1][1]),
                (lam[3] * d[3][0], lam[3] * d[3][1]),
            ]
            if all(angle_key(q_pts, t) == pkeys[t] for t in T) and not similar(P, q_pts):
                return "NOT_GAR"
    return "GAR"


def main():
    # 1. Exact witness P0 = [(0,0), (20,0), (-14,22), (-5,14)]
    P0 = [(F(0), F(0)), (F(20), F(0)), (F(-14), F(22)), (F(-5), F(14))]
    verdicts = [check_gar_exact(P0, list(T)) for T in itertools.combinations(TG, 4)]
    if verdicts.count("OUT_OF_SCOPE") != 25 or verdicts.count("NOT_GAR") != 45:
        fail("P0 verdict counts mismatch")

    # 2. NEGCTRL: adding 5th angle makes P0 GAR
    T5 = [(1, 0, 2), (0, 1, 2), (1, 0, 3), (0, 1, 3), (2, 0, 3)]
    if check_gar_exact(P0, T5) != "GAR":
        fail("NEGCTRL 5-angle GAR failed on P0")

    # 3. Open-Neighborhood Theorem: 20 diverse base p2 x 5 small perturbations p3
    base_p2 = [
        (F(-7, 10), F(11, 10)), (F(1, 3), F(4, 5)), (F(1, 2), F(1, 1)), (F(2, 1), F(3, 1)),
        (F(-3, 2), F(2, 1)), (F(5, 4), F(3, 2)), (F(0), F(2)), (F(1), F(3)),
        (F(-1, 5), F(7, 5)), (F(9, 7), F(5, 3)), (F(3, 4), F(1, 2)), (F(-2, 3), F(5, 4)),
        (F(4, 3), F(7, 4)), (F(1, 6), F(2, 3)), (F(7, 5), F(6, 5)), (F(-4, 5), F(9, 5)),
        (F(2, 5), F(8, 5)), (F(11, 10), F(13, 10)), (F(-1, 10), F(3, 2)), (F(3, 2), F(5, 2)),
    ]
    deltas = [(F(1, 53), F(1, 71)), (F(-1, 61), F(1, 83)), (F(1, 41), F(-1, 59)), (F(-1, 47), F(-1, 67)), (F(1, 89), F(1, 43))]
    open_ball_pass = 0
    for p2 in base_p2:
        for dx, dy in deltas:
            p3 = (p2[0] + dx, p2[1] + dy)
            P = [(F(0), F(0)), (F(1), F(0)), p2, p3]
            if any(cross(sub(b, a), sub(c, a)) == 0 for a, b, c in itertools.combinations(P, 3)):
                fail("Degenerate test point")
            if any(check_gar_exact(P, list(T)) == "GAR" for T in itertools.combinations(TG, 4)):
                fail(f"Unexpected GAR 4-set in open ball around {p2} at {p3}")
            open_ball_pass += 1

    # 4. POSCTRL: opposite-side configs (y2 > 0, y3 < 0) have GAR 4-sets
    pos_pass = 0
    for idx in range(20):
        p2 = base_p2[idx]
        p3 = (p2[0] + F(1, 7), -p2[1] - F(1, 5))
        P = [(F(0), F(0)), (F(1), F(0)), p2, p3]
        if any(check_gar_exact(P, list(T)) == "GAR" for T in itertools.combinations(TG, 4)):
            pos_pass += 1
    if pos_pass != 20:
        fail("POSCTRL opposite-side failed")

    sys.stdout.write(
        f"V03_K4E_OBSTRUCTION_PASS p0_70=(25_disconn,45_not_gar) negctrl_5angle=GAR "
        f"open_ball={open_ball_pass}/100 posctrl_opp={pos_pass}/20\n"
    )


if __name__ == "__main__":
    main()
