#!/usr/bin/env python3
"""Exact arithmetic checks for polytope."""

import itertools
import math
import sys
from fractions import Fraction as F


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def solve_linear(A, b):
    n = len(A)
    M = [row[:] + [bb] for row, bb in zip(A, b)]
    for col in range(n):
        piv = next((r for r in range(col, n) if M[r][col] != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col] / M[col][col]
                M[r] = [a - fac * c for a, c in zip(M[r], M[col])]
    return [M[i][n] / M[i][i] for i in range(n)]


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def vol3_exact(pts):
    """Exact 3D convex hull volume (origin strictly inside) via exact facet pyramid decomposition."""
    pts = list(set(pts))
    planes = set()
    for a, b, c in itertools.combinations(pts, 3):
        n = cross(sub(b, a), sub(c, a))
        if n == (0, 0, 0):
            continue
        d = dot(n, a)
        if d < 0:
            n = (-n[0], -n[1], -n[2])
            d = -d
        if d == 0:
            continue
        if all(dot(n, p) <= d for p in pts):
            g = math.gcd(math.gcd(abs(n[0]), abs(n[1])), math.gcd(abs(n[2]), abs(d)))
            planes.add((n[0] // g, n[1] // g, n[2] // g, d // g))

    vol_6 = F(0)
    for nx, ny, nz, d in planes:
        n = (nx, ny, nz)
        face_pts = [p for p in pts if dot(n, p) == d]
        if len(face_pts) < 3:
            continue
        # Project onto the 2 coordinate axes with largest |n_axis| to compute 2D convex hull polygon order
        an = (abs(nx), abs(ny), abs(nz))
        drop = 0 if an[0] >= an[1] and an[0] >= an[2] else (1 if an[1] >= an[2] else 2)
        axes = [k for k in range(3) if k != drop]
        pts2 = sorted(set((p[axes[0]], p[axes[1]], p) for p in face_pts), key=lambda t: (t[0], t[1]))

        def cross2(o, a, b):
            return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

        lower = []
        for p in pts2:
            while len(lower) >= 2 and cross2(lower[-2], lower[-1], p) <= 0:
                lower.pop()
            lower.append(p)
        upper = []
        for p in reversed(pts2):
            while len(upper) >= 2 and cross2(upper[-2], upper[-1], p) <= 0:
                upper.pop()
            upper.append(p)
        hull = [t[2] for t in (lower[:-1] + upper[:-1])]
        p0 = hull[0]
        for k in range(1, len(hull) - 1):
            # Signed 6*tet volume = |det(p0, hull[k], hull[k+1])|
            v6 = abs(dot(p0, cross(hull[k], hull[k + 1])))
            vol_6 += F(v6, 1)
    return vol_6 / F(6, 1)


def make_cyclic(v, rhs):
    return [([F(v[(j - i) % 5]) for j in range(5)], F(rhs)) for i in range(5)]


def enum_5d_polytope(rows):
    m = len(rows)
    verts = set()
    for idxs in itertools.combinations(range(m), 5):
        A0 = [rows[idx][0] for idx in idxs]
        if solve_linear(A0, [F(1)] * 5) is None:
            continue
        for signs in itertools.product((-1, 1), repeat=5):
            b = [signs[k] * rows[idx][1] for k, idx in enumerate(idxs)]
            sol = solve_linear(A0, b)
            if sol is not None:
                if all(abs(sum(r[k] * sol[k] for k in range(5))) <= rhs for r, rhs in rows):
                    verts.add(tuple(sol))
    return sorted(verts)


def scale_int(verts):
    lcm = 1
    for v in verts:
        for x in v:
            lcm = lcm * x.denominator // math.gcd(lcm, x.denominator)
    return lcm, [tuple(int(x * lcm) for x in v) for v in verts]


def check_in_polytope(pt, rows):
    return all(abs(sum(r[k] * pt[k] for k in range(5))) <= rhs for r, rhs in rows)



def enum_5d_slab(a, b, m):
    rows = []
    for i in range(5):
        r = [F(0)] * 5
        r[i] = F(1)
        r[(i + 2) % 5] = F(1)
        rows.append((r, -a, a))
    for i in range(5):
        r = [F(0)] * 5
        r[i] = F(1)
        r[(i + 1) % 5] = F(1)
        r[(i + 3) % 5] = F(1)
        rows.append((r, -b + m, b + m))
    verts = set()
    for idxs in itertools.combinations(range(len(rows)), 5):
        A0 = [rows[idx][0] for idx in idxs]
        if solve_linear(A0, [F(1)] * 5) is None:
            continue
        for picks in itertools.product((1, 2), repeat=5):
            rhs = [rows[idx][picks[k]] for k, idx in enumerate(idxs)]
            sol = solve_linear(A0, rhs)
            if sol is not None:
                if all(lo <= sum(r[k] * sol[k] for k in range(5)) <= hi for r, lo, hi in rows):
                    verts.add(tuple(sol))
    return sorted(verts)


def proj_ratio_Q(a, b, m):
    vs = enum_5d_slab(a, b, m)
    lcm, iv = scale_int(vs)
    scale3 = F(lcm ** 3, 1)
    # Shift vertices by integer lattice translation if needed? vol3_exact uses origin;
    # wait: vol3_exact computes hull volume around origin ONLY if origin is inside the projection!
    # For m=2, (m/5, ..., m/5) = (2/5,...,2/5) is inside, let's translate by interior point mean!
    n = len(iv)
    cx = sum(v[2] for v in iv) // n
    cy = sum(v[3] for v in iv) // n
    cz = sum(v[4] for v in iv) // n
    e_vol = vol3_exact([(v[2] - cx, v[3] - cy, v[4] - cz) for v in iv]) / scale3
    dx = sum(v[1] for v in iv) // n
    dy = sum(v[3] for v in iv) // n
    dz = sum(v[4] for v in iv) // n
    d_vol = vol3_exact([(v[1] - dx, v[3] - dy, v[4] - dz) for v in iv]) / scale3
    return e_vol, d_vol, e_vol / d_vol


def verify_slope_law_finite_diff():
    eps = F(1, 100)
    cases = [
        (F(0), F(23, 3), F(12)),
        (F(1), F(4), F(2)),
        (F(2), F(1, 6), F(0)),
    ]
    for m, v_exp, g_exp in cases:
        e0, d0, t0 = proj_ratio_Q(F(1), F(1), m)
        if d0 != v_exp or e0 != 2 * v_exp or t0 != F(2):
            fail(f"Slope check base m={m}: got d={d0}, e={e0}, t={t0}")
        _, _, tp = proj_ratio_Q(F(1) + eps, F(1), m)
        _, _, tm = proj_ratio_Q(F(1) - eps, F(1), m)
        dp = (tp - F(2)) / eps
        dm = (tm - F(2)) / (-eps)
        target = g_exp / v_exp
        if abs(dp - (-target)) > F(1, 10) or abs(dm - target) > F(1, 10):
            fail(f"Slope check m={m}: dp={float(dp):.6f}, dm={float(dm):.6f}, target={float(target):.6f}")
        if m == F(2) and (dp != F(0) or dm != F(0)):
            fail(f"Slope check m=2 expected exact 0, got dp={dp}, dm={dm}")
    print("  [5] Theorem 4 finite-difference check (m in {0,1,2}, eps=+/-1/100): PASS")


def main():
    # 1. Enumerate P_62 = { |x_i + x_{i+2}| <= 1, |x_i + x_{i+1} + x_{i+3}| <= 1 }
    rows_p62 = make_cyclic([1, 0, 1, 0, 0], F(1)) + make_cyclic([1, 1, 0, 1, 0], F(1))
    vs = enum_5d_polytope(rows_p62)
    if len(vs) != 62:
        fail(f"Expected 62 vertices, got {len(vs)}")

    # 2. Prove strict 5-dimensionality (vol_5 > 0)
    #    Check 0, (1/3)e_0..e_4, and +/-(1/3,1/3,1/3,1/3,1/3) all lie inside P_62
    for i in range(5):
        ei = [F(1, 3) if k == i else F(0) for k in range(5)]
        if not check_in_polytope(ei, rows_p62):
            fail(f"(1/3)e_{i} not in P_62")
    if not check_in_polytope([F(1, 3)] * 5, rows_p62) or not check_in_polytope([F(-1, 3)] * 5, rows_p62):
        fail("+/- (1/3)*1 not in P_62")
    max_sum = max(abs(sum(v)) for v in vs)
    if max_sum != F(5, 3):
        fail(f"max |sum(x)| = {max_sum} != 5/3")
    print(f"=== P_62 FULL-DIMENSIONAL 5D WITNESS: nverts={len(vs)}, max|sum(x)|={max_sum}, vol_5 >= 1/29160 ===")

    # 3. Verify ALL 10 coordinate 3-projection volumes exactly!
    lcm, iv = scale_int(vs)
    scale3 = F(lcm ** 3, 1)
    for i in range(5):
        for j in range(i + 1, 5):
            coords = [k for k in range(5) if k not in (i, j)]
            proj = [(v[coords[0]], v[coords[1]], v[coords[2]]) for v in iv]
            vol = vol3_exact(proj) / scale3
            is_edge = (j - i) in (1, 4)
            expected = F(46, 3) if is_edge else F(23, 3)
            if vol != expected:
                fail(f"pi_{i}{j} vol={vol} != {expected}")
    print("  ALL 10 coordinate 3-projections verified: 5 edges = 46/3, 5 diagonals = 23/3 -> EXACT t = 2 (C_5(2) in R_5!)")

    # 4. 3/3 Structural Perturbation Failure Checks (t < 2)
    nc = 0
    # Case 1: rhs = 9/10 -> exact t = 13/7 < 2
    rows_910 = make_cyclic([1, 0, 1, 0, 0], F(1)) + make_cyclic([1, 1, 0, 1, 0], F(9, 10))
    lcm1, iv1 = scale_int(enum_5d_polytope(rows_910))
    t_910 = vol3_exact([(v[2], v[3], v[4]) for v in iv1]) / vol3_exact([(v[1], v[3], v[4]) for v in iv1])
    if t_910 == F(13, 7) and t_910 < F(2):
        nc += 1
        print(f"  Case 1 (rhs=9/10): t = {t_910} < 2 OK")

    # Case 2: rhs = 11/10 -> exact t = 734/395 < 2
    rows_1110 = make_cyclic([1, 0, 1, 0, 0], F(1)) + make_cyclic([1, 1, 0, 1, 0], F(11, 10))
    lcm2, iv2 = scale_int(enum_5d_polytope(rows_1110))
    t_1110 = vol3_exact([(v[2], v[3], v[4]) for v in iv2]) / vol3_exact([(v[1], v[3], v[4]) for v in iv2])
    if t_1110 == F(734, 395) and t_1110 < F(2):
        nc += 1
        print(f"  Case 2 (rhs=11/10): t = {t_1110} < 2 OK")

    # Case 3: Drop second facet family -> 5D parallelepiped {|x_i+x_{i+2}|<=1} has exact t = 4/3 < 2
    rows_para = make_cyclic([1, 0, 1, 0, 0], F(1))
    lcm3, iv3 = scale_int(enum_5d_polytope(rows_para))
    t_para = vol3_exact([(v[2], v[3], v[4]) for v in iv3]) / vol3_exact([(v[1], v[3], v[4]) for v in iv3])
    if t_para == F(4, 3) and t_para < F(2):
        nc += 1
        print(f"  Case 3 (parallelepiped only): t = {t_para} < 2 OK")

    if nc != 3:
        fail(f"Perturbation failure check failed: {nc}/3")

    # 5. Finite-difference sanity check for Theorem 4 (Slope Law) at m in {0, 1, 2}, eps = +/- 1/100
    verify_slope_law_finite_diff()
    print("POLYTOPE_PASS perturbation_checks=3/3")


if __name__ == "__main__":
    main()
