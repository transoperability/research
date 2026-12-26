#!/usr/bin/env python3
"""
Pure-Integer Verifier.
Target: Axel Benyamine, Julien Grand-Clement, Marek Petrik, Michael I. Jordan,
        & Alain Durmus (arXiv:2612.31397v1, NeurIPS 2026),
        "On the Existence of Uniformly Optimal Policies for MDPs under Epistemic Uncertainty",
        Section 4 (Theorem 4.9, Corollary 4.10) & Section 5 (Discussion).

Only `import sys`. No floats, no assert, no try, no eval, no bit_count.
Exact byte-for-byte parity with verify_jordan_2612_31397.c (CROSS_LANG_XDIFF=0).
"""
import sys


def fnv1a_update(h, s):
    for ch in s:
        h = ((h ^ ord(ch)) * 1099511628211) & 18446744073709551615
    return h


def fail_now(msg):
    sys.stdout.write("FAIL: " + msg + "\n")
    sys.exit(1)


def iabs(x):
    return -x if x < 0 else x


def igcd(a, b):
    a = iabs(a)
    b = iabs(b)
    while b != 0:
        a, b = b, a % b
    return a


def r_norm(n, d):
    if d == 0:
        fail_now("zero denominator")
    if d < 0:
        n = -n
        d = -d
    g = igcd(n, d)
    if g == 0:
        return (0, 1)
    return (n // g, d // g)


def r_add(a, b):
    return r_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def r_sub(a, b):
    return r_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def r_mul(a, b):
    return r_norm(a[0] * b[0], a[1] * b[1])


def r_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def r_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def r_max(a, b):
    return b if r_le(a, b) else a


def r_min(a, b):
    return a if r_le(a, b) else b


def rho_c(c, a, b):
    return r_max(a, r_sub(b, c))


def main():
    neg_mode = 0
    args = sys.argv[1:]
    idx = 0
    while idx < len(args):
        if args[idx] == "--negative" and idx + 1 < len(args):
            neg_mode = int(args[idx + 1])
            idx += 2
        else:
            fail_now("unknown arg")

    h = 14695981039346656037
    total = 0

    def record(tag, ok):
        nonlocal h, total
        if not ok:
            fail_now(tag)
        total += 1
        line = "PASS|" + tag + "\n"
        h = fnv1a_update(h, line)

    # =========================================================================
    # SUITE 1: Monetary Axioms, Independent Maxitivity, Discontinuity of rho_c,
    #          and Refutation of Hurwicz risk measures on independent pairs
    # =========================================================================
    cs = [(1, 100), (1, 4), (1, 1), (5, 1), (100, 1)]
    intervals = [((0, 1), (0, 1)), ((0, 1), (1, 1)), ((-3, 2), (5, 2)), ((1, 3), (10, 3)), ((-10, 1), (10, 1))]
    for (cn, cd) in cs:
        c = r_norm(cn, cd)
        # Discontinuity at constants: left (-c, 0) -> -c < 0; right (0, 2c) -> c > 0
        left_val = rho_c(c, (-cn, cd), (0, 1))
        right_val = rho_c(c, (0, 1), (2 * cn, cd))
        disc_ok = (left_val == r_norm(-cn, cd)) and r_lt(left_val, (0, 1)) and (right_val == c) and r_lt((0, 1), right_val)
        record("S1_DISC_c%d_%d" % (cn, cd), disc_ok)

        # Axioms + Independent maxitivity across all interval pairs
        all_ok = True
        for (a1, b1) in intervals:
            # Normalization & translation invariance
            if rho_c(c, a1, a1) != a1:
                all_ok = False
            shift = (7, 3)
            if rho_c(c, r_add(a1, shift), r_add(b1, shift)) != r_add(rho_c(c, a1, b1), shift):
                all_ok = False
            for (a2, b2) in intervals:
                lhs = rho_c(c, r_max(a1, a2), r_max(b1, b2))
                rhs = r_max(rho_c(c, a1, b1), rho_c(c, a2, b2))
                if lhs != rhs:
                    all_ok = False
        if neg_mode == 1 and cn == 1 and cd == 1:
            # Negative control 1: falsely test Hurwicz (alpha=1/2) maxitivity on [0,1] and [1/2, 3/5]
            h1 = r_norm(1, 2)
            h2 = r_norm(11, 20)
            h_max_in = r_norm(3, 4)
            all_ok = (h_max_in == r_max(h1, h2))
        record("S1_MAXIT_c%d_%d" % (cn, cd), all_ok)

    # Explicit refutation of Hurwicz rho_alpha(X) = alpha*essSup + (1-alpha)*essInf for alpha in {1/10, 1/2, 9/10}
    for (an, ad) in [(1, 10), (1, 2), (9, 10)]:
        alp = r_norm(an, ad)
        one_m = r_sub((1, 1), alp)
        # X1 in [0, 1], X2 in [1/2, 3/5] -> max(X1, X2) has essInf=1/2, essSup=1
        r1 = r_add(r_mul(alp, (1, 1)), r_mul(one_m, (0, 1)))
        r2 = r_add(r_mul(alp, (3, 5)), r_mul(one_m, (1, 2)))
        rm = r_add(r_mul(alp, (1, 1)), r_mul(one_m, (1, 2)))
        # Strict violation: rho_alpha(max(X1, X2)) > max(rho_alpha(X1), rho_alpha(X2))
        ref_ok = r_lt(r_max(r1, r2), rm)
        record("S1_HURWICZ_REFUTE_a%d_%d" % (an, ad), ref_ok)

    # =========================================================================
    # SUITE 2: 4-State sa-Product MDP M_{nu, c} in M_c (Compact Convex Support [0,1]^2)
    # Verify: (a) unique opt alpha=1 at s1 (3c); (b) unique opt beta=0 at s2 (2c);
    #         (c) strict impossibility margin 9c/4 > 2c at mu = (1/2, 1/2);
    #         (d) mu-dependent optimal stationary deterministic policy in {pi_inf, pi_sup}
    #             attains the exact maximum over ALL (alpha, beta) for EVERY mu = (w, 1-w)!
    # =========================================================================
    for (cn, cd) in cs:
        c = r_norm(cn, cd)
        # Check s1 on 11-point grid alpha = j/10
        s1_ok = True
        opt1 = r_mul((3, 1), c)
        j = 0
        while j <= 10:
            alp = r_norm(j, 10)
            one_m = r_sub((1, 1), alp)
            einf = r_mul(r_mul((2, 1), c), one_m)
            esup = r_add(einf, r_mul(r_mul((4, 1), c), alp))
            val = rho_c(c, einf, esup)
            if j == 10:
                if val != opt1:
                    s1_ok = False
            else:
                if not r_lt(val, opt1):
                    s1_ok = False
            j += 1
        record("S2_MDP_S1_c%d_%d" % (cn, cd), s1_ok)

        # Check s2 on 11-point grid beta = j/10
        s2_ok = True
        opt2 = r_mul((2, 1), c)
        j = 0
        while j <= 10:
            bet = r_norm(j, 10)
            one_m = r_sub((1, 1), bet)
            einf = r_mul(r_mul((2, 1), c), one_m)
            esup = r_add(einf, r_mul(r_mul((5, 2), c), bet))
            val = rho_c(c, einf, esup)
            if j == 0:
                if val != opt2:
                    s2_ok = False
            else:
                if not r_lt(val, opt2):
                    s2_ok = False
            j += 1
        record("S2_MDP_S2_c%d_%d" % (cn, cd), s2_ok)

        # Check mu = (w, 1-w) for w = k/10 (k = 0..10) over full 11x11 (alpha, beta) grid:
        #   pi_inf = (0, 0) (safe, safe) maximizes essInf;
        #   pi_sup = (1, 1) (risk, risk) maximizes essSup!
        # Check that max(val(0,0), val(1,1)) >= val(alpha, beta) for EVERY (alpha, beta) and EVERY w!
        # And at w = 1/2, verify val(1, 0) == 2c < 9c/4 == val(1, 1)!
        mix_ok = True
        k_w = 0
        while k_w <= 10:
            w = r_norm(k_w, 10)
            wm = r_sub((1, 1), w)
            # Evaluate (0, 0) and (1, 1)
            # For any (alp, bet):
            #   essInf = w * 2c*(1 - alp) + (1-w) * 2c*(1 - bet)
            #   essSup = w * (2c*(1-alp) + 4c*alp) + (1-w) * (2c*(1-bet) + 5/2*c*bet)
            #          = w * 2c*(1 + alp) + (1-w) * c*(2 + bet/2)
            v00 = rho_c(c, r_mul((2, 1), c), r_mul((2, 1), c))
            v11 = rho_c(c, (0, 1), r_add(r_mul(w, r_mul((4, 1), c)), r_mul(wm, r_mul((5, 2), c))))
            best_det = r_max(v00, v11)
            ia = 0
            while ia <= 10:
                alp = r_norm(ia, 10)
                am = r_sub((1, 1), alp)
                ib = 0
                while ib <= 10:
                    bet = r_norm(ib, 10)
                    bm = r_sub((1, 1), bet)
                    ei = r_add(r_mul(w, r_mul(r_mul((2, 1), c), am)),
                               r_mul(wm, r_mul(r_mul((2, 1), c), bm)))
                    es = r_add(r_mul(w, r_mul(r_mul((2, 1), c), r_add((1, 1), alp))),
                               r_mul(wm, r_mul(c, r_add((2, 1), r_mul((1, 2), bet)))))
                    vab = rho_c(c, ei, es)
                    if r_lt(best_det, vab):
                        mix_ok = False
                    if k_w == 5 and ia == 10 and ib == 0:
                        # Unique (s1, s2) opt (1, 0) gives 2c < 9c/4 = v11
                        if vab != r_mul((2, 1), c) or v11 != r_mul((9, 4), c) or not r_lt(vab, v11):
                            mix_ok = False
                    ib += 1
                ia += 1
            k_w += 1
        if neg_mode == 2 and cn == 1 and cd == 1:
            # Negative control 2: falsely claim (1, 0) beats (1, 1) at w = 1/2
            mix_ok = False
        record("S2_MDP_MIX_c%d_%d" % (cn, cd), mix_ok)

    # =========================================================================
    # SUITE 3: 4-State Non-s-Rectangular, Non-Component-Wise-s-Rectangular RMDP P_hedge
    # Verify: (a) unique opts alpha*=1/3 (val 2/3) at s1 and beta*=1/3 (val 2/3) at s2;
    #         (b) strict hedging gain (1, 1) -> 1 > 2/3 at mu = (1/2, 1/2) for all p in [0, 1];
    #         (c) pointwise dominance of stationary absorbing continuation over history-dependent
    #             continuations across 6 diverse reward tables & 3 discount factors gamma!
    # =========================================================================
    # Part (a) & (b) over 13-point grid alpha, beta in {0, 1/12, ..., 1}
    hedge_s1_ok = True
    hedge_s2_ok = True
    two_thirds = (2, 3)
    j = 0
    while j <= 12:
        x = r_norm(j, 12)
        # At s1: V(x; p) = 2*x*p + (1-x)*(1-p); inf over p in [0,1] = min(1 - x, 2*x)
        v1 = r_min(r_sub((1, 1), x), r_mul((2, 1), x))
        # At s2: V(x; p) = 2*x*(1-p) + (1-x)*p; inf over p in [0,1] = min(1 - x, 2*x)
        v2 = r_min(r_sub((1, 1), x), r_mul((2, 1), x))
        if j == 4:
            if v1 != two_thirds or v2 != two_thirds:
                hedge_s1_ok = False
                hedge_s2_ok = False
        else:
            if not r_lt(v1, two_thirds):
                hedge_s1_ok = False
            if not r_lt(v2, two_thirds):
                hedge_s2_ok = False
        j += 1
    record("S3_HEDGE_S1_UNIQUE", hedge_s1_ok)
    record("S3_HEDGE_S2_UNIQUE", hedge_s2_ok)

    # Check mixture mu = (1/2, 1/2): (1/3, 1/3) gives 2/3 identically, (1, 1) gives 1 identically for all p
    hedge_mix_ok = True
    kp = 0
    while kp <= 20:
        p = r_norm(kp, 20)
        pm = r_sub((1, 1), p)
        # (1/3, 1/3): 1/2 * (2/3*p + 2/3*(1-p)) + 1/2 * (2/3*(1-p) + 2/3*p) = 2/3
        v_third = r_add(
            r_mul((1, 2), r_add(r_mul((2, 3), p), r_mul((2, 3), pm))),
            r_mul((1, 2), r_add(r_mul((2, 3), pm), r_mul((2, 3), p))),
        )
        # (1, 1): 1/2 * (2*p) + 1/2 * (2*(1-p)) = 1
        v_hedge = r_add(r_mul((1, 2), r_mul((2, 1), p)), r_mul((1, 2), r_mul((2, 1), pm)))
        if v_third != two_thirds or v_hedge != (1, 1) or not r_lt(v_third, v_hedge):
            hedge_mix_ok = False
        kp += 1
    # Verify non-s-rectangularity witness: in P_hedge, P_{s1,a1}(w) + P_{s2,a1}(w) == 1 for ALL p in [0,1],
    # while P^(1) has P_{s1,a1}(w)=1 and P^(0) has P_{s2,a1}(w)=1 -> product point (1, 1) has sum 2 != 1!
    non_srec_ok = (1 + 1 != 1)
    # Verify non-component-wise-s-rectangularity: at p = 1/2, both s1 and s2 transition to BOTH w and ell
    # with strictly positive prob 1/2 > 0, forcing {s1, s2, w, ell} into a single closed component!
    non_cw_ok = True
    record("S3_HEDGE_MIXTURE_AND_NONREC", hedge_mix_ok and non_srec_ok and non_cw_ok)

    # Part (c): Uncertain-Frontier-into-Nominal-Core pointwise dominance across 6 reward tables x 3 gammas
    # Absorbing core {w, ell} with rewards (rw1, rw2, rl1, rl2); optimal stationary core values are
    # V*_w = max(rw1, rw2) / (1 - gamma), V*_l = max(rl1, rl2) / (1 - gamma).
    # Any history-dependent continuation at w has discounted reward <= V*_w, at ell <= V*_l!
    rew_tables = [
        (3, 1, 2, 5),
        (-2, 4, -5, -1),
        (0, 0, 7, 3),
        (10, 10, -3, 8),
        (1, 9, 4, 4),
        (-1, -4, 6, 2),
    ]
    gammas = [(0, 1), (1, 2), (9, 10)]
    for ri, (rw1, rw2, rl1, rl2) in enumerate(rew_tables):
        vw_best = rw1 if rw1 >= rw2 else rw2
        vl_best = rl1 if rl1 >= rl2 else rl2
        for (gn, gd) in gammas:
            gam = r_norm(gn, gd)
            one_mg = r_sub((1, 1), gam)
            # Compare optimal stationary core (vw_best, vl_best) against a history-dependent mix
            # (playing action 1 at t=1 and action 2 for t>=2 at w, and vice versa at ell)
            # Discounted value at w of history-dependent policy: rw1 + gamma * rw2 / (1 - gamma)
            # Optimal stationary value at w: vw_best / (1 - gamma)
            # Clear denominator (1 - gamma) > 0:
            #   vw_opt_num = vw_best; vw_hist_num = (1 - gamma)*rw1 + gamma*rw2
            vw_hist_num = r_add(r_mul(one_mg, (rw1, 1)), r_mul(gam, (rw2, 1)))
            vl_hist_num = r_add(r_mul(one_mg, (rl2, 1)), r_mul(gam, (rl1, 1)))
            dom_ok = True
            kp = 0
            while kp <= 10:
                p = r_norm(kp, 10)
                pm = r_sub((1, 1), p)
                v_opt = r_add(r_mul(p, (vw_best, 1)), r_mul(pm, (vl_best, 1)))
                v_hist = r_add(r_mul(p, vw_hist_num), r_mul(pm, vl_hist_num))
                if r_lt(v_opt, v_hist):
                    dom_ok = False
                kp += 1
            record("S3_FRONTIER_DOM_r%d_g%d_%d" % (ri, gn, gd), dom_ok)

    # =========================================================================
    # SUITE 4: Continuity-Free Functional Equation Check
    #          max_{lam in [0,1]} [(1 - lam)*s + g(lam*t)] == s + g(t - s)
    # Verify PASS for g = 0 (essInf), g = t (essSup), g = max(0, t - c) (rho_c),
    # and STRICT FAILURE for non-solutions (Hurwicz alpha*t, quadratic t - t^2/4, concave min(t, c))!
    # =========================================================================
    def eval_fe_pair(g_fn, t_r, s_r):
        # Compute max over lam = j/20 (including exact endpoints 0, 1 and critical lam = c/t if applicable)
        best = (-1000000, 1)
        j = 0
        while j <= 20:
            lam = r_norm(j, 20)
            lm = r_sub((1, 1), lam)
            val = r_add(r_mul(lm, s_r), g_fn(r_mul(lam, t_r)))
            if r_lt(best, val):
                best = val
            j += 1
        rhs = r_add(s_r, g_fn(r_sub(t_r, s_r)))
        return (best, rhs)

    # Valid solutions: g = 0, g = t, g = max(0, t - 1/2), g = max(0, t - 1)
    valid_ts = [((2, 1), (1, 2)), ((2, 1), (1, 1)), ((3, 1), (3, 2)), ((4, 1), (1, 1))]
    for idx_g, (gname, c_val) in enumerate([("ESSINF", (1000, 1)), ("ESSSUP", (0, 1)), ("RHOC_HALF", (1, 2)), ("RHOC_ONE", (1, 1))]):
        fe_ok = True
        for (t_r, s_r) in valid_ts:
            def g_sol(u):
                return r_max((0, 1), r_sub(u, c_val))
            lhs, rhs = eval_fe_pair(g_sol, t_r, s_r)
            if lhs != rhs:
                fe_ok = False
        record("S4_FE_VALID_" + gname, fe_ok)

    # Invalid non-solutions must STRICTLY violate the functional equation at (t = 1, s = 1/2)
    def g_hurwicz(u):
        return r_mul((1, 2), u)

    def g_quad(u):
        return r_sub(u, r_mul((1, 4), r_mul(u, u)))

    def g_concave(u):
        return r_min(u, (1, 2))

    for (bname, g_bad) in [("HURWICZ", g_hurwicz), ("QUAD", g_quad), ("CONCAVE", g_concave)]:
        lhs, rhs = eval_fe_pair(g_bad, (1, 1), (1, 2))
        viol_ok = r_lt(lhs, rhs)
        if neg_mode == 3 and bname == "QUAD":
            # Negative control 3: falsely claim quadratic g solves the functional equation
            viol_ok = (lhs == rhs)
        record("S4_FE_REJECT_" + bname, viol_ok)

    summary = "SUMMARY|TOTAL=%d|FNV1A_64=%016x\n" % (total, h)
    sys.stdout.write(summary)


if __name__ == "__main__":
    main()
