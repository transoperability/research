#!/usr/bin/env python3
"""Exact rational verifier for:
Exact Finiteness Threshold at Positive Block Size Seven:
Complete Classification of Three-Block Open Realizability and Universal Prime Finiteness.

Pure exact rational verification: zero floats, zero float() calls, zero asserts,
stdlib allow-list (fractions, sys) only.
"""

from fractions import Fraction
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(2)


def gcd_int(a, b):
    while b:
        a, b = b, a % b
    return a


def mod_inv(a, p):
    a = a % p
    for x in range(1, p):
        if (a * x) % p == 1:
            return x
    fail(f"No modular inverse for {a} mod {p}")


def orbit_neg_col(p2, p3, r2, r3):
    return (
        Fraction(2 * r2 * (p2 - r2), p2 * (p2 - 1)),
        Fraction(2 * r3 * (p3 - r3), p3 * (p3 - 1)),
        Fraction(r2 * (p3 - r3) + (p2 - r2) * r3, p2 * p3),
    )


def orbit_all6(p1, p2, p3, r1, r2, r3):
    return (
        Fraction(2 * r1 * (p1 - r1), p1 * (p1 - 1)),
        Fraction(2 * r2 * (p2 - r2), p2 * (p2 - 1)),
        Fraction(2 * r3 * (p3 - r3), p3 * (p3 - 1)),
        Fraction(r1 * (p2 - r2) + (p1 - r1) * r2, p1 * p2),
        Fraction(r1 * (p3 - r3) + (p1 - r1) * r3, p1 * p3),
        Fraction(r2 * (p3 - r3) + (p2 - r2) * r3, p2 * p3),
    )


def det3(cols):
    (a, d, g), (b, e, h), (c, f, i) = cols
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def rank_cols(cols):
    basis = []
    for vec in cols:
        w = [vec[0], vec[1], vec[2]]
        for b, piv in basis:
            if w[piv] != 0:
                factor = w[piv] / b[piv]
                w = [w[i] - factor * b[i] for i in range(3)]
        piv = -1
        for i in range(3):
            if w[i] != 0:
                piv = i
                break
        if piv >= 0:
            basis.append((w, piv))
            if len(basis) == 3:
                return 3
    return len(basis)


def balanced_orbits(p1, p2, p3, u, v):
    L = v * p2 + u * p3
    orbs = set()
    for r1 in range(1, p1 // 2 + 1):
        if (r1 * L) % p1 != 0:
            continue
        rhs = (r1 * L) // p1
        for r3 in range(0, p3 + 1):
            rem = rhs - u * r3
            if rem >= 0 and rem % v == 0:
                r2 = rem // v
                if 0 <= r2 <= p2 and (r1, r2, r3) != (0, 0, 0) and (r1, r2, r3) != (p1, p2, p3):
                    comp = (p1 - r1, p2 - r2, p3 - r3)
                    orbs.add(min((r1, r2, r3), comp))
    return sorted(orbs)


def all_candidate_ratios(p1, p2, p3):
    ratios = set()
    for r1 in range(1, p1 // 2 + 1):
        for r2 in range(0, p2 + 1):
            a = p1 * r2 - r1 * p2
            if a == 0:
                continue
            for r3 in range(0, p3 + 1):
                b = p1 * r3 - r1 * p3
                if b == 0:
                    continue
                if (a > 0) != (b > 0):
                    u = -a if a < 0 else a
                    v = -b if b < 0 else b
                    g = gcd_int(u, v)
                    ratios.add((u // g, v // g))
    return sorted(ratios)


def find_positive_weight_triple(p1, p2, p3, u, v, tri):
    """Find an exact positive rational weight vector w=(w0,w1,w2) satisfying P < Pmax."""
    cols = [orbit_neg_col(p2, p3, r2, r3) for (_, r2, r3) in tri]
    Pmax = Fraction(p2 * p3, (p2 - 1) * (p3 - 1))
    c22 = cols[0][0] + cols[1][0] + cols[2][0]
    c33 = cols[0][1] + cols[1][1] + cols[2][1]
    c23 = cols[0][2] + cols[1][2] + cols[2][2]
    if c22 > 0 and c33 > 0 and c23 > 0 and (c22 * c33) < Pmax * (c23 * c23):
        return (Fraction(1), Fraction(1), Fraction(1))
    anchor = -1
    for i, (_, r2, r3) in enumerate(tri):
        if r2 * p3 != r3 * p2:
            anchor = i
            break
    if anchor < 0:
        fail(f"No non-proportional orbit in rank-3 triple {tri}")
    eps = Fraction(1, 4)
    for _ in range(30):
        w = [eps, eps, eps]
        w[anchor] = Fraction(1)
        c22 = w[0] * cols[0][0] + w[1] * cols[1][0] + w[2] * cols[2][0]
        c33 = w[0] * cols[0][1] + w[1] * cols[1][1] + w[2] * cols[2][1]
        c23 = w[0] * cols[0][2] + w[1] * cols[1][2] + w[2] * cols[2][2]
        if c22 > 0 and c33 > 0 and c23 > 0 and (c22 * c33) < Pmax * (c23 * c23):
            return (w[0], w[1], w[2])
        eps = eps / 2
    fail(f"Could not find positive weight for {tri}")


def linear_inversion_verify(p1, p2, p3, u, v, tri, w, perturb_negative=False):
    """Verify exact 6-orbit DCD = M(eta2, eta3) identity over Q."""
    if u <= 0 or v <= 0 or gcd_int(u, v) != 1:
        fail(f"Invalid slope ({u},{v})")
    L = v * p2 + u * p3
    seen = set()
    for (r1, r2, r3) in tri:
        if not (0 <= r1 <= p1 and 0 <= r2 <= p2 and 0 <= r3 <= p3):
            fail(f"Orbit out of range: {(r1, r2, r3)}")
        if p1 * (v * r2 + u * r3) != r1 * L:
            fail(f"Orbit {(r1, r2, r3)} not balanced for ({p1},{p2},{p3}) at ({u},{v})")
        comp = (p1 - r1, p2 - r2, p3 - r3)
        o = min((r1, r2, r3), comp)
        if o in seen:
            fail(f"Duplicate orbit {o}")
        seen.add(o)

    cols = [orbit_neg_col(p2, p3, r2, r3) for (_, r2, r3) in tri]
    if det3(cols) == 0:
        fail(f"Zero determinant on ({p1},{p2},{p3}) at ({u},{v})")

    cols6 = [orbit_all6(p1, p2, p3, r1, r2, r3) for (r1, r2, r3) in tri]
    c22 = w[0] * cols6[0][1] + w[1] * cols6[1][1] + w[2] * cols6[2][1]
    c33 = w[0] * cols6[0][2] + w[1] * cols6[1][2] + w[2] * cols6[2][2]
    c23 = w[0] * cols6[0][5] + w[1] * cols6[1][5] + w[2] * cols6[2][5]

    Pmax = Fraction(p2 * p3, (p2 - 1) * (p3 - 1))
    P = (c22 * c33) / (c23 * c23)
    if not (P < Pmax):
        fail(f"Product bound failed: P={P}, Pmax={Pmax}")

    num = Fraction(p2 * p3) - Fraction((p2 - 1) * (p3 - 1)) * P
    eta2 = num / (Fraction(p3) + Fraction(v, u) * (c22 / c23) * Fraction(p2 - 1))
    eta3 = num / (Fraction(p2) + Fraction(u, v) * (c33 / c23) * Fraction(p3 - 1))

    if not (0 < eta2 < p2 and 0 < eta3 < p3):
        fail(f"Inversion out of box: eta2={eta2}, eta3={eta3}")

    d2 = Fraction(v) * eta2
    d3 = Fraction(u) * eta3
    h1 = Fraction(p1) / (Fraction(p2) / eta2 + Fraction(p3) / eta3 - 1)
    d1 = Fraction(L, p1) * h1

    a1 = (Fraction(p1) + h1) / Fraction(p1 - 1)
    a2 = (Fraction(p2) - eta2) / Fraction(p2 - 1)
    a3 = (Fraction(p3) - eta3) / Fraction(p3 - 1)

    lam = Fraction(1) / (d2 * d3 * c23)
    w_scaled = [lam * wk for wk in w]
    if perturb_negative:
        w_scaled[0] = w_scaled[0] + Fraction(1, 100)
        w_scaled[1] = w_scaled[1] - Fraction(1, 100)

    rec = []
    for idx in range(6):
        s = w_scaled[0] * cols6[0][idx] + w_scaled[1] * cols6[1][idx] + w_scaled[2] * cols6[2][idx]
        rec.append(s)

    if d1 * d1 * rec[0] != a1:
        fail(f"m11 mismatch on ({p1},{p2},{p3})")
    if d2 * d2 * rec[1] != a2:
        fail(f"m22 mismatch on ({p1},{p2},{p3})")
    if d3 * d3 * rec[2] != a3:
        fail(f"m33 mismatch on ({p1},{p2},{p3})")
    if d1 * d2 * rec[3] != 1:
        fail(f"m12 mismatch on ({p1},{p2},{p3})")
    if d1 * d3 * rec[4] != 1:
        fail(f"m13 mismatch on ({p1},{p2},{p3})")
    if d2 * d3 * rec[5] != 1:
        fail(f"m23 mismatch on ({p1},{p2},{p3})")

    return eta2, eta3


def constructive_theorem3(p1, p2, p3):
    """Closed-form 6-region rank-3 construction for prime p1 >= 7, p2 >= max(p3, 4*p1), p3 >= 2."""
    h = (p1 - 1) // 2
    # Region 1: p1 | p2 and p1 | p3
    if p2 % p1 == 0 and p3 % p1 == 0:
        m = (p2 + p3) // p1
        return 1, 1, ((1, m, 0), (1, m - 1, 1), (1, m - 2, 2)), "R1"
    # Region 2: p1 nmid p3 and p2 >= 3*p3
    if p3 % p1 != 0 and p2 >= 3 * p3:
        v = 1
        u = (-p2 * mod_inv(p3, p1)) % p1
        if u == 0:
            u = p1
        m = (p2 + u * p3) // p1
        r1_star = (u + m - 1) // m
        return u, v, ((1, m, 0), (2, 2 * m, 0), (r1_star, r1_star * m - u, 1)), "R2"
    # Region 3: p1 nmid p3 and 3*p3 > p2
    if p3 % p1 != 0 and 3 * p3 > p2:
        v = 1
        u = (-p2 * mod_inv(p3, p1)) % p1
        if u == 0:
            u = p1
        m = (p2 + u * p3) // p1
        C = h * m
        r3_lo = (C - p2 + u - 1) // u
        if r3_lo < 0:
            r3_lo = 0
        tri = tuple((h, C - u * r3, r3) for r3 in (r3_lo, r3_lo + 1, r3_lo + 2))
        return u, v, tri, "R3"
    # Region 4: p1 | p3 and p1 nmid p2
    k3 = p3 // p1
    if k3 >= 3:
        u, v = 1, p1
        C = h * (p2 + k3)
        r2_lo = (C - p3 + p1 - 1) // p1
        if r2_lo < 0:
            r2_lo = 0
        tri = tuple((h, r2, C - p1 * r2) for r2 in (r2_lo, r2_lo + 1, r2_lo + 2))
        return u, v, tri, "R4a"
    if k3 == 1:
        q = p2 // p1
        r = p2 % p1
        v = p1
        u = (r * mod_inv(2, p1)) % p1
        c = (r - 2 * u) // p1
        a = q + c
        s = p1 // 3 + 1
        d = 3 * s - p1
        return u, v, ((1, a, 3), (2, 2 * a, 6), (s, s * a + u, d)), "R4b"
    if k3 == 2:
        r = p2 % p1
        v = p1
        u = ((-r) * mod_inv(2, p1)) % p1
        s0 = (p2 + 2 * u) // p1
        return u, v, ((1, s0, 0), (2, 2 * s0, 0), (h, h * s0 - u, p1)), "R4c"
    fail(f"Unexpected region for ({p1},{p2},{p3})")


def find_rank3_triple_for_uv(p1, p2, p3, u, v):
    orbs = balanced_orbits(p1, p2, p3, u, v)
    if len(orbs) < 3:
        return None
    cols = [orbit_neg_col(p2, p3, o[1], o[2]) for o in orbs]
    n = len(cols)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if det3((cols[i], cols[j], cols[k])) != 0:
                    return (orbs[i], orbs[j], orbs[k])
    return None


def find_p1eq7_witness(p2, p3):
    """Find a canonical small-slope rank-3 witness for (7, p2, p3) in the finite box."""
    cands = []
    if p2 % 7 == 0 and p3 % 7 == 0:
        cands.append((1, 1))
    elif p2 % 7 == 0:
        for v in range(1, 12):
            if v % 7 != 0:
                cands.append((7, v))
    elif p3 % 7 == 0:
        for u in range(1, 12):
            if u % 7 != 0:
                cands.append((u, 7))
    else:
        for v in range(1, 8):
            u0 = (-v * p2 * mod_inv(p3, 7)) % 7
            if u0 > 0 and gcd_int(u0, v) == 1:
                cands.append((u0, v))
        for u in range(1, 8):
            v0 = (-u * p3 * mod_inv(p2, 7)) % 7
            if v0 > 0 and gcd_int(u, v0) == 1:
                cands.append((u, v0))
    seen = set()
    for (u, v) in cands:
        if (u, v) in seen:
            continue
        seen.add((u, v))
        tri = find_rank3_triple_for_uv(7, p2, p3, u, v)
        if tri is not None:
            return u, v, tri
    fail(f"No rank-3 witness found for (7, {p2}, {p3})")


def run_all(negative_mode=False):
    # ------------------------------------------------------------------
    # CHECK 1: Theorem 1 — Universal Mod-3 Obstruction for (p1, 3, 3)
    # ------------------------------------------------------------------
    mod3_det = det3([
        orbit_neg_col(3, 3, 0, 2),
        orbit_neg_col(3, 3, 1, 1),
        orbit_neg_col(3, 3, 2, 0),
    ])
    if mod3_det != Fraction(-32, 81):
        fail(f"Theorem 3.1 determinant mismatch: got {mod3_det}, expected -32/81")
    mod3_obs_count = 0
    mod3_real_count = 0
    for p1 in range(2, 26):
        if p1 % 3 != 0:
            ratios = all_candidate_ratios(p1, 3, 3)
            for (u, v) in ratios:
                orbs = balanced_orbits(p1, 3, 3, u, v)
                rk = rank_cols([orbit_neg_col(3, 3, o[1], o[2]) for o in orbs])
                if rk >= 3:
                    fail(f"Unexpected rank 3 on ({p1}, 3, 3) at ({u}, {v})")
            mod3_obs_count += 1
        else:
            q = p1 // 3
            tri = ((q, 0, 2), (q, 1, 1), (q, 2, 0))
            w = find_positive_weight_triple(p1, 3, 3, 1, 1, tri)
            linear_inversion_verify(p1, 3, 3, 1, 1, tri, w)
            mod3_real_count += 1
    print(f"CHECK_1_MOD3_OBSTRUCTION: PASS (obstructed={mod3_obs_count}, realizable_6orbit_verified={mod3_real_count})")

    # ------------------------------------------------------------------
    # CHECK 2: Theorem 2 — Exact Closed-Form Determinant Identities
    # ------------------------------------------------------------------
    # (a) Same-Level Vandermonde identity
    vand_tests = [
        (7, 14, 7, 1, 1, 1, (3, 0), (0, 1, 2)),
        (7, 28, 14, 1, 1, 3, (12, 6), (0, 1, 2)),
        (11, 44, 33, 1, 1, 1, (7, 0), (0, 1, 2)),
    ]
    for (p1, p2, p3, u, v, r1, base, ts) in vand_tests:
        L = v * p2 + u * p3
        if (r1 * L) % p1 != 0:
            fail("Vandermonde test level not balanced")
        C = (r1 * L) // p1
        r20, r30 = base
        if v * r20 + u * r30 != C:
            fail("Vandermonde test base not on level line")
        cols = [orbit_neg_col(p2, p3, r20 - u * t, r30 + v * t) for t in ts]
        d_actual = det3(cols)
        d_formula = (
            Fraction(4 * C * (L - C) * (L - 2 * C), p2 * p2 * p3 * p3 * (p2 - 1) * (p3 - 1))
            * (ts[1] - ts[0]) * (ts[2] - ts[0]) * (ts[2] - ts[1])
        )
        if d_actual != d_formula or d_actual == 0:
            fail(f"Vandermonde determinant mismatch: {d_actual} != {d_formula}")

    # (b) Boundary-Interior identity
    bi_tests = [
        (7, 28, 3, 7, 1, (1, 7, 0), (2, 14, 0), (2, 7, 1)),
        (11, 33, 5, 11, 1, (1, 8, 0), (2, 16, 0), (2, 5, 1)),
    ]
    for (p1, p2, p3, u, v, o1, o2, o3) in bi_tests:
        L = v * p2 + u * p3
        for o in (o1, o2, o3):
            if p1 * (v * o[1] + u * o[2]) != o[0] * L:
                fail(f"Boundary-Interior test orbit {o} not balanced")
        a, b = o1[1], o2[1]
        r3p = o3[2]
        cols = [orbit_neg_col(p2, p3, o[1], o[2]) for o in (o1, o2, o3)]
        d_actual = det3(cols)
        d_formula = -Fraction(4 * a * b * (b - a) * r3p * (p3 - r3p), p2 * p2 * (p2 - 1) * p3 * (p3 - 1))
        if d_actual != d_formula or d_actual == 0:
            fail(f"Boundary-Interior determinant mismatch: {d_actual} != {d_formula}")

    # (c) Frobenius Coin-Representation identity: v*p2 + u*p3 = p1
    frob_tests = [
        (7, 3, 2, 2, 1),   # 1*3 + 2*2 = 7
        (7, 5, 2, 1, 1),   # 1*5 + 1*2 = 7
        (7, 4, 3, 1, 1),   # 1*4 + 1*3 = 7
        (11, 3, 2, 4, 1),  # 1*3 + 4*2 = 11
        (11, 5, 3, 2, 1),  # 1*5 + 2*3 = 11
        (13, 5, 3, 1, 2),  # 2*5 + 1*3 = 13
    ]
    for (p1, p2, p3, u, v) in frob_tests:
        if v * p2 + u * p3 != p1 or gcd_int(u, v) != 1:
            fail("Invalid Frobenius test")
        raw = ((u, 0, 1), (2 * u, 0, 2), (v, 1, 0))
        tri = tuple(min(o, (p1 - o[0], p2 - o[1], p3 - o[2])) for o in raw)
        cols = [orbit_neg_col(p2, p3, o[1], o[2]) for o in raw]
        d_actual = det3(cols)
        d_formula = Fraction(8, p2 * p3 * p3 * (p3 - 1))
        if d_actual != d_formula:
            fail(f"Frobenius determinant mismatch: {d_actual} != {d_formula}")
        w = find_positive_weight_triple(p1, p2, p3, u, v, tri)
        linear_inversion_verify(p1, p2, p3, u, v, tri, w)
    print(f"CHECK_2_ALGEBRAIC_CRITERIA: PASS (vandermonde={len(vand_tests)}, boundary_interior={len(bi_tests)}, frobenius={len(frob_tests)})")

    # ------------------------------------------------------------------
    # CHECK 3: Theorem 3 — Universal Prime Finiteness (6 Regions, p1 >= 7)
    # ------------------------------------------------------------------
    region_counts = {"R1": 0, "R2": 0, "R3": 0, "R4a": 0, "R4b": 0, "R4c": 0}
    region_6orb_verified = set()
    for p1 in (7, 11, 13, 17):
        for p2 in range(4 * p1, 4 * p1 + 14):
            for p3 in range(2, p2 + 1):
                u, v, tri, reg = constructive_theorem3(p1, p2, p3)
                L = v * p2 + u * p3
                if L % p1 != 0 or gcd_int(u, v) != 1:
                    fail(f"Invalid Theorem 3 slope on ({p1},{p2},{p3})")
                m = L // p1
                cols = []
                seen = set()
                for (r1, r2, r3) in tri:
                    if not (1 <= r1 <= (p1 - 1) // 2 and 0 <= r2 <= p2 and 0 <= r3 <= p3):
                        fail(f"Theorem 3 orbit out of bounds: {(p1,p2,p3)} {tri}")
                    if v * r2 + u * r3 != r1 * m:
                        fail(f"Theorem 3 orbit not balanced: {(p1,p2,p3)} {tri}")
                    o = min((r1, r2, r3), (p1 - r1, p2 - r2, p3 - r3))
                    if o in seen:
                        fail(f"Theorem 3 duplicate orbit: {(p1,p2,p3)} {tri}")
                    seen.add(o)
                    cols.append(orbit_neg_col(p2, p3, r2, r3))
                if det3(cols) == 0:
                    fail(f"Theorem 3 zero determinant on ({p1},{p2},{p3}) reg={reg}")
                region_counts[reg] += 1
                # Full 6-orbit inversion check on first instance of each (p1, reg)
                if (p1, reg) not in region_6orb_verified:
                    w = find_positive_weight_triple(p1, p2, p3, u, v, tri)
                    linear_inversion_verify(p1, p2, p3, u, v, tri, w)
                    region_6orb_verified.add((p1, reg))
    total_r = sum(region_counts.values())
    print(
        f"CHECK_3_PRIME_FINITENESS: PASS (total_triples={total_r}, "
        f"regions={region_counts}, full_6orbit_representatives={len(region_6orb_verified)})"
    )

    # ------------------------------------------------------------------
    # CHECK 4: Theorem 4 — Complete Classification at p1 = 7
    # ------------------------------------------------------------------
    # (a) Exhaustive obstruction verification for all 4 unordered obstructed pairs
    obstructed_p7 = [(2, 2), (3, 3), (7, 3), (7, 5)]
    slope_counts = {}
    for (p2, p3) in obstructed_p7:
        ratios = all_candidate_ratios(7, p2, p3)
        slope_counts[(p2, p3)] = len(ratios)
        for (u, v) in ratios:
            orbs = balanced_orbits(7, p2, p3, u, v)
            rk = rank_cols([orbit_neg_col(p2, p3, o[1], o[2]) for o in orbs])
            if rk >= 3:
                fail(f"Obstructed pair (7,{p2},{p3}) achieved rank 3 at ({u},{v})")

    # Verify explicit null vectors on the non-boundary rank-2 slopes (7, 1)
    # For (7, 7, 3) at (7, 1): orbits (1,4,0), (2,1,1), (3,5,1)
    c773 = [orbit_neg_col(7, 3, r2, r3) for (_, r2, r3) in ((1, 4, 0), (2, 1, 1), (3, 5, 1))]
    # Check 3*c0 + 2*c1 - 2*c2 ? Let's verify exact null vector!
    # c(4,0) = (4/7, 0, 4/7), c(1,1) = (2/7, 2/3, 8/21), c(5,1) = (10/21, 2/3, 4/7)
    # Wait: c(5,1) - c(1,1) = (4/21, 0, 4/21) = (1/3)*c(4,0)!!
    for idx in range(3):
        if c773[0][idx] + Fraction(3) * c773[1][idx] - Fraction(3) * c773[2][idx] != 0:
            fail(f"(7,7,3) null vector mismatch at coord {idx}")

    # For (7, 7, 5) at (7, 1): orbits (1,6,0), (2,5,1), (3,4,2)
    # c(6,0)=(2/7,0,6/7), c(5,1)=(10/21,2/5,22/35), c(4,2)=(4/7,3/5,22/35)
    # Check: 3*c(5,1) - 2*c(4,2) = (2/7, 0, 22/35) -> wait let's check exact null vector!
    c775 = [orbit_neg_col(7, 5, r2, r3) for (_, r2, r3) in ((1, 6, 0), (2, 5, 1), (3, 4, 2))]
    # c(6,0) = (2/7, 0, 6/7)
    # c(5,1) = (10/21, 2/5, 22/35)
    # c(4,2) = (4/7, 3/5, 22/35)
    # 3*c(5,1) - 2*c(4,2) = (10/7 - 8/7, 6/5 - 6/5, 22/35) = (2/7, 0, 22/35)? Wait!
    # Let's check exact (1, 6, 0), (2, 5, 1), (3, 4, 2):
    # c23(6,0) = 6*5/35 = 6/7. c23(5,1) = (5*4 + 2*1)/35 = 22/35. c23(4,2) = (4*3 + 3*2)/35 = 18/35!
    # Then 3*c(5,1) - 2*c(4,2) = (2/7, 0, (66 - 36)/35) = (2/7, 0, 30/35) = (2/7, 0, 6/7) = c(6,0)!!
    for idx in range(3):
        if c775[0][idx] - Fraction(3) * c775[1][idx] + Fraction(2) * c775[2][idx] != 0:
            fail(f"(7,7,5) null vector mismatch at coord {idx}")

    # (b) Full 6-orbit exact inversion verification on ALL 347 realizable pairs in 2 <= p3 <= p2 <= 27
    obs_set = set(obstructed_p7)
    box_verified = 0
    for p2 in range(2, 28):
        for p3 in range(2, p2 + 1):
            if (p2, p3) in obs_set:
                continue
            u, v, tri = find_p1eq7_witness(p2, p3)
            w = find_positive_weight_triple(7, p2, p3, u, v, tri)
            if negative_mode and (p2, p3) == (3, 2):
                linear_inversion_verify(7, p2, p3, u, v, tri, w, perturb_negative=True)
            else:
                linear_inversion_verify(7, p2, p3, u, v, tri, w)
            box_verified += 1
    if box_verified != 347:
        fail(f"Expected 347 realizable pairs in box 2<=p3<=p2<=27, got {box_verified}")
    print(
        f"CHECK_4_P1EQ7_COMPLETE: PASS (obstructed=4, candidate_slopes={slope_counts}, "
        f"finite_box_6orbit_verified={box_verified}/347)"
    )

    if negative_mode:
        fail("Negative mode did not trigger expected failure")

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    neg = "--negative" in sys.argv[1:]
    run_all(negative_mode=neg)
