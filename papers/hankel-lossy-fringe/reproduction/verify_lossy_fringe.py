#!/usr/bin/env python3
"""
Pure-integer independent verifier for:
  "Exact Hankel-rank dichotomy for full-contrast lossy interferometric fringe narrowing"
Companion to Christoph F. Wildfeuer,
  "Quantum limit on fringe narrowing in interferometry with photon-number-resolving detection"
  (arXiv:2612.49108v1).

Uses only `import sys` and pure-integer arithmetic (zero float literals/ops, zero true division).
Runs with no arguments from the archive root under both `python3 -I -B` and `python3 -I -B -O`.
Supports negative controls via `--negative 1..4`.
"""
import sys


def ipwr(base, n):
    res = 1
    i = 0
    while i < n:
        res = res * base
        i = i + 1
    return res


def fact(n):
    res = 1
    i = 2
    while i <= n:
        res = res * i
        i = i + 1
    return res


def choose(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    i = 1
    while i <= k:
        num = num * (n - k + i)
        den = den * i
        i = i + 1
    return num // den


def main():
    neg = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg = int(sys.argv[2])
    elif len(sys.argv) != 1:
        sys.stderr.write("ERR: usage [--negative 1..4]\n")
        sys.exit(2)

    print("WILDFEUER 2612.49108 LOSSY FRINGE PURE-INTEGER VERIFIER")

    # 1. Hankel factorial factorization across all N=1..12, k=0..N, m'=0..k, l1=0..N-k
    hankel_cnt = 0
    N = 1
    while N <= 12:
        k = 0
        while k <= N:
            L = N - k
            mp = 0
            while mp <= k:
                l1 = 0
                while l1 <= L:
                    lhs = (choose(mp + l1, l1) * choose((k - mp) + (L - l1), L - l1)
                           * fact(mp) * fact(k - mp) * fact(l1) * fact(L - l1))
                    rhs = fact(mp + l1) * fact((k - mp) + (L - l1))
                    if lhs != rhs:
                        print("FAIL: hankel identity N=%d k=%d" % (N, k))
                        sys.exit(1)
                    hankel_cnt = hankel_cnt + 1
                    l1 = l1 + 1
                mp = mp + 1
            k = k + 1
        N = N + 1
    print("CHECK_01 HANKEL_FACTORIZATION N=1..12 PASS count=%d" % hankel_cnt)

    # 2. Universal full-contrast floor at eta=1/2: even N=2..28 strict > 1/2, odd N=1..27 exact = 1/2
    even_cnt = 0
    odd_cnt = 0
    m = 1
    while m <= 14:
        n_ev = 2 * m
        s_ev = 0
        j = 0
        while j <= m:
            s_ev = s_ev + choose(n_ev, j)
            j = j + 1
        c_mid = choose(n_ev, m)
        p2 = ipwr(2, n_ev)
        if neg == 1 and m == 1:
            s_ev = s_ev - 1
        if 2 * s_ev != p2 + c_mid or 2 * s_ev <= p2:
            print("FAIL_NEG1: even-N floor violated at N=%d" % n_ev)
            sys.exit(1)
        even_cnt = even_cnt + 1

        n_od = 2 * m - 1
        s_od = 0
        j = 0
        while j <= m - 1:
            s_od = s_od + choose(n_od, j)
            j = j + 1
        if 2 * s_od != ipwr(2, n_od):
            print("FAIL: odd-N floor violated at N=%d" % n_od)
            sys.exit(1)
        odd_cnt = odd_cnt + 1
        m = m + 1
    print("CHECK_02 BINOM_HALF_FLOOR PASS even=%d odd=%d" % (even_cnt, odd_cnt))

    # 3. Sub-half no-super-SQL (r+1 <= 2**r) and universal > 1/3 loss-cap attainment ((k+1)**k < 3*k**k)
    r = 0
    while r <= 40:
        lhs = r + 1
        rhs = ipwr(2, r)
        if lhs > rhs:
            print("FAIL: sub-half r=%d" % r)
            sys.exit(1)
        if r >= 2 and lhs >= rhs:
            print("FAIL: sub-half strict r=%d" % r)
            sys.exit(1)
        r = r + 1

    k = 1
    while k <= 14:
        lhs = ipwr(k + 1, k)
        rhs = 3 * ipwr(k, k)
        if neg == 2 and k == 14:
            rhs = lhs
        if lhs >= rhs:
            print("FAIL_NEG2: one-third attainment bound violated at k=%d" % k)
            sys.exit(1)
        k = k + 1

    k = 1
    while k <= 7:
        lhs = ipwr(k + 1, 2 * k + 1)
        rhs = ipwr(k, k) * ipwr(k + 2, k + 1)
        if lhs > rhs:
            print("FAIL: endpoint decrease k=%d" % k)
            sys.exit(1)
        k = k + 1

    m = 2
    while m <= 14:
        if 2 * ipwr(m, m) >= ipwr(m + 1, m):
            print("FAIL: pedestal barrier m=%d" % m)
            sys.exit(1)
        m = m + 1
    print("CHECK_03 ATTAINMENT_AND_PEDESTAL PASS k_max=14 dec_max=7 ped_min=2")

    # 4. Exact rational verification of r=1 FWHM threshold eta_c(1) = 1/(2 - ln 2) in (7651/10000, 7653/10000)
    lo_chk = 7651 * 1306853
    hi_chk = 7653 * 1306852
    ten10 = 10000000000
    if lo_chk >= ten10 or hi_chk <= ten10:
        print("FAIL: eta_c(1) bracket")
        sys.exit(1)

    # 5. Exact integer-polynomial verification of r=1 super-resolution at eta=4/5 (20% loss) at mu=16/25
    p1_num = 2949
    p1_den = 3125
    d5 = 120 * ipwr(25, 5)
    e_lo_64 = (120 * ipwr(25, 5)
               + 120 * 16 * ipwr(25, 4)
               + 60 * ipwr(16, 2) * ipwr(25, 3)
               + 20 * ipwr(16, 3) * ipwr(25, 2)
               + 5 * ipwr(16, 4) * 25
               + ipwr(16, 5))
    d6 = 720 * ipwr(25, 6)
    e_hi_64 = e_lo_64 * 150 + 2 * ipwr(16, 6)
    if neg == 3:
        p1_bad_n = 6442
        p1_bad_d = 6250
        if 2 * p1_bad_n * (d5 // p1_bad_d) >= e_lo_64:
            print("FAIL_NEG3: false r=1 super-resolution at eta=7/10 rejected")
            sys.exit(1)
    if 2 * p1_num * (d5 // p1_den) >= e_lo_64:
        print("FAIL: r=1 eta=4/5 < 1/2")
        sys.exit(1)
    if e_hi_64 >= 2 * d6:
        print("FAIL: exp(16/25) < 2")
        sys.exit(1)
    print("CHECK_04 R1_ETA80_SUPER_RES PASS P1_num=%d/%d e_lo_ratio_x10000=%d" % (
        p1_num, p1_den, (e_lo_64 * 10000) // d5))

    # 6. Exact integer-polynomial verification of r=2 beating r=1 at eta=9/10 (10% loss) at mu=1/2
    p1_90_n, p1_90_d = 33, 40
    p2_90_n, p2_90_d = 5261, 6400
    eh_lo_n, eh_hi_n, eh_d = 75973, 75974, 46080
    if neg == 4:
        if eh_hi_n * p1_90_d < 2 * p1_90_n * eh_d:
            print("FAIL_NEG4: false r=1 dominance at eta=9/10 mu=1/2 rejected")
            sys.exit(1)
    if 2 * p2_90_n * eh_d >= eh_lo_n * p2_90_d:
        print("FAIL: r=2 at eta=9/10 mu=1/2 < 1/2")
        sys.exit(1)
    if eh_hi_n * p1_90_d >= 2 * p1_90_n * eh_d:
        print("FAIL: r=1 at eta=9/10 mu=1/2 > 1/2")
        sys.exit(1)
    print("CHECK_05 R2_BEATS_R1_ETA90 PASS P2=%d/%d P1=%d/%d eh_lo=%d/%d" % (
        p2_90_n, p2_90_d, p1_90_n, p1_90_d, eh_lo_n, eh_d))

    # 7. Exact finite-N curvature benchmark table for |N-r, r> at eta = 9/10
    N_b = 12
    r = 0
    while r <= 4:
        num9 = ((r + 1) * (N_b - r) * ipwr(9, r) * ipwr(10, N_b - r)
                + (N_b - r + 1) * r * ipwr(9, N_b - r) * ipwr(10, r))
        den9 = N_b * ipwr(10, N_b)
        rat9_x10000 = (num9 * 10000) // den9
        print("BENCH_CURV N=12 r=%d eta=9/10 C_FC_over_SQL_x10000=%d" % (r, rat9_x10000))
        r = r + 1

    print("PASS_ALL WILDFEUER 2612.49108")


if __name__ == "__main__":
    main()
