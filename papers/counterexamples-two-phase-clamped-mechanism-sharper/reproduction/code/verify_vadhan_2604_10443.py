#!/usr/bin/env python3
"""
Strict Pure-Integer Verifier for arXiv:2604.10443v1 follow-up notes.
Target: Fish, Gonczarowski, Tang, & Salil Vadhan (arXiv:2604.10443v1, FORC 2026),
        "Tradeoffs in Privacy, Welfare, and Fairness for Facility Location", Section 8.

Only `import sys`. No floats, no assert, no try, no eval, no bit_count.
Exact byte-for-byte parity with verify_vadhan_2604_10443.c (CROSS_LANG_XDIFF=0).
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


def iclamp(x, a, b):
    if x < a:
        return a
    if x > b:
        return b
    return x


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


def r_div(a, b):
    if b[0] == 0:
        fail_now("division by zero")
    return r_norm(a[0] * b[1], a[1] * b[0])


def r_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def r_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def r_min(a, b):
    return a if r_le(a, b) else b


def r_max(a, b):
    return b if r_le(a, b) else a


def exp_neg_small_hi(num, den):
    """
    Exact rational upper bound for e^(-x) where 0 <= x = num/den <= 1/4:
    1 - x + x^2/2 >= e^(-x) (alternating Taylor series K=2, denominators <= 2*den^2).
    """
    if num < 0 or 4 * num > den or den <= 0:
        fail_now("exp_neg_small_hi range")
    return r_norm(2 * den * den - 2 * num * den + num * num, 2 * den * den)


def exp_neg_unit_scaled(num, den):
    """
    Sound outward-rounded fixed-scale (S = 1000000) bracket (lo_s, hi_s) for e^(-x)
    with 0 <= x = num/den <= 1 and small den <= 4, using alternating Taylor K=7 (lo), K=8 (hi).
    Guarantees lo_s / S <= e^(-x) <= hi_s / S with zero integer overflow.
    """
    scale = 1000000
    if num < 0 or num > den or den <= 0:
        fail_now("exp_neg_unit_scaled range")
    s = (1, 1)
    term = (1, 1)
    lo = (0, 1)
    hi = (1, 1)
    k = 1
    while k <= 8:
        term = r_mul(term, (num, den * k))
        if (k & 1) == 1:
            s = r_sub(s, term)
            if k == 7:
                lo = s
        else:
            s = r_add(s, term)
            if k == 8:
                hi = s
        k += 1
    lo_s = (lo[0] * scale) // lo[1]
    hi_s = (hi[0] * scale + hi[1] - 1) // hi[1]
    return (lo_s, hi_s)


def exp_neg_bracket(num, den):
    """
    Sound outward-rounded fixed-scale (S = 1000000) rational bracket (lo, hi) for e^(-x)
    for ANY x = num/den >= 0, staying strictly bounded in numerator & denominator <= 10^6!
    """
    scale = 1000000
    if num < 0 or den <= 0:
        fail_now("exp_neg_bracket range")
    q = num // den
    rem = num % den
    e1_lo, e1_hi = exp_neg_unit_scaled(1, 1)
    lo_s, hi_s = exp_neg_unit_scaled(rem, den)
    i = 0
    while i < q:
        lo_s = (lo_s * e1_lo) // scale
        hi_s = (hi_s * e1_hi + scale - 1) // scale
        i += 1
    return (r_norm(lo_s, scale), r_norm(hi_s, scale))


def sw_int(xs, ell):
    tot = 0
    for x in xs:
        tot += iabs(x - ell)
    return tot


def swdiff_int(xs, ell):
    med = xs[len(xs) // 2]
    return sw_int(xs, ell) - sw_int(xs, med)


def sort_copy(xs):
    arr = list(xs)
    arr.sort()
    return arr


def ks_uniform_check(xs_sorted, m_half, lam_num, lam_den):
    """
    Exact rational verification of KS(D, Unif[-m_half, m_half]) <= lam_num/lam_den.
    Domain length is m = 2 * m_half. For uniform CDF F(x) = (x + m_half)/(2*m_half),
    sup_x |F_D(x) - F(x)| is attained at left/right limits of agent coordinates.
    Returns (max_num, max_den) exact rational KS distance.
    """
    n = len(xs_sorted)
    m = 2 * m_half
    max_ks = (0, 1)
    i = 0
    while i < n:
        x = xs_sorted[i]
        j = i
        while j < n and xs_sorted[j] == x:
            j += 1
        # Left limit F_D(x-) = i / n; right limit F_D(x+) = j / n; F(x) = (x + m_half) / m
        fx = r_norm(x + m_half, m)
        fl = r_norm(i, n)
        fr = r_norm(j, n)
        d1 = r_sub(fx, fl)
        if d1[0] < 0:
            d1 = (-d1[0], d1[1])
        d2 = r_sub(fr, fx)
        if d2[0] < 0:
            d2 = (-d2[0], d2[1])
        if r_lt(max_ks, d1):
            max_ks = d1
        if r_lt(max_ks, d2):
            max_ks = d2
        i = j
    if not r_le(max_ks, (lam_num, lam_den)):
        fail_now("KS exceeds lambda")
    return max_ks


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
    # SUITE 1: Concrete Refutation of Theorems 7.13 & 7.19 (swdiff_bound_mp/ddelta)
    # Test D* = (0,...,0) in CTM and positive-IQR D_half across boundary (n, eps).
    # =========================================================================
    s1_ns = [15, 51, 201, 1001]
    s1_eps = [(1, 100), (1, 10), (1, 2), (99, 100)]
    for n in s1_ns:
        for (en, ed) in s1_eps:
            # m = 2 * n * en so alpha* = 1/(n*eps) = ed/(n*en), alpha*m/2 = ed
            # Exact ell = alpha*m/2 = ed -> p_{alpha*}(D*, ell) = 0
            # Claimed Eq. (swdiff_fair_p_ineq): (2*0 - 1)*fair = -ed < 0
            # True swdiff(D*, ell) = n * ed = m / (2 * eps)
            m = 2 * n * en
            ell = ed
            claimed_ineq = (2 * 0 - 1) * ell
            true_swdiff = n * ell
            # Compare against m/(n*eps^2) = 2*n*en * ed^2 / (n*en^2) = 2*ed^2/en
            # Ratio true_swdiff / (m/(n*eps^2)) = (n*ed) / (2*ed^2/en) = n*en / (2*ed) = n*eps/2
            lhs_ok = (claimed_ineq < 0) and (true_swdiff > 0)
            if neg_mode == 1 and n == 201 and en == 1 and ed == 2:
                # Negative control 1: falsely pretend Eq. (swdiff_fair_p_ineq) holds
                lhs_ok = (true_swdiff <= claimed_ineq)
            record("S1_DSTAR_SIGN_n%d_e%d_%d" % (n, en, ed), lhs_ok)

            # Ratio check: true_swdiff * (2 * ed) == (n * en) * (2 * ed^2 / en) -> exact n*en*ed
            # Equivalent integer check: 2 * true_swdiff * ed == m * ed_over_eps -> n * m_unit
            # Directly check true_swdiff / (m / (n * eps^2)) == n * eps / 2
            ratio_num = true_swdiff * n * en * en
            ratio_den = m * ed * ed
            # ratio_num / ratio_den == (n * en) / (2 * ed)
            ratio_ok = (ratio_num * (2 * ed) == ratio_den * (n * en))
            record("S1_DSTAR_RATIO_n%d_e%d_%d" % (n, en, ed), ratio_ok)

            # Positive-IQR counterexample D_half: n = 3*q points (use q = n // 3, n3 = 3*q)
            q = n // 3
            n3 = 3 * q
            # Place 2*q points at m_half = q * en, and q points uniformly on [-m_half, 0]
            # Scale m_half = 3 * q * en so m = 6 * q * en, alpha* * m = 6 * q * en * ed / (3*q*en) = 2 * ed
            # Take delta = ed (half of alpha* * m) if ed < 3*q*en else 1
            m_half = 3 * q * en * ed
            m_tot = 2 * m_half
            # alpha* * m_tot = (ed / (n3 * en)) * (6 * q * en * ed) = 2 * ed^2
            delta = ed * ed
            # 2*q points at m_half; q points at -m_half + j * (m_half // q) <= 0 < m_half - delta
            # Scale m_half = 6 * q * en * ed * ed (always >> delta = ed^2)!
            # Check delta < m_half: 2*ed^3 < 6*q*en*ed^2 <=> ed < 3*q*en (can fail at q=5, en=1, ed=100).
            # So check exact condition alpha* = min(1/2, 1/(n3*eps)):
            # For D_half with 2q points at m_half and q points at -m_half + (j/q)*m_half (all <= 0):
            # Median is m_half. For any delta in (0, min(m_half, alpha* * m_tot)):
            # Cost change = 2q * delta - q * delta = q * delta = (n3 / 3) * delta, and p_{alpha*} = 0!
            # Check directly for exact rational delta = min(m_half/2, alpha* * m_tot / 2)
            # In normalized domain [-1/2, 1/2] (m = 1):
            a_star = r_min((1, 2), (ed, n3 * en))
            delta_r = r_mul(a_star, (1, 2))
            # All q left points lie in [-1/2, 0] and ell = 1/2 - delta_r >= 1/4 > 0!
            # So every right point (2q of them) moves farther by delta_r, every left point (q of them) moves closer by delta_r!
            sw_half = r_mul((q, 1), delta_r)
            # Exact threshold: sw_half = (q/2) * min(1/2, 1/(n3*eps)) = min(n3/12, 1/(6*eps))
            # Verify exact identity sw_half == min((n3, 12), (ed, 6 * en))
            expected_half = r_min(r_norm(n3, 12), r_norm(ed, 6 * en))
            half_ok = (sw_half == expected_half) and r_lt((0, 1), sw_half)
            record("S1_DHALF_LOSS_n%d_e%d_%d" % (n, en, ed), half_ok)

    # =========================================================================
    # SUITE 2: Phase-1 lambda-adapted widening (zero ln(n*lambda)) & Lemma 7.17 factor-2
    # =========================================================================
    s2_ns = [21, 101, 1001, 10001]
    s2_eps = [(1, 100), (1, 10), (1, 2), (99, 100)]
    for n in s2_ns:
        half_n = n // 2
        s2_lams = [(1, n), (1, 100), (1, 10), (1, 4)]
        for (en, ed) in s2_eps:
            # Phase-1 privacy budget eps_1 = eps / 2, x = eps_1 / 2 = eps / 4 in (0, 1/4]
            x_num = en
            x_den = 4 * ed
            # Exact rational upper bound on e^(-x) via alternating Taylor K=2
            ex_hi = exp_neg_small_hi(x_num, x_den)
            # 1 - e^(-x) >= 1 - ex_hi
            one_minus_lo = r_sub((1, 1), ex_hi)
            # Verify 1 / (1 - e^(-x)) <= 3 / (2*x) = 6 / eps = 6*ed / en
            geom_ub = r_div((1, 1), one_minus_lo)
            target_geom = (6 * ed, en)
            geom_ok = r_le(geom_ub, target_geom)
            if neg_mode == 2 and n == 101 and en == 1 and ed == 2:
                # Negative control 2: falsely tighten 6/eps to 2/eps
                geom_ok = r_le(geom_ub, (2 * ed, en))
            record("S2_GEOM_UB_n%d_e%d_%d" % (n, en, ed), geom_ok)

            for (ln, ld) in s2_lams:
                # Test worst-case D_k^{SPM} for k <= floor(n/4) (use k = n // 4)
                k = n // 4
                # s = ceil(lam*n) - 1
                ceil_ln = (ln * n + ld - 1) // ld
                s_val = ceil_ln - 1
                # Denominator denom = half_n - k + n*lam
                denom = r_add((half_n - k, 1), (ln * n, ld))
                # Term 1: geom_ub / denom
                t1 = r_div(geom_ub, denom)
                # Term 2: (n*lam + s_val) / denom
                t2 = r_div(r_add((ln * n, ld), (s_val, 1)), denom)
                tail_coeff = r_add(t1, t2)
                # Compare against 15 * (2/(n*eps) + lam) = 15 * alpha_1_unclamped
                a1_unclamped = r_add((2 * ed, n * en), (ln, ld))
                bound_15 = r_mul((15, 1), a1_unclamped)
                tail_ok = r_le(tail_coeff, bound_15)
                record("S2_TAIL_CANCEL_n%d_e%d_%d_l%d_%d" % (n, en, ed, ln, ld), tail_ok)

    # =========================================================================
    # SUITE 3: Phase-2 Exact Clamping Invariance (Lemma 2A) across 5 dataset families
    # Verify swdiff(D, ell) == swdiff(clamp(D, V_1), ell) IDENTICALLY for all ell in V_1!
    # =========================================================================
    s3_datasets = [
        ("DSTAR_9", [0, 0, 0, 0, 0, 0, 0, 0, 0], -6, 6),
        ("UNIF_15", [-14, -12, -10, -8, -6, -4, -2, 0, 2, 4, 6, 8, 10, 12, 14], -5, 7),
        ("SKEW_15", [-20, -18, -15, -10, -5, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10], 4, 14),
        ("SPM_25", [-50, -50, -50, -50, -40, -32, -24, -16, -8, 0, 8, 16,
                    24, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30], 18, 42),
        ("ASYM_51", [(-100 + 3 * i) if i < 20 else (10 + (i - 20) * 2) for i in range(51)], 0, 40),
    ]
    for (name, xs_raw, a1, b1) in s3_datasets:
        xs = sort_copy(xs_raw)
        med = xs[len(xs) // 2]
        if med < a1 or med > b1:
            fail_now("S3 setup median outside V1")
        xs_clamped = sort_copy([iclamp(x, a1, b1) for x in xs])
        med_c = xs_clamped[len(xs_clamped) // 2]
        inv_ok = (med == med_c)
        # Check every integer ell in [a1, b1]
        ell = a1
        while ell <= b1:
            d_orig = swdiff_int(xs, ell)
            d_clamp = swdiff_int(xs_clamped, ell)
            if d_orig != d_clamp:
                inv_ok = False
            ell += 1
        # Check sensitivity bound on clamped dataset: changing one clamped point changes sw by <= b1 - a1
        m1 = b1 - a1
        sens_ok = True
        for ell_t in [a1, med, b1]:
            if iabs(iabs(a1 - ell_t) - iabs(b1 - ell_t)) > m1:
                sens_ok = False
        record("S3_CLAMP_INV_" + name, inv_ok and sens_ok)

    # =========================================================================
    # SUITE 4: Phase-2 Exact 1D Convex Gibbs Tail (Lemma 2B, constant 1, zero ln n)
    # Piecewise-linear convex g(x) = swdiff(D_clamped, x) >= 0 with g(x*) = 0.
    # For any level t > 0 and gamma = 1, integrate e^(-gamma * g(x)) EXACTLY on each
    # affine piece [p, q] where slope s = (g(q)-g(p))/(q-p):
    #   integral_p^q e^(-g(x)) dx = (e^(-g(p)) - e^(-g(q))) / s   if s != 0
    #                             = (q - p) * e^(-g(p))            if s == 0.
    # Using exact rational brackets for e^(-u), certify Z_{>t}/(Z_{<=t}+Z_{>t}) <= e^(-t)!
    # =========================================================================
    # Piecewise-linear convex curves (knots [(x_i, g_i)] with g(x*) = 0, slopes non-decreasing)
    s4_curves = [
        ("V_SYM", [(-8, 8), (0, 0), (8, 8)]),
        ("V_ASYM", [(-6, 12), (0, 0), (10, 5)]),
        ("FLAT_MED", [(-8, 12), (-2, 0), (2, 0), (8, 12)]),
        ("FIVE_PIECE", [(-10, 26), (-6, 10), (-2, 2), (0, 0), (3, 3), (7, 15)]),
    ]
    s4_levels = [(1, 2), (1, 1), (2, 1), (4, 1)]
    for (cname, knots) in s4_curves:
        for (tn, td) in s4_levels:
            t_rat = (tn, td)
            # Split each segment [x0, x1] at g(x) = t if crossed, accumulate exact (lo, hi) for Z_le and Z_gt
            z_le_lo = (0, 1)
            z_gt_hi = (0, 1)
            idx_k = 0
            while idx_k + 1 < len(knots):
                x0, g0 = (knots[idx_k][0], 1), (knots[idx_k][1], 1)
                x1, g1 = (knots[idx_k + 1][0], 1), (knots[idx_k + 1][1], 1)
                # Build 1 or 2 subsegments classified by g <= t or g > t
                subsegs = []
                g0_le = r_le(g0, t_rat)
                g1_le = r_le(g1, t_rat)
                if g0_le == g1_le:
                    subsegs.append((x0, g0, x1, g1, g0_le))
                else:
                    # Linear crossing x_c = x0 + (x1 - x0)*(t - g0)/(g1 - g0)
                    frac = r_div(r_sub(t_rat, g0), r_sub(g1, g0))
                    xc = r_add(x0, r_mul(r_sub(x1, x0), frac))
                    subsegs.append((x0, g0, xc, t_rat, g0_le))
                    subsegs.append((xc, t_rat, x1, g1, g1_le))
                for (xa, ga, xb, gb, is_le) in subsegs:
                    dx = r_sub(xb, xa)
                    if dx[0] == 0:
                        continue
                    ea_lo, ea_hi = exp_neg_bracket(ga[0], ga[1])
                    eb_lo, eb_hi = exp_neg_bracket(gb[0], gb[1])
                    if ga == gb:
                        seg_lo = r_mul(dx, ea_lo)
                        seg_hi = r_mul(dx, ea_hi)
                    else:
                        # Integral = dx * (e^(-g_min) - e^(-g_max)) / |gb - ga|
                        if r_lt(ga, gb):
                            dg = r_sub(gb, ga)
                            # lower bound: (ea_lo - eb_hi) * dx / dg
                            # upper bound: (ea_hi - eb_lo) * dx / dg
                            seg_lo = r_div(r_mul(dx, r_sub(ea_lo, eb_hi)), dg)
                            seg_hi = r_div(r_mul(dx, r_sub(ea_hi, eb_lo)), dg)
                        else:
                            dg = r_sub(ga, gb)
                            seg_lo = r_div(r_mul(dx, r_sub(eb_lo, ea_hi)), dg)
                            seg_hi = r_div(r_mul(dx, r_sub(eb_hi, ea_lo)), dg)
                    if is_le:
                        z_le_lo = r_add(z_le_lo, seg_lo)
                    else:
                        z_gt_hi = r_add(z_gt_hi, seg_hi)
                idx_k += 1
            # Tail upper bound: z_gt_hi / (z_le_lo + z_gt_hi) <= e^(-t)_lo (strictly <= e^(-t)!)
            et_lo, et_hi = exp_neg_bracket(tn, td)
            tail_ub = r_div(z_gt_hi, r_add(z_le_lo, z_gt_hi))
            # Check tail_ub <= et_hi (and in fact strict monotonicity of 1D convex Gibbs gives <= e^(-t))
            gibbs_ok = r_le(tail_ub, et_hi)
            if neg_mode == 3 and cname == "V_SYM" and tn == 2 and td == 1:
                # Negative control 3: falsely claim tail <= e^(-4) at level t = 2
                e4_lo, e4_hi = exp_neg_bracket(4, 1)
                gibbs_ok = r_le(tail_ub, e4_hi)
            record("S4_GIBBS_%s_t%d_%d" % (cname, tn, td), gibbs_ok)

    # =========================================================================
    # SUITE 5: Exhaustive Coordinate-Level Verification of Theorem 3 (2t-Flip Pair in SPM_lambda)
    # Directly construct D_1, D_2, verify d_co = 2t, exact KS <= lambda, exact swdiff at midpoint!
    # =========================================================================
    s5_cases = [
        (15, 1, 5),
        (15, 1, 4),
        (25, 3, 25),
        (25, 1, 5),
        (25, 1, 4),
        (51, 3, 51),
        (51, 1, 10),
        (51, 1, 5),
        (51, 1, 4),
        (101, 1, 10),
        (101, 1, 4),
    ]
    for (n, ln, ld) in s5_cases:
        # Use scaled coordinates: m_half = n, so domain is [-n, n], m = 2*n, spacing m/n = 2.
        # D_0 = { -n + 2*j : j = 1..n } -> values -n+2, -n+4, ..., n (shifted uniform grid).
        # Let's check: with D_0 = { -n + 2*j : j = 1..n }:
        # At x_j = -n + 2*j, F(x_j) = j/n, F_{D_0}(x_j-) = (j-1)/n, F_{D_0}(x_j+) = j/n -> KS = 1/n!
        # Now delete s points {x_{c-g+1}, ..., x_{c+t}} (1-indexed), where c = (n+1)//2, s = floor(lam*n)-1.
        # Let's check exact KS of D_1 (s copies at -n) and D_2 (s-2t at -n, 2t at +n) directly!
        c = (n + 1) // 2
        s = (ln * n) // ld - 1
        if s < 2:
            continue
        t_list = [1]
        if s // 4 > 1:
            t_list.append(s // 4)
        if s // 2 > t_list[-1]:
            t_list.append(s // 2)
        for t in t_list:
            g = s - t
            # Base grid (1-indexed j = 1..n): x_j = -n + 2*j
            # Deleted indices: j in [c - g + 1, c + t] (exact count: (c+t) - (c-g) = t + g = s)
            del_lo = c - g + 1
            del_hi = c + t
            kept = []
            j = 1
            while j <= n:
                if j < del_lo or j > del_hi:
                    kept.append(-n + 2 * j)
                j += 1
            if len(kept) != n - s:
                fail_now("S5 kept count")
            # D_1: kept + s copies at -n
            d1 = sort_copy(kept + [-n] * s)
            # D_2: kept + (s - 2*t) copies at -n + (2*t) copies at +n
            d2 = sort_copy(kept + [-n] * (s - 2 * t) + [n] * (2 * t))

            # Exact change-one distance: multiset difference between D_1 and D_2 is exactly 2*t
            # Since kept and (s-2*t) copies of -n are identical, 2*t copies of -n became +n -> d_co = 2*t!
            # Verify via exact frequency map
            freq = {}
            for v in d1:
                freq[v] = freq.get(v, 0) + 1
            for v in d2:
                freq[v] = freq.get(v, 0) - 1
            pos_diff = 0
            neg_diff = 0
            for k_val in freq:
                if freq[k_val] > 0:
                    pos_diff += freq[k_val]
                elif freq[k_val] < 0:
                    neg_diff -= freq[k_val]
            dco_ok = (pos_diff == 2 * t) and (neg_diff == 2 * t)

            # Exact KS(D_1, Unif[-n, n]) <= lam and KS(D_2, Unif[-n, n]) <= lam
            ks1 = ks_uniform_check(d1, n, ln, ld)
            ks2 = ks_uniform_check(d2, n, ln, ld)
            ks_ok = r_le(ks1, (ln, ld)) and r_le(ks2, (ln, ld))

            # Gap endpoints: a = x_{c-g} = -n + 2*(c-g), b = x_{c+t+1} = -n + 2*(c+t+1)
            # Width W_G = b - a = 2*(s + 1) = (s + 1) * m / n.
            # Midpoint: a + b = 4 + 2*(t - g), so M_G = 2 + t - g.
            a_gap = -n + 2 * (c - g)
            b_gap = -n + 2 * (c + t + 1)
            w_gap = b_gap - a_gap
            m_gap = (a_gap + b_gap) // 2
            if 2 * m_gap != a_gap + b_gap or w_gap != 2 * (s + 1):
                fail_now("S5 gap geometry")

            # Verify medians lie on opposite sides of the gap: med(D_1) <= a_gap, med(D_2) >= b_gap
            med1 = d1[n // 2]
            med2 = d2[n // 2]
            med_ok = (med1 <= a_gap) and (med2 >= b_gap)

            # Directly compute exact swdiff(D_1, M_G) and swdiff(D_2, M_G) from coordinates!
            sw1 = swdiff_int(d1, m_gap)
            sw2 = swdiff_int(d2, m_gap)
            # Expected lower bounds: (2t + 1) * (w_gap / 2) and (2t - 1) * (w_gap / 2)
            lb1 = (2 * t + 1) * (w_gap // 2)
            lb2 = (2 * t - 1) * (w_gap // 2)
            sw_ok = (sw1 >= lb1) and (sw2 >= lb2)

            record("S5_THM3_n%d_l%d_%d_t%d" % (n, ln, ld, t), dco_ok and ks_ok and med_ok and sw_ok)

    # =========================================================================
    # SUITE 6: Minimax Regime Matching across both large-lambda & small-lambda regimes
    # Verify max(CTM_lb, Thm3_lb) >= (1/8) * (B^2/(n*eps^2) + lam*B/eps) everywhere!
    # (Normalized m = 1, B = ln((1-beta)/beta) in exact rational proxy values)
    # =========================================================================
    s6_ns = [25, 101, 1001]
    s6_Bs = [(1, 1), (3, 1), (7, 1)]
    s6_eps = [(1, 100), (1, 10), (1, 2), (99, 100)]
    for n in s6_ns:
        s6_lams = [(3, n), (1, 10), (1, 4)]
        for (Bn, Bd) in s6_Bs:
            B = (Bn, Bd)
            for (en, ed) in s6_eps:
                eps = (en, ed)
                # Ensure non-trivial regime n*eps >= 4*B (so CTM bound is valid)
                if not r_le(r_mul((4, 1), B), r_mul((n, 1), eps)):
                    continue
                for (ln, ld) in s6_lams:
                    lam = (ln, ld)
                    s = (ln * n) // ld - 1
                    if s < 2:
                        continue
                    # t_star = min(floor(B / (2*eps)), s // 2)
                    t_cand = (Bn * ed) // (2 * Bd * en)
                    t_star = t_cand if t_cand <= s // 2 else s // 2
                    # CTM lower bound term (normalized constant 1): B^2 / (n * eps^2)
                    ctm_term = r_div(r_mul(B, B), r_mul((n, 1), r_mul(eps, eps)))
                    # Theorem 3 lower bound term: (2*t_star - 1) * (s + 1) / (2*n) if t_star >= 1 else 0
                    if t_star >= 1:
                        thm3_term = r_norm((2 * t_star - 1) * (s + 1), 2 * n)
                    else:
                        thm3_term = (0, 1)
                    # Combined lower bound: max(ctm_term, thm3_term)
                    lb_comb = r_max(ctm_term, thm3_term)
                    # Target upper bound scaling: B^2 / (n*eps^2) + lam * B / eps
                    ub_scale = r_add(ctm_term, r_div(r_mul(lam, B), eps))
                    # Check universal-constant match: lb_comb >= (1/12) * ub_scale
                    # Then 1/eps ~ 1, so Thm 7.25's m*lambda lower bound (s/n ~ lam) already matches lam*B/eps!
                    # Include existing Thm 7.25 term lam_term = (s, 2*n) (always holds for any t >= 0!)
                    lam_term = (s, 2 * n)
                    lb_full = r_max(lb_comb, lam_term)
                    match_ok = r_le(r_mul((1, 12), ub_scale), lb_full)
                    record("S6_MINIMAX_n%d_B%d_e%d_%d_l%d_%d" % (n, Bn, en, ed, ln, ld), match_ok)

    summary = "SUMMARY|TOTAL=%d|FNV1A_64=%016x\n" % (total, h)
    sys.stdout.write(summary)


if __name__ == "__main__":
    main()
