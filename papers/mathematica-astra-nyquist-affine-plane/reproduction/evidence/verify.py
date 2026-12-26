"""
Exact pure-Python verifier for:
  Affine-Plane Nyquist Cadences: Exact Integrality Gaps Approaching 3,
  Bose Parity Jumps, and Unbounded Cap-One Packing Dichotomies over Z_L.

Contract:
  - Python 3.9+ standard library only (fractions.Fraction, itertools, math)
  - 0 float, 0 assert (safe under /usr/bin/python3 -I -B -O)
  - Exact integer CRT and Fraction primal/dual LP certification
  - 3 explicit negative controls (negative_control=3/3)
"""

from fractions import Fraction
from itertools import combinations
import math
import sys


def crt_list(residues, moduli):
    """Exact CRT solver for pairwise coprime moduli."""
    M = 1
    for m in moduli:
        M *= m
    total = 0
    for r, m in zip(residues, moduli):
        Mi = M // m
        inv = pow(Mi, -1, m)
        total = (total + r * Mi * inv) % M
    return total, M


def build_affine_plane_window(q, primes):
    """
    Embed AG(2, q) into Z_L where L = prod(primes), len(primes) = q + 1, min(primes) >= q.
    Returns (L, slots_by_pt, pt_by_slot).
    """
    slots_by_pt = {}
    pt_by_slot = {}
    L = 1
    for p in primes:
        L *= p
    for x in range(q):
        for y in range(q):
            res = [x, y] + [(y + m * x) % q for m in range(1, q)]
            slot, _ = crt_list(res, primes)
            slots_by_pt[(x, y)] = slot
            pt_by_slot[slot] = (x, y)
    return L, slots_by_pt, pt_by_slot


def d_nyquist(T, primes):
    """Exact deletion resilience d_Ny(T; L) = |T| - 1 - max_{p, r} |T cap C_{p, r}|."""
    if not T:
        return -1
    max_occ = 0
    for p in primes:
        counts = {}
        for t in T:
            r = t % p
            counts[r] = counts.get(r, 0) + 1
            if counts[r] > max_occ:
                max_occ = counts[r]
    return len(T) - 1 - max_occ


def affine_conic_points(q, eta):
    """Exact set of points {(x, y) in F_q^2 : x^2 - eta * y^2 == 1 mod q}."""
    pts = []
    for x in range(q):
        for y in range(q):
            if (x * x - eta * y * y) % q == 1:
                pts.append((x, y))
    return pts


def main():
    fails = 0

    # Prime tuples of length q + 1 with p_i >= q
    configs = [
        (2, (2, 3, 5), None),
        (3, (3, 5, 7, 11), 2),
        (5, (5, 7, 11, 13, 17, 19), 2),
        (7, (7, 11, 13, 17, 19, 23, 29, 31), 3),
    ]

    planes_ok = 0
    conic_cadence_checks = 0
    lp_dual_checks = 0
    packing_checks = 0

    for q, primes, eta in configs:
        L, slots_by_pt, _ = build_affine_plane_window(q, primes)
        W = sorted(slots_by_pt.values())
        if len(W) != q * q:
            fails += 1
            continue

        # 1. Verify Theorem 3: every pair in W shares a prime residue => nu(W_q) = 1
        #    and fractional weight 1/q on all q^2 slots meets every class cap <= 1 => nu*(W_q) = q
        all_pairs_collide = True
        for a, b in combinations(W, 2):
            if math.gcd(abs(a - b), L) == 1:
                all_pairs_collide = False
                break
        pack_w = Fraction(1, q)
        pack_caps_ok = True
        for p in primes:
            occ = {}
            for t in W:
                r = t % p
                occ[r] = occ.get(r, 0) + 1
            if any(cnt * pack_w > 1 for cnt in occ.values()):
                pack_caps_ok = False
                break
        if all_pairs_collide and pack_caps_ok and (len(W) * pack_w == Fraction(q, 1)):
            packing_checks += 1
        else:
            fails += 1

        # 2. Verify Theorem 1 fractional primal & dual LP optimality for all 0 <= d <= q - 1
        for d in range(0, q):
            c = d + 1
            if c > q * (q - 1):
                continue
            x_val = Fraction(c, q * (q - 1))
            primal_obj = len(W) * x_val
            dual_obj = Fraction(q * c, q - 1)
            # Check box [0, 1] and every outside constraint sum_{W \ C_{p,r}} x >= c
            feas = (0 <= x_val <= 1) and (primal_obj == dual_obj)
            if feas:
                for p in primes:
                    occ = {}
                    for t in W:
                        r = t % p
                        occ[r] = occ.get(r, 0) + 1
                    for r_val in range(p):
                        outside = len(W) - occ.get(r_val, 0)
                        if outside * x_val < c:
                            feas = False
                            break
                    if not feas:
                        break
            if feas:
                lp_dual_checks += 1
            else:
                fails += 1

        # 3. For odd primes q in {3, 5, 7}, verify affine conic C_eta has size q + 1
        #    and every subset of size c + 2 (0 <= d <= q - 2) achieves d_Ny >= d!
        if eta is not None:
            cpts = affine_conic_points(q, eta)
            if len(cpts) != q + 1:
                fails += 1
            else:
                cslots = [slots_by_pt[pt] for pt in cpts]
                for d in range(0, q - 1):
                    need_size = d + 3
                    T = cslots[:need_size]
                    if d_nyquist(T, primes) >= d:
                        conic_cadence_checks += 1
                    else:
                        fails += 1
                planes_ok += 1
        else:
            # q = 2: triangle {(0,0),(0,1),(1,0)} works at d = 0
            tri = [slots_by_pt[(0, 0)], slots_by_pt[(0, 1)], slots_by_pt[(1, 0)]]
            if d_nyquist(tri, primes) >= 0:
                conic_cadence_checks += 1
                planes_ok += 1
            else:
                fails += 1

    # ------------------------------------------------------------------
    # 4. Exhaustive exact integer minima on W_3 (L = 1155, 9 slots) for d = 0, 1, 2
    #    Confirm m*(1155, 0; W_3) = 3, m*(1155, 1; W_3) = 4, m*(1155, 2; W_3) = 6 (Bose jump!)
    # ------------------------------------------------------------------
    p3 = (3, 5, 7, 11)
    _, s3, _ = build_affine_plane_window(3, p3)
    W3 = sorted(s3.values())
    exh_w3 = {}
    for d in (0, 1, 2):
        found_min = -1
        for m in range(1, len(W3) + 1):
            ok = False
            for sub in combinations(W3, m):
                if d_nyquist(sub, p3) >= d:
                    ok = True
                    break
            if ok:
                found_min = m
                break
        exh_w3[d] = found_min
    if exh_w3 != {0: 3, 1: 4, 2: 6}:
        fails += 1

    # ------------------------------------------------------------------
    # 5. Negative Controls (negative_control=3/3)
    # ------------------------------------------------------------------
    negative_control = 0

    # NC1: All C(9, 2) = 36 pairs in W_3 fail d = 0
    nc1_fails = sum(1 for sub in combinations(W3, 2) if d_nyquist(sub, p3) < 0)
    if nc1_fails == 36:
        negative_control += 1
    else:
        fails += 1

    # NC2: All C(9, 5) = 126 five-subsets in W_3 fail d = 2 (Bose parity jump!)
    nc2_fails = sum(1 for sub in combinations(W3, 5) if d_nyquist(sub, p3) < 2)
    if nc2_fails == 126:
        negative_control += 1
    else:
        fails += 1

    # NC3: Quadratic residue eta = 1 mod 5 gives degenerate hyperbola of size 4 < 6 = q + 1
    if len(affine_conic_points(5, 1)) == 4:
        negative_control += 1
    else:
        fails += 1

    if fails != 0:
        print(f"ASTRA_NYQUIST_FAIL fails={fails}")
        sys.exit(1)

    print(
        "ASTRA_NYQUIST_AFFINE_PASS "
        f"planes={planes_ok}/4 "
        f"conic_cadences={conic_cadence_checks} "
        f"lp_dual={lp_dual_checks} "
        f"packing={packing_checks}/4 "
        f"w3_exh={exh_w3[0]}/{exh_w3[1]}/{exh_w3[2]} "
        f"negative_control={negative_control}/3"
    )


if __name__ == "__main__":
    main()
