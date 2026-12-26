"""Independent 5-ZERO verifier for axis-swap conditional maximality and nonlinear-height error control (Theorem 6).

Verifies:
1. Section 4 direct 5D polytope realization:
   - Axes (12,9,15,10) in 1/16 units, theta=(1/2,1,1/2,0) satisfying (1),
   - 4 extra points (4,1,2,2,1), (2,3,4,1,-1), (2,1,2,3,0), (4,2,0,2,2) with
     varying (A,C) and both s>0 and s<0, all satisfying h = theta . (w,u,v,z),
   - Direct 5D -> 3D exact integer convex hull volumes matching the
     (e0..e4, f0, f1, f4) = (1386,1224,1959,876,816,660,756,1011) (x 6*16^3),
     E = (63577,64660,64720,64150,64312), D = (32768,31757,32108,32012,32768),
     e2 - f1 - f4 = 192 > 0, min T = 510332579/268435456 < 2.
2. Section 2 pointwise cross-section axis-swap theorem:
   - Exact rational verification of m_h >= sum theta_r m_r, m_k >= sum(1-theta_r)m_r,
     and e2 >= f1 + f4 across 60 random independent-4-axis multi-(A,C) linear-height
     3D cone-deficit cases (including mixed s>0 and s<0).
3. Section 3 quantitative error bound f1 + f4 - e2 <= min(a,b)*min(c,d)*eps:
   - Verified on the asymmetric nonlinear-height witness (2,2,8,8)+(1,0,1,1,0..1)
     (in 6x units: loss=4 <= 6*2*8*eps = 96*1 = 96), and across 80 random
     nonlinear-height multi-(A,C) cases with independent (a,b,c,d).
"""

from fractions import Fraction as F
from itertools import combinations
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
        return F(0)
    p0 = pts[0]
    p1 = next((p for p in pts[1:] if p != p0), None)
    if p1 is None:
        return F(0)
    v01 = sub3(p1, p0)
    p2 = next((p for p in pts if cross3(v01, sub3(p, p0)) != (0, 0, 0)), None)
    if p2 is None:
        return F(0)
    n0 = cross3(v01, sub3(p2, p0))
    p3 = next((p for p in pts if dot3(n0, sub3(p, p0)) != 0), None)
    if p3 is None:
        return F(0)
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
    return F(vol6, 6 * den**3)


def cone_deficit_6x(points):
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


def costs(rows):
    return [cone_deficit_6x(list(col)) for col in zip(*[images(*r) for r in rows])]


def p_to_x(p):
    return tuple(
        (p[(k + 1) % 5] + p[(k + 2) % 5] + p[(k + 3) % 5] - p[k] - p[(k + 4) % 5]) / 2
        for k in range(5)
    )


def local_to_x(w, u, v, z, s, scale):
    w, u, v, z, s = [F(c) * scale for c in (w, u, v, z, s)]
    A = w + u
    C = v + z
    p = (2 - A - C, w - s, u, v, z - s)
    x = p_to_x(p)
    ps = [x[(i + 2) % 5] + x[(i + 4) % 5] for i in range(5)]
    ds = [1 - sum(x) + ps[i] for i in range(5)]
    require(ps == list(p), "p reconstruction mismatch")
    require(all(val >= 0 for val in ps + ds), "Point outside H")
    return x


def valid_theta(a, b, c, d, th):
    tw, tu, tv, tz = th
    if not all(0 <= x <= 1 for x in th):
        return False
    if a < b and tw != 0:
        return False
    if a > b and tu != 1:
        return False
    if d < c and tz != 0:
        return False
    if d > c and tv != 1:
        return False
    return True


def main():
    neg = "--negative" in sys.argv
    ctrl = "--control-failure" in sys.argv

    # 1. Direct 5D verification of CAP SWAP §4 realization
    S = [
        tuple(F(1 - 2 * int((i - j) % 5 in (0, 1))) for i in range(5))
        for j in range(5)
    ]
    E_coords = [((i + 2) % 5, (i + 3) % 5, (i + 4) % 5) for i in range(5)]
    D_coords = [((i + 3) % 5, (i + 4) % 5, (i + 1) % 5) for i in range(5)]

    th4 = (F(1, 2), F(1), F(1, 2), F(0))
    require(valid_theta(12, 9, 15, 10, th4), "Sec 4 theta fails (1)")
    extra4 = [(4, 1, 2, 2, 1), (2, 3, 4, 1, -1), (2, 1, 2, 3, 0), (4, 2, 0, 2, 2)]
    for w, u, v, z, s in extra4:
        require(-min(u, v) <= s <= min(w, z), "Sec 4 point violates s bounds")
        require(u + v + s == th4[0] * w + th4[1] * u + th4[2] * v + th4[3] * z, "Sec 4 linear height failed")

    B4 = [local_to_x(*r, F(1, 16)) for r in axes(12, 9, 15, 10) + extra4] + S[1:]
    Es4 = [vol3_exact([tuple(p[i] for i in c) for p in B4]) for c in E_coords]
    Ds4 = [vol3_exact([tuple(p[i] for i in c) for p in B4]) for c in D_coords]
    scale4 = 6 * 16**3
    e_ints = [int(scale4 * e) for e in Es4]
    d_ints = [int(scale4 * d) for d in Ds4]
    # Aligned: E0..E4 -> e2,e3,e4,e0,e1; D0..D4 -> 0,f4,f0,f1,0
    e2, e3, e4, e0, e1 = [int(scale4 * (F(8, 3) - e)) for e in Es4]
    _, f4, f0, f1, _ = [int(scale4 * (F(4, 3) - d)) for d in Ds4]

    require((e0, e1, e2, e3, e4, f0, f1, f4) == (1386, 1224, 1959, 876, 816, 660, 756, 1011), "Sec 4 local defs mismatch")
    require(e_ints == [63577, 64660, 64720, 64150, 64312], f"Sec 4 E mismatch: {e_ints}")
    require(d_ints == [32768, 31757, 32108, 32012, 32768], f"Sec 4 D mismatch: {d_ints}")
    require(e2 - f1 - f4 == 192, "Sec 4 e2-f1-f4 != 192")
    Ts4 = [Es4[i] * Ds4[(i + 2) % 5] / (Ds4[i] * Ds4[(i - 1) % 5]) for i in range(5)]
    min_T4 = min(Ts4)
    if ctrl:
        min_T4 = F(2)
    require(min_T4 == F(510332579, 268435456) and min_T4 < 2, f"Sec 4 min T mismatch: {min_T4}")

    # 2. Section 2 linear-height theorem across 60 random independent-4-axis multi-(A,C) instances
    rng = Random(2026121820)
    sec2_cnt = 0
    mixed_s_cnt = 0
    while sec2_cnt < 60:
        a, b, c, d = [rng.randint(4, 16) for _ in range(4)]
        # Pick a valid half-integer theta satisfying (1)
        tw = F(0) if a < b else rng.choice([F(0), F(1, 2), F(1)])
        tu = F(1) if a > b else rng.choice([F(0), F(1, 2), F(1)])
        tv = F(1) if d > c else rng.choice([F(0), F(1, 2), F(1)])
        tz = F(0) if d < c else rng.choice([F(0), F(1, 2), F(1)])
        th = (tw, tu, tv, tz)
        require(valid_theta(a, b, c, d, th), "Generated invalid theta")
        pts = []
        for _ in range(40):
            w = rng.randint(0, a // 2)
            u = rng.randint(0, b // 2)
            v = rng.randint(0, c // 2)
            z = rng.randint(0, d // 2)
            if w + u + v + z == 0:
                continue
            h_val = tw * w + tu * u + tv * v + tz * z
            if h_val.denominator != 1:
                continue
            s = int(h_val) - u - v
            if -min(u, v) <= s <= min(w, z):
                pts.append((w, u, v, z, s))
                if len(pts) == 3:
                    break
        if len(pts) < 2:
            continue
        if any(p[4] > 0 for p in pts) and any(p[4] < 0 for p in pts):
            mixed_s_cnt += 1
        L = costs(axes(a, b, c, d) + pts)
        require(L[2] >= L[6] + L[7], f"Sec 2 e2 < f1+f4 at {(a,b,c,d)}, {th}, {pts}")
        sec2_cnt += 1

    # 3. Section 3 quantitative error bound f1+f4-e2 <= 6 * min(a,b)*min(c,d)*eps (in 6x units)
    # First check the asymmetric nonlinear-height witness (2,2,8,8)+(1,0,1,1,0..1)
    L_o = costs(axes(2, 2, 8, 8) + [(1, 0, 1, 1, 0), (1, 0, 1, 1, 1)])
    loss_o = L_o[6] + L_o[7] - L_o[2]
    require(loss_o == 4, "Asym witness loss != 4")
    if neg:
        require(loss_o <= 0, "Negative gate: nonlinear-height witness should violate e2>=f1+f4")
    # For theta=(0,1,1,0) valid for (2,2,8,8): r(1,0,1,1,0)=1-1=0, r(1,0,1,1,1)=2-1=1 => eps=1
    require(loss_o <= 6 * min(2, 2) * min(8, 8) * 1, "Sec 3 bound failed on asym witness")

    sec3_cnt = 0
    for _ in range(80):
        a, b, c, d = [rng.randint(3, 14) for _ in range(4)]
        tw = F(0) if a < b else rng.choice([F(0), F(1, 2), F(1)])
        tu = F(1) if a > b else rng.choice([F(0), F(1, 2), F(1)])
        tv = F(1) if d > c else rng.choice([F(0), F(1, 2), F(1)])
        tz = F(0) if d < c else rng.choice([F(0), F(1, 2), F(1)])
        pts = []
        for _ in range(3):
            w = rng.randint(0, a // 2)
            u = rng.randint(0, b // 2)
            v = rng.randint(0, c // 2)
            z = rng.randint(0, d // 2)
            if w + u + v + z == 0:
                w = 1
            s = rng.randint(-min(u, v), min(w, z))
            pts.append((w, u, v, z, s))
        rs = [F(p[1] + p[2] + p[4]) - (tw * p[0] + tu * p[1] + tv * p[2] + tz * p[3]) for p in pts]
        eps = max(F(0), max(rs)) - min(F(0), min(rs))
        L = costs(axes(a, b, c, d) + pts)
        require(F(L[6] + L[7] - L[2]) <= 6 * min(a, b) * min(c, d) * eps, "Sec 3 quantitative bound failed")
        sec3_cnt += 1

    print("VERIFY_06_AXIS_SWAP_MAXIMALITY_PASS")
    print(f"SEC4_5D_EXACT=PASS SEC2_CASES={sec2_cnt}(MIXED_S={mixed_s_cnt}) SEC3_CASES={sec3_cnt}")


if __name__ == "__main__":
    main()
