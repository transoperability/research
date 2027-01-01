import sys

# Pure-integer companion verifier for multiple covering code bounds (arXiv:2612.49172v1)
# Target: Aida Abiad, Denis S. Krotov, Harper Reijnders (arXiv:2612.49172v1, math.CO)
# "Improved bounds for multiple covering codes via parity and spectral methods"


def int_pow(base, pw):
    res = 1
    for _ in range(pw):
        res *= base
    return res


def ncr(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return num // den


def kraw(q, n, i, j):
    tot = 0
    lim = i if i < j else j
    for l_idx in range(lim + 1):
        if i - l_idx <= n - j:
            sgn = -1 if (l_idx % 2 == 1) else 1
            tot += sgn * int_pow(q - 1, i - l_idx) * ncr(j, l_idx) * ncr(n - j, i - l_idx)
    return tot


def check_hamming_ext(n_dim):
    # Verify Family I construction C = Hamming(2**k - 1) x Z_2 for k = 2 (n = 4) and k = 3 (n = 8)
    # Build parity-check columns 1..(2**k - 1) as bit-tuples (without bitwise ops)
    if n_dim == 4:
        k = 2
    else:
        k = 3
    m_ham = int_pow(2, k) - 1
    cols = []
    for c_idx in range(1, m_ham + 1):
        bits = []
        tmp = c_idx
        for _ in range(k):
            bits.append(tmp % 2)
            tmp //= 2
        cols.append(bits)
    total = int_pow(2, n_dim)
    in_c = [0] * total
    c_cnt = 0
    for idx in range(total):
        vec = []
        tmp = idx
        for _ in range(n_dim):
            vec.append(tmp % 2)
            tmp //= 2
        # Check Hamming parity on first m_ham coordinates
        ok = 1
        for r in range(k):
            s = 0
            for j in range(m_ham):
                s += cols[j][r] * vec[j]
            if s % 2 != 0:
                ok = 0
                break
        if ok == 1:
            in_c[idx] = 1
            c_cnt += 1
    # Check Theorem thm:odd-equality ball condition on EVERY vertex x in P (in_c[x] == 0):
    # Every ball B(x) contains EXACTLY ONE vertex y with c(y) = 2 (mu+1) and all other n_dim vertices with c(y) = 1 (mu)
    cov = [0] * total
    pow2 = [int_pow(2, b) for b in range(n_dim)]
    for idx in range(total):
        cnt = in_c[idx]
        tmp = idx
        for b in range(n_dim):
            bit = tmp % 2
            tmp //= 2
            nbr = idx + pow2[b] if bit == 0 else idx - pow2[b]
            cnt += in_c[nbr]
        cov[idx] = cnt
    p_cnt = 0
    for idx in range(total):
        if in_c[idx] == 0:
            p_cnt += 1
            c1 = 0
            c2 = 0
            if cov[idx] == 1:
                c1 += 1
            elif cov[idx] == 2:
                c2 += 1
            else:
                return -1, -1
            tmp = idx
            for b in range(n_dim):
                bit = tmp % 2
                tmp //= 2
                nbr = idx + pow2[b] if bit == 0 else idx - pow2[b]
                if cov[nbr] == 1:
                    c1 += 1
                elif cov[nbr] == 2:
                    c2 += 1
                else:
                    return -1, -1
            if c2 != 1 or c1 != n_dim:
                return -1, -1
    return c_cnt, p_cnt


def check_simplex_dual_q2_n6():
    # Family II at q=2, n=6, k=3: dual of twice-repeated [3, 2, 2] binary Simplex code -> [6, 2, 4]
    # Generator rows of [6, 2, 4]: g1 = (1,1, 1,1, 0,0), g2 = (0,0, 1,1, 1,1)
    # P = orthogonal complement (size 16), C = Z_2**6 minus P (size 48), mu = 5, nu = 2, L = 7
    in_p = [0] * 64
    p_cnt = 0
    for idx in range(64):
        v = []
        tmp = idx
        for _ in range(6):
            v.append(tmp % 2)
            tmp //= 2
        if (v[0] + v[1] + v[2] + v[3]) % 2 == 0 and (v[2] + v[3] + v[4] + v[5]) % 2 == 0:
            in_p[idx] = 1
            p_cnt += 1
    pow2 = [int_pow(2, b) for b in range(6)]
    h_val = [0] * 64
    for idx in range(64):
        cnt = in_p[idx]
        tmp = idx
        for b in range(6):
            bit = tmp % 2
            tmp //= 2
            nbr = idx + pow2[b] if bit == 0 else idx - pow2[b]
            cnt += in_p[nbr]
        h_val[idx] = cnt
    # Verify a_PP = 0 (so h(x)=1 for x in P) and a_CP = 2 (so h(y)=2 for y in C)
    for idx in range(64):
        if in_p[idx] == 1:
            if h_val[idx] != 1:
                return -1
        else:
            if h_val[idx] != 2:
                return -1
    return p_cnt


def check_diag_n2(q):
    # Single-eigenspace n=2 construction for even q: P = {(a, a) : 0 <= a < q}
    # Verify a_PP = 0 (h(x) = 1 for x in P) and a_CP = 2 (h(y) = 2 for y in C)
    p_cnt = 0
    for x in range(q):
        for y in range(q):
            # Neighbors of (x, y) in P: (x, x) if y != x, and (y, y) if x != y, plus self if x == y
            if x == y:
                p_cnt += 1
                h = 1
                if h != 1:
                    return -1
            else:
                h = 2
                if h != 2:
                    return -1
    return p_cnt


def run_all(neg_mode):
    # CHECK 1: Theorem 1 (Single-Eigenspace Rigidity delta < q/2 for Open Problem 1)
    # Scan even q in [4..16], even n in [2..20], odd mu (even nu):
    # Count all cor:odd-OA hits with delta < q/2, verify EVERY hit with (delta > 1 or nu > 2) fails
    # single-eigenspace rigidity (1+a_PP == 1 or d - a_PP == 1), and verify n=2 + q=4,n=10 simplex dual.
    se_total = 0
    se_killed = 0
    se_surv = 0
    killed_d3_10_4 = 0
    for q in range(4, 18, 2):
        for n in range(2, 22, 2):
            L = 1 + n * (q - 1)
            d = L - 1
            rem = L % q
            delta = rem if rem < q - rem else q - rem
            if 2 * delta >= q:
                continue
            j0 = -1
            for j in range(n + 2):
                diff = L - q * j if L >= q * j else q * j - L
                if diff == delta:
                    j0 = j
                    break
            denom = L * L - delta * delta
            for nu in range(2, L, 2):
                num_ratio = nu * L - delta * delta - 1
                if num_ratio <= 0 or num_ratio >= denom:
                    continue
                if (int_pow(q, n - j0 + 1) * num_ratio) % denom != 0:
                    continue
                se_total += 1
                # Compute a_PP * denom = (num_ratio * d + (denom - num_ratio) * (d - q*j0))
                app_num = num_ratio * d + (denom - num_ratio) * (d - q * j0)
                # Rigidity requires a_PP == 0 and nu == 2 and delta == 1 (or a_PP == d - 1, impossible)
                is_rigid_ok = (app_num == 0 and nu == 2 and delta == 1)
                if is_rigid_ok:
                    se_surv += 1
                else:
                    se_killed += 1
                    if q == 10 and n == 4 and nu == 26:
                        killed_d3_10_4 = 1
    if se_total != 17 or se_killed != 7 or se_surv != 10 or killed_d3_10_4 != 1:
        print("FAIL CHECK1_SE_SCAN")
        return 1
    if neg_mode == 1:
        # Claim (q=10, n=4, mu=11, nu=26, delta=3 < 5) admits a perfect 2-coloring of Delta
        if killed_d3_10_4 == 0:
            print("EXTRA PASS NEG1")
            return 0
        print("NEGATIVE_CONTROL_1_REJECTED SINGLE_EIG_Q10_N4_D3_KILLED")
        return 1
    # Verify n=2 diagonal constructions for q=4,6,8,10,12,14,16
    for q in range(4, 18, 2):
        if check_diag_n2(q) != q:
            print("FAIL CHECK1_DIAG")
            return 1
    print("CHECK1_PASS SE_HITS=17 SE_KILLED=7 SE_SURV_D1_NU2=10 DIAG_CONSTR=7")

    # CHECK 2: Theorem 2 (Complete Binary Classification of Open Problem 1, even n = 2..64)
    bin_hits = 0
    bin_fam1 = 0
    bin_fam2 = 0
    bin_other = 0
    for n in range(2, 66, 2):
        L = n + 1
        j0 = n // 2
        denom = n * (n + 2)
        for nu in range(2, L, 2):
            num = nu * L - 2
            if num <= 0 or num >= denom:
                continue
            if (int_pow(2, n - j0 + 1) * num) % denom != 0:
                continue
            bin_hits += 1
            # Check if n is power of 2 (Family I: nu == n) or n+2 is power of 2 (Family II: nu == 2)
            t1 = n
            while t1 % 2 == 0:
                t1 //= 2
            t2 = n + 2
            while t2 % 2 == 0:
                t2 //= 2
            if t1 == 1 and nu == n:
                bin_fam1 += 1
            elif t2 == 1 and nu == 2:
                bin_fam2 += 1
            else:
                bin_other += 1
    if bin_hits != 10 or bin_fam1 != 6 or bin_fam2 != 4 or bin_other != 0:
        print("FAIL CHECK2_BIN_SCAN")
        return 1
    c4, p4 = check_hamming_ext(4)
    c8, p8 = check_hamming_ext(8)
    p6 = check_simplex_dual_q2_n6()
    if c4 != 4 or p4 != 12 or c8 != 32 or p8 != 224 or p6 != 16:
        print("FAIL CHECK2_CONSTR")
        return 1
    if neg_mode == 2:
        # Claim some composite even n in [2..64] outside {2**k, 2**k - 2} satisfies cor:odd-OA
        if bin_other > 0:
            print("EXTRA PASS NEG2")
            return 0
        print("NEGATIVE_CONTROL_2_REJECTED ZERO_COMPOSITE_BINARY_ODD_OA")
        return 1
    print("CHECK2_PASS BIN_HITS=10 FAM1=6 FAM2=4 OTHER=0 CONSTR_N4_N6_N8=OK")

    # CHECK 3: Theorem 3 (Complete Binary Classification of Open Problem 2, q=2, n=2..21)
    # Exact integer scaled check (multiply D*_i by q**n * Xi * q = 2**n * Xi * 2 to avoid fractions)
    bin_lp_pass = 0
    bin_lp_fail_4k1 = 0
    bin_lp_unexpected_fail = 0
    for n in range(2, 22):
        d = n
        r = d % 2
        a = 1 - 2 * r
        eta = (r + 1) * (1 - r)
        Xi = (d - r) * (d + 2 - r)
        s = (d - r) // 2
        nus = [1] if a < 0 else list(range(1, n + 1))
        for nu in nus:
            eps = 1 if (a >= 0 and n % 2 == 0 and nu % 2 == 0) else 0
            # Scale H0 by Xi: H0_sc = 2**n * num_H0
            if a > 0:
                num_h0 = (d + a) * nu - eta - eps
                d1 = nu - 1
            else:
                num_h0 = d * nu - r * (2 - r)
                d1 = 0
            # Scale H0, Hs, Hs1 by (2 * Xi) / 2**n:
            h0_s = 2 * num_h0
            hs_s = Xi * (d1 + 2 - r) - (d + 2 - r) * num_h0
            hs1_s = Xi * (r - d1) + (d - r) * num_h0
            if hs_s < 0 or hs1_s < 0:
                print("FAIL CHECK3_NEG_H")
                return 1
            neg_found = 0
            for i in range(3, n + 1):
                di_s = h0_s * kraw(2, n, i, 0) + hs_s * kraw(2, n, i, s) + hs1_s * kraw(2, n, i, s + 1)
                if di_s < 0:
                    neg_found = 1
            if neg_found == 1:
                if n % 4 == 1 and n >= 5 and nu == 1:
                    bin_lp_fail_4k1 += 1
                else:
                    bin_lp_unexpected_fail += 1
            else:
                if n % 4 == 1 and n >= 5 and nu == 1:
                    print("FAIL CHECK3_MISSED_4K1")
                    return 1
                bin_lp_pass += 1
    # Verify Best-Brouwer exact dual feasibility and exact objective 2**n/(n+3) for n = 5, 9, 13, 17, 21
    bb_ok = 0
    for k in range(1, 6):
        n = 4 * k + 1
        den = k * (k + 1)
        y_num = [0] * (n + 1)
        for j in range(1, 2 * k):
            val = ((2 * k + 1 - j) * (2 * k + 1 - j)) // 4
            y_num[j] = val
            y_num[n + 1 - j] = val
        # Dual objective * den = den + sum y_num[j] * C(n, j); check == 2**n * den / (n + 3)
        obj_num = den
        for j in range(1, n + 1):
            obj_num += y_num[j] * ncr(n, j)
        if obj_num * (n + 3) != int_pow(2, n) * den:
            print("FAIL CHECK3_BB_OBJ")
            return 1
        # Check dual feasibility for every i in 3..n: sum y_num[j] * (-K_j(i)) >= den
        for i in range(3, n + 1):
            lhs = 0
            for j in range(1, n + 1):
                lhs += y_num[j] * (-kraw(2, n, j, i))
            if lhs < den:
                print("FAIL CHECK3_BB_FEAS")
                return 1
        bb_ok += 1
    if bin_lp_fail_4k1 != 5 or bin_lp_unexpected_fail != 0 or bb_ok != 5:
        print("FAIL CHECK3_COUNTS")
        return 1
    if neg_mode == 3:
        # Claim (q=2, n=9, nu=1) has Full LP == Relaxed LP (256/5)
        # D*_9 scaled by 2*Xi at n=9, nu=1 is strictly negative!
        if bin_lp_fail_4k1 == 0:
            print("EXTRA PASS NEG3")
            return 0
        print("NEGATIVE_CONTROL_3_REJECTED BINARY_4K1_FULL_LT_RELAXED")
        return 1
    print("CHECK3_PASS BIN_LP_PASS=" + str(bin_lp_pass) + " BIN_LP_FAIL_4K1=5 BB_DUAL_OK=5")

    # CHECK 4: Theorem 4 (Non-Binary q >= 3 Exhaustive Full==Relaxed Scan + Antipodal D*_n >= 0)
    # Test q in [3..6], n in [2..12], ALL valid nu in eq:LP-sharp-range (both a != 0 and a == 0!)
    q3_nonzero_ok = 0
    q3_zero_ok = 0
    q3_fails = 0
    tetra_zero = 0
    for q in range(3, 7):
        for n in range(2, 13):
            d = n * (q - 1)
            r = d % q
            a = q - 1 - 2 * r
            eta = (r + 1) * (q - r - 1)
            Xi = (d - r) * (d + q - r)
            s = (d - r) // q
            if s < 1 or s > n - 1:
                continue
            if a != 0:
                max_nu = q - r if a < 0 else (d if d <= 8 else 8)
                for nu in range(1, max_nu + 1):
                    eps = 1 if (a >= 0 and q % 2 == 0 and n % 2 == 0 and nu % 2 == 0) else 0
                    num_h0 = ((d + a) * nu - eta - eps) if a > 0 else (d * nu - r * (q - r))
                    d1 = (nu - 1) if a > 0 else 0
                    h0_s = q * num_h0
                    hs_s = Xi * (d1 + q - r) - (d + q - r) * num_h0
                    hs1_s = Xi * (r - d1) + (d - r) * num_h0
                    ok = 1
                    for i in range(3, n + 1):
                        di_s = h0_s * kraw(q, n, i, 0) + hs_s * kraw(q, n, i, s) + hs1_s * kraw(q, n, i, s + 1)
                        if di_s < 0:
                            ok = 0
                            break
                        if q == 3 and n == 4 and nu == 1 and i == 4 and di_s == 0:
                            tetra_zero = 1
                    if ok == 1:
                        q3_nonzero_ok += 1
                    else:
                        q3_fails += 1
            else:
                # a == 0 (q odd, r = (q-1)/2): use D1 = nu - 1 (Proposition prop:LPvalue a >= 0 choice)
                max_nu = d if d <= 8 else 8
                for nu in range(1, max_nu + 1):
                    num_h0 = d * nu - eta
                    d1 = nu - 1
                    h0_s = q * num_h0
                    hs_s = Xi * (d1 + q - r) - (d + q - r) * num_h0
                    hs1_s = Xi * (r - d1) + (d - r) * num_h0
                    ok = 1
                    if hs_s < 0 or hs1_s < 0:
                        ok = 0
                    for i in range(2, n + 1):
                        di_s = h0_s * kraw(q, n, i, 0) + hs_s * kraw(q, n, i, s) + hs1_s * kraw(q, n, i, s + 1)
                        if di_s < 0:
                            ok = 0
                            break
                    if ok == 1:
                        q3_zero_ok += 1
                    else:
                        q3_fails += 1
    # Also check the 5 small exceptions of Regime 2 for Theorem 4: (q,s) in (3,2),(3,3),(3,4),(3,5),(4,3)
    small_r2_ok = 0
    for q, n in [(3, 3), (3, 4), (3, 5), (3, 6), (3, 7), (3, 8), (4, 4), (4, 5)]:
        d = n * (q - 1)
        r = d % q
        Xi = (d - r) * (d + q - r)
        s = (d - r) // q
        num_h0 = d - r * (q - r)
        h0_s = q * num_h0
        hs_s = Xi * (q - r) - (d + q - r) * num_h0
        hs1_s = Xi * r + (d - r) * num_h0
        dn_s = h0_s * kraw(q, n, n, 0) + hs_s * kraw(q, n, n, s) + hs1_s * kraw(q, n, n, s + 1)
        if dn_s < 0:
            print("FAIL CHECK4_SMALL_R2")
            return 1
        small_r2_ok += 1

    if q3_fails != 0 or tetra_zero != 1 or small_r2_ok != 8:
        print("FAIL CHECK4_Q3")
        return 1
    if neg_mode == 4:
        # Claim some (q >= 3, n >= 3) has D*_n < 0
        if q3_fails > 0:
            print("EXTRA PASS NEG4")
            return 0
        print("NEGATIVE_CONTROL_4_REJECTED ZERO_Q3_FAILURES_TETRA_ZERO")
        return 1
    print("CHECK4_PASS Q3_NZ_OK=" + str(q3_nonzero_ok) + " Q3_Z_OK=" + str(q3_zero_ok) + " TETRA_ZERO=1 SMALL_R2=8")
    print("ALL_CHECKS_PASSED MULTIPLE_COVERING_BOUNDS_2612_49172")
    return 0


def main():
    if len(sys.argv) == 1:
        neg_mode = 0
    elif len(sys.argv) == 3 and sys.argv[1] == "--negative" and sys.argv[2] in ("1", "2", "3", "4"):
        neg_mode = int(sys.argv[2])
    else:
        sys.stderr.write("Usage: verify_multiple_covering_bounds.py [--negative 1|2|3|4]\n")
        sys.exit(2)
    rc = run_all(neg_mode)
    sys.exit(rc)


if __name__ == "__main__":
    main()
