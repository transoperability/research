"""Exact pure-Python verifier for universal MPB tiling numbers and phase laws.

Standard library only, 0 float, 0 assert (safe under python3 -I -B -O).
"""

import sys


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def poly_div_exact_monic(a, b):
    r = list(a)
    db = len(b) - 1
    q = [0] * max(1, len(r) - db)
    for i in range(len(r) - 1, db - 1, -1):
        c = r[i]
        if c != 0:
            q[i - db] = c
            for j in range(db + 1):
                r[i - db + j] -= c * b[j]
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return q, r


def cyclotomic_poly(n):
    phis = {}
    for d in range(1, n + 1):
        if n % d == 0:
            p = [-1] + [0] * (d - 1) + [1]
            for k in range(1, d):
                if d % k == 0:
                    p, rem = poly_div_exact_monic(p, phis[k])
                    if rem != [0]:
                        fail("cyclotomic division remainder nonzero")
            phis[d] = p
    return phis[n]


def check_lemma1_no_3_proper_products():
    grids_checked = 0
    for nx in (2, 3, 4):
        for ny in (2, 3, 4):
            full = (1 << (nx * ny)) - 1
            rects = set()
            for pm in range(1, (1 << nx) - 1):
                for qm in range(1, (1 << ny) - 1):
                    bits = 0
                    for i in range(nx):
                        if (pm >> i) & 1:
                            for j in range(ny):
                                if (qm >> j) & 1:
                                    bits |= 1 << (i * ny + j)
                    rects.add(bits)
            rlist = sorted(rects)
            for i in range(len(rlist)):
                b1 = rlist[i]
                for j in range(i, len(rlist)):
                    b2 = rlist[j]
                    if (b1 & b2) != 0:
                        continue
                    b3 = full ^ b1 ^ b2
                    if b3 in rects:
                        fail(f"unexpected 3-product partition at {nx}x{ny}")
            grids_checked += 1
    return grids_checked


def check_2pq_4part_tilings():
    cases = [(3, 5), (3, 7), (5, 7)]
    passed = 0
    for p, q in cases:
        n = 2 * p * q
        phi_n = cyclotomic_poly(n)
        phi_2p = cyclotomic_poly(2 * p)
        deg_2p = len(phi_2p) - 1
        rem_2p = []
        for m in range(2 * p):
            _, r = poly_div_exact_monic([0] * m + [1], phi_2p)
            rem_2p.append(tuple(r + [0] * (deg_2p - len(r))))
        crt_n = {(m % 2, m % p, m % q): m for m in range(n)}
        crt_2p = {(m % 2, m % p): m for m in range(2 * p)}
        P = [(0,), tuple(range(1, p))]
        Q = [(0,), tuple(range(1, q))]
        all_pts = []
        for e1 in (0, 1):
            for e2 in (0, 1):
                pts = []
                for x in P[e1]:
                    for y in Q[e2]:
                        pts.append(crt_n[(0, x, y)])
                for x in P[1 - e1]:
                    for y in Q[1 - e2]:
                        pts.append(crt_n[(1, x, y)])
                pts.sort()
                all_pts.extend(pts)
                # Balance mod Phi_n
                poly = [0] * n
                for z in pts:
                    poly[z] = 1
                _, r = poly_div_exact_monic(poly, phi_n)
                if r != [0]:
                    fail(f"2pq balance failed at n={n}")
                # Nonperiodic
                pset = set(pts)
                for t in range(1, n):
                    if {(z + t) % n for z in pts} == pset:
                        fail(f"2pq periodic at n={n}, shift={t}")
                # Exact point-level minimality by slicing over q in Z_q into Z_{2p}
                slices = [
                    [crt_2p[(0, x)] for x in P[e1]],
                    [crt_2p[(1, x)] for x in P[1 - e1]],
                ]
                zero = (0,) * deg_2p
                full = [0] * deg_2p
                for m in slices[0]:
                    rm = rem_2p[m]
                    for idx in range(deg_2p):
                        full[idx] += rm[idx]
                full_t = tuple(full)
                if full_t == zero:
                    fail(f"2pq zero slice sum at n={n}")
                counts = []
                for s in slices:
                    dp = {zero: 1}
                    for m in s:
                        rm = rem_2p[m]
                        ndp = dict(dp)
                        for k, v in dp.items():
                            nk = tuple(k[idx] + rm[idx] for idx in range(deg_2p))
                            nv = ndp.get(nk, 0) + v
                            ndp[nk] = 2 if nv > 2 else nv
                        dp = ndp
                    counts.append(dp)
                common = set(counts[0]).intersection(counts[1])
                if common != {zero, full_t} or any(
                    c[zero] != 1 or c[full_t] != 1 for c in counts
                ):
                    fail(f"2pq minimality failed at n={n}")
        if sorted(all_pts) != list(range(n)):
            fail(f"2pq partition failed at n={n}")
        passed += 1
    return passed


def build_z210_8part():
    crt210 = {(m % 2, m % 3, m % 5, m % 7): m for m in range(210)}
    crt30 = {(m % 2, m % 3, m % 5): m for m in range(30)}
    A1, B1 = (0,), (1,)
    A2, B2 = (0,), (1, 2)
    A3, B3 = (0,), (1, 2, 3, 4)
    Q = [(0,), (1,), (2, 3, 4, 5, 6)]
    evens = [(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)]
    odds = [(1, 1, 1), (0, 0, 1), (0, 1, 0), (1, 0, 0)]

    def cell_pts30(v):
        s1 = A1 if v[0] == 0 else B1
        s2 = A2 if v[1] == 0 else B2
        s3 = A3 if v[2] == 0 else B3
        return [crt30[(a, b, c)] for a in s1 for b in s2 for c in s3]

    def cell_pts210(v, qb):
        s1 = A1 if v[0] == 0 else B1
        s2 = A2 if v[1] == 0 else B2
        s3 = A3 if v[2] == 0 else B3
        return [crt210[(a, b, c, d)] for a in s1 for b in s2 for c in s3 for d in Q[qb]]

    parts = []
    for fam in (evens, odds):
        for j in range(4):
            tri = [fam[(j + b) % 4] for b in range(3)]
            pts = []
            for b in range(3):
                pts.extend(cell_pts210(tri[b], b))
            slices = [cell_pts30(tri[b]) for b in range(3)]
            parts.append((sorted(pts), slices))
    return parts


def is_minimal_z210_slices(slices, rem30):
    zero = (0,) * 8
    full = [0] * 8
    for m in slices[0]:
        rm = rem30[m]
        for idx in range(8):
            full[idx] += rm[idx]
    full_t = tuple(full)
    if full_t == zero:
        return False
    for s in slices[1:]:
        f = [0] * 8
        for m in s:
            rm = rem30[m]
            for idx in range(8):
                f[idx] += rm[idx]
        if tuple(f) != full_t:
            return False
    counts = []
    for s in slices:
        dp = {zero: 1}
        for m in s:
            rm = rem30[m]
            ndp = dict(dp)
            for k, v in dp.items():
                nk = tuple(k[idx] + rm[idx] for idx in range(8))
                nv = ndp.get(nk, 0) + v
                ndp[nk] = 2 if nv > 2 else nv
            dp = ndp
        counts.append(dp)
    common = set(counts[0]).intersection(counts[1], counts[2])
    return common == {zero, full_t} and all(
        c[zero] == 1 and c[full_t] == 1 for c in counts
    )


def check_z210_and_recursive_lift():
    phi210 = cyclotomic_poly(210)
    phi30 = cyclotomic_poly(30)
    rem30 = []
    for m in range(30):
        _, r = poly_div_exact_monic([0] * m + [1], phi30)
        rem30.append(tuple(r + [0] * (8 - len(r))))

    parts = build_z210_8part()
    all_pts = []
    ok_parts = 0
    for pts, slices in parts:
        all_pts.extend(pts)
        poly = [0] * 210
        for x in pts:
            poly[x] = 1
        _, r = poly_div_exact_monic(poly, phi210)
        if r != [0]:
            fail("Z_210 part not balanced")
        pset = set(pts)
        for t in range(1, 210):
            if {(x + t) % 210 for x in pts} == pset:
                fail("Z_210 part is periodic")
        if not is_minimal_z210_slices(slices, rem30):
            fail("Z_210 part not minimal")
        ok_parts += 1
    if sorted(all_pts) != list(range(210)):
        fail("Z_210 8-part does not partition Z_210")

    # Recursive complementary-lift cyclic ordering for m = 3, 5, 7, 9 (k = 4, 6, 8, 10 primes)
    e = [(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)]
    lift_ok = 0
    for step, m in enumerate((3, 5, 7, 9)):
        if step > 0:
            ne = []
            for v in e:
                o = tuple(1 - x for x in v)
                ne.append(v + (0, 0))
                ne.append(o + (1, 0))
                ne.append(v + (1, 1))
                ne.append(o + (0, 1))
            e = ne
        N = len(e)
        if N != (1 << (m - 1)) or len(set(e)) != N:
            fail(f"recursive ordering count mismatch at m={m}")
        if any(sum(v) % 2 != 0 for v in e):
            fail(f"odd vertex in even ordering at m={m}")
        for j in range(N):
            v0, v1, v2 = e[j], e[(j + 1) % N], e[(j + 2) % N]
            for r in range(m):
                if (v0[r] & v1[r] & v2[r]) != 0:
                    fail(f"AND != 0 at m={m}, j={j}, r={r}")
                if (v0[r] | v1[r] | v2[r]) != 1:
                    fail(f"OR != 1 at m={m}, j={j}, r={r}")
        lift_ok += 1
    return ok_parts, lift_ok, parts, phi210, rem30


def check_universal_w3_phase_24_triples():
    rho = {
        m: (((m >> 0) & 1) - ((m >> 2) & 1), ((m >> 1) & 1) - ((m >> 2) & 1))
        for m in range(7)
    }
    inv_rho = {v: k for k, v in rho.items()}
    rvals = list(rho.values())

    mats = set()
    for u1 in rvals:
        for u2 in rvals:
            for v0 in rvals:
                for v1 in rvals:
                    for v2 in rvals:
                        us = [(0, 0), u1, u2]
                        vs = [v0, v1, v2]
                        ok = True
                        M = [[0] * 3 for _ in range(3)]
                        for i in range(3):
                            for j in range(3):
                                s = (us[i][0] + vs[j][0], us[i][1] + vs[j][1])
                                if s not in inv_rho:
                                    ok = False
                                    break
                                M[i][j] = inv_rho[s]
                            if not ok:
                                break
                        if not ok:
                            continue
                        if len({tuple(r) for r in M}) < 2:
                            continue
                        if len({tuple(M[i][j] for i in range(3)) for j in range(3)}) < 2:
                            continue
                        if any((M[i][0] & M[i][1] & M[i][2]) != 0 for i in range(3)):
                            continue
                        if any((M[0][j] & M[1][j] & M[2][j]) != 0 for j in range(3)):
                            continue
                        mats.add(tuple(tuple(r) for r in M))

    mats = sorted(mats)
    if len(mats) != 180:
        fail(f"expected 180 filtered matrices, got {len(mats)}")
    mset = set(mats)
    triples = []
    for i, A in enumerate(mats):
        for j in range(i + 1, len(mats)):
            B = mats[j]
            if any(A[r][c] & B[r][c] for r in range(3) for c in range(3)):
                continue
            C = tuple(
                tuple(7 ^ A[r][c] ^ B[r][c] for c in range(3)) for r in range(3)
            )
            if C > B and C in mset:
                triples.append((A, B, C))
    if len(triples) != 24:
        fail(f"expected 24 tiling triples, got {len(triples)}")

    def mul_w(v):
        return (-v[1], v[0] - v[1])

    def mul_w2(v):
        return mul_w(mul_w(v))

    def sub_v(a, b):
        return (a[0] - b[0], a[1] - b[1])

    def get_uv(M):
        r00 = rho[M[0][0]]
        u = [sub_v(rho[M[i][0]], r00) for i in range(3)]
        v = [sub_v(rho[M[0][j]], r00) for j in range(3)]
        return u, v

    ok_phase = 0
    for A, B, C in triples:
        uA, vA = get_uv(A)
        uB, vB = get_uv(B)
        uC, vC = get_uv(C)
        ok_u = any(
            [fB(x) for x in uA] == uB and [fC(x) for x in uA] == uC
            for fB, fC in ((mul_w, mul_w2), (mul_w2, mul_w))
        )
        ok_v = any(
            [fB(x) for x in vA] == vB and [fC(x) for x in vA] == vC
            for fB, fC in ((mul_w, mul_w2), (mul_w2, mul_w))
        )
        if not (ok_u and ok_v):
            fail("triple violated universal w3 offset phase law")
        ok_phase += 1
    return len(mats), ok_phase


def check_negative_controls(parts, phi210, rem30):
    neg_pass = 0

    # negative_control 1: Deleting 1 point from E_0 breaks Phi_210 balance
    pts0 = parts[0][0][1:]
    poly = [0] * 210
    for x in pts0:
        poly[x] = 1
    _, r = poly_div_exact_monic(poly, phi210)
    if r != [0]:
        neg_pass += 1
    else:
        fail("negative_control 1 failed: deleted point stayed balanced")

    # negative_control 2: Union of E_0 and E_1 is balanced but fails exact point-level minimality
    merged_slices = [
        sorted(set(parts[0][1][b] + parts[1][1][b])) for b in range(3)
    ]
    if not is_minimal_z210_slices(merged_slices, rem30):
        neg_pass += 1
    else:
        fail("negative_control 2 failed: merged E_0 u E_1 passed minimality")

    # negative_control 3: Dropping properness in Lemma 1 allows a 3-product partition of 3x3
    # R1 = {0} x {0,1,2} (full row), R2 = {1,2} x {0}, R3 = {1,2} x {1,2}
    r1 = {(0, j) for j in range(3)}
    r2 = {(i, 0) for i in (1, 2)}
    r3 = {(i, j) for i in (1, 2) for j in (1, 2)}
    full33 = {(i, j) for i in range(3) for j in range(3)}
    if (
        len(r1) + len(r2) + len(r3) == 9
        and (r1 | r2 | r3) == full33
        and not (r1 & r2)
        and not (r1 & r3)
        and not (r2 & r3)
    ):
        neg_pass += 1
    else:
        fail("negative_control 3 failed")

    return neg_pass


def main():
    grids = check_lemma1_no_3_proper_products()
    t2pq = check_2pq_4part_tilings()
    z210_ok, lift_ok, parts, phi210, rem30 = check_z210_and_recursive_lift()
    mats_n, phase_ok = check_universal_w3_phase_24_triples()
    neg = check_negative_controls(parts, phi210, rem30)
    print(
        "MUSICA_TMPB_PASS "
        f"lemma1_grids={grids}/9 "
        f"t2pq_exact={t2pq}/3 "
        f"z210_8part_min={z210_ok}/8 "
        f"lift_even_k4to10={lift_ok}/4 "
        f"mats={mats_n} "
        f"w3_phase={phase_ok}/24 "
        f"negative_control={neg}/3"
    )


if __name__ == "__main__":
    main()
