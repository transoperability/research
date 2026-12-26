#!/usr/bin/env python3
"""
Pure-integer verification suite for the conditional-noise note
Target: Noga Alon, Shay Moran, and Shlomo Moran, "Sorting from Counterexamples",
        arXiv:2608.21579v1, Section 6 ("Richer noise models" & "Starting from partial information").

Design:
- Pure Python 3.9+ stdlib: imports ONLY `sys`.
- Zero assert, zero try/except, zero float, zero eval/exec, zero bit_count.
- Exact integer/rational arithmetic throughout.
- Same stdout as the C companion verify_alon_moran_2608_21579.c.
- Supports --negative 1, --negative 2, --negative 3 (each MUST exit with code 1).
"""

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_mix(h, val):
    v = val & MASK64
    for _ in range(8):
        h = ((h ^ (v & 0xFF)) * FNV_PRIME) & MASK64
        v >>= 8
    return h


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def qnorm(n, d):
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = igcd(n, d)
    return (n // g, d // g)


def qadd(a, b):
    return qnorm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def qsub(a, b):
    return qnorm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def qmul(a, b):
    return qnorm(a[0] * b[0], a[1] * b[1])


def qdiv(a, b):
    return qnorm(a[0] * b[1], a[1] * b[0])


def qle(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def qlt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def ipow(base, ex):
    res = 1
    b = base
    e = ex
    while e > 0:
        if (e & 1) == 1:
            res = res * b
        b = b * b
        e >>= 1
    return res


def ncr(n, k):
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
        i += 1
    return num // den


def gen_linear_extensions(n, prec_edges):
    """Generate all linear extensions of a poset on 0..n-1 with directed edges (u, v) meaning u < v."""
    indeg = [0] * n
    adj = [[] for _ in range(n)]
    for u, v in prec_edges:
        adj[u].append(v)
        indeg[v] += 1
    used = [0] * n
    cur = []
    out = []

    def dfs():
        if len(cur) == n:
            out.append(tuple(cur))
            return
        i = 0
        while i < n:
            if used[i] == 0 and indeg[i] == 0:
                used[i] = 1
                for nxt in adj[i]:
                    indeg[nxt] -= 1
                cur.append(i)
                dfs()
                cur.pop()
                for nxt in adj[i]:
                    indeg[nxt] += 1
                used[i] = 0
            i += 1

    dfs()
    return out


def pos_of(perm, n):
    pos = [0] * n
    idx = 0
    while idx < n:
        pos[perm[idx]] = idx
        idx += 1
    return pos


def topo_sort_kahn(n, adj_mat):
    """Deterministic lexicographic Kahn topological sort. Returns (is_acyclic, order)."""
    indeg = [0] * n
    u = 0
    while u < n:
        v = 0
        while v < n:
            if adj_mat[u][v] == 1:
                indeg[v] += 1
            v += 1
        u += 1
    used = [0] * n
    order = []
    step = 0
    while step < n:
        picked = -1
        i = 0
        while i < n:
            if used[i] == 0 and indeg[i] == 0:
                picked = i
                break
            i += 1
        if picked == -1:
            return (0, order)
        used[picked] = 1
        order.append(picked)
        v = 0
        while v < n:
            if adj_mat[picked][v] == 1:
                indeg[v] -= 1
            v += 1
        step += 1
    return (1, order)


def fail_now(msg):
    sys.stdout.write("FAIL: " + msg + "\n")
    sys.exit(1)


def run_all(neg_mode):
    h = FNV_OFFSET
    total_checks = 0

    # ------------------------------------------------------------------
    # SUITE 1: Exhaustive Antichain-Chord Acyclicity & Threshold Sharpness
    # ------------------------------------------------------------------
    # Posets:
    # 0: C2 + C2 (n=4, width x=2, L=6)
    # 1: N-poset / fence (n=4, 0<1, 2<3, 2<1, width x=2, L=5)
    # 2: C3 + C2 (n=5, width x=2, L=10)
    # 3: C3 + C3 (n=6, width x=2, L=20)
    # 4: A3 (n=3, width x=3, L=6)
    # 5: C2 + C2 + C1 (n=5, width x=3, L=30)
    # 6: A4 (n=4, width x=4, L=24)
    posets = [
        (4, 2, 6, [(0, 1), (2, 3)]),
        (4, 2, 5, [(0, 1), (2, 3), (2, 1)]),
        (5, 2, 10, [(0, 1), (1, 2), (3, 4)]),
        (6, 2, 20, [(0, 1), (1, 2), (3, 4), (4, 5)]),
        (3, 3, 6, []),
        (5, 3, 30, [(0, 1), (2, 3)]),
        (4, 4, 24, []),
    ]

    s1_checks = 0
    for pid, (n, width, exp_L, edges) in enumerate(posets):
        exts = gen_linear_extensions(n, edges)
        if len(exts) != exp_L:
            fail_now("S1 linear extension count mismatch")
        poses = [pos_of(e, n) for e in exts]
        L = len(exts)
        # Test 5 deterministic weight profiles (uniform, skewed, cyclic-heavy, sparse, alternating)
        prof = 0
        while prof < 5:
            weights = [0] * L
            total_w = 0
            idx = 0
            while idx < L:
                if prof == 0:
                    w = 1
                elif prof == 1:
                    w = 1 + ((idx * 7 + pid * 3) % 13)
                elif prof == 2:
                    w = 1 + ((idx * idx + 5 * idx + 1) % 29)
                elif prof == 3:
                    w = 100 if (idx % 3 == 0) else 1
                else:
                    w = 1 + (idx * 17 + 11) % 37
                weights[idx] = w
                total_w += w
                idx += 1

            # Build strict (1 - 1/x)-majority digraph G: edge u->v iff x * mass(u < v) > (x - 1) * W
            # Negative mode 1: weaken threshold on A3/A4 from strict > to >= (or use x-1 instead of x)
            adj = [[0] * n for _ in range(n)]
            pair_mass = [[0] * n for _ in range(n)]
            u = 0
            while u < n:
                v = 0
                while v < n:
                    if u != v:
                        m_uv = 0
                        k = 0
                        while k < L:
                            if poses[k][u] < poses[k][v]:
                                m_uv += weights[k]
                            k += 1
                        pair_mass[u][v] = m_uv
                        eff_x = width
                        if neg_mode == 1 and pid == 4 and prof == 0:
                            eff_x = width - 1
                        if eff_x * m_uv > (eff_x - 1) * total_w:
                            adj[u][v] = 1
                    v += 1
                u += 1

            # Check negative-mode 1 explicitly on cyclic uniform weights for A3
            is_dag, order = topo_sort_kahn(n, adj)
            if is_dag != 1:
                fail_now("S1 G_{1-1/x} not acyclic")
            ord_pos = pos_of(order, n)
            # Verify order respects P (proper!) and every oriented pair has support >= 1/x
            for eu, ev in edges:
                if ord_pos[eu] >= ord_pos[ev]:
                    fail_now("S1 topological order violates P")
            u = 0
            while u < n:
                v = 0
                while v < n:
                    if u != v and ord_pos[u] < ord_pos[v]:
                        if width * pair_mass[u][v] < total_w:
                            fail_now("S1 support below 1/x")
                    v += 1
                u += 1
            s1_checks += 1
            h = fnv_mix(h, pid * 1000 + prof * 100 + order[0] * 10 + order[n - 1])
            prof += 1

    # Sharpness witness on A_x (x = 3, 4, 5): cyclic orders attain exact (x-1)/x on x-cycle
    for x in (3, 4, 5):
        # Uniform weight 1 on the x cyclic shifts sigma_r = (r, r+1, ..., x-1, 0, ..., r-1)
        # Edge u -> (u+1)%x holds in all shifts except r = (u+1)%x, i.e., x-1 out of x shifts.
        adj_weak = [[0] * x for _ in range(x)]
        adj_strict = [[0] * x for _ in range(x)]
        u = 0
        while u < x:
            v = 0
            while v < x:
                if u != v:
                    cnt = 0
                    r = 0
                    while r < x:
                        # pos of node z in sigma_r is (z - r) % x
                        pu = (u - r) % x
                        pv = (v - r) % x
                        if pu < pv:
                            cnt += 1
                        r += 1
                    if x * cnt >= (x - 1) * x:
                        adj_weak[u][v] = 1
                    if x * cnt > (x - 1) * x:
                        adj_strict[u][v] = 1
                v += 1
            u += 1
        dag_weak, _ = topo_sort_kahn(x, adj_weak)
        dag_strict, _ = topo_sort_kahn(x, adj_strict)
        if neg_mode == 1:
            # In negative mode 1, falsely demand weak threshold >= 1 - 1/x be acyclic
            if dag_weak != 1:
                fail_now("NEG1 expected failure: weak threshold 1-1/x has Condorcet cycle")
        if dag_weak != 0:
            fail_now("S1 sharpness weak threshold should have cycle")
        if dag_strict != 1:
            fail_now("S1 strict threshold should be acyclic on cyclic witness")
        s1_checks += 1
        h = fnv_mix(h, x * 97 + dag_strict)

    total_checks += s1_checks
    sys.stdout.write("SUITE1_PASS checks=" + str(s1_checks) + "\n")

    # ------------------------------------------------------------------
    # SUITE 2: Exact Rational KL-Optimal Strong-Majority & Extreme Boundaries
    # ------------------------------------------------------------------
    # Includes extreme boundaries near p -> 0+, p -> (1/x)-, and p -> (1/2)-.
    subcritical_cases = [
        (2, 1, 100), (2, 1, 4), (2, 9, 20), (2, 49, 100), (2, 99, 200),
        (3, 1, 100), (3, 1, 6), (3, 3, 10), (3, 33, 100), (3, 333, 1000),
        (4, 1, 100), (4, 1, 8), (4, 1, 5), (4, 24, 100), (4, 249, 1000),
        (5, 1, 100), (5, 1, 10), (5, 19, 100), (5, 199, 1000),
        (10, 1, 100), (10, 1, 20), (10, 99, 1000),
    ]
    s2_checks = 0
    for x, pn, pd in subcritical_cases:
        # Subcritical check: x * pn < pd
        if not (x * pn < pd):
            fail_now("S2 not subcritical")
        # Optimal beta* = pn*(x-1) / (pd - pn)
        bn = pn * (x - 1)
        bd = pd - pn
        if not (0 < bn and bn < bd):
            fail_now("S2 beta* out of (0,1)")
        # Exact shrinkage factor (x - 1 + beta*) / x == ((x - 1)/x) / (1 - p)
        lhs_s = qdiv(qadd((x - 1, 1), (bn, bd)), (x, 1))
        rhs_s = qnorm((x - 1) * pd, x * (pd - pn))
        if lhs_s != rhs_s:
            fail_now("S2 shrinkage identity failed")
        # Exact 1/beta* factorization: (1/beta*) == ((1-p)/(1-1/x)) * ((1/x)/p)
        inv_beta = qnorm(bd, bn)
        fac_rhs = qmul(qnorm(x * (pd - pn), (x - 1) * pd), qnorm(pd, x * pn))
        if inv_beta != fac_rhs:
            fail_now("S2 inv_beta factorization failed")
        # Positivity sanity checks: Pinsker term 2*(q - p)^2 > 0 and the Bhattacharyya identity below.
        diff_q = qsub((1, x), (pn, pd))
        pinsker_lb = qmul((2, 1), qmul(diff_q, diff_q))
        if not qlt((0, 1), pinsker_lb):
            fail_now("S2 Pinsker lower bound not positive")
        # Also verify exact Hellinger/Bhattacharyya squared bound:
        # (sqrt(p*q) + sqrt((1-p)*(1-q)))^2 < 1  <==>  4*p*q*(1-p)*(1-q) < (1 - p*q - (1-p)*(1-q))^2
        # 1 - p*q - (1-p)*(1-q) = p + q - 2*p*q;
        # (p + q - 2*p*q)^2 - 4*p*q*(1-p)*(1-q) = (p - q)^2 > 0. Exact algebraic identity.
        p_rat = (pn, pd)
        q_rat = (1, x)
        om_p = qsub((1, 1), p_rat)
        om_q = qsub((1, 1), q_rat)
        lhs_bh = qmul((4, 1), qmul(qmul(p_rat, q_rat), qmul(om_p, om_q)))
        term_bh = qsub(qadd(p_rat, q_rat), qmul((2, 1), qmul(p_rat, q_rat)))
        rhs_bh = qmul(term_bh, term_bh)
        bh_gap = qsub(rhs_bh, lhs_bh)
        exp_gap = qmul(diff_q, diff_q)
        if bh_gap != exp_gap:
            fail_now("S2 Bhattacharyya identity failed")
        if neg_mode == 2 and x == 2 and pn == 99 and pd == 200:
            # In negative mode 2, falsely claim p = 99/200 violates beta* < 1
            if bn < bd:
                fail_now("NEG2 expected failure: injected false supercriticality at p=99/200")
        s2_checks += 1
        h = fnv_mix(h, x * 10007 + bn * 31 + bd)

    # Exact integer-power KL positivity (Theorem 9) for moderate denominators (no int128 overflow)
    amgm_cases = [
        (1, 6, 1, 2), (1, 4, 1, 2), (5, 12, 1, 2),
        (1, 6, 1, 3), (1, 4, 1, 3), (5, 12, 1, 3), (7, 12, 1, 3),
        (1, 8, 1, 4), (3, 10, 1, 4), (2, 5, 1, 4),
        (1, 10, 1, 5), (3, 10, 1, 5), (2, 5, 1, 5),
    ]
    for pn, pd, qn, qd in amgm_cases:
        lhs_kl = ipow(qn, pn) * ipow(qd - qn, pd - pn) * ipow(pd, pd)
        rhs_kl = ipow(qd, pd) * ipow(pn, pn) * ipow(pd - pn, pd - pn)
        if not (lhs_kl < rhs_kl):
            fail_now("S2 exact integer-power KL inequality failed")
        s2_checks += 1
        h = fnv_mix(h, (rhs_kl - lhs_kl) % 1000000007)

    total_checks += s2_checks
    sys.stdout.write("SUITE2_PASS checks=" + str(s2_checks) + "\n")

    # ------------------------------------------------------------------
    # SUITE 3: Supercritical Exact Binomial Tail & Exponential Growth (Theorem 3)
    # ------------------------------------------------------------------
    # Verify exact integer tail sum N_bad = sum_{j > p*m} C(m,j)*(r-1)^(m-j) against
    # (a) exact Chernoff MGF bound and (b) exponential growth of T_exact = floor(r^m / (2*N_bad))
    super_cases = [
        (3, 7, 20),      # p = 0.35 just above 1/3
        (3, 2, 5),       # p = 0.40
        (3, 99, 200),    # p = 0.495 right near 1/2!
        (4, 3, 10),      # p = 0.30 just above 1/4
        (4, 99, 200),    # p = 0.495 near 1/2
        (5, 1, 4),       # p = 0.25 just above 1/5
        (5, 99, 200),    # p = 0.495 near 1/2
    ]
    s3_checks = 0
    for r, pn, pd in super_cases:
        if not (r * pn > pd and 2 * pn < pd):
            fail_now("S3 invalid supercritical rate")
        # MGF parameter lam = Ln / Ld = (pn*(r-1)) / (pd - pn) > 1
        Ln = pn * (r - 1)
        Ld = pd - pn
        if not (Ln > Ld):
            fail_now("S3 lam <= 1")
        base_T = 0
        for m in (6, 12, 18, 24):
            total_mass = ipow(r, m)
            bad_mass = 0
            # Smallest integer j0 with pd * j0 > pn * m
            j0 = (pn * m) // pd + 1
            j = j0
            while j <= m:
                bad_mass += ncr(m, j) * ipow(r - 1, m - j)
                j += 1
            if bad_mass <= 0 or bad_mass >= total_mass:
                fail_now("S3 degenerate bad_mass")
            if (r - 1) * Ld + Ln != (r - 1) * pd:
                fail_now("S3 MGF identity mismatch")
            gL = igcd(Ln, Ld)
            ln_r = Ln // gL
            ld_r = Ld // gL
            if m <= 12:
                lhs_mgf = bad_mass * ipow(ln_r, j0) * ipow(ld_r, m - j0)
                rhs_mgf = ipow((r - 1) * ld_r + ln_r, m)
                if neg_mode == 3 and r == 3 and pn == 99 and pd == 200 and m == 12:
                    lhs_mgf = total_mass * ipow(ln_r, j0) * ipow(ld_r, m - j0)
                if not (lhs_mgf <= rhs_mgf):
                    fail_now("S3 Chernoff MGF inequality failed")
            # Exact coupling lower bound T_exact = total_mass // (2 * bad_mass)
            T_exact = total_mass // (2 * bad_mass)
            if T_exact < 1:
                fail_now("S3 T_exact < 1")
            if m == 6:
                base_T = T_exact
            if m == 24 and (pn == 99 and pd == 200):
                if not (T_exact > base_T):
                    fail_now("S3 T_exact not growing from m=6 to m=24")
            if m == 24 and r == 5 and pn == 99 and pd == 200:
                if T_exact < 500:
                    fail_now("S3 exponential growth too small at r=5 m=24")
            s3_checks += 1
            h = fnv_mix(h, r * 100000 + m * 1000 + (T_exact % 999983))

    total_checks += s3_checks
    sys.stdout.write("SUITE3_PASS checks=" + str(s3_checks) + "\n")

    # ------------------------------------------------------------------
    # SUITE 4: Unrestricted Log-Concave Conditional-p Noise Threshold (Theorem 2c)
    # ------------------------------------------------------------------
    # Rational certificate: 193/71 < e < 87/32 => rho = 1 - (1 - 1/e)/e < 77/100.
    # Also e^(-1/4) > 1 - 1/4 + 1/32 - 1/384 = 299/384 > 77/100, so alpha = -ln(rho) > 1/4.
    s4_checks = 0
    e_lo = (193, 71)
    e_hi = (87, 32)
    # Check (1 - 1/e_lo) / e_hi lower bounds (1 - 1/e) / e
    inv_e_hi = qdiv((1, 1), e_lo)  # 71/193 > 1/e
    one_minus_inv_e_lo = qsub((1, 1), inv_e_hi)  # 122/193 < 1 - 1/e
    decay_lb = qdiv(one_minus_inv_e_lo, e_hi)    # (122/193)/(87/32) = 3904/16791
    rho_ub = qsub((1, 1), decay_lb)              # 12887/16791 < 77/100
    if not qlt(rho_ub, (77, 100)):
        fail_now("S4 rho_ub not < 77/100")
    # Check 299/384 > 77/100 => e^(-1/4) > rho => alpha = -ln(rho) > 1/4
    if not qlt((77, 100), (299, 384)):
        fail_now("S4 e^(-1/4) bound failed")
    s4_checks += 1
    h = fnv_mix(h, rho_ub[0] * 13 + rho_ub[1])

    # Verify drift inequality at conservative rational alpha = 1/4 (an=1, ad=4):
    # Threshold p_max(n) = alpha^2 / (8*n + 4*alpha) = 1 / (16 * (8*n + 1))
    an = 1
    ad = 4
    for n in (3, 10, 50, 100, 1000):
        # At p = p_max(n): pn = 1, pd = 16*(8*n + 1)
        pn = an * an
        pd = 8 * n * ad + 4 * an  # wait: alpha^2 / (8n + 4*alpha) = (an^2 / ad^2) / ((8n*ad + 4*an)/ad) = an^2 / (ad*(8n*ad + 4*an))
        pd_exact = ad * (8 * n * ad + 4 * an)
        # Drift = alpha/2 - p*(1 + 2n/alpha) = an/(2*ad) - (pn/pd_exact)*(an + 2*n*ad)/an
        drift = qsub((an, 2 * ad), qmul((pn, pd_exact), (an + 2 * n * ad, an)))
        target_drift = (an, 4 * ad)
        if drift != target_drift:
            fail_now("S4 exact drift mismatch at threshold")
        # At 4x threshold (p = 4 * p_max), drift becomes NEGATIVE.
        drift_bad = qsub((an, 2 * ad), qmul((4 * pn, pd_exact), (an + 2 * n * ad, an)))
        if not qlt(drift_bad, (0, 1)):
            fail_now("S4 supercritical drift should be negative")
        s4_checks += 1
        h = fnv_mix(h, n * 997 + pd_exact)

    total_checks += s4_checks
    sys.stdout.write("SUITE4_PASS checks=" + str(s4_checks) + "\n")

    # ------------------------------------------------------------------
    # SUITE 5: End-to-End Deterministic Simulation of Proper Strong-Majority Learner
    # ------------------------------------------------------------------
    # Simulate on width-2 poset C2+C2 (n=4, L=6, beta=1/2) and width-3 poset A3 (n=3, L=6, beta=1/2)
    # against adversarial deterministic k-lie oracle (k = 0, 1, 2).
    s5_checks = 0
    sim_specs = [
        (4, 2, [(0, 1), (2, 3)]),
        (5, 2, [(0, 1), (1, 2), (3, 4)]),
        (3, 3, []),
    ]
    for sid, (n, width, edges) in enumerate(sim_specs):
        exts = gen_linear_extensions(n, edges)
        L = len(exts)
        poses = [pos_of(e, n) for e in exts]
        # Target = last extension exts[L-1]
        t_idx = L - 1
        t_pos = poses[t_idx]
        for k_lies in (0, 1, 2):
            # Maintain integer scaled weights: start at 2^(40) or exact rational scaling by multiplying non-agreeing by 2.
            # Equivalent to halving agreeing weights (beta = 1/2): keep weight as integer 2^(R - c_i),
            # or simply double non-agreeing weights on every round (no division needed, exact integers!).
            # After T rounds with <= 25 rounds, weights <= 2^25.
            # Round cap: for L<=10, x<=3, k<=2, beta=1/2:
            # 2^(-k) <= L * ((x - 1/2)/x)^T => T <= (ln L + k ln 2) / ln(2x/(2x-1)).
            # For x=3, L=6, k=2: T <= (1.8 + 1.4) / 0.182 < 18 rounds. 2^18 fits easily in int64.
            w_int = [1] * L
            lies_used = 0
            rounds = 0
            found = 0
            while rounds < 45:
                # Compute total weight
                W = 0
                i = 0
                while i < L:
                    W += w_int[i]
                    i += 1
                # Build G_{1-1/x}
                adj = [[0] * n for _ in range(n)]
                u = 0
                while u < n:
                    v = 0
                    while v < n:
                        if u != v:
                            m_uv = 0
                            i = 0
                            while i < L:
                                if poses[i][u] < poses[i][v]:
                                    m_uv += w_int[i]
                                i += 1
                            if width * m_uv > (width - 1) * W:
                                adj[u][v] = 1
                        v += 1
                    u += 1
                is_dag, q_order = topo_sort_kahn(n, adj)
                if is_dag != 1:
                    fail_now("S5 cycle in G_{1-1/x}")
                q_pos = pos_of(q_order, n)
                # Verify query is proper (in L(P))
                for eu, ev in edges:
                    if q_pos[eu] >= q_pos[ev]:
                        fail_now("S5 improper query")
                # Check if q_order == exts[t_idx]
                same = 1
                i = 0
                while i < n:
                    if q_order[i] != exts[t_idx][i]:
                        same = 0
                        break
                    i += 1
                if same == 1:
                    found = 1
                    break
                # Adversarial counterexample: if lies_used < k_lies, pick first pair where q agrees with target
                # (and NOT forced by P); otherwise pick first pair where q disagrees with target.
                ce_u = -1
                ce_v = -1
                if lies_used < k_lies:
                    # Pick an incomparable pair where q_order and target agree
                    u = 0
                    while u < n and ce_u == -1:
                        v = u + 1
                        while v < n and ce_u == -1:
                            # check if u<v in both or v<u in both, and not forced by P (different order in some ext)
                            agree = 1 if ((q_pos[u] < q_pos[v]) == (t_pos[u] < t_pos[v])) else 0
                            if agree == 1:
                                # verify not forced by all extensions
                                has_opp = 0
                                idx = 0
                                while idx < L:
                                    if (poses[idx][u] < poses[idx][v]) != (q_pos[u] < q_pos[v]):
                                        has_opp = 1
                                        break
                                    idx += 1
                                if has_opp == 1:
                                    if q_pos[u] < q_pos[v]:
                                        ce_u, ce_v = u, v
                                    else:
                                        ce_u, ce_v = v, u
                            v += 1
                        u += 1
                if ce_u != -1:
                    lies_used += 1
                else:
                    # Truthful counterexample: first pair where q disagrees with target
                    u = 0
                    while u < n and ce_u == -1:
                        v = u + 1
                        while v < n and ce_u == -1:
                            if (q_pos[u] < q_pos[v]) != (t_pos[u] < t_pos[v]):
                                if q_pos[u] < q_pos[v]:
                                    ce_u, ce_v = u, v
                                else:
                                    ce_u, ce_v = v, u
                            v += 1
                        u += 1
                # Update (double weights that DISAGREE with query on (ce_u, ce_v), equiv to halving agreeing)
                i = 0
                while i < L:
                    if poses[i][ce_u] > poses[i][ce_v]:
                        w_int[i] = w_int[i] * 2
                    i += 1
                rounds += 1
            if found != 1:
                fail_now("S5 learner failed to converge")
            # Verify exact potential invariant: (2*x)^rounds * w_int[t_idx] <= L * (2*x - 1)^rounds * 2^rounds?
            # scaling by 2^rounds multiplies BOTH sides by 2^rounds:
            # Actual weight after scaling is q_T = w_int[t] / 2^rounds = 2^(-lies_used),
            # Total weight Q_T = W_end / 2^rounds <= L * ((2*x - 1) / (2*x))^rounds.
            # So 2^(rounds - lies_used) * (2*x)^rounds <= L * (2*x - 1)^rounds * 2^rounds
            # i.e. (2*x)^rounds <= L * (2*x - 1)^rounds * 2^lies_used.
            if not (ipow(2 * width, rounds) <= L * ipow(2 * width - 1, rounds) * ipow(2, lies_used)):
                fail_now("S5 potential bound violated")
            s5_checks += 1
            h = fnv_mix(h, sid * 1000 + k_lies * 100 + rounds)

    total_checks += s5_checks
    sys.stdout.write("SUITE5_PASS checks=" + str(s5_checks) + "\n")

    # ------------------------------------------------------------------
    # SUITE 6: Exact Reference Oracle Distribution on Width-3 Ordinal Sum A_3^{\oplus 3}
    # ------------------------------------------------------------------
    # n = 9 items, m = 3 blocks of r = 3 items, 27 targets u in {0,1,2}^3.
    # For each block j, cycle is 0 -> 1 -> 2 -> 0; cyclic order r_j violates ONLY edge e_{r_j}:
    # r_j = 0: (1, 2, 0) violates 0->1
    # r_j = 1: (2, 0, 1) violates 1->2
    # r_j = 2: (0, 1, 2) violates 2->0
    s6_checks = 0
    cyc3 = [(1, 2, 0), (2, 0, 1), (0, 1, 2)]
    # Test 6 deterministic query rankings across the 27 targets
    # Represent each query by its restriction to the 3 blocks (each is one of the 6 permutations of {0,1,2})
    perms3 = [
        (0, 1, 2), (0, 2, 1), (1, 0, 2),
        (1, 2, 0), (2, 0, 1), (2, 1, 0),
    ]
    q_idx = 0
    while q_idx < 6:
        b_perms = [perms3[q_idx], perms3[(q_idx + 2) % 6], perms3[(q_idx + 5) % 6]]
        # Smallest violated cycle edge index s_j in {0,1,2} per block
        s_vec = [0, 0, 0]
        j = 0
        while j < 3:
            p = pos_of(b_perms[j], 3)
            # Edge 0: 0->1 violated iff p[1] < p[0]
            # Edge 1: 1->2 violated iff p[2] < p[1]
            # Edge 2: 2->0 violated iff p[0] < p[2]
            viol = -1
            if p[1] < p[0]:
                viol = 0
            elif p[2] < p[1]:
                viol = 1
            elif p[0] < p[2]:
                viol = 2
            if viol == -1:
                fail_now("S6 linear order violated no cycle edge")
            s_vec[j] = viol
            j += 1
        # Tally match count M(s_vec, u) over all 27 targets u in {0,1,2}^3
        hist = [0, 0, 0, 0]
        u0 = 0
        while u0 < 3:
            u1 = 0
            while u1 < 3:
                u2 = 0
                while u2 < 3:
                    matches = (1 if s_vec[0] == u0 else 0) + (1 if s_vec[1] == u1 else 0) + (1 if s_vec[2] == u2 else 0)
                    hist[matches] += 1
                    u2 += 1
                u1 += 1
            u0 += 1
        # Must equal exact Bin(3, 1/3) * 27 = [8, 12, 6, 1]
        if hist != [8, 12, 6, 1]:
            fail_now("S6 empirical distribution not Bin(3, 1/3)")
        s6_checks += 1
        h = fnv_mix(h, q_idx * 100 + s_vec[0] * 10 + s_vec[1] * 3 + s_vec[2])
        q_idx += 1

    # Verify target self-match M(s(pi_u), u) == 3 for all 27 targets
    u0 = 0
    while u0 < 3:
        u1 = 0
        while u1 < 3:
            u2 = 0
            while u2 < 3:
                us = (u0, u1, u2)
                matches = 0
                j = 0
                while j < 3:
                    p = pos_of(cyc3[us[j]], 3)
                    viol = -1
                    if p[1] < p[0]:
                        viol = 0
                    elif p[2] < p[1]:
                        viol = 1
                    elif p[0] < p[2]:
                        viol = 2
                    if viol == us[j]:
                        matches += 1
                    j += 1
                if matches != 3:
                    fail_now("S6 target self-match != m")
                u2 += 1
            u1 += 1
        u0 += 1
    s6_checks += 1
    h = fnv_mix(h, 27 * 3)

    total_checks += s6_checks
    sys.stdout.write("SUITE6_PASS checks=" + str(s6_checks) + "\n")
    sys.stdout.write("TOTAL=" + str(total_checks) + " FNV1A_64=" + format(h, "016x") + "\n")


def main():
    neg_mode = 0
    if len(sys.argv) == 1:
        pass
    elif len(sys.argv) == 3 and sys.argv[1] == "--negative":
        if sys.argv[2] == "1":
            neg_mode = 1
        elif sys.argv[2] == "2":
            neg_mode = 2
        elif sys.argv[2] == "3":
            neg_mode = 3
        else:
            sys.stderr.write("usage: python3 -I -B verify_alon_moran_2608_21579.py [--negative 1|2|3]\n")
            sys.exit(2)
    else:
        sys.stderr.write("usage: python3 -I -B verify_alon_moran_2608_21579.py [--negative 1|2|3]\n")
        sys.exit(2)
    run_all(neg_mode)


if __name__ == "__main__":
    main()
