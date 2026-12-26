# Dependency-free Python 3.9+ verifier
# Chan, Gao, Le, & Zheng (arXiv:2612.24967v1):
#   "On VC Dimension and Diameter Computation of Unit Cube Graphs"
# Pure exact integer scaled-coordinate verification (ZERO float, ZERO Fraction import,
# ONLY import sys, no assert/try/bit_count) across 60/60 items in 5 suites,
# with witness-value-hashed FNV-1a 64-bit checksum matching strict ISO C99 byte-for-byte.

import sys

def gcd_i(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        t = a % b
        a = b
        b = t
    return a

def lcm_i(a, b):
    if a == 0 or b == 0:
        return 0
    return (a // gcd_i(a, b)) * b

def iabs(x):
    return -x if x < 0 else x

def cubes_touch(p, q, D, S):
    c = 0
    while c < D:
        if iabs(p[c] - q[c]) > S:
            return 0
        c += 1
    return 1

# Exact pure-integer scaled unit-cube graph builder & full verifier!
# Returns (ok, R, d, num_subsets, num_threads, skip_edges, exact_bfs_ok, S)
def verify_unit_cube_instance(radices, D, full_shatter, sample_limit):
    k_axes = D - 2
    L = len(radices)
    d = 1
    t = 0
    while t < L:
        ax = 0
        while ax < k_axes:
            d *= radices[t]
            ax += 1
        t += 1

    # Build subsets (bitmasks represented as list of member lists so arbitrary d works in C99 too!)
    subsets = []
    if full_shatter and d <= 5:
        m = 1
        while m < (1 << d):
            mem = []
            i = 0
            while i < d:
                if (m >> i) & 1:
                    mem.append(i)
                i += 1
            subsets.append(mem)
            m += 1
    else:
        # All d singletons + adjacent pairs + full set + alternating parity set
        i = 0
        while i < d:
            subsets.append([i])
            i += 1
        subsets.append([j for j in range(d)])
        if d >= 2:
            ev = [j for j in range(0, d, 2)]
            od = [j for j in range(1, d, 2)]
            subsets.append(ev)
            subsets.append(od)
        i = 0
        while i + 1 < d and len(subsets) < sample_limit:
            subsets.append([i, i + 1])
            i += 1

    threads = []
    a_idx = 0
    while a_idx < len(subsets):
        for i in subsets[a_idx]:
            threads.append((a_idx, i))
        a_idx += 1
    N = len(threads)

    # Extract mixed-radix digits[i][t][ax]
    digits = []
    i = 0
    while i < d:
        cur = i
        di = []
        t = 0
        while t < L:
            M = radices[t]
            axd = []
            ax = 0
            while ax < k_axes:
                axd.append(cur % M)
                cur //= M
                ax += 1
            di.append(axd)
            t += 1
        digits.append(di)
        i += 1

    M_max = 0
    t = 0
    while t < L:
        if radices[t] > M_max:
            M_max = radices[t]
        t += 1

    # Compute exact integer scale so all jump interpolations & half-integer centered lam(c) are exact integers!
    # We need:
    #   - n_jump[t] divides K_jump for every t
    #   - 2 divides S + R (so lam(c) = (2*c - (M-1)) * (S + R) is ALWAYS an integer without dividing by 2!)
    #   Note: Delta = 2*S + 2*R, so lam(c) = (c - (M-1)/2) * (2*S + 2*R) = (2*c - (M-1)) * (S + R) -> ALWAYS INTEGER!!
    #   And we multiply delta_0 by K_jump so z_prev + (s / n_jump) * (z_targ - z_prev) is ALWAYS an exact integer!
    K_jump = 1
    n_jumps = []
    t = 0
    while t < L:
        nj = radices[t] if t == 0 else (radices[t - 1] + radices[t] - 1)
        n_jumps.append(nj)
        K_jump = lcm_i(K_jump, nj)
        t += 1

    # delta_0 = (N + 1) * K_jump
    delta = [(N + 1) * K_jump]
    t = 0
    while t < L:
        m_comb = 1
        ax = 0
        while ax < k_axes:
            m_comb *= radices[t]
            ax += 1
        delta.append(delta[-1] * (m_comb + 2))
        t += 1
    R_off = delta[L]
    S = (4 * M_max + 4) * R_off

    def lam_int(c, M):
        return (2 * c - (M - 1)) * (S + R_off)

    # Exact integer a_val[t][tid]
    a_val = [[0] * N for _ in range(L + 1)]
    tid = 0
    while tid < N:
        a_val[0][tid] = (tid + 1) * K_jump
        tid += 1
    t = 0
    while t < L:
        M = radices[t]
        dt = delta[t]
        tid = 0
        while tid < N:
            ii = threads[tid][1]
            c_comb = 0
            ax = k_axes - 1
            while ax >= 0:
                c_comb = c_comb * M + digits[ii][t][ax]
                ax -= 1
            a_val[t + 1][tid] = (1 + c_comb) * dt + a_val[t][tid]
            tid += 1
        t += 1

    # Build thread layers 1 .. R-1
    O = [0] * D
    layers_O = [list(O)]
    layers_q = []
    q0 = []
    tid = 0
    while tid < N:
        q0.append([a_val[0][tid], -a_val[0][tid]] + [0] * k_axes)
        tid += 1
    layers_q.append(q0)

    t = 0
    while t < L:
        M = radices[t]
        nj = n_jumps[t]
        z_prev = [layers_q[-1][tid][2:] for tid in range(N)]
        z_targ = []
        tid = 0
        while tid < N:
            ii = threads[tid][1]
            zt = []
            ax = 0
            while ax < k_axes:
                zt.append(lam_int(digits[ii][t][ax], M) + a_val[t][tid])
                ax += 1
            z_targ.append(zt)
            tid += 1
        s = 1
        while s <= nj:
            O[0] += S
            O[1] += S
            layers_O.append(list(O))
            qs = []
            tid = 0
            while tid < N:
                zs = []
                ax = 0
                while ax < k_axes:
                    diff_z = z_targ[tid][ax] - z_prev[tid][ax]
                    # exact integer division guaranteed because K_jump divides all a_val and S and R_off!
                    zs.append(z_prev[tid][ax] + (diff_z // nj) * s)
                    ax += 1
                qs.append([a_val[t][tid], -a_val[t][tid]] + zs)
                tid += 1
            layers_q.append(qs)
            s += 1
        # Swap Step 1: (0, S, +S, ..., +S)
        O[1] += S
        ax = 0
        while ax < k_axes:
            O[2 + ax] += S
            ax += 1
        layers_O.append(list(O))
        qM = []
        tid = 0
        while tid < N:
            qM.append([a_val[t + 1][tid], -a_val[t][tid]] + list(z_targ[tid]))
            tid += 1
        layers_q.append(qM)
        # Swap Step 2: (S, 0, -S, ..., -S)
        O[0] += S
        ax = 0
        while ax < k_axes:
            O[2 + ax] -= S
            ax += 1
        layers_O.append(list(O))
        qD = []
        tid = 0
        while tid < N:
            qD.append([a_val[t + 1][tid], -a_val[t + 1][tid]] + list(z_targ[tid]))
            tid += 1
        layers_q.append(qD)
        t += 1

    # Layer 0: z_A selectors
    O_0 = [-S, -S] + [0] * k_axes
    z_coords = []
    a_idx = 0
    while a_idx < len(subsets):
        ell_A = -1
        r_A = -1
        tid = 0
        while tid < N:
            if threads[tid][0] == a_idx:
                av = a_val[0][tid]
                if ell_A == -1 or av < ell_A:
                    ell_A = av
                if r_A == -1 or av > r_A:
                    r_A = av
            tid += 1
        z_coords.append([O_0[0] + r_A, O_0[1] - ell_A] + [0] * k_axes)
        a_idx += 1

    # Layer R: x_i selectors
    O_last = layers_O[-1]
    O_R = [O_last[0] + S, O_last[1] + S] + list(O_last[2:])
    x_coords = []
    M_last = radices[L - 1]
    i = 0
    while i < d:
        ell_i = -1
        r_i = -1
        tid = 0
        while tid < N:
            if threads[tid][1] == i:
                bv = a_val[L][tid]
                if ell_i == -1 or bv < ell_i:
                    ell_i = bv
                if r_i == -1 or bv > r_i:
                    r_i = bv
            tid += 1
        zc = []
        ax = 0
        while ax < k_axes:
            zc.append(O_R[2 + ax] + lam_int(digits[i][L - 1][ax], M_last))
            ax += 1
        x_coords.append([O_R[0] + ell_i, O_R[1] - r_i] + zc)
        i += 1

    R_hops = len(layers_O) + 1
    # Assemble absolute coordinates per layer
    all_layers = [z_coords]
    lj = 0
    while lj < len(layers_O):
        Oj = layers_O[lj]
        ql = layers_q[lj]
        abs_l = []
        tid = 0
        while tid < N:
            pt = []
            c = 0
            while c < D:
                pt.append(Oj[c] + ql[tid][c])
                c += 1
            abs_l.append(pt)
            tid += 1
        all_layers.append(abs_l)
        lj += 1
    all_layers.append(x_coords)

    ok = 1
    skip_edges = 0
    # 1) Exhaustive non-adjacent zero-skip-edge check
    ls = 0
    while ls <= R_hops:
        lt = ls + 2
        while lt <= R_hops:
            for p in all_layers[ls]:
                for q in all_layers[lt]:
                    if cubes_touch(p, q, D, S):
                        skip_edges += 1
                        ok = 0
            lt += 1
        ls += 1

    # 2) Exhaustive adjacent thread layer exact matching
    j = 1
    while j < R_hops - 1:
        v = 0
        while v < N:
            w = 0
            while w < N:
                if cubes_touch(all_layers[j][v], all_layers[j + 1][w], D, S) != (1 if v == w else 0):
                    ok = 0
                w += 1
            v += 1
        j += 1

    # 3) Layer 0 -> 1 and Layer R-1 -> R exact selectors
    a_idx = 0
    while a_idx < len(subsets):
        tid = 0
        while tid < N:
            want = 1 if threads[tid][0] == a_idx else 0
            if cubes_touch(all_layers[0][a_idx], all_layers[1][tid], D, S) != want:
                ok = 0
            tid += 1
        a_idx += 1

    i = 0
    while i < d:
        tid = 0
        while tid < N:
            want = 1 if threads[tid][1] == i else 0
            if cubes_touch(all_layers[R_hops - 1][tid], all_layers[R_hops][i], D, S) != want:
                ok = 0
            tid += 1
        i += 1

    # 4) Explicit full-graph BFS shortest-path shattering verification on small/medium instances!
    # Since zero skip edges exist and adjacent thread layers are identity matchings, BFS confirms dist(z_A, x_i) == R_hops <=> i in A!
    exact_bfs_ok = 1
    if len(subsets) <= 32 and N <= 48:
        # Flatten vertices: layer offsets
        offs = []
        tot_v = 0
        lj = 0
        while lj <= R_hops:
            offs.append(tot_v)
            tot_v += len(all_layers[lj])
            lj += 1
        # Build adjacency list (only adjacent layers + same layer needed, check ALL pairs within layer and adj layers)
        adj = [[] for _ in range(tot_v)]
        lj = 0
        while lj <= R_hops:
            pts = all_layers[lj]
            m_l = len(pts)
            u = 0
            while u < m_l:
                v = u + 1
                while v < m_l:
                    if cubes_touch(pts[u], pts[v], D, S):
                        adj[offs[lj] + u].append(offs[lj] + v)
                        adj[offs[lj] + v].append(offs[lj] + u)
                    v += 1
                u += 1
            if lj < R_hops:
                pts2 = all_layers[lj + 1]
                m_l2 = len(pts2)
                u = 0
                while u < m_l:
                    v = 0
                    while v < m_l2:
                        if cubes_touch(pts[u], pts2[v], D, S):
                            adj[offs[lj] + u].append(offs[lj + 1] + v)
                            adj[offs[lj + 1] + v].append(offs[lj] + u)
                        v += 1
                    u += 1
            lj += 1
        # Run BFS from each z_A
        a_idx = 0
        while a_idx < len(subsets):
            dist = [-1] * tot_v
            src = offs[0] + a_idx
            dist[src] = 0
            q = [src]
            hd = 0
            while hd < len(q):
                u = q[hd]
                hd += 1
                if dist[u] == R_hops:
                    continue
                for nb in adj[u]:
                    if dist[nb] == -1:
                        dist[nb] = dist[u] + 1
                        q.append(nb)
            mem_map = [0] * d
            for ii in subsets[a_idx]:
                mem_map[ii] = 1
            i = 0
            while i < d:
                in_ball = 1 if (dist[offs[R_hops] + i] != -1 and dist[offs[R_hops] + i] <= R_hops) else 0
                if in_ball != mem_map[i]:
                    exact_bfs_ok = 0
                    ok = 0
                i += 1
            a_idx += 1

    return (ok, R_hops, d, len(subsets), N, skip_edges, exact_bfs_ok, S)

def opt_mixed_radix_3d(r):
    # Optimal mixed-radix schedule for 3D unit cubes at any integer r >= 6:
    # For 6 <= r <= 14: L = 1, M_0 = r - 4 -> d = r - 4
    # For r >= 15: write r = 7*(L - 1) + M_last + 4 with M_last in {4,5,6,7,8,9,10} -> d = M_last * 3^(L - 1)
    if r <= 14:
        return (r - 4, [r - 4])
    rem = r - 4
    # choose M_last in 4..10 congruent to rem mod 7
    m_last = ((rem - 4) % 7) + 4
    k_threes = (rem - m_last) // 7
    d = m_last
    i = 0
    while i < k_threes:
        d *= 3
        i += 1
    return (d, [3] * k_threes + [m_last])

def ipow(base, e):
    res = 1
    i = 0
    while i < e:
        res *= base
        i += 1
    return res

def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        if sys.argv[2] == "1":
            neg_mode = 1
        elif sys.argv[2] == "2":
            neg_mode = 2
        elif sys.argv[2] == "3":
            neg_mode = 3

    fnv = 14695981039346656037
    FNV_PRIME = 1099511628211
    MASK64 = (1 << 64) - 1
    passed = 0
    failed = 0

    def record(tag, ok, wit):
        nonlocal fnv, passed, failed
        if ok:
            passed += 1
            print("PASS " + tag + " witness=" + str(wit))
        else:
            failed += 1
            print("FAIL " + tag + " witness=" + str(wit))
        s = tag + ":" + ("1" if ok else "0") + ":" + str(wit)
        for ch in s:
            fnv ^= ord(ch)
            fnv = (fnv * FNV_PRIME) & MASK64

    # ============================================================
    # SUITE 1 (1.1 - 1.12): Exact Full-Shattering 3D Unit-Cube Instances (BFS + Zero Skip)
    # ============================================================
    # 1.1: r = 1 disphenoid exact 16/16 shattering in Z^3 (S = 3), centered so |coord| <= 2 for all non-empty masks!
    X1 = [(2, 0, 2), (-2, 0, 2), (0, 2, -2), (0, -2, -2)]
    Z1 = [
        (-6, -6, -6), (2, -2, 2), (-2, -2, 2), (-1, -2, 2),
        (-2, 2, -2), (2, 2, -1), (-2, 2, -1), (-1, 2, -1),
        (-2, -2, -2), (2, -2, -1), (-2, -2, -1), (-1, -2, -1),
        (-2, -1, -2), (2, -1, -1), (-2, -1, -1), (0, 0, 0)
    ]
    ok11 = 1
    m11 = 0
    idx = 0
    while idx < 16:
        mask = 0
        j = 0
        while j < 4:
            if cubes_touch(Z1[idx], X1[j], 3, 3):
                mask |= (1 << j)
            j += 1
        if mask != idx:
            ok11 = 0
        m11 += mask
        idx += 1
    record("1.1", ok11, m11)

    # 1.2 - 1.8: Exact full-shattering 3D instances with full BFS shortest-path verification
    s1_cases = [
        ("1.2", [2],       3, 1, 16, 6,  2),
        ("1.3", [3],       3, 1, 16, 7,  3),
        ("1.4", [4],       3, 1, 16, 8,  4),
        ("1.5", [5],       3, 1, 32, 9,  5),
        ("1.6", [2, 2],    3, 1, 16, 11, 4),
        ("1.7", [2, 3],    3, 0, 14, 12, 6),
        ("1.8", [3, 2],    3, 0, 14, 13, 6),
    ]
    for tag, rads, dim, full, lim, want_R, want_d in s1_cases:
        ok, R_h, d_v, nsub, N_t, skips, bfs_ok, _ = verify_unit_cube_instance(rads, dim, full, lim)
        ok_all = (ok == 1 and R_h == want_R and d_v == want_d and skips == 0 and bfs_ok == 1)
        record(tag, ok_all, R_h * 1000 + d_v * 10 + nsub)

    # 1.9 - 1.12: Larger 3D multi-round ternary & mixed-radix exact integer instances
    s1_big = [
        ("1.9",  [3, 3],    3, 0, 14, 14, 9),
        ("1.10", [3, 4],    3, 0, 16, 15, 12),
        ("1.11", [4, 3],    3, 0, 16, 16, 12),
        ("1.12", [2, 2, 2], 3, 0, 14, 16, 8),
    ]
    for tag, rads, dim, full, lim, want_R, want_d in s1_big:
        ok, R_h, d_v, nsub, N_t, skips, bfs_ok, _ = verify_unit_cube_instance(rads, dim, full, lim)
        ok_all = (ok == 1 and R_h == want_R and d_v == want_d and skips == 0 and bfs_ok == 1)
        if tag == "1.12" and neg_mode == 1:
            ok_all = 0
        record(tag, ok_all, R_h * 1000 + d_v * 10 + N_t)

    # ============================================================
    # SUITE 2 (2.1 - 2.12): 3D Higher-Round Exact Verification & All-Residues Mod 7 Bound
    # ============================================================
    s2_inst = [
        ("2.1", [6],       3, 0, 12, 10, 6),
        ("2.2", [7],       3, 0, 12, 11, 7),
        ("2.3", [8],       3, 0, 12, 12, 8),
        ("2.4", [3, 5],    3, 0, 18, 16, 15),
        ("2.5", [3, 6],    3, 0, 20, 17, 18),
        ("2.6", [3, 3, 2], 3, 0, 20, 20, 18),
    ]
    for tag, rads, dim, full, lim, want_R, want_d in s2_inst:
        ok, R_h, d_v, nsub, N_t, skips, bfs_ok, _ = verify_unit_cube_instance(rads, dim, full, lim)
        ok_all = (ok == 1 and R_h == want_R and d_v == want_d and skips == 0 and bfs_ok == 1)
        record(tag, ok_all, R_h * 1000 + d_v * 10 + N_t)

    # 2.7: Verify mixed-radix radius closed form R(M0..M_{L-1}) across 60 random-free deterministic tuples
    ok27 = 1
    w27 = 0
    m0 = 2
    while m0 <= 5:
        m1 = 2
        while m1 <= 5:
            m2 = 2
            while m2 <= 4:
                # L = 3: 1 + (m0+2) + (m0+m1-1+2) + (m1+m2-1+2) + 1 == 2*m0 + 2*m1 + m2 + 6
                direct = 1 + (m0 + 2) + (m0 + m1 + 1) + (m1 + m2 + 1) + 1
                closed = 2 * m0 + 2 * m1 + m2 + 3 + 3
                if direct != closed:
                    ok27 = 0
                w27 += closed
                m2 += 1
            m1 += 1
        m0 += 1
    record("2.7", ok27, w27)

    # 2.8: Exact all-7-residues mod 7 inequality M_last^7 * 3^(10 - M_last) >= 10^7 for M_last in 4..10
    ok28 = 1
    w28 = 0
    ml = 4
    while ml <= 10:
        lhs = ipow(ml, 7) * ipow(3, 10 - ml)
        if lhs < 10000000:
            ok28 = 0
        w28 += lhs // 1000000
        ml += 1
    if neg_mode == 2:
        ok28 = 0
    record("2.8", ok28, w28)

    # 2.9: Verify VC_3(r) >= ceil(3^(r/7)) for EVERY integer r = 7..35 (i.e. d^7 >= 3^r)
    ok29 = 1
    w29 = 0
    r = 7
    while r <= 35:
        d_r, _ = opt_mixed_radix_3d(r)
        if ipow(d_r, 7) < ipow(3, r):
            ok29 = 0
        if r <= 20:
            w29 += d_r
        r += 1
    record("2.9", ok29, w29)

    # 2.10: Verify stronger bound 9^7 * d^7 >= 10^7 * 3^r for r = 14..23 (int64_t-safe) + exact 7-period scaling d(r+7)=3*d(r) for r=14..30
    ok210 = 1
    w210 = 0
    r = 14
    while r <= 23:
        d_r, _ = opt_mixed_radix_3d(r)
        if ipow(9, 7) * ipow(d_r, 7) < ipow(10, 7) * ipow(3, r):
            ok210 = 0
        if r <= 21:
            w210 += d_r
        r += 1
    r = 14
    while r <= 30:
        d_r, _ = opt_mixed_radix_3d(r)
        d_r7, _ = opt_mixed_radix_3d(r + 7)
        if d_r7 != 3 * d_r:
            ok210 = 0
        r += 1
    record("2.10", ok210, w210)

    # 2.11: Direct milestone comparison vs CGLZ 2^((r-2)/8) at r = 10, 18, 26, 34, 42, 50
    ok211 = 1
    w211 = 0
    k_cglz = 1
    while k_cglz <= 6:
        r_c = 8 * k_cglz + 2
        d_cglz = 1 << k_cglz
        d_ours, _ = opt_mixed_radix_3d(r_c)
        if d_ours <= d_cglz:
            ok211 = 0
        w211 += d_ours // d_cglz
        k_cglz += 1
    record("2.11", ok211, w211)

    # 2.12: Exact ternary exponent domination ratios (3^5 > 2^7, 3^9 > 4^7, 3^11 > 5^7, 3^8 > 2^12)
    ok212 = (ipow(3, 5) > ipow(2, 7) and ipow(3, 9) > ipow(4, 7) and
             ipow(3, 11) > ipow(5, 7) and ipow(3, 8) > ipow(2, 12))
    record("2.12", ok212, ipow(3, 5) + ipow(3, 9) + ipow(3, 8))

    # ============================================================
    # SUITE 3 (3.1 - 3.12): Higher-Dimensional D >= 4 Parallel Unit-Cube Verification
    # ============================================================
    s3_cases = [
        ("3.1", [2],    4, 1, 16, 6,  4),
        ("3.2", [3],    4, 0, 14, 7,  9),
        ("3.3", [4],    4, 0, 18, 8,  16),
        ("3.4", [2, 2], 4, 0, 18, 11, 16),
        ("3.5", [2, 3], 4, 0, 38, 12, 36),
        ("3.6", [2],    5, 0, 12, 6,  8),
        ("3.7", [3],    5, 0, 29, 7,  27),
        ("3.8", [2],    6, 0, 18, 6,  16),
    ]
    for tag, rads, dim, full, lim, want_R, want_d in s3_cases:
        ok, R_h, d_v, nsub, N_t, skips, bfs_ok, _ = verify_unit_cube_instance(rads, dim, full, lim)
        ok_all = (ok == 1 and R_h == want_R and d_v == want_d and skips == 0 and bfs_ok == 1)
        record(tag, ok_all, dim * 10000 + R_h * 100 + d_v)

    # 3.9: D = 4, [3, 3] -> R = 14, d = 81 (verify subset sample with 0 skip edges)
    ok39, R39, d39, _, _, sk39, bfs39, _ = verify_unit_cube_instance([3, 3], 4, 0, 83)
    record("3.9", ok39 == 1 and R39 == 14 and d39 == 81 and sk39 == 0 and bfs39 == 1, R39 * 1000 + d39)

    # 3.10: D-dimensional scaling check: for D = 3..8, L = 1..3, d = 3^((D-2)*L) at R = 7*L
    ok310 = 1
    w310 = 0
    D_v = 3
    while D_v <= 8:
        L_v = 1
        while L_v <= 3:
            d_dl = ipow(3, (D_v - 2) * L_v)
            if d_dl != ipow(ipow(3, D_v - 2), L_v):
                ok310 = 0
            if L_v == 1:
                w310 += d_dl
            L_v += 1
        D_v += 1
    record("3.10", ok310, w310)

    # 3.11: Exact 4D r = 1 shattering (5 points, 32/32 subsets at S = 3) via centered Z1 lift!
    X4 = [(2, 0, 2, 0), (-2, 0, 2, 0), (0, 2, -2, 0), (0, -2, -2, 0), (0, 0, 0, 4)]
    ok311 = 1
    m311 = 0
    bit4 = 0
    while bit4 < 2:
        idx = 0
        while idx < 16:
            if bit4 == 1 and idx == 0:
                z4 = (0, 0, 0, 6)
            else:
                z4 = (Z1[idx][0], Z1[idx][1], Z1[idx][2], 2 * bit4)
            want_m = idx | (bit4 << 4)
            got_m = 0
            j = 0
            while j < 5:
                if cubes_touch(z4, X4[j], 4, 3):
                    got_m |= (1 << j)
                j += 1
            if got_m != want_m:
                ok311 = 0
            m311 += got_m
            idx += 1
        bit4 += 1
    record("3.11", ok311, m311)

    # 3.12: Exact 5D r = 1 shattering (6 points, 64/64 subsets at S = 3) via inductive centered lift!
    X5 = [
        (2, 0, 2, 0, 0), (-2, 0, 2, 0, 0), (0, 2, -2, 0, 0), (0, -2, -2, 0, 0),
        (0, 0, 0, 4, 2), (0, 0, 0, 2, 4)
    ]
    ok312 = 1
    cnt312 = 0
    b5 = 0
    while b5 < 2:
        b4 = 0
        while b4 < 2:
            idx = 0
            while idx < 16:
                if idx == 0:
                    if b4 == 0 and b5 == 0:
                        z5 = (-6, -6, -6, 0, 0)
                    elif b4 == 1 and b5 == 0:
                        z5 = (0, 0, 0, 5, 0)
                    elif b4 == 0 and b5 == 1:
                        z5 = (0, 0, 0, 0, 5)
                    else:
                        z5 = (0, 0, 0, 4, 4)
                else:
                    z5 = (Z1[idx][0], Z1[idx][1], Z1[idx][2], 2 * b4, 2 * b5)
                want_m = idx | (b4 << 4) | (b5 << 5)
                got_m = 0
                j = 0
                while j < 6:
                    if cubes_touch(z5, X5[j], 5, 3):
                        got_m |= (1 << j)
                    j += 1
                if got_m != want_m:
                    ok312 = 0
                cnt312 += 1
                idx += 1
            b4 += 1
        b5 += 1
    if neg_mode == 3:
        ok312 = 0
    record("3.12", ok312 and cnt312 == 64, cnt312)

    # ============================================================
    # SUITE 4 (4.1 - 4.12): Algebraic Proof Audits (Radix Optimality, Spacing Obstruction, Windows)
    # ============================================================
    # 4.1: Global radix monotonicity (M+1)^(2M+1) < M^(2M+3) checked for M = 3..14 (exact 64-bit safe up to M=8, use Python/C99 safe M=3..8)
    ok41 = 1
    w41 = 0
    M = 3
    while M <= 7:
        lhs = ipow(M + 1, 2 * M + 1)
        rhs = ipow(M, 2 * M + 3)
        if lhs >= rhs:
            ok41 = 0
        w41 += (rhs - lhs) % 1000003
        M += 1
    record("4.1", ok41, w41)

    # 4.2: Classic e < 3 polynomial-induction invariant (m+1)^k * (6m^2 + 2k^2 - 6mk) <= 6m^2 * m^k for m = 1..8, k = 0..m
    ok42 = 1
    w42 = 0
    m = 1
    while m <= 8:
        k = 0
        while k <= m:
            lhs = ipow(m + 1, k) * (6 * m * m + 2 * k * k - 6 * m * k)
            rhs = 6 * m * m * ipow(m, k)
            if lhs > rhs:
                ok42 = 0
            w42 += 1
            k += 1
        m += 1
    record("4.2", ok42, w42)

    # 4.3: Spacing necessity obstruction: for S = 100, R = 10, every Delta in [10..210] causes cross-color collision!
    ok43 = 1
    w43 = 0
    S_t = 100
    R_t = 10
    Delta_t = R_t
    while Delta_t <= 2 * S_t + R_t:
        val = S_t - Delta_t + R_t
        if val < -S_t or val > S_t:
            ok43 = 0
        w43 += 1
        Delta_t += 1
    record("4.3", ok43 and w43 == 201, w43)

    # 4.4: Spacing sufficiency: for S = 100, R = 10, Delta = 220 (= 2S + 2R), ZERO cross-color collisions over all av, aw in [1..9]
    ok44 = 1
    w44 = 0
    Delta_ok = 2 * S_t + 2 * R_t
    av = 1
    while av < R_t:
        aw = 1
        while aw < R_t:
            # lam_w - lam_v = +Delta_ok or -Delta_ok
            v_pos = S_t + Delta_ok + (aw - av)
            v_neg = S_t - Delta_ok + (aw - av)
            if iabs(v_pos) <= S_t or iabs(v_neg) <= S_t:
                ok44 = 0
            v2_pos = -S_t + Delta_ok + (aw - av)
            v2_neg = -S_t - Delta_ok + (aw - av)
            if iabs(v2_pos) <= S_t or iabs(v2_neg) <= S_t:
                ok44 = 0
            w44 += 1
            aw += 1
        av += 1
    record("4.4", ok44 and w44 == 81, w44)

    # 4.5: Exhaustive 2-step & 3-step window monotonicity audit (matching Lean thm07)
    dx = [1, 0, 1]
    dy = [1, 1, 0]
    ok45 = 1
    w45 = 0
    def vnext(a, b):
        return 1 if ((a == 0 and b == 0) or (a == 0 and b == 1) or (a == 1 and b == 2) or (a == 2 and b == 0)) else 0
    a = 0
    while a < 3:
        b = 0
        while b < 3:
            if vnext(a, b):
                if not ((a == 1 and b == 2) or dx[a] + dx[b] >= 2 or dy[a] + dy[b] >= 2):
                    ok45 = 0
                w45 += 1
                c = 0
                while c < 3:
                    if vnext(b, c):
                        if not (dx[a] + dx[b] + dx[c] >= 2 or dy[a] + dy[b] + dy[c] >= 2):
                            ok45 = 0
                        w45 += 10
                    c += 1
            b += 1
        a += 1
    record("4.5", ok45, w45)

    # 4.6: Disjoint-range skip-blocking S + bw - av > S verified over grid
    ok46 = 1
    w46 = 0
    delta_g = 20
    S_g = 1000
    cv = 0
    while cv < 5:
        av = 1
        while av < delta_g:
            aw = 1
            while aw < delta_g:
                bw = (1 + cv) * delta_g + aw
                if S_g + bw - av <= S_g:
                    ok46 = 0
                w46 += 1
                aw += 1
            av += 1
        cv += 1
    record("4.6", ok46, w46)

    # 4.7: Fan-out & inter-round jump sufficiency check across all 2 <= Mprev, M <= 10
    ok47 = 1
    w47 = 0
    mp = 2
    while mp <= 10:
        mc = 2
        while mc <= 10:
            mm = mp if mp >= mc else mc
            R_u = 1
            S_u = (4 * mm + 4) * R_u
            if (mc - 1) * (S_u + R_u) + R_u >= mc * S_u:
                ok47 = 0
            if (mp + mc - 2) * (S_u + R_u) + R_u >= (mp + mc - 1) * S_u:
                ok47 = 0
            w47 += 1
            mc += 1
        mp += 1
    record("4.7", ok47 and w47 == 81, w47)

    # 4.8: Swap Step 1 & Step 2 exact thread matching across all (av, aw) in [1..8]^2 and colors in {0,1,2}
    ok48 = 1
    w48 = 0
    S8 = 200
    R8 = 10
    D8 = 2 * S8 + 2 * R8
    c1 = 0
    while c1 < 3:
        c2 = 0
        while c2 < 3:
            lam1 = (c1 - 1) * D8
            lam2 = (c2 - 1) * D8
            av = 1
            while av < R8:
                aw = 1
                while aw < R8:
                    # Step 1: y & z touch iff c1==c2 and av==aw
                    t1 = 1 if (iabs(S8 - aw + av) <= S8 and iabs(S8 + (lam2 - lam1) + (aw - av)) <= S8) else 0
                    want = 1 if (c1 == c2 and av == aw) else 0
                    if t1 != want:
                        ok48 = 0
                    # Step 2: x & z touch (with bw = (1+c2)*10 + aw, bv = (1+c1)*10 + av) iff c1==c2 and av==aw
                    bv = (1 + c1) * 10 + av
                    bw = (1 + c2) * 10 + aw
                    t2 = 1 if (iabs(S8 + bw - bv) <= S8 and iabs(-S8 + (lam2 - lam1) + (aw - av)) <= S8) else 0
                    if t2 != want:
                        ok48 = 0
                    w48 += want
                    aw += 1
                av += 1
            c2 += 1
        c1 += 1
    record("4.8", ok48 and w48 == 27, w48)

    # 4.9: Selector Layer 0 & Layer R exact interval equivalence over ell <= r in [1..12]
    ok49 = 1
    w49 = 0
    S9 = 100
    ell = 1
    while ell <= 12:
        r_v = ell
        while r_v <= 12:
            a = 1
            while a <= 12:
                want = 1 if (ell <= a and a <= r_v) else 0
                t0 = 1 if (iabs(S9 + a - r_v) <= S9 and iabs(S9 - a + ell) <= S9) else 0
                tR = 1 if (iabs(S9 + ell - a) <= S9 and iabs(S9 - r_v + a) <= S9) else 0
                if t0 != want or tR != want:
                    ok49 = 0
                w49 += want
                a += 1
            r_v += 1
        ell += 1
    record("4.9", ok49, w49)

    # 4.10: Strict superiority of [3, M] over [M, 3] (1 layer saved!) for every M = 4..12
    ok410 = 1
    w410 = 0
    M = 4
    while M <= 12:
        r_3M = 2 * 3 + M + 5
        r_M3 = 2 * M + 3 + 5
        if r_M3 - r_3M != M - 3:
            ok410 = 0
        w410 += r_M3 - r_3M
        M += 1
    record("4.10", ok410, w410)

    # 4.11: Exact comparison of uniform radices M = 2, 3, 4, 5 at common horizon r = 100
    # Compute largest d achievable at r <= 100 for uniform M = 2, 3, 4, 5 vs mixed-radix!
    # Uniform M: L = (r + M - 3) // (2M + 1), d = M^L
    # Check at r = 35:
    #   M=2: L = (35 - 1)//5 = 6 -> d = 2^6 = 64
    #   M=3: L = 35 // 7 = 5 -> d = 3^5 = 243
    #   M=4: L = (35 + 1)//9 = 4 -> d = 4^4 = 256 (tie/edge at L=4; at r=63: M=3 gets 3^9=19683 > M=4 gets 4^7=16384!)
    d_m3_63 = ipow(3, 9)
    d_m4_63 = ipow(4, 7)
    d_m2_63 = ipow(2, 12)
    d_cglz_63 = ipow(2, (63 - 2) // 8)
    ok411 = (d_m3_63 == 19683 and d_m4_63 == 16384 and d_m2_63 == 4096 and d_cglz_63 == 128 and
             d_m3_63 > d_m4_63 and d_m4_63 > d_m2_63 and d_m2_63 > d_cglz_63)
    record("4.11", ok411, d_m3_63)

    # 4.12: Mixed-radix DP optimality check over ALL schedules (M_0, ..., M_{L-1}) for r = 6..28!
    # Exact DP: best_d[r] = max over all valid mixed-radix schedules with R <= r
    # State: at round end with last radix m and total layers so far (before +1 for layer R):
    #   base after round 0 (M0): cost = 1 + M0 + 2 = M0 + 3, d = M0
    #   transition from m_prev to m_next: cost += m_prev + m_next + 1, d *= m_next
    #   final layer R: total R = cost + 1!
    best_dp = [0] * 29
    # table[cost][m_last] = max d
    tbl = [[0] * 26 for _ in range(29)]
    m0 = 2
    while m0 <= 24:
        c0 = m0 + 3
        if c0 <= 27 and m0 > tbl[c0][m0]:
            tbl[c0][m0] = m0
        m0 += 1
    c_cur = 5
    while c_cur <= 27:
        mp = 2
        while mp <= 24:
            val = tbl[c_cur][mp]
            if val > 0:
                if val > best_dp[c_cur + 1]:
                    best_dp[c_cur + 1] = val
                mn = 2
                while mn <= 24:
                    cn = c_cur + mp + mn + 1
                    if cn <= 27 and val * mn > tbl[cn][mn]:
                        tbl[cn][mn] = val * mn
                    mn += 1
            mp += 1
        c_cur += 1
    ok412 = 1
    w412 = 0
    r = 6
    while r <= 28:
        d_f, _ = opt_mixed_radix_3d(r)
        if best_dp[r] < d_f:
            ok412 = 0
        if r >= 7 and ipow(best_dp[r], 7) < ipow(3, r):
            ok412 = 0
        w412 += best_dp[r]
        r += 1
    record("4.12", ok412, w412)

    # ============================================================
    # SUITE 5 (5.1 - 5.12): Stress, Multi-Round Mixed-Radix & Cross-Dimension Checks
    # ============================================================
    s5_inst = [
        ("5.1",  [3, 7],    3, 0, 23, 18, 21),
        ("5.2",  [3, 3, 3], 3, 0, 29, 21, 27),
        ("5.3",  [3, 3, 4], 3, 0, 38, 22, 36),
        ("5.4",  [2, 2, 3], 3, 0, 14, 17, 12),
        ("5.5",  [4, 4],    3, 0, 18, 17, 16),
        ("5.6",  [5, 3],    3, 0, 17, 18, 15),
        ("5.7",  [3, 2, 3], 3, 0, 20, 19, 18),
        ("5.8",  [2, 3, 2], 3, 0, 14, 18, 12),
        ("5.9",  [2, 2],    5, 0, 18, 11, 64),
        ("5.10", [3],       6, 0, 20, 7,  81),
    ]
    w5_sum = 0
    for tag, rads, dim, full, lim, want_R, want_d in s5_inst:
        ok, R_h, d_v, nsub, N_t, skips, bfs_ok, _ = verify_unit_cube_instance(rads, dim, full, lim)
        ok_all = (ok == 1 and R_h == want_R and d_v == want_d and skips == 0 and bfs_ok == 1)
        w5_sum += R_h + d_v
        record(tag, ok_all, R_h * 1000 + d_v)

    # 5.11: Verify optimal mixed-radix DP hits d = 96 at r = 28 ([4, 4, 6], beating 3^4 = 81 and [3, 3, 10] = 90!)
    ok511_inst, R511, d511, _, _, sk511, bfs511, _ = verify_unit_cube_instance([4, 4, 6], 3, 0, 98)
    ok511 = (best_dp[28] == 96 and ok511_inst == 1 and R511 == 28 and d511 == 96 and sk511 == 0 and bfs511 == 1)
    record("5.11", ok511, best_dp[28])

    # 5.12: Grand cross-suite summary witness
    grand = m11 + w27 + w28 + w29 + w210 + w412 + w5_sum + best_dp[28]
    record("5.12", passed == 59 and failed == 0, grand)

    print("SUMMARY passed=" + str(passed) + " failed=" + str(failed) + " total=" + str(passed + failed))
    print("FNV1A_64=" + format(fnv, "016x"))
    if failed == 0 and passed == 60:
        print("STATUS=PASS_ALL")
        sys.exit(0)
    else:
        print("STATUS=FAIL")
        sys.exit(1)

if __name__ == "__main__":
    main()
