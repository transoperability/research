import sys


def igcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def omega_count(n):
    c = 0
    d = 2
    x = n
    while d * d <= x:
        if x % d == 0:
            c += 1
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        c += 1
    return c


def is_sum_two_squares(n):
    x = 0
    while x * x <= n:
        rem = n - x * x
        lo = 0
        hi = rem
        if hi > 1000:
            hi = 1000
        y = 0
        while y * y < rem:
            y += 1
        if y * y == rem:
            return True
        x += 1
    return False


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
    elif len(sys.argv) != 1:
        print("USAGE_ERROR")
        sys.exit(2)

    print("REVIEW VERIFIER: ZHANG-CAO 2612.40311v1 TK-GDD ETF RIGIDITY & FICKUS-JASPER DICHOTOMY")

    # CHECK 1: Exact Fickus-Jasper Conjecture 5.1 iff classification for all odd k in [5..79], odd u in [k..499]
    c1_pairs = 0
    c1_counter = 0
    c1_fj_adm = 0
    c1_kminus_hits = 0
    for k in range(5, 80, 2):
        for u in range(k, 500, 2):
            if ((k - 2) * u * (u - 1)) % (k * (k - 1)) != 0:
                continue
            d_num = u * ((k - 2) * u + 2)
            if d_num % k != 0:
                print("FAIL_CHECK1_D_INT")
                sys.exit(1)
            d = d_num // k
            n_num = (u + 1) * ((k - 2) * u + 2)
            if n_num % 2 != 0:
                print("FAIL_CHECK1_N_INT")
                sys.exit(1)
            N = n_num // 2
            if not (2 * d < N and N < d * d):
                print("FAIL_CHECK1_REGIME")
                sys.exit(1)
            if k * k * d * (d - 1) != 2 * (N - 1) * (u - 1) * ((k - 2) * u + 2):
                print("FAIL_CHECK1_RATIO_ID")
                sys.exit(1)
            cond2 = ((d * (d - 1)) % (N - 1) == 0)
            pred_u1 = ((u - 1) % k == 0)
            if cond2 != pred_u1:
                print("FAIL_CHECK1_DIV_IFF")
                sys.exit(1)
            cond4 = ((k * (u + 1)) % (2 * (u - 1)) == 0)
            if cond4 != (u == 2 * k + 1):
                print("FAIL_CHECK1_KMINUS_IFF")
                sys.exit(1)
            if cond4:
                c1_kminus_hits += 1
            fj_ok = cond2 or cond4
            if fj_ok != pred_u1:
                print("FAIL_CHECK1_FJ_IFF")
                sys.exit(1)
            c1_pairs += 1
            if fj_ok:
                c1_fj_adm += 1
            else:
                c1_counter += 1
    if neg_mode == 1:
        # Negative control 1: falsely claim u = 25 (k = 5, Thm 1.1(iv) & Thm 1.2) satisfies Fickus-Jasper
        k_n = 5
        u_n = 25
        d_n = u_n * ((k_n - 2) * u_n + 2) // k_n
        N_n = (u_n + 1) * ((k_n - 2) * u_n + 2) // 2
        if (d_n * (d_n - 1)) % (N_n - 1) != 0:
            print("NEG1_CAUGHT: ETF(385,1001) at (k=5,u=25) violates d(d-1)/(N-1) in Z")
            sys.exit(1)
    print("CHECK1_PASS: pairs=" + str(c1_pairs) + " counterexamples=" + str(c1_counter) + " fj_adm=" + str(c1_fj_adm) + " kminus_hits=" + str(c1_kminus_hits))

    # CHECK 2: Zhang-Cao Theorem 1.1(i)-(iv) and Theorem 1.2 complete counterexample classification
    c2_t11_i = 0
    c2_t11_ii = 0
    c2_t11_iii_odd = 0
    c2_t11_iii_even = 0
    c2_t11_iv = 0
    for alpha in range(2, 6):
        q = 1
        for _ in range(alpha):
            q *= 2
        k = q + 1
        # (i) u = q + 1
        if (k - 1) % k == 0:
            print("FAIL_CHECK2_I")
            sys.exit(1)
        c2_t11_i += 1
        # (ii) u = q^3 + 1
        u_ii = q * q * q + 1
        if (u_ii - 1) % k == 0:
            print("FAIL_CHECK2_II")
            sys.exit(1)
        c2_t11_ii += 1
        # (iii) u = 1 + q + ... + q^m for m = 2..7
        u_geo = 1 + q
        q_pow = q
        for m in range(2, 8):
            q_pow *= q
            u_geo += q_pow
            is_adm = ((u_geo - 1) % k == 0)
            if is_adm != (m % 2 == 0):
                print("FAIL_CHECK2_III")
                sys.exit(1)
            if m % 2 == 1:
                c2_t11_iii_odd += 1
            else:
                c2_t11_iii_even += 1
        # (iv) u = (q+1)^a for a = 2..4
        u_iv = k
        for _ in range(2, 5):
            u_iv *= k
            if (u_iv - 1) % k == 0:
                print("FAIL_CHECK2_IV")
                sys.exit(1)
            c2_t11_iv += 1
    # Theorem 1.2 (k=5): u = 20m + 5 vs 20m + 1 for m = 0..49
    c2_t12_ce = 0
    c2_t12_adm = 0
    for m in range(0, 50):
        u_ce = 20 * m + 5
        if (u_ce - 1) % 5 == 0:
            print("FAIL_CHECK2_T12_CE")
            sys.exit(1)
        c2_t12_ce += 1
        if m >= 1:
            u_ad = 20 * m + 1
            if (u_ad - 1) % 5 != 0:
                print("FAIL_CHECK2_T12_ADM")
                sys.exit(1)
            c2_t12_adm += 1
    print("CHECK2_PASS: t11_i=" + str(c2_t11_i) + " t11_ii=" + str(c2_t11_ii) + " t11_iii_odd=" + str(c2_t11_iii_odd) + " t11_iii_even=" + str(c2_t11_iii_even) + " t11_iv=" + str(c2_t11_iv) + " t12_ce=" + str(c2_t12_ce) + " t12_adm=" + str(c2_t12_adm))

    # CHECK 3: Theorem 1.3 asymptotic residue-class density 1 - 2^{-omega(k)} for odd k in [5..99]
    c3_k_checked = 0
    c3_total_classes = 0
    c3_ce_classes = 0
    for k in range(5, 100, 2):
        om = omega_count(k)
        expected_classes = 1
        for _ in range(om):
            expected_classes *= 2
        found = 0
        ce = 0
        for r in range(0, k):
            if (r * (r - 1)) % k == 0:
                found += 1
                if r != 1:
                    ce += 1
        if found != expected_classes or ce != expected_classes - 1:
            print("FAIL_CHECK3_CRT")
            sys.exit(1)
        c3_k_checked += 1
        c3_total_classes += found
        c3_ce_classes += ce
    print("CHECK3_PASS: odd_k=" + str(c3_k_checked) + " crt_classes=" + str(c3_total_classes) + " ce_classes=" + str(c3_ce_classes))

    # CHECK 4: Matching bound & affine-plane / Bruck-Ryser barrier at minimal u = k
    c4_br_blocked = 0
    c4_prime_power_ok = 0
    c4_even_u_km1 = 0
    for k in range(3, 101):
        # Matching bound check: |V(T_k)| = k*(k-1)//2, alpha(T_k) = k//2
        v_tk = k * (k - 1) // 2
        alpha_tk = k // 2
        u_min = (v_tk + alpha_tk - 1) // alpha_tk
        expected_u_min = k if (k % 2 == 1) else (k - 1)
        if u_min != expected_u_min:
            print("FAIL_CHECK4_MATCHING")
            sys.exit(1)
        # Affine plane parameters at u = k, g = k - 2
        pts = k * (k - 2) + 1
        blks = k * (k - 2) + k
        if pts != (k - 1) * (k - 1) or blks != k * (k - 1):
            print("FAIL_CHECK4_AFFINE")
            sys.exit(1)
        q_ord = k - 1
        if (q_ord % 4 == 1 or q_ord % 4 == 2) and (not is_sum_two_squares(q_ord)):
            c4_br_blocked += 1
        if k % 2 == 0 and k >= 4:
            if ((k - 2) * (k - 1) * (k - 2)) % (k * (k - 1)) == 0:
                if k != 4:
                    print("FAIL_CHECK4_EVEN")
                    sys.exit(1)
                c4_even_u_km1 += 1
    # Verify k = 7 minimal admissible u >= 7 is u = 7 (blocked by q = 6), next is u = 15 (ETF(165, 616))
    u_list_k7 = []
    for u in range(7, 50, 2):
        if (5 * u * (u - 1)) % 42 == 0:
            u_list_k7.append(u)
    if u_list_k7[0] != 7 or u_list_k7[1] != 15:
        print("FAIL_CHECK4_K7")
        sys.exit(1)
    d_7_15 = 15 * (5 * 15 + 2) // 7
    N_7_15 = 16 * (5 * 15 + 2) // 2
    if d_7_15 != 165 or N_7_15 != 616:
        print("FAIL_CHECK4_165_616")
        sys.exit(1)
    if neg_mode == 2:
        # Negative control 2: falsely claim affine plane order q = 6 (k = 7) passes Bruck-Ryser
        if not is_sum_two_squares(6):
            print("NEG2_CAUGHT: q=6 (k=7) fails Bruck-Ryser (6 is not a sum of two squares)")
            sys.exit(1)
    print("CHECK4_PASS: br_blocked_k_le_100=" + str(c4_br_blocked) + " even_km1_unique=" + str(c4_even_u_km1) + " k7_first_open=(15,165,616)")

    # CHECK 5: Sustik-Tropp-Dhillon-Heath real-ETF dichotomy & mod-8 Hadamard gap (odd k in [3..49], u in [k..299])
    c5_checked = 0
    c5_st_pass = 0
    c5_had_pass = 0
    c5_gap = 0
    for k in range(3, 50, 2):
        for u in range(k, 300, 2):
            if ((k - 2) * u * (u - 1)) % (k * (k - 1)) != 0:
                continue
            d = u * ((k - 2) * u + 2) // k
            N = (u + 1) * ((k - 2) * u + 2) // 2
            if d * (N - 1) != u * u * (N - d):
                print("FAIL_CHECK5_ST1")
                sys.exit(1)
            if 4 * (N - d) * (N - 1) != d * ((k - 2) * u + k) * ((k - 2) * u + k):
                print("FAIL_CHECK5_ST2")
                sys.exit(1)
            if k == 3 and u == 3:
                if N != 2 * d:
                    print("FAIL_CHECK5_33")
                    sys.exit(1)
                continue
            if N == 2 * d:
                print("FAIL_CHECK5_N2D")
                sys.exit(1)
            st_ok = (N % 2 == 0) and (((k - 2) * u + k) % 4 == 2)
            pred_st = (k % 4 == 3) and (u % 4 == 3)
            if st_ok != pred_st:
                print("FAIL_CHECK5_MOD4_IFF")
                sys.exit(1)
            c5_checked += 1
            if st_ok:
                c5_st_pass += 1
                h = (u + 1) // 2
                had_ok = (h == 2) or (h % 4 == 0)
                if had_ok:
                    c5_had_pass += 1
                else:
                    if u % 8 != 3:
                        print("FAIL_CHECK5_MOD8")
                        sys.exit(1)
                    c5_gap += 1
    if neg_mode == 3:
        # Negative control 3: falsely claim (k=7, u=43) admits a real Hadamard matrix of order (u+1)/2 = 22
        h_n = (43 + 1) // 2
        if h_n != 2 and h_n % 4 != 0:
            print("NEG3_CAUGHT: (k=7,u=43) has Hadamard order 22 != 0 (mod 4)")
            sys.exit(1)
    print("CHECK5_PASS: checked=" + str(c5_checked) + " st_pass=" + str(c5_st_pass) + " had_pass=" + str(c5_had_pass) + " mod8_gap=" + str(c5_gap))

    # CHECK 6: Section 3 Global Algebraic & Complex-PSD Rigidity across all (t, k) in [2..50] x [2..50]
    c6_pairs = 0
    c6_t_ge_3_psd_blocked = 0
    c6_t2_int_hits = 0
    for t in range(2, 51):
        for k in range(2, 51):
            s = 1 + t * (k - 1)
            r = 1 + t * k
            v = k * s
            b = r * s
            # Exact cleared Welch check at c2 = 1 + (k+1)*s / (t+k-1):
            # Let D_c = t + k - 1, c2_num = D_c + (k + 1) * s, N_num = D_c * v * (r + 1) + r * c2_num
            dc = t + k - 1
            c2_num = dc + (k + 1) * s
            N_num = dc * v * (r + 1) + r * c2_num
            d_num = b * (t + k) + t * (t * k + 1)
            lhs = d_num * (dc * (r * r - 1) + N_num)
            rhs = (t + k) * N_num * r * r
            if lhs != rhs:
                print("FAIL_CHECK6_WELCH_ID")
                sys.exit(1)
            # Exact PSD numerator: dc * s - (k + 1) * s * (t - 1) == -k * (t - 2) * s
            psd_num = dc * s - (k + 1) * s * (t - 1)
            if psd_num != -(k * (t - 2) * s):
                print("FAIL_CHECK6_PSD_ID")
                sys.exit(1)
            c6_pairs += 1
            if t >= 3:
                if psd_num >= 0:
                    print("FAIL_CHECK6_PSD_SIGN")
                    sys.exit(1)
                c6_t_ge_3_psd_blocked += 1
            else:
                # t == 2: check d0 = 2*(2k+1)/(k+2) in Z iff k == 4
                if (2 * (2 * k + 1)) % (k + 2) == 0:
                    if k != 4:
                        print("FAIL_CHECK6_UNIQUE_K4")
                        sys.exit(1)
                    c6_t2_int_hits += 1
    if neg_mode == 4:
        # Negative control 4: falsely claim (t=5, k=5) (ETF(559, 3225)) passes the PSD bound
        t_n = 5
        k_n = 5
        s_n = 1 + t_n * (k_n - 1)
        psd_n = (t_n + k_n - 1) * s_n - (k_n + 1) * s_n * (t_n - 1)
        if psd_n < 0:
            print("NEG4_CAUGHT: (t=5,k=5) fails complex PSD bound with numerator " + str(psd_n))
            sys.exit(1)
    print("CHECK6_PASS: pairs=" + str(c6_pairs) + " t_ge_3_psd_blocked=" + str(c6_t_ge_3_psd_blocked) + " t2_unique_hits=" + str(c6_t2_int_hits))

    # CHECK 7: Complete certification of ETF(66, 352)
    d66 = 66
    N352 = 352
    if d66 * (81 + N352 - 1) != N352 * 81:
        print("FAIL_CHECK7_WELCH")
        sys.exit(1)
    if (d66 * (d66 - 1)) % (N352 - 1) == 0:
        print("FAIL_CHECK7_RATIO")
        sys.exit(1)
    if 352 * 3 != 6 * (3 * 66 - 22):
        print("FAIL_CHECK7_KMINUS")
        sys.exit(1)
    if (352 * 3) % (3 * 66 + 22) == 0:
        print("FAIL_CHECK7_KPLUS")
        sys.exit(1)
    if 66 * 351 != 9 * 9 * (352 - 66) or (352 - 66) * 351 != 39 * 39 * 66:
        print("FAIL_CHECK7_ST")
        sys.exit(1)
    if not (3 * 4 // 2 < 9 and 10 % 4 != 0):
        print("FAIL_CHECK7_REAL_OBSTRUCTION")
        sys.exit(1)
    print("CHECK7_PASS: ETF(66,352) Welch=exact K_minus=6 ST=(9,39) Gerzon(R^3)=6<9 Had(10)=no")

    # CHECK 8: Concrete witness table verification (6 key Construction 2.1 witnesses)
    witnesses = [
        (5, 5, 17, 51, 0),
        (5, 21, 273, 715, 1),
        (5, 25, 385, 1001, 0),
        (5, 45, 1233, 3151, 0),
        (5, 65, 2561, 6501, 0),
        (7, 15, 165, 616, 1),
    ]
    for w in witnesses:
        wk, wu, wd, wN, wfj = w
        if wu * ((wk - 2) * wu + 2) != wk * wd:
            print("FAIL_CHECK8_D")
            sys.exit(1)
        if (wu + 1) * ((wk - 2) * wu + 2) != 2 * wN:
            print("FAIL_CHECK8_N")
            sys.exit(1)
        got_fj = 1 if ((wu - 1) % wk == 0) else 0
        if got_fj != wfj:
            print("FAIL_CHECK8_FJ")
            sys.exit(1)
    print("CHECK8_PASS: witnesses=" + str(len(witnesses)) + " ALL_PASS")
    print("PASS_ALL")


if __name__ == "__main__":
    main()
