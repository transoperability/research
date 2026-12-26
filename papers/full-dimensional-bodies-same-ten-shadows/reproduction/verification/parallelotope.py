"""Exact arithmetic checks for parallelotope."""

import sys
from fractions import Fraction
from itertools import product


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


def vol3_hull(pts):
    pts = list(set(pts))
    n = len(pts)
    if n < 4:
        return Fraction(0)
    facets = []
    seen = set()
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                norm = cross3(sub3(pts[j], pts[i]), sub3(pts[k], pts[i]))
                if norm == (0, 0, 0):
                    continue
                pos = False
                neg = False
                on_plane = []
                for m in range(n):
                    d = dot3(norm, sub3(pts[m], pts[i]))
                    if d > 0:
                        pos = True
                    elif d < 0:
                        neg = True
                    else:
                        on_plane.append(m)
                    if pos and neg:
                        break
                if pos and neg:
                    continue
                key = tuple(on_plane)
                if key in seen:
                    continue
                seen.add(key)
                if pos:
                    norm = (-norm[0], -norm[1], -norm[2])
                facets.append((on_plane, norm))
    if not facets:
        return Fraction(0)
    origin = tuple(sum(p[c] for p in pts) / Fraction(n) for c in range(3))
    total6 = Fraction(0)
    for on_plane, norm in facets:
        fpts = [pts[m] for m in on_plane]
        an = [abs(norm[0]), abs(norm[1]), abs(norm[2])]
        drop = an.index(max(an))
        keep = [c for c in range(3) if c != drop]
        p2 = sorted([(p[keep[0]], p[keep[1]], p) for p in fpts])

        def ccw(a, b, c):
            return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

        lower = []
        for p in p2:
            while len(lower) >= 2 and ccw(lower[-2], lower[-1], p) <= 0:
                lower.pop()
            lower.append(p)
        upper = []
        for p in reversed(p2):
            while len(upper) >= 2 and ccw(upper[-2], upper[-1], p) <= 0:
                upper.pop()
            upper.append(p)
        poly = [x[2] for x in lower[:-1] + upper[:-1]]
        p0 = poly[0]
        for idx in range(1, len(poly) - 1):
            a = sub3(p0, origin)
            b = sub3(poly[idx], origin)
            c = sub3(poly[idx + 1], origin)
            total6 += abs(dot3(a, cross3(b, c)))
    return total6 / Fraction(6)


def inv_and_det(mat):
    n = len(mat)
    a = [[Fraction(x) for x in row] + [Fraction(1 if i == j else 0) for j in range(n)] for i, row in enumerate(mat)]
    det = Fraction(1)
    for col in range(n):
        piv = None
        for r in range(col, n):
            if a[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None, Fraction(0)
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            det = -det
        pv = a[col][col]
        det *= pv
        a[col] = [x / pv for x in a[col]]
        for r in range(n):
            if r != col and a[r][col] != 0:
                fac = a[r][col]
                a[r] = [a[r][c] - fac * a[col][c] for c in range(2 * n)]
    return [row[n:] for row in a], det


def build_cyclic_W(vec):
    return [[Fraction(vec[(j - k) % 5]) for j in range(5)] for k in range(5)]


def jacobi_vol3(W, det_abs, j, k):
    # vol_3(pi_{jk}(W^{-1}[-1,1]^5)) = (8 / |det W|) * sum_{d<e} |W[d][j]*W[e][k] - W[d][k]*W[e][j]|
    s = Fraction(0)
    for d in range(5):
        for e in range(d + 1, 5):
            s += abs(W[d][j] * W[e][k] - W[d][k] * W[e][j])
    return (Fraction(8) / det_abs) * s


def gt_phi_exact(r):
    # Check rational r > (1 + sqrt(5))/2 <=> r > 0 and r^2 - r - 1 > 0
    return r > 0 and (r * r - r - Fraction(1)) > 0


# Exact Q(phi) arithmetic: (a, b) = a + b*phi, phi^2 = 1 + phi
def qadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def qsub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def qmul(x, y):
    return (x[0] * y[0] + x[1] * y[1], x[0] * y[1] + x[1] * y[0] + x[1] * y[1])


def qneg(x):
    return (-x[0], -x[1])


def qsign(x):
    u = 2 * x[0] + x[1]
    v = x[1]
    if u == 0 and v == 0:
        return 0
    if u >= 0 and v >= 0:
        return 1
    if u <= 0 and v <= 0:
        return -1
    lhs = u * u
    rhs = 5 * v * v
    if u > 0:
        return 1 if lhs > rhs else (-1 if lhs < rhs else 0)
    return 1 if rhs > lhs else (-1 if rhs < lhs else 0)


def qabs(x):
    return x if qsign(x) >= 0 else qneg(x)


def qinv(x):
    a, b = x
    den = a * a + a * b - b * b
    return ((a + b) / den, -b / den)


def main():
    # 1. Dual-algorithm cross-check on minimal Fibonacci parallelepiped v = (2, 5, 3, 3, 5)
    v_min = (2, 5, 3, 3, 5)
    W_min = build_cyclic_W(v_min)
    A_min, det_min = inv_and_det(W_min)
    det_min_abs = abs(det_min)
    if det_min_abs != Fraction(18):
        fail(f"Expected |det W_min| = 18, got {det_min_abs}")

    # Generate all 32 exact vertices of P = A_min([-1, 1]^5)
    verts_32 = []
    for sgn in product((-1, 1), repeat=5):
        pt = tuple(sum(A_min[r][c] * Fraction(sgn[c]) for c in range(5)) for r in range(5))
        verts_32.append(pt)
    if len(set(verts_32)) != 32:
        fail("Expected 32 distinct vertices")

    # Cross-check ALL 10 coordinate 3-projections: Method A (Jacobi) == Method B (3D hull)
    edges = [(i, (i + 1) % 5) for i in range(5)]
    diags = [(i, (i + 2) % 5) for i in range(5)]
    for j, k in edges:
        va = jacobi_vol3(W_min, det_min_abs, j, k)
        keep = [c for c in range(5) if c != j and c != k]
        vb = vol3_hull([tuple(p[c] for c in keep) for p in verts_32])
        if va != vb or va != Fraction(460, 9):
            fail(f"Edge ({j},{k}) mismatch: Jacobi={va}, Hull={vb}")
    for j, k in diags:
        va = jacobi_vol3(W_min, det_min_abs, j, k)
        keep = [c for c in range(5) if c != j and c != k]
        vb = vol3_hull([tuple(p[c] for c in keep) for p in verts_32])
        if va != vb or va != Fraction(284, 9):
            fail(f"Diag ({j},{k}) mismatch: Jacobi={va}, Hull={vb}")

    t_min = Fraction(460, 9) / Fraction(284, 9)
    if t_min != Fraction(115, 71) or not gt_phi_exact(t_min):
        fail(f"Expected t_min = 115/71 > phi, got {t_min}")

    # 2. Verify Fibonacci ladder (all strictly > phi)
    fib_cases = [
        ((2, 5, 3, 3, 5), Fraction(18), Fraction(115, 71)),
        ((3, 8, 5, 5, 8), Fraction(29), Fraction(304, 187)),
        ((5, 13, 8, 8, 13), Fraction(47), Fraction(793, 482)),
        ((8, 21, 13, 13, 21), Fraction(76), Fraction(693, 421)),
    ]
    for vec, exp_det, exp_t in fib_cases:
        W = build_cyclic_W(vec)
        _, det_w = inv_and_det(W)
        if abs(det_w) != exp_det:
            fail(f"det mismatch for {vec}: {abs(det_w)} != {exp_det}")
        ve = jacobi_vol3(W, abs(det_w), 0, 1)
        vd = jacobi_vol3(W, abs(det_w), 0, 2)
        t_val = ve / vd
        if t_val != exp_t or not gt_phi_exact(t_val):
            fail(f"Fibonacci case {vec} failed: t={t_val}, exp={exp_t}")

    # 3. Exact Q(sqrt(5)) verification for v_phi = (1, phi^2, phi, phi, phi^2)
    v_phi = [
        (Fraction(1), Fraction(0)),
        (Fraction(1), Fraction(1)),
        (Fraction(0), Fraction(1)),
        (Fraction(0), Fraction(1)),
        (Fraction(1), Fraction(1)),
    ]
    W_phi = [[v_phi[(j - k) % 5] for j in range(5)] for k in range(5)]
    ve_q = (Fraction(0), Fraction(0))
    vd_q = (Fraction(0), Fraction(0))
    for d in range(5):
        for e in range(d + 1, 5):
            ve_q = qadd(ve_q, qabs(qsub(qmul(W_phi[d][0], W_phi[e][1]), qmul(W_phi[d][1], W_phi[e][0]))))
            vd_q = qadd(vd_q, qabs(qsub(qmul(W_phi[d][0], W_phi[e][2]), qmul(W_phi[d][2], W_phi[e][0]))))
    if ve_q != (Fraction(8), Fraction(15)) or vd_q != (Fraction(5), Fraction(9)):
        fail(f"Q(phi) minor sums mismatch: ve={ve_q}, vd={vd_q}")
    t_phi = qmul(ve_q, qinv(vd_q))
    if t_phi != (Fraction(23, 11), Fraction(-3, 11)):
        fail(f"Q(phi) ratio mismatch: {t_phi}")
    diff_phi = qsub(t_phi, (Fraction(0), Fraction(1)))
    if diff_phi != (Fraction(23, 11), Fraction(-14, 11)) or qsign(diff_phi) != 1:
        fail("Q(phi) witness failed t > phi check")

    # 4. Three Negative Controls (all strictly < phi)
    neg_pass = 0
    neg_cases = [
        ("NC1_cube", (1, 0, 0, 0, 0), Fraction(1)),
        ("NC2_d2_para", (1, 0, 1, 0, 0), Fraction(4, 3)),
        ("NC3_low_fib", (1, 3, 2, 2, 3), Fraction(3, 2)),
    ]
    for name, vec, exp_t in neg_cases:
        W = build_cyclic_W(vec)
        _, det_w = inv_and_det(W)
        ve = jacobi_vol3(W, abs(det_w), 0, 1)
        vd = jacobi_vol3(W, abs(det_w), 0, 2)
        t_val = ve / vd if ve >= vd else vd / ve
        if t_val == exp_t and not gt_phi_exact(t_val):
            neg_pass += 1
        else:
            fail(f"{name} failed: t={t_val}")

    print("=== 5D PARALLELEPIPEDS STRICTLY EXCEED GOLDEN RATIO PHI ===")
    print("  [1] Dual-method cross-check (Jacobi == 32-vertex 3D Hull) on ALL 10 projections of v=(2,5,3,3,5): PASS")
    print("      |det W|=18, 5 edges=460/9, 5 diags=284/9 -> t = 115/71 > phi (115^2 - 115*71 - 71^2 = +19 > 0)")
    print("  [2] Fibonacci ladder: 115/71, 304/187, 793/482, 693/421 — ALL strictly > phi")
    print("  [3] Exact Q(sqrt(5)) witness v=(1,phi^2,phi,phi,phi^2): t = (8+15*phi)/(5+9*phi) = (23-3*phi)/11 > phi (256 > 245)")
    print("  [4] Sub-phi boundary checks: Case 1 cube t=1 < phi, Case 2 (1,0,1,0,0) t=4/3 < phi, Case 3 (1,3,2,2,3) t=3/2 < phi")
    print(f"PARALLELOTOPE_PASS sub_phi_checks={neg_pass}/3")


if __name__ == "__main__":
    main()
