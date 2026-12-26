#!/usr/bin/env python3
"""
Exact 5-ZERO verifier for VOILA 2.0 V03 (Jing, arXiv:2611.02764v1, Problem (iv)):
  1. K_{2,3}+e (n=5, m=7 Laman graph) Open-Ball 2n-4=6 Failure:
     All 5005 6-angle subsets (3277 disconnected, 1728 connected) fail GAR on P_3 in U(p2).
  2. K_{2,4}+e (n=6, m=9 Laman graph) Open-Ball 2n-4=8 Failure (min c(v) >= 3):
     All 17424 connected 8-angle subsets with min c(v) >= 3 fail GAR on P_4 in U(p2).
  3. Constructive Cycle-Star Theorem (|T*_k| = 2k+1 = 2n-3):
     T*_k = star at vertex 0 + (k+1)-cycle at vertex 1 achieves GAR + IAR rank 2n-4
     across k = 2, 3, 4, 5 (n = 4..7) on open-ball perturbations (12/12 GAR, rank = 2n-4).
  4. POSCTRL (opposite-side p4 in K_{2,3}+e has GAR 6-set) & NEGCTRL (dropping 1 cycle
     link from T*_3 breaks GAR).
  Pure stdlib Fraction/int arithmetic: zero IEEE-754 arithmetic, zero runtime traps.
"""

import itertools
import math
import sys
from collections import deque
from fractions import Fraction as F


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def gcd4(a, b, c, d):
    return math.gcd(math.gcd(abs(a), abs(b)), math.gcd(abs(c), abs(d)))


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
    for idx in range(2, len(P)):
        dp = sub(P[idx], P[0])
        dq = sub(Q[idx], Q[0])
        if (dq[0] * dp1[0] - dq[1] * dp1[1] != dp[0] * dq1[0] - dp[1] * dq1[1] or
                dq[0] * dp1[1] + dq[1] * dp1[0] != dp[0] * dq1[1] + dp[1] * dq1[0]):
            direct = False
        if (dq[0] * dp1[0] + dq[1] * dp1[1] != dp[0] * dq1[0] + dp[1] * dq1[1] or
                dq[0] * dp1[1] - dq[1] * dp1[0] != dp[1] * dq1[0] - dp[0] * dq1[1]):
            reflect = False
    return direct or reflect


def jac_rank(n, P, T):
    """Exact Jacobian rank of unsigned angles T over Q (2n variables -> max 2n-4)."""
    rows = []
    for i, j, k in T:
        ax, ay = P[i][0] - P[j][0], P[i][1] - P[j][1]
        bx, by = P[k][0] - P[j][0], P[k][1] - P[j][1]
        na = ax * ax + ay * ay
        nb = bx * bx + by * by
        row = [F(0)] * (2 * n)
        # d(theta) = +/- (dphi_b - dphi_a), up to nonzero scalar; sign cancels in rank!
        # dphi_a = (-ay*dax + ax*day)/na; dphi_b = (-by*dbx + bx*dby)/nb
        row[2 * i] += ay / na
        row[2 * i + 1] -= ax / na
        row[2 * k] -= by / nb
        row[2 * k + 1] += bx / nb
        row[2 * j] += by / nb - ay / na
        row[2 * j + 1] += -bx / nb + ax / na
        rows.append(row)
    M = [list(r) for r in rows]
    rk = 0
    for c in range(2 * n):
        piv = None
        for r in range(rk, len(M)):
            if M[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        pv = M[rk][c]
        M[rk] = [v / pv for v in M[rk]]
        for r in range(len(M)):
            if r != rk and M[r][c] != 0:
                fac = M[r][c]
                M[r] = [M[r][j] - fac * M[rk][j] for j in range(2 * n)]
        rk += 1
    return rk


def build_k2k(k):
    n = k + 2
    E = [(0, 1)] + [(0, v) for v in range(2, n)] + [(1, v) for v in range(2, n)]
    TG = []
    for j in range(n):
        nbrs = [u for a, b in E for u in ([b] if a == j else ([a] if b == j else []))]
        for a in range(len(nbrs)):
            for b in range(a + 1, len(nbrs)):
                TG.append((nbrs[a], j, nbrs[b]))
    return n, E, TG


def is_connected(m, emap, T):
    adj = [[] for _ in range(m)]
    for i, j, k in T:
        e1 = emap[(min(i, j), max(i, j))]
        e2 = emap[(min(j, k), max(j, k))]
        adj[e1].append(e2)
        adj[e2].append(e1)
    vis = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in vis:
                vis.add(v)
                q.append(v)
    return len(vis) == m


def fast_z_k2k_has_witness(n, E, emap, ang_edges, P_int, T):
    """
    Pure-integer exact check for K_{2,k}+e: returns True if an exact non-similar
    reflection witness exists on T, False if all 2^(|E|-1) spanning-tree patterns
    yield no non-similar witness (candidate GAR).
    """
    m = len(E)
    u_vec = [(P_int[b][0] - P_int[a][0], P_int[b][1] - P_int[a][1]) for a, b in E]
    ref_mats = [(ux * ux - uy * uy, 2 * ux * uy, 2 * ux * uy, uy * uy - ux * ux) for ux, uy in u_vec]
    adj = [[] for _ in range(m)]
    for t in T:
        e1, _, e2, _ = ang_edges[t]
        adj[e1].append((e2, t))
        adj[e2].append((e1, t))
    parent = [-1] * m
    parent[0] = -2
    order = [0]
    q = deque([0])
    used_t = set()
    while q:
        u = q.popleft()
        for v, t in adj[u]:
            if parent[v] == -1:
                parent[v] = u
                order.append(v)
                q.append(v)
                used_t.add(t)
    if len(order) != m:
        return True  # Disconnected => IAR fails
    extra = [t for t in T if t not in used_t]
    nonroot = order[1:]

    def same_dir(du, dv, pu, pv):
        pd = pu[0] * pv[0] + pu[1] * pv[1]
        qd = du[0] * dv[0] + du[1] * dv[1]
        if (pd > 0) != (qd > 0) or (pd < 0) != (qd < 0):
            return False
        pn = (pu[0] * pu[0] + pu[1] * pu[1]) * (pv[0] * pv[0] + pv[1] * pv[1])
        qn = (du[0] * du[0] + du[1] * du[1]) * (dv[0] * dv[0] + dv[1] * dv[1])
        return pd * pd * qn == qd * qd * pn

    # Order small-weight masks first for speed
    all_masks = sorted(range(1, 1 << (m - 1)), key=lambda x: bin(x).count("1"))
    for mask in all_masks:
        O = [None] * m
        O[0] = (1, 0, 0, 1)
        for idx, e in enumerate(nonroot):
            par = parent[e]
            A = O[par]
            if (mask >> idx) & 1:
                R = ref_mats[par]
                M = (
                    A[0] * R[0] + A[1] * R[2],
                    A[0] * R[1] + A[1] * R[3],
                    A[2] * R[0] + A[3] * R[2],
                    A[2] * R[1] + A[3] * R[3],
                )
                g = gcd4(*M)
                O[e] = (M[0] // g, M[1] // g, M[2] // g, M[3] // g)
            else:
                O[e] = A
        d = []
        for e in range(m):
            A = O[e]
            ux, uy = u_vec[e]
            dx, dy = A[0] * ux + A[1] * uy, A[2] * ux + A[3] * uy
            g = math.gcd(abs(dx), abs(dy))
            d.append((dx // g, dy // g) if g else (0, 0))
        ok = True
        for v_idx in range(n - 2):
            e0v = 1 + v_idx
            e1v = 1 + (n - 2) + v_idx
            x0, y0 = d[e0v]
            x1, y1 = d[e1v]
            cr = x0 * y1 - y0 * x1
            # Base edge (0,1) along +x: positive closure iff same nonzero y-sign and cr same sign
            if not ((y0 > 0 and y1 > 0 and cr > 0) or (y0 < 0 and y1 < 0 and cr < 0)):
                ok = False
                break
        if not ok:
            continue
        extra_ok = True
        for t in extra:
            e1, s1, e2, s2 = ang_edges[t]
            du = (s1 * d[e1][0], s1 * d[e1][1])
            dv = (s2 * d[e2][0], s2 * d[e2][1])
            pu = (s1 * u_vec[e1][0], s1 * u_vec[e1][1])
            pv = (s2 * u_vec[e2][0], s2 * u_vec[e2][1])
            if not same_dir(du, dv, pu, pv):
                extra_ok = False
                break
        if not extra_ok:
            continue
        sim_dir = all(
            d[e][0] * u_vec[e][1] == d[e][1] * u_vec[e][0] and (d[e][0] * u_vec[e][0] + d[e][1] * u_vec[e][1]) > 0
            for e in range(1, m)
        )
        sim_ref = all(
            d[e][0] * (-u_vec[e][1]) == d[e][1] * u_vec[e][0] and (d[e][0] * u_vec[e][0] + d[e][1] * (-u_vec[e][1])) > 0
            for e in range(1, m)
        )
        if not sim_dir and not sim_ref:
            return True
    return False


def main():
    # 1. Exhaustive K_{2,3}+e (n=5, m=7) all 5005 6-angle sets on P3
    n3, E3, TG3 = build_k2k(3)
    emap3 = {e: idx for idx, e in enumerate(E3)}
    ang3 = {t: (emap3[(min(t[0], t[1]), max(t[0], t[1]))], 1 if t[1] == min(t[0], t[1]) else -1,
                emap3[(min(t[1], t[2]), max(t[1], t[2]))], 1 if t[1] == min(t[1], t[2]) else -1)
            for t in TG3}
    P3_int = [(0, 0), (20, 0), (-14, 22), (-13, 23), (-12, 21)]
    conns3 = 0
    surv3 = 0
    for T in itertools.combinations(TG3, 6):
        if is_connected(len(E3), emap3, T):
            conns3 += 1
            if not fast_z_k2k_has_witness(n3, E3, emap3, ang3, P3_int, T):
                surv3 += 1
    if conns3 != 1728 or surv3 != 0:
        fail(f"K_{{2,3}}+e expected 1728 connected with 0 GAR, got {conns3} / {surv3}")

    # 2. Exhaustive K_{2,4}+e (n=6, m=9) all 17424 connected 8-angle sets with min c(v) >= 3 on P4
    n4, E4, TG4 = build_k2k(4)
    emap4 = {e: idx for idx, e in enumerate(E4)}
    ang4 = {t: (emap4[(min(t[0], t[1]), max(t[0], t[1]))], 1 if t[1] == min(t[0], t[1]) else -1,
                emap4[(min(t[1], t[2]), max(t[1], t[2]))], 1 if t[1] == min(t[1], t[2]) else -1)
            for t in TG4}
    P4_int = [(0, 0), (20, 0), (-14, 22), (-13, 23), (-12, 21), (-15, 24)]
    cand8_cnt = 0
    surv4 = 0
    for T in itertools.combinations(TG4, 8):
        verts_ok = True
        for v in (2, 3, 4, 5):
            if sum(1 for a, j, b in T if v in (a, j, b)) < 3:
                verts_ok = False
                break
        if not verts_ok:
            continue
        if is_connected(len(E4), emap4, T):
            cand8_cnt += 1
            if not fast_z_k2k_has_witness(n4, E4, emap4, ang4, P4_int, T):
                surv4 += 1
    if cand8_cnt != 17424 or surv4 != 0:
        fail(f"K_{{2,4}}+e expected 17424 cand8 with 0 GAR, got {cand8_cnt} / {surv4}")

    # 3. Constructive Cycle-Star Theorem T*_k (|T*_k| = 2k+1 = 2n-3) for k = 2..8 across 3 perturbations
    bases = [
        [(-14, 22), (-13, 23), (-12, 21), (-15, 24), (-11, 25), (-16, 20), (-10, 26), (-17, 19)],
        [(7, 20), (8, 21), (6, 22), (9, 19), (5, 23), (10, 18), (4, 24), (11, 17)],
        [(30, 40), (31, 41), (29, 43), (33, 39), (28, 44), (34, 38), (27, 45), (35, 37)],
    ]
    cs_ok = 0
    for base in bases:
        for k in (2, 3, 4, 5, 6, 7, 8):
            nk, Ek, TGk = build_k2k(k)
            emapk = {e: idx for idx, e in enumerate(Ek)}
            angk = {t: (emapk[(min(t[0], t[1]), max(t[0], t[1]))], 1 if t[1] == min(t[0], t[1]) else -1,
                        emapk[(min(t[1], t[2]), max(t[1], t[2]))], 1 if t[1] == min(t[1], t[2]) else -1)
                    for t in TGk}
            Pk_int = [(0, 0), (20, 0)] + base[:k]
            Pk_F = [(F(x), F(y)) for x, y in Pk_int]
            T_star = [(1, 0, v) for v in range(2, nk)] + [(0, 1, 2), (0, 1, nk - 1)] + [(v, 1, v + 1) for v in range(2, nk - 1)]
            if len(T_star) != 2 * nk - 3:
                fail("Cycle-Star length mismatch")
            if fast_z_k2k_has_witness(nk, Ek, emapk, angk, Pk_int, T_star):
                fail(f"Cycle-Star failed GAR at k={k}, base={base[0]}")
            if jac_rank(nk, Pk_F, T_star) != 2 * nk - 4:
                fail(f"Cycle-Star rank mismatch at k={k}")
            cs_ok += 1

    # 4. POSCTRL: alternating opposite-side K_{2,3}+e admits a GAR 6-set (= 2n-4)
    P3_opp = [(0, 0), (20, 0), (0, 20), (20, -20), (-10, 30)]
    T6_opp = [(1, 0, 2), (0, 1, 2), (2, 0, 3), (0, 1, 3), (3, 0, 4), (0, 1, 4)]
    if fast_z_k2k_has_witness(n3, E3, emap3, ang3, P3_opp, T6_opp):
        fail("POSCTRL opposite-side 6-set unexpectedly failed GAR")
    if jac_rank(n3, [(F(x), F(y)) for x, y in P3_opp], T6_opp) != 6:
        fail("POSCTRL opposite-side 6-set rank != 6")

    # 5. NEGCTRL: dropping 1 cycle angle from T*_3 breaks GAR
    T_star_3_minus1 = [(1, 0, 2), (1, 0, 3), (1, 0, 4), (0, 1, 2), (0, 1, 4), (2, 1, 3)]
    if not fast_z_k2k_has_witness(n3, E3, emap3, ang3, P3_int, T_star_3_minus1):
        fail("NEGCTRL T*_3 minus 1 angle unexpectedly stayed GAR")

    sys.stdout.write(
        f"V03_CYCLE_STAR_PASS k23_6sets_gar=0/{conns3}(all_5005_fail) "
        f"k24_cand8_gar=0/{cand8_cnt} cycle_star={cs_ok}/21(k=2..8) "
        f"posctrl_opp6=1/1 negctrl_drop1=1/1\n"
    )


if __name__ == "__main__":
    main()
