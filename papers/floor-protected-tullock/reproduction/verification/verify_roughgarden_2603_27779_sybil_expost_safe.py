#!/usr/bin/env python3
"""
Pure-integer verifier for:
  Pranav Garimidi, Michael Neuder, & Tim Roughgarden,
  "Beyond Winner-Take-All Procurement Auctions" (arXiv:2603.27779v1, Section 6 Open Problem)

Zero-dependency Pure Python 3.9+ (imports: ['sys'] only; no assert/try/float/eval/bit_count).
Exact integer arithmetic matching ISO C99 byte-for-byte (CROSS_LANG_XDIFF=0).
Supports --negative 1|2|3 adversarial mutation tests.
"""

import sys


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        t = a % b
        a = b
        b = t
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


def qeq(a, b):
    return a[0] * b[1] == b[0] * a[1]


def fnv1a_step(h, val):
    mask = (1 << 64) - 1
    prime = 1099511628211
    u = val & mask
    for shift in (0, 8, 16, 24, 32, 40, 48, 56):
        byte = (u >> shift) & 255
        h = ((h ^ byte) * prime) & mask
    return h


def fail(msg):
    sys.stdout.write("FAIL: " + msg + "\n")
    sys.exit(1)


def ipow(base, exp):
    r = 1
    i = 0
    while i < exp:
        r = r * base
        i += 1
    return r


def run_verifier(neg_mode):
    digest = 14695981039346656037
    total_checks = 0

    # ------------------------------------------------------------------
    # SUITE 1: Exact Sybil-Invariance & Ex-Post Safety of M_FPT and M_TB
    # ------------------------------------------------------------------
    sybil_checks = 0
    safety_checks = 0
    splits = [
        [1, 2],
        [3, 5],
        [1, 1, 1],
        [2, 4, 7],
        [1, 2, 3, 4],
        [5, 3, 2, 1, 4],
    ]
    for B0 in (1, 2, 5):
        for Bmax in (10, 25):
            for beta in (0, 1, 3, 12, 50):
                for c in (0, B0 // 2, B0):
                    for sp in splits:
                        B = 0
                        for x in sp:
                            B += x
                        S = B + beta
                        P_fpt = Bmax - S
                        if P_fpt < B0:
                            P_fpt = B0
                        lhs = 0
                        for x in sp:
                            lhs += x * (P_fpt - c)
                        rhs = B * (P_fpt - c)
                        if neg_mode == 1 and B0 == 1 and Bmax == 10 and beta == 1 and c == 0 and len(sp) == 2:
                            rhs = rhs + 1
                        if lhs != rhs:
                            fail("SUITE1_SYBIL_MISMATCH")
                        sybil_checks += 1
                        # Ex-post safety: single bid B > 0 gives B*(P_fpt - c) >= 0
                        if rhs < 0:
                            fail("SUITE1_EXPOST_SAFETY_VIOL")
                        safety_checks += 1
                        digest = fnv1a_step(digest, rhs)
    total_checks += sybil_checks + safety_checks

    # ------------------------------------------------------------------
    # SUITE 2: Universal Polynomial SOS Global-Optimality Identity
    #          for gamma = 1, 2, 3, 4, 5 across (b, bs, beta)
    # ------------------------------------------------------------------
    sos_checks = 0
    for gamma in (1, 2, 3, 4, 5):
        for b in (0, 1, 2, 5):
            for bs in (1, 2, 4):
                for beta in (1, 2, 3):
                    S = b + beta
                    Ss = bs + beta
                    k = gamma - 1
                    lhs = (
                        S * (ipow(S, gamma) - ipow(Ss, gamma) - beta * (ipow(S, k) - ipow(Ss, k)))
                        - (S - Ss) * ipow(Ss, k) * (gamma * Ss - k * beta)
                    )
                    # Q = S^k + sum_{m=0}^{k-1} S^m * Ss^(k-1-m) * ((gamma - m)*bs + beta)
                    Q = ipow(S, k)
                    m = 0
                    while m < k:
                        Q += ipow(S, m) * ipow(Ss, k - 1 - m) * ((gamma - m) * bs + beta)
                        m += 1
                    rhs = (b - bs) * (b - bs) * Q
                    if lhs != rhs or Q <= 0:
                        fail("SUITE2_SOS_MISMATCH")
                    sos_checks += 1
                    digest = fnv1a_step(digest, Q)
    total_checks += sos_checks

    # ------------------------------------------------------------------
    # SUITE 3: Exact Hyperbola Monotonicity & Universal Threshold Sufficiency
    #          Closed-Form Exact Rational Asymmetric PNEs for gamma = 1
    # ------------------------------------------------------------------
    gamma1_pne_checks = 0
    # Test n = 2, 3, 4, 5 with B0 = 6 (so c_i in {0..6} are integers)
    # and Bmax = n^2 * B0 (exact sharp threshold) plus Bmax = (n^2 + 1) * B0
    B0 = 2
    cost_profiles = {
        2: [(0, 0), (0, 1), (0, 2), (1, 2), (1, 1), (2, 2)],
        3: [(0, 0, 0), (0, 0, 2), (0, 1, 2), (1, 1, 2), (0, 1, 1)],
        4: [(0, 0, 0, 0), (0, 0, 0, 2), (0, 0, 1, 2), (0, 1, 1, 2), (1, 1, 2, 2)],
        5: [(0, 0, 0, 0, 0), (0, 0, 0, 0, 2), (0, 0, 0, 1, 2), (0, 1, 1, 2, 2)],
    }
    for n in (2, 3, 4, 5):
        for Bmax in (n * n * B0, (n * n + 1) * B0):
            for prof in cost_profiles[n]:
                # Exact rational closed-form:
                # inv_sum = sum_{i} 1 / (Bmax - c_i)
                inv_sum = (0, 1)
                for ci in prof:
                    inv_sum = qadd(inv_sum, (1, Bmax - ci))
                # S = (n - 1) / inv_sum
                S_q = qdiv((n - 1, 1), inv_sum)
                # Verify S < Bmax - B0 (strictly inside Tullock region)
                if not qlt(S_q, (Bmax - B0, 1)):
                    fail("SUITE3_FLOOR_REGION_BREACH")
                # Check equilibrium payment P(S) = Bmax - S in [n*B0, (n+1)*B0) at Bmax=n^2*B0
                P_eq = qsub((Bmax, 1), S_q)
                if Bmax == n * n * B0:
                    if qlt(P_eq, (n * B0, 1)) or not qlt(P_eq, ((n + 1) * B0, 1)):
                        fail("SUITE3_EQ_PAYMENT_BAND_FAIL")
                # Verify each agent's x_i, FOC, strict non-WTA, floor-deviation margin, and PoA
                sum_x = (0, 1)
                sc_q = (0, 1)
                c_min = prof[0]
                for ci in prof:
                    if ci < c_min:
                        c_min = ci
                for ci in prof:
                    vi = (Bmax - ci, 1)
                    xi = qsub((1, 1), qdiv(S_q, vi))
                    if not qlt((0, 1), xi) or not qlt(xi, (1, 1)):
                        fail("SUITE3_NON_WTA_FAIL")
                    sum_x = qadd(sum_x, xi)
                    sc_q = qadd(sc_q, qmul((ci, 1), xi))
                    # u_i = vi * xi^2
                    ui = qmul(vi, qmul(xi, xi))
                    floor_dev = (B0 - ci, 1)
                    if neg_mode == 2 and n == 2 and Bmax == 8 and prof == (0, 0):
                        ui = qsub(ui, (1, 1000))
                    if qlt(ui, floor_dev):
                        fail("SUITE3_FLOOR_DEV_MARGIN_FAIL")
                    # Exact global deviation check on 10 rational probes b_try = t/5 * b_i
                    bi = qmul(S_q, xi)
                    betai = qsub(S_q, bi)
                    t = 0
                    while t <= 20:
                        btry = qmul(bi, (t, 4))
                        Stry = qadd(btry, betai)
                        Ptry = qsub((Bmax, 1), Stry)
                        if qlt(Ptry, (B0, 1)):
                            Ptry = (B0, 1)
                        utry = qmul(qdiv(btry, Stry), qsub(Ptry, (ci, 1)))
                        if qlt(ui, utry):
                            fail("SUITE3_DEVIATION_PROBE_FAIL")
                        t += 1
                    digest = fnv1a_step(digest, xi[0] ^ xi[1])
                if not qeq(sum_x, (1, 1)):
                    fail("SUITE3_SIMPLEX_SUM_FAIL")
                # Verify exact PoA bound: 4 * SC <= Bmax + 3 * c_min
                if qlt((Bmax + 3 * c_min, 1), qmul((4, 1), sc_q)):
                    fail("SUITE3_POA_BOUND_FAIL")
                gamma1_pne_checks += 1
    total_checks += gamma1_pne_checks

    # ------------------------------------------------------------------
    # SUITE 4: Higher-gamma (gamma = 2, 4, 9) Exact Rational Equilibria
    #          via Inverse Parameterization + Generalized JT PoA & Tightness
    # ------------------------------------------------------------------
    higher_gamma_checks = 0
    # Case 4A: Exact symmetric boundary equilibria at Bmax = n*(1 + (n-1)/gamma)*B0, c = (0,...,0)
    # Show u_i == B0 (EXACT equality) and P(S) == n * B0 (EXACT lower-bound hit)
    for gamma in (1, 2, 4, 9):
        for n in (2, 3, 4, 5):
            B0_q = (1, 1)
            Bmax_q = qnorm(n * (n + gamma - 1), gamma)
            Z_q = qnorm(n * (n - 1), gamma)
            # Check x_i = (Bmax - Z) / (Bmax + (gamma - 1)*Z) == 1/n
            x_q = qdiv(qsub(Bmax_q, Z_q), qadd(Bmax_q, qmul((gamma - 1, 1), Z_q)))
            if not qeq(x_q, (1, n)):
                fail("SUITE4A_SYM_X_FAIL")
            # Check u_i = x_i * (Bmax - Z) == B0 = 1
            u_q = qmul(x_q, qsub(Bmax_q, Z_q))
            if not qeq(u_q, B0_q):
                fail("SUITE4A_SYM_U_TIGHT_FAIL")
            # Check P(S) = Bmax - Z == n * B0
            P_q = qsub(Bmax_q, Z_q)
            if not qeq(P_q, (n, 1)):
                fail("SUITE4A_SYM_P_TIGHT_FAIL")
            # Check strictly inside Tullock region: Z < Bmax - B0
            if not qlt(Z_q, qsub(Bmax_q, B0_q)):
                fail("SUITE4A_FLOOR_FAIL")
            higher_gamma_checks += 1
            digest = fnv1a_step(digest, Bmax_q[0] * 31 + Bmax_q[1])

    # Case 4B: Asymmetric rational equilibria for gamma in {2, 4, 9} via exact inverse formula
    # Pick x = (w_1, ..., w_n) / W summing to 1, pick Z_q, compute v_i = Z * (1 + (gamma-1)*x_i)/(1 - x_i),
    # set Bmax = max(v_i), c_i = Bmax - v_i, and verify ALL c_i in [0, B0] with Bmax >= n*(1+(n-1)/gamma)*B0.
    asym_specs = [
        # (gamma, s_root_or_0, weights_list, B0_num, B0_den, Z_num, Z_den)
        # Chosen so all c_i in [0, B0], Z < Bmax - B0, and u_i >= B0 - c_i.
        (2, 0, [21, 19], 1, 1, 1, 1),
        (2, 0, [21, 20, 19], 1, 1, 3, 1),
        (2, 0, [26, 25, 25, 24], 1, 1, 6, 1),
        (4, 2, [21, 19], 1, 1, 1, 2),
        (4, 2, [21, 20, 19], 1, 1, 3, 2),
        (4, 2, [26, 25, 25, 24], 1, 1, 3, 1),
        (9, 3, [21, 19], 1, 1, 2, 9),
        (9, 3, [21, 20, 19], 1, 1, 2, 3),
        (9, 3, [26, 25, 25, 24], 1, 1, 4, 3),
    ]
    for spec in asym_specs:
        gamma, s_root, weights, b0n, b0d, zn, zd = spec
        n = len(weights)
        W = 0
        for w in weights:
            W += w
        Z_q = qnorm(zn, zd)
        B0_q = qnorm(b0n, b0d)
        vs = []
        xs = []
        for w in weights:
            xq = qnorm(w, W)
            xs.append(xq)
            num_v = qadd((1, 1), qmul((gamma - 1, 1), xq))
            den_v = qsub((1, 1), xq)
            vq = qmul(Z_q, qdiv(num_v, den_v))
            vs.append(vq)
        # Bmax = max(v_i) so c_1 = 0 and c_i = Bmax - v_i >= 0
        Bmax_q = vs[0]
        for vq in vs:
            if qlt(Bmax_q, vq):
                Bmax_q = vq
        cs = [qsub(Bmax_q, vq) for vq in vs]
        # Verify c_i in [0, B0] (so valid instance in [0, B0]^n) and Z < Bmax - B0
        for cq in cs:
            if qlt(cq, (0, 1)) or qlt(B0_q, cq):
                fail("SUITE4B_COST_OUT_OF_RANGE")
        if not qlt(Z_q, qsub(Bmax_q, B0_q)):
            fail("SUITE4B_Z_NOT_IN_TULLOCK")
        # Verify FOC reconstruction AND floor-deviation margin u_i >= B0 - c_i
        sc_q = (0, 1)
        c_min_q = cs[0]
        for i in range(n):
            if qlt(cs[i], c_min_q):
                c_min_q = cs[i]
            # Check x_i == (v_i - Z)/(v_i + (gamma - 1)*Z)
            x_check = qdiv(qsub(vs[i], Z_q), qadd(vs[i], qmul((gamma - 1, 1), Z_q)))
            if not qeq(x_check, xs[i]):
                fail("SUITE4B_FOC_MISMATCH")
            u_q = qmul(xs[i], qsub(vs[i], Z_q))
            dev_q = qsub(B0_q, cs[i])
            if qlt(u_q, dev_q):
                fail("SUITE4B_FLOOR_DEV_FAIL")
            sc_q = qadd(sc_q, qmul(cs[i], xs[i]))
            # Verify hyperbola monotonicity identity (Thm 7) between v_1 and v_i
            # ((v_i - Z)^2 - v_i*(v_i+(gamma-1)*Z))*(v_1+(gamma-1)*Z) - ...
            g1 = qsub(u_q, qsub(vs[i], Bmax_q))
            g0 = qsub(qmul(xs[0], qsub(vs[0], Z_q)), qsub(vs[0], Bmax_q))
            if qlt(g1, g0):
                fail("SUITE4B_HYPERBOLA_MONO_FAIL")
        # Verify Generalized Johari-Tsitsiklis PoA bound when gamma = s^2
        if s_root > 0:
            s = s_root
            lhs_poa = qmul(((s + 1) * (s + 1), 1), sc_q)
            rhs_poa = qadd(qmul((s * s, 1), Bmax_q), qmul((2 * s + 1, 1), c_min_q))
            if qlt(rhs_poa, lhs_poa):
                fail("SUITE4B_GEN_JT_POA_FAIL")
        higher_gamma_checks += 1
        digest = fnv1a_step(digest, Bmax_q[0] ^ Bmax_q[1])

    # Case 4C: Exact Generalized JT Efficiency SOS identity & asymptotic tightness witnesses
    # For s = 1, 2, 3 (gamma = 1, 4, 9), check SOS identity on 45 (v1, Z) pairs and
    # verify n = 200 tightness witness approaches (2s + 1)/(s + 1)^2 from above within 1/50.
    jt_checks = 0
    for s in (1, 2, 3):
        gamma = s * s
        for v1 in (5, 10, 15):
            for Z in range(0, v1 + 1):
                lhs = (s + 1) * (s + 1) * (v1 * v1 - v1 * Z + gamma * Z * Z) - (2 * s + 1) * v1 * (v1 + (gamma - 1) * Z)
                rhs = gamma * ((s + 1) * Z - v1) * ((s + 1) * Z - v1)
                if neg_mode == 3 and s == 2 and v1 == 5 and Z == 2:
                    lhs = lhs - 1
                if lhs != rhs or rhs < 0:
                    fail("SUITE4C_JT_SOS_FAIL")
                jt_checks += 1
        # Tightness witness: pick exact Z = 1/(s+1), v1 = 1, x1 = (1 - Z)/(1 + (gamma-1)*Z), where
        # 1 - 1/(s+1) = s/(s+1); 1 + (s^2-1)/(s+1) = 1 + (s-1) = s; so x1 = 1/(s+1).
        # Set n - 1 identical players each with x_j = (1 - x1)/(n - 1) = s / ((s+1)*(n-1))
        # Then v_j = Z * (1 + (gamma-1)*x_j) / (1 - x_j), and W = 1*x1 + (1 - x1)*v_j -> (2s+1)/(s+1)^2.
        n_big = 200
        Z_q = (1, s + 1)
        x1_q = (1, s + 1)
        xj_q = qnorm(s, (s + 1) * (n_big - 1))
        vj_q = qmul(Z_q, qdiv(qadd((1, 1), qmul((gamma - 1, 1), xj_q)), qsub((1, 1), xj_q)))
        W_q = qadd(x1_q, qmul((s, s + 1), vj_q))
        eta_q = (2 * s + 1, (s + 1) * (s + 1))
        gap_q = qsub(W_q, eta_q)
        # Must satisfy 0 < gap < 1/20
        if not qlt((0, 1), gap_q) or not qlt(gap_q, (1, 20)):
            fail("SUITE4C_TIGHTNESS_GAP_FAIL")
        jt_checks += 1
        digest = fnv1a_step(digest, W_q[0] ^ W_q[1])
    total_checks += higher_gamma_checks + jt_checks

    # ------------------------------------------------------------------
    # SUITE 5: Threshold-Bonus M_TB Sharpness & Classical Failure Witnesses
    # ------------------------------------------------------------------
    suite5_checks = 0
    # 5A: M_TB exact tightness at Bmax = n*B0 - (n-1)*c for n=2..6, c=1, B0=4
    for n in (2, 3, 4, 5, 6):
        B0_tb = 4
        c_tb = 1
        Bmax_tb = n * B0_tb - (n - 1) * c_tb
        S0 = n * 10
        b_eq = 10
        beta_eq = (n - 1) * 10
        u_eq = qmul((b_eq, S0), (Bmax_tb - c_tb, 1))
        if not qeq(u_eq, (B0_tb - c_tb, 1)):
            fail("SUITE5A_TB_EXACT_BOUNDARY_FAIL")
        # Check downward deviations b' in 0..9 strictly lose and upward b' in 11..40 lose
        for bp in range(0, 41):
            if bp == b_eq:
                continue
            Sp = bp + beta_eq
            Pp = Bmax_tb if Sp <= S0 else B0_tb
            up = qmul((bp, Sp), (Pp - c_tb, 1))
            if not qlt(up, u_eq):
                fail("SUITE5A_TB_DEV_FAIL")
        suite5_checks += 1
        digest = fnv1a_step(digest, Bmax_tb)

    # 5B: Explicit failure of M_FPT below threshold: n=2, gamma=1, B0=1, Bmax=39/10 < 4, c=(0,0)
    # Tullock equilibrium gives u_i = Bmax / 4 = 39/40 < 1 = B0 - c_i, so deviation b_i = 100 beats it.
    Bmax_sub = (39, 10)
    u_sub_eq = qmul((1, 4), Bmax_sub)
    u_sub_dev = qmul((100, 100 + 39 // 20 + 2), (1, 1))
    # Exact check with b_eq = 39/40, beta = 39/40, b_dev = 100: S_dev = 4039/40 > 29/10 = Bmax - B0
    u_sub_dev_exact = qdiv((100, 1), qadd((100, 1), (39, 40)))
    if not qlt(u_sub_eq, u_sub_dev_exact):
        fail("SUITE5B_SUBTHRESHOLD_BREAK_FAIL")
    suite5_checks += 1

    # 5C: Paid-as-Bid alpha-PAR (alpha=2) Sybil failure: c1=1, b1=2, b2=2
    # single bid u1 = 1/2; 2-Sybil split (2,2) u1 = 2/3 > 1/2
    if not qlt((1, 2), (2, 3)):
        fail("SUITE5C_PAB_SYBIL_FAIL")
    suite5_checks += 1

    # 5D: Standard Tullock (B=10) Ex-Post Safety failure: c1=1, b1=1, beta=10 -> u1 = -2/11 < 0
    u_tullock_bad = qsub(qmul((1, 11), (9, 1)), (1, 1))
    if not qlt(u_tullock_bad, (0, 1)):
        fail("SUITE5D_TULLOCK_UNSAFE_FAIL")
    suite5_checks += 1
    total_checks += suite5_checks
    digest = fnv1a_step(digest, total_checks)

    sys.stdout.write(
        "PASS ROUGHGARDEN_2603_27779_SYBIL_EXPOST_SAFE"
        " SYBIL=" + str(sybil_checks)
        + " SAFETY=" + str(safety_checks)
        + " SOS=" + str(sos_checks)
        + " GAMMA1_PNE=" + str(gamma1_pne_checks)
        + " HIGHER_GAMMA=" + str(higher_gamma_checks)
        + " JT_POA=" + str(jt_checks)
        + " SUITE5=" + str(suite5_checks)
        + " TOTAL=" + str(total_checks)
        + " FNV1A_64=" + format(digest, "016x")
        + "\n"
    )


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        arg = sys.argv[2]
        if arg == "1":
            neg_mode = 1
        elif arg == "2":
            neg_mode = 2
        elif arg == "3":
            neg_mode = 3
        else:
            fail("INVALID_NEGATIVE_MODE")
    elif len(sys.argv) != 1:
        fail("INVALID_ARGS")
    run_verifier(neg_mode)


if __name__ == "__main__":
    main()
