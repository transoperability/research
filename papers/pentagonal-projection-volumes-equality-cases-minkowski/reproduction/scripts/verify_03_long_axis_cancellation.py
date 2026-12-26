"""Independent 5-ZERO verifier for long-axis weighted cancellation and the product-divergence barrier (Theorem 3).

Verifies:
1. Section 2 accounting table: exact mapping of local (e0..e4, f0, f1, f4) into
   36W = sum d_{i+2}(d_{i+1} + d_{i+3} - q_i) = sum d_i d_{i-1}(2 - T_i),
   confirming each f appears in exactly 2 rows and each e in exactly 1 row.
2. Section 3 global weight bounds for small sources (L in [1, 2), r = 2 - L):
   - Every compensating pair (c+/-1) or (c+/-2) for c != 2 intersects {0, 2, 4}.
   - Exact rational grid verification (101 points L in [1, 2]) of:
     V = 8 - L^3 - 2r^3 >= 35/8 (hence 2V > 8) on [1, 3/2];
     V > 6r^3 and V + U^2/8 > 8 on [3/2, 2), where U = 8 - 3r^3.
3. Section 4 large source bound (L in [1, 2], t in [0, 1)):
   - Exact concavity check d^2 M / dL^2 = -6Lt - 12(2-L) < 0.
   - Exact endpoint identities:
     L=1: (6-t)(2-t) - 8(1-t) = 4 + t^2 > 0
     L=2: (8-8t)(2-t) - 8(1-t) = 8(1-t)^2 > 0
   - Dense rational grid check over 101 x 101 (L, t) pairs.
4. Direct 5D exact-volume polytope verification for L = lambda_0 = 3/2 > 1 and
   lambda_1 = lambda_2 = lambda_3 = lambda_4 = 1/2 (boundary lambda_0 + lambda_k = 2)
   with active s-segments at ALL 5 sources simultaneously, confirming exact 5-source
   separation, d0,d4 >= U, all d_j >= V, d1,d3 >= M, W > 0, and min T_i < 2.
5. Product-divergence barrier check: D0 = m^2/2 ratio check for epsilon in 1..50.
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


def local_to_x(w, u, v, z, s, lam, shift=0):
    w, u, v, z, s = [Fraction(c) * lam for c in (w, u, v, z, s)]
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


def main():
    neg = "--negative" in sys.argv
    ctrl = "--control-failure" in sys.argv

    # 1. Section 2 accounting table check
    # Active D indices at source 0: D1 (f4), D2 (f0), D3 (f1)
    # Row j corresponds to local e_j, global E_i with i = (j+3)%5, weight d_j = d_{(i+2)%5}
    table = [
        (0, 3, (1,)),     # d0 * (e0 - f4)
        (1, 4, (2,)),     # d1 * (e1 - f0)
        (2, 0, (1, 3)),   # d2 * (e2 - f4 - f1)
        (3, 1, (2,)),     # d3 * (e3 - f0)
        (4, 2, (3,)),     # d4 * (e4 - f1)
    ]
    d_counts = {1: 0, 2: 0, 3: 0}
    for j, i, active_ds in table:
        require((i + 2) % 5 == j, "Weight index mismatch")
        expected = {(i + 1) % 5, (i + 3) % 5} & {1, 2, 3}
        require(set(active_ds) == expected, f"Row {j} D-set mismatch")
        for idx in active_ds:
            d_counts[idx] += 1
    require(all(cnt == 2 for cnt in d_counts.values()), "Each f must appear exactly twice")

    # 2. Section 3 global weights for small sources
    for c in (0, 1, 3, 4):
        for pair in [((c - 1) % 5, (c + 1) % 5), ((c - 2) % 5, (c + 2) % 5)]:
            require(bool(set(pair) & {0, 2, 4}), f"Pair {pair} misses {{0,2,4}}")

    for num in range(100, 201):
        L = Fraction(num, 100)
        r = 2 - L
        U = 8 - 3 * r**3
        V = 8 - L**3 - 2 * r**3
        if L <= Fraction(3, 2):
            require(V >= Fraction(35, 8) and 2 * V > 8, f"V bound failed at L={L}")
        elif L < 2:
            require(V > 6 * r**3, f"V > 6r^3 failed at L={L}")
        if L < 2:
            lhs = V + U**2 / 8
            if ctrl and num == 199:
                lhs -= Fraction(1, 2)
            require(lhs > 8, f"V + U^2/8 > 8 failed at L={L}")

    # 3. Section 4 large source bound (concavity + endpoint identities + grid)
    for t_num in range(0, 100):
        t = Fraction(t_num, 100)
        # Endpoint L=1
        diff1 = (6 - t) * (2 - t) - 8 * (1 - t)
        require(diff1 == 4 + t**2 and diff1 > 0, "L=1 endpoint mismatch")
        # Endpoint L=2
        diff2 = (8 - 8 * t) * (2 - t) - 8 * (1 - t)
        require(diff2 == 8 * (1 - t) ** 2 and diff2 > 0, "L=2 endpoint mismatch")
        for l_num in range(100, 201):
            L = Fraction(l_num, 100)
            r = 2 - L
            # Concavity check: d^2 M / dL^2 = -6Lt - 12r < 0 for t > 0 or r > 0
            if t > 0 or r > 0:
                require(-6 * L * t - 12 * r < 0, "Concavity failed")
            M = 8 - L**3 * t - 2 * r**3
            gap = M * (2 - t) - 8 * (1 - t)
            if neg and l_num == 150 and t_num == 50:
                gap = Fraction(-1)
            require(gap > 0, f"Section 4 gap <= 0 at L={L}, t={t}")

    # 4. Direct 5D exact-volume polytope check with L = lambda_0 = 3/2 > 1 and lambda_1..4 = 1/2
    # Source 0 has lambda_0 = 3/2 and active segment P=(0,1/4,1/4,0,-1/4), Q=(0,1/4,1/4,0,0) (t=1/2, l=1/4, b=0)
    # Sources 1..4 have lambda_k = 1/2 and the same normalized segment P, Q!
    unit_axes = [(1, 0, 0, 0, 0), (0, 1, 0, 0, 0), (0, 0, 1, 0, 0), (0, 0, 0, 1, 0)]
    P_unit = (Fraction(0), Fraction(1, 4), Fraction(1, 4), Fraction(0), Fraction(-1, 4))
    Q_unit = (Fraction(0), Fraction(1, 4), Fraction(1, 4), Fraction(0), Fraction(0))

    lams = [Fraction(3, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)]
    B_asym = []
    for sh in range(5):
        lam = lams[sh]
        for pt in unit_axes + [P_unit, Q_unit]:
            B_asym.append(local_to_x(*pt, lam, shift=sh))

    E_coords = [((i + 2) % 5, (i + 3) % 5, (i + 4) % 5) for i in range(5)]
    D_coords = [((i + 3) % 5, (i + 4) % 5, (i + 1) % 5) for i in range(5)]
    Es = [vol3_exact([tuple(p[i] for i in c) for p in B_asym]) for c in E_coords]
    Ds = [vol3_exact([tuple(p[i] for i in c) for p in B_asym]) for c in D_coords]
    ds = [6 * d for d in Ds]
    qs = [6 * e for e in Es]
    Ts = [Es[i] * Ds[(i + 2) % 5] / (Ds[i] * Ds[(i - 1) % 5]) for i in range(5)]
    W36 = sum(ds[(i + 2) % 5] * (ds[(i + 1) % 5] + ds[(i + 3) % 5] - qs[i]) for i in range(5))
    W36_alt = sum(ds[i] * ds[(i - 1) % 5] * (2 - Ts[i]) for i in range(5))
    require(W36 == W36_alt, "36W identity failed on 5D asymmetric-lambda body")

    # Verify exact additivity of all 5 source deficits (zero overlap even at lambda_0=3/2, lambda_k=1/2!)
    # Normalized 6/lam^3 deficits for P_unit, Q_unit: e = (3/4, 11/16, 7/8, 11/16, 3/4), f = (1/2, 1/2, 1/2)
    # Wait: in 384 units for lam=1, (48,44,56,44,48)/64 = (3/4, 11/16, 7/8, 11/16, 3/4), f = 32/64 = 1/2.
    e_norm = [Fraction(3, 4), Fraction(11, 16), Fraction(7, 8), Fraction(11, 16), Fraction(3, 4)]
    f_norm = Fraction(1, 2)
    exp_qs = [Fraction(16) for _ in range(5)]
    exp_ds = [Fraction(8) for _ in range(5)]
    for sh in range(5):
        c3 = lams[sh] ** 3
        for j in range(5):
            # local e_j maps to global E_{(j+3+sh)%5}
            exp_qs[(j + 3 + sh) % 5] -= c3 * e_norm[j]
        for d_off in (1, 2, 3):
            exp_ds[(d_off + sh) % 5] -= c3 * f_norm
    require(qs == exp_qs and ds == exp_ds, f"5-source additivity mismatch: {ds} vs {exp_ds}")

    # Verify global weight bounds U, V, M
    L0 = Fraction(3, 2)
    r0 = Fraction(1, 2)
    U0 = 8 - 3 * r0**3
    V0 = 8 - L0**3 - 2 * r0**3
    M0 = 8 - L0**3 * Fraction(1, 2) - 2 * r0**3
    require(ds[0] >= U0 and ds[4] >= U0, "d0,d4 >= U failed")
    require(all(d >= V0 for d in ds), "d_j >= V failed")
    require(ds[1] >= M0 and ds[3] >= M0, "d1,d3 >= M failed")
    require(W36 > 0 and min(Ts) < 2, f"W36={W36}, min(T)={min(Ts)}")

    # 5. Product-divergence barrier check (D0 = m^2/2)
    for eps in range(1, 51):
        m = max(eps, 1)
        d_vec = [3 * m * m, eps, 3 * eps, 3 * eps, eps]
        e_vec = [eps * m, eps * m, 3 * m, 3, 3 * m]
        require(all(e_vec[i] * d_vec[(i + 2) % 5] == d_vec[i] * d_vec[i - 1] for i in range(5)), "Sec 5 ratio failed")

    print("VERIFY_03_LONG_AXIS_CANCELLATION_PASS")
    print(f"5D_ASYM_LAM=(3/2,1/2^4) ADDITIVE=EXACT W36={W36} MIN_T={min(Ts)}<2")


if __name__ == "__main__":
    main()
