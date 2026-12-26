"""Independent 5-ZERO verifier for vertex-localized deficits, global weighted identity, and single-point/weighted cap bounds (Proposition 2).

Verifies:
1. Exact 5D coordinate bridge (w,u,v,z,s) <-> p=(2-A-C,w-s,u,v,z-s) <-> x in H,
   and exact pairwise disjointness p_k + p_m <= 2 on the 7-vertex bipyramid H.
2. Exact 5D -> 3D projection alignment verifying
   sum_i D_{i+2}(D_{i+1} + D_{i+3} - E_i) = sum_i D_i D_{i-1}(2 - T_i)
   and reproducing both CAP section 3 5D polytopes directly from 5D vertices:
   - Ex 1: (4,2,2,4)+P -> 384*(e,f) = (32,32,36,32,32,32,16,16)
   - Ex 2: (4,4,4,4)+P,Q -> 384*(e,f) = (48,44,56,44,48,32,32,32),
     E0 - D1 - D3 = 1/48 > 0, G(B) = 1/8, T0 = 1815/1024 < 2.
3. Exhaustive CAP section 2 algebraic inequality 6e2 >= F + J over all 180,224
   integer tuples + 200 independent random 3D hull checks.
4. CAP WEIGHTED local formulas, f0 upper bound, surplus bounds (b<0 and b>=0)
   across 400 random integer hull checks + boundary cases, PLUS a simultaneous
   5-source 5D polytope B subset H confirming D_i >= 5/6, exact additivity of
   deficits across all 5 sources, and weighted sum >= sum lambda_k^3 delta_k / 18.
"""

from fractions import Fraction
from itertools import combinations, product
from math import gcd
from random import Random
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


def cone_deficit_6x(points):
    # Six times missing volume at origin for conv(points + cone), pure int.
    L = sorted(set(points + [tuple(50 * i for i in p) for p in points[:4]]))
    faces = set()
    for a, b, c in combinations(L, 3):
        n = cross3(sub3(b, a), sub3(c, a))
        h = dot3(n, a)
        if not h:
            continue
        v = [(dot3(n, x) - h) * h for x in L]
        if min(v) >= 0:
            faces.add(tuple(x for x, y in zip(L, v) if y == 0))
    ans = 0
    for face in faces:
        a = face[0]
        for b, c in combinations(face[1:], 2):
            t = [det3(b, c, x) for x in face]
            if not det3(b, c, a) or min(t) * max(t) < 0:
                continue
            if any(
                x != b
                and x != c
                and cross3(sub3(b, c), sub3(x, c)) == (0, 0, 0)
                and dot3(sub3(x, b), sub3(x, c)) > 0
                for x in face
            ):
                continue
            ans += abs(det3(a, b, c))
    return ans


def images(w, u, v, z, s):
    A = w + u
    C = v + z
    h = u + v + s
    return [
        (A, z + u, v),
        (A, h, z - s),
        (A, C, h),
        (h, C, w - s),
        (w + v, C, u),
        (w - s, z - s, h),
        (w, u, C),
        (z, v, A),
    ]


def axes(a, b, c, d):
    return [(a, 0, 0, 0, 0), (0, b, 0, 0, 0), (0, 0, c, 0, 0), (0, 0, 0, d, 0)]


def local_costs(rows):
    return [cone_deficit_6x(list(col)) for col in zip(*[images(*r) for r in rows])]


def p_to_x(p):
    return tuple(
        (p[(k + 1) % 5] + p[(k + 2) % 5] + p[(k + 3) % 5] - p[k] - p[(k + 4) % 5]) / 2
        for k in range(5)
    )


def local_to_x(w, u, v, z, s, scale, shift=0):
    w, u, v, z, s = [Fraction(c) * scale for c in (w, u, v, z, s)]
    A = w + u
    C = v + z
    p_base = [2 - A - C, w - s, u, v, z - s]
    p = tuple(p_base[(i - shift) % 5] for i in range(5))
    x = p_to_x(p)
    ps = [x[(i + 2) % 5] + x[(i + 4) % 5] for i in range(5)]
    ds = [1 - sum(x) + ps[i] for i in range(5)]
    require(ps == list(p), "p reconstruction mismatch")
    require(all(val >= 0 for val in ps) and all(val >= 0 for val in ds), "Point outside H")
    return x


def check_cap_ineq(a, b, c, d, w, u, v, z, s, neg_shift=0):
    m = min(c, d)
    n = min(a, b)
    A = w + u
    C = v + z
    h = u + v + s
    k = w + z - s
    f = min(a * b * m, m * (b * w + a * u) + a * b * C)
    g = min(c * d * n, n * (d * v + c * z) + c * d * A)
    vals = [
        a * c * (b + d),
        b * d * (a + c),
        a * b * C + c * d * A + a * d * h + b * c * k,
    ]
    if h >= C:
        vals.append(a * c * d + b * c * k + a * b * C + a * c * (h - C))
    require(min(vals) >= f + g + neg_shift, "CAP 6e2 >= F+J failed")
    return f, g


def main():
    neg = "--negative" in sys.argv
    ctrl = "--control-failure" in sys.argv

    S = [
        tuple(Fraction(1 - 2 * int((i - j) % 5 in (0, 1))) for i in range(5))
        for j in range(5)
    ]
    # Aligned cyclic indexing:
    # E_i = pi_{i+2, i+3, i+4} (so E_0 = pi_{2,3,4} has square pyramid at v_0)
    # D_i = pi_{i+3, i+4, i+1} (so D_0 = pi_{3,4,1}, D_4 = pi_{2,3,0} have deficit 0 at v_0;
    #                           D_1 = pi_{4,0,2}, D_2 = pi_{0,1,3}, D_3 = pi_{1,2,4} have deficits f4, f0, f1)
    E_coords = [((i + 2) % 5, (i + 3) % 5, (i + 4) % 5) for i in range(5)]
    D_coords = [((i + 3) % 5, (i + 4) % 5, (i + 1) % 5) for i in range(5)]

    # 1. Verify p_k + p_m <= 2 on all 7 vertices of H
    H_verts = S + [tuple(Fraction(0) for _ in range(5)), tuple(Fraction(1, 3) for _ in range(5))]
    for x in H_verts:
        ps = [x[(i + 2) % 5] + x[(i + 4) % 5] for i in range(5)]
        for k, m in combinations(range(5), 2):
            require(ps[k] + ps[m] <= 2, "p_k + p_m > 2 on H")

    # 2. Direct 5D verification of CAP section 3 examples
    P = (0, 1, 1, 0, -1)
    Q = (0, 1, 1, 0, 0)

    def eval_5d(B_pts):
        Es = [vol3_exact([tuple(p[i] for i in c) for p in B_pts]) for c in E_coords]
        Ds = [vol3_exact([tuple(p[i] for i in c) for p in B_pts]) for c in D_coords]
        Ts = [Es[i] * Ds[(i + 2) % 5] / (Ds[i] * Ds[(i - 1) % 5]) for i in range(5)]
        W_lhs = sum(Ds[(i + 2) % 5] * (Ds[(i + 1) % 5] + Ds[(i + 3) % 5] - Es[i]) for i in range(5))
        W_rhs = sum(Ds[i] * Ds[(i - 1) % 5] * (2 - Ts[i]) for i in range(5))
        require(W_lhs == W_rhs, "Weighted-sum identity failed")
        return Es, Ds, Ts, W_lhs

    B_ex1 = [local_to_x(*r, Fraction(1, 4)) for r in axes(4, 2, 2, 4) + [P]] + S[1:]
    Es1, Ds1, Ts1, W1 = eval_5d(B_ex1)
    e1_384 = [int(384 * (Fraction(8, 3) - e)) for e in Es1]
    d1_384 = [int(384 * (Fraction(4, 3) - d)) for d in Ds1]
    # Under aligned indexing: e2 is E0, e3 is E1, e4 is E2, e0 is E3, e1 is E4; f0 is D2, f1 is D3, f4 is D1
    require(e1_384 == [36, 32, 32, 32, 32], f"Ex1 E defs: {e1_384}")
    require(d1_384 == [0, 16, 32, 16, 0], f"Ex1 D defs: {d1_384}")
    require(Es1[0] - Ds1[1] - Ds1[3] == Fraction(-4, 384), "Ex1 E0-D1-D3 mismatch")

    B_ex2 = [local_to_x(*r, Fraction(1, 4)) for r in axes(4, 4, 4, 4) + [P, Q]] + S[1:]
    Es2, Ds2, Ts2, W2 = eval_5d(B_ex2)
    e2_384 = [int(384 * (Fraction(8, 3) - e)) for e in Es2]
    d2_384 = [int(384 * (Fraction(4, 3) - d)) for d in Ds2]
    require(e2_384 == [56, 44, 48, 48, 44], f"Ex2 E defs: {e2_384}")
    require(d2_384 == [0, 32, 32, 32, 0], f"Ex2 D defs: {d2_384}")
    require(Es2[0] - Ds2[1] - Ds2[3] == Fraction(1, 48), "Ex2 E0-D1-D3 != 1/48")
    require(2 * sum(Ds2) - sum(Es2) == Fraction(1, 8), "Ex2 G(B) != 1/8")
    require(Ds2[0] == Fraction(4, 3) and Ds2[4] == Fraction(4, 3) and Ds2[2] == Fraction(5, 4), "Ex2 D mismatch")
    require(Es2[0] == Fraction(121, 48) and Ts2[0] == Fraction(1815, 1024), "Ex2 E0/T0 mismatch")
    require(W2 > 0 and min(Ts2) < 2, "Ex2 weighted sum / min T failed")

    # 3. Exhaustive CAP section 2 algebraic check (180,224 integer tuples)
    count = 0
    neg_shift = 1 if neg else 0
    for w, u, v, z in product(range(4), repeat=4):
        for s in range(-min(u, v), min(w, z) + 1):
            for lengths in product(range(1, 5), repeat=4):
                check_cap_ineq(*lengths, w, u, v, z, s, neg_shift=neg_shift)
                count += 1
    require(count == 180224, f"Unexpected CAP tuple count: {count}")

    # 200 random 3D hull checks for CAP
    rng1 = Random(181227)
    for _ in range(200):
        lengths = [rng1.randint(1, 12) for _ in range(4)]
        w, u, v, z = [rng1.randint(0, 6) for _ in range(4)]
        s = rng1.randint(-min(u, v), min(w, z))
        f, g = check_cap_ineq(*lengths, w, u, v, z, s)
        L = local_costs(axes(*lengths) + [(w, u, v, z, s)])
        require(L[6:] == [f, g] and L[2] >= f + g, "CAP hull check failed")

    # 4. CAP WEIGHTED: 400 random integer hull checks + boundary cases
    rng2 = Random(2718)
    weighted_cases = []
    # Explicit boundary cases (b=0, b=-1, a=b, t=N-1)
    weighted_cases.extend([
        (2, 2, 2, 2, 9, -2, 0),
        (1, 2, 2, 1, 8, -2, -1),
        (2, 1, 1, 2, 7, 1, 1),
        (1, 1, 1, 1, 5, -1, 1),
    ])
    for _ in range(400):
        w, u, v, z = [rng2.randrange(6) for _ in range(4)]
        t = w + u + v + z
        if not t:
            continue
        N = t + rng2.randrange(1, 9)
        a, b = sorted(rng2.randint(-min(u, v), min(w, z)) for _ in range(2))
        weighted_cases.append((w, u, v, z, N, a, b))

    for w, u, v, z, N, a, b in weighted_cases:
        t = w + u + v + z
        l = b - a
        L = local_costs(axes(N, N, N, N) + [(w, u, v, z, a), (w, u, v, z, b)])
        def Gfn(x):
            return N * N * min(N, t + x) - l * N * max(0, N - t - x)
        require(
            L[:5] == [N * N * min(N, t + u), Gfn(u), 2 * t * N * N - l * N * (N - t), Gfn(v), N * N * min(N, t + v)],
            "CAP WEIGHTED e0..e4 formula mismatch",
        )
        require(L[6:] == [t * N * N, t * N * N], "CAP WEIGHTED f1,f4 formula mismatch")
        require(L[5] <= N * N * (t - b - l) + l * N * (t + u + v), "CAP WEIGHTED f0 bound failed")
        margin = l * N * (N - t) + (1 if ctrl else 0)
        if b >= 0:
            require(min(L[1], L[3]) - L[5] >= margin, "CAP WEIGHTED b>=0 surplus failed")
        else:
            require(min(L[0], L[4]) - L[6] >= margin, "CAP WEIGHTED b<0 surplus failed")

    # 5. Simultaneous 5-source 5D polytope B subset H (all 5 vertices active with lambda=1)
    # Use P=(0,1,1,0,-1), Q=(0,1,1,0,0) at scale 1/4 at ALL 5 source vertices!
    B_all5 = []
    for sh in range(5):
        for r in axes(4, 4, 4, 4) + [P, Q]:
            B_all5.append(local_to_x(*r, Fraction(1, 4), shift=sh))
    Es5, Ds5, Ts5, W5 = eval_5d(B_all5)
    # Expected: every E_i loses (48+44+56+44+48)/384 = 240/384 = 5/8 => E_i = 8/3 - 5/8 = 49/24
    # Expected: every D_i loses (32+32+32)/384 = 96/384 = 1/4 => D_i = 4/3 - 1/4 = 13/12 >= 5/6
    # Expected weighted sum: 5 * (13/12) * (2*(13/12) - 49/24) = 5 * (13/12) * (1/8) = 65/96
    # Lower bound from CAP WEIGHTED: 5 * (lambda^3 * delta / 18) with lambda=1, l=1/4, t=1/2, delta=1/8 => 5/144
    require(all(e == Fraction(49, 24) for e in Es5), f"5-source E mismatch: {Es5}")
    require(all(d == Fraction(13, 12) and d >= Fraction(5, 6) for d in Ds5), f"5-source D mismatch: {Ds5}")
    require(W5 == Fraction(65, 96) and W5 >= Fraction(5, 144), f"5-source W5 mismatch: {W5}")
    require(all(t == Fraction(49, 26) and t < 2 for t in Ts5), f"5-source T mismatch: {Ts5}")

    print("VERIFY_02_VERTEX_DEFICITS_CAP_PASS")
    print("CAP_TUPLES=180224 CAP_HULL=200 CAP_EX2_E0-D1-D3=1/48 T0=1815/1024")
    print("WEIGHTED_HULL=404 ALL5_D=13/12>=5/6 ALL5_W=65/96>=5/144 ALL5_T=49/26<2")


if __name__ == "__main__":
    main()
