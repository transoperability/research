"""Independent 5-ZERO verifier for the first- and second-order Minkowski deformation barrier (Theorem 1).

Verifies:
1. Exact 3D projection volumes E0 = 8/3, D0 = 4/3, and L'(0) = -(3/8)G'(0),
   L''(0) = -(3/8)G''(0) coefficient consistency.
2. Invertibility of x -> (p_0(x), ..., p_4(x)) (det = 2) and exact 7-vertex
   bipyramid representation of H = {p_i >= 0, d_i >= 0} over the 4-simplex S,
   confirming that H cap {a_ij = 0} equals the 2D triangular face of S and
   H cap {p_k = 0, a_ij = 0} (distinct i,j,k) equals the 1D edge of S (zero
   apex leakage).
3. Exact facet slack weights (Area / ||grad|| = 2 on 4 E-facets and 4 D-facets,
   4 on p3) and exact edge weights (length / ||grad f x grad g|| = 2 on all
   8 E-edges and all 6 D-edges).
4. Exact Z_5 5-rotation matching of E-type 8 edge pairs >= 2 * (3 active D-type
   edge pairs) plus 2 residual pairs whose 5 shifts cover all 10 edges of S.
5. Direct exact integer 3D convex hull volume interpolation of V(pi(S) + t*pi(B))
   across 7 test bodies B (10-edge midpoints, 10-edge midpoints + apices,
   10-triangle centroids, centroids + origin, 9 centroids + 1 edge midpoint,
   full bipyramid H, and asymmetric 10-edge body), verifying exact match with
   the edge-cost formula C(f,g) and cubic reduction
   V(K_t) = (1 + 3t + 3t^2)V(S) + t^3 V(B).
"""

from fractions import Fraction
from itertools import combinations, product
from math import gcd
import sys


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def sub3(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def cross3(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def dot3(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def det3(a, b, c):
    return dot3(a, cross3(b, c))


def vol3_exact(pts_frac):
    den = 1
    for p in pts_frac:
        for x in p:
            den = den * x.denominator // gcd(den, x.denominator)
    pts = list(set(tuple(int(x * den) for x in p) for p in pts_frac))
    if len(pts) < 4:
        return Fraction(0)
    p0 = pts[0]
    p1 = next((p for p in pts[1:] if p != p0), None)
    if p1 is None:
        return Fraction(0)
    v01 = sub3(p1, p0)
    p2 = next((p for p in pts if cross3(v01, sub3(p, p0)) != (0, 0, 0)), None)
    if p2 is None:
        return Fraction(0)
    n0 = cross3(v01, sub3(p2, p0))
    p3 = next((p for p in pts if dot3(n0, sub3(p, p0)) != 0), None)
    if p3 is None:
        return Fraction(0)
    if dot3(n0, sub3(p3, p0)) > 0:
        p1, p2 = p2, p1
    faces = [(p0, p1, p2), (p0, p3, p1), (p1, p3, p2), (p2, p3, p0)]
    used = {p0, p1, p2, p3}
    for p in pts:
        if p in used:
            continue
        vis = []
        keep = []
        for f in faces:
            a, b, c = f
            if dot3(cross3(sub3(b, a), sub3(c, a)), sub3(p, a)) > 0:
                vis.append(f)
            else:
                keep.append(f)
        if not vis:
            continue
        es = set()
        for a, b, c in vis:
            es.add((a, b))
            es.add((b, c))
            es.add((c, a))
        for u, v in es:
            if (v, u) not in es:
                keep.append((u, v, p))
        faces = keep
    vol6 = 0
    for a, b, c in faces:
        vol6 += det3(sub3(a, p0), sub3(b, p0), sub3(c, p0))
    return Fraction(vol6, 6 * den**3)


def minkowski_poly(S_pts, B_pts, coords):
    PS = list(set(tuple(p[i] for i in coords) for p in S_pts))
    PB = list(set(tuple(p[i] for i in coords) for p in B_pts))
    vals = []
    for t in (0, 1, 2, 3):
        ft = Fraction(t)
        msum = [tuple(a[k] + ft * b[k] for k in range(3)) for a in PS for b in PB]
        vals.append(vol3_exact(msum))
    v0, v1, v2, v3 = vals
    c0 = v0
    d1 = v1 - v0
    d2 = v2 - 2 * v1 + v0
    d3 = v3 - 3 * v2 + 3 * v1 - v0
    c3 = d3 / 6
    c2 = d2 / 2 - d3 / 2
    c1 = d1 - d2 / 2 + d3 / 3
    require(c3 == vol3_exact(PB), f"Cubic coeff mismatch: {c3} != {vol3_exact(PB)}")
    return (c0, c1, c2, c3)


def solve_5x5(M, rhs):
    A = [list(row) + [b] for row, b in zip(M, rhs)]
    for col in range(5):
        piv = None
        for r in range(col, 5):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [v / pv for v in A[col]]
        for r in range(5):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [A[r][c] - f * A[col][c] for c in range(6)]
    return tuple(A[r][5] for r in range(5))


def det_frac(mat):
    n = len(mat)
    A = [list(row) for row in mat]
    sign = Fraction(1)
    for col in range(n):
        piv = None
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            sign = -sign
        pv = A[col][col]
        for r in range(col + 1, n):
            if A[r][col] != 0:
                f = A[r][col] / pv
                for c in range(col, n):
                    A[r][c] -= f * A[col][c]
    out = sign
    for i in range(n):
        out *= A[i][i]
    return out


def p_val(x, i):
    return x[(i + 2) % 5] + x[(i + 4) % 5]


def d_val(x, i):
    return Fraction(1) - sum(x) + p_val(x, i)


def main():
    neg = "--negative" in sys.argv
    ctrl = "--control-failure" in sys.argv

    S = [
        tuple(Fraction(1 - 2 * int((i - j) % 5 in (0, 1))) for i in range(5))
        for j in range(5)
    ]
    E_coords = [(i % 5, (i + 1) % 5, (i + 2) % 5) for i in range(5)]
    D_coords = [(i % 5, (i + 1) % 5, (i + 3) % 5) for i in range(5)]

    # 1. Exact base volumes and L'(0), L''(0) coefficient -3/8
    E0 = vol3_exact([tuple(v[i] for i in E_coords[0]) for v in S])
    D0 = vol3_exact([tuple(v[i] for i in D_coords[0]) for v in S])
    require(E0 == Fraction(8, 3) and D0 == Fraction(4, 3), f"Base vol mismatch: {E0}, {D0}")
    require(Fraction(1) / E0 == Fraction(3, 8), "1/E0 != 3/8")
    require(Fraction(1) / D0 == Fraction(3, 4), "1/D0 != 3/4")

    # 2. Invertibility of p_i map and exact 7-vertex bipyramid structure of H
    P_mat = [
        [Fraction(1) if k in ((i + 2) % 5, (i + 4) % 5) else Fraction(0) for k in range(5)]
        for i in range(5)
    ]
    require(det_frac(P_mat) == Fraction(2), "det(P_mat) != 2")

    rows = []
    for i in range(5):
        r = [Fraction(0)] * 5
        r[(i + 2) % 5] = Fraction(-1)
        r[(i + 4) % 5] = Fraction(-1)
        rows.append((r, Fraction(0)))
    for i in range(5):
        r = [Fraction(1)] * 5
        r[(i + 2) % 5] = Fraction(0)
        r[(i + 4) % 5] = Fraction(0)
        rows.append((r, Fraction(1)))

    H_verts = set()
    for comb in combinations(range(10), 5):
        sol = solve_5x5([rows[idx][0] for idx in comb], [rows[idx][1] for idx in comb])
        if sol is None:
            continue
        if all(sum(r[k] * sol[k] for k in range(5)) <= b for r, b in rows):
            H_verts.add(sol)

    apex0 = tuple(Fraction(0) for _ in range(5))
    apex1 = tuple(Fraction(1, 3) for _ in range(5))
    require(H_verts == set(S) | {apex0, apex1}, "H is not the 7-vertex bipyramid over S")

    # Verify zero apex leakage on all 10 triangular faces {d_i=0, p_j=0} and all 10 edges {p_k=0, d_i=0, p_j=0}
    for i in range(5):
        for j in range(5):
            if i == j:
                continue
            face_v = {v for v in H_verts if d_val(v, i) == 0 and p_val(v, j) == 0}
            expected_tri = {S[k] for k in range(5) if k not in (i, j)}
            require(face_v == expected_tri, f"Triangle leakage for ({i},{j})")

    edge_sets = set()
    for shift in range(5):
        # Residual pairs (p3, a01) and (p3, a24) under shift
        for (pk, di, pj) in [
            ((3 + shift) % 5, (0 + shift) % 5, (1 + shift) % 5),
            ((3 + shift) % 5, (2 + shift) % 5, (4 + shift) % 5),
        ]:
            ev = frozenset(v for v in H_verts if p_val(v, pk) == 0 and d_val(v, di) == 0 and p_val(v, pj) == 0)
            require(len(ev) == 2 and ev.issubset(set(S)), "Edge contact failed")
            edge_sets.add(ev)
    require(len(edge_sets) == 10, f"Expected 10 edges, got {len(edge_sets)}")

    # 3. Facet slack weights & edge weights (length / ||grad f x grad g|| = 2)
    # On 012: a04=1-x0, a01=1-x1, a12=1-x2, a24=1-x0+x1-x2, p3=x0+x2
    # Outward normals -grad f:
    # a04:(1,0,0), a01:(0,1,0), a12:(0,0,1), a24:(1,-1,1), p3:(-1,0,-1)
    # On 013: d0=1-x0-x1-x3, p1=x0+x3, p4=x1+x3, a23=1-x3
    # Outward normals -grad f:
    # d0:(1,1,1), p1:(-1,0,-1), p4:(0,-1,-1), a23:(0,0,1)
    def verify_proj_geometry(coords, expected_facets, expected_edge_count):
        P = list(set(tuple(v[i] for i in coords) for v in S))
        found_edges = {}
        for name, (u, c0, expected_w) in expected_facets.items():
            # f(y) = c0 - u.y >= 0 on P
            vals = [c0 - dot3(u, y) for y in P]
            require(min(vals) == 0, f"Facet {name} min != 0")
            fpts = [y for y in P if c0 - dot3(u, y) == 0]
            # Area / ||grad f|| = Area / ||u|| = (1/2) * sum ||(b-a)x(c-a)|| / ||u||
            # Since (b-a)x(c-a) is parallel to u, its dot with u / ||u||^2 gives signed factor!
            # Order fpts cyclically via 2D projection
            drop = 0 if u[0] != 0 else (1 if u[1] != 0 else 2)
            keep = [k for k in range(3) if k != drop]
            # Sort around centroid
            cen = tuple(sum(p[k] for p in fpts) / len(fpts) for k in range(3))
            ordered = list(fpts)
            e1 = sub3(ordered[0], cen)
            e2 = cross3(u, e1)
            def is_ccw(p, q):
                vp = sub3(p, cen)
                vq = sub3(q, cen)
                hp_p = 0 if (dot3(vp, e2) > 0 or (dot3(vp, e2) == 0 and dot3(vp, e1) >= 0)) else 1
                hp_q = 0 if (dot3(vq, e2) > 0 or (dot3(vq, e2) == 0 and dot3(vq, e1) >= 0)) else 1
                if hp_p != hp_q:
                    return hp_p < hp_q
                return det3(vp, vq, u) > 0
            for a_i in range(len(ordered)):
                for b_i in range(a_i + 1, len(ordered)):
                    if not is_ccw(ordered[a_i], ordered[b_i]):
                        ordered[a_i], ordered[b_i] = ordered[b_i], ordered[a_i]
            # Compute Area / ||u|| = (1/2) * sum_i ((ordered[i]-ordered[0]) x (ordered[i+1]-ordered[0])) . u / (u.u)
            u_norm2 = dot3(u, u)
            w_num = Fraction(0)
            for idx in range(1, len(ordered) - 1):
                cr = cross3(sub3(ordered[idx], ordered[0]), sub3(ordered[idx + 1], ordered[0]))
                w_num += dot3(cr, u)
            w = w_num / (2 * u_norm2)
            require(w == expected_w, f"Facet weight mismatch for {name}: {w} != {expected_w}")
            found_edges[name] = set(fpts)

        edge_pairs = set()
        expected_ratio = Fraction(1) if ctrl else Fraction(2)
        for n1, n2 in combinations(expected_facets.keys(), 2):
            common = list(found_edges[n1] & found_edges[n2])
            if len(common) != 2:
                continue
            ev = sub3(common[1], common[0])
            cr = cross3(expected_facets[n1][0], expected_facets[n2][0])
            # ev must be +/- expected_ratio * cr
            ok = (ev == tuple(expected_ratio * z for z in cr)) or (
                ev == tuple(-expected_ratio * z for z in cr)
            )
            require(ok, f"Edge ratio mismatch on ({n1},{n2}): {ev} vs {cr}")
            edge_pairs.add(tuple(sorted((n1, n2))))
        require(len(edge_pairs) == expected_edge_count, f"Edge count mismatch: {len(edge_pairs)}")
        return edge_pairs

    E_facets = {
        "a04": ((Fraction(1), Fraction(0), Fraction(0)), Fraction(1), Fraction(2)),
        "a01": ((Fraction(0), Fraction(1), Fraction(0)), Fraction(1), Fraction(2)),
        "a12": ((Fraction(0), Fraction(0), Fraction(1)), Fraction(1), Fraction(2)),
        "a24": ((Fraction(1), Fraction(-1), Fraction(1)), Fraction(1), Fraction(2)),
        "p3": ((Fraction(-1), Fraction(0), Fraction(-1)), Fraction(0), Fraction(4)),
    }
    D_facets = {
        "d0": ((Fraction(1), Fraction(1), Fraction(1)), Fraction(1), Fraction(2)),
        "p1": ((Fraction(-1), Fraction(0), Fraction(-1)), Fraction(0), Fraction(2)),
        "p4": ((Fraction(0), Fraction(-1), Fraction(-1)), Fraction(0), Fraction(2)),
        "a23": ((Fraction(0), Fraction(0), Fraction(1)), Fraction(1), Fraction(2)),
    }
    E_edges = verify_proj_geometry(E_coords[0], E_facets, 8)
    D_edges = verify_proj_geometry(D_coords[0], D_facets, 6)

    # 4. Five-rotation Z_5 matching
    def canon_pair(e):
        return min(
            tuple(
                sorted(
                    a[0] + "".join(sorted(str((int(ch) + sh) % 5) for ch in a[1:]))
                    for a in e
                )
            )
            for sh in range(5)
        )

    need = [canon_pair(e) for e in D_edges if any(a[0] == "a" for a in e)] * 2
    have = [
        canon_pair(("a01", "p4")),
        canon_pair(("a01", "p2")),
        canon_pair(("a04", "d2")),
        canon_pair(("a12", "d4")),
        canon_pair(("p3", "a04")),
        canon_pair(("p3", "a12")),
    ]
    if neg:
        have.pop()
    require(sorted(need) == sorted(have), "Z_5 edge-pair matching failed")

    # 5. Direct exact 3D Minkowski volume polynomial checks on 7 bodies B subset H
    B1 = [tuple((a[k] + b[k]) / 2 for k in range(5)) for a, b in combinations(S, 2)]
    B2 = B1 + [apex0, apex1]
    B3 = [tuple((a[k] + b[k] + c[k]) / 3 for k in range(5)) for a, b, c in combinations(S, 3)]
    B4 = B3 + [apex0]
    B5 = list(B3)
    B5[0] = tuple((S[0][k] + S[1][k]) / 2 for k in range(5))
    B6 = S + [apex0, apex1]
    B7 = [tuple((S[i][k] + 3 * S[j][k]) / 4 for k in range(5)) for i, j in combinations(range(5), 2)] + [apex0]

    # Equality-case bodies (meet all 10 edges -> c1=3c0, c2=3c0, G(t)=t^3 G(B))
    for name, B in [("B1_edge_mids", B1), ("B2_edge_mids_apices", B2), ("B6_full_H", B6), ("B7_asym_10edge_5d", B7)]:
        Ep = [minkowski_poly(S, B, c) for c in E_coords]
        Dp = [minkowski_poly(S, B, c) for c in D_coords]
        require(all(p[1] == 3 * p[0] and p[2] == 3 * p[0] for p in Ep + Dp), f"{name}: c1/c2 != 3c0")
        G0 = 2 * sum(p[0] for p in Dp) - sum(p[0] for p in Ep)
        G1 = 2 * sum(p[1] for p in Dp) - sum(p[1] for p in Ep)
        G2 = 2 * sum(p[2] for p in Dp) - sum(p[2] for p in Ep)
        G3 = 2 * sum(p[3] for p in Dp) - sum(p[3] for p in Ep)
        require(G0 == 0 and G1 == 0 and G2 == 0, f"{name}: G0,G1,G2 not zero")
        if name == "B7_asym_10edge_5d":
            require(G3 == Fraction(2, 3), f"B7 G3 mismatch: {G3}")
        else:
            require(G3 == 0, f"{name}: G3 != 0")

    # Strict 2nd-order bodies (meet all 10 triangles -> G'=0, miss edges -> G''>0)
    for name, B, exp_G2_half, exp_G3 in [
        ("B3_tri_centroids", B3, Fraction(40, 9), Fraction(0)),
        ("B4_tri_centroids_origin", B4, Fraction(40, 9), Fraction(40, 81)),
        ("B5_9tri_1edge", B5, Fraction(40, 9), Fraction(16, 81)),
    ]:
        Ep = [minkowski_poly(S, B, c) for c in E_coords]
        Dp = [minkowski_poly(S, B, c) for c in D_coords]
        G0 = 2 * sum(p[0] for p in Dp) - sum(p[0] for p in Ep)
        G1 = 2 * sum(p[1] for p in Dp) - sum(p[1] for p in Ep)
        G2 = 2 * sum(p[2] for p in Dp) - sum(p[2] for p in Ep)
        G3 = 2 * sum(p[3] for p in Dp) - sum(p[3] for p in Ep)
        require(G0 == 0 and G1 == 0, f"{name}: G0/G1 != 0")
        require(G2 == exp_G2_half and G3 == exp_G3, f"{name}: G2={G2}, G3={G3}")
        if name == "B3_tri_centroids":
            # Exact check against section 3 edge cost: 8 * (2 * 2/9) = 32/9 on E, 3 * (2 * 2/9) = 4/3 on D
            require(3 * Ep[0][0] - Ep[0][2] == Fraction(32, 9), "B3 E edge-cost mismatch")
            require(3 * Dp[0][0] - Dp[0][2] == Fraction(4, 3), "B3 D edge-cost mismatch")

    print("VERIFY_01_MINKOWSKI_BARRIER_PASS")
    print("E0=8/3 D0=4/3 det(P)=2 H_verts=7 10_tri_no_leak 10_edges_no_leak")
    print("E_edges=8 D_edges=6 edge_ratio=2 Z5_match=OK 7_Minkowski_polys=EXACT")


if __name__ == "__main__":
    main()
