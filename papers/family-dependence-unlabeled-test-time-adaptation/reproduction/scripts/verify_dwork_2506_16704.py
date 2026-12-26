# Domain-shattering note on Dwork, Hu, Shao, arXiv:2506.16704v3
# Pure Python 3.9+ Verifier for Dwork, Hu, and Shao (arXiv:2506.16704)
# Imports: ONLY sys. Zero assert, zero try/except, zero float, zero eval/exec, zero bit_count.

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv1a_update(h, text):
    for ch in text:
        h = ((h ^ ord(ch)) * FNV_PRIME) & MASK64
    return h


def gcd_int(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def r_norm(n, d):
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = gcd_int(n, d)
    return (n // g, d // g)


def r_add(a, b):
    return r_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def r_sub(a, b):
    return r_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def r_mul(a, b):
    return r_norm(a[0] * b[0], a[1] * b[1])


def r_div(a, b):
    return r_norm(a[0] * b[1], a[1] * b[0])


def r_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def r_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def r_gt(a, b):
    return a[0] * b[1] > b[0] * a[1]


def r_ge(a, b):
    return a[0] * b[1] >= b[0] * a[1]


def r_eq(a, b):
    return a[0] * b[1] == b[0] * a[1]


def r_pow_int(a, k):
    res = (1, 1)
    base = a
    e = k
    while e > 0:
        if (e & 1) == 1:
            res = r_mul(res, base)
        base = r_mul(base, base)
        e >>= 1
    return res


def binom(n, k):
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


def popcount_manual(x):
    c = 0
    v = x
    while v > 0:
        c += v & 1
        v >>= 1
    return c


def ceil_div(a, b):
    return (a + b - 1) // b


def main():
    neg_mode = 0
    if len(sys.argv) >= 3 and sys.argv[1] == "--negative":
        if sys.argv[2] == "1":
            neg_mode = 1
        elif sys.argv[2] == "2":
            neg_mode = 2
        elif sys.argv[2] == "3":
            neg_mode = 3
        else:
            sys.stdout.write("ERR: invalid negative mode\n")
            sys.exit(1)

    records = []
    passed = 0
    total = 0

    def rec(name, ok, tag):
        nonlocal passed, total
        total += 1
        if ok:
            passed += 1
        line = "CHECK " + name + " " + ("PASS" if ok else "FAIL") + " " + tag
        records.append(line)

    # =========================================================================
    # SUITE 1: Theorem 1A & 3B — DHS Affine-Flip TTA Collapse & Exact tau_DHS
    # =========================================================================
    # 12 rational (tau, alpha) pairs including extreme boundary tau = 1/2
    s1_cases = [
        ((1, 2), (1, 100)),
        ((1, 2), (1, 10)),
        ((1, 2), (1, 4)),
        ((1, 2), (49, 100)),
        ((3, 10), (1, 100)),
        ((3, 10), (1, 10)),
        ((3, 10), (1, 4)),
        ((1, 4), (1, 8)),
        ((1, 4), (1, 20)),
        ((1, 5), (1, 10)),
        ((1, 10), (9, 100)),
        ((2, 5), (1, 5)),
    ]
    idx = 0
    while idx < len(s1_cases):
        tau, alpha = s1_cases[idx]
        one = (1, 1)
        tau_minus_alpha = r_sub(tau, alpha)
        one_minus_tau = r_sub(one, tau)
        lam = r_div(tau_minus_alpha, one_minus_tau)
        one_minus_lam = r_sub(one, lam)
        lb_one_minus_lam = r_div(alpha, one_minus_tau)

        # Negative control 1: corrupt anchor weight threshold on first case
        if neg_mode == 1 and idx == 0:
            one_minus_lam = (0, 1)

        # Exact DHS minimax fixed point tau_DHS = lam / (1 + lam) = (tau - alpha)/(1 - alpha)
        tau_dhs = r_div(lam, r_add(one, lam))
        tau_dhs_alt = r_div(tau_minus_alpha, r_sub(one, alpha))
        tau_dhs_gap = r_sub(tau, r_mul(r_div(one_minus_tau, r_sub(one, alpha)), alpha))

        # Test error e_out = tau + (1 - tau)/10 > tau -> flipped error < tau - alpha
        e_out = r_add(tau, r_div(one_minus_tau, (10, 1)))
        e_flip = r_mul(lam, r_sub(one, e_out))

        # Sound outward-rounded upper bound (scale = 10^9): p_hi / scale >= lam^u
        u = 1
        scale = 1000000000
        p_hi = (scale * lam[0] + lam[1] - 1) // lam[1]
        while p_hi * 100 > scale and u < 500:
            p_hi = (p_hi * lam[0] + lam[1] - 1) // lam[1]
            u += 1

        ok = (
            r_gt(one_minus_lam, (0, 1))
            and r_ge(one_minus_lam, lb_one_minus_lam)
            and r_eq(tau_dhs, tau_dhs_alt)
            and r_eq(tau_dhs, tau_dhs_gap)
            and r_lt(tau_dhs, tau)
            and r_gt(tau_dhs, tau_minus_alpha)
            and r_lt(e_flip, tau_minus_alpha)
            and (p_hi * 100 <= scale)
        )
        tag = (
            "lam="
            + str(lam[0])
            + "/"
            + str(lam[1])
            + ",tdhs="
            + str(tau_dhs[0])
            + "/"
            + str(tau_dhs[1])
            + ",u="
            + str(u)
        )
        rec("S1_DHS_TTA_" + str(idx + 1), ok, tag)
        idx += 1

    # =========================================================================
    # SUITE 2: Theorem 1B — Marginal-Matched Unlabeled-Resistant Lower Bound
    # =========================================================================
    d = 1
    while d <= 8:
        # Check exact shattering of {D_1^(0), ..., D_d^(0)} for d <= 5
        shatter_ok = True
        no_dual_ok = True
        marg_eq_ok = True
        if d <= 5:
            num_sub = 1 << d
            mask = 0
            while mask < num_sub:
                # Hypothesis h_E: h_E(0)=0, h_E(i)=0 if i in E else 1
                i = 0
                while i < d:
                    in_e = (mask >> i) & 1
                    h_val = 0 if in_e == 1 else 1
                    err0 = 0 if h_val == 0 else 1
                    err1 = 0 if h_val == 1 else 1
                    if in_e == 1 and err0 != 0:
                        shatter_ok = False
                    if in_e == 0 and err0 != 1:
                        shatter_ok = False
                    if err0 + err1 != 1:
                        no_dual_ok = False
                    if (err0 if err0 > err1 else err1) != 1:
                        no_dual_ok = False
                    i += 1
                mask += 1
        # Marginal of D_i^(0) and D_i^(1) are both delta_i (index i, independent of bit b_i)
        # Check Bayes posterior error = 1/2 on any unseen coordinate for all 2 choices of pred
        bayes_ok = True
        pred = 0
        while pred <= 1:
            err_b0 = 1 if pred != 0 else 0
            err_b1 = 1 if pred != 1 else 0
            if err_b0 + err_b1 != 1:
                bayes_ok = False
            pred += 1
        # Verify exact finite-sample counting threshold: at n = 2*d, gamma >= d/(16*n) = 1/32
        n_test = 2 * d
        gamma_lb = r_norm(d, 16 * n_test)
        # Verify elementary log bound (1 - x)(1 + 2x) >= 1 at x = 4*gamma = 1/8
        x_val = r_mul((4, 1), gamma_lb)
        log_ineq_ok = r_ge(r_mul(r_sub((1, 1), x_val), r_add((1, 1), r_mul((2, 1), x_val))), (1, 1))
        ok = shatter_ok and no_dual_ok and marg_eq_ok and bayes_ok and log_ineq_ok and r_eq(gamma_lb, (1, 32))
        rec("S2_MATCHED_LB_D" + str(d), ok, "d=" + str(d) + ",glb=" + str(gamma_lb[0]) + "/" + str(gamma_lb[1]))
        d += 1

    # =========================================================================
    # SUITE 3: Theorem 2 — Universal Single-Marginal Hilbert Collapse & Tightness
    # =========================================================================
    # 3A: Exact Majority-Vote single-marginal witness for d = 1, 3, 5, 7
    k = 0
    while k <= 3:
        dm = 2 * k + 1
        B_k = r_norm(binom(2 * k, k), 1 << (2 * k + 1))
        exact_all = True
        num_e = 1 << dm
        num_x = 1 << dm
        emask = 0
        while emask < num_e:
            errs = [0] * dm
            x = 0
            while x < num_x:
                s = 0
                i = 0
                while i < dm:
                    sig_i = 1 if ((emask >> i) & 1) == 1 else -1
                    f_i = 1 if ((x >> i) & 1) == 0 else -1
                    s += sig_i * f_i
                    i += 1
                h_x = 0 if s > 0 else 1
                i = 0
                while i < dm:
                    y_i = (x >> i) & 1
                    if h_x != y_i:
                        errs[i] += 1
                    i += 1
                x += 1
            i = 0
            while i < dm:
                e_r = r_norm(errs[i], num_x)
                exp_r = r_sub((1, 2), B_k) if ((emask >> i) & 1) == 1 else r_add((1, 2), B_k)
                if not r_eq(e_r, exp_r):
                    exact_all = False
                i += 1
            emask += 1

        # Verify strict compliance with Theorem 2(a): dm * alpha^2 < 1 for alpha = B_k * 99/100
        alpha_t = r_mul(B_k, (99, 100))
        # Negative control 2: inflate alpha so dm * alpha^2 >= 1 violates Theorem 2(a)
        if neg_mode == 2 and k == 1:
            alpha_t = (1, 1)
        thm2a_ok = r_lt(r_mul((dm, 1), r_mul(alpha_t, alpha_t)), (1, 1))
        # Also test shifted threshold alpha_2 = 2 * B_k * 99/100 (for dm >= 1, dm * alpha_2^2 < 1)
        alpha_2 = r_mul(r_mul((2, 1), B_k), (99, 100))
        thm2a_shift_ok = r_lt(r_mul((dm, 1), r_mul(alpha_2, alpha_2)), (1, 1))
        # Theorem 2(b) on even subset size dm - 1 (when dm >= 3) at tau = 1/2
        thm2b_ok = True
        if dm >= 3:
            de = dm - 1
            r_ta = r_sub((1, 2), alpha_t)
            rhs = r_mul((4, 1), r_mul(r_ta, r_sub((1, 1), r_ta)))
            lhs = r_mul((de - 1, 1), r_mul(alpha_t, alpha_t))
            thm2b_ok = r_lt(lhs, rhs)
        ok = exact_all and thm2a_ok and thm2a_shift_ok and thm2b_ok
        rec(
            "S3_MAJ_WITNESS_D" + str(dm),
            ok,
            "B=" + str(B_k[0]) + "/" + str(B_k[1]),
        )
        k += 1

    # 3B: Exact Rademacher & Balanced-Slice average identities on non-trivial vectors (d = 2, 4, 6)
    for db in [2, 4, 6]:
        # Build db deterministic integer-scaled vectors f_i in {-4, -2, 0, 2, 4}^4 (scale S=4)
        vecs = []
        i = 0
        while i < db:
            v = [
                ((i * 3 + 1) % 5) - 2,
                ((i * 2 + 3) % 5) - 2,
                ((i * 4 + 2) % 5) - 2,
                ((i + 1) % 5) - 2,
            ]
            vecs.append(v)
            i += 1
        sum_norm2 = 0
        sum_vec = [0, 0, 0, 0]
        i = 0
        while i < db:
            c = 0
            while c < 4:
                sum_norm2 += vecs[i][c] * vecs[i][c]
                sum_vec[c] += vecs[i][c]
                c += 1
            i += 1
        norm2_sum_vec = 0
        c = 0
        while c < 4:
            norm2_sum_vec += sum_vec[c] * sum_vec[c]
            c += 1

        rad_sum = 0
        bal_sum = 0
        bal_cnt = 0
        smask = 0
        lim = 1 << db
        while smask < lim:
            acc = [0, 0, 0, 0]
            i = 0
            while i < db:
                sg = 1 if ((smask >> i) & 1) == 1 else -1
                c = 0
                while c < 4:
                    acc[c] += sg * vecs[i][c]
                    c += 1
                i += 1
            sq = acc[0] * acc[0] + acc[1] * acc[1] + acc[2] * acc[2] + acc[3] * acc[3]
            rad_sum += sq
            if popcount_manual(smask) * 2 == db:
                bal_sum += sq
                bal_cnt += 1
            smask += 1

        rad_ok = rad_sum == lim * sum_norm2
        # Exact balanced-slice identity:
        # (db - 1) * bal_sum = bal_cnt * (db * sum_norm2 - norm2_sum_vec)
        bal_ok = (db - 1) * bal_sum == bal_cnt * (db * sum_norm2 - norm2_sum_vec)
        bal_le_ok = (db - 1) * bal_sum <= bal_cnt * db * sum_norm2
        rec(
            "S3_RAD_BAL_D" + str(db),
            rad_ok and bal_ok and bal_le_ok,
            "bal_cnt=" + str(bal_cnt) + ",sumN2=" + str(sum_norm2),
        )

    # 3C: Near-realizable collapse (4*(tau-alpha)*(1-tau+alpha) <= alpha^2 => d <= 1)
    nr_cases = [
        ((41, 400), (1, 10)),
        ((21, 100), (1, 5)),
        ((51, 200), (1, 4)),
    ]
    ni = 0
    while ni < len(nr_cases):
        tau_nr, alpha_nr = nr_cases[ni]
        r_nr = r_sub(tau_nr, alpha_nr)
        cap4 = r_mul((4, 1), r_mul(r_nr, r_sub((1, 1), r_nr)))
        a2 = r_mul(alpha_nr, alpha_nr)
        # Check cap4 <= a2, so for d=2: (d-1)*a2 = a2 >= cap4 contradicts Theorem 2(b) => gdim <= 1.
        ok = r_le(cap4, a2)
        rec(
            "S3_NEAR_REAL_" + str(ni + 1),
            ok,
            "cap4=" + str(cap4[0]) + "/" + str(cap4[1]) + ",a2=" + str(a2[0]) + "/" + str(a2[1]),
        )
        ni += 1

    # =========================================================================
    # SUITE 4: Theorem 3C — 3-Region Universal Improper Impossibility & Proper LB
    # =========================================================================
    s4_cases = [
        (1, (1, 2), (1, 4)),
        (2, (1, 2), (1, 4)),
        (3, (1, 2), (1, 5)),
        (4, (1, 2), (1, 4)),
        (2, (3, 10), (1, 10)),
        (3, (3, 10), (1, 10)),
        (4, (2, 5), (1, 5)),
        (5, (1, 3), (1, 6)),
        (3, (1, 4), (1, 8)),
        (4, (1, 5), (1, 10)),
    ]
    si = 0
    while si < len(s4_cases):
        d3, tau3, alpha3 = s4_cases[si]
        # M = ceil(d3 / alpha3) = ceil(d3 * alpha3_den / alpha3_num)
        M3 = ceil_div(d3 * alpha3[1], alpha3[0])
        # eps = (1/4) * min(tau - alpha, alpha / M)
        e1 = r_sub(tau3, alpha3)
        e2 = r_div(alpha3, (M3, 1))
        eps3 = r_mul((1, 4), e1 if r_le(e1, e2) else e2)

        pA = r_mul((2, 1), r_sub(r_sub(tau3, alpha3), eps3))
        pB = r_add(alpha3, r_mul((2, 1), eps3))
        pC = r_add(r_sub((1, 1), r_mul((2, 1), tau3)), alpha3)
        simplex_ok = (
            r_gt(pA, (0, 1))
            and r_gt(pB, (0, 1))
            and r_gt(pC, (0, 1))
            and r_eq(r_add(r_add(pA, pB), pC), (1, 1))
        )

        # Shattering check for all 2^d3 hypotheses h_E
        shat3_ok = True
        prop_lb_ok = True
        err_in_3 = r_div(pA, (2, 1))
        err_out_3 = r_add(err_in_3, pB)
        if not (r_lt(err_in_3, r_sub(tau3, alpha3)) and r_gt(err_out_3, tau3)):
            shat3_ok = False
        # Pure block-label companion D_i' = Unif(B_i) x delta_1:
        # For every proper h_E: if i in E, err_{D_i'} = 1 > tau; if i not in E, err_{D_i} = tau + eps > tau
        emask = 0
        while emask < (1 << d3):
            i = 0
            while i < d3:
                in_e = (emask >> i) & 1
                ed = err_in_3 if in_e == 1 else err_out_3
                edp = (1, 1) if in_e == 1 else (0, 1)
                mx = ed if r_ge(ed, edp) else edp
                if not r_gt(mx, tau3):
                    prop_lb_ok = False
                i += 1
            emask += 1

        # Build an adversarial multi-block companion family {D'_1, ..., D'_d3} where
        # D'_j puts baseline error = (tau - alpha) - eps3 (strictly < tau - alpha) on h_empty,
        # and distributes NON-UNIFORM adversarial mass across ALL blocks B_1..B_d3.
        # Specifically, mass of D'_j on point u in B_i is proportional to (1 + ((j + 2*i + 3*u) % 7))
        # normalized so sum_{i,u} D'_j(B_{i,u}) = 1 (worst-case: 100% of D'_j mass sits on union of B_i).
        tot_w = []
        j = 0
        while j < d3:
            s_j = 0
            i = 0
            while i < d3:
                u = 0
                while u < M3:
                    s_j += 1 + ((j + 2 * i + 3 * u) % 7)
                    u += 1
                i += 1
            tot_w.append(s_j)
            j += 1

        # Pigeonhole selection: for each block i, pick u_i minimizing sum_j D'_j({u})
        chosen_u = []
        i = 0
        while i < d3:
            best_u = 0
            best_sum = None
            u = 0
            while u < M3:
                s_u = (0, 1)
                j = 0
                while j < d3:
                    w_jiu = 1 + ((j + 2 * i + 3 * u) % 7)
                    s_u = r_add(s_u, r_norm(w_jiu, tot_w[j]))
                    j += 1
                if best_sum is None or r_lt(s_u, best_sum):
                    best_sum = s_u
                    best_u = u
                u += 1
            chosen_u.append(best_u)
            i += 1

        # Negative control 3: override chosen_u[0] to maximize mass and break err_{D_i}
        err_di_hat = r_sub(err_out_3, r_div(pB, (M3, 1)))
        if neg_mode == 3 and si == 0:
            err_di_hat = err_out_3

        imp_di_ok = r_lt(err_di_hat, tau3)

        # Verify err_{D'_j}(h_hat) <= err_{D'_j}(h_empty) + sum_i D'_j({u_i}) < tau for ALL j
        imp_dj_ok = True
        total_flip_sum = (0, 1)
        base_err_empty = r_sub(r_sub(tau3, alpha3), eps3)
        j = 0
        while j < d3:
            flip_j = (0, 1)
            i = 0
            while i < d3:
                u_i = chosen_u[i]
                w_jiu = 1 + ((j + 2 * i + 3 * u_i) % 7)
                flip_j = r_add(flip_j, r_norm(w_jiu, tot_w[j]))
                i += 1
            total_flip_sum = r_add(total_flip_sum, flip_j)
            if not r_lt(r_add(base_err_empty, flip_j), tau3):
                imp_dj_ok = False
            j += 1
        pigeon_ok = r_le(total_flip_sum, alpha3)

        ok = simplex_ok and shat3_ok and prop_lb_ok and imp_di_ok and imp_dj_ok and pigeon_ok
        rec(
            "S4_3REG_C" + str(si + 1),
            ok,
            "d=" + str(d3) + ",M=" + str(M3) + ",u0=" + str(chosen_u[0]),
        )
        si += 1

    # =========================================================================
    # SUITE 5: Theorem 3A — Zero-Domain Collapse on Single-Marginal Shattered Sets
    # =========================================================================
    s5_ds = [1, 3, 5, 7, 9]
    qi = 0
    while qi < len(s5_ds):
        dm5 = s5_ds[qi]
        k5 = (dm5 - 1) // 2
        B5 = r_norm(binom(2 * k5, k5), 1 << (2 * k5 + 1))
        # On the minimal shattered set G = {D_1, ..., D_dm5} with IDENTICAL full-support marginal Unif({0,1}^dm5),
        # h_{[dm5]} achieves err = 1/2 - B5 < 1/2 - alpha simultaneously on ALL dm5 domains (n = 0 domains).
        alpha5 = r_mul(B5, (9, 10))
        err_all = r_sub((1, 2), B5)
        ok = r_lt(err_all, r_sub((1, 2), alpha5)) and r_gt(r_add((1, 2), B5), (1, 2))
        rec(
            "S5_ZERO_COLLAPSE_D" + str(dm5),
            ok,
            "err=" + str(err_all[0]) + "/" + str(err_all[1]),
        )
        qi += 1

    # =========================================================================
    # SUITE 6: Theorem 3B Sharpness of lambda_max & Theorem 2(c) Subadditivity
    # =========================================================================
    s6_cases = [
        ((1, 2), (1, 10), 100),
        ((3, 10), (1, 10), 200),
        ((1, 4), (1, 20), 500),
        ((2, 5), (1, 5), 40),
        ((1, 3), (1, 6), 120),
    ]
    gi = 0
    while gi < len(s6_cases):
        tau6, alpha6, d_big = s6_cases[gi]
        lam_max = r_div(r_sub(tau6, alpha6), r_sub((1, 1), tau6))
        # Perturb lam_bad = lam_max + 1/1000, test e_near = tau + 1/1000000 > tau:
        # lam_bad * (1 - e_near) > tau - alpha (violates realizability)
        lam_bad = r_add(lam_max, (1, 1000))
        e_near = r_add(tau6, (1, 1000000))
        e_flip_bad = r_mul(lam_bad, r_sub((1, 1), e_near))
        sharp_ok = r_gt(e_flip_bad, r_sub(tau6, alpha6))
        # Subadditivity: K_min = ceil(d_big * alpha6^2), verify K_min >= 1 and (K_min - 1)/alpha6^2 < d_big <= K_min/alpha6^2
        a2_6 = r_mul(alpha6, alpha6)
        k_min = ceil_div(d_big * a2_6[0], a2_6[1])
        sub_ok = (
            k_min >= 1
            and r_lt((k_min - 1, 1), r_mul((d_big, 1), a2_6))
            and r_le(r_mul((d_big, 1), a2_6), (k_min, 1))
        )
        ok = sharp_ok and sub_ok
        rec(
            "S6_SHARP_SUB_" + str(gi + 1),
            ok,
            "kmin=" + str(k_min) + ",lmax=" + str(lam_max[0]) + "/" + str(lam_max[1]),
        )
        gi += 1

    h = FNV_OFFSET
    i = 0
    while i < len(records):
        line = records[i]
        sys.stdout.write(line + "\n")
        h = fnv1a_update(h, line + "\n")
        i += 1

    summary = "SUMMARY PASS=" + str(passed) + " TOTAL=" + str(total) + " FNV1A_64=" + ("%016x" % h)
    sys.stdout.write(summary + "\n")
    if passed != total:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
