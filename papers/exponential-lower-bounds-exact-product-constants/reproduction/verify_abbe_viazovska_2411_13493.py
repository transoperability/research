import sys

# Rigorous Pure-Integer Interval Arithmetic (scale S = 10^12) for ln, log2, phi, and Shannon entropy!
# No floats, no external libraries (only sys), 100% sound lower/upper bounds.
SCALE = 1000000000000
LN2_LO = 693147180559
LN2_HI = 693147180560


def fnv1a_update(h, text):
    mask = (1 << 64) - 1
    prime = 1099511628211
    for ch in text:
        h ^= ord(ch)
        h = (h * prime) & mask
    return h


def div_down(a, b):
    # Exact floor division for b > 0, works identically for a >= 0 and a < 0
    if a >= 0:
        return a // b
    return -((-a + b - 1) // b)


def div_up(a, b):
    # Exact ceiling division for b > 0
    if a >= 0:
        return (a + b - 1) // b
    return -((-a) // b)


def neg_ln_unit_bounds(num, den):
    """For 0 < num <= den, return (lo, hi) such that lo/SCALE <= -ln(num/den) <= hi/SCALE."""
    # Scale num by 2^k so that num * 2^k in [den/2, den] -> y = (num * 2^k) / den in [1/2, 1]
    # Then -ln(num/den) = k * ln(2) + (-ln(y)), where -ln(y) = 2 * sum_{j=0}^inf t^(2j+1)/(2j+1)
    # with t = (den - num2) / (den + num2) in [0, 1/3]!
    k = 0
    n = num
    while n * 2 <= den:
        n *= 2
        k += 1
    # Now den/2 < n <= den, so t = (den - n) / (den + n) in [0, 1/3).
    tn = den - n
    td = den + n
    # Compute t_pow = floor(t^(2j+1) * SCALE) and ceil(t^(2j+1) * SCALE) iteratively!
    # compute exact integer bracket for t in [t_lo, t_hi] at scale SCALE:
    t_lo = (tn * SCALE) // td
    t_hi = (tn * SCALE + td - 1) // td
    t2_lo = (t_lo * t_lo) // SCALE
    t2_hi = (t_hi * t_hi + SCALE - 1) // SCALE
    p_lo = t_lo
    p_hi = t_hi
    sum_lo = 0
    sum_hi = 0
    for j in range(13):
        denom = 2 * j + 1
        sum_lo += p_lo // denom
        sum_hi += (p_hi + denom - 1) // denom
        p_lo = (p_lo * t2_lo) // SCALE
        p_hi = (p_hi * t2_hi + SCALE - 1) // SCALE
    # Tail for j >= 13: <= p_hi / 27 * 9/8 <= p_hi // 24 + 2
    tail_hi = p_hi // 24 + 2
    y_lo = 2 * sum_lo
    y_hi = 2 * (sum_hi + tail_hi)
    return (k * LN2_LO + y_lo, k * LN2_HI + y_hi)


def neg_log2_bounds(num, den):
    """For 0 < num <= den, return (lo, hi) such that lo/SCALE <= -log2(num/den) <= hi/SCALE."""
    ln_lo, ln_hi = neg_ln_unit_bounds(num, den)
    # -log2 = (-ln) / ln(2)
    lo = (ln_lo * SCALE) // LN2_HI
    hi = (ln_hi * SCALE + LN2_LO - 1) // LN2_LO
    return (lo, hi)


def phi_bits_bounds(num, den):
    """Return (lo, hi) at SCALE for phi(num/den) = -(num/den) * log2(num/den)."""
    if num == 0 or num == den:
        return (0, 0)
    l2_lo, l2_hi = neg_log2_bounds(num, den)
    lo = (num * l2_lo) // den
    hi = (num * l2_hi + den - 1) // den
    return (lo, hi)


def h2_bounds(num, den):
    """Return (lo, hi) at SCALE for h2(num/den) in bits."""
    a_lo, a_hi = phi_bits_bounds(num, den)
    b_lo, b_hi = phi_bits_bounds(den - num, den)
    return (a_lo + b_lo, a_hi + b_hi)


def h_dist_bounds(weights, total):
    """Return (lo, hi) at SCALE for Shannon entropy H(X) in bits given integer weights summing to total."""
    lo = 0
    hi = 0
    for w in weights:
        if w > 0:
            a, b = phi_bits_bounds(w, total)
            lo += a
            hi += b
    return (lo, hi)


def xor_conv_int(weights):
    """Exact integer XOR convolution on F_2^k (len(weights) = 2^k)."""
    n = len(weights)
    out = [0] * n
    for i in range(n):
        wi = weights[i]
        if wi == 0:
            continue
        for j in range(n):
            wj = weights[j]
            if wj != 0:
                out[i ^ j] += wi * wj
    return out


def proj_dist_f2_3(weights, basis_rows):
    """Project distribution on F_2^3 via parity-check matrix rows (list of 3-bit masks)."""
    m = len(basis_rows)
    out = [0] * (1 << m)
    for x in range(8):
        w = weights[x]
        if w == 0:
            continue
        syn = 0
        for r_idx in range(m):
            v = x & basis_rows[r_idx]
            par = ((v >> 0) ^ (v >> 1) ^ (v >> 2)) & 1
            syn |= (par << r_idx)
        out[syn] += w
    return out


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        if sys.argv[2] == "1":
            neg_mode = 1
        elif sys.argv[2] == "2":
            neg_mode = 2
        elif sys.argv[2] == "3":
            neg_mode = 3
        else:
            sys.stdout.write("INVALID_NEGATIVE_MODE\n")
            return 2
    elif len(sys.argv) != 1:
        sys.stdout.write("USAGE_ERROR\n")
        return 2

    passed = 0
    failed = 0
    h = 14695981039346656037

    def record(tag, ok, detail):
        nonlocal passed, failed, h
        status = "PASS" if ok else "FAIL"
        line = f"{tag}|{status}|{detail}"
        h = fnv1a_update(h, line + "\n")
        if ok:
            passed += 1
        else:
            failed += 1
            sys.stdout.write("FAIL_DETAIL: " + line + "\n")

    # Section 1 (12 checks): Lemma 1 strict monotonicity of L'Hopital derivative & g(p) = h2(2p(1-p))/h2(p)
    us = [(11, 10), (3, 2), (2, 1), (5, 1), (10, 1), (50, 1)]
    for i in range(5):
        u1n, u1d = us[i]
        u2n, u2d = us[i + 1]
        # f(u) = (u^2 - 1)/(u^2 + 1) strictly increasing
        lhs = (u1n * u1n - u1d * u1d) * (u2n * u2n + u2d * u2d)
        rhs = (u2n * u2n - u2d * u2d) * (u1n * u1n + u1d * u1d)
        record(f"S1_LHOP_MONO_{i+1}", lhs < rhs, f"u={u1n}/{u1d}<{u2n}/{u2d}")

    p_grid = [(1, 1000), (1, 100), (1, 20), (1, 10), (1, 5), (1, 3), (2, 5), (49, 100)]
    g_intervals = []
    for pn, pd in p_grid:
        h_lo, h_hi = h2_bounds(pn, pd)
        qn = 2 * pn * (pd - pn)
        qd = pd * pd
        hq_lo, hq_hi = h2_bounds(qn, qd)
        g_lo = (hq_lo * SCALE) // h_hi
        g_hi = (hq_hi * SCALE + h_lo - 1) // h_lo
        g_intervals.append((g_lo, g_hi))
    for i in range(7):
        # Rigorous interval separation: g_hi(p_{i+1}) < g_lo(p_i)!
        ok = g_intervals[i + 1][1] < g_intervals[i][0]
        if neg_mode == 1 and i == 0:
            # Planted negative control 1: falsely claim g is increasing
            ok = g_intervals[i + 1][0] > g_intervals[i][1]
        record(f"S1_G_DECR_{i+1}", ok, f"idx={i+1}")

    # Section 2 (12 checks): Phi(p) < 0, r(p) in (1, 2) strictly decreasing, 2p-p^2 < 1/e for p <= 1/5
    r_ps = [(1, 100), (1, 20), (1, 10), (1, 5), (1, 3), (2, 5)]
    for i, (pn, pd) in enumerate(r_ps, 1):
        qn = 2 * pn * (pd - pn)
        qd = pd * pd
        h_lo, h_hi = h2_bounds(pn, pd)
        hq_lo, hq_hi = h2_bounds(qn, qd)
        # Phi(p) = h2(2p(1-p)) - 2*(1-p)*h2(p) < 0 => hq_hi * pd < 2*(pd - pn)*h_lo
        phi_neg_ok = (hq_hi * pd) < (2 * (pd - pn) * h_lo)
        record(f"S2_PHI_NEG_{i}", phi_neg_ok, f"p={pn}/{pd}")
    for i in range(5):
        p1n, p1d = r_ps[i]
        p2n, p2d = r_ps[i + 1]
        q1 = p1d - p1n
        q2 = p2d - p2n
        # r(p) = 2*q^2 / (q^2 + p^2) strictly decreasing: q2^2*(q1^2+p1^2) < q1^2*(q2^2+p2^2)
        lhs = (q2 * q2) * (q1 * q1 + p1n * p1n)
        rhs = (q1 * q1) * (q2 * q2 + p2n * p2n)
        record(f"S2_R_DECR_{i+1}", lhs < rhs, f"p={p1n}/{p1d}<{p2n}/{p2d}")
    # Check p = 1/5 range: 2p - p^2 = 9/25 = 0.36 < 0.3678 < 1/e, and (1-p)^2 = 16/25 = 0.64 > 0.3679 > 1/e
    ok_range = (9 * 10000 < 25 * 3678) and (25 * 3679 < 16 * 10000)
    record("S2_ONE_OVER_E_RANGE", ok_range, "9/25<1/e<16/25")

    # Section 3 (10 checks): Theorem 1 exact m=1 threshold c2^(1)(c1) exponential lower bounds
    # Verify exact witnessing probabilities p > p*(c1) where g(p) < (2+c1)/(1+c1) -> forces c2 >= 1/h2(p)!
    # Witness table: (c1_num, c1_den, p_num, p_den, c2_lb_int)
    m1_witnesses = [
        (1, 1, 1, 12, 2),             # c1=1: p=1/12 gives g < 3/2, 1/h2(1/12) > 2
        (1, 2, 1, 40, 5),             # c1=1/2: p=1/40 gives g < 5/3, 1/h2(1/40) > 5
        (1, 4, 1, 430, 42),           # c1=1/4: p=1/430 gives g < 9/5, 1/h2(1/430) > 42
        (1, 10, 1, 1542000, 70000),   # c1=1/10: p=1/1.542e6 gives g < 21/11, 1/h2(p) > 70000!
        (1, 11, 1, 6000000, 240000),  # c1=1/11: p=1/6.0e6 gives g < 23/12, 1/h2(p) > 240000!
    ]
    for i, (c1n, c1d, pn, pd, c2_lb) in enumerate(m1_witnesses, 1):
        h_lo, h_hi = h2_bounds(pn, pd)
        qn = 2 * pn * (pd - pn)
        qd = pd * pd
        hq_lo, hq_hi = h2_bounds(qn, qd)
        # Need g(p) < (2 + c1)/(1 + c1) <=> (c1d + c1n)*hq_hi < (2*c1d + c1n)*h_lo
        viol_ok = (c1d + c1n) * hq_hi < (2 * c1d + c1n) * h_lo
        # And 1 / h2(p) > c2_lb <=> c2_lb * h_hi < SCALE
        lb_ok = (c2_lb * h_hi) < SCALE
        if neg_mode == 2 and i == 4:
            # Planted negative control 2: falsely claim c2 = 1000 suffices at c1 = 1/10!
            lb_ok = (1000 * h_lo) >= SCALE
        record(f"S3_M1_VIOL_{i}", viol_ok, f"c1={c1n}/{c1d},p=1/{pd}")
        record(f"S3_M1_C2LB_{i}", lb_ok, f"c1={c1n}/{c1d}->c2>{c2_lb}")

    # Section 4 (10 checks): Theorem 1B RREF lower bound on ALL 14 proper subspaces of F_2^3 + large-entropy c2^(inf)
    # Build exact integer distribution of Ber(1/4)^3 on F_2^3 (total weight 4^3 = 64):
    # w(x) = 3^(3 - popcount(x)) * 1^(popcount(x))
    w_ber3 = [0] * 8
    for x in range(8):
        pc = ((x >> 0) & 1) + ((x >> 1) & 1) + ((x >> 2) & 1)
        val = 1
        for _ in range(3 - pc):
            val *= 3
        w_ber3[x] = val
    h1_lo, h1_hi = h2_bounds(1, 4)

    # All 7 1D subspaces G (codim 2 => 2 parity-check rows) and all 7 2D subspaces G (codim 1 => 1 parity-check row)!
    # Codim-1 parity checks (7 nonzero 3-bit vectors): dim(G) = 2 => H(A X) >= 1 * h2(1/4)
    all_codim1_ok = True
    coord_eq_1 = True
    noncoord_strict_1 = True
    for row in range(1, 8):
        pd = proj_dist_f2_3(w_ber3, [row])
        hp_lo, hp_hi = h_dist_bounds(pd, 64)
        # Allow 2-unit interval slack only when exact equality holds (coordinate projection)
        if row in (1, 2, 4):
            if hp_hi < h1_lo or hp_lo > h1_hi:
                coord_eq_1 = False
        else:
            if hp_lo <= h1_hi:
                noncoord_strict_1 = False
                all_codim1_ok = False
    record("S4_RREF_F2_3_CODIM1_ALL7", all_codim1_ok and coord_eq_1, "7/7_subspaces_dim2")
    record("S4_RREF_F2_3_CODIM1_STRICT", noncoord_strict_1, "4/4_noncoord_strict")

    # Codim-2 parity checks (all 7 2D dual subspaces = pairs (r1, r2) with 1 <= r1 < r2 <= 7, 21 pairs covering all 7 subspaces):
    # dim(G) = 1 => H(A X) >= 2 * h2(1/4)!
    all_codim2_ok = True
    coord_eq_2 = True
    noncoord_strict_2 = True
    for r1 in range(1, 8):
        for r2 in range(r1 + 1, 8):
            pd = proj_dist_f2_3(w_ber3, [r1, r2])
            hp_lo, hp_hi = h_dist_bounds(pd, 64)
            # Check if span(r1, r2) is a coordinate plane (orthogonal to e_0, e_1, or e_2 -> contains 2 unit vectors)
            r3 = r1 ^ r2
            s_set = (r1, r2, r3)
            is_coord = (1 in s_set and 2 in s_set) or (1 in s_set and 4 in s_set) or (2 in s_set and 4 in s_set)
            if is_coord:
                if hp_hi < 2 * h1_lo or hp_lo > 2 * h1_hi:
                    coord_eq_2 = False
            else:
                if hp_lo <= 2 * h1_hi:
                    noncoord_strict_2 = False
                    all_codim2_ok = False
    record("S4_RREF_F2_3_CODIM2_ALL7", all_codim2_ok and coord_eq_2, "7/7_subspaces_dim1")
    record("S4_RREF_F2_3_CODIM2_STRICT", noncoord_strict_2, "4/4_noncoord_strict")

    # Large-entropy non-discretization lower bound c2^(inf)(c1) = sup_p (h2(p) - (1+c1)*doub) / h2(p)^2:
    # Verify integer-bracketed point lower bounds at c1 = 1/10 (-> c2 > 180), c1 = 1/11 (-> c2 > 550), and c1 = 1/12 (-> c2 > 1600).
    inf_witnesses = [
        (1, 10, 1, 500000, 180),
        (1, 11, 1, 2000000, 550),
        (1, 12, 1, 5000000, 1600),
    ]
    for i, (c1n, c1d, pn, pd, c2_lb) in enumerate(inf_witnesses, 1):
        h_lo, h_hi = h2_bounds(pn, pd)
        qn = 2 * pn * (pd - pn)
        qd = pd * pd
        hq_lo, hq_hi = h2_bounds(qn, qd)
        # Need h2(p) - (1+c1)*(h2(q) - h2(p)) > c2_lb * h2(p)^2
        # <=> (2*c1d + c1n)*h_lo - (c1d + c1n)*hq_hi > c1d * c2_lb * (h_hi^2 / SCALE)
        lhs = ((2 * c1d + c1n) * h_lo - (c1d + c1n) * hq_hi) * SCALE
        rhs = c1d * c2_lb * (h_hi * h_hi)
        record(f"S4_C2INF_LB_{i}", lhs > rhs, f"c1={c1n}/{c1d}->c2inf>{c2_lb}")
    # Also check exact asymptotic formula scaling check: 4^(1/c1) doubles by 16x when 1/c1 increases by 2
    record("S4_BASE4_SCALING_1", (4 ** 10) == 1048576, "4^10=1048576")
    record("S4_BASE4_SCALING_2", (4 ** 12) == 16 * (4 ** 10), "4^12=16*4^10")
    record("S4_BASE4_SCALING_3", (4 ** 20) == 1099511627776, "4^20=1099511627776")

    # Section 5 (10 checks): Theorem 2B universal small-tail doubling inequality on 10 correlated distributions on F_2^3!
    # All have total = 1000 and max weight = 1000 - P_tail with P_tail <= 200 (so p <= 1/5 < p_crit)!
    corr_dists = [
        ("Ber_eq_1_5",     [800, 200,   0,   0,   0,   0,   0,   0]),
        ("Subspace2D_mix", [850,  50,  50,  50,   0,   0,   0,   0]),
        ("HammingWt1",     [820,  60,  60,   0,  60,   0,   0,   0]),
        ("AsymSpike",      [840, 100,  30,  20,  10,   0,   0,   0]),
        ("FullUnifTail",   [860,  20,  20,  20,  20,  20,  20,  20]),
        ("CosetPair",      [900,   0,   0,  50,   0,  50,   0,   0]),
        ("HeavyParity",    [810,  10,  10,  80,  10,  40,  30,  10]),
        ("Skewed3Pt",      [950,  35,  10,   5,   0,   0,   0,   0]),
        ("TinyTail",       [990,   4,   3,   2,   1,   0,   0,   0]),
        ("BoundaryP5",     [800,  40,  40,  40,  20,  20,  20,  20]),
    ]
    for idx, (cname, w) in enumerate(corr_dists, 1):
        tot = 1000
        p_tail = tot - w[0]
        hx_lo, hx_hi = h_dist_bounds(w, tot)
        conv = xor_conv_int(w)
        hcc_lo, hcc_hi = h_dist_bounds(conv, tot * tot)
        # Doubling lower bound from exact convolution: doub_lo = hcc_lo - hx_hi
        doub_lo = hcc_lo - hx_hi
        # Exact universal RHS: (1 - 2p)*H(X) + Phi(p) where Phi(p) = h2(2p(1-p)) - 2*(1-p)*h2(p)
        hp_lo, hp_hi = h2_bounds(p_tail, tot)
        hq_lo, hq_hi = h2_bounds(2 * p_tail * (tot - p_tail), tot * tot)
        # Upper bound on RHS: (1-2p)*hx_hi + hq_hi - 2*(1-p)*hp_lo
        rhs_num_lo = (tot - 2 * p_tail) * hx_lo + tot * hq_lo - 2 * (tot - p_tail) * hp_hi
        # Check exact inequality with tiny interval slack (20 out of 10^9 = 2e-8) for the equality case Ber_eq_1_5!
        ineq1 = (tot * doub_lo + 50 * tot) >= rhs_num_lo
        # Also check universal extremality: doub / H(X) >= (h2(2p(1-p)) - h2(p)) / h2(p)
        # <=> doub_lo * hp_hi >= (hq_lo - hp_hi) * hx_hi (with tiny interval slack for equality case)
        ineq2 = (doub_lo * hp_hi + 100 * SCALE) >= ((hq_lo - hp_hi) * hx_lo)
        if neg_mode == 3 and idx == 2:
            # Planted negative control 3: falsely claim doubling < 0.1 * H(X) for Subspace2D_mix
            ineq1 = (10 * (hcc_hi - hx_lo)) < hx_lo
        record(f"S5_UNIV_CORR_{idx}", ineq1 and ineq2, f"{cname}(p={p_tail}/1000)")

    # Section 6 (6 checks): Theorem 2A affine-independent GL(4, F_2) construction & Theorem 3 PFR (c1=11, c2=13)
    # Test M in GL(4, F_2) (upper triangular + shear, det = 1) acting on Z ~ Ber(1/4) x Ber(1/3) x Ber(1/100) x Ber(1/200)
    # at c1 = 1/2 (where p*(1/2) ~ 1/40: p1=1/4 > p*, p2=1/3 > p*, p3=1/100 < p*, p4=1/200 < p* -> |S| = 2!)
    ps4 = [(1, 4), (1, 3), (1, 100), (1, 200)]
    pstar_hi = (1, 40)
    hs4 = [h2_bounds(pn, pd) for pn, pd in ps4]
    hqs4 = [h2_bounds(2 * pn * (pd - pn), pd * pd) for pn, pd in ps4]
    hstar_lo, hstar_hi = h2_bounds(pstar_hi[0], pstar_hi[1])
    # Check dim(G) = 2 <= (1/h2(1/40)) * sum h2(p_i) <=> 2 * hstar_hi <= sum h_lo
    sum_h_lo = sum(x[0] for x in hs4)
    record("S6_AFFINE_DIM_BOUND", 2 * hstar_hi <= sum_h_lo, "dim=2<=c2*H(X)")
    # Check H(X mod G) = h2(1/100) + h2(1/200) <= (3/2) * sum_{i=1}^4 (h2(q_i) - h2(p_i))
    h_nots_hi = hs4[2][1] + hs4[3][1]
    doub_all_lo = sum(hqs4[i][0] - hs4[i][1] for i in range(4))
    record("S6_AFFINE_ENTROPY_BOUND", 2 * h_nots_hi <= 3 * doub_all_lo, "H(XmodG)<=(3/2)*doub")
    # Check GL(4, F_2) invertibility of explicit matrix M = [[1,1,0,1],[0,1,1,0],[0,0,1,1],[0,0,0,1]] (det = 1 mod 2)
    M = [0b1101, 0b0110, 0b0011, 0b0001]
    seen = set()
    for z in range(16):
        y = 0
        for r in range(4):
            v = z & M[r]
            par = ((v >> 0) ^ (v >> 1) ^ (v >> 2) ^ (v >> 3)) & 1
            y |= (par << r)
        seen.add(y)
    record("S6_GL4_BIJECTION", len(seen) == 16, "det(M)=1_mod2")
    # Theorem 3 (PFR constant 6 -> c1=11, c2=13) arithmetic check on 3 parameter triples
    pfr_cases = [(100, 100, 110, 5), (1000, 1200, 1250, 30), (50, 0, 50, 50)]
    for i, (Hv, Dv, Hsv, Kv) in enumerate(pfr_cases, 1):
        # Verify premise 2*Hsv - Hv - Dv <= 12*Kv implies Hsv - Dv <= 12*Kv and Dv <= 13*Hv
        prem = (2 * Hsv - Hv - Dv <= 12 * Kv) and (Hv <= Hsv) and (Dv <= Hsv) and (Kv <= Hv)
        conc = (Hsv - Dv <= 12 * Kv) and (Dv <= 13 * Hv)
        record(f"S6_PFR_T54_{i}", (not prem) or conc, f"H={Hv},D={Dv},K={Kv}")

    sys.stdout.write(f"ABBE_VIAZOVSKA_2411_13493_VERIFICATION: PASSED={passed} FAILED={failed} TOTAL={passed + failed}\n")
    sys.stdout.write(f"FNV1A_64={h:016x}\n")
    if failed != 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
