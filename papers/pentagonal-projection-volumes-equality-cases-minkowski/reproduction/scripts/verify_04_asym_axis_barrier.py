"""Independent 5-ZERO verifier for the asymmetric 4-axis pair-dominance barrier (Theorem 4).

Certifies an explicit 5D polytope B subset H (meeting all 10 edges of S) with
unequal axis lengths (a,b,c,d) = (1/4, 1/4, 1, 1) and a single s-segment
P=(1/8,0,1/8,1/8,0), Q=(1/8,0,1/8,1/8,1/8) at source v0:
- Exact 5D 3D-projection deficits (x 3072 = 6 * 8^3):
  (e0,e1,e2,e3,e4) = (96, 92, 116, 32, 32), (f0,f1,f4) = (32, 24, 96).
- Loss: f1 + f4 - e2 = 4 > 0 (E0 - D1 - D3 = 1/768 > 0).
- BOTH symmetric pairs from CAP_WEIGHTED / CAP_LONG have a ZERO entry:
  min(e0 - f4, e4 - f1) = min(0, 8) = 0 < 4,
  min(e1 - f0, e3 - f0) = min(60, 0) = 0 < 4.
- Yet total surplus = 68 = 17 * loss, global weighted sum W = 167/6144 > 0,
  and min T_i = 253125/130304 < 2.
"""

from fractions import Fraction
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


def p_to_x(p):
    return tuple(
        (p[(k + 1) % 5] + p[(k + 2) % 5] + p[(k + 3) % 5] - p[k] - p[(k + 4) % 5]) / 2
        for k in range(5)
    )


def local_to_x(w, u, v, z, s, scale):
    w, u, v, z, s = [Fraction(c) * scale for c in (w, u, v, z, s)]
    A = w + u
    C = v + z
    p = (2 - A - C, w - s, u, v, z - s)
    x = p_to_x(p)
    ps = [x[(i + 2) % 5] + x[(i + 4) % 5] for i in range(5)]
    ds = [1 - sum(x) + ps[i] for i in range(5)]
    require(ps == list(p), "p reconstruction mismatch")
    require(all(val >= 0 for val in ps) and all(val >= 0 for val in ds), "Outside H")
    return x


def main():
    neg = "--negative" in sys.argv
    ctrl = "--control-failure" in sys.argv

    S = [
        tuple(Fraction(1 - 2 * int((i - j) % 5 in (0, 1))) for i in range(5))
        for j in range(5)
    ]
    E_coords = [((i + 2) % 5, (i + 3) % 5, (i + 4) % 5) for i in range(5)]
    D_coords = [((i + 3) % 5, (i + 4) % 5, (i + 1) % 5) for i in range(5)]

    rows = [
        (2, 0, 0, 0, 0),
        (0, 2, 0, 0, 0),
        (0, 0, 8, 0, 0),
        (0, 0, 0, 8, 0),
        (1, 0, 1, 1, 0),
        (1, 0, 1, 1, 1),
    ]
    B = [local_to_x(*r, Fraction(1, 8)) for r in rows] + S[1:]

    # Verify B subset H and meets all 10 edges of S
    for pt in B:
        ps = [pt[(i + 2) % 5] + pt[(i + 4) % 5] for i in range(5)]
        ds = [1 - sum(pt) + ps[i] for i in range(5)]
        require(all(val >= 0 for val in ps + ds), "Vertex outside H")
    # 4 axis points meet edges v0v1, v0v2, v0v3, v0v4; S[1:] meets the other 6 edges directly

    Es = [vol3_exact([tuple(p[i] for i in c) for p in B]) for c in E_coords]
    Ds = [vol3_exact([tuple(p[i] for i in c) for p in B]) for c in D_coords]
    Ts = [Es[i] * Ds[(i + 2) % 5] / (Ds[i] * Ds[(i - 1) % 5]) for i in range(5)]
    W = sum(Ds[(i + 2) % 5] * (Ds[(i + 1) % 5] + Ds[(i + 3) % 5] - Es[i]) for i in range(5))

    # Scale deficits by 3072 = 6 * 8^3
    # Aligned mapping: E0..E4 -> e2,e3,e4,e0,e1; D0..D4 -> 0,f4,f0,f1,0
    e2, e3, e4, e0, e1 = [int(3072 * (Fraction(8, 3) - e)) for e in Es]
    d0_def, f4, f0, f1, d4_def = [int(3072 * (Fraction(4, 3) - d)) for d in Ds]

    require((e0, e1, e2, e3, e4) == (96, 92, 116, 32, 32), f"E defs mismatch: {(e0,e1,e2,e3,e4)}")
    require((d0_def, f4, f0, f1, d4_def) == (0, 96, 32, 24, 0), f"D defs mismatch: {(d0_def,f4,f0,f1,d4_def)}")

    loss = f1 + f4 - e2
    require(loss == 4, f"loss != 4: {loss}")
    require(Es[0] - Ds[1] - Ds[3] == Fraction(1, 768), "E0 - D1 - D3 != 1/768")

    # Both symmetric pairs fail simultaneously
    pair04_min = min(e0 - f4, e4 - f1)
    pair13_min = min(e1 - f0, e3 - f0)
    if neg:
        require(max(pair04_min, pair13_min) >= loss, "Negative gate: pair dominance should fail")
    require(pair04_min == 0 and pair13_min == 0, "Expected both pairs to have a zero entry")

    # Total surplus still strongly positive, W > 0, min(T) < 2
    tot_surplus = (e0 - f4) + (e1 - f0) + (e3 - f0) + (e4 - f1)
    require(tot_surplus == 68 and tot_surplus == 17 * loss, "Total surplus mismatch")
    require(W == Fraction(167, 6144), f"W mismatch: {W}")
    min_T = min(Ts)
    if ctrl:
        min_T = Fraction(2)
    require(min_T == Fraction(253125, 130304) and min_T < 2, f"min(T) mismatch: {min_T}")

    print("VERIFY_04_ASYM_AXIS_BARRIER_PASS")
    print("AXES=(1/4,1/4,1,1) LOSS=4 PAIR04=(0,8) PAIR13=(60,0) TOT=68 W=167/6144 MIN_T=253125/130304")


if __name__ == "__main__":
    main()
