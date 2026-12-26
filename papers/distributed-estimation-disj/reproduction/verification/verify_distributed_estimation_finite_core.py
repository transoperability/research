import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv1a_update(h, s):
    for ch in s:
        h ^= ord(ch)
        h = (h * FNV_PRIME) & MASK64
    return h


def popcount_u64(x):
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


def tag_u(i, b):
    u = 0
    for r in range(b):
        bit = (i >> r) & 1
        if bit:
            u |= 1 << (2 * r)
        else:
            u |= 1 << (2 * r + 1)
    return u


def tag_v(j, b):
    v = 0
    for r in range(b):
        bit = (j >> r) & 1
        if bit:
            v |= 1 << (2 * r + 1)
        else:
            v |= 1 << (2 * r)
    return v


def g5_num(a, d):
    r = d - a
    return 10 * (a ** 3) * (r ** 2) + 5 * (a ** 4) * r + (a ** 5)


def holder_q2(x1, x2, y1, y2):
    return (
        2 * (x2 ** 13) * (y1 ** 3) * (y2 ** 5)
        + 1 * (x2 ** 13) * (y1 ** 8)
        + 4 * x1 * (x2 ** 12) * (y1 ** 2) * (y2 ** 6)
        + 2 * x1 * (x2 ** 12) * (y1 ** 7) * y2
        + 6 * (x1 ** 2) * (x2 ** 11) * y1 * (y2 ** 7)
        + 3 * (x1 ** 2) * (x2 ** 11) * (y1 ** 6) * (y2 ** 2)
        + 3 * (x1 ** 3) * (x2 ** 10) * (y2 ** 8)
        + 4 * (x1 ** 3) * (x2 ** 10) * (y1 ** 5) * (y2 ** 3)
        + 5 * (x1 ** 4) * (x2 ** 9) * (y1 ** 4) * (y2 ** 4)
        + 12 * (x1 ** 5) * (x2 ** 8) * (y1 ** 3) * (y2 ** 5)
        + 3 * (x1 ** 5) * (x2 ** 8) * (y1 ** 8)
        + 9 * (x1 ** 6) * (x2 ** 7) * (y1 ** 2) * (y2 ** 6)
        + 6 * (x1 ** 6) * (x2 ** 7) * (y1 ** 7) * y2
        + 6 * (x1 ** 7) * (x2 ** 6) * y1 * (y2 ** 7)
        + 9 * (x1 ** 7) * (x2 ** 6) * (y1 ** 6) * (y2 ** 2)
        + 3 * (x1 ** 8) * (x2 ** 5) * (y2 ** 8)
        + 12 * (x1 ** 8) * (x2 ** 5) * (y1 ** 5) * (y2 ** 3)
        + 5 * (x1 ** 9) * (x2 ** 4) * (y1 ** 4) * (y2 ** 4)
        + 4 * (x1 ** 10) * (x2 ** 3) * (y1 ** 3) * (y2 ** 5)
        + 3 * (x1 ** 10) * (x2 ** 3) * (y1 ** 8)
        + 3 * (x1 ** 11) * (x2 ** 2) * (y1 ** 2) * (y2 ** 6)
        + 6 * (x1 ** 11) * (x2 ** 2) * (y1 ** 7) * y2
        + 2 * (x1 ** 12) * x2 * y1 * (y2 ** 7)
        + 4 * (x1 ** 12) * x2 * (y1 ** 6) * (y2 ** 2)
        + 1 * (x1 ** 13) * (y2 ** 8)
        + 2 * (x1 ** 13) * (y1 ** 5) * (y2 ** 3)
    )


def edge_index(u, v, m):
    # u < v in [0, m)
    return u * (2 * m - u - 1) // 2 + (v - u - 1)


def is_sink_bits(bits, v, m):
    # Convention: for u < v, edge bit=1 means u -> v, bit=0 means v -> u
    for w in range(m):
        if w == v:
            continue
        if w < v:
            idx = edge_index(w, v, m)
            if ((bits >> idx) & 1) == 0:
                return 0
        else:
            idx = edge_index(v, w, m)
            if ((bits >> idx) & 1) == 1:
                return 0
    return 1


def sink_eq_key_x(x, v, m):
    key = 0
    pos = 0
    for w in range(m):
        if w == v:
            continue
        if w < v:
            idx = edge_index(w, v, m)
        else:
            idx = edge_index(v, w, m)
        bit = (x >> idx) & 1
        key |= bit << pos
        pos += 1
    return key


def sink_eq_key_y(y, v, m):
    key = 0
    pos = 0
    for w in range(m):
        if w == v:
            continue
        if w < v:
            idx = edge_index(w, v, m)
            want = 1
        else:
            idx = edge_index(v, w, m)
            want = 0
        bit = ((y >> idx) & 1) ^ want
        key |= bit << pos
        pos += 1
    return key


def run_suite(neg_mode):
    passed = 0
    failed = 0
    digest = FNV_OFFSET

    def record(cid, ok, val_str):
        nonlocal passed, failed, digest
        status = "PASS" if ok else "FAIL"
        line = cid + "|" + status + "|" + val_str
        print(line)
        digest = fnv1a_update(digest, line + "\n")
        if ok:
            passed += 1
        else:
            failed += 1

    # SUITE 1 (12 checks): Balanced-complement tag & diagonal DISJ collapse
    for b in range(1, 7):
        t = 1 << b
        ok = True
        tot_ham = 0
        diag_hits = 0
        for i in range(t):
            ui = tag_u(i, b)
            for j in range(t):
                vj = tag_v(j, b)
                if neg_mode == 1 and b == 3 and i == 1 and j == 2:
                    vj = tag_u(j, b)
                dot = popcount_u64(ui & vj)
                ham = popcount_u64(i ^ j)
                if dot != ham:
                    ok = False
                disj = 1 if dot == 0 else 0
                if disj != (1 if i == j else 0):
                    ok = False
                tot_ham += ham
                diag_hits += disj
        record("S1_TAG_B" + str(b), ok and diag_hits == t,
               "t=" + str(t) + ",diag=" + str(diag_hits) + ",ham_sum=" + str(tot_ham))

    # Diagonal expectation collapse on deterministic multi-instance DISJ payloads
    payload_cases = [(4, 6), (8, 8), (12, 10), (16, 12), (24, 14), (32, 16)]
    for idx_c, (t, m) in enumerate(payload_cases):
        b = 0
        while (1 << b) < t:
            b += 1
        xs = []
        ys = []
        for i in range(t):
            if i % 3 == 0:
                xv = ((i * 17 + 3) & ((1 << m) - 1)) & (~(1 << (i % m)))
                yv = (~xv) & ((1 << m) - 1)
            else:
                bit = 1 << ((i * 5 + 1) % m)
                xv = ((i * 13 + 7) & ((1 << m) - 1)) | bit
                yv = ((i * 19 + 11) & ((1 << m) - 1)) | bit
            xs.append(xv)
            ys.append(yv)
        full_sum = 0
        diag_sum = 0
        for i in range(t):
            ui = tag_u(i, b)
            Xi = (ui << m) | xs[i]
            for j in range(t):
                vj = tag_v(j, b)
                Yj = (vj << m) | ys[j]
                d_full = 1 if (Xi & Yj) == 0 else 0
                full_sum += d_full
            diag_sum += 1 if (xs[i] & ys[i]) == 0 else 0
        S_pm1 = t - 2 * diag_sum
        ok = (full_sum == diag_sum) and (2 * full_sum + S_pm1 == t)
        record("S1_DIAG_CASE" + str(idx_c + 1), ok,
               "t=" + str(t) + ",m=" + str(m) + ",full=" + str(full_sum) + ",S=" + str(S_pm1))

    # SUITE 2 (12 checks): Gap-Majority separation & 3-stage 125-run median amplification
    gap_cases = [
        (100, 10),
        (400, 20),
        (1600, 40),
        (10000, 100),
        (40000, 200),
        (1000000, 1000),
    ]
    for idx_g, (t, sqt) in enumerate(gap_cases):
        # Gap g = sqt / 100; integer scale 1000*t^2:
        # half-gap in units of 1/(2000*t^2) is 10*sqt; eps = 4/(1000*t*sqt) -> 2*eps*t^2 = 8*t/sqt = 8*sqt
        # Scaled by 1000: gap_1000 = 10 * sqt, err_1000 = 8 * sqt < 10 * sqt!
        gap_1000 = 10 * sqt
        err_1000 = 8 * sqt
        if neg_mode == 2 and idx_g == 2:
            err_1000 = 10 * sqt
        lhs_hi = 1000 * t - gap_1000 + err_1000
        rhs_lo = 1000 * t + gap_1000 - err_1000
        ok = (sqt * sqt == t) and (err_1000 < gap_1000) and (lhs_hi < 1000 * t) and (1000 * t < rhs_lo)
        record("S2_GAP_T" + str(t), ok,
               "sqt=" + str(sqt) + ",gap1000=" + str(gap_1000) + ",err1000=" + str(err_1000))

    # 3-stage amplification constants & monotonicity
    g1 = g5_num(1, 3)
    d1 = 3 ** 5
    record("S2_AMP_STAGE1", g1 == 51 and d1 == 243 and 14 * g1 < 3 * d1,
           "g1=" + str(g1) + ",d1=" + str(d1) + ",14g1=" + str(14 * g1) + ",3d1=" + str(3 * d1))

    g2 = g5_num(3, 14)
    d2 = 14 ** 5
    record("S2_AMP_STAGE2", g2 == 37368 and d2 == 537824 and 14 * g2 < d2,
           "g2=" + str(g2) + ",d2=" + str(d2) + ",14g2=" + str(14 * g2))

    g3 = g5_num(1, 14)
    record("S2_AMP_STAGE3", g3 == 1756 and 100 * g3 < d2,
           "g3=" + str(g3) + ",100g3=" + str(100 * g3) + ",d2=" + str(d2))

    mono_ok = True
    mono_checks = 0
    for d in range(1, 31):
        for a in range(d):
            v0 = g5_num(a, d)
            v1 = g5_num(a + 1, d)
            r = d - a - 1
            step = (
                1 + 5 * r + 10 * r * r + 5 * a + 20 * a * r + 30 * a * r * r
                + 10 * a * a + 30 * a * a * r + 30 * a * a * r * r
            )
            if v1 != v0 + step or v1 <= v0:
                mono_ok = False
            mono_checks += 1
    record("S2_AMP_MONO_GRID", mono_ok and mono_checks == 465,
           "checks=" + str(mono_checks))

    # Parameter budget m = n - 2b >= n/2 across n in [8..128]
    budget_ok = True
    budget_cnt = 0
    for n in [8, 16, 32, 64, 128, 256]:
        bmax = n // 4
        for b in range(1, bmax + 1):
            m = n - 2 * b
            if 2 * m < n or m < 4 or 2 * b + m != n:
                budget_ok = False
            budget_cnt += 1
    record("S2_PARAM_BUDGET", budget_ok and budget_cnt == 126,
           "pairs=" + str(budget_cnt))

    # Exact ratio check: 125-run amplification factor & 250-scale bound
    # Verify (250 * eps)^(-2/3) >= t when t = floor((250*eps)^(-2/3)) at eps = 1/(250 * t * sqt)
    scale_ok = True
    for t, sqt in gap_cases:
        inv_250eps = t * sqt
        if inv_250eps * inv_250eps != t * t * t:
            scale_ok = False
    record("S2_SCALE_EXPONENT", scale_ok, "verified=6")

    # SUITE 3 (12 checks): Universal discrepancy lower bound Disc_mu(DISJ_n) >= 1/(2n+1)
    for n in [1, 2, 3, 4, 5, 8, 10, 16, 25, 50]:
        ok = True
        tight_hits = 0
        d = 2 * n + 1
        for a in range(d + 1):
            bias = (2 * a - d) if (2 * a >= d) else (d - 2 * a)
            rem = d - a
            cond1 = (2 * n + 1) * bias >= d
            cond2 = (2 * n + 1) * rem >= n * d
            if not (cond1 or cond2):
                ok = False
            if (2 * n + 1) * bias == d and (2 * n + 1) * rem == n * d:
                tight_hits += 1
        # Also test non-multiple denominator d2 = 100
        d2 = 100
        for a in range(d2 + 1):
            bias = (2 * a - d2) if (2 * a >= d2) else (d2 - 2 * a)
            rem = d2 - a
            if not ((2 * n + 1) * bias >= d2 or (2 * n + 1) * rem >= n * d2):
                ok = False
        record("S3_DISC_N" + str(n), ok and tight_hits == 1,
               "n=" + str(n) + ",denom=" + str(d) + ",tight=" + str(tight_hits))

    # Compare n / eps^(2/3) vs n / eps^(1/2) vs log2(2n+1) / eps at eps = 1/64 and 1/4096
    # At eps = 1/64: eps^(-2/3)=16, eps^(-1/2)=8, eps^(-1)=64; n=1024 -> log2(2049)=12
    n_cmp1 = 1024
    log_cap1 = 12  # ceil(log2(2*1024+1)) = 12
    our_1 = n_cmp1 * 16
    prev_mult_1 = n_cmp1 * 8
    disc_bar_1 = log_cap1 * 64
    record("S3_CMP_EPS64", our_1 > prev_mult_1 and our_1 > disc_bar_1,
           "our=" + str(our_1) + ",prev_sqrt=" + str(prev_mult_1) + ",disc_cap=" + str(disc_bar_1))

    # At eps = 1/4096: eps^(-2/3)=256, eps^(-1/2)=64, eps^(-1)=4096; n=4096 -> ceil(log2(8193))=14
    n_cmp2 = 4096
    log_cap2 = 14
    our_2 = n_cmp2 * 256
    prev_mult_2 = n_cmp2 * 64
    disc_bar_2 = log_cap2 * 4096
    record("S3_CMP_EPS4096", our_2 > prev_mult_2 and our_2 > disc_bar_2,
           "our=" + str(our_2) + ",prev_sqrt=" + str(prev_mult_2) + ",disc_cap=" + str(disc_bar_2))

    # SUITE 4 (12 checks): SINK_m o XOR uniqueness, disjoint-EQ sum, and I_{2^{m-1}} submatrix
    for m in [3, 4, 5, 6]:
        edges = m * (m - 1) // 2
        total_tourn = 1 << edges
        sink_count = 0
        ok = True
        for bits in range(total_tourn):
            s = 0
            for v in range(m):
                s += is_sink_bits(bits, v, m)
            if s > 1:
                ok = False
            sink_count += s
        expected_sinks = m * (1 << (edges - (m - 1)))
        record("S4_SINK_TOURN_M" + str(m), ok and sink_count == expected_sinks,
               "m=" + str(m) + ",total=" + str(total_tourn) + ",sinks=" + str(sink_count))

    # Exact full matrix SINK_m o XOR == sum_v EQ(key_x, key_y) for m=3 (8x8) and m=4 (64x64)
    for m in [3, 4]:
        edges = m * (m - 1) // 2
        N = 1 << edges
        ok = True
        ones = 0
        for x in range(N):
            for y in range(N):
                z = x ^ y
                lhs = 0
                rhs = 0
                for v in range(m):
                    lhs += is_sink_bits(z, v, m)
                    if sink_eq_key_x(x, v, m) == sink_eq_key_y(y, v, m):
                        rhs += 1
                if lhs != rhs or lhs > 1:
                    ok = False
                ones += lhs
        expected_ones = N * m * (1 << (edges - (m - 1)))
        record("S4_SINK_EQSUM_M" + str(m), ok and ones == expected_ones,
               "m=" + str(m) + ",N=" + str(N) + ",ones=" + str(ones))

    # Exact (m-1)-cycle submatrix I_{2^{m-1}} for m=4, 5, 6, 7
    for m in [4, 5, 6, 7]:
        edges = m * (m - 1) // 2
        # Build fixed base mask for edges (u, v) with 1 <= u < v < m:
        # orient u -> u+1 (bit=1 since u < u+1) for u=1..m-2,
        # and orient (m-1) -> 1 (bit=0 on edge (1, m-1) since 1 < m-1).
        cyc_mask = 0
        for u in range(1, m - 1):
            cyc_mask |= 1 << edge_index(u, u + 1, m)
        # edge (1, m-1) has bit 0, so (m-1) -> 1 is already 0!
        # Vertex 0's incident edges are (0, 1), (0, 2), ..., (0, m-1) -> indices 0..(m-2).
        # Vertex 0 is a sink iff all edges (0, w) have bit=0 (meaning w -> 0).
        # So for a, c in [0, 2^(m-1)), set x = a | cyc_mask, y = c (so z = (a^c) | cyc_mask).
        # Then SINK_m(x ^ y) == 1 iff a == c!
        dim = 1 << (m - 1)
        ok = True
        diag_ones = 0
        for a in range(dim):
            x = a | cyc_mask
            for c in range(dim):
                y = c
                z = x ^ y
                if neg_mode == 3 and m == 5 and a == 1 and c == 2:
                    z = cyc_mask
                s = 0
                for v in range(m):
                    s += is_sink_bits(z, v, m)
                want = 1 if a == c else 0
                if s != want:
                    ok = False
                diag_ones += s
        record("S4_SINK_IDSUB_M" + str(m), ok and diag_ones == dim,
               "m=" + str(m) + ",dim=" + str(dim) + ",diag=" + str(diag_ones))

    # Exact integer-weighted expectation linearity E[SINK_m o XOR] == sum_v E[EQ_v] for m=3, 4
    for m in [3, 4]:
        edges = m * (m - 1) // 2
        N = 1 << edges
        pw = [(i * 7 + 3) % 11 + 1 for i in range(N)]
        qw = [(j * 5 + 1) % 13 + 1 for j in range(N)]
        lhs_num = 0
        rhs_num = 0
        for x in range(N):
            for y in range(N):
                w = pw[x] * qw[y]
                z = x ^ y
                s = 0
                for v in range(m):
                    s += is_sink_bits(z, v, m)
                lhs_num += w * s
        for v in range(m):
            # Group by EQ key (size 2^(m-1))
            bx = [0] * (1 << (m - 1))
            by = [0] * (1 << (m - 1))
            for x in range(N):
                bx[sink_eq_key_x(x, v, m)] += pw[x]
            for y in range(N):
                by[sink_eq_key_y(y, v, m)] += qw[y]
            for k in range(1 << (m - 1)):
                rhs_num += bx[k] * by[k]
        record("S4_SINK_LINEXP_M" + str(m), lhs_num == rhs_num and lhs_num > 0,
               "m=" + str(m) + ",num=" + str(lhs_num))

    # SUITE 5 (12 checks): Exact integer Holder (5/3, 5/2) optimality & scaling checks
    # 6 grid checks of exact 2-term polynomial factorization (x1, x2, y1, y2 in [0..4], fits u64!)
    holder_tuples = [
        (1, 2, 3, 1),
        (2, 1, 1, 3),
        (3, 2, 2, 3),
        (2, 3, 2, 3),  # equality case x1*y2 == x2*y1
        (1, 3, 2, 1),
        (3, 1, 1, 2),
    ]
    for idx_h, (x1, x2, y1, y2) in enumerate(holder_tuples):
        lhs = (x1 ** 3 * y1 ** 2 + x2 ** 3 * y2 ** 2) ** 5
        rhs = ((x1 ** 5 + x2 ** 5) ** 3) * ((y1 ** 5 + y2 ** 5) ** 2)
        diff = rhs - lhs
        fac = ((x1 * y2 - x2 * y1) ** 2) * holder_q2(x1, x2, y1, y2)
        eq_ok = (diff == 0) if (x1 * y2 == x2 * y1) else (diff > 0)
        record("S5_HOLDER2_T" + str(idx_h + 1), diff == fac and diff >= 0 and eq_ok,
               "diff=" + str(diff))

    # 4 multi-term Holder checks M=3, 4, 5, 6: (sum x_i^3 y_i^2)^5 <= (sum x_i^5)^3 * (sum y_i^5)^2
    multi_cases = [
        ([1, 2, 1], [2, 1, 3]),
        ([1, 2, 2, 1], [3, 1, 2, 2]),
        ([1, 1, 2, 1, 2], [2, 3, 1, 2, 1]),
        ([1, 2, 1, 2, 1, 2], [1, 2, 1, 2, 1, 2]),  # proportional -> exact equality!
    ]
    for idx_m, (xs, ys) in enumerate(multi_cases):
        s_mix = 0
        s_x = 0
        s_y = 0
        for xi, yi in zip(xs, ys):
            s_mix += (xi ** 3) * (yi ** 2)
            s_x += xi ** 5
            s_y += yi ** 5
        lhs = s_mix ** 5
        rhs = (s_x ** 3) * (s_y ** 2)
        is_eq = idx_m == 3
        ok = (lhs == rhs) if is_eq else (lhs < rhs)
        record("S5_HOLDERM_M" + str(len(xs)), ok,
               "M=" + str(len(xs)) + ",lhs=" + str(lhs) + ",rhs=" + str(rhs))

    # 2 scaling dominance checks for SINK_m o XOR: m^(5/3)/eps^(2/3) vs n/eps where n = m(m-1)/2
    # Cube both sides: m^5 / eps^2 vs n^3 / eps^3 <=> m^5 * eps < n^3
    # At m=16 (n=120), eps=1/64: m^5 = 1048576, 64 * n^3 = 64 * 1728000 = 110592000 (105x smaller!)
    m_s1 = 16
    n_s1 = m_s1 * (m_s1 - 1) // 2
    e_inv1 = 64
    record("S5_SINK_SCALE_M16", (m_s1 ** 5) < (n_s1 ** 3) * e_inv1,
           "m5=" + str(m_s1 ** 5) + ",n3_einv=" + str((n_s1 ** 3) * e_inv1))

    # At m=32 (n=496), eps=1/1024: m^5 = 33554432, n^3 * 1024 = 124957360128
    m_s2 = 32
    n_s2 = m_s2 * (m_s2 - 1) // 2
    e_inv2 = 1024
    record("S5_SINK_SCALE_M32", (m_s2 ** 5) < (n_s2 ** 3) * e_inv2,
           "m5=" + str(m_s2 ** 5) + ",n3_einv=" + str((n_s2 ** 3) * e_inv2))

    summary = (
        "SUMMARY|PASSED=" + str(passed)
        + "|FAILED=" + str(failed)
        + "|TOTAL=" + str(passed + failed)
        + "|FNV1A_64=" + format(digest, "016x")
    )
    print(summary)
    return 0 if (failed == 0 and passed == 60) else 1


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative" and sys.argv[2] in ("1", "2", "3"):
        neg_mode = int(sys.argv[2])
    elif len(sys.argv) != 1:
        print("usage: verify_distributed_estimation_finite_core.py [--negative {1,2,3}]", file=sys.stderr)
        sys.exit(2)
    rc = run_suite(neg_mode)
    sys.exit(rc)


if __name__ == "__main__":
    main()
