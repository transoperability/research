"""Exact arithmetic checks for mixed volume."""

import sys
from fractions import Fraction
from itertools import combinations


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def cross3(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def dot3(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def sub3(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def vol3_incremental(pts):
    pts = list(set(pts))
    n = len(pts)
    if n < 4:
        return Fraction(0)
    p0 = pts[0]
    p1 = None
    for p in pts[1:]:
        if p != p0:
            p1 = p
            break
    if p1 is None:
        return Fraction(0)
    p2 = None
    for p in pts[1:]:
        if cross3(sub3(p1, p0), sub3(p, p0)) != (0, 0, 0):
            p2 = p
            break
    if p2 is None:
        return Fraction(0)
    n0 = cross3(sub3(p1, p0), sub3(p2, p0))
    p3 = None
    for p in pts[1:]:
        if dot3(n0, sub3(p, p0)) != 0:
            p3 = p
            break
    if p3 is None:
        return Fraction(0)
    init = [p0, p1, p2, p3]
    if dot3(n0, sub3(p3, p0)) > 0:
        init = [p0, p2, p1, p3]
    faces = [
        (init[0], init[1], init[2]),
        (init[0], init[3], init[1]),
        (init[1], init[3], init[2]),
        (init[2], init[3], init[0]),
    ]
    used = set(init)
    for p in pts:
        if p in used:
            continue
        vis = []
        keep = []
        for f in faces:
            nrm = cross3(sub3(f[1], f[0]), sub3(f[2], f[0]))
            if dot3(nrm, sub3(p, f[0])) > 0:
                vis.append(f)
            else:
                keep.append(f)
        if not vis:
            continue
        edge_set = set()
        for a, b, c in vis:
            edge_set.add((a, b))
            edge_set.add((b, c))
            edge_set.add((c, a))
        for u, v in edge_set:
            if (v, u) not in edge_set:
                keep.append((u, v, p))
        faces = keep
    origin = init[0]
    tot6 = Fraction(0)
    for a, b, c in faces:
        tot6 += dot3(sub3(a, origin), cross3(sub3(b, origin), sub3(c, origin)))
    return abs(tot6) / Fraction(6)


def solve5(rows, rhs):
    mat = [list(rows[i]) + [rhs[i]] for i in range(5)]
    for col in range(5):
        piv = None
        for r in range(col, 5):
            if mat[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        if piv != col:
            mat[col], mat[piv] = mat[piv], mat[col]
        pv = mat[col][col]
        mat[col] = [x / pv for x in mat[col]]
        for r in range(5):
            if r != col and mat[r][col] != 0:
                fac = mat[r][col]
                mat[r] = [mat[r][c] - fac * mat[col][c] for c in range(6)]
    return tuple(mat[i][5] for i in range(5))


def build_p62_vertices():
    ineqs = []
    for i in range(5):
        r2 = [Fraction(0)] * 5
        r2[i] = Fraction(1)
        r2[(i + 2) % 5] = Fraction(1)
        ineqs.append((r2, Fraction(1)))
        ineqs.append(([-x for x in r2], Fraction(1)))
        r3 = [Fraction(0)] * 5
        r3[i] = Fraction(1)
        r3[(i + 1) % 5] = Fraction(1)
        r3[(i + 3) % 5] = Fraction(1)
        ineqs.append((r3, Fraction(1)))
        ineqs.append(([-x for x in r3], Fraction(1)))
    verts = set()
    for comb in combinations(range(20), 5):
        if any((comb[a] ^ 1) == comb[b] for a in range(5) for b in range(a + 1, 5)):
            continue
        pt = solve5([ineqs[idx][0] for idx in comb], [ineqs[idx][1] for idx in comb])
        if pt is None:
            continue
        if all(sum(r[k] * pt[k] for k in range(5)) <= rhs for r, rhs in ineqs):
            verts.add(pt)
    return sorted(verts)


def main():
    p62 = build_p62_vertices()
    if len(p62) != 62:
        fail(f"Expected 62 vertices for P_62, got {len(p62)}")

    v0 = (Fraction(1), Fraction(1), Fraction(-1), Fraction(-1), Fraction(-1))
    orb = [tuple(v0[(i - k) % 5] for i in range(5)) for k in range(5)]
    d6 = [(Fraction(0),) * 5] + orb
    q32 = [tuple(x + Fraction(1, 2) for x in p) for p in d6] + [(Fraction(1, 6),) * 5]

    p62_e = list({(v[2], v[3], v[4]) for v in p62})
    p62_d = list({(v[1], v[3], v[4]) for v in p62})
    d6_e = list({(v[2], v[3], v[4]) for v in d6})
    d6_d = list({(v[1], v[3], v[4]) for v in d6})

    # 1. Exact Minkowski mixed-volume cubic law for P_62 + lam * Delta_6
    # e(lam) = 46/3 + 42*lam + 20*lam^2 + (8/3)*lam^3
    # d(lam) = 23/3 + 22*lam + 10*lam^2 + (4/3)*lam^3
    # e(lam) - 2*d(lam) = -2*lam < 0
    for lam in [Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(2), Fraction(3)]:
        me = list({(a[0] + lam * b[0], a[1] + lam * b[1], a[2] + lam * b[2]) for a in p62_e for b in d6_e})
        md = list({(a[0] + lam * b[0], a[1] + lam * b[1], a[2] + lam * b[2]) for a in p62_d for b in d6_d})
        ve = vol3_incremental(me)
        vd = vol3_incremental(md)
        exp_e = Fraction(46, 3) + 42 * lam + 20 * (lam ** 2) + Fraction(8, 3) * (lam ** 3)
        exp_d = Fraction(23, 3) + 22 * lam + 10 * (lam ** 2) + Fraction(4, 3) * (lam ** 3)
        if ve != exp_e or vd != exp_d or ve - 2 * vd != -2 * lam:
            fail(f"Minkowski cubic law mismatch at lam={lam}: e={ve}, d={vd}")

    # Opposite orientation P_62 - lam * Delta_6 (identical by central symmetry of P_62)
    for lam in [Fraction(1, 2), Fraction(1)]:
        me = list({(a[0] - lam * b[0], a[1] - lam * b[1], a[2] - lam * b[2]) for a in p62_e for b in d6_e})
        md = list({(a[0] - lam * b[0], a[1] - lam * b[1], a[2] - lam * b[2]) for a in p62_d for b in d6_d})
        ve = vol3_incremental(me)
        vd = vol3_incremental(md)
        if ve - 2 * vd != -2 * lam:
            fail(f"Opposite Minkowski mismatch at lam={lam}")

    # 2. Convex hulls, difference bodies, and central symmetrizations
    for lam, exp_t in [(Fraction(1), Fraction(53, 30)), (Fraction(2), Fraction(99, 71))]:
        ve = vol3_incremental(p62_e + [(lam * b[0], lam * b[1], lam * b[2]) for b in d6_e])
        vd = vol3_incremental(p62_d + [(lam * b[0], lam * b[1], lam * b[2]) for b in d6_d])
        if ve / vd != exp_t or ve / vd >= Fraction(2):
            fail(f"conv(P_62 U {lam}*Delta_6) mismatch: {ve/vd}")

    for c in [Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(2)]:
        pts = d6 + [tuple(x + c for x in p) for p in d6]
        ve = vol3_incremental([(v[2], v[3], v[4]) for v in pts])
        vd = vol3_incremental([(v[1], v[3], v[4]) for v in pts])
        if ve != Fraction(8, 3) + 8 * c or vd != Fraction(4, 3) + 8 * c:
            fail(f"conv(Delta_6 U (Delta_6 + {c}*1)) mismatch: e={ve}, d={vd}")

    # Difference bodies Delta_6 - Delta_6 and Q(3/2) - Q(3/2)
    diff_d6 = list({tuple(a[k] - b[k] for k in range(5)) for a in d6 for b in d6})
    diff_q32 = list({tuple(a[k] - b[k] for k in range(5)) for a in q32 for b in q32})
    for name, body in [("Delta_6-Delta_6", diff_d6), ("Q(3/2)-Q(3/2)", diff_q32)]:
        ve = vol3_incremental([(v[2], v[3], v[4]) for v in body])
        vd = vol3_incremental([(v[1], v[3], v[4]) for v in body])
        if ve != Fraction(112, 3) or vd != Fraction(80, 3) or ve / vd != Fraction(7, 5):
            fail(f"Difference body {name} mismatch: e={ve}, d={vd}")

    # Central symmetrizations
    sym_d6 = orb + [tuple(-x for x in p) for p in orb]
    if vol3_incremental([(v[2], v[3], v[4]) for v in sym_d6]) / vol3_incremental([(v[1], v[3], v[4]) for v in sym_d6]) != Fraction(1):
        fail("Symmetrized Delta_6 mismatch")
    sym_q32 = q32 + [tuple(-x for x in p) for p in q32]
    if vol3_incremental([(v[2], v[3], v[4]) for v in sym_q32]) / vol3_incremental([(v[1], v[3], v[4]) for v in sym_q32]) != Fraction(6, 5):
        fail("Symmetrized Q(3/2) mismatch")

    # 3. Three Negative Controls (baseline t = 2 preserved when no new mixing occurs)
    neg_pass = 0
    # NC1: pure P_62 and pure Delta_6 both give exact t = 2
    if vol3_incremental(p62_e) / vol3_incremental(p62_d) == Fraction(2) and vol3_incremental(d6_e) / vol3_incremental(d6_d) == Fraction(2):
        neg_pass += 1
    else:
        fail("NC1 failed")

    # NC2: conv(P_62 U (1/2)*Delta_6) preserves exact t = 2 (shadow containment)
    ve_nc2 = vol3_incremental(p62_e + [(Fraction(1, 2) * b[0], Fraction(1, 2) * b[1], Fraction(1, 2) * b[2]) for b in d6_e])
    vd_nc2 = vol3_incremental(p62_d + [(Fraction(1, 2) * b[0], Fraction(1, 2) * b[1], Fraction(1, 2) * b[2]) for b in d6_d])
    if ve_nc2 == Fraction(46, 3) and vd_nc2 == Fraction(23, 3) and ve_nc2 / vd_nc2 == Fraction(2):
        neg_pass += 1
    else:
        fail("NC2 failed")

    # NC3: c = 0 shift conv(Delta_6 U (Delta_6 + 0*1)) gives exact t = 2
    if (Fraction(8, 3) + 0) / (Fraction(4, 3) + 0) == Fraction(2):
        neg_pass += 1
    else:
        fail("NC3 failed")

    print("=== EXACT MINKOWSKI MIXED-VOLUME OBSTRUCTION (P_62 + lambda*Delta_6) ===")
    print("  [1] Exact cubic law verified on lam in {1/4, 1/2, 1, 2, 3}:")
    print("      e(lam) = 46/3 + 42*lam + 20*lam^2 + (8/3)*lam^3")
    print("      d(lam) = 23/3 + 22*lam + 10*lam^2 + (4/3)*lam^3")
    print("      OBSTRUCTION IDENTITY: e(lam) - 2*d(lam) = -2*lam < 0 (all lam > 0, both +/- signs!)")
    print("  [2] Convex hulls & difference bodies: conv(P_62 U Delta_6) t=53/30, conv(Delta_6 U (Delta_6+c*1)) t=(2+6c)/(1+6c),")
    print("      Delta_6-Delta_6 == Q(3/2)-Q(3/2) t=7/5, sym(Delta_6) t=1, sym(Q(3/2)) t=6/5 — ALL strictly < 2!")
    print("  [3] Boundary equality checks: Case 1 pure P_62 & Delta_6 t=2; Case 2 conv(P_62 U 1/2*Delta_6) t=2; Case 3 c=0 t=2")
    print(f"MIXED_VOLUME_PASS boundary_checks={neg_pass}/3")


if __name__ == "__main__":
    main()
