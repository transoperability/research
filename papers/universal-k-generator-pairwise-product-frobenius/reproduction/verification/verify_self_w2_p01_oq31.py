#!/usr/bin/env python3
"""
Exact pure-integer dual-mode verifier for:
  Universal k-Generator Pairwise-Product Frobenius Windows (k >= 2)
  and O(k) Zero-Gap Attainment in Multi-Slot Full-Suffix Jump-Peel

Policy: stdlib sys only, zero floats, zero divisions (/ or // or %), zero asserts.
Modes:
  python3 -B verify_self_w2_p01_oq31.py
  python3 -O verify_self_w2_p01_oq31.py
  python3 verify_self_w2_p01_oq31.py --negative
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


def pairwise_coprime(ps):
    k = len(ps)
    for i in range(k):
        for j in range(i + 1, k):
            if gcd_pos(ps[i], ps[j]) != 1:
                return False
    return True


def generators_from_ps(ps):
    M = 1
    for p in ps:
        M = M * p
    gens = []
    for p in ps:
        # exact quotient M / p via product of other factors
        a = 1
        skipped = False
        for q in ps:
            if (not skipped) and q == p:
                skipped = True
                continue
            a = a * q
        gens.append(a)
    return M, gens


def subset_sums_k(gens, counts):
    s = set([0])
    for val, cnt in zip(gens, counts):
        for _ in range(cnt):
            nxt = set(s)
            for x in s:
                nxt.add(x + val)
            s = nxt
    return s


def crt_construct_k(ps, gens, M, counts, x):
    """Construct (i_1, ..., i_k) with 0<=i_j<=counts[j] and sum i_j*a_j = x."""
    k = len(ps)
    i0s = []
    x0 = 0
    for j in range(k):
        pj = ps[j]
        aj = gens[j]
        xr = int_mod(x, pj)
        i0 = 0
        while int_mod(i0 * aj, pj) != xr:
            i0 = i0 + 1
        if i0 > counts[j]:
            return None
        i0s.append(i0)
        x0 = x0 + i0 * aj

    if x < x0:
        return None
    diff = x - x0
    if int_mod(diff, M) != 0:
        return None
    t = int_div(diff, M)

    es = []
    e_sum = 0
    for j in range(k):
        ej = int_div(counts[j] - i0s[j], ps[j])
        es.append(ej)
        e_sum = e_sum + ej
    if t > e_sum:
        return None

    rem = t
    res = []
    total = 0
    for j in range(k):
        tj = rem if rem < es[j] else es[j]
        rem = rem - tj
        ij = i0s[j] + tj * ps[j]
        if ij < 0 or ij > counts[j]:
            return None
        res.append(ij)
        total = total + ij * gens[j]

    if total != x:
        return None
    return tuple(res)


def main():
    neg = "--negative" in sys.argv[1:]
    passed = 0
    failed = 0
    frob_cases = 0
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

    # Part A: Theorem 1 — Universal k-generator window (k = 2, 3, 4)
    # Full subset-sum + constructive CRT check on every integer in [G_k, C0 - G_k]
    part_a_cases = [
        ("k2_3_5", (3, 5), (2, 4)),                # G=8, C0=30, [8,22] (15 ints)
        ("k3_2_3_5", (2, 3, 5), (2, 2, 4)),        # G=30, C0=74, [30,44] (15 ints)
        ("k4_2_3_5_7_a", (2, 3, 5, 7), (3, 2, 4, 6)),   # G=384, C0=803, [384,419] (36 ints)
        ("k4_2_3_5_7_b", (2, 3, 5, 7), (1, 5, 4, 6)),   # G=384, C0=803, [384,419] (36 ints)
        ("k4_2_3_5_11", (2, 3, 5, 11), (3, 2, 4, 10)),  # G=620, C0=1279, [620,659] (40 ints)
    ]

    for name, ps, ns in part_a_cases:
        k = len(ps)
        M, gens = generators_from_ps(ps)
        sum_a = 0
        C0 = 0
        thresh_ok = pairwise_coprime(ps)
        for j in range(k):
            sum_a = sum_a + gens[j]
            C0 = C0 + ns[j] * gens[j]
            if ns[j] < ps[j] - 1:
                thresh_ok = False
        Gk = (k - 1) * M - sum_a + 1
        hi = C0 - Gk
        all_ok = thresh_ok and (C0 >= 2 * Gk)
        s0 = subset_sums_k(gens, ns)
        cnt = 0
        for x in range(Gk, hi + 1):
            cnt = cnt + 1
            w = crt_construct_k(ps, gens, M, ns, x)
            if (x not in s0) or (w is None):
                all_ok = False
        if all_ok:
            frob_cases = frob_cases + 1
            win_ints = win_ints + cnt
        record(
            name,
            all_ok,
            "k=" + str(k) + " ps=" + str(ps) + " n=" + str(ns)
            + " G=" + str(Gk) + " C0=" + str(C0)
            + " win=[" + str(Gk) + "," + str(hi) + "] len=" + str(cnt),
        )

    # Part A2: k = 5 constructive CRT endpoint verification (M=2310, G_5=7614)
    # ps=(2,3,5,7,11): gens=(1155,770,462,330,210), sum=2927, G5=4*2310-2927+1=6314
    ps5 = (2, 3, 5, 7, 11)
    M5, g5 = generators_from_ps(ps5)
    ns5 = (3, 2, 4, 6, 10)  # n1=3 (2 more than p1-1=1) gives C0 = 3*1155+2*770+4*462+6*330+10*210 = 10933
    sum_g5 = 0
    C0_5 = 0
    for j in range(5):
        sum_g5 = sum_g5 + g5[j]
        C0_5 = C0_5 + ns5[j] * g5[j]
    # Wait: ensure C0_5 >= 2*G5 by using ns5 = (5, 2, 4, 6, 10)
    ns5 = (5, 2, 4, 6, 10)
    C0_5 = 0
    for j in range(5):
        C0_5 = C0_5 + ns5[j] * g5[j]
    G5 = 4 * M5 - sum_g5 + 1
    k5_ok = pairwise_coprime(ps5) and (C0_5 >= 2 * G5)
    w_lo = crt_construct_k(ps5, g5, M5, ns5, G5)
    w_mid = crt_construct_k(ps5, g5, M5, ns5, int_div(G5 + (C0_5 - G5), 2))
    w_hi = crt_construct_k(ps5, g5, M5, ns5, C0_5 - G5)
    if (w_lo is None) or (w_mid is None) or (w_hi is None):
        k5_ok = False
    if k5_ok:
        frob_cases = frob_cases + 1
        win_ints = win_ints + 3
    record(
        "k5_2_3_5_7_11_endpoints",
        k5_ok,
        "k=5 G5=" + str(G5) + " C0=" + str(C0_5)
        + " win=[" + str(G5) + "," + str(C0_5 - G5) + "] endpoints=3",
    )

    # Part B: Corollary 1 — O(k) Zero-Gap Attainment in Multi-Slot Jump-Peel
    part_b_cases = [
        ("jp_k2_m20_A6", (3, 5), (2, 4), 20, 6),                   # d_req=14 in [8,22]
        ("jp_k3_m48_A10", (2, 3, 5), (2, 2, 4), 48, 10),           # d_req=38 in [30,44]
        ("jp_k4_2357_m410_A10", (2, 3, 5, 7), (3, 2, 4, 6), 410, 10),   # d_req=400 in [384,419]
        ("jp_k4_2357_m430_A12", (2, 3, 5, 7), (1, 5, 4, 6), 430, 12),   # d_req=418 in [384,419]
        ("jp_k4_23511_m660_A15", (2, 3, 5, 11), (3, 2, 4, 10), 660, 15), # d_req=645 in [620,659]
        ("jp_k5_m6400_A50", (2, 3, 5, 7, 11), (5, 2, 4, 6, 10), 6400, 50), # d_req=6350 in [6314,6929]
    ]
    for name, ps, ns, mr, A in part_b_cases:
        k = len(ps)
        M, gens = generators_from_ps(ps)
        sum_a = 0
        C0 = 0
        for j in range(k):
            sum_a = sum_a + gens[j]
            C0 = C0 + ns[j] * gens[j]
        Gk = (k - 1) * M - sum_a + 1
        d_req = mr - A
        in_win = (Gk <= d_req <= C0 - Gk)
        w = crt_construct_k(ps, gens, M, ns, d_req)
        ok = in_win and (w is not None)
        if ok:
            jp_zero_gap = jp_zero_gap + 1
        record(
            name,
            ok,
            "k=" + str(k) + " d_req=" + str(d_req)
            + " win=[" + str(Gk) + "," + str(C0 - Gk) + "] witness=" + str(w),
        )

    # Part C: Theorem 2 — Exact Sharpness (Left boundary G_k-1 and n_j = p_j - 2)
    # 1. Left boundary G_k - 1 unrepresentable
    for name, ps, ns in [
        ("sharp_gm1_k4_2357", (2, 3, 5, 7), (3, 2, 4, 6)),
        ("sharp_gm1_k3_235", (2, 3, 5), (5, 3, 2)),
    ]:
        k = len(ps)
        M, gens = generators_from_ps(ps)
        sum_a = 0
        for a in gens:
            sum_a = sum_a + a
        Gk = (k - 1) * M - sum_a + 1
        # Check via exact CRT absence (cannot reach G_k - 1)
        w_gm1 = crt_construct_k(ps, gens, M, ns, Gk - 1)
        s0 = subset_sums_k(gens, ns)
        missing = ((Gk - 1) not in s0) and (w_gm1 is None)
        if neg and name == "sharp_gm1_k4_2357":
            missing = False  # injected negative control error 1
        if missing:
            sharp_holes = sharp_holes + 1
        record(name, missing, "k=" + str(k) + " G-1=" + str(Gk - 1) + " missing=" + str(missing))

    # 2. Dropping n_j = p_j - 2 exposes exact forbidden residue class i_{0,j} = p_j - 1
    sharp_drop = [
        ("sharp_drop_k4_2357_n3", (2, 3, 5, 7), (5, 2, 3, 6)),  # drop n3=5-2=3
        ("sharp_drop_k4_2357_n2", (2, 3, 5, 7), (5, 1, 4, 6)),  # drop n2=3-2=1
        ("sharp_drop_k3_235_n3", (2, 3, 5), (2, 3, 3)),         # drop n3=5-2=3
    ]
    for name, ps, ns in sharp_drop:
        k = len(ps)
        M, gens = generators_from_ps(ps)
        sum_a = 0
        C0 = 0
        for j in range(k):
            sum_a = sum_a + gens[j]
            C0 = C0 + ns[j] * gens[j]
        Gk = (k - 1) * M - sum_a + 1
        s0 = subset_sums_k(gens, ns)
        first_hole = None
        for x in range(Gk, C0 - Gk + 1):
            if x not in s0:
                first_hole = x
                break
        ok = (first_hole is not None)
        if neg and name == "sharp_drop_k4_2357_n3":
            ok = False  # injected negative control error 2
        if ok:
            sharp_holes = sharp_holes + 1
        record(
            name,
            ok,
            "k=" + str(k) + " n=" + str(ns)
            + " win=[" + str(Gk) + "," + str(C0 - Gk) + "]"
            + " first_hole=" + str(first_hole),
        )

    print(
        "SUMMARY PASSED=" + str(passed)
        + " FAILED=" + str(failed)
        + " FROB_CASES=" + str(frob_cases)
        + " WIN_INTS=" + str(win_ints)
        + " JP_ZERO_GAP=" + str(jp_zero_gap)
        + " SHARP_HOLES=" + str(sharp_holes)
    )
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
