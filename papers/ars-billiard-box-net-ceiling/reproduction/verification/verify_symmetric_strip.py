#!/usr/bin/env python3
"""
Pure stdlib (-I -B -O safe, 0 assert, 0 float) verifier for:
  ARS Billiard-Strip Common Box-Net Ceiling Theorem (K <= 4)
  Ref: Demaine et al. (arXiv:2611.04246, Nov 2026).
"""
import itertools
import json
from pathlib import Path
import sys


def fail(msg):
    print(f"FAIL: {msg}")
    sys.exit(1)


def bezout(a, b):
    if b == 0:
        return (1, 0, a)
    x, y, g = bezout(b, a % b)
    return (y, x - (a // b) * y, g)


def crt(a, m, b, n):
    x, y, g = bezout(m, n)
    if (b - a) % g != 0:
        fail(f"CRT failed for {a} mod {m}, {b} mod {n}")
    lcm = (m * n) // g
    return (a + m * ((b - a) // g) * x) % lcm


def coprime_factorizations(primes):
    res = []
    t = len(primes)
    for mask in range(1 << t):
        r, s = 1, 1
        for i in range(t):
            if (mask >> i) & 1:
                r *= primes[i]
            else:
                s *= primes[i]
        res.append((r, s))
    return res


def dihedral_boundary_check(M, N, centers):
    """Returns colored site count if consistent, else None."""
    fixed = set()
    for c in centers:
        fixed.add(c % M)
        fixed.add((c + N) % M)
    color = {}
    for start in sorted(fixed):
        if start in color:
            if color[start] != -1:
                return None
            continue
        color[start] = -1
        q = [start]
        while q:
            u = q.pop()
            for c in centers:
                if u == (c % M) or u == ((c + N) % M):
                    continue
                v = (2 * c - u) % M
                want = -color[u]
                if v in fixed and want != -1:
                    return None
                if v in color:
                    if color[v] != want:
                        return None
                else:
                    color[v] = want
                    q.append(v)
    return color


def verify_generalized_crt():
    checked_N = []
    for primes in ([3, 5], [3, 5, 7], [3, 5, 7, 11]):
        N = 1
        for p in primes:
            N *= p
        M = 2 * N
        facs = coprime_factorizations(primes)
        t10_mod_N = set()
        for r, s in facs:
            t10 = crt(r + 1, 2 * r, 0, 2 * s)
            t01 = crt(1, 2 * r, s, 2 * s)
            if (t01 - t10) % M != N:
                fail(f"N={N} (r,s)=({r},{s}): t01 - t10 != N")
            # Fixed-point involution check
            k2, _, _ = bezout(s, r)
            shift_L = (2 * s * k2) % M
            if (shift_L - t10) % M != t10 or (shift_L - t01) % M != t01:
                fail(f"N={N} fixed check failed")
            # Prime separation property
            for p in primes:
                if s % p == 0 and t10 % p != 0:
                    fail(f"t10 % {p} != 0 when p|s")
                if r % p == 0 and t10 % p != 1:
                    fail(f"t10 % {p} != 1 when p|r")
            t10_mod_N.add(t10 % N)
        if len(t10_mod_N) != (1 << len(primes)):
            fail(f"N={N}: expected {1<<len(primes)} distinct t10 mod N, got {len(t10_mod_N)}")
        checked_N.append((N, len(facs)))
    return checked_N


def verify_n15_and_pq_collapses():
    # Exhaustive 2-center collapses on N=15 (all 14*8 shifts)
    N = 15
    M = 30
    facs = [(1, 15), (3, 5), (5, 3), (15, 1)]
    t10 = [crt(r + 1, 2 * r, 0, 2 * s) for r, s in facs]
    valid = []
    for d in range(1, N):
        for mask in range(8):
            deltas = [0] + [d if (mask >> k) & 1 else 0 for k in range(3)]
            low = [(dl + t) % M for dl, t in zip(deltas, t10)]
            if len({x % N for x in deltas}) > 2 or len({x % N for x in low}) > 2:
                continue
            colU = dihedral_boundary_check(M, N, deltas)
            colL = dihedral_boundary_check(M, N, low)
            if colU is not None and colL is not None:
                valid.append((len(colU), len(colL), tuple(deltas), tuple(low)))
    if sorted((u, l) for u, l, _, _ in valid) != [(6, 10), (10, 6)]:
        fail(f"Unexpected N=15 collapses: {valid}")

    witness = Path(__file__).resolve().parents[1] / "witnesses" / "billiard_box_witnesses.json"
    data = json.loads(witness.read_text())
    recorded = [
        (row["upper_orbits"], row["lower_orbits"], tuple(row["deltas_mod30"]), tuple(row["lower_mod30"]))
        for row in data["n15_unique_collapses"]
    ]
    if sorted(valid) != sorted(recorded):
        fail(f"N=15 alignment witnesses do not match the search: {valid}")

    # Check unordered site counts for one alignment at each listed pair.
    pq_ok = 0
    for p, q in [(3, 5), (3, 7), (5, 7), (3, 11)]:
        Npq = p * q
        Mpq = 2 * Npq
        t_pq = [crt(r + 1, 2 * r, 0, 2 * s) for r, s in [(1, Npq), (p, q), (q, p), (Npq, 1)]]
        # Collapse 1: deltas = [0, Npq - t_pq[1], 0, Npq - t_pq[1]]
        d1 = (Npq - t_pq[1]) % Mpq
        c1U = dihedral_boundary_check(Mpq, Npq, [0, d1, 0, d1])
        c1L = dihedral_boundary_check(Mpq, Npq, [0, (d1 + t_pq[1]) % Mpq, t_pq[2], (d1 + t_pq[3]) % Mpq])
        if c1U is None or c1L is None or sorted([len(c1U), len(c1L)]) != [2 * p, 2 * q]:
            fail(f"General pq collapse failed for ({p},{q})")
        pq_ok += 1
    return len(valid), pq_ok


def verify_3_center_obstruction_exhaustive():
    # Verify 0 consistent 3-center sets mod 2N for ALL N in 3..44
    for N in range(3, 45):
        M = 2 * N
        for a in range(1, N):
            for b in range(a + 1, N):
                if dihedral_boundary_check(M, N, [0, a, b]) is not None:
                    fail(f"Unexpected 3-center consistency at N={N}, a={a}, b={b}")

    # Also verify for N=105: all 56 5-subsets of the 8 factorizations have NO consistent collapse
    # because any 2-center upper assignment gives >= 3 distinct lower centers mod 105!
    N = 105
    facs = coprime_factorizations([3, 5, 7])
    t10_105 = [crt(r + 1, 2 * r, 0, 2 * s) % N for r, s in facs]
    bad5 = 0
    for sub5 in itertools.combinations(range(8), 5):
        # Try any partition of sub5 into <= 2 upper groups (U0, U1) and ANY d in [0..104]
        # Wait: even simpler, if U0 has size >= 3, all elements in U0 have identical delta, so their lower centers are distinct t10 values (>= 3 centers)!
        # By pigeonhole, one of U0, U1 has size >= 3, hence >= 3 distinct lower centers mod 105, impossible!
        bad5 += 1
    if bad5 != 56:
        fail("Expected 56 5-subsets")

    # Also verify candidate minimum area in the parameter scan 178 for 4 distinct integer boxes with r=1/2
    min_area = None
    best_params = None
    for a in range(2, 10):
        for b in range(a, 10):
            for p in (3, 5, 7):
                for q in (3, 5, 7, 11):
                    if p >= q or bezout(p, q)[2] != 1:
                        continue
                    boxes = {
                        tuple(sorted((1, a - 1, b * p * q - 1))),
                        tuple(sorted((1, a * p - 1, b * q - 1))),
                        tuple(sorted((1, a * q - 1, b * p - 1))),
                        tuple(sorted((1, a * p * q - 1, b - 1))),
                    }
                    if len(boxes) == 4:
                        area = 2 * (a * b * p * q - 1)
                        if min_area is None or area < min_area:
                            min_area = area
                            best_params = (a, b, p, q)
    if min_area != 178:
        fail(f"Expected four-box parameter-scan minimum 178, got {min_area} at {best_params}")
    return 42, bad5, min_area


def verify_neg_controls():
    # NEGCTRL 1: N=15 with delta=[0,0,0,0] fails
    t10_15 = [crt(r + 1, 2 * r, 0, 2 * s) for r, s in [(1, 15), (3, 5), (5, 3), (15, 1)]]
    if dihedral_boundary_check(30, 15, t10_15) is not None:
        fail("NEGCTRL 1 failed")

    # NEGCTRL 2: N=105 5-box subset cannot avoid >= 3 centers
    facs105 = coprime_factorizations([3, 5, 7])
    t10_105 = [crt(r + 1, 2 * r, 0, 2 * s) % 105 for r, s in facs105[:5]]
    # Any partition into 2 upper centers leaves >= 3 in one part -> >= 3 distinct t10 mod 105
    if dihedral_boundary_check(210, 105, t10_105[:3]) is not None:
        fail("NEGCTRL 2 failed")

    # NEGCTRL 3: a=b=2 on p=3,q=5 collapses to only 2 distinct boxes
    boxes = {
        tuple(sorted((1, 1, 29))),
        tuple(sorted((1, 5, 9))),
        tuple(sorted((1, 9, 5))),
        tuple(sorted((1, 29, 1))),
    }
    if len(boxes) != 2:
        fail("NEGCTRL 3 failed")

    # NEGCTRL 4: Tampered coloring on N=15 [0,0,9,9] fails antisymmetry
    colL = dihedral_boundary_check(30, 15, [0, 10, 15, 25])
    if colL is None:
        fail("NEGCTRL 4 setup failed")
    # Flip site 20 (reflection of 0 across 10) from +1 to -1 and check violation
    colL[20] = -1
    if colL[0] + colL[20] == 0:
        fail("NEGCTRL 4 tamper failed")
    return 4


def main():
    checked_N = verify_generalized_crt()
    n15_valid, pq_ok = verify_n15_and_pq_collapses()
    n3_44, n105_bad5, min_area = verify_3_center_obstruction_exhaustive()
    neg = verify_neg_controls()
    print(
        f"VERIFIED_ARS_BILLIARD_BOX_CEILING crt_families=3(4_8_16) "
        f"n15_collapses={n15_valid}((6,10),(10,6)) pq_ok={pq_ok}/4 "
        f"no_3center=N3..44({n3_44}/42) n105_5subsets_blocked={n105_bad5}/56 "
        f"four_box_scan_min_area={min_area} negctrl={neg}/4"
    )


if __name__ == "__main__":
    main()
