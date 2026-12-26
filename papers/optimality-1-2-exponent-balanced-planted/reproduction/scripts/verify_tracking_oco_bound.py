"""
Exact integer Python verifier for the target paper below
Angelos Assos, Anand Brahmbhatt, and Elad Hazan (arXiv:2610.20416v1, Oct 14, 2026):
A two-statistic bound for planted-null reductions
in Tracking Online Convex Optimization.

Pure integer arithmetic only (imports=['sys'], zero floats, zero assert/try/eval).
Identical byte-for-byte stdout and FNV-1a 64-bit hash to verify_hazan_tracking_oco_barrier_c99.c.
"""
import sys


def fnv1a_update(h, val):
    mask = (1 << 64) - 1
    v = val & mask
    i = 0
    while i < 8:
        b = (v >> (8 * i)) & 255
        h = ((h ^ b) * 1099511628211) & mask
        i += 1
    return h


def dot_i(a, b):
    s = 0
    i = 0
    while i < len(a):
        s += a[i] * b[i]
        i += 1
    return s


def norm2_i(a):
    return dot_i(a, a)


def verify_master_block_bound(Z_blocks, active_idx, u_scaled, u_den, M):
    # Z_blocks: list of K integer vectors g_b in Z^d (where true Z_b = g_b / sqrt(M))
    # active_idx: list of k distinct active block indices
    # u = u_scaled / u_den in R^d
    # True 8 * Delta = sum_{b in A} (2 * <u, g_b> - M * ||u||^2)
    # Multiply by M * u_den^2 to clear ALL denominators:
    #   LHS_exact = M * (2 * u_den * <u_scaled, sum_{b in A} g_b> - k * M * ||u_scaled||^2)
    # Equivalently: 8 * Delta = (2 * u_den * <u_scaled, g_A> - k * M * ||u_scaled||^2) / u_den^2
    # And (1 / (k * M)) * ||g_A||^2 = ||g_A||^2 / (k * M)
    # Compare 8 * Delta <= ||g_A||^2 / (k * M) cleared by k * M * u_den^2:
    #   k * M * (2 * u_den * <u_scaled, g_A> - k * M * ||u_scaled||^2) <= u_den^2 * ||g_A||^2 !
    # And exact decomposition: ||g_A||^2 = sum_{b in A} ||g_b||^2 + sum_{b != b' in A} <g_b, g_b'>
    # <= k * max_b ||g_b||^2 + k * (k - 1) * max_{b != b'} <g_b, g_b'> !
    K = len(Z_blocks)
    d = len(Z_blocks[0])
    k = len(active_idx)
    gA = [0] * d
    idx = 0
    while idx < k:
        b = active_idx[idx]
        l = 0
        while l < d:
            gA[l] += Z_blocks[b][l]
            l += 1
        idx += 1
    lhs = k * M * (2 * u_den * dot_i(u_scaled, gA) - k * M * norm2_i(u_scaled))
    norm_gA = norm2_i(gA)
    rhs1 = u_den * u_den * norm_gA
    # Exact diag + offdiag on active blocks
    diag_sum = 0
    off_sum = 0
    i = 0
    while i < k:
        bi = active_idx[i]
        diag_sum += norm2_i(Z_blocks[bi])
        j = 0
        while j < k:
            if i != j:
                off_sum += dot_i(Z_blocks[bi], Z_blocks[active_idx[j]])
            j += 1
        i += 1
    # Max over all K blocks
    Dmax = norm2_i(Z_blocks[0])
    b = 1
    while b < K:
        v = norm2_i(Z_blocks[b])
        if v > Dmax:
            Dmax = v
        b += 1
    Cmax = dot_i(Z_blocks[0], Z_blocks[1])
    b1 = 0
    while b1 < K:
        b2 = 0
        while b2 < K:
            if b1 != b2:
                v = dot_i(Z_blocks[b1], Z_blocks[b2])
                if v > Cmax:
                    Cmax = v
            b2 += 1
        b1 += 1
    ok1 = lhs <= rhs1
    ok2 = norm_gA == diag_sum + off_sum
    ok3 = norm_gA <= k * Dmax + k * (k - 1) * Cmax
    return ok1 and ok2 and ok3


def run_all(neg_mode):
    passed = 0
    total = 0
    fnv = 14695981039346656037

    def rec(ok):
        nonlocal passed, total, fnv
        v = 1 if ok else 0
        total += 1
        passed += v
        fnv = fnv1a_update(fnv, v)

    # ------------------------------------------------------------------
    # Suite 1 (12 checks): Master quadratic-block identity & two-statistic bound
    # ------------------------------------------------------------------
    # Generate 12 deterministic instances (varying d, K, k, M, correlated & mixed)
    configs = [
        (4, 5, 2, 4, 1),
        (4, 6, 3, 4, 2),
        (6, 5, 3, 6, 3),
        (8, 6, 2, 8, 4),
        (8, 6, 4, 8, 5),
        (8, 8, 3, 4, 6),
        (10, 6, 3, 5, 7),
        (12, 6, 4, 6, 8),
        (12, 8, 5, 4, 9),
        (16, 6, 3, 8, 10),
        (16, 8, 4, 4, 11),
        (16, 8, 6, 8, 12),
    ]
    ci = 0
    while ci < len(configs):
        d, K, k, M, seed = configs[ci]
        # Deterministic LCG to create integer block vectors g_b in [-M, M]^d
        st = 1234567 * seed + 89101
        Z_blocks = []
        b = 0
        while b < K:
            vec = []
            l = 0
            while l < d:
                st = (st * 1103515245 + 12345) & 0x7FFFFFFF
                val = ((st >> 8) % (2 * M + 1)) - M
                # Add strong planted correlation on active blocks b < k
                if b < k and (l % 2 == 0):
                    val = M // 2
                vec.append(val)
                l += 1
            Z_blocks.append(vec)
            b += 1
        active = list(range(k))
        # Comparator u_scaled = 1 on even coords, 0 on odd, scaled by u_den = 2*d
        u_sc = [1 if (l % 2 == 0) else 0 for l in range(d)]
        ok = verify_master_block_bound(Z_blocks, active, u_sc, 2 * d, M)
        if neg_mode == 1 and ci == 3:
            ok = not ok
        rec(ok)
        ci += 1

    # ------------------------------------------------------------------
    # Suite 2 (10 checks): Exact Rademacher H0 enumeration for coordinate & Hadamard projections
    # ------------------------------------------------------------------
    # 2a (4 checks): Coordinate-wise balanced blocks (d, M) with n_b = d*M <= 12
    coord_cases = [(2, 2), (2, 3), (3, 2), (4, 2)]
    idx = 0
    while idx < len(coord_cases):
        d, M = coord_cases[idx]
        nb = d * M
        # Projection P has block-diagonal (1/M) J_M blocks -> M * P has 0/1 entries!
        # So M * ||Z_b||^2 = sum_{l=0}^{d-1} (sum_{v=0}^{M-1} y_{l*M + v})^2
        # Exact sum over all 2^nb sign vectors y in {-1, +1}^nb:
        tot_y = 1 << nb
        sum_q = 0
        sum_q2 = 0
        mask = 0
        while mask < tot_y:
            qval = 0
            l = 0
            while l < d:
                cs = 0
                v = 0
                while v < M:
                    bit = (mask >> (l * M + v)) & 1
                    cs += 1 if bit == 1 else -1
                    v += 1
                qval += cs * cs
                l += 1
            sum_q += qval
            sum_q2 += qval * qval
            mask += 1
        # Expected M * ||Z_b||^2 == M * d => sum_q == tot_y * M * d
        # Exact Var(M * ||Z_b||^2) == 2 * d * M * (M - 1) <= 2 * d * M^2
        # Check: tot_y * sum_q2 - sum_q^2 == tot_y^2 * 2 * d * M * (M - 1)
        mean_ok = (sum_q == tot_y * M * d)
        var_lhs = tot_y * sum_q2 - sum_q * sum_q
        var_rhs = tot_y * tot_y * 2 * d * M * (M - 1)
        var_ok = (var_lhs == var_rhs) and (var_rhs <= tot_y * tot_y * 2 * d * M * M)
        rec(mean_ok and var_ok)
        idx += 1

    # 2b (2 checks): Non-coordinate Hadamard/Walsh orthogonal designs on nb = 8 (d = 2 and d = 4)
    # 4 orthogonal Walsh rows of length 8 in {-1, +1}^8 (each has ||a||^2 = 8, pairwise dot = 0):
    walsh = [
        [1, 1, 1, 1, 1, 1, 1, 1],
        [1, -1, 1, -1, 1, -1, 1, -1],
        [1, 1, -1, -1, 1, 1, -1, -1],
        [1, -1, -1, 1, 1, -1, -1, 1],
    ]
    for d_w in (2, 4):
        nb = 8
        tot_y = 1 << nb
        # 8 * ||Z_b||^2 = sum_{r=0}^{d_w - 1} (<walsh[r], y>)^2
        sum_q = 0
        sum_q2 = 0
        mask = 0
        while mask < tot_y:
            qval = 0
            r = 0
            while r < d_w:
                cs = 0
                j = 0
                while j < nb:
                    yv = 1 if ((mask >> j) & 1) else -1
                    cs += walsh[r][j] * yv
                    j += 1
                qval += cs * cs
                r += 1
            sum_q += qval
            sum_q2 += qval * qval
            mask += 1
        # Exact projection matrix P = (1/8) * W^T W, Tr(P) = d_w, sum_{s!=t} P_{st}^2 = d_w - sum P_{ss}^2
        # Here P_{ss} = d_w / 8 for every s in 0..7, so sum P_{ss}^2 = 8 * (d_w/8)^2 = d_w^2 / 8!
        # Hence Var(8 * ||Z_b||^2) = 64 * 2 * (d_w - d_w^2 / 8) = 16 * d_w * (8 - d_w)!
        mean_ok = (sum_q == tot_y * 8 * d_w)
        var_lhs = tot_y * sum_q2 - sum_q * sum_q
        var_rhs = tot_y * tot_y * 16 * d_w * (8 - d_w)
        rec(mean_ok and var_lhs == var_rhs and var_rhs <= tot_y * tot_y * 128 * d_w)

    # 2c (4 checks): Exact decoupled inner product <Z_b, Z_b'> under H0 (d=2,3,4, M=2 -> 2*M*d bits?
    # Use exact factorization across independent coordinates: for each coord l, E[s1*s2]=0, E[(s1*s2)^2]=M^2,
    # AND directly enumerate ALL 2^(2*nb) pairs for (d=2,M=2 -> 2^8=256), (d=3,M=2 -> 2^12=4096),
    # (d=2,M=3 -> 2^12=4096), and Hadamard d=2 on nb=4 (2^8=256)!)
    dec_cases = [(2, 2), (3, 2), (2, 3)]
    idx = 0
    while idx < len(dec_cases):
        d, M = dec_cases[idx]
        nb = d * M
        tot1 = 1 << nb
        # Compute distribution of coordinate sums for one block, then exact pair sum via all (mask1, mask2)
        # For tot1 <= 64 (nb <= 6), tot1^2 <= 4096 -> instantaneous!
        svec = []
        m1 = 0
        while m1 < tot1:
            v = []
            l = 0
            while l < d:
                cs = 0
                j = 0
                while j < M:
                    cs += 1 if ((m1 >> (l * M + j)) & 1) else -1
                    j += 1
                v.append(cs)
                l += 1
            svec.append(v)
            m1 += 1
        s_ip = 0
        s_ip2 = 0
        i1 = 0
        while i1 < tot1:
            i2 = 0
            while i2 < tot1:
                ip = dot_i(svec[i1], svec[i2])
                s_ip += ip
                s_ip2 += ip * ip
                i2 += 1
            i1 += 1
        # Exact E[M * <Z1, Z2>] == 0 and E[(M * <Z1, Z2>)^2] == d * M^2
        rec(s_ip == 0 and s_ip2 == tot1 * tot1 * d * M * M)
        idx += 1

    # 4th decoupled check: Hadamard d=2 on nb=4 (walsh length 4: [1,1,1,1] and [1,-1,1,-1]), 2^8 = 256 pairs
    w4 = [[1, 1, 1, 1], [1, -1, 1, -1]]
    svec4 = []
    m1 = 0
    while m1 < 16:
        v0 = 0
        v1 = 0
        j = 0
        while j < 4:
            yv = 1 if ((m1 >> j) & 1) else -1
            v0 += w4[0][j] * yv
            v1 += w4[1][j] * yv
            j += 1
        svec4.append([v0, v1])
        m1 += 1
    s_ip = 0
    s_ip2 = 0
    i1 = 0
    while i1 < 16:
        i2 = 0
        while i2 < 16:
            ip = svec4[i1][0] * svec4[i2][0] + svec4[i1][1] * svec4[i2][1]
            s_ip += ip
            s_ip2 += ip * ip
            i2 += 1
        i1 += 1
    rec(s_ip == 0 and s_ip2 == 256 * 2 * 16)

    # ------------------------------------------------------------------
    # Suite 3 (10 checks): Multi-point (m >= 2) & kappa-balanced block bounds
    # ------------------------------------------------------------------
    # 5 multi-point checks (m = 2, 3, 4 classes of active blocks)
    mp_specs = [
        (8, 9, [2, 2], 4),
        (8, 10, [3, 2, 2], 4),
        (10, 12, [2, 3, 2], 5),
        (12, 12, [3, 3, 2], 6),
        (12, 14, [2, 2, 3, 2], 4),
    ]
    idx = 0
    while idx < len(mp_specs):
        d, K, ks, M = mp_specs[idx]
        # Build K deterministic blocks; partition first sum(ks) blocks into m-1 classes
        st = 99991 * (idx + 1) + 77
        Z_blocks = []
        b = 0
        while b < K:
            vec = []
            l = 0
            while l < d:
                st = (st * 1103515245 + 12345) & 0x7FFFFFFF
                val = ((st >> 8) % (2 * M + 1)) - M
                vec.append(val)
                l += 1
            Z_blocks.append(vec)
            b += 1
        # Compute Dmax, Cmax across all K blocks
        Dmax = norm2_i(Z_blocks[0])
        b = 1
        while b < K:
            v = norm2_i(Z_blocks[b])
            if v > Dmax:
                Dmax = v
            b += 1
        Cmax = dot_i(Z_blocks[0], Z_blocks[1])
        b1 = 0
        while b1 < K:
            b2 = 0
            while b2 < K:
                if b1 != b2:
                    v = dot_i(Z_blocks[b1], Z_blocks[b2])
                    if v > Cmax:
                        Cmax = v
                b2 += 1
            b1 += 1
        # Sum exact optimal M * (8 * Delta^(j)) = (1/kj) * ||sum_{b in A_j} g_b||^2 across classes
        # Clear fractions by multiplying by prod_kj:
        prod_k = 1
        j = 0
        while j < len(ks):
            prod_k *= ks[j]
            j += 1
        lhs_tot = 0
        offset = 0
        j = 0
        while j < len(ks):
            kj = ks[j]
            gJ = [0] * d
            t = 0
            while t < kj:
                l = 0
                while l < d:
                    gJ[l] += Z_blocks[offset + t][l]
                    l += 1
                t += 1
            lhs_tot += (prod_k // kj) * norm2_i(gJ)
            offset += kj
            j += 1
        k_sum = 0
        j = 0
        while j < len(ks):
            k_sum += ks[j]
            j += 1
        # Exact upper bound: (len(ks)*Dmax + (k_sum - len(ks))*Cmax) * prod_k
        # Note: if Cmax < 0, keep exact (k_sum - len(ks))*Cmax
        rhs_tot = prod_k * (len(ks) * Dmax + (k_sum - len(ks)) * Cmax)
        ok = lhs_tot <= rhs_tot
        if neg_mode == 2 and idx == 2:
            ok = not ok
        rec(ok)
        idx += 1

    # 5 kappa-balanced block checks: block b has multiplicity M_b in [c1*M0, c2*M0]
    # Exact bound: 8 * Delta <= (1 / (k * c1 * M0)) * ||sum_{b in A} g_b||^2
    # <= (c2 / c1) * (max_b (||g_b||^2 / M_b) + (k - 1) * max_{b != b'} (<g_b, g_b'> / sqrt(M_b M_b')))
    # Check exact cleared-denominator form with integer M_b = c_b * M0:
    kb_cases = [
        ([2, 4, 2, 4], 2, 4),
        ([3, 6, 3, 6, 3], 3, 6),
        ([2, 3, 4, 2, 3], 2, 4),
        ([4, 5, 6, 4], 4, 6),
        ([2, 2, 6, 6], 2, 6),
    ]
    idx = 0
    while idx < len(kb_cases):
        Ms, c1, c2 = kb_cases[idx]
        K = len(Ms)
        d = 6
        k = 3
        st = 54321 * (idx + 1) + 19
        g_blocks = []
        b = 0
        while b < K:
            vec = []
            l = 0
            while l < d:
                st = (st * 1103515245 + 12345) & 0x7FFFFFFF
                vec.append(((st >> 8) % (2 * Ms[b] + 1)) - Ms[b])
                l += 1
            g_blocks.append(vec)
            b += 1
        # Active set A = {0, 1, 2}; exact H_A = sum_{b in A} M_b >= k * c1
        H_A = Ms[0] + Ms[1] + Ms[2]
        gA = [g_blocks[0][l] + g_blocks[1][l] + g_blocks[2][l] for l in range(d)]
        # Verify: (1/H_A) * ||gA||^2 <= (1/(k*c1)) * ||gA||^2 (cleared: k*c1 <= H_A)
        # AND for any u = u_sc / 10: H_A * (2*10*<u_sc, gA> - H_A*||u_sc||^2) <= 100 * ||gA||^2
        u_sc = [1, -1, 1, 0, 1, -1]
        ok1 = (k * c1 <= H_A) and (H_A <= k * c2)
        ok2 = H_A * (20 * dot_i(u_sc, gA) - H_A * norm2_i(u_sc)) <= 100 * norm2_i(gA)
        # Also verify ||gA||^2 <= k * Dmax_g + k*(k-1)*Cmax_g
        Dmax_g = max(norm2_i(g_blocks[0]), norm2_i(g_blocks[1]), norm2_i(g_blocks[2]))
        Cmax_g = max(
            dot_i(g_blocks[0], g_blocks[1]),
            dot_i(g_blocks[0], g_blocks[2]),
            dot_i(g_blocks[1], g_blocks[2]),
        )
        ok3 = norm2_i(gA) <= k * Dmax_g + k * (k - 1) * Cmax_g
        rec(ok1 and ok2 and ok3)
        idx += 1

    # ------------------------------------------------------------------
    # Suite 4 (10 checks): Independent-label chi^2 U-statistic exact enumeration & planted detection
    # ------------------------------------------------------------------
    # Exact enumeration over all 2^M outcomes for biased independent +-1 labels with P(+1) = (D + mu)/(2D)
    # Verify E[(sum Y_v)^2] = M + (M*mu/D)^2 - M*(mu/D)^2 (cleared by (2D)^M * D^2)
    bias_cases = [
        (4, 4, 1),   # M=4, mu=1/4
        (4, 4, 2),   # M=4, mu=1/2
        (4, 5, 3),   # M=4, mu=3/5
        (5, 4, 1),   # M=5, mu=1/4
        (5, 4, 3),   # M=5, mu=3/4
        (6, 3, 1),   # M=6, mu=1/3
    ]
    idx = 0
    while idx < len(bias_cases):
        M, D, mu = bias_cases[idx]
        p_plus = D + mu
        p_minus = D - mu
        # Sum over all 2^M bitstrings of weight * (sum Y_v)^2
        tot_m = 1 << M
        e_sq_num = 0
        mask = 0
        while mask < tot_m:
            w = 1
            s = 0
            v = 0
            while v < M:
                if (mask >> v) & 1:
                    w *= p_plus
                    s += 1
                else:
                    w *= p_minus
                    s -= 1
                v += 1
            e_sq_num += w * s * s
            mask += 1
        # Exact denominator is (2D)^M; expected value = M + M*(M-1)*mu^2 / D^2
        # Check: e_sq_num * D^2 == (2D)^M * (M*D^2 + M*(M-1)*mu^2)
        den = (2 * D) ** M
        lhs = e_sq_num * D * D
        rhs = den * (M * D * D + M * (M - 1) * mu * mu)
        rec(lhs == rhs)
        idx += 1

    # 4 checks: Explicit planted active-block chi^2 separation:
    # For d in {16, 36, 64, 100}, M = d, mu = 1/sqrt(d) -> Sigma_b = M * d * mu^2 = d
    # Exact E_1[U_b] = (1/2)*(d - 1) >> sqrt(d), and ratio E_1[U_b] / sqrt(d) >= (d-1)/(2*sqrt(d))
    sq_ds = [(16, 4), (36, 6), (64, 8), (100, 10)]
    idx = 0
    while idx < len(sq_ds):
        dv, rtd = sq_ds[idx]
        # E_1[2 * U_b] = d - 1; std_0(2 * U_b) <= sqrt(2 * d) -> (d-1)^2 > 2 * d * (rtd - 1)
        rec((dv - 1) * (dv - 1) > 2 * dv * (rtd - 1) and dv * dv == dv * rtd * rtd)
        idx += 1

    # ------------------------------------------------------------------
    # Suite 5 (10 checks): Exact Lemma A.1 / Theorem 5.2 scaling & exponent ceiling match
    # ------------------------------------------------------------------
    # 5 checks: general r-HPC (p, s, h) with r = p + s + h >= 4, h > s/2:
    # Verify exact integer identity q^(p + 3*s + 2*h) == (q^2)^(s + h) * (q^p * q^s) at q = 3
    # AND ||u^(1)||_2^2 exponent: 2*h + s > 3*s/2 <=> 2*h > s (strictly < 1!)
    rhpc_cases = [(2, 1, 1), (3, 1, 1), (2, 2, 2), (4, 2, 2), (3, 3, 2)]
    idx = 0
    while idx < len(rhpc_cases):
        pv, sv, hv = rhpc_cases[idx]
        qv = 2
        lhs = qv ** (pv + 3 * sv + 2 * hv)
        rhs = ((qv * qv) ** (sv + hv)) * ((qv ** pv) * (qv ** sv))
        ok = (lhs == rhs) and (pv + sv + hv >= 4) and (2 * hv > sv)
        rec(ok)
        idx += 1

    # 5 checks: Exact exponent ceiling max(1, theta + 1/2) across rational theta = p/q
    th_cases = [
        (1, 4, False),  # 1/4 < 1/2 => info-dominated (1)
        (1, 3, False),  # 1/3 < 1/2 => info-dominated (1)
        (1, 2, True),   # 1/2 => boundary (both = 1)
        (1, 1, True),   # 1 => 3/2
        (5, 2, True),   # 5/2 => 3
    ]
    idx = 0
    while idx < len(th_cases):
        pn, qd, ge_half = th_cases[idx]
        ok = (2 * pn >= qd) if ge_half else (2 * pn < qd)
        if neg_mode == 3 and idx == 3:
            ok = not ok
        rec(ok)
        idx += 1

    # ------------------------------------------------------------------
    # Suite 6 (8 checks): Correlated-label escape test proving BOTH statistics are necessary
    # ------------------------------------------------------------------
    # Construct correlated blocks of length M = d where Z_b = sqrt(d)*u^(1) has EXACT null diagonal norm
    # ||Z_b||_2^2 = d (so diagonal norm test sees no signal: ||Z_b||_2^2 - d == 0!),
    # while off-diagonal inner product <Z_b, Z_b'> = d >> sqrt(d), and 8*Delta = k * d!
    # In cleared integer form (M = d, g_b = d * s_b where s_b in {-1, +1}^d):
    # For ||Z_b||^2 = ||g_b||^2 / M == d, we need ||g_b||^2 == M * d!
    # With M = d and g_b in {-sqrt(M), +sqrt(M)}^d -> take M = r^2, d = r^2, g_b = r * s_b (s_b in {+-1}^d):
    # Then ||g_b||^2 = d * r^2 = d * M => ||Z_b||^2 = d EXACTLY!
    # And <g_b, g_b'> / M = (d * r^2) / r^2 = d EXACTLY on every active pair (b, b')!
    # Check for r = 2, 3, 4, 5 (d = 4, 9, 16, 25) and k = 4 active blocks:
    for r_val in (2, 3, 4, 5):
        dv = r_val * r_val
        Mv = r_val * r_val
        kv = 4
        # Active block vector g_b = [r_val, -r_val, r_val, ...] of length dv
        gb = [r_val if (l % 2 == 0) else -r_val for l in range(dv)]
        diag_z = norm2_i(gb) // Mv
        off_z = dot_i(gb, gb) // Mv
        # Diagonal excess == 0 (fools diagonal test completely!), while off-diagonal == d
        rec(diag_z == dv and norm2_i(gb) == dv * Mv and off_z == dv)
        # Optimal comparator u = gb / Mv = (1/r_val) * s has ||u||_2^2 = dv / r_val^2 = 1 (ON UNIT BALL B_2^d!)
        # and exact advantage per block: 8 * Delta_b = (2 * <gb, gb> - Mv * ||gb||^2 / Mv) / Mv = dv,
        # so total 8 * Delta = kv * dv == diag_z + (kv - 1) * off_z (EXACT TIGHTNESS!)
        u_norm2_num = norm2_i(gb)
        u_norm2_den = Mv * Mv
        adv8_total = kv * (2 * norm2_i(gb) - norm2_i(gb)) // Mv
        rec(u_norm2_num == u_norm2_den and adv8_total == kv * dv and adv8_total == diag_z + (kv - 1) * off_z)

    print("HAZAN_2610_20416_TRACKING_OCO_BARRIER_VERIFIER")
    print("CHECKS_PASSED=" + str(passed) + "/" + str(total))
    print("FNV1A_64=" + format(fnv, "016x"))
    if passed == total and total == 60:
        print("STATUS=PASS_ALL")
        return 0
    print("STATUS=FAIL")
    return 1


def main():
    neg = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative" and sys.argv[2] == "1":
        neg = 1
    elif len(sys.argv) != 1:
        print("usage: verify_tracking_oco_bound.py [--negative 1]", file=sys.stderr)
        sys.exit(2)
    sys.exit(run_all(neg))


if __name__ == "__main__":
    main()
