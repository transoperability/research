#!/usr/bin/env python3
"""
Exact pure-integer dual-mode verifier for:
  Bounded-Multiplicity Three-Generator Frobenius Windows for Pairwise-Scaled
  Triples (pq, pr, qr) and O(1) Zero-Gap Attainment in Multi-Slot Jump-Peel

Policy: stdlib sys only, zero floats, zero divisions (/ or //), zero asserts.
Modes:
  python3 -B verify_self_w2_p01_oq30.py
  python3 -O verify_self_w2_p01_oq30.py
  python3 verify_self_w2_p01_oq30.py --negative
"""
import sys


def int_mod(a, m):
    """Non-negative remainder of a modulo m (>0) via subtraction."""
    r = a
    while r >= m:
        r = r - m
    while r < 0:
        r = r + m
    return r


def int_div(a, m):
    """Floor quotient of a (>=0) divided by m (>0) via subtraction."""
    q = 0
    r = a
    while r >= m:
        r = r - m
        q = q + 1
    return q


def gcd_pos(a, b):
    x = a
    y = b
    while y != 0:
        r = int_mod(x, y)
        x = y
        y = r
    return x


def subset_sums_3(a, b, c, na, nb, nc):
    s = set([0])
    for val, cnt in ((a, na), (b, nb), (c, nc)):
        for _ in range(cnt):
            nxt = set(s)
            for x in s:
                nxt.add(x + val)
            s = nxt
    return s


def crt_construct_pqr(p, q, r, na, nb, nc, x):
    """Construct (i, j, k) with 0<=i<=na, 0<=j<=nb, 0<=k<=nc, i*pq+j*pr+k*qr = x.
    Returns tuple (i, j, k) or None if CRT box cannot reach x.
    """
    a = p * q
    b = p * r
    c = q * r
    pqr = a * r

    # Unique residues i0 in [0, r-1], j0 in [0, q-1], k0 in [0, p-1]
    xr = int_mod(x, r)
    xq = int_mod(x, q)
    xp = int_mod(x, p)

    i0 = 0
    while int_mod(i0 * a, r) != xr:
        i0 = i0 + 1
    j0 = 0
    while int_mod(j0 * b, q) != xq:
        j0 = j0 + 1
    k0 = 0
    while int_mod(k0 * c, p) != xp:
        k0 = k0 + 1

    if i0 > na or j0 > nb or k0 > nc:
        return None

    x0 = i0 * a + j0 * b + k0 * c
    if x < x0:
        return None

    diff = x - x0
    if int_mod(diff, pqr) != 0:
        return None
    t = int_div(diff, pqr)

    ea = int_div(na - i0, r)
    eb = int_div(nb - j0, q)
    ec = int_div(nc - k0, p)
    if t > ea + eb + ec:
        return None

    ta = t if t < ea else ea
    rem = t - ta
    tb = rem if rem < eb else eb
    tc = rem - tb

    i = i0 + ta * r
    j = j0 + tb * q
    k = k0 + tc * p
    if i * a + j * b + k * c == x and 0 <= i <= na and 0 <= j <= nb and 0 <= k <= nc:
        return (i, j, k)
    return None


def main():
    neg = "--negative" in sys.argv[1:]
    passed = 0
    failed = 0
    frob_triples = 0
    win_ints = 0
    jp_zero_gap = 0
    sharp_holes = 0

    def record(name, ok, detail):
        nonlocal passed, failed
        if ok:
            passed = passed + 1
            print("PASS " + name + " " + detail)
        else:
            failed = failed + 1
            print("FAIL " + name + " " + detail)

    # Part A: Theorem 1 — CRT Bounded-Multiplicity Window for (pq, pr, qr)
    # (p, q, r, na, nb, nc)
    part_a_cases = [
        ("pqr_2_3_5_a", 2, 3, 5, 5, 2, 1),   # G=30, C0=65, [30,35] (6 ints)
        ("pqr_2_3_5_b", 2, 3, 5, 4, 3, 1),   # G=30, C0=69, [30,39] (10 ints)
        ("pqr_2_3_5_c", 2, 3, 5, 4, 2, 2),   # G=30, C0=74, [30,44] (15 ints)
        ("pqr_2_3_7_a", 2, 3, 7, 7, 2, 1),   # G=44, C0=91, [44,47] (4 ints)
        ("pqr_2_3_7_b", 2, 3, 7, 6, 3, 1),   # G=44, C0=99, [44,55] (12 ints)
        ("pqr_2_5_7_a", 2, 5, 7, 6, 5, 1),   # G=82, C0=165, [82,83] (2 ints)
        ("pqr_2_5_7_b", 2, 5, 7, 6, 4, 2),   # G=82, C0=186, [82,104] (23 ints)
        ("pqr_3_4_5_a", 3, 4, 5, 4, 4, 2),   # G=74, C0=148, [74,74] (1 int)
        ("pqr_3_4_5_b", 3, 4, 5, 4, 3, 3),   # G=74, C0=153, [74,79] (6 ints)
    ]

    for name, p, q, r, na, nb, nc in part_a_cases:
        a = p * q
        b = p * r
        c = q * r
        coprime_ok = (gcd_pos(p, q) == 1 and gcd_pos(p, r) == 1 and gcd_pos(q, r) == 1)
        G = 2 * p * q * r - a - b - c + 1
        C0 = na * a + nb * b + nc * c
        hi = C0 - G
        thresh_ok = (na >= r - 1 and nb >= q - 1 and nc >= p - 1 and C0 >= 2 * G)
        s0 = subset_sums_3(a, b, c, na, nb, nc)
        all_ok = coprime_ok and thresh_ok
        cnt = 0
        for x in range(G, hi + 1):
            cnt = cnt + 1
            w = crt_construct_pqr(p, q, r, na, nb, nc, x)
            if (x not in s0) or (w is None):
                all_ok = False
        if all_ok:
            frob_triples = frob_triples + 1
            win_ints = win_ints + cnt
        record(
            name,
            all_ok,
            "gens=(" + str(a) + "," + str(b) + "," + str(c) + ")"
            + " n=(" + str(na) + "," + str(nb) + "," + str(nc) + ")"
            + " G=" + str(G) + " C0=" + str(C0)
            + " win=[" + str(G) + "," + str(hi) + "] len=" + str(cnt),
        )

    # Part B: Corollary 1 — O(1) Zero-Gap Attainment in Multi-Slot Jump-Peel
    # Whenever d0_req = m_r - A lies in [G, C0 - G], CRT attains exact d0_req (gap=0).
    part_b_cases = [
        ("jp_235_m36_A5", 2, 3, 5, 5, 2, 1, 36, 5),   # d0_req=31 in [30,35]
        ("jp_235_m44_A10", 2, 3, 5, 4, 3, 1, 44, 10), # d0_req=34 in [30,39]
        ("jp_235_m50_A8", 2, 3, 5, 4, 2, 2, 50, 8),   # d0_req=42 in [30,44]
        ("jp_237_m55_A9", 2, 3, 7, 7, 2, 1, 55, 9),   # d0_req=46 in [44,47]
        ("jp_257_m95_A12", 2, 5, 7, 6, 5, 1, 95, 12), # d0_req=83 in [82,83]
        ("jp_345_m88_A14", 3, 4, 5, 4, 4, 2, 88, 14), # d0_req=74 in [74,74]
    ]
    for name, p, q, r, na, nb, nc, mr, A in part_b_cases:
        a = p * q
        b = p * r
        c = q * r
        G = 2 * p * q * r - a - b - c + 1
        C0 = na * a + nb * b + nc * c
        d_req = mr - A
        in_win = (G <= d_req <= C0 - G)
        w = crt_construct_pqr(p, q, r, na, nb, nc, d_req)
        ok = in_win and (w is not None)
        if ok:
            jp_zero_gap = jp_zero_gap + 1
        record(
            name,
            ok,
            "d_req=" + str(d_req) + " win=[" + str(G) + "," + str(C0 - G) + "]"
            + " witness=" + str(w) + " gap=0",
        )

    # Part C: Theorem 2 — Exact Sharpness (Left boundary G-1 and na=r-2 hole)
    # 1. Left boundary G-1 not in S0 (two distinct triples)
    for name, p, q, r, na, nb, nc in [
        ("sharp_gminus1_235", 2, 3, 5, 5, 3, 2),
        ("sharp_gminus1_237", 2, 3, 7, 7, 3, 2),
    ]:
        a = p * q
        b = p * r
        c = q * r
        G = 2 * p * q * r - a - b - c + 1
        s0 = subset_sums_3(a, b, c, na, nb, nc)
        missing = ((G - 1) not in s0)
        if neg and name == "sharp_gminus1_235":
            missing = not missing  # injected negative control error 1
        if missing:
            sharp_holes = sharp_holes + 1
        record(name, missing, "G-1=" + str(G - 1) + " missing=" + str(missing))

    # 2. Dropping na = r - 2 creates exact unrepresentable holes in [G, C0 - G]
    sharp_drop_cases = [
        ("sharp_drop_235_na3", 2, 3, 5, 3, 3, 2, 34),  # holes=[34,39,44]
        ("sharp_drop_237_na5", 2, 3, 7, 5, 3, 2, 50),  # holes=[50,57,64]
        ("sharp_drop_257_na5", 2, 5, 7, 5, 5, 2, 88),  # holes=[88,95,102]
        ("sharp_drop_345_na3", 3, 4, 5, 3, 4, 3, 78),  # holes=[78]
    ]
    for name, p, q, r, na, nb, nc, witness_hole in sharp_drop_cases:
        a = p * q
        b = p * r
        c = q * r
        G = 2 * p * q * r - a - b - c + 1
        C0 = na * a + nb * b + nc * c
        s0 = subset_sums_3(a, b, c, na, nb, nc)
        in_win = (G <= witness_hole <= C0 - G)
        missing = (witness_hole not in s0)
        ok = in_win and missing
        if neg and name == "sharp_drop_235_na3":
            ok = False  # injected negative control error 2
        if ok:
            sharp_holes = sharp_holes + 1
        record(
            name,
            ok,
            "n=(" + str(na) + "," + str(nb) + "," + str(nc) + ")"
            + " win=[" + str(G) + "," + str(C0 - G) + "]"
            + " hole=" + str(witness_hole) + " missing=" + str(missing),
        )

    print(
        "SUMMARY PASSED=" + str(passed)
        + " FAILED=" + str(failed)
        + " FROB_TRIPLES=" + str(frob_triples)
        + " WIN_INTS=" + str(win_ints)
        + " JP_ZERO_GAP=" + str(jp_zero_gap)
        + " SHARP_HOLES=" + str(sharp_holes)
    )
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
