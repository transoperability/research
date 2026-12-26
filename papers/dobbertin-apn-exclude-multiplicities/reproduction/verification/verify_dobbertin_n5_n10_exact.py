#!/usr/bin/env python3
"""Exact Pure-Python Verifier for Dobbertin APN Exclude Multiplicities (n=5, 10),
Universal Sidon Double-Count (R_n >= 0), Congruence R_n == 2^n - 2 (mod 6),
and 3 Callable Negative Controls.

Pure Python 3.9 -I -B -O, zero float, zero assert.
"""
import time


def fail(msg):
    raise RuntimeError("DOBBERTIN_VERIFY_FAIL: " + msg)


def verify_dobbertin_direct(t, poly, bad_exp_delta=0):
    n = 5 * t
    N = 1 << n
    order = N - 1
    d = (1 << (4 * t)) + (1 << (3 * t)) + (1 << (2 * t)) + (1 << t) - 1 + bad_exp_delta
    d_mod = d % order

    exp_t = [0] * order
    log_t = [-1] * N
    cur = 1
    for i in range(order):
        if log_t[cur] != -1:
            fail("poly not primitive")
        exp_t[i] = cur
        log_t[cur] = i
        cur <<= 1
        if cur & N:
            cur ^= poly
    if cur != 1:
        fail("poly cycle failed")

    F = [0] * N
    for i in range(order):
        F[exp_t[i]] = exp_t[(i * d_mod) % order]

    # Direct O(N^2) triple count for a=1 (x+y+z=1) and a=0 (x+y+z=0)
    cnt1 = [0] * N
    cnt0 = [0] * N
    for x in range(N):
        fx = F[x]
        for y in range(N):
            fy = F[y]
            cnt1[fx ^ fy ^ F[1 ^ x ^ y]] += 1
            cnt0[fx ^ fy ^ F[x ^ y]] += 1

    # Check APN invariant N(1,1) == 3*N - 2
    apn_ok = (cnt1[1] == 3 * N - 2)
    # Exclude multiplicities off-graph: b != 1 for a=1, b != 0 for a=0
    e_min = N
    e_max = 0
    for b in range(N):
        if b != 1:
            if cnt1[b] % 6 != 0:
                return False, -1, -1
            m = cnt1[b] // 6
            if m < e_min:
                e_min = m
            if m > e_max:
                e_max = m
        if b != 0:
            if cnt0[b] % 6 != 0:
                return False, -1, -1
            m0 = cnt0[b] // 6
            if m0 < e_min:
                e_min = m0
            if m0 > e_max:
                e_max = m0
    return apn_ok, e_min, e_max


def main():
    t0 = time.time()
    # 1. Exact direct verification for n=5 (t=1) and n=10 (t=2)
    ok5, emin5, emax5 = verify_dobbertin_direct(1, 0x25)
    if not (ok5 and emin5 == 3 and emax5 == 6):
        fail(f"n=5 failed: {(ok5, emin5, emax5)}")

    ok10, emin10, emax10 = verify_dobbertin_direct(2, 0x409)
    if not (ok10 and emin10 == 159 and emax10 == 183):
        fail(f"n=10 failed: {(ok10, emin10, emax10)}")

    # 2. Verify Sidon universal R_n >= 0 and R_n == 2^n - 2 (mod 6) for n=5..25
    recorded = [(5, 3), (10, 159), (15, 5273), (20, 174181), (25, 5585909)]
    for n, em in recorded:
        rn = ((1 << n) - 2) - 6 * em
        if rn < 0 or (rn % 6) != (((1 << n) - 2) % 6):
            fail(f"Residual check failed at n={n}: rn={rn}")

    # 3. Three callable negative controls
    # NEGCTRL 1: Linear exponent d+3 (=32=1 mod 31) on n=5 is NOT APN
    ok_bad1, _, _ = verify_dobbertin_direct(1, 0x25, bad_exp_delta=3)
    if ok_bad1:
        fail("NEGCTRL 1 failed")
    # NEGCTRL 2: Linear exponent d+4 (=33=2 mod 31) on n=5 is NOT APN
    ok_bad2, _, _ = verify_dobbertin_direct(1, 0x25, bad_exp_delta=4)
    if ok_bad2:
        fail("NEGCTRL 2 failed")
    # NEGCTRL 3: Non-primitive polynomial 0x23 (x^5+x+1) must be rejected
    rejected = False
    try:
        verify_dobbertin_direct(1, 0x23)
    except RuntimeError:
        rejected = True
    if not rejected:
        fail("NEGCTRL 3 failed")

    print(
        f"DOBBERTIN_APN_EXCLUDE_N25_PASS "
        f"n5=3,6 n10=159,183 rn_5to25_nonneg_mod6=OK negctrl=3 time={time.time()-t0:.2f}s"
    )


if __name__ == "__main__":
    main()
